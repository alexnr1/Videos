const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 960, height: 540 } });
  const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.goto('file://' + __dirname + '/blackout.html?t=0');
  const url = await pg.evaluate(() => { cv.width = 1280; cv.height = 720; SC = 1280 / 960; ctx.setTransform(SC, 0, 0, SC, 0, 0); const t = 3.3;
    // left: you, alone in the dark with a torch; right: the city with every light off
    ctx.fillStyle = '#04060c'; ctx.fillRect(0, 0, W, H); stars(t, 120, 0.8);
    for (let i = 0; i < 12; i++) { const bx = i * 84 - 10, bh = 160 + 200 * hash(i + 60); rect(bx, H - bh, 76, bh, '#0a0e1c', 2); for (let r = 0; r < bh / 26 - 1; r++) for (let c = 0; c < 3; c++) { ctx.fillStyle = 'rgba(30,34,50,.9)'; ctx.fillRect(bx + 10 + c * 22, H - bh + 12 + r * 26, 10, 12); } }
    const p = holdTorch(0, 1, 'fear'); YOU(250, 540, 1.6, p, t); torch(250 + 66, 540 - 178, -0.3, 1.6);
    darkness(0.78, [{ at: [330, 355], cone: 1, ang: -0.3, len: 700, sp: 0.2 }, { at: [250, 380], r: 170, k: 0.7 }]);
    ctx.save(); ctx.translate(670, 150); ctx.rotate(-0.04); ctx.fillStyle = '#e8202a'; roundRect(-160, -34, 320, 68, 14); ctx.fill(); ctx.strokeStyle = '#fff'; ctx.lineWidth = 5; ctx.stroke(); txt('POWER: OFF', 0, 3, 46, '#fff', 'center', 0); ctx.restore();
    txt('SURVIVE', 670, 285, 96, '#fff', 'center', 14); txt('24 HOURS', 670, 385, 96, '#ffcf33', 'center', 14); txt('NO POWER. ANYWHERE.', 670, 465, 34, '#fff', 'center', 9);
    vignette(0.5); return cv.toDataURL('image/jpeg', 0.92); });
  fs.writeFileSync(__dirname + '/the-blackout-ep1-thumb.jpg', Buffer.from(url.split(',')[1], 'base64')); console.log(errs.length ? errs : 'ok'); await b.close(); })();
