// usage: node cont.js <prev.html> <prevFreezeT> <next.html> <outdir>
// writes prev.png (previous part's freeze frame, sepia like its end card) and next.png (new part at t=0), then compare them
const { chromium } = require('playwright');
const [, , A, TA, B, OUT] = process.argv;
(async () => { const b = await chromium.launch(); const errs = [];
  const shot = async (file, fn, arg, out) => { const pg = await b.newPage({ viewport: { width: 540, height: 960 } }); pg.on('pageerror', e => errs.push(file + ': ' + e.message));
    await pg.goto('file://' + file + '?t=0'); await pg.evaluate(fn, arg); await pg.locator('canvas').screenshot({ path: out }); await pg.close(); };
  await shot(A, t => { window.__frame(t); ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.save(); ctx.globalCompositeOperation = 'saturation'; ctx.fillStyle = 'hsl(0,0%,50%)'; ctx.fillRect(0, 0, W, H);
    ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = '#f0cf98'; ctx.fillRect(0, 0, W, H); ctx.restore(); }, Number(TA), OUT + '/prev.png');
  await shot(B, () => window.__frame(0), 0, OUT + '/next.png');
  console.log('errors:', errs.length ? errs : 'none'); await b.close(); })();
