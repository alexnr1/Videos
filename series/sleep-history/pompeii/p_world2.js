
// ---------------------------------------------------------------- the bakery
function bakery(t, id, u) {
  ctx.fillStyle = TEX.rbrick; ctx.fillRect(-60, -20, W + 120, 440); tint(0.35, '40,16,8', -60, -20, W + 120, 440); 
  ctx.beginPath(); ctx.moveTo(420, 410); ctx.lineTo(420, 170); ctx.arc(510, 170, 90, PI, 0); ctx.lineTo(600, 410); ctx.closePath(); ctx.fillStyle = '#e8c890'; ctx.fill(); ctx.save(); ctx.clip(); skyG([[0, '#9ac0e0'], [1, '#f0e0c0']], 80, 410); ctx.fillStyle = TEX.plaster; ctx.fillRect(420, 130, 180, 230); tint(0.25, '120,70,40', 420, 130, 180, 230); ctx.fillStyle = '#2a1a10'; ctx.fillRect(470, 230, 60, 130); ctx.fillStyle = TEX.basalt; ctx.fillRect(420, 360, 180, 50); ctx.restore(); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.stroke();
  shaft(t, [[420, 120], [600, 120], [700, 520], [330, 520]], 0.08, '255,225,170');
  ctx.fillStyle = TEX.basalt; ctx.fillRect(-60, 410, W + 120, 200); tint(0.35, '60,40,20', -60, 410, W + 120, 200); aoBand(-60, 410, W + 120, 18, 0.5, 0);
  // the oven: brick dome with a glowing mouth
  ctx.beginPath(); ctx.moveTo(660, 410); ctx.lineTo(660, 270); ctx.quadraticCurveTo(790, 150, 930, 270); ctx.lineTo(930, 410); ctx.closePath(); ctx.fillStyle = TEX.rbrick; ctx.fill(); shadeRect(660, 180, 270, 230, 0.4); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.stroke();
  const fl = flick(t); ctx.beginPath(); ctx.moveTo(740, 380); ctx.lineTo(740, 320); ctx.arc(795, 320, 55, PI, 0); ctx.lineTo(850, 380); ctx.closePath(); const og = ctx.createRadialGradient(795, 360, 5, 795, 350, 80); og.addColorStop(0, '#fff0a0'); og.addColorStop(0.4, '#ff9a30'); og.addColorStop(1, '#8a2a08'); ctx.fillStyle = og; ctx.fill(); ctx.stroke();
  bloom(795, 345, 170 * fl, '255,140,50', 0.35); rect(720, 380, 150, 30, '#9a8a78', 3);
  // three hourglass mills, a donkey turning the first
  const a = t * 0.28, mx = 210, dx = Math.cos(a) * 130, dep = Math.sin(a), behind = dep < 0, dk = () => { ctx.strokeStyle = '#5a3a22'; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(mx, 300); ctx.lineTo(mx + dx * 0.85, 400 + dep * 14); ctx.stroke(); donkey(mx + dx, 450 + dep * 20, 1.0 + 0.08 * dep, t, -Math.sign(Math.sin(a)) || 1); };
  if (behind) dk(); mill(mx, 440, 1.55); mill(400, 434, 1.2); if (!behind) dk();
  for (let i = 0; i < 14; i++) { const q = (t * 0.4 + i / 14) % 1; ctx.fillStyle = `rgba(245,240,225,${0.6 * (1 - q)})`; blob(mx - 44 + 88 * hash(i), 400 + q * 36, 1.6); }
  // table of loaves
  rect(500, 440, 160, 12, '#7a5030', 3); rect(512, 452, 8, 40, '#5a3a20', 2); rect(640, 452, 8, 40, '#5a3a20', 2); for (let i = 0; i < 5; i++) loaf(522 + i * 30, 432 - (i % 2) * 4, 13);
  // the baker with the long paddle
  const push = id === 'b4' ? bump(u, 1.5, 3.5, 6) : 0.2 * Math.sin(t * 0.5) ** 2, bp = standPose(0, 1, { face: 'focus', lean: 0.12 * push }); bp.hands = [Hrel(bp, 34 + 20 * push, 32), Hrel(bp, 50 + 20 * push, 22)]; const h = hpos(650, 500, 1.0, bp, 1);
  rfig(650, 500, 1.0, bp, t, { tun: '#e8e0d0', col: '#6a5a4e', dk: '#4a3e36' }); ctx.strokeStyle = '#8a6038'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(h[0] - 50, h[1] + 14); ctx.lineTo(h[0] + 110, h[1] - 6); ctx.stroke(); ctx.beginPath(); ctx.ellipse(h[0] + 124, h[1] - 8, 20, 6, -0.12, 0, 2 * PI); fs('#a07040', 2.5); loaf(h[0] + 124, h[1] - 14, 11);
  // you, at the door with a loaf at the end
  if (id === 'b1' || id === 'b7' || id === 'b2') { const w = id === 'b7' ? walker(u, [[0, 300], [2.5, 120], [6, -80]]) : walker(u, [[0, -80], [0.4, 300]]); const p = walkPose(w, { face: 'happy', face2: w.d }); if (id === 'b7' && u > 2.5) p.hands[0] = Hrel(p, -4, 30);
    YOUr(w.x, 510, 1.0, p, t); if (id === 'b7') { const hh = hpos(w.x, 510, 1, p, 0); loaf(hh[0], hh[1] - 4, 13); } }
  // b5: a loaf scored into eight / b6: the carbonised loaves
  if (id === 'b5' || id === 'b6') { const k = seg(u, 1, 2.2) * (1 - seg(u, le(id) - ls(id) - 1, le(id) - ls(id))); ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(16,10,6,.8)'; ctx.beginPath(); roundRect(300, 120, 360, 230, 16); ctx.fill(); ctx.strokeStyle = 'rgba(232,200,130,.6)'; ctx.lineWidth = 1.5; ctx.stroke();
    if (id === 'b5') { ctx.save(); ctx.translate(480, 222); ctx.scale(5, 5); loaf(0, 0, 14); ctx.restore(); stxt('SCORED INTO EIGHT, BEFORE BAKING', 480, 320, 15, '#f0d79a', 'center', 2); }
    else { for (let i = 0; i < 9; i++) { ctx.save(); ctx.translate(380 + (i % 3) * 100, 160 + Math.floor(i / 3) * 52); ctx.scale(1.6, 1.6); ctx.beginPath(); ctx.ellipse(0, 0, 14, 7.7, 0, 0, 2 * PI); fs('#4a3a30', 1.5); ctx.strokeStyle = 'rgba(150,120,100,.8)'; ctx.lineWidth = 0.8; for (let k = 0; k < 4; k++) { const an = k / 4 * PI; ctx.beginPath(); ctx.moveTo(-Math.cos(an) * 11, -Math.sin(an) * 6); ctx.lineTo(Math.cos(an) * 11, Math.sin(an) * 6); ctx.stroke(); } ctx.restore(); } stxt('81 LOAVES · FOUND IN ONE OVEN', 480, 324, 15, '#f0d79a', 'center', 2); }
    ctx.restore(); }
}
// ---------------------------------------------------------------- the forum, the temple of Jupiter, Vesuvius right behind it
function forum(t, id, u) {
  skyG([[0, '#5a8ac0'], [0.6, '#b8cce0'], [1, '#f0e0c8']], -60, 320); clouds(t, 20, 'rgba(255,250,244,.85)', 1, 5, 0.9);
  vesuvius(520, 300, 900, 250, '#5a7050', 1); ctx.save(); ctx.globalAlpha = 0.3; fog(t, 230, 60, 0.4, '240,230,220'); ctx.restore();
  // temple on its podium
  ctx.save(); ctx.translate(480, 0); rect(-150, 250, 300, 60, '#d8ccb4', 3); for (let i = 0; i < 7; i++) rect(-110 + i * 6, 290 + i * 3, 220 - i * 12, 3, '#cfc2a8', 1); for (let k = 0; k < 6; k++) column(-110 + k * 44, 150, 252, 20, 1, 1);
  rect(-136, 138, 272, 14, '#e4dccc', 3); ctx.beginPath(); ctx.moveTo(-140, 138); ctx.lineTo(0, 92); ctx.lineTo(140, 138); ctx.closePath(); fs('#e8e0d0', 3); ctx.beginPath(); ctx.moveTo(-110, 132); ctx.lineTo(0, 100); ctx.lineTo(110, 132); ctx.closePath(); ctx.strokeStyle = 'rgba(0,0,0,.2)'; ctx.lineWidth = 2; ctx.stroke();
  ctx.fillStyle = '#d8ccb4'; ctx.beginPath(); ctx.moveTo(-60, 250); ctx.lineTo(60, 250); ctx.lineTo(90, 310); ctx.lineTo(-90, 310); ctx.closePath(); ctx.fill(); ctx.strokeStyle = 'rgba(0,0,0,.25)'; ctx.lineWidth = 1; for (let i = 1; i < 8; i++) { ctx.beginPath(); ctx.moveTo(-60 - i * 4, 250 + i * 7.5); ctx.lineTo(60 + i * 4, 250 + i * 7.5); ctx.stroke(); } ctx.restore();
  // paving
  const pg = ctx.createLinearGradient(0, 300, 0, 540); pg.addColorStop(0, '#d8ccb0'); pg.addColorStop(1, '#b8a888'); ctx.fillStyle = pg; ctx.fillRect(-60, 300, W + 120, 260); ctx.strokeStyle = 'rgba(90,70,50,.3)'; ctx.lineWidth = 1; for (let i = 0; i < 9; i++) { const y = 300 + i * i * 3.2; ctx.beginPath(); ctx.moveTo(-60, y); ctx.lineTo(W + 60, y); ctx.stroke(); } for (let i = -12; i <= 12; i++) { ctx.beginPath(); ctx.moveTo(480 + i * 26, 300); ctx.lineTo(480 + i * 120, 560); ctx.stroke(); }
  // colonnades on both sides, smaller toward the temple
  for (const s of [-1, 1]) { for (let k = 0; k < 7; k++) { const d = k / 6, x = 480 + s * lerp(470, 200, d), base = lerp(560, 312, d), hgt = lerp(300, 110, d), w = lerp(30, 12, d); column(x, base - hgt, base, w, 0, 1); }
    ctx.beginPath(); ctx.moveTo(480 + s * 470, 240); ctx.lineTo(480 + s * 200, 196); ctx.lineTo(480 + s * 200, 206); ctx.lineTo(480 + s * 470, 262); ctx.closePath(); fs('#e4dccc', 3); }
  ctx.save(); ctx.globalAlpha = 0.25; ctx.fillStyle = '#3a2a20'; for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(480 + s * 470, 560); ctx.lineTo(480 + s * 200, 312); ctx.lineTo(480 + s * 230, 312); ctx.lineTo(480 + s * 560, 560); ctx.closePath(); ctx.fill(); } ctx.restore();
  // people in the square
  for (let i = 0; i < 16; i++) { const d = 0.35 + 0.65 * hash(i + 60), y = lerp(330, 450, d), s = lerp(0.32, 0.62, d), sp = 6 + 10 * hash(i + 61), xr = 240 + 480 * hash(i + 62), x = xr + 60 * Math.sin(t * sp / 60 + i * 2), dir = Math.cos(t * sp / 60 + i * 2) > 0 ? 1 : -1;
    const p = Math.abs(Math.cos(t * sp / 60 + i * 2)) > 0.3 ? (() => { const q = gaitPose(0, x * 1.6, dir, {}); shiftPose(q, -q.x, 0); return q; })() : standPose(0, dir, { face: 'happy' }); CIT(x, y, s, p, t + i, i); }
  if (id === 'f5') { for (let c = 0; c < 2; c++) { const x = 300 + ((u * 60 + c * 50) % 400), p = gaitPose(0, x * 1.4, 1, { face: 'laugh', S: 30 }); shiftPose(p, -p.x, 0); CIT(x, 470, 0.5, p, t, c + 3); }
    const lp = standPose(0, 1, { face: 'angry' }); lp.hands = [Hrel(lp, 30, -24 - 10 * Math.sin(t * 4)), Hrel(lp, -6, 50)]; CIT(700, 460, 0.62, lp, t, 6); for (let k = 0; k < 3; k++) { const q = standPose(0, -1, {}); CIT(780 + k * 26, 456 - k * 4, 0.56, q, t + k, k + 1); }
    rect(220, 404, 70, 6, '#6a4a2a', 2); ctx.fillStyle = '#4a6aa8'; ctx.fillRect(224, 410, 20, 40); ctx.fillStyle = '#a83a2a'; ctx.fillRect(246, 410, 20, 34); ctx.fillStyle = '#c8a040'; ctx.fillRect(268, 410, 18, 44); }
  if (id === 'f6') { chip2('BASILICA · THE LAW COURT', 150, 230, seg(u, 0.5, 1.5)); chip2('MACELLUM · THE MARKET', 810, 230, seg(u, 3, 4)); }
  if (id === 'f1' || id === 'f7' || id === 'f4' || id === 'f3') { const sitting = id === 'f7' && u > 2.8; const w = id === 'f1' ? walker(u, [[0, -60], [0.5, 200]]) : { x: 200, mv: 0, d: 1 }; const p = sitting ? seatP(0, 1, { face: 'happy' }) : walkPose(w, { face: 'happy', face2: 1 });
    if (sitting) { rect(150, 476, 130, 14, '#cfc2a8', 2.5); p.hands[1] = Hrel(p, 30, 8 + 6 * Math.sin(t * 0.8)); } YOUr(id === 'f7' ? 170 : w.x, sitting ? 506 : 520, 1.05, p, t, sitting ? { sit: 1, hold: (e) => loaf(e[0] + 4, e[1] - 2, 9) } : {}); }
}
function chip2(s, x, y, a = 1) { if (a <= 0) return; ctx.save(); ctx.globalAlpha = a; ctx.font = SERIF(14); const w = ctx.measureText(s).width + 36; ctx.fillStyle = 'rgba(14,10,8,.72)'; ctx.beginPath(); roundRect(x - w / 2, y - 16, w, 32, 16); ctx.fill(); ctx.strokeStyle = 'rgba(232,200,130,.6)'; ctx.lineWidth = 1.2; ctx.stroke(); ctx.restore(); stxt(s, x, y + 1, 14, '#f0d79a', 'center', 1.5, a); }
// ---------------------------------------------------------------- a street-food counter (thermopolium)
function thermo(t, id, u) {
  ctx.fillStyle = TEX.plaster; ctx.fillRect(-60, -20, W + 120, 440); ctx.fillStyle = 'rgba(200,150,80,.35)'; ctx.fillRect(-60, -20, W + 120, 440);
  // the painted wall: ducks, a rooster, a fish, like a menu
  ctx.fillStyle = '#c8a040'; ctx.fillRect(170, 70, 620, 170); ctx.strokeStyle = '#7a1c16'; ctx.lineWidth = 6; ctx.strokeRect(170, 70, 620, 170);
  const duck = (x, y, f = 1) => { ctx.save(); ctx.translate(x, y); ctx.scale(f, 1); ctx.beginPath(); ctx.ellipse(0, 0, 26, 13, 0, 0, 2 * PI); fs('#e8e0cc', 2.5); ctx.beginPath(); ctx.arc(24, -14, 9, 0, 2 * PI); fs('#3a6a4a', 2.5); ctx.beginPath(); ctx.moveTo(32, -14); ctx.lineTo(42, -11); ctx.lineTo(32, -9); ctx.closePath(); fs('#e0a030', 2); ctx.restore(); };
  duck(260, 170); duck(350, 182); ctx.save(); ctx.translate(500, 170); ctx.beginPath(); ctx.ellipse(0, 0, 24, 18, 0, 0, 2 * PI); fs('#a83a22', 2.5); ctx.beginPath(); ctx.arc(20, -22, 10, 0, 2 * PI); fs('#c84a2a', 2.5); ctx.fillStyle = '#d82a1a'; ctx.beginPath(); ctx.moveTo(14, -32); ctx.lineTo(20, -40); ctx.lineTo(26, -32); ctx.fill(); ctx.strokeStyle = '#3a2a1a'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-20, -4); ctx.quadraticCurveTo(-46, -30, -36, 8); ctx.stroke(); ctx.restore();
  ctx.save(); ctx.translate(670, 176); ctx.beginPath(); ctx.ellipse(0, 0, 40, 13, 0, 0, 2 * PI); fs('#6a8aa8', 2.5); ctx.beginPath(); ctx.moveTo(-38, 0); ctx.lineTo(-58, -12); ctx.lineTo(-58, 12); ctx.closePath(); fs('#6a8aa8', 2.5); ctx.restore();
  // shelf with jugs
  rect(820, 120, 130, 8, '#6a4228', 2.5); for (let i = 0; i < 3; i++) amphora(845 + i * 38, 118, 0.5, ['#b8693e', '#a85a30', '#c8784a'][i]);
  // the server
  const sp = standPose(0, 1, { face: 'happy' }); sp.hands = [Hrel(sp, 30, 34 + 6 * Math.sin(t * 1.4)), Hrel(sp, 20, 44)]; CIT(340, 470, 1.25, sp, t, 6);
  // the counter, faced with broken marble, jars set into the top
  ctx.beginPath(); ctx.rect(120, 330, 560, 120); ctx.save(); ctx.clip(); ctx.fillStyle = '#d8ccb4'; ctx.fillRect(120, 330, 560, 120); for (let i = 0; i < 70; i++) { ctx.fillStyle = ['#e8e0d0', '#b8a8c0', '#d8b8a0', '#a8c0b0', '#e0d0b0', '#c8a8a8'][i % 6]; ctx.beginPath(); const x = 120 + hash(i + 300) * 560, y = 344 + hash(i + 301) * 110; ctx.moveTo(x, y); ctx.lineTo(x + 14 + 10 * hash(i), y + 4); ctx.lineTo(x + 8, y + 16); ctx.lineTo(x - 6, y + 10); ctx.closePath(); ctx.fill(); ctx.strokeStyle = 'rgba(60,40,30,.4)'; ctx.lineWidth = 1; ctx.stroke(); } ctx.restore(); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.strokeRect(120, 330, 560, 120);
  rect(110, 318, 580, 16, '#e8e0d0', 3); for (let i = 0; i < 4; i++) { const x = 190 + i * 130; ctx.beginPath(); ctx.ellipse(x, 322, 30, 7, 0, 0, 2 * PI); fs('#9a5a30', 2.5); ctx.fillStyle = '#3a2010'; ctx.beginPath(); ctx.ellipse(x, 322, 22, 4.5, 0, 0, 2 * PI); ctx.fill(); smoke(t + i * 2, x, 312, 5, 0.18, '245,240,235', 70); }
  ctx.fillStyle = TEX.basalt; ctx.fillRect(-60, 450, W + 120, 120); tint(0.3, '80,60,40', -60, 450, W + 120, 120); aoBand(-60, 450, W + 120, 14, 0.5, 0);
  // you with your bowl, a neighbour eating
  const yp = standPose(0, -1, { face: id === 't6' ? 'o' : id === 't7' || id === 't4' ? 'chew' : 'happy' }); yp.hands = [Hrel(yp, 30, 30), Hrel(yp, 22, 22 + (id === 't4' || id === 't7' ? 8 * Math.abs(Math.sin(t * 1.6)) : 0))]; YOUr(780, 520, 1.05, yp, t, { hold: (e) => { ctx.beginPath(); ctx.ellipse(e[0] - 6, e[1] - 4, 16, 6, 0, 0, PI); fs('#b8784a', 2.5); ctx.fillStyle = '#7a5a2a'; ctx.beginPath(); ctx.ellipse(e[0] - 6, e[1] - 4, 14, 3, 0, 0, 2 * PI); ctx.fill(); } });
  const np = standPose(0, 1, { face: 'chew' }); np.hands = [Hrel(np, 24, 26), Hrel(np, 14, 30 + 6 * Math.sin(t * 2))]; CIT(60, 520, 1.0, np, t + 2, 2);
  if (id === 't5' || id === 't6') { const k = seg(u, 0.6, 1.6); ctx.save(); ctx.globalAlpha = k; amphora(560, 300, 1.0, '#c8784a'); ctx.restore(); chip2(id === 't5' ? 'GARUM · FERMENTED FISH SAUCE' : 'UMBRICIUS SCAURUS · GARUM MAKER OF POMPEII', 480, 40, k); }
}
// ---------------------------------------------------------------- the public baths
function vault(col, y0 = 0, y1 = 150) { ctx.beginPath(); ctx.moveTo(-60, y1); ctx.quadraticCurveTo(480, y0 - 160, W + 60, y1); ctx.lineTo(W + 60, -60); ctx.lineTo(-60, -60); ctx.closePath(); ctx.fillStyle = col; ctx.fill(); }
function bathA(t, id, u) {
  ctx.fillStyle = '#d8ccb0'; ctx.fillRect(-60, -60, W + 120, 500); ctx.fillStyle = TEX.plaster; ctx.globalAlpha = 0.6; ctx.fillRect(-60, -60, W + 120, 500); ctx.globalAlpha = 1; vault('#3a3a48', 0, 140); ctx.fillStyle = 'rgba(255,255,255,.08)'; for (let i = 0; i < 12; i++) ctx.fillRect(i * 90 - 40, -60, 4, 130);
  ctx.strokeStyle = '#9a8a6a'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(-60, 140); ctx.quadraticCurveTo(480, -20, W + 60, 140); ctx.stroke();
  ctx.save(); ctx.beginPath(); ctx.arc(480, 70, 40, 0, 2 * PI); ctx.fillStyle = '#c8d8e8'; ctx.fill(); ctx.restore(); beam(t, 480, 70, PI / 2, 420, 0.25, 0.1, '255,240,210');
  for (let i = 0; i < 9; i++) { const x = 40 + i * 104; rect(x, 200, 80, 74, '#3a2a20', 3); ctx.fillStyle = '#e0d8c8'; ctx.fillRect(x, 196, 80, 6); if (i % 3 !== 1) { ctx.beginPath(); roundRect(x + 10, 244, 60, 26, 6); fs(TUN[(i + 2) % TUN.length], 2); } }
  ctx.fillStyle = '#e8dcc0'; ctx.fillRect(-60, 290, W + 120, 30); for (let i = 0; i < 30; i++) { ctx.fillStyle = '#c8b898'; ctx.beginPath(); ctx.arc(i * 34, 305, 9, 0, 2 * PI); ctx.fill(); }
  rect(-60, 390, W + 120, 26, '#d0c4a8', 3); ctx.fillStyle = TEX.mosaic; ctx.fillRect(-60, 416, W + 120, 200); tint(0.15, '60,40,20', -60, 416, W + 120, 200); aoBand(-60, 416, W + 120, 16, 0.4, 0);
  for (let i = 0; i < 3; i++) { const p = seatP(0, i % 2 ? -1 : 1, { face: 'happy' }); p.y = G - 72; CIT(140 + i * 300, 452, 0.9, p, t + i, i + 1, { sit: 1 }); }
  const p = id === 'w3' ? standPose(0, -1, { face: 'neutral' }) : walkPose(walker(u, [[0, 1000], [0.4, 620]]), { face: 'happy', face2: -1 }); if (id === 'w3') p.hands = [Hrel(p, 34, -8), Hrel(p, 20, 40)];
  YOUr(id === 'w3' ? 620 : walker(u, [[0, 1000], [0.4, 620]]).x, 500, 1.05, p, t);
}
function bathT(t) {
  ctx.fillStyle = '#c87a4a'; ctx.fillRect(-60, -60, W + 120, 500); ctx.fillStyle = TEX.plaster; ctx.globalAlpha = 0.35; ctx.fillRect(-60, -60, W + 120, 500); ctx.globalAlpha = 1; vault('#2a3a5a', 0, 130); for (let i = 0; i < 40; i++) { ctx.fillStyle = 'rgba(240,220,170,.6)'; ctx.font = SERIF(8); ctx.fillText('✦', hash(i) * W, hash(i + 1) * 90); }
  for (let i = 0; i < 6; i++) { const x = 70 + i * 165; ctx.beginPath(); ctx.moveTo(x - 34, 246); ctx.lineTo(x - 34, 170); ctx.arc(x, 170, 34, PI, 0); ctx.lineTo(x + 34, 246); ctx.closePath(); fs('#5a2a1a', 3); amphora(x, 240, 0.9, '#c8a060'); }
  fresco(-60, 250, W + 120, 150, '#7a1a14', { pw: 150 }); ctx.fillStyle = TEX.marble; ctx.fillRect(-60, 400, W + 120, 200); tint(0.25, '120,70,40', -60, 400, W + 120, 200); aoBand(-60, 400, W + 120, 16, 0.4, 0);
  // bronze brazier
  ctx.save(); ctx.translate(640, 440); rect(-90, -40, 180, 30, '#7a5a2a', 3); for (const s of [-1, 1]) rect(s * 80 - 6, -10, 12, 40, '#6a4a1a', 2.5); ctx.fillStyle = '#ff8a3a'; for (let i = 0; i < 9; i++) blob(-70 + i * 17, -42, 6 + 2 * Math.sin(t * 3 + i)); bloom(0, -50, 160, '255,130,60', 0.35); ctx.restore(); ctx.save(); ctx.globalAlpha = 0.7; for (let i = 0; i < 3; i++) smoke(t + i * 3, 600 + i * 40, 380, 5, 0.12, '255,220,190', 120); ctx.restore();
  const p = standPose(0, 1, { face: 'sleep' }); p.headTilt = -0.15; YOUr(360, 500, 1.05, p, t, { tun: '#e8dcc0' }); fog(t, 300, 200, 0.12, '255,220,190');
}
function bathH(t) {
  ctx.fillStyle = '#c87a4a'; ctx.fillRect(-60, -60, W + 120, 360); fresco(-60, 150, W + 120, 150, '#7a1a14', { pw: 150 });
  rect(-60, 296, W + 120, 30, '#d8ccb4', 3); const p = standPose(0, 1, { face: 'happy' }); YOUr(520, 296, 0.9, p, t, { tun: '#e8dcc0' });
  ctx.fillStyle = '#1a0c08'; ctx.fillRect(-60, 326, W + 120, 250);
  for (let i = 0; i < 13; i++) { const x = 140 + i * 66; for (let k = 0; k < 6; k++) rect(x - 14, 326 + k * 22, 28, 22, ['#a8583a', '#9a4a30', '#b8644a'][(i + k) % 3], 1.5); }
  // the furnace on the left, hot air flowing under the floor
  ctx.save(); ctx.beginPath(); ctx.moveTo(-60, 560); ctx.lineTo(-60, 360); ctx.lineTo(70, 360); ctx.lineTo(90, 560); ctx.closePath(); ctx.fillStyle = TEX.rbrick; ctx.fill(); ctx.restore(); ctx.beginPath(); ctx.arc(20, 470, 40, PI, 0); ctx.lineTo(60, 540); ctx.lineTo(-20, 540); ctx.closePath(); ctx.fillStyle = '#ff9a3a'; ctx.fill(); bloom(20, 480, 150 * flick(t), '255,120,40', 0.5);
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 40; i++) { const q = (t * 0.07 + hash(i + 70)) % 1, x = 60 + q * 960, y = 340 + 140 * hash(i + 71) + 10 * Math.sin(t + i), a = 0.35 * Math.sin(q * PI); ctx.strokeStyle = `rgba(255,${140 + 60 * hash(i) | 0},70,${a})`; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(x - 30, y); ctx.quadraticCurveTo(x - 15, y - 6, x, y); ctx.stroke(); } ctx.restore();
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 5; i++) { const x = 220 + i * 160; for (let k = 0; k < 3; k++) { const q = (t * 0.5 + k / 3 + i * 0.2) % 1; ctx.fillStyle = `rgba(255,170,90,${0.25 * (1 - q)})`; blob(x + 8 * Math.sin(t + k), 320 - q * 60, 3 + q * 6); } } ctx.restore();
  stxt('HOT AIR FROM THE FURNACE', 520, 520, 15, '#ffd8a0', 'center', 2);
}
function bathC(t, id, u) {
  ctx.fillStyle = '#b86a44'; ctx.fillRect(-60, -60, W + 120, 500); ctx.fillStyle = TEX.plaster; ctx.globalAlpha = 0.3; ctx.fillRect(-60, -60, W + 120, 500); ctx.globalAlpha = 1; vault('#8a4a34', 20, 170);
  ctx.strokeStyle = 'rgba(60,20,10,.5)'; ctx.lineWidth = 3; for (let i = 0; i < 16; i++) { const x = -40 + i * 66; ctx.beginPath(); ctx.moveTo(x, -60); ctx.quadraticCurveTo(x + (480 - x) * 0.1, 60, x + (480 - x) * 0.06, 150 - Math.abs(480 - x) * 0.0); ctx.stroke(); }
  for (let i = 0; i < 18; i++) { const x = 20 + i * 54, q = (t * (0.04 + 0.03 * hash(i)) + hash(i + 5)) % 1, y = 40 + 120 * Math.abs(x - 480) / 480 + q * 220; ctx.fillStyle = `rgba(220,240,255,${0.7 * (1 - q * 0.6)})`; ctx.beginPath(); ctx.ellipse(x, y, 2.2, 3.4, 0, 0, 2 * PI); ctx.fill(); ctx.strokeStyle = 'rgba(220,240,255,.2)'; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(x, y - 3); ctx.lineTo(x, y - 30 * q); ctx.stroke(); }
  // labrum basin, hot pool, bench
  ctx.save(); ctx.translate(200, 420); rect(-12, -60, 24, 60, '#d8ccb4', 2.5); ctx.beginPath(); ctx.ellipse(0, -64, 90, 18, 0, 0, 2 * PI); fs('#e8e0d0', 3); ctx.fillStyle = '#8ab0c8'; ctx.beginPath(); ctx.ellipse(0, -66, 80, 12, 0, 0, 2 * PI); ctx.fill(); ctx.restore();
  rect(-60, 400, W + 120, 30, '#d8ccb4', 3); ctx.fillStyle = TEX.marble; ctx.fillRect(-60, 430, W + 120, 200); tint(0.3, '120,60,30', -60, 430, W + 120, 200);
  rect(480, 404, 420, 18, '#e8e0d0', 3); rect(500, 422, 20, 30, '#c8bca8', 2); rect(860, 422, 20, 30, '#c8bca8', 2);
  const p = seatP(0, -1, { face: 'sleep' }); p.y = G - 52; p.headTilt = -0.2; YOUr(700, 470, 1.0, p, t, { sit: 1, tun: '#e8dcc0' }); const q = seatP(0, -1, { face: 'happy' }); q.y = G - 52; CIT(820, 470, 0.95, q, t + 3, 4, { sit: 1, tun: '#e8dcc0' });
  for (let i = 0; i < 6; i++) smoke(t + i * 1.7, 100 + i * 150, 470, 4, 0.12, '255,240,230', 300); fog(t, 150, 300, 0.2, '255,230,210');
}
function bathF(t, id, u) {
  ctx.fillStyle = '#d8e0e0'; ctx.fillRect(-60, -60, W + 120, 500); vault('#2a4a7a', -40, 200); for (let i = 0; i < 50; i++) { ctx.fillStyle = 'rgba(255,240,200,.7)'; blob(hash(i) * W, hash(i + 1) * 120 - 20 + Math.abs(hash(i) * W - 480) * 0.15, 1.6); }
  ctx.save(); ctx.beginPath(); ctx.arc(480, -40, 60, 0, PI); ctx.fillStyle = '#e8f0ff'; ctx.fill(); ctx.restore(); beam(t, 480, 10, PI / 2, 460, 0.2, 0.13, '230,240,255');
  for (let i = 0; i < 4; i++) { const x = 120 + i * 240; ctx.beginPath(); ctx.moveTo(x - 50, 400); ctx.lineTo(x - 50, 250); ctx.arc(x, 250, 50, PI, 0); ctx.lineTo(x + 50, 400); ctx.closePath(); fs('#4a6a8a', 3); ctx.save(); ctx.translate(x, 330); ctx.scale(0.5, 0.5); const p = standPose(0, 1, {}); p.hands = [Hrel(p, 20, 0), Hrel(p, -10, 50)]; rfig(0, 120, 1, p, 0, { tun: '#e8dcc0', col: '#e0d8c8', dk: '#c8c0b0', sh: 0 }); ctx.restore(); }
  ctx.fillStyle = TEX.marble; ctx.fillRect(-60, 400, W + 120, 200); ctx.beginPath(); ctx.ellipse(480, 470, 380, 56, 0, 0, 2 * PI); fs('#e8e0d0', 3); ctx.save(); ctx.beginPath(); ctx.ellipse(480, 472, 360, 46, 0, 0, 2 * PI); const g = ctx.createLinearGradient(0, 430, 0, 520); g.addColorStop(0, '#3a7ab0'); g.addColorStop(1, '#8ac8e8'); ctx.fillStyle = g; ctx.fill(); ctx.clip();
  ctx.strokeStyle = 'rgba(255,255,255,.4)'; ctx.lineWidth = 1.2; for (let i = 0; i < 4; i++) { const q = (t * 0.25 + i / 4) % 1; ctx.globalAlpha = 1 - q; ctx.beginPath(); ctx.ellipse(470, 476, 10 + 200 * q, 3 + 30 * q, 0, 0, 2 * PI); ctx.stroke(); } ctx.globalAlpha = 1;
  const k = seg(u, 1.5, 6); const p = standPose(0, 1, { face: k > 0.7 ? 'happy' : 'o' }); p.hands = [Hrel(p, 30, 10 - 30 * (1 - k)), Hrel(p, -20, 10 - 30 * (1 - k))]; ctx.restore();
  YOUr(470, 476 + 34 * k, 1.0, p, t, { tun: '#e8dcc0', sh: 0 }); ctx.save(); ctx.beginPath(); ctx.ellipse(480, 472, 360, 46, 0, 0, 2 * PI); ctx.clip(); ctx.fillStyle = 'rgba(70,150,210,.6)'; ctx.fillRect(100, 470, 760, 60); ctx.strokeStyle = 'rgba(255,255,255,.5)'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.ellipse(470, 471, 30, 5, 0, 0, 2 * PI); ctx.stroke(); ctx.restore();
}
