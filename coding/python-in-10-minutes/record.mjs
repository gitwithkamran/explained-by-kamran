// Types and runs 6 real Python lessons in the in-browser playground (Pyodide), 1080p with visible cursor.
import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { CURSOR_JS, glideClick, glideTo } from '../../tools/cursor.mjs';

export const LESSONS = {
  variables: `name = "Ana"
age = 25
price = 19.99
is_student = True
print(name, age, price, is_student)
print(type(age), type(price))`,
  lists: `fruits = ["apple", "banana", "mango"]
print(fruits[0])
fruits.append("kiwi")
print(fruits)
print(len(fruits))`,
  ifelse: `age = 17
if age >= 18:
    print("You can vote")
else:
    print("Not yet, wait", 18 - age, "year")`,
  loops: `fruits = ["apple", "banana", "mango"]
for fruit in fruits:
    print("I like", fruit)`,
  functions: `def add_vat(price, rate=0.21):
    return round(price * (1 + rate), 2)

print(add_vat(100))
print(add_vat(19.99))`,
  project: `cart = [12.50, 7.99, 3.25]
total = 0
for item in cart:
    total = total + item
print("Subtotal:", round(total, 2))
print("With 21% VAT:", add_vat(total))`,
};

const t0 = Date.now(); const marks = []; const outputs = {};
const mark = (n) => { marks.push({ name: n, t: (Date.now() - t0) / 1000 }); console.log(n, marks.at(-1).t); };
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 1920, height: 1080 }, recordVideo: { dir: 'raw', size: { width: 1920, height: 1080 } } });
await ctx.addInitScript(CURSOR_JS);
await ctx.addInitScript(() => addEventListener('DOMContentLoaded', () => { document.body.style.zoom = '1.5'; }));
const page = await ctx.newPage();
await page.mouse.move(960, 540);
await page.goto(pathToFileURL(path.resolve('playground.html')).href, { waitUntil: 'load' });
await page.waitForFunction(() => window.pyReady === true, null, { timeout: 120000 });
mark('ready'); await sleep(1500);

for (const [key, src] of Object.entries(LESSONS)) {
  await glideClick(page, '#code', 500);
  await page.keyboard.press('Control+A'); await page.keyboard.press('Delete');
  await page.evaluate(() => { document.getElementById('out').textContent = ''; });
  mark(key + '_type');
  await page.keyboard.type(src, { delay: 32 });
  await sleep(700);
  await glideClick(page, '#run', 600); mark(key + '_run');
  await page.waitForFunction(() => (window.lastOutput || '').length > 0, null, { timeout: 20000 });
  outputs[key] = await page.evaluate(() => window.lastOutput);
  await page.evaluate(() => { window.lastOutput = ''; });
  await glideTo(page, '#out', 600); await sleep(3500);
  mark(key + '_done');
}
await ctx.close(); await browser.close();
fs.writeFileSync('marks.json', JSON.stringify(marks, null, 2));
fs.writeFileSync('outputs.json', JSON.stringify(outputs, null, 2));
