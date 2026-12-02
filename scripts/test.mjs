import { chromium } from 'playwright-core';
import { readFileSync, existsSync, readdirSync, statSync } from 'node:fs';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
import { serve } from './serve.mjs';

const require = createRequire(import.meta.url);
const axeSource = readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const siteDir = resolve(dirname(fileURLToPath(import.meta.url)), '..', 'site');
if (!existsSync(siteDir)) {
  console.error('Run `npm run build` first.');
  process.exit(1);
}

const BASE = (process.env.BASE || '').replace(/\/$/, '');
const PORT = 4190;
const origin = `http://localhost:${PORT}`;
const url = (p) => `${origin}${BASE}${p}`;
const server = await serve({ port: PORT, base: BASE });
const browser = await chromium.launch();

const failures = [];
let passed = 0;
async function test(name, fn) {
  if (process.env.ONLY && !new RegExp(process.env.ONLY).test(name)) return;
  try {
    await fn();
    passed += 1;
    console.log(`ok   ${name}`);
  } catch (err) {
    failures.push(`${name}: ${err.message}`);
    console.log(`FAIL ${name}\n     ${err.message.split('\n').join('\n     ')}`);
  }
}
const assert = (cond, msg) => {
  if (!cond) throw new Error(msg);
};

function walk(dir, out = []) {
  for (const f of readdirSync(dir)) {
    const p = join(dir, f);
    if (statSync(p).isDirectory()) walk(p, out);
    else out.push(p);
  }
  return out;
}

const htmlFiles = walk(siteDir).filter((f) => f.endsWith('.html'));
const routeOf = (f) => '/' + f.slice(siteDir.length + 1).replace(/index\.html$/, '');

await test('every internal link and asset resolves', async () => {
  const broken = [];
  for (const file of htmlFiles) {
    const route = routeOf(file);
    const html = readFileSync(file, 'utf8');
    const ids = new Set([...html.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]));
    for (const m of html.matchAll(/\s(?:href|src)="([^"]*)"/g)) {
      const ref = m[1];
      if (!ref || /^[a-z][a-z0-9+.-]*:/i.test(ref)) continue;
      if (ref.startsWith('#')) {
        if (ref !== '#' && !ids.has(ref.slice(1))) broken.push(`${route} -> ${ref}`);
        continue;
      }
      const target = new URL(ref, `http://x${route}`);
      let path = target.pathname;
      let f = join(siteDir, path);
      if (!f.startsWith(siteDir)) {
        broken.push(`${route} -> ${ref}`);
        continue;
      }
      if (existsSync(f) && statSync(f).isDirectory()) f = join(f, 'index.html');
      if (!existsSync(f)) {
        broken.push(`${route} -> ${ref}`);
        continue;
      }
      if (target.hash && f.endsWith('.html')) {
        const tid = target.hash.slice(1);
        if (!new RegExp(`\\sid="${tid}"`).test(readFileSync(f, 'utf8'))) broken.push(`${route} -> ${ref} (missing anchor)`);
      }
    }
  }
  assert(!broken.length, `${broken.length} broken: ${broken.slice(0, 10).join(', ')}`);
});

await test('pages have unique ids, one h1, a title and a lang', async () => {
  const bad = [];
  for (const file of htmlFiles) {
    const html = readFileSync(file, 'utf8');
    const ids = [...html.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]);
    const dup = ids.filter((v, i) => ids.indexOf(v) !== i);
    if (dup.length) bad.push(`${routeOf(file)} duplicate id ${dup[0]}`);
    if ((html.match(/<h1[\s>]/g) || []).length !== 1) bad.push(`${routeOf(file)} h1 count`);
    if (!/<title>[^<]+<\/title>/.test(html)) bad.push(`${routeOf(file)} title`);
    if (!/<html[^>]*\slang="en"/.test(html)) bad.push(`${routeOf(file)} lang`);
  }
  assert(!bad.length, bad.slice(0, 10).join('; '));
});

const WIDTHS = [390, 768, 1280, 1536];
const SAMPLE = [
  '/',
  '/events/',
  '/events/month/2026-12/',
  '/events/week/2026-12-21/',
  '/events/day/2026-12-27/',
  '/events/agenda/2026-12-28/',
  '/event/aew-worlds-end-2026/',
  '/event/roh-final-battle-2026/',
  '/event/nwa-hard-times-2026/',
  '/event/dynamite-2026-12-09/',
  '/event/impact-2026-12-17/',
  '/event/dynamite-2026-12-02/',
  '/subscribe/',
  '/conflicts/',
  '/changes/',
  '/sources/',
  '/sources/tbs-guide/',
  '/sources/aew-site/',
  '/coverage/',
  '/membership/',
  '/mockups/',
];

async function open(width, scheme = 'light', extra = {}) {
  const ctx = await browser.newContext({ viewport: { width, height: 900 }, colorScheme: scheme, ...extra });
  const page = await ctx.newPage();
  page.logs = [];
  page.on('console', (m) => ['error', 'warning'].includes(m.type()) && page.logs.push(`${m.type()}: ${m.text()}`));
  page.on('pageerror', (e) => page.logs.push(`pageerror: ${e.message}`));
  page.on('requestfailed', (r) => page.logs.push(`requestfailed: ${r.url()}`));
  page.on('response', (r) => r.status() >= 400 && page.logs.push(`http ${r.status()}: ${r.url()}`));
  return { ctx, page };
}

for (const width of WIDTHS) {
  await test(`no console errors or horizontal overflow at ${width}px`, async () => {
    const { ctx, page } = await open(width);
    const bad = [];
    for (const p of SAMPLE) {
      await page.goto(url(p));
      const over = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      if (over > 0) bad.push(`${p} overflows by ${over}px`);
    }
    if (page.logs.length) bad.push(...page.logs.slice(0, 5));
    await ctx.close();
    assert(!bad.length, bad.join('; '));
  });
}

async function axe(page, label) {
  await page.addStyleTag({ content: '*, *::before, *::after { transition: none !important; animation: none !important; }' });
  await page.evaluate(axeSource);
  const result = await page.evaluate(() =>
    window.axe.run(document, {
      runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] },
      rules: { 'target-size': { enabled: true } },
    }),
  );
  return result.violations.map((v) => `${label} ${v.id} (${v.nodes.length}): ${v.nodes.slice(0, 2).map((n) => n.target.join(' ')).join(' | ')}`);
}

for (const [width, scheme] of [[390, 'light'], [1280, 'light'], [1280, 'dark'], [390, 'dark']]) {
  await test(`accessibility audit, ${width}px ${scheme}`, async () => {
    const { ctx, page } = await open(width, scheme);
    const found = [];
    for (const p of SAMPLE) {
      await page.goto(url(p));
      found.push(...(await axe(page, p)));
    }
    await ctx.close();
    assert(!found.length, `${found.length} violations:\n${found.join('\n')}`);
  });
}

await test('minimum tap target of 24px on links, buttons and inputs', async () => {
  const { ctx, page } = await open(390);
  const small = [];
  for (const p of SAMPLE) {
    await page.goto(url(p));
    const list = await page.evaluate(() => {
      const out = [];
      const nodes = document.querySelectorAll('a[href], button, input:not([type=hidden]):not(.visually-hidden), select, summary, textarea, label.btn');
      for (const el of nodes) {
        const own = el.getBoundingClientRect();
        const lab = el.labels && el.labels[0] ? el.labels[0].getBoundingClientRect() : own;
        const r = lab.width * lab.height > own.width * own.height ? lab : own;
        const cs = getComputedStyle(el);
        if (cs.visibility === 'hidden' || cs.display === 'none' || (r.width <= 1 && r.height <= 1)) continue;
        if (el.closest('[popover]:not(:popover-open)')) continue;
        if (el.matches('.visually-hidden-focusable, .navbar-toggler-check, .btn-check')) continue;
        if (el.matches('a') && getComputedStyle(el).display === 'inline' && el.closest('p, li, td, th, dd, figcaption, span, h1, h2, h3, h4, h5, h6, .alert')) continue;
        if (r.width < 24 || r.height < 24) out.push(`${el.tagName.toLowerCase()}.${(el.className + '').split(' ')[0]} ${Math.round(r.width)}x${Math.round(r.height)} "${(el.textContent || el.getAttribute('aria-label') || '').trim().slice(0, 24)}"`);
      }
      return out;
    });
    small.push(...list.map((s) => `${p} ${s}`));
  }
  await ctx.close();
  const uniq = [...new Set(small.map((x) => x.replace(/^\S+ /, '')))];
  assert(!small.length, `${small.length} small targets:\n${uniq.slice(0, 25).join('\n')}`);
});

await test('query-string state redirects to the pre-rendered view', async () => {
  const { ctx, page } = await open(1280);
  await page.goto(url('/events/?view=month&date=2026-12-15'));
  await page.waitForURL(/\/events\/month\/2026-12\/$/);
  await page.goto(url('/events/?view=week&date=2026-12-24&promotion=aew'));
  await page.waitForURL(/\/events\/week\/2026-12-21\/\?promotion=aew$/);
  const hidden = await page.locator('.calendar-event-danger').first().isHidden().catch(() => true);
  assert(hidden, 'WWE chips should be hidden when only AEW is selected');
  await page.goto(url('/events/?view=day&date=2026-12-27'));
  await page.waitForURL(/\/events\/day\/2026-12-27\/$/);
  await ctx.close();
});

await test('promotion and event-type filters hide chips and update the URL', async () => {
  const { ctx, page } = await open(1280);
  await page.goto(url('/events/month/2026-12/'));
  const before = await page.locator('.calendar-month .calendar-event-danger:visible').count();
  assert(before > 0, 'WWE chips should be visible at first');
  await page.locator('.calendar-filter-check[data-promo="wwe"]').uncheck();
  assert((await page.locator('.calendar-month .calendar-event-danger:visible').count()) === 0, 'WWE chips should hide');
  assert(/promotion=/.test(page.url()) && !/wwe/.test(page.url()), `URL should carry the filter: ${page.url()}`);
  const next = await page.locator('a[rel="next"]').first().getAttribute('href');
  assert(/promotion=/.test(next), `Next link should carry the filter: ${next}`);
  await page.locator('.calendar-type-check[value="weekly"]').uncheck();
  assert((await page.locator('.calendar-month [data-type="weekly"]:visible').count()) === 0, 'weekly chips should hide');
  await page.reload();
  assert((await page.locator('.calendar-filter-check[data-promo="wwe"]').isChecked()) === false, 'filter should survive reload');
  await ctx.close();
});

await test('view switcher, previous and next move between pre-rendered views', async () => {
  const { ctx, page } = await open(1280);
  await page.goto(url('/events/month/2026-12/'));
  await page.getByRole('link', { name: 'Week', exact: true }).click();
  await page.waitForURL(/\/events\/week\//);
  await page.getByRole('link', { name: 'Day', exact: true }).click();
  await page.waitForURL(/\/events\/day\//);
  await page.getByRole('link', { name: 'Agenda', exact: true }).click();
  await page.waitForURL(/\/events\/(agenda\/[\d-]+\/)?$/);
  await page.goto(url('/events/month/2026-12/'));
  await page.locator('a[rel="next"]').first().click();
  await page.waitForURL(/month\/2027-01\//);
  await ctx.close();
});

await test('overflow popover and citation popover open and close', async () => {
  const { ctx, page } = await open(1280);
  await page.goto(url('/events/month/2026-12/'));
  await page.locator('.calendar-more').first().click();
  assert(await page.locator('.calendar-popover:popover-open').count(), 'overflow popover should open');
  await page.keyboard.press('Escape');
  assert(!(await page.locator('.calendar-popover:popover-open').count()), 'Escape should close it');
  await page.goto(url('/event/aew-worlds-end-2026/'));
  await page.locator('.cite-marker').first().click();
  assert(await page.locator('.cite-popover:popover-open').count(), 'citation popover should open');
  await page.keyboard.press('Escape');
  assert(!(await page.locator('.cite-popover:popover-open').count()), 'Escape should close it');
  await ctx.close();
});

await test('viewer time zone converts times on event and calendar pages', async () => {
  const { ctx, page } = await open(1280);
  await page.goto(url('/event/dynamite-2026-12-02/?tz=America/Los_Angeles'));
  const text = await page.locator('main time[data-t]').first().textContent();
  assert(/5:00\s?PM\s?PST/.test(text), `expected 5:00 PM PST, got ${text}`);
  await page.goto(url('/events/agenda/2026-11-30/'));
  await page.locator('[data-tz-select]').selectOption('America/Los_Angeles');
  assert(/tz=America/.test(page.url()), 'tz should be in the URL');
  const chip = await page.locator('.calendar time[data-t]').first().textContent();
  assert(/5/.test(chip), `chip time should shift to 5, got ${chip}`);
  await ctx.close();
});

await test('member preview hides ads without scripts', async () => {
  const { ctx, page } = await open(1280, 'light', { javaScriptEnabled: false });
  await page.goto(url('/membership/'));
  assert(await page.locator('.ad-slot').first().isVisible(), 'ad visible by default');
  await page.locator('label[for="preview-member"]').click();
  assert(!(await page.locator('.ad-slot').first().isVisible()), 'ad hidden after toggle');
  assert(await page.locator('.member-only').first().isVisible(), 'member badge shown');
  await ctx.close();
});

await test('works without JavaScript: views, popovers, navbar and filters', async () => {
  const { ctx, page } = await open(390, 'light', { javaScriptEnabled: false });
  await page.goto(url('/events/month/2026-12/'));
  await page.locator('.navbar-toggler').click();
  assert(await page.locator('.navbar-collapse').first().isVisible(), 'navbar opens');
  await page.locator('.calendar-filter-check[data-promo="wwe"]').uncheck();
  assert((await page.locator('.calendar-month .calendar-event-danger:visible').count()) === 0, 'filter works without JS');
  await ctx.close();
});

await test('ICS feeds are well formed', async () => {
  const text = readFileSync(join(siteDir, 'feeds/all.ics'), 'utf8');
  assert(text.startsWith('BEGIN:VCALENDAR') && text.trimEnd().endsWith('END:VCALENDAR'), 'calendar wrapper');
  const begins = (text.match(/BEGIN:VEVENT/g) || []).length;
  assert(begins > 40 && begins === (text.match(/END:VEVENT/g) || []).length, 'event count');
  assert(/DTSTART;VALUE=DATE:20261218/.test(text), 'Time TBA is an all-day entry');
  assert(/STATUS:CANCELLED/.test(text), 'cancelled status');
  const uids = [...text.matchAll(/^UID:(.+)$/gm)].map((m) => m[1]);
  assert(new Set(uids).size === uids.length, 'UIDs are unique');
});

await browser.close();
server.close();
console.log(`\n${passed} passed, ${failures.length} failed`);
if (failures.length) process.exit(1);
