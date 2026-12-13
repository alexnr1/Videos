// ======================================================= BIRTHDAY BATTLE: THE PIRATE SHIP (original)
// Twelve birthday months run across a pirate ship under cannon fire in one long spaced-out line. Action from frame 1.
const V = 128, FB = 600, FD = 250, FF = FB + FD, SL = 46, FIN = 5300;
const M = {
  jan: { col: '#7fd4ff', dk: '#3a8fc0', full: 'JANUARY' }, feb: { col: '#ff6fb1', dk: '#c44683', full: 'FEBRUARY' },
  mar: { col: '#5fd35a', dk: '#38953a', full: 'MARCH' }, apr: { col: '#2fd0c2', dk: '#1d8f86', full: 'APRIL' },
  may: { col: '#d6e94a', dk: '#93a222', full: 'MAY' }, jun: { col: '#ffd23f', dk: '#c09a10', full: 'JUNE' },
  jul: { col: '#ff4f45', dk: '#b8312b', full: 'JULY' }, aug: { col: '#ff9b2f', dk: '#c26a12', full: 'AUGUST' },
  sep: { col: '#4f7dff', dk: '#2e50bf', full: 'SEPTEMBER' }, oct: { col: '#b673ff', dk: '#7d44c4', full: 'OCTOBER' },
  nov: { col: '#d2875a', dk: '#955532', full: 'NOVEMBER' }, dec: { col: '#f3f3f6', dk: '#9aa0ae', full: 'DECEMBER' },
};
const ORDER = Object.keys(M); ORDER.forEach((k, i) => { M[k].name = k.toUpperCase(); M[k].i = i; });
const blob = (x, y, r) => { ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * PI); ctx.fill(); };
const FONT = (s, w = 900) => `${w} ${s}px "Inter Display", Inter, "DejaVu Sans", sans-serif`;

// ----------------------------------------------- the line, the dangers
const LINE = ['sep', 'apr', 'jul', 'mar', 'dec', 'jan', 'jun', 'feb', 'oct', 'nov', 'may', 'aug'];   // front to back
const SLOT = {}; LINE.forEach((k, i) => SLOT[k] = i);
const GAP = 48;
const HZ = [
  { type: 'bomb', who: 'miss', t: 1.05, fly: 0.9 }, { type: 'bomb', who: 'jul', t: 3.4, fly: 1.1 }, { type: 'bomb', who: 'sep', t: 6.2, fly: 1.0 },
  { type: 'geyser', who: 'oct', t: 9.0 }, { type: 'geyser', who: 'jan', t: 11.8 },
  { type: 'plank', who: 'feb', t: 14.6 }, { type: 'plank', who: 'nov', t: 17.6 },
  { type: 'stal', who: 'mar', t: 21.0 }, { type: 'stal', who: 'jun', t: 24.3 },
  { type: 'flow', who: 'may', t: 28.2 }, { type: 'flow', who: 'aug', t: 31.8 },
];
const VICT = {}; HZ.forEach(h => { if (h.who !== 'miss') VICT[h.who] = h; });
const LEAD = { bomb: 0, geyser: 0.6, plank: 0, stal: 0.4, flow: 1.4 };
const ZONES = [{ x0: -1400, x1: 1500, k: 'deck' }, { x0: 1500, x1: 2350, k: 'bridge' }, { x0: 2350, x1: 3150, k: 'hold' }, { x0: 3150, x1: 8000, k: 'escape' }];
const FINAL_T0 = 32.4;

function osc(k, t) { const i = M[k].i; return 13 * Math.sin(0.55 * t + 6.3 * hash(i + 1)) + 7 * Math.sin(1.3 * t + 6.3 * hash(i + 21)); }
function xNom(k, t) {
  let o = -GAP * SLOT[k] + osc(k, t);
  if (k === 'apr') o = lerp(o, -14, seg(t, FINAL_T0, FINAL_T0 + 2.5));
  if (k === 'dec') { o = lerp(o, -95, seg(t, FINAL_T0, FINAL_T0 + 2.8)); o += 40 * sm((t - 37.4) / 3.2); }
  return 60 + V * t + o;
}
const crossNom = (k, X) => { let a = 0, b = 80; for (let i = 0; i < 50; i++) { const m = (a + b) / 2; if (xNom(k, m) < X) a = m; else b = m; } return (a + b) / 2; };
const T_WIN = crossNom('apr', FIN), T_2ND = crossNom('dec', FIN);
FREEZE = T_WIN + 2.6; END = FREEZE + 4.2;
function xAt(k, t) {
  const h = VICT[k]; if (h) { const ts = h.t - LEAD[h.type]; if (t > ts) return xNom(k, ts) + V * 0.13 * (1 - Math.exp(-(t - ts) / 0.13)); }
  if (k === 'apr' && t > T_WIN) return FIN + V * 0.7 * (1 - Math.exp(-(t - T_WIN) / 0.7));
  if (k === 'dec' && t > T_2ND) return FIN + V * 0.45 * (1 - Math.exp(-(t - T_2ND) / 0.45));
  return xNom(k, t);
}
const vAt = (k, t) => (xAt(k, t + 0.03) - xAt(k, t - 0.03)) / 0.06;
function zOf(k, t) { const i = M[k].i; return (SLOT[k] % 2 ? 0.68 : 0.28) + 0.05 * Math.sin(0.4 * t + 6.3 * hash(i + 61)); }
const E = { miss: {} }; ORDER.forEach(k => E[k] = {});
HZ.forEach(h => { const e = E[h.who]; if (h.who === 'miss') { e.at = xNom('jul', h.t) + 34; e.z = 1.0; return; } e.out = h.t; e.how = h.type; e.at = xAt(h.who, h.t); e.z = zOf(h.who, h.t); });
const OUT_ORDER = ORDER.filter(k => E[k].out !== undefined).sort((a, b) => E[a].out - E[b].out);
const OUT_AT = {}; for (const k of OUT_ORDER) OUT_AT[k] = E[k].out;
const left = t => 12 - OUT_ORDER.filter(k => t > OUT_AT[k]).length;

// the lava flow that chases them from behind
const FLOWS = HZ.filter(h => h.type === 'flow');
function backAlive(t) { let m = 1e9; for (const k of ORDER) { const h = VICT[k]; if (h && t >= h.t - LEAD[h.type]) continue; m = Math.min(m, xAt(k, t)); } return m; }
const flowBase = t => backAlive(t) - lerp(200, 120, seg(t, 25, 40, lin));
function flowX(t) {
  if (t < 23) return -1e5;
  let f = flowBase(t);
  for (const h of FLOWS) { const tt = h.t - 1.4, xv = E[h.who].at;
    if (t >= tt && t < h.t) f = lerp(flowBase(tt - 0.01), xv, sm((t - tt) / 1.4));
    else if (t >= h.t && t < h.t + 1.6) f = lerp(xv, flowBase(t), sm((t - h.t) / 1.6)); }
  if (t > T_WIN - 1) f = Math.min(f, FIN - 170);
  return f;
}

// ----------------------------------------------- camera
let camX = 0, ZOOM = 1;
const SX = (x, z) => x - camX - SL * z + 40, SY = (z, h = 0) => FB + z * FD - h, SCZ = z => 0.6 + 0.2 * z;
function camAt(t) {
  let acc = 0, zacc = 0, n = 0;
  for (let j = 0; j < 9; j++) { const ts = Math.max(0, t - j * 0.15), al = ORDER.filter(k => E[k].out === undefined || ts < E[k].out + 0.9); const xs = al.map(k => xAt(k, ts));
    let lo = Math.min(...xs), hi = Math.max(...xs); const f = flowX(ts); if (f > -1e4) lo = Math.min(lo, f + 30);
    const Z = clamp(440 / (hi - lo + 150), 0.84, 1.45), half = 270 / Z;
    let c = (lo + hi) / 2 - 232; c = Math.max(c, hi - 250 - half + 62); c = Math.min(c, lo - 250 + half - 26);
    let wf = 0; for (const h of FLOWS) { const tt = h.t - 1.4, w = seg(ts, tt - 0.7, tt) * (1 - seg(ts, h.t + 0.4, h.t + 1.1)); if (w > 0) { c = lerp(c, E[h.who].at - 205, w); wf = Math.max(wf, w); } }
    acc += c + (t - ts) * V * (1 - wf) * (ts < T_WIN ? 1 : 0); zacc += Z; n++; }
  let c = acc / n; if (t > T_WIN - 1.5) c = Math.min(c, FIN - 230);
  ZOOM = zacc / n; return c;
}

// ----------------------------------------------- runners
const arc = (x, x0, L, Hh) => { const u = (x - x0) / L; return u > 0 && u < 1 ? Hh * Math.sin(PI * u) : 0; };
function runnerState(k, t) {
  const ev = E[k], x = xAt(k, t), v = vAt(k, t), z = zOf(k, t), d = x + 5000, fin = k === 'apr' || k === 'dec';
  let p, h = 0, alpha = 1, clipY = null, lay = 'run', spin = 0;
  const run = face => { const q = gaitPose(-d, d, 1, { S: 30, lift: 18, swing: 34, lean: 0.26, crouch: 10, bob: 4 }); q.face = face; return q; };
  p = v > 12 ? run(fin && t > FINAL_T0 + 4 ? 'strain' : (t < 1 ? 'angry' : 'fear')) : standPose(0, 1, { face: 'fear', crouch: 4 });
  // hopping over holes, craters and rubble
  HZ.forEach(hz => { if (hz.who === k || t < hz.t) return; const e = E[hz.who];
    if (hz.type === 'plank') h = Math.max(h, arc(x, Math.floor(e.at / 40) * 40 - 50, 140, 46));
    else if (hz.type !== 'flow' && Math.abs(z - e.z) < 0.26) h = Math.max(h, arc(x, e.at - 55, 130, 40)); });
  if (h > 1) { p = standPose(0, 1, { crouch: 20, face: 'angry' }); p.feet = [[-14, G - 14], [18, G - 4]]; p.hands = [Hrel(p, -26, -20), Hrel(p, 28, -30)]; }
  if (t > 0.75 && t < 1.6 && Math.abs(x - E.miss.at) < 150) p.face = 'shock';
  const vh = VICT[k];
  if (vh) { const q = t - vh.t;
    if (vh.type === 'bomb') { if (q > -0.4 && q < 0) p.face = 'shock'; if (q >= 0) { alpha = 0; lay = 'gone'; } }
    if (vh.type === 'geyser' && q >= -0.6) { if (q < 0) { p = standPose(0, 1, { face: 'shock', crouch: 8, lean: 0.18 * Math.sin(q * 30) }); p.hands = [Hrel(p, -30, -40), Hrel(p, 30, -46)]; }
      else { p = standPose(0, 1, { face: 'shock', crouch: 10 }); p.hands = [Hrel(p, -30, -50), Hrel(p, 30, -54)]; h = 460 * outQ(q / 0.8); spin = q * 5; alpha = clamp(1 - (q - 0.5) / 0.4); lay = 'fly'; } }
    if (vh.type === 'plank') { if (q > -0.35 && q < 0) p.face = 'shock'; if (q >= 0) { p = standPose(0, 1, { face: 'shock', crouch: 12 }); p.hands = [Hrel(p, -30, -50), Hrel(p, 30, -54)]; h = -600 * q * q - 40 * q; lay = 'trap'; clipY = SY(1.0) + 2; alpha = clamp(1 - (q - 0.55) / 0.3); } }
    if (vh.type === 'stal') { if (q >= -0.4 && q < 0) { p = standPose(0, 1, { face: 'shock', crouch: 6, lean: -0.2 }); p.hands = [Hrel(p, -22, -60), Hrel(p, 24, -64)]; } if (q >= 0) { alpha = 0; lay = 'gone'; } }
    if (vh.type === 'flow' && q >= -1.4) { const tr = q + 1.4; p = standPose(0, 1, { face: tr < 0.3 ? 'shock' : 'fear', crouch: 34, lean: 0.55 }); p.hands = [Hrel(p, 30, 70), Hrel(p, 40, 66)];
      if (tr > 0.4 && q < 0) { p.lean = -0.1; p.face = 'shock'; p.hands = [Hrel(p, -36, -10 + 8 * Math.sin(t * 20)), Hrel(p, -30, -4)]; }
      if (q >= 0) { h = -170 * q; clipY = SY(z) + 2; alpha = clamp(1 - (q - 0.3) / 0.5); lay = 'sink'; } } }
  if (k === 'apr' && t > T_WIN) { p = v > 30 ? run('laugh') : standPose(0, 1, { face: 'laugh' }); p.hands = [Hrel(p, -26, -58), Hrel(p, 26, -62)]; if (v <= 30) h = 16 * Math.abs(Math.sin((t - T_WIN) * 6)); }
  if (k === 'dec' && t > T_2ND + 0.3 && v < 30) { p = standPose(0, 1, { face: 'frown', crouch: 18, lean: 0.35 }); p.hands = [Hrel(p, 16, 52), Hrel(p, 22, 50)]; }
  return { k, x, z, h, p: solve(p), alpha, lay, clipY, spin };
}
function tagAt(sx, y, k, dead) {
  const c = M[k]; ctx.save(); ctx.font = FONT(17); const w = ctx.measureText(c.name).width + 14, hh = 24;
  ctx.beginPath(); roundRect(sx - w / 2, y - hh, w, hh, 9); ctx.moveTo(sx - 6, y - 1); ctx.lineTo(sx, y + 7); ctx.lineTo(sx + 6, y - 1);
  ctx.fillStyle = dead ? '#55505c' : c.col; ctx.fill(); ctx.strokeStyle = '#120d16'; ctx.lineWidth = 2.5; ctx.stroke();
  ctx.fillStyle = dead ? '#2a2630' : '#120d16'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(c.name, sx, y - hh / 2 + 1);
  if (dead) { ctx.strokeStyle = '#ff2b3a'; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(sx - w / 2 + 4, y - hh + 2); ctx.lineTo(sx + w / 2 - 4, y - 2); ctx.moveTo(sx + w / 2 - 4, y - hh + 2); ctx.lineTo(sx - w / 2 + 4, y - 2); ctx.stroke(); }
  ctx.restore();
}
function drawRunner(R, t) {
  if (R.alpha <= 0.01) return; const sx = SX(R.x, R.z), sy = SY(R.z, R.h), s = SCZ(R.z);
  ctx.save(); ctx.globalAlpha = R.alpha;
  if (R.h >= 0 && R.lay === 'run') { ctx.fillStyle = 'rgba(0,0,0,.35)'; ctx.beginPath(); ctx.ellipse(sx, SY(R.z), 17 * s / 0.6, 5, 0, 0, 2 * PI); ctx.fill(); }
  if (R.clipY !== null) { ctx.beginPath(); ctx.rect(sx - 80, 0, 160, R.clipY); ctx.clip(); }
  ctx.translate(sx, sy); ctx.scale(s, s); if (R.spin) { ctx.translate(0, -G + HIP_H); ctx.rotate(R.spin); ctx.translate(0, G - HIP_H); } ctx.translate(0, -G); drawFigure(R.p, M[R.k].col, M[R.k].dk, t); ctx.restore();
  if (R.lay === 'run') tagAt(sx, sy - (HIP_H + HEADC + HEAD_R) * s - 8, R.k, false);
}

// ----------------------------------------------- scenery (pirate ship at night)
const quad = (pts, fill, stroke, lw = 2) => { ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.closePath(); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.stroke(); } };
const floorQuad = (x0, x1, z0, z1, fill, stroke, lw) => quad([[SX(x0, z0), SY(z0)], [SX(x1, z0), SY(z0)], [SX(x1, z1), SY(z1)], [SX(x0, z1), SY(z1)]], fill, stroke, lw);
function nightSky(a, b, t) {
  const g = ctx.createLinearGradient(0, -200, 0, FB); g.addColorStop(0, '#070a1c'); g.addColorStop(0.6, '#1a2350'); g.addColorStop(1, '#3b3f72'); ctx.fillStyle = g; ctx.fillRect(a, -220, b - a, FB + 220);
  for (let i = 0; i < 60; i++) { const sx = ((hash(i) * 900 - camX * 0.02) % 900 + 900) % 900 - 150, sy = hash(i + 9) * 420 - 100; if (sx < a - 4 || sx > b + 4) continue;
    ctx.fillStyle = `rgba(255,255,240,${0.35 + 0.35 * Math.sin(t * (1 + 2 * hash(i + 4)) + i)})`; ctx.fillRect(sx, sy, 2.5, 2.5); }
  const mx = 410 - camX * 0.03, my = 130; const mg = ctx.createRadialGradient(mx, my, 30, mx, my, 170); mg.addColorStop(0, 'rgba(255,245,210,.45)'); mg.addColorStop(1, 'rgba(255,245,210,0)'); ctx.fillStyle = mg; ctx.fillRect(mx - 170, my - 170, 340, 340);
  ctx.fillStyle = '#f6efd6'; blob(mx, my, 46); ctx.fillStyle = 'rgba(200,190,160,.5)'; blob(mx - 14, my - 10, 9); blob(mx + 16, my + 12, 7); blob(mx + 4, my - 22, 5);
  for (let i = 0; i < 5; i++) { const cx = ((hash(i + 40) * 1100 + t * 8 - camX * 0.05) % 1100 + 1100) % 1100 - 250, cy = 40 + 220 * hash(i + 41); ctx.fillStyle = 'rgba(20,24,52,.75)'; ctx.beginPath(); ctx.ellipse(cx, cy, 90, 16, 0, 0, 2 * PI); ctx.ellipse(cx + 40, cy - 10, 50, 14, 0, 0, 2 * PI); ctx.fill(); }
}
function seaBand(a, b, t, y0, y1) {
  const g = ctx.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, '#243a6e'); g.addColorStop(1, '#0d1a38'); ctx.fillStyle = g; ctx.fillRect(a, y0, b - a, y1 - y0);
  const mx = 410 - camX * 0.03; for (let i = 0; i < 9; i++) { const yy = y0 + 4 + i * (y1 - y0) / 9, w = 30 + 16 * i; ctx.fillStyle = `rgba(255,240,200,${0.35 - i * 0.03})`; ctx.fillRect(mx - w / 2 + 8 * Math.sin(t * 2 + i), yy, w, 2); }
  ctx.strokeStyle = 'rgba(160,190,240,.25)'; ctx.lineWidth = 2; for (let i = 0; i < 14; i++) { const x = ((hash(i + 70) * 700 - camX * 0.1 + t * 10) % 700 + 700) % 700 - 100, y = y0 + 6 + (y1 - y0 - 10) * hash(i + 71); ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + 10, y - 4, x + 20, y); ctx.stroke(); }
}
let FIRE = 0;
function enemyShip(t, base) {
  const cx = 150 - camX * 0.06, y = base; ctx.save(); ctx.translate(cx, y + 2 * Math.sin(t * 1.2)); ctx.rotate(0.02 * Math.sin(t * 0.9));
  ctx.fillStyle = '#0c0e1d'; ctx.beginPath(); ctx.moveTo(-120, -34); ctx.lineTo(120, -40); ctx.lineTo(96, 0); ctx.lineTo(-100, 0); ctx.closePath(); ctx.fill(); ctx.fillRect(70, -58, 50, 20);
  ctx.strokeStyle = '#0c0e1d'; ctx.lineWidth = 5; for (const [mx, h] of [[-60, 120], [10, 150], [70, 110]]) { ctx.beginPath(); ctx.moveTo(mx, -34); ctx.lineTo(mx, -34 - h); ctx.stroke();
    ctx.fillStyle = '#2b3160'; ctx.beginPath(); ctx.moveTo(mx - 30, -30 - h + 12); ctx.quadraticCurveTo(mx + 6, -34 - h * 0.55, mx - 30, -50); ctx.lineTo(mx + 30, -50); ctx.quadraticCurveTo(mx + 46, -34 - h * 0.55, mx + 30, -30 - h + 12); ctx.closePath(); ctx.fill(); }
  ctx.fillStyle = '#0c0e1d'; ctx.fillRect(10, -184, 30, 20); ctx.fillStyle = '#e8e8e8'; blob(22, -176, 4); ctx.fillRect(17, -172, 10, 3);
  for (let i = 0; i < 5; i++) { const px = -80 + i * 38; ctx.fillStyle = FIRE > 0.05 && i % 2 === 0 ? `rgba(255,190,80,${FIRE})` : '#2a2f55'; ctx.fillRect(px, -24, 10, 8); }
  if (FIRE > 0.05) { const gg = ctx.createRadialGradient(0, -20, 6, 0, -20, 150 * FIRE); gg.addColorStop(0, `rgba(255,190,90,${0.8 * FIRE})`); gg.addColorStop(1, 'rgba(255,120,40,0)'); ctx.fillStyle = gg; ctx.fillRect(-160, -170, 320, 300);
    for (let i = 0; i < 5; i++) { ctx.fillStyle = `rgba(190,190,210,${0.5 * FIRE})`; blob(-80 + i * 38 + 30 * (1 - FIRE), -20 - 20 * (1 - FIRE), 12 + 20 * (1 - FIRE)); } }
  ctx.restore();
}
function bulwark(a, b) {
  const y0 = FB - 64; ctx.fillStyle = '#4a2a17'; ctx.fillRect(a, y0, b - a, 64);
  ctx.strokeStyle = 'rgba(0,0,0,.35)'; ctx.lineWidth = 2; for (let x = Math.floor((camX - 100) / 34) * 34; x < camX + 700; x += 34) { const sx = x - camX + 40; ctx.beginPath(); ctx.moveTo(sx, y0 + 10); ctx.lineTo(sx, FB); ctx.stroke(); }
  ctx.fillStyle = '#7a4a28'; ctx.fillRect(a, y0 - 4, b - a, 14); ctx.fillStyle = 'rgba(255,220,160,.18)'; ctx.fillRect(a, y0 - 4, b - a, 3);
}
function woodDeck(a, b, t, dark = 0) {
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB, b - a, H + 200 - FB); ctx.clip();
  const g = ctx.createLinearGradient(0, FB, 0, H); g.addColorStop(0, dark ? '#4a2f1c' : '#7a5232'); g.addColorStop(1, dark ? '#24160c' : '#45291a'); ctx.fillStyle = g; ctx.fillRect(a, FB, b - a, H + 200 - FB);
  ctx.strokeStyle = 'rgba(0,0,0,.32)'; ctx.lineWidth = 2;
  for (let r = 0; r < 18; r++) { const z0 = r * 0.11, z1 = z0 + 0.11; ctx.beginPath(); ctx.moveTo(a, SY(z0)); ctx.lineTo(b, SY(z0)); ctx.stroke();
    for (let gx = Math.floor((camX - 300) / 170) * 170 + (r * 61) % 170; gx < camX + 900; gx += 170) { ctx.beginPath(); ctx.moveTo(SX(gx, z0), SY(z0)); ctx.lineTo(SX(gx, z1), SY(z1)); ctx.stroke(); } }
  ctx.fillStyle = 'rgba(255,230,180,.05)'; for (let r = 0; r < 18; r += 2) floorQuad(camX - 400, camX + 1200, r * 0.11 + 0.02, r * 0.11 + 0.05, 'rgba(255,230,180,.05)');
  ctx.restore();
}
function cannonProp(x) {   // a cannon against the rail
  const sx = SX(x, -0.02), sy = SY(-0.02); if (sx < -80 || sx > W + 80) return;
  ctx.fillStyle = '#3b2414'; ctx.fillRect(sx - 26, sy - 22, 52, 18); ctx.fillStyle = '#1a1a1e'; blob(sx - 16, sy - 4, 8); blob(sx + 16, sy - 4, 8);
  ctx.fillStyle = '#23242c'; ctx.save(); ctx.translate(sx, sy - 30); ctx.rotate(-0.12); ctx.beginPath(); roundRect(-30, -10, 64, 20, 9); ctx.fill(); ctx.fillStyle = '#3a3b46'; ctx.fillRect(-26, -8, 50, 4); ctx.restore();
  ctx.fillStyle = '#15161c'; for (let i = 0; i < 3; i++) blob(sx + 40 + i * 12, sy - 6, 6); blob(sx + 46, sy - 15, 6);
}
function mast(x, t) {
  const sx = SX(x, -0.05), sy = SY(-0.05); if (sx < -260 || sx > W + 260) return;
  ctx.strokeStyle = 'rgba(30,20,12,.7)'; ctx.lineWidth = 2; for (const d of [-170, -90, 90, 170]) { ctx.beginPath(); ctx.moveTo(sx + d, FB - 60); ctx.lineTo(sx, -40); ctx.stroke(); }
  ctx.fillStyle = '#5a3820'; ctx.fillRect(sx - 9, -220, 18, sy + 220); ctx.fillStyle = 'rgba(255,220,160,.15)'; ctx.fillRect(sx - 9, -220, 5, sy + 220);
  ctx.fillStyle = '#4a2c18'; ctx.fillRect(sx - 120, 40, 240, 9); ctx.fillRect(sx - 100, 250, 200, 8);
  const bl = 10 * Math.sin(t * 1.4 + x);
  for (const [y0, y1, w] of [[49, 236, 110], [-210, 30, 120]]) { const sg = ctx.createLinearGradient(sx - w, 0, sx + w, 0); sg.addColorStop(0, '#cdbf9f'); sg.addColorStop(0.5, '#efe3c4'); sg.addColorStop(1, '#bfae8c'); ctx.fillStyle = sg;
    ctx.beginPath(); ctx.moveTo(sx - w, y0); ctx.lineTo(sx + w, y0); ctx.quadraticCurveTo(sx + w + 22 + bl, (y0 + y1) / 2, sx + w - 6, y1); ctx.lineTo(sx - w + 6, y1); ctx.quadraticCurveTo(sx - w + 22 + bl, (y0 + y1) / 2, sx - w, y0); ctx.fill();
    ctx.strokeStyle = 'rgba(90,70,40,.35)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(sx - w + 20, (y0 + y1) / 2); ctx.quadraticCurveTo(sx, (y0 + y1) / 2 + 14, sx + w - 10, (y0 + y1) / 2); ctx.stroke(); }
  if (Math.round(x / 520) % 2 === 0) { ctx.fillStyle = '#121214'; ctx.fillRect(sx - 30, 92, 60, 40 + 0 * bl); ctx.fillStyle = '#efe9da'; blob(sx, 106, 9); ctx.fillRect(sx - 6, 112, 12, 7); ctx.fillStyle = '#121214'; blob(sx - 3.5, 105, 2.4); blob(sx + 3.5, 105, 2.4);
    ctx.strokeStyle = '#efe9da'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(sx - 14, 120); ctx.lineTo(sx + 14, 128); ctx.moveTo(sx + 14, 120); ctx.lineTo(sx - 14, 128); ctx.stroke(); }
  const lg = ctx.createRadialGradient(sx + 16, 330, 4, sx + 16, 330, 70); lg.addColorStop(0, 'rgba(255,190,90,.55)'); lg.addColorStop(1, 'rgba(255,190,90,0)'); ctx.fillStyle = lg; ctx.fillRect(sx - 60, 260, 150, 150);
  ctx.fillStyle = '#ffd27a'; ctx.fillRect(sx + 10, 320, 12, 16); ctx.strokeStyle = '#2a1a0e'; ctx.lineWidth = 2; ctx.strokeRect(sx + 10, 320, 12, 16);
}
function bgDeck(a, b, t) {
  nightSky(a, b, t); seaBand(a, b, t, FB - 110, FB - 60); enemyShip(t, FB - 104); bulwark(a, b);
  for (let x = Math.floor((camX - 400) / 400) * 400 + 200; x < camX + 800; x += 400) if (x < 1440) cannonProp(x);
  woodDeck(a, b, t);
  for (let x = Math.floor((camX - 400) / 520) * 520 + 300; x < camX + 900; x += 520) if (x < 1400) mast(x, t);
}
function seaWater(a, b, t, y0 = FB) {
  const g = ctx.createLinearGradient(0, y0, 0, H); g.addColorStop(0, '#1f3f78'); g.addColorStop(1, '#0a1530'); ctx.fillStyle = g; ctx.fillRect(a, y0, b - a, H + 200 - y0);
  for (let i = 0; i < 30; i++) { const x = ((hash(i) * 1200 + t * 24 - camX) % 1200 + 1200) % 1200 - 200, y = y0 + 20 + hash(i + 4) * (H - y0 - 20); if (x < a - 60 || x > b + 60) continue;
    ctx.strokeStyle = `rgba(170,210,255,${0.25 + 0.2 * Math.sin(t * 3 + i)})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x - 30, y); ctx.quadraticCurveTo(x, y - 8, x + 30, y); ctx.stroke(); }
  for (let i = 0; i < 2; i++) { const fx = ((hash(i + 90) * 900 + t * 60 - camX * 0.6) % 900 + 900) % 900 - 150, fy = y0 + 120 + 160 * i; if (fx < a - 40 || fx > b + 40) continue;   // shark fins
    ctx.fillStyle = '#5d6b80'; ctx.beginPath(); ctx.moveTo(fx - 18, fy); ctx.quadraticCurveTo(fx - 6, fy - 26, fx + 14, fy - 38); ctx.quadraticCurveTo(fx + 6, fy - 16, fx + 18, fy); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(220,235,255,.6)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(fx - 30, fy + 2); ctx.lineTo(fx + 26, fy + 2); ctx.stroke(); }
}
function bgBridge(a, b, t) {
  nightSky(a, b, t); seaBand(a, b, t, FB - 110, FB - 12); enemyShip(t, FB - 104);
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB - 12, b - a, H); ctx.clip(); seaWater(a, b, t, FB - 12); ctx.restore();
  for (const [x, dir] of [[1500, -1], [2350, 1]]) { const sx = SX(x, 0) - 40; if (sx < a - 200 || sx > b + 200) continue;   // the two hulls
    ctx.fillStyle = '#3a2213'; ctx.beginPath(); ctx.moveTo(sx, FB - 64); ctx.lineTo(sx + dir * -10, H + 50); ctx.lineTo(sx + dir * 300, H + 50); ctx.lineTo(sx + dir * 300, FB - 64); ctx.fill(); }
}
function deck(t, front) {     // the rope gangplank between the two ships
  const x0 = 1500, x1 = 2350;
  if (!front) {
    for (let x = x0; x < x1; x += 40) { if (SX(x + 40, 0) < -60 || SX(x, 1) > W + 60) continue;
      const hz = HZ.find(h => h.type === 'plank' && Math.floor(E[h.who].at / 40) * 40 === x); let dy = 0, al = 1;
      if (hz) { const q = t - hz.t; if (q >= 0) { dy = 700 * q * q; al = clamp(1 - q / 0.7); } }
      if (al <= 0) continue; ctx.save(); ctx.globalAlpha = al; ctx.translate(0, dy);
      floorQuad(x + 1, x + 39, 0, 1, (x / 40) % 2 ? '#8a6a44' : '#7a5a36', '#2a1a0e', 2);
      if (hz && t > hz.t - 0.6) { ctx.strokeStyle = '#1a0e06'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(SX(x + 10, 0.1), SY(0.1)); ctx.lineTo(SX(x + 26, 0.4), SY(0.4)); ctx.lineTo(SX(x + 14, 0.6), SY(0.6)); ctx.lineTo(SX(x + 30, 0.95), SY(0.95)); ctx.stroke(); }
      ctx.restore(); }
    quad([[SX(x0, 1), SY(1)], [SX(x1, 1), SY(1)], [SX(x1, 1), SY(1) + 12], [SX(x0, 1), SY(1) + 12]], '#2a1a0e');
  }
  const zr = front ? 1.06 : -0.06;
  ctx.strokeStyle = '#3a2614'; ctx.lineWidth = 6; ctx.lineCap = 'round';
  for (let x = x0; x <= x1; x += 170) { const sx = SX(x, zr), sy = SY(zr); if (sx < -40 || sx > W + 40) continue; ctx.beginPath(); ctx.moveTo(sx, sy + 4); ctx.lineTo(sx, sy - 74); ctx.stroke(); }
  ctx.strokeStyle = '#d8c08a'; ctx.lineWidth = 3; for (const hh of [70, 40]) { ctx.beginPath(); for (let x = x0; x < x1; x += 170) { const s0 = [SX(x, zr), SY(zr) - hh], s1 = [SX(x + 170, zr), SY(zr) - hh]; ctx.moveTo(s0[0], s0[1]); ctx.quadraticCurveTo((s0[0] + s1[0]) / 2, s0[1] + 18, s1[0], s1[1]); } ctx.stroke(); }
}
const barrelShape = (sx, y, s = 1) => { ctx.save(); ctx.translate(sx, y); ctx.scale(s, s);
  ctx.fillStyle = '#8a5428'; ctx.strokeStyle = '#2a170a'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(-15, 0); ctx.quadraticCurveTo(-22, 22, -15, 44); ctx.lineTo(15, 44); ctx.quadraticCurveTo(22, 22, 15, 0); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#3a2a1a'; ctx.fillRect(-19, 8, 38, 5); ctx.fillRect(-19, 31, 38, 5); ctx.fillStyle = 'rgba(255,210,150,.25)'; ctx.fillRect(-9, 2, 5, 40); ctx.restore(); };
const HANG_L = x => 14 + 36 * hash(x / 46 + 5);
function bgHold(a, b, t) {
  ctx.fillStyle = '#26170d'; ctx.fillRect(a, -220, b - a, FB + 220);
  ctx.strokeStyle = 'rgba(0,0,0,.35)'; ctx.lineWidth = 2; for (let x = Math.floor((camX - 100) / 30) * 30; x < camX + 700; x += 30) { const sx = x - camX; if (sx < a - 4 || sx > b + 4) continue; ctx.beginPath(); ctx.moveTo(sx, 150); ctx.lineTo(sx, FB); ctx.stroke(); }
  for (let x = Math.floor((camX - 300) / 300) * 300 + 110; x < camX + 900; x += 300) { const sx = x - camX; if (sx < a - 120 || sx > b + 120) continue;
    ctx.strokeStyle = '#170d06'; ctx.lineWidth = 16; ctx.beginPath(); ctx.moveTo(sx - 20, FB); ctx.quadraticCurveTo(sx - 40, 300, sx, 150); ctx.stroke();
    const px = sx + 150, py = 330; ctx.fillStyle = '#1a2440'; blob(px, py, 26); const pg = ctx.createRadialGradient(px, py, 4, px, py, 26); pg.addColorStop(0, 'rgba(190,215,255,.75)'); pg.addColorStop(1, 'rgba(120,150,220,.2)'); ctx.fillStyle = pg; blob(px, py, 22); ctx.strokeStyle = '#8a6a3a'; ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(px, py, 26, 0, 2 * PI); ctx.stroke();
    const sw = 6 * Math.sin(t * 2 + x), lx = sx + 60 + sw; const lg = ctx.createRadialGradient(lx, 250, 6, lx, 250, 120); lg.addColorStop(0, 'rgba(255,190,90,.5)'); lg.addColorStop(1, 'rgba(255,190,90,0)'); ctx.fillStyle = lg; ctx.fillRect(lx - 120, 130, 240, 240);
    ctx.strokeStyle = '#1a0e06'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(sx + 60, 150); ctx.lineTo(lx, 236); ctx.stroke(); ctx.fillStyle = '#ffd27a'; ctx.fillRect(lx - 8, 236, 16, 22); ctx.strokeStyle = '#2a1a0e'; ctx.strokeRect(lx - 8, 236, 16, 22); }
  for (let x = Math.floor((camX - 200) / 260) * 260 + 40; x < camX + 800; x += 260) { const sx = SX(x, -0.03), sy = SY(-0.03); if (sx < a - 60 || sx > b + 60) continue; barrelShape(sx - 20, sy - 44); barrelShape(sx + 18, sy - 44); barrelShape(sx, sy - 86, 0.95); }
  woodDeck(a, b, t, 1);
  ctx.save(); ctx.beginPath(); ctx.rect(a, 0, b - a, H + 200); ctx.clip(); floorQuad(camX - 300, camX + 1200, 1.5, 1.9, 'rgba(40,90,140,.75)');
  for (let i = 0; i < 6; i++) { const x = camX + ((hash(i + 3) * 800 + t * 30) % 800) - 100; ctx.strokeStyle = 'rgba(190,220,255,.4)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(SX(x, 1.7), SY(1.7), 20 + 10 * ((t + i) % 1), 4, 0, 0, 2 * PI); ctx.stroke(); } ctx.restore();
  ctx.fillStyle = '#24150c'; ctx.fillRect(a, -220, b - a, 370); ctx.fillStyle = '#140b05'; ctx.fillRect(a, 136, b - a, 14);
  for (let x = Math.floor((camX - 100) / 46) * 46; x < camX + 700; x += 46) { if (FALLING.has(x)) continue; const sx = x - camX; if (sx < a - 30 || sx > b + 30) continue; if (hash(x / 46 + 2) < 0.4) continue; const L = HANG_L(x);
    ctx.strokeStyle = '#c9a46a'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(sx, 150); ctx.lineTo(sx, 150 + L); ctx.stroke(); barrelShape(sx, 150 + L, 0.85); }
}
const FALLING = new Set(HZ.filter(h => h.type === 'stal').map(h => Math.round((E[h.who].at - 6) / 46) * 46));
function palm(sx, sy, s, t) {
  ctx.save(); ctx.translate(sx, sy); ctx.scale(s, s); ctx.strokeStyle = '#2a1c14'; ctx.lineWidth = 12; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(-20, -90, 14, -190); ctx.stroke();
  ctx.fillStyle = '#163222'; for (let i = 0; i < 6; i++) { const a = -PI / 2 + (i - 2.5) * 0.55 + 0.05 * Math.sin(t * 1.5 + i); ctx.save(); ctx.translate(14, -190); ctx.rotate(a); ctx.beginPath(); ctx.moveTo(0, 0); ctx.quadraticCurveTo(50, -24, 100, 10); ctx.quadraticCurveTo(50, -4, 0, 6); ctx.fill(); ctx.restore(); }
  ctx.restore();
}
function bgEscape(a, b, t) {
  nightSky(a, b, t); seaBand(a, b, t, FB - 110, FB - 40);
  ctx.fillStyle = '#0f1a1c'; ctx.beginPath(); ctx.moveTo(a, FB - 40); for (let x = a; x <= b + 20; x += 20) ctx.lineTo(x, FB - 70 - 30 * Math.sin((x + camX * 0.3) / 140) - 10 * Math.sin((x + camX * 0.3) / 37)); ctx.lineTo(b, FB - 40); ctx.fill();
  for (let x = Math.floor((camX - 300) / 230) * 230 + 90; x < camX + 900; x += 230) { const sx = SX(x, -0.08); if (sx < a - 160 || sx > b + 160) continue; palm(sx, SY(-0.08), 0.9 + 0.3 * hash(x), t); }
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB, b - a, H + 200 - FB); ctx.clip();
  const g = ctx.createLinearGradient(0, FB, 0, H); g.addColorStop(0, '#b49268'); g.addColorStop(1, '#7c6142'); ctx.fillStyle = g; ctx.fillRect(a, FB, b - a, H + 200 - FB);
  for (let i = 0; i < 40; i++) { const x = camX - 300 + ((hash(i + 5) * 1400 - camX) % 1400 + 1400) % 1400, z = 1.8 * hash(i + 6); ctx.fillStyle = 'rgba(80,60,40,.35)'; ctx.beginPath(); ctx.ellipse(SX(x, z), SY(z), 8, 2, 0, 0, 2 * PI); ctx.fill(); }
  ctx.restore();
  ctx.save(); ctx.beginPath(); ctx.rect(a, -220, b - a, H + 440); ctx.clip();
  for (let r = 0; r < 9; r++) floorQuad(FIN, FIN + 12, r * 0.2, r * 0.2 + 0.2, r % 2 ? '#111' : '#f4f4f4');
  const bx = SX(FIN + 6, -0.06); if (bx < b + 300 && bx > a - 400) {
    ctx.fillStyle = '#6b4a2a'; ctx.fillRect(bx - 4, FB - 170, 8, 170); ctx.fillRect(SX(FIN + 6, 1.06) - 4, SY(1.06) - 170, 8, 170);
    ctx.save(); ctx.globalAlpha = 1 - seg(t, T_WIN - 0.2, T_WIN + 0.3, lin); ctx.fillStyle = '#ffcf33'; ctx.beginPath(); roundRect(bx - 20, FB - 214, 210, 52, 10); ctx.fill(); ctx.strokeStyle = '#5a3a08'; ctx.lineWidth = 4; ctx.stroke();
    ctx.fillStyle = '#3a2204'; ctx.font = FONT(30); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('TREASURE', bx + 85, FB - 187); ctx.restore();
    chest(SX(FIN + 150, 0.12), SY(0.12), t); }
  ctx.restore();
}
function chest(x, y, t) {
  const gg = ctx.createRadialGradient(x, y - 40, 10, x, y - 40, 170); gg.addColorStop(0, 'rgba(255,215,90,.6)'); gg.addColorStop(1, 'rgba(255,215,90,0)'); ctx.fillStyle = gg; ctx.fillRect(x - 170, y - 210, 340, 340);
  ctx.fillStyle = '#ffd23f'; for (let i = 0; i < 9; i++) { ctx.beginPath(); ctx.ellipse(x - 80 + i * 20 + 6 * hash(i), y + 4 - 6 * hash(i + 2), 9, 4, 0, 0, 2 * PI); ctx.fill(); }
  ctx.fillStyle = '#7a4520'; ctx.strokeStyle = '#2a170a'; ctx.lineWidth = 3; ctx.fillRect(-55 + x, y - 56, 110, 56); ctx.strokeRect(-55 + x, y - 56, 110, 56);
  ctx.fillStyle = '#ffd23f'; blob(x - 30, y - 62, 14); blob(x, y - 66, 16); blob(x + 28, y - 62, 13); ctx.fillStyle = '#fff3a0'; blob(x - 4, y - 72, 5);
  ctx.save(); ctx.translate(x - 55, y - 58); ctx.rotate(-0.5); ctx.fillStyle = '#8a5028'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(110, 0); ctx.quadraticCurveTo(110, -36, 55, -40); ctx.quadraticCurveTo(0, -36, 0, 0); ctx.fill(); ctx.stroke(); ctx.restore();
  ctx.fillStyle = '#d4a020'; ctx.fillRect(x - 55, y - 34, 110, 7); ctx.fillRect(x - 6, y - 40, 12, 16);
  for (let i = 0; i < 5; i++) { const ph = (t * 0.8 + i / 5) % 1, sx = x - 60 + 120 * hash(i + 11), sy = y - 70 - 80 * ph; ctx.fillStyle = `rgba(255,250,200,${1 - ph})`; ctx.save(); ctx.translate(sx, sy); ctx.rotate(PI / 4); ctx.fillRect(-4, -4, 8, 8); ctx.restore(); }
}
const BG = { deck: bgDeck, bridge: bgBridge, hold: bgHold, escape: bgEscape };
function drawZones(t) {
  for (const r of ZONES) { const a = Math.max(-140, r.x0 - camX), b = Math.min(W + 140, r.x1 - camX); if (b <= a) continue; ctx.save(); ctx.beginPath(); ctx.rect(a, -220, b - a, H + 440); ctx.clip(); BG[r.k](a, b, t); ctx.restore(); }
}
function caveMouths() {   // doorways into and out of the hold
  for (const x of [2350, 3150]) { const sx = x - camX; if (sx < -120 || sx > W + 120) continue;
    ctx.fillStyle = '#3a2414'; ctx.fillRect(sx - 34, 0, 26, FB + 10); ctx.fillRect(sx + 8, 0, 26, FB + 10); ctx.fillRect(sx - 40, 130, 80, 26);
    ctx.strokeStyle = '#1a0e06'; ctx.lineWidth = 3; ctx.strokeRect(sx - 34, 0, 26, FB + 10); ctx.strokeRect(sx + 8, 0, 26, FB + 10);
    ctx.fillStyle = '#c9a46a'; for (let y = 60; y < FB; y += 120) { blob(sx - 21, y, 3); blob(sx + 21, y, 3); } }
}

// ----------------------------------------------- hazards
function cannonball(x, y, r) { ctx.fillStyle = '#15161c'; blob(x, y, r); ctx.fillStyle = 'rgba(200,210,240,.5)'; blob(x - r * 0.35, y - r * 0.35, r * 0.3); }
function splinter(x, y, r, a) { ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.fillStyle = '#9a6a3a'; ctx.fillRect(-r, -2, 2 * r, 4); ctx.restore(); }
function hole(sx, sy, w) { ctx.fillStyle = '#100906'; ctx.beginPath(); ctx.ellipse(sx, sy, w, w * 0.28, 0, 0, 2 * PI); ctx.fill();
  ctx.fillStyle = '#8a5a34'; for (let i = 0; i < 7; i++) { const a = i / 7 * 2 * PI; ctx.save(); ctx.translate(sx + Math.cos(a) * w, sy + Math.sin(a) * w * 0.28); ctx.rotate(a + PI / 2); ctx.beginPath(); ctx.moveTo(-5, 0); ctx.lineTo(5, 0); ctx.lineTo(0, -10 - 6 * hash(i)); ctx.fill(); ctx.restore(); } }
function drawFloorMarks(t) {
  HZ.forEach(h => { const e = E[h.who], q = t - h.t, sx = SX(e.at, e.z), sy = SY(e.z); if (sx < -100 || sx > W + 100) return;
    if (h.type === 'bomb') { if (q < 0 && q > -1.0) { const k = (q + 1.0); ctx.strokeStyle = `rgba(255,60,40,${0.4 + 0.4 * Math.sin(t * 30)})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(sx, sy, 14 + 26 * k, 5 + 8 * k, 0, 0, 2 * PI); ctx.stroke(); ctx.fillStyle = `rgba(0,0,0,${0.35 * k})`; ctx.beginPath(); ctx.ellipse(sx, sy, 10 + 20 * k, 4 + 6 * k, 0, 0, 2 * PI); ctx.fill(); }
      if (q >= 0) hole(sx, sy, 46); }
    if (h.type === 'geyser' && q > -0.9) { const k = clamp((q + 0.9) / 0.9), sh = q < 0 ? 3 * Math.sin(t * 50) : 0;
      if (q < 0) { ctx.fillStyle = `rgba(0,0,0,${0.3 * k})`; ctx.beginPath(); ctx.ellipse(sx + sh, sy, 20 + 16 * k, 6 + 4 * k, 0, 0, 2 * PI); ctx.fill();
        ctx.strokeStyle = '#1a0e06'; ctx.lineWidth = 3; ctx.beginPath(); for (let i = 0; i < 5; i++) { const a = i / 5 * 2 * PI + 0.3; ctx.moveTo(sx + sh, sy); ctx.lineTo(sx + sh + 34 * k * Math.cos(a), sy + 10 * k * Math.sin(a)); } ctx.stroke();
        for (let i = 0; i < 3; i++) { const ph = (t * 2.5 + i / 3) % 1; ctx.fillStyle = `rgba(150,200,255,${0.6 * (1 - ph)})`; blob(sx + (i - 1) * 12, sy - 6 - 30 * ph, 4 + 4 * ph); } }
      else hole(sx, sy, 40); }
    if (h.type === 'stal' && q >= 0) { ctx.fillStyle = '#5a3418'; for (let i = 0; i < 7; i++) { ctx.save(); ctx.translate(sx - 40 + i * 13, sy - 4 + 6 * hash(i + h.t)); ctx.rotate((hash(i + 3) - 0.5) * 1.6); ctx.fillRect(-12, -3, 24, 7); ctx.restore(); }
      ctx.fillStyle = '#3a2a1a'; ctx.fillRect(sx - 18, sy - 6, 36, 5); } });
}
function tentacle(x, base, hh, t, w = 30) {
  const pts = []; for (let i = 0; i <= 20; i++) { const u = i / 20, y = base - hh * u; pts.push([x + 26 * Math.sin(u * 4 + t * 7) * u + (u > 0.8 ? 60 * (u - 0.8) * 5 * Math.sin(t * 3) * 0.3 : 0), y, w * (1 - 0.85 * u)]); }
  ctx.fillStyle = '#8a3d8f'; ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0] - p[2], p[1]) : ctx.moveTo(p[0] - p[2], p[1])); for (let i = pts.length - 1; i >= 0; i--) ctx.lineTo(pts[i][0] + pts[i][2], pts[i][1]); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = '#3e1442'; ctx.lineWidth = 3; ctx.stroke();
  ctx.fillStyle = '#f0a8d6'; for (let i = 2; i < 19; i += 2) { const p = pts[i]; blob(p[0] + p[2] * 0.45, p[1], Math.max(2, p[2] * 0.28)); }
  const tp = pts[20]; ctx.fillStyle = '#8a3d8f'; blob(tp[0] + 6, tp[1] - 4, 7);
}
function drawAirborne(t) {
  HZ.forEach(h => { const e = E[h.who], q = t - h.t, tx = SX(e.at, e.z), ty = SY(e.z) - 40;
    if (h.type === 'bomb') { const f = h.fly; if (q < -f || q > 1.4) return;
      if (q < 0) { const k = (q + f) / f, x = lerp(tx - 320, tx, k), y = lerp(-80, ty, inQ(k));
        for (let i = 6; i > 0; i--) { const kk = clamp(k - i * 0.04), xx = lerp(tx - 320, tx, kk), yy = lerp(-80, ty, inQ(kk)); ctx.fillStyle = `rgba(200,200,215,${0.45 - i * 0.06})`; blob(xx, yy, 16 - i * 1.4); }
        cannonball(x, y, 17); }
      else boom(tx, ty + 30, q); }
    if (h.type === 'geyser' && q >= 0 && q < 1.6) { const hh = 440 * outQ(q / 0.3) * (1 - seg(q, 0.9, 1.5)), sy = SY(e.z); tentacle(tx, sy, hh, t);
      for (let i = 0; i < 10; i++) { const a = -PI / 2 + (hash(i + 3) - 0.5) * 2.4, s = 140 + 160 * hash(i), qq = q * 1.1; if (qq > 0.9) continue; splinter(tx + Math.cos(a) * s * qq, sy - 20 + Math.sin(a) * s * qq + 500 * qq * qq, 7, i + q * 9); } }
    if (h.type === 'stal' && q > -1.2 && q < 0.05) { const x = Math.round((e.at - 6) / 46) * 46, sx = x - camX, L = HANG_L(x), sh = q < -0.35 ? 3 * Math.sin(t * 60) * clamp((q + 1.2) / 0.5) : 0;
      const yy = q < -0.35 ? 150 + L : 150 + L + inQ((q + 0.35) / 0.35) * (ty - 150 - L - 10);
      ctx.strokeStyle = '#c9a46a'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(sx, 150); ctx.lineTo(sx + sh, q < -0.35 ? 150 + L : 150 + L * 0.5); ctx.stroke(); barrelShape(sx + sh, yy, 1.25); }
    if (h.type === 'stal' && q >= 0 && q < 0.9) { dust(tx, SY(e.z), q / 0.9, '190,160,120'); for (let i = 0; i < 6; i++) { const a = -PI * hash(i + 1), s = 90 + 90 * hash(i + 4); splinter(tx + Math.cos(a) * s * q, SY(e.z) - 20 + Math.sin(a) * s * q + 400 * q * q, 9, i + q * 8); } }
    if (h.type === 'plank' && q >= 0.45 && q < 1.3) { const k = clamp((q - 0.45) / 0.8), y0 = SY(1.3) - 10; ctx.fillStyle = `rgba(220,240,255,${0.85 * (1 - k)})`;
      for (let i = 0; i < 9; i++) { const a = -PI / 2 + (i - 4) * 0.3; blob(tx + Math.cos(a) * 110 * k, y0 + Math.sin(a) * 120 * k + 160 * k * k, 7 * (1 - k) + 3); }
      ctx.strokeStyle = `rgba(220,240,255,${0.7 * (1 - k)})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(tx, y0 + 30, 20 + 70 * k, 6 + 14 * k, 0, 0, 2 * PI); ctx.stroke(); } });
}
function boom(x, y, q) { if (q > 1.4) return; const k = clamp(q / 0.6);
  if (q < 0.6) { const g = ctx.createRadialGradient(x, y, 4, x, y, 30 + 130 * outQ(k)); g.addColorStop(0, `rgba(255,250,200,${1 - k})`); g.addColorStop(0.4, `rgba(255,170,50,${0.9 * (1 - k)})`); g.addColorStop(1, 'rgba(255,80,20,0)'); ctx.fillStyle = g; ctx.fillRect(x - 170, y - 170, 340, 340); }
  for (let i = 0; i < 10; i++) { const a = -PI * hash(i + 1), s = 120 + 160 * hash(i + 4), xx = x + Math.cos(a) * s * q, yy = y + Math.sin(a) * s * q + 420 * q * q; if (yy < y + 40) splinter(xx, yy, 8 + 4 * hash(i), i + q * 10); }
  dust(x, y + 10, clamp(q / 1.4), '90,90,100'); }
function dust(x, y, q, rgb) { for (let i = 0; i < 8; i++) { ctx.fillStyle = `rgba(${rgb},${0.6 * (1 - q)})`; blob(x + (hash(i + 7) - 0.5) * 140 * (0.4 + q), y - 30 * q - 40 * hash(i + 2) * q, 12 + 18 * q); } }
function drawFlow(t) {   // seawater flooding in behind them
  const f = flowX(t); if (SX(f, 0) < -80) return;
  const x0 = camX - 400, zA = -0.25, zB = 1.95;
  ctx.save(); ctx.beginPath(); ctx.rect(-100, FB - 30, W + 200, H); ctx.clip();
  const g = ctx.createLinearGradient(0, FB, 0, H); g.addColorStop(0, '#4a9ad8'); g.addColorStop(1, '#174a86'); quad([[SX(x0, zA), SY(zA)], [SX(f, zA), SY(zA)], [SX(f, zB), SY(zB)], [SX(x0, zB), SY(zB)]], g);
  for (let i = 0; i < 16; i++) { const xx = f - 40 - ((hash(i) * 600 + t * 60) % 600), z = zA + (zB - zA) * hash(i + 3); ctx.strokeStyle = 'rgba(220,240,255,.45)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(SX(xx, z), SY(z), 26, 5, 0, PI, 2 * PI); ctx.stroke(); }
  for (let z = zA; z <= zB; z += 0.1) { const sx = SX(f, z) + 6 * Math.sin(t * 8 + z * 9), sy = SY(z); ctx.fillStyle = '#eaf6ff'; blob(sx, sy - 10, 14 + 4 * Math.sin(t * 11 + z * 13)); ctx.fillStyle = 'rgba(234,246,255,.6)'; blob(sx - 16, sy - 22 - 6 * Math.sin(t * 9 + z * 7), 8); }
  ctx.restore();
  for (let i = 0; i < 8; i++) { const ph = (t * 2 + i / 8) % 1; ctx.fillStyle = `rgba(230,245,255,${0.7 * (1 - ph)})`; blob(SX(f, 0.1 + i * 0.22) + 10 + 30 * ph, SY(0.1 + i * 0.22) - 20 - 90 * ph + 120 * ph * ph, 5 + 3 * (1 - ph)); }
}

// ----------------------------------------------- overlays
function txt(s, x, y, size, col = '#fff', al = 'center', stroke = 7) { ctx.font = FONT(size); ctx.textAlign = al; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round'; if (stroke) { ctx.lineWidth = stroke; ctx.strokeStyle = '#0a0710'; ctx.strokeText(s, x, y); } ctx.fillStyle = col; ctx.fillText(s, x, y); }
function skull(x, y, r) { ctx.fillStyle = '#fff'; blob(x, y - 2, r); ctx.fillRect(x - r * 0.55, y + r * 0.4, r * 1.1, r * 0.6); ctx.fillStyle = '#0a0710'; blob(x - r * 0.38, y - 2, r * 0.27); blob(x + r * 0.38, y - 2, r * 0.27); ctx.fillRect(x - 1, y + r * 0.35, 2, r * 0.5); }
function hud(t) {
  if (t < 1.3) return; const n = left(t); let bmp = 0; for (const k of OUT_ORDER) if (t > OUT_AT[k] && t < OUT_AT[k] + 0.3) bmp = 1 - (t - OUT_AT[k]) / 0.3;
  ctx.save(); ctx.globalAlpha = seg(t, 1.3, 1.5, lin); ctx.fillStyle = 'rgba(10,7,16,.55)'; ctx.beginPath(); roundRect(-20, 52, 200, 86, 16); ctx.fill();
  ctx.translate(22, 96); ctx.scale(1 + 0.25 * bmp, 1 + 0.25 * bmp); ctx.font = FONT(64); ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.lineWidth = 8; ctx.strokeStyle = '#0a0710'; ctx.lineJoin = 'round';
  const ns = String(n); ctx.strokeText(ns, 0, 0); ctx.fillStyle = '#fff'; ctx.fillText(ns, 0, 0); const w = ctx.measureText(ns).width; ctx.font = FONT(30); ctx.strokeText('LEFT', w + 10, 10); ctx.fillStyle = '#ff3346'; ctx.fillText('LEFT', w + 10, 10); ctx.restore();
  let row = 0; for (const k of OUT_ORDER.slice().reverse()) { const a = OUT_AT[k]; if (t < a || t > a + 2.6) continue; const kk = seg(t, a, a + 0.2, lin) * (1 - seg(t, a + 2.3, a + 2.6, lin)), y = 166 + row * 46; row++;
    ctx.save(); ctx.globalAlpha = kk; ctx.translate(-40 * (1 - kk), 0); ctx.font = FONT(26); const nm = M[k].full, w1 = ctx.measureText(nm).width, w2 = ctx.measureText(' OUT').width, pw = w1 + w2 + 64;
    ctx.fillStyle = '#120c18'; ctx.beginPath(); roundRect(10, y - 20, pw, 40, 20); ctx.fill(); ctx.strokeStyle = M[k].col; ctx.lineWidth = 3; ctx.stroke(); skull(34, y, 10);
    ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillStyle = M[k].col; ctx.fillText(nm, 52, y + 1); ctx.fillStyle = '#fff'; ctx.fillText(' OUT', 52 + w1, y + 1); ctx.restore(); }
}
function intro(t) {
  if (t > 1.35) return; const k = 1 - seg(t, 1.05, 1.35, lin), s = 1 + 0.25 * (1 - seg(t, 0, 0.3, outQ));
  ctx.save(); ctx.globalAlpha = k; ctx.translate(W / 2, 200); ctx.scale(s, s); txt('PICK YOUR', 0, -36, 54, '#ffffff', 'center', 10); txt('MONTH', 0, 28, 74, '#ffcf33', 'center', 11); ctx.restore();
}
function winCard(T) {
  const t0 = T_WIN + 0.35; if (T < t0) return; const k = seg(T, t0, t0 + 0.4, lin);
  ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(10,7,16,.45)'; ctx.fillRect(0, 0, W, 470);
  txt('THE WINNER IS', W / 2, 190, 30, '#ffcf33', 'center', 6); const s = 1 + 0.2 * (1 - seg(T, t0, t0 + 0.4, outQ)); ctx.translate(W / 2, 262); ctx.scale(s, s); txt('APRIL', 0, 0, 96, M.apr.col, 'center', 12); ctx.restore();
  if (T > t0 + 0.5) { ctx.save(); ctx.globalAlpha = seg(T, t0 + 0.5, t0 + 0.9, lin); txt('DECEMBER WAS THIS CLOSE', W / 2, 340, 22, '#e8e0f0', 'center', 5); ctx.restore(); }
  if (T >= FREEZE) { const q = seg(T, FREEZE, FREEZE + 0.4, lin), b = 4 * Math.sin(T * 6); ctx.save(); ctx.globalAlpha = q;
    ctx.fillStyle = 'rgba(14,10,20,.92)'; ctx.beginPath(); roundRect(40, 380, W - 80, 170, 18); ctx.fill(); ctx.strokeStyle = '#ffcf33'; ctx.lineWidth = 3; ctx.stroke();
    txt('WHAT MONTH ARE YOU?', W / 2, 430, 34, '#fff', 'center', 0); txt('COMMENT BELOW', W / 2, 490 + b, 30, '#ffcf33', 'center', 0);
    ctx.fillStyle = '#ffcf33'; ctx.beginPath(); ctx.moveTo(W / 2 - 12, 516 + b); ctx.lineTo(W / 2 + 12, 516 + b); ctx.lineTo(W / 2, 532 + b); ctx.fill(); ctx.restore(); }
}

// ======================================================= one frame
function frame(T) {
  const t = Math.min(T, FREEZE);
  ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.fillStyle = '#05070f'; ctx.fillRect(0, 0, W, H);
  camX = camAt(t);
  FIRE = 0; HZ.forEach(h => { if (h.type === 'bomb') FIRE = Math.max(FIRE, bump(t, h.t - h.fly - 0.15, h.t - h.fly, h.t - h.fly + 0.7)); });
  let shk = 0; HZ.forEach(h => { const q = t - h.t; if (q > 0 && q < 0.4 && h.type !== 'flow' && h.who !== 'miss' || (h.who === 'miss' && q > 0 && q < 0.4)) shk += (h.type === 'bomb' ? 9 : 6) * (1 - q / 0.4); });
  ctx.save(); ctx.translate(shk * Math.sin(t * 91), shk * Math.cos(t * 77)); ctx.translate(W / 2, 725); ctx.scale(ZOOM, ZOOM); ctx.translate(-W / 2, -725);
  drawZones(t); deck(t, false); drawFloorMarks(t); drawFlow(t);
  const R = ORDER.map(k => runnerState(k, t)).sort((a, b) => a.z - b.z);
  for (const r of R) drawRunner(r, t);
  deck(t, true); caveMouths();
  for (const k of OUT_ORDER) if (t > OUT_AT[k] + 0.25 && E[k].how !== 'geyser') { const sx = SX(E[k].at, E[k].z); if (sx > -40 && sx < W + 40) tagAt(sx, SY(E[k].z) - (E[k].how === 'plank' ? -10 : 14), k, true); }
  drawAirborne(t);
  const g = ctx.createRadialGradient(W / 2, H * 0.55, 200, W / 2, H * 0.55, 640); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,20,.55)'); ctx.fillStyle = g; ctx.fillRect(-300, -300, W + 600, H + 600);
  ctx.restore();
  HZ.forEach(h => { const q = t - h.t; if (h.type === 'bomb' && q > 0 && q < 0.14) { ctx.fillStyle = `rgba(255,200,120,${0.45 * (1 - q / 0.14)})`; ctx.fillRect(0, 0, W, H); } });
  hud(t); intro(t); winCard(T);
}
