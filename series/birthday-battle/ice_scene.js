
// ----------------------------------------------- scenery (a frozen mountain at night)
const quad = (pts, fill, stroke, lw = 2) => { ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.closePath(); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.stroke(); } };
const floorQuad = (x0, x1, z0, z1, fill, stroke, lw) => quad([[SX(x0, z0), SY(z0)], [SX(x1, z0), SY(z0)], [SX(x1, z1), SY(z1)], [SX(x0, z1), SY(z1)]], fill, stroke, lw);
const GLOW = t => 0.5 + 0.5 * Math.sin(t * 2.2);
const OLc = '#0a1020';
function nightSky(a, b, t, aur = 1) {
  const g = ctx.createLinearGradient(0, -220, 0, FB); g.addColorStop(0, '#040818'); g.addColorStop(0.6, '#0d1d40'); g.addColorStop(1, '#1d3a66'); ctx.fillStyle = g; ctx.fillRect(a, -220, b - a, FB + 220);
  for (let i = 0; i < 70; i++) { const x = ((hash(i + 3) * 1400 - camX * 0.05) % 1400 + 1400) % 1400 - 200, y = -200 + hash(i + 4) * 560; if (x < a || x > b) continue; ctx.fillStyle = `rgba(235,240,255,${0.35 + 0.5 * hash(i + 5) * (0.6 + 0.4 * Math.sin(t * 2 + i))})`; blob(x, y, 0.8 + 1.3 * hash(i + 6) ** 3); }
  if (aur) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let k = 0; k < 3; k++) { ctx.beginPath(); for (let x = a - 20; x <= b + 20; x += 16) { const wx = x + camX * 0.08, y = 40 + k * 46 + 34 * Math.sin(wx * 0.006 + t * 0.5 + k) + 16 * Math.sin(wx * 0.017 - t * 0.8); x === a - 20 ? ctx.moveTo(x, y) : ctx.lineTo(x, y); }
      const g2 = ctx.createLinearGradient(0, 0, 0, 260); g2.addColorStop(0, 'rgba(80,255,170,0)'); g2.addColorStop(0.5, `rgba(80,255,170,${0.16 * aur})`); g2.addColorStop(1, 'rgba(120,120,255,0)'); ctx.strokeStyle = g2; ctx.lineWidth = 60; ctx.stroke(); } ctx.restore(); }
}
function peaks(a, b, y, col, par, amp, seed) { ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(a - 40, FB); for (let x = a - 40; x <= b + 40; x += 20) { const wx = (x + camX * par) / 160, i = Math.floor(wx), f = wx - i, h0 = amp * (0.4 + 0.6 * hash(i + seed)), h1 = amp * (0.4 + 0.6 * hash(i + 1 + seed)), tri = 1 - Math.abs(f - 0.5) * 2; ctx.lineTo(x, y - lerp(h0, h1, f) * (0.5 + 0.5 * tri)); } ctx.lineTo(b + 40, FB); ctx.closePath(); ctx.fill(); }
function snowPine(sx, base, s, t) { ctx.save(); ctx.translate(sx, base); ctx.scale(s, s); ctx.fillStyle = '#3a2618'; ctx.fillRect(-6, -30, 12, 30);
  for (let k = 0; k < 4; k++) { const y = -30 - k * 38, w = 62 - k * 13; ctx.beginPath(); ctx.moveTo(-w, y); ctx.lineTo(0, y - 64); ctx.lineTo(w, y); ctx.closePath(); ctx.fillStyle = '#123a32'; ctx.fill(); ctx.strokeStyle = OLc; ctx.lineWidth = 2.5; ctx.stroke();
    ctx.fillStyle = '#e8f2ff'; ctx.beginPath(); ctx.moveTo(-w * 0.9, y - 2); ctx.quadraticCurveTo(-w * 0.4, y - 14, 0, y - 60); ctx.quadraticCurveTo(w * 0.3, y - 18, w * 0.9, y - 2); ctx.quadraticCurveTo(0, y - 12, -w * 0.9, y - 2); ctx.fill(); } ctx.restore(); }
function snowFloor(a, b, t, c1, c2, sheen = 0.1) {
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB, b - a, H + 200 - FB); ctx.clip(); const g = ctx.createLinearGradient(0, FB, 0, H); g.addColorStop(0, c1); g.addColorStop(1, c2); ctx.fillStyle = g; ctx.fillRect(a, FB, b - a, H + 200 - FB);
  for (let i = 0; i < 40; i++) { const x = Math.floor((camX - 300) / 60) * 60 + (i % 20) * 60 + 30 * hash(i), z = 2 * hash(i + Math.floor(camX / 60 + i / 20) * 7); const sx = SX(x, z); if (sx < a - 30 || sx > b + 30) continue; ctx.fillStyle = `rgba(255,255,255,${sheen})`; ctx.beginPath(); ctx.ellipse(sx, SY(z), 26, 4, 0, 0, 2 * PI); ctx.fill(); }
  ctx.fillStyle = 'rgba(255,255,255,.7)'; for (let i = 0; i < 30; i++) { const x = Math.floor((camX - 300) / 40) * 40 + i * 40, z = 2 * hash(x / 40 + 9), sx = SX(x, z); if (sx < a || sx > b) continue; if (Math.sin(t * 3 + x) > 0.6) blob(sx, SY(z), 1.4); }   // glitter
  ctx.restore(); }
function crystal(sx, base, s, t, n) { ctx.save(); ctx.translate(sx, base); ctx.scale(s, s); const gl = GLOW(t + n);
  const g = ctx.createRadialGradient(0, -60, 10, 0, -60, 160); g.addColorStop(0, `rgba(110,220,255,${0.25 + 0.2 * gl})`); g.addColorStop(1, 'rgba(110,220,255,0)'); ctx.fillStyle = g; ctx.fillRect(-160, -220, 320, 260);
  for (const [dx, h, w, an] of [[-26, 110, 20, -0.25], [0, 160, 26, 0], [24, 90, 18, 0.3], [44, 60, 14, 0.5]]) { ctx.save(); ctx.translate(dx, 0); ctx.rotate(an); ctx.beginPath(); ctx.moveTo(-w, 0); ctx.lineTo(-w, -h + w); ctx.lineTo(0, -h); ctx.lineTo(w, -h + w); ctx.lineTo(w, 0); ctx.closePath(); ctx.fillStyle = `rgba(${140 + 40 * gl | 0},220,255,.85)`; ctx.fill(); ctx.strokeStyle = '#1a4a7a'; ctx.lineWidth = 2.5; ctx.stroke(); ctx.fillStyle = 'rgba(255,255,255,.45)'; ctx.beginPath(); ctx.moveTo(-w * 0.6, -6); ctx.lineTo(-w * 0.6, -h + w + 4); ctx.lineTo(-2, -h + 6); ctx.lineTo(-2, -6); ctx.fill(); ctx.restore(); } ctx.restore(); }
function iceWall(a, b, top, col1, col2) { const g = ctx.createLinearGradient(0, top, 0, FB); g.addColorStop(0, col1); g.addColorStop(1, col2); ctx.fillStyle = g; ctx.fillRect(a, top, b - a, FB - top);
  for (let x = Math.floor((camX - 200) / 90) * 90; x < camX + 760; x += 90) { const sx = x - camX; if (sx < a - 100 || sx > b + 100) continue; const h = hash(x / 90 + 11); ctx.fillStyle = `rgba(200,240,255,${0.06 + 0.08 * h})`; ctx.beginPath(); ctx.moveTo(sx, top); ctx.lineTo(sx + 60 + 40 * h, top + 120 + 200 * h); ctx.lineTo(sx + 20, FB); ctx.lineTo(sx - 30, FB - 100 * h); ctx.closePath(); ctx.fill(); ctx.strokeStyle = 'rgba(220,250,255,.25)'; ctx.lineWidth = 1.5; ctx.stroke(); } }
function icicleShape(sx, y, L, w = 9, col = '#cfeeff') { ctx.beginPath(); ctx.moveTo(sx - w, y); ctx.lineTo(sx + w, y); ctx.lineTo(sx + 1, y + L); ctx.closePath(); ctx.fillStyle = col; ctx.fill(); ctx.strokeStyle = '#2a5a8a'; ctx.lineWidth = 2; ctx.stroke(); ctx.fillStyle = 'rgba(255,255,255,.6)'; ctx.beginPath(); ctx.moveTo(sx - w * 0.5, y + 2); ctx.lineTo(sx - 1, y + 2); ctx.lineTo(sx, y + L * 0.7); ctx.fill(); }
function ceilIce(a, b, t, y0 = 150, skip = null) { ctx.fillStyle = '#16305a'; ctx.fillRect(a, -220, b - a, y0 + 220); ctx.fillStyle = '#244a80'; ctx.fillRect(a, y0 - 22, b - a, 22); ctx.fillStyle = 'rgba(220,245,255,.5)'; ctx.fillRect(a, y0 - 22, b - a, 4);
  for (let x = Math.floor((camX - 100) / 23) * 23; x < camX + 700; x += 23) { if (skip && skip.has(x)) continue; const sx = x - camX; if (sx < a - 20 || sx > b + 20) continue; icicleShape(sx, y0 - 2, 14 + 46 * hash(x / 23 + 4) ** 2, 6 + 4 * hash(x / 23 + 7)); } }
function woodSign(sx, y, label, w = 170, bg = '#7a4a24', fg = '#fff3d8') { ctx.fillStyle = '#4a2c14'; ctx.fillRect(sx - 5, y, 10, FB - y); ctx.fillStyle = bg; ctx.beginPath(); roundRect(sx - w / 2, y - 22, w, 44, 6); ctx.fill(); ctx.strokeStyle = OLc; ctx.lineWidth = 3; ctx.stroke(); ctx.fillStyle = '#e8f4ff'; ctx.fillRect(sx - w / 2 + 4, y - 25, w - 8, 6); ctx.fillStyle = fg; ctx.font = FONT(20); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(label, sx, y + 1); }
function bgCave(a, b, t) {   // 1) the glowing ice cave (something big lives here)
  ctx.fillStyle = '#081a36'; ctx.fillRect(a, -220, b - a, H + 440); iceWall(a, b, 150, '#1a4a86', '#0e2a52');
  const fx = 420 - camX; if (fx > a - 260 && fx < b + 260) { ctx.save(); ctx.globalAlpha = 0.35; ctx.fillStyle = '#04122a'; ctx.beginPath(); ctx.ellipse(fx, 380, 150, 90, 0, 0, 2 * PI); ctx.fill(); ctx.beginPath(); ctx.ellipse(fx + 140, 340, 60, 50, 0, 0, 2 * PI); ctx.fill(); ctx.lineWidth = 16; ctx.strokeStyle = '#04122a'; ctx.beginPath(); ctx.moveTo(fx + 180, 360); ctx.quadraticCurveTo(fx + 230, 420, fx + 200, 480); ctx.stroke(); for (const lx of [-90, -30, 60, 110]) ctx.fillRect(fx + lx, 440, 26, 110); ctx.restore(); }   // a mammoth frozen in the wall
  for (let x = Math.floor((camX - 300) / 280) * 280 + 140; x < camX + 900; x += 280) { const sx = SX(x, -0.08); if (sx < a - 160 || sx > b + 160) continue; crystal(sx, FB - 6, 0.9 + 0.3 * hash(x), t, x); }
  const sx = 900 - camX; if (sx > a - 120 && sx < b + 120) woodSign(sx, 470, 'ICE CAVE', 150);
  snowFloor(a, b, t, '#9cc8ec', '#3a6a9a', 0.14); ceilIce(a, b, t);
}
function bgLake(a, b, t) {   // 2) the frozen lake under the aurora
  nightSky(a, b, t); peaks(a, b, 470, '#2a4472', 0.2, 230, 3); ctx.fillStyle = 'rgba(240,248,255,.5)'; peaks(a, b, 470, 'rgba(230,240,255,.18)', 0.2, 230, 3); peaks(a, b, 540, '#1a2e52', 0.4, 140, 9);
  for (let x = Math.floor((camX - 300) / 170) * 170; x < camX + 900; x += 170) { const sx = x - camX * 1.0; if (sx < a - 80 || sx > b + 80) continue; snowPine(sx + 40 * hash(x), FB - 4, 0.6 + 0.3 * hash(x + 1), t); }
  const sx = 1100 - camX; if (sx > a - 140 && sx < b + 140) { woodSign(sx, 470, 'THIN ICE', 150, '#b01818', '#ffffff'); }
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB, b - a, H + 200); ctx.clip(); const g = ctx.createLinearGradient(0, FB, 0, H); g.addColorStop(0, '#5f86b8'); g.addColorStop(1, '#1c3458'); ctx.fillStyle = g; ctx.fillRect(a, FB, b - a, H + 200);
  ctx.strokeStyle = 'rgba(230,245,255,.35)'; ctx.lineWidth = 1.5; for (let i = 0; i < 16; i++) { const x = Math.floor((camX - 200) / 90) * 90 + i * 90, z = 2 * hash(x / 90 + 1), sx2 = SX(x, z), sy = SY(z); if (sx2 < a - 60 || sx2 > b + 60) continue; ctx.beginPath(); ctx.moveTo(sx2, sy); ctx.lineTo(sx2 + 30, sy + 6); ctx.lineTo(sx2 + 44, sy + 2); ctx.moveTo(sx2 + 30, sy + 6); ctx.lineTo(sx2 + 36, sy + 16); ctx.stroke(); }
  ctx.fillStyle = 'rgba(255,255,255,.1)'; for (let i = 0; i < 8; i++) { const x = Math.floor((camX - 200) / 140) * 140 + i * 140, sx2 = SX(x, 0.9); ctx.beginPath(); ctx.ellipse(sx2, SY(0.9), 60, 8, -0.05, 0, 2 * PI); ctx.fill(); }
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = 'rgba(80,255,170,.05)'; ctx.fillRect(a, FB, b - a, 120); ctx.restore(); ctx.restore();
}
function bgBridge(a, b, t) {   // 3) a rope bridge over a deep crevasse
  nightSky(a, b, t, 0.7); peaks(a, b, 480, '#22385e', 0.25, 200, 21); iceWall(a, b, 250, 'rgba(40,90,150,.0)', 'rgba(20,50,90,.0)');
  ctx.fillStyle = '#b8d4ee'; ctx.beginPath(); ctx.moveTo(a, 420); for (let x = a; x <= b; x += 30) ctx.lineTo(x, 420 + 18 * Math.sin((x + camX) * 0.02)); ctx.lineTo(b, FB); ctx.lineTo(a, FB); ctx.closePath(); ctx.fill(); ctx.fillStyle = 'rgba(30,70,120,.5)'; ctx.fillRect(a, 470, b - a, FB - 470);
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB, b - a, H + 200); ctx.clip(); const g = ctx.createLinearGradient(0, FB, 0, H + 100); g.addColorStop(0, '#244a7a'); g.addColorStop(0.5, '#0c1c38'); g.addColorStop(1, '#02060e'); ctx.fillStyle = g; ctx.fillRect(a, FB, b - a, H + 200);
  for (let x = Math.floor((camX - 200) / 70) * 70; x < camX + 760; x += 70) { const sx = x - camX; ctx.fillStyle = `rgba(150,200,255,${0.08 + 0.1 * hash(x)})`; ctx.beginPath(); ctx.moveTo(sx, FB); ctx.lineTo(sx + 30, H + 100); ctx.lineTo(sx + 60, FB); ctx.fill(); } ctx.restore();
  const sx = 1840 - camX; if (sx > a - 140 && sx < b + 140) woodSign(sx, 470, 'OLD BRIDGE', 170);
}
function deck(t, front) {     // the wooden planks of the bridge
  const x0 = 1800, x1 = 2600;
  if (!front) {
    for (let x = x0; x < x1; x += 40) { if (SX(x + 40, 0) < -60 || SX(x, 1) > W + 60) continue;
      const hz = HZ.find(h => h.type === 'plank' && Math.floor(E[h.who].at / 40) * 40 === x); let dy = 0, al = 1, rot2 = 0;
      if (hz) { const q = t - hz.t; if (q >= 0) { dy = 700 * q * q; al = clamp(1 - q / 0.8); rot2 = q * 2; } }
      if (al <= 0) continue; ctx.save(); ctx.globalAlpha = al; ctx.translate(0, dy);
      if (x % 80 === 0) { ctx.fillStyle = '#1a1008'; ctx.fillRect(SX(x + 20, 0.5) - 2, SY(0.5), 4, 0); }
      floorQuad(x + 2, x + 38, 0, 1, (x / 40) % 2 ? '#8a5a30' : '#7a4c26', '#2a1608', 2.5);
      ctx.strokeStyle = 'rgba(40,20,8,.45)'; ctx.lineWidth = 1.5; for (let z = 0.15; z < 1; z += 0.3) { ctx.beginPath(); ctx.moveTo(SX(x + 8, z), SY(z)); ctx.lineTo(SX(x + 32, z + 0.1), SY(z + 0.1)); ctx.stroke(); }
      ctx.fillStyle = 'rgba(240,248,255,.55)'; ctx.beginPath(); ctx.ellipse(SX(x + 20, 0.2 + 0.6 * hash(x)), SY(0.2 + 0.6 * hash(x)), 10, 3, 0, 0, 2 * PI); ctx.fill();
      if (hz && t > hz.t - 0.6) { ctx.strokeStyle = '#140a04'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(SX(x + 10, 0.1), SY(0.1)); ctx.lineTo(SX(x + 26, 0.4), SY(0.4)); ctx.lineTo(SX(x + 14, 0.6), SY(0.6)); ctx.lineTo(SX(x + 30, 0.95), SY(0.95)); ctx.stroke(); }
      ctx.restore(); }
    for (const z of [0.02, 0.98]) { ctx.strokeStyle = '#c8a46a'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(SX(x0, z), SY(z) + 3); ctx.lineTo(SX(x1, z), SY(z) + 3); ctx.stroke(); }
  }
  if (front) { const zr = 1.06;   // rope rail and posts
    for (let x = x0; x < x1; x += 160) { const sx = SX(x, zr), sy = SY(zr); if (sx < -200 || sx > W + 40) continue; ctx.fillStyle = '#5a3a1c'; ctx.fillRect(sx - 5, sy - 70, 10, 74); ctx.strokeStyle = OLc; ctx.lineWidth = 2; ctx.strokeRect(sx - 5, sy - 70, 10, 74); ctx.fillStyle = '#eef6ff'; ctx.fillRect(sx - 7, sy - 74, 14, 6);
      ctx.strokeStyle = '#d8b880'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(sx, sy - 60); ctx.quadraticCurveTo(sx + 80, sy - 40 + 4 * Math.sin(t * 2 + x), sx + 160, sy - 60); ctx.stroke(); } }
}
const HANG_L = x => 30 + 60 * hash(x / 46 + 5);
const FALLING = new Set(HZ.filter(h => h.type === 'stal').map(h => Math.round((E[h.who].at - 6) / 46) * 46));
function bgCanyon(a, b, t) {   // 4) the icicle canyon
  ctx.fillStyle = '#0a1a38'; ctx.fillRect(a, -220, b - a, H + 440); iceWall(a, b, 150, '#2a5a9a', '#10284e');
  for (let x = Math.floor((camX - 300) / 340) * 340 + 200; x < camX + 900; x += 340) { const sx = SX(x, -0.08); if (sx < a - 160 || sx > b + 160) continue; crystal(sx, FB - 6, 0.6, t, x + 3); }
  const sx = 2660 - camX; if (sx > a - 140 && sx < b + 140) woodSign(sx, 470, 'FALLING ICE', 180, '#b01818', '#ffffff');
  snowFloor(a, b, t, '#a8cdec', '#3a6a9a', 0.12); ctx.fillStyle = '#16305a'; ctx.fillRect(a, -220, b - a, 370); ctx.fillStyle = '#244a80'; ctx.fillRect(a, 128, b - a, 22); ctx.fillStyle = 'rgba(220,245,255,.5)'; ctx.fillRect(a, 128, b - a, 4);
  for (let x = Math.floor((camX - 100) / 46) * 46; x < camX + 700; x += 46) { if (FALLING.has(x)) continue; const sx2 = x - camX; if (sx2 < a - 30 || sx2 > b + 30) continue; if (hash(x / 46 + 2) < 0.3) continue; icicleShape(sx2, 148, HANG_L(x), 12 + 6 * hash(x)); }
}
function cabin(bx, t) {   // the finish: a warm log cabin
  const by = FB - 4; ctx.save(); const gl = ctx.createRadialGradient(bx + 90, by - 80, 10, bx + 90, by - 80, 260); gl.addColorStop(0, 'rgba(255,180,90,.45)'); gl.addColorStop(1, 'rgba(255,180,90,0)'); ctx.fillStyle = gl; ctx.fillRect(bx - 200, by - 360, 600, 460);
  ctx.fillStyle = '#6a3e1e'; ctx.fillRect(bx, by - 150, 200, 150); for (let y = by - 150; y < by; y += 18) { ctx.fillStyle = 'rgba(30,14,4,.45)'; ctx.fillRect(bx, y + 15, 200, 3); ctx.fillStyle = '#7a4a24'; blob(bx + 2, y + 9, 9); blob(bx + 198, y + 9, 9); }
  ctx.strokeStyle = OLc; ctx.lineWidth = 3; ctx.strokeRect(bx, by - 150, 200, 150); ctx.beginPath(); ctx.moveTo(bx - 26, by - 146); ctx.lineTo(bx + 100, by - 240); ctx.lineTo(bx + 226, by - 146); ctx.closePath(); ctx.fillStyle = '#4a2a14'; ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#f4faff'; ctx.beginPath(); ctx.moveTo(bx - 30, by - 146); ctx.lineTo(bx + 100, by - 244); ctx.lineTo(bx + 230, by - 146); ctx.lineTo(bx + 210, by - 160); ctx.lineTo(bx + 100, by - 222); ctx.lineTo(bx - 10, by - 160); ctx.closePath(); ctx.fill();
  ctx.fillStyle = '#ffd27a'; ctx.fillRect(bx + 120, by - 110, 52, 44); ctx.strokeRect(bx + 120, by - 110, 52, 44); ctx.beginPath(); ctx.moveTo(bx + 146, by - 110); ctx.lineTo(bx + 146, by - 66); ctx.moveTo(bx + 120, by - 88); ctx.lineTo(bx + 172, by - 88); ctx.stroke();
  ctx.fillStyle = '#3a2210'; ctx.fillRect(bx + 30, by - 100, 50, 100); ctx.strokeRect(bx + 30, by - 100, 50, 100); ctx.fillStyle = '#5a3a1c'; ctx.fillRect(bx + 150, by - 270, 26, 70);
  for (let i = 0; i < 5; i++) { const q = (t * 0.4 + i / 5) % 1; ctx.fillStyle = `rgba(220,225,235,${0.5 * (1 - q)})`; blob(bx + 163 + 20 * Math.sin(q * 5 + i), by - 280 - q * 140, 10 + q * 20); }
  ctx.fillStyle = '#c8202a'; ctx.beginPath(); roundRect(bx + 4, by - 178, 192, 30, 8); ctx.fill(); ctx.strokeStyle = '#fff'; ctx.lineWidth = 2; ctx.stroke(); ctx.fillStyle = '#fff'; ctx.font = FONT(18); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('SAFE CABIN', bx + 100, by - 162); ctx.restore(); }
function bgSlope(a, b, t) {   // 5) the open slope, the avalanche, the cabin
  nightSky(a, b, t, 0.8); ctx.fillStyle = '#e8eef8'; ctx.beginPath(); ctx.arc(400 - camX * 0.04, 60, 34, 0, 2 * PI); ctx.fill(); bloom2(400 - camX * 0.04, 60, 120);
  peaks(a, b, 430, '#3a5a8a', 0.15, 260, 33); peaks(a, b, 430, 'rgba(240,248,255,.25)', 0.15, 260, 33); peaks(a, b, 530, '#22406a', 0.35, 150, 41);
  for (let x = Math.floor((camX - 300) / 210) * 210; x < camX + 900; x += 210) { const sx = x - camX; if (sx < a - 80 || sx > b + 80) continue; if (x > FIN - 300) continue; snowPine(sx + 50 * hash(x), FB - 4, 0.7 + 0.3 * hash(x + 2), t); }
  snowFloor(a, b, t, '#dce8f6', '#7a9cc4', 0.2);
  ctx.save(); ctx.beginPath(); ctx.rect(a, -220, b - a, H + 440); ctx.clip(); for (let r = 0; r < 9; r++) floorQuad(FIN, FIN + 12, r * 0.2, r * 0.2 + 0.2, r % 2 ? '#111' : '#f4f4f4');
  const bx = SX(FIN + 40, -0.1); if (bx < b + 300 && bx > a - 400) cabin(bx, t); ctx.restore();
}
function bloom2(x, y, r) { const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, 'rgba(220,230,255,.35)'); g.addColorStop(1, 'rgba(220,230,255,0)'); ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); }
function snowfall(t, n = 40, a = 0.7) { for (let i = 0; i < n; i++) { const sp = 60 + 80 * hash(i + 8), x = ((hash(i) * 620 + 30 * Math.sin(t * 0.8 + i) - t * 25) % 620 + 620) % 620 - 40, y = (hash(i + 3) * 1000 + t * sp) % 1000 - 20; ctx.fillStyle = `rgba(240,248,255,${a * (0.4 + 0.6 * hash(i + 2))})`; blob(x, y, 1.2 + 2.2 * hash(i + 5)); } }
const BG = { cave: bgCave, lake: bgLake, bridge: bgBridge, canyon: bgCanyon, slope: bgSlope };
function drawZones(t) {
  for (const r of ZONES) { const a = Math.max(-140, r.x0 - camX), b = Math.min(W + 140, r.x1 - camX); if (b <= a) continue; ctx.save(); ctx.beginPath(); ctx.rect(a, -220, b - a, H + 440); ctx.clip(); BG[r.k](a, b, t); ctx.restore(); }
}
function caveMouths() {   // ice arches at the cave and canyon mouths
  for (const x of [1000, 2600, 3300]) { const sx = x - camX; if (sx < -140 || sx > W + 140) continue;
    ctx.fillStyle = '#2a5a94'; ctx.beginPath(); ctx.moveTo(sx - 60, FB + 12); ctx.lineTo(sx - 46, 150); ctx.lineTo(sx - 14, 150); ctx.lineTo(sx - 22, FB + 12); ctx.closePath(); ctx.fill(); ctx.strokeStyle = '#0c2244'; ctx.lineWidth = 3; ctx.stroke();
    ctx.beginPath(); ctx.moveTo(sx + 60, FB + 12); ctx.lineTo(sx + 46, 150); ctx.lineTo(sx + 14, 150); ctx.lineTo(sx + 22, FB + 12); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.fillStyle = 'rgba(220,245,255,.45)'; ctx.fillRect(sx - 44, 160, 6, FB - 170); ctx.fillRect(sx + 18, 160, 6, FB - 170);
    for (let k = -3; k <= 3; k++) icicleShape(sx + k * 16, 140, 20 + 30 * hash(k + x), 7); }
}

// ----------------------------------------------- hazards
function furArm(pts, t, s = 1) {   // a yeti arm through the points (shoulder first, hand last)
  const P = []; for (let i = 0; i < pts.length - 1; i++) for (let j = 0; j < 10; j++) { const u = j / 10, a = pts[i], b = pts[i + 1]; P.push([lerp(a[0], b[0], u), lerp(a[1], b[1], u)]); } P.push(pts[pts.length - 1]);
  const n = P.length, rad = i => s * lerp(30, 17, i / (n - 1));
  ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  const fz = (i, k) => rad(i) * (1 + 0.28 * Math.sin(i * 2.7 + k * 1.9 + t * 3));   // shaggy fur: overlapping puffs
  for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) { ctx.fillStyle = '#0c1424'; blob(P[i][0] + (k - 1) * 6, P[i][1] + (k - 1) * 4, fz(i, k) + 4); }
  for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) { ctx.fillStyle = k === 2 ? '#b9c9de' : '#eef4fb'; blob(P[i][0] + (k - 1) * 6, P[i][1] + (k - 1) * 4, fz(i, k)); }
  ctx.strokeStyle = 'rgba(140,165,200,.7)'; ctx.lineWidth = 2; for (let i = 1; i < n; i += 2) { ctx.beginPath(); ctx.moveTo(P[i][0] - 6, P[i][1] - 4); ctx.quadraticCurveTo(P[i][0], P[i][1] + 4, P[i][0] + 8, P[i][1] - 2); ctx.stroke(); }
  const e = P[n - 1], d = P[n - 2], an = Math.atan2(e[1] - d[1], e[0] - d[0]); ctx.translate(e[0], e[1]); ctx.rotate(an);   // the hand and claws
  ctx.fillStyle = '#5a6a86'; ctx.strokeStyle = '#0c1424'; ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(8, 0, 24 * s, 20 * s, 0, 0, 2 * PI); ctx.fill(); ctx.stroke();
  for (const k of [-1, 0, 1]) { ctx.fillStyle = '#f4f8ff'; ctx.beginPath(); ctx.moveTo(26 * s, k * 12 * s - 5); ctx.quadraticCurveTo(50 * s, k * 16 * s, 44 * s, k * 20 * s + 6); ctx.lineTo(26 * s, k * 12 * s + 5); ctx.closePath(); ctx.fill(); ctx.stroke(); }
  ctx.restore();
}
function armFromAbove(tx, ty, t, wig = 1) { const ax = tx - 90, ay = -330, w = 26 * Math.sin(t * 4) * wig;
  furArm([[ax, ay], [ax + 40 + w, lerp(ay, ty, 0.45)], [tx - 30 - w * 0.5, lerp(ay, ty, 0.82)], [tx, ty]], t, 1); }
function shard(x, y, r, a, col = '#d8f0ff') { ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(-r, 0); ctx.lineTo(0, -r * 0.6); ctx.lineTo(r, 0); ctx.lineTo(0, r * 0.5); ctx.closePath(); ctx.fill(); ctx.strokeStyle = '#2a5a8a'; ctx.lineWidth = 1.2; ctx.stroke(); ctx.restore(); }
function iceHole(sx, sy, w, t) { ctx.fillStyle = '#020a18'; ctx.beginPath(); ctx.ellipse(sx, sy, w, w * 0.3, 0, 0, 2 * PI); ctx.fill(); ctx.fillStyle = '#0c2a4a'; ctx.beginPath(); ctx.ellipse(sx, sy + 2, w * 0.86, w * 0.22, 0, 0, 2 * PI); ctx.fill();
  ctx.strokeStyle = 'rgba(160,220,255,.5)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(sx, sy + 2, w * (0.3 + 0.4 * ((t * 1.5) % 1)), w * 0.08, 0, 0, 2 * PI); ctx.stroke();
  for (let i = 0; i < 9; i++) { const a = i / 9 * 2 * PI; shard(sx + Math.cos(a) * w * 1.05, sy + Math.sin(a) * w * 0.32, 9 + 5 * hash(i), a); } }
function drawFloorMarks(t) {
  HZ.forEach(h => { const e = E[h.who], q = t - h.t, sx = SX(e.at, e.z), sy = SY(e.z); if (sx < -100 || sx > W + 100) return;
    if (h.type === 'bomb' && q < 0 && q > -1.0) { const k = (q + 1.0); ctx.fillStyle = `rgba(0,0,30,${0.35 * k})`; ctx.beginPath(); ctx.ellipse(sx, sy, 14 + 26 * k, 5 + 8 * k, 0, 0, 2 * PI); ctx.fill(); ctx.strokeStyle = `rgba(255,40,40,${0.7 * k})`; ctx.lineWidth = 3; ctx.stroke(); }
    if (h.type === 'geyser' && q > -0.9) { const k = clamp((q + 0.9) / 0.9), sh = q < 0 ? 2 * Math.sin(t * 50) : 0;
      if (q < 0) { ctx.strokeStyle = 'rgba(240,250,255,.95)'; ctx.lineWidth = 2.5; ctx.beginPath(); for (let i = 0; i < 7; i++) { const a = i / 7 * 2 * PI + 0.3, L = 50 * k * (0.6 + 0.4 * hash(i)); ctx.moveTo(sx + sh, sy); const mx = sx + sh + L * 0.5 * Math.cos(a + 0.2), my = sy + L * 0.16 * Math.sin(a + 0.2); ctx.lineTo(mx, my); ctx.lineTo(sx + sh + L * Math.cos(a), sy + L * 0.3 * Math.sin(a)); } ctx.stroke();
        ctx.strokeStyle = 'rgba(10,30,60,.6)'; ctx.lineWidth = 1; ctx.stroke(); }
      else iceHole(sx, sy, 42, t); }
    if (h.type === 'stal' && q >= 0) { for (let i = 0; i < 8; i++) shard(sx - 44 + i * 13, sy - 4 + 6 * hash(i + h.t), 9, (hash(i + 3) - 0.5) * 1.6); } });
}
function drawAirborne(t) {
  HZ.forEach(h => { const e = E[h.who], q = t - h.t, tx = SX(e.at, e.z), ty = SY(e.z) - 70;
    if (h.type === 'bomb') { const f = h.fly; if (q < -f || q > 1.6) return;
      if (q < 0) { const k = (q + f) / f; armFromAbove(lerp(tx - 150, tx + 6, k), lerp(ty - 230, ty - 10, inQ(k)), t); }
      else if (h.who === 'miss') { armFromAbove(tx + 30 + 160 * q, ty - 10 - 360 * q, t); }
      else { ctx.save(); ctx.globalAlpha = clamp(1 - (q - 0.9) / 0.4); armFromAbove(tx + 2 + 20 * q, ty - 20 - 330 * inQ(q / 1.2) - 50 * q, t, 0.5); ctx.restore(); } }
    if (h.type === 'geyser' && q >= 0 && q < 1.2) { const sy = SY(e.z);   // the splash as they drop through
      for (let i = 0; i < 12; i++) { const a = -PI / 2 + (hash(i + 3) - 0.5) * 2.2, s = 120 + 120 * hash(i), qq = q * 1.1; if (qq > 0.9) continue; ctx.fillStyle = `rgba(190,230,255,${0.85 * (1 - qq)})`; blob(tx + Math.cos(a) * s * qq, sy - 10 + Math.sin(a) * s * qq + 500 * qq * qq, 4); if (i % 3 === 0) shard(tx + Math.cos(a) * s * qq * 0.8, sy + Math.sin(a) * s * qq * 0.8 + 400 * qq * qq, 7, i + q * 6); } }
    if (h.type === 'stal' && q > -1.2 && q < 0.05) { const x = Math.round((e.at - 6) / 46) * 46, sx = x - camX, L = HANG_L(x) + 20, sh = q < -0.35 ? 3 * Math.sin(t * 60) * clamp((q + 1.2) / 0.5) : 0;
      const yy = q < -0.35 ? 148 : 148 + inQ((q + 0.35) / 0.35) * (ty + 40 - 148 - L * 0.5);
      icicleShape(sx + sh, yy, L * 1.6, 20, '#dff4ff'); if (q < -0.35) { ctx.strokeStyle = 'rgba(255,255,255,.8)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(sx - 16, 152); ctx.lineTo(sx - 4, 160); ctx.lineTo(sx + 10, 150); ctx.stroke(); }
      if (q > -0.8) { const g = ctx.createRadialGradient(sx, ty, 4, sx, ty + 40, 110); g.addColorStop(0, 'rgba(255,60,40,.35)'); g.addColorStop(1, 'rgba(255,60,40,0)'); ctx.fillStyle = g; ctx.fillRect(sx - 120, ty - 80, 240, 240); } }
    if (h.type === 'stal' && q >= 0 && q < 0.9) { dust(tx, SY(e.z), q / 0.9, '230,245,255'); for (let i = 0; i < 9; i++) { const a = -PI * hash(i + 1), s = 90 + 90 * hash(i + 4); shard(tx + Math.cos(a) * s * q, SY(e.z) - 20 + Math.sin(a) * s * q + 400 * q * q, 7, i + q * 8); } }
    if (h.type === 'plank' && q >= 0.1 && q < 1.4) { const k = clamp((q - 0.1) / 1.2); for (let i = 0; i < 5; i++) { ctx.save(); ctx.globalAlpha = 1 - k; ctx.translate(tx - 20 + i * 10, SY(1.0) + 40 + 600 * k * k + i * 10); ctx.rotate(k * (3 + i)); ctx.fillStyle = '#7a4c26'; ctx.fillRect(-12, -3, 24, 6); ctx.restore(); } } });
}
function dust(x, y, q, rgb) { for (let i = 0; i < 8; i++) { ctx.fillStyle = `rgba(${rgb},${0.6 * (1 - q)})`; blob(x + (hash(i + 7) - 0.5) * 140 * (0.4 + q), y - 30 * q - 40 * hash(i + 2) * q, 12 + 18 * q); } }
function drawFlow(t) {   // the avalanche: a rolling wall of snow with a powder cloud on top
  const f = flowX(t); if (SX(f, 0) < -80) return;
  ctx.save(); ctx.beginPath(); ctx.rect(-100, -220, W + 200, H + 440); ctx.clip();
  const fx = SX(f, 0.8), top = 300; const g = ctx.createLinearGradient(fx - 300, 0, fx + 20, 0); g.addColorStop(0, '#c8d8ec'); g.addColorStop(0.8, '#eef4fc'); g.addColorStop(1, '#ffffff');
  ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-120, top); for (let x = -120; x <= fx; x += 20) ctx.lineTo(x, top + 24 * Math.sin(x * 0.03 + t * 4));
  ctx.quadraticCurveTo(fx + 70, top - 10, fx + 26, top + 140); for (let y = top + 140; y <= H + 220; y += 40) ctx.lineTo(fx + 12 * Math.sin(y * 0.05 + t * 6), y); ctx.lineTo(-120, H + 220); ctx.closePath(); ctx.fill(); ctx.strokeStyle = '#6a86aa'; ctx.lineWidth = 4; ctx.stroke();
  for (let i = 0; i < 18; i++) { const yy = top - 60 + i * 50, wob = 14 * Math.sin(t * 5 + i * 1.7); ctx.fillStyle = `rgba(250,252,255,${0.9 - 0.03 * i})`; blob(fx + 4 + wob, yy, 22 + 8 * Math.sin(t * 4 + i)); ctx.fillStyle = 'rgba(160,185,215,.5)'; blob(fx - 22 + wob, yy + 24, 12); }
  for (let i = 0; i < 10; i++) { const u = (t * 0.9 + hash(i)) % 1; ctx.fillStyle = `rgba(240,246,255,${0.55 * (1 - u)})`; blob(fx - 80 + 160 * hash(i + 4), top - 40 - 260 * u, 20 + 40 * u); }   // powder cloud
  for (let i = 0; i < 4; i++) { const r = 18 + 10 * hash(i), y = top + 160 + i * 110, x = fx - 30 + 10 * Math.sin(t * 6 + i); ctx.save(); ctx.translate(x, y); ctx.rotate(t * 8 + i); ctx.fillStyle = '#7a96ba'; blob(0, 0, r + 2.5); ctx.fillStyle = '#f8fbff'; blob(0, 0, r); ctx.fillStyle = 'rgba(150,175,210,.6)'; blob(r * 0.3, r * 0.3, r * 0.55); ctx.restore(); }
  ctx.restore();
}

// ----------------------------------------------- overlays
function txt(s, x, y, size, col = '#fff', al = 'center', stroke = 7) { ctx.font = FONT(size); ctx.textAlign = al; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round'; if (stroke) { ctx.lineWidth = stroke; ctx.strokeStyle = '#0a0710'; ctx.strokeText(s, x, y); } ctx.fillStyle = col; ctx.fillText(s, x, y); }
function skull(x, y, r) { ctx.fillStyle = '#fff'; blob(x, y - 2, r); ctx.fillRect(x - r * 0.55, y + r * 0.4, r * 1.1, r * 0.6); ctx.fillStyle = '#0a0710'; blob(x - r * 0.38, y - 2, r * 0.27); blob(x + r * 0.38, y - 2, r * 0.27); ctx.fillRect(x - 1, y + r * 0.35, 2, r * 0.5); }
const HUD_T = 2.9, ACC = '#7fe3ff';
function hud(t) {
  if (t < HUD_T) return; const n = left(t); let bmp = 0; for (const k of OUT_ORDER) if (t > OUT_AT[k] && t < OUT_AT[k] + 0.3) bmp = 1 - (t - OUT_AT[k]) / 0.3;
  ctx.save(); ctx.globalAlpha = seg(t, HUD_T, HUD_T + 0.2, lin); ctx.fillStyle = 'rgba(6,12,28,.6)'; ctx.beginPath(); roundRect(-20, 52, 200, 86, 16); ctx.fill();
  ctx.translate(22, 96); ctx.scale(1 + 0.25 * bmp, 1 + 0.25 * bmp); ctx.font = FONT(64); ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.lineWidth = 8; ctx.strokeStyle = '#0a0710'; ctx.lineJoin = 'round';
  const ns = String(n); ctx.strokeText(ns, 0, 0); ctx.fillStyle = '#fff'; ctx.fillText(ns, 0, 0); const w = ctx.measureText(ns).width; ctx.font = FONT(30); ctx.strokeText('LEFT', w + 10, 10); ctx.fillStyle = '#ff3346'; ctx.fillText('LEFT', w + 10, 10); ctx.restore();
  // the temperature keeps dropping
  const d = Math.round(12 + 0.9 * Math.min(t, T_WIN)); ctx.save(); ctx.globalAlpha = seg(t, HUD_T, HUD_T + 0.2, lin); ctx.fillStyle = 'rgba(6,12,28,.6)'; ctx.beginPath(); roundRect(W - 176, 60, 196, 50, 14); ctx.fill();
  ctx.fillStyle = '#e8f4ff'; ctx.fillRect(W - 160, 70, 8, 24); ctx.fillStyle = '#3aa8ff'; blob(W - 156, 97, 7); ctx.fillRect(W - 158, 82, 4, 14);
  ctx.font = FONT(26); ctx.textAlign = 'right'; ctx.textBaseline = 'middle'; ctx.lineWidth = 6; ctx.strokeStyle = '#0a0710'; const s = '-' + d + '°C'; ctx.strokeText(s, W - 16, 86); ctx.fillStyle = Math.sin(t * 5) > 0 ? '#7fe3ff' : '#d8f6ff'; ctx.fillText(s, W - 16, 86); ctx.restore();
  let row = 0; for (const k of OUT_ORDER.slice().reverse()) { const a = OUT_AT[k]; if (t < a || t > a + 2.6) continue; const kk = seg(t, a, a + 0.2, lin) * (1 - seg(t, a + 2.3, a + 2.6, lin)), y = 166 + row * 46; row++;
    ctx.save(); ctx.globalAlpha = kk; ctx.translate(-40 * (1 - kk), 0); ctx.font = FONT(26); const nm = M[k].full, w1 = ctx.measureText(nm).width, w2 = ctx.measureText(' OUT').width, pw = w1 + w2 + 64;
    ctx.fillStyle = '#0c1020'; ctx.beginPath(); roundRect(10, y - 20, pw, 40, 20); ctx.fill(); ctx.strokeStyle = M[k].col; ctx.lineWidth = 3; ctx.stroke(); skull(34, y, 10);
    ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillStyle = M[k].col; ctx.fillText(nm, 52, y + 1); ctx.fillStyle = '#fff'; ctx.fillText(' OUT', 52 + w1, y + 1); ctx.restore(); }
}
function intro(t) {   // the stakes question, over the action from frame 1
  if (t > 3.1) return; const k = 1 - seg(t, 2.8, 3.1, lin), s = 1 + 0.18 * (1 - seg(t - OFF, 0, 0.25, outQ));
  ctx.save(); ctx.globalAlpha = k; ctx.translate(W / 2, 118); ctx.scale(s, s);
  txt('WHICH MONTH', 0, -54, 48, '#ffffff', 'center', 10); txt('SURVIVES THE', 0, -4, 36, '#ffffff', 'center', 9); txt('FROZEN LAKE?', 0, 50, 46, ACC, 'center', 10); ctx.restore();
}
function winCard(T) {
  const t0 = T_WIN + 0.35; if (T < t0) return; const k = seg(T, t0, t0 + 0.4, lin);
  ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(6,10,24,.45)'; ctx.fillRect(0, 0, W, 470);
  txt('ONLY ONE MADE IT', W / 2, 190, 30, ACC, 'center', 6); const s = 1 + 0.2 * (1 - seg(T, t0, t0 + 0.4, outQ)); ctx.translate(W / 2, 262); ctx.scale(s, s); txt(M[WIN].full, 0, 0, 92, M[WIN].col, 'center', 12); ctx.restore();
  if (T > t0 + 0.5) { ctx.save(); ctx.globalAlpha = seg(T, t0 + 0.5, t0 + 0.9, lin); txt(M[SEC].full + ' WAS THIS CLOSE', W / 2, 340, 22, '#e8eef8', 'center', 5); ctx.restore(); }
  if (T >= FREEZE) { const q = seg(T, FREEZE, FREEZE + 0.4, lin), b = 4 * Math.sin(T * 6); ctx.save(); ctx.globalAlpha = q;
    ctx.fillStyle = 'rgba(8,12,26,.92)'; ctx.beginPath(); roundRect(40, 380, W - 80, 170, 18); ctx.fill(); ctx.strokeStyle = ACC; ctx.lineWidth = 3; ctx.stroke();
    txt('WHAT MONTH ARE YOU?', W / 2, 430, 34, '#fff', 'center', 0); txt('COMMENT BELOW', W / 2, 490 + b, 30, ACC, 'center', 0);
    ctx.fillStyle = ACC; ctx.beginPath(); ctx.moveTo(W / 2 - 12, 516 + b); ctx.lineTo(W / 2 + 12, 516 + b); ctx.lineTo(W / 2, 532 + b); ctx.fill(); ctx.restore(); }
}

// ======================================================= one frame (Tc = clip time; the race clock runs OFF ahead)
function frame(Tc) {
  const T = Tc + OFF, t = Math.min(T, FREEZE);
  ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.fillStyle = '#05070f'; ctx.fillRect(0, 0, W, H);
  camX = camAt(t);
  const cw = 1 - seg(t, 3.65, 4.5), fx = (xAt(LINE[1], t) + xAt(LINE[2], t)) / 2;
  if (cw > 0) { camX = lerp(camX, fx - SL * 0.5 + 40 - W / 2 + 10, cw); ZOOM = lerp(ZOOM, 1.8, cw); }
  const PY = lerp(700, 690, cw);
  let shk = 0; HZ.forEach(h => { const q = t - h.t; if (q > 0 && q < 0.4) shk += (h.type === 'stal' ? 9 : h.type === 'flow' ? 0 : 6) * (1 - q / 0.4); });
  for (const ft of [10.4, 22.6]) { const q = t - ft; if (q > 0 && q < 0.7) shk += 7 * (1 - q / 0.7); }   // the ice groans
  if (t > 26 && t < T_WIN) shk += 2.5;   // the avalanche rumble
  ctx.save(); ctx.translate(shk * Math.sin(t * 91), shk * Math.cos(t * 77)); ctx.translate(W / 2, lerp(600, 665, cw)); ctx.rotate(0.022 * Math.sin(t * 0.7)); ctx.scale(ZOOM, ZOOM); ctx.translate(-W / 2, -PY);
  drawZones(t); deck(t, false); drawFloorMarks(t);
  const R = ORDER.map(k => runnerState(k, t)).sort((a, b) => a.z - b.z);
  for (const r of R) drawRunner(r, t);
  drawFlow(t); deck(t, true); caveMouths();
  for (const k of OUT_ORDER) if (t > OUT_AT[k] + 0.25 && E[k].how !== 'geyser' && E[k].how !== 'flow' && E[k].how !== 'plank') { const sx = SX(E[k].at, E[k].z); if (sx > -40 && sx < W + 40) tagAt(sx, SY(E[k].z) - 14, k, true); }
  drawAirborne(t);
  const g = ctx.createRadialGradient(W / 2, H * 0.55, 200, W / 2, H * 0.55, 640); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,6,20,.6)'); ctx.fillStyle = g; ctx.fillRect(-300, -300, W + 600, H + 600);
  ctx.restore();
  snowfall(t, t > 26 ? 70 : 40);
  { const rg = ctx.createRadialGradient(W / 2, H / 2, 320, W / 2, H / 2, 640); rg.addColorStop(0, 'rgba(150,220,255,0)'); rg.addColorStop(1, `rgba(170,230,255,${0.16 + 0.06 * Math.sin(t * 2)})`); ctx.fillStyle = rg; ctx.fillRect(0, 0, W, H); }   // frost edges
  HZ.forEach(h => { const q = t - h.t; if ((h.type === 'bomb' || h.type === 'stal') && q > 0 && q < 0.14 && h.who !== 'miss') { ctx.fillStyle = `rgba(230,245,255,${0.35 * (1 - q / 0.14)})`; ctx.fillRect(0, 0, W, H); } });
  hud(t); intro(t); winCard(T);
}
