const { chromium } = require('playwright'); const fs = require('fs');
const S = JSON.parse(fs.readFileSync(__dirname + '/shorts.json'));
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 960, height: 540 } });
  await pg.goto('file://' + __dirname + '/blackout2.html?t=0'); await pg.waitForTimeout(300);
  for (const s of S) {
    const url = await pg.evaluate((s) => { cv.width = 1080; cv.height = 1920; ctx.setTransform(2, 0, 0, 2, 0, 0); const W2 = 540, H2 = 960;
      const g = ctx.createLinearGradient(0, 0, 0, H2); g.addColorStop(0, '#131c3a'); g.addColorStop(0.5, '#070b18'); g.addColorStop(1, '#020308'); ctx.fillStyle = g; ctx.fillRect(0, 0, W2, H2);
      const r = ctx.createRadialGradient(W2 / 2, 120, 10, W2 / 2, 120, 320); r.addColorStop(0, 'rgba(210,30,40,.28)'); r.addColorStop(1, 'rgba(210,30,40,0)'); ctx.fillStyle = r; ctx.fillRect(0, 0, W2, 400);
      for (let i = 0; i < 110; i++) { ctx.fillStyle = `rgba(220,230,255,${0.15 + 0.5 * hash(i + 9)})`; blob(hash(i) * W2, hash(i + 3) * 300, 0.5 + 1.2 * hash(i + 11)); }
      ctx.fillStyle = '#05070f'; ctx.strokeStyle = '#000'; ctx.lineWidth = 3;   // dead skyline above the window
      for (let x = 0, i = 0; x < W2; i++) { const w = 30 + 40 * hash(i + 40), h = 40 + 70 * hash(i + 60); ctx.fillRect(x, 328 - h, w + 1, h); x += w; }
      ctx.fillStyle = 'rgba(200,20,30,.95)'; roundRect(W2 / 2 - 190, 110, 380, 50, 25); ctx.fill(); ctx.strokeStyle = '#fff'; ctx.lineWidth = 3; ctx.stroke(); txt(s.chip, W2 / 2, 136, 21, '#fff', 'center', 0);
      txt(s.t1, W2 / 2, 206, 44, '#fff', 'center', 9); txt(s.t2, W2 / 2, 258, 44, '#ffcf33', 'center', 9);
      ctx.clearRect(0, 328, W2, 304);
      txt('FULL EPISODE ON YOUTUBE', W2 / 2, 852, 34, '#fff', 'center', 9); txt('"The Blackout" · Day 2 👇', W2 / 2, 896, 24, '#c8d4ff', 'center', 7, 800);
      return cv.toDataURL('image/png'); }, s);
    fs.writeFileSync(`${__dirname}/short${s.n}_bg.png`, Buffer.from(url.split(',')[1], 'base64')); }
  await b.close(); })();
