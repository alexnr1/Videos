const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 960, height: 540 } }); const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.goto('file://' + process.argv[2] + '?t=0');
  const url = await pg.evaluate(() => { cv.width = 1280; cv.height = 720; SC = 1280 / 960; window.__frame(5); buildRoman(); const t = 40;
    ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.save(); ctx.translate(560, 280); ctx.scale(1.08, 1.08); ctx.translate(-560, -280); bayView(t, 'night', { lights: 1, boats: 2, mx: 880, my: 70 }); ctx.restore(); pgrade('night');
    const g = ctx.createLinearGradient(0, 0, 620, 0); g.addColorStop(0, 'rgba(0,4,16,.75)'); g.addColorStop(1, 'rgba(0,4,16,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, 620, H);
    stxt('FALL ASLEEP IN', 60, 104, 30, '#f0d79a', 'left', 8, 1, 400); stxt('POMPEII', 52, 184, 112, '#fbf0d8', 'left', 14); ctx.fillStyle = 'rgba(232,196,120,.9)'; ctx.fillRect(60, 250, 300, 3);
    stxt('one calm day · 79 AD', 60, 286, 30, '#e8dcc0', 'left', 3, 1, 400); vignette(0.45); return cv.toDataURL('image/jpeg', 0.92); });
  fs.writeFileSync(process.argv[3], Buffer.from(url.split(',')[1], 'base64')); console.log('errors:', errs.length ? errs : 'none'); await b.close(); })();
