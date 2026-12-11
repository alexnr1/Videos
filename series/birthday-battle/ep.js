// ======================================================= BIRTHDAY BATTLE. Episode 1: THE SWEEPER (original)
// Twelve players, one for each birthday month. A padded roller sweeps two platforms: jump it, duck it, or SPLASH into the slime.
const SC0 = 0.7, TIER = [440, 730], SLIME = 866, XS = [70, 150, 230, 310, 390, 470], LAG = 0.55;
const M = {
  jan: { col: '#3fa9f5', dk: '#2378b8', s: 0.94, name: 'JAN', full: 'JANUARY', tier: 0, i: 0, f: 1 },
  feb: { col: '#ff5fa8', dk: '#c63f80', s: 0.95, name: 'FEB', full: 'FEBRUARY', tier: 0, i: 1, f: 1 },
  mar: { col: '#46b83a', dk: '#2c8424', s: 1.0, name: 'MAR', full: 'MARCH', tier: 0, i: 2, f: 1 },
  apr: { col: '#1fb0a6', dk: '#147b74', s: 0.97, name: 'APR', full: 'APRIL', tier: 0, i: 3, f: -1 },
  may: { col: '#a47cf0', dk: '#7151c2', s: 0.93, name: 'MAY', full: 'MAY', tier: 0, i: 4, f: -1 },
  jun: { col: '#e8a800', dk: '#b07f00', s: 1.05, name: 'JUN', full: 'JUNE', tier: 0, i: 5, f: -1 },
  jul: { col: '#ef3f37', dk: '#ad2a24', s: 1.0, name: 'JUL', full: 'JULY', tier: 1, i: 0, f: 1 },
  aug: { col: '#ff8a16', dk: '#c4680c', s: 0.98, name: 'AUG', full: 'AUGUST', tier: 1, i: 1, f: 1 },
  sep: { col: '#3462d4', dk: '#214397', s: 0.96, name: 'SEP', full: 'SEPTEMBER', tier: 1, i: 2, f: 1 },
  oct: { col: '#8749d6', dk: '#5a3098', s: 1.02, name: 'OCT', full: 'OCTOBER', tier: 1, i: 3, f: -1 },
  nov: { col: '#b65e2c', dk: '#82401b', s: 1.0, name: 'NOV', full: 'NOVEMBER', tier: 1, i: 4, f: -1 },
  dec: { col: '#12945d', dk: '#0b6a42', s: 1.07, name: 'DEC', full: 'DECEMBER', tier: 1, i: 5, f: -1 },
};
const ORDER = Object.keys(M);
const blob = (x, y, r) => { ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * PI); ctx.fill(); };
function kfE(keys, t) { if (t <= keys[0][0]) return keys[0][1]; for (let i = 1; i < keys.length; i++) if (t < keys[i][0]) { const [a, va] = keys[i - 1], [b, vb] = keys[i]; return lerp(va, vb, sm((t - a) / (b - a))); } return keys[keys.length - 1][1]; }

// ----------------------------------------------- the sweeper: each pass rolls across both platforms (the bottom one a beat later)
const PASSES = [
  { a: -0.95, d: 1.9, dir: 1, bars: [['low', 0]] },                    // cold open: it's already coming
  { a: 7.6, d: 2.6, dir: 1, bars: [['low', 0]] },                      // round 1
  { a: 11.4, d: 2.2, dir: -1, bars: [['low', 0]] },
  { a: 16.4, d: 3.0, dir: 1, bars: [['high', 0]] },                    // round 2: duck
  { a: 22.4, d: 2.6, dir: 1, bars: [['low', 0], ['high', 0.55]] },     // round 3: jump, then duck
  { a: 28.6, d: 1.6, dir: 1, bars: [['low', 0]] },                     // the final: fastest
];
const BAR_H = { low: 24, high: 131 };
const relX = (P, x) => P.dir > 0 ? (x + 40) / 620 : (580 - x) / 620;
const hitT = (P, tier, bi, x) => P.a + tier * LAG + P.bars[bi][1] + P.d * relX(P, x);
const barX = (P, tier, bi, t) => { const k = (t - P.a - tier * LAG - P.bars[bi][1]) / P.d; if (k < 0 || k > 1) return null; return P.dir > 0 ? -40 + 620 * k : 580 - 620 * k; };

// what each player does instead of the normal jump (low bar) or duck (high bar): 'pass:bar'
const REACT = {
  feb: { '1:0': 'none' }, dec: { '1:0': 'late' }, may: { '2:0': 'none' }, nov: { '2:0': 'scarf' },
  mar: { '3:0': 'lucky', '4:0': 'trip' }, apr: { '3:0': 'umbrella' }, oct: { '3:0': 'hat' }, jun: { '3:0': 'jumpWrong' },
  jul: { '4:0': 'flip', '4:1': 'none' }, sep: { '4:0': 'weak' }, aug: { '5:0': 'slip' },
};
const OUTS = [['feb', 1, 0, 0], ['dec', 1, 0, 0], ['may', 2, 0, 0], ['nov', 2, 0, 0.14], ['apr', 3, 0, 0], ['oct', 3, 0, 0.06], ['jun', 3, 0, 0],
  ['mar', 4, 0, 0], ['jul', 4, 1, 0], ['sep', 4, 0, 0], ['aug', 5, 0, 0]];
const OUT_AT = {}, OUT_DIR = {}, SLOTX = {}, LAND = {};
OUTS.forEach(([k, pi, bi, dt]) => { const c = M[k], P = PASSES[pi]; OUT_AT[k] = hitT(P, c.tier, bi, XS[c.i]) + dt; OUT_DIR[k] = P.dir; });
const OUT_ORDER = Object.keys(OUT_AT).sort((a, b) => OUT_AT[a] - OUT_AT[b]);
OUT_ORDER.forEach((k, i) => { SLOTX[k] = 42 + i * 45.6; });
const fallDur = k => k === 'apr' ? 4.0 : M[k].tier ? 0.62 : 0.95;
for (const k of OUT_ORDER) LAND[k] = OUT_AT[k] + fallDur(k);
const WIN_T = OUT_AT.aug + 0.2;
const left = t => 12 - OUT_ORDER.filter(k => t > OUT_AT[k] + 0.15).length;
const MAR_LUCKY = hitT(PASSES[3], 0, 0, XS[2]);
const CLOVER_T = 22.6;

// ----------------------------------------------- poses
const standAt = (x, fy, f, o = {}) => { const p = shiftPose(standPose(x, f, o), 0, fy - G); p.face = o.face || 'neutral'; p.fy = fy; return p; };
const IDLE_FACE = { jan: 'strain', feb: 'happy', mar: 'happy', apr: 'neutral', may: 'happy', jun: 'cool', jul: 'grin', aug: 'happy', sep: 'neutral', oct: 'sly', nov: 'neutral', dec: 'chew' };

function livePose(k, t) {
  const c = M[k], x0 = XS[c.i], base = TIER[c.tier], f = c.f;
  let x = x0, lift = 0, crouch = 2 * Math.sin(t * 2.1 + c.i * 1.7), lean = 0, face = IDLE_FACE[k], hands = null, spin = 0, headTilt = 0, extra = {};
  // personality
  if (k === 'jan') { x += 1.3 * Math.sin(t * 47); hands = p => [Hrel(p, 14, 30), Hrel(p, 18, 26)]; }
  if (k === 'feb' && t > 7.3 && t < 8.5) { face = 'kiss'; const ph = (t * 1.8) % 1; hands = p => [Hrel(p, -4, 64), ph < 0.5 ? Hrel(p, 16, -6) : Hrel(p, 44, -24)]; }
  if (k === 'mar' && t > CLOVER_T) { face = 'fear'; headTilt = 0.3; }
  if (k === 'apr') extra.umb = 'closed';
  if (k === 'may' && t > 10.9) { face = 'sleep'; headTilt = -0.25; hands = p => [Hrel(p, -4, 64), Hrel(p, 12, -40)]; }
  if (k === 'jun') { extra.shades = 0; hands = p => [Hrel(p, -16, 40), Hrel(p, 14, 40)]; }
  if (k === 'jul') hands = p => [Hrel(p, -4, 64), Hrel(p, 22, -34)];
  if (k === 'aug') { hands = p => [Hrel(p, -4, 64), Hrel(p, 16, -2)]; if ((t % 2.4) < 0.5) face = 'tongue'; if (t > 25.4) face = (t % 1.6) < 0.5 ? 'tongue' : 'strain'; }
  if (k === 'dec') { hands = p => [Hrel(p, -4, 64), Hrel(p, 16, 0)]; extra.mouthOpen = (t * 3) % 1 < 0.5; }
  // the sweeper
  for (let pi = 0; pi < PASSES.length; pi++) { const P = PASSES[pi];
    for (let bi = 0; bi < P.bars.length; bi++) {
      const kind = P.bars[bi][0], h = hitT(P, c.tier, bi, x0); if (t < h - 0.7 || t > h + 0.7) continue;
      const r = (REACT[k] || {})[pi + ':' + bi] || (kind === 'low' ? 'jump' : 'duck');
      const J = (hh, H) => { const kk = seg(t, hh - 0.32, hh + 0.28, lin); if (kk > 0 && kk < 1) { lift += H * Math.sin(PI * kk); hands = p => [Hrel(p, -26, -30), Hrel(p, 26, -36)]; if (face !== 'strain' || k !== 'sep') face = H > 30 ? 'o' : face; }
        crouch += 22 * bump(t, hh - 0.5, hh - 0.38, hh - 0.31) + 18 * bump(t, hh + 0.26, hh + 0.32, hh + 0.46); return kk; };
      const D = hh => { const d = envw(t, hh - 0.5, hh + 0.42, 0.2); if (d > 0) { crouch += 52 * d; lean += f * 0.6 * d; if (d > 0.5) { hands = p => [Hrel(p, 4, -18), Hrel(p, 14, -22)]; face = 'fear'; } } };
      if (r === 'jump' || r === 'scarf') J(h, 64);
      else if (r === 'weak') { J(h, 14); face = 'strain'; }
      else if (r === 'late') { crouch += 18 * seg(t, h - 0.14, h); if (t > h - 0.15) face = 'shock'; }
      else if (r === 'jumpWrong') J(h + 0.15, 64);
      else if (r === 'duck' || r === 'hat') D(h);
      else if (r === 'lucky') { face = t > h - 0.5 ? (t > h + 0.05 ? 'shock' : 'whistle') : face; }
      else if (r === 'umbrella') { if (t > h - 0.75) { extra.umb = 'open'; hands = p => [Hrel(p, 16, 14), Hrel(p, 26, 10)]; face = 'grin'; } }
      else if (r === 'trip') { face = 'fear'; }
      else if (r === 'flip') { const kk = J(h, 86); if (kk > 0) spin = -f * 2 * PI * sm(kk); if (kk >= 1) { face = 'proud'; hands = p => [Hrel(p, -24, -46), Hrel(p, 24, -50)]; } }
      else if (r === 'none' && k === 'jul') { face = 'proud'; hands = p => [Hrel(p, -24, -46), Hrel(p, 24, -50)]; }
      else if (r === 'slip') { const q = seg(t, h - 0.34, h - 0.06); crouch += 16 * seg(t, h - 0.5, h - 0.36); if (q > 0) { spin = -f * 1.45 * q; lift += 26 * Math.sin(PI * Math.min(1, q * 1.4)); face = 'shock'; hands = p => [Hrel(p, -30, -40), Hrel(p, 30, -44)]; } }
    } }
  // the winner
  if (k === 'jan' && t > WIN_T) { x = x0; face = t < 31.0 ? 'shock' : 'laugh';
    if (t > 31.75) { const q = seg(t, 31.75, 32.05); hands = p => [L2(Hrel(p, 20, 10), Hrel(p, -8, -64), q), L2(Hrel(p, 26, 6), Hrel(p, 12, -64), q)]; if (t > 32.1) lift += 16 * Math.abs(Math.sin((t - 32.1) * 5.5)); }
    else hands = p => [Hrel(p, -22, -40), Hrel(p, 22, -44)]; }
  const p = standAt(x, base - lift, f, { crouch, lean, face, headTilt });
  if (hands) p.hands = hands(p);
  Object.assign(p, extra); p.spin = spin; p.base = base; p.layer = 'tier';
  return p;
}

function knockPose(k, t) {
  const c = M[k], h = OUT_AT[k], dir = OUT_DIR[k], x0 = XS[c.i], y0 = TIER[c.tier] - ({ nov: 50, jun: 50 }[k] || 0), dur = fallDur(k), q = (t - h) / dur;
  const fl = ((c.i * 5 + 3) % 4) - 1.5 > 0 ? 1 : -1;
  if (k === 'apr') {                                // the umbrella catches the bar... and she floats away
    if (q < 1) { const s = t - h, x = kfE([[0, 310], [0.7, 372], [1.8, 300], [3.0, 330], [4.0, SLOTX[k]]], s) + 10 * Math.sin(s * 3), fy = kfE([[0, y0], [0.7, 318], [1.4, 345], [4.0, SLIME + 122]], s);
      const p = standAt(x, fy, -1, { face: s < 1.6 ? 'grin' : 'happy' }); p.hands = [Hrel(p, 6, -62), Hrel(p, 12, -64)]; p.umb = 'up'; p.layer = 'fly'; p.spin = 0.12 * Math.sin(s * 2.5); return p; }
    const p = standAt(SLOTX[k], SLIME + 122 + 4 * Math.sin(t * 2.2 + c.i), -1, { face: 'happy' }); p.hands = [Hrel(p, 6, -62), Hrel(p, 12, -64)]; p.umb = 'up'; p.layer = 'slime'; return p;
  }
  const xl = clamp(x0 + dir * 95, 36, 504);
  if (q < 1) { const x = lerp(x0, xl, q), fy = lerp(y0, SLIME + 130, inQ(q)) - 70 * Math.sin(PI * Math.min(1, q * 1.3));
    const p = standAt(x, fy, dir, { face: 'shock', crouch: 24 }); p.spin = (k === 'aug' ? -1.45 : 0) + dir * q * (c.tier ? 3.2 : 5.2); p.hands = [Hrel(p, -26, -40), Hrel(p, 26, -44)]; p.layer = 'fly';
    if (k === 'nov') p.scarfPull = dir; if (k === 'apr') p.umb = 'closed'; if (k === 'jun') p.shades = 0; return p; }
  // in the slime: bob, then paddle over to a seat in the losers' pool
  const s = t - LAND[k], x = lerp(xl, SLOTX[k], seg(s, 0.4, 2.2)), fy = SLIME + 122 + 4 * Math.sin(t * 2.2 + c.i) + 30 * Math.max(0, 1 - s / 0.35);
  let face = s < 1.2 ? 'dizzy' : 'frown'; if (t > 33.0) face = 'angry';
  const p = standAt(x, fy, x < 270 ? 1 : -1, { face }); const w = Math.sin(t * 3 + c.i);
  p.hands = [Hrel(p, -22, -52 + 8 * w), Hrel(p, 22, -58 - 8 * w)]; p.layer = 'slime'; if (k === 'jun') p.shades = 0;
  if (k === 'mar') p.noClover = true; if (k === 'oct' || k === 'dec' || k === 'jul' || k === 'aug') p.extraOk = true;
  return p;
}
const poseOf = (k, t) => solve(OUT_AT[k] !== undefined && t >= OUT_AT[k] ? knockPose(k, t) : livePose(k, t));

// ----------------------------------------------- drawing the players and their month things
function hrt(x, y, r, col) { ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(x, y + r * 0.9); ctx.bezierCurveTo(x - r * 1.6, y - r * 0.2, x - r * 0.7, y - r * 1.4, x, y - r * 0.45); ctx.bezierCurveTo(x + r * 0.7, y - r * 1.4, x + r * 1.6, y - r * 0.2, x, y + r * 0.9); ctx.fill(); }
function umbrellaOpen(cx, cy, r, ang) {
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang);
  ctx.beginPath(); ctx.arc(0, 0, r, PI, 2 * PI); for (let i = 4; i >= 0; i--) { const a = -r + i * r / 2.5; ctx.quadraticCurveTo(a + r / 5, -8, a, 0); } ctx.closePath();
  fillStroke('#1fb0a6', 3); ctx.save(); ctx.clip(); ctx.fillStyle = '#ffe066'; for (let i = 0; i < 5; i += 2) { ctx.beginPath(); ctx.moveTo(0, -r); ctx.lineTo(-r + i * r / 2.5, 2); ctx.lineTo(-r + (i + 1) * r / 2.5, 2); ctx.closePath(); ctx.fill(); } ctx.restore();
  ctx.beginPath(); ctx.arc(0, 0, r, PI, 2 * PI); ctx.strokeStyle = OUT; ctx.lineWidth = 3; ctx.stroke(); ctx.fillStyle = OUT; blob(0, -r - 3, 4);
  ctx.restore();
}
function drawPlayer(k, p, t) {
  if (!p) return; const c = M[k], s = c.s * SC0, f = p.f;
  if (p.layer === 'tier' && !p.spin) { ctx.fillStyle = 'rgba(40,20,60,.22)'; ctx.beginPath(); ctx.ellipse(p.x, p.base + 1, 22 - Math.min(10, (p.base - p.fy) / 6), 5, 0, 0, 2 * PI); ctx.fill(); }
  ctx.save(); ctx.translate(p.x, p.fy); ctx.scale(s, s); ctx.translate(-p.x, -p.fy);
  if (p.spin) { ctx.translate(p.x, p.y); ctx.rotate(p.spin); ctx.translate(-p.x, -p.y); }
  const h = p._head, a = p.lean + (p.headTilt || 0) * f, hd = fn => { ctx.save(); ctx.translate(h[0], h[1]); ctx.rotate(a); ctx.scale(f, 1); fn(); ctx.restore(); };
  const hand = p._arms[1].end;
  // things behind the body
  if (k === 'sep') { const m = L2([p.x, p.y], p._neck, 0.55); ctx.save(); ctx.translate(m[0], m[1]); ctx.rotate(p.lean); ctx.scale(f, 1); roundRect(-34, -26, 26, 44, 8); fillStroke('#ffcf33', 3); roundRect(-31, -2, 20, 14, 4); fillStroke('#ffb000', 2.5); ctx.strokeStyle = OUT; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-10, -24); ctx.quadraticCurveTo(0, -20, 4, -8); ctx.stroke(); ctx.restore(); }
  if (k === 'nov') { const n = p._neck, pull = p.scarfPull || 0, sw = Math.sin(t * 7) * 6, lifted = p.base - p.fy;
    const tip = pull ? [n[0] - pull * 70, n[1] - 20] : [n[0] - f * 38, n[1] + 40 - Math.min(40, lifted * 0.8) + sw];
    ctx.strokeStyle = '#f2c14e'; ctx.lineWidth = 11; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(n[0] - f * 4, n[1] + 4); ctx.quadraticCurveTo(n[0] - f * 26, n[1] + 6, tip[0], tip[1]); ctx.stroke();
    ctx.strokeStyle = '#d2492f'; ctx.lineWidth = 3; for (let i = 1; i <= 2; i++) { const q = L2([n[0] - f * 18, n[1] + 6], tip, i / 3); ctx.beginPath(); ctx.moveTo(q[0] - 5, q[1] - 2); ctx.lineTo(q[0] + 5, q[1] + 2); ctx.stroke(); } }
  if (k === 'apr' && p.umb === 'closed') { const e = p._arms[0].end; ctx.save(); ctx.translate(e[0], e[1]); ctx.rotate(-0.12 * f); ctx.strokeStyle = OUT; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(-f * 6, 0, 6, 0, PI, f < 0); ctx.stroke(); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, 70); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(0, 8); ctx.lineTo(-7, 52); ctx.lineTo(0, 64); ctx.lineTo(7, 52); ctx.closePath(); fillStroke('#1fb0a6', 2.5); ctx.restore(); }
  drawFigure(p, c.col, c.dk, t);
  // hats and head things
  if (k === 'jan') hd(() => { ctx.beginPath(); ctx.arc(0, -9, HEAD_R, PI, 2 * PI); ctx.closePath(); fillStroke('#eaf6ff', 2.5); roundRect(-HEAD_R - 1, -14, 2 * HEAD_R + 2, 7, 3); fillStroke('#3fa9f5', 2.5); ctx.beginPath(); ctx.arc(0, -33, 7, 0, 2 * PI); fillStroke('#ffffff', 2.5); });
  if (k === 'feb') hd(() => { ctx.strokeStyle = OUT; ctx.lineWidth = 2.5; for (const sd of [-1, 1]) { const tx = sd * 14 + 2 * Math.sin(t * 6 + sd), ty = -HEAD_R - 17; ctx.beginPath(); ctx.moveTo(sd * 8, -HEAD_R + 3); ctx.lineTo(tx, ty); ctx.stroke(); hrt(tx, ty, 7, '#ff3b7f'); } });
  if (k === 'mar' && !p.noClover && (t < CLOVER_T || p.layer !== 'tier')) hd(() => { if (p.layer !== 'tier') return; ctx.strokeStyle = '#2c8424'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, -HEAD_R + 1); ctx.lineTo(3, -HEAD_R - 9); ctx.stroke(); ctx.fillStyle = '#3fc43a'; for (const [dx, dy] of [[-5, -5], [5, -5], [-5, 5], [5, 5]]) blob(3 + dx, -HEAD_R - 15 + dy, 5.5); });
  if (k === 'may') hd(() => { const cx = -8, cy = -HEAD_R + 1; ctx.fillStyle = '#ff9ad5'; for (let i = 0; i < 5; i++) { const an = i * 2 * PI / 5 + 0.3; blob(cx + 7 * Math.cos(an), cy + 7 * Math.sin(an), 5.5); } ctx.fillStyle = '#ffcf33'; blob(cx, cy, 4.5); });
  if (k === 'oct') hd(() => { ctx.fillStyle = '#2a1f3d'; ctx.beginPath(); ctx.ellipse(0, -HEAD_R + 6, 31, 6, 0, 0, 2 * PI); ctx.fill(); ctx.beginPath(); ctx.moveTo(-15, -HEAD_R + 4); ctx.lineTo(-4, -HEAD_R - 34); ctx.quadraticCurveTo(8, -HEAD_R - 56, -18, -HEAD_R - 52); ctx.quadraticCurveTo(2, -HEAD_R - 40, 15, -HEAD_R + 4); ctx.closePath(); fillStroke('#2a1f3d', 2); ctx.fillStyle = '#ff8a16'; ctx.fillRect(-14, -HEAD_R - 4, 28, 6); });
  if (k === 'dec') hd(() => { ctx.beginPath(); ctx.moveTo(-HEAD_R, -12); ctx.quadraticCurveTo(-6, -50, -30, -34); ctx.quadraticCurveTo(4, -40, HEAD_R, -12); ctx.closePath(); fillStroke('#e8413c', 2.5); roundRect(-HEAD_R - 3, -17, 2 * HEAD_R + 6, 9, 4); fillStroke('#ffffff', 2.5); ctx.beginPath(); ctx.arc(-31, -34, 6, 0, 2 * PI); fillStroke('#ffffff', 2.5); });
  // things in the hand
  if (k === 'jul' && p.layer === 'tier') { const tip = [hand[0] + f * 8, hand[1] - 30]; ctx.strokeStyle = '#8a8a8a'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(hand[0], hand[1]); ctx.lineTo(tip[0], tip[1]); ctx.stroke();
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; star(tip[0], tip[1], 9 + 3 * Math.sin(t * 31), '#fff3a0', t * 20); ctx.strokeStyle = 'rgba(255,214,90,.9)'; ctx.lineWidth = 2; for (let i = 0; i < 6; i++) { const an = i * 1.05 + t * 13, r = 10 + 8 * hash(i + Math.floor(t * 12)); ctx.beginPath(); ctx.moveTo(tip[0] + 6 * Math.cos(an), tip[1] + 6 * Math.sin(an)); ctx.lineTo(tip[0] + r * Math.cos(an), tip[1] + r * Math.sin(an)); ctx.stroke(); } ctx.restore(); }
  if (k === 'aug' && p.layer === 'tier') { const m = 1 - 0.5 * seg(t, 25.4, 29.4, lin); ctx.save(); ctx.translate(hand[0], hand[1]); ctx.rotate(0.15 * f); ctx.strokeStyle = '#d9a066'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(0, 2); ctx.lineTo(0, -12); ctx.stroke();
    roundRect(-8, -12 - 28 * m, 16, 28 * m, 7); fillStroke('#ff5a3c', 2.5); ctx.fillStyle = '#ffb347'; ctx.fillRect(-4, -9 - 24 * m, 4, 18 * m); ctx.restore(); }
  if (k === 'dec' && p.layer === 'tier') { ctx.fillStyle = '#c98a4b'; ctx.strokeStyle = OUT; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.arc(hand[0] + f * 4, hand[1] - 6, 10, 0.5, 2 * PI - 0.2); ctx.lineTo(hand[0] + f * 4, hand[1] - 6); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#4a2a14'; blob(hand[0] + f * 1, hand[1] - 10, 2); blob(hand[0] + f * 7, hand[1] - 3, 2); blob(hand[0] - f * 2, hand[1] - 2, 1.8); }
  if (k === 'apr' && p.umb === 'open') { const e = L2(p._arms[0].end, p._arms[1].end, 0.5); ctx.strokeStyle = OUT; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(e[0], e[1]); ctx.lineTo(e[0] + f * 26, e[1] - 4); ctx.stroke(); umbrellaOpen(e[0] + f * 30, e[1] - 4, 40, f > 0 ? PI / 2 : -PI / 2); }
  if (k === 'apr' && p.umb === 'up') { const e = L2(p._arms[0].end, p._arms[1].end, 0.5); ctx.strokeStyle = OUT; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(e[0], e[1] + 6); ctx.lineTo(e[0], e[1] - 60); ctx.stroke(); umbrellaOpen(e[0], e[1] - 58, 50, 0); }
  ctx.restore();
}
const headOfP = (k, p) => { const s = M[k].s * SC0, h = p._head; let q = [p.x + (h[0] - p.x) * s, p.fy + (h[1] - p.fy) * s]; return q; };
const handOfP = (k, p, i) => { const s = M[k].s * SC0, h = p._arms[i].end; return [p.x + (h[0] - p.x) * s, p.fy + (h[1] - p.fy) * s]; };

// ----------------------------------------------- the set
let CAM = { x: 270, y: 480, z: 1 };
const CAMK = [[0, [270, 480, 1]], [27.4, [270, 480, 1]], [28.3, [262, 520, 1.07]], [30.3, [262, 520, 1.07]], [31.0, [270, 480, 1]]];
function camAt(t) { let a = CAMK[0], b = CAMK[0]; for (let i = 1; i < CAMK.length; i++) { if (t < CAMK[i][0]) { a = CAMK[i - 1]; b = CAMK[i]; break; } a = b = CAMK[i]; }
  const k = a === b ? 1 : sm((t - a[0]) / (b[0] - a[0])), v = a[1].map((x, i) => lerp(x, b[1][i], k)); return { x: v[0], y: v[1], z: v[2] }; }
const camT = () => { ctx.translate(W / 2, H / 2); ctx.scale(CAM.z, CAM.z); ctx.translate(-CAM.x, -CAM.y); };
const toS = p => [W / 2 + (p[0] - CAM.x) * CAM.z, H / 2 + (p[1] - CAM.y) * CAM.z];
const cheerAt = t => OUT_ORDER.reduce((s, k) => s + bump(t, OUT_AT[k], OUT_AT[k] + 0.3, OUT_AT[k] + 1.4), 0) + (t > 30 ? 1 : 0);

function drawSet(t) {
  const g = ctx.createLinearGradient(0, -60, 0, 640); g.addColorStop(0, '#5fc2ff'); g.addColorStop(1, '#d8f1ff'); ctx.fillStyle = g; ctx.fillRect(-60, -60, W + 120, H + 120);
  for (const [x0, y, r, sp] of [[60, 210, 26, 6], [330, 170, 32, 4], [470, 300, 22, 7], [180, 380, 20, 5]]) puff(((x0 + t * sp) % 640) - 50, y, r, 'rgba(255,255,255,.9)');
  // the stands and the crowd
  ctx.fillStyle = '#7b5cc7'; ctx.fillRect(-60, 540, W + 120, SLIME - 520);
  const ch = cheerAt(t), cols = ['#ffd166', '#ef476f', '#06d6a0', '#ffffff', '#ff9f1c', '#9bf6ff', '#f4a3ff'];
  for (let row = 0; row < 6; row++) { const y = 562 + row * 50; ctx.fillStyle = row % 2 ? '#6a4cb5' : '#5f43a6'; ctx.fillRect(-60, y + 16, W + 120, 34);
    for (let i = 0; i < 16; i++) { const n = row * 31 + i, x = -10 + i * 37 + (row % 2) * 18, j = Math.abs(Math.sin(t * (5 + hash(n) * 4) + n)) * (2 + 9 * Math.min(1, ch)) * (hash(n + 5) > 0.3 ? 1 : 0);
      ctx.fillStyle = cols[n % cols.length]; ctx.globalAlpha = 0.38; blob(x, y + 6 - j, 9); ctx.fillRect(x - 9, y + 12 - j, 18, 16); if (ch > 0.2 && hash(n + 2) > 0.5) { ctx.fillRect(x - 12, y - 10 - j, 4, 14); ctx.fillRect(x + 8, y - 10 - j, 4, 14); } ctx.globalAlpha = 1; } }
  // the two towers
  for (const x of [6, 514]) { ctx.fillStyle = '#e8413c'; ctx.fillRect(x, 360, 20, SLIME - 360); ctx.strokeStyle = '#fffdf6'; ctx.lineWidth = 3; for (let y = 370; y < SLIME; y += 28) { ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + 20, y + 14); ctx.moveTo(x + 20, y); ctx.lineTo(x, y + 14); ctx.stroke(); }
    ctx.strokeStyle = OUT; ctx.lineWidth = 3; ctx.strokeRect(x, 360, 20, SLIME - 360);
    ctx.save(); ctx.translate(x + 10, 360); ctx.rotate(x < 270 ? -0.6 : 0.6); roundRect(-12, -30, 24, 34, 5); fillStroke('#3a3150', 3); ctx.fillStyle = '#ffcf33'; ctx.fillRect(-12, -30, 24, 6); ctx.restore();
    ctx.strokeStyle = OUT; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x + 10, 330); ctx.lineTo(x + 10, 300); ctx.stroke(); ctx.fillStyle = x < 270 ? '#ffcf33' : '#06d6a0'; ctx.beginPath(); ctx.moveTo(x + 10, 300); ctx.lineTo(x + 10 + 26 * (x < 270 ? 1 : -1) * (1 + 0.1 * Math.sin(t * 6)), 309); ctx.lineTo(x + 10, 318); ctx.closePath(); ctx.fill(); }
}
function drawPlatform(tier, t) {
  const y = TIER[tier];
  ctx.fillStyle = '#efe6ff'; ctx.beginPath(); ctx.rect(14, y - 13, 512, 17); ctx.fill(); ctx.strokeStyle = '#b9a8e0'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(14, y - 8); ctx.lineTo(526, y - 8); ctx.stroke();
  ctx.beginPath(); ctx.rect(14, y + 4, 512, 32); fillStroke('#6b46c1', 3); ctx.fillStyle = '#ffcf33'; ctx.fillRect(16, y + 4, 508, 5);
  ctx.strokeStyle = OUT; ctx.lineWidth = 3; ctx.strokeRect(14, y - 13, 512, 49);
  for (const k of ORDER) { const c = M[k]; if (c.tier !== tier) continue; const x = XS[c.i], out = OUT_AT[k] !== undefined && t > OUT_AT[k] + 0.15, lit = 3.1 + ORDER.indexOf(k) * 0.2, s = 1 + 0.35 * bump(t, lit, lit + 0.12, lit + 0.4);
    ctx.save(); ctx.translate(x, y + 23); ctx.scale(s, s); roundRect(-29, -11, 58, 22, 7); fillStroke(out ? '#5a5470' : c.col, 2.5);
    ctx.font = '900 16px "Trebuchet MS", Verdana, sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = out ? '#9b95b0' : '#fff'; ctx.fillText(c.name, 0, 1); ctx.restore(); }
  // legs down to what's below
  ctx.fillStyle = '#8a8fa3'; for (const x of [120, 270, 420]) { ctx.fillRect(x - 5, y + 36, 10, (tier ? SLIME : TIER[1] - 13) - y - 36); }
}
function drawCart(x, tier, kind, up = 0) {
  const y = TIER[tier] - 8, top = TIER[tier] - BAR_H[kind] - up;
  if (kind === 'high' || up > 0) { ctx.fillStyle = '#9aa0b5'; ctx.fillRect(x - 4, top, 8, y - top); ctx.strokeStyle = OUT; ctx.lineWidth = 2; ctx.strokeRect(x - 4, top, 8, y - top); }
  roundRect(x - 20, y - 14, 40, 14, 4); fillStroke('#3a3150', 2.5); ctx.fillStyle = '#ffcf33'; blob(x - 12, y, 4); blob(x + 12, y, 4);
}
function drawRoller(x, y, dir, t) {
  ctx.save(); ctx.globalAlpha = 0.6; ctx.strokeStyle = '#fffdf6'; ctx.lineWidth = 4; ctx.lineCap = 'round';
  for (let i = 0; i < 3; i++) { const yy = y - 12 + i * 10; ctx.beginPath(); ctx.moveTo(x - dir * (26 + i * 6), yy); ctx.lineTo(x - dir * (64 + i * 16), yy); ctx.stroke(); } ctx.restore();
  roundRect(x - 18, y - 34, 36, 34, 12); fillStroke('#e8413c', 3); ctx.fillStyle = '#fffdf6'; ctx.fillRect(x - 16, y - 24, 32, 7);
  ctx.beginPath(); ctx.ellipse(x, y, 18, 18, 0, 0, 2 * PI); fillStroke('#fffdf6', 3);
  ctx.save(); ctx.translate(x, y); ctx.rotate(dir * t * 14); ctx.fillStyle = '#e8413c'; for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, 15, i * 2 * PI / 3, i * 2 * PI / 3 + 0.9); ctx.closePath(); ctx.fill(); } ctx.restore();
  ctx.fillStyle = '#ffcf33'; blob(x, y, 5); ctx.strokeStyle = OUT; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(x, y, 5, 0, 2 * PI); ctx.stroke();
}
function barsOn(tier, t, fn) {
  for (let pi = 0; pi < PASSES.length; pi++) { const P = PASSES[pi]; P.bars.forEach(([kind], bi) => { const x = barX(P, tier, bi, t); if (x === null) return;
    const up = (pi === 3 && tier === 0) ? 48 * bump(t, MAR_LUCKY - 0.3, MAR_LUCKY, MAR_LUCKY + 0.3) : 0; fn(x, kind, up, P.dir); }); }
}
function drawSlime(t) {
  const g = ctx.createLinearGradient(0, SLIME, 0, H + 40); g.addColorStop(0, '#9ef04a'); g.addColorStop(1, '#3f9e24'); ctx.fillStyle = g;
  ctx.beginPath(); ctx.moveTo(-60, H + 60); for (let x = -60; x <= W + 60; x += 12) ctx.lineTo(x, SLIME + 4 * Math.sin(x * 0.045 + t * 3) + 2 * Math.sin(x * 0.11 - t * 4)); ctx.lineTo(W + 60, H + 60); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = '#d9ffb0'; ctx.lineWidth = 4; ctx.beginPath(); for (let x = -60; x <= W + 60; x += 12) ctx.lineTo(x, SLIME + 4 * Math.sin(x * 0.045 + t * 3) + 2 * Math.sin(x * 0.11 - t * 4)); ctx.stroke();
  ctx.strokeStyle = 'rgba(40,120,20,.5)'; ctx.lineWidth = 3; for (let i = 0; i < 9; i++) { const ph = (t * 0.6 + i * 0.37) % 1, x = (i * 67 + 20) % W, y = SLIME + 20 + 70 * hash(i); ctx.beginPath(); ctx.arc(x, y, 3 + 8 * ph, 0, 2 * PI); ctx.globalAlpha = 1 - ph; ctx.stroke(); ctx.globalAlpha = 1; }
  ctx.font = '900 20px "Trebuchet MS", Verdana, sans-serif'; ctx.textAlign = 'center'; ctx.fillStyle = 'rgba(30,90,10,.55)'; ctx.fillText('THE SLIME', W / 2, H - 14);
}
function splashFx(t) {
  for (const k of OUT_ORDER) { const t0 = LAND[k], q = (t - t0) / 0.8; if (q < 0 || q > 1) continue; const x = k === 'apr' ? SLOTX[k] : clamp(XS[M[k].i] + OUT_DIR[k] * 95, 36, 504);
    for (let i = 0; i < 12; i++) { const vx = (i - 5.5) * 22 * (0.6 + hash(i + 3)), vy = -(240 + 200 * hash(i + 11)) * (k === 'apr' ? 0.4 : 1), xx = x + vx * q, yy = SLIME + vy * q + 520 * q * q;
      ctx.fillStyle = `rgba(150,240,80,${1 - q})`; blob(xx, yy, 7 * (1 - q) + 3); } }
}
function drawTrophy(x, y, t) {
  ctx.save(); ctx.translate(x, y); ctx.scale(1.1, 1.1); ctx.save(); ctx.globalCompositeOperation = 'lighter'; const gg = ctx.createRadialGradient(0, -50, 0, 0, -50, 60); gg.addColorStop(0, 'rgba(255,230,120,.55)'); gg.addColorStop(1, 'rgba(255,230,120,0)'); ctx.fillStyle = gg; ctx.fillRect(-60, -110, 120, 120); ctx.restore();
  roundRect(-16, -14, 32, 14, 3); fillStroke('#5a3a20', 2.5); ctx.beginPath(); ctx.rect(-5, -30, 10, 16); fillStroke('#e8b22a', 2.5);
  ctx.beginPath(); ctx.moveTo(-20, -66); ctx.lineTo(20, -66); ctx.quadraticCurveTo(20, -32, 0, -30); ctx.quadraticCurveTo(-20, -32, -20, -66); ctx.closePath(); fillStroke('#ffcf33', 3);
  ctx.strokeStyle = OUT; ctx.lineWidth = 3; for (const s of [-1, 1]) { ctx.beginPath(); ctx.arc(s * 22, -54, 8, s < 0 ? PI * 0.5 : -PI * 0.5, s < 0 ? PI * 1.5 : PI * 0.5, s > 0); ctx.stroke(); }
  ctx.fillStyle = 'rgba(255,255,255,.6)'; ctx.fillRect(-13, -62, 5, 22);
  const sp = (t * 0.8) % 1; if (sp < 0.3) { star(10, -64, 6 * Math.sin(PI * sp / 0.3), '#fffbe0'); }
  ctx.restore();
}
const trophyCartX = t => t < 30.6 ? 640 : t < 31.8 ? lerp(640, 112, outQ((t - 30.6) / 1.2)) : t < 32.3 ? 112 : lerp(112, 660, inQ((t - 32.3) / 1.0));
function confetti(t) {
  const cols = ['#ffcf33', '#ef476f', '#06d6a0', '#3fa9f5', '#ff8a16', '#a47cf0', '#fffdf6'];
  for (let i = 0; i < 90; i++) { const side = i % 2 ? 1 : -1, t0 = 31.95 + (i % 9) * 0.02 + (i >= 45 ? 0.85 : 0), q = t - t0; if (q < 0) continue;
    const vx = -side * (70 + 190 * hash(i)), vy = -(330 + 300 * hash(i + 9)), drag = 1 / (1 + q * 0.9), x = (side < 0 ? 16 : 524) + vx * q * drag, y = 345 + vy * q * drag + 300 * q * q;
    if (y > SLIME + 10 || q > 4) continue; ctx.save(); ctx.translate(x + 10 * Math.sin(q * 6 + i), y); ctx.rotate(q * 9 + i); ctx.fillStyle = cols[i % cols.length]; ctx.fillRect(-5, -3, 10, 6); ctx.restore(); }
}

// ----------------------------------------------- words and the show's graphics
const FONT = s => `900 ${s}px "Trebuchet MS", Verdana, sans-serif`;
function bubble(txt, anchor, t, t0, t1, col, size = 21) {
  if (t < t0 || t > t1) return; const k = outBack(seg(t, t0, t0 + 0.22, lin)) * (1 - seg(t, t1 - 0.12, t1));
  ctx.save(); ctx.font = FONT(size); const lines = txt.split('\n'), w = Math.max(...lines.map(l => ctx.measureText(l).width)) + 26, h = lines.length * (size + 4) + 16;
  let x = clamp(anchor[0], w / 2 + 8, W - w / 2 - 8), y = Math.max(anchor[1] - 40 - h / 2, 176 + h / 2);
  ctx.translate(x, y); ctx.scale(k, k);
  ctx.fillStyle = '#fffdf6'; ctx.strokeStyle = col; ctx.lineWidth = 4; roundRect(-w / 2, -h / 2, w, h, 12); ctx.fill(); ctx.stroke();
  const tx = clamp(anchor[0] - x, -w / 2 + 16, w / 2 - 16); ctx.beginPath(); ctx.moveTo(tx - 9, h / 2 - 1); ctx.lineTo(tx + 9, h / 2 - 1); ctx.lineTo(tx + (anchor[0] - x - tx) * 0.3, h / 2 + 16); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#fffdf6'; ctx.fillRect(tx - 7, h / 2 - 5, 14, 5);
  ctx.fillStyle = '#1b1820'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; lines.forEach((l, i) => ctx.fillText(l, 0, (i - (lines.length - 1) / 2) * (size + 4)));
  ctx.restore();
}
function banner(t, t0, t1, big, sub, col = '#ffcf33', y = 236, bigSize = 42) {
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
const darkTxt = k => ['jan', 'jun', 'aug', 'mar'].includes(k);
function hud(t) {
  ctx.save(); ctx.fillStyle = 'rgba(32,18,70,.9)'; roundRect(6, 6, W - 12, 66, 16); ctx.fill(); ctx.strokeStyle = '#ffcf33'; ctx.lineWidth = 3; ctx.stroke();
  ORDER.forEach((k, i) => { const c = M[k], x = 30 + i * 43.6, y = 39, out = OUT_AT[k] !== undefined && t > OUT_AT[k] + 0.15, lit = 3.1 + i * 0.2, s = 1 + 0.3 * bump(t, lit, lit + 0.12, lit + 0.4) + 0.25 * bump(t, OUT_AT[k] || 99, (OUT_AT[k] || 99) + 0.15, (OUT_AT[k] || 99) + 0.4);
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.beginPath(); ctx.arc(0, 0, 19, 0, 2 * PI); ctx.fillStyle = out ? '#4a4460' : c.col; ctx.fill(); ctx.strokeStyle = out ? '#2a2440' : '#fffdf6'; ctx.lineWidth = 3; ctx.stroke();
    ctx.font = FONT(13); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = out ? '#857f9c' : darkTxt(k) ? '#1b1430' : '#fff'; ctx.fillText(c.name, 0, 1);
    if (out) { const q = outBack(seg(t, OUT_AT[k] + 0.15, OUT_AT[k] + 0.45, lin)); ctx.scale(q, q); ctx.strokeStyle = '#ff3b30'; ctx.lineWidth = 5; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(-12, -12); ctx.lineTo(12, 12); ctx.moveTo(12, -12); ctx.lineTo(-12, 12); ctx.stroke(); }
    ctx.restore();
    if (k === 'jan' && t > WIN_T + 0.4) { const q = outBack(seg(t, WIN_T + 0.4, WIN_T + 0.8, lin)); ctx.save(); ctx.translate(x, y - 24); ctx.scale(q, q); drawCrown(0, 0, 0.32, 0); ctx.restore(); } });
  const n = left(t), pulse = OUT_ORDER.reduce((s, k) => s + bump(t, OUT_AT[k] + 0.15, OUT_AT[k] + 0.3, OUT_AT[k] + 0.6), 0);
  ctx.translate(W / 2, 94); ctx.scale(1 + 0.18 * pulse, 1 + 0.18 * pulse); ctx.fillStyle = 'rgba(32,18,70,.9)'; roundRect(-92, -18, 184, 36, 18); ctx.fill(); ctx.strokeStyle = n === 1 ? '#ffcf33' : '#fffdf6'; ctx.lineWidth = 3; ctx.stroke();
  ctx.font = FONT(23); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = n === 1 ? '#ffcf33' : '#fffdf6'; ctx.fillText(n === 1 ? 'WINNER!' : `${n} LEFT`, 0, 1);
  ctx.restore();
}
function ticker(t) {
  let cur = null; for (const k of OUT_ORDER) { const a = OUT_AT[k] + 0.12; if (t >= a && t < a + 1.5) cur = k; } if (!cur) return;
  const a = OUT_AT[cur] + 0.12, s = outBack(seg(t, a, a + 0.22, lin)) * (1 - seg(t, a + 1.3, a + 1.5)), c = M[cur];
  ctx.save(); ctx.translate(W / 2, 143); ctx.scale(s, s); ctx.font = FONT(26); const w1 = ctx.measureText(c.full).width, w2 = ctx.measureText(' IS OUT!').width, w = w1 + w2 + 30;
  ctx.fillStyle = 'rgba(32,18,70,.94)'; roundRect(-w / 2, -21, w, 42, 12); ctx.fill(); ctx.strokeStyle = '#ff3b30'; ctx.lineWidth = 4; ctx.stroke();
  ctx.textBaseline = 'middle'; ctx.textAlign = 'left'; ctx.fillStyle = c.col; ctx.fillText(c.full, -w / 2 + 15, 1); ctx.fillStyle = '#ff5a4f'; ctx.fillText(' IS OUT!', -w / 2 + 15 + w1, 1); ctx.restore();
}
function title(t) {
  if (t > 3.0) return; const s = outBack(seg(t, 0.3, 0.7, lin)), out = seg(t, 2.65, 3.0, lin);
  ctx.save(); ctx.globalAlpha = 1 - out; ctx.translate(W / 2, 238); ctx.scale(s, s);
  ctx.fillStyle = 'rgba(32,18,70,.93)'; roundRect(-240, -74, 480, 148, 20); ctx.fill(); ctx.strokeStyle = '#ffcf33'; ctx.lineWidth = 6; ctx.stroke();
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = FONT(54); const word = 'BIRTHDAY BATTLE', w = ctx.measureText(word).width; let x = -w / 2; ctx.textAlign = 'left';
  const rb = ['#ff5fa8', '#ffcf33', '#46d63a', '#3fa9f5', '#a47cf0', '#ff8a16'];
  [...word].forEach((ch, i) => { ctx.fillStyle = ch === ' ' ? '#fff' : rb[i % rb.length]; ctx.lineWidth = 7; ctx.strokeStyle = '#1b1430'; ctx.strokeText(ch, x, -22 + 3 * Math.sin(t * 6 + i)); ctx.fillText(ch, x, -22 + 3 * Math.sin(t * 6 + i)); x += ctx.measureText(ch).width; });
  ctx.textAlign = 'center'; ctx.font = FONT(28); ctx.fillStyle = '#fffdf6'; ctx.fillText('12 MONTHS. 1 WINNER.', 0, 40);
  ctx.restore();
}
function endCard(T) {
  const k = seg(T, FREEZE, FREEZE + 0.4, lin);
  ctx.save(); ctx.fillStyle = `rgba(20,10,44,${0.62 * k})`; ctx.fillRect(0, 0, W, H);
  const s = outBack(seg(T, FREEZE + 0.15, FREEZE + 0.55, lin)); ctx.translate(W / 2, 520); ctx.scale(s, s);
  ctx.fillStyle = 'rgba(32,18,70,.96)'; roundRect(-230, -190, 460, 380, 22); ctx.fill(); ctx.strokeStyle = '#ffcf33'; ctx.lineWidth = 6; ctx.stroke();
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.font = FONT(24); ctx.fillStyle = '#d9cfff'; ctx.fillText('EPISODE 1 WINNER', 0, -146);
  drawCrown(0, -108, 0.55, 0);
  ctx.font = FONT(64); ctx.lineWidth = 8; ctx.strokeStyle = '#1b1430'; ctx.strokeText('JANUARY', 0, -54); ctx.fillStyle = M.jan.col; ctx.fillText('JANUARY', 0, -54);
  ctx.fillStyle = '#5a4a8a'; ctx.fillRect(-180, -10, 360, 3);
  ctx.font = FONT(36); ctx.fillStyle = '#fffdf6'; ctx.fillText('WHAT MONTH', 0, 38); ctx.fillText('ARE YOU?', 0, 80);
  const b = 4 * Math.sin(T * 7); ctx.font = FONT(30); ctx.fillStyle = '#ffcf33'; ctx.fillText('COMMENT YOUR MONTH', 0, 134 + b);
  ctx.fillStyle = '#ffcf33'; ctx.beginPath(); ctx.moveTo(-14, 158 + b); ctx.lineTo(14, 158 + b); ctx.lineTo(0, 176 + b); ctx.closePath(); ctx.fill();
  ctx.restore();
}

// ======================================================= one frame
function frame(T) {
  const t = Math.min(T, FREEZE);
  ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.fillStyle = '#5fc2ff'; ctx.fillRect(0, 0, W, H);
  CAM = camAt(t);
  let shk = 0; for (const k of OUT_ORDER) { shk += 5 * Math.max(0, 1 - (t - OUT_AT[k]) / 0.4) * (t >= OUT_AT[k] ? 1 : 0); shk += 3 * Math.max(0, 1 - (t - LAND[k]) / 0.35) * (t >= LAND[k] ? 1 : 0); }
  shk += 4 * bump(t, 31.95, 32.0, 32.3);
  const P = {}; for (const k of ORDER) P[k] = poseOf(k, t);
  ctx.save(); ctx.translate(shk * Math.sin(t * 91), shk * Math.cos(t * 77));
  ctx.save(); camT();
  drawSet(t);
  for (const tier of [0, 1]) {
    drawPlatform(tier, t);
    if (tier === 0 && t > 22.0 && t < 30) { const q = seg(t, CLOVER_T, CLOVER_T + 0.45, lin), x = 236 + 26 * q, y = lerp(TIER[0] - 120, TIER[0] - 8, q * q) - 30 * Math.sin(PI * q); ctx.save(); ctx.translate(x, y); ctx.rotate(q * 5); ctx.fillStyle = '#3fc43a'; for (const [dx, dy] of [[-4, -4], [4, -4], [-4, 4], [4, 4]]) blob(dx, dy, 4.5); ctx.restore(); }
    if (tier === 1 && t > 25.4 && t < OUT_AT.aug + 0.3) { const r = 26 * seg(t, 25.6, 29.2, lin); ctx.fillStyle = 'rgba(255,110,70,.75)'; ctx.beginPath(); ctx.ellipse(XS[1] + 14, TIER[1] - 3, r, r * 0.22, 0, 0, 2 * PI); ctx.fill();
      if (P.aug && P.aug.layer === 'tier') { const hd = handOfP('aug', P.aug, 1); for (let i = 0; i < 4; i++) { const ph = ((t - 25.4) * 1.6 + i / 4) % 1; ctx.fillStyle = '#ff6a45'; blob(hd[0] + 3, hd[1] + ph * (TIER[1] - hd[1]), 3); } } }
    barsOn(tier, t, (x, kind, up) => drawCart(x, tier, kind, up));
    if (tier === 0 && t > 30.5 && t < 33.4) { const x = trophyCartX(t); drawCart(x, 0, 'high', -22); if (t < 32.0) drawTrophy(x, TIER[0] - 88, t); }
    for (const k of ORDER) if (M[k].tier === tier && P[k].layer === 'tier') drawPlayer(k, P[k], t);
    barsOn(tier, t, (x, kind, up, dir) => drawRoller(x, TIER[tier] - BAR_H[kind] - up, dir, t));
  }
  if (t >= 32.0) { const p = P.jan, a = handOfP('jan', p, 0), b = handOfP('jan', p, 1); drawTrophy((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 6, t); }
  for (const k of ORDER) if (P[k].layer === 'fly') drawPlayer(k, P[k], t);
  for (const k of ORDER) if (P[k].layer === 'slime') drawPlayer(k, P[k], t);
  drawSlime(t); splashFx(t); confetti(t);
  ctx.restore(); ctx.restore();
  // words
  const hd = k => P[k] ? toS(headOfP(k, P[k])) : [W / 2, 400];
  const C = k => M[k].col;
  popText('WHOOSH!', W / 2, 545, t, -0.3, 1.0, 58, '#fffdf6');
  caption(t, 'FIND YOUR MONTH!', 3.0, 6.3, 918, 'MONTH', '#ffcf33', 42);
  banner(t, 5.5, 7.35, 'ROUND 1: JUMP!', 'GET HIT = SLIME = OUT', '#ffcf33');
  bubble('HI MOM! MWAH!', hd('feb'), t, 7.35, 8.4, C('feb'));
  bubble('JUST ONE MORE\nCOOKIE...', hd('dec'), t, 9.1, 10.3, C('dec'));
  bubble('MMM... FLOWERS...', hd('may'), t, 10.9, 12.05, C('may'));
  bubble('MY SCARF!!', hd('nov'), t, 12.8, 13.5, C('nov'), 24);
  banner(t, 14.3, 16.0, 'ROUND 2: DUCK!', 'NOW THE BAR GOES HIGH', '#3fe0ff');
  bubble('UMBRELLA\nSHIELD!', hd('apr'), t, 16.7, 17.6, C('apr'));
  popText('LUCKY!', 230, 300, t, MAR_LUCKY - 0.05, MAR_LUCKY + 0.8, 46, '#46d63a');
  bubble('TOO EASY.\nJUMP!', hd('jun'), t, 17.95, 18.8, C('jun'));
  bubble('WHEEEE!', hd('apr'), t, 18.85, 19.8, C('apr'), 24);
  bubble('MY HAT!!', hd('oct'), t, 18.85, 19.6, C('oct'), 24);
  banner(t, 20.3, 22.0, 'ROUND 3: JUMP + DUCK!', 'TWO BARS!', '#ff7ab8', 236, 38);
  bubble('WATCH THIS FLIP!', hd('jul'), t, 22.15, 23.15, C('jul'));
  bubble('UH OH... MY\nLUCKY CLOVER!', hd('mar'), t, 22.75, 23.5, C('mar'));
  bubble('BAG... TOO...\nHEAVY...', hd('sep'), t, 23.3, 24.05, C('sep'));
  popText('TRIPLE SPLASH!', W / 2, 545, t, 24.55, 25.5, 46, '#9ef04a');
  banner(t, 25.6, 27.4, 'FINAL: WINTER vs SUMMER', null, '#ffcf33', 545, 34);
  bubble('BRRR... SO\nCOLD...', hd('jan'), t, 26.0, 27.3, C('jan'));
  bubble("SO HOT... MY ICE\nLOLLY'S MELTING!", hd('aug'), t, 27.5, 28.7, C('aug'));
  popText('SLIP!', toS([XS[1], TIER[1]])[0] + 40, toS([XS[1], TIER[1]])[1] - 40, t, 29.3, 30.0, 48, '#ff8a16');
  banner(t, 30.6, 35.0, 'JANUARY WINS!', null, '#3fa9f5', 560, 50);
  bubble('I... WON?!', hd('jan'), t, 31.0, 31.85, C('jan'), 24);
  bubble('BRRR-ILLIANT!', hd('jan'), t, 32.5, 33.6, C('jan'), 22);
  bubble('RIGGED!!', hd('dec'), t, 33.2, 34.5, C('dec'), 24);
  for (const k of OUT_ORDER) if (k !== 'apr') popText('SPLASH!', clamp(XS[M[k].i] + OUT_DIR[k] * 95, 60, 480), SLIME - 70, t, LAND[k], LAND[k] + 0.6, 34, '#9ef04a');
  title(t); ticker(t); hud(t);
  if (T >= FREEZE) endCard(T);
}
