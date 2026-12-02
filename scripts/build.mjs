import { cpSync, mkdirSync, rmSync, writeFileSync, existsSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { calendarPage, MONTHS_RANGE, WEEKS_RANGE, DAYS_RANGE } from './lib/calendar.mjs';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const out = join(root, 'site');

if (!existsSync(join(root, 'dist/rb-bootstrap.min.css'))) {
  console.error('Run `npm run build:css` first.');
  process.exit(1);
}

rmSync(out, { recursive: true, force: true });
mkdirSync(join(out, 'assets'), { recursive: true });
cpSync(join(root, 'dist/rb-bootstrap.min.css'), join(out, 'assets/rb-bootstrap.min.css'));
cpSync(join(root, 'dist/fonts'), join(out, 'assets/fonts'), { recursive: true });
cpSync(join(root, 'assets'), join(out, 'assets'), { recursive: true });
for (const f of ['favicon.svg', 'rb-banner.svg', 'rb-mark.svg']) cpSync(join(root, 'vendor/rb-design/assets', f), join(out, 'assets', f));
writeFileSync(join(out, '.nojekyll'), '');

let count = 0;
export function write(path, html) {
  const file = path === '' ? join(out, 'index.html') : /\.[a-z0-9]+$/i.test(path) ? join(out, path) : join(out, path, 'index.html');
  mkdirSync(dirname(file), { recursive: true });
  writeFileSync(file, html);
  count += 1;
}

const all = [];
all.push(calendarPage('agenda', 'today'));
for (const m of MONTHS_RANGE) all.push(calendarPage('month', m));
for (const w of WEEKS_RANGE) {
  all.push(calendarPage('week', w));
  all.push(calendarPage('agenda', w));
}
for (const d of DAYS_RANGE) all.push(calendarPage('day', d));

const extra = await Promise.all(
  ['./pages/event.mjs', './pages/home.mjs', './pages/subscribe.mjs', './pages/conflicts.mjs', './pages/changes.mjs', './pages/sources.mjs', './pages/coverage.mjs', './pages/membership.mjs', './pages/mockups.mjs']
    .filter((p) => existsSync(join(root, 'scripts', p)))
    .map((p) => import(p).then((m) => m.pages())),
);
for (const list of extra) all.push(...list);

for (const p of all) write(p.path, p.html);
console.log(`Built ${count} pages into site/`);
