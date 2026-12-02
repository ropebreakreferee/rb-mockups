import { chromium } from 'playwright-core';
import { mkdirSync, copyFileSync, readdirSync, rmSync } from 'node:fs';
import { join } from 'node:path';
import { serve } from './serve.mjs';

const outDir = process.env.ARTIFACTS || '/opt/cursor/artifacts';
const scratch = join('.shots', 'video');
rmSync(scratch, { recursive: true, force: true });
mkdirSync(scratch, { recursive: true });
mkdirSync(outDir, { recursive: true });

const W = 1280;
const H = 800;
const server = await serve({ port: 4191 });
const base = 'http://localhost:4191';
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: W, height: H }, recordVideo: { dir: scratch, size: { width: W, height: H } } });
await ctx.addInitScript(() => {
  addEventListener('DOMContentLoaded', () => {
    const dot = document.createElement('div');
    dot.style.cssText = 'position:fixed;z-index:2147483647;left:0;top:0;width:22px;height:22px;margin:-11px 0 0 -11px;border-radius:50%;background:rgba(220,38,38,.45);border:2px solid #dc2626;pointer-events:none;transition:transform .05s';
    document.documentElement.appendChild(dot);
    addEventListener('mousemove', (e) => {
      dot.style.left = e.clientX + 'px';
      dot.style.top = e.clientY + 'px';
    }, true);
    addEventListener('mousedown', () => (dot.style.transform = 'scale(.7)'), true);
    addEventListener('mouseup', () => (dot.style.transform = 'scale(1)'), true);
  });
});
const page = await ctx.newPage();
const pause = (ms = 700) => page.waitForTimeout(ms);

async function aim(locator) {
  await locator.scrollIntoViewIfNeeded();
  const box = await locator.boundingBox();
  await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2, { steps: 18 });
  await pause(350);
  return box;
}
async function click(locator) {
  await aim(locator);
  await locator.click();
  await pause(900);
}

await page.goto(base + '/');
await page.mouse.move(640, 300);
await pause(1200);
await click(page.getByRole('link', { name: 'Open the calendar' }));
await click(page.getByRole('link', { name: 'Month', exact: true }));
await pause(800);
await click(page.locator('.calendar-filter-check[data-promo="wwe"]'));
await pause(900);
await click(page.locator('.calendar-filter-check[data-promo="wwe"]'));
await click(page.locator('.calendar-more').first());
await pause(1200);
await page.keyboard.press('Escape');
await click(page.getByRole('link', { name: 'Week', exact: true }));
await click(page.getByRole('link', { name: 'Day', exact: true }));
await page.goto(base + '/events/day/2026-12-27/');
await pause(1000);
await click(page.locator('.calendar-event', { hasText: 'Worlds End' }).first());
await click(page.locator('.cite-marker').first());
await pause(1500);
await page.keyboard.press('Escape');
await page.locator('[data-tz-select]').count();
await click(page.locator('.cite-marker').nth(2));
await page.keyboard.press('Escape');
await page.evaluate(() => window.scrollTo({ top: 700, behavior: 'smooth' }));
await pause(1500);
await page.goto(base + '/conflicts/');
await pause(800);
await click(page.locator('label[for="cf-network"]'));
await pause(900);
await click(page.locator('label[for="cf-all"]'));
await page.goto(base + '/subscribe/');
await pause(1500);
await page.goto(base + '/membership/');
await pause(800);
await click(page.locator('label[for="preview-member"]'));
await page.evaluate(() => window.scrollTo({ top: 99999, behavior: 'smooth' }));
await pause(1500);
await page.goto(base + '/coverage/');
await pause(1500);

const video = page.video();
await ctx.close();
const src = await video.path();
copyFileSync(src, join(outDir, 'rb-mockups-walkthrough.webm'));
console.log('saved', join(outDir, 'rb-mockups-walkthrough.webm'));
await browser.close();
server.close();
