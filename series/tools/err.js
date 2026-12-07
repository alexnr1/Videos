// usage: node err.js <page.html>   prints page errors (use when __frame is not a function)
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const pg = await b.newPage();
  pg.on('pageerror', e => console.log('ERR', e.message, e.stack.split('\n').slice(0, 3).join(' | ')));
  await pg.goto('file://' + process.argv[2] + '?t=0'); await pg.waitForTimeout(300); console.log('checked'); await b.close(); })();
