
// ----------------------------------------------- scenery (a castle on fire at night)
const quad = (pts, fill, stroke, lw = 2) => { ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.closePath(); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.stroke(); } };
const floorQuad = (x0, x1, z0, z1, fill, stroke, lw) => quad([[SX(x0, z0), SY(z0)], [SX(x1, z0), SY(z0)], [SX(x1, z1), SY(z1)], [SX(x0, z1), SY(z1)]], fill, stroke, lw);
const FLK = (t, i) => 0.8 + 0.2 * Math.sin(t * 17 + i * 3.1) * Math.sin(t * 7.3 + i);   // firelight flicker
const ACC = '#ff8a1f';
function flame(x, y, w, h, t, i = 0) {   // one flickering flame, base at (x, y)
  const k = 1 + 0.12 * Math.sin(t * 19 + i * 2.3), sw = 0.18 * w * Math.sin(t * 11 + i);
  for (const [c, s] of [['#c3260c', 1], ['#ff7a12', 0.72], ['#ffd34a', 0.42]]) { ctx.fillStyle = c; ctx.beginPath(); ctx.moveTo(x - w * s, y);
    ctx.quadraticCurveTo(x - w * s, y - h * s * 0.5 * k, x + sw, y - h * s * k); ctx.quadraticCurveTo(x + w * s, y - h * s * 0.5 * k, x + w * s, y); ctx.closePath(); ctx.fill(); }
}
function glow(x, y, r, a, rgb = '255,140,40') { const g = ctx.createRadialGradient(x, y, 4, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`); ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); }
function stoneFloor(a, b, t, c1, c2, cell = 70) {
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB, b - a, H + 200 - FB); ctx.clip();
  const g = ctx.createLinearGradient(0, FB, 0, H); g.addColorStop(0, c1); g.addColorStop(1, c2); ctx.fillStyle = g; ctx.fillRect(a, FB, b - a, H + 200 - FB);
  for (let r = 0; r < 8; r++) for (let gx = Math.floor((camX - 300) / cell) * cell; gx < camX + 900; gx += cell) { const off = r % 2 ? cell / 2 : 0; if (hash(gx / cell + r * 13) > 0.55) floorQuad(gx + off, gx + off + cell, r * 0.25, r * 0.25 + 0.25, 'rgba(0,0,0,.09)'); }
  ctx.strokeStyle = 'rgba(0,0,0,.4)'; ctx.lineWidth = 1.8;
  for (let r = 0; r <= 8; r++) { ctx.beginPath(); ctx.moveTo(a, SY(r * 0.25)); ctx.lineTo(b, SY(r * 0.25)); ctx.stroke(); }
  for (let r = 0; r < 8; r++) for (let gx = Math.floor((camX - 300) / cell) * cell; gx < camX + 900; gx += cell) { const x = gx + (r % 2 ? cell / 2 : 0); ctx.beginPath(); ctx.moveTo(SX(x, r * 0.25), SY(r * 0.25)); ctx.lineTo(SX(x, r * 0.25 + 0.25), SY(r * 0.25 + 0.25)); ctx.stroke(); }
  const fg = ctx.createLinearGradient(0, FB, 0, FB + 200); fg.addColorStop(0, `rgba(255,120,30,${0.12 * FLK(t, 3)})`); fg.addColorStop(1, 'rgba(255,120,30,0)'); ctx.fillStyle = fg; ctx.fillRect(a, FB, b - a, 200);
  ctx.restore();
}
function stoneWall(a, b, base, dark) {   // stone blocks
  ctx.fillStyle = base; ctx.fillRect(a, -220, b - a, FB + 220);
  ctx.strokeStyle = dark; ctx.lineWidth = 2;
  for (let y = 40, r = 0; y < FB; y += 38, r++) { ctx.beginPath(); ctx.moveTo(a, y); ctx.lineTo(b, y); ctx.stroke();
    for (let x = Math.floor((camX - 100) / 76) * 76 + (r % 2 ? 38 : 0); x < camX + 700; x += 76) { const sx = x - camX; if (sx < a - 2 || sx > b + 2) continue; ctx.beginPath(); ctx.moveTo(sx, y); ctx.lineTo(sx, y + 38); ctx.stroke();
      if (hash(x / 76 + r * 7) > 0.8) { ctx.fillStyle = 'rgba(0,0,0,.12)'; ctx.fillRect(sx + 2, y + 2, 72, 34); } } }
}
function torch(sx, y, t, i) {
  ctx.fillStyle = '#3a2614'; ctx.strokeStyle = '#120a04'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(sx - 6, y); ctx.lineTo(sx + 6, y); ctx.lineTo(sx + 3, y + 40); ctx.lineTo(sx - 3, y + 40); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#5a4a3a'; ctx.fillRect(sx - 9, y - 4, 18, 8); glow(sx, y - 14, 190 * FLK(t, i), 0.3); flame(sx, y - 2, 11, 38, t, i);
}
function banner(sx, y, t, i, col = '#8e1420') {
  const sw = 3 * Math.sin(t * 2 + i); ctx.fillStyle = '#2a1a0c'; ctx.fillRect(sx - 40, y - 6, 80, 8);
  ctx.fillStyle = col; ctx.strokeStyle = '#140608'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(sx - 34, y); ctx.lineTo(sx + 34, y); ctx.lineTo(sx + 34 + sw, y + 150); ctx.lineTo(sx + sw, y + 128); ctx.lineTo(sx - 34 + sw, y + 150); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#e2b13c'; ctx.save(); ctx.translate(sx + sw * 0.5, y + 62); ctx.beginPath(); ctx.moveTo(0, -24); ctx.lineTo(18, -14); ctx.lineTo(14, 14); ctx.lineTo(0, 26); ctx.lineTo(-14, 14); ctx.lineTo(-18, -14); ctx.closePath(); ctx.fill(); ctx.strokeStyle = '#5a3a08'; ctx.lineWidth = 2; ctx.stroke(); ctx.restore();
}
function gothicWindow(sx, t, n) {   // the fire outside, through tall windows
  const x0 = sx - 36, y0 = 210, w = 72, h = 190;
  ctx.save(); ctx.beginPath(); ctx.moveTo(x0, y0 + h); ctx.lineTo(x0, y0 + 36); ctx.quadraticCurveTo(sx, y0 - 40, x0 + w, y0 + 36); ctx.lineTo(x0 + w, y0 + h); ctx.closePath(); ctx.clip();
  const g = ctx.createLinearGradient(0, y0, 0, y0 + h); g.addColorStop(0, '#2a0a08'); g.addColorStop(1, '#ff6a14'); ctx.fillStyle = g; ctx.fillRect(x0, y0 - 40, w, h + 40);
  for (let i = 0; i < 3; i++) flame(x0 + 12 + i * 24, y0 + h + 4, 16, 70 + 30 * hash(n + i), t, n + i);
  ctx.restore();
  ctx.strokeStyle = '#120a08'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(x0, y0 + h); ctx.lineTo(x0, y0 + 36); ctx.quadraticCurveTo(sx, y0 - 40, x0 + w, y0 + 36); ctx.lineTo(x0 + w, y0 + h); ctx.closePath(); ctx.stroke();
  ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(sx, y0 + 4); ctx.lineTo(sx, y0 + h); ctx.moveTo(x0, y0 + 110); ctx.lineTo(x0 + w, y0 + 110); ctx.stroke();
  glow(sx, y0 + h - 40, 170, 0.28 * FLK(t, n));
}
function armor(sx, sy) {   // a suit of armour on its stand
  ctx.save(); ctx.translate(sx, sy); ctx.fillStyle = '#7d8590'; ctx.strokeStyle = '#14181c'; ctx.lineWidth = 3;
  ctx.beginPath(); roundRect(-14, -150, 28, 30, 10); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#0a0c0e'; ctx.fillRect(-9, -138, 18, 4); ctx.fillStyle = '#7d8590';
  ctx.beginPath(); ctx.moveTo(-22, -118); ctx.lineTo(22, -118); ctx.lineTo(16, -66); ctx.lineTo(-16, -66); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.fillRect(-14, -66, 10, 62); ctx.strokeRect(-14, -66, 10, 62); ctx.fillRect(4, -66, 10, 62); ctx.strokeRect(4, -66, 10, 62);
  ctx.strokeStyle = '#5a6068'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(28, -170); ctx.lineTo(28, 0); ctx.stroke(); ctx.fillStyle = '#9aa2ac'; ctx.beginPath(); ctx.moveTo(28, -190); ctx.lineTo(36, -168); ctx.lineTo(20, -168); ctx.closePath(); ctx.fill(); ctx.restore();
}
function embers(a, b, t, n = 14) { for (let i = 0; i < n; i++) { const u = (t * (0.25 + 0.2 * hash(i + 4)) + hash(i)) % 1, x = ((hash(i + 9) * 700 + 30 * Math.sin(t * 2 + i)) % 700) - 80; if (x < a || x > b) continue;
  ctx.fillStyle = `rgba(255,${150 + 80 * hash(i)},60,${0.9 * (1 - u)})`; blob(x, FB + 60 - 700 * u, 2 + 1.5 * hash(i + 2)); } }
function smoke(a, b, t) { for (let i = 0; i < 6; i++) { const x = ((hash(i + 20) * 800 + t * 14) % 800) - 130; if (x < a - 120 || x > b + 120) continue; ctx.fillStyle = 'rgba(20,14,16,.45)'; blob(x, 40 + 30 * hash(i), 90 + 20 * Math.sin(t + i)); } }
function bgDeck(a, b, t) {   // 1) the great hall
  stoneWall(a, b, '#3a3440', '#221e26');
  ctx.fillStyle = '#1c1416'; ctx.fillRect(a, -220, b - a, 330); for (let x = Math.floor((camX - 100) / 140) * 140; x < camX + 700; x += 140) { const sx = x - camX; if (sx < a - 20 || sx > b + 20) continue; ctx.fillStyle = '#2e1e14'; ctx.fillRect(sx - 10, -220, 20, 340); ctx.strokeStyle = '#0a0604'; ctx.lineWidth = 3; ctx.strokeRect(sx - 10, -220, 20, 340); }
  ctx.fillStyle = '#2e1e14'; ctx.fillRect(a, 100, b - a, 20); ctx.strokeStyle = '#0a0604'; ctx.strokeRect(a, 100, b - a, 20);
  for (let x = Math.floor((camX - 300) / 300) * 300 + 150; x < camX + 900; x += 300) { const sx = x - camX; if (sx < a - 80 || sx > b + 80) continue; gothicWindow(sx, t, Math.round(x / 300)); }
  for (let x = Math.floor((camX - 300) / 300) * 300; x < camX + 900; x += 300) { const sx = x - camX; if (sx < a - 200 || sx > b + 200) continue; const n = Math.round(x / 300); if (n % 2) banner(sx, 130, t, n); else torch(sx, 300, t, n); }
  for (let x = Math.floor((camX - 200) / 600) * 600 + 450; x < camX + 900; x += 600) { const sx = SX(x, -0.05); if (sx < a - 80 || sx > b + 80) continue; armor(sx, SY(-0.05)); }
  for (let x = Math.floor((camX - 200) / 900) * 900 + 720; x < camX + 900; x += 900) { const sx = x - camX; if (sx < a - 140 || sx > b + 140) continue;   // the wall itself is burning
    for (let i = 0; i < 4; i++) flame(sx - 45 + i * 30, FB, 22, 120 + 50 * hash(x + i), t, i + 5); glow(sx, FB - 60, 240, 0.35 * FLK(t, 9)); }
  stoneFloor(a, b, t, '#4a4048', '#1e181c');
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB, b - a, H); ctx.clip(); floorQuad(camX - 400, camX + 1200, 0.38, 0.62, 'rgba(130,16,26,.55)'); ctx.restore();   // the long red carpet
}
function castleBack(a, b, t, par = 0.5) {   // the burning castle beyond the moat
  const g = ctx.createLinearGradient(0, -200, 0, FB); g.addColorStop(0, '#0a0610'); g.addColorStop(0.6, '#3a0e0c'); g.addColorStop(1, '#8a2a10'); ctx.fillStyle = g; ctx.fillRect(a, -220, b - a, FB + 220);
  smoke(a, b, t);
  ctx.fillStyle = '#1e1a22'; ctx.fillRect(a, 230, b - a, FB - 230); for (let x = Math.floor((camX * par - 100) / 60) * 60; x < camX * par + 700; x += 60) { const sx = x - camX * par; if (sx < a - 60 || sx > b + 60) continue; ctx.fillRect(sx, 200, 34, 32); }
  for (let x = Math.floor((camX * par - 200) / 420) * 420 + 120; x < camX * par + 900; x += 420) { const sx = x - camX * par; if (sx < a - 120 || sx > b + 120) continue;   // a tower
    ctx.fillStyle = '#17141a'; ctx.fillRect(sx - 50, 90, 100, FB - 90); for (let i = 0; i < 4; i++) ctx.fillRect(sx - 50 + i * 28, 64, 18, 28);
    ctx.fillStyle = '#ff8a2a'; ctx.fillRect(sx - 10, 160, 20, 34); flame(sx, 90, 40, 110, t, Math.round(x / 420)); glow(sx, 60, 200, 0.4 * FLK(t, x)); }
  for (let x = Math.floor((camX * par - 100) / 110) * 110; x < camX * par + 700; x += 110) { const sx = x - camX * par; if (sx < a - 40 || sx > b + 40) continue; if (hash(x / 110) > 0.5) { ctx.fillStyle = `rgba(255,${120 + 60 * FLK(t, x)},40,.85)`; ctx.fillRect(sx + 30, 300, 16, 26); } }
}
function bgBridge(a, b, t) {   // 2) the drawbridge over the fire moat
  castleBack(a, b, t);
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB - 30, b - a, H + 230); ctx.clip();   // the moat: molten and burning
  const g = ctx.createLinearGradient(0, FB - 30, 0, H); g.addColorStop(0, '#ff7a14'); g.addColorStop(0.3, '#c3260c'); g.addColorStop(1, '#3a0604'); ctx.fillStyle = g; ctx.fillRect(a, FB - 30, b - a, H + 230);
  ctx.strokeStyle = 'rgba(255,220,120,.45)'; ctx.lineWidth = 2.5; for (let r = 0; r < 6; r++) { const y = FB + 10 + r * 60; ctx.beginPath(); for (let x = a; x <= b; x += 12) { const yy = y + 5 * Math.sin(x * 0.04 + t * 2.4 + r); if (x === a) ctx.moveTo(x, yy); else ctx.lineTo(x, yy); } ctx.stroke(); }
  for (let i = 0; i < 6; i++) { const x = ((hash(i + 3) * 700 - camX * 0.2) % 700 + 700) % 700 - 80; if (x < a - 40 || x > b + 40) continue; flame(x, FB - 26, 14, 40 + 20 * hash(i), t, i); }
  ctx.restore();
}
function deck(t, front) {     // the drawbridge planks over the moat
  const x0 = 1500, x1 = 2350;
  if (!front) {
    for (let x = x0; x < x1; x += 40) { if (SX(x + 40, 0) < -60 || SX(x, 1) > W + 60) continue;
      const hz = HZ.find(h => h.type === 'plank' && Math.floor(E[h.who].at / 40) * 40 === x); let dy = 0, al = 1;
      if (hz) { const q = t - hz.t; if (q >= 0) { dy = 700 * q * q; al = clamp(1 - q / 0.7); } }
      if (al <= 0) continue; ctx.save(); ctx.globalAlpha = al; ctx.translate(0, dy);
      floorQuad(x + 1, x + 39, 0, 1, (x / 40) % 2 ? '#6a4626' : '#5e3e20', '#1a0e06', 2);
      ctx.fillStyle = '#2a2a2e'; blob(SX(x + 20, 0.12), SY(0.12), 2.5); blob(SX(x + 20, 0.88), SY(0.88), 2.5);
      if (hash(x / 40 + 7) > 0.7) { ctx.fillStyle = 'rgba(0,0,0,.35)'; floorQuad(x + 6, x + 34, 0.3, 0.7, 'rgba(20,8,4,.4)'); }   // scorch
      if (hz && t > hz.t - 0.6) { ctx.strokeStyle = '#0a0402'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(SX(x + 10, 0.1), SY(0.1)); ctx.lineTo(SX(x + 26, 0.4), SY(0.4)); ctx.lineTo(SX(x + 14, 0.6), SY(0.6)); ctx.lineTo(SX(x + 30, 0.95), SY(0.95)); ctx.stroke();
        flame(SX(x + 20, 0.5), SY(0.5), 10, 30 * clamp((t - hz.t + 0.6) / 0.6), t, x); }
      ctx.restore(); }
    quad([[SX(x0, 1), SY(1)], [SX(x1, 1), SY(1)], [SX(x1, 1), SY(1) + 14], [SX(x0, 1), SY(1) + 14]], '#3a2410');
  }
  if (front) { const zr = 1.06;   // the chains of the drawbridge
    for (let x = x0; x < x1; x += 170) { const sx = SX(x, zr), sy = SY(zr); if (sx < -200 || sx > W + 40) continue; ctx.fillStyle = '#3a2a1a'; ctx.fillRect(sx - 4, sy - 62, 8, 66);
      ctx.strokeStyle = '#8a8e96'; ctx.lineWidth = 5; ctx.setLineDash([7, 4]); ctx.beginPath(); ctx.moveTo(sx, sy - 54); ctx.quadraticCurveTo(sx + 85, sy - 34, sx + 170, sy - 54); ctx.stroke(); ctx.setLineDash([]); } }
}
const lampShape = (sx, y, s = 1, on = 1) => { ctx.save(); ctx.translate(sx, y); ctx.scale(s, s);   // an iron chandelier with candles
  ctx.strokeStyle = '#120c08'; ctx.lineWidth = 7; ctx.beginPath(); ctx.ellipse(0, 0, 30, 8, 0, 0, 2 * PI); ctx.stroke(); ctx.strokeStyle = '#4a3a2a'; ctx.lineWidth = 4; ctx.stroke();
  ctx.strokeStyle = '#2a2018'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-28, -2); ctx.lineTo(0, -26); ctx.lineTo(28, -2); ctx.moveTo(0, -26); ctx.lineTo(0, 8); ctx.stroke();
  for (const cx of [-26, -9, 9, 26]) { ctx.fillStyle = '#efe2c4'; ctx.fillRect(cx - 3, -14, 6, 12); ctx.fillStyle = `rgba(255,${180 + 60 * on},80,${0.5 + 0.5 * on})`; ctx.beginPath(); ctx.ellipse(cx, -18, 3, 6, 0, 0, 2 * PI); ctx.fill(); }
  ctx.restore(); };
const HANG_L = x => 14 + 36 * hash(x / 46 + 5);
function throne(sx, sy) {
  ctx.save(); ctx.translate(sx, sy); ctx.fillStyle = '#7a1420'; ctx.strokeStyle = '#140608'; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.moveTo(-40, 0); ctx.lineTo(-40, -150); ctx.lineTo(-24, -186); ctx.lineTo(0, -160); ctx.lineTo(24, -186); ctx.lineTo(40, -150); ctx.lineTo(40, 0); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#e2b13c'; ctx.fillRect(-48, -70, 96, 14); ctx.strokeRect(-48, -70, 96, 14); ctx.fillRect(-48, -14, 12, 14); ctx.fillRect(36, -14, 12, 14);
  ctx.beginPath(); ctx.moveTo(-18, -150); ctx.lineTo(-12, -136); ctx.lineTo(0, -146); ctx.lineTo(12, -136); ctx.lineTo(18, -150); ctx.lineTo(14, -128); ctx.lineTo(-14, -128); ctx.closePath(); ctx.fill(); ctx.restore();
}
function bgHold(a, b, t) {   // 3) the throne room
  stoneWall(a, b, '#36303c', '#1e1a22');
  ctx.fillStyle = '#18121a'; ctx.fillRect(a, -220, b - a, 370);
  for (let x = Math.floor((camX - 300) / 200) * 200 + 100; x < camX + 900; x += 200) { const sx = x - camX; if (sx < a - 40 || sx > b + 40) continue;   // pillars
    ctx.fillStyle = '#463e4c'; ctx.fillRect(sx - 22, 140, 44, FB - 140); ctx.strokeStyle = '#120e14'; ctx.lineWidth = 3; ctx.strokeRect(sx - 22, 140, 44, FB - 140); ctx.fillStyle = 'rgba(255,255,255,.07)'; ctx.fillRect(sx - 16, 140, 8, FB - 140);
    ctx.fillStyle = '#52485a'; ctx.fillRect(sx - 30, 136, 60, 14); ctx.strokeRect(sx - 30, 136, 60, 14); }
  for (let x = Math.floor((camX - 300) / 400) * 400 + 200; x < camX + 900; x += 400) { const sx = x - camX; if (sx < a - 200 || sx > b + 200) continue; banner(sx, 170, t, Math.round(x / 400) + 3, '#3a1a6a'); torch(sx - 100, 330, t, x); }
  const tx = SX(2760, -0.05); if (tx > a - 100 && tx < b + 100) { glow(tx, SY(-0.05) - 90, 200, 0.25, '255,190,80'); throne(tx, SY(-0.05)); }
  stoneFloor(a, b, t, '#463c46', '#1c161c', 50);
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB, b - a, H); ctx.clip(); floorQuad(camX - 400, camX + 1200, 0.38, 0.62, 'rgba(130,16,26,.55)'); ctx.restore();
  for (let x = Math.floor((camX - 100) / 46) * 46; x < camX + 700; x += 46) { if (FALLING.has(x)) continue; const sx = x - camX; if (sx < a - 40 || sx > b + 40) continue; if (hash(x / 46 + 2) < 0.55) continue; const L = HANG_L(x), sw = 3 * Math.sin(t * 1.6 + x);
    ctx.strokeStyle = '#2a2420'; ctx.lineWidth = 2.5; ctx.setLineDash([5, 3]); ctx.beginPath(); ctx.moveTo(sx, 140); ctx.lineTo(sx + sw, 150 + L); ctx.stroke(); ctx.setLineDash([]); lampShape(sx + sw, 150 + L, 0.85, FLK(t, x));
    glow(sx + sw, 150 + L, 130, 0.16 * FLK(t, x), '255,200,110'); }
}
const FALLING = new Set(HZ.filter(h => h.type === 'stal').map(h => Math.round((E[h.who].at - 6) / 46) * 46));
function bgEscape(a, b, t) {   // 4) the courtyard and the gate out
  castleBack(a, b, t, 0.6);
  ctx.fillStyle = '#2a2530'; ctx.fillRect(a, 380, b - a, FB - 380); for (let x = Math.floor((camX - 100) / 60) * 60; x < camX + 700; x += 60) { const sx = x - camX; if (sx < a - 60 || sx > b + 60) continue; ctx.fillRect(sx, 352, 34, 30); }   // courtyard wall
  ctx.strokeStyle = '#18141c'; ctx.lineWidth = 2; for (let y = 400; y < FB; y += 34) { ctx.beginPath(); ctx.moveTo(a, y); ctx.lineTo(b, y); ctx.stroke(); }
  for (let x = Math.floor((camX - 300) / 340) * 340 + 100; x < camX + 900; x += 340) { const sx = x - camX; if (sx < a - 200 || sx > b + 200) continue; torch(sx, 440, t, x + 1); }
  stoneFloor(a, b, t, '#4a4048', '#1e181c');
  ctx.save(); ctx.beginPath(); ctx.rect(a, -220, b - a, H + 440); ctx.clip();
  for (let r = 0; r < 9; r++) floorQuad(FIN, FIN + 12, r * 0.2, r * 0.2 + 0.2, r % 2 ? '#111' : '#f4f4f4');
  const bx = SX(FIN + 6, -0.06); if (bx < b + 300 && bx > a - 400) {   // the open gate: cool moonlight beyond
    ctx.fillStyle = '#2a2530'; ctx.fillRect(bx - 40, 160, 260, FB - 160); ctx.strokeStyle = '#0e0a10'; ctx.lineWidth = 4; ctx.strokeRect(bx - 40, 160, 260, FB - 160);
    ctx.save(); ctx.beginPath(); ctx.moveTo(bx, FB); ctx.lineTo(bx, 300); ctx.quadraticCurveTo(bx + 90, 190, bx + 180, 300); ctx.lineTo(bx + 180, FB); ctx.closePath(); ctx.clip();
    const mg = ctx.createLinearGradient(0, 200, 0, FB); mg.addColorStop(0, '#2a4a7a'); mg.addColorStop(1, '#9fc8ff'); ctx.fillStyle = mg; ctx.fillRect(bx, 180, 180, FB - 180);
    ctx.fillStyle = '#f4f2e0'; blob(bx + 120, 270, 22); ctx.fillStyle = '#1a2a40'; ctx.beginPath(); ctx.moveTo(bx, FB); ctx.lineTo(bx + 60, 520); ctx.lineTo(bx + 120, 560); ctx.lineTo(bx + 180, 500); ctx.lineTo(bx + 180, FB); ctx.fill();
    ctx.strokeStyle = '#3a3a40'; ctx.lineWidth = 6; for (let x = bx + 10; x < bx + 180; x += 28) { ctx.beginPath(); ctx.moveTo(x, 196); ctx.lineTo(x, 230); ctx.stroke(); } ctx.restore();   // the raised portcullis
    ctx.strokeStyle = '#0e0a10'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(bx, FB); ctx.lineTo(bx, 300); ctx.quadraticCurveTo(bx + 90, 190, bx + 180, 300); ctx.lineTo(bx + 180, FB); ctx.stroke();
    glow(bx + 90, FB - 120, 260, 0.35, '150,200,255');
    ctx.fillStyle = '#5a3a1a'; ctx.beginPath(); roundRect(bx + 10, 120, 160, 50, 8); ctx.fill(); ctx.strokeStyle = '#1a0e06'; ctx.lineWidth = 4; ctx.stroke();
    ctx.fillStyle = '#ffe2a0'; ctx.font = FONT(30); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('ESCAPE', bx + 90, 146); }
  ctx.restore();
}
const BG = { deck: bgDeck, bridge: bgBridge, hold: bgHold, escape: bgEscape };
function drawZones(t) {
  for (const r of ZONES) { const a = Math.max(-140, r.x0 - camX), b = Math.min(W + 140, r.x1 - camX); if (b <= a) continue; ctx.save(); ctx.beginPath(); ctx.rect(a, -220, b - a, H + 440); ctx.clip(); BG[r.k](a, b, t); ctx.restore(); }
}
function caveMouths() {   // stone archways between the parts of the castle
  for (const x of [1500, 2350, 3150]) { const sx = x - camX; if (sx < -120 || sx > W + 120) continue;
    ctx.fillStyle = '#4a4250'; ctx.fillRect(sx - 46, -220, 28, FB + 230); ctx.fillRect(sx + 18, -220, 28, FB + 230);
    ctx.strokeStyle = '#120e14'; ctx.lineWidth = 3; ctx.strokeRect(sx - 46, -220, 28, FB + 230); ctx.strokeRect(sx + 18, -220, 28, FB + 230);
    for (let y = 0; y < FB; y += 40) { ctx.beginPath(); ctx.moveTo(sx - 46, y); ctx.lineTo(sx - 18, y); ctx.moveTo(sx + 18, y); ctx.lineTo(sx + 46, y); ctx.stroke(); } }
}

// ----------------------------------------------- hazards
function dragon(x, y, s, t, flip = 1) {   // claws at (x, y); body above
  ctx.save(); ctx.translate(x, y); ctx.scale(s * flip, s); const fl = Math.sin(t * 14);
  ctx.lineJoin = 'round'; ctx.strokeStyle = '#0a0404'; ctx.lineWidth = 3;
  const wing = (d) => { ctx.fillStyle = '#4a0e12'; ctx.beginPath(); ctx.moveTo(0, -70); ctx.lineTo(d * 60, -120 - 50 * fl); ctx.lineTo(d * 120, -90 - 70 * fl); ctx.lineTo(d * 96, -70 - 20 * fl); ctx.lineTo(d * 110, -40 - 30 * fl); ctx.lineTo(d * 70, -50); ctx.lineTo(d * 66, -30 - 10 * fl); ctx.lineTo(d * 30, -50); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = '#2a0608'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(0, -70); ctx.lineTo(d * 96, -70 - 20 * fl); ctx.moveTo(0, -70); ctx.lineTo(d * 66, -30 - 10 * fl); ctx.stroke(); ctx.strokeStyle = '#0a0404'; ctx.lineWidth = 3; };
  wing(-1);
  ctx.fillStyle = '#7a1a1c'; ctx.beginPath(); ctx.moveTo(-50, -70); ctx.quadraticCurveTo(-120, -60, -150, -90 + 10 * Math.sin(t * 6)); ctx.quadraticCurveTo(-110, -46, -40, -50); ctx.closePath(); ctx.fill(); ctx.stroke();   // tail
  ctx.beginPath(); ctx.ellipse(0, -62, 56, 26, -0.15, 0, 2 * PI); ctx.fill(); ctx.stroke();   // body
  ctx.fillStyle = '#c8783a'; ctx.beginPath(); ctx.ellipse(4, -52, 38, 12, -0.15, 0, PI); ctx.fill();
  ctx.fillStyle = '#7a1a1c'; ctx.beginPath(); ctx.moveTo(40, -76); ctx.quadraticCurveTo(70, -100, 84, -96); ctx.lineTo(112, -88); ctx.lineTo(116, -76); ctx.lineTo(96, -70); ctx.quadraticCurveTo(70, -70, 46, -56); ctx.closePath(); ctx.fill(); ctx.stroke();   // neck and head
  ctx.fillStyle = '#2a0608'; ctx.beginPath(); ctx.moveTo(84, -100); ctx.lineTo(76, -118); ctx.lineTo(92, -102); ctx.fill(); ctx.beginPath(); ctx.moveTo(96, -96); ctx.lineTo(94, -114); ctx.lineTo(104, -94); ctx.fill();   // horns
  ctx.fillStyle = '#ffe04a'; ctx.beginPath(); ctx.ellipse(98, -88, 5, 3, 0, 0, 2 * PI); ctx.fill(); ctx.fillStyle = '#000'; ctx.fillRect(97, -91, 2, 6);
  glow(124, -74, 40, 0.6); flame(122, -74, 8, -22 - 6 * Math.sin(t * 20), t, 3);   // a lick of fire from the mouth
  ctx.strokeStyle = '#0a0404'; ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(-14, -44); ctx.lineTo(-10, -6); ctx.moveTo(18, -44); ctx.lineTo(16, -6); ctx.stroke();
  ctx.strokeStyle = '#7a1a1c'; ctx.lineWidth = 3.5; ctx.stroke();
  ctx.strokeStyle = '#e8dcc0'; ctx.lineWidth = 2.5; for (const cx of [-10, 16]) { ctx.beginPath(); ctx.moveTo(cx - 6, 0); ctx.lineTo(cx - 8, 6); ctx.moveTo(cx, -2); ctx.lineTo(cx, 6); ctx.moveTo(cx + 6, 0); ctx.lineTo(cx + 8, 6); ctx.stroke(); }
  wing(1);
  ctx.restore();
}
function splinter(x, y, r, a, col = '#6a4626') { ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.fillStyle = col; ctx.fillRect(-r, -r * 0.5, 2 * r, r); ctx.restore(); }
function hole(sx, sy, w, t) { ctx.fillStyle = '#1a0402'; ctx.beginPath(); ctx.ellipse(sx, sy, w, w * 0.28, 0, 0, 2 * PI); ctx.fill(); ctx.fillStyle = `rgba(255,110,20,${0.5 * FLK(t, 2)})`; ctx.beginPath(); ctx.ellipse(sx, sy + 2, w * 0.7, w * 0.17, 0, 0, 2 * PI); ctx.fill();
  ctx.fillStyle = '#4a4048'; for (let i = 0; i < 7; i++) { const a = i / 7 * 2 * PI; ctx.save(); ctx.translate(sx + Math.cos(a) * w, sy + Math.sin(a) * w * 0.28); ctx.rotate(a); ctx.fillRect(-6, -4, 12, 8); ctx.restore(); } }
function drawFloorMarks(t) {
  HZ.forEach(h => { const e = E[h.who], q = t - h.t, sx = SX(e.at, e.z), sy = SY(e.z); if (sx < -100 || sx > W + 100) return;
    if (h.type === 'bomb' && q < 0 && q > -1.0) { const k = (q + 1.0); ctx.fillStyle = `rgba(0,0,0,${0.4 * k})`; ctx.beginPath(); ctx.ellipse(sx, sy, 20 + 40 * k, 6 + 10 * k, 0, 0, 2 * PI); ctx.fill(); ctx.strokeStyle = `rgba(255,40,40,${0.75 * k})`; ctx.lineWidth = 3; ctx.stroke(); }
    if (h.type === 'geyser' && q > -0.9) { const k = clamp((q + 0.9) / 0.9), sh = q < 0 ? 3 * Math.sin(t * 50) : 0;
      if (q < 0) { ctx.strokeStyle = '#ff7a14'; ctx.lineWidth = 3; ctx.beginPath(); for (let i = 0; i < 6; i++) { const a = i / 6 * 2 * PI + 0.3; ctx.moveTo(sx + sh, sy); ctx.lineTo(sx + sh + 38 * k * Math.cos(a), sy + 11 * k * Math.sin(a)); } ctx.stroke();
        ctx.fillStyle = `rgba(255,140,30,${0.45 * k})`; ctx.beginPath(); ctx.ellipse(sx + sh, sy, 10 + 18 * k, 3 + 4 * k, 0, 0, 2 * PI); ctx.fill(); }
      else hole(sx, sy, 40, t); }
    if (h.type === 'stal' && q >= 0) { for (let i = 0; i < 7; i++) splinter(sx - 40 + i * 13, sy - 4 + 6 * hash(i + h.t), 6, (hash(i + 3) - 0.5) * 1.6, i % 2 ? '#2a2018' : '#efe2c4'); } });
}
function fireColumn(x, base, hh, t) {   // a jet of fire roaring up through the trapdoor
  if (hh <= 2) return; glow(x, base - hh * 0.5, 160, 0.5);
  for (let i = 0; i < 3; i++) flame(x - 14 + i * 14, base + 6, 26, hh * (0.8 + 0.25 * Math.sin(t * 13 + i)), t, i + 11);
}
function drawAirborne(t) {
  HZ.forEach(h => { const e = E[h.who], q = t - h.t, tx = SX(e.at, e.z), ty = SY(e.z) - 118;
    if (h.type === 'bomb') { const f = h.fly; if (q < -f || q > 1.6) return;
      if (q < 0) { const k = (q + f) / f; dragon(lerp(tx - 170, tx + 4, k), lerp(ty - 260, ty - 6, inQ(k)), 1.05, t); }
      else if (h.who === 'miss') { dragon(tx + 30 + 240 * q, ty - 10 - 320 * q, 1.05, t); }
      else { ctx.save(); ctx.globalAlpha = clamp(1 - (q - 0.9) / 0.4); dragon(tx + 4 + 20 * q, ty - 20 - 330 * inQ(q / 1.2) - 50 * q + 62, 1.05, t); ctx.restore(); } }
    if (h.type === 'geyser' && q >= -0.1 && q < 1.2) { const sy = SY(e.z), hh = 230 * outQ(clamp((q + 0.1) / 0.2)) * (q < 0.15 ? 1 : clamp(1 - (q - 0.15) / 0.9));
      fireColumn(tx, sy, hh, t);
      for (let i = 0; i < 10; i++) { const a = -PI / 2 + (hash(i + 3) - 0.5) * 2.4, s = 120 + 140 * hash(i), qq = (q + 0.1) * 1.1; if (qq > 0.9) continue; ctx.fillStyle = `rgba(255,${140 + 80 * hash(i)},40,${0.9 * (1 - qq)})`; blob(tx + Math.cos(a) * s * qq, sy - 10 + Math.sin(a) * s * qq + 500 * qq * qq, 3.5); } }
    if (h.type === 'stal' && q > -1.2 && q < 0.05) { const x = Math.round((e.at - 6) / 46) * 46, sx = x - camX, L = HANG_L(x), sh = q < -0.35 ? 3 * Math.sin(t * 60) * clamp((q + 1.2) / 0.5) : 0;
      const yy = q < -0.35 ? 150 + L : 150 + L + inQ((q + 0.35) / 0.35) * (ty + 100 - 150 - L);
      ctx.strokeStyle = '#2a2420'; ctx.lineWidth = 2.5; ctx.setLineDash([5, 3]); ctx.beginPath(); ctx.moveTo(sx, 140); ctx.lineTo(sx + sh, q < -0.35 ? 150 + L : 150 + L * 0.5); ctx.stroke(); ctx.setLineDash([]); lampShape(sx + sh, yy, 1.5, 1);
      if (q > -0.8) glow(sx, yy + 60, 130, 0.4, '255,60,40'); }
    if (h.type === 'stal' && q >= 0 && q < 0.9) { dust(tx, SY(e.z), q / 0.9, '140,120,110'); for (let i = 0; i < 8; i++) { const a = -PI * hash(i + 1), s = 90 + 90 * hash(i + 4); splinter(tx + Math.cos(a) * s * q, SY(e.z) - 20 + Math.sin(a) * s * q + 400 * q * q, 4, i + q * 8, '#efe2c4'); } }
    if (h.type === 'plank' && q >= 0.35 && q < 1.3) { const k = clamp((q - 0.35) / 0.9), y0 = SY(1.0) + 30;   // the fiery splash in the moat
      for (let i = 0; i < 12; i++) { const a = -PI / 2 + (i - 5.5) * 0.24; ctx.fillStyle = `rgba(255,${120 + 100 * hash(i)},30,${0.85 * (1 - k)})`; blob(tx + Math.cos(a) * 100 * k, y0 + Math.sin(a) * 130 * k + 160 * k * k, 7 * (1 - k) + 3); }
      fireColumn(tx, SY(1.0) + 60, 160 * (1 - k), t); } });
}
function dust(x, y, q, rgb) { for (let i = 0; i < 8; i++) { ctx.fillStyle = `rgba(${rgb},${0.6 * (1 - q)})`; blob(x + (hash(i + 7) - 0.5) * 140 * (0.4 + q), y - 30 * q - 40 * hash(i + 2) * q, 12 + 18 * q); } }
function drawFlow(t) {   // the wall of fire that chases them
  const f = flowX(t); if (SX(f, 0) < -80) return;
  ctx.save(); ctx.beginPath(); ctx.rect(-100, -220, W + 200, H + 440); ctx.clip();
  const fx = SX(f, 0.8); const g = ctx.createLinearGradient(fx - 320, 0, fx + 30, 0); g.addColorStop(0, 'rgba(30,4,2,1)'); g.addColorStop(0.6, 'rgba(140,20,8,.97)'); g.addColorStop(1, 'rgba(255,110,20,.9)');
  ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-120, -220); ctx.lineTo(fx - 40, -220); for (let y = -220; y <= H + 220; y += 30) ctx.lineTo(fx + 14 * Math.sin(y * 0.04 + t * 7), y); ctx.lineTo(-120, H + 220); ctx.closePath(); ctx.fill();
  glow(fx, 650, 330, 0.45);
  for (let i = 0; i < 18; i++) { const yy = 150 + i * 48, n = i + Math.floor(t * 3); flame(fx - 20 + 10 * Math.sin(t * 5 + i), yy + 60, 34 + 8 * hash(n), 120 + 60 * hash(n + 3), t, i); }
  for (let i = 0; i < 20; i++) { const u = (t * 0.9 + hash(i)) % 1; ctx.fillStyle = `rgba(255,${150 + 90 * hash(i)},60,${1 - u})`; blob(fx + 10 + 140 * u * hash(i + 5), 900 - 800 * u - 100 * hash(i + 2), 2.5); }
  ctx.restore();
}

// ----------------------------------------------- overlays
function txt(s, x, y, size, col = '#fff', al = 'center', stroke = 7) { ctx.font = FONT(size); ctx.textAlign = al; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round'; if (stroke) { ctx.lineWidth = stroke; ctx.strokeStyle = '#0a0710'; ctx.strokeText(s, x, y); } ctx.fillStyle = col; ctx.fillText(s, x, y); }
function skull(x, y, r) { ctx.fillStyle = '#fff'; blob(x, y - 2, r); ctx.fillRect(x - r * 0.55, y + r * 0.4, r * 1.1, r * 0.6); ctx.fillStyle = '#0a0710'; blob(x - r * 0.38, y - 2, r * 0.27); blob(x + r * 0.38, y - 2, r * 0.27); ctx.fillRect(x - 1, y + r * 0.35, 2, r * 0.5); }
const HUD_T = 2.9;
function hud(t) {
  if (t < HUD_T) return; const n = left(t); let bmp = 0; for (const k of OUT_ORDER) if (t > OUT_AT[k] && t < OUT_AT[k] + 0.3) bmp = 1 - (t - OUT_AT[k]) / 0.3;
  ctx.save(); ctx.globalAlpha = seg(t, HUD_T, HUD_T + 0.2, lin); ctx.fillStyle = 'rgba(10,7,16,.55)'; ctx.beginPath(); roundRect(-20, 52, 200, 86, 16); ctx.fill();
  ctx.translate(22, 96); ctx.scale(1 + 0.25 * bmp, 1 + 0.25 * bmp); ctx.font = FONT(64); ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.lineWidth = 8; ctx.strokeStyle = '#0a0710'; ctx.lineJoin = 'round';
  const ns = String(n); ctx.strokeText(ns, 0, 0); ctx.fillStyle = '#fff'; ctx.fillText(ns, 0, 0); const w = ctx.measureText(ns).width; ctx.font = FONT(30); ctx.strokeText('LEFT', w + 10, 10); ctx.fillStyle = '#ff3346'; ctx.fillText('LEFT', w + 10, 10); ctx.restore();
  let row = 0; for (const k of OUT_ORDER.slice().reverse()) { const a = OUT_AT[k]; if (t < a || t > a + 2.6) continue; const kk = seg(t, a, a + 0.2, lin) * (1 - seg(t, a + 2.3, a + 2.6, lin)), y = 166 + row * 46; row++;
    ctx.save(); ctx.globalAlpha = kk; ctx.translate(-40 * (1 - kk), 0); ctx.font = FONT(26); const nm = M[k].full, w1 = ctx.measureText(nm).width, w2 = ctx.measureText(' OUT').width, pw = w1 + w2 + 64;
    ctx.fillStyle = '#120c18'; ctx.beginPath(); roundRect(10, y - 20, pw, 40, 20); ctx.fill(); ctx.strokeStyle = M[k].col; ctx.lineWidth = 3; ctx.stroke(); skull(34, y, 10);
    ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillStyle = M[k].col; ctx.fillText(nm, 52, y + 1); ctx.fillStyle = '#fff'; ctx.fillText(' OUT', 52 + w1, y + 1); ctx.restore(); }
}
function intro(t) {   // the stakes question, over the action from frame 1
  if (t > 3.1) return; const k = 1 - seg(t, 2.8, 3.1, lin), s = 1 + 0.18 * (1 - seg(t - OFF, 0, 0.25, outQ));
  ctx.save(); ctx.globalAlpha = k; ctx.translate(W / 2, 118); ctx.scale(s, s);
  txt('WHICH ZODIAC SIGN', 0, -54, 44, '#ffffff', 'center', 10); txt('SURVIVES THE', 0, -4, 36, '#ffffff', 'center', 9); txt('BURNING CASTLE?', 0, 50, 46, ACC, 'center', 10); ctx.restore();
}
function winCard(T) {
  const t0 = T_WIN + 0.35; if (T < t0) return; const k = seg(T, t0, t0 + 0.4, lin);
  ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(10,7,16,.45)'; ctx.fillRect(0, 0, W, 470);
  txt('ONLY ONE SURVIVED', W / 2, 190, 30, ACC, 'center', 6); const s = 1 + 0.2 * (1 - seg(T, t0, t0 + 0.4, outQ)); ctx.translate(W / 2, 262); ctx.scale(s, s); txt(M[WIN].full, 0, 0, 92, M[WIN].col, 'center', 12); ctx.restore();
  if (T > t0 + 0.5) { ctx.save(); ctx.globalAlpha = seg(T, t0 + 0.5, t0 + 0.9, lin); txt(M[SEC].full + ' WAS THIS CLOSE', W / 2, 340, 22, '#e8e0f0', 'center', 5); ctx.restore(); }
  if (T >= FREEZE) { const q = seg(T, FREEZE, FREEZE + 0.4, lin), b = 4 * Math.sin(T * 6); ctx.save(); ctx.globalAlpha = q;
    ctx.fillStyle = 'rgba(14,10,20,.92)'; ctx.beginPath(); roundRect(40, 380, W - 80, 170, 18); ctx.fill(); ctx.strokeStyle = ACC; ctx.lineWidth = 3; ctx.stroke();
    txt("WHAT'S YOUR SIGN?", W / 2, 430, 34, '#fff', 'center', 0); txt('COMMENT BELOW', W / 2, 490 + b, 30, ACC, 'center', 0);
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
  ctx.save(); ctx.translate(shk * Math.sin(t * 91), shk * Math.cos(t * 77)); ctx.translate(W / 2, lerp(600, 665, cw)); ctx.scale(ZOOM, ZOOM); ctx.translate(-W / 2, -PY);
  drawZones(t); deck(t, false); drawFloorMarks(t);
  const R = ORDER.map(k => runnerState(k, t)).sort((a, b) => a.z - b.z);
  for (const r of R) drawRunner(r, t);
  drawFlow(t); deck(t, true); caveMouths();
  for (const k of OUT_ORDER) if (t > OUT_AT[k] + 0.25 && E[k].how !== 'geyser' && E[k].how !== 'flow') { const sx = SX(E[k].at, E[k].z); if (sx > -40 && sx < W + 40) tagAt(sx, SY(E[k].z) - (E[k].how === 'plank' ? -10 : 14), k, true); }
  drawAirborne(t);
  const g = ctx.createRadialGradient(W / 2, H * 0.55, 200, W / 2, H * 0.55, 640); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(10,2,0,.6)'); ctx.fillStyle = g; ctx.fillRect(-300, -300, W + 600, H + 600);
  ctx.restore();
  embers(-50, W + 50, t, 22);
  if (t < 3.2) { const a = 0.5 + 0.5 * Math.sin(t * 7); const rg = ctx.createRadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 620); rg.addColorStop(0, 'rgba(255,0,0,0)'); rg.addColorStop(1, `rgba(255,20,20,${0.22 + 0.18 * a})`); ctx.fillStyle = rg; ctx.fillRect(0, 0, W, H); }   // red danger wash in the hook
  HZ.forEach(h => { const q = t - h.t; if ((h.type === 'bomb' || h.type === 'stal') && q > 0 && q < 0.14 && h.who !== 'miss') { ctx.fillStyle = `rgba(255,220,180,${0.35 * (1 - q / 0.14)})`; ctx.fillRect(0, 0, W, H); } });
  hud(t); intro(t); winCard(T);
}
