const { chromium } = require('playwright');
const [, , file, list, pre] = process.argv;
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 540, height: 960 } }); const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.goto('file://' + file + '?t=0'); await pg.evaluate(() => { cv.width = 1080; cv.height = 1920; SC = 1; });
  for (const t of list.split(',').map(Number)) { const url = await pg.evaluate(t => { window.__frame(t); return cv.toDataURL('image/jpeg', 0.9); }, t);
    require('fs').writeFileSync(pre + '_' + t.toFixed(2) + '.jpg', Buffer.from(url.split(',')[1], 'base64')); }
  console.log('errors:', errs.length ? errs : 'none'); await b.close(); })();
