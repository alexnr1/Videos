// ======================================================= BIRTHDAY BATTLE: THE HAUNTED HOSPITAL (original)
// Twelve birthday months run through a haunted hospital at night. Frame 1 is a close shot with a ghost already diving at them.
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
const LINE = ['aug', 'oct', 'jan', 'jun', 'mar', 'feb', 'nov', 'apr', 'sep', 'dec', 'jul', 'may'];
const WIN = 'oct', SEC = 'mar', OFF = 0.7;   // the clip starts 0.7 s into the race clock   // front to back
const SLOT = {}; LINE.forEach((k, i) => SLOT[k] = i);
const GAP = 48;
const HZ = [
  { type: 'bomb', who: 'miss', t: 1.45, fly: 0.75 }, { type: 'bomb', who: 'jan', t: 3.4, fly: 1.1 }, { type: 'bomb', who: 'aug', t: 6.2, fly: 1.0 },
  { type: 'geyser', who: 'sep', t: 9.0 }, { type: 'geyser', who: 'feb', t: 11.8 },
  { type: 'plank', who: 'apr', t: 14.6 }, { type: 'plank', who: 'dec', t: 17.6 },
  { type: 'stal', who: 'jun', t: 21.0 }, { type: 'stal', who: 'nov', t: 24.3 },
  { type: 'flow', who: 'jul', t: 28.2 }, { type: 'flow', who: 'may', t: 31.8 },
];
const VICT = {}; HZ.forEach(h => { if (h.who !== 'miss') VICT[h.who] = h; });
const LEAD = { bomb: 0, geyser: 0.6, plank: 0, stal: 0.4, flow: 1.4 };
const ZONES = [{ x0: -1400, x1: 1500, k: 'deck' }, { x0: 1500, x1: 2350, k: 'bridge' }, { x0: 2350, x1: 3150, k: 'hold' }, { x0: 3150, x1: 8000, k: 'escape' }];   // corridor, morgue, operating theatre, the exit
const FINAL_T0 = 32.4;

function osc(k, t) { const i = M[k].i; return 13 * Math.sin(0.55 * t + 6.3 * hash(i + 1)) + 7 * Math.sin(1.3 * t + 6.3 * hash(i + 21)); }
function xNom(k, t) {
  let o = -GAP * SLOT[k] + osc(k, t);
  if (k === WIN) o = lerp(o, -14, seg(t, FINAL_T0, FINAL_T0 + 2.5));
  if (k === SEC) { o = lerp(o, -95, seg(t, FINAL_T0, FINAL_T0 + 2.8)); o += 40 * sm((t - 37.4) / 3.2); }
  return 60 + V * t + o;
}
const crossNom = (k, X) => { let a = 0, b = 80; for (let i = 0; i < 50; i++) { const m = (a + b) / 2; if (xNom(k, m) < X) a = m; else b = m; } return (a + b) / 2; };
const T_WIN = crossNom(WIN, FIN), T_2ND = crossNom(SEC, FIN);
FREEZE = T_WIN + 2.6; END = FREEZE + 4.2 - OFF;
function xAt(k, t) {
  const h = VICT[k]; if (h) { const ts = h.t - LEAD[h.type]; if (t > ts) return xNom(k, ts) + V * 0.13 * (1 - Math.exp(-(t - ts) / 0.13)); }
  if (k === WIN && t > T_WIN) return FIN + V * 0.7 * (1 - Math.exp(-(t - T_WIN) / 0.7));
  if (k === SEC && t > T_2ND) return FIN + V * 0.45 * (1 - Math.exp(-(t - T_2ND) / 0.45));
  return xNom(k, t);
}
const vAt = (k, t) => (xAt(k, t + 0.03) - xAt(k, t - 0.03)) / 0.06;
function zOf(k, t) { const i = M[k].i; return (SLOT[k] % 2 ? 0.68 : 0.28) + 0.05 * Math.sin(0.4 * t + 6.3 * hash(i + 61)); }
const E = { miss: {} }; ORDER.forEach(k => E[k] = {});
HZ.forEach(h => { const e = E[h.who]; if (h.who === 'miss') { e.at = xNom('jan', h.t) + 34; e.z = 1.0; return; } e.out = h.t; e.how = h.type; e.at = xAt(h.who, h.t); e.z = zOf(h.who, h.t); });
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
    const Z = clamp(440 / (hi - lo + 150), 1.05, 1.45), half = 270 / Z;
    let c = (lo + hi) / 2 - 232; c = Math.max(c, hi - 250 - half + 62); c = Math.min(c, lo - 250 + half - 26);
    let wf = 0; for (const h of FLOWS) { const tt = h.t - 1.4, w = seg(ts, tt - 0.7, tt) * (1 - seg(ts, h.t + 0.4, h.t + 1.1)); if (w > 0) { c = lerp(c, E[h.who].at - 205, w); wf = Math.max(wf, w); } }
    acc += c + (t - ts) * V * (1 - wf) * (ts < T_WIN ? 1 : 0); zacc += Z; n++; }
  let c = acc / n; if (t > T_WIN - 1.5) c = Math.min(c, FIN - 230);
  ZOOM = zacc / n; return c;
}

// ----------------------------------------------- runners
const arc = (x, x0, L, Hh) => { const u = (x - x0) / L; return u > 0 && u < 1 ? Hh * Math.sin(PI * u) : 0; };
function runnerState(k, t) {
  const ev = E[k], x = xAt(k, t), v = vAt(k, t), z = zOf(k, t), d = x + 5000, fin = k === WIN || k === SEC;
  let p, h = 0, alpha = 1, clipY = null, lay = 'run', spin = 0;
  const run = face => { const q = gaitPose(-d, d, 1, { S: 30, lift: 18, swing: 34, lean: 0.26, crouch: 10, bob: 4 }); q.face = face; return q; };
  p = v > 12 ? run(fin && t > FINAL_T0 + 4 ? 'strain' : (t < 1.2 ? 'angry' : 'fear')) : standPose(0, 1, { face: 'fear', crouch: 4 });
  // hopping over holes, craters and rubble
  HZ.forEach(hz => { if (hz.who === k || t < hz.t) return; const e = E[hz.who];
    if (hz.type === 'plank') h = Math.max(h, arc(x, Math.floor(e.at / 40) * 40 - 50, 140, 46));
    else if (hz.type !== 'flow' && Math.abs(z - e.z) < 0.26) h = Math.max(h, arc(x, e.at - 55, 130, 40)); });
  if (h > 1) { p = standPose(0, 1, { crouch: 20, face: 'angry' }); p.feet = [[-14, G - 14], [18, G - 4]]; p.hands = [Hrel(p, -26, -20), Hrel(p, 28, -30)]; }
  if (t > 0.9 && t < 1.9 && Math.abs(x - E.miss.at) < 150) p.face = 'shock';
  const vh = VICT[k];
  if (vh) { const q = t - vh.t;
    if (vh.type === 'bomb') { if (q > -0.4 && q < 0) p.face = 'shock'; if (q >= 0) { p = standPose(0, 1, { face: 'shock', crouch: 6 }); p.feet = [[-14, G - 10], [16, G - 22]]; p.hands = [Hrel(p, -26, -66), Hrel(p, 26, -70)]; h = 330 * inQ(q / 1.2) + 50 * q; alpha = clamp(1 - (q - 0.9) / 0.4); lay = 'fly'; } }
    if (vh.type === 'geyser' && q >= -0.6) { if (q < 0) { p = standPose(0, 1, { face: 'shock', crouch: 8, lean: 0.18 * Math.sin(q * 30) }); p.hands = [Hrel(p, -30, -40), Hrel(p, 30, -46)]; }
      else { p = standPose(0, 1, { face: 'shock', crouch: 10 }); p.hands = [Hrel(p, -30, -60), Hrel(p, 30, -64)]; h = q < 0.15 ? 0 : -420 * (q - 0.15) * (q - 0.15) - 60 * (q - 0.15); clipY = SY(zOf(k, vh.t)) + 4; alpha = clamp(1 - (q - 0.75) / 0.3); lay = 'trap'; } }
    if (vh.type === 'plank') { if (q > -0.35 && q < 0) p.face = 'shock'; if (q >= 0) { p = standPose(0, 1, { face: 'shock', crouch: 12 }); p.hands = [Hrel(p, -30, -50), Hrel(p, 30, -54)]; h = -600 * q * q - 40 * q; lay = 'trap'; clipY = SY(1.0) + 2; alpha = clamp(1 - (q - 0.55) / 0.3); } }
    if (vh.type === 'stal') { if (q >= -0.4 && q < 0) { p = standPose(0, 1, { face: 'shock', crouch: 6, lean: -0.2 }); p.hands = [Hrel(p, -22, -60), Hrel(p, 24, -64)]; } if (q >= 0) { alpha = 0; lay = 'gone'; } }
    if (vh.type === 'flow' && q >= -1.4) { const tr = q + 1.4; p = standPose(0, 1, { face: tr < 0.3 ? 'shock' : 'fear', crouch: 34, lean: 0.55 }); p.hands = [Hrel(p, 30, 70), Hrel(p, 40, 66)];
      if (tr > 0.4 && q < 0) { p.lean = -0.1; p.face = 'shock'; p.hands = [Hrel(p, -36, -10 + 8 * Math.sin(t * 20)), Hrel(p, -30, -4)]; }
      if (q >= 0) { h = -170 * q; clipY = SY(z) + 2; alpha = clamp(1 - (q - 0.3) / 0.5); lay = 'sink'; } } }
  if (k === WIN && t > T_WIN) { p = v > 30 ? run('laugh') : standPose(0, 1, { face: 'laugh' }); p.hands = [Hrel(p, -26, -58), Hrel(p, 26, -62)]; if (v <= 30) h = 16 * Math.abs(Math.sin((t - T_WIN) * 6)); }
  if (k === SEC && t > T_2ND + 0.3 && v < 30) { p = standPose(0, 1, { face: 'frown', crouch: 18, lean: 0.35 }); p.hands = [Hrel(p, 16, 52), Hrel(p, 22, 50)]; }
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
// ----------------------------------------------- scenery (a haunted hospital at night)
const quad = (pts, fill, stroke, lw = 2) => { ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.closePath(); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.stroke(); } };
const floorQuad = (x0, x1, z0, z1, fill, stroke, lw) => quad([[SX(x0, z0), SY(z0)], [SX(x1, z0), SY(z0)], [SX(x1, z1), SY(z1)], [SX(x0, z1), SY(z1)]], fill, stroke, lw);
const FL = (t, i) => { const u = (t * 3.1 + hash(i) * 9) % 4.3; return u < 0.12 || (u > 0.25 && u < 0.33) ? 0.25 : 1; };   // a dying fluorescent tube
function tileFloor(a, b, t, c1, c2, cell = 70) {
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB, b - a, H + 200 - FB); ctx.clip();
  const g = ctx.createLinearGradient(0, FB, 0, H); g.addColorStop(0, c1); g.addColorStop(1, c2); ctx.fillStyle = g; ctx.fillRect(a, FB, b - a, H + 200 - FB);
  for (let r = 0; r < 8; r++) for (let gx = Math.floor((camX - 300) / cell) * cell; gx < camX + 900; gx += cell) if (((gx / cell) + r) % 2 === 0) floorQuad(gx, gx + cell, r * 0.25, r * 0.25 + 0.25, 'rgba(255,255,255,.045)');
  ctx.strokeStyle = 'rgba(0,0,0,.35)'; ctx.lineWidth = 1.5;
  for (let r = 0; r <= 8; r++) { ctx.beginPath(); ctx.moveTo(a, SY(r * 0.25)); ctx.lineTo(b, SY(r * 0.25)); ctx.stroke(); }
  for (let gx = Math.floor((camX - 300) / cell) * cell; gx < camX + 900; gx += cell) { ctx.beginPath(); ctx.moveTo(SX(gx, 0), SY(0)); ctx.lineTo(SX(gx, 2), SY(2)); ctx.stroke(); }
  ctx.restore();
}
function tubeLight(sx, y, t, i, col = '200,255,230') {
  const f = FL(t, i); ctx.fillStyle = '#20262a'; ctx.fillRect(sx - 46, y - 6, 92, 10); ctx.fillStyle = `rgba(${col},${0.35 + 0.65 * f})`; ctx.fillRect(sx - 40, y + 3, 80, 6);
  const g = ctx.createRadialGradient(sx, y + 10, 6, sx, y + 120, 260); g.addColorStop(0, `rgba(${col},${0.32 * f})`); g.addColorStop(1, `rgba(${col},0)`); ctx.fillStyle = g; ctx.fillRect(sx - 260, y, 520, FB - y + 260);
}
function wallBase(a, b, wall, lower, ceil) {
  ctx.fillStyle = ceil; ctx.fillRect(a, -220, b - a, 370); ctx.fillStyle = 'rgba(0,0,0,.4)'; ctx.fillRect(a, 136, b - a, 14);
  ctx.fillStyle = wall; ctx.fillRect(a, 150, b - a, FB - 150); ctx.fillStyle = lower; ctx.fillRect(a, 440, b - a, FB - 440);
  ctx.fillStyle = 'rgba(0,0,0,.35)'; ctx.fillRect(a, 436, b - a, 6);
  ctx.fillStyle = '#9aa6a2'; ctx.fillRect(a, 470, b - a, 7); ctx.fillStyle = 'rgba(0,0,0,.4)'; ctx.fillRect(a, 477, b - a, 3);   // handrail
  for (let x = Math.floor((camX - 100) / 90) * 90; x < camX + 700; x += 90) { const sx = x - camX; if (sx < a - 10 || sx > b + 10) continue; ctx.fillStyle = 'rgba(0,0,0,.25)'; ctx.fillRect(sx, 450, 3 + 0 * x, 140); }
  const gr = ctx.createLinearGradient(0, 150, 0, 330); gr.addColorStop(0, 'rgba(40,0,0,.0)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = gr; ctx.fillRect(a, 150, b - a, 180);
}
function wardDoor(sx, t, n) {
  ctx.fillStyle = '#2e3a37'; ctx.fillRect(sx - 52, 268, 104, FB - 268); ctx.fillStyle = '#4c5d58'; ctx.fillRect(sx - 44, 276, 88, FB - 276);
  ctx.strokeStyle = '#141a19'; ctx.lineWidth = 3; ctx.strokeRect(sx - 44, 276, 88, FB - 276); ctx.beginPath(); ctx.moveTo(sx, 276); ctx.lineTo(sx, FB); ctx.stroke();
  const lit = hash(n + 3) > 0.45, f = FL(t, n + 11);
  for (const d of [-22, 22]) { ctx.fillStyle = lit ? `rgba(150,255,190,${0.25 + 0.4 * f})` : '#0d1312'; ctx.fillRect(sx + d - 12, 300, 24, 40); ctx.strokeStyle = '#141a19'; ctx.lineWidth = 3; ctx.strokeRect(sx + d - 12, 300, 24, 40); }
  if (lit && hash(n + 9) > 0.5) { ctx.fillStyle = 'rgba(10,14,12,.85)'; blob(sx + 22, 318, 8); ctx.fillRect(sx + 14, 324, 16, 16); }   // someone watching through the window
  ctx.fillStyle = '#d6dcd8'; ctx.fillRect(sx - 20, 246, 40, 18); ctx.fillStyle = '#1a201e'; ctx.font = FONT(14); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(String(100 + n * 7 % 90), sx, 256);
}
function wheelchair(sx, sy, s = 1) {
  ctx.save(); ctx.translate(sx, sy); ctx.scale(s, s); ctx.strokeStyle = '#7a8488'; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(0, -24, 24, 0, 2 * PI); ctx.stroke(); ctx.beginPath(); ctx.arc(34, -8, 8, 0, 2 * PI); ctx.stroke();
  ctx.fillStyle = '#2a3236'; ctx.fillRect(-6, -56, 40, 8); ctx.fillRect(-10, -96, 8, 46); ctx.strokeStyle = '#7a8488'; ctx.beginPath(); ctx.moveTo(-6, -96); ctx.lineTo(-18, -104); ctx.stroke(); ctx.restore();
}
function gurney(sx, sy, s = 1, sheet = true) {
  ctx.save(); ctx.translate(sx, sy); ctx.scale(s, s); ctx.strokeStyle = '#6a7478'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-60, -6); ctx.lineTo(-60, -44); ctx.moveTo(60, -6); ctx.lineTo(60, -44); ctx.stroke();
  ctx.fillStyle = '#1c2226'; blob(-60, -4, 6); blob(60, -4, 6); ctx.fillStyle = '#a8b4b0'; ctx.fillRect(-72, -52, 144, 10);
  if (sheet) { ctx.fillStyle = '#dfe6e2'; ctx.beginPath(); ctx.moveTo(-70, -52); ctx.quadraticCurveTo(-60, -80, -30, -72); ctx.quadraticCurveTo(10, -66, 40, -70); ctx.quadraticCurveTo(66, -74, 72, -52); ctx.lineTo(76, -30); ctx.lineTo(-74, -30); ctx.closePath(); ctx.fill(); ctx.strokeStyle = '#7a8682'; ctx.lineWidth = 2; ctx.stroke(); }
  ctx.restore();
}
function bgDeck(a, b, t) {   // 1) the ward corridor
  wallBase(a, b, '#33413d', '#26302d', '#151a19');
  for (let x = Math.floor((camX - 300) / 260) * 260 + 130; x < camX + 900; x += 260) { const sx = x - camX; if (sx < a - 60 || sx > b + 60) continue; wardDoor(sx, t, Math.round(x / 260)); }
  for (let x = Math.floor((camX - 300) / 330) * 330 + 260; x < camX + 900; x += 330) { const sx = x - camX; if (sx < a - 200 || sx > b + 200) continue; tubeLight(sx, 150, t, Math.round(x / 330)); }
  for (let x = Math.floor((camX - 200) / 700) * 700 + 560; x < camX + 900; x += 700) { const sx = SX(x, -0.05); if (sx < a - 80 || sx > b + 80) continue; if (Math.round(x / 700) % 2) wheelchair(sx, SY(-0.05)); else gurney(sx, SY(-0.05), 0.9); }
  const sx = 520 - camX; if (sx > a - 120 && sx < b + 120) { ctx.fillStyle = '#7a1010'; ctx.fillRect(sx - 70, 190, 140, 36); ctx.fillStyle = '#ffd9d0'; ctx.font = FONT(22); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('WARD 13', sx, 209); }
  tileFloor(a, b, t, '#55615c', '#2a312e');
  for (let i = 0; i < 4; i++) { const x = 300 + i * 290, z = 0.3 + 0.9 * hash(i + 5); if (SX(x, z) < a - 60 || SX(x, z) > b + 60) continue; ctx.fillStyle = 'rgba(90,8,10,.55)'; ctx.beginPath(); ctx.ellipse(SX(x, z), SY(z), 22 + 10 * hash(i), 5, 0, 0, 2 * PI); ctx.fill(); }
}
function bgBridge(a, b, t) {   // 2) the morgue: steel drawers, cold light, the floor gives way to the basement
  ctx.fillStyle = '#0d1418'; ctx.fillRect(a, -220, b - a, H + 440);
  wallBase(a, b, '#28333a', '#1d262c', '#0f1417');
  for (let x = Math.floor((camX - 200) / 110) * 110; x < camX + 800; x += 110) { const sx = x - camX; if (sx < a - 110 || sx > b + 10) continue;
    for (let r = 0; r < 3; r++) { const y = 200 + r * 92, open = hash(x / 110 + r * 7) > 0.86;
      ctx.fillStyle = open ? '#050708' : '#8d989e'; ctx.fillRect(sx + 6, y, 98, 84); ctx.strokeStyle = '#1a2024'; ctx.lineWidth = 3; ctx.strokeRect(sx + 6, y, 98, 84);
      if (!open) { ctx.fillStyle = 'rgba(255,255,255,.18)'; ctx.fillRect(sx + 10, y + 4, 90, 6); ctx.fillStyle = '#3a4246'; ctx.fillRect(sx + 40, y + 36, 30, 8); ctx.fillStyle = '#e8ecee'; ctx.fillRect(sx + 16, y + 14, 22, 12); }
      else { ctx.fillStyle = 'rgba(160,255,200,.12)'; ctx.fillRect(sx + 6, y, 98, 84); ctx.fillStyle = '#e8ece6'; ctx.fillRect(sx + 40, y + 52, 52, 22); ctx.fillStyle = '#c9d2cc'; ctx.fillRect(sx + 24, y + 60 + 2 * Math.sin(t * 5 + x), 18, 6); } } }
  for (let x = Math.floor((camX - 300) / 330) * 330 + 100; x < camX + 900; x += 330) { const sx = x - camX; if (sx < a - 200 || sx > b + 200) continue; tubeLight(sx, 150, t, Math.round(x / 330) + 40, '170,210,255'); }
  const sx = 1700 - camX; if (sx > a - 120 && sx < b + 120) { ctx.fillStyle = '#c9d2d6'; ctx.fillRect(sx - 64, 160, 128, 32); ctx.fillStyle = '#121a1e'; ctx.font = FONT(22); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('MORGUE', sx, 177); }
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB, b - a, H + 200); ctx.clip();   // the basement under the floor
  const g = ctx.createLinearGradient(0, FB, 0, H); g.addColorStop(0, '#08110e'); g.addColorStop(1, '#020403'); ctx.fillStyle = g; ctx.fillRect(a, FB, b - a, H + 200);
  for (let i = 0; i < 8; i++) { const fx = ((hash(i + 30) * 900 + t * 18 - camX * 0.4) % 900 + 900) % 900 - 150; if (fx < a - 100 || fx > b + 100) continue; ctx.fillStyle = 'rgba(90,255,150,.07)'; ctx.beginPath(); ctx.ellipse(fx, 900 + 30 * hash(i), 140, 26, 0, 0, 2 * PI); ctx.fill(); }
  ctx.restore();
}
function deck(t, front) {     // the cracked tile floor over the basement
  const x0 = 1500, x1 = 2350;
  if (!front) {
    for (let x = x0; x < x1; x += 40) { if (SX(x + 40, 0) < -60 || SX(x, 1) > W + 60) continue;
      const hz = HZ.find(h => h.type === 'plank' && Math.floor(E[h.who].at / 40) * 40 === x); let dy = 0, al = 1;
      if (hz) { const q = t - hz.t; if (q >= 0) { dy = 700 * q * q; al = clamp(1 - q / 0.7); } }
      if (al <= 0) continue; ctx.save(); ctx.globalAlpha = al; ctx.translate(0, dy);
      floorQuad(x + 1, x + 39, 0, 1, (x / 40) % 2 ? '#5d6a66' : '#52605b', '#161c1a', 2);
      if (hz && t > hz.t - 0.6) { ctx.strokeStyle = '#0a0e0c'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(SX(x + 10, 0.1), SY(0.1)); ctx.lineTo(SX(x + 26, 0.4), SY(0.4)); ctx.lineTo(SX(x + 14, 0.6), SY(0.6)); ctx.lineTo(SX(x + 30, 0.95), SY(0.95)); ctx.stroke(); }
      ctx.restore(); }
    quad([[SX(x0, 1), SY(1)], [SX(x1, 1), SY(1)], [SX(x1, 1), SY(1) + 14], [SX(x0, 1), SY(1) + 14]], '#2a302d');
  }
  if (front) { ctx.strokeStyle = '#c8b020'; ctx.lineWidth = 4; const zr = 1.06;   // caution tape
    for (let x = x0; x < x1; x += 170) { const sx = SX(x, zr), sy = SY(zr); if (sx < -200 || sx > W + 40) continue; ctx.fillStyle = '#3a4044'; ctx.fillRect(sx - 3, sy - 60, 6, 64);
      ctx.strokeStyle = '#f2d21c'; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(sx, sy - 52); ctx.quadraticCurveTo(sx + 85, sy - 40, sx + 170, sy - 52); ctx.stroke();
      ctx.strokeStyle = '#111'; ctx.lineWidth = 7; ctx.setLineDash([8, 10]); ctx.beginPath(); ctx.moveTo(sx, sy - 52); ctx.quadraticCurveTo(sx + 85, sy - 40, sx + 170, sy - 52); ctx.stroke(); ctx.setLineDash([]); } }
}
const lampShape = (sx, y, s = 1, on = 1) => { ctx.save(); ctx.translate(sx, y); ctx.scale(s, s);
  ctx.fillStyle = '#c2cacd'; ctx.strokeStyle = '#2a3034'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(-26, 0); ctx.quadraticCurveTo(-28, -18, 0, -20); ctx.quadraticCurveTo(28, -18, 26, 0); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.fillStyle = `rgba(255,250,220,${0.4 + 0.6 * on})`; ctx.beginPath(); ctx.ellipse(0, 0, 24, 6, 0, 0, 2 * PI); ctx.fill(); ctx.restore(); };
const HANG_L = x => 14 + 36 * hash(x / 46 + 5);
function bgHold(a, b, t) {   // 3) the operating theatre
  ctx.fillStyle = '#1b262b'; ctx.fillRect(a, -220, b - a, FB + 220);
  ctx.strokeStyle = 'rgba(0,0,0,.28)'; ctx.lineWidth = 1.5; for (let y = 150; y < FB; y += 26) { ctx.beginPath(); ctx.moveTo(a, y); ctx.lineTo(b, y); ctx.stroke(); }
  for (let x = Math.floor((camX - 100) / 26) * 26; x < camX + 700; x += 26) { const sx = x - camX; if (sx < a - 4 || sx > b + 4) continue; ctx.beginPath(); ctx.moveTo(sx, 150); ctx.lineTo(sx, FB); ctx.stroke(); }
  for (let x = Math.floor((camX - 300) / 300) * 300 + 140; x < camX + 900; x += 300) { const sx = x - camX; if (sx < a - 120 || sx > b + 120) continue;   // heart monitors
    ctx.fillStyle = '#0b1012'; ctx.fillRect(sx - 40, 280, 80, 56); ctx.strokeStyle = '#3a4448'; ctx.lineWidth = 4; ctx.strokeRect(sx - 40, 280, 80, 56);
    ctx.strokeStyle = '#43ff8a'; ctx.lineWidth = 2; ctx.beginPath(); for (let i = 0; i <= 70; i++) { const u = (i / 70 + t * 0.8 + hash(x)) % 1, y = 308 - (u > 0.45 && u < 0.5 ? 18 * Math.sin((u - 0.45) / 0.05 * PI) : 0) + (u > 0.5 && u < 0.53 ? 8 : 0); if (i) ctx.lineTo(sx - 35 + i, y); else ctx.moveTo(sx - 35, y); } ctx.stroke();
    ctx.fillStyle = '#3a4448'; ctx.fillRect(sx - 4, 336, 8, FB - 336); }
  for (let x = Math.floor((camX - 300) / 300) * 300 + 290; x < camX + 900; x += 300) { const sx = SX(x, -0.04); if (sx < a - 90 || sx > b + 90) continue; gurney(sx, SY(-0.04), 1.0, hash(x) > 0.3); }
  tileFloor(a, b, t, '#3c4a4e', '#1c2427', 50);
  ctx.fillStyle = '#121a1d'; ctx.fillRect(a, -220, b - a, 370); ctx.fillStyle = '#0a0f11'; ctx.fillRect(a, 136, b - a, 14);
  for (let x = Math.floor((camX - 100) / 46) * 46; x < camX + 700; x += 46) { if (FALLING.has(x)) continue; const sx = x - camX; if (sx < a - 30 || sx > b + 30) continue; if (hash(x / 46 + 2) < 0.45) continue; const L = HANG_L(x), sw = 3 * Math.sin(t * 1.6 + x);
    ctx.strokeStyle = '#59646a'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(sx, 150); ctx.lineTo(sx + sw, 150 + L); ctx.stroke(); lampShape(sx + sw, 150 + L, 0.85, FL(t, x));
    const g = ctx.createRadialGradient(sx + sw, 150 + L + 10, 4, sx + sw, 150 + L + 60, 120); g.addColorStop(0, `rgba(255,250,220,${0.18 * FL(t, x)})`); g.addColorStop(1, 'rgba(255,250,220,0)'); ctx.fillStyle = g; ctx.fillRect(sx - 120, 150 + L, 240, 220); }
}
const FALLING = new Set(HZ.filter(h => h.type === 'stal').map(h => Math.round((E[h.who].at - 6) / 46) * 46));
function ambulance(sx, sy, t) {
  ctx.save(); ctx.translate(sx, sy); ctx.fillStyle = '#d9dde0'; ctx.strokeStyle = '#1a1e22'; ctx.lineWidth = 3; ctx.beginPath(); roundRect(-110, -110, 160, 96, 8); ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(50, -84); ctx.lineTo(92, -84); ctx.lineTo(110, -50); ctx.lineTo(110, -14); ctx.lineTo(50, -14); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#1e2a36'; ctx.fillRect(60, -78, 28, 26); ctx.fillStyle = '#c8202a'; ctx.fillRect(-110, -60, 220, 12); ctx.fillRect(-48, -96, 12, 34); ctx.fillRect(-59, -85, 34, 12);
  ctx.fillStyle = '#111'; blob(-70, -12, 16); blob(70, -12, 16); ctx.fillStyle = '#666'; blob(-70, -12, 6); blob(70, -12, 6);
  const on = Math.sin(t * 14) > 0; ctx.fillStyle = on ? '#ff2a2a' : '#3a5aff'; ctx.fillRect(-20, -122, 30, 12);
  const g = ctx.createRadialGradient(-5, -116, 4, -5, -116, 160); g.addColorStop(0, on ? 'rgba(255,40,40,.5)' : 'rgba(60,90,255,.5)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(-165, -276, 320, 320); ctx.restore();
}
function bgEscape(a, b, t) {   // 4) outside: rain, the hospital behind, the ambulance, the EXIT
  const g = ctx.createLinearGradient(0, -200, 0, FB); g.addColorStop(0, '#05070f'); g.addColorStop(1, '#1a2238'); ctx.fillStyle = g; ctx.fillRect(a, -220, b - a, FB + 220);
  ctx.fillStyle = '#10141c'; ctx.fillRect(a, 120, b - a, FB - 120);   // the building
  for (let x = Math.floor((camX * 0.6 - 100) / 70) * 70; x < camX * 0.6 + 700; x += 70) for (let r = 0; r < 5; r++) { const sx = x - camX * 0.6; if (sx < a - 40 || sx > b + 40) continue; const on = hash(x / 70 + r * 13) > 0.7;
    ctx.fillStyle = on ? (hash(x + r) > 0.5 ? 'rgba(150,255,190,.55)' : 'rgba(255,90,80,.45)') : '#070a10'; ctx.fillRect(sx + 10, 150 + r * 82, 40, 50); }
  for (let x = Math.floor((camX - 200) / 900) * 900 + 3700; x < camX + 900; x += 900) { const sx = SX(x, -0.05); if (sx < a - 200 || sx > b + 200) continue; ambulance(sx, SY(-0.05), t); }
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB, b - a, H + 200 - FB); ctx.clip();
  const ag = ctx.createLinearGradient(0, FB, 0, H); ag.addColorStop(0, '#2a2f38'); ag.addColorStop(1, '#11141a'); ctx.fillStyle = ag; ctx.fillRect(a, FB, b - a, H + 200 - FB);
  for (let i = 0; i < 26; i++) { const x = camX - 300 + ((hash(i + 5) * 1400 - camX) % 1400 + 1400) % 1400, z = 1.8 * hash(i + 6); ctx.strokeStyle = `rgba(200,220,255,${0.18 + 0.1 * Math.sin(t * 6 + i)})`; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.ellipse(SX(x, z), SY(z), 10 + 8 * ((t * 1.5 + hash(i)) % 1), 2, 0, 0, 2 * PI); ctx.stroke(); }
  ctx.restore();
  ctx.save(); ctx.beginPath(); ctx.rect(a, -220, b - a, H + 440); ctx.clip();
  for (let r = 0; r < 9; r++) floorQuad(FIN, FIN + 12, r * 0.2, r * 0.2 + 0.2, r % 2 ? '#111' : '#f4f4f4');
  const bx = SX(FIN + 6, -0.06); if (bx < b + 300 && bx > a - 400) {
    ctx.fillStyle = '#3a4044'; ctx.fillRect(bx - 4, FB - 170, 8, 170); ctx.fillRect(SX(FIN + 6, 1.06) - 4, SY(1.06) - 170, 8, 170);
    const gl = ctx.createRadialGradient(bx + 85, FB - 190, 10, bx + 85, FB - 190, 160); gl.addColorStop(0, 'rgba(60,255,120,.45)'); gl.addColorStop(1, 'rgba(60,255,120,0)'); ctx.fillStyle = gl; ctx.fillRect(bx - 80, FB - 350, 330, 320);
    ctx.fillStyle = '#0f8a3a'; ctx.beginPath(); roundRect(bx - 20, FB - 214, 210, 52, 10); ctx.fill(); ctx.strokeStyle = '#d8ffe4'; ctx.lineWidth = 4; ctx.stroke();
    ctx.fillStyle = '#eafff0'; ctx.font = FONT(34); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('EXIT', bx + 70, FB - 187); ctx.beginPath(); ctx.moveTo(bx + 132, FB - 200); ctx.lineTo(bx + 160, FB - 188); ctx.lineTo(bx + 132, FB - 176); ctx.fill(); }
  ctx.restore();
}
function rain(t) { ctx.strokeStyle = 'rgba(190,210,255,.28)'; ctx.lineWidth = 1.5; ctx.beginPath(); for (let i = 0; i < 70; i++) { const x = (hash(i) * 640 + t * 60) % 640 - 50, y = (hash(i + 3) * 1000 + t * 900) % 1000 - 40; ctx.moveTo(x, y); ctx.lineTo(x - 6, y + 22); } ctx.stroke(); }
const BG = { deck: bgDeck, bridge: bgBridge, hold: bgHold, escape: bgEscape };
function drawZones(t) {
  for (const r of ZONES) { const a = Math.max(-140, r.x0 - camX), b = Math.min(W + 140, r.x1 - camX); if (b <= a) continue; ctx.save(); ctx.beginPath(); ctx.rect(a, -220, b - a, H + 440); ctx.clip(); BG[r.k](a, b, t); if (r.k === 'escape') rain(t); ctx.restore(); }
}
function caveMouths() {   // swing doors between the rooms
  for (const x of [1500, 2350, 3150]) { const sx = x - camX; if (sx < -120 || sx > W + 120) continue;
    ctx.fillStyle = '#20282b'; ctx.fillRect(sx - 40, 0, 22, FB + 10); ctx.fillRect(sx + 18, 0, 22, FB + 10); ctx.fillRect(sx - 44, 210, 88, 22);
    ctx.strokeStyle = '#0b0f10'; ctx.lineWidth = 3; ctx.strokeRect(sx - 40, 0, 22, FB + 10); ctx.strokeRect(sx + 18, 0, 22, FB + 10);
    ctx.fillStyle = '#0f8a3a'; ctx.fillRect(sx - 30, 238, 60, 20); ctx.fillStyle = '#eafff0'; ctx.font = FONT(14); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('EXIT', sx, 248); }
}

// ----------------------------------------------- hazards
function ghostShape(x, y, s, t, a = 0.9, eyes = '#1a1424') {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.globalAlpha *= a;
  const g = ctx.createRadialGradient(0, 0, 10, 0, 0, 90); g.addColorStop(0, 'rgba(170,255,210,.35)'); g.addColorStop(1, 'rgba(170,255,210,0)'); ctx.fillStyle = g; ctx.fillRect(-90, -90, 180, 180);
  ctx.fillStyle = 'rgba(232,248,240,.94)'; ctx.beginPath(); ctx.moveTo(-34, 40); ctx.lineTo(-34, -10); ctx.arc(0, -10, 34, PI, 0); ctx.lineTo(34, 40);
  for (let i = 0; i < 4; i++) { const x0 = 34 - i * 17; ctx.quadraticCurveTo(x0 - 8, 52 + 6 * Math.sin(t * 8 + i), x0 - 17, 40); } ctx.closePath(); ctx.fill();
  ctx.fillStyle = '#d6e0dc'; ctx.fillRect(-20, -46, 40, 10); ctx.fillStyle = '#c8202a'; ctx.fillRect(-4, -46, 8, 10); ctx.fillRect(-9, -43, 18, 4);   // nurse cap
  ctx.fillStyle = eyes; ctx.beginPath(); ctx.ellipse(-12, -12, 6, 9, 0, 0, 2 * PI); ctx.ellipse(12, -12, 6, 9, 0, 0, 2 * PI); ctx.fill(); ctx.beginPath(); ctx.ellipse(0, 12, 9, 12, 0, 0, 2 * PI); ctx.fill();
  ctx.fillStyle = 'rgba(232,248,240,.94)'; ctx.save(); ctx.rotate(-0.6); ctx.beginPath(); ctx.ellipse(-40, 10, 18, 7, 0, 0, 2 * PI); ctx.fill(); ctx.restore();
  ctx.restore();
}
function splinter(x, y, r, a, col = '#6d7a76') { ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.fillStyle = col; ctx.fillRect(-r, -r * 0.5, 2 * r, r); ctx.restore(); }
function hole(sx, sy, w) { ctx.fillStyle = '#050807'; ctx.beginPath(); ctx.ellipse(sx, sy, w, w * 0.28, 0, 0, 2 * PI); ctx.fill(); ctx.fillStyle = 'rgba(90,255,150,.12)'; ctx.beginPath(); ctx.ellipse(sx, sy + 2, w * 0.7, w * 0.16, 0, 0, 2 * PI); ctx.fill();
  ctx.fillStyle = '#6d7a76'; for (let i = 0; i < 7; i++) { const a = i / 7 * 2 * PI; ctx.save(); ctx.translate(sx + Math.cos(a) * w, sy + Math.sin(a) * w * 0.28); ctx.rotate(a); ctx.fillRect(-6, -4, 12, 8); ctx.restore(); } }
function drawFloorMarks(t) {
  HZ.forEach(h => { const e = E[h.who], q = t - h.t, sx = SX(e.at, e.z), sy = SY(e.z); if (sx < -100 || sx > W + 100) return;
    if (h.type === 'bomb' && q < 0 && q > -1.0) { const k = (q + 1.0); ctx.fillStyle = `rgba(120,255,180,${0.25 * k})`; ctx.beginPath(); ctx.ellipse(sx, sy, 14 + 26 * k, 5 + 8 * k, 0, 0, 2 * PI); ctx.fill(); }
    if (h.type === 'geyser' && q > -0.9) { const k = clamp((q + 0.9) / 0.9), sh = q < 0 ? 3 * Math.sin(t * 50) : 0;
      if (q < 0) { ctx.strokeStyle = '#0a0e0c'; ctx.lineWidth = 3; ctx.beginPath(); for (let i = 0; i < 6; i++) { const a = i / 6 * 2 * PI + 0.3; ctx.moveTo(sx + sh, sy); ctx.lineTo(sx + sh + 38 * k * Math.cos(a), sy + 11 * k * Math.sin(a)); } ctx.stroke();
        ctx.fillStyle = `rgba(90,255,150,${0.35 * k})`; ctx.beginPath(); ctx.ellipse(sx + sh, sy, 10 + 18 * k, 3 + 4 * k, 0, 0, 2 * PI); ctx.fill(); }
      else hole(sx, sy, 40); }
    if (h.type === 'stal' && q >= 0) { for (let i = 0; i < 7; i++) splinter(sx - 40 + i * 13, sy - 4 + 6 * hash(i + h.t), 6, (hash(i + 3) - 0.5) * 1.6, i % 2 ? '#c2cacd' : '#e8ecc8'); } });
}
function bigHand(x, base, hh, t) {   // a grey hand bursting up through the tiles
  ctx.save(); ctx.beginPath(); ctx.rect(x - 100, base - 600, 200, 600); ctx.clip();
  ctx.strokeStyle = '#1a201e'; ctx.lineCap = 'round'; ctx.lineWidth = 30; ctx.beginPath(); ctx.moveTo(x, base + 10); ctx.lineTo(x + 4, base - hh); ctx.stroke();
  ctx.strokeStyle = '#9aaaa2'; ctx.lineWidth = 24; ctx.beginPath(); ctx.moveTo(x, base + 10); ctx.lineTo(x + 4, base - hh); ctx.stroke();
  const cl = 0.5 + 0.5 * Math.sin(t * 18); for (let i = -2; i <= 2; i++) { const a = -PI / 2 + i * 0.32, L = 34 - Math.abs(i) * 4;
    ctx.strokeStyle = '#1a201e'; ctx.lineWidth = 11; ctx.beginPath(); ctx.moveTo(x + 4, base - hh); ctx.lineTo(x + 4 + Math.cos(a) * L, base - hh + Math.sin(a) * L * (0.6 + 0.4 * cl)); ctx.stroke();
    ctx.strokeStyle = '#9aaaa2'; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(x + 4, base - hh); ctx.lineTo(x + 4 + Math.cos(a) * L, base - hh + Math.sin(a) * L * (0.6 + 0.4 * cl)); ctx.stroke(); }
  ctx.restore();
}
function drawAirborne(t) {
  HZ.forEach(h => { const e = E[h.who], q = t - h.t, tx = SX(e.at, e.z), ty = SY(e.z) - 70;
    if (h.type === 'bomb') { const f = h.fly; if (q < -f || q > 1.6) return;
      if (q < 0) { const k = (q + f) / f, x = lerp(tx - 150, tx + 6, k), y = lerp(ty - 230, ty - 10, inQ(k));
        for (let i = 5; i > 0; i--) { const kk = clamp(k - i * 0.05); ghostShape(lerp(tx - 150, tx + 6, kk), lerp(ty - 230, ty - 10, inQ(kk)), 1.0, t, 0.12); }
        ghostShape(x, y, 1.05, t, 1); }
      else if (h.who === 'miss') { ghostShape(tx + 40 + 260 * q, ty - 10 - 200 * q, 1.05, t, clamp(1 - q / 1.0)); }
      else { ghostShape(tx + 6 + 20 * q, ty - 30 - 330 * inQ(q / 1.2) - 50 * q, 1.05, t, clamp(1 - (q - 0.9) / 0.4)); } }
    if (h.type === 'geyser' && q >= -0.1 && q < 1.2) { const sy = SY(e.z), hh = 120 * outQ(clamp((q + 0.1) / 0.2)) * (q < 0.15 ? 1 : clamp(1 - (q - 0.15) / 0.9)) + (q < 0.15 ? 0 : 0);
      bigHand(tx + 10, sy, Math.max(0, hh + (q > 0.15 ? -420 * (q - 0.15) * (q - 0.15) : 0) + 60), t);
      for (let i = 0; i < 8; i++) { const a = -PI / 2 + (hash(i + 3) - 0.5) * 2.4, s = 120 + 140 * hash(i), qq = (q + 0.1) * 1.1; if (qq > 0.9) continue; splinter(tx + Math.cos(a) * s * qq, sy - 10 + Math.sin(a) * s * qq + 500 * qq * qq, 5, i + q * 9); } }
    if (h.type === 'stal' && q > -1.2 && q < 0.05) { const x = Math.round((e.at - 6) / 46) * 46, sx = x - camX, L = HANG_L(x), sh = q < -0.35 ? 3 * Math.sin(t * 60) * clamp((q + 1.2) / 0.5) : 0;
      const yy = q < -0.35 ? 150 + L : 150 + L + inQ((q + 0.35) / 0.35) * (ty + 30 - 150 - L);
      ctx.strokeStyle = '#59646a'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(sx, 150); ctx.lineTo(sx + sh, q < -0.35 ? 150 + L : 150 + L * 0.5); ctx.stroke(); lampShape(sx + sh, yy, 1.3, Math.sin(t * 40) > 0 ? 1 : 0.2);
      if (q > -0.8) { const g = ctx.createRadialGradient(sx, yy, 4, sx, yy + 80, 120); g.addColorStop(0, 'rgba(255,60,40,.35)'); g.addColorStop(1, 'rgba(255,60,40,0)'); ctx.fillStyle = g; ctx.fillRect(sx - 120, yy - 20, 240, 240); } }
    if (h.type === 'stal' && q >= 0 && q < 0.9) { dust(tx, SY(e.z), q / 0.9, '200,210,205'); for (let i = 0; i < 8; i++) { const a = -PI * hash(i + 1), s = 90 + 90 * hash(i + 4); splinter(tx + Math.cos(a) * s * q, SY(e.z) - 20 + Math.sin(a) * s * q + 400 * q * q, 4, i + q * 8, '#e8ecee'); } }
    if (h.type === 'plank' && q >= 0.35 && q < 1.3) { const k = clamp((q - 0.35) / 0.9), y0 = SY(1.0) + 30; ctx.fillStyle = `rgba(110,255,170,${0.5 * (1 - k)})`;
      for (let i = 0; i < 9; i++) { const a = -PI / 2 + (i - 4) * 0.3; blob(tx + Math.cos(a) * 90 * k, y0 + Math.sin(a) * 80 * k + 120 * k * k, 6 * (1 - k) + 3); } } });
}
function dust(x, y, q, rgb) { for (let i = 0; i < 8; i++) { ctx.fillStyle = `rgba(${rgb},${0.6 * (1 - q)})`; blob(x + (hash(i + 7) - 0.5) * 140 * (0.4 + q), y - 30 * q - 40 * hash(i + 2) * q, 12 + 18 * q); } }
function drawFlow(t) {   // the darkness that chases them: black fog with red eyes
  const f = flowX(t); if (SX(f, 0) < -80) return;
  const x0 = camX - 400, zA = -0.25, zB = 1.95;
  ctx.save(); ctx.beginPath(); ctx.rect(-100, -220, W + 200, H + 440); ctx.clip();
  const fx = SX(f, 0.8); const g = ctx.createLinearGradient(fx - 260, 0, fx + 40, 0); g.addColorStop(0, 'rgba(2,0,4,1)'); g.addColorStop(0.75, 'rgba(6,0,10,.92)'); g.addColorStop(1, 'rgba(6,0,10,0)');
  ctx.fillStyle = g; ctx.fillRect(-120, -220, fx + 160, H + 440);
  for (let i = 0; i < 14; i++) { const yy = 120 + i * 62, wob = 30 * Math.sin(t * 3 + i * 1.7); ctx.fillStyle = 'rgba(8,0,12,.9)'; blob(fx + wob, yy, 46 + 12 * Math.sin(t * 4 + i)); }
  for (let i = 0; i < 5; i++) { const ex = fx - 70 - 90 * hash(i + 2), ey = 260 + 110 * i + 20 * Math.sin(t * 1.3 + i), bl = (t * 0.7 + hash(i)) % 3 < 0.12 ? 0.15 : 1;
    ctx.fillStyle = '#ff1a1a'; ctx.save(); ctx.shadowColor = '#ff2020'; ctx.shadowBlur = 14; ctx.beginPath(); ctx.ellipse(ex - 10, ey, 6, 3.5 * bl, -0.2, 0, 2 * PI); ctx.ellipse(ex + 10, ey, 6, 3.5 * bl, 0.2, 0, 2 * PI); ctx.fill(); ctx.restore(); }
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
  txt('WHICH MONTH', 0, -54, 48, '#ffffff', 'center', 10); txt('SURVIVES THE', 0, -4, 36, '#ffffff', 'center', 9); txt('HAUNTED HOSPITAL?', 0, 50, 42, '#5dff9a', 'center', 10); ctx.restore();
}
function winCard(T) {
  const t0 = T_WIN + 0.35; if (T < t0) return; const k = seg(T, t0, t0 + 0.4, lin);
  ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(10,7,16,.45)'; ctx.fillRect(0, 0, W, 470);
  txt('ONLY ONE ESCAPED', W / 2, 190, 30, '#5dff9a', 'center', 6); const s = 1 + 0.2 * (1 - seg(T, t0, t0 + 0.4, outQ)); ctx.translate(W / 2, 262); ctx.scale(s, s); txt(M[WIN].full, 0, 0, 92, M[WIN].col, 'center', 12); ctx.restore();
  if (T > t0 + 0.5) { ctx.save(); ctx.globalAlpha = seg(T, t0 + 0.5, t0 + 0.9, lin); txt(M[SEC].full + ' WAS THIS CLOSE', W / 2, 340, 22, '#e8e0f0', 'center', 5); ctx.restore(); }
  if (T >= FREEZE) { const q = seg(T, FREEZE, FREEZE + 0.4, lin), b = 4 * Math.sin(T * 6); ctx.save(); ctx.globalAlpha = q;
    ctx.fillStyle = 'rgba(14,10,20,.92)'; ctx.beginPath(); roundRect(40, 380, W - 80, 170, 18); ctx.fill(); ctx.strokeStyle = '#5dff9a'; ctx.lineWidth = 3; ctx.stroke();
    txt('WHAT MONTH ARE YOU?', W / 2, 430, 34, '#fff', 'center', 0); txt('COMMENT BELOW', W / 2, 490 + b, 30, '#5dff9a', 'center', 0);
    ctx.fillStyle = '#5dff9a'; ctx.beginPath(); ctx.moveTo(W / 2 - 12, 516 + b); ctx.lineTo(W / 2 + 12, 516 + b); ctx.lineTo(W / 2, 532 + b); ctx.fill(); ctx.restore(); }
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
  ctx.save(); ctx.translate(shk * Math.sin(t * 91), shk * Math.cos(t * 77)); ctx.translate(W / 2, lerp(600, 665, cw)); ctx.scale(ZOOM, ZOOM); ctx.translate(-W / 2, -PY);
  drawZones(t); deck(t, false); drawFloorMarks(t);
  const R = ORDER.map(k => runnerState(k, t)).sort((a, b) => a.z - b.z);
  for (const r of R) drawRunner(r, t);
  drawFlow(t); deck(t, true); caveMouths();
  for (const k of OUT_ORDER) if (t > OUT_AT[k] + 0.25 && E[k].how !== 'geyser' && E[k].how !== 'flow') { const sx = SX(E[k].at, E[k].z); if (sx > -40 && sx < W + 40) tagAt(sx, SY(E[k].z) - (E[k].how === 'plank' ? -10 : 14), k, true); }
  drawAirborne(t);
  const g = ctx.createRadialGradient(W / 2, H * 0.55, 200, W / 2, H * 0.55, 640); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,6,8,.6)'); ctx.fillStyle = g; ctx.fillRect(-300, -300, W + 600, H + 600);
  ctx.restore();
  HZ.forEach(h => { const q = t - h.t; if ((h.type === 'bomb' || h.type === 'stal') && q > 0 && q < 0.14 && h.who !== 'miss') { ctx.fillStyle = `rgba(200,255,220,${0.35 * (1 - q / 0.14)})`; ctx.fillRect(0, 0, W, H); } });
  hud(t); intro(t); winCard(T);
}
