// ======================================================= BIRTHDAY BATTLE: THE RACE (original)
// All twelve birthday months race over a course built above a slime pool: hurdles, slime stones, the sweeper,
// a bounce wall, then a sprint to the finish line. Fall in the slime and you're out.
const SC0 = 0.64, ROWY = [596, 626, 656], SLIME = 748;
const FX = 4300, HURD = [420, 620, 820], P0 = 1100, P1 = 1760, STONES = [1210, 1320, 1430, 1540, 1650], TX = 3150, WALLX = 3262, WALLW = 36, PIT2 = [3190, 3336];
const PTS = [P0 - 10, ...STONES, P1 + 10];
const M = {
  jan: { col: '#3fa9f5', dk: '#2378b8', s: 0.94, name: 'JAN', full: 'JANUARY' },
  feb: { col: '#ff5fa8', dk: '#c63f80', s: 0.95, name: 'FEB', full: 'FEBRUARY' },
  mar: { col: '#46b83a', dk: '#2c8424', s: 1.0, name: 'MAR', full: 'MARCH' },
  apr: { col: '#1fb0a6', dk: '#147b74', s: 0.97, name: 'APR', full: 'APRIL' },
  may: { col: '#a47cf0', dk: '#7151c2', s: 0.93, name: 'MAY', full: 'MAY' },
  jun: { col: '#e8a800', dk: '#b07f00', s: 1.05, name: 'JUN', full: 'JUNE' },
  jul: { col: '#ef3f37', dk: '#ad2a24', s: 1.0, name: 'JUL', full: 'JULY' },
  aug: { col: '#ff8a16', dk: '#c4680c', s: 0.98, name: 'AUG', full: 'AUGUST' },
  sep: { col: '#3462d4', dk: '#214397', s: 0.96, name: 'SEP', full: 'SEPTEMBER' },
  oct: { col: '#8749d6', dk: '#5a3098', s: 1.02, name: 'OCT', full: 'OCTOBER' },
  nov: { col: '#b65e2c', dk: '#82401b', s: 1.0, name: 'NOV', full: 'NOVEMBER' },
  dec: { col: '#12945d', dk: '#0b6a42', s: 1.07, name: 'DEC', full: 'DECEMBER' },
};
const ORDER = Object.keys(M);
ORDER.forEach((k, i) => { M[k].row = i % 3; M[k].x0 = -20 - Math.floor(i / 3) * 55; M[k].i = i; });
const blob = (x, y, r) => { ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * PI); ctx.fill(); };
function kfE(keys, t) { if (t <= keys[0][0]) return keys[0][1]; for (let i = 1; i < keys.length; i++) if (t < keys[i][0]) { const [a, va] = keys[i - 1], [b, vb] = keys[i]; return lerp(va, vb, sm((t - a) / (b - a))); } return keys[keys.length - 1][1]; }
function kfL(keys, t) { if (t <= keys[0][0]) return keys[0][1]; for (let i = 1; i < keys.length; i++) if (t < keys[i][0]) { const [a, va] = keys[i - 1], [b, vb] = keys[i]; return lerp(va, vb, (t - a) / (b - a)); } return keys[keys.length - 1][1]; }

// ----------------------------------------------- the race, simulated once at load (deterministic)
const GO = 4.4, PF = 49.6;                                   // the gun, and the photo finish (world time)
const PCLK = [[0, 0], [4.6, 0], [14.6, 950], [24.0, 1720], [26.5, 1990], [33.5, 2680], [36.0, 2930], [41.5, 3420], [44, 3700]];
const OK = {
  jan: [[0, -20], [8, -40], [20, -30], [30, 10], [38, 20], [44, 40]],
  feb: [[0, -20], [8, 60], [13, -130], [20, -90], [28, -30], [36, -10], [44, 10]],
  mar: [[0, -20], [8, 20], [20, 40], [30, 50], [38, 50], [44, 60]],
  apr: [[0, -75], [8, -50], [20, -60]],
  may: [[0, -75], [8, -90], [16, -100]],
  jun: [[0, -75], [8, 90], [16, 100]],
  jul: [[0, -130], [8, 150], [30, 140], [37, 150]],
  aug: [[0, -130], [8, -20], [30, -30]],
  sep: [[0, -130], [8, 0], [25, 10]],
  oct: [[0, -185], [8, 100], [30, 90], [40, 100], [44, 100]],
  nov: [[0, -185], [8, -60], [25, -70]],
  dec: [[0, -185], [8, -175], [14, -215]],
};
const ROLL = [{ t0: 26.8, x0: 2960 }, { t0: 30.4, x0: 2960 }], RV = 230, RMIN = 1790;
const rollX = (j, t) => { const r = ROLL[j], x = r.x0 - RV * (t - r.t0); return t >= r.t0 && x >= RMIN ? x : null; };
const DT = 1 / 120, NS = Math.ceil(53 * 120);
const X = {}, E = {};
const FINAL = { feb: { tf: PF, off: 6 }, oct: { tf: PF, off: -18 }, jan: { tf: 50.3, off: 0 } };
(function simulate() {
  const pcl = t => kfL(PCLK, t), vb = t => (pcl(t + 0.05) - pcl(t - 0.05)) / 0.1;
  for (const k of ORDER) {
    const a = new Float32Array(NS + 1), ev = E[k] = {}; let x = M[k].x0;
    for (let i = 0; i <= NS; i++) {
      const t = i * DT; a[i] = x; if (ev.out !== undefined) continue;
      let v = 0;
      if (t > GO) v = clamp(vb(t) + 2.0 * (pcl(t) + kfE(OK[k], t) - x), 0, 240) * Math.min(1, (t - GO) / 0.5);
      // the gags
      if (k === 'dec' && t < 5.7) v = 0;
      if (k === 'feb') { if (x >= 575 && ev.selfie === undefined) ev.selfie = t; if (ev.selfie !== undefined && t < ev.selfie + 1.3) v = 0;
        if (x >= 604 && ev.trip === undefined) ev.trip = t; if (ev.trip !== undefined && t < ev.trip + 1.35) v = t < ev.trip + 0.4 ? 150 * (1 - (t - ev.trip) / 0.4) : 0; }
      if (k === 'jun' && x >= 1352) { if (ev.hang === undefined) ev.hang = t; v = 0; if (t >= ev.hang + 0.55) { ev.out = t; ev.how = 'drop'; } }
      if (k === 'may') { if (x >= 1540 && ev.stop === undefined) ev.stop = t; if (ev.stop !== undefined) { v = t < ev.stop + 1.5 ? 0 : 45; if (x >= 1572) { ev.out = t; ev.how = 'drop'; } } }
      if (k === 'dec' && x >= 1650 && ev.crack === undefined) ev.crack = t; if (k === 'dec' && ev.crack !== undefined) { v = 0; if (t >= ev.crack + 0.6) { ev.out = t; ev.how = 'sink'; } }
      for (let j = 0; j < 2; j++) { const xr = rollX(j, t), xr0 = rollX(j, t - DT); if (xr === null || xr0 === null || ev['c' + j] !== undefined) continue;
        if (a[Math.max(0, i - 1)] < xr0 && x >= xr) { ev['c' + j] = t;
          if ((k === 'apr' || k === 'sep') && j === 0) { ev.out = t; ev.how = k === 'apr' ? 'umbrella' : 'knock'; }
          if (k === 'nov' && j === 1) ev.yank = t + 0.14; } }
      if (k === 'nov' && ev.yank !== undefined && t >= ev.yank) { ev.out = t; ev.how = 'knock'; }
      if (k === 'jul' && x >= WALLX - 7) { ev.out = t; ev.how = 'wall'; }
      if (k === 'aug' && x >= WALLX + 18) { if (ev.top === undefined) ev.top = t; v = 0; if (t >= ev.top + 1.2) { ev.out = t; ev.how = 'back'; } }
      if (ev.out !== undefined) continue;
      x += v * DT;
    }
    X[k] = a;
  }
  // the final sprint is choreographed: a photo finish between February and October, January third, March trips
  const i44 = Math.round(44 * 120);
  for (const k of ['feb', 'oct', 'jan', 'mar']) { const x44 = X[k][i44];
    for (let i = i44; i <= NS; i++) { const t = i * DT; let x;
      if (k === 'mar') { E.mar.trip = 48.9; const xt = FX - 95; x = t < 48.9 ? lerp(x44, xt, (t - 44) / 4.9) : t < 50.6 ? xt + 70 * (1 - Math.exp(-(t - 48.9) * 4)) : lerp(xt + 70 * (1 - Math.exp(-1.7 * 4)), FX + 30, seg(t, 50.6, 52.4, lin)); }
      else { const F = FINAL[k], xe = FX + F.off, ve = (xe - x44) / (F.tf - 44); x = t < F.tf ? lerp(x44, xe, (t - 44) / (F.tf - 44)) : xe + ve * (1 - Math.exp(-(t - F.tf) * 1.2)) / 1.2; }
      X[k][i] = x; } }
})();
const xAt = (k, t) => { const f = clamp(t, 0, 53) * 120, i = Math.floor(f), r = f - i; return lerp(X[k][i], X[k][Math.min(NS, i + 1)], r); };
const vAt = (k, t) => (xAt(k, t + 0.03) - xAt(k, t - 0.03)) / 0.06;
const OUT_ORDER = ORDER.filter(k => E[k].out !== undefined).sort((a, b) => E[a].out - E[b].out);
const OUT_AT = {}; for (const k of OUT_ORDER) OUT_AT[k] = E[k].out;
const left = t => 12 - OUT_ORDER.filter(k => t > OUT_AT[k] + 0.15).length;
const CLOVER_T = 48.35;

// ----------------------------------------------- how high each runner is off the ground
function liftOf(k, t, x) {
  const ev = E[k]; let L = 0;
  for (let j = 0; j < 3; j++) { if (k === 'feb' && j === 1) continue; const u = (x - (HURD[j] - 50)) / 100; if (u > 0 && u < 1) L += 56 * Math.sin(PI * u); }
  if (x > PTS[0] && x < PTS[PTS.length - 1] && !(k === 'jun' && x >= 1320) && !(k === 'may' && ev.stop !== undefined && t >= ev.stop) && !(k === 'dec' && ev.crack !== undefined)) {
    for (let j = 0; j < PTS.length - 1; j++) if (x >= PTS[j] && x < PTS[j + 1]) { const u = (x - PTS[j]) / (PTS[j + 1] - PTS[j]); L += 44 * Math.sin(PI * u); } }
  for (let j = 0; j < 2; j++) { const tc = ev['c' + j]; if (tc === undefined) continue; if (ev.out !== undefined && Math.abs(ev.out - tc) < 0.01) continue;
    const u = (t - tc + 0.3) / 0.6; if (u > 0 && u < 1) L += (k === 'sep' ? 14 : 62) * Math.sin(PI * u); }
  const H = k === 'mar' ? 300 : k === 'jul' ? 112 : k === 'aug' ? 170 : 215, R = k === 'mar' ? 360 : 260, u = (x - (TX - 10)) / R;
  if (ev.top !== undefined && t >= ev.top) L = 160; else if (u > 0 && u < 1) L += H * Math.sin(PI * u);
  return L;
}

// ----------------------------------------------- poses
const standAt = (x, fy, f, o = {}) => { const p = shiftPose(standPose(x, f, o), 0, fy - G); p.face = o.face || 'neutral'; p.fy = fy; return p; };
const runAt = (x, fy, o = {}) => { const d = x + 4000, p = shiftPose(gaitPose(x - d, d, 1, { S: 30, lift: 15, swing: 30, lean: 0.2, crouch: 8, bob: 4 }), 0, fy - G); p.face = o.face || 'neutral'; p.fy = fy; return p; };
const IDLE_FACE = { jan: 'strain', feb: 'happy', mar: 'happy', apr: 'neutral', may: 'happy', jun: 'cool', jul: 'grin', aug: 'happy', sep: 'focus', oct: 'sly', nov: 'neutral', dec: 'chew' };
const RUN_FACE = { jan: 'strain', feb: 'grin', mar: 'happy', apr: 'focus', may: 'happy', jun: 'cool', jul: 'grin', aug: 'happy', sep: 'strain', oct: 'sly', nov: 'focus', dec: 'chew' };

function livePose(k, t) {
  const c = M[k], ev = E[k], base = ROWY[c.row], x = xAt(k, t), v = vAt(k, t), L = liftOf(k, t, x);
  let p, extra = {};
  if (L > 0.5) { p = standAt(x, base - L, 1, { crouch: 24, face: 'o' }); p.feet = [[x - 4, base - L - 10], [x + 18, base - L - 4]]; p.hands = [Hrel(p, -26, -28), Hrel(p, 26, -34)]; }
  else if (v > 12) { p = runAt(x, base, { face: RUN_FACE[k] }); }
  else { p = standAt(x + (k === 'jan' ? 1.3 * Math.sin(t * 47) : 0), base, 1, { face: IDLE_FACE[k], crouch: 2 * Math.sin(t * 2.1 + c.i) });
    if (k === 'jan') p.hands = [Hrel(p, 14, 30), Hrel(p, 18, 26)];
    if (k === 'dec') { p.hands = [Hrel(p, -4, 64), Hrel(p, 16, 0)]; extra.mouthOpen = (t * 3) % 1 < 0.5; }
    if (k === 'jun') p.hands = [Hrel(p, -16, 40), Hrel(p, 14, 40)]; }
  if (k === 'jun') extra.shades = 0;
  if (k === 'apr') extra.umb = 'closed';
  // FEBRUARY: selfie, then the hurdle
  if (k === 'feb' && ev.selfie !== undefined && t >= ev.selfie && t < ev.selfie + 1.3) { p = standAt(x, base, -1, { face: (t - ev.selfie) % 0.6 < 0.3 ? 'kiss' : 'grin' }); p.hands = [Hrel(p, -4, 64), Hrel(p, 30, -52)]; extra.phone = true; }
  if (k === 'feb' && ev.trip !== undefined && t >= ev.trip && t < ev.trip + 1.7) { const q = t - ev.trip;
    p = standAt(x, base - (q < 0.4 ? 40 * Math.sin(PI * q / 0.4) : 0), 1, { crouch: 10, face: q < 0.4 ? 'shock' : 'dizzy' }); p.spin = q < 0.4 ? 1.5 * q / 0.4 : q < 1.35 ? 1.5 : 1.5 * (1 - (q - 1.35) / 0.35); p.hands = [Hrel(p, -30, -40), Hrel(p, 30, -44)]; p.fy -= 0; p.lying = q > 0.3 && q < 1.4; }
  // JUNE walks off the stone without looking (cartoon hang)
  if (k === 'jun' && ev.hang !== undefined && t >= ev.hang) { const d = (t - ev.hang) * 260 + 4000; p = shiftPose(gaitPose(x - d, d, 1, { S: 30, lift: 18, swing: 34, lean: 0.1 }), 0, base - G); p.face = t > ev.hang + 0.25 ? 'shock' : 'cool'; p.fy = base; }
  if (k === 'may' && ev.stop !== undefined && t >= ev.stop) { if (t < ev.stop + 1.5) { p = standAt(x, base, 1, { face: 'happy', headTilt: -0.3 }); p.hands = [Hrel(p, -4, 64), Hrel(p, 26, -30)]; } else { p = runAt(x, base, { face: 'happy' }); p.hands = [Hrel(p, -4, 60), Hrel(p, 30, -30)]; } }
  if (k === 'dec' && ev.crack !== undefined && t >= ev.crack) { const q = t - ev.crack; p = standAt(x, base + 30 * q * q, 1, { face: 'shock' }); p.hands = [Hrel(p, -28, -40), Hrel(p, 28, -44)]; }
  if (k === 'apr' && ev.c0 !== undefined && t > ev.c0 - 1.5) { extra.umb = 'open'; p.hands = [Hrel(p, 16, 14), Hrel(p, 26, 10)]; p.face = 'grin'; }
  if (k === 'jul' && TX - 10 < x && x < WALLX) { const u = (x - (TX - 10)) / 260; p.spin = -2 * PI * sm(u / 0.44); p.face = 'grin'; }
  if (k === 'aug' && ev.top !== undefined && t >= ev.top) { p = standAt(x, base - 160, 1, { face: t > ev.top + 0.5 ? 'fear' : 'grin' }); p.spin = t > ev.top + 0.4 ? 0.3 * Math.sin((t - ev.top) * 11) * seg(t, ev.top + 0.4, ev.top + 0.8) : 0; p.hands = t > ev.top + 0.4 ? [Hrel(p, -34, -30 + 14 * Math.sin(t * 20)), Hrel(p, 34, -34 - 14 * Math.sin(t * 20))] : [Hrel(p, -26, -40), Hrel(p, 26, -44)]; }
  if (k === 'mar' && TX - 10 < x && x < TX + 350 && L > 0.5) { p.face = 'laugh'; p.hands = [Hrel(p, -30, -44), Hrel(p, 30, -48)]; }
  if (k === 'mar' && t >= E.mar.trip) { const q = t - E.mar.trip; p = standAt(x, base, 1, { crouch: 6, face: q < 1.7 ? 'shock' : 'strain' }); p.spin = 1.5 * Math.min(1, q / 0.3); p.hands = q < 1.7 ? [Hrel(p, 30, -50), Hrel(p, 36, -46)] : [Hrel(p, 26 + 10 * Math.sin(t * 12), -40), Hrel(p, 30 - 10 * Math.sin(t * 12), -44)]; p.lying = true; }
  // after the line
  if (FINAL[k] && t > FINAL[k].tf + 0.05) { const q = t - FINAL[k].tf, slow = vAt(k, t) < 30;
    if (k === 'feb') { p = slow ? standAt(x, base - 30 * Math.abs(Math.sin(q * 6)), 1, { face: 'laugh' }) : runAt(x, base, { face: 'laugh' }); p.hands = [Hrel(p, -26, -52), Hrel(p, 26, -56)]; }
    if (k === 'oct' && slow) { p = standAt(x, base - 10 * Math.abs(Math.sin(q * 9)), -1, { face: 'angry' }); p.hands = [Hrel(p, 20, -30 + 10 * Math.sin(q * 14)), Hrel(p, 26, -34 - 10 * Math.sin(q * 14))]; }
    if (k === 'jan' && slow) { p = standAt(x + 1.3 * Math.sin(t * 47), base, -1, { face: 'happy' }); p.hands = [Hrel(p, 14, 30), Hrel(p, 18, 26)]; } }
  if (k === 'mar' && t >= CLOVER_T) extra.noClover = true;
  const sp = p.spin || 0; Object.assign(p, extra); p.spin = sp; p.base = base; p.layer = 'run'; p.L = L;
  return p;
}
function knockPose(k, t) {
  const c = M[k], ev = E[k], base = ROWY[c.row], to = ev.out, xo = xAt(k, to - 0.001), yo = base - liftOf(k, to - 0.001, xo), s = t - to;
  const fl = (x, fy, face) => { const p = standAt(x, fy, x < xo ? -1 : 1, { face }); const w = Math.sin(t * 3 + c.i); p.hands = [Hrel(p, -22, -52 + 8 * w), Hrel(p, 22, -58 - 8 * w)]; p.layer = 'slime'; return p; };
  const FY = SLIME + 114, bob = 4 * Math.sin(t * 2.2 + c.i);
  let p, dur, xl;
  if (ev.how === 'drop') { dur = 0.55; xl = xo + 14; if (s < dur) { p = standAt(lerp(xo, xl, s / dur), lerp(yo, FY + 20, inQ(s / dur)), 1, { face: 'shock', crouch: 14 }); p.hands = [Hrel(p, -26, -50), Hrel(p, 26, -54)]; p.layer = 'fly'; } }
  if (ev.how === 'sink') { dur = 0.9; xl = xo; if (s < dur) { const y0 = base + 30 * 0.36; p = standAt(xo, lerp(y0, FY + 30, inQ(s / dur)), 1, { face: 'shock' }); p.hands = [Hrel(p, -28, -40), Hrel(p, 28, -44)]; p.layer = 'fly'; } }
  if (ev.how === 'knock') { dur = 0.75; xl = xo - 110; if (s < dur) { p = standAt(lerp(xo, xl, s / dur), lerp(yo, FY + 30, inQ(s / dur)) - 80 * Math.sin(PI * Math.min(1, s / dur * 1.3)), -1, { face: 'shock', crouch: 24 }); p.spin = -s / dur * 4.4; p.hands = [Hrel(p, -26, -40), Hrel(p, 26, -44)]; p.layer = 'fly'; if (k === 'nov') p.scarfPull = -1; } }
  if (ev.how === 'wall') { dur = 0.9; xl = WALLX - 8; if (s < dur) { p = standAt(xl, lerp(yo, FY + 30, inQ(s / dur)), 1, { face: 'dizzy' }); p.squash = 0.15; p.hands = [Hrel(p, 20, -50), Hrel(p, 24, -46)]; p.layer = 'fly'; } }
  if (ev.how === 'back') { dur = 0.8; xl = xo - 70; if (s < dur) { p = standAt(lerp(xo, xl, s / dur), lerp(yo, FY + 30, inQ(s / dur)) - 40 * Math.sin(PI * Math.min(1, s / dur * 1.4)), 1, { face: 'shock' }); p.spin = -s / dur * 3.2; p.hands = [Hrel(p, -30, -40), Hrel(p, 30, -44)]; p.layer = 'fly'; } }
  if (ev.how === 'umbrella') { dur = 4.0; xl = xo - 300; if (s < dur) { const x = kfE([[0, xo], [0.8, xo - 90], [2.2, xo - 170], [4.0, xl]], s) + 12 * Math.sin(s * 3), fy = kfE([[0, yo], [0.8, base - 210], [1.6, base - 190], [4.0, FY]], s);
      p = standAt(x, fy, -1, { face: s < 2 ? 'grin' : 'happy' }); p.hands = [Hrel(p, 6, -62), Hrel(p, 12, -64)]; p.umb = 'up'; p.spin = 0.12 * Math.sin(s * 2.5); p.layer = 'fly'; return p; }
    p = fl(xl, FY + bob, 'happy'); p.hands = [Hrel(p, 6, -62), Hrel(p, 12, -64)]; p.umb = 'up'; return p; }
  if (!p) { const q = s - dur; p = fl(xl, FY + bob + 26 * Math.max(0, 1 - q / 0.35), q < 1.2 ? 'dizzy' : t > 51 ? 'angry' : 'frown'); }
  if (k === 'jun') p.shades = 0; if (k === 'apr') p.umb = p.umb || 'none'; p.landX = xl; p.landT = to + dur;
  return p;
}
const poseOf = (k, t) => solve(E[k].out !== undefined && t >= E[k].out ? knockPose(k, t) : livePose(k, t));
const LANDS = {}; for (const k of OUT_ORDER) { const p = knockPose(k, OUT_AT[k] + 0.001); LANDS[k] = { x: p.landX !== undefined ? p.landX : xAt(k, OUT_AT[k]), t: p.landT !== undefined ? p.landT : OUT_AT[k] + 4.0 }; }
LANDS.apr = { x: xAt('apr', OUT_AT.apr) - 300, t: OUT_AT.apr + 4.0 };

// ----------------------------------------------- drawing the players and their month things
function hrt(x, y, r, col) { ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(x, y + r * 0.9); ctx.bezierCurveTo(x - r * 1.6, y - r * 0.2, x - r * 0.7, y - r * 1.4, x, y - r * 0.45); ctx.bezierCurveTo(x + r * 0.7, y - r * 1.4, x + r * 1.6, y - r * 0.2, x, y + r * 0.9); ctx.fill(); }
function umbrellaOpen(cx, cy, r, ang) {
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang);
  ctx.beginPath(); ctx.arc(0, 0, r, PI, 2 * PI); for (let i = 4; i >= 0; i--) { const a = -r + i * r / 2.5; ctx.quadraticCurveTo(a + r / 5, -8, a, 0); } ctx.closePath();
  fillStroke('#1fb0a6', 3); ctx.save(); ctx.clip(); ctx.fillStyle = '#ffe066'; for (let i = 0; i < 5; i += 2) { ctx.beginPath(); ctx.moveTo(0, -r); ctx.lineTo(-r + i * r / 2.5, 2); ctx.lineTo(-r + (i + 1) * r / 2.5, 2); ctx.closePath(); ctx.fill(); } ctx.restore();
  ctx.beginPath(); ctx.arc(0, 0, r, PI, 2 * PI); ctx.strokeStyle = OUT; ctx.lineWidth = 3; ctx.stroke(); ctx.fillStyle = OUT; blob(0, -r - 3, 4);
  ctx.restore();
}
let FEB_HEART = null;
function drawPlayer(k, p, t) {
  if (!p) return; const c = M[k], s = c.s * SC0, f = p.f;
  if (p.layer === 'run' && !p.lying) { ctx.fillStyle = 'rgba(40,20,60,.22)'; ctx.beginPath(); ctx.ellipse(p.x, p.base + 1, 22 - Math.min(12, (p.L || 0) / 8), 5, 0, 0, 2 * PI); ctx.fill(); }
  ctx.save(); ctx.translate(p.x, p.fy); ctx.scale(s, s); ctx.translate(-p.x, -p.fy);
  if (p.spin) { ctx.translate(p.x, p.y); ctx.rotate(p.spin); ctx.translate(-p.x, -p.y); }
  const h = p._head, a = p.lean + (p.headTilt || 0) * f, hd = fn => { ctx.save(); ctx.translate(h[0], h[1]); ctx.rotate(a); ctx.scale(f, 1); fn(); ctx.restore(); };
  const hand = p._arms[1].end, inRace = p.layer === 'run';
  if (k === 'sep') { const m = L2([p.x, p.y], p._neck, 0.55); ctx.save(); ctx.translate(m[0], m[1]); ctx.rotate(p.lean); ctx.scale(f, 1); roundRect(-34, -26, 26, 44, 8); fillStroke('#ffcf33', 3); roundRect(-31, -2, 20, 14, 4); fillStroke('#ffb000', 2.5); ctx.strokeStyle = OUT; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-10, -24); ctx.quadraticCurveTo(0, -20, 4, -8); ctx.stroke(); ctx.restore(); }
  if (k === 'nov') { const n = p._neck, pull = p.scarfPull || 0, sw = Math.sin(t * 9) * 6, run = inRace && !p.L ? 1 : 0;
    const tip = pull ? [n[0] - pull * 80, n[1] - 10] : [n[0] - f * (38 + 14 * run), n[1] + 40 - 30 * run - Math.min(40, (p.L || 0) * 0.8) + sw];
    ctx.strokeStyle = '#f2c14e'; ctx.lineWidth = 11; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(n[0] - f * 4, n[1] + 4); ctx.quadraticCurveTo(n[0] - f * 26, n[1] + 6, tip[0], tip[1]); ctx.stroke();
    ctx.strokeStyle = '#d2492f'; ctx.lineWidth = 3; for (let i = 1; i <= 2; i++) { const q = L2([n[0] - f * 18, n[1] + 6], tip, i / 3); ctx.beginPath(); ctx.moveTo(q[0] - 5, q[1] - 2); ctx.lineTo(q[0] + 5, q[1] + 2); ctx.stroke(); } }
  if (k === 'apr' && p.umb === 'closed') { const e = p._arms[0].end; ctx.save(); ctx.translate(e[0], e[1]); ctx.rotate(-0.12 * f - 0.4); ctx.strokeStyle = OUT; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, 62); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(0, 8); ctx.lineTo(-7, 48); ctx.lineTo(0, 58); ctx.lineTo(7, 48); ctx.closePath(); fillStroke('#1fb0a6', 2.5); ctx.restore(); }
  drawFigure(p, c.col, c.dk, t);
  if (k === 'jan') hd(() => { ctx.beginPath(); ctx.arc(0, -9, HEAD_R, PI, 2 * PI); ctx.closePath(); fillStroke('#eaf6ff', 2.5); roundRect(-HEAD_R - 1, -14, 2 * HEAD_R + 2, 7, 3); fillStroke('#3fa9f5', 2.5); ctx.beginPath(); ctx.arc(0, -33, 7, 0, 2 * PI); fillStroke('#ffffff', 2.5); });
  if (k === 'feb') hd(() => { ctx.strokeStyle = OUT; ctx.lineWidth = 2.5; for (const sd of [-1, 1]) { const tx = sd * 14 + 3 * Math.sin(t * 6 + sd), ty = -HEAD_R - 17; ctx.beginPath(); ctx.moveTo(sd * 8, -HEAD_R + 3); ctx.lineTo(tx, ty); ctx.stroke(); hrt(tx, ty, 7, '#ff3b7f');
    if (sd === 1) { const m = ctx.getTransform(); FEB_HEART = [(m.a * (tx + 7) + m.c * ty + m.e) / SC, (m.b * (tx + 7) + m.d * ty + m.f) / SC]; } } });
  if (k === 'mar' && !p.noClover) hd(() => { ctx.strokeStyle = '#2c8424'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, -HEAD_R + 1); ctx.lineTo(3, -HEAD_R - 9); ctx.stroke(); ctx.fillStyle = '#3fc43a'; for (const [dx, dy] of [[-5, -5], [5, -5], [-5, 5], [5, 5]]) blob(3 + dx, -HEAD_R - 15 + dy, 5.5); });
  if (k === 'may') hd(() => { const cx = -8, cy = -HEAD_R + 1; ctx.fillStyle = '#ff9ad5'; for (let i = 0; i < 5; i++) { const an = i * 2 * PI / 5 + 0.3; blob(cx + 7 * Math.cos(an), cy + 7 * Math.sin(an), 5.5); } ctx.fillStyle = '#ffcf33'; blob(cx, cy, 4.5); });
  if (k === 'oct') hd(() => { ctx.fillStyle = '#2a1f3d'; ctx.beginPath(); ctx.ellipse(0, -HEAD_R + 6, 31, 6, 0, 0, 2 * PI); ctx.fill(); ctx.beginPath(); ctx.moveTo(-15, -HEAD_R + 4); ctx.lineTo(-4, -HEAD_R - 34); ctx.quadraticCurveTo(8, -HEAD_R - 56, -18, -HEAD_R - 52); ctx.quadraticCurveTo(2, -HEAD_R - 40, 15, -HEAD_R + 4); ctx.closePath(); fillStroke('#2a1f3d', 2); ctx.fillStyle = '#ff8a16'; ctx.fillRect(-14, -HEAD_R - 4, 28, 6); });
  if (k === 'dec') hd(() => { ctx.beginPath(); ctx.moveTo(-HEAD_R, -12); ctx.quadraticCurveTo(-6, -50, -30, -34); ctx.quadraticCurveTo(4, -40, HEAD_R, -12); ctx.closePath(); fillStroke('#e8413c', 2.5); roundRect(-HEAD_R - 3, -17, 2 * HEAD_R + 6, 9, 4); fillStroke('#ffffff', 2.5); ctx.beginPath(); ctx.arc(-31, -34, 6, 0, 2 * PI); fillStroke('#ffffff', 2.5); });
  if (k === 'jul' && inRace) { const tip = [hand[0] + f * 8, hand[1] - 30]; ctx.strokeStyle = '#8a8a8a'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(hand[0], hand[1]); ctx.lineTo(tip[0], tip[1]); ctx.stroke();
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; star(tip[0], tip[1], 9 + 3 * Math.sin(t * 31), '#fff3a0', t * 20); ctx.strokeStyle = 'rgba(255,214,90,.9)'; ctx.lineWidth = 2; for (let i = 0; i < 6; i++) { const an = i * 1.05 + t * 13, r = 10 + 8 * hash(i + Math.floor(t * 12)); ctx.beginPath(); ctx.moveTo(tip[0] + 6 * Math.cos(an), tip[1] + 6 * Math.sin(an)); ctx.lineTo(tip[0] + r * Math.cos(an), tip[1] + r * Math.sin(an)); ctx.stroke(); } ctx.restore(); }
  if (k === 'aug' && inRace) { ctx.save(); ctx.translate(hand[0], hand[1]); ctx.rotate(0.15 * f); ctx.strokeStyle = '#d9a066'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(0, 2); ctx.lineTo(0, -12); ctx.stroke();
    roundRect(-8, -40, 16, 28, 7); fillStroke('#ff5a3c', 2.5); ctx.fillStyle = '#ffb347'; ctx.fillRect(-4, -33, 4, 18); ctx.restore(); }
  if (k === 'dec' && inRace) { ctx.fillStyle = '#c98a4b'; ctx.strokeStyle = OUT; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.arc(hand[0] + f * 4, hand[1] - 6, 10, 0.5, 2 * PI - 0.2); ctx.lineTo(hand[0] + f * 4, hand[1] - 6); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#4a2a14'; blob(hand[0] + f * 1, hand[1] - 10, 2); blob(hand[0] + f * 7, hand[1] - 3, 2); }
  if (p.phone) { ctx.save(); ctx.translate(hand[0], hand[1]); ctx.rotate(-0.2 * f); roundRect(-8, -26, 16, 28, 3); fillStroke('#2a2433', 2); ctx.fillStyle = '#7fd0ff'; ctx.fillRect(-6, -23, 12, 20); ctx.restore(); }
  if (k === 'apr' && p.umb === 'open') { const e = L2(p._arms[0].end, p._arms[1].end, 0.5); ctx.strokeStyle = OUT; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(e[0], e[1]); ctx.lineTo(e[0] + f * 26, e[1] - 4); ctx.stroke(); umbrellaOpen(e[0] + f * 30, e[1] - 4, 40, f > 0 ? PI / 2 : -PI / 2); }
  if (k === 'apr' && p.umb === 'up') { const e = L2(p._arms[0].end, p._arms[1].end, 0.5); ctx.strokeStyle = OUT; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(e[0], e[1] + 6); ctx.lineTo(e[0], e[1] - 60); ctx.stroke(); umbrellaOpen(e[0], e[1] - 58, 50, 0); }
  ctx.restore();
}
const headOfP = (k, p) => { const s = M[k].s * SC0, h = p._head; return [p.x + (h[0] - p.x) * s, p.fy + (h[1] - p.fy) * s]; };
function tagFor(k, p) {                          // a little month tag over each runner's head
  const s = M[k].s * SC0; let hx = p._head[0], hy = p._head[1];
  if (p.spin) { const d = rot([hx - p.x, hy - p.y], p.spin); hx = p.x + d[0]; hy = p.y + d[1]; }
  const x = p.x + (hx - p.x) * s, y = p.fy + (hy - p.fy) * s - (k === 'oct' ? 56 : k === 'jan' || k === 'feb' || k === 'dec' || k === 'mar' ? 42 : 30);
  ctx.save(); ctx.translate(x, y); roundRect(-19, -9, 38, 18, 6); ctx.fillStyle = M[k].col; ctx.fill(); ctx.strokeStyle = '#fffdf6'; ctx.lineWidth = 2; ctx.stroke();
  ctx.font = '900 12px "Trebuchet MS", Verdana, sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = darkTxt(k) ? '#1b1430' : '#fff'; ctx.fillText(M[k].name, 0, 1); ctx.restore();
}
const darkTxt = k => ['jan', 'jun', 'aug', 'mar'].includes(k);

// ----------------------------------------------- the course
let CAM = { x: 0, y: 528, z: 1.3 };
function camAt(tw, t) {
  let sx = 0, n = 0;
  for (let j = 0; j < 6; j++) { const ts = tw - j * 0.15; const alive = ORDER.filter(k => E[k].out === undefined || ts < E[k].out - 0.3); if (!alive.length) continue;
    const xs = alive.map(k => xAt(k, ts)); sx += (Math.min(...xs) + Math.max(...xs)) / 2; n++; }
  let x = sx / n; x = Math.min(x, FX + 60); if (tw < GO + 1) x = lerp(-70, x, seg(tw, GO, GO + 1));
  let c = { x, y: 528, z: 1.3 };
  const pk = seg(t, PF + 0.25, PF + 0.95) * (1 - seg(t, PF + 3.1, PF + 3.6));
  if (pk > 0) c = { x: lerp(c.x, FX + 4, pk), y: lerp(528, 530, pk), z: lerp(1.3, 2.4, pk) };
  return c;
}
const camT = () => { ctx.translate(W / 2, H / 2); ctx.scale(CAM.z, CAM.z); ctx.translate(-CAM.x, -CAM.y); };
const toS = p => [W / 2 + (p[0] - CAM.x) * CAM.z, H / 2 + (p[1] - CAM.y) * CAM.z];
const viewL = () => CAM.x - W / 2 / CAM.z - 40, viewR = () => CAM.x + W / 2 / CAM.z + 40;
const cheerAt = t => OUT_ORDER.reduce((s, k) => s + bump(t, OUT_AT[k], OUT_AT[k] + 0.3, OUT_AT[k] + 1.4), 0) + (t > PF ? 1 : 0) + (t < 1.5 ? 1 : 0);
const deckGaps = [[P0, P1], PIT2];
const onDeck = x => !deckGaps.some(([a, b]) => x > a && x < b);

function drawBack(tw) {
  const g = ctx.createLinearGradient(0, 100, 0, 600); g.addColorStop(0, '#5fc2ff'); g.addColorStop(1, '#d8f1ff'); ctx.fillStyle = g; ctx.fillRect(viewL() - 200, -200, viewR() - viewL() + 400, 1400);
  const L = viewL(), R = viewR();
  // clouds and hills drift slower than the track
  ctx.save(); ctx.translate(CAM.x * 0.8, 0); for (let i = -2; i < 60; i++) { const x = i * 260 + 40 * hash(i), wx = x + CAM.x * 0.8; if (wx < L - 200 || wx > R + 200) continue; puff(x, 250 + 60 * hash(i + 3), 24 + 10 * hash(i + 7), 'rgba(255,255,255,.92)'); } ctx.restore();
  ctx.save(); ctx.translate(CAM.x * 0.55, 0); ctx.fillStyle = '#9ed99a'; ctx.beginPath(); ctx.moveTo(L - CAM.x * 0.55 - 300, 520);
  for (let x = Math.floor((L - CAM.x * 0.55 - 300) / 40) * 40; x < R - CAM.x * 0.55 + 300; x += 40) ctx.lineTo(x, 470 - 40 * Math.abs(Math.sin(x * 0.004)) - 18 * Math.sin(x * 0.013)); ctx.lineTo(R - CAM.x * 0.55 + 300, 520); ctx.closePath(); ctx.fill(); ctx.restore();
  // the stands, at half speed
  ctx.save(); ctx.translate(CAM.x * 0.4, 0); const sL = L - CAM.x * 0.4 - 60, sR = R - CAM.x * 0.4 + 60;
  ctx.fillStyle = '#7b5cc7'; ctx.fillRect(sL, 500, sR - sL, 100); const ch = cheerAt(tw), cols = ['#ffd166', '#ef476f', '#06d6a0', '#ffffff', '#ff9f1c', '#9bf6ff', '#f4a3ff'];
  for (let row = 0; row < 2; row++) { const y = 512 + row * 40; ctx.fillStyle = row % 2 ? '#6a4cb5' : '#5f43a6'; ctx.fillRect(sL, y + 14, sR - sL, 28);
    for (let i = Math.floor(sL / 34); i < sR / 34; i++) { const n = row * 977 + i, x = i * 34 + (row % 2) * 17, j = Math.abs(Math.sin(tw * (5 + hash(n) * 4) + n)) * (2 + 8 * Math.min(1, ch)) * (hash(n + 5) > 0.3 ? 1 : 0);
      ctx.fillStyle = cols[Math.abs(n) % cols.length]; ctx.globalAlpha = 0.4; blob(x, y + 4 - j, 8); ctx.fillRect(x - 8, y + 10 - j, 16, 14); if (ch > 0.2 && hash(n + 2) > 0.5) { ctx.fillRect(x - 11, y - 10 - j, 4, 12); ctx.fillRect(x + 7, y - 10 - j, 4, 12); } ctx.globalAlpha = 1; } }
  ctx.restore();
}
function deckPiece(a, b) {
  ctx.fillStyle = '#efe6ff'; ctx.fillRect(a, 582, b - a, 88); ctx.strokeStyle = '#d6c8f2'; ctx.lineWidth = 2; for (const y of [611, 641]) { ctx.beginPath(); ctx.moveTo(a, y); ctx.lineTo(b, y); ctx.stroke(); }
  ctx.fillStyle = '#6b46c1'; ctx.fillRect(a, 670, b - a, 46); ctx.fillStyle = '#ffcf33'; ctx.fillRect(a, 670, b - a, 6);
  ctx.save(); ctx.beginPath(); ctx.rect(a, 678, b - a, 38); ctx.clip(); ctx.fillStyle = '#8156d6'; for (let x = Math.floor(a / 60) * 60; x < b; x += 60) { ctx.beginPath(); ctx.moveTo(x, 680); ctx.lineTo(x + 20, 697); ctx.lineTo(x, 714); ctx.lineTo(x + 14, 714); ctx.lineTo(x + 34, 697); ctx.lineTo(x + 14, 680); ctx.closePath(); ctx.fill(); } ctx.restore();
  ctx.strokeStyle = OUT; ctx.lineWidth = 3; ctx.strokeRect(a, 582, b - a, 134);
  ctx.fillStyle = '#8a8fa3'; for (let x = Math.ceil(a / 160) * 160 + 40; x < b - 10; x += 160) ctx.fillRect(x - 5, 716, 10, 40);
}
function drawCourse(tw) {
  const L = viewL(), R = viewR(), cuts = [L - 100, ...deckGaps.flat(), R + 100].sort((a, b) => a - b);
  for (let i = 0; i < cuts.length - 1; i += 1) { const a = Math.max(cuts[i], L - 100), b = Math.min(cuts[i + 1], R + 100); if (b <= a) continue; const mid = (a + b) / 2; if (onDeck(mid)) deckPiece(a, b); }
  // distance markers on the deck front
  ctx.font = '900 18px "Trebuchet MS", Verdana, sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  for (let m = 500; m < FX; m += 500) if (m > L && m < R && onDeck(m)) { roundRect(m - 34, 682, 68, 26, 6); fillStroke('#fffdf6', 2.5); ctx.fillStyle = '#6b46c1'; ctx.fillText(Math.round(m / 10) + 'm', m, 696); }
  // start line
  if (L < 60) { ctx.fillStyle = '#fffdf6'; ctx.fillRect(-4, 582, 8, 88); for (const px of [-8, 8]) { ctx.fillStyle = '#9aa0b5'; } drawArch(0, 'START', '#06d6a0'); }
  // hurdles
  for (let j = 0; j < 3; j++) { const hx = HURD[j]; if (hx < L || hx > R) continue; const down = j === 1 && E.feb.trip !== undefined && tw > E.feb.trip + 0.05;
    const tip = (y) => down ? [hx + 40, y - 8] : [hx, y - 46];
    ctx.strokeStyle = '#7c8296'; ctx.lineWidth = 5; ctx.lineCap = 'round'; for (const y of [592, 664]) { const q = tip(y); ctx.beginPath(); ctx.moveTo(hx, y); ctx.lineTo(q[0], q[1]); ctx.stroke(); }
    const a = tip(592), b = tip(664); ctx.beginPath(); ctx.moveTo(a[0] - 5, a[1] - 6); ctx.lineTo(a[0] + 5, a[1] + 4); ctx.lineTo(b[0] + 5, b[1] + 4); ctx.lineTo(b[0] - 5, b[1] - 6); ctx.closePath(); fillStroke('#e8413c', 2.5);
    ctx.strokeStyle = '#fffdf6'; ctx.lineWidth = 4; for (const q of [0.3, 0.7]) { const m = L2(a, b, q); ctx.beginPath(); ctx.moveTo(m[0], m[1] - 5); ctx.lineTo(m[0], m[1] + 3); ctx.stroke(); } }
  // the slime stones
  if (P1 > L && P0 < R) for (const sx of STONES) { const sink = sx === 1650 && E.dec.crack !== undefined ? 160 * inQ(seg(tw, E.dec.crack + 0.2, E.dec.crack + 1.4, lin)) : 0, crack = sx === 1650 && E.dec.crack !== undefined && tw > E.dec.crack;
    ctx.save(); ctx.translate(0, sink); ctx.beginPath(); ctx.rect(sx - 26, 626, 52, 140); fillStroke('#8d8a99', 3); ctx.beginPath(); ctx.ellipse(sx, 626, 26, 44, 0, 0, 2 * PI); fillStroke('#b7b3c4', 3);
    if (crack) { ctx.strokeStyle = OUT; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(sx - 4, 586); ctx.lineTo(sx + 6, 612); ctx.lineTo(sx - 6, 640); ctx.lineTo(sx + 4, 666); ctx.stroke(); } ctx.restore(); }
  // the sweeper bridge: garages at both ends
  for (const gx of [RMIN - 30, 2990]) if (gx > L - 100 && gx < R + 100) { roundRect(gx - 34, 520, 68, 70, 8); fillStroke('#3a3150', 3); ctx.fillStyle = '#1b1430'; ctx.fillRect(gx - 22, 548, 44, 42); ctx.fillStyle = '#ffcf33'; ctx.fillRect(gx - 34, 520, 68, 8); }
  // the bounce wall
  if (TX > L - 300 && TX < R + 300) {
    const dip = ORDER.reduce((s, k) => s + bump(xAt(k, tw), TX - 40, TX - 10, TX + 20) * (E[k].out === undefined || tw < E[k].out ? 1 : 0), 0);
    ctx.fillStyle = '#3a3150'; ctx.fillRect(TX - 42, 626, 6, 34); ctx.fillRect(TX + 36, 626, 6, 34);
    ctx.beginPath(); ctx.ellipse(TX, 626 + 8 * Math.min(1, dip), 46, 30, 0, 0, 2 * PI); fillStroke('#2f7fe0', 3); ctx.strokeStyle = '#ffcf33'; ctx.lineWidth = 4; ctx.beginPath(); ctx.ellipse(TX, 626 + 8 * Math.min(1, dip), 46, 30, 0, 0, 2 * PI); ctx.stroke();
    ctx.beginPath(); ctx.rect(WALLX, 466, WALLW, 300); fillStroke('#e07a3c', 3); ctx.strokeStyle = '#b5552a'; ctx.lineWidth = 2; for (let y = 486; y < 760; y += 20) { ctx.beginPath(); ctx.moveTo(WALLX, y); ctx.lineTo(WALLX + WALLW, y); ctx.stroke(); }
    ctx.beginPath(); ctx.rect(WALLX - 4, 462, WALLW + 8, 12); fillStroke('#ffcf33', 2.5); }
  // the finish arch and the photo-finish camera
  if (FX > L - 200 && FX < R + 200) { ctx.save(); ctx.beginPath(); ctx.rect(FX - 4, 582, 8, 88); ctx.clip(); for (let y = 582; y < 670; y += 8) for (const dx of [0, 4]) { ctx.fillStyle = ((y / 8 + dx / 4) % 2) ? '#1b1430' : '#fffdf6'; ctx.fillRect(FX - 4 + dx, y, 4, 8); } ctx.restore(); drawArch(FX, 'FINISH', '#ff5fa8'); }
}
function drawArch(x, word, col) {
  ctx.fillStyle = '#e8e2f5'; ctx.strokeStyle = OUT; ctx.lineWidth = 3; for (const y of [600]) { ctx.beginPath(); ctx.rect(x - 7, 330, 14, y - 330); ctx.fill(); ctx.stroke(); }
  ctx.beginPath(); ctx.rect(x - 70, 318, 140, 46); fillStroke(col, 3.5); ctx.save(); ctx.beginPath(); ctx.rect(x - 70, 318, 140, 8); ctx.clip(); for (let i = 0; i < 18; i++) { ctx.fillStyle = i % 2 ? '#1b1430' : '#fffdf6'; ctx.fillRect(x - 70 + i * 8, 318, 8, 8); } ctx.restore();
  ctx.font = '900 26px "Trebuchet MS", Verdana, sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#fffdf6'; ctx.lineWidth = 5; ctx.strokeStyle = '#1b1430'; ctx.strokeText(word, x, 345); ctx.fillText(word, x, 345);
}
function archFront(x) { ctx.fillStyle = '#e8e2f5'; ctx.strokeStyle = OUT; ctx.lineWidth = 3; ctx.beginPath(); ctx.rect(x - 7, 364, 14, 670 - 364); ctx.fill(); ctx.stroke(); }
function drawCart(x) { roundRect(x - 20, 640, 40, 14, 4); fillStroke('#3a3150', 2.5); ctx.fillStyle = '#ffcf33'; blob(x - 12, 654, 4); blob(x + 12, 654, 4); }
function drawRoller(x, y, dir, t) {
  ctx.save(); ctx.globalAlpha = 0.6; ctx.strokeStyle = '#fffdf6'; ctx.lineWidth = 4; ctx.lineCap = 'round';
  for (let i = 0; i < 3; i++) { const yy = y - 12 + i * 10; ctx.beginPath(); ctx.moveTo(x - dir * (26 + i * 6), yy); ctx.lineTo(x - dir * (64 + i * 16), yy); ctx.stroke(); } ctx.restore();
  roundRect(x - 18, y - 60, 36, 60, 12); fillStroke('#e8413c', 3); ctx.fillStyle = '#fffdf6'; ctx.fillRect(x - 16, y - 46, 32, 7); ctx.fillRect(x - 16, y - 26, 32, 7);
  ctx.beginPath(); ctx.ellipse(x, y, 18, 18, 0, 0, 2 * PI); fillStroke('#fffdf6', 3);
  ctx.save(); ctx.translate(x, y); ctx.rotate(dir * t * 14); ctx.fillStyle = '#e8413c'; for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, 15, i * 2 * PI / 3, i * 2 * PI / 3 + 0.9); ctx.closePath(); ctx.fill(); } ctx.restore();
  ctx.fillStyle = '#ffcf33'; blob(x, y, 5); ctx.strokeStyle = OUT; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(x, y, 5, 0, 2 * PI); ctx.stroke();
}
function drawSlime(t) {
  const L = viewL() - 100, R = viewR() + 100, g = ctx.createLinearGradient(0, SLIME, 0, SLIME + 260); g.addColorStop(0, '#9ef04a'); g.addColorStop(1, '#3f9e24'); ctx.fillStyle = g;
  const sy = x => SLIME + 4 * Math.sin(x * 0.045 + t * 3) + 2 * Math.sin(x * 0.11 - t * 4);
  ctx.beginPath(); ctx.moveTo(L, SLIME + 400); for (let x = Math.floor(L / 12) * 12; x <= R; x += 12) ctx.lineTo(x, sy(x)); ctx.lineTo(R, SLIME + 400); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = '#d9ffb0'; ctx.lineWidth = 4; ctx.beginPath(); for (let x = Math.floor(L / 12) * 12; x <= R; x += 12) ctx.lineTo(x, sy(x)); ctx.stroke();
  ctx.strokeStyle = 'rgba(40,120,20,.5)'; ctx.lineWidth = 3; for (let i = Math.floor(L / 70); i < R / 70; i++) { const ph = (t * 0.6 + hash(i) ) % 1, x = i * 70 + 20, y = SLIME + 30 + 120 * hash(i + 1); ctx.globalAlpha = 1 - ph; ctx.beginPath(); ctx.arc(x, y, 3 + 8 * ph, 0, 2 * PI); ctx.stroke(); ctx.globalAlpha = 1; }
}
function splashFx(t) {
  for (const k of OUT_ORDER) { const t0 = LANDS[k].t, q = (t - t0) / 0.8; if (q < 0 || q > 1) continue; const x = LANDS[k].x;
    for (let i = 0; i < 12; i++) { const vx = (i - 5.5) * 22 * (0.6 + hash(i + 3)), vy = -(240 + 200 * hash(i + 11)) * (k === 'apr' ? 0.4 : 1), xx = x + vx * q, yy = SLIME + vy * q + 520 * q * q;
      ctx.fillStyle = `rgba(150,240,80,${1 - q})`; blob(xx, yy, 7 * (1 - q) + 3); } }
}
function butterfly(tw) {                         // flies in from the left for May
  const s0 = E.may.stop; if (s0 === undefined || tw < s0 - 2.2 || tw > s0 + 3.2) return; const x0 = xAt('may', s0);
  const u = tw - (s0 - 2.2), x = kfE([[0, x0 - 330], [2.2, x0 + 40], [3.7, x0 + 50], [5.4, x0 + 110]], u) + 10 * Math.sin(u * 5), y = kfE([[0, 430], [2.2, 520], [3.7, 520], [5.4, 600]], u) + 12 * Math.sin(u * 7);
  const fl = Math.abs(Math.sin(tw * 22)); ctx.save(); ctx.translate(x, y); ctx.fillStyle = '#ffb3de'; ctx.strokeStyle = OUT; ctx.lineWidth = 2;
  for (const sd of [-1, 1]) { ctx.beginPath(); ctx.ellipse(sd * 7 * fl, -3, 8 * fl + 1, 10, sd * 0.4, 0, 2 * PI); ctx.fill(); ctx.stroke(); } ctx.fillStyle = OUT; ctx.fillRect(-1.5, -9, 3, 16); ctx.restore();
}
function confetti(tw) {
  const cols = ['#ffcf33', '#ef476f', '#06d6a0', '#3fa9f5', '#ff8a16', '#a47cf0', '#fffdf6'];
  for (let i = 0; i < 90; i++) { const side = i % 2 ? 1 : -1, t0 = PF + 0.05 + (i % 9) * 0.02 + (i >= 45 ? 0.9 : 0), q = tw - t0; if (q < 0 || q > 4) continue;
    const vx = side * (60 + 200 * hash(i)), vy = -(260 + 260 * hash(i + 9)), drag = 1 / (1 + q * 0.9), x = FX + side * 70 + vx * q * drag, y = 330 + vy * q * drag + 300 * q * q;
    if (y > SLIME) continue; ctx.save(); ctx.translate(x + 10 * Math.sin(q * 6 + i), y); ctx.rotate(q * 9 + i); ctx.fillStyle = cols[i % cols.length]; ctx.fillRect(-5, -3, 10, 6); ctx.restore(); }
}

// ----------------------------------------------- words and the show's graphics
const FONT = s => `900 ${s}px "Trebuchet MS", Verdana, sans-serif`;
function bubble(txt, anchor, t, t0, t1, col, size = 21) {
  if (t0 === undefined || isNaN(t0) || t < t0 || t > t1) return; const k = outBack(seg(t, t0, t0 + 0.22, lin)) * (1 - seg(t, t1 - 0.12, t1));
  ctx.save(); ctx.font = FONT(size); const lines = txt.split('\n'), w = Math.max(...lines.map(l => ctx.measureText(l).width)) + 26, h = lines.length * (size + 4) + 16;
  let x = clamp(anchor[0], w / 2 + 8, W - w / 2 - 8), y = Math.max(anchor[1] - 46 - h / 2, 172 + h / 2);
  ctx.translate(x, y); ctx.scale(k, k);
  ctx.fillStyle = '#fffdf6'; ctx.strokeStyle = col; ctx.lineWidth = 4; roundRect(-w / 2, -h / 2, w, h, 12); ctx.fill(); ctx.stroke();
  const tx = clamp(anchor[0] - x, -w / 2 + 16, w / 2 - 16); ctx.beginPath(); ctx.moveTo(tx - 9, h / 2 - 1); ctx.lineTo(tx + 9, h / 2 - 1); ctx.lineTo(tx + (anchor[0] - x - tx) * 0.3, h / 2 + 16); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#fffdf6'; ctx.fillRect(tx - 7, h / 2 - 5, 14, 5);
  ctx.fillStyle = '#1b1820'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; lines.forEach((l, i) => ctx.fillText(l, 0, (i - (lines.length - 1) / 2) * (size + 4)));
  ctx.restore();
}
function banner(t, t0, t1, big, sub, col = '#ffcf33', y = 236, bigSize = 40) {
  if (t < t0 || t > t1) return; const k = outBack(seg(t, t0, t0 + 0.35, lin)), out = seg(t, t1 - 0.25, t1, lin);
  ctx.save(); ctx.translate(W / 2 - 600 * out, y); ctx.scale(k, k); const hh = sub ? 108 : 76;
  ctx.fillStyle = 'rgba(32,18,70,.92)'; roundRect(-240, -hh / 2, 480, hh, 16); ctx.fill(); ctx.strokeStyle = col; ctx.lineWidth = 5; ctx.stroke();
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = FONT(bigSize); ctx.fillStyle = col; ctx.fillText(big, 0, sub ? -18 : 2);
  if (sub) { ctx.font = FONT(23); ctx.fillStyle = '#f2ecff'; ctx.fillText(sub, 0, 26); }
  ctx.restore();
}
function caption(t, txt, t0, t1, y, hi, hiCol, size = 40) {
  if (t < t0 || t > t1) return; const s = outBack(seg(t, t0, t0 + 0.3, lin)) * (1 - seg(t, t1 - 0.2, t1));
  ctx.save(); ctx.translate(W / 2, y); ctx.scale(s, s); ctx.font = FONT(size); ctx.textBaseline = 'middle'; ctx.textAlign = 'left'; ctx.lineJoin = 'round';
  const parts = txt.split(hi), wds = [[parts[0], '#fffdf6'], [hi, hiCol], [parts[1] || '', '#fffdf6']], tw = wds.reduce((s2, p) => s2 + ctx.measureText(p[0]).width, 0);
  let x = -tw / 2; for (const [w2, c] of wds) { ctx.lineWidth = 9; ctx.strokeStyle = '#1b1430'; ctx.strokeText(w2, x, 0); ctx.fillStyle = c; ctx.fillText(w2, x, 0); x += ctx.measureText(w2).width; }
  ctx.restore();
}
const RANK = [['feb', PF], ['oct', PF + 0.001], ['jan', 50.3], ['mar', 52.2]];
function hud(tw, t) {
  ctx.save(); ctx.fillStyle = 'rgba(32,18,70,.9)'; roundRect(6, 6, W - 12, 100, 16); ctx.fill(); ctx.strokeStyle = '#ffcf33'; ctx.lineWidth = 3; ctx.stroke();
  ORDER.forEach((k, i) => { const c = M[k], x = 30 + i * 43.6, y = 34, out = OUT_AT[k] !== undefined && tw > OUT_AT[k] + 0.15, oa = OUT_AT[k] || 99, s = 1 + 0.25 * bump(tw, oa, oa + 0.15, oa + 0.4) + 0.3 * bump(t, 2.0 + i * 0.16, 2.12 + i * 0.16, 2.4 + i * 0.16);
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.beginPath(); ctx.arc(0, 0, 19, 0, 2 * PI); ctx.fillStyle = out ? '#4a4460' : c.col; ctx.fill(); ctx.strokeStyle = out ? '#2a2440' : '#fffdf6'; ctx.lineWidth = 3; ctx.stroke();
    ctx.font = FONT(13); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = out ? '#857f9c' : darkTxt(k) ? '#1b1430' : '#fff'; ctx.fillText(c.name, 0, 1);
    if (out) { const q = outBack(seg(tw, oa + 0.15, oa + 0.45, lin)); ctx.scale(q, q); ctx.strokeStyle = '#ff3b30'; ctx.lineWidth = 5; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(-12, -12); ctx.lineTo(12, 12); ctx.moveTo(12, -12); ctx.lineTo(-12, 12); ctx.stroke(); }
    ctx.restore();
    if (k === 'feb' && t > PF + 2.4) { const q = outBack(seg(t, PF + 2.4, PF + 2.8, lin)); ctx.save(); ctx.translate(x, y - 24); ctx.scale(q, q); drawCrown(0, 0, 0.32, 0); ctx.restore(); } });
  // the race bar: where every month is on the course
  const bx0 = 26, bx1 = 392, by = 80; ctx.strokeStyle = '#5a4a8a'; ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(bx0, by); ctx.lineTo(bx1, by); ctx.stroke();
  ctx.save(); ctx.beginPath(); ctx.rect(bx1 - 6, by - 10, 12, 20); ctx.clip(); for (let i = 0; i < 6; i++) for (let j = 0; j < 3; j++) { ctx.fillStyle = (i + j) % 2 ? '#1b1430' : '#fffdf6'; ctx.fillRect(bx1 - 6 + j * 4, by - 10 + i * 4, 4, 4); } ctx.restore();
  const alive = ORDER.filter(k => !(OUT_AT[k] !== undefined && tw > OUT_AT[k] + 0.15)).map(k => [k, clamp(xAt(k, tw) / FX, 0, 1)]).sort((a, b) => a[1] - b[1]);
  alive.forEach(([k, q], i) => { const x = lerp(bx0, bx1, q); ctx.fillStyle = M[k].col; ctx.strokeStyle = '#fffdf6'; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(x, by + (i % 2 ? 5 : -5), 7, 0, 2 * PI); ctx.fill(); ctx.stroke(); });
  const n = left(tw), pulse = OUT_ORDER.reduce((s, k) => s + bump(tw, OUT_AT[k] + 0.15, OUT_AT[k] + 0.3, OUT_AT[k] + 0.6), 0);
  ctx.translate(466, 80); ctx.scale(1 + 0.18 * pulse, 1 + 0.18 * pulse); ctx.fillStyle = '#1b1430'; roundRect(-56, -15, 112, 30, 15); ctx.fill(); ctx.strokeStyle = '#fffdf6'; ctx.lineWidth = 2.5; ctx.stroke();
  ctx.font = FONT(19); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#fffdf6'; ctx.fillText(`${n} LEFT`, 0, 1);
  ctx.restore();
}
function ticker(tw) {
  let cur = null; for (const k of OUT_ORDER) { const a = OUT_AT[k] + 0.12; if (tw >= a && tw < a + 1.6) cur = k; } if (!cur) return;
  const a = OUT_AT[cur] + 0.12, s = outBack(seg(tw, a, a + 0.22, lin)) * (1 - seg(tw, a + 1.4, a + 1.6)), c = M[cur];
  ctx.save(); ctx.translate(W / 2, 136); ctx.scale(s, s); ctx.font = FONT(26); const w1 = ctx.measureText(c.full).width, w2 = ctx.measureText(' IS OUT!').width, w = w1 + w2 + 30;
  ctx.fillStyle = 'rgba(32,18,70,.94)'; roundRect(-w / 2, -21, w, 42, 12); ctx.fill(); ctx.strokeStyle = '#ff3b30'; ctx.lineWidth = 4; ctx.stroke();
  ctx.textBaseline = 'middle'; ctx.textAlign = 'left'; ctx.fillStyle = c.col; ctx.fillText(c.full, -w / 2 + 15, 1); ctx.fillStyle = '#ff5a4f'; ctx.fillText(' IS OUT!', -w / 2 + 15 + w1, 1); ctx.restore();
}
function title(t) {
  if (t > 4.4) return; const s = outBack(seg(t, 0.05, 0.4, lin)), out = seg(t, 4.1, 4.4, lin);
  ctx.save(); ctx.globalAlpha = 1 - out; ctx.translate(W / 2, 236); ctx.scale(s, s);
  ctx.fillStyle = 'rgba(32,18,70,.93)'; roundRect(-240, -84, 480, 168, 20); ctx.fill(); ctx.strokeStyle = '#ffcf33'; ctx.lineWidth = 6; ctx.stroke();
  ctx.textBaseline = 'middle'; ctx.font = FONT(52); const word = 'BIRTHDAY BATTLE', w = ctx.measureText(word).width; let x = -w / 2; ctx.textAlign = 'left';
  const rb = ['#ff5fa8', '#ffcf33', '#46d63a', '#3fa9f5', '#a47cf0', '#ff8a16'];
  [...word].forEach((ch, i) => { ctx.fillStyle = ch === ' ' ? '#fff' : rb[i % rb.length]; ctx.lineWidth = 7; ctx.strokeStyle = '#1b1430'; ctx.strokeText(ch, x, -36 + 3 * Math.sin(t * 6 + i)); ctx.fillText(ch, x, -36 + 3 * Math.sin(t * 6 + i)); x += ctx.measureText(ch).width; });
  ctx.textAlign = 'center'; ctx.font = FONT(34); ctx.fillStyle = '#ffcf33'; ctx.fillText('THE RACE', 0, 14); ctx.font = FONT(22); ctx.fillStyle = '#fffdf6'; ctx.fillText('12 MONTHS. 1 FINISH LINE.', 0, 52);
  ctx.restore();
}
function countdown(t) {
  const steps = [['3', 1.6, '#fffdf6'], ['2', 2.5, '#fffdf6'], ['1', 3.4, '#fffdf6'], ['GO!', GO, '#46d63a']];
  for (const [txt, a, col] of steps) popText(txt, W / 2, 470, t, a, a + (txt === 'GO!' ? 1.0 : 0.85), txt === 'GO!' ? 110 : 96, col);
}
function photoFinish(t) {
  if (t < PF || t > PF + 3.6) return;
  const fl = 1 - seg(t, PF, PF + 0.35, lin); ctx.save(); ctx.fillStyle = `rgba(255,255,255,${0.9 * fl})`; ctx.fillRect(0, 0, W, H);
  const k = seg(t, PF + 0.2, PF + 0.6) * (1 - seg(t, PF + 3.1, PF + 3.6)); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = `rgba(255,226,170,${0.85 * k})`; ctx.fillRect(0, 0, W, H); ctx.globalCompositeOperation = 'source-over';
  if (k > 0) { ctx.strokeStyle = `rgba(20,10,40,${k})`; ctx.lineWidth = 14; ctx.strokeRect(10, 120, W - 20, H - 260); const ln = toS([FX, 0])[0]; ctx.strokeStyle = `rgba(255,59,48,${k})`; ctx.lineWidth = 3; ctx.setLineDash([10, 8]); ctx.beginPath(); ctx.moveTo(ln, 130); ctx.lineTo(ln, H - 150); ctx.stroke(); ctx.setLineDash([]); }
  ctx.restore();
  banner(t, PF + 0.35, PF + 2.0, 'PHOTO FINISH...', null, '#ffcf33', 190, 44);
  if (t > PF + 1.5 && t < PF + 3.4 && FEB_HEART) { const q = outBack(seg(t, PF + 1.5, PF + 1.8, lin)), [hx, hy] = FEB_HEART; ctx.save(); ctx.globalAlpha = 1 - seg(t, PF + 3.1, PF + 3.4);
    ctx.strokeStyle = '#ff3b7f'; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(hx - 4, hy, 30 * q, 0, 2 * PI); ctx.stroke();
    ctx.lineWidth = 5; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(hx + 60, hy - 110); ctx.lineTo(hx + 18, hy - 32); ctx.moveTo(hx + 18, hy - 32); ctx.lineTo(hx + 22, hy - 54); ctx.moveTo(hx + 18, hy - 32); ctx.lineTo(hx + 40, hy - 42); ctx.stroke(); ctx.restore(); }
  banner(t, PF + 2.0, PF + 3.5, 'FEBRUARY WINS...', 'BY A HEART!', '#ff5fa8', 190, 44);
}
function endCard(T) {
  const k = seg(T, FREEZE, FREEZE + 0.4, lin);
  ctx.save(); ctx.fillStyle = `rgba(20,10,44,${0.62 * k})`; ctx.fillRect(0, 0, W, H);
  const s = outBack(seg(T, FREEZE + 0.15, FREEZE + 0.55, lin)); ctx.translate(W / 2, 520); ctx.scale(s, s);
  ctx.fillStyle = 'rgba(32,18,70,.96)'; roundRect(-230, -200, 460, 400, 22); ctx.fill(); ctx.strokeStyle = '#ffcf33'; ctx.lineWidth = 6; ctx.stroke();
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.font = FONT(24); ctx.fillStyle = '#d9cfff'; ctx.fillText('THE RACE WINNER', 0, -156);
  drawCrown(0, -118, 0.55, 0);
  ctx.font = FONT(60); ctx.lineWidth = 8; ctx.strokeStyle = '#1b1430'; ctx.strokeText('FEBRUARY', 0, -64); ctx.fillStyle = M.feb.col; ctx.fillText('FEBRUARY', 0, -64);
  ctx.font = FONT(20); ctx.fillStyle = '#d9cfff'; ctx.fillText('2nd OCTOBER   3rd JANUARY   4th MARCH', 0, -18);
  ctx.fillStyle = '#5a4a8a'; ctx.fillRect(-180, 6, 360, 3);
  ctx.font = FONT(36); ctx.fillStyle = '#fffdf6'; ctx.fillText('WHAT MONTH', 0, 52); ctx.fillText('ARE YOU?', 0, 94);
  const b = 4 * Math.sin(T * 7); ctx.font = FONT(30); ctx.fillStyle = '#ffcf33'; ctx.fillText('COMMENT YOUR MONTH', 0, 146 + b);
  ctx.fillStyle = '#ffcf33'; ctx.beginPath(); ctx.moveTo(-14, 170 + b); ctx.lineTo(14, 170 + b); ctx.lineTo(0, 188 + b); ctx.closePath(); ctx.fill();
  ctx.restore();
}

// ======================================================= one frame
const HOLD = 3.6;                                          // the photo finish holds the world still
const worldT = t => t < PF ? t : t < PF + HOLD ? PF : t - HOLD;
function frame(T) {
  const t = Math.min(T, FREEZE), tw = worldT(t);
  ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.fillStyle = '#5fc2ff'; ctx.fillRect(0, 0, W, H);
  CAM = camAt(tw, t);
  let shk = 0; for (const k of OUT_ORDER) { shk += 4 * Math.max(0, 1 - (tw - OUT_AT[k]) / 0.4) * (tw >= OUT_AT[k] ? 1 : 0); shk += 3 * Math.max(0, 1 - (tw - LANDS[k].t) / 0.35) * (tw >= LANDS[k].t ? 1 : 0); }
  shk += 4 * Math.max(0, 1 - Math.abs(tw - GO) / 0.3);
  const P = {}; for (const k of ORDER) P[k] = poseOf(k, tw);
  ctx.save(); ctx.translate(shk * Math.sin(t * 91), shk * Math.cos(t * 77));
  ctx.save(); camT();
  drawBack(tw); drawCourse(tw);
  for (let j = 0; j < 2; j++) { const x = rollX(j, tw); if (x !== null && x < 2990) drawCart(x); }
  if (tw > 47 && tw < 49.0) { }
  const order = ORDER.filter(k => P[k].layer === 'run').sort((a, b) => M[a].row - M[b].row);
  for (const k of order) drawPlayer(k, P[k], tw);
  for (let j = 0; j < 2; j++) { const x = rollX(j, tw); if (x !== null && x < 2990) drawRoller(x, 632, -1, tw); }
  if (FX > viewL() - 100 && FX < viewR() + 100) { if (tw < PF) { ctx.strokeStyle = '#ff3b30'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(FX, 566); ctx.lineTo(FX, 660); ctx.stroke(); } }
  if (tw > CLOVER_T - 0.1 && tw < 52) { const q = seg(tw, CLOVER_T, CLOVER_T + 0.5, lin), x0 = xAt('mar', CLOVER_T) + 6, x = x0 - 40 * q, y = lerp(ROWY[M.mar.row] - 130, ROWY[M.mar.row] - 6, q * q) - 30 * Math.sin(PI * q); ctx.save(); ctx.translate(x, y); ctx.rotate(q * 5); ctx.fillStyle = '#3fc43a'; for (const [dx, dy] of [[-4, -4], [4, -4], [-4, 4], [4, 4]]) blob(dx, dy, 4.5); ctx.restore(); }
  butterfly(tw);
  for (const k of ORDER) if (P[k].layer === 'fly') drawPlayer(k, P[k], tw);
  for (const k of ORDER) if (P[k].layer === 'slime') drawPlayer(k, P[k], tw);
  drawSlime(tw); splashFx(tw); confetti(tw);
  for (const k of order) if (tw < PF - 0.05 && !(tw > 20 && E[k].out !== undefined)) tagFor(k, P[k]);
  ctx.restore(); ctx.restore();
  // words
  const hd = k => P[k] ? toS(headOfP(k, P[k])) : [W / 2, 400], C = k => M[k].col, ev = k => E[k];
  title(t); countdown(t);
  caption(t, 'FIND YOUR MONTH!', 1.4, 4.3, 900, 'MONTH', '#ffcf33', 42);
  bubble('WAIT! MY\nCOOKIE!', hd('dec'), tw, 4.5, 5.6, C('dec'));
  banner(tw, 6.0, 7.7, 'OBSTACLE 1: HURDLES', 'FALL IN THE SLIME = OUT', '#ffcf33', 236, 38);
  bubble('TOO EASY!', hd('jul'), tw, 8.6, 9.6, C('jul'));
  bubble('WAIT! SELFIE\nFIRST!', hd('feb'), tw, ev('feb').selfie, ev('feb').selfie + 1.2, C('feb'));
  popText('OOF!', toS([xAt('feb', ev('feb').trip + 0.4), 560])[0], toS([0, 560])[1], tw, ev('feb').trip + 0.3, ev('feb').trip + 1.1, 46, '#ff5fa8');
  bubble('MY PHONE!\nI MEAN... OW!', hd('feb'), tw, ev('feb').trip + 0.8, ev('feb').trip + 1.9, C('feb'));
  banner(tw, 13.0, 14.7, 'OBSTACLE 2: SLIME STONES', 'HOP STONE TO STONE', '#9ef04a', 236, 34);
  bubble('TOO COOL TO\nLOOK DOWN', hd('jun'), tw, ev('jun').hang - 1.2, ev('jun').hang + 0.1, C('jun'));
  bubble('...UH OH.', hd('jun'), tw, ev('jun').hang + 0.15, ev('jun').out, C('jun'), 24);
  bubble('OOH! A\nBUTTERFLY!', hd('may'), tw, ev('may').stop + 0.1, ev('may').stop + 1.5, C('may'));
  popText('CRACK!', toS([1650, 560])[0], toS([0, 560])[1], tw, ev('dec').crack, ev('dec').crack + 0.8, 46, '#fffdf6');
  bubble('TOO MANY\nCOOKIES...', hd('dec'), tw, ev('dec').crack + 0.15, ev('dec').out + 0.1, C('dec'));
  banner(tw, 26.5, 28.2, 'OBSTACLE 3: THE SWEEPER', 'JUMP IT!', '#3fe0ff', 236, 34);
  bubble('UMBRELLA\nSHIELD!', hd('apr'), tw, ev('apr').out - 1.55, ev('apr').out - 0.75, C('apr'));
  bubble('WHEEEE!', hd('apr'), tw, ev('apr').out + 0.4, ev('apr').out + 1.5, C('apr'), 24);
  bubble('BAG... TOO\nHEAVY...', hd('sep'), tw, ev('sep').out - 0.6, ev('sep').out + 0.1, C('sep'));
  bubble('MY SCARF!!', hd('nov'), tw, ev('nov').out + 0.05, ev('nov').out + 0.9, C('nov'), 24);
  banner(tw, 34.0, 35.7, 'OBSTACLE 4: BOUNCE WALL', 'BOUNCE OVER IT!', '#ff7ab8', 236, 34);
  bubble('WATCH THIS\nFLIP!', hd('jul'), tw, ev('jul').out - 1.6, ev('jul').out - 0.4, C('jul'));
  popText('SPLAT!', toS([WALLX - 30, 0])[0], toS([0, 470])[1], tw, ev('jul').out, ev('jul').out + 0.8, 50, '#ff5a3c');
  bubble('MADE IT!', hd('aug'), tw, ev('aug').top + 0.05, ev('aug').top + 0.5, C('aug'), 22);
  bubble('WHOA WHOA\nWHOAAA!', hd('aug'), tw, ev('aug').top + 0.55, ev('aug').out + 0.2, C('aug'));
  { const xm = TX + 170; const tm = (() => { for (let s = 30; s < 44; s += 0.02) if (xAt('mar', s) > xm) return s; return 99; })(); popText('LUCKY!', toS([xm, 0])[0], toS([0, 330])[1], tw, tm - 0.3, tm + 0.7, 50, '#46d63a'); }
  banner(tw, 42.0, 43.8, 'FINAL SPRINT!', '4 MONTHS LEFT', '#ffcf33', 236, 44);
  bubble('HI MOM! I\'M\nCOMING!', hd('feb'), tw, 44.6, 45.9, C('feb'));
  bubble('THE WIN IS\nMINE!', hd('oct'), tw, 46.2, 47.4, C('oct'));
  bubble('NOT MY\nCLOVER!', hd('mar'), tw, CLOVER_T + 0.1, E.mar.trip + 0.6, C('mar'));
  popText('SO CLOSE!', toS([FX - 60, 0])[0], toS([0, 520])[1], tw, E.mar.trip + 0.15, PF - 0.02, 40, '#46d63a');
  photoFinish(t);
  bubble('I WON!!\nHI MOM!!', hd('feb'), tw, PF + 0.05, PF + 0.9, C('feb'));
  bubble("NO WAY! MY HAT\nWAS FIRST!", hd('oct'), tw, PF + 0.95, PF + 1.9, C('oct'));
  bubble('BRRR-ONZE!', hd('jan'), tw, PF + 1.95, PF + 2.6, C('jan'), 22);
  bubble("4th STILL\nCOUNTS!", hd('mar'), tw, PF + 2.65, 52.9, C('mar'));
  for (const k of OUT_ORDER) popText('SPLASH!', toS([LANDS[k].x, 0])[0], toS([0, SLIME - 60])[1], tw, LANDS[k].t, LANDS[k].t + 0.6, 34, '#9ef04a');
  ticker(tw); hud(tw, t);
  if (T >= FREEZE) endCard(T);
}
