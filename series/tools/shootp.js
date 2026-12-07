const { chromium } = require('playwright');
const [, , file, list, prefix] = process.argv;
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 540, height: 960 } });
  const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.goto('file://' + file + '?t=0');
  for (const t of list.split(',').map(Number)) { await pg.evaluate(t => window.__frame(t), t); await pg.locator('canvas').screenshot({ path: `${prefix}_${t.toFixed(2).padStart(6, '0')}.png` }); }
  console.log('errors:', errs.length ? errs : 'none'); await b.close(); })();
