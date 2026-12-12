// ======================================================= BIRTHDAY BATTLE: THE VOLCANO (original)
// Twelve birthday months run down an erupting volcano in one long spaced-out line. Action from frame 1.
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
const LINE = ['jun', 'oct', 'feb', 'sep', 'mar', 'apr', 'jan', 'nov', 'dec', 'aug', 'may', 'jul'];   // front to back
const SLOT = {}; LINE.forEach((k, i) => SLOT[k] = i);
const GAP = 48;
const HZ = [
  { type: 'bomb', who: 'dec', t: 1.35, fly: 1.3 }, { type: 'bomb', who: 'jun', t: 4.6, fly: 1.1 },
  { type: 'geyser', who: 'feb', t: 8.0 }, { type: 'geyser', who: 'sep', t: 11.3 },
  { type: 'plank', who: 'apr', t: 14.6 }, { type: 'plank', who: 'nov', t: 17.6 },
  { type: 'stal', who: 'jan', t: 21.0 }, { type: 'stal', who: 'aug', t: 24.3 },
  { type: 'flow', who: 'may', t: 28.2 }, { type: 'flow', who: 'jul', t: 31.8 },
];
const VICT = {}; HZ.forEach(h => VICT[h.who] = h);
const LEAD = { bomb: 0, geyser: 0.6, plank: 0, stal: 0.4, flow: 1.4 };
const ZONES = [{ x0: -1400, x1: 1500, k: 'slope' }, { x0: 1500, x1: 2350, k: 'bridge' }, { x0: 2350, x1: 3150, k: 'tube' }, { x0: 3150, x1: 8000, k: 'escape' }];
const FINAL_T0 = 32.4;

function osc(k, t) { const i = M[k].i; return 13 * Math.sin(0.55 * t + 6.3 * hash(i + 1)) + 7 * Math.sin(1.3 * t + 6.3 * hash(i + 21)); }
function xNom(k, t) {
  let o = -GAP * SLOT[k] + osc(k, t);
  if (k === 'oct') o = lerp(o, -14, seg(t, FINAL_T0, FINAL_T0 + 2.5));
  if (k === 'mar') { o = lerp(o, -95, seg(t, FINAL_T0, FINAL_T0 + 2.8)); o += 61 * sm((t - 37.4) / 3.2); }
  return 60 + V * t + o;
}
const crossNom = (k, X) => { let a = 0, b = 80; for (let i = 0; i < 50; i++) { const m = (a + b) / 2; if (xNom(k, m) < X) a = m; else b = m; } return (a + b) / 2; };
const T_WIN = crossNom('oct', FIN), T_2ND = crossNom('mar', FIN);
FREEZE = T_WIN + 2.6; END = FREEZE + 4.2;
function xAt(k, t) {
  const h = VICT[k]; if (h) { const ts = h.t - LEAD[h.type]; if (t > ts) return xNom(k, ts) + V * 0.13 * (1 - Math.exp(-(t - ts) / 0.13)); }
  if (k === 'oct' && t > T_WIN) return FIN + V * 0.7 * (1 - Math.exp(-(t - T_WIN) / 0.7));
  if (k === 'mar' && t > T_2ND) return FIN + V * 0.45 * (1 - Math.exp(-(t - T_2ND) / 0.45));
  return xNom(k, t);
}
const vAt = (k, t) => (xAt(k, t + 0.03) - xAt(k, t - 0.03)) / 0.06;
function zOf(k, t) { const i = M[k].i; return (SLOT[k] % 2 ? 0.68 : 0.28) + 0.05 * Math.sin(0.4 * t + 6.3 * hash(i + 61)); }
const E = {}; ORDER.forEach(k => E[k] = {});
HZ.forEach(h => { const e = E[h.who]; e.out = h.t; e.how = h.type; e.at = xAt(h.who, h.t); e.z = zOf(h.who, h.t); });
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
  const ev = E[k], x = xAt(k, t), v = vAt(k, t), z = zOf(k, t), d = x + 5000, fin = k === 'oct' || k === 'mar';
  let p, h = 0, alpha = 1, clipY = null, lay = 'run', spin = 0;
  const run = face => { const q = gaitPose(-d, d, 1, { S: 30, lift: 18, swing: 34, lean: 0.26, crouch: 10, bob: 4 }); q.face = face; return q; };
  p = v > 12 ? run(fin && t > FINAL_T0 + 4 ? 'strain' : (t < 1 ? 'angry' : 'fear')) : standPose(0, 1, { face: 'fear', crouch: 4 });
  // hopping over holes, craters and rubble
  HZ.forEach(hz => { if (hz.who === k || t < hz.t) return; const e = E[hz.who];
    if (hz.type === 'plank') h = Math.max(h, arc(x, Math.floor(e.at / 40) * 40 - 50, 140, 46));
    else if (hz.type !== 'flow' && Math.abs(z - e.z) < 0.26) h = Math.max(h, arc(x, e.at - 55, 130, 40)); });
  if (h > 1) { p = standPose(0, 1, { crouch: 20, face: 'angry' }); p.feet = [[-14, G - 14], [18, G - 4]]; p.hands = [Hrel(p, -26, -20), Hrel(p, 28, -30)]; }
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
  if (k === 'oct' && t > T_WIN) { p = v > 30 ? run('laugh') : standPose(0, 1, { face: 'laugh' }); p.hands = [Hrel(p, -26, -58), Hrel(p, 26, -62)]; if (v <= 30) h = 16 * Math.abs(Math.sin((t - T_WIN) * 6)); }
  if (k === 'mar' && t > T_2ND + 0.3 && v < 30) { p = standPose(0, 1, { face: 'frown', crouch: 18, lean: 0.35 }); p.hands = [Hrel(p, 16, 52), Hrel(p, 22, 50)]; }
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

// ----------------------------------------------- scenery
const quad = (pts, fill, stroke, lw = 2) => { ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.closePath(); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.stroke(); } };
const floorQuad = (x0, x1, z0, z1, fill, stroke, lw) => quad([[SX(x0, z0), SY(z0)], [SX(x1, z0), SY(z0)], [SX(x1, z1), SY(z1)], [SX(x0, z1), SY(z1)]], fill, stroke, lw);
function hotSky(a, b, t) {
  const g = ctx.createLinearGradient(0, -200, 0, FB); g.addColorStop(0, '#160709'); g.addColorStop(0.6, '#4a1612'); g.addColorStop(1, '#a3401a'); ctx.fillStyle = g; ctx.fillRect(a, -220, b - a, FB + 220);
  for (let i = 0; i < 46; i++) { const sx = ((hash(i) * 900 - camX * 0.15 - t * 14 * (0.5 + hash(i + 2))) % 900 + 900) % 900 - 150, sy = (hash(i + 9) * 620 + t * 22 * (0.4 + hash(i + 5))) % 620;
    if (sx > a - 4 && sx < b + 4) { ctx.fillStyle = hash(i + 3) > 0.7 ? `rgba(255,150,60,${0.5 + 0.4 * Math.sin(t * 6 + i)})` : 'rgba(160,140,140,.45)'; ctx.fillRect(sx, sy, 3, 3); } }
}
let ERUPT = 0;
function volcanoCone(t) {
  const cx = 330 - camX * 0.06, top = 168, cw = 44, bw = 420;
  const glow = ctx.createRadialGradient(cx, top, 10, cx, top, 240 + 60 * ERUPT); glow.addColorStop(0, `rgba(255,140,40,${0.55 + 0.4 * ERUPT})`); glow.addColorStop(1, 'rgba(255,140,40,0)'); ctx.fillStyle = glow; ctx.fillRect(cx - 320, top - 320, 640, 640);
  // smoke plume
  for (let i = 0; i < 10; i++) { const ph = (t * 0.12 + i / 10) % 1, r = 26 + 90 * ph; ctx.fillStyle = `rgba(40,28,30,${0.55 * (1 - ph)})`; blob(cx + 40 * Math.sin(i * 2.3 + t * 0.3) + 120 * ph, top - 30 - 330 * ph, r); }
  ctx.fillStyle = '#2b1416'; ctx.beginPath(); ctx.moveTo(cx - bw, FB); ctx.lineTo(cx - cw, top); ctx.lineTo(cx + cw, top); ctx.lineTo(cx + bw, FB); ctx.fill();
  ctx.fillStyle = '#3a1c1c'; ctx.beginPath(); ctx.moveTo(cx - cw, top); ctx.lineTo(cx + cw, top); ctx.lineTo(cx + bw, FB); ctx.lineTo(cx + 60, FB); ctx.fill();
  ctx.lineCap = 'round';
  for (const [dx, sw] of [[-12, 1], [10, -1], [26, 1]]) { ctx.strokeStyle = '#ff6a1a'; ctx.lineWidth = 6; ctx.shadowColor = '#ff8a2a'; ctx.shadowBlur = 12; ctx.beginPath(); ctx.moveTo(cx + dx, top + 4); ctx.bezierCurveTo(cx + dx + sw * 40, top + 120, cx + dx * 4 - sw * 30, top + 260, cx + dx * 6 + sw * 50, FB - 20); ctx.stroke(); ctx.shadowBlur = 0; }
  ctx.fillStyle = `rgba(255,200,90,${0.85})`; ctx.beginPath(); ctx.ellipse(cx, top + 2, cw, 9, 0, 0, 2 * PI); ctx.fill();
}
function basalt(a, b, t, veins = 1) {
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB, b - a, H + 200 - FB); ctx.clip();
  const g = ctx.createLinearGradient(0, FB, 0, H); g.addColorStop(0, '#3a2420'); g.addColorStop(1, '#1d1210'); ctx.fillStyle = g; ctx.fillRect(a, FB, b - a, H + 200 - FB);
  for (let z = 0.25; z < 1.6; z += 0.25) { ctx.strokeStyle = 'rgba(0,0,0,.25)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(a, SY(z)); ctx.lineTo(b, SY(z)); ctx.stroke(); }
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  for (let gx = Math.floor((camX - 300) / 90) * 90; gx < camX + 800; gx += 90) { const s = Math.round(gx / 90); if (hash(s + 11) > 0.55 * veins + 0.2) continue; const z0 = 0.1 + 1.4 * hash(s + 13), pul = 0.55 + 0.35 * Math.sin(t * 2.5 + s);
    ctx.strokeStyle = `rgba(255,${110 + 40 * hash(s)},40,${pul})`; ctx.lineWidth = 3; ctx.shadowColor = '#ff7a2a'; ctx.shadowBlur = 8; ctx.beginPath();
    for (let j = 0; j < 5; j++) { const xx = gx + j * 16, zz = z0 + (j % 2 ? 0.06 : -0.04) * (1 + hash(s + j)); j ? ctx.lineTo(SX(xx, zz), SY(zz)) : ctx.moveTo(SX(xx, zz), SY(zz)); } ctx.stroke(); ctx.shadowBlur = 0; }
  for (let gx = Math.floor((camX - 300) / 70) * 70; gx < camX + 800; gx += 70) { const s = Math.round(gx / 70); if (hash(s + 31) > 0.5) continue; const z = hash(s + 33) > 0.5 ? 1.35 + 0.4 * hash(s + 7) : -0.02, sx = SX(gx, z), sy = SY(z), r = 10 + 14 * hash(s + 5);
    ctx.fillStyle = '#2a1a18'; ctx.beginPath(); ctx.ellipse(sx, sy - r * 0.4, r * 1.4, r, 0, PI, 0); ctx.fill(); ctx.fillStyle = 'rgba(255,255,255,.06)'; ctx.beginPath(); ctx.ellipse(sx - r * 0.4, sy - r * 0.8, r * 0.5, r * 0.25, 0, 0, 2 * PI); ctx.fill(); }
  ctx.restore();
}
function bgSlope(a, b, t) {
  hotSky(a, b, t); volcanoCone(t);
  ctx.fillStyle = '#21100f'; ctx.beginPath(); ctx.moveTo(a, FB); for (let x = a; x <= b + 20; x += 20) ctx.lineTo(x, FB - 60 - 26 * Math.sin((x + camX * 0.35) / 80)); ctx.lineTo(b, FB); ctx.fill();
  basalt(a, b, t);
}
function lavaRiver(a, b, t, y0 = FB) {
  const g = ctx.createLinearGradient(0, y0, 0, H); g.addColorStop(0, '#ff9a2a'); g.addColorStop(0.5, '#ff6a12'); g.addColorStop(1, '#c2360a'); ctx.fillStyle = g; ctx.fillRect(a, y0, b - a, H + 200 - y0);
  for (let i = 0; i < 40; i++) { const wx = (hash(i) * 1200 + t * 18 - camX) % 1200, x = (wx + 1200) % 1200 - 200, y = y0 + 20 + hash(i + 4) * (H - y0 - 20); if (x < a - 60 || x > b + 60) continue;
    ctx.fillStyle = 'rgba(90,20,8,.55)'; ctx.beginPath(); ctx.ellipse(x, y, 34 + 30 * hash(i + 2), 7 + 4 * hash(i + 8), 0, 0, 2 * PI); ctx.fill();
    ctx.fillStyle = `rgba(255,230,140,${0.35 + 0.3 * Math.sin(t * 3 + i)})`; ctx.beginPath(); ctx.ellipse(x + 30, y - 4, 10, 2.5, 0, 0, 2 * PI); ctx.fill(); }
}
function bgBridge(a, b, t) {
  hotSky(a, b, t); volcanoCone(t);
  ctx.fillStyle = '#1a0c0b'; ctx.beginPath(); ctx.moveTo(a, FB - 10); for (let x = a; x <= b + 20; x += 24) ctx.lineTo(x, FB - 110 - 40 * hash(Math.floor((x + camX * 0.5) / 24))); ctx.lineTo(b, FB - 10); ctx.fill();
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB - 12, b - a, H); ctx.clip(); lavaRiver(a, b, t, FB - 12); ctx.restore();
}
function deck(t, front) {     // the rope bridge, drawn over the lava
  const x0 = 1500, x1 = 2350;
  if (!front) {
    for (let x = x0; x < x1; x += 40) { if (SX(x + 40, 0) < -60 || SX(x, 1) > W + 60) continue;
      const hz = HZ.find(h => h.type === 'plank' && Math.floor(E[h.who].at / 40) * 40 === x); let dy = 0, al = 1;
      if (hz) { const q = t - hz.t; if (q >= 0) { dy = 700 * q * q; al = clamp(1 - q / 0.7); } }
      if (al <= 0) continue; ctx.save(); ctx.globalAlpha = al; ctx.translate(0, dy);
      floorQuad(x + 1, x + 39, 0, 1, (x / 40) % 2 ? '#6b4a2e' : '#5e3f26', '#2a1a0e', 2);
      if (hz && t > hz.t - 0.6) { ctx.strokeStyle = '#1a0e06'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(SX(x + 10, 0.1), SY(0.1)); ctx.lineTo(SX(x + 26, 0.4), SY(0.4)); ctx.lineTo(SX(x + 14, 0.6), SY(0.6)); ctx.lineTo(SX(x + 30, 0.95), SY(0.95)); ctx.stroke(); }
      ctx.restore(); }
    quad([[SX(x0, 1), SY(1)], [SX(x1, 1), SY(1)], [SX(x1, 1), SY(1) + 12], [SX(x0, 1), SY(1) + 12]], '#2a1a0e');
  }
  const zr = front ? 1.06 : -0.06;
  ctx.strokeStyle = '#3a2614'; ctx.lineWidth = 6; ctx.lineCap = 'round';
  for (let x = x0; x <= x1; x += 170) { const sx = SX(x, zr), sy = SY(zr); if (sx < -40 || sx > W + 40) continue; ctx.beginPath(); ctx.moveTo(sx, sy + 4); ctx.lineTo(sx, sy - 74); ctx.stroke(); }
  ctx.strokeStyle = '#c9a46a'; ctx.lineWidth = 3; for (const hh of [70, 40]) { ctx.beginPath(); for (let x = x0; x < x1; x += 170) { const s0 = [SX(x, zr), SY(zr) - hh], s1 = [SX(x + 170, zr), SY(zr) - hh]; ctx.moveTo(s0[0], s0[1]); ctx.quadraticCurveTo((s0[0] + s1[0]) / 2, s0[1] + 18, s1[0], s1[1]); } ctx.stroke(); }
}
function bgTube(a, b, t) {
  ctx.fillStyle = '#1e1211'; ctx.fillRect(a, -220, b - a, FB + 220);
  for (let x = Math.floor((camX - 300) / 300) * 300 + 110; x < camX + 900; x += 300) { const sx = x - camX * 1.0; if (sx < a - 40 || sx > b + 40) continue; const pul = 0.7 + 0.3 * Math.sin(t * 2 + x);
    const g = ctx.createLinearGradient(sx - 30, 0, sx + 30, 0); g.addColorStop(0, 'rgba(255,110,30,0)'); g.addColorStop(0.5, `rgba(255,130,40,${0.55 * pul})`); g.addColorStop(1, 'rgba(255,110,30,0)'); ctx.fillStyle = g; ctx.fillRect(sx - 30, 150, 60, FB - 150);
    ctx.strokeStyle = '#ff7a24'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(sx, 150); for (let y = 150; y < FB; y += 30) ctx.lineTo(sx + 6 * Math.sin(y * 0.05 + x), y); ctx.stroke(); }
  for (let i = 0; i < 18; i++) { const rx = ((hash(i) * 1500 - camX * 0.9) % 1500 + 1500) % 1500 - 300, ry = 180 + hash(i + 3) * 380; if (rx < a - 50 || rx > b + 50) continue; ctx.fillStyle = 'rgba(0,0,0,.25)'; ctx.beginPath(); ctx.ellipse(rx, ry, 40 + 30 * hash(i + 5), 16, 0.2, 0, 2 * PI); ctx.fill(); }
  basalt(a, b, t, 1.4);
  ctx.save(); ctx.beginPath(); ctx.rect(a, 0, b - a, H + 200); ctx.clip(); floorQuad(camX - 300, camX + 1200, 1.5, 1.9, '#ff7418'); ctx.restore();
  // ceiling with stalactites
  ctx.fillStyle = '#2a1714'; ctx.fillRect(a, -220, b - a, 370); ctx.fillStyle = '#1a0e0c'; ctx.fillRect(a, 136, b - a, 14);
  for (let x = Math.floor((camX - 100) / 46) * 46; x < camX + 700; x += 46) { if (FALLING.has(x)) continue; const sx = x - camX, L = 36 + 50 * hash(x / 46); if (sx < a - 30 || sx > b + 30) continue; stalShape(sx, 146, L); }
}
const stalShape = (sx, y, L) => { ctx.fillStyle = '#6a4436'; ctx.strokeStyle = '#1a0d0a'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(sx - 16, y); ctx.lineTo(sx + 16, y); ctx.lineTo(sx + 2, y + L); ctx.closePath(); ctx.stroke(); ctx.fillStyle = '#6a4436'; ctx.beginPath(); ctx.moveTo(sx - 16, y); ctx.lineTo(sx + 16, y); ctx.lineTo(sx + 2, y + L); ctx.closePath(); ctx.fill(); ctx.fillStyle = 'rgba(255,150,70,.45)'; ctx.beginPath(); ctx.moveTo(sx + 4, y); ctx.lineTo(sx + 16, y); ctx.lineTo(sx + 2, y + L); ctx.closePath(); ctx.fill(); };
const FALLING = new Set(HZ.filter(h => h.type === 'stal').map(h => Math.round((E[h.who].at - 6) / 46) * 46));
function bgEscape(a, b, t) {
  hotSky(a, b, t); volcanoCone(t);
  ctx.fillStyle = '#1b2338'; ctx.fillRect(a, FB - 46, b - a, 46); ctx.fillStyle = 'rgba(255,120,50,.35)'; for (let i = 0; i < 12; i++) ctx.fillRect(a + ((i * 97 - camX * 0.3) % (b - a + 200) + (b - a + 200)) % (b - a + 200) - 100, FB - 30 + (i % 3) * 10, 40, 2);
  basalt(a, b, t, 0.6);
  // the safe zone
  ctx.save(); ctx.beginPath(); ctx.rect(a, -220, b - a, H + 440); ctx.clip();
  floorQuad(FIN + 12, FIN + 700, -0.05, 1.8, '#36523c'); for (let r = 0; r < 9; r++) floorQuad(FIN, FIN + 12, r * 0.2, r * 0.2 + 0.2, r % 2 ? '#111' : '#f4f4f4');
  const bx = SX(FIN + 6, -0.06); if (bx < b + 300 && bx > a - 400) {
    ctx.fillStyle = '#d8d8d8'; ctx.fillRect(bx - 4, FB - 170, 8, 170); ctx.fillRect(SX(FIN + 6, 1.06) - 4, SY(1.06) - 170, 8, 170);
    ctx.fillStyle = '#2ecc71'; ctx.beginPath(); roundRect(bx - 20, FB - 214, 210, 52, 10); ctx.fill(); ctx.strokeStyle = '#0b3a1e'; ctx.lineWidth = 4; ctx.stroke();
    ctx.fillStyle = '#fff'; ctx.font = FONT(30); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('SAFE ZONE', bx + 85, FB - 187);
    helicopter(SX(FIN + 300, 0), 300 + 10 * Math.sin(t * 2), t); }
  ctx.restore();
}
function helicopter(x, y, t) {
  ctx.save(); ctx.translate(x, y);
  ctx.strokeStyle = '#222'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-60, 46); ctx.lineTo(60, 46); ctx.moveTo(-30, 30); ctx.lineTo(-36, 46); ctx.moveTo(30, 30); ctx.lineTo(36, 46); ctx.stroke();
  ctx.fillStyle = '#e0e4ea'; ctx.beginPath(); ctx.ellipse(0, 10, 62, 30, 0, 0, 2 * PI); ctx.fill(); ctx.fillRect(40, 0, 100, 12); ctx.fillStyle = '#d23b3b'; ctx.fillRect(-40, 16, 80, 8); ctx.fillRect(130, -18, 12, 30);
  ctx.fillStyle = '#7fc4ff'; ctx.beginPath(); ctx.ellipse(-26, 2, 26, 18, 0, 0, 2 * PI); ctx.fill();
  const r = 130 * Math.abs(Math.cos(t * 30)); ctx.strokeStyle = 'rgba(30,30,30,.8)'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(-r, -26); ctx.lineTo(r, -26); ctx.stroke(); ctx.fillStyle = '#333'; ctx.fillRect(-4, -26, 8, 8);
  ctx.restore();
}
const BG = { slope: bgSlope, bridge: bgBridge, tube: bgTube, escape: bgEscape };
function drawZones(t) {
  for (const r of ZONES) { const a = Math.max(-140, r.x0 - camX), b = Math.min(W + 140, r.x1 - camX); if (b <= a) continue; ctx.save(); ctx.beginPath(); ctx.rect(a, -220, b - a, H + 440); ctx.clip(); BG[r.k](a, b, t); ctx.restore(); }
}
function caveMouths() {
  for (const x of [2350, 3150]) { const sx = x - camX; if (sx < -120 || sx > W + 120) continue;
    ctx.fillStyle = '#120908'; ctx.beginPath(); ctx.moveTo(sx - 46, 0); ctx.lineTo(sx + 46, 0); ctx.lineTo(sx + 30, 200); ctx.lineTo(sx + 40, 420); ctx.lineTo(sx + 24, FB + 10); ctx.lineTo(sx - 30, FB + 10); ctx.lineTo(sx - 40, 380); ctx.lineTo(sx - 28, 180); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(255,120,40,.35)'; ctx.lineWidth = 3; ctx.stroke(); }
}

// ----------------------------------------------- hazards
function rock(x, y, r, t) { ctx.fillStyle = '#2a1a16'; blob(x, y, r); ctx.strokeStyle = '#ffb040'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(x - r * 0.6, y - r * 0.2); ctx.lineTo(x, y + r * 0.1); ctx.lineTo(x + r * 0.5, y - r * 0.4); ctx.moveTo(x, y + r * 0.1); ctx.lineTo(x + r * 0.1, y + r * 0.6); ctx.stroke(); }
function drawFloorMarks(t) {
  HZ.forEach(h => { const e = E[h.who], q = t - h.t, sx = SX(e.at, e.z), sy = SY(e.z); if (sx < -100 || sx > W + 100) return;
    if (h.type === 'bomb') { if (q < 0 && q > -1.0) { const k = (q + 1.0); ctx.strokeStyle = `rgba(255,60,40,${0.4 + 0.4 * Math.sin(t * 30)})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(sx, sy, 14 + 26 * k, 5 + 8 * k, 0, 0, 2 * PI); ctx.stroke(); ctx.fillStyle = `rgba(0,0,0,${0.35 * k})`; ctx.beginPath(); ctx.ellipse(sx, sy, 10 + 20 * k, 4 + 6 * k, 0, 0, 2 * PI); ctx.fill(); }
      if (q >= 0) { ctx.fillStyle = '#140a08'; ctx.beginPath(); ctx.ellipse(sx, sy, 46, 13, 0, 0, 2 * PI); ctx.fill(); ctx.strokeStyle = `rgba(255,120,40,${0.5 + 0.3 * Math.sin(t * 4)})`; ctx.lineWidth = 3; ctx.stroke(); } }
    if (h.type === 'geyser' && q > -0.9) { const pul = 0.6 + 0.4 * Math.sin(t * 24); ctx.fillStyle = q < 0 ? `rgba(255,150,40,${0.5 * pul})` : 'rgba(255,110,30,.85)'; ctx.beginPath(); ctx.ellipse(sx, sy, q < 0 ? 22 + 14 * (q + 0.9) : 30, q < 0 ? 7 + 3 * (q + 0.9) : 9, 0, 0, 2 * PI); ctx.fill();
      ctx.strokeStyle = '#ffcf6a'; ctx.lineWidth = 2; ctx.beginPath(); for (let i = 0; i < 5; i++) { const a = i / 5 * 2 * PI; ctx.moveTo(sx, sy); ctx.lineTo(sx + 38 * Math.cos(a), sy + 11 * Math.sin(a)); } ctx.stroke();
      if (q < 0) for (let i = 0; i < 3; i++) { const ph = (t * 2 + i / 3) % 1; ctx.fillStyle = `rgba(220,200,200,${0.4 * (1 - ph)})`; blob(sx + (i - 1) * 12, sy - 10 - 50 * ph, 8 + 10 * ph); } }
    if (h.type === 'stal' && q >= 0) { ctx.fillStyle = '#2d1c19'; ctx.beginPath(); ctx.moveTo(sx - 40, sy + 4); ctx.lineTo(sx - 18, sy - 22); ctx.lineTo(sx + 4, sy - 12); ctx.lineTo(sx + 24, sy - 26); ctx.lineTo(sx + 42, sy + 4); ctx.closePath(); ctx.fill(); } });
}
function drawAirborne(t) {
  HZ.forEach(h => { const e = E[h.who], q = t - h.t, tx = SX(e.at, e.z), ty = SY(e.z) - 40;
    if (h.type === 'bomb') { const f = h.fly; if (q < -f || q > 1.4) return;
      if (q < 0) { const k = (q + f) / f, x = lerp(tx + 300, tx, k), y = lerp(-80, ty, inQ(k));
        for (let i = 6; i > 0; i--) { const kk = clamp(k - i * 0.035), xx = lerp(tx + 300, tx, kk), yy = lerp(-80, ty, inQ(kk)); ctx.fillStyle = `rgba(255,${120 + i * 15},40,${0.5 - i * 0.07})`; blob(xx, yy, 18 - i * 1.5); }
        const g = ctx.createRadialGradient(x, y, 4, x, y, 50); g.addColorStop(0, 'rgba(255,170,60,.7)'); g.addColorStop(1, 'rgba(255,170,60,0)'); ctx.fillStyle = g; ctx.fillRect(x - 50, y - 50, 100, 100); rock(x, y, 17, t); }
      else boom(tx, ty + 30, q); }
    if (h.type === 'geyser' && q >= 0 && q < 1.6) { const hh = 430 * outQ(q / 0.3) * (1 - seg(q, 0.9, 1.5)), sy = SY(e.z), w = 26;
      const g = ctx.createLinearGradient(0, sy - hh, 0, sy); g.addColorStop(0, '#ffe27a'); g.addColorStop(0.4, '#ff9a2a'); g.addColorStop(1, '#ff5a12'); ctx.fillStyle = g;
      ctx.beginPath(); ctx.moveTo(tx - w, sy); for (let y = sy; y > sy - hh; y -= 18) ctx.lineTo(tx - w - 6 * Math.sin(y * 0.08 + t * 20), y); ctx.lineTo(tx, sy - hh - 20); for (let y = sy - hh; y < sy; y += 18) ctx.lineTo(tx + w + 6 * Math.sin(y * 0.07 + t * 22), y); ctx.closePath(); ctx.fill();
      for (let i = 0; i < 10; i++) { const a = -PI / 2 + (hash(i + 3) - 0.5) * 2, s = 160 + 200 * hash(i), qq = q * 1.1; ctx.fillStyle = '#ffb040'; blob(tx + Math.cos(a) * s * qq, sy - hh * 0.8 + Math.sin(a) * s * qq + 500 * qq * qq, 6); } }
    if (h.type === 'stal' && q > -1.2 && q < 0.05) { const sx = Math.round((e.at - 6) / 46) * 46 - camX, L = 36 + 50 * hash(Math.round((e.at - 6) / 46)), sh = q < -0.35 ? 3 * Math.sin(t * 60) * clamp((q + 1.2) / 0.5) : 0;
      const yy = q < -0.35 ? 146 : 146 + inQ((q + 0.35) / 0.35) * (ty - 146 - L + 10); stalShape(sx + sh, yy, L * 1.3); }
    if (h.type === 'stal' && q >= 0 && q < 0.7) dust(tx, SY(e.z), q / 0.7, '200,170,150');
    if (h.type === 'plank' && q >= 0 && q < 1.0) { const k = clamp((q - 0.45) / 0.5); if (k > 0) { ctx.fillStyle = `rgba(255,220,120,${0.8 * (1 - k)})`; for (let i = 0; i < 8; i++) blob(tx + (i - 3.5) * 14 * (1 + k * 2), SY(1.3) - 60 * k * hash(i + 2) * 2, 6 * (1 - k) + 2); } } });
}
function boom(x, y, q) { if (q > 1.4) return; const k = clamp(q / 0.6);
  if (q < 0.6) { const g = ctx.createRadialGradient(x, y, 4, x, y, 30 + 130 * outQ(k)); g.addColorStop(0, `rgba(255,250,200,${1 - k})`); g.addColorStop(0.4, `rgba(255,170,50,${0.9 * (1 - k)})`); g.addColorStop(1, 'rgba(255,80,20,0)'); ctx.fillStyle = g; ctx.fillRect(x - 170, y - 170, 340, 340); }
  for (let i = 0; i < 9; i++) { const a = -PI * hash(i + 1), s = 120 + 160 * hash(i + 4), xx = x + Math.cos(a) * s * q, yy = y + Math.sin(a) * s * q + 420 * q * q; if (yy < y + 40) rock(xx, yy, 6 + 4 * hash(i), q); }
  dust(x, y + 10, clamp(q / 1.4), '70,55,55'); }
function dust(x, y, q, rgb) { for (let i = 0; i < 8; i++) { ctx.fillStyle = `rgba(${rgb},${0.6 * (1 - q)})`; blob(x + (hash(i + 7) - 0.5) * 140 * (0.4 + q), y - 30 * q - 40 * hash(i + 2) * q, 12 + 18 * q); } }
function drawFlow(t) {
  const f = flowX(t); if (SX(f, 0) < -80) return;
  const x0 = camX - 400, zA = -0.25, zB = 1.95;
  ctx.save(); ctx.beginPath(); ctx.rect(-100, FB - 30, W + 200, H); ctx.clip();
  const g = ctx.createLinearGradient(0, FB, 0, H); g.addColorStop(0, '#ffb43a'); g.addColorStop(1, '#ff5a10'); quad([[SX(x0, zA), SY(zA)], [SX(f, zA), SY(zA)], [SX(f, zB), SY(zB)], [SX(x0, zB), SY(zB)]], g);
  for (let i = 0; i < 16; i++) { const xx = f - 40 - ((hash(i) * 600 + t * 40) % 600), z = zA + (zB - zA) * hash(i + 3); ctx.fillStyle = 'rgba(110,30,10,.5)'; ctx.beginPath(); ctx.ellipse(SX(xx, z), SY(z), 30, 7, 0, 0, 2 * PI); ctx.fill(); }
  for (let z = zA; z <= zB; z += 0.12) { const sx = SX(f, z) + 6 * Math.sin(t * 6 + z * 9), sy = SY(z); ctx.fillStyle = '#ffd86a'; blob(sx, sy - 6, 13 + 3 * Math.sin(t * 9 + z * 13)); }
  ctx.restore();
  const gx = SX(f, 0.8), gg = ctx.createRadialGradient(gx, FB + 100, 20, gx, FB + 100, 300); gg.addColorStop(0, 'rgba(255,140,40,.35)'); gg.addColorStop(1, 'rgba(255,140,40,0)'); ctx.fillStyle = gg; ctx.fillRect(gx - 300, FB - 200, 600, 500);
  for (let i = 0; i < 5; i++) { const ph = (t * 1.3 + i / 5) % 1; ctx.fillStyle = `rgba(200,190,190,${0.35 * (1 - ph)})`; blob(SX(f, 0.2 + i * 0.35) + 10, SY(0.2 + i * 0.35) - 20 - 80 * ph, 10 + 16 * ph); }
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
  txt('THE WINNER IS', W / 2, 190, 30, '#ffcf33', 'center', 6); const s = 1 + 0.2 * (1 - seg(T, t0, t0 + 0.4, outQ)); ctx.translate(W / 2, 262); ctx.scale(s, s); txt('OCTOBER', 0, 0, 86, M.oct.col, 'center', 12); ctx.restore();
  if (T > t0 + 0.5) { ctx.save(); ctx.globalAlpha = seg(T, t0 + 0.5, t0 + 0.9, lin); txt('MARCH WAS THIS CLOSE', W / 2, 340, 22, '#e8e0f0', 'center', 5); ctx.restore(); }
  if (T >= FREEZE) { const q = seg(T, FREEZE, FREEZE + 0.4, lin), b = 4 * Math.sin(T * 6); ctx.save(); ctx.globalAlpha = q;
    ctx.fillStyle = 'rgba(14,10,20,.92)'; ctx.beginPath(); roundRect(40, 380, W - 80, 170, 18); ctx.fill(); ctx.strokeStyle = '#ffcf33'; ctx.lineWidth = 3; ctx.stroke();
    txt('WHAT MONTH ARE YOU?', W / 2, 430, 34, '#fff', 'center', 0); txt('COMMENT BELOW', W / 2, 490 + b, 30, '#ffcf33', 'center', 0);
    ctx.fillStyle = '#ffcf33'; ctx.beginPath(); ctx.moveTo(W / 2 - 12, 516 + b); ctx.lineTo(W / 2 + 12, 516 + b); ctx.lineTo(W / 2, 532 + b); ctx.fill(); ctx.restore(); }
}

// ======================================================= one frame
function frame(T) {
  const t = Math.min(T, FREEZE);
  ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.fillStyle = '#0a0506'; ctx.fillRect(0, 0, W, H);
  camX = camAt(t);
  ERUPT = 0; HZ.forEach(h => { if (h.type === 'bomb') ERUPT = Math.max(ERUPT, bump(t, h.t - h.fly - 0.3, h.t - h.fly, h.t - h.fly + 0.8)); });
  let shk = 0; HZ.forEach(h => { const q = t - h.t; if (q > 0 && q < 0.4 && h.type !== 'flow') shk += (h.type === 'bomb' ? 9 : 6) * (1 - q / 0.4); });
  ctx.save(); ctx.translate(shk * Math.sin(t * 91), shk * Math.cos(t * 77)); ctx.translate(W / 2, 725); ctx.scale(ZOOM, ZOOM); ctx.translate(-W / 2, -725);
  drawZones(t); deck(t, false); drawFloorMarks(t); drawFlow(t);
  const R = ORDER.map(k => runnerState(k, t)).sort((a, b) => a.z - b.z);
  for (const r of R) drawRunner(r, t);
  deck(t, true); caveMouths();
  for (const k of OUT_ORDER) if (t > OUT_AT[k] + 0.25 && E[k].how !== 'geyser') { const sx = SX(E[k].at, E[k].z); if (sx > -40 && sx < W + 40) tagAt(sx, SY(E[k].z) - (E[k].how === 'plank' ? -10 : 14), k, true); }
  drawAirborne(t);
  const g = ctx.createRadialGradient(W / 2, H * 0.55, 200, W / 2, H * 0.55, 640); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(20,0,0,.55)'); ctx.fillStyle = g; ctx.fillRect(-300, -300, W + 600, H + 600);
  ctx.restore();
  HZ.forEach(h => { const q = t - h.t; if (h.type === 'bomb' && q > 0 && q < 0.14) { ctx.fillStyle = `rgba(255,200,120,${0.45 * (1 - q / 0.14)})`; ctx.fillRect(0, 0, W, H); } });
  hud(t); intro(t); winCard(T);
}
