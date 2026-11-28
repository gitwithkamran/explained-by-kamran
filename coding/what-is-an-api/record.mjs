// Records a real API demo: raw JSON in the browser, then a page that calls the API live.
import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const t0 = Date.now(); const marks = [];
const mark = (n) => { marks.push({ name: n, t: (Date.now() - t0) / 1000 }); console.log(n, marks.at(-1).t); };
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1280, height: 720 }, recordVideo: { dir: 'raw', size: { width: 1280, height: 720 } } });
const page = await ctx.newPage();

// Part 1: the API answers a plain URL with raw data.
await page.goto('https://api.open-meteo.com/v1/forecast?latitude=39.47&longitude=-0.38&current=temperature_2m,wind_speed_10m', { waitUntil: 'load' });
await page.evaluate(() => { const txt = document.body.innerText; let j; try { j = JSON.stringify(JSON.parse(txt), null, 2); } catch { j = txt; }
  document.body.innerHTML = ''; document.body.style.cssText = 'margin:0;background:#0b1120;color:#7dd3fc;padding:40px 60px;font:26px Consolas,monospace';
  const h = document.createElement('div'); h.textContent = 'Browser → ' + location.href; h.style.cssText = 'color:#22c55e;font:20px Consolas;margin-bottom:24px;word-break:break-all'; document.body.append(h);
  const p = document.createElement('pre'); p.textContent = j; p.style.margin = 0; document.body.append(p); });
mark('raw_json'); await sleep(7000);

// Part 2: an app turns that data into something useful.
await page.goto(pathToFileURL(path.resolve('demo.html')).href, { waitUntil: 'load' });
mark('demo'); await sleep(3000);
await page.click('#go'); mark('call_valencia');
await page.waitForSelector('#card', { state: 'visible' }); await sleep(6000);
await page.selectOption('#city', { label: 'London' }); await sleep(1200);
await page.click('#go'); mark('call_london');
await page.waitForFunction(() => document.getElementById('cname').textContent === 'London'); await sleep(6000);
mark('end');

await ctx.close(); await browser.close();
fs.writeFileSync('marks.json', JSON.stringify(marks, null, 2));
