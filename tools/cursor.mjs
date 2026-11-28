// Visible cursor + click ripple for Playwright screen recordings, plus smooth mouse helpers.
export const CURSOR_JS = `
(() => { if (window.__cur) return; window.__cur = 1;
  const add = () => {
    const c = document.createElement('div'); c.id='__cursor';
    c.style.cssText='position:fixed;left:0;top:0;width:26px;height:26px;z-index:2147483647;pointer-events:none;transition:transform .05s;'+
      'background:url("data:image/svg+xml;utf8,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22><path d=%22M3 2l7 19 2.5-7.5L20 11z%22 fill=%22white%22 stroke=%22black%22 stroke-width=%221.5%22/></svg>") no-repeat;filter:drop-shadow(0 2px 4px rgba(0,0,0,.5))';
    document.documentElement.appendChild(c);
    addEventListener('mousemove', e => { c.style.transform = 'translate(' + e.clientX + 'px,' + e.clientY + 'px)'; }, true);
    addEventListener('mousedown', e => { const r = document.createElement('div');
      r.style.cssText='position:fixed;z-index:2147483646;pointer-events:none;border-radius:50%;border:4px solid #22c55e;width:16px;height:16px;'+
        'left:'+(e.clientX-8)+'px;top:'+(e.clientY-8)+'px;transition:all .5s ease-out;opacity:1';
      document.documentElement.appendChild(r); requestAnimationFrame(() => { r.style.transform='scale(4)'; r.style.opacity='0'; });
      setTimeout(() => r.remove(), 600); }, true);
  };
  document.readyState === 'loading' ? addEventListener('DOMContentLoaded', add) : add();
})();`;

export async function glideClick(page, selector, ms = 700) {
  const b = await page.locator(selector).boundingBox();
  const x = b.x + b.width / 2, y = b.y + b.height / 2;
  await page.mouse.move(x, y, { steps: Math.max(10, Math.round(ms / 16)) });
  await page.waitForTimeout(250); await page.mouse.down(); await page.waitForTimeout(80); await page.mouse.up();
}
export async function glideTo(page, selector, ms = 700) {
  const b = await page.locator(selector).boundingBox();
  await page.mouse.move(b.x + b.width / 2, b.y + b.height / 2, { steps: Math.max(10, Math.round(ms / 16)) });
}
