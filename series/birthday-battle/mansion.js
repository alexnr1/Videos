// ======================================================= BIRTHDAY BATTLE: THE HAUNTED MANSION (original)
// Twelve birthday months race through a haunted mansion, room by room. Each room has its own danger.
const TEND = 66, DT = 1 / 120, NS = Math.ceil(TEND / DT);
const GO = 4.6, V = 128, FB = 600, FD = 250, FF = FB + FD, SL = 46;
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

// ----------------------------------------------- the mansion
const ROOMS = [{ x0: -900, x1: 1000, k: 'yard' }, { x0: 1000, x1: 2200, k: 'hall' }, { x0: 2200, x1: 3400, k: 'lib' },
  { x0: 3400, x1: 4600, k: 'ball' }, { x0: 4600, x1: 5600, k: 'corr' }, { x0: 5600, x1: 8000, k: 'roof' }];
const FIN = 6250;
const HZ = [
  { type: 'hand', who: 'feb', x: 430 }, { type: 'hand', who: 'dec', x: 700 },
  { type: 'chand', who: 'jun', x: 1430 }, { type: 'chand', who: 'oct', x: 1880 },
  { type: 'shelf', who: 'jan', x: 2620 }, { type: 'shelf', who: 'aug', x: 2900 },
  { type: 'ghost', who: 'mar', x: 3760 }, { type: 'ghost', who: 'sep', x: 4200 },
  { type: 'trap', who: 'apr', x: 4860 }, { type: 'trap', who: 'may', x: 5220 },
];
const VICT = {}; HZ.forEach(h => VICT[h.who] = h);
const BOARDS = [4860, 5040, 5220, 5400];       // cracked floorboards (70 wide) in the hallway
const DECOY = [{ x: 560, after: 0.35 }, { x: 820, after: 0.3 }];   // grave hands that just miss

// ----------------------------------------------- how everyone runs
const START = {}; ORDER.forEach((k, i) => { const c = i % 4, r = Math.floor(i / 4); START[k] = { x: -30 - 62 * c - 20 * r, z: 0.12 + 0.36 * r + 0.05 * c }; });
const ramp = t => sm((t - GO) / 3.5);
function osc(k, t) { const i = M[k].i; return 125 * Math.sin(0.21 * t + 6.3 * hash(i + 1)) + 58 * Math.sin(0.45 * t + 6.3 * hash(i + 21)) + 40 * (hash(i + 41) - 0.5); }
let FINAL = { t0: 1e9, ts: 1e9 };
function nominal(k, t) {
  const base = t < GO ? 0 : V * (t - GO) - V * 0.35 * (1 - Math.exp(-(t - GO) / 0.35));
  let o = START[k].x * (1 - ramp(t)) + osc(k, t) * ramp(t);
  if (k === 'jul' || k === 'nov') { const a = seg(t, FINAL.t0, FINAL.t0 + 3); const f = k === 'nov' ? 40 : -30 + 112 * sm((t - FINAL.ts) / 1.9); o = lerp(o, f, a); }
  return base + o;
}
function zOf(k, t) {
  const i = M[k].i; let z = 0.5 + 0.4 * Math.sin(0.33 * t + 6.3 * hash(i + 61)) * (0.6 + 0.4 * hash(i + 81));
  z = lerp(START[k].z, z, ramp(t));
  if (k === 'jul' || k === 'nov') z = lerp(z, k === 'jul' ? 0.68 : 0.36, seg(t, FINAL.t0, FINAL.t0 + 2.5));
  const vh = VICT[k]; if (vh && vh.type === 'hand') { const g = HT[HZ.indexOf(vh)]; if (g < 1e8) z = lerp(z, 0.92, seg(t, g - 2.2, g - 0.6)); }
  return clamp(z, 0.04, 0.96);
}
let X = {}, E = {}, HT = HZ.map(() => 1e9);
function simulate() {
  E = {}; const st = {}; for (const k of ORDER) { X[k] = new Float32Array(NS + 1); E[k] = {}; st[k] = { x: START[k].x, pn: nominal(k, 0) }; }
  const claimed = HZ.map(() => ({}));
  for (let i = 0; i <= NS; i++) { const t = i * DT;
    HZ.forEach((h, j) => { const w = h.type === 'chand' ? [1.3, 0.35] : [1.6, 0.25]; if (!(t > HT[j] - w[0] && t < HT[j] + w[1])) claimed[j] = {}; });
    for (const k of ORDER) {
      const S = st[k], ev = E[k], n = nominal(k, t), dn = (n - S.pn) / DT; S.pn = n; let x = S.x;
      let v = t < GO ? 0 : clamp(dn + 0.7 * (n - x), 0, V + 70);
      if (ev.out !== undefined) v = 0;
      HZ.forEach((h, j) => { const tc = HT[j]; if (tc > 1e8 || h.who === k || (h.type !== 'chand' && h.type !== 'shelf')) return;
        const w = h.type === 'chand' ? [1.3, 0.35] : [1.6, 0.25]; if (!(t > tc - w[0] && t < tc + w[1])) return;
        const base = h.x - (h.type === 'chand' ? 64 : 60), c = claimed[j];
        if (c[k] !== undefined) { const stop = base - 46 * c[k]; if (x + v * DT > stop) v = Math.max(0, (stop - x) / DT); return; }
        const stop = base - 46 * Object.keys(c).length; if (x <= stop + 1 && x + v * DT > stop) { c[k] = Object.keys(c).length; v = Math.max(0, (stop - x) / DT); } });
      const vh = VICT[k];
      if (vh && ev.out === undefined) { const j = HZ.indexOf(vh);
        if (vh.type === 'hand' && x >= vh.x) { ev.grab = ev.grab ?? t; v = 0; if (t >= ev.grab + 0.95) { ev.out = t; ev.how = 'hand'; } }
        if ((vh.type === 'chand' || vh.type === 'shelf' || vh.type === 'ghost') && t >= HT[j]) { ev.out = t; ev.how = vh.type; }
        if (vh.type === 'trap' && x >= vh.x + 30) { ev.out = t; ev.how = 'trap'; }
        if (ev.out !== undefined) { ev.at = x; ev.z = zOf(k, t); v = 0; } }
      S.x = x + v * DT; X[k][i] = S.x;
    }
  }
}
const xAt = (k, t) => { const f = clamp(t, 0, TEND) / DT, i = Math.floor(f), r = f - i; return lerp(X[k][i], X[k][Math.min(NS, i + 1)], r); };
const vAt = (k, t) => (xAt(k, t + 0.03) - xAt(k, t - 0.03)) / 0.06;
const crossT = (k, x, from = 0) => { for (let i = Math.round(from / DT); i <= NS; i++) if (X[k][i] >= x) return i * DT; return null; };
simulate();
HZ.forEach((h, j) => { if (h.type === 'hand') HT[j] = E[h.who].grab; }); simulate();
HZ.forEach((h, j) => { if (h.type === 'hand' || h.type === 'trap') return;
  HT[j] = crossT(h.who, h.type === 'shelf' ? h.x + 66 : h.x); simulate(); });
{ const last = Math.max(...ORDER.filter(k => k !== 'jul' && k !== 'nov').map(k => E[k].out));
  FINAL.t0 = last + 0.6; simulate();
  const tf = crossT('nov', FIN); FINAL.ts = tf - 2.4; simulate(); }
HZ.forEach((h, j) => { if (h.type === 'hand') HT[j] = E[h.who].grab; if (h.type === 'trap') HT[j] = E[h.who].out; });
const OUT_ORDER = ORDER.filter(k => E[k].out !== undefined).sort((a, b) => E[a].out - E[b].out);
const OUT_AT = {}; for (const k of OUT_ORDER) OUT_AT[k] = E[k].out;
const left = t => 12 - OUT_ORDER.filter(k => t > OUT_AT[k]).length;
const T_WIN = crossT('jul', FIN), T_2ND = crossT('nov', FIN);
FREEZE = T_WIN + 2.6; END = FREEZE + 4.2;
const DECOYT = DECOY.map(d => { let best = 1e9; for (const k of ORDER) { if (VICT[k] && VICT[k].type === 'hand') continue; const c = crossT(k, d.x); if (c !== null && c < best) best = c; } return best + d.after; });

// ----------------------------------------------- camera
let camX = 0;
const SX = (x, z) => x - camX - SL * z + 40, SY = (z, h = 0) => FB + z * FD - h, SCZ = z => 0.6 + 0.2 * z;
function camAt(t) {
  let acc = 0, n = 0;
  for (let j = 0; j < 9; j++) { const ts = t - j * 0.15, al = ORDER.filter(k => E[k].out === undefined || ts < E[k].out + 1.0); const xs = al.map(k => xAt(k, ts));
    const lo = Math.min(...xs), hi = Math.max(...xs); acc += Math.max(hi - 430, Math.min((lo + hi) / 2 - 250, lo - 40)); n++; }
  let c = acc / n; if (t < GO) c = lerp(-330, c, 0); if (t < GO + 2) c = lerp(-330, c, seg(t, GO - 0.2, GO + 2));
  if (t > T_WIN - 0.5) c = Math.min(c, FIN - 260);
  return c;
}

// ----------------------------------------------- runners
function runnerState(k, t) {
  const ev = E[k], x = xAt(k, t), v = vAt(k, t), z = zOf(k, t), d = x + 5000;
  let p, h = 0, spin = 0, alpha = 1, clipY = null, sc = 1, lay = 'run';
  const run = face => { const q = gaitPose(-d, d, 1, { S: 30, lift: 18, swing: 34, lean: 0.26, crouch: 10, bob: 4 }); q.face = face; return q; };
  p = v > 12 ? run(t > GO && v > V + 25 ? 'strain' : 'angry') : standPose(0, 1, { face: t < GO ? 'angry' : 'fear', crouch: t < GO ? 6 : 4 });
  if (t < GO) { p.lean = 0.12; p.hands = [Hrel(p, 10, 40), Hrel(p, -6, 44)]; }
  // hopping over things on the floor
  const arc = (x0, L, H) => { const u = (x - x0) / L; return u > 0 && u < 1 ? H * Math.sin(PI * u) : 0; };
  HZ.forEach((hz, j) => { if (hz.who === k || t < HT[j]) return;
    if (hz.type === 'shelf') h = Math.max(h, arc(hz.x - 30, 200, 58));
    if (hz.type === 'chand' && Math.abs(z - E[hz.who].z) < 0.3) h = Math.max(h, arc(hz.x - 60, 120, 40)); });
  BOARDS.forEach(b => { if (VICT[k] && VICT[k].type === 'trap' && VICT[k].x === b) return; h = Math.max(h, arc(b - 40, 150, 46)); });
  if (h > 1) { p = standPose(0, 1, { crouch: 20, face: 'angry' }); p.feet = [[-14, G - 14], [18, G - 4]]; p.hands = [Hrel(p, -26, -20), Hrel(p, 28, -30)]; }
  // stopping for danger
  if (v <= 12 && t > GO && ev.out === undefined && !ev.grab) { p = standPose(0, 1, { face: 'fear', crouch: 8, lean: -0.15 }); p.hands = [Hrel(p, -14, 20), Hrel(p, -8, 26)]; }
  // victims
  const vh = VICT[k];
  if (ev.grab !== undefined && t >= ev.grab) { const q = t - ev.grab; p = standPose(0, 1, { face: q < 0.3 ? 'shock' : 'fear', crouch: 6, lean: 0.25 * Math.sin(q * 16) });
    p.hands = [Hrel(p, 30, -40 - 10 * Math.sin(q * 20)), Hrel(p, 36, -36 + 10 * Math.sin(q * 20))]; lay = 'grab'; clipY = SY(z) + 2; h = -150 * inQ(clamp((q - 0.55) / 0.8)); }
  if (vh && vh.type === 'ghost' && t >= ev.out - 0.35) { const q = t - ev.out; p = standPose(0, 1, { face: 'shock', crouch: 10 }); p.feet = [[-10, G - 8], [14, G - 20]]; p.hands = [Hrel(p, -30, -40), Hrel(p, 30, -46)]; if (q > 0) { h = 300 * inQ(q / 1.4) + 40 * q; alpha = clamp(1 - (q - 0.9) / 0.6); lay = 'ghost'; } }
  if (vh && vh.type === 'trap' && t >= ev.out) { const q = t - ev.out; p = standPose(0, 1, { face: 'shock', crouch: 12 }); p.hands = [Hrel(p, -30, -50), Hrel(p, 30, -54)]; h = -600 * q * q - 30 * q; lay = 'trap'; clipY = FF + 2; alpha = clamp(1 - (q - 0.5) / 0.4); }
  if (vh && (vh.type === 'chand' || vh.type === 'shelf') && t >= ev.out) { lay = 'gone'; alpha = 0; }
  if (vh && (vh.type === 'chand' || vh.type === 'shelf') && t < ev.out && t > ev.out - 0.35) p.face = 'shock';
  // the finish
  if (k === 'jul' && t > T_WIN) { p = v > 30 ? run('laugh') : standPose(0, 1, { face: 'laugh' }); p.hands = [Hrel(p, -26, -58), Hrel(p, 26, -62)]; if (v <= 30) h = 16 * Math.abs(Math.sin((t - T_WIN) * 6)); }
  if (k === 'nov' && T_2ND && t > T_2ND + 0.3 && v < 30) { p = standPose(0, 1, { face: 'frown', crouch: 18, lean: 0.35 }); p.hands = [Hrel(p, 16, 52), Hrel(p, 22, 50)]; }
  return { k, x, z, h, p: solve(p), spin, alpha, sc, lay, clipY };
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
  if (R.h >= 0 && R.lay === 'run') { ctx.fillStyle = 'rgba(0,0,0,.3)'; ctx.beginPath(); ctx.ellipse(sx, SY(R.z), 17 * s / 0.6, 5, 0, 0, 2 * PI); ctx.fill(); }
  if (R.clipY !== null) { ctx.beginPath(); ctx.rect(sx - 80, 0, 160, R.clipY); ctx.clip(); }
  ctx.translate(sx, sy); ctx.scale(s, s); ctx.translate(0, -G); drawFigure(R.p, M[R.k].col, M[R.k].dk, t); ctx.restore();
  if (R.lay === 'run' || R.lay === 'grab') { ctx.save(); ctx.globalAlpha = R.alpha; tagAt(sx, sy - (HIP_H + HEADC + HEAD_R) * s - 8, R.k, false); ctx.restore(); }
}

// ----------------------------------------------- scenery
const quad = (pts, fill, stroke, lw = 2) => { ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.closePath(); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.stroke(); } };
const fx = (x, z) => SX(x, z);                         // floor point helpers
const floorQuad = (x0, x1, z0, z1, fill, stroke, lw) => quad([[fx(x0, z0), SY(z0)], [fx(x1, z0), SY(z0)], [fx(x1, z1), SY(z1)], [fx(x0, z1), SY(z1)]], fill, stroke, lw);
function moon(cx, cy, r) { const g = ctx.createRadialGradient(cx, cy, r * 0.6, cx, cy, r * 3); g.addColorStop(0, 'rgba(255,240,200,.35)'); g.addColorStop(1, 'rgba(255,240,200,0)'); ctx.fillStyle = g; ctx.fillRect(cx - r * 3, cy - r * 3, r * 6, r * 6);
  ctx.fillStyle = '#fff1c9'; blob(cx, cy, r); ctx.fillStyle = 'rgba(200,180,140,.35)'; blob(cx - r * 0.3, cy - r * 0.2, r * 0.2); blob(cx + r * 0.25, cy + r * 0.3, r * 0.14); }
function sky(x0, x1, t) {
  const g = ctx.createLinearGradient(0, 0, 0, FB); g.addColorStop(0, '#120a22'); g.addColorStop(1, '#3d2346'); ctx.fillStyle = g; ctx.fillRect(x0, 0, x1 - x0, FB);
  for (let i = 0; i < 40; i++) { const sx = ((hash(i) * 1400 - camX * 0.1) % 1400 + 1400) % 1400 - 200, sy = hash(i + 9) * 420; if (sx > x0 && sx < x1) { ctx.fillStyle = `rgba(255,255,255,${0.3 + 0.4 * hash(i + 3)})`; ctx.fillRect(sx, sy, 2, 2); } }
}
function bgYard(a, b, t) {
  sky(a, b, t); ctx.save(); ctx.beginPath(); ctx.rect(a, 0, b - a, H); ctx.clip();
  moon(380 - camX * 0.05, 230, 46);
  // far hills and dead trees
  ctx.fillStyle = '#1d1229'; ctx.beginPath(); ctx.moveTo(a, FB); for (let x = a; x <= b + 20; x += 20) ctx.lineTo(x, FB - 70 - 30 * Math.sin((x + camX * 0.3) / 90)); ctx.lineTo(b, FB); ctx.fill();
  ctx.strokeStyle = '#140c1e'; ctx.lineCap = 'round';
  for (let i = -4; i < 14; i++) { const tx = i * 260 - camX * 0.45 + 60; if (tx < a - 80 || tx > b + 80) continue; ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(tx, FB - 20); ctx.lineTo(tx + 6, FB - 190); ctx.stroke(); ctx.lineWidth = 5;
    for (let j = 0; j < 4; j++) { const yy = FB - 90 - j * 28, s = j % 2 ? 1 : -1; ctx.beginPath(); ctx.moveTo(tx + 4, yy); ctx.lineTo(tx + 4 + s * (40 - j * 6), yy - 30); ctx.stroke(); } }
  // iron fence
  for (let x = Math.floor((camX - 200) / 34) * 34; x < camX + 800; x += 34) { const sx = SX(x, 0); if (sx < a - 10 || sx > b + 10) continue; ctx.strokeStyle = '#0d0a12'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(sx, FB); ctx.lineTo(sx, FB - 120); ctx.stroke(); ctx.fillStyle = '#0d0a12'; ctx.beginPath(); ctx.moveTo(sx - 6, FB - 118); ctx.lineTo(sx, FB - 134); ctx.lineTo(sx + 6, FB - 118); ctx.fill(); }
  ctx.fillStyle = '#0d0a12'; ctx.fillRect(a, FB - 104, b - a, 5); ctx.fillRect(a, FB - 40, b - a, 5);
  // mansion facade where the yard ends
  const fxs = SX(960, 0); if (fxs < b + 400) { ctx.fillStyle = '#2b2233'; ctx.fillRect(fxs - 200, 60, 400, FB - 60); ctx.fillStyle = '#3a2f44'; for (let r = 0; r < 14; r++) for (let c = 0; c < 8; c++) if ((r + c) % 2) ctx.fillRect(fxs - 200 + c * 50 + (r % 2) * 25, 60 + r * 38, 46, 34);
    ctx.fillStyle = '#ffcc66'; for (const wx of [-150, -60]) for (const wy of [140, 300]) { ctx.fillRect(fxs + wx, wy, 44, 70); ctx.fillStyle = '#2b2233'; ctx.fillRect(fxs + wx + 20, wy, 4, 70); ctx.fillRect(fxs + wx, wy + 33, 44, 4); ctx.fillStyle = '#ffcc66'; } }
  ctx.restore();
}
function graves(t) {
  for (let i = 0; i < 9; i++) { const x = 300 + i * 80 + 30 * hash(i + 5), z = 0.02, sx = SX(x, z); if (sx < -60 || sx > W + 60) continue; const hh = 46 + 20 * hash(i + 7), ww = 32;
    ctx.fillStyle = '#5b566a'; ctx.strokeStyle = '#1a1520'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(sx - ww / 2, FB + 4); ctx.lineTo(sx - ww / 2, FB - hh + 14); ctx.arc(sx, FB - hh + 14, ww / 2, PI, 0); ctx.lineTo(sx + ww / 2, FB + 4); ctx.closePath(); ctx.fill(); ctx.stroke();
    ctx.strokeStyle = '#3c374a'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(sx, FB - hh + 10); ctx.lineTo(sx, FB - hh + 30); ctx.moveTo(sx - 7, FB - hh + 17); ctx.lineTo(sx + 7, FB - hh + 17); ctx.stroke(); }
}
function wallpaper(a, b, col, stripe, top = 150) {
  ctx.fillStyle = col; ctx.fillRect(a, 0, b - a, FB); ctx.fillStyle = stripe;
  for (let x = Math.floor((camX + a - 400) / 44) * 44; x < camX + b; x += 44) { const sx = x - camX; ctx.fillRect(sx, top, 14, FB - top); }
}
function ceiling(a, b, col) { ctx.fillStyle = col; ctx.fillRect(a, 0, b - a, 130); ctx.fillStyle = 'rgba(0,0,0,.35)'; ctx.fillRect(a, 118, b - a, 14); ctx.fillStyle = '#c99a3c'; ctx.fillRect(a, 130, b - a, 4); }
function wainscot(a, b, col, line) { ctx.fillStyle = col; ctx.fillRect(a, 470, b - a, FB - 470); ctx.fillStyle = line; ctx.fillRect(a, 466, b - a, 6);
  for (let x = Math.floor((camX - 400) / 120) * 120; x < camX + 900; x += 120) { const sx = x - camX; if (sx > a - 120 && sx < b) { ctx.strokeStyle = 'rgba(0,0,0,.35)'; ctx.lineWidth = 3; ctx.strokeRect(sx + 12, 486, 96, 98); } } }
function frameAt(sx, y, w, h, inner) { ctx.fillStyle = '#c9963a'; ctx.fillRect(sx - 6, y - 6, w + 12, h + 12); ctx.fillStyle = '#8a5f1f'; ctx.fillRect(sx - 2, y - 2, w + 4, h + 4); ctx.fillStyle = inner; ctx.fillRect(sx, y, w, h); }
function windowAt(sx, y, w, h, t) { ctx.fillStyle = '#1b1430'; ctx.beginPath(); ctx.moveTo(sx, y + h); ctx.lineTo(sx, y + w / 2); ctx.arc(sx + w / 2, y + w / 2, w / 2, PI, 0); ctx.lineTo(sx + w, y + h); ctx.closePath(); ctx.fill();
  ctx.save(); ctx.clip(); const g = ctx.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, '#3a3f7a'); g.addColorStop(1, '#6d6fb0'); ctx.fillStyle = g; ctx.fillRect(sx, y, w, h); ctx.fillStyle = '#fff1c9'; blob(sx + w * 0.65, y + w * 0.55, w * 0.16); ctx.restore();
  ctx.strokeStyle = '#2a1d1a'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(sx, y + h); ctx.lineTo(sx, y + w / 2); ctx.arc(sx + w / 2, y + w / 2, w / 2, PI, 0); ctx.lineTo(sx + w, y + h); ctx.closePath(); ctx.stroke();
  ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(sx + w / 2, y); ctx.lineTo(sx + w / 2, y + h); ctx.moveTo(sx, y + h * 0.55); ctx.lineTo(sx + w, y + h * 0.55); ctx.stroke(); }
function portrait(sx, y, i) { frameAt(sx, y, 70, 92, '#2c2128'); ctx.fillStyle = '#4b3a3f'; blob(sx + 35, y + 36, 15); ctx.beginPath(); ctx.ellipse(sx + 35, y + 92, 28, 30, 0, PI, 0); ctx.fill(); ctx.fillStyle = '#ffdd66'; const look = Math.sin(i * 3) * 2; blob(sx + 30 + look, y + 34, 1.8); blob(sx + 40 + look, y + 34, 1.8); }
function sconce(sx, y, t, i) { const fl = 0.8 + 0.2 * Math.sin(t * 13 + i * 7) * Math.sin(t * 7.3 + i); const g = ctx.createRadialGradient(sx, y - 12, 2, sx, y - 12, 70); g.addColorStop(0, `rgba(255,190,90,${0.45 * fl})`); g.addColorStop(1, 'rgba(255,190,90,0)'); ctx.fillStyle = g; ctx.fillRect(sx - 70, y - 82, 140, 140);
  ctx.fillStyle = '#c9963a'; ctx.fillRect(sx - 8, y, 16, 6); ctx.fillStyle = '#f2ead8'; ctx.fillRect(sx - 4, y - 16, 8, 16); ctx.fillStyle = '#ffb347'; ctx.beginPath(); ctx.ellipse(sx, y - 21 - fl, 3.5, 6 * fl, 0, 0, 2 * PI); ctx.fill(); }
function plankFloor(a, b, c1, c2, gap = 70) {
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB, b - a, H - FB); ctx.clip(); ctx.fillStyle = c1; ctx.fillRect(a, FB, b - a, H - FB);
  ctx.strokeStyle = c2; ctx.lineWidth = 3; for (let x = Math.floor((camX - 400) / gap) * gap; x < camX + 1100; x += gap) { const s0 = SX(x, 0), s1 = SX(x, 1.8); ctx.beginPath(); ctx.moveTo(s0, FB); ctx.lineTo(s1, FB + 1.8 * FD); ctx.stroke(); }
  for (let z = 0.25; z < 1.8; z += 0.25) { ctx.strokeStyle = 'rgba(0,0,0,.12)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(a, SY(z)); ctx.lineTo(b, SY(z)); ctx.stroke(); }
  ctx.restore(); }
function bgHall(a, b, t) {
  ceiling(a, b, '#1c1014'); wallpaper(a, b, '#5a1820', '#651d26', 134); wainscot(a, b, '#3b2418', '#c9963a');
  for (let x = 1100; x < 2200; x += 330) { const sx = x - camX; if (sx > a - 120 && sx < b + 10) windowAt(sx, 190, 90, 230, t); }
  for (let x = 1260; x < 2200; x += 330) { const sx = x - camX; if (sx > a - 90 && sx < b + 10) portrait(sx, 230, x); }
  plankFloor(a, b, '#4a2e1c', '#3a2214');
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB, b - a, H - FB); ctx.clip(); floorQuad(camX - 200, camX + 1200, 0.32, 0.72, '#8a1726'); floorQuad(camX - 200, camX + 1200, 0.32, 0.35, '#c9963a'); floorQuad(camX - 200, camX + 1200, 0.69, 0.72, '#c9963a'); ctx.restore();
}
function bgLib(a, b, t) {
  ceiling(a, b, '#121812'); ctx.fillStyle = '#1f2a22'; ctx.fillRect(a, 134, b - a, FB - 134);
  for (let x = 2200; x < 3400; x += 140) { const sx = x - camX; if (sx < a - 140 || sx > b) continue; if (HZ.some(h => h.type === 'shelf' && h.x === x + 0)) continue; shelfFace(sx + 5, 200, 130, FB - 200, x); }
  plankFloor(a, b, '#3d2a1a', '#2e1f12', 60);
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB, b - a, H - FB); ctx.clip(); floorQuad(camX - 200, camX + 1200, 0.25, 0.8, '#3c2246'); floorQuad(camX - 200, camX + 1200, 0.28, 0.77, null, '#7a5a2a', 3); ctx.restore();
}
function shelfFace(sx, y, w, h, seed) {
  ctx.fillStyle = '#4a2e1c'; ctx.fillRect(sx, y, w, h); ctx.fillStyle = '#2b1a10'; ctx.fillRect(sx + 6, y + 6, w - 12, h - 12);
  const rows = 5, rh = (h - 12) / rows, cols = ['#7a2b2b', '#2f4f6a', '#6a5a2a', '#3d5a35', '#5a3d6a', '#8a6a3a', '#2a2a2a'];
  for (let r = 0; r < rows; r++) { let bx = sx + 8; const by = y + 6 + r * rh; let i = 0; while (bx < sx + w - 14) { const bw = 7 + 7 * hash(seed + r * 31 + i), bh = rh - 8 - 10 * hash(seed + r * 17 + i * 3); ctx.fillStyle = cols[Math.floor(hash(seed + r * 13 + i * 7) * cols.length)]; ctx.fillRect(bx, by + rh - 4 - bh, bw - 1, bh); bx += bw; i++; }
    ctx.fillStyle = '#4a2e1c'; ctx.fillRect(sx + 6, by + rh - 4, w - 12, 5); }
}
function bgBall(a, b, t) {
  ceiling(a, b, '#120c1a'); ctx.fillStyle = '#2a1d3d'; ctx.fillRect(a, 134, b - a, FB - 134);
  for (let x = 3460; x < 4600; x += 260) { const sx = x - camX; if (sx > a - 120 && sx < b + 10) windowAt(sx, 180, 110, 270, t); const px = sx + 175; if (px > a - 30 && px < b + 30) { ctx.fillStyle = '#3d2d55'; ctx.fillRect(px, 134, 34, FB - 134); ctx.fillStyle = '#4a3866'; ctx.fillRect(px - 6, 134, 46, 16); ctx.fillRect(px - 6, FB - 20, 46, 20); } }
  // checker floor
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB, b - a, H - FB); ctx.clip(); ctx.fillStyle = '#d9d2c3'; ctx.fillRect(a, FB, b - a, H - FB);
  for (let x = Math.floor((camX - 400) / 60) * 60; x < camX + 1100; x += 60) for (let r = 0; r < 9; r++) if ((Math.round(x / 60) + r) % 2) floorQuad(x, x + 60, r * 0.2, r * 0.2 + 0.2, '#1e1828');
  ctx.restore();
}
function bgCorr(a, b, t) {
  ceiling(a, b, '#0f1113'); ctx.fillStyle = '#23262d'; ctx.fillRect(a, 134, b - a, FB - 134); wainscot(a, b, '#2a1d16', '#6a4a2a');
  for (let x = 4700; x < 5600; x += 220) { const sx = x - camX; if (sx > a - 80 && sx < b + 80) sconce(sx, 330, t, x); if (sx + 110 > a - 90 && sx + 110 < b) portrait(sx + 75, 210, x + 3); }
  plankFloor(a, b, '#4a321f', '#33220f', 52);
}
function bgRoof(a, b, t) {
  sky(a, b, t); ctx.save(); ctx.beginPath(); ctx.rect(a, 0, b - a, H); ctx.clip(); moon(300 - (camX - 5600) * 0.06, 200, 70);
  ctx.fillStyle = '#170f20'; for (let i = 0; i < 30; i++) { const bx = i * 70 - (camX * 0.25) % 70 - 70, bh = 60 + 90 * hash(i + Math.floor(camX * 0.25 / 70)); ctx.fillRect(bx, FB - bh, 62, bh); }
  // parapet
  ctx.fillStyle = '#3b3346'; ctx.fillRect(a, FB - 46, b - a, 46); for (let x = Math.floor((camX - 200) / 60) * 60; x < camX + 900; x += 60) { const sx = x - camX; ctx.fillRect(sx, FB - 70, 34, 26); }
  // the tower at the finish
  const tx = SX(FIN + 30, 0); if (tx < b + 300) { ctx.fillStyle = '#2f2838'; ctx.fillRect(tx, 40, 260, FB - 40); ctx.fillStyle = '#3a3346'; for (let r = 0; r < 14; r++) for (let c = 0; c < 5; c++) if ((r + c) % 2) ctx.fillRect(tx + c * 52 + (r % 2) * 26, 40 + r * 40, 48, 36);
    const g = ctx.createRadialGradient(tx + 70, FB - 90, 10, tx + 70, FB - 90, 200); g.addColorStop(0, 'rgba(255,214,120,.7)'); g.addColorStop(1, 'rgba(255,214,120,0)'); ctx.fillStyle = g; ctx.fillRect(tx - 140, FB - 300, 420, 400);
    ctx.fillStyle = '#ffd98a'; ctx.beginPath(); ctx.moveTo(tx + 30, FB); ctx.lineTo(tx + 30, FB - 130); ctx.arc(tx + 75, FB - 130, 45, PI, 0); ctx.lineTo(tx + 120, FB); ctx.fill(); }
  ctx.restore();
  ctx.save(); ctx.beginPath(); ctx.rect(a, FB, b - a, H - FB); ctx.clip(); ctx.fillStyle = '#4b4556'; ctx.fillRect(a, FB, b - a, H - FB);
  for (let z = 0.2; z < 1.8; z += 0.2) { ctx.strokeStyle = '#3a3445'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(a, SY(z)); ctx.lineTo(b, SY(z)); ctx.stroke(); }
  for (let x = Math.floor((camX - 400) / 46) * 46; x < camX + 1100; x += 46) for (let r = 0; r < 9; r++) { const xo = x + (r % 2) * 23; ctx.strokeStyle = '#3a3445'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(SX(xo, r * 0.2), SY(r * 0.2)); ctx.lineTo(SX(xo, r * 0.2 + 0.2), SY(r * 0.2 + 0.2)); ctx.stroke(); }
  // finish line
  quad([[SX(FIN, 0), FB], [SX(FIN + 12, 0), FB], [SX(FIN + 12, 1.8), SY(1.8)], [SX(FIN, 1.8), SY(1.8)]], 'rgba(255,217,138,.9)');
  ctx.restore();
}
const BG = { yard: bgYard, hall: bgHall, lib: bgLib, ball: bgBall, corr: bgCorr, roof: bgRoof };
function drawRooms(t) {
  for (const r of ROOMS) { const a = Math.max(0, r.x0 - camX), b = Math.min(W, r.x1 - camX); if (b <= a) continue;
    ctx.save(); ctx.beginPath(); ctx.rect(a, 0, b - a, H); ctx.clip(); BG[r.k](a, b, t); if (r.k === 'yard') yardFloor(a, b); ctx.restore(); }
  // doorways between rooms
  for (const r of ROOMS.slice(1)) { const sx = r.x0 - camX; if (sx < -80 || sx > W + 80) continue;
    ctx.fillStyle = '#16101a'; ctx.fillRect(sx - 22, 0, 44, FB); ctx.fillStyle = '#2b2233'; ctx.fillRect(sx - 30, 0, 8, FB); ctx.fillRect(sx + 22, 0, 8, FB);
    ctx.fillStyle = '#c9963a'; ctx.fillRect(sx - 30, FB - 8, 60, 8); }
}
function yardFloor(a, b) {
  ctx.fillStyle = '#26301f'; ctx.fillRect(a, FB, b - a, H - FB); floorQuad(camX - 300, camX + 1200, 0.18, 0.9, '#3a3328');
  for (let i = 0; i < 60; i++) { const x = Math.floor(camX / 40) * 40 + (i - 10) * 40, z = 1.0 + 0.8 * hash(Math.floor(x / 40) + 3); ctx.strokeStyle = '#1c2517'; ctx.lineWidth = 2; const sx = SX(x, z), sy = SY(z); ctx.beginPath(); ctx.moveTo(sx, sy); ctx.lineTo(sx - 3, sy - 10); ctx.moveTo(sx + 4, sy); ctx.lineTo(sx + 6, sy - 9); ctx.stroke(); }
}
function gate(t) {               // the iron gate at the start, its two halves swing open at GO
  const k = seg(t, GO - 0.1, GO + 0.7, outQ);
  ctx.strokeStyle = '#0d0a12'; ctx.lineCap = 'butt';
  for (const side of [0, 1]) for (let i = 0; i <= 6; i++) { const z0 = side ? 1 - i / 12 : i / 12, z = side ? lerp(z0, 1.02, k * 0.92) : lerp(z0, -0.02, k * 0.92), sx = SX(20, z), sy = SY(z);
    ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(sx, sy); ctx.lineTo(sx, sy - 170); ctx.stroke(); ctx.fillStyle = '#0d0a12'; ctx.beginPath(); ctx.moveTo(sx - 6, sy - 168); ctx.lineTo(sx, sy - 184); ctx.lineTo(sx + 6, sy - 168); ctx.fill(); }
  for (const side of [0, 1]) { const za = side ? 1 : 0, zb = side ? lerp(0.5, 1.02, k * 0.92) : lerp(0.5, -0.02, k * 0.92); for (const hh of [40, 140]) { ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(SX(20, za), SY(za) - hh); ctx.lineTo(SX(20, zb), SY(zb) - hh); ctx.stroke(); } }
  for (const z of [-0.04, 1.04]) { ctx.fillStyle = '#3a3346'; ctx.fillRect(SX(20, z) - 12, SY(z) - 210, 24, 210); ctx.fillStyle = '#4a4258'; ctx.fillRect(SX(20, z) - 16, SY(z) - 222, 32, 14); }
}

// ----------------------------------------------- hazards
function chandelier(sx, y, t, sway, s = 1) {
  ctx.save(); ctx.translate(sx, y); ctx.rotate(sway); ctx.scale(s, s);
  ctx.strokeStyle = '#c9963a'; ctx.lineWidth = 5; ctx.beginPath(); ctx.ellipse(0, 0, 58, 13, 0, 0, 2 * PI); ctx.stroke(); ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(0, -22, 30, 8, 0, 0, 2 * PI); ctx.stroke();
  for (let i = 0; i < 7; i++) { const a = i / 7 * 2 * PI, x = Math.cos(a) * 56, yy = Math.sin(a) * 12; ctx.fillStyle = '#f2ead8'; ctx.fillRect(x - 3, yy - 16, 6, 14); const fl = 0.85 + 0.15 * Math.sin(t * 17 + i); ctx.fillStyle = '#ffb347'; ctx.beginPath(); ctx.ellipse(x, yy - 21, 3, 5 * fl, 0, 0, 2 * PI); ctx.fill(); }
  ctx.restore();
}
function drawChandeliers(t, layer) {
  HZ.forEach((h, j) => { if (h.type !== 'chand') return; const tc = HT[j], z = E[h.who].z ?? 0.5, sx = SX(h.x, z), floorY = SY(z), hang = floorY - 330;
    if (sx < -120 || sx > W + 120) return;
    const tf = tc - 0.45, fall = clamp((t - tf) / 0.45), landed = t >= tc;
    if ((layer === 'back') === (z < 0.5) || layer === 'any') {
      const y = landed ? floorY - 6 : hang + inQ(fall) * 324, sway = t > tc - 1.1 && t < tf ? 0.12 * Math.sin((t - tc) * 30) : 0;
      if (!landed) { ctx.strokeStyle = '#2a2020'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(sx, 130); ctx.lineTo(sx, t < tf ? hang - 24 : 130 + 40 * (1 - fall)); ctx.stroke(); }
      if (landed) { ctx.save(); ctx.translate(sx, y); ctx.scale(1.5, 0.7); chandelier(0, 0, t, 0.04); ctx.restore(); }
      else chandelier(sx, y, t, sway, 1.35);
      if (landed && t < tc + 0.5) { const q = (t - tc) / 0.5; ctx.fillStyle = `rgba(230,210,180,${0.6 * (1 - q)})`; for (let i = 0; i < 9; i++) { const a = i / 9 * PI, r = 20 + 90 * q; blob(sx + Math.cos(a) * r * 1.4, floorY - Math.sin(a) * r * 0.5, 10 * (1 - q)); } } } });
}
function drawShelves(t) {
  HZ.forEach((h, j) => { if (h.type !== 'shelf') return; const tc = HT[j], x0 = h.x, sx = SX(x0, 0) + 5, w = 130, hs = FB - 200;
    if (sx < -200 || sx > W + 50) return;
    const tf = tc - 0.6, k = clamp((t - tf) / 0.6), th = inQ(k) * PI / 2, wob = t > tf - 0.8 && t < tf ? 0.02 * Math.sin(t * 40) : 0;
    const topY = FB - hs * Math.cos(th + wob) + (FF + 60 - FB) * Math.sin(th), shift = -SL * 1.2 * Math.sin(th), grow = 1;
    const A = [sx, FB], B = [sx + w, FB], C = [sx + w * grow + shift, topY], D = [sx + shift - (grow - 1) * w * 0, topY];
    if (topY < FB - 4) { ctx.save(); ctx.beginPath(); ctx.moveTo(A[0], A[1]); ctx.lineTo(B[0], B[1]); ctx.lineTo(C[0], C[1]); ctx.lineTo(D[0], D[1]); ctx.closePath(); ctx.clip();
      ctx.translate(sx, FB); ctx.transform(1, 0, -shift / hs, (FB - topY) / hs, 0, 0); ctx.translate(0, -hs); shelfFace(0, 0, w, hs, x0); ctx.restore(); }
    else { quad([A, B, C, D], '#5a3a22', '#2b1a10', 3); for (let r = 1; r < 4; r++) { const yy = lerp(FB, topY, r / 4), xl = lerp(A[0], D[0], r / 4); ctx.strokeStyle = '#3d2614'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(xl, yy); ctx.lineTo(xl + w, yy); ctx.stroke(); }
      const cols = ['#7a2b2b', '#2f4f6a', '#6a5a2a', '#3d5a35', '#5a3d6a']; for (let i = 0; i < 9; i++) { const bx = sx + w / 2 + (hash(x0 + i) - 0.5) * 300, by = FB + 30 + 220 * hash(x0 + i * 3); ctx.save(); ctx.translate(bx, by); ctx.rotate((hash(i + x0) - 0.5) * 2); ctx.fillStyle = cols[i % 5]; ctx.fillRect(-12, -5, 24, 10); ctx.restore(); } }
    if (t >= tc && t < tc + 0.6) { const q = (t - tc) / 0.6; ctx.fillStyle = `rgba(200,180,150,${0.55 * (1 - q)})`; for (let i = 0; i < 10; i++) blob(sx + w / 2 - 30 + (hash(i + 4) - 0.5) * 220 * (0.5 + q), FB + 60 + 200 * hash(i + 9) - 60 * q, 16 * (1 - q) + 4); } });
}
function ghostShape(x, y, s, t, a = 0.9) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.globalAlpha *= a;
  const g = ctx.createRadialGradient(0, 0, 10, 0, 0, 90); g.addColorStop(0, 'rgba(190,230,255,.35)'); g.addColorStop(1, 'rgba(190,230,255,0)'); ctx.fillStyle = g; ctx.fillRect(-90, -90, 180, 180);
  ctx.fillStyle = 'rgba(236,244,255,.92)'; ctx.beginPath(); ctx.moveTo(-34, 40); ctx.lineTo(-34, -10); ctx.arc(0, -10, 34, PI, 0); ctx.lineTo(34, 40);
  for (let i = 0; i < 4; i++) { const x0 = 34 - i * 17; ctx.quadraticCurveTo(x0 - 8, 52 + 6 * Math.sin(t * 8 + i), x0 - 17, 40); } ctx.closePath(); ctx.fill();
  ctx.fillStyle = '#1a1424'; ctx.beginPath(); ctx.ellipse(-12, -12, 6, 9, 0, 0, 2 * PI); ctx.ellipse(12, -12, 6, 9, 0, 0, 2 * PI); ctx.fill(); ctx.beginPath(); ctx.ellipse(0, 10, 7, 9, 0, 0, 2 * PI); ctx.fill();
  ctx.restore();
}
function drawGhosts(t) {
  HZ.forEach((h, j) => { if (h.type !== 'ghost') return; const tg = HT[j], k = h.who, z = E[k].z;
    // a ghost drifts high in the room, then dives at its target and carries them up
    let gx, gy, s = 1.25;
    const rx = xAt(k, Math.min(t, tg)), rsx = SX(rx, z), rsy = SY(z) - 60;
    const idleX = SX(h.x + 120 + 40 * Math.sin(t * 0.9 + j), 0.2), idleY = 260 + 20 * Math.sin(t * 1.7 + j * 2);
    if (t < tg - 0.9) { gx = idleX; gy = idleY; }
    else if (t < tg) { const q = sm((t - tg + 0.9) / 0.9); gx = lerp(SX(h.x + 120 + 40 * Math.sin((tg - 0.9) * 0.9 + j), 0.2), rsx, q); gy = lerp(260 + 20 * Math.sin((tg - 0.9) * 1.7 + j * 2), rsy - 40, q); }
    else { const q = t - tg; gx = SX(E[k].at, z) + 30 * q; gy = rsy - 40 - (300 * inQ(q / 1.4) + 40 * q); }
    if (gx < -150 || gx > W + 150) return; ghostShape(gx, gy, s, t, t > tg + 1.2 ? clamp(1 - (t - tg - 1.2) / 0.5) : 1); });
}
function drawBoards(t) {
  for (const b of BOARDS) { const victimBoard = HZ.find(h => h.type === 'trap' && h.x === b), open = victimBoard && t >= E[victimBoard.who].out;
    if (SX(b, 0) < -120 || SX(b, 0) > W + 80) continue;
    if (open) { const q = clamp((t - E[victimBoard.who].out) / 0.25); floorQuad(b, b + 70, 0, 1.8, '#07050a'); ctx.save(); ctx.globalAlpha = 1 - q; floorQuad(b, b + 70, 0, 1.8, '#6a4a2a'); ctx.restore(); }
    else { floorQuad(b, b + 70, 0, 1.8, '#5e4128', '#21150a', 2);
      ctx.strokeStyle = '#1a0f07'; ctx.lineWidth = 2.5; for (let i = 0; i < 4; i++) { const z = 0.2 + i * 0.4; ctx.beginPath(); ctx.moveTo(SX(b + 12, z), SY(z)); ctx.lineTo(SX(b + 30, z + 0.12), SY(z + 0.12)); ctx.lineTo(SX(b + 44, z + 0.05), SY(z + 0.05)); ctx.lineTo(SX(b + 58, z + 0.18), SY(z + 0.18)); ctx.stroke(); } } }
}
function drawHands(t, victims) {
  const hand = (x, z, t0, grabbed, dx = 12) => { const q = t - t0; if (q < -0.05 || q > 2.2) return; const sx = SX(x, z) + dx, sy = SY(z);
    const up = grabbed ? (q < 0.15 ? q / 0.15 : q < 0.95 ? 1 : 1 - (q - 0.95) / 0.5) : (q < 0.15 ? q / 0.15 : q < 0.7 ? 1 : 1 - (q - 0.7) / 0.4); if (up <= 0) return;
    ctx.save(); ctx.beginPath(); ctx.rect(sx - 60, 0, 120, sy + 2); ctx.clip(); const len = (grabbed ? 50 : 92) * up;
    ctx.strokeStyle = '#7d9a6a'; ctx.lineCap = 'round'; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(sx, sy + 10); ctx.lineTo(sx - 4, sy - len); ctx.stroke();
    ctx.lineWidth = 5.5; for (let i = -2; i <= 2; i++) { ctx.beginPath(); ctx.moveTo(sx - 4, sy - len); ctx.lineTo(sx - 4 + i * 8, sy - len - 19 + Math.abs(i) * 4); ctx.stroke(); } ctx.restore();
    ctx.fillStyle = '#2a2116'; ctx.beginPath(); ctx.ellipse(sx, sy + 2, 26, 7, 0, 0, 2 * PI); ctx.fill();
    if (q < 0.4) { ctx.fillStyle = `rgba(90,70,50,${0.7 * (1 - q / 0.4)})`; for (let i = 0; i < 6; i++) blob(sx + (i - 2.5) * 10 * (1 + q * 3), sy - 30 * q * hash(i + 2) * 3, 5); } };
  if (victims) HZ.forEach(h => { if (h.type !== 'hand') return; const ev = E[h.who]; const zz = zOf(h.who, ev.grab); hand(ev.at ?? h.x, zz, ev.grab, true, 24); hand(ev.at ?? h.x, zz, ev.grab + 0.12, true, -20); });
  if (!victims) DECOY.forEach((d, i) => hand(d.x, 0.15 + 0.6 * hash(i + 77), DECOYT[i], false));
}

// ----------------------------------------------- overlays
function txt(s, x, y, size, col = '#fff', al = 'center', stroke = 7) { ctx.font = FONT(size); ctx.textAlign = al; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round'; if (stroke) { ctx.lineWidth = stroke; ctx.strokeStyle = '#0a0710'; ctx.strokeText(s, x, y); } ctx.fillStyle = col; ctx.fillText(s, x, y); }
function skull(x, y, r) { ctx.fillStyle = '#fff'; blob(x, y - 2, r); ctx.fillRect(x - r * 0.55, y + r * 0.4, r * 1.1, r * 0.6); ctx.fillStyle = '#0a0710'; blob(x - r * 0.38, y - 2, r * 0.27); blob(x + r * 0.38, y - 2, r * 0.27); ctx.fillRect(x - 1, y + r * 0.35, 2, r * 0.5); }
function hud(t) {
  if (t < GO - 0.2) return; const n = left(t); let bump = 0; for (const k of OUT_ORDER) if (t > OUT_AT[k] && t < OUT_AT[k] + 0.3) bump = 1 - (t - OUT_AT[k]) / 0.3;
  ctx.save(); ctx.fillStyle = 'rgba(10,7,16,.55)'; ctx.beginPath(); roundRect(-20, 52, 200, 86, 16); ctx.fill();
  ctx.translate(22, 96); ctx.scale(1 + 0.25 * bump, 1 + 0.25 * bump); ctx.font = FONT(64); ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.lineWidth = 8; ctx.strokeStyle = '#0a0710'; ctx.lineJoin = 'round';
  const ns = String(n); ctx.strokeText(ns, 0, 0); ctx.fillStyle = '#fff'; ctx.fillText(ns, 0, 0); const w = ctx.measureText(ns).width; ctx.font = FONT(30); ctx.strokeText('LEFT', w + 10, 10); ctx.fillStyle = '#ff3346'; ctx.fillText('LEFT', w + 10, 10); ctx.restore();
  // who just went out
  let row = 0; for (const k of OUT_ORDER.slice().reverse()) { const a = OUT_AT[k]; if (t < a || t > a + 2.6) continue; const kk = seg(t, a, a + 0.2, lin) * (1 - seg(t, a + 2.3, a + 2.6, lin)), y = 166 + row * 46; row++;
    ctx.save(); ctx.globalAlpha = kk; ctx.translate(-40 * (1 - kk), 0); ctx.font = FONT(26); const nm = M[k].full, w1 = ctx.measureText(nm).width, w2 = ctx.measureText(' OUT').width, pw = w1 + w2 + 64;
    ctx.fillStyle = '#120c18'; ctx.beginPath(); roundRect(10, y - 20, pw, 40, 20); ctx.fill(); ctx.strokeStyle = M[k].col; ctx.lineWidth = 3; ctx.stroke(); skull(34, y, 10);
    ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillStyle = M[k].col; ctx.fillText(nm, 52, y + 1); ctx.fillStyle = '#fff'; ctx.fillText(' OUT', 52 + w1, y + 1); ctx.restore(); }
}
function intro(t) {
  if (t > GO + 0.7) return; const k = 1 - seg(t, GO + 0.2, GO + 0.7, lin);
  ctx.save(); ctx.globalAlpha = k; txt('PICK YOUR', W / 2, 150, 54, '#ffffff', 'center', 10); txt('MONTH', W / 2, 212, 70, '#ffcf33', 'center', 11);
  const n = t < 1.6 ? null : t < 2.6 ? '3' : t < 3.6 ? '2' : t < GO ? '1' : 'GO!';
  if (n) { const a = n === 'GO!' ? GO : n === '3' ? 1.6 : n === '2' ? 2.6 : 3.6, s = 1 + 0.45 * (1 - seg(t, a, a + 0.25, outQ)); ctx.translate(W / 2, 330); ctx.scale(s, s); txt(n, 0, 0, 110, n === 'GO!' ? '#7dff8a' : '#ffffff', 'center', 12); }
  ctx.restore();
}
function lightning(t) { for (const t0 of [0.9, 3.95, 33.2]) { const q = t - t0; if (q > 0 && q < 0.35) { ctx.fillStyle = `rgba(220,225,255,${0.55 * (q < 0.06 ? 1 : q < 0.12 ? 0.2 : q < 0.18 ? 0.8 : 1 - (q - 0.18) / 0.17)})`; ctx.fillRect(0, 0, W, H); } } }
function winCard(T) {
  const t0 = T_WIN + 0.35; if (T < t0) return; const k = seg(T, t0, t0 + 0.4, lin);
  ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(10,7,16,.45)'; ctx.fillRect(0, 0, W, 470);
  txt('THE WINNER IS', W / 2, 190, 30, '#ffcf33', 'center', 6); const s = 1 + 0.2 * (1 - seg(T, t0, t0 + 0.4, outQ)); ctx.translate(W / 2, 262); ctx.scale(s, s); txt('JULY', 0, 0, 96, M.jul.col, 'center', 12); ctx.restore();
  if (T > t0 + 0.5) { ctx.save(); ctx.globalAlpha = seg(T, t0 + 0.5, t0 + 0.9, lin); txt('NOVEMBER WAS THIS CLOSE', W / 2, 340, 22, '#e8e0f0', 'center', 5); ctx.restore(); }
  if (T >= FREEZE) { const q = seg(T, FREEZE, FREEZE + 0.4, lin), b = 4 * Math.sin(T * 6); ctx.save(); ctx.globalAlpha = q;
    ctx.fillStyle = 'rgba(14,10,20,.92)'; ctx.beginPath(); roundRect(40, 380, W - 80, 170, 18); ctx.fill(); ctx.strokeStyle = '#ffcf33'; ctx.lineWidth = 3; ctx.stroke();
    txt('WHAT MONTH ARE YOU?', W / 2, 430, 34, '#fff', 'center', 0); txt('COMMENT BELOW', W / 2, 490 + b, 30, '#ffcf33', 'center', 0);
    ctx.fillStyle = '#ffcf33'; ctx.beginPath(); ctx.moveTo(W / 2 - 12, 516 + b); ctx.lineTo(W / 2 + 12, 516 + b); ctx.lineTo(W / 2, 532 + b); ctx.fill(); ctx.restore(); }
}

// ======================================================= one frame
function frame(T) {
  const t = Math.min(T, FREEZE);
  ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.fillStyle = '#0a0710'; ctx.fillRect(0, 0, W, H);
  camX = camAt(t);
  let shk = 0; HZ.forEach((h, j) => { if ((h.type === 'chand' || h.type === 'shelf') && t > HT[j] && t < HT[j] + 0.35) shk += 6 * (1 - (t - HT[j]) / 0.35); });
  ctx.save(); ctx.translate(shk * Math.sin(t * 91), shk * Math.cos(t * 77));
  drawRooms(t); graves(t); drawBoards(t); if (t < GO + 1.5) gate(t);
  drawShelves(t); drawChandeliers(t, 'back');
  const R = ORDER.map(k => runnerState(k, t)).sort((a, b) => a.z - b.z);
  drawHands(t, false);
  for (const r of R) drawRunner(r, t);
  drawHands(t, true);
  drawChandeliers(t, 'front');
  for (const k of OUT_ORDER) if (t > OUT_AT[k] + 0.2 && E[k].how !== 'ghost') { const sx = SX(E[k].at, E[k].z); if (sx > -40 && sx < W + 40) tagAt(sx, SY(E[k].z) - 12, k, true); }
  drawGhosts(t);
  // vignette
  const g = ctx.createRadialGradient(W / 2, H * 0.55, 200, W / 2, H * 0.55, 640); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.55)'); ctx.fillStyle = g; ctx.fillRect(-20, -20, W + 40, H + 40);
  ctx.restore();
  lightning(t); hud(t); intro(t); winCard(T);
}
