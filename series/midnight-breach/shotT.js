// transparent screenshots of every layers/*.html -> layers/*.png
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const dir = process.argv[2], names = process.argv.slice(3);
  for (const n of names) {
    await p.goto('file://' + dir + '/' + n + '.html'); await p.evaluate(() => { document.body.style.background = 'transparent'; return document.fonts.ready; }); await p.waitForTimeout(150);
    await p.screenshot({ path: dir + '/' + n + '.png', omitBackground: true }); }
  await b.close(); })();
