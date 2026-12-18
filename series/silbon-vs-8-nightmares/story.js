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
// ---------------------------------------------------------------- El Silbón: reach + sack
let SBP = [0, 0, 1, false];
function sb(x, fy, s, flip = false, o = {}, t = 0) { SBP = [x, fy, s, flip]; stand('SB', x, fy, s, flip, o.op ?? 1); pSB(t, o); }
function sackXY() { const [x, fy, s, flip] = SBP, hy = fy - 470 * s; return [x + (flip ? -1 : 1) * 170 * s, hy - 300 * s]; }
function reach(tx, ty, k) {   // swing El Silbón's long arm toward a world point (k = 0..1)
  const [x, fy, s, flip] = SBP, hy = fy - 470 * s, shx = x + (flip ? 60 : -60) * s, shy = hy - 420 * s;
  const vx = tx - shx, vy = ty - shy, ang = Math.atan2(flip ? vx : -vx, vy) * 180 / PI, st = Math.max(1, Math.hypot(vx, vy) / (450 * s));
  T('SB_armL', ang * k, 1, 1 + (st - 1) * k);
}
const GRABS = [['JA', 51.25], ['CH', 54.2], ['FR', 56.5], ['LF', 61.3], ['GF', 65.55], ['MY', 67.4], ['PW', 72.7], ['SL', 77.7]];
function bulge(t) { let b = 0; for (const [, g] of GRABS) b = Math.max(b, pulse(t, g + 0.45, 0.05, 0.35)); return b; }
function grabbed(P, t, ts, x, fy, s, flip, o = {}) {   // pose normally until ts, then fly into the sack
  if (t < ts) { stand(P, x, fy, s, flip); pose(P, t, o); return 0; }
  const k = clamp((t - ts) / 0.45); if (k >= 1) return 1;
  const [sx, sy] = sackXY(), hy0 = fy - (FOOT[P] || 400) * s, e = eio(k);
  put(P, lerp(x, sx, e), lerp(hy0, sy, e) - S(k * PI) * 180, s * (1 - 0.92 * e), flip, 1, (flip ? -1 : 1) * 540 * e);
  pose(P, t, { ...o, armL: 70, armR: -70, legL: 30, legR: -30 }); return k;
}
function spPut(x, y, s, o = 1) { const e = $('SP'); e.setAttribute('display', 'inline'); STAGE.appendChild(e); e.setAttribute('transform', `translate(${x} ${y}) scale(${s})`); e.setAttribute('opacity', o); }
function sp(t) { T('SP_body', S(t * 2) * 2, 1, 1 + S(t * 3) * 0.02, 0, S(t * 4) * 6); for (let n = 0; n < 8; n++) T('SP_leg' + n, (n < 4 ? -1 : 1) * S(t * 6 + n * 1.3) * 8); }
function setC() { $('bgC').removeAttribute('display'); $('bgK').setAttribute('display', 'none'); op('fgC', 1); }
function setK(dawnV = 0) { $('bgC').setAttribute('display', 'none'); $('bgK').removeAttribute('display'); op('fgC', 0); op('dawn', dawnV); op('fogB', 0.6 - 0.4 * dawnV); op('fogF', 0.5 - 0.35 * dawnV); }
function tagT(text, lt, col, size = 66) { $('tagT').setAttribute('font-size', size); tag(text, lt, col); }

// ---------------------------------------------------------------- shots
const SHOTS = [];
const SH = (t0, fn) => SHOTS.push([t0, fn]);
const LOST = [];
REDS.push(39.4, 46.7, 69.4, 76.0, 91.06);
FLASHES.push(46.7, 50.2, 61.3, 65.55, 69.4, 77.7, 91.06);
SHAKES.push([35.4, 8], [46.7, 26], [48.6, 10], [50.2, 18], [53.4, 10], [55.6, 12], [58.3, 8], [59.3, 8], [69.4, 24], [77.7, 20], [91.06, 24]);

SH(0, (lt, t, d) => { dark(1); });
SH(11.2, (lt, t, d) => {   // you wake up
  setC(); face('KD', 540, 860, 2.6); const open = eo((lt - 0.35) / 0.3);
  kd(t, { lid: 1 - open, look: lt < 0.9 ? [0, 0] : [-11 * S((lt - 0.9) * 5), 0], m: lt > 0.7 ? 'mO' : 'mN', brow: 0.5, noBlink: true });
  dark(1 - eo(lt / 0.5)); cam(540, 960, 1.0 + lt * 0.03);
});
SH(12.1, (lt, t, d) => {   // wide: getting up in the cane
  setC(); stand('KD', 540, 1520, .85); kd(t, { dy: 150 * (1 - eo(lt / 0.9)), head: S(lt * 2.4) * 10, look: [S(lt * 2.4) * 12, 0], brow: 0.6, m: 'mO' });
  cam(540, 1200, 1.0 + lt * 0.05);
});
SH(13.75, (lt, t, d) => {   // no shoes (odd socks)
  setC(); stand('KD', 540, 1520, .85); kd(t, { wiggle: true, look: [0, 10], brow: 0.8, m: 'mF' }); cam(540, 1420, 2.4 + lt * 0.08);
});
SH(14.75, (lt, t, d) => {   // no phone: patting pockets
  setC(); stand('KD', 540, 1760, 1.5); const p = S(lt * 14) * 14;
  kd(t, { L: [-52, -30 + p], R: [52, -30 - p], look: [0, 10], brow: 1, m: 'mF', head: -6 }); cam(540, 1180, 1.0);
});
SH(15.9, (lt, t, d) => {   // walks to the old post
  setC(); const k = eio(lt / 1.6), x = lerp(640, 470, k); stand('KD', x, 1580, .8);
  kd(t, { run: lt < 1.6 ? 1.1 : 0, bob: 6, head: -10, look: [-12, 2], brow: 0.6, m: 'mN' });
  cam(lerp(600, 420, eio(lt / d)), lerp(1250, 1330, eio(lt / d)), lerp(1.08, 1.5, eio(lt / d)));
});
SH(17.7, (lt, t, d) => {   // the carving
  setC(); stand('KD', 470, 1580, .8); kd(t, { head: -10, look: [-12, 0], brow: 0.8 }); cam(400, 1360, 1.6);
  CAPY = 1760; const k = eo(lt / 0.35); op('postC', k); T('postC', 0, 1, 1, 0, 0);
  [19.8, 20.7, 22.0, 22.35].forEach((s, i) => { const q = clamp((t - s) / 0.25); op('pl' + i, q); T('pl' + i, 0, 1, 1, 0, 0); });
  dark(0);
});
SH(23.6, (lt, t, d) => {   // the cane moves
  setC(); stand('KD', 540, 1580, .8); kd(t, { head: S(lt * 1.5) * 6, look: [-10, 0], brow: 1, m: 'mO', shiver: true });
  const mv = win(t, 23.9, 25.3, 0.2); T('fgC', noise1(t, 3) * 2 * mv, 1, 1, noise1(t * 1.3, 4) * 16 * mv, 0);
  stand('JA', lerp(80, 260, lt / d), 1330, .33, true, 0.55); pose('JA', t, { walk: 0.9, amp: 16 });
  cam(540, 1250, 1.12 + lt * 0.02);
});
SH(25.4, (lt, t, d) => {   // LEFT ... RIGHT
  setC(); face('KD', 540, 880, 2.6); const L = eo((t - 25.5) / 0.08), R = eo((t - 26.4) / 0.08);
  kd(t, { look: [lerp(-13 * L, 13, R), 0], head: lerp(-8 * L, 8, R), brow: 1, m: 'mW', sweat: lt > 0.6, pup: 0.8, noBlink: true });
  T('fgC', noise1(t, 3) * 1.5, 1, 1, noise1(t * 1.3, 4) * 10, 0); cam(540, 960, 1.0 + lt * 0.04);
});
SH(27.45, (lt, t, d) => {   // a machete scrapes
  setC(); face('JA', 250, 760, 1.6, true); pose('JA', t, { armR: lerp(150, 168, eo(lt / 1.2)), head: 8 }); dark(0.22);
  T('fgC', noise1(t, 3) * 1.2, 1, 1, 0, 0); cam(320, 880, 1.08 + lt * 0.03);
});
SH(29.35, (lt, t, d) => {   // knives tap
  setC(); face('FR', 830, 800, 1.6, false); pose('FR', t, { armR: 150 + Math.abs(S(t * 22)) * 6, head: -6 }); dark(0.22);
  cam(760, 900, 1.08 + lt * 0.03);
});
SH(30.9, (lt, t, d) => {   // a red balloon over the leaves
  setC(); stand('KD', 540, 1640, .95); kd(t, { look: [6, -12], head: 4, bu: 6, brow: 1, m: 'mO' });
  item('IT_bal', 620 + S(t * 0.9) * 20, lerp(980, 760, eo(lt / d)), 0.55, S(t * 1.5) * 6);
  cam(560, lerp(1150, 1080, eio(lt / d)), 1.02);
});
SH(33.8, (lt, t, d) => {   // you don't breathe
  setC(); face('KD', 540, 820, 3.2); kd(t, { L: [-6, -252, 1], pup: 0.55, look: [4, 0], sweat: true, brow: 1, bu: 4, m: 'mN', noBlink: true, shiver: true });
  RED0 = 0.15; cam(540, 960, 1.0 + lt * 0.08);
});
SH(35.3, (lt, t, d) => {   // you run
  setC(); const k = eio(lt / d), fy = lerp(1320, 1990, k); stand('KD', 540 + S(lt * 6) * 20, fy, lerp(.5, 1.7, k));
  kd(t, { run: 2.6, m: 'mS', brow: 1, bu: 6, lean: 0, look: [0, 0] }); SHK = 6; T('fgC', 0, 1 + k * 0.08, 1 + k * 0.08); cam(540, 1250, 1.0);
});
SH(36.8, (lt, t, d) => {   // into a clearing... bad idea
  setK(); const k = eo(lt / 0.9), x = lerp(-120, 540, k); stand('KD', x, 1680, .95);
  kd(t, { run: lt < 0.9 ? 2.4 : 0, lean: lt < 0.9 ? 0 : -6 * (1 - eo((lt - 0.9) / 0.3)), m: 'mO', brow: lt > 1.2 ? 1 : 0.6, bu: lt > 1.2 ? 8 : 0, look: lt > 1.2 ? [0, 0] : [6, 0], pup: lt > 1.2 ? 0.55 : 1, sweat: lt > 1.2 });
  const pz = eo((t - 38.0) / 0.2); cam(lerp(540, x, pz), lerp(1300, 1250, pz), lerp(1.0, 1.7, pz));
});
const RING8 = [['JA', 170, 1560, .62, true], ['FR', 330, 1460, .52, true], ['PW', 455, 1400, .46, true], ['SL', 640, 1385, .44, false], ['CH', 770, 1560, .44, false], ['GF', 905, 1500, .58, false], ['MY', 110, 1830, .82, true], ['LF', 960, 1820, .82, false]];
SH(39.3, (lt, t, d) => {   // eight of them, all around you
  setK(); RING8.forEach(([P, x, fy, s, fl], i) => { const k = eo((lt - 0.1 - i * 0.14) / 0.35); if (k <= 0) return; stand(P, x, fy + 30 * (1 - k), s, fl, k); pose(P, t, { ph: i, head: S(t * 1.3 + i) * 4 }); });
  stand('KD', 540, 1720, .95); kd(t, { head: S(lt * 3) * 12, look: [S(lt * 3) * 12, 0], m: 'mW', brow: 1, sweat: true, pup: .65, shiver: true });
  RED0 = 0.22; cam(540, 1360, lerp(1.25, 1.02, eio(lt / d)));
});
SH(41.9, (lt, t, d) => {   // a whistle... far away
  setK(); face('KD', 540, 880, 2.5); kd(t, { look: [10, -12], head: 6, m: lt > 1.0 ? 'mO' : 'mN', brow: 0.5, bu: 6, sweat: true });
  if (lt > 0.9) rings(880, 320, t, 140, false, 1); cam(540, 960, 1.0 + lt * 0.02);
});
SH(45.15, (lt, t, d) => {   // ...which means he's right behind you
  setK(); const up = eo((lt - 0.2) / 1.2); sb(760, lerp(2700, 1900, up), 1.3, false, { eyeS: 1 + 0.4 * pulse(t, 46.7, 0.03, 0.5), lean: -6 * up }, t);
  stand('KD', 380, 1920, 1.55); const turn = eo((t - 46.25) / 0.3), j = pulse(t, 46.7, 0.03, 0.3);
  kd(t, { head: 14 * turn, look: [13 * turn, -4 * turn], m: t > 46.7 ? 'mS' : 'mN', brow: t > 46.7 ? 1 : 0.6, bu: t > 46.7 ? 10 : 0, pup: t > 46.7 ? 0.5 : 1, dy: -40 * j, sweat: t > 46.7 });
  if (lt < 1.6) rings(900, 700, t, 90, false); cam(560, 1130, 1.0 + lt * 0.03);
});
SH(47.85, (lt, t, d) => {   // Jason swings first; the long arm catches the blade; into the sack
  setK(); sb(800, 1900, 1.15, false, {}, t);
  const jx = lerp(60, 340, eo(lt / 0.7)), sw = t < 48.6 ? 155 : t < 50.2 ? lerp(155, 120, eo((t - 48.6) / 0.15)) : 120;
  grabbed('JA', t, 51.25, jx, 1760, .78, true, { armR: sw, walk: lt < 0.7 ? 1.6 : 0, lean: 6 });
  if (t > 49.5) { const k = t < 51.25 ? eo((t - 49.5) / 0.6) : 1 - eo((t - 51.5) / 0.4); reach(jx + 120, 1140, k); }
  stand('KD', 560, 1780, .95); kd(t, { crouch: t > 48.5 ? eo((t - 48.5) / 0.2) : 0, L: t > 48.5 ? [-70, -420, -1] : null, R: t > 48.5 ? [70, -420, 1] : null, m: 'mS', brow: 1, bu: 8, pup: .55 });
  T('SB_sack', S(t * 1.1) * 3, 1 + 0.12 * bulge(t), 1 + 0.12 * bulge(t)); cam(560, 1330, 1.05);
});
SH(53.1, (lt, t, d) => {   // Chucky jumps. Sack.
  setK(); sb(820, 1900, 1.15, false, {}, t); const k = clamp(lt / 1.1);
  if (t < 54.2) { const x = lerp(120, 480, k), fy = lerp(1820, 1640, k) - S(k * PI) * 420; stand('CH', x, fy, .5, true, 1, -20 * k); pose('CH', t, { armL: 120, armR: -60, legL: 30, legR: -20 }); }
  else grabbed('CH', t, 54.2, 480, 1640 - S(clamp(1.1 / 1.1) * PI) * 420, .5, true, {});
  if (t > 53.7) reach(480, 1380, t < 54.2 ? eo((t - 53.7) / 0.4) : 1 - eo((t - 54.5) / 0.4));
  stand('KD', 560, 1780, .95); kd(t, { crouch: eo((lt - 0.3) / 0.2), L: [-70, -420, -1], R: [70, -420, 1], m: 'mS', brow: 1, bu: 8, pup: .55 });
  T('SB_sack', S(t * 1.1) * 3, 1 + 0.12 * bulge(t), 1 + 0.12 * bulge(t)); cam(560, 1330, 1.05);
});
SH(55.35, (lt, t, d) => {   // Freddy's claws. Sack.
  setK(); sb(930, 1960, 1.3, false, {}, t);
  const sw = 150 - 70 * Math.max(pulse(t, 55.65, 0.06, 0.18), pulse(t, 55.95, 0.06, 0.18));
  grabbed('FR', t, 56.5, 300, 1840, .85, true, { armR: sw, lean: 8 });
  if (t > 56.1) reach(420, 1250, t < 56.5 ? eo((t - 56.1) / 0.35) : 1 - eo((t - 56.8) / 0.4));
  stand('KD', 620, 1880, 1.05); kd(t, { crouch: 1, L: [-70, -420, -1], R: [70, -420, 1], m: 'mS', brow: 1, bu: 8, pup: .55, shiver: true });
  T('SB_sack', S(t * 1.1) * 3, 1 + 0.12 * bulge(t), 1 + 0.12 * bulge(t)); cam(600, 1300, 1.08);
});
SH(57.8, (lt, t, d) => {   // Leatherface revs... too loud to hear the whistle
  setK(); const rev = t < 61.3 ? 1 : 0; SHK = 4 * rev;
  if (t > 60.5) sb(lerp(1350, 840, eo((t - 60.5) / 0.4)), 1980, 1.35, false, {}, t);
  grabbed('LF', t, 61.3, 420, 1900, 1.05, true, { armL: noise1(t * 3, 2) * 4 * rev, head: noise1(t, 4) * 3 });
  T('LF_chain', 0, 1, 1, noise1(t * 4, 4) * 5 * rev, noise1(t * 4, 5) * 5 * rev);
  if (t > 60.4 && t < 61.3) rings(860, 760, t, 90, false);
  if (t > 60.9) reach(560, 1200, t < 61.3 ? eo((t - 60.9) / 0.3) : 1 - eo((t - 61.6) / 0.4));
  T('SB_sack', S(t * 1.1) * 3, 1 + 0.12 * bulge(t), 1 + 0.12 * bulge(t)); RED0 = 0.12 * rev; cam(560, 1150, 1.0 + lt * 0.015);
});
SH(62.6, (lt, t, d) => {   // Ghostface calls your phone
  setK(); stand('GF', 300, 1840, 1.0, true); pose('GF', t, { head: 6 }); op('GF_screen', 0.6 + 0.4 * Math.abs(S(t * 8)));
  stand('KD', 780, 1880, 1.0); kd(t, { look: [0, 12], head: -4, m: 'mO', brow: 1, L: [-40, -30], R: [50, -20] });
  if (Math.floor(t * 2.5) % 2 === 0) { const e = $('FX_ring'); e.setAttribute('display', 'inline'); STAGE.appendChild(e); e.setAttribute('transform', 'translate(840 1680) scale(.8)'); }
  cam(540, 1250, 1.0);
});
SH(64.65, (lt, t, d) => {   // El Silbón picks up
  setK(); face('SB', 560, 760, 1.9); pSB(t, { eyeS: 1.1 }); item('IT_phone', 470, 800, 1.6, -20); T('SB_armL', 40); cam(540, 960, 1.0 + lt * 0.03);
});
SH(65.5, (lt, t, d) => {   // ...and Ghostface is gone
  setK(); sb(820, 1960, 1.3, false, {}, t); grabbed('GF', t, 65.55, 300, 1840, 1.0, true, { head: 6 });
  reach(380, 1250, 1 - eo((t - 65.8) / 0.4)); T('SB_sack', S(t * 1.1) * 3, 1 + 0.12 * bulge(t), 1 + 0.12 * bulge(t));
  stand('KD', 700, 1880, .95, false, 1); kd(t, { m: 'mO', brow: 0.5, look: [-12, 0] }); cam(560, 1250, 1.0);
});
SH(66.5, (lt, t, d) => {   // Myers doesn't even run
  setK(); sb(840, 1960, 1.35, false, {}, t); grabbed('MY', t, 67.4, 400, 1880, 1.05, true, { head: S(lt * 1.2) * 10 });
  if (t > 67.0) reach(470, 1160, t < 67.4 ? eo((t - 67.0) / 0.35) : 1 - eo((t - 67.7) / 0.4));
  T('SB_sack', S(t * 1.1) * 3, 1 + 0.12 * bulge(t), 1 + 0.12 * bulge(t)); cam(580, 1180, 1.02 + lt * 0.02);
});
SH(68.7, (lt, t, d) => {   // Pennywise becomes your worst fear
  setK(); const g = clamp((t - 69.0) / 0.4);
  if (t < 69.4) { stand('PW', 560, 1760, .9); pose('PW', t, { armL: -20, head: S(t * 9) * 4 }); glitch(t, g); }
  else { spPut(560, 980, 1.6 * back((t - 69.4) / 0.4)); sp(t); }
  stand('KD', 220, 1900, .85); kd(t, { m: 'mS', brow: 1, bu: 10, pup: .5, look: [12, -10], L: [-60, -260, -1], R: [60, -260, 1], shiver: true });
  cam(540, 1150, 1.0);
});
SH(71.1, (lt, t, d) => {   // ...but El Silbón doesn't fear anything
  setK(); face('SB', 560, 820, 2.4); pSB(t, { eyeS: 1.0 }); spPut(560, 300, 2.6, 0.9); sp(t); dark(0.15); cam(540, 960, 1.0 + lt * 0.04);
});
SH(72.35, (lt, t, d) => {   // the spider pops back into a clown, into the sack
  setK(); sb(860, 1960, 1.3, false, {}, t); const sh = clamp(lt / 0.25);
  if (sh < 1) { spPut(560, 980, 1.6 * (1 - sh)); sp(t); }
  grabbed('PW', t, 72.7, 520, 1780, .85, true, { armL: 60 }); if (t > 72.4) reach(560, 1250, t < 72.7 ? eo((t - 72.4) / 0.25) : 1 - eo((t - 73.0) / 0.4));
  T('SB_sack', S(t * 1.1) * 3, 1 + 0.12 * bulge(t), 1 + 0.12 * bulge(t)); cam(580, 1250, 1.0);
});
SH(73.9, (lt, t, d) => {   // Slender Man behind you... the whistle already behind him
  setK(); const a = eo((t - 74.3) / 0.6), b = eo((t - 76.0) / 0.5);
  if (b > 0) { sb(930, lerp(2400, 1800, b), 1.1, false, { eyeS: 1.2 }, t); }
  grabbed('SL', t, 77.7, 760, 1760, .95, false, { op: a }); op('SL', a); T('SL_tend', S(t * 3) * 5); glitch(t, 0.3 * pulse(t, 74.4, 0.05, 0.4));
  if (t > 76.0 && t < 77.7) rings(930, 640, t, 90, false);
  if (t > 77.3) reach(760, 1000, t < 77.7 ? eo((t - 77.3) / 0.3) : 1 - eo((t - 78.0) / 0.4));
  stand('KD', 420, 1960, 1.45); kd(t, { m: t > 74.6 ? 'mW' : 'mN', brow: 1, bu: 6, pup: .55, look: [0, 0], sweat: true, shiver: true });
  T('SB_sack', S(t * 1.1) * 3, 1 + 0.12 * bulge(t), 1 + 0.12 * bulge(t)); RED0 = 0.15 * a; cam(540, 1150, 1.0 + lt * 0.02);
});
SH(79.0, (lt, t, d) => {   // sunrise
  setK(eo(lt / 1.4)); sb(800, 1900, 1.1, false, {}, t); T('SB_sack', S(t * 1.1) * 3, 1.12, 1.12);
  stand('KD', 470, 1800, .95); kd(t, { sit: true, lid: 0.35, m: 'mN', brow: 0.3, look: [4, 0] }); cam(560, 1320, 1.04 - lt * 0.01);
});
SH(80.4, (lt, t, d) => {   // the sack is full... and moving
  setK(1); sb(470, 2300, 1.7, false, {}, t); const w = 0.5 + 0.5 * clamp((t - 81.9) / 0.3);
  T('SB_sack', S(t * 9) * 4 * w, 1.12 + 0.05 * S(t * 13) * w, 1.12 + 0.05 * S(t * 11) * w); const [sx, sy] = sackXY(); cam(sx - 40, sy + 40, 1.25);
});
SH(83.45, (lt, t, d) => {   // he tips his hat... and walks back into the cane
  setK(1); const go = eio((t - 85.0) / 2.2), tip = win(t, 83.55, 84.7, 0.25);
  sb(lerp(760, 920, go), lerp(1900, 1290, go), lerp(1.15, .22, go), go > 0, { walk: go > 0 && go < 1 ? 1 : 0, amp: 14, op: 1 - clamp((t - 86.9) / 0.3) }, t);
  T('SB_hat', -16 * tip, 1, 1, 10 * tip, -40 * tip); T('SB_sack', S(t * 1.1) * 3, 1.12, 1.12);
  stand('KD', 330, 1880, .95); kd(t, { R: go < 0.2 ? [150, -330 + S(t * 12) * 30, 1] : null, m: 'mH', brow: 0.2, look: [12, -6], head: 6 });
  cam(560, 1340, 1.04);
});
SH(87.2, (lt, t, d) => {   // then, far away... a whistle
  setK(1); stand('KD', 540, 1820, 1.25); const w = clamp((t - 88.8) / 0.4);
  kd(t, { m: w > 0.5 ? 'mF' : 'mH', brow: w, look: [10 * w, -4 * w], head: 8 * w });
  if (t > 88.8) rings(900, 1170, t, 60, false, 0.7); cam(560, 1240, 1.0 + lt * 0.02);
});
SH(89.95, (lt, t, d) => {   // which means he's still close
  setK(1); dark(0.25 * clamp((t - 90.5) / 0.4)); face('KD', 520, 860, 3.2);
  kd(t, { pup: lerp(1, 0.45, eo((t - 90.4) / 0.3)), look: [10, 0], m: t > 91.06 ? 'mS' : 'mF', brow: 1, bu: 6, sweat: t > 90.6, noBlink: true });
  op('dEyes', clamp((t - 90.95) / 0.1)); T('dEyes', 0, 1.3, 1.3, 158, -650);
  cam(540, 960, 1.0 + lt * 0.05);
});
SH(92.25, (lt, t, d) => {   // who should the reels pick next?
  setK(1); stand('KD', 540, 1880, 1.3); kd(t, { L: [-190, -70, 1], R: [190, -70, -1], m: 'mO', brow: 0.5, bu: 8, look: [0, -2] });
  op('dEyes', 0.5 + 0.3 * S(t * 3)); T('dEyes', 0, .3, .3, 760, 840);
  const k = back(lt / 0.35); op('endq', 1); T('endq', 0, k, k); if (t > 94.4) tagT('COMMENT A NAME', t - 94.4, '#2aa860', 70);
  cam(540, 1250, 1.0);
});

// ---------------------------------------------------------------- HUD state
const SURV = [2, 14, 27, 39, 52, 66, 79, 91, 100];
function hudState(t) {
  if (t < 39.4 || t >= 92.2) return; op('hud', clamp((t - 39.4) / 0.2));
  let n = 0; for (const [, g] of GRABS) if (t >= g + 0.45) n++;
  $('hudNT').textContent = 8 - n; const pv = SURV[n]; $('hudPT').textContent = pv + '%'; $('hudPT').setAttribute('fill', pv < 40 ? '#ff3a3a' : pv < 80 ? '#ffc23a' : '#5ae07a');
  $('hudBar').setAttribute('width', (182 * pv / 100).toFixed(1)); $('hudBar').setAttribute('fill', pv < 40 ? '#ff3a3a' : pv < 80 ? '#ffc23a' : '#5ae07a');
  let p = 0; for (const [, g] of GRABS) p = Math.max(p, pulse(t, g + 0.45, 0.03, 0.3));
  T('hudN', 0, 1 + p * 0.5, 1 + p * 0.5); T('hudP', 0, 1 + p * 0.4, 1 + p * 0.4);
  for (let i = 0; i < 8; i++) op('pipX' + i, i < n ? 1 : 0);
}
