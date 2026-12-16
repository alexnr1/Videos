
// ================================================================ POMPEII: environments
function skyG(stops, y0 = 0, y1 = H) { const g = ctx.createLinearGradient(0, y0, 0, y1); stops.forEach(([k, c]) => g.addColorStop(k, c)); ctx.fillStyle = g; ctx.fillRect(-200, y0, W + 400, y1 - y0); }
function moonAt(x, y, r, a = 1) { bloom(x, y, r * 6, '190,205,255', 0.16 * a); ctx.fillStyle = `rgba(244,240,224,${a})`; blob(x, y, r); ctx.fillStyle = `rgba(190,185,170,${0.4 * a})`; blob(x - r * 0.3, y - r * 0.25, r * 0.26); blob(x + r * 0.35, y + r * 0.3, r * 0.17); blob(x + r * 0.2, y - r * 0.45, r * 0.1); }
function softStars(t, n, y1, a = 1) { for (let i = 0; i < n; i++) { const tw = 0.55 + 0.45 * Math.sin(t * (0.4 + hash(i + 9)) + i * 3); ctx.fillStyle = `rgba(235,240,255,${a * tw * (0.35 + 0.65 * hash(i + 3))})`; blob(hash(i + 1) * W * 1.2 - 60, hash(i + 2) * y1, 0.5 + 1.1 * hash(i + 4) ** 3); } }
function tint(a, col = '8,14,40', x = -200, y = -200, w = W + 400, h = H + 400) { ctx.fillStyle = `rgba(${col},${a})`; ctx.fillRect(x, y, w, h); }
function litWins(t, n, x0, x1, y0, y1, seed, a = 1, off = 1) { for (let i = 0; i < n; i++) { if (hash(i + seed + 7) > off) continue; const x = x0 + (x1 - x0) * hash(i + seed), y = y0 + (y1 - y0) * hash(i + seed + 1), f = 0.85 + 0.15 * Math.sin(t * (2 + hash(i)) + i);
    ctx.fillStyle = `rgba(255,190,110,${0.9 * a * f})`; ctx.fillRect(x, y, 3, 4); bloom(x + 1.5, y + 2, 12, '255,170,90', 0.22 * a * f); } }
// ---------------------------------------------------------------- the bay: sea in front, the town on the shore, Vesuvius behind
function bayView(t, mode = 'night', o = {}) {
  const night = mode === 'night' || mode === 'good', dusk = mode === 'dusk', ash = mode === 'ash';
  if (night) skyG([[0, '#050a1c'], [0.45, '#0d1836'], [0.62, '#1c2a52']]); else if (dusk) skyG([[0, '#2a2c58'], [0.35, '#8a5a78'], [0.6, '#e89a6a']]); else if (ash) skyG([[0, '#3a3634'], [0.6, '#6a625a']]); else skyG([[0, '#3a4c86'], [0.4, '#9a8aa8'], [0.62, '#f2b484']]);
  if (night) { softStars(t, 160, 300, o.stars ?? 1); moonAt(o.mx ?? 170, o.my ?? 92, 22, o.moon ?? 1); }
  if (dusk || mode === 'dawn') bloom(o.sx ?? 520, 330, 260, '255,190,130', 0.35);
  // far headland (Sorrento side) on the left, hazy
  ctx.fillStyle = night ? '#141c38' : ash ? '#4a4440' : dusk ? '#5a4a6a' : '#7a6a8a'; ctx.beginPath(); ctx.moveTo(-200, 330); ctx.quadraticCurveTo(-40, 280, 120, 300); ctx.quadraticCurveTo(220, 312, 300, 330); ctx.closePath(); ctx.fill();
  // Vesuvius: one big cone in 79 AD, vines on the lower slopes
  vesuvius(o.vx ?? 640, 336, 760, o.vh ?? 236, night ? '#16241e' : ash ? '#3a3430' : dusk ? '#3a3a4a' : '#3e5a44', !night && !ash);
  if (o.plume) o.plume();
  if (!night && !ash) { ctx.save(); ctx.globalAlpha = 0.25; fog(t, 290, 40, 0.3, dusk ? '255,200,170' : '255,220,200'); ctx.restore(); }
  // the town on the shore
  ctx.save(); ctx.translate(40, 352); ctx.scale(0.42, 0.42); roofsRow(0, 0, 1500, 30, 'roof', 3); ctx.restore();
  ctx.save(); ctx.translate(150, 360); ctx.scale(0.3, 0.3); for (let k = 0; k < 6; k++) column(40 + k * 40, -150, 0, 18, 0, 0); ctx.beginPath(); ctx.moveTo(10, -150); ctx.lineTo(130, -210); ctx.lineTo(250, -150); ctx.closePath(); fs('#d8ccb4', 3); ctx.restore();
  if (night) tint(0.66, '6,12,36', 0, 300, W, 80); else if (dusk) tint(0.3, '60,30,60', 0, 300, W, 80); else if (ash) tint(0.45, '70,66,62', 0, 300, W, 80); else tint(0.15, '60,50,90', 0, 300, W, 80);
  if (night && (o.lights ?? 1) > 0) litWins(t, 26, 60, 680, 326, 356, 11, 1, o.lights ?? 1);
  // shore line + city wall
  ctx.fillStyle = night ? '#0a1024' : '#5a5040'; ctx.fillRect(0, 364, W, 6);
  bayWater(t, 370, 170, night ? 'night' : mode === 'day' ? 'day' : 'dawn');
  if (night && (o.moon ?? 1) > 0) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 26; i++) { const y = 376 + i * 6.3, w = 8 + i * 1.6 + 6 * Math.sin(t * 1.3 + i * 2); ctx.fillStyle = `rgba(200,210,255,${0.16 * (1 - i / 30) * (o.moon ?? 1)})`; ctx.fillRect((o.mx ?? 170) - w / 2 + 4 * Math.sin(t + i), y, w, 2); } ctx.restore(); }
  if (mode === 'dawn' || dusk) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 22; i++) { const y = 376 + i * 7, w = 20 + i * 3 + 8 * Math.sin(t * 1.1 + i * 2); ctx.fillStyle = `rgba(255,190,130,${0.2 * (1 - i / 24)})`; ctx.fillRect((o.sx ?? 520) - w / 2, y, w, 2.2); } ctx.restore(); }
  const bt = o.boats ?? 3; for (let i = 0; i < bt; i++) { const x = ((150 + i * 300 + t * (3 + i)) % 1100) - 70, y = 420 + i * 34; boat(x, y, 0.5 + i * 0.18, t, 1); if (night) { ctx.fillStyle = 'rgba(255,200,120,.9)'; blob(x + 8, y - 4, 1.8); bloom(x + 8, y - 4, 14, '255,170,90', 0.3); } }
  fog(t, 380, 60, night ? 0.1 : 0.12, night ? '120,140,200' : '255,220,210');
}
// ---------------------------------------------------------------- dawn bedroom: the window looks over the roofs to the bay
function dawnRoom(t, id, u) {
  const wx = 340, wy = 64, ww = 290, wh = 262, k = clamp((t - SCN0('dawn')) / 70);
  ctx.save(); ctx.beginPath(); ctx.rect(wx, wy, ww, wh); ctx.clip();
  skyG([[0, '#28305c'], [0.35, lerpC('#5a5a8a', '#9a8aa8', k)], [0.6, lerpC('#c88a8a', '#f4b888', k)]], wy, wy + wh * 0.75);
  bloom(560, 250, 140, '255,200,150', 0.25 + 0.35 * k); softStars(t, 30, 160, 1 - k);
  vesuvius(640, 252, 420, 132, '#4a4a68', 0);
  bayWater(t, 250, 90, 'dawn'); ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 12; i++) { ctx.fillStyle = `rgba(255,200,150,${0.22 * (1 - i / 12)})`; ctx.fillRect(540 - 12 - i * 3, 254 + i * 6, 24 + i * 6, 2); } ctx.restore();
  const sails = id === 'd5' ? 1 : 0.6; for (let i = 0; i < 3; i++) { ctx.save(); ctx.globalAlpha = sails; boat(620 - ((t * (2.5 + i) + i * 90) % 340), 272 + i * 16, 0.32 + i * 0.07, t, 1); ctx.restore(); }
  ctx.save(); ctx.translate(wx - 40, 316); ctx.scale(0.55, 0.55); roofsRow(0, 0, 700, 40, 'roof', 9); ctx.restore(); tint(0.35, '40,30,70', wx, 280, ww, 60); smoke(t, 470, 290, 5, 0.18, '220,215,230', 60);
  birds(t, 3, wx, 100, ww, 60, 0.7); ctx.restore();
  // the wall around the window
  ctx.save(); ctx.beginPath(); ctx.rect(-50, -50, W + 100, H + 100); ctx.rect(wx, wy, ww, wh); ctx.fillStyle = TEX.plaster; ctx.fill('evenodd'); ctx.fillStyle = 'rgba(40,24,40,.72)'; ctx.fill('evenodd'); ctx.restore();
  fresco(0, 330, W, 110, '#5a1c18', { birds: false, pw: 160 }); tint(0.45, '20,10,30', 0, 330, W, 110);
  rect(wx - 10, wy - 10, ww + 20, 10, '#5a3a24', 3); rect(wx - 10, wy + wh, ww + 20, 12, '#5a3a24', 3); rect(wx - 10, wy, 10, wh, '#4a2e1c', 3); rect(wx + ww, wy, 10, wh, '#4a2e1c', 3);
  ctx.beginPath(); ctx.moveTo(wx + ww + 10, wy); ctx.lineTo(wx + ww + 70, wy + 20); ctx.lineTo(wx + ww + 70, wy + wh - 16); ctx.lineTo(wx + ww + 10, wy + wh); ctx.closePath(); ctx.fillStyle = TEX.wood; ctx.fill(); ctx.fillStyle = 'rgba(60,30,10,.55)'; ctx.fill(); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.stroke();
  // floor + light patch
  ctx.fillStyle = TEX.mosaic; ctx.fillRect(0, 440, W, 100); tint(0.6, '40,20,30', 0, 440, W, 100); aoBand(0, 440, W, 22, 0.5, 0);
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createLinearGradient(0, wy, 0, 540); g.addColorStop(0, `rgba(255,190,150,${0.1 + 0.1 * k})`); g.addColorStop(1, 'rgba(255,190,150,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(wx, wy + wh); ctx.lineTo(wx + ww, wy + wh); ctx.lineTo(wx + ww + 160, 540); ctx.lineTo(wx + 120, 540); ctx.closePath(); ctx.fill(); ctx.restore();
  // the bed (lectus) and you
  rect(40, 404, 270, 16, '#6a4026', 3); rect(52, 420, 10, 30, '#4a2a16', 2); rect(290, 420, 10, 30, '#4a2a16', 2); ctx.beginPath(); roundRect(46, 388, 258, 20, 8); fs('#c8b48a', 3); ctx.beginPath(); roundRect(50, 380, 50, 16, 7); fs('#e0d4b8', 2.5);
  const up = id === 'd4' || id === 'd5' ? seg(t, ls('d4') + 0.5, ls('d4') + 3.5) : 0;
  if (up < 0.5) { const p = lyingPose(0, { breath: 0.02 * Math.sin(t * 1.4), face: 'sleep' }); YOUr(176, 400, 0.95, p, t, { sh: 0 }); ctx.beginPath(); ctx.moveTo(140, 384); ctx.quadraticCurveTo(200, 368 + Math.sin(t * 1.4), 290, 384); ctx.lineTo(296, 398); ctx.lineTo(136, 398); ctx.closePath(); fs('#7a4a6a', 3); }
  else { const p = sitPose(0, 1, { face: id === 'd5' ? 'happy' : 'yawn' }); p.y = G - 6; p.feet = [[62, G - 2], [76, G]]; p.hands = [Hrel(p, -14, 60), Hrel(p, 8, 54)]; p.headTilt = -0.1; YOUr(110, 392, 0.82, p, t, { sit: 1, sh: 0 }); ctx.beginPath(); ctx.moveTo(100, 384); ctx.quadraticCurveTo(160, 380, 220, 386); ctx.lineTo(220, 398); ctx.lineTo(100, 398); ctx.closePath(); fs('#7a4a6a', 3); }
  oilLamp(840, 426, t, 1, 3); bloom(861, 417, 60, '255,170,90', 0.25);
  // the twelve hours of daylight
  const hk = id === 'd3' || id === 'd4' ? seg(t, ls('d3') + 1, ls('d3') + 3) * (id === 'd4' ? 1 - seg(t, le('d4') - 1.2, le('d4')) : 1) : 0;
  if (hk > 0) { ctx.save(); ctx.globalAlpha = hk; ctx.fillStyle = 'rgba(14,10,24,.78)'; ctx.beginPath(); roundRect(40, 82, 260, 214, 14); ctx.fill(); ctx.strokeStyle = 'rgba(232,200,130,.6)'; ctx.lineWidth = 1.5; ctx.stroke();
    const cx = 170, cy = 222, r = 88, sum = id === 'd4' ? 0.5 + 0.5 * Math.sin((t - ls('d4')) * 0.9) : 1, span = PI * (0.62 + 0.38 * sum);
    for (let i = 0; i < 12; i++) { const a0 = -PI / 2 - span / 2 + span * i / 12, a1 = a0 + span / 12 - 0.02; ctx.strokeStyle = i % 2 ? 'rgba(232,190,110,.9)' : 'rgba(250,224,170,.9)'; ctx.lineWidth = 16; ctx.beginPath(); ctx.arc(cx, cy, r, a0, a1); ctx.stroke();
      const am = (a0 + a1) / 2; ctx.save(); ctx.font = SERIF(11); ctx.fillStyle = '#e8dcc0'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII'][i], cx + Math.cos(am) * (r - 22), cy + Math.sin(am) * (r - 22)); ctx.restore(); }
    stxt('TWELVE HOURS OF DAYLIGHT', cx, 104, 15, '#f0d79a', 'center', 2); ctx.fillStyle = '#ffd27a'; const sa = -PI / 2 - span / 2 + span * ((t * 0.05) % 1); blob(cx + Math.cos(sa) * (r + 14), cy + Math.sin(sa) * (r + 14), 5); bloom(cx + Math.cos(sa) * (r + 14), cy + Math.sin(sa) * (r + 14), 20, '255,200,110', 0.5);
    if (id === 'd4') { stxt(sum > 0.5 ? 'SUMMER · ONE HOUR ≈ 75 MIN' : 'WINTER · ONE HOUR ≈ 45 MIN', cx, 248, 13, '#e8dcc0', 'center', 1.5, 1, 400); } ctx.restore(); }
}
function lerpC(a, b, k) { const p = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16)), A = p(a), B = p(b); return `rgb(${A.map((v, i) => Math.round(lerp(v, B[i], k))).join(',')})`; }
// ---------------------------------------------------------------- the atrium
function atrium(t, id, u) {
  ctx.fillStyle = '#1a0e0a'; ctx.fillRect(-100, -300, W + 200, 1000);
  // back wall: yellow frieze, red panels, black dado, the tablinum opening in the middle
  ctx.fillStyle = TEX.plaster; ctx.fillRect(-60, 60, W + 120, 350); fresco(-60, 112, 470, 296, '#8e2a20', { pw: 118 }); fresco(550, 112, 470, 296, '#8e2a20', { pw: 118 });
  ctx.fillStyle = '#c99a3a'; ctx.fillRect(-60, 60, W + 120, 52); ctx.globalAlpha = 0.3; ctx.fillStyle = TEX.plaster; ctx.fillRect(-60, 60, W + 120, 52); ctx.globalAlpha = 1;
  ctx.strokeStyle = 'rgba(90,40,20,.6)'; ctx.lineWidth = 2; for (let x = -60; x < W + 60; x += 26) { ctx.beginPath(); ctx.moveTo(x, 70); ctx.lineTo(x + 13, 100); ctx.lineTo(x + 26, 70); ctx.stroke(); }
  ctx.fillStyle = '#120806'; ctx.fillRect(410, 150, 140, 260); ctx.fillStyle = 'rgba(160,60,40,.5)'; ctx.fillRect(410, 150, 140, 18); ctx.beginPath(); ctx.moveTo(410, 168); ctx.quadraticCurveTo(440, 300, 420, 410); ctx.lineTo(410, 410); ctx.closePath(); ctx.fillStyle = '#6a2a3a'; ctx.fill(); ctx.beginPath(); ctx.moveTo(550, 168); ctx.quadraticCurveTo(520, 300, 540, 410); ctx.lineTo(550, 410); ctx.closePath(); ctx.fill();
  column(410, 150, 410, 16, 0, 1); column(550, 150, 410, 16, 0, 1);
  // ceiling with the square opening (compluvium)
  ctx.fillStyle = '#2a160c'; ctx.fillRect(-60, -40, W + 120, 100); skyG([[0, '#8ab0d8'], [1, '#d8e4f0']], -40, 60); ctx.fillStyle = '#2a160c'; ctx.fillRect(-60, -40, 400, 100); ctx.fillRect(620, -40, 420, 100);
  ctx.fillStyle = TEX.roof; ctx.save(); ctx.beginPath(); ctx.moveTo(340, 60); ctx.lineTo(360, 30); ctx.lineTo(600, 30); ctx.lineTo(620, 60); ctx.closePath(); ctx.fill(); ctx.restore(); for (let x = -60; x < W + 60; x += 70) rect(x, 46, 60, 14, '#3a2010', 2);
  rect(330, 54, 300, 10, '#4a2a16', 3);
  // floor: mosaic + the shallow pool (impluvium)
  ctx.fillStyle = TEX.mosaic; ctx.fillRect(-60, 408, W + 120, 200); const fg = ctx.createLinearGradient(0, 408, 0, 540); fg.addColorStop(0, 'rgba(30,14,8,.6)'); fg.addColorStop(1, 'rgba(30,14,8,.1)'); ctx.fillStyle = fg; ctx.fillRect(-60, 408, W + 120, 200); aoBand(-60, 408, W + 120, 16, 0.55, 0);
  ctx.beginPath(); ctx.moveTo(352, 432); ctx.lineTo(608, 432); ctx.lineTo(652, 492); ctx.lineTo(308, 492); ctx.closePath(); ctx.fillStyle = TEX.marble; ctx.fill(); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.stroke();
  ctx.save(); ctx.beginPath(); ctx.moveTo(364, 438); ctx.lineTo(596, 438); ctx.lineTo(632, 484); ctx.lineTo(328, 484); ctx.closePath(); const wg = ctx.createLinearGradient(0, 438, 0, 484); wg.addColorStop(0, '#5a7a9a'); wg.addColorStop(1, '#a8c4dc'); ctx.fillStyle = wg; ctx.fill(); ctx.clip();
  ctx.strokeStyle = 'rgba(255,255,255,.35)'; ctx.lineWidth = 1; for (let i = 0; i < 4; i++) { const q = ((t * 0.3 + i / 4) % 1), cx = 420 + 130 * hash(Math.floor(t * 0.3 + i / 4) * 7 + i); ctx.globalAlpha = 1 - q; ctx.beginPath(); ctx.ellipse(cx, 462, 4 + 40 * q, 1.5 + 9 * q, 0, 0, 2 * PI); ctx.stroke(); } ctx.globalAlpha = 1;
  ctx.fillStyle = 'rgba(255,255,255,.18)'; for (let i = 0; i < 8; i++) ctx.fillRect(380 + i * 30 + 8 * Math.sin(t + i), 446 + (i % 3) * 12, 18, 1.5); ctx.restore();
  // light from the opening
  shaft(t, [[350, 60], [610, 60], [640, 490], [320, 490]], 0.1, '255,236,200');
  // household shrine (lararium)
  const lx = 812; rect(lx - 66, 330, 132, 16, '#d8ccb4', 3); ctx.fillStyle = '#7a1c16'; ctx.fillRect(lx - 52, 230, 104, 100); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.strokeRect(lx - 52, 230, 104, 100);
  for (const s of [-1, 1]) { ctx.save(); ctx.translate(lx + s * 22, 296); ctx.scale(0.36, 0.36); const p = standPose(0, -s, {}); p.hands = [Hrel(p, 30, -10), Hrel(p, -10, 40)]; rfig(0, 0, 1, p, 0, { tun: '#e8d8a8', col: '#c8a050', dk: '#a07830', sh: 0 }); ctx.restore(); }
  ctx.strokeStyle = '#4a8a4a'; ctx.lineWidth = 3; ctx.beginPath(); for (let x = -46; x <= 46; x += 4) { const y = 318 + 4 * Math.sin(x * 0.25); x === -46 ? ctx.moveTo(lx + x, y) : ctx.lineTo(lx + x, y); } ctx.stroke();
  column(lx - 58, 230, 330, 11, 1, 0); column(lx + 58, 230, 330, 11, 1, 0); ctx.beginPath(); ctx.moveTo(lx - 72, 230); ctx.lineTo(lx, 194); ctx.lineTo(lx + 72, 230); ctx.closePath(); fs('#e4dccc', 3);
  oilLamp(lx - 28, 326, t, 0.7, 5); bloom(lx - 13, 319, 50, '255,170,90', 0.3);
  if (id === 'h5' && u > 3) { ctx.fillStyle = '#c88a4a'; blob(lx + 14, 326, 4); ctx.fillStyle = 'rgba(120,20,30,.9)'; ctx.beginPath(); ctx.ellipse(lx + 30, 327, 6, 2.5, 0, 0, 2 * PI); ctx.fill(); }
  // strongbox, plants
  rect(80, 366, 92, 46, '#5a3a20', 3); for (let i = 0; i < 5; i++) for (let j = 0; j < 2; j++) { ctx.fillStyle = '#c8a050'; blob(92 + i * 17, 378 + j * 20, 2.4); } rect(76, 360, 100, 8, '#7a5030', 2.5);
  for (const px of [256, 700]) { ctx.beginPath(); ctx.moveTo(px - 16, 410); ctx.lineTo(px + 16, 410); ctx.lineTo(px + 12, 380); ctx.lineTo(px - 12, 380); ctx.closePath(); fs('#a8582e', 2.5); ctx.fillStyle = '#3a5a2a'; for (let i = 0; i < 6; i++) { ctx.beginPath(); ctx.ellipse(px + 14 * Math.sin(i * 1.3), 366 - i * 5, 12, 5, i, 0, 2 * PI); ctx.fill(); } }
  // you: walk in, look up, visit the shrine, tie your sandals, walk out
  { const s0 = ls('h1'), keys = [[0, -80], [0.6, 240], [ls('h4') - s0 + 0.5, 690], [ls('h6') - s0 + 0.4, 600], [ls('h7') - s0 + 4.6, -100]], w = walker(t - s0, keys, 46);
    const tie = id === 'h7' && u > 1 && u < 4.4, p = tie ? standPose(0, -1, { face: 'focus', crouch: 14, lean: 0.32 }) : walkPose(w, { face: id === 'h2' ? 'o' : 'happy', face2: id === 'h5' || id === 'h4' ? 1 : w.d });
    if (tie) p.hands = [Hrel(p, 22, 62), Hrel(p, 30, 60)]; if (id === 'h2' || id === 'h3') { p.headTilt = -0.35; p.look = -2; } if (id === 'h5' && !w.mv && u > 1) p.hands[1] = Hrel(p, 40, 8 + 4 * Math.sin(t)); if (id === 'h6') p.headTilt = -0.12;
    YOUr(w.x, 520, 1.05, p, t); }
  // the cistern under the floor (seen when the camera tilts down)
  ctx.fillStyle = '#2a1c12'; ctx.fillRect(-60, 540, W + 120, 260); ctx.fillStyle = '#3a2818'; for (let i = 0; i < 60; i++) blob(hash(i) * W, 550 + hash(i + 1) * 240, 2 + 4 * hash(i + 2));
  ctx.beginPath(); ctx.ellipse(480, 690, 170, 70, 0, 0, 2 * PI); fs('#16222c', 3); ctx.save(); ctx.clip(); ctx.fillStyle = '#3a6a8a'; ctx.fillRect(300, 700 + 3 * Math.sin(t), 360, 80); ctx.restore();
  ctx.strokeStyle = '#6a6a6a'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(480, 492); ctx.lineTo(480, 640); ctx.stroke(); for (let i = 0; i < 3; i++) { const q = (t * 0.8 + i / 3) % 1; ctx.fillStyle = 'rgba(150,200,240,.9)'; blob(480, 640 + q * 60, 2.5); }
}
// ---------------------------------------------------------------- a Pompeii street (world 2200 wide)
const NOTICE = ['CN · HELVIVM · SABINVM · AED · O · V · F', 'M · EPIDIVM · SABINVM · IIVIR', 'C · IVLIVM · POLYBIVM · AED'];
function street(t, cam, night = 0, o = {}) {
  if (night) { skyG([[0, '#04081a'], [1, '#121c3c']], -100, 160); softStars(t, 80, 120); } else { skyG([[0, '#6a9ac8'], [1, '#e8d8c0']], -100, 160); clouds(t, -20, 'rgba(255,248,240,.8)', 1, 5, 0.7); }
  ctx.save(); ctx.translate(-cam, 0);
  // facades: houses and shops in a row
  for (let i = 0; i < 14; i++) { const x = i * 165 - 40, w = 160, top = 70 + 30 * hash(i + 3), wall = ['#c9a26a', '#b8846a', '#d8c09a', '#a8603e'][i % 4];
    ctx.fillStyle = TEX.plaster; ctx.fillRect(x, top, w, 340 - top); ctx.fillStyle = wall; ctx.globalAlpha = 0.55; ctx.fillRect(x, top, w, 340 - top); ctx.globalAlpha = 1; ctx.fillStyle = '#8e2a20'; ctx.fillRect(x, 286, w, 50);
    ctx.beginPath(); ctx.moveTo(x - 6, top); ctx.lineTo(x + w + 6, top); ctx.lineTo(x + w - 4, top - 18); ctx.lineTo(x + 4, top - 18); ctx.closePath(); ctx.save(); ctx.clip(); ctx.fillStyle = TEX.roof; ctx.fillRect(x - 6, top - 18, w + 12, 18); ctx.restore(); ctx.strokeStyle = OL; ctx.lineWidth = 2.5; ctx.stroke();
    if (i % 3 !== 1) { ctx.fillStyle = '#140c08'; ctx.fillRect(x + 30, 186, 100, 150); rect(x + 30, 186, 100, 150, 'rgba(0,0,0,0)', 3);
      if (night) { ctx.fillStyle = TEX.wood; ctx.fillRect(x + 30, 186, 100, 150); ctx.fillStyle = 'rgba(30,14,4,.5)'; ctx.fillRect(x + 30, 186, 100, 150); for (let k = 1; k < 6; k++) { ctx.fillStyle = 'rgba(0,0,0,.5)'; ctx.fillRect(x + 30 + k * 17, 186, 2, 150); } }
      else { rect(x + 36, 300, 88, 36, '#d8ccb4', 2.5); for (let k = 0; k < 3; k++) amphora(x + 50 + k * 26, 296, 0.5, ['#b8693e', '#a85a30', '#c8784a'][k]); bloom(x + 80, 240, 50, '255,170,90', 0.12); } }
    else { rect(x + 60, 226, 40, 110, '#3a2010', 3); ctx.fillStyle = '#c8a050'; blob(x + 90, 284, 3); }
    if (i % 2 === 0) { ctx.save(); ctx.translate(x + 80, 150); ctx.fillStyle = 'rgba(245,238,220,.85)'; ctx.fillRect(-72, -16, 144, 26); ctx.font = SERIF(10); ctx.fillStyle = '#9a1e14'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(NOTICE[(i / 2) % 3], 0, -3); ctx.restore(); }
    ctx.strokeStyle = 'rgba(40,20,10,.55)'; ctx.lineWidth = 0.9; ctx.font = '400 9px "DejaVu Sans"'; ctx.fillStyle = 'rgba(30,14,8,.6)'; if (i % 3 === 2) ctx.fillText(['SALVE', 'VALE', 'FELIX', 'AMICI'][i % 4], x + 10, 322); if (i % 4 === 1) { ctx.beginPath(); ctx.moveTo(x + 120, 320); ctx.lineTo(x + 140, 312); ctx.moveTo(x + 124, 328); ctx.lineTo(x + 146, 326); ctx.stroke(); }
    shadeRect(x, top, w, 340 - top, 0.25); }
  if (night) tint(0.6, '4,8,30', -100, -100, 2400, 460);
  // scaffolding on a damaged house
  if (o.scaf !== 0) { const sx = 1720; ctx.strokeStyle = 'rgba(30,14,6,.7)'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(sx + 20, 120); ctx.lineTo(sx + 50, 170); ctx.lineTo(sx + 40, 220); ctx.lineTo(sx + 70, 260); ctx.stroke(); for (const px of [sx, sx + 70, sx + 140]) rect(px, 110, 7, 228, '#8a6038', 2); for (const py of [150, 230]) rect(sx - 6, py, 160, 7, '#a07040', 2); ctx.strokeStyle = '#6a4828'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(sx, 150); ctx.lineTo(sx + 70, 230); ctx.moveTo(sx + 140, 150); ctx.lineTo(sx + 70, 230); ctx.stroke(); }
  // far pavement, road, near pavement
  ctx.fillStyle = '#8a7a66'; ctx.fillRect(-100, 336, 2400, 18); ctx.fillStyle = '#5a5046'; ctx.fillRect(-100, 352, 2400, 4);
  ctx.fillStyle = TEX.basalt; ctx.fillRect(-100, 356, 2400, 104); ctx.fillStyle = 'rgba(0,0,0,.25)'; ctx.fillRect(-100, 356, 2400, 104); aoBand(-100, 356, 2400, 14, 0.5, 0);
  for (const ry of [386, 428]) { ctx.fillStyle = 'rgba(0,0,0,.4)'; ctx.fillRect(-100, ry, 2400, 5); ctx.fillStyle = 'rgba(255,255,255,.07)'; ctx.fillRect(-100, ry + 5, 2400, 1.5); }
  for (const sx of [520, 1480]) for (const [dy, s] of [[374, 0.85], [408, 1.0], [446, 1.15]]) { ctx.beginPath(); ctx.ellipse(sx, dy, 34 * s, 12 * s, 0, 0, PI); ctx.lineTo(sx - 34 * s, dy - 12 * s); ctx.ellipse(sx, dy - 12 * s, 34 * s, 12 * s, 0, PI, 0, true); ctx.closePath(); ctx.fillStyle = '#3e3e48'; ctx.fill(); ctx.strokeStyle = OL; ctx.lineWidth = 2.5; ctx.stroke(); ctx.fillStyle = '#6e6e78'; ctx.beginPath(); ctx.ellipse(sx, dy - 12 * s, 34 * s, 12 * s, 0, 0, 2 * PI); ctx.fill(); ctx.stroke(); ctx.fillStyle = 'rgba(255,255,255,.12)'; ctx.beginPath(); ctx.ellipse(sx - 8 * s, dy - 15 * s, 16 * s, 4 * s, 0, 0, 2 * PI); ctx.fill(); }
  // fountain on the corner
  const fx = 980; rect(fx - 10, 238, 20, 70, '#9a9488', 3); ctx.beginPath(); ctx.arc(fx, 262, 13, 0, 2 * PI); fs('#b8b0a0', 2.5); ctx.fillStyle = OL; blob(fx - 4, 259, 1.8); blob(fx + 4, 259, 1.8); blob(fx, 268, 2.2);
  ctx.strokeStyle = night ? 'rgba(170,190,230,.5)' : 'rgba(190,225,255,.85)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(fx, 270); ctx.quadraticCurveTo(fx + 4, 290, fx + 2 + Math.sin(t * 9), 312); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(fx - 54, 308); ctx.lineTo(fx + 54, 308); ctx.lineTo(fx + 58, 346); ctx.lineTo(fx - 58, 346); ctx.closePath(); fs('#a8a294', 3); ctx.fillStyle = night ? '#2a3a5a' : '#6a9ab8'; ctx.fillRect(fx - 50, 309, 100, 7); for (let i = 0; i < 3; i++) { const q = (t * 0.9 + i / 3) % 1; ctx.strokeStyle = `rgba(255,255,255,${0.5 * (1 - q)})`; ctx.lineWidth = 1; ctx.beginPath(); ctx.ellipse(fx + 2, 312, 6 + 30 * q, 2 + 2 * q, 0, 0, 2 * PI); ctx.stroke(); }
  ctx.fillStyle = TEX.basalt; ctx.fillRect(-100, 460, 2400, 140); ctx.fillStyle = 'rgba(150,130,110,.55)'; ctx.fillRect(-100, 460, 2400, 140); rect(-100, 458, 2400, 8, '#7a6e60', 2.5);
  if (o.people) o.people();
  ctx.restore();
}
