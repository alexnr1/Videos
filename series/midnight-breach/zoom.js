// high-res crops of the approved cell scene: node zoom.js <html> <out.png> x y w h   (output 1080x1920)
const { chromium } = require('playwright');
(async () => { const [, , html, out, x, y, w, h] = process.argv; const s = 1080 / +w;
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: s });
  await p.goto('file://' + html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: out, clip: { x: +x, y: +y, width: +w, height: +h } }); await b.close(); })();
