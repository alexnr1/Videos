const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 960, height: 540 } });
  await pg.goto('file://' + __dirname + '/earth.html?t=0');
  const url = await pg.evaluate(() => { cv.width = 1080; cv.height = 1920; SC = 2; ctx.setTransform(2, 0, 0, 2, 0, 0); const W2 = 540, H2 = 960;
    const g = ctx.createLinearGradient(0, 0, 0, H2); g.addColorStop(0, '#16224a'); g.addColorStop(1, '#03050d'); ctx.fillStyle = g; ctx.fillRect(0, 0, W2, H2);
    for (let i = 0; i < 160; i++) { ctx.fillStyle = `rgba(220,230,255,${0.2 + 0.6 * hash(i + 9)})`; blob(hash(i) * W2, hash(i + 3) * H2, 0.6 + 1.4 * hash(i + 11)); }
    ctx.fillStyle = 'rgba(200,20,30,.95)'; roundRect(W2 / 2 - 200, 120, 400, 52, 26); ctx.fill(); ctx.strokeStyle = '#fff'; ctx.lineWidth = 3; ctx.stroke(); txt('⚠ EARTH STOPS IN 1 SECOND', W2 / 2, 147, 24, '#fff', 'center', 0);
    txt('WHAT IF EARTH', W2 / 2, 222, 44, '#fff', 'center', 9); txt('STOPPED SPINNING?', W2 / 2, 272, 44, '#ffcf33', 'center', 9);
    ctx.clearRect(0, 328, W2, 304);   // the 16:9 window (540x304 at y 328)
    txt('FULL VIDEO 👇', W2 / 2, 850, 40, '#fff', 'center', 9); txt('what happens next...', W2 / 2, 896, 26, '#c8d4ff', 'center', 7, 800);
    return cv.toDataURL('image/png'); });
  fs.writeFileSync(__dirname + '/short_bg.png', Buffer.from(url.split(',')[1], 'base64')); await b.close(); })();
