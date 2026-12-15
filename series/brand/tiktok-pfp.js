const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 540, height: 960 } });
  const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.goto('file://' + __dirname + '/door.html?t=0');
  const url = await pg.evaluate(() => { cv.width = 1080; cv.height = 1080; SC = 2; ctx.setTransform(2, 0, 0, 2, 0, 0); const t = 1.3;
    const g = ctx.createRadialGradient(270, 300, 20, 270, 270, 420); g.addColorStop(0, '#3a1220'); g.addColorStop(0.45, '#141a33'); g.addColorStop(1, '#04060c'); ctx.fillStyle = g; ctx.fillRect(0, 0, 540, 540);
    for (let i = 0; i < 18; i++) { const a = i / 18 * 2 * Math.PI; ctx.fillStyle = i % 2 ? 'rgba(255,60,70,.07)' : 'rgba(0,0,0,0)'; ctx.beginPath(); ctx.moveTo(270, 330); ctx.arc(270, 330, 520, a, a + Math.PI / 18); ctx.closePath(); ctx.fill(); }
    const p = standPose(0, 1, { face: 'fear' }); p.hands = [Hrel(p, 34, -38), Hrel(p, 30, -30)]; RED(262, 935, 3.3, p, t); const hx = (p.hands[0][0] + p.hands[1][0]) / 2, hy = (p.hands[0][1] + p.hands[1][1]) / 2; window._h = [hx, hy];
    const TX = 392, TY = 262; ctx.save(); ctx.translate(372, 290); ctx.rotate(0.95); ctx.fillStyle = '#3a3f55'; ctx.strokeStyle = '#0a0c14'; ctx.lineWidth = 4; ctx.beginPath(); ctx.rect(-14, -40, 28, 64); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#fff3c0'; ctx.beginPath(); ctx.rect(-17, -50, 34, 12); ctx.fill(); ctx.stroke(); ctx.restore();
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; const gr = ctx.createLinearGradient(TX, TY, 540, 120); gr.addColorStop(0, 'rgba(255,240,190,.5)'); gr.addColorStop(1, 'rgba(255,240,190,0)'); ctx.fillStyle = gr; ctx.beginPath(); ctx.moveTo(TX, TY); ctx.lineTo(560, -40); ctx.lineTo(560, 200); ctx.closePath(); ctx.fill(); ctx.restore();
    txt('?', 150, 150, 140, '#ffcf33', 16);
    const v = ctx.createRadialGradient(270, 270, 200, 270, 270, 390); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.55)'); ctx.fillStyle = v; ctx.fillRect(0, 0, 540, 540);
    return cv.toDataURL('image/png'); });
  fs.writeFileSync(__dirname + '/tiktok-pfp.png', Buffer.from(url.split(',')[1], 'base64')); console.log(errs.length ? errs : 'ok'); await b.close(); })();
