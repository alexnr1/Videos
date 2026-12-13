const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + __dirname + '/hook.html'); await p.waitForFunction(() => window.READY === true, null, { timeout: 120000 });
  for (const t of process.argv.slice(3).map(Number)) { await p.evaluate(t => window.__frame(t), t); await p.screenshot({ path: `${process.argv[2]}/h_${t.toFixed(2)}.png` }); }
  console.log('errors:', errs.length ? errs : 'none'); await b.close(); })();
