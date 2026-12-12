const { chromium } = require('playwright'); const fs = require('fs');
const src = fs.readFileSync(__dirname + '/record16.js', 'utf8');
const audioPart = src.slice(src.indexOf('const wavB64'), src.indexOf("console.log('audio done')"));
const [, , HTML, OUT] = process.argv;
(async () => { const b = await chromium.launch(); const pg = await b.newPage(); await pg.goto('file://' + HTML + '?t=0');
  await eval('(async () => {' + audioPart + '})()'); console.log('audio only done'); await b.close(); })();
