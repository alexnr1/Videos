
// ----------------------------------------------- scenery (a sinking submarine, deep at night)
const quad = (pts, fill, stroke, lw = 2) => { ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.closePath(); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.stroke(); } };
const floorQuad = (x0, x1, z0, z1, fill, stroke, lw) => quad([[SX(x0, z0), SY(z0)], [SX(x1, z0), SY(z0)], [SX(x1, z1), SY(z1)], [SX(x0, z1), SY(z1)]], fill, stroke, lw);
const FL = (t, i) => { const u = (t * 3.1 + hash(i) * 9) % 4.3; return u < 0.12 || (u > 0.25 && u < 0.33) ? 0.25 : 1; };   // a failing bulb
const ALARM = t => 0.5 + 0.5 * Math.sin(t * 5.2);
function tileFloor(a, b, t, c1, c2, cell = 70) {   // riveted steel deck plates
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB, b - a, H + 200 - FB); ctx.clip();
  const g = ctx.createLinearGradient(0, FB, 0, H); g.addColorStop(0, c1); g.addColorStop(1, c2); ctx.fillStyle = g; ctx.fillRect(a, FB, b - a, H + 200 - FB);
  for (let r = 0; r < 8; r++) for (let gx = Math.floor((camX - 300) / cell) * cell; gx < camX + 900; gx += cell) if (((gx / cell) + r) % 2 === 0) floorQuad(gx, gx + cell, r * 0.25, r * 0.25 + 0.25, 'rgba(160,200,255,.04)');
  ctx.strokeStyle = 'rgba(0,0,0,.45)'; ctx.lineWidth = 2;
  for (let r = 0; r <= 8; r += 2) { ctx.beginPath(); ctx.moveTo(a, SY(r * 0.25)); ctx.lineTo(b, SY(r * 0.25)); ctx.stroke(); }
  for (let gx = Math.floor((camX - 300) / cell) * cell; gx < camX + 900; gx += cell * 2) { ctx.beginPath(); ctx.moveTo(SX(gx, 0), SY(0)); ctx.lineTo(SX(gx, 2), SY(2)); ctx.stroke(); }
  ctx.fillStyle = 'rgba(200,220,240,.18)'; for (let r = 0; r <= 8; r += 2) for (let gx = Math.floor((camX - 300) / cell) * cell; gx < camX + 900; gx += cell * 2) blob(SX(gx + 8, r * 0.25 + 0.04), SY(r * 0.25 + 0.04), 2);
  // a thin layer of sloshing water
  ctx.fillStyle = 'rgba(40,120,200,.13)'; ctx.fillRect(a, FB, b - a, H + 200 - FB);
  for (let i = 0; i < 14; i++) { const x = camX - 300 + ((hash(i + 41) * 1200 - camX * 0.0) % 1200 + 1200) % 1200, z = 1.8 * hash(i + 6), sx = SX(x, z); if (sx < a - 30 || sx > b + 30) continue;
    ctx.strokeStyle = `rgba(150,210,255,${0.16 + 0.1 * Math.sin(t * 5 + i)})`; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.ellipse(sx, SY(z), 12 + 10 * ((t * 1.2 + hash(i)) % 1), 2.4, 0, 0, 2 * PI); ctx.stroke(); }
  ctx.restore();
}
function cageLamp(sx, y, t, i) {   // caged bulkhead light, failing
  const f = FL(t, i); ctx.fillStyle = '#1a2026'; ctx.fillRect(sx - 18, y - 6, 36, 8);
  ctx.fillStyle = `rgba(255,236,190,${0.3 + 0.7 * f})`; ctx.beginPath(); ctx.ellipse(sx, y + 10, 14, 11, 0, 0, 2 * PI); ctx.fill();
  ctx.strokeStyle = '#0c1014'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.ellipse(sx, y + 10, 15, 12, 0, 0, 2 * PI); ctx.moveTo(sx - 15, y + 10); ctx.lineTo(sx + 15, y + 10); ctx.moveTo(sx, y - 2); ctx.lineTo(sx, y + 22); ctx.stroke();
  const g = ctx.createRadialGradient(sx, y + 14, 6, sx, y + 120, 260); g.addColorStop(0, `rgba(255,230,180,${0.22 * f})`); g.addColorStop(1, 'rgba(255,230,180,0)'); ctx.fillStyle = g; ctx.fillRect(sx - 260, y, 520, FB - y + 260);
}
function alarmLamp(sx, y, t) {   // spinning red alarm light
  const a = ALARM(t); ctx.fillStyle = '#2a1012'; ctx.fillRect(sx - 14, y - 6, 28, 8);
  ctx.fillStyle = `rgb(${150 + 105 * a},${20 + 20 * a},${24})`; ctx.beginPath(); ctx.arc(sx, y + 2, 13, PI, 0); ctx.fill(); ctx.strokeStyle = '#0c0608'; ctx.lineWidth = 2.5; ctx.stroke();
  const ang = t * 6; ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (const d of [0, PI]) { const dx = Math.cos(ang + d); if (dx < -0.2) continue; const g = ctx.createLinearGradient(sx, y, sx + 300 * Math.sin(ang + d), y + 200); g.addColorStop(0, `rgba(255,30,30,${0.22 * (0.3 + 0.7 * dx)})`); g.addColorStop(1, 'rgba(255,30,30,0)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(sx, y); ctx.lineTo(sx + 340 * Math.sin(ang + d) - 90, y + 380); ctx.lineTo(sx + 340 * Math.sin(ang + d) + 90, y + 380); ctx.closePath(); ctx.fill(); }
  ctx.restore();
}
function pipes(a, b, y, n = 3) {   // runs of pipe along the wall
  for (let i = 0; i < n; i++) { const yy = y + i * 18, r = 6 - i; ctx.fillStyle = '#0c1116'; ctx.fillRect(a, yy - r - 2, b - a, 2 * r + 4); ctx.fillStyle = i === 1 ? '#7a5a2c' : '#4d5a66'; ctx.fillRect(a, yy - r, b - a, 2 * r); ctx.fillStyle = 'rgba(255,255,255,.18)'; ctx.fillRect(a, yy - r + 1, b - a, 2); }
  for (let x = Math.floor((camX - 100) / 150) * 150; x < camX + 700; x += 150) { const sx = x - camX; if (sx < a - 10 || sx > b + 10) continue; ctx.fillStyle = '#1a2026'; ctx.fillRect(sx, y - 10, 8, n * 18 + 6); }
}
function wallBase(a, b, wall, lower, ceil) {
  ctx.fillStyle = ceil; ctx.fillRect(a, -220, b - a, 370); ctx.fillStyle = 'rgba(0,0,0,.45)'; ctx.fillRect(a, 136, b - a, 14);
  ctx.fillStyle = wall; ctx.fillRect(a, 150, b - a, FB - 150); ctx.fillStyle = lower; ctx.fillRect(a, 450, b - a, FB - 450);
  ctx.fillStyle = 'rgba(0,0,0,.4)'; ctx.fillRect(a, 446, b - a, 6);
  for (let x = Math.floor((camX - 100) / 120) * 120; x < camX + 700; x += 120) { const sx = x - camX; if (sx < a - 10 || sx > b + 10) continue;   // hull ribs and rivets
    ctx.fillStyle = 'rgba(0,0,0,.35)'; ctx.fillRect(sx, 150, 5, FB - 150); ctx.fillStyle = 'rgba(255,255,255,.06)'; ctx.fillRect(sx + 5, 150, 2, FB - 150);
    ctx.fillStyle = 'rgba(200,220,240,.22)'; for (let y = 170; y < FB; y += 34) blob(sx + 14, y, 2.2); }
  pipes(a, b, 172);
  ctx.fillStyle = '#111820'; ctx.fillRect(a, -220, b - a, 300); for (let x = Math.floor((camX - 100) / 60) * 60; x < camX + 700; x += 60) { const sx = x - camX; if (sx < a || sx > b) continue; ctx.fillStyle = '#0a0f14'; ctx.fillRect(sx, 60, 4, 80); }
}
function porthole(sx, y, t, n) {   // a window on the deep sea
  ctx.save(); ctx.beginPath(); ctx.arc(sx, y, 34, 0, 2 * PI); ctx.clip();
  const g = ctx.createLinearGradient(0, y - 34, 0, y + 34); g.addColorStop(0, '#0b3550'); g.addColorStop(1, '#020c16'); ctx.fillStyle = g; ctx.fillRect(sx - 40, y - 40, 80, 80);
  for (let i = 0; i < 5; i++) { const by = y + 34 - ((t * 40 + hash(n * 5 + i) * 70) % 70); ctx.strokeStyle = 'rgba(170,230,255,.6)'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.arc(sx - 20 + 40 * hash(n + i), by, 2 + 2 * hash(i), 0, 2 * PI); ctx.stroke(); }
  if (n % 3 === 1) { const ex = sx + 60 - ((t * 22 + n * 13) % 120); ctx.fillStyle = '#ffd23f'; ctx.beginPath(); ctx.ellipse(ex, y + 4, 9, 6, 0, 0, 2 * PI); ctx.fill(); ctx.fillStyle = '#000'; ctx.beginPath(); ctx.ellipse(ex, y + 4, 2.5, 5.5, 0, 0, 2 * PI); ctx.fill(); }   // something huge looking in
  ctx.restore();
  ctx.strokeStyle = '#b08a3a'; ctx.lineWidth = 8; ctx.beginPath(); ctx.arc(sx, y, 36, 0, 2 * PI); ctx.stroke(); ctx.strokeStyle = '#0c0f12'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.arc(sx, y, 40, 0, 2 * PI); ctx.stroke(); ctx.beginPath(); ctx.arc(sx, y, 32, 0, 2 * PI); ctx.stroke();
  ctx.fillStyle = '#e0c070'; for (let i = 0; i < 8; i++) { const a = i / 8 * 2 * PI; blob(sx + 36 * Math.cos(a), y + 36 * Math.sin(a), 2); }
}
function torpedo(sx, y, s = 1) {
  ctx.save(); ctx.translate(sx, y); ctx.scale(s, s); ctx.fillStyle = '#5a6670'; ctx.strokeStyle = '#0c1014'; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.moveTo(-80, -12); ctx.lineTo(60, -12); ctx.quadraticCurveTo(92, -12, 92, 0); ctx.quadraticCurveTo(92, 12, 60, 12); ctx.lineTo(-80, 12); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#c8202a'; ctx.fillRect(40, -12, 10, 24); ctx.fillStyle = '#2a3238'; ctx.beginPath(); ctx.moveTo(-80, -12); ctx.lineTo(-98, -24); ctx.lineTo(-98, 24); ctx.lineTo(-80, 12); ctx.fill(); ctx.stroke();
  ctx.fillStyle = 'rgba(255,255,255,.2)'; ctx.fillRect(-76, -9, 130, 3); ctx.restore();
}
function leak(sx, y, t, dir = 1) {   // water spraying out of a cracked pipe
  ctx.strokeStyle = 'rgba(170,220,255,.55)'; ctx.lineCap = 'round';
  for (let i = 0; i < 6; i++) { const k = ((t * 3 + i / 6) % 1); ctx.lineWidth = 3 - 2 * k; ctx.beginPath(); ctx.moveTo(sx, y); const px = sx + dir * (40 + 70 * k), py = y + 160 * k * k + 10 * k; ctx.quadraticCurveTo(sx + dir * 30, y - 4, px, py); ctx.stroke(); }
  ctx.fillStyle = 'rgba(200,235,255,.5)'; for (let i = 0; i < 6; i++) { const k = ((t * 2.2 + hash(i)) % 1); blob(sx + dir * (60 + 50 * k), y + 30 + 180 * k * k, 2.5); }
}
function sign(sx, y, label, bg = '#7a1010', fg = '#ffd9d0', w = 170) { ctx.fillStyle = bg; ctx.fillRect(sx - w / 2, y - 18, w, 36); ctx.strokeStyle = '#0a0a0a'; ctx.lineWidth = 3; ctx.strokeRect(sx - w / 2, y - 18, w, 36); ctx.fillStyle = fg; ctx.font = FONT(21); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(label, sx, y + 1); }
function bgDeck(a, b, t) {   // 1) the torpedo room
  wallBase(a, b, '#2b3a48', '#1f2a35', '#111820');
  for (let x = Math.floor((camX - 300) / 300) * 300 + 150; x < camX + 900; x += 300) { const sx = x - camX; if (sx < a - 60 || sx > b + 60) continue; porthole(sx, 320, t, Math.round(x / 300)); }
  for (let x = Math.floor((camX - 300) / 400) * 400 + 300; x < camX + 900; x += 400) { const sx = x - camX; if (sx < a - 300 || sx > b + 300) continue; alarmLamp(sx, 152, t); }
  for (let x = Math.floor((camX - 300) / 400) * 400 + 100; x < camX + 900; x += 400) { const sx = x - camX; if (sx < a - 200 || sx > b + 200) continue; cageLamp(sx, 150, t, Math.round(x / 400)); }
  for (let x = Math.floor((camX - 200) / 640) * 640 + 420; x < camX + 900; x += 640) { const sx = SX(x, -0.05); if (sx < a - 120 || sx > b + 120) continue; ctx.fillStyle = '#1a2128'; ctx.fillRect(sx - 100, 488, 8, 112); ctx.fillRect(sx + 92, 488, 8, 112); torpedo(sx, 512, 1); torpedo(sx, 548, 1); torpedo(sx + 6, 584, 1); }
  for (let x = Math.floor((camX - 200) / 900) * 900 + 760; x < camX + 900; x += 900) { const sx = x - camX; if (sx < a - 160 || sx > b + 160) continue; leak(sx, 190, t, hash(x) > 0.5 ? 1 : -1); }
  const sx = 640 - camX; if (sx > a - 120 && sx < b + 120) sign(sx, 230, 'TORPEDO ROOM', '#7a1010', '#ffd9d0', 200);
  tileFloor(a, b, t, '#4a5866', '#1f2730');
}
function engine(sx, t, n) {   // a big diesel block with pistons
  ctx.fillStyle = '#1b232b'; ctx.fillRect(sx - 90, 300, 180, FB - 300); ctx.strokeStyle = '#0a0e12'; ctx.lineWidth = 3; ctx.strokeRect(sx - 90, 300, 180, FB - 300);
  for (let i = 0; i < 3; i++) { const px = sx - 60 + i * 60, py = 260 + 18 * Math.sin(t * 9 + i * 2.1 + n); ctx.fillStyle = '#5e6a74'; ctx.fillRect(px - 14, py, 28, 60); ctx.strokeRect(px - 14, py, 28, 60); ctx.fillStyle = '#2a3238'; ctx.fillRect(px - 20, 300, 40, 14); }
  for (let i = 0; i < 2; i++) { const gx = sx - 40 + i * 80, gy = 380; ctx.fillStyle = '#e6e0cc'; blob(gx, gy, 18); ctx.strokeStyle = '#0a0e12'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(gx, gy, 18, 0, 2 * PI); ctx.stroke();
    const a = -PI * 0.8 + PI * 1.6 * (0.85 + 0.12 * Math.sin(t * 23 + i * 3 + n)); ctx.strokeStyle = '#c8202a'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(gx, gy); ctx.lineTo(gx + 14 * Math.cos(a - PI / 2), gy + 14 * Math.sin(a - PI / 2)); ctx.stroke();
    ctx.fillStyle = 'rgba(200,30,40,.5)'; ctx.beginPath(); ctx.arc(gx, gy, 16, -PI * 0.2, PI * 0.1); ctx.lineTo(gx, gy); ctx.fill(); }
  const pk = (t * 0.9 + hash(n)) % 1; ctx.fillStyle = `rgba(220,230,240,${0.35 * (1 - pk)})`; blob(sx + 70, 290 - 90 * pk, 14 + 30 * pk); blob(sx + 50, 280 - 70 * pk, 10 + 20 * pk);   // steam
}
function bgBridge(a, b, t) {   // 2) the engine room: grates over the flooded bilge
  ctx.fillStyle = '#0a1016'; ctx.fillRect(a, -220, b - a, H + 440);
  wallBase(a, b, '#26313b', '#1b242c', '#0e141a');
  for (let x = Math.floor((camX - 300) / 320) * 320 + 120; x < camX + 900; x += 320) { const sx = x - camX; if (sx < a - 120 || sx > b + 120) continue; engine(sx, t, Math.round(x / 320)); }
  for (let x = Math.floor((camX - 300) / 400) * 400 + 260; x < camX + 900; x += 400) { const sx = x - camX; if (sx < a - 300 || sx > b + 300) continue; alarmLamp(sx, 152, t + 0.4); }
  const sx = 1740 - camX; if (sx > a - 120 && sx < b + 120) sign(sx, 230, 'ENGINE ROOM', '#c8a020', '#141008', 190);
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB, b - a, H + 200); ctx.clip();   // the bilge water under the grates
  const g = ctx.createLinearGradient(0, FB, 0, H); g.addColorStop(0, '#0a2a42'); g.addColorStop(1, '#020a12'); ctx.fillStyle = g; ctx.fillRect(a, FB, b - a, H + 200);
  ctx.strokeStyle = 'rgba(140,210,255,.25)'; ctx.lineWidth = 2; for (let r = 0; r < 6; r++) { const y = FB + 40 + r * 60; ctx.beginPath(); for (let x = a; x <= b; x += 12) { const yy = y + 5 * Math.sin(x * 0.04 + t * 3 + r); if (x === a) ctx.moveTo(x, yy); else ctx.lineTo(x, yy); } ctx.stroke(); }
  ctx.restore();
}
function deck(t, front) {     // the rusty floor grates over the bilge
  const x0 = 1500, x1 = 2350;
  if (!front) {
    for (let x = x0; x < x1; x += 40) { if (SX(x + 40, 0) < -60 || SX(x, 1) > W + 60) continue;
      const hz = HZ.find(h => h.type === 'plank' && Math.floor(E[h.who].at / 40) * 40 === x); let dy = 0, al = 1;
      if (hz) { const q = t - hz.t; if (q >= 0) { dy = 700 * q * q; al = clamp(1 - q / 0.7); } }
      if (al <= 0) continue; ctx.save(); ctx.globalAlpha = al; ctx.translate(0, dy);
      floorQuad(x + 1, x + 39, 0, 1, (x / 40) % 2 ? '#4e5660' : '#454c55', '#0e1216', 2);
      ctx.strokeStyle = 'rgba(0,0,0,.45)'; ctx.lineWidth = 2; for (let z = 0.1; z < 1; z += 0.15) { ctx.beginPath(); ctx.moveTo(SX(x + 4, z), SY(z)); ctx.lineTo(SX(x + 36, z), SY(z)); ctx.stroke(); }
      if (hash(x / 40 + 3) > 0.6) { ctx.fillStyle = 'rgba(150,70,20,.35)'; ctx.beginPath(); ctx.ellipse(SX(x + 20, 0.5), SY(0.5), 14, 8, 0, 0, 2 * PI); ctx.fill(); }   // rust
      if (hz && t > hz.t - 0.6) { ctx.strokeStyle = '#05080a'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(SX(x + 10, 0.1), SY(0.1)); ctx.lineTo(SX(x + 26, 0.4), SY(0.4)); ctx.lineTo(SX(x + 14, 0.6), SY(0.6)); ctx.lineTo(SX(x + 30, 0.95), SY(0.95)); ctx.stroke(); }
      ctx.restore(); }
    quad([[SX(x0, 1), SY(1)], [SX(x1, 1), SY(1)], [SX(x1, 1), SY(1) + 14], [SX(x0, 1), SY(1) + 14]], '#262c32');
  }
  if (front) { const zr = 1.06;   // a chain rail
    for (let x = x0; x < x1; x += 170) { const sx = SX(x, zr), sy = SY(zr); if (sx < -200 || sx > W + 40) continue; ctx.fillStyle = '#3a4248'; ctx.fillRect(sx - 3, sy - 60, 6, 64);
      ctx.strokeStyle = '#c8a020'; ctx.lineWidth = 5; ctx.setLineDash([7, 5]); ctx.beginPath(); ctx.moveTo(sx, sy - 52); ctx.quadraticCurveTo(sx + 85, sy - 34, sx + 170, sy - 52); ctx.stroke(); ctx.setLineDash([]); } }
}
const lampShape = (sx, y, s = 1, on = 1) => { ctx.save(); ctx.translate(sx, y); ctx.scale(s, s);   // a heavy caged lamp on a chain
  ctx.fillStyle = '#3a4248'; ctx.strokeStyle = '#0c1014'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(-22, 0); ctx.lineTo(-16, -18); ctx.lineTo(16, -18); ctx.lineTo(22, 0); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.fillStyle = `rgba(255,${200 + 40 * on},${150 + 30 * on},${0.35 + 0.65 * on})`; ctx.beginPath(); ctx.arc(0, 2, 15, 0, PI); ctx.fill();
  ctx.strokeStyle = '#0c1014'; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(0, 2, 16, 0, PI); ctx.moveTo(-8, 2); ctx.lineTo(-8, 16); ctx.moveTo(8, 2); ctx.lineTo(8, 16); ctx.stroke(); ctx.restore(); };
const HANG_L = x => 14 + 36 * hash(x / 46 + 5);
function sonar(sx, y, t, n) {
  ctx.fillStyle = '#0b1210'; ctx.fillRect(sx - 52, y - 52, 104, 104); ctx.strokeStyle = '#3a4448'; ctx.lineWidth = 5; ctx.strokeRect(sx - 52, y - 52, 104, 104);
  ctx.strokeStyle = 'rgba(70,255,140,.35)'; ctx.lineWidth = 1.5; for (const r of [14, 28, 42]) { ctx.beginPath(); ctx.arc(sx, y, r, 0, 2 * PI); ctx.stroke(); }
  const a = t * 2.4 + n; ctx.save(); ctx.beginPath(); ctx.arc(sx, y, 44, 0, 2 * PI); ctx.clip(); ctx.fillStyle = 'rgba(70,255,140,.28)'; ctx.beginPath(); ctx.moveTo(sx, y); ctx.arc(sx, y, 44, a - 0.7, a); ctx.closePath(); ctx.fill(); ctx.restore();
  ctx.strokeStyle = '#46ff8c'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(sx, y); ctx.lineTo(sx + 44 * Math.cos(a), y + 44 * Math.sin(a)); ctx.stroke();
  const ba = 0.9 + n, d = ((a - ba) % (2 * PI) + 2 * PI) % (2 * PI); ctx.fillStyle = `rgba(255,60,60,${clamp(1 - d / 3)})`; blob(sx + 26 * Math.cos(ba), y + 26 * Math.sin(ba), 6);   // the thing out there
}
function bgHold(a, b, t) {   // 3) the control room
  ctx.fillStyle = '#18222b'; ctx.fillRect(a, -220, b - a, FB + 220);
  wallBase(a, b, '#233040', '#192431', '#0e141a');
  for (let x = Math.floor((camX - 300) / 300) * 300 + 140; x < camX + 900; x += 300) { const sx = x - camX; if (sx < a - 120 || sx > b + 120) continue; sonar(sx, 330, t, Math.round(x / 300));
    ctx.fillStyle = '#1a2229'; ctx.fillRect(sx - 70, 440, 140, FB - 440); ctx.strokeStyle = '#0a0e12'; ctx.lineWidth = 3; ctx.strokeRect(sx - 70, 440, 140, FB - 440);
    for (let i = 0; i < 6; i++) { const on = Math.sin(t * 7 + i * 1.7 + x) > 0; ctx.fillStyle = on ? ['#ff3b3b', '#46ff8c', '#ffd23f'][i % 3] : '#2a3238'; blob(sx - 50 + i * 20, 462, 5); } }
  for (let x = Math.floor((camX - 300) / 300) * 300 + 290; x < camX + 900; x += 300) { const sx = x - camX; if (sx < a - 60 || sx > b + 60) continue;   // periscope
    ctx.fillStyle = '#4d5a66'; ctx.fillRect(sx - 9, 60, 18, 400); ctx.strokeStyle = '#0a0e12'; ctx.lineWidth = 3; ctx.strokeRect(sx - 9, 60, 18, 400); ctx.fillStyle = '#2a3238'; ctx.fillRect(sx - 26, 400, 52, 34); ctx.strokeRect(sx - 26, 400, 52, 34); ctx.fillRect(sx - 40, 410, 14, 8); ctx.fillRect(sx + 26, 410, 14, 8); }
  const sx = 2600 - camX; if (sx > a - 120 && sx < b + 120) sign(sx, 230, 'CONTROL ROOM', '#123a2a', '#bfffd6', 200);
  tileFloor(a, b, t, '#3c4a58', '#18222b', 50);
  ctx.fillStyle = '#0e141a'; ctx.fillRect(a, -220, b - a, 370); ctx.fillStyle = '#070a0e'; ctx.fillRect(a, 136, b - a, 14);
  for (let x = Math.floor((camX - 100) / 46) * 46; x < camX + 700; x += 46) { if (FALLING.has(x)) continue; const sx = x - camX; if (sx < a - 30 || sx > b + 30) continue; if (hash(x / 46 + 2) < 0.45) continue; const L = HANG_L(x), sw = 3 * Math.sin(t * 1.6 + x);
    ctx.strokeStyle = '#59646a'; ctx.lineWidth = 2; ctx.setLineDash([4, 3]); ctx.beginPath(); ctx.moveTo(sx, 150); ctx.lineTo(sx + sw, 150 + L); ctx.stroke(); ctx.setLineDash([]); lampShape(sx + sw, 150 + L, 0.85, FL(t, x));
    const g = ctx.createRadialGradient(sx + sw, 150 + L + 10, 4, sx + sw, 150 + L + 60, 120); g.addColorStop(0, `rgba(255,230,180,${0.16 * FL(t, x)})`); g.addColorStop(1, 'rgba(255,230,180,0)'); ctx.fillStyle = g; ctx.fillRect(sx - 120, 150 + L, 240, 220); }
}
const FALLING = new Set(HZ.filter(h => h.type === 'stal').map(h => Math.round((E[h.who].at - 6) / 46) * 46));
function bgEscape(a, b, t) {   // 4) the escape trunk: a ladder up to the open hatch
  wallBase(a, b, '#2a3946', '#1e2a35', '#101820');
  for (let x = Math.floor((camX - 300) / 300) * 300 + 150; x < camX + 900; x += 300) { const sx = x - camX; if (sx < a - 60 || sx > b + 60) continue; porthole(sx, 320, t, Math.round(x / 300) + 7); }
  for (let x = Math.floor((camX - 300) / 400) * 400 + 300; x < camX + 900; x += 400) { const sx = x - camX; if (sx < a - 300 || sx > b + 300) continue; alarmLamp(sx, 152, t + 0.8); }
  tileFloor(a, b, t, '#4a5866', '#1f2730');
  ctx.save(); ctx.beginPath(); ctx.rect(a, -220, b - a, H + 440); ctx.clip();
  for (let r = 0; r < 9; r++) floorQuad(FIN, FIN + 12, r * 0.2, r * 0.2 + 0.2, r % 2 ? '#111' : '#f4f4f4');
  const bx = SX(FIN + 6, -0.06); if (bx < b + 300 && bx > a - 400) {
    const hx = bx + 60; ctx.save(); ctx.globalCompositeOperation = 'lighter';   // moonlight pouring down the hatch
    const lg = ctx.createLinearGradient(0, -200, 0, FB + 120); lg.addColorStop(0, 'rgba(190,230,255,.55)'); lg.addColorStop(1, 'rgba(190,230,255,0)'); ctx.fillStyle = lg;
    ctx.beginPath(); ctx.moveTo(hx - 50, -200); ctx.lineTo(hx + 50, -200); ctx.lineTo(hx + 150, FB + 120); ctx.lineTo(hx - 150, FB + 120); ctx.closePath(); ctx.fill(); ctx.restore();
    ctx.fillStyle = '#05080c'; ctx.beginPath(); ctx.ellipse(hx, 140, 60, 16, 0, 0, 2 * PI); ctx.fill(); ctx.strokeStyle = '#b08a3a'; ctx.lineWidth = 6; ctx.stroke();
    ctx.fillStyle = '#9fd8ff'; ctx.beginPath(); ctx.ellipse(hx, 140, 48, 11, 0, 0, 2 * PI); ctx.fill();
    ctx.strokeStyle = '#8a949c'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(hx - 34, 150); ctx.lineTo(hx - 34, FB); ctx.moveTo(hx + 34, 150); ctx.lineTo(hx + 34, FB); ctx.stroke();
    ctx.lineWidth = 4; for (let y = 180; y < FB; y += 34) { ctx.beginPath(); ctx.moveTo(hx - 34, y); ctx.lineTo(hx + 34, y); ctx.stroke(); }
    ctx.fillStyle = '#3a4044'; ctx.fillRect(bx - 4, FB - 170, 8, 170); ctx.fillRect(SX(FIN + 6, 1.06) - 4, SY(1.06) - 170, 8, 170);
    const gl = ctx.createRadialGradient(bx + 85, FB - 190, 10, bx + 85, FB - 190, 160); gl.addColorStop(0, 'rgba(60,255,120,.45)'); gl.addColorStop(1, 'rgba(60,255,120,0)'); ctx.fillStyle = gl; ctx.fillRect(bx - 80, FB - 350, 330, 320);
    ctx.fillStyle = '#0f8a3a'; ctx.beginPath(); roundRect(bx - 30, FB - 214, 230, 52, 10); ctx.fill(); ctx.strokeStyle = '#d8ffe4'; ctx.lineWidth = 4; ctx.stroke();
    ctx.fillStyle = '#eafff0'; ctx.font = FONT(30); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('ESCAPE', bx + 66, FB - 187); ctx.beginPath(); ctx.moveTo(bx + 158, FB - 176); ctx.lineTo(bx + 170, FB - 202); ctx.lineTo(bx + 182, FB - 176); ctx.fill(); }
  ctx.restore();
}
function drips(t) { ctx.fillStyle = 'rgba(170,215,255,.55)'; for (let i = 0; i < 18; i++) { const x = (hash(i) * 600 - 30), y = (hash(i + 3) * 900 + t * 520 * (0.7 + 0.3 * hash(i + 8))) % 900 + 60; ctx.beginPath(); ctx.ellipse(x, y, 1.6, 5, 0, 0, 2 * PI); ctx.fill(); } }
const BG = { deck: bgDeck, bridge: bgBridge, hold: bgHold, escape: bgEscape };
function drawZones(t) {
  for (const r of ZONES) { const a = Math.max(-140, r.x0 - camX), b = Math.min(W + 140, r.x1 - camX); if (b <= a) continue; ctx.save(); ctx.beginPath(); ctx.rect(a, -220, b - a, H + 440); ctx.clip(); BG[r.k](a, b, t); ctx.restore(); }
}
function caveMouths() {   // watertight bulkhead frames between compartments
  for (const x of [1500, 2350, 3150]) { const sx = x - camX; if (sx < -120 || sx > W + 120) continue;
    ctx.fillStyle = '#3a4650'; ctx.fillRect(sx - 44, 0, 26, FB + 10); ctx.fillRect(sx + 18, 0, 26, FB + 10); ctx.fillRect(sx - 48, 196, 96, 26);
    ctx.strokeStyle = '#0a0e12'; ctx.lineWidth = 3; ctx.strokeRect(sx - 44, 0, 26, FB + 10); ctx.strokeRect(sx + 18, 0, 26, FB + 10); ctx.strokeRect(sx - 48, 196, 96, 26);
    ctx.fillStyle = 'rgba(210,225,240,.35)'; for (let y = 30; y < FB; y += 40) { blob(sx - 31, y, 2.5); blob(sx + 31, y, 2.5); }
    ctx.fillStyle = '#c8202a'; ctx.fillRect(sx - 34, 228, 68, 20); ctx.fillStyle = '#ffe0e0'; ctx.font = FONT(13); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('SEAL', sx, 238); }
}

// ----------------------------------------------- hazards
function tentacle(pts, t, s = 1) {   // a kraken arm through the points (anchor first, tip last)
  const P = []; for (let i = 0; i < pts.length - 1; i++) for (let j = 0; j < 12; j++) { const u = j / 12, a = pts[i], b = pts[i + 1]; P.push([lerp(a[0], b[0], u), lerp(a[1], b[1], u)]); } P.push(pts[pts.length - 1]);
  const n = P.length, rad = i => s * lerp(26, 6, i / (n - 1));
  ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  for (let i = 0; i < n - 1; i++) { ctx.strokeStyle = '#120610'; ctx.lineWidth = 2 * rad(i) + 6; ctx.beginPath(); ctx.moveTo(P[i][0], P[i][1]); ctx.lineTo(P[i + 1][0], P[i + 1][1]); ctx.stroke(); }
  for (let i = 0; i < n - 1; i++) { ctx.strokeStyle = '#8c2f5e'; ctx.lineWidth = 2 * rad(i); ctx.beginPath(); ctx.moveTo(P[i][0], P[i][1]); ctx.lineTo(P[i + 1][0], P[i + 1][1]); ctx.stroke(); }
  for (let i = 0; i < n - 1; i++) { ctx.strokeStyle = 'rgba(255,150,200,.25)'; ctx.lineWidth = rad(i) * 0.6; ctx.beginPath(); ctx.moveTo(P[i][0] - rad(i) * 0.35, P[i][1] - rad(i) * 0.35); ctx.lineTo(P[i + 1][0] - rad(i) * 0.35, P[i + 1][1] - rad(i) * 0.35); ctx.stroke(); }
  for (let i = 3; i < n - 1; i += 3) { const dx = P[i + 1][0] - P[i][0], dy = P[i + 1][1] - P[i][1], L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L, r = rad(i);
    ctx.fillStyle = '#f2b6cf'; ctx.strokeStyle = '#4a1430'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.ellipse(P[i][0] + nx * r * 0.55, P[i][1] + ny * r * 0.55, r * 0.32, r * 0.24, Math.atan2(dy, dx), 0, 2 * PI); ctx.fill(); ctx.stroke(); }
  ctx.restore();
}
function armFromAbove(tx, ty, t, wig = 1) {   // anchor high above, a curl near the tip
  const ax = tx - 70, ay = -320, w = 40 * Math.sin(t * 5) * wig;
  tentacle([[ax, ay], [ax + 60 + w, lerp(ay, ty, 0.4)], [tx - 30 - w * 0.6, lerp(ay, ty, 0.78)], [tx, ty], [tx + 22, ty + 14 + 6 * Math.sin(t * 9)], [tx + 30, ty - 4]], t, 1);
}
function splinter(x, y, r, a, col = '#6d7a86') { ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.fillStyle = col; ctx.fillRect(-r, -r * 0.5, 2 * r, r); ctx.restore(); }
function hole(sx, sy, w, t) { ctx.fillStyle = '#031220'; ctx.beginPath(); ctx.ellipse(sx, sy, w, w * 0.28, 0, 0, 2 * PI); ctx.fill(); ctx.strokeStyle = 'rgba(140,210,255,.4)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(sx, sy + 1, w * (0.4 + 0.3 * ((t * 2) % 1)), w * 0.1, 0, 0, 2 * PI); ctx.stroke();
  ctx.fillStyle = '#5a6672'; for (let i = 0; i < 7; i++) { const a = i / 7 * 2 * PI; ctx.save(); ctx.translate(sx + Math.cos(a) * w, sy + Math.sin(a) * w * 0.28); ctx.rotate(a); ctx.fillRect(-6, -4, 12, 8); ctx.restore(); } }
function drawFloorMarks(t) {
  HZ.forEach(h => { const e = E[h.who], q = t - h.t, sx = SX(e.at, e.z), sy = SY(e.z); if (sx < -100 || sx > W + 100) return;
    if (h.type === 'bomb' && q < 0 && q > -1.0) { const k = (q + 1.0); ctx.fillStyle = `rgba(0,0,0,${0.35 * k})`; ctx.beginPath(); ctx.ellipse(sx, sy, 14 + 26 * k, 5 + 8 * k, 0, 0, 2 * PI); ctx.fill(); ctx.strokeStyle = `rgba(255,40,40,${0.7 * k})`; ctx.lineWidth = 3; ctx.stroke(); }
    if (h.type === 'geyser' && q > -0.9) { const k = clamp((q + 0.9) / 0.9), sh = q < 0 ? 3 * Math.sin(t * 50) : 0;
      if (q < 0) { ctx.strokeStyle = '#05080a'; ctx.lineWidth = 3; ctx.beginPath(); for (let i = 0; i < 6; i++) { const a = i / 6 * 2 * PI + 0.3; ctx.moveTo(sx + sh, sy); ctx.lineTo(sx + sh + 38 * k * Math.cos(a), sy + 11 * k * Math.sin(a)); } ctx.stroke();
        ctx.fillStyle = `rgba(120,200,255,${0.4 * k})`; ctx.beginPath(); ctx.ellipse(sx + sh, sy, 10 + 18 * k, 3 + 4 * k, 0, 0, 2 * PI); ctx.fill();
        for (let i = 0; i < 4; i++) { const u = (t * 3 + i / 4) % 1; ctx.fillStyle = `rgba(200,235,255,${0.7 * k * (1 - u)})`; blob(sx + sh - 14 + i * 9, sy - 40 * u * k, 2.5); } }
      else hole(sx, sy, 40, t); }
    if (h.type === 'stal' && q >= 0) { for (let i = 0; i < 7; i++) splinter(sx - 40 + i * 13, sy - 4 + 6 * hash(i + h.t), 6, (hash(i + 3) - 0.5) * 1.6, i % 2 ? '#3a4248' : '#ffe0b0'); } });
}
function floorArm(x, base, hh, t) {   // a tentacle bursting up through the deck plates
  ctx.save(); ctx.beginPath(); ctx.rect(x - 120, base - 600, 240, 600); ctx.clip();
  const w = 14 * Math.sin(t * 12); tentacle([[x, base + 30], [x - 10 + w, base - hh * 0.45], [x + 8 - w, base - hh * 0.85], [x + 26, base - hh - 8], [x + 34, base - hh + 12]], t, 0.95);
  ctx.restore();
}
function drawAirborne(t) {
  HZ.forEach(h => { const e = E[h.who], q = t - h.t, tx = SX(e.at, e.z), ty = SY(e.z) - 70;
    if (h.type === 'bomb') { const f = h.fly; if (q < -f || q > 1.6) return;
      if (q < 0) { const k = (q + f) / f; armFromAbove(lerp(tx - 150, tx + 6, k), lerp(ty - 230, ty - 10, inQ(k)), t); }
      else if (h.who === 'miss') { armFromAbove(tx + 30 + 160 * q, ty - 10 - 360 * q, t); }
      else { ctx.save(); ctx.globalAlpha = clamp(1 - (q - 0.9) / 0.4); armFromAbove(tx + 2 + 20 * q, ty - 20 - 330 * inQ(q / 1.2) - 50 * q, t, 0.5); ctx.restore(); } }
    if (h.type === 'geyser' && q >= -0.1 && q < 1.2) { const sy = SY(e.z), hh = 130 * outQ(clamp((q + 0.1) / 0.2)) * (q < 0.15 ? 1 : clamp(1 - (q - 0.15) / 0.9));
      floorArm(tx + 6, sy, Math.max(0, hh + (q > 0.15 ? -420 * (q - 0.15) * (q - 0.15) : 0) + 60), t);
      for (let i = 0; i < 10; i++) { const a = -PI / 2 + (hash(i + 3) - 0.5) * 2.4, s = 120 + 140 * hash(i), qq = (q + 0.1) * 1.1; if (qq > 0.9) continue; ctx.fillStyle = `rgba(190,230,255,${0.8 * (1 - qq)})`; blob(tx + Math.cos(a) * s * qq, sy - 10 + Math.sin(a) * s * qq + 500 * qq * qq, 4); } }
    if (h.type === 'stal' && q > -1.2 && q < 0.05) { const x = Math.round((e.at - 6) / 46) * 46, sx = x - camX, L = HANG_L(x), sh = q < -0.35 ? 3 * Math.sin(t * 60) * clamp((q + 1.2) / 0.5) : 0;
      const yy = q < -0.35 ? 150 + L : 150 + L + inQ((q + 0.35) / 0.35) * (ty + 30 - 150 - L);
      ctx.strokeStyle = '#59646a'; ctx.lineWidth = 2; ctx.setLineDash([4, 3]); ctx.beginPath(); ctx.moveTo(sx, 150); ctx.lineTo(sx + sh, q < -0.35 ? 150 + L : 150 + L * 0.5); ctx.stroke(); ctx.setLineDash([]); lampShape(sx + sh, yy, 1.5, Math.sin(t * 40) > 0 ? 1 : 0.2);
      if (q > -0.8) { const g = ctx.createRadialGradient(sx, yy, 4, sx, yy + 80, 120); g.addColorStop(0, 'rgba(255,60,40,.4)'); g.addColorStop(1, 'rgba(255,60,40,0)'); ctx.fillStyle = g; ctx.fillRect(sx - 120, yy - 20, 240, 240); } }
    if (h.type === 'stal' && q >= 0 && q < 0.9) { dust(tx, SY(e.z), q / 0.9, '190,215,240'); for (let i = 0; i < 8; i++) { const a = -PI * hash(i + 1), s = 90 + 90 * hash(i + 4); splinter(tx + Math.cos(a) * s * q, SY(e.z) - 20 + Math.sin(a) * s * q + 400 * q * q, 4, i + q * 8, '#ffe8c0'); } }
    if (h.type === 'plank' && q >= 0.35 && q < 1.3) { const k = clamp((q - 0.35) / 0.9), y0 = SY(1.0) + 30; ctx.fillStyle = `rgba(190,230,255,${0.75 * (1 - k)})`;   // the splash
      for (let i = 0; i < 12; i++) { const a = -PI / 2 + (i - 5.5) * 0.24; blob(tx + Math.cos(a) * 100 * k, y0 + Math.sin(a) * 130 * k + 160 * k * k, 7 * (1 - k) + 3); } } });
}
function dust(x, y, q, rgb) { for (let i = 0; i < 8; i++) { ctx.fillStyle = `rgba(${rgb},${0.6 * (1 - q)})`; blob(x + (hash(i + 7) - 0.5) * 140 * (0.4 + q), y - 30 * q - 40 * hash(i + 2) * q, 12 + 18 * q); } }
function drawFlow(t) {   // the flood that chases them: a wall of black water with foam on its face
  const f = flowX(t); if (SX(f, 0) < -80) return;
  ctx.save(); ctx.beginPath(); ctx.rect(-100, -220, W + 200, H + 440); ctx.clip();
  const fx = SX(f, 0.8), top = 250; const g = ctx.createLinearGradient(fx - 300, 0, fx + 20, 0); g.addColorStop(0, 'rgba(2,14,26,1)'); g.addColorStop(0.8, 'rgba(8,40,70,.96)'); g.addColorStop(1, 'rgba(30,90,140,.85)');
  ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-120, top); for (let x = -120; x <= fx; x += 20) ctx.lineTo(x, top + 18 * Math.sin(x * 0.03 + t * 4));
  ctx.quadraticCurveTo(fx + 60, top - 20, fx + 20, top + 120); for (let y = top + 120; y <= H + 220; y += 40) ctx.lineTo(fx + 8 * Math.sin(y * 0.05 + t * 6), y); ctx.lineTo(-120, H + 220); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = '#03080e'; ctx.lineWidth = 4; ctx.stroke();
  for (let i = 0; i < 16; i++) { const yy = top - 10 + i * 50, wob = 10 * Math.sin(t * 7 + i * 1.7); ctx.fillStyle = `rgba(225,245,255,${0.75 - 0.03 * i})`; blob(fx + 6 + wob, yy, 16 + 6 * Math.sin(t * 5 + i)); blob(fx - 18 + wob, yy + 22, 10); }
  for (let i = 0; i < 12; i++) { const u = (t * 0.8 + hash(i)) % 1; ctx.strokeStyle = `rgba(190,230,255,${0.5 * (1 - u)})`; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.arc(fx - 40 - 200 * hash(i + 9), H - 100 - 600 * u, 3 + 4 * hash(i), 0, 2 * PI); ctx.stroke(); }
  for (let i = 0; i < 8; i++) { const sx = fx + 10 + 60 * ((t * 1.7 + hash(i)) % 1), sy = top + 40 + 90 * hash(i + 3) - 50 * ((t * 1.7 + hash(i)) % 1); ctx.fillStyle = 'rgba(225,245,255,.6)'; blob(sx, sy, 4); }   // spray
  ctx.restore();
}

// ----------------------------------------------- overlays
function txt(s, x, y, size, col = '#fff', al = 'center', stroke = 7) { ctx.font = FONT(size); ctx.textAlign = al; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round'; if (stroke) { ctx.lineWidth = stroke; ctx.strokeStyle = '#0a0710'; ctx.strokeText(s, x, y); } ctx.fillStyle = col; ctx.fillText(s, x, y); }
function skull(x, y, r) { ctx.fillStyle = '#fff'; blob(x, y - 2, r); ctx.fillRect(x - r * 0.55, y + r * 0.4, r * 1.1, r * 0.6); ctx.fillStyle = '#0a0710'; blob(x - r * 0.38, y - 2, r * 0.27); blob(x + r * 0.38, y - 2, r * 0.27); ctx.fillRect(x - 1, y + r * 0.35, 2, r * 0.5); }
const HUD_T = 2.9, ACC = '#ffcc33';
function hud(t) {
  if (t < HUD_T) return; const n = left(t); let bmp = 0; for (const k of OUT_ORDER) if (t > OUT_AT[k] && t < OUT_AT[k] + 0.3) bmp = 1 - (t - OUT_AT[k]) / 0.3;
  ctx.save(); ctx.globalAlpha = seg(t, HUD_T, HUD_T + 0.2, lin); ctx.fillStyle = 'rgba(10,7,16,.55)'; ctx.beginPath(); roundRect(-20, 52, 200, 86, 16); ctx.fill();
  ctx.translate(22, 96); ctx.scale(1 + 0.25 * bmp, 1 + 0.25 * bmp); ctx.font = FONT(64); ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.lineWidth = 8; ctx.strokeStyle = '#0a0710'; ctx.lineJoin = 'round';
  const ns = String(n); ctx.strokeText(ns, 0, 0); ctx.fillStyle = '#fff'; ctx.fillText(ns, 0, 0); const w = ctx.measureText(ns).width; ctx.font = FONT(30); ctx.strokeText('LEFT', w + 10, 10); ctx.fillStyle = '#ff3346'; ctx.fillText('LEFT', w + 10, 10); ctx.restore();
  // depth gauge: the sub keeps sinking
  const d = Math.round(180 + 21 * t); ctx.save(); ctx.globalAlpha = seg(t, HUD_T, HUD_T + 0.2, lin); ctx.fillStyle = 'rgba(10,7,16,.55)'; ctx.beginPath(); roundRect(W - 200, 60, 220, 50, 14); ctx.fill();
  ctx.font = FONT(26); ctx.textAlign = 'right'; ctx.textBaseline = 'middle'; ctx.lineWidth = 6; ctx.strokeStyle = '#0a0710'; ctx.strokeText('DEPTH ' + d + 'm', W - 16, 86); ctx.fillStyle = ALARM(t) > 0.5 ? '#ff4a4a' : '#ffb0b0'; ctx.fillText('DEPTH ' + d + 'm', W - 16, 86); ctx.restore();
  let row = 0; for (const k of OUT_ORDER.slice().reverse()) { const a = OUT_AT[k]; if (t < a || t > a + 2.6) continue; const kk = seg(t, a, a + 0.2, lin) * (1 - seg(t, a + 2.3, a + 2.6, lin)), y = 166 + row * 46; row++;
    ctx.save(); ctx.globalAlpha = kk; ctx.translate(-40 * (1 - kk), 0); ctx.font = FONT(26); const nm = M[k].full, w1 = ctx.measureText(nm).width, w2 = ctx.measureText(' OUT').width, pw = w1 + w2 + 64;
    ctx.fillStyle = '#120c18'; ctx.beginPath(); roundRect(10, y - 20, pw, 40, 20); ctx.fill(); ctx.strokeStyle = M[k].col; ctx.lineWidth = 3; ctx.stroke(); skull(34, y, 10);
    ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillStyle = M[k].col; ctx.fillText(nm, 52, y + 1); ctx.fillStyle = '#fff'; ctx.fillText(' OUT', 52 + w1, y + 1); ctx.restore(); }
}
function intro(t) {   // the stakes question, over the action from frame 1
  if (t > 3.1) return; const k = 1 - seg(t, 2.8, 3.1, lin), s = 1 + 0.18 * (1 - seg(t - OFF, 0, 0.25, outQ));
  ctx.save(); ctx.globalAlpha = k; ctx.translate(W / 2, 118); ctx.scale(s, s);
  txt('WHICH MONTH', 0, -54, 48, '#ffffff', 'center', 10); txt('ESCAPES THE', 0, -4, 36, '#ffffff', 'center', 9); txt('SINKING SUBMARINE?', 0, 50, 40, ACC, 'center', 10); ctx.restore();
}
function winCard(T) {
  const t0 = T_WIN + 0.35; if (T < t0) return; const k = seg(T, t0, t0 + 0.4, lin);
  ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(10,7,16,.45)'; ctx.fillRect(0, 0, W, 470);
  txt('ONLY ONE ESCAPED', W / 2, 190, 30, ACC, 'center', 6); const s = 1 + 0.2 * (1 - seg(T, t0, t0 + 0.4, outQ)); ctx.translate(W / 2, 262); ctx.scale(s, s); txt(M[WIN].full, 0, 0, 92, M[WIN].col, 'center', 12); ctx.restore();
  if (T > t0 + 0.5) { ctx.save(); ctx.globalAlpha = seg(T, t0 + 0.5, t0 + 0.9, lin); txt(M[SEC].full + ' WAS THIS CLOSE', W / 2, 340, 22, '#e8e0f0', 'center', 5); ctx.restore(); }
  if (T >= FREEZE) { const q = seg(T, FREEZE, FREEZE + 0.4, lin), b = 4 * Math.sin(T * 6); ctx.save(); ctx.globalAlpha = q;
    ctx.fillStyle = 'rgba(14,10,20,.92)'; ctx.beginPath(); roundRect(40, 380, W - 80, 170, 18); ctx.fill(); ctx.strokeStyle = ACC; ctx.lineWidth = 3; ctx.stroke();
    txt('WHAT MONTH ARE YOU?', W / 2, 430, 34, '#fff', 'center', 0); txt('COMMENT BELOW', W / 2, 490 + b, 30, ACC, 'center', 0);
    ctx.fillStyle = ACC; ctx.beginPath(); ctx.moveTo(W / 2 - 12, 516 + b); ctx.lineTo(W / 2 + 12, 516 + b); ctx.lineTo(W / 2, 532 + b); ctx.fill(); ctx.restore(); }
}

// ======================================================= one frame (Tc = clip time; the race clock runs OFF ahead)
function frame(Tc) {
  const T = Tc + OFF, t = Math.min(T, FREEZE);
  ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.fillStyle = '#05070f'; ctx.fillRect(0, 0, W, H);
  camX = camAt(t);
  // opening close-up on the front of the pack, then pull out after the first elimination
  const cw = 1 - seg(t, 3.65, 4.5), fx = (xAt(LINE[1], t) + xAt(LINE[2], t)) / 2;
  if (cw > 0) { camX = lerp(camX, fx - SL * 0.5 + 40 - W / 2 + 10, cw); ZOOM = lerp(ZOOM, 1.8, cw); }
  const PY = lerp(700, 690, cw);
  let shk = 0; HZ.forEach(h => { const q = t - h.t; if (q > 0 && q < 0.4) shk += (h.type === 'stal' ? 9 : h.type === 'flow' ? 0 : 6) * (1 - q / 0.4); });
  for (const ft of [10.4, 22.6]) { const q = t - ft; if (q > 0 && q < 0.7) shk += 7 * (1 - q / 0.7); }   // hull groans
  ctx.save(); ctx.translate(shk * Math.sin(t * 91), shk * Math.cos(t * 77)); ctx.translate(W / 2, lerp(600, 665, cw)); ctx.rotate(0.022 * Math.sin(t * 0.7)); ctx.scale(ZOOM, ZOOM); ctx.translate(-W / 2, -PY);
  drawZones(t); deck(t, false); drawFloorMarks(t);
  const R = ORDER.map(k => runnerState(k, t)).sort((a, b) => a.z - b.z);
  for (const r of R) drawRunner(r, t);
  drawFlow(t); deck(t, true); caveMouths();
  for (const k of OUT_ORDER) if (t > OUT_AT[k] + 0.25 && E[k].how !== 'geyser' && E[k].how !== 'flow') { const sx = SX(E[k].at, E[k].z); if (sx > -40 && sx < W + 40) tagAt(sx, SY(E[k].z) - (E[k].how === 'plank' ? -10 : 14), k, true); }
  drawAirborne(t);
  const g = ctx.createRadialGradient(W / 2, H * 0.55, 200, W / 2, H * 0.55, 640); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,4,12,.62)'); ctx.fillStyle = g; ctx.fillRect(-300, -300, W + 600, H + 600);
  ctx.restore();
  drips(t);
  if (t < T_WIN) { const a = ALARM(t); const rg = ctx.createRadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 620); rg.addColorStop(0, 'rgba(255,0,0,0)'); rg.addColorStop(1, `rgba(255,20,20,${0.08 + 0.16 * a * (t < 3 ? 1.6 : 1)})`); ctx.fillStyle = rg; ctx.fillRect(0, 0, W, H); }   // red alarm wash
  HZ.forEach(h => { const q = t - h.t; if ((h.type === 'bomb' || h.type === 'stal') && q > 0 && q < 0.14 && h.who !== 'miss') { ctx.fillStyle = `rgba(255,220,220,${0.35 * (1 - q / 0.14)})`; ctx.fillRect(0, 0, W, H); } });
  hud(t); intro(t); winCard(T);
}
