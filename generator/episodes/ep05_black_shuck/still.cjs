// node still.cjs out.jpg img tx ty scale [captionHTML] [header 0/1] [imgWidth]
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), { pathToFileURL } = require('url');
(async () => {
  const [out, img, tx, ty, sc, cap = '', header = '0', iw = '1080'] = process.argv.slice(2);
  const html = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="look.css"></head><body><div id="stage">
<div id="content"><img src="${img}" style="position:absolute;left:0;top:0;width:${iw}px;height:1920px;transform-origin:0 0;transform:translate(${tx}px,${ty}px) scale(${sc})">
${header === '1' ? '<div id="header"><div class="plq"><div class="t">LIGHTS <span>OUT</span></div><div class="s">FILES</div></div></div>' : ''}
${cap ? `<div id="cap">${cap}</div>` : ''}</div>
<div class="warm"></div><div class="lift"></div><div class="vig2"></div>
<img class="grain" src="art/grain/g2.png"><img class="dust" src="art/dust/d6.png"></div></body></html>`;
  fs.writeFileSync('.still.html', html);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto(pathToFileURL(path.resolve('.still.html')).href); await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(150);
  await p.screenshot({ path: out, type: 'jpeg', quality: 92 }); await b.close();
})();
