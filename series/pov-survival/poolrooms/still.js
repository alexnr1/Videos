// node still.js <outdir> t1 t2 ...   -> <outdir>/s_<t>.png
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('file://' + __dirname + '/' + (process.env.PAGE || 'ep.html')); await p.waitForFunction(() => window.READY === true, null, { timeout: 120000 });
  for (const t of process.argv.slice(3).map(Number)) { const t0 = Date.now(); await p.evaluate(t => window.__frame(t), t); await p.screenshot({ path: `${process.argv[2]}/s_${t.toFixed(2)}.png` }); console.log(t, Date.now() - t0, 'ms'); }
  console.log('errors:', errs.length ? errs : 'none'); await b.close(); })();
