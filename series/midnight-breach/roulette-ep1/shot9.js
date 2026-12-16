const { chromium } = require('playwright'); const fs = require('fs');
const [, , HTML, OUT, ...TS] = process.argv;
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 540, height: 960 } });
  const errs = []; pg.on('pageerror', e => errs.push(e.message)); pg.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await pg.goto('file://' + HTML + '?t=0'); await pg.evaluate(async () => { await document.fonts.load('40px Anton'); cv.width = 1080; cv.height = 1920; SC = 2; });
  for (const s of TS) { const [name, expr] = s.split('='); const url = await pg.evaluate(e => { const t = eval(e); window.__frame(t); return cv.toDataURL('image/png'); }, expr);
    fs.writeFileSync(OUT + '/' + name + '.png', Buffer.from(url.split(',')[1], 'base64')); }
  console.log('errors:', errs.length ? errs : 'none'); await b.close(); })();
