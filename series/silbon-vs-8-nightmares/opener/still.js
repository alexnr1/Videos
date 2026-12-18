const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + __dirname + '/reel.html'); await p.waitForFunction(() => window.READY === true);
  for (const t of process.argv.slice(2).map(Number)) { await p.evaluate(t => __frame(t), t); await p.screenshot({ path: `${__dirname}/st_${t.toFixed(2)}.png` }); }
  console.log('errors:', errs.length ? errs : 'none'); await b.close(); })();
