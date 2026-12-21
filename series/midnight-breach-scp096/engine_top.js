// Midnight Breach: SCP-096 "The Shy Guy": the whole timeline. __frame(t) poses every rig and sets every shot.
const END = 125.6;
const $ = id => document.getElementById(id);
const PIV = {}; document.querySelectorAll('[data-px]').forEach(e => PIV[e.id] = [+e.dataset.px, +e.dataset.py]);
Object.assign(PIV, { PW_mouth: [0, -455], SB_eyes: [0, -548], FR_eyes: [0, -486] });
function T(id, r = 0, sx = 1, sy = 1, tx = 0, ty = 0) {
  const e = $(id); if (!e) return; const [px, py] = PIV[id] || [0, 0];
  e.setAttribute('transform', `translate(${tx} ${ty}) translate(${px} ${py}) rotate(${r}) scale(${sx} ${sy}) translate(${-px} ${-py})`);
}
const op = (id, v) => { const e = $(id); if (e) e.setAttribute('opacity', Math.max(0, Math.min(1, v)).toFixed(3)); };
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const eo = x => 1 - Math.pow(1 - clamp(x), 3), eio = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const back = x => { x = clamp(x); const c = 2.2; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const S = Math.sin, PI = Math.PI, lerp = (a, b, k) => a + (b - a) * k;
const noise1 = (t, k) => S(t * 12.9 + k) * 0.5 + S(t * 31.7 + k * 2.1) * 0.3 + S(t * 57.3 + k * 3.7) * 0.2;
const pulse = (t, t0, a = 0.04, d = 0.22) => t < t0 - a ? 0 : t < t0 ? (t - t0 + a) / a : Math.exp(-(t - t0) / d);
const win = (t, a, b, f = 0.15) => clamp((t - a) / f) * clamp((b - t) / f);

// ---------------------------------------------------------------- state reset (every frame starts from the markup)
const STAGE = $('stage');
const RIGS = ['KD', 'S9'];
const INIT = [...document.querySelectorAll('svg [id]')].map(e => [e, e.getAttribute('transform'), e.getAttribute('opacity'), e.getAttribute('display')]);
const ORDER = [...STAGE.children];
function resetAll() {
  for (const [e, t, o, d] of INIT) { t === null ? e.removeAttribute('transform') : e.setAttribute('transform', t); o === null ? e.removeAttribute('opacity') : e.setAttribute('opacity', o); d === null ? e.removeAttribute('display') : e.setAttribute('display', d); }
  for (const P of RIGS) $(P).setAttribute('display', 'none');
  for (const e of ORDER) STAGE.appendChild(e);
}
const FOOT = { KD: 230, WG: 0, S9: 0 }, HEAD = { S9: 1400, GM: 470, WG: 1440, SB: 560, JA: 470, FR: 490, MY: 480, GF: 480, PW: 520, SL: 545, CH: 500, LF: 500, KD: 310 };
function put(P, x, hy, s, flip = false, o = 1, rot = 0) {
  const e = $(P); e.setAttribute('display', 'inline'); STAGE.appendChild(e);
  e.setAttribute('transform', `translate(${x} ${hy}) rotate(${rot}) scale(${flip ? -s : s} ${s})`); e.setAttribute('opacity', clamp(o).toFixed(3));
}
const stand = (P, x, fy, s, flip, o, rot) => put(P, x, fy - (FOOT[P] ?? 400) * s, s, flip, o, rot);
const face = (P, x, hy, s, flip, o, rot = 0) => { const L = (HEAD[P] || 470) * s, a = rot * PI / 180; put(P, x - L * Math.sin(a), hy + L * Math.cos(a), s, flip, o, rot); };   // head centre at (x, hy)

// ---------------------------------------------------------------- camera, shake, flashes
let CAM = [540, 960, 1], SHK = 0;
const cam = (x, y, z) => { CAM = [x, y, z]; };
const SHAKES = [], REDS = [], FLASHES = [];
function applyCam(t) {
  let [x, y, z] = CAM; const hw = 540 / z, hh = 960 / z; x = clamp(x, hw, 1080 - hw); y = clamp(y, hh, 1920 - hh);
  let a = SHK; for (const [s, amp] of SHAKES) a += amp * pulse(t, s, 0.02, 0.3);
  const sx = noise1(t, 1) * a, sy = noise1(t, 2) * a;
  $('cam').setAttribute('transform', `translate(${540 + sx} ${960 + sy}) scale(${z}) translate(${-x} ${-y})`);
  T('fogB', 0, 1, 1, (t * 14) % 1080, 0); T('fogF', 0, 1, 1, -((t * 26) % 1080), 0);
  let r = 0; for (const s of REDS) r = Math.max(r, pulse(t, s, 0.03, 0.7)); op('redv', Math.max(r, RED0));
  let fl = 0; for (const s of FLASHES) fl = Math.max(fl, pulse(t, s, 0.02, 0.12)); op('flash', fl * 0.85);
}
let RED0 = 0;

// ---------------------------------------------------------------- poses
function pose(P, t, o = {}) {
  const w = o.walk || 0, ph = t * 2 * PI * w + (o.ph || 0), A = o.amp ?? (w ? 26 : 0), br = S(t * 2 * PI * (o.brf || 0.45));
  const bob = w ? Math.abs(S(ph)) * (o.bob ?? 12) : br * 3;
  T(P + '_body', (o.lean || 0) + S(t * 1.3) * 1.0, 1, 1 + br * 0.012, 0, -bob + (o.dy || 0));
  T(P + '_legL', S(ph) * A + (o.legL || 0)); T(P + '_legR', -S(ph) * A + (o.legR || 0));
  T(P + '_armL', (o.armL || 0) - S(ph) * A * 0.7 + S(t * 1.7) * 2.5); T(P + '_armR', (o.armR || 0) + S(ph) * A * 0.7 + S(t * 1.9 + 1) * 2.5);
  T(P + '_head', (o.head || 0) + S(t * 1.1) * 2.5 + noise1(t, 3) * 0.6, 1, 1, o.hx || 0, o.hy || 0);
}
function pSB(t, o = {}) {
  pose('SB', t, { brf: 0.3, amp: o.walk ? 16 : 0, bob: 8, ...o });
  op('SB_eyes', (o.eyes ?? 1) * (0.72 + 0.28 * S(t * 5.3))); T('SB_eyes', 0, o.eyeS || 1, o.eyeS || 1);
  T('SB_sack', S(t * 1.1) * 3 + (o.sack || 0)); T('SB_hat', S(t * 0.9) * 2);
}
function pDG(t, o = {}) {
  const w = o.walk || 0, ph = t * 2 * PI * w, A = w ? 24 : 0, br = S(t * 2 * PI * 0.8);
  T('DG_body', o.lean || 0, 1, 1 + br * 0.012, 0, -br * 2 + (o.dy || 0)); T('DG_tail', S(t * (o.wag ?? 11)) * (o.wagA ?? 16) - 8);
  T('DG_legFN', S(ph) * A); T('DG_legBF', S(ph) * A); T('DG_legFF', -S(ph) * A); T('DG_legBN', -S(ph) * A);
  let b = 0; for (const s of o.barks || []) b = Math.max(b, pulse(t, s, 0.04, 0.2));
  T('DG_head', (o.head || 0) - b * 12 + S(t * 1.4) * 2, 1, 1, -b * 16, 0); T('DG_jaw', -(o.jaw || 0) - b * 32);
  return b;
}
function rings(x, y, t, size, loud, sc = 1) {   // whistle sound rings
  const e = $('FX_rings'); e.setAttribute('display', 'inline'); STAGE.appendChild(e); e.setAttribute('transform', `translate(${x} ${y}) scale(${sc})`);
  for (let i = 0; i < 4; i++) { const k = (t * 0.9 + i / 4) % 1, c = $('FX_r' + i); c.setAttribute('r', (20 + k * size).toFixed(1)); c.setAttribute('stroke-width', loud ? 14 : 5); c.setAttribute('opacity', ((1 - k) * (loud ? 0.85 : 0.5)).toFixed(3)); }
}
function item(id, x, y, s = 1, rot = 0, o = 1) { const e = $(id); e.setAttribute('display', 'inline'); STAGE.appendChild(e); e.setAttribute('transform', `translate(${x} ${y}) rotate(${rot}) scale(${s})`); e.setAttribute('opacity', o); }
function chip(text, lt, col = '#d01a1a', lost = false) {
  $('chipT').textContent = text; $('chipR').setAttribute('fill', col);
  const k = back(lt / 0.3); op('chip', clamp(lt / 0.08)); T('chip', 0, 0.6 + 0.4 * k, 0.6 + 0.4 * k);
  if (lost !== false) { op('chipX', clamp((lt - lost) / 0.05)); op('chipT', 1 - clamp((lt - lost) / 0.05)); $('chipR').setAttribute('fill', lt > lost ? '#1a1a1a' : col); }
}
function tag(text, lt, col = '#2aa860') { $('tagT').textContent = text; $('tagR').setAttribute('fill', col); const k = back(lt / 0.3); op('tag', clamp(lt / 0.08)); T('tag', 0, k, k); }
function dark(v) { op('blk', v); }
function glitch(t, v) { op('glitch', v); for (let i = 0; i < 12; i++) { const r = $('gl' + i); r.setAttribute('y', ((i * 160 + Math.abs(noise1(t * 3, i)) * 900) % 1920).toFixed(0)); r.setAttribute('height', (6 + Math.abs(noise1(t, i + 9)) * 50).toFixed(0)); } }
const punch = (lt, d, z0 = 1.0, z1 = 1.06) => z0 + 0.22 * (1 - eo(lt / 0.32)) + (z1 - z0) * eio(lt / d);

