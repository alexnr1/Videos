// node stills.js page.html out_prefix t1,t2,...  -> 1080x1920 PNGs straight from the canvas
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const [, , html, pre, ts] = process.argv; const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 540, height: 960 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); await p.goto('file://' + html);
  await p.waitForFunction(() => window.READY === true, null, { timeout: 60000 }); await p.evaluate(() => { cv.width = 1080; cv.height = 1920; });
  for (const t of ts.split(',')) { const u = await p.evaluate(t => { window.__frame(+t); return cv.toDataURL('image/png'); }, t); fs.writeFileSync(`${pre}_${t}.png`, Buffer.from(u.slice(22), 'base64')); }
  console.log('errors:', errs.length ? errs : 'none'); await b.close(); })();
