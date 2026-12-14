// Batch-render art/*.svg -> art/*.png with local Chromium. node render_art.cjs [scale] [names...]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { pathToFileURL } = require('url');
(async () => {
  const scale = Number(process.argv[2] || 1.5);
  let names = process.argv.slice(3);
  if (!names.length) names = fs.readdirSync('art').filter(f => f.endsWith('.svg')).map(f => f.slice(0, -4));
  const font = n => pathToFileURL(path.resolve(__dirname, '../../fonts/Anton-Regular.ttf')).href;
  const browser = await chromium.launch();
  for (const n of names) {
    const svg = fs.readFileSync(`art/${n}.svg`, 'utf8');
    const m = svg.match(/width="(\d+)" height="(\d+)"/);
    const w = +m[1], h = +m[2];
    const s = n === 'hall' ? 1 : scale;
    const F = (fam, file) => `@font-face{font-family:'${fam}';src:url('${pathToFileURL(path.resolve(__dirname, '../../fonts', file)).href}')}`;
    const html = `<!doctype html><html><head><style>${F('Anton','Anton-Regular.ttf')}${F('Caveat','Caveat.ttf')}${F('Special Elite','SpecialElite.ttf')}${F('Fraktur','Unifraktur.ttf')}
html,body{margin:0;background:transparent}svg{display:block}</style></head><body>${svg}</body></html>`;
    const hp = path.resolve(`art/.${n}.html`); fs.writeFileSync(hp, html);
    const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: s });
    await page.goto(pathToFileURL(hp).href, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    const t0 = Date.now();
    await page.screenshot({ path: `art/${n}.png`, omitBackground: true, clip: { x: 0, y: 0, width: w, height: h } });
    console.log(n, w + 'x' + h, '@' + s, (Date.now() - t0) + 'ms');
    await page.close(); fs.unlinkSync(hp);
  }
  await browser.close();
})();
