
// ---------------------------------------------------------------- the amphitheatre
function pine(x, y, s = 1, col = '#2a3a22') { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.strokeStyle = '#3a2818'; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(10, -80, -6, -150); ctx.stroke(); ctx.fillStyle = col; ctx.beginPath(); ctx.ellipse(-6, -160, 80, 26, 0, 0, 2 * PI); ctx.ellipse(-40, -150, 40, 18, 0, 0, 2 * PI); ctx.ellipse(30, -152, 46, 18, 0, 0, 2 * PI); ctx.fill(); ctx.strokeStyle = OL; ctx.lineWidth = 2.5; ctx.stroke(); ctx.fillStyle = 'rgba(255,220,150,.18)'; ctx.beginPath(); ctx.ellipse(10, -172, 50, 10, 0, 0, 2 * PI); ctx.fill(); ctx.restore(); }
function amphOut(t, id, u) {
  skyG([[0, '#4a5a8a'], [0.5, '#d8a070'], [1, '#f8d090']], -60, 360); bloom(860, 250, 260, '255,190,110', 0.4); birds(t, 6, 200, 40, 600, 80, 1);
  // the curved outer wall with blind arches, the double stairs
  ctx.save(); ctx.beginPath(); ctx.moveTo(-60, 380); ctx.lineTo(-60, 210); ctx.quadraticCurveTo(480, 150, 1020, 210); ctx.lineTo(1020, 380); ctx.closePath(); ctx.fillStyle = TEX.plaster; ctx.fill(); ctx.fillStyle = 'rgba(200,120,60,.35)'; ctx.fill(); ctx.clip();
  for (let i = 0; i < 16; i++) { const x = -40 + i * 70, y = 210 - 60 * Math.sin(PI * clamp((x + 60) / 1080)); ctx.beginPath(); ctx.moveTo(x, 380); ctx.lineTo(x, y + 80); ctx.arc(x + 25, y + 80, 25, PI, 0); ctx.lineTo(x + 50, 380); ctx.closePath(); ctx.fillStyle = 'rgba(60,30,20,.55)'; ctx.fill(); }
  shadeRect(-60, 150, 1080, 230, 0.35); ctx.restore(); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-60, 210); ctx.quadraticCurveTo(480, 150, 1020, 210); ctx.stroke();
  for (const s of [-1, 1]) { const x0 = 480 + s * 34, x1 = 480 + s * 190; ctx.beginPath(); ctx.moveTo(x0, 250); ctx.lineTo(x1, 380); ctx.lineTo(x1 - s * 30, 380); ctx.lineTo(x0 - s * 4, 278); ctx.closePath(); fs('#c89a6a', 3); for (let k = 1; k < 9; k++) { const q = k / 9; ctx.strokeStyle = 'rgba(80,40,20,.45)'; ctx.lineWidth = 1.2; ctx.beginPath(); ctx.moveTo(lerp(x0, x1, q), lerp(250, 380, q)); ctx.lineTo(lerp(x0, x1, q) - s * 26, lerp(250, 380, q) + 6); ctx.stroke(); } ctx.beginPath(); ctx.moveTo(x0, 250); ctx.lineTo(x1, 380); ctx.strokeStyle = '#e0c098'; ctx.lineWidth = 4; ctx.stroke(); for (let k = 0; k < 3; k++) { const q = 0.3 + k * 0.22, ax = lerp(x0, x1, q) - s * 14, ay = lerp(250, 380, q) + 22; ctx.beginPath(); ctx.moveTo(ax - 12, 380); ctx.lineTo(ax - 12, ay + 12); ctx.arc(ax, ay + 12, 12, PI, 0); ctx.lineTo(ax + 12, 380); ctx.closePath(); ctx.fillStyle = 'rgba(60,30,20,.6)'; ctx.fill(); } }
  rect(440, 244, 80, 8, '#e0c098', 2.5);
  ctx.fillStyle = '#b8a070'; ctx.fillRect(-60, 380, W + 120, 200); ctx.fillStyle = TEX.grass; ctx.globalAlpha = 0.5; ctx.fillRect(-60, 380, W + 120, 200); ctx.globalAlpha = 1; aoBand(-60, 380, W + 120, 14, 0.4, 0);
  ctx.fillStyle = 'rgba(40,20,10,.3)'; ctx.beginPath(); ctx.moveTo(-60, 380); ctx.lineTo(1020, 380); ctx.lineTo(1020, 420); ctx.lineTo(-60, 460); ctx.fill();
  pine(80, 420, 1.1); pine(880, 400, 0.9); pine(780, 430, 1.2);
  const w = walker(u, [[0, -60], [0.5, 300]], 46), p = walkPose(w, { face: 'happy', face2: 1 }); if (id === 'a1') { YOUr(w.x, 500, 1.0, p, t); ctx.save(); ctx.globalAlpha = 0.35; ctx.fillStyle = '#2a1408'; ctx.beginPath(); ctx.ellipse(w.x - 60, 502, 70, 6, 0, 0, 2 * PI); ctx.fill(); ctx.restore(); }
  if (id === 'a2') chip2('BUILT c. 70 BC · THE OLDEST STONE AMPHITHEATRE STILL STANDING', 480, 90, seg(u, 3, 4));
}
function amphIn(t, id, u) {
  skyG([[0, '#5a6a9a'], [1, '#f0c890']], -60, 200); bloom(880, 160, 200, '255,190,110', 0.35);
  const cx = 480, cy = 360; for (let r = 0; r < 14; r++) { const rx = 560 - r * 22, ry = 230 - r * 9.5; ctx.beginPath(); ctx.ellipse(cx, cy, rx, ry, 0, 0, 2 * PI); ctx.fillStyle = r % 2 ? '#c8a478' : '#b89468'; ctx.fill(); ctx.strokeStyle = 'rgba(60,30,10,.35)'; ctx.lineWidth = 1.2; ctx.stroke(); }
  ctx.strokeStyle = 'rgba(60,30,10,.4)'; ctx.lineWidth = 2; for (let k = 0; k < 24; k++) { const a = k / 24 * 2 * PI; ctx.beginPath(); ctx.moveTo(cx + Math.cos(a) * 252, cy + Math.sin(a) * 97); ctx.lineTo(cx + Math.cos(a) * 560, cy + Math.sin(a) * 230); ctx.stroke(); }
  ctx.beginPath(); ctx.ellipse(cx, cy, 250, 96, 0, 0, 2 * PI); fs('#e0c898', 3); ctx.fillStyle = 'rgba(255,255,255,.12)'; ctx.beginPath(); ctx.ellipse(cx - 40, cy - 20, 160, 40, 0, 0, 2 * PI); ctx.fill();
  ctx.save(); ctx.beginPath(); ctx.ellipse(cx, cy, 560, 230, 0, 0, 2 * PI); ctx.clip(); const sh = id === 'a6' ? seg(u, 0, 12) : 0.3; ctx.fillStyle = `rgba(40,20,30,${0.25 + 0.25 * sh})`; ctx.beginPath(); ctx.ellipse(cx - 120 - 120 * sh, cy - 20, 520, 240, 0, 0, 2 * PI); ctx.rect(-100, -100, 1200, 800); ctx.fill('evenodd'); ctx.restore();
  for (let i = 0; i < 5; i++) { const a = t * 0.18 + i * 1.3, x = cx + Math.cos(a) * (160 + 40 * i), y = 140 + Math.sin(a) * 40 + i * 8; bird(x, y, 1.1, t, i * 3); ctx.fillStyle = 'rgba(30,20,20,.18)'; ctx.beginPath(); ctx.ellipse(x + 40, cy + Math.sin(a) * 50 + 20, 6, 2, 0, 0, 2 * PI); ctx.fill(); }
  if (id === 'a3') { const k = seg(u, 1, 2.2); ctx.save(); ctx.globalAlpha = k; for (let i = 0; i < 260; i++) { const a = hash(i + 900) * 2 * PI, r = 0.5 + 0.48 * hash(i + 901); ctx.fillStyle = TUN[i % TUN.length]; blob(cx + Math.cos(a) * 560 * r, cy + Math.sin(a) * 230 * r, 2.6); } ctx.restore(); chip2('ABOUT 20,000 SEATS', cx, 70, k); }
}
function riot(t, id, u) {
  ctx.fillStyle = '#1e1410'; ctx.fillRect(-60, -60, W + 120, H + 120); ctx.fillStyle = TEX.plaster; ctx.globalAlpha = 0.25; ctx.fillRect(-60, -60, W + 120, H + 120); ctx.globalAlpha = 1;
  ctx.save(); ctx.beginPath(); ctx.rect(220, 70, 520, 340); ctx.clip(); ctx.fillStyle = '#4a6a5a'; ctx.fillRect(220, 70, 520, 340); ctx.fillStyle = TEX.plaster; ctx.globalAlpha = 0.45; ctx.fillRect(220, 70, 520, 340); ctx.globalAlpha = 1;
  ctx.beginPath(); ctx.ellipse(480, 260, 200, 90, 0, 0, 2 * PI); fs('#b89468', 3); ctx.beginPath(); ctx.ellipse(480, 260, 120, 50, 0, 0, 2 * PI); fs('#d8c090', 2.5);
  for (let i = 0; i < 40; i++) { const a = hash(i + 50) * 2 * PI, r = hash(i + 51), x = 480 + Math.cos(a) * 180 * r + 3 * Math.sin(t * 2 + i), y = 260 + Math.sin(a) * 80 * r; ctx.fillStyle = i % 2 ? '#6a2a1a' : '#e8e0d0'; ctx.fillRect(x - 2, y - 7, 4, 7); ctx.fillStyle = '#2a1a10'; blob(x, y - 9, 2.2); }
  for (const [x, y] of [[300, 140], [640, 130], [280, 360], [690, 370]]) pine(x, y, 0.35, '#2a4a2a'); ctx.restore();
  ctx.strokeStyle = '#c8a050'; ctx.lineWidth = 10; ctx.strokeRect(214, 64, 532, 352); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.strokeRect(209, 59, 542, 362);
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = 'rgba(200,170,120,.35)'; ctx.fillRect(214, 64, 532, 352); ctx.restore();
  stxt('A WALL PAINTING OF THE RIOT, FOUND IN POMPEII', 480, 456, 15, '#f0d79a', 'center', 2);
  if (id === 'a5') chip2('GAMES BANNED FOR TEN YEARS · 59 AD', 480, 500, seg(u, 2, 3));
}
// ---------------------------------------------------------------- the garden (peristyle)
function fig(x, y, s, t) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.strokeStyle = '#4a3020'; ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(-10, -60, 0, -110); ctx.moveTo(-4, -70); ctx.quadraticCurveTo(-40, -90, -60, -120); ctx.moveTo(0, -90); ctx.quadraticCurveTo(40, -110, 56, -130); ctx.stroke();
  for (let i = 0; i < 26; i++) { const a = hash(i + 80) * 2 * PI, r = 40 + 50 * hash(i + 81), sw = 2 * Math.sin(t * 0.8 + i); ctx.fillStyle = i % 3 ? '#3a5a2a' : '#4a6a32'; ctx.beginPath(); ctx.ellipse(Math.cos(a) * r * 1.3 + sw, -130 + Math.sin(a) * r * 0.6, 18, 12, a, 0, 2 * PI); ctx.fill(); ctx.strokeStyle = 'rgba(10,20,5,.5)'; ctx.lineWidth = 1.5; ctx.stroke(); } ctx.restore(); }
function garden(t, id, u, night = 0) {
  if (night) skyG([[0, '#050a1c'], [1, '#1a2448']], -60, 220); else skyG([[0, '#6a7aa8'], [0.6, '#e8b888'], [1, '#f8d8a0']], -60, 220);
  // the painted back wall: a garden painted on a garden wall
  ctx.fillStyle = '#2a4a3a'; ctx.fillRect(-60, 120, W + 120, 260); ctx.fillStyle = TEX.plaster; ctx.globalAlpha = 0.25; ctx.fillRect(-60, 120, W + 120, 260); ctx.globalAlpha = 1;
  for (let i = 0; i < 9; i++) { const x = i * 120; ctx.fillStyle = 'rgba(120,160,90,.6)'; ctx.beginPath(); ctx.ellipse(x, 230, 50, 70, 0, 0, 2 * PI); ctx.fill(); ctx.strokeStyle = 'rgba(240,230,210,.7)'; ctx.lineWidth = 2; ctx.strokeRect(x - 50, 300, 100, 30); ctx.beginPath(); for (let k = 0; k < 5; k++) { ctx.moveTo(x - 50 + k * 25, 300); ctx.lineTo(x - 25 + k * 25, 330); } ctx.stroke(); ctx.fillStyle = 'rgba(240,220,160,.8)'; blob(x + 20, 210, 4); }
  ctx.fillStyle = '#8e2a20'; ctx.fillRect(-60, 340, W + 120, 40);
  ctx.fillStyle = '#4a3a24'; ctx.fillRect(-60, 380, W + 120, 200); ctx.fillStyle = TEX.grass; ctx.fillRect(-60, 380, W + 120, 200); aoBand(-60, 380, W + 120, 14, 0.4, 0);
  fig(250, 400, 1.2, t); for (let i = 0; i < 7; i++) { const x = 420 + i * 70; ctx.fillStyle = '#3a5a3a'; for (let k = 0; k < 6; k++) { ctx.beginPath(); ctx.ellipse(x + 10 * Math.sin(k * 2 + i), 396 - k * 6, 18, 6, 0.3 * Math.sin(t * 0.6 + k + i), 0, 2 * PI); ctx.fill(); } ctx.fillStyle = 'rgba(160,140,220,.8)'; for (let k = 0; k < 5; k++) blob(x - 10 + k * 6, 372 + 4 * hash(k + i), 1.6); }
  // little fountain
  ctx.save(); ctx.translate(640, 440); ctx.beginPath(); ctx.ellipse(0, 0, 70, 16, 0, 0, 2 * PI); fs('#e8e0d0', 3); ctx.fillStyle = night ? '#2a3a5a' : '#6a9ab8'; ctx.beginPath(); ctx.ellipse(0, -2, 60, 10, 0, 0, 2 * PI); ctx.fill(); rect(-6, -46, 12, 44, '#e0d8c8', 2.5); ctx.strokeStyle = 'rgba(200,230,255,.8)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(0, -46); ctx.quadraticCurveTo(10, -62, 18 + Math.sin(t * 7), -4); ctx.moveTo(0, -46); ctx.quadraticCurveTo(-10, -62, -18 + Math.sin(t * 6), -4); ctx.stroke(); ctx.restore();
  // the colonnade: columns red below, white fluted above
  ctx.fillStyle = '#3a2418'; ctx.fillRect(-60, -60, W + 120, 70); rect(-60, 10, W + 120, 22, '#e8e0d0', 3); for (let k = 0; k < 6; k++) { const x = 20 + k * 190; column(x, 30, 470, 30, 0, 1); ctx.fillStyle = '#9a2a20'; ctx.fillRect(x - 15, 330, 30, 130); ctx.strokeStyle = OL; ctx.lineWidth = 2.5; ctx.strokeRect(x - 15, 330, 30, 130); }
  ctx.fillStyle = TEX.mosaic; ctx.fillRect(-60, 470, W + 120, 100); tint(0.3, '40,20,10', -60, 470, W + 120, 100); rect(-60, 464, W + 120, 8, '#d8ccb4', 2);
  if (!night) { bloom(860, 120, 260, '255,190,120', 0.3); ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = 'rgba(255,200,150,.25)'; ctx.fillRect(-60, -60, W + 120, H + 120); ctx.restore(); }
  for (let i = 0; i < 3; i++) { const q = (t * 0.06 + i * 0.37) % 1; bird(200 + q * 600, 90 + 30 * Math.sin(q * 6 + i), 0.9, t, i); }
  if (!night) { rect(60, 486, 200, 14, '#d8ccb4', 2.5); rect(76, 500, 14, 24, '#c8bca8', 2); rect(230, 500, 14, 24, '#c8bca8', 2); const p = seatP(0, 1, { face: id === 'g5' ? 'sleep' : 'happy' }); p.y = G - 26; p.headTilt = id === 'g5' ? -0.18 : 0; YOUr(150, 516, 1.0, p, t, { sit: 1 }); }
}
// ---------------------------------------------------------------- dinner (triclinium)
function dinner(t, id, u) {
  ctx.fillStyle = '#1a0806'; ctx.fillRect(-60, -60, W + 120, H + 120); fresco(-60, 30, W + 120, 330, '#3a0e0a', { pw: 170 }); ctx.fillStyle = TEX.mosaic; ctx.fillRect(-60, 360, W + 120, 240); tint(0.5, '30,10,4', -60, 360, W + 120, 240);
  ctx.save(); ctx.translate(480, 300); ctx.scale(0.9, 0.9); ctx.translate(-480, -300); const couch = (x, y, w) => { rect(x, y, w, 20, '#5a3a22', 3); ctx.beginPath(); roundRect(x + 4, y - 18, w - 8, 22, 8); fs('#8a2a3a', 3); ctx.beginPath(); roundRect(x + 2, y - 34, 40, 20, 8); fs('#c8a050', 2.5); rect(x + 8, y + 20, 10, 18, '#4a2a16', 2); rect(x + w - 18, y + 20, 10, 18, '#4a2a16', 2); };
  couch(230, 330, 500); couch(-20, 420, 300); couch(700, 420, 300);
  // reclining diners: you on the left couch
  const spk = id === 'e5'; CIT(300, 330, 0.82, recline(0, G, 1, { face: spk ? 'laugh' : 'happy', reach: id === 'e3' }), t, 1); const sp = recline(0, G, 1, { face: spk ? 'o' : 'happy' }); if (spk) sp.hands[1] = add(sp.hands[1], [10, -22 - 8 * Math.sin(t * 3)]); CIT(500, 330, 0.82, sp, t + 2, 5);
  CIT(880, 420, 0.9, recline(0, G, -1, { face: 'happy' }), t + 4, 3); YOUr(50, 420, 0.9, recline(0, G, 1, { face: 'happy', reach: id === 'e3' || id === 'e5' }), t);
  // low table with food
  ctx.save(); ctx.translate(480, 450); ctx.beginPath(); ctx.ellipse(0, 0, 130, 30, 0, 0, 2 * PI); fs('#7a5030', 3); rect(-8, 0, 16, 60, '#5a3a20', 2.5);
  loaf(-70, -8, 16); for (let i = 0; i < 3; i++) { ctx.fillStyle = '#f0ead8'; ctx.beginPath(); ctx.ellipse(-20 + i * 12, -8, 6, 8, 0, 0, 2 * PI); ctx.fill(); ctx.strokeStyle = OL; ctx.lineWidth = 1.5; ctx.stroke(); }
  ctx.beginPath(); ctx.ellipse(40, -6, 30, 9, 0, 0, 2 * PI); fs('#c8c0b0', 2); ctx.beginPath(); ctx.ellipse(40, -9, 22, 6, 0, 0, 2 * PI); fs('#a8b8c0', 2); for (let i = 0; i < 4; i++) { ctx.fillStyle = '#6a2a5a'; blob(80 + i * 9, -6 - (i % 2) * 4, 5); } ctx.beginPath(); ctx.moveTo(-104, -4); ctx.lineTo(-96, -24); ctx.lineTo(-88, -4); ctx.closePath(); fs('#c8783a', 2); ctx.restore();
  // a servant pouring wine
  if (id === 'e5' || id === 'e3') { const p = standPose(0, -1, { face: 'neutral' }); p.hands = [Hrel(p, 30, 20), Hrel(p, 36, 10)]; CIT(620, 520, 0.95, p, t, 0, { hold: (e) => amphora(e[0], e[1] + 20, 0.5) }); }
  // lamps: the darkness lifts around each flame
  const L = [[200, 300], [480, 410], [760, 300], [480, 150]]; for (const [x, y] of L) { if (y < 300) { rect(x - 3, y, 6, 280, '#6a5030', 2); } oilLamp(x - 20, y, t, 0.9, x); }
  ctx.restore(); darkness(0.5, L.map(([x, y]) => [480 + (x - 480) * 0.9, 300 + (y - 300) * 0.9]).map(([x, y], i) => ({ at: [x, y - 8], r: 220, k: 0.95 * flick(t + i), warm: '255,170,80' })), '20,6,2');
  if (id === 'e4') chip2('OIL LAMPS · ONE FLAME OF OLIVE OIL', 480, 60, seg(u, 1, 2));
}
