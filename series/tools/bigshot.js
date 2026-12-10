const { chromium } = require('playwright');
const [, , file, list, prefix] = process.argv;
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 540, height: 960 } });
  const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.goto('file://' + file + '?t=0'); await pg.evaluate(() => { cv.width = 540; cv.height = 960; SC = 1; });
  for (const t of list.split(',').map(Number)) { const u = await pg.evaluate(t => { window.__frame(t); return cv.toDataURL('image/png'); }, t);
    require('fs').writeFileSync(`${prefix}_${t.toFixed(2).padStart(6, '0')}.png`, Buffer.from(u.slice(22), 'base64')); }
  console.log('errors:', errs.length ? errs : 'none'); await b.close(); })();
