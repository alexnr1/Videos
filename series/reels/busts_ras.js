const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 320, height: 320 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + __dirname + '/layers/busts.html'); await p.waitForTimeout(300);
  for (const id of await p.$$eval('svg[id^=b_]', es => es.map(e => e.id))) { const e = await p.$('#' + id); await e.screenshot({ path: __dirname + '/layers/p_' + id.slice(2) + '.png', omitBackground: true }); }
  console.log('done', errs); await b.close(); })();
