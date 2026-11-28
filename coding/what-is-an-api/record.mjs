// Records a real API demo (1080p, visible cursor, click ripples): raw JSON in the browser, then an app calling the API live.
import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { CURSOR_JS, glideClick, glideTo } from '../../tools/cursor.mjs';

const t0 = Date.now(); const marks = [];
const mark = (n) => { marks.push({ name: n, t: (Date.now() - t0) / 1000 }); console.log(n, marks.at(-1).t); };
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1920, height: 1080 },
  recordVideo: { dir: 'raw', size: { width: 1920, height: 1080 } } });
await ctx.addInitScript(CURSOR_JS);
await ctx.addInitScript(() => addEventListener('DOMContentLoaded', () => { document.body.style.zoom = '1.5'; }));
const page = await ctx.newPage();
await page.mouse.move(960, 540);

await page.goto('https://api.open-meteo.com/v1/forecast?latitude=39.47&longitude=-0.38&current=temperature_2m,wind_speed_10m', { waitUntil: 'load' });
await page.evaluate(() => { const txt = document.body.innerText; let j; try { j = JSON.stringify(JSON.parse(txt), null, 2); } catch { j = txt; }
  for (const n of [...document.body.childNodes]) if (n.id !== '__cursor') n.remove();
  document.body.style.cssText = 'zoom:1.5;margin:0;background:#0b1120;color:#7dd3fc;padding:40px 60px;font:26px Consolas,monospace';
  const h = document.createElement('div'); h.textContent = 'Browser → ' + location.href; h.style.cssText = 'color:#22c55e;font:20px Consolas;margin-bottom:24px;word-break:break-all'; document.body.append(h);
  const p = document.createElement('pre'); p.id = 'json'; p.textContent = j; p.style.margin = 0; document.body.append(p); });
mark('raw_json');
await page.mouse.move(450, 90, { steps: 40 }); await sleep(2500);
await page.mouse.move(630, 960, { steps: 60 }); await sleep(3500);

await page.goto(pathToFileURL(path.resolve('demo.html')).href, { waitUntil: 'load' });
mark('demo'); await sleep(1500);
await glideTo(page, '#city'); await sleep(800);
await glideClick(page, '#go'); mark('call_valencia');
await page.waitForSelector('#card', { state: 'visible' }); await sleep(800);
await glideTo(page, '#res', 900); await sleep(2500);
await page.evaluate(() => document.getElementById('card').scrollIntoView({ behavior: 'smooth', block: 'end' })); await sleep(900);
await glideTo(page, '#card', 900); await sleep(2000);
await page.evaluate(() => scrollTo({ top: 0, behavior: 'smooth' })); await sleep(700);
await glideClick(page, '#city'); await page.selectOption('#city', { label: 'London' }); await sleep(900);
await glideClick(page, '#go'); mark('call_london');
await page.waitForFunction(() => document.getElementById('cname').textContent === 'London'); await sleep(800);
await page.evaluate(() => document.getElementById('card').scrollIntoView({ behavior: 'smooth', block: 'end' })); await sleep(900);
await glideTo(page, '#card', 900); await sleep(4000);
mark('end');

await ctx.close(); await browser.close();
fs.writeFileSync('marks.json', JSON.stringify(marks, null, 2));
