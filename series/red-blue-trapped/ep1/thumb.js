const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 960, height: 540 } });
  await pg.goto('file://' + process.argv[2] + '?t=0');
  await pg.evaluate(() => { cv.width = 1920; cv.height = 1080; SC = 2; window.NOCAP = 1; window.CAMO = [455, G + 80, 1.22]; window.__frame(96.0); });
  const url = await pg.evaluate(() => cv.toDataURL('image/png')); require('fs').writeFileSync(process.argv[3], Buffer.from(url.slice(22), 'base64')); await b.close(); })();
