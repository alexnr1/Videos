
// ---------------------------------------------------------------- night street
function nightSt(t, id, u) {
  const cam = 300 + 4 * (t - SCN0('nightSt')); const lampX = 260 + ((t - SCN0('nightSt')) * 22) % 1300;
  street(t, cam, 1, { people: () => {
    const p = (() => { const q = gaitPose(0, lampX, 1, { S: 22 }); shiftPose(q, -q.x, 0); q.hands[1] = Hrel(q, 30, 30); return q; })(); CIT(lampX, 512, 0.95, p, t, 4, { hold: (e) => oilLamp(e[0] - 18, e[1], t, 0.8, 1) });
    if (id === 'n4' || id === 'n3') { const cx = -200 + (t - ls('n3')) * 18; donkey(cx + 120, 420, 0.7, t, 1); ctx.save(); ctx.translate(cx, 420); rect(-80, -60, 160, 40, '#5a3a20', 3); for (const wx of [-50, 50]) { ctx.beginPath(); ctx.arc(wx, -10, 22, 0, 2 * PI); fs('#4a2a14', 3); ctx.save(); ctx.translate(wx, -10); ctx.rotate(t * 0.8); ctx.strokeStyle = '#2a160a'; ctx.lineWidth = 3; for (let k = 0; k < 4; k++) { ctx.rotate(PI / 4); ctx.beginPath(); ctx.moveTo(-20, 0); ctx.lineTo(20, 0); ctx.stroke(); } ctx.restore(); } ctx.restore(); }
  } });
  moonAt(800, 60, 18, 1);
  const lx = lampX - cam + 24; darkness(0.72, [{ at: [lx, 470], r: 170, k: 0.95 * flick(t), warm: '255,170,80' }, { at: [800, 60], r: 260, k: 0.5 }], '2,6,22');
}
// ---------------------------------------------------------------- the mountain, Pliny, the cloud, the ship, the ash
function mtn(t, id, u) {
  bayView(t, 'dusk', { boats: 2, vh: 270 });
  if (id === 'm2' || id === 'm3') { const k = seg(u, 0.8, 2); ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(14,10,16,.72)'; ctx.beginPath(); roundRect(300, 70, 360, 160, 14); ctx.fill(); ctx.strokeStyle = 'rgba(232,200,130,.6)'; ctx.lineWidth = 1.5; ctx.stroke(); ctx.restore();
    stxt('79 AD', 480, 112, 34, '#f4e6c8', 'center', 8, k); const k2 = id === 'm3' ? seg(u, 1, 2) : 0; stxt('24 AUGUST ?', 480, 164, 22, `rgba(244,230,200,${1 - 0.6 * k2})`, 'center', 3, k);
    if (k2 > 0) { ctx.strokeStyle = `rgba(255,120,100,${k2})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(390, 164); ctx.lineTo(390 + 180 * k2, 164); ctx.stroke(); stxt('OR AUTUMN ?', 480, 204, 22, '#f0d79a', 'center', 3, seg(u, 2, 3)); }
    if (id === 'm3') { const k3 = seg(u, 4, 5); ctx.save(); ctx.globalAlpha = k3; ctx.fillStyle = TEX.plaster; ctx.fillRect(320, 280, 320, 110); ctx.fillStyle = 'rgba(230,210,180,.5)'; ctx.fillRect(320, 280, 320, 110); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.strokeRect(320, 280, 320, 110); ctx.font = '400 30px "DejaVu Serif"'; ctx.fillStyle = 'rgba(40,30,30,.75)'; ctx.textAlign = 'center'; ctx.fillText('XVI K NOV', 480, 342); ctx.restore(); stxt('A CHARCOAL NOTE, FOUND IN 2018', 480, 410, 14, '#f0d79a', 'center', 2, k3); } }
}
function plume(t, x, base, k, s = 1) { const top = base - 300 * k * s; ctx.save(); for (let i = 0; i < 14; i++) { const q = i / 13, y = lerp(base, top + 40 * s, q), r = (16 + 10 * q) * s * (0.6 + 0.4 * k); ctx.fillStyle = `rgba(${110 - 30 * q | 0},${100 - 30 * q | 0},${95 - 30 * q | 0},.92)`; blob(x + 4 * Math.sin(t * 0.4 + i), y, r); }
  for (let i = 0; i < 16; i++) { const a = i / 15, w = (150 + 30 * Math.sin(t * 0.2 + i)) * s * k, x2 = x - w + 2 * w * a, y2 = top + 10 * s * Math.sin(a * PI * 3 + t * 0.3) - 30 * s * Math.sin(a * PI); ctx.fillStyle = i % 2 ? 'rgba(120,110,104,.95)' : 'rgba(150,140,130,.95)'; blob(x2, y2, (34 + 14 * hash(i)) * s * (0.4 + 0.6 * k)); } ctx.restore(); }
function pliny(t, id, u) {
  bayView(t, 'day', { boats: 0, vx: 760, vh: 120, plume: () => plume(t, 750, 230, id === 'm5' ? 0.3 + 0.7 * seg(u, 0, 9) : 0.3, 0.8) }); tint(0.12, '255,220,180');
  ctx.fillStyle = '#c8b898'; ctx.fillRect(-60, 420, 560, 200); ctx.fillStyle = TEX.plaster; ctx.globalAlpha = 0.5; ctx.fillRect(-60, 420, 560, 200); ctx.globalAlpha = 1; rect(-60, 414, 560, 10, '#e8e0d0', 3); for (let i = 0; i < 10; i++) rect(i * 52, 380, 8, 36, '#e0d8c8', 2); rect(-60, 374, 560, 8, '#e8e0d0', 2.5);
  const p = standPose(0, 1, { face: id === 'm5' ? 'o' : 'neutral' }); if (id === 'm4') p.hands[1] = Hrel(p, 30, 26 + 4 * Math.sin(t)); CIT(240, 500, 1.0, p, t, 6, { tun: '#e8e0d0', hold: id === 'm4' ? (e) => { ctx.save(); ctx.translate(e[0] + 6, e[1] - 10); rect(-6, 0, 12, 26, '#e8dcb8', 2); ctx.restore(); } : null });
  if (id === 'm4') chip2('PLINY THE YOUNGER · AT MISENUM, ACROSS THE BAY', 480, 60, seg(u, 1, 2));
}
function shipShot(t, id, u) {
  bayView(t, 'day', { boats: 0, vx: 760, vh: 120, plume: () => plume(t, 750, 230, 1, 0.8) }); tint(0.2, '120,100,90');
  const x = 120 + u * 18; ctx.save(); ctx.translate(x, 450 + 2 * Math.sin(t)); ctx.beginPath(); ctx.moveTo(-110, 0); ctx.lineTo(110, 0); ctx.quadraticCurveTo(140, -20, 150, -40); ctx.lineTo(90, 26); ctx.lineTo(-90, 26); ctx.quadraticCurveTo(-130, 10, -120, -20); ctx.closePath(); fs('#5a3a22', 3);
  ctx.strokeStyle = '#3a2010'; ctx.lineWidth = 3; for (let k = 0; k < 9; k++) { const ph = Math.sin(t * 2 + k * 0.3); ctx.beginPath(); ctx.moveTo(-80 + k * 20, 16); ctx.lineTo(-90 + k * 20 + 10 * ph, 50); ctx.stroke(); } ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, -130); ctx.stroke(); ctx.beginPath(); ctx.moveTo(-60, -120); ctx.quadraticCurveTo(0, -100, 60, -120); ctx.lineTo(56, -30); ctx.quadraticCurveTo(0, -46, -56, -30); ctx.closePath(); fs('#e8dcc0', 3); ctx.restore();
  chip2('PLINY THE ELDER · COMMANDER OF THE FLEET', 480, 60, seg(u, 1, 2));
}
function ashShot(t, id, u) {
  bayView(t, 'ash', { boats: 0, vh: 200 }); for (let i = 0; i < 70; i++) { const x = (hash(i) * W + t * 6) % W, y = (hash(i + 1) * H + t * (10 + 8 * hash(i + 2))) % H; ctx.fillStyle = 'rgba(200,195,190,.5)'; blob(x, y, 1.2); }
  const k = seg(u, 0, 10); ctx.fillStyle = 'rgba(150,145,140,.9)'; ctx.beginPath(); ctx.moveTo(-60, 372); for (let x = -60; x <= 1020; x += 40) ctx.lineTo(x, 372 - 22 * k - 6 * Math.sin(x * 0.05)); ctx.lineTo(1020, 372); ctx.closePath(); ctx.fill(); tint(0.25, '40,36,34');
}
// ---------------------------------------------------------------- after: grass, the dig, the casts
function grass(t, id, u) {
  skyG([[0, '#6a9ac8'], [1, '#e8e0c8']], -60, 330); clouds(t * 4, 30, 'rgba(255,255,255,.85)', 1, 6); vesuvius(640, 340, 760, 150, '#4a5a44', 1); ctx.fillStyle = '#5a6a3a'; ctx.beginPath(); ctx.moveTo(540, 200); ctx.lineTo(560, 186); ctx.lineTo(600, 190); ctx.lineTo(620, 210); ctx.closePath(); ctx.fill();
  ctx.fillStyle = '#5a7a3a'; ctx.beginPath(); ctx.moveTo(-60, 340); ctx.quadraticCurveTo(300, 300, 600, 340); ctx.quadraticCurveTo(800, 360, 1020, 330); ctx.lineTo(1020, 600); ctx.lineTo(-60, 600); ctx.closePath(); ctx.fill(); ctx.fillStyle = TEX.grass; ctx.fill();
  for (let i = 0; i < 80; i++) { const x = hash(i + 7) * W, y = 360 + hash(i + 8) * 180, g = seg(u, hash(i) * 6, hash(i) * 6 + 3); ctx.strokeStyle = 'rgba(120,160,70,.8)'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + 3 * Math.sin(t + i), y - 14 * g); ctx.stroke(); }
  for (let r = 0; r < 4; r++) for (let i = 0; i < 10; i++) { ctx.fillStyle = '#3a5a2a'; blob(80 + i * 34 + r * 10, 420 + r * 26, 6); }
  pine(820, 470, 0.8); pine(120, 380, 0.5);
}
function dig(t, id, u) {
  skyG([[0, '#7aa0c8'], [1, '#e8dcc0']], -60, 300); vesuvius(660, 300, 700, 130, '#5a6a54', 0);
  ctx.fillStyle = '#7a6a4a'; ctx.fillRect(-60, 300, W + 120, 300); ctx.fillStyle = 'rgba(0,0,0,.15)'; for (let i = 0; i < 6; i++) ctx.fillRect(-60, 320 + i * 40, W + 120, 3);
  // the town coming out of the ground
  const k = id === 'x3' ? 1 : seg(u, 0, 10); ctx.save(); ctx.beginPath(); ctx.rect(180, 330 - 120 * k, 600, 200); ctx.clip(); ctx.save(); ctx.translate(-760 + 180, 120 - 60); ctx.scale(1, 1); ctx.restore();
  for (let i = 0; i < 4; i++) { const x = 200 + i * 150; ctx.fillStyle = TEX.plaster; ctx.fillRect(x, 220, 130, 310); ctx.fillStyle = '#8e2a20'; ctx.fillRect(x, 380, 130, 60); ctx.fillStyle = 'rgba(20,10,8,.8)'; ctx.fillRect(x + 30, 300, 70, 140); shadeRect(x, 220, 130, 310, 0.3); rect(x, 220, 130, 310, 'rgba(0,0,0,0)', 3); }
  if (id === 'x3') { column(260, 260, 440, 20, 1, 1); ctx.save(); ctx.translate(500, 360); ctx.fillStyle = 'rgba(245,238,220,.85)'; ctx.fillRect(-70, -12, 140, 22); ctx.font = SERIF(9); ctx.fillStyle = '#9a1e14'; ctx.textAlign = 'center'; ctx.fillText(NOTICE[0], 0, 3); ctx.restore(); }
  ctx.restore(); ctx.fillStyle = 'rgba(122,106,74,.85)'; ctx.fillRect(-60, 440, W + 120, 200); 
  // workers of 1748: hats, shovels, baskets
  for (let i = 0; i < 4; i++) { const x = 140 + i * 220, dg = Math.sin(t * 1.6 + i * 1.7), p = standPose(0, i % 2 ? -1 : 1, { face: 'focus', lean: 0.25 + 0.15 * dg, crouch: 8 }); p.hands = [Hrel(p, 30, 50 + 10 * dg), Hrel(p, 44, 30 + 10 * dg)];
    CIT(x, 500, 0.9, p, t, i + 2, { tun: ['#5a4a3a', '#3a4a5a', '#6a5a3a', '#4a3a3a'][i], hem: 20, hold: (e) => { ctx.strokeStyle = '#6a4a2a'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(e[0] - 20 * p.f, e[1] - 30); ctx.lineTo(e[0] + 20 * p.f, e[1] + 30); ctx.stroke(); ctx.beginPath(); ctx.ellipse(e[0] + 24 * p.f, e[1] + 36, 9, 5, 0, 0, 2 * PI); fs('#8a8a8a', 2); } });
    const hh = headOf(p), hd = [x + hh[0] * 0.9, 500 + (hh[1] - G) * 0.9]; ctx.save(); ctx.translate(hd[0], hd[1] - 18); ctx.beginPath(); ctx.moveTo(-26, 4); ctx.lineTo(0, -12); ctx.lineTo(26, 4); ctx.lineTo(0, -2); ctx.closePath(); fs('#2a2420', 2.5); ctx.restore(); }
  if (id === 'x2') chip2('1748 · THE EXCAVATIONS BEGIN', 480, 60, seg(u, 1, 2));
}
function cast(t, id, u) {
  if (id === 'x4') { skyG([[0, '#8aa0b8'], [1, '#e0d8c8']], -60, 260); ctx.fillStyle = '#8a8478'; ctx.fillRect(-60, 260, W + 120, 400); for (let i = 0; i < 9; i++) { ctx.fillStyle = `rgba(${60 + 10 * i},${56 + 10 * i},${50 + 10 * i},.5)`; ctx.fillRect(-60, 280 + i * 30, W + 120, 3); }
    ctx.beginPath(); ctx.ellipse(560, 420, 110, 28, 0, 0, 2 * PI); ctx.fillStyle = '#2a2620'; ctx.fill(); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.stroke(); const pour = seg(u, 4, 8); ctx.fillStyle = 'rgba(240,236,228,.95)'; ctx.beginPath(); ctx.ellipse(560, 420, 100 * pour, 22 * pour, 0, 0, 2 * PI); ctx.fill();
    const p = standPose(0, 1, { face: 'focus', lean: 0.3 }); p.hands = [Hrel(p, 40, 24), Hrel(p, 50, 10)]; CIT(400, 500, 1.05, p, t, 0, { tun: '#3a3a44', hem: 16, hold: (e) => { ctx.save(); ctx.translate(e[0] + 8, e[1]); ctx.rotate(0.6 * seg(u, 3, 4)); ctx.beginPath(); ctx.moveTo(-14, -20); ctx.lineTo(14, -20); ctx.lineTo(10, 14); ctx.lineTo(-10, 14); ctx.closePath(); fs('#8a8a8a', 2.5); ctx.restore(); } }); const hp = hpos(400, 500, 1.05, p, 1); if (u > 4 && u < 9) { ctx.strokeStyle = 'rgba(240,236,228,.95)'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(hp[0] + 24, hp[1] + 4); ctx.quadraticCurveTo(hp[0] + 60, hp[1] + 10, 540, 418); ctx.stroke(); }
    chip2('1863 · GIUSEPPE FIORELLI', 480, 60, seg(u, 1, 2)); return; }
  // a quiet museum case, seen from a distance
  ctx.fillStyle = '#14161c'; ctx.fillRect(-60, -60, W + 120, H + 120); beam(t, 480, -20, PI / 2, 520, 0.22, 0.12, '230,235,255'); ctx.fillStyle = '#22252e'; ctx.fillRect(-60, 420, W + 120, 200);
  rect(260, 380, 440, 50, '#2e323c', 3); ctx.save(); ctx.globalAlpha = 0.9; ctx.fillStyle = '#d8d4cc'; ctx.beginPath(); ctx.ellipse(470, 364, 90, 18, 0, 0, 2 * PI); ctx.fill(); ctx.beginPath(); ctx.arc(390, 352, 16, 0, 2 * PI); ctx.fill(); ctx.beginPath(); ctx.ellipse(540, 358, 30, 14, 0.4, 0, 2 * PI); ctx.fill(); ctx.restore(); shadeRect(370, 330, 220, 50, 0.3, 1);
  ctx.strokeStyle = 'rgba(200,220,255,.35)'; ctx.lineWidth = 2; ctx.strokeRect(250, 250, 460, 132); ctx.fillStyle = 'rgba(160,190,230,.06)'; ctx.fillRect(250, 250, 460, 132); ctx.strokeStyle = 'rgba(255,255,255,.12)'; ctx.beginPath(); ctx.moveTo(280, 260); ctx.lineTo(340, 370); ctx.stroke();
  const p = standPose(0, 1, { face: 'neutral' }); YOUr(160, 520, 1.1, p, t, { tun: '#a8322a' });
}
// ---------------------------------------------------------------- today
function ruins(t, id, u) {
  skyG([[0, '#4a8ad8'], [1, '#d8e8f0']], -60, 300); clouds(t, 30, 'rgba(255,255,255,.9)', 1, 5); vesuvius(700, 300, 800, 170, '#6a6a5a', 0); ctx.fillStyle = '#7a7a6a'; ctx.beginPath(); ctx.moveTo(600, 150); ctx.lineTo(640, 138); ctx.lineTo(700, 144); ctx.lineTo(740, 160); ctx.closePath(); ctx.fill();
  street(t, 360 + (t - SCN0('ruins')) * 3, 0, { scaf: 0, people: () => {
    for (let i = 0; i < 6; i++) { const x = 500 + i * 130 + 30 * Math.sin(t * 0.2 + i), p = standPose(0, i % 2 ? 1 : -1, { face: 'happy' }); if (i === 2) p.hands[1] = Hrel(p, 20, -30); rfig(x, 520 + (i % 2) * 6, 0.8, p, t + i, { tun: ['#2a6ab8', '#e8e8e8', '#e86a4a', '#4aa86a', '#f0c040', '#8a5ab8'][i], hem: 18, col: '#5a5e68', dk: '#3a3e48' }); }
    if (id === 'z2') { const w = walker(u, [[0, 420], [1, 520]], 30), p = walkPose(w, { face: 'happy' }); YOUr(w.x, 440, 0.9, p, t); }
  } }); ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = 'rgba(200,200,190,.35)'; ctx.fillRect(0, 0, W, 150); ctx.restore();
}
function obs(t, id, u) {
  skyG([[0, '#5a7ab0'], [1, '#f0d8b8']], -60, 360); vesuvius(480, 380, 900, 280, '#5a5a50', 0); ctx.fillStyle = '#6a685c'; ctx.beginPath(); ctx.moveTo(400, 104); ctx.lineTo(470, 96); ctx.lineTo(560, 104); ctx.lineTo(530, 120); ctx.lineTo(430, 120); ctx.closePath(); ctx.fill();
  smoke(t, 470, 100, 5, 0.12, '240,240,240', 50);
  ctx.save(); ctx.translate(250, 330); rect(-50, -40, 100, 40, '#e8d8b8', 3); ctx.beginPath(); ctx.moveTo(-56, -40); ctx.lineTo(0, -64); ctx.lineTo(56, -40); ctx.closePath(); fs('#a85a3a', 3); rect(-6, -100, 4, 60, '#8a8a8a', 1.5); for (let i = 0; i < 3; i++) { const q = (t * 0.6 + i / 3) % 1; ctx.strokeStyle = `rgba(255,255,255,${0.7 * (1 - q)})`; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(-4, -100, 10 + q * 40, -PI * 0.8, -PI * 0.2); ctx.stroke(); } ctx.restore();
  ctx.fillStyle = '#6a6a3a'; ctx.fillRect(-60, 380, W + 120, 200); ctx.fillStyle = TEX.grass; ctx.fillRect(-60, 380, W + 120, 200); bayWater(t, 470, 80, 'day');
  chip2('VESUVIUS OBSERVATORY · WATCHING SINCE 1841', 480, 470, seg(u, 1, 2));
}
function goodnight(t, id, u) {
  if (id === 'z4') { bayView(t, 'dusk', { boats: 2 }); return; }
  if (id === 'z5') { garden(t, id, u, 1); tint(0.55, '4,8,26'); moonAt(840, 70, 16); darkness(0.5, [{ at: [840, 70], r: 300, k: 0.6 }, { at: [640, 420], r: 120, k: 0.4 }], '2,6,20'); return; }
  const off = 1 - seg(u, 0.5, 4.5); bayView(t, 'night', { lights: off, boats: 1 });
  const k = seg(u, 4, 7); stxt('Good night.', 480, 200, 46, '#f4e6c8', 'center', 3, k, 400);
}
