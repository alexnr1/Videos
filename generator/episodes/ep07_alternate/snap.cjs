// node snap.cjs out_prefix t1 t2 ...
const { chromium } = require('playwright'); const path = require('path'), { pathToFileURL } = require('url');
(async () => {
  const [pre, ...ts] = process.argv.slice(2);
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto(pathToFileURL(path.resolve('index.html')).href, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  for (const t of ts) {
    await p.evaluate(tt => { setTime(tt); return Promise.all([...document.images].map(i => i.decode().catch(() => 0))); }, +t);
    await p.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))));
    await p.screenshot({ path: `${pre}_${t}.jpg`, type: 'jpeg', quality: 92 });
  }
  await b.close();
})();
