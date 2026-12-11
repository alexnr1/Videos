// ======================================================= BIRTHDAY BATTLE: THE FACILITY (original)
// Twelve birthday months run single file through a test facility built over a bottomless drop.
// Stage 1 the floor collapses behind them, 2 laser gates, 3 crushers, 4 the gap, 5 the last door. Then a duel to the exit.
const TEND = 64, DT = 1 / 120, NS = Math.ceil(TEND / DT);
const D = [0.58, -0.815], PV = [0.815, 0.58], CEN = [228, 640], ZM = 0.86, TWH = 80, GAP = 72, SCF = 0.55, RUNV = 140;
const M = {
  jan: { col: '#5ec8ff', dk: '#2f8fc4', full: 'JANUARY' }, feb: { col: '#ff6fb1', dk: '#c44683', full: 'FEBRUARY' },
  mar: { col: '#5fd35a', dk: '#38953a', full: 'MARCH' }, apr: { col: '#2fd0c2', dk: '#1d8f86', full: 'APRIL' },
  may: { col: '#b993ff', dk: '#7b5bc9', full: 'MAY' }, jun: { col: '#ffd23f', dk: '#c09a10', full: 'JUNE' },
  jul: { col: '#ff4f45', dk: '#b8312b', full: 'JULY' }, aug: { col: '#ff9b2f', dk: '#c26a12', full: 'AUGUST' },
  sep: { col: '#4f7dff', dk: '#2e50bf', full: 'SEPTEMBER' }, oct: { col: '#c46bff', dk: '#8a3fc4', full: 'OCTOBER' },
  nov: { col: '#d2875a', dk: '#955532', full: 'NOVEMBER' }, dec: { col: '#e9eef7', dk: '#9aa6b8', full: 'DECEMBER' },
};
const ORDER = Object.keys(M); ORDER.forEach(k => M[k].name = k.toUpperCase());
const LINEUP = ['may', 'sep', 'jun', 'jan', 'jul', 'nov', 'oct', 'aug', 'mar', 'apr', 'dec', 'feb'];
LINEUP.forEach((k, i) => { M[k].s0 = -i * GAP; M[k].lane = i % 2 ? 11 : -11; });
const blob = (x, y, r) => { ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * PI); ctx.fill(); };

// ----------------------------------------------- the course
const GO = 4.5, CL_END = 192, cfront = t => t < 5.2 ? -1e9 : Math.min(CL_END, -820 + 135 * (t - 5.2));
const CPS = [700, 1400, 2100, 2800]; let OPEN = [1e9, 1e9, 1e9, 1e9], SEPV = 152;
const LAS = [{ s: 900, ph: 0.3 }], LP = 3.0, LOFF = 2.1, SPRINT = 175, QGAP = 50;
const lOn = (g, t) => ((t + g.ph) % LP) >= LOFF, lRem = (g, t) => LOFF - ((t + g.ph) % LP);
const CRU = [{ s: 1600, ph: 0.2 }], CP = 2.4;
const cU = (c, t) => (t + c.ph) % CP;
const cH = (c, t) => { const u = cU(c, t); return u < 1.3 ? 150 : u < 1.42 ? 150 * (1 - inQ((u - 1.3) / 0.12)) : u < 1.95 ? 0 : 150 * sm((u - 1.95) / 0.45); };
const cTTS = (c, t) => { const u = cU(c, t); return u < 1.3 ? 1.3 - u : CP - u + 1.3; };
const G0 = 2304, G1 = 2432, DS = 3136, FS = DS + 900;
const RUSH = { jun: ['L', 0], oct: ['L', 0], jan: ['C', 0], aug: ['C', 0] };
let DOOR = { c0: 1e9, c1: 1e9, drop: 1e9 };
const doorH = t => t < DOOR.c0 ? 150 : t > DOOR.c1 ? 0 : 150 * (1 - sm((t - DOOR.c0) / (DOOR.c1 - DOOR.c0)));

// ----------------------------------------------- the race, simulated once at load
let S = {}, E = {};
function simulate() {
  const st = {}; S = {}; E = {};
  for (const k of LINEUP) { S[k] = new Float32Array(NS + 1); st[k] = { s: M[k].s0, v: 0, gp: GAP }; E[k] = {}; }
  for (let i = 0; i <= NS; i++) {
    const t = i * DT, alive = LINEUP.filter(k => E[k].out === undefined).sort((a, b) => st[b].s - st[a].s);
    let aheadS = null, aheadV = 0;
    for (const k of alive) {
      const R = st[k], ev = E[k], free = ((k === 'sep' || k === 'may') && ev.door0 !== undefined);
      let v = t < GO ? 0 : RUNV * Math.min(1, (t - GO) / 0.5) * (aheadS !== null ? 1.08 : 1);
      if (k === 'dec' && t >= 8.0) { v = 0; ev.stumble = 8.0; }
      if (k === 'feb' && E.dec.stumble !== undefined && E.dec.out === undefined && R.s >= st.dec.s - 56 && ev.trip === undefined) ev.trip = t;
      if (k === 'feb' && ev.trip !== undefined) v = 0;
      if (k === 'sep' && E.may.door0 !== undefined) v = SEPV;
      if (k === 'may' && ev.door0 !== undefined) v = RUNV;
      if (R.s > FS) v *= Math.max(0, 1 - (R.s - FS) / 140);
      const zone = [...LAS.map(g => [g.s - 120, g.s + 40]), ...CRU.map(c => [c.s - 120, c.s + 50])].some(([a, b]) => R.s > a && R.s < b);
      if (zone && t > GO) v = Math.max(v, SPRINT);
      const tg = aheadV < 40 ? QGAP : GAP; R.gp = tg < R.gp ? tg : Math.min(tg, R.gp + 45 * DT);
      let ns = R.s + v * DT;
      if (aheadS !== null && !free && !(k === 'feb' && E.dec.stumble !== undefined)) ns = Math.min(ns, aheadS - R.gp);
      // checkpoints: hold until the stage opens
      CPS.forEach((c, j) => { const stop = c - 20; if (R.s <= stop + 0.01 && ns > stop && t < OPEN[j]) ns = stop; });
      if (t > GO) for (const o of OPEN) if (t > o && t < o + 0.4 && R.v < 30) ns = Math.min(ns, R.s + v * DT * (0.3 + (t - o) / 0.4 * 0.7));
      // laser gates: wait at the line unless it's safe (or you rush it)
      LAS.forEach((g, j) => { const stop = g.s - 34; if (R.s <= stop + 0.01 && ns > stop) {
        const off = !lOn(g, t), rem = lRem(g, t), rush = RUSH[k] && RUSH[k][0] === 'L' && RUSH[k][1] === j;
        const go = rush ? off && rem > 0.1 && rem < 0.26 : off && rem >= 0.45; if (!go) { ns = stop; if (ev['w' + j] === undefined) ev['w' + j] = t; } } });
      CRU.forEach((c, j) => { const stop = c.s - 38; if (R.s <= stop + 0.01 && ns > stop) {
        const u = cU(c, t), tts = cTTS(c, t), rush = RUSH[k] && RUSH[k][0] === 'C' && RUSH[k][1] === j;
        const go = rush ? u < 1.3 && tts > 0.08 && tts < 0.2 : u < 1.3 && tts >= 0.6; if (!go) { ns = stop; if (ev['cw' + j] === undefined) ev['cw' + j] = t; } } });
      // the gap: nobody takes off until the landing is clear
      if (R.s <= G0 - 22 + 0.01 && ns > G0 - 22 && aheadS !== null && aheadS - GAP < G1 + 10 && k !== 'nov') ns = G0 - 22;
      if (k === 'nov' && R.s <= G0 - 22 + 0.01 && ns > G0 - 22) { if (ev.wait === undefined) ev.wait = t; if (t < ev.wait + 1.0) ns = G0 - 22; else if (ev.jump === undefined) ev.jump = t; }
      if (k === 'mar' && R.s <= G0 - 22 + 0.01 && ns > G0 - 22 && ev.jump === undefined) ev.jump = t;
      if (k === 'mar' && ev.jump !== undefined && ns >= G1) { ns = G1; if (ev.teeter === undefined) ev.teeter = t; }
      // the last door
      if (R.s <= DS - 26 + 0.01 && ns > DS - 26 && doorH(t) < 75 && k !== 'may' && k !== 'sep') { ns = DS - 26; if (ev.door === undefined) ev.door = t; }
      if (R.s < DS && ns >= DS && ev.door0 === undefined) ev.door0 = t;
      ns = Math.max(R.s, ns); R.v = (ns - R.s) / DT; R.s = ns;
      // hazards
      const out = how => { if (ev.out === undefined) { ev.out = t; ev.how = how; ev.at = R.s; } };
      if (R.s < cfront(t) + 4) out('collapse');
      LAS.forEach(g => { if (lOn(g, t) && Math.abs(R.s - g.s) < 14) out('zap'); });
      CRU.forEach(c => { if (cH(c, t) < 50 && Math.abs(R.s - c.s) < 30) out('crush'); });
      if (k === 'nov' && ev.jump !== undefined && R.s >= G0 - 22 + 96) out('gap');
      if (k === 'mar' && ev.teeter !== undefined && t >= ev.teeter + 0.75) out('gap');
      if (ev.door !== undefined && t >= DOOR.drop) out('drop');
      if (E[k].out === undefined) { aheadS = R.s; aheadV = R.v; }
    }
    for (const k of LINEUP) S[k][i] = st[k].s;
  }
}
function settle(c) {                    // when everyone still in has queued at a checkpoint
  const lead = Math.min(...LINEUP.map(k => { for (let i = 0; i <= NS; i++) if (S[k][i] >= c - 21) return i; return 1e9; }));
  for (let i = lead + 1; i <= NS; i++) { const t = i * DT; if (LINEUP.every(k => (E[k].out !== undefined && E[k].out < t - 0.3) || (Math.abs(S[k][i] - S[k][i - 1]) < 1e-4 && !(E[k].out < t + 2)))) return t; }
  return lead * DT;
}
simulate();
for (let j = 0; j < CPS.length; j++) { OPEN[j] = settle(CPS[j]) + 1.5; simulate(); }
{ const tc = E.sep.door0; DOOR = { c0: tc + 0.25 - 2.4, c1: tc + 0.25, drop: 1e9 }; simulate();
  DOOR.drop = Math.max(E.jul.door || 0, E.apr.door || 0) + 1.0; simulate();
  const fin = k => { for (let i = 0; i <= NS; i++) if (S[k][i] >= FS) return i * DT; return 1e9; };
  let lo = RUNV, hi = RUNV + 40; for (let it = 0; it < 10; it++) { SEPV = (lo + hi) / 2; simulate(); if (fin('may') - fin('sep') > 0.16) hi = SEPV; else lo = SEPV; }
  SEPV = hi; simulate(); }
const sAt = (k, t) => { const f = clamp(t, 0, TEND) / DT, i = Math.floor(f), r = f - i; return lerp(S[k][i], S[k][Math.min(NS, i + 1)], r); };
const vAt = (k, t) => (sAt(k, t + 0.03) - sAt(k, t - 0.03)) / 0.06;
const OUT_ORDER = ORDER.filter(k => E[k].out !== undefined).sort((a, b) => E[a].out - E[b].out);
const OUT_AT = {}; for (const k of OUT_ORDER) OUT_AT[k] = E[k].out;
const left = t => 12 - OUT_ORDER.filter(k => t > OUT_AT[k] + 0.1).length;
const crossT = (k, s, from = 0) => { for (let t = from; t < TEND; t += 1 / 60) if (sAt(k, t) >= s) return t; return null; };
const T_WIN = crossT('sep', FS), T_2ND = crossT('may', FS);
FREEZE = T_WIN + 2.8; END = FREEZE + 4.2;
const leadT = s => Math.min(...LINEUP.map(k => crossT(k, s) ?? 1e9));
const STAGES = [['STAGE 1', 'THE FLOOR COLLAPSES', 4.6], ['STAGE 2', 'LASER GATE', OPEN[0] - 1.7], ['STAGE 3', 'THE CRUSHER', OPEN[1] - 1.7],
  ['STAGE 4', 'THE GAP', OPEN[2] - 1.7], ['STAGE 5', 'THE LAST DOOR', OPEN[3] - 1.7], ['FINAL', 'FIRST TO THE EXIT', E.sep.door0 + 0.3]];

// ----------------------------------------------- camera and projection
let camS = 0;
const proj = (s, l, h = 0) => [CEN[0] + ZM * ((s - camS) * D[0] + l * PV[0]), CEN[1] + ZM * ((s - camS) * D[1] + l * PV[1] - h)];
function camAt(t) {
  let acc = 0, n = 0;
  for (let j = 0; j < 8; j++) { const ts = t - j * 0.12, al = LINEUP.filter(k => E[k].out === undefined || ts < E[k].out + 0.4); if (!al.length) continue; const ss = al.map(k => sAt(k, ts)); const lo = Math.min(...ss), hi = Math.max(...ss); acc += Math.max(hi - 620, Math.min((lo + hi) / 2, lo + 290)); n++; }
  let c = acc / n; if (t > E.sep.door0) c = lerp(c, (sAt('sep', t) + sAt('may', t)) / 2, seg(t, E.sep.door0, E.sep.door0 + 1.5));
  if (t > OPEN[3] - 1.5 && t < DOOR.c1 + 1.2) c = lerp(c, Math.max(c, DS - 330), seg(t, OPEN[3] - 1.5, OPEN[3] + 0.5) * (1 - seg(t, DOOR.c1, DOOR.c1 + 1.2)));
  c = Math.min(c, FS + 40); if (t > T_WIN - 1) c = lerp(c, sAt('sep', T_WIN + 1.2) + 290, seg(t, T_WIN - 1, T_WIN + 1.2)); return c;
}

// ----------------------------------------------- poses (built at x = 0, feet on G, drawn at their spot)
const IDLE = k => standPose(0, 1, { face: 'neutral' });
function poseOf(k, t) {
  const ev = E[k], s = sAt(k, t), v = vAt(k, t);
  let p, h = 0, l = M[k].lane, spin = 0, alpha = 1, sc = 1, lay = 'run', zap = null;
  if (k === 'sep' && ev.door0 !== undefined) l = lerp(l, 46, seg(t, ev.door0 + 0.6, ev.door0 + 1.4));
  const run = (face, o = {}) => { const d = s + 5000; const q = gaitPose(-d, d, 1, Object.assign({ S: 30, lift: 16, swing: 32, lean: 0.24, crouch: 8, bob: 4 }, o)); q.face = face; return q; };
  if (v > 10) p = run(t > 46 ? 'strain' : 'focus'); else p = standPose(0, 1, { face: 'neutral' });
  // jumps over the gap
  const arc = (s0, L, H) => { const u = (s - s0) / L; return u > 0 && u < 1 ? H * Math.sin(PI * u) : 0; };
  if (!(k === 'nov' || k === 'mar')) h = arc(G0 - 10, 180, 62);
  if (k === 'nov' && ev.jump !== undefined) h = arc(G0 - 22, 110, 40);
  if (k === 'mar' && ev.jump !== undefined && ev.teeter === undefined) h = arc(G0 - 22, 162, 56);
  if (h > 0.5) { p = standPose(0, 1, { crouch: 22, face: 'shock' }); p.feet = [[-6, G - 12], [16, G - 6]]; p.hands = [Hrel(p, -26, -30), Hrel(p, 26, -36)]; }
  // waiting at a hazard
  if (v <= 10 && t > GO) { p = standPose(0, 1, { face: 'fear', crouch: 4 }); p.hands = [Hrel(p, 6, 40), Hrel(p, 12, 38)]; }
  if (k === 'feb' && ev.trip !== undefined && t >= ev.trip) { const q = t - ev.trip; p = standPose(0, 1, { crouch: 8, face: 'shock' }); spin = 1.5 * Math.min(1, q / 0.3); p.hands = [Hrel(p, 30, -44), Hrel(p, 34, -40)]; }
  if (k === 'dec' && t >= 8.0 && t < 10.2) { const q = t - 8.0; p = standPose(0, 1, { crouch: 8, face: 'shock' }); spin = q < 0.35 ? 1.45 * q / 0.35 : q < 0.7 ? 1.45 : 1.45 * (1 - 0.8 * sm((q - 0.7) / 0.6)); p.hands = [Hrel(p, 30, -44), Hrel(p, 34, -40)]; }
  if (k === 'nov' && ev.wait !== undefined && t >= ev.wait && t < (ev.jump ?? 1e9)) { p = standPose(0, 1, { face: 'fear', crouch: 10, lean: -0.15 }); p.hands = [Hrel(p, -20, 20), Hrel(p, -14, 24)]; }
  if (k === 'mar' && ev.teeter !== undefined && t >= ev.teeter) { const q = t - ev.teeter; p = standPose(0, 1, { face: 'shock' }); spin = -0.35 * Math.sin(q * 14) * Math.min(1, q * 3) - 0.6 * seg(q, 0.5, 0.75); p.hands = [Hrel(p, -36, -20 + 16 * Math.sin(q * 22)), Hrel(p, 36, -24 - 16 * Math.sin(q * 22))]; }
  // the door: slide under it, or get shut out
  if ((k === 'may' || k === 'sep') && Math.abs(s - DS) < 40 && doorH(t) < 120) { p = standPose(0, 1, { crouch: 40, lean: -0.5, face: 'strain' }); p.feet = [[30, G - 6], [44, G - 4]]; p.hands = [Hrel(p, -30, 30), Hrel(p, -20, 34)]; }
  if (ev.door !== undefined && t >= ev.door) { const q = t - ev.door; p = standPose(0, 1, { face: q < 0.4 ? 'shock' : 'angry' }); const hit = Math.abs(Math.sin(q * 9)); p.hands = [Hrel(p, 30 + 6 * hit, -10), Hrel(p, 34 - 6 * hit, -14)]; }
  // past the line
  if (t > T_WIN + 0.05 && k === 'sep') { const q = t - T_WIN; p = v > 30 ? run('laugh') : standPose(0, 1, { face: 'laugh' }); p.hands = [Hrel(p, -26, -56), Hrel(p, 26, -60)]; if (v <= 30) h = 18 * Math.abs(Math.sin(q * 6)); }
  if (T_2ND && t > T_2ND + 0.4 && k === 'may' && v < 30) { p = standPose(0, 1, { face: 'frown', crouch: 18, lean: 0.4 }); p.hands = [Hrel(p, 16, 52), Hrel(p, 22, 50)]; }
  // out
  if (ev.out !== undefined && t >= ev.out) { const q = t - ev.out;
    if (ev.how === 'zap') { zap = q; lay = 'zap'; p = standPose(0, 1, { face: 'shock' }); p.hands = [Hrel(p, -30, -40), Hrel(p, 30, -44)]; }
    else if (ev.how === 'crush') { lay = 'edge'; p = standPose(0, 1, { face: 'shock', crouch: 20 }); p.hands = [Hrel(p, -30, -40), Hrel(p, 30, -44)]; l = M[k].lane + 150 * outQ(Math.min(1, q / 0.45)); h = q < 0.45 ? 30 * Math.sin(PI * q / 0.45) : -900 * (q - 0.45) * (q - 0.45); spin = q * 3; }
    else { lay = 'fall'; p = standPose(0, 1, { face: 'shock', crouch: 16 }); p.hands = [Hrel(p, -30, -46), Hrel(p, 30, -50)]; h = (ev.how === 'gap' ? Math.min(0, h) : 0) - 520 * q * q - (ev.how === 'drop' ? 0 : 0); spin = (ev.how === 'gap' ? -1 : 1) * q * 1.6; }
    alpha = lay === 'zap' ? 1 : clamp(1 - (q - 0.5) / 0.9); sc = 1 - 0.45 * clamp(q / 1.4); }
  return { k, s, l, h, p: solve(p), spin, alpha, sc, lay, zap };
}

// ----------------------------------------------- drawing
const FONT = (s, w = 900) => `${w} ${s}px "Inter Display", Inter, "DejaVu Sans", sans-serif`;
function quad(a, b, c, d, fill, stroke, lw = 2) { ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.lineTo(c[0], c[1]); ctx.lineTo(d[0], d[1]); ctx.closePath(); if (fill) { ctx.fillStyle = fill; ctx.fill(); } if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.stroke(); } }
const TILE = 64;
function tileDrop(s0, t) {                       // how far a floor tile has fallen
  let ft = null; if (s0 + TILE <= CL_END + 1 && s0 + TILE > -1400) { const tf = Math.max(5.2, 5.2 + (s0 + TILE + 820) / 135); if (t > tf) ft = tf; }
  if (s0 >= DS - 4 * TILE && s0 < DS && t > DOOR.drop - 0.05) ft = DOOR.drop - 0.05 + (DS - s0) / TILE * 0.06;
  return ft === null || t < ft ? 0 : 1500 * (t - ft) * (t - ft);
}
function drawBackWall(t, s0, s1) {
  const A = proj(s0, -TWH - 6, 0), B = proj(s1, -TWH - 6, 0), Bt = proj(s1, -TWH - 6, 330), At = proj(s0, -TWH - 6, 330);
  quad(A, B, Bt, At, '#1a2133');
  for (let s = Math.floor(s0 / 128) * 128; s < s1; s += 128) { const a = proj(s, -TWH - 6, 0), b = proj(s, -TWH - 6, 330); ctx.strokeStyle = '#263049'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke();
    const p1 = proj(s + 20, -TWH - 6, 120), p2 = proj(s + 108, -TWH - 6, 120), p3 = proj(s + 108, -TWH - 6, 200), p4 = proj(s + 20, -TWH - 6, 200); quad(p1, p2, p3, p4, '#202a40', '#2c3854', 2); }
  // light strip and warning lights
  const l1 = proj(s0, -TWH - 6, 262), l2 = proj(s1, -TWH - 6, 262); ctx.strokeStyle = 'rgba(80,220,255,.18)'; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(l1[0], l1[1]); ctx.lineTo(l2[0], l2[1]); ctx.stroke(); ctx.strokeStyle = '#59e3ff'; ctx.lineWidth = 3; ctx.stroke();
  for (const hz of [...LAS.map(g => g.s), ...CRU.map(c => c.s), DS]) if (hz > s0 && hz < s1) { const p = proj(hz, -TWH - 6, 290), on = Math.sin(t * 6) > 0; ctx.fillStyle = on ? '#ff3b30' : '#5a1a1a'; blob(p[0], p[1], 7); if (on) { ctx.fillStyle = 'rgba(255,59,48,.25)'; blob(p[0], p[1], 18); } }
}
function drawTile(s0, t) {
  const s1 = s0 + TILE; if (s1 > G0 && s0 < G1) return; let dz = tileDrop(s0, t); if (dz > 700) return;
  if (dz === 0 && tileDrop(s0, t + 0.35) > 0) dz = -1.6 * Math.sin(t * 90 + s0);
  ctx.save(); ctx.globalAlpha = clamp(1 - dz / 380);
  const a = proj(s0, -TWH, -dz), b = proj(s1, -TWH, -dz), c = proj(s1, TWH, -dz), d = proj(s0, TWH, -dz);
  const k = Math.floor(s0 / TILE); quad(a, b, c, d, k % 2 ? '#3b4560' : '#36405a', '#4d5a7a', 1.5);
  const m1 = proj(s0, 0, -dz), m2 = proj(s1, 0, -dz); ctx.strokeStyle = 'rgba(120,140,180,.25)'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(m1[0], m1[1]); ctx.lineTo(m2[0], m2[1]); ctx.stroke();
  quad(d, c, proj(s1, TWH, -dz - 22), proj(s0, TWH, -dz - 22), '#222a3d');
  const nearMissing = tileDrop(s0 - TILE, t) > 0 || (s0 === G1) || (s0 - TILE < G1 && s0 - TILE + TILE > G0 && s0 > G0);
  if (nearMissing || dz > 0) quad(a, d, proj(s0, TWH, -dz - 22), proj(s0, -TWH, -dz - 22), '#2a3349');
  const e1 = proj(s0, TWH, -dz), e2 = proj(s1, TWH, -dz); ctx.strokeStyle = 'rgba(89,227,255,.85)'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(e1[0], e1[1]); ctx.lineTo(e2[0], e2[1]); ctx.stroke();
  if (s0 <= FS && s1 > FS) { const f1 = proj(FS, -TWH, -dz), f2 = proj(FS, TWH, -dz); ctx.strokeStyle = '#fff'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(f1[0], f1[1]); ctx.lineTo(f2[0], f2[1]); ctx.stroke(); }
  if (s0 <= 0 && s1 > 0 && t < GO + 2) { const f1 = proj(0, -TWH, -dz), f2 = proj(0, TWH, -dz); ctx.strokeStyle = 'rgba(255,255,255,.7)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(f1[0], f1[1]); ctx.lineTo(f2[0], f2[1]); ctx.stroke(); }
  ctx.restore();
}
function drawCheck(j, t, part) {
  const s = CPS[j], w = TWH + 8, o = OPEN[j], open = t >= o, k = open ? clamp(1 - (t - o) / 0.35) : 1, Hh = 120;
  if (part === 'back' || part === 'front') { const l = part === 'back' ? -w : w, a = proj(s, l, 0), b = proj(s, l, Hh); ctx.strokeStyle = '#59627d'; ctx.lineWidth = 9 * ZM; ctx.lineCap = 'butt'; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke();
    if (part === 'front') { quad(proj(s, -w - 6, Hh), proj(s, w + 6, Hh), proj(s, w + 6, Hh + 16), proj(s, -w - 6, Hh + 16), '#3e465d', '#1c2232', 2);
      const lit = open && t < o + 3 ? '#50ffa0' : '#ff3b30', blink = !open && t > o - 1.6 && ((o - t) % 0.6) < 0.3;
      for (const l of [-40, 0, 40]) { const q = proj(s, l, Hh + 8); ctx.fillStyle = blink ? '#5a1a1a' : lit; blob(q[0], q[1], 4.5); } } return; }
  if (k <= 0) return;                            // the energy barrier
  ctx.save(); ctx.globalAlpha = k * (0.75 + 0.1 * Math.sin(t * 9));
  quad(proj(s, -w, 0), proj(s, w, 0), proj(s, w, Hh), proj(s, -w, Hh), 'rgba(255,176,32,.16)', 'rgba(255,190,60,.75)', 2);
  for (let h = 12; h < Hh; h += 14) { const a = proj(s, -w, h), b = proj(s, w, h); ctx.strokeStyle = 'rgba(255,200,90,.35)'; ctx.lineWidth = 1.2; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke(); }
  ctx.restore();
}
function drawExit(t) {
  const a = proj(FS + 20, -60), b = proj(FS + 140, -60), c = proj(FS + 140, 60), d = proj(FS + 20, 60);
  ctx.save(); ctx.globalAlpha = 0.5 + 0.3 * Math.sin(t * 4); quad(a, b, c, d, 'rgba(80,255,160,.35)', '#50ffa0', 3); ctx.restore();
  const m = proj(FS + 80, 0, 0); ctx.font = FONT(26); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#c9ffe2'; ctx.fillText('EXIT', m[0], m[1] - 2);
}
function drawLaser(g, t, part) {
  const on = lOn(g, t), cols = on ? '#ff2d2d' : '#4a1c22';
  for (const l of part === 'back' ? [-TWH - 4] : [TWH + 4]) { const a = proj(g.s, l, 0), b = proj(g.s, l, 86); ctx.strokeStyle = '#59627d'; ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke();
    for (const hh of [20, 44, 68]) { const q = proj(g.s, l, hh); ctx.fillStyle = cols; blob(q[0], q[1], 4.5); } }
  if (part === 'beams' && on) { const fl = 0.85 + 0.15 * Math.sin(t * 60);
    for (const hh of [20, 44, 68]) { const a = proj(g.s, -TWH - 4, hh), b = proj(g.s, TWH + 4, hh); ctx.lineCap = 'round'; ctx.strokeStyle = `rgba(255,40,40,${0.25 * fl})`; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke(); ctx.strokeStyle = `rgba(255,170,170,${fl})`; ctx.lineWidth = 2.5; ctx.stroke(); } }
  if (part === 'beams' && !on) { const r = lRem(g, t); if (r < 0.5) { for (const hh of [20, 44, 68]) { const a = proj(g.s, -TWH - 4, hh), b = proj(g.s, TWH + 4, hh); ctx.strokeStyle = `rgba(255,60,60,${0.5 * Math.abs(Math.sin(t * 40))})`; ctx.lineWidth = 1.5; ctx.setLineDash([6, 8]); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke(); ctx.setLineDash([]); } } }
}
function drawCrusher(c, t) {
  const h = cH(c, t), d0 = c.s - 30, d1 = c.s + 30, w = TWH + 6, top = h + 70;
  // shadow grows as it falls
  ctx.save(); ctx.globalAlpha = 0.25 + 0.5 * (1 - h / 150); quad(proj(d0, -w, 0), proj(d1, -w, 0), proj(d1, w, 0), proj(d0, w, 0), '#05070c'); ctx.restore();
  // the piston and the block
  const pt = proj(c.s, 0, top), pt2 = proj(c.s, 0, 420); ctx.strokeStyle = '#59627d'; ctx.lineWidth = 16; ctx.beginPath(); ctx.moveTo(pt[0], pt[1]); ctx.lineTo(pt2[0], pt2[1]); ctx.stroke();
  quad(proj(d0, -w, top), proj(d1, -w, top), proj(d1, w, top), proj(d0, w, top), '#4b546d', '#1c2232', 2);
  quad(proj(d0, w, h), proj(d1, w, h), proj(d1, w, top), proj(d0, w, top), '#363d52', '#1c2232', 2);
  quad(proj(d0, -w, h), proj(d0, w, h), proj(d0, w, top), proj(d0, -w, top), '#2c3245', '#1c2232', 2);
  ctx.save(); ctx.beginPath(); const q1 = proj(d0, -w, h), q2 = proj(d0, w, h), q3 = proj(d0, w, h + 16), q4 = proj(d0, -w, h + 16); ctx.moveTo(q1[0], q1[1]); ctx.lineTo(q2[0], q2[1]); ctx.lineTo(q3[0], q3[1]); ctx.lineTo(q4[0], q4[1]); ctx.closePath(); ctx.clip();
  ctx.fillStyle = '#ffcf33'; ctx.fill(); ctx.fillStyle = '#1b1b1b'; for (let i = -2; i < 14; i++) { const a = proj(d0, -w + i * 14, h), b = proj(d0, -w + i * 14 + 7, h); ctx.beginPath(); ctx.moveTo(a[0], a[1] + 16); ctx.lineTo(a[0] + 8, a[1] - 4); ctx.lineTo(b[0] + 8, b[1] - 4); ctx.lineTo(b[0], b[1] + 16); ctx.fill(); } ctx.restore();
}
function drawDoor(t, part) {
  const w = TWH + 10, H = 190, hd = doorH(t);
  if (part === 'frame') { for (const l of [-w, w]) { const a = proj(DS, l, 0), b = proj(DS, l, H); ctx.strokeStyle = '#4b546d'; ctx.lineWidth = 16; ctx.lineCap = 'butt'; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke(); }
    quad(proj(DS, -w - 8, H), proj(DS, w + 8, H), proj(DS, w + 8, H + 26), proj(DS, -w - 8, H + 26), '#4b546d', '#1c2232', 2);
    const m = proj(DS, 0, H + 13); ctx.font = FONT(14); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = hd < 150 && hd > 0 ? (Math.sin(t * 14) > 0 ? '#ff3b30' : '#ffb3ad') : '#9fb0d0'; ctx.fillText(hd > 0 && hd < 150 ? 'CLOSING' : hd <= 0 ? 'SEALED' : 'EXIT DOOR', m[0], m[1]); return; }
  quad(proj(DS, -w, hd), proj(DS, w, hd), proj(DS, w, H), proj(DS, -w, H), '#59627d', '#1c2232', 2.5);
  for (const hh of [hd + 24, hd + 60]) if (hh < H) { const a = proj(DS, -w, hh), b = proj(DS, w, hh); ctx.strokeStyle = '#3e465d'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke(); }
  ctx.save(); const a = proj(DS, -w, hd), b = proj(DS, w, hd), c = proj(DS, w, hd + 14), d = proj(DS, -w, hd + 14); quad(a, b, c, d, '#ffcf33'); ctx.restore();
}
function drawRunner(R, t) {
  const c = M[R.k], f = proj(R.s, R.l, R.h); if (R.alpha <= 0.01) return;
  if (R.lay === 'zap' && R.zap > 0.12) {           // breaks into light
    const q = R.zap; if (q > 1.4) return; ctx.save(); ctx.globalAlpha = 1 - q / 1.4;
    for (let i = 0; i < 26; i++) { const a = hash(i + 3) * 2 * PI, r = 10 + 70 * q * hash(i + 7), x = f[0] + Math.cos(a) * r * 0.7, y = f[1] - 60 * SCF / 0.55 + Math.sin(a) * r - 40 * q; ctx.fillStyle = i % 3 ? c.col : '#fff'; ctx.fillRect(x - 3, y - 3, 6, 6); } ctx.restore(); return; }
  ctx.save(); ctx.globalAlpha = R.alpha;
  if (R.lay === 'run' && R.h < 40) { ctx.fillStyle = 'rgba(0,0,0,.35)'; const g = proj(R.s, R.l, 0); ctx.beginPath(); ctx.ellipse(g[0], g[1], 16, 5, -0.6, 0, 2 * PI); ctx.fill(); }
  ctx.translate(f[0], f[1]); ctx.scale(SCF * ZM * R.sc, SCF * ZM * R.sc); ctx.translate(0, -G);
  if (R.spin) { const p = R.p; ctx.translate(p.x, p.y); ctx.rotate(R.spin); ctx.translate(-p.x, -p.y); }
  if (R.lay === 'zap') { drawFigure(R.p, '#ffffff', '#ffffff', t); } else drawFigure(R.p, c.col, c.dk, t);
  ctx.restore();
}
function tag(R) {
  const c = M[R.k]; if (R.lay === 'zap' && R.zap > 0.3) return; const f = proj(R.s, R.l, R.h), y = f[1] - (HIP_H + HEADC + HEAD_R) * SCF * ZM * R.sc - 20;
  ctx.save(); ctx.globalAlpha = R.alpha; ctx.font = FONT(15); const w = ctx.measureText(c.name).width + 16; roundRect(f[0] - w / 2, y - 11, w, 22, 11); ctx.fillStyle = c.col; ctx.fill(); ctx.strokeStyle = '#0b0f1a'; ctx.lineWidth = 2; ctx.stroke();
  ctx.fillStyle = '#0b0f1a'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(c.name, f[0], y + 1); ctx.restore();
}
function drawFx(t) {
  for (const k of OUT_ORDER) { const ev = E[k], q = t - ev.out; if (q < 0 || q > 0.6) continue; const p = proj(ev.at, M[k].lane, 50);
    if (ev.how === 'zap') { ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], 90); g.addColorStop(0, `rgba(255,120,120,${0.9 * (1 - q / 0.6)})`); g.addColorStop(1, 'rgba(255,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(p[0] - 90, p[1] - 90, 180, 180); ctx.restore(); }
    if (ev.how === 'crush') { ctx.fillStyle = `rgba(200,210,230,${0.6 * (1 - q / 0.6)})`; for (let i = 0; i < 8; i++) { const a = i / 8 * 2 * PI, r = 20 + 90 * q; blob(p[0] + Math.cos(a) * r, p[1] + 40 + Math.sin(a) * r * 0.4, 9 * (1 - q)); } } }
}

// ----------------------------------------------- overlays
function txt(s, x, y, size, col = '#fff', al = 'center', stroke = 7) { ctx.font = FONT(size); ctx.textAlign = al; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round'; if (stroke) { ctx.lineWidth = stroke; ctx.strokeStyle = '#05070c'; ctx.strokeText(s, x, y); } ctx.fillStyle = col; ctx.fillText(s, x, y); }
function hud(t) {
  ctx.save(); ctx.fillStyle = 'rgba(8,11,20,.82)'; ctx.fillRect(0, 0, W, 74); ctx.fillStyle = 'rgba(89,227,255,.5)'; ctx.fillRect(0, 74, W, 2);
  ORDER.forEach((k, i) => { const x = 25 + i * 44.5, y = 26, out = OUT_AT[k] !== undefined && t > OUT_AT[k] + 0.1, win = k === 'sep' && t > T_WIN + 0.2;
    ctx.beginPath(); roundRect(x - 20, y - 12, 40, 24, 6); ctx.fillStyle = out ? '#1d2232' : M[k].col; ctx.fill(); if (win) { ctx.strokeStyle = '#ffd23f'; ctx.lineWidth = 3; ctx.stroke(); }
    ctx.font = FONT(13); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = out ? '#4a5470' : '#0b0f1a'; ctx.fillText(M[k].name, x, y + 1);
    if (out) { ctx.strokeStyle = '#ff3b30'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(x - 14, y - 8); ctx.lineTo(x + 14, y + 8); ctx.stroke(); } });
  const n = left(t); txt(n === 1 ? 'WINNER DECIDED' : `${n} LEFT`, W / 2, 56, 20, n <= 2 ? '#ffd23f' : '#cfe6ff', 'center', 0);
  ctx.restore();
}
function stageCard(t) {
  for (const [a, b, t0] of STAGES) { if (t < t0 || t > t0 + 2.4) continue; const k = seg(t, t0, t0 + 0.25, lin) * (1 - seg(t, t0 + 2.1, t0 + 2.4, lin));
    ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(8,11,20,.78)'; ctx.fillRect(0, 96, W, 92); ctx.fillStyle = a === 'FINAL' ? '#ffd23f' : '#59e3ff'; ctx.fillRect(0, 96, W, 3); ctx.fillRect(0, 185, W, 3);
    txt(a, W / 2, 122, 20, a === 'FINAL' ? '#ffd23f' : '#59e3ff', 'center', 0); txt(b, W / 2 + 30 * (1 - k), 160, 36, '#ffffff', 'center', 0); ctx.restore(); }
}
function outCard(t) {
  let cur = null; for (const k of OUT_ORDER) { const a = OUT_AT[k] + 0.15; if (t >= a && t < a + 1.7) cur = k; } if (!cur) return;
  const a = OUT_AT[cur] + 0.15, k = seg(t, a, a + 0.2, lin) * (1 - seg(t, a + 1.45, a + 1.7, lin)), c = M[cur], why = { collapse: 'FELL', zap: 'HIT THE LASER', crush: 'CRUSHED OFF THE EDGE', gap: 'MISSED THE JUMP', drop: 'LOCKED OUT' }[E[cur].how];
  ctx.save(); ctx.globalAlpha = k; ctx.font = FONT(30); const w = Math.max(ctx.measureText(c.full + ' IS OUT').width, 200) + 40;
  ctx.fillStyle = 'rgba(8,11,20,.85)'; roundRect(W / 2 - w / 2, 206, w, 70, 12); ctx.fill(); ctx.fillStyle = '#ff3b30'; ctx.fillRect(W / 2 - w / 2, 206, 6, 70);
  ctx.font = FONT(30); ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; const w1 = ctx.measureText(c.full).width, x0 = W / 2 - (w1 + ctx.measureText(' IS OUT').width) / 2; ctx.fillStyle = c.col; ctx.fillText(c.full, x0, 230); ctx.fillStyle = '#fff'; ctx.fillText(' IS OUT', x0 + w1, 230);
  ctx.font = FONT(15, 700); ctx.textAlign = 'center'; ctx.fillStyle = '#ff8a80'; ctx.fillText(why, W / 2, 259); ctx.restore();
}
function intro(t) {
  if (t > GO + 0.8) return; const k = 1 - seg(t, GO + 0.3, GO + 0.8, lin);
  ctx.save(); ctx.globalAlpha = k; txt('PICK YOUR MONTH', W / 2, 150, 50, '#ffffff', 'center', 9);
  const n = t < 1.5 ? null : t < 2.5 ? '3' : t < 3.5 ? '2' : t < GO ? '1' : 'GO';
  if (n) { const a = n === 'GO' ? GO : n === '3' ? 1.5 : n === '2' ? 2.5 : 3.5, s = 1 + 0.4 * (1 - seg(t, a, a + 0.25, outQ)); ctx.translate(W / 2, 262); ctx.scale(s, s); txt(n, 0, 0, 120, n === 'GO' ? '#50ffa0' : '#ffffff', 'center', 12); }
  else { txt('12 MONTHS. 5 STAGES. 1 WINNER.', W / 2, 212, 22, '#59e3ff', 'center', 0); }
  ctx.restore();
}
function winCard(T) {
  const t0 = T_WIN + 0.3; if (T < t0) return; const k = seg(T, t0, t0 + 0.4, lin);
  ctx.save(); ctx.fillStyle = `rgba(5,7,12,${0.3 * k})`; ctx.fillRect(0, 0, W, H);
  ctx.globalAlpha = k; txt('WINNER', W / 2, 250, 30, '#ffd23f', 'center', 0); const s = 1 + 0.2 * (1 - seg(T, t0, t0 + 0.4, outQ)); ctx.translate(W / 2, 318); ctx.scale(s, s); txt('SEPTEMBER', 0, 0, 72, M.sep.col, 'center', 10); ctx.restore();
  if (T > t0 + 0.4) { ctx.save(); ctx.globalAlpha = seg(T, t0 + 0.4, t0 + 0.8, lin); txt('2ND  MAY', W / 2, 382, 24, '#cfd6e6', 'center', 0); ctx.restore(); }
  if (T >= FREEZE) { const q = seg(T, FREEZE, FREEZE + 0.4, lin), b = 4 * Math.sin(T * 6); ctx.save(); ctx.globalAlpha = q;
    ctx.fillStyle = 'rgba(8,11,20,.92)'; roundRect(40, 430, W - 80, 210, 18); ctx.fill(); ctx.strokeStyle = '#59e3ff'; ctx.lineWidth = 3; ctx.stroke();
    txt('WHAT MONTH', W / 2, 476, 44, '#fff', 'center', 0); txt('ARE YOU?', W / 2, 526, 44, '#fff', 'center', 0); txt('COMMENT YOUR MONTH', W / 2, 588 + b, 28, '#ffd23f', 'center', 0);
    ctx.fillStyle = '#ffd23f'; ctx.beginPath(); ctx.moveTo(W / 2 - 12, 612 + b); ctx.lineTo(W / 2 + 12, 612 + b); ctx.lineTo(W / 2, 628 + b); ctx.fill(); ctx.restore(); }
}

// ======================================================= one frame
function frame(T) {
  const t = Math.min(T, FREEZE + 0.001 > T ? T : FREEZE);
  ctx.setTransform(SC, 0, 0, SC, 0, 0);
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#0a0e18'); g.addColorStop(1, '#03050a'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  camS = camAt(t);
  let shk = 0; for (const c of CRU) { const u = cU(c, t); if (u > 1.42 && u < 1.7) shk += 3 * (1 - (u - 1.42) / 0.28) * clamp(1 - Math.abs(c.s - camS) / 700); }
  if (t > DOOR.c1 && t < DOOR.c1 + 0.3) shk += 5 * (1 - (t - DOOR.c1) / 0.3); for (const k of OUT_ORDER) if (t > OUT_AT[k] && t < OUT_AT[k] + 0.3) shk += 3;
  ctx.save(); ctx.translate(shk * Math.sin(t * 91), shk * Math.cos(t * 77));
  const sL = camS - 900, sR = camS + 900;
  // supports dropping into the dark
  for (let s = Math.floor(sL / 256) * 256; s < sR; s += 256) { if (s > G0 - 40 && s < G1 + 40) continue; const a = proj(s, TWH - 20, -22), b = proj(s, TWH - 20, -700); const gr = ctx.createLinearGradient(a[0], a[1], b[0], b[1]); gr.addColorStop(0, '#1b2234'); gr.addColorStop(1, 'rgba(10,14,24,0)'); ctx.strokeStyle = gr; ctx.lineWidth = 14; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke(); }
  drawBackWall(t, sL, sR);
  // everything on the track, far to near
  const items = [];
  for (let s = Math.floor(sL / TILE) * TILE; s < sR; s += TILE) items.push([s + TILE - 0.01, () => drawTile(s, t)]);
  items.push([FS + 140, () => drawExit(t)]);
  CPS.forEach((c, j) => { items.push([c + 0.6, () => drawCheck(j, t, 'back')]); items.push([c - 0.3, () => drawCheck(j, t, 'bar')]); items.push([c - 0.4, () => drawCheck(j, t, 'front')]); });
  for (const gL of LAS) { items.push([gL.s + 0.5, () => drawLaser(gL, t, 'back')]); items.push([gL.s - 0.5, () => { drawLaser(gL, t, 'beams'); drawLaser(gL, t, 'front'); }]); }
  for (const c of CRU) items.push([c.s - 31, () => drawCrusher(c, t)]);
  items.push([DS + 1, () => drawDoor(t, 'frame')]); items.push([DS - 0.5, () => drawDoor(t, 'panel')]);
  const R = LINEUP.map(k => poseOf(k, t));
  for (const r of R) { if (r.lay === 'edge') continue; items.push([r.s + (r.lay === 'fall' ? 0 : 0.2), () => drawRunner(r, t)]); }
  items.sort((a, b) => b[0] - a[0]); for (const [, fn] of items) fn();
  for (const r of R) if (r.lay === 'edge') drawRunner(r, t);
  drawFx(t);
  for (const r of R.slice().sort((a, b) => b.s - a.s)) if (r.lay === 'run' || (r.lay !== 'zap' && t - (E[r.k].out ?? 1e9) < 0.5)) tag(r);
  ctx.restore();
  hud(t); intro(t); stageCard(t); outCard(t); winCard(T);
}
