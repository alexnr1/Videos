const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 960, height: 540 } });
  const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.goto('file://' + __dirname + '/earth.html?t=0');
  const url = await pg.evaluate(() => { cv.width = 1280; cv.height = 720; SC = 1280 / 960; ctx.setTransform(SC, 0, 0, SC, 0, 0);
    const t = 3.3; space(t);
    glowC(250, 300, 380, '255,40,40', 0.35);
    drawGlobe(240, 300, 185, 2.1, { tilt: -0.2 });
    // a red brake ring with motion arcs
    ctx.strokeStyle = 'rgba(255,255,255,.55)'; ctx.lineWidth = 7; ctx.lineCap = 'round'; for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.arc(240, 300, 210 + i * 18, -2.6 + i * 0.2, -1.6 + i * 0.1); ctx.stroke(); }
    // Red flying off the planet
    ctx.save(); windLines(0.4, 0.9, 40, 3000, '255,255,255'); ctx.restore();
    const p = standPose(0, 1, { face: 'shock', lean: 0.9 }); p.feet = [[-34, G - 26], [-12, G - 6]]; p.hands = [Hrel(p, -50, -50), Hrel(p, -36, -60)];
    ctx.save(); ctx.translate(440, 250); ctx.rotate(0.25); RED(0, 0, 1.05, p, 1); ctx.restore();
    ctx.save(); ctx.translate(30, 62); ctx.rotate(-0.06); ctx.fillStyle = '#e8202a'; roundRect(-10, -36, 300, 72, 14); ctx.fill(); ctx.strokeStyle = '#fff'; ctx.lineWidth = 5; ctx.stroke(); txt('1,670 KM/H', 140, 2, 52, '#fff', 'center', 0); ctx.restore();
    txt('EARTH', 755, 240, 94, '#fff', 'center', 14); txt('STOPS', 755, 334, 94, '#ffcf33', 'center', 14); txt('FOR 1 SECOND', 755, 418, 46, '#fff', 'center', 10);
    vignette(0.5); return cv.toDataURL('image/jpeg', 0.92); });
  fs.writeFileSync(__dirname + '/earth-stops-spinning-thumb.jpg', Buffer.from(url.split(',')[1], 'base64')); console.log(errs.length ? errs : 'ok'); await b.close(); })();
