// ---------------------------------------------------------------- month kids (12 copies of the "you" rig: K0..K11)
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
function kd(P, t, o = {}) {
  const w = o.run || 0, ph = t * 2 * PI * w + (o.ph || 0), br = S(t * 2 * PI * 0.4 + (o.ph || 0));
  const bob = w ? Math.abs(S(ph)) * (o.bob ?? 16) : br * 2.5;
  T(P + '_body', (o.lean || 0) + S(t * 1.2) * 0.8 + (o.shiver ? noise1(t * 2, 7) * 1.5 : 0), 1, 1 + br * 0.012, (o.dx || 0), -bob + (o.dy || 0));
  if (w) {
    const l = Math.max(0, S(ph)), r = Math.max(0, -S(ph));
    T(P + '_legL', -5 * S(ph), 1, 1 - 0.32 * l); T(P + '_legR', -5 * S(ph), 1, 1 - 0.32 * r);
    T(P + '_shinL', 18 * l); T(P + '_shinR', -18 * r);
  } else if (o.sit) {
    T(P + '_legL', 70, 1, .8); T(P + '_legR', -70, 1, .8); T(P + '_shinL', -60); T(P + '_shinR', 60); T(P + '_body', (o.lean || 0), 1, 1, 0, 150 + br * 2 + (o.dy || 0));
  } else { T(P + '_legL', o.legL || 0); T(P + '_legR', o.legR || 0); if (o.wiggle) { T(P + '_shinL', S(t * 14) * 6); T(P + '_shinR', -S(t * 14 + 1) * 6); } }
  const sw = w ? S(ph) : 0;
  if (o.L) ik(P, 'L', o.L[0], o.L[1], o.L[2] ?? 1); else if (w) ik(P, 'L', -120, -40 + sw * 50, 1); else ik(P, 'L', -96 + br * 2, 18, 1);
  if (o.R) ik(P, 'R', o.R[0], o.R[1], o.R[2] ?? -1); else if (w) ik(P, 'R', 120, -40 - sw * 50, -1); else ik(P, 'R', 96 - br * 2, 18, -1);
  T(P + '_head', (o.head || 0) + S(t * 1.1) * 2 + (o.shiver ? noise1(t * 3, 9) * 2 : 0), 1, 1, o.hx || 0, o.hy || 0);
  const m = o.m || 'mN'; for (const k of MOUTHS) op(P + '_' + k, k === m ? 1 : 0);
  const b = o.brow || 0;
  T(P + '_bL', -16 * b, 1, 1, 0, -(o.bu || 0)); T(P + '_bR', 16 * b, 1, 1, 0, -(o.bu || 0));
  const lk = o.look || [0, 0]; T(P + '_pup', 0, 1, 1, lk[0], lk[1]);
  const ps = o.pup ?? 1; T(P + '_pupS0', 0, ps, ps); T(P + '_pupS1', 0, ps, ps);
  let lid = o.lid ?? 0; const bp = (t * 0.31 + (o.bph || 0)) % 1; if (!o.noBlink && bp < 0.035) lid = Math.max(lid, S(bp / 0.035 * PI));
  op(P + '_lids', lid > 0.02 ? 1 : 0); T(P + '_lidL', 0, 1, Math.max(0.001, lid)); T(P + '_lidR', 0, 1, Math.max(0.001, lid));
  op(P + '_sweat', o.sweat ? 0.95 : 0); T(P + '_sweat', 0, 1, 1, 0, o.sweat ? (t * 50) % 40 : 0);
  op(P + '_blush', o.blush ?? 0.35); op(P + '_tear', o.tear ? 1 : 0);
  T(P + '_tag', 0, o.tagS ?? 1, o.tagS ?? 1); op(P + '_tag', o.tag ?? 1); op(P + '_x', o.x ? 1 : 0);
}
const K = i => 'K' + i;
// kid by month index at foot position
function kid(i, x, fy, s, t, o = {}, flip = false, opa = 1, rot = 0) { stand(K(i), x, fy, s, flip, opa, rot); kd(K(i), t, { ph: i * 1.7, bph: i * 0.37, ...o }); }

// ---------------------------------------------------------------- monster poses
function mon(P, t, o = {}) { pose(P, t, { brf: 0.35, ...o }); if (o.eyes !== undefined) op(P + '_eyes', o.eyes); }
function flame(t) { for (let k = 0; k < 5; k++) T('FI' + k, noise1(t * 0.8, k) * 6, 1 + 0.08 * noise1(t * 1.3, k + 3), 1 + 0.16 * noise1(t * 1.7, k + 7)); }
function campfire(x, y, s, t) { item('IT_fire', x, y, s); flame(t); }
function setBG(n) { $('bg_' + n).removeAttribute('display'); }
function word(txt, x, y, lt, s = 1, col = '#fff', d = 1.2) {
  if (lt < 0 || lt > d) return; $('WDT').textContent = txt; $('WDT').setAttribute('fill', col);
  const k = back(lt / 0.18); item('FX_word', x, y + S(lt * 30) * 3, s * k, noise1(lt, 3) * 4, clamp((d - lt) / 0.2));
}
function bubble(id, txt, x, y, lt, d = 2, flip = false, w = 460, fs = 64) {
  if (lt < 0 || lt > d) return; $(id + 'T').textContent = txt; $(id + 'T').setAttribute('font-size', fs);
  $(id + 'R').setAttribute('x', -w / 2); $(id + 'R').setAttribute('width', w);
  const k = back(lt / 0.2); item(id, x, y, k, 0, clamp((d - lt) / 0.15)); T(id + 'P', 0, flip ? -1 : 1, 1);
}
function vSplash(x, y, lt, s = 1) { if (lt < 0 || lt > 0.8) return; item('FX_spl', x, y, s, 0, clamp((0.8 - lt) / 0.4)); for (let k = 0; k < 11; k++) $('SP' + k).setAttribute('transform', `rotate(${-70 + k * 14}) translate(0 ${-eo(lt / 0.5) * 120}) scale(${0.6 + eo(lt / 0.4)})`); }
function vBubbles(x, y, lt, s = 1) { if (lt < 0) return; item('FX_bub', x, y, s); for (let k = 0; k < 6; k++) { const q = (lt * 0.9 + k / 6) % 1; $('BU' + k).setAttribute('transform', `translate(${S(q * 9 + k) * 12} ${-q * 160})`); $('BU' + k).setAttribute('opacity', (1 - q).toFixed(2)); } }

// ---------------------------------------------------------------- overlays: card, rule, stamp, HUD
const MN = ['JANUARY', 'FEBRUARY', 'MARCH', 'APRIL', 'MAY', 'JUNE', 'JULY', 'AUGUST', 'SEPTEMBER', 'OCTOBER', 'NOVEMBER', 'DECEMBER'];
const MC = ['#7fd4ff', '#ff6fb1', '#5fd35a', '#2fd0c2', '#d6e94a', '#ffd23f', '#ff4f45', '#ff9b2f', '#4f7dff', '#b673ff', '#d2875a', '#f3f3f6'];
function card(i, name, lt, d, nsz = 70) {   // big for 1.5 s, then shrinks to the top right
  if (lt < 0 || lt > d) return;
  $('cardM').textContent = MN[i]; $('cardM').setAttribute('fill', MC[i]); $('cardN').textContent = name; $('cardN').setAttribute('font-size', nsz);
  const k = back(lt / 0.3), c = eio((lt - 1.5) / 0.4);
  const s = lerp(0.6 + 0.4 * k, 0.5, c), tx = lerp(0, 270, c), ty = lerp(0, -300, c);
  op('card', clamp(lt / 0.08) * clamp((d - lt) / 0.2)); T('card', 0, s, s, tx, ty);
}
function rule(txt, lt, d, size = 66) {
  if (lt < 0 || lt > d) return; $('ruleT').textContent = txt; $('ruleT').setAttribute('font-size', size);
  const k = back(lt / 0.25); op('rule', clamp(lt / 0.08) * clamp((d - lt) / 0.2)); T('rule', 0, k, k);
}
function stamp(i, safe, lt, d = 1.3, txt) {
  if (lt < 0 || lt > d) return;
  $('stT').textContent = txt || (safe ? 'SAFE' : 'OUT'); $('stM').textContent = MN[i];
  const col = safe ? '#2ad06a' : '#ff2a2a'; $('stT').setAttribute('fill', col); $('stR').setAttribute('stroke', col);
  const k = lt < 0.12 ? lerp(2.2, 1, eo(lt / 0.12)) : 1 + 0.03 * S(lt * 9);
  op('stamp', clamp(lt / 0.05) * clamp((d - lt) / 0.2)); T('stamp', safe ? 0 : -6, k, k);
}
const OUTS = [], SAFES = [];   // [time, month index]
function hudState(t) {
  const on = clamp((t - HUD_ON) / 0.3) * clamp((HUD_OFF - t) / 0.3); op('hud', on); if (on <= 0) return;
  let n = 12, last = null; for (const [tt, i] of OUTS) if (t >= tt) { n--; last = [tt, i]; }
  $('hudT').textContent = n; $('hudL').setAttribute('x', n >= 10 ? 250 : 160);
  let p = 0; for (const [tt] of OUTS) p = Math.max(p, pulse(t, tt, 0.03, 0.3)); T('hudN', 0, 1 + p * 0.4, 1 + p * 0.4);
  if (last && t - last[0] < 3.2) {
    const lt = t - last[0]; $('pillT').textContent = MN[last[1]] + ' OUT'; $('pillR').setAttribute('stroke', MC[last[1]]);
    $('pillR').setAttribute('width', 130 + MN[last[1]].length * 25 + 90);
    op('pill', clamp(lt / 0.1) * clamp((3.2 - lt) / 0.3)); const k = back(lt / 0.3); T('pill', 0, k, k);
  }
}
let HUD_ON = 6, HUD_OFF = 1e9;
// tags of eliminated months get crossed out
const isOut = (i, t) => OUTS.some(([tt, j]) => j === i && t >= tt);

// ---------------------------------------------------------------- El Silbón reach, smoke puffs
let SBP = [0, 0, 1, false];
function reach(tx, ty, k) {
  const [x, fy, s, flip] = SBP, hy = fy - 470 * s, shx = x + (flip ? 60 : -60) * s, shy = hy - 420 * s;
  const vx = tx - shx, vy = ty - shy, ang = Math.atan2(flip ? vx : -vx, vy) * 180 / PI, st = Math.max(1, Math.hypot(vx, vy) / (450 * s));
  T('SB_armL', ang * k, 1, 1 + (st - 1) * k);
}
function puff(id, n, x, y, lt, s = 1, dur = 0.9, spread = 160) {
  if (lt < 0 || lt > dur) return; item(id, x, y, s, 0, clamp((dur - lt) / (dur * 0.6)));
  for (let i = 0; i < n; i++) { const an = i / n * 2 * PI + 0.4, r = spread * eo(lt / dur) * (0.6 + 0.4 * (i % 3) / 2); $('FX_m' + i).setAttribute('transform', `translate(${Math.cos(an) * r} ${Math.sin(an) * r * 0.45 - lt * 60}) scale(${0.5 + eo(lt / dur)})`); }
}
function clipW(P) { const g = $('wclip'); g.appendChild($(P)); STAGE.appendChild(g); }
