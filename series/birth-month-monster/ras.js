// rasterise layers/<name>.html -> layers/<name>.png   usage: node ras.js name[:scale] ...
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch();
  for (const arg of process.argv.slice(2)) { const [n, sc] = arg.split(':');
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: +(sc || 1) });
    await p.goto('file://' + __dirname + '/layers/' + n + '.html'); await p.waitForTimeout(300);
    await p.screenshot({ path: __dirname + '/layers/' + n + '.png', omitBackground: true }); await p.close(); console.log('ok', n); }
  await b.close(); })();
