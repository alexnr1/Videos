// node render_frames.cjs worker nworkers [fps] [t0] [t1]  -> frames/f%05d.jpg
const { chromium } = require('playwright');
const path = require('path'), { pathToFileURL } = require('url');
(async () => {
  const [w, n] = [Number(process.argv[2]), Number(process.argv[3])];
  const fps = Number(process.argv[4] || 30), T0 = Number(process.argv[5] || 0), T1 = Number(process.argv[6] || 60);
  const browser = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto(pathToFileURL(path.resolve('index.html')).href, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(() => Promise.all([...document.images].map(i => i.decode().catch(() => 0))));
  const f0 = Math.round(T0 * fps), f1 = Math.round(T1 * fps);
  const t = Date.now();
  for (let f = f0 + w; f < f1; f += n) {
    await page.evaluate(tt => { setTime(tt); return new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); }, f / fps);
    await page.screenshot({ path: `frames/f${String(f).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 92 });
  }
  console.log('worker', w, 'done', ((Date.now() - t) / 1000).toFixed(1) + 's');
  await browser.close();
})();
