// node render_svg.cjs in.svg out.png  -- render an SVG with local Chromium (fonts from ../fonts)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const [inp, out] = process.argv.slice(2), svg = fs.readFileSync(inp, 'utf8');
  const m = svg.match(/width="(\d+)" height="(\d+)"/), [w, h] = [+m[1], +m[2]];
  const fonts = path.resolve(__dirname, '../fonts');
  const css = `@font-face{font-family:Anton;src:url(file://${fonts}/Anton-Regular.ttf)}@font-face{font-family:Caveat;src:url(file://${fonts}/Caveat.ttf)}@font-face{font-family:'Special Elite';src:url(file://${fonts}/SpecialElite.ttf)}`;
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: w, height: h } });
  const tmp = path.resolve(path.dirname(out), '_render.html');
  fs.writeFileSync(tmp, `<html><style>${css}body{margin:0}</style><body>${svg}</body></html>`);
  await p.goto('file://' + tmp); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: out }); fs.unlinkSync(tmp); await b.close();
})();
