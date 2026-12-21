// ---------------------------------------------------------------- kid ("you")
const KS = { L: -1, R: 1 };
function ik(P, n, tx, ty, bend = 1) {   // two-bone arm reach in kid-local coords
  const side = KS[n], sh = [side * 74, -160], L1 = 93, L2 = 86, dx = tx - sh[0], dy = ty - sh[1], D0 = Math.hypot(dx, dy) || 1;
  const D = Math.min(D0, L1 + L2 - 1), A = (L1 * L1 - L2 * L2 + D * D) / (2 * D), h = Math.sqrt(Math.max(0, L1 * L1 - A * A));
  const ux = dx / D0, uy = dy / D0, ex = sh[0] + A * ux - bend * h * uy, ey = sh[1] + A * uy + bend * h * ux, deg = x => x * 180 / PI;
  const r1 = deg(Math.atan2(ey - sh[1], ex - sh[0])) - deg(Math.atan2(92, side * 14));
  const hx = sh[0] + ux * D, hy = sh[1] + uy * D;
  const r2 = deg(Math.atan2(hy - ey, hx - ex)) - deg(Math.atan2(86, side * 4)) - r1;
  T(P + '_arm' + n, r1); T(P + '_fore' + n, r2);
}
const MOUTHS = ['mN', 'mO', 'mF', 'mS', 'mH', 'mW'];
function kd(t, o = {}) {
  const P = 'KD', w = o.run || 0, ph = t * 2 * PI * w + (o.ph || 0), br = S(t * 2 * PI * 0.4);
  const bob = w ? Math.abs(S(ph)) * (o.bob ?? 16) : br * 2.5;
  T(P + '_body', (o.lean || 0) + S(t * 1.2) * 0.8 + (o.shiver ? noise1(t * 2, 7) * 1.5 : 0), 1, 1 + br * 0.012, (o.dx || 0), -bob + (o.dy || 0));
  if (w) {
    const l = Math.max(0, S(ph)), r = Math.max(0, -S(ph));
    T(P + '_legL', -5 * S(ph), 1, 1 - 0.32 * l); T(P + '_legR', -5 * S(ph), 1, 1 - 0.32 * r);
    T(P + '_shinL', 18 * l); T(P + '_shinR', -18 * r);
  } else if (o.crouch) {
    const c = o.crouch; T(P + '_legL', 28 * c, 1, 1 - 0.25 * c); T(P + '_legR', -28 * c, 1, 1 - 0.25 * c); T(P + '_shinL', -40 * c); T(P + '_shinR', 40 * c);
    T(P + '_body', 0, 1, 1, 0, 70 * c + (o.dy || 0) + br * 2);
  } else if (o.sit) {
    T(P + '_legL', 70, 1, .8); T(P + '_legR', -70, 1, .8); T(P + '_shinL', -60); T(P + '_shinR', 60); T(P + '_body', 0, 1, 1, 0, 150 + br * 2);
  } else { T(P + '_legL', o.legL || 0); T(P + '_legR', o.legR || 0); if (o.wiggle) { T(P + '_shinL', S(t * 14) * 6); T(P + '_shinR', -S(t * 14 + 1) * 6); } }
  // arms: explicit IK targets, a run pump, or relaxed
  const sw = w ? S(ph) : 0;
  if (o.L) ik(P, 'L', o.L[0], o.L[1], o.L[2] ?? 1); else if (w) ik(P, 'L', -120, -40 + sw * 50, 1); else ik(P, 'L', -96 + br * 2, 18, 1);
  if (o.R) ik(P, 'R', o.R[0], o.R[1], o.R[2] ?? -1); else if (w) ik(P, 'R', 120, -40 - sw * 50, -1); else ik(P, 'R', 96 - br * 2, 18, -1);
  T(P + '_head', (o.head || 0) + S(t * 1.1) * 2 + (o.shiver ? noise1(t * 3, 9) * 2 : 0), 1, 1, o.hx || 0, o.hy || 0);
  // face
  const m = o.m || 'mN'; for (const k of MOUTHS) op(P + '_' + k, k === m ? 1 : 0);
  const b = o.brow || 0;   // +1 worried (inner up), -1 angry, 0 neutral; o.bu lifts both
  T(P + '_bL', -16 * b, 1, 1, 0, -(o.bu || 0)); T(P + '_bR', 16 * b, 1, 1, 0, -(o.bu || 0));
  const lk = o.look || [0, 0]; T(P + '_pup', 0, 1, 1, lk[0], lk[1]);
  const ps = o.pup ?? 1; T(P + '_pupS0', 0, ps, ps); T(P + '_pupS1', 0, ps, ps);
  let lid = o.lid ?? 0; const bp = (t * 0.31 + (o.bph || 0)) % 1; if (!o.noBlink && bp < 0.035) lid = Math.max(lid, S(bp / 0.035 * PI));
  op(P + '_lids', lid > 0.02 ? 1 : 0); T(P + '_lidL', 0, 1, Math.max(0.001, lid)); T(P + '_lidR', 0, 1, Math.max(0.001, lid));
  op(P + '_sweat', o.sweat ? 0.95 : 0); T(P + '_sweat', 0, 1, 1, 0, o.sweat ? (t * 50) % 40 : 0);
  op(P + '_blush', o.blush ?? 0.35); op(P + '_tear', o.tear ? 1 : 0);
}
// ---------------------------------------------------------------- shared helpers
function setBG(n, o = 1) { const e = $('bg_' + n); e.removeAttribute('display'); if (o < 1) e.setAttribute('opacity', o); }
const norm = s => s.toUpperCase().replace(/[^A-Z0-9']/g, '');
function w(c, word, n = 0, end = false) {   // absolute time of the n-th occurrence of a word in clip c (or a word index)
  const L = WT[c]; if (typeof word === 'number') return L[word][end ? 2 : 1];
  let k = 0; for (const x of L) if (norm(x[0]) === norm(word)) { if (k === n) return x[end ? 2 : 1]; k++; }
  console.error('no word', c, word, n); return 0;
}
const rnd = t => { const x = Math.sin(t * 997.13) * 43758.5453; return x - Math.floor(x); };
function moveInto(P, parent, x, y, s, flip = false, o = 1) { const e = $(P); e.setAttribute('display', 'inline'); $(parent).appendChild(e); e.setAttribute('transform', `translate(${x} ${y}) scale(${flip ? -s : s} ${s})`); e.setAttribute('opacity', o); }
