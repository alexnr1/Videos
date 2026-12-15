// ======================================================= ZODIAC BATTLE: THE BURNING CASTLE (original)
// Twelve zodiac signs run through a burning castle. Frame 1 is a close shot with a dragon already diving at them.
const V = 128, FB = 600, FD = 250, FF = FB + FD, SL = 46, FIN = 5300;
const M = {
  aries: { col: '#ff4f45', dk: '#b8312b', full: 'ARIES' }, taurus: { col: '#5fd35a', dk: '#38953a', full: 'TAURUS' },
  gemini: { col: '#ffd23f', dk: '#c09a10', full: 'GEMINI' }, cancer: { col: '#f3f3f6', dk: '#9aa0ae', full: 'CANCER' },
  leo: { col: '#ff9b2f', dk: '#c26a12', full: 'LEO' }, virgo: { col: '#d2875a', dk: '#955532', full: 'VIRGO' },
  libra: { col: '#ff6fb1', dk: '#c44683', full: 'LIBRA' }, scorpio: { col: '#b673ff', dk: '#7d44c4', full: 'SCORPIO' },
  sagittarius: { col: '#4f7dff', dk: '#2e50bf', full: 'SAGITTARIUS', tag: 'SAGITT.' }, capricorn: { col: '#d6e94a', dk: '#93a222', full: 'CAPRICORN' },
  aquarius: { col: '#7fd4ff', dk: '#3a8fc0', full: 'AQUARIUS' }, pisces: { col: '#2fd0c2', dk: '#1d8f86', full: 'PISCES' },
};
const ORDER = Object.keys(M); ORDER.forEach((k, i) => { M[k].name = M[k].tag || M[k].full; M[k].i = i; });
const blob = (x, y, r) => { ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * PI); ctx.fill(); };
const FONT = (s, w = 900) => `${w} ${s}px "Inter Display", Inter, "DejaVu Sans", sans-serif`;

// ----------------------------------------------- the line, the dangers
const LINE = ['leo', 'scorpio', 'gemini', 'pisces', 'aries', 'virgo', 'capricorn', 'taurus', 'libra', 'cancer', 'aquarius', 'sagittarius'];
const WIN = 'scorpio', SEC = 'aries', OFF = 0.7;   // the clip starts 0.7 s into the race clock   // front to back
const SLOT = {}; LINE.forEach((k, i) => SLOT[k] = i);
const GAP = 48;
const HZ = [
  { type: 'bomb', who: 'miss', t: 1.45, fly: 1.25 }, { type: 'bomb', who: 'gemini', t: 3.4, fly: 1.1 }, { type: 'bomb', who: 'leo', t: 6.2, fly: 1.0 },
  { type: 'geyser', who: 'libra', t: 9.0 }, { type: 'geyser', who: 'virgo', t: 11.8 },
  { type: 'plank', who: 'taurus', t: 14.6 }, { type: 'plank', who: 'cancer', t: 17.6 },
  { type: 'stal', who: 'pisces', t: 21.0 }, { type: 'stal', who: 'capricorn', t: 24.3 },
  { type: 'flow', who: 'aquarius', t: 28.2 }, { type: 'flow', who: 'sagittarius', t: 31.8 },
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
HZ.forEach(h => { const e = E[h.who]; if (h.who === 'miss') { e.at = xNom('gemini', h.t) + 34; e.z = 1.0; return; } e.out = h.t; e.how = h.type; e.at = xAt(h.who, h.t); e.z = zOf(h.who, h.t); });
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
  const c = M[k]; ctx.save(); ctx.font = FONT(c.name.length > 6 ? 14 : 17); const w = ctx.measureText(c.name).width + 14, hh = 24;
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