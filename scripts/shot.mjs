import { chromium } from 'playwright-core';
import { serve } from './serve.mjs';
import { mkdirSync } from 'node:fs';

const [, , path = '/', width = '1280', name = 'shot', scheme = 'light', full = 'full'] = process.argv;
mkdirSync('.shots', { recursive: true });
const server = await serve({ port: 4180 });
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: Number(width), height: 900 }, colorScheme: scheme });
const page = await ctx.newPage();
const logs = [];
page.on('console', (m) => ['error', 'warning'].includes(m.type()) && logs.push(`${m.type()}: ${m.text()}`));
page.on('pageerror', (e) => logs.push(`pageerror: ${e.message}`));
await page.goto(`http://localhost:4180${path}`);
await page.waitForTimeout(300);
await page.screenshot({ path: `.shots/${name}.png`, fullPage: full === 'full' });
console.log(logs.join('\n') || 'no console output');
await browser.close();
server.close();
