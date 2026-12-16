
// ======================================================= Midnight Breach: Roulette. shared drawing + rigs
const OL = '#0b0d14';
const FA = s => `${s}px Anton, Impact, "Arial Narrow", sans-serif`;
const blob = (x, y, r) => { ctx.beginPath(); ctx.arc(x, y, Math.max(0.1, r), 0, 2 * PI); ctx.fill(); };
const ell = (x, y, rx, ry, a = 0) => { ctx.beginPath(); ctx.ellipse(x, y, Math.max(0.1, rx), Math.max(0.1, ry), a, 0, 2 * PI); };
function poly(pts, fill, stroke, lw = 3) { ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.closePath(); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.lineJoin = 'round'; ctx.stroke(); } }
function line(x1, y1, x2, y2, col, lw) { ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke(); }
function limb(pts, col, w) { ctx.lineCap = 'round'; ctx.lineJoin = 'round'; for (const [c, lw] of [[OL, w + 6], [col, w]]) { ctx.strokeStyle = c; ctx.lineWidth = lw; ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.stroke(); } }
function glow(x, y, r, col, a) { const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${col},${a})`); g.addColorStop(1, `rgba(${col},0)`); ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); }
function txt(s, x, y, size, col = '#fff', al = 'center', lw = 0, font = FA) { ctx.font = font(size); ctx.textAlign = al; ctx.textBaseline = 'middle'; if (lw) { ctx.lineJoin = 'round'; ctx.lineWidth = lw; ctx.strokeStyle = '#000'; ctx.strokeText(s, x, y); } ctx.fillStyle = col; ctx.fillText(s, x, y); }

// --------------------------------------------------------------- YOU (hoodie, big head)
// st: pose 'stand'|'walk'|'sit'|'run', ph walk phase, look -1..1, eyes 'open'|'closed'|'wide'|'narrow'|'squint',
//     mouth 'flat'|'o'|'frown'|'small'|'grit'|'smile', worry 0..1, sweat 0..1, armOut 0..1 (right arm offered), bag, keys
function drawYou(x, y, s, st, t) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s * (st.flip ? -1 : 1), s);
  const pose = st.pose || 'stand', ph = st.ph || 0, run = pose === 'run';
  const amp = pose === 'walk' ? 0.42 : run ? 0.9 : 0, bob = (pose === 'walk' ? 3 : run ? 7 : 0) * Math.abs(Math.sin(ph)), br = 1.5 * Math.sin(t * 2.2);
  const hipY = -78 - bob, shY = -152 - bob + br * 0.4, lean = run ? 0.25 : 0;
  ctx.fillStyle = 'rgba(0,0,0,.35)'; ell(0, 2, 40, 7); ctx.fill();
  // legs
  const leg = (sgn, back) => { const a = sgn * amp * Math.sin(ph), kne = [sgn * 9 + Math.sin(a) * 38, hipY + Math.cos(a) * 38];
    let foot; if (pose === 'sit') foot = [sgn * 8 + 40, -2]; else foot = [kne[0] + Math.sin(a - (run ? 0.6 : 0.25) * Math.max(0, -Math.sin(ph * sgn))) * 40, Math.min(0, kne[1] + 40)];
    const k2 = pose === 'sit' ? [sgn * 8 + 44, hipY + 4] : kne;
    limb([[sgn * 9, hipY], k2, foot], back ? '#1f2740' : '#2a3352', 17);
    ctx.fillStyle = back ? '#b9b9c0' : '#e3e3e8'; ctx.strokeStyle = OL; ctx.lineWidth = 3; ell(foot[0] + 8, foot[1] - 4, 15, 8); ctx.fill(); ctx.stroke(); };
  leg(-1, true); leg(1, false);
  ctx.rotate(lean);
  // back arm
  const arm = (sgn, back) => { const a = -sgn * amp * Math.sin(ph) * 1.1; let el, hd;
    if (!back && st.armOut) { const k = st.armOut; el = [lerp(16, 46, k), lerp(shY + 44, shY + 18, k)]; hd = [lerp(18, 86, k), lerp(shY + 86, shY + 22, k)]; }
    else if (!back && st.handMouth) { const k = st.handMouth; el = [lerp(18, 34, k), lerp(shY + 44, shY + 30, k)]; hd = [lerp(18, 8, k), lerp(shY + 86, shY - 46, k)]; }
    else { el = [sgn * 24 + Math.sin(a) * 30, shY + 42]; hd = [sgn * 22 + Math.sin(a) * 52, shY + 82 - Math.abs(Math.sin(a)) * 10]; if (pose === 'sit') hd = [sgn * 14 + 30, shY + 80]; }
    limb([[sgn * 26, shY + 8], el, hd], back ? '#244651' : '#2f5d6b', 15);
    ctx.fillStyle = back ? '#cfc8b8' : '#efe7d8'; ctx.strokeStyle = OL; ctx.lineWidth = 3; ell(hd[0], hd[1], 8, 8); ctx.fill(); ctx.stroke();
    if (!back && st.bag && st.armOut > 0.5) paperBag(hd[0] + 10, hd[1] - 6, 0.6);
  };
  arm(-1, true);
  // torso: hoodie
  poly([[-30, shY], [30, shY], [27, hipY + 6], [-27, hipY + 6]], '#2f5d6b', OL, 3.5);
  ctx.fillStyle = 'rgba(0,0,0,.22)'; ctx.beginPath(); ctx.moveTo(8, shY + 2); ctx.lineTo(28, shY + 2); ctx.lineTo(25, hipY + 4); ctx.lineTo(4, hipY + 4); ctx.fill();
  ctx.strokeStyle = 'rgba(0,0,0,.35)'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(-16, hipY - 20); ctx.lineTo(16, hipY - 20); ctx.stroke();   // pocket
  line(-6, shY + 6, -8, shY + 34, '#d9d2c4', 2.5); line(6, shY + 6, 8, shY + 34, '#d9d2c4', 2.5);   // drawstrings
  poly([[-24, shY + 2], [-14, shY - 12], [14, shY - 12], [24, shY + 2], [0, shY + 14]], '#264c58', OL, 3);   // hood
  // head
  ctx.save(); ctx.translate(st.look ? st.look * 3 : 0, shY - 44); ctx.rotate((st.tilt || 0)); drawYouHead(st, t); ctx.restore();
  arm(1, false);
  ctx.restore();
}
function drawYouHead(st, t) {
  const R = 42, lk = (st.look || 0) * 11;
  ctx.fillStyle = '#efe9dc'; ctx.strokeStyle = OL; ctx.lineWidth = 3.5; ell(0, 0, R, R * 1.02); ctx.fill(); ctx.stroke();
  ctx.fillStyle = 'rgba(120,100,90,.18)'; ctx.beginPath(); ctx.arc(0, 0, R - 2, -0.6, 1.4); ctx.arc(-8, -4, R - 6, 1.4, -0.6, true); ctx.fill();
  // hair
  ctx.fillStyle = '#251a14'; ctx.beginPath(); ctx.moveTo(-R - 1, 2); ctx.quadraticCurveTo(-R - 4, -R - 6, 0, -R - 8); ctx.quadraticCurveTo(R + 6, -R - 4, R + 1, -2);
  for (let i = 6; i >= -6; i--) { const x = i * 6.5 + lk * 0.3, y = -R * 0.55 + (i % 2 ? 7 : -1) + Math.abs(i) * 2; ctx.lineTo(x, y); } ctx.closePath(); ctx.fill(); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.stroke();
  ctx.fillStyle = '#3a2a20'; ctx.beginPath(); ctx.moveTo(-12, -R - 6); ctx.quadraticCurveTo(-2, -R - 18, 8, -R - 7); ctx.fill();
  // brows
  const w = st.worry || 0, ey = 0, ex = 15;
  ctx.strokeStyle = OL; ctx.lineWidth = 3.5; ctx.lineCap = 'round';
  for (const sg of [-1, 1]) { ctx.beginPath(); ctx.moveTo(lk + sg * (ex - 8), ey - 15 - w * 6); ctx.lineTo(lk + sg * (ex + 7), ey - 15 + w * 3 - (st.eyes === 'narrow' ? -4 : 0)); ctx.stroke(); }
  // eyes
  const bl = blinkAt(t), e = st.eyes || 'open';
  for (const sg of [-1, 1]) { const cx = lk + sg * ex;
    if (e === 'closed' || bl) { ctx.beginPath(); ctx.moveTo(cx - 6, ey + 1); ctx.quadraticCurveTo(cx, ey + 5, cx + 6, ey + 1); ctx.stroke(); continue; }
    if (e === 'wide') { ctx.fillStyle = '#fff'; ell(cx, ey, 9, 10); ctx.fill(); ctx.lineWidth = 2.5; ctx.stroke(); ctx.fillStyle = OL; blob(cx + lk * 0.15, ey + 1, 3.6); continue; }
    if (e === 'narrow' || e === 'squint') { ctx.fillStyle = OL; ell(cx, ey + 1, 6, 2.6); ctx.fill(); continue; }
    ctx.fillStyle = OL; ell(cx, ey, 5, 6.5); ctx.fill(); ctx.fillStyle = '#fff'; blob(cx + 1.6, ey - 2.4, 1.7); }
  // mouth
  const m = st.mouth || 'flat', my = 20; ctx.lineWidth = 3.2; ctx.fillStyle = '#3a1418';
  if (m === 'o') { ell(lk, my + 2, 6, 8); ctx.fill(); ctx.stroke(); }
  else if (m === 'frown') { ctx.beginPath(); ctx.moveTo(lk - 9, my + 4); ctx.quadraticCurveTo(lk, my - 4, lk + 9, my + 4); ctx.stroke(); }
  else if (m === 'grit') { ctx.fillStyle = '#fff'; ctx.fillRect(lk - 10, my - 3, 20, 8); ctx.strokeRect(lk - 10, my - 3, 20, 8); line(lk, my - 3, lk, my + 5, OL, 1.5); }
  else if (m === 'smile') { ctx.beginPath(); ctx.moveTo(lk - 10, my - 1); ctx.quadraticCurveTo(lk, my + 8, lk + 10, my - 1); ctx.stroke(); }
  else if (m === 'small') { ell(lk, my + 1, 3.5, 3); ctx.fill(); }
  else { ctx.beginPath(); ctx.moveTo(lk - 7, my); ctx.lineTo(lk + 7, my); ctx.stroke(); }
  if (st.sweat) { ctx.save(); ctx.globalAlpha = st.sweat; ctx.fillStyle = '#9fd8ff'; ctx.strokeStyle = OL; ctx.lineWidth = 2; const sy = -18 + 6 * ((t * 0.7) % 1); ctx.beginPath(); ctx.moveTo(R - 4, sy - 10); ctx.quadraticCurveTo(R + 6, sy + 2, R - 4, sy + 6); ctx.quadraticCurveTo(R - 12, sy + 2, R - 4, sy - 10); ctx.fill(); ctx.stroke(); ctx.restore(); }
}
const blinkAt = t => { const p = (t + 0.37) % 3.7; return p < 0.12; };
function paperBag(x, y, s) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  poly([[-26, -30], [26, -30], [30, 36], [-30, 36]], '#c79a5c', OL, 3.5); ctx.fillStyle = 'rgba(0,0,0,.18)'; ctx.fillRect(8, -28, 20, 62);
  ctx.strokeStyle = '#8c6436'; ctx.lineWidth = 3; ctx.beginPath(); for (let i = 0; i < 6; i++) ctx.lineTo(-26 + i * 10.4, -30 + (i % 2 ? 7 : 0)); ctx.stroke();
  for (const [cx, cy] of [[-10, -36], [8, -38], [0, -44]]) { ctx.fillStyle = '#f0a020'; ctx.strokeStyle = OL; ctx.lineWidth = 2.5; ell(cx, cy, 9, 7); ctx.fill(); ctx.stroke(); ctx.fillStyle = 'rgba(255,255,220,.7)'; blob(cx - 3, cy - 2, 2.5); }
  ctx.restore(); }
function keysIcon(x, y, s, a = 0) { ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s); ctx.strokeStyle = '#c9ccd4'; ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(0, 0, 12, 0, 2 * PI); ctx.stroke();
  for (const [an, L] of [[0.5, 46], [1.1, 38]]) { ctx.save(); ctx.rotate(an); poly([[10, -5], [10 + L, -5], [10 + L, 5], [10 + L - 8, 5], [10 + L - 8, 10], [10 + L - 16, 10], [10 + L - 16, 5], [10, 5]], '#d8dbe2', OL, 2.5); ctx.restore(); } ctx.restore(); }

// --------------------------------------------------------------- HER (Kuchisake-onna)
// st: tilt (rad), mask 1 = on, 0 = pulled down; eyes 'smile'|'open'|'narrow'|'wide'; arm 'down'|'take'; sc 0..1 scissors; wind
function drawHer(x, y, s, st, t) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ctx.fillStyle = 'rgba(0,0,0,.4)'; ell(0, 2, 44, 8); ctx.fill();
  // legs + heels
  for (const sg of [-1, 1]) { limb([[sg * 11, -60], [sg * 10, -8]], '#17131a', 8); poly([[sg * 10 - 8, -10], [sg * 10 + 10, -10], [sg * 10 + 14, 0], [sg * 10 - 6, 0]], '#2a0d12', OL, 2.5); line(sg * 10 - 6, -2, sg * 10 - 8, 6, OL, 3); }
  const sw = (st.wind || 0) * Math.sin(t * 1.3) * 4;
  // hair back mass
  ctx.save(); ctx.translate(0, -252); ctx.rotate((st.tilt || 0) * 0.5);
  ctx.fillStyle = '#0c0b10'; ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-30, -24); ctx.quadraticCurveTo(-48, 60, -44 + sw, 140); ctx.lineTo(44 + sw, 140); ctx.quadraticCurveTo(48, 60, 30, -24); ctx.quadraticCurveTo(0, -48, -30, -24); ctx.fill(); ctx.stroke(); ctx.restore();
  // coat
  const cy0 = -214, hem = -56;
  poly([[-34, cy0], [34, cy0], [46 + sw * 0.5, hem], [-46 + sw * 0.5, hem]], '#c8b38a', OL, 3.5);
  ctx.fillStyle = 'rgba(70,50,30,.28)'; ctx.beginPath(); ctx.moveTo(10, cy0); ctx.lineTo(34, cy0); ctx.lineTo(46 + sw * 0.5, hem); ctx.lineTo(16, hem); ctx.fill();
  ctx.fillStyle = '#a8946c'; ctx.fillRect(-38, -146, 76, 11); ctx.strokeStyle = OL; ctx.lineWidth = 2.5; ctx.strokeRect(-38, -146, 76, 11); ctx.fillStyle = '#6b5a3c'; ctx.fillRect(-6, -148, 12, 15);
  line(0, cy0 + 10, 4 + sw * 0.4, hem, 'rgba(60,45,25,.55)', 2.5); for (const by of [-190, -170, -120, -96]) { ctx.fillStyle = '#5d4b32'; blob(-9, by, 3); blob(13, by, 3); }
  poly([[-20, cy0 - 4], [-2, cy0 + 40], [-10, cy0 + 52], [-34, cy0 + 4]], '#bba47a', OL, 2.5); poly([[20, cy0 - 4], [2, cy0 + 40], [10, cy0 + 52], [34, cy0 + 4]], '#a8946c', OL, 2.5);
  // arms (sleeves)
  const tk = st.arm === 'take' ? (st.armK ?? 1) : 0;
  for (const sg of [-1, 1]) { const take = sg === 1 && tk;
    const el = take ? [lerp(40, 54, tk), lerp(-160, -176, tk)] : [sg * 42, -160], hd = take ? [lerp(42, 96, tk), lerp(-100, -168, tk)] : [sg * 44, -98];
    limb([[sg * 30, cy0 + 6], el, hd], sg === 1 ? '#b29e76' : '#c8b38a', 17);
    ctx.fillStyle = '#e4ded2'; ctx.strokeStyle = OL; ctx.lineWidth = 2.5; ell(hd[0], hd[1] + 4, 7, 9); ctx.fill(); ctx.stroke();
    for (let f = -1; f <= 1; f++) line(hd[0] + f * 3.5, hd[1] + 10, hd[0] + f * 4.5, hd[1] + 22, '#e4ded2', 3);
    if (sg === -1 && st.sc) { ctx.save(); ctx.translate(hd[0], hd[1] + 6); ctx.rotate(-0.3); ctx.globalAlpha = st.sc;
      for (const a of [-0.12, 0.12]) { ctx.save(); ctx.rotate(a); poly([[-3, 0], [3, 0], [1, 62 * st.sc], [-1, 62 * st.sc]], '#dfe6ee', OL, 2); ctx.restore(); }
      ctx.strokeStyle = '#2a2a33'; ctx.lineWidth = 3; ell(-6, -6, 6, 5); ctx.stroke(); ell(6, -6, 6, 5); ctx.stroke(); ctx.restore(); }
  }
  // head
  ctx.save(); ctx.translate(0, -252); ctx.rotate(st.tilt || 0); drawHerHead(st, t); ctx.restore();
  ctx.restore();
}
function drawHerHead(st, t) {
  // neck + face
  ctx.fillStyle = '#d9d3c6'; ctx.fillRect(-8, 22, 16, 18);
  ctx.fillStyle = '#e8e3d8'; ctx.strokeStyle = OL; ctx.lineWidth = 3; ell(0, 0, 25, 31); ctx.fill(); ctx.stroke();
  // eyes
  const e = st.eyes || 'open';
  for (const sg of [-1, 1]) { const cx = sg * 10, cy = -4;
    if (e === 'smile') { ctx.strokeStyle = '#120a0e'; ctx.lineWidth = 3.2; ctx.beginPath(); ctx.moveTo(cx - 7, cy + 2); ctx.quadraticCurveTo(cx, cy - 6, cx + 7, cy + 2); ctx.stroke(); continue; }
    if (e === 'narrow') { ctx.fillStyle = '#120a0e'; ell(cx, cy, 7, 1.8); ctx.fill(); continue; }
    ctx.fillStyle = '#f4f0e8'; ell(cx, cy, 7, e === 'wide' ? 6 : 4.2); ctx.fill(); ctx.fillStyle = '#120a0e'; blob(cx, cy, e === 'wide' ? 3.2 : 3); ctx.fillStyle = 'rgba(255,60,60,.8)'; blob(cx + 1, cy - 1, 0.9);
    ctx.strokeStyle = '#120a0e'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(cx - 8, cy - 2); ctx.quadraticCurveTo(cx, cy - 7, cx + 8, cy - 2); ctx.stroke(); }
  // mouth under the mask: a stylised long smile (no gore)
  const m = st.mask ?? 1;
  if (m < 1) { ctx.strokeStyle = '#3a0910'; ctx.lineWidth = 2.6; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(-24, 2); ctx.quadraticCurveTo(-14, 20, 0, 19); ctx.quadraticCurveTo(14, 20, 24, 2); ctx.stroke();
    ctx.strokeStyle = 'rgba(140,20,30,.5)'; ctx.lineWidth = 1.4; for (const sg of [-1, 1]) { ctx.beginPath(); ctx.moveTo(sg * 24, 2); ctx.lineTo(sg * 20, 8); ctx.stroke(); } }
  // mask
  ctx.save(); ctx.translate(0, (1 - m) * 32); ctx.globalAlpha = m < 0.05 ? 0 : 1;
  ctx.strokeStyle = '#d8d8d2'; ctx.lineWidth = 1.6; for (const sg of [-1, 1]) { ctx.beginPath(); ctx.moveTo(sg * 20, 6); ctx.quadraticCurveTo(sg * 30, 0, sg * 24, -6); ctx.stroke(); }
  ctx.fillStyle = '#f6f6f1'; ctx.strokeStyle = OL; ctx.lineWidth = 2.6; ctx.beginPath(); ctx.moveTo(-21, 4); ctx.quadraticCurveTo(0, 0, 21, 4); ctx.lineTo(18, 24); ctx.quadraticCurveTo(0, 30, -18, 24); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.strokeStyle = 'rgba(0,0,0,.18)'; ctx.lineWidth = 1.5; for (const yy of [11, 17]) { ctx.beginPath(); ctx.moveTo(-18, yy); ctx.quadraticCurveTo(0, yy + 3, 18, yy); ctx.stroke(); } ctx.restore();
  // fringe + side curtains of hair
  ctx.fillStyle = '#0c0b10'; ctx.strokeStyle = OL; ctx.lineWidth = 2.5;
  ctx.beginPath(); ctx.moveTo(-27, 4); ctx.quadraticCurveTo(-30, -36, 0, -34); ctx.quadraticCurveTo(30, -36, 27, 4); ctx.lineTo(24, -12); for (let i = 5; i >= -5; i--) ctx.lineTo(i * 4.6, -13 + (i % 2) * 2.5); ctx.lineTo(-24, -12); ctx.closePath(); ctx.fill(); ctx.stroke();
  for (const sg of [-1, 1]) { ctx.beginPath(); ctx.moveTo(sg * 24, -14); ctx.quadraticCurveTo(sg * 30, 30, sg * 26, 80); ctx.lineTo(sg * 18, 80); ctx.quadraticCurveTo(sg * 22, 30, sg * 18, -6); ctx.closePath(); ctx.fill(); ctx.stroke(); }
  ctx.strokeStyle = 'rgba(110,130,170,.35)'; ctx.lineWidth = 1.4; for (let i = -3; i <= 3; i++) { ctx.beginPath(); ctx.moveTo(i * 6, -30); ctx.quadraticCurveTo(i * 7, -22, i * 6, -15); ctx.stroke(); }
  // wet drips
  ctx.fillStyle = 'rgba(170,200,240,.8)'; for (let i = 0; i < 3; i++) { const q = (t * 0.8 + i * 0.33) % 1; blob(-24 + i * 24, 80 * (i === 1 ? 0 : 1) - 12 + q * 30 + (i === 1 ? -6 : 0), 1.8); }
}
const lin = k => clamp(k);
function roundRect(x, y, w, h, r) { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.lineTo(x + w - r, y); ctx.quadraticCurveTo(x + w, y, x + w, y + r); ctx.lineTo(x + w, y + h - r); ctx.quadraticCurveTo(x + w, y + h, x + w - r, y + h); ctx.lineTo(x + r, y + h); ctx.quadraticCurveTo(x, y + h, x, y + h - r); ctx.lineTo(x, y + r); ctx.quadraticCurveTo(x, y, x + r, y); ctx.closePath(); }
