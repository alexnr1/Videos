// two-reel opener timeline: top lands at TT, bottom at TB, the winners clash at TC
const END = 11.2, TT = 6.2, TB = 8.95, TC = 10.0, BS = 2.3, STEP = 254;
const $ = id => document.getElementById(id);
const PIV = {}; document.querySelectorAll('[data-px]').forEach(e => PIV[e.id] = [+e.dataset.px, +e.dataset.py]);
function T(id, r = 0, sx = 1, sy = 1, tx = 0, ty = 0) { const e = $(id); if (!e) return; const [px, py] = PIV[id] || [0, 0];
  e.setAttribute('transform', `translate(${tx} ${ty}) translate(${px} ${py}) rotate(${r}) scale(${sx} ${sy}) translate(${-px} ${-py})`); }
const op = (id, v) => { const e = $(id); if (e) e.setAttribute('opacity', Math.max(0, Math.min(1, v)).toFixed(3)); };
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), S = Math.sin, PI = Math.PI, lerp = (a, b, k) => a + (b - a) * k;
const eo = x => 1 - Math.pow(1 - clamp(x), 3), back = x => { x = clamp(x); const c = 2.2; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const noise1 = (t, k) => S(t * 12.9 + k) * 0.5 + S(t * 31.7 + k * 2.1) * 0.3 + S(t * 57.3 + k * 3.7) * 0.2;
const pulse = (t, t0, a = 0.04, d = 0.22) => t < t0 - a ? 0 : t < t0 ? (t - t0 + a) / a : Math.exp(-(t - t0) / d);
// reel position (card index under the pointer): fast spin, stops a hair past the winner, clicks back (near miss)
function reelIdx(t, land, W, D = 18, over = 0.42) { const k = 1 - Math.pow(1 - clamp(t / land), 3.2); return t < land ? W + over - D * (1 - k) : W + over - over * eo((t - land) / 0.3); }
function reel(nm, n, idx, t, land, mbId) {
  for (let i = 0; i < n; i++) { const x = (i - idx) * STEP, e = $(nm + 'w' + i);
    if (Math.abs(x) * 1.3 > 760) { e.setAttribute('display', 'none'); continue; } e.removeAttribute('display');
    const dist = Math.abs(x) / STEP, win = i === Math.round(idx) && t > land + 0.3;
    const sc = (1 - Math.min(dist, 1.5) * 0.12) * (win ? 1 + 0.12 * eo((t - land - 0.3) / 0.15) : 1);
    e.setAttribute('transform', `translate(${x} 0) scale(${sc})`); e.setAttribute('opacity', t > land + 0.3 && !win ? 0.35 : (1 - Math.min(dist, 2) * 0.25).toFixed(2)); }
  const tt = nm === 'rb' ? Math.max(0, t - BS) : t, ll = nm === 'rb' ? land - BS : land; const sp = nm === 'rb' && t < BS ? 0 : Math.abs(reelIdx(tt + 0.01, ll, 0) - reelIdx(tt, ll, 0)) * 100; $(mbId).setAttribute('stdDeviation', `${Math.min(18, sp * 0.9).toFixed(1)} 0`);
}
window.__frame = function (t) {
  const z = 1 + 0.25 * (1 - eo(t / 0.5)); let shk = 22 * pulse(t, TC + 0.25, 0.02, 0.3) + 10 * pulse(t, TT + 0.3, 0.02, 0.2) + 10 * pulse(t, TB + 0.3, 0.02, 0.2);
  $('cam').setAttribute('transform', `translate(${540 + noise1(t, 1) * shk} ${960 + noise1(t, 2) * shk}) scale(${z}) translate(-540 -960)`);
  reel('rt', CFG.nt, reelIdx(t, TT, CFG.wt, 30), t, TT, 'mbs'); reel('rb', CFG.nb, reelIdx(Math.max(0, t - BS), TB - BS, CFG.wb, 16), t, TB, 'mbs2');
  for (const [nm, land, name] of [['rt', TT, CFG.names[0]], ['rb', TB, CFG.names[1]]]) { $(nm + 'wt').textContent = name; const k = back((t - land - 0.3) / 0.3); op(nm + 'win', clamp((t - land - 0.3) / 0.05)); T(nm + 'win', 0, k, k); }
  document.querySelectorAll('.ray0').forEach(e => e.setAttribute('opacity', (0.05 + 0.1 * pulse(t, TT + 0.3, 0.02, 0.5)).toFixed(3)));
  document.querySelectorAll('.ray1').forEach(e => e.setAttribute('opacity', (0.05 + 0.1 * pulse(t, TB + 0.3, 0.02, 0.5)).toFixed(3)));
  { const k = back((t - TB - 0.35) / 0.3); op('all8', clamp((t - TB - 0.35) / 0.06)); T('all8', 0, k, k);
    document.querySelectorAll('.m8').forEach((e, i) => e.setAttribute('opacity', clamp((t - TB - 0.35 - i * 0.04) / 0.05)));
    const k2 = back((t - TB - 0.75) / 0.25); op('all8t', clamp((t - TB - 0.75) / 0.05)); T('all8t', 0, k2 * 1.0, k2 * 1.0); }
  if (t > TB + 0.3) op('rbwin', 0);
  T('vs', S(t * 3) * 6, 1 + 0.08 * S(t * 8), 1 + 0.08 * S(t * 8));
  // clash: both winners fly in and slam together
  const c = clamp((t - TC) / 0.25); op('clash', clamp((t - TC) / 0.1));
  T('ct', lerp(0, -10, c), lerp(1.46, 1.9, c), lerp(1.46, 1.9, c), lerp(540, 330, eo(c)), lerp(600, 860, eo(c)));
  T('cb', lerp(0, 10, c), lerp(1.46, 1.9, c), lerp(1.46, 1.9, c), lerp(540, 750, eo(c)), lerp(1480, 1060, eo(c)));
  op('bolt', t > TC + 0.25 ? 0.4 + 0.6 * Math.abs(S(t * 30)) : 0);
  const h = back((t - TC - 0.35) / 0.3); op('ctitle', clamp((t - TC - 0.35) / 0.05)); T('ctitle', 0, h, h);
  op('flash', 0.8 * Math.max(pulse(t, TT + 0.3, 0.02, 0.1), pulse(t, TB + 0.3, 0.02, 0.1), pulse(t, TB + 0.75, 0.02, 0.1), pulse(t, TC + 0.25, 0.02, 0.15)));
};
window.addEventListener('load', () => { __frame(0); window.READY = true; });

// ---- sound for the opener
function scheduleSound(T0) {
  if (!AC) return; bus = AC.createGain(); bus.connect(master); const at = (t, fn, ...a) => { if (t >= 0 && t < END) fn(T0 + t, ...a); };
  drone(T0, 0, END, 38, 1.0); at(0, SFX.whoosh, 0.5); at(0.02, SFX.boom);
  for (const [s0, land, W, D] of [[0, TT, CFG.wt, 30], [BS, TB, CFG.wb, 16]]) { let last = null;
    for (let t = s0; t < land + 0.3; t += 0.003) { const n = Math.floor(reelIdx(t - s0, land - s0, W, D) + 0.5); if (last !== null && n !== last) at(t, tick, false); last = n; }
    at(land + 0.3, SFX.slam); at(land + 0.3, SFX.boom); at(land + 0.35, SFX.ding); }
  at(TB + 0.75, SFX.slam); at(TB + 0.75, SFX.boom); at(TB + 0.75, SFX.stinger); at(TC, SFX.whoosh, 0.3); at(TC + 0.25, SFX.hit); at(TC + 0.25, SFX.boom); at(TC + 0.25, SFX.stinger); at(TC + 0.3, crack); heart(T0, TC + 0.6, END, 70, 90, 0.6, 0.8);
}
