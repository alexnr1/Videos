// El Silbón vs 9 Saviours: the whole timeline. __frame(t) poses every rig and sets every shot.
const END = 120.0;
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
const RIGS = ['SB', 'JA', 'FR', 'MY', 'GF', 'PW', 'SL', 'CH', 'LF', 'DG'];
const INIT = [...document.querySelectorAll('svg [id]')].map(e => [e, e.getAttribute('transform'), e.getAttribute('opacity'), e.getAttribute('display')]);
const ORDER = [...STAGE.children];
function resetAll() {
  for (const [e, t, o, d] of INIT) { t === null ? e.removeAttribute('transform') : e.setAttribute('transform', t); o === null ? e.removeAttribute('opacity') : e.setAttribute('opacity', o); d === null ? e.removeAttribute('display') : e.setAttribute('display', d); }
  for (const P of RIGS) $(P).setAttribute('display', 'none');
  for (const e of ORDER) STAGE.appendChild(e);
}
const FOOT = { SB: 470, SL: 560, CH: 392, DG: 256 }, HEAD = { SB: 560, JA: 470, FR: 490, MY: 480, GF: 480, PW: 520, SL: 545, CH: 500, LF: 500, DG: 80 };
function put(P, x, hy, s, flip = false, o = 1, rot = 0) {
  const e = $(P); e.setAttribute('display', 'inline'); STAGE.appendChild(e);
  e.setAttribute('transform', `translate(${x} ${hy}) rotate(${rot}) scale(${flip ? -s : s} ${s})`); e.setAttribute('opacity', clamp(o).toFixed(3));
}
const stand = (P, x, fy, s, flip, o, rot) => put(P, x, fy - (FOOT[P] || 400) * s, s, flip, o, rot);
const face = (P, x, hy, s, flip, o, rot) => put(P, x, hy + (HEAD[P] || 470) * s, s, flip, o, rot);   // head centre at (x, hy)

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
function hum(P, t, o = {}) {
  const w = o.walk || 0, ph = t * 2 * PI * w + (o.ph || 0), A = o.amp ?? (w ? 26 : 0), br = S(t * 2 * PI * (o.brf || 0.45));
  const bob = w ? Math.abs(S(ph)) * (o.bob ?? 12) : br * 3;
  T(P + '_body', (o.lean || 0) + S(t * 1.3) * 1.0, 1, 1 + br * 0.012, 0, -bob + (o.dy || 0));
  T(P + '_legL', S(ph) * A + (o.legL || 0)); T(P + '_legR', -S(ph) * A + (o.legR || 0));
  T(P + '_armL', (o.armL || 0) - S(ph) * A * 0.7 + S(t * 1.7) * 2.5); T(P + '_armR', (o.armR || 0) + S(ph) * A * 0.7 + S(t * 1.9 + 1) * 2.5);
  T(P + '_head', (o.head || 0) + S(t * 1.1) * 2.5 + noise1(t, 3) * 0.6, 1, 1, o.hx || 0, o.hy || 0);
}
function pSB(t, o = {}) {
  hum('SB', t, { brf: 0.3, amp: o.walk ? 16 : 0, bob: 8, ...o });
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

// ---------------------------------------------------------------- lineup / board helpers
const LINE = [['SB', 540, 1430, .78], ['GF', 200, 1560, .36], ['PW', 390, 1560, .36], ['CH', 690, 1560, .22], ['SL', 880, 1560, .30],
              ['JA', 150, 1800, .42], ['FR', 330, 1800, .42], ['DG', 540, 1800, .5], ['LF', 750, 1800, .42], ['MY', 935, 1800, .42]];
const NUMS = { JA: 0, FR: 1, MY: 2, GF: 3, PW: 4, SL: 5, CH: 6, LF: 7, DG: 8 };
function lineup(t, o = {}) {
  for (const [P, x, fy, s] of LINE) {
    if (P === 'SB' && o.noSB) continue;
    stand(P, x, fy, s, false, 1);
    if (P === 'SB') pSB(t, { eyes: 1 }); else if (P === 'DG') pDG(t); else hum(P, t, { ph: x });
    if (o.nums && NUMS[P] !== undefined) { const n = $('N' + NUMS[P]); n.setAttribute('x', x); n.setAttribute('y', fy - ((FOOT[P] || 400) + (HEAD[P] || 470) + 120) * s - (P === 'DG' ? 60 : 0)); }
  }
  if (o.nums) op('nums', 1);
  hum('PW', t, { armL: 0 }); hum('LF', t); T('LF_chain', 0, 1, 1, noise1(t, 4) * 3, noise1(t, 5) * 3);
}
const BOARD = [['JA', 170, 1230, .38], ['FR', 400, 1230, .38], ['MY', 660, 1230, .38], ['GF', 900, 1230, .38], ['PW', 170, 1760, .38], ['SL', 400, 1760, .29], ['CH', 660, 1760, .22], ['LF', 900, 1760, .38]];

// ---------------------------------------------------------------- shots
const SHOTS = [];
const SH = (t0, fn) => SHOTS.push([t0, fn]);
const LOST = [25.2, 40.0, 48.0, 57.4, 66.3, 75.5, 83.2, 92.6];
REDS.push(0.05, 13.95, 21.45, 24.2, 38.3, 47.2, 56.5, 65.8, 73.3, 91.9, 114.0);
FLASHES.push(0.05, 2.9, 13.95, 24.2, 38.3, 47.2, 56.5, 63.35, 73.3, 91.9, 101.15, 114.0);
SHAKES.push([0.05, 26], [2.9, 12], [13.95, 30], [21.45, 10], [24.2, 26], [38.3, 24], [47.2, 26], [56.5, 26], [63.35, 18], [73.3, 22], [83.0, 10], [91.9, 26], [106.7, 22], [107.25, 18], [114.0, 30]);

// ===== HOOK
const SPIN_T = 2.85, SPIN_TOT = 360 * 5;
const spinR = t => SPIN_TOT * (1 - Math.pow(1 - clamp(t / SPIN_T), 3.4));
SH(0.0, (lt, t, d) => {   // the wheel: who goes in first? Silbón looms behind it
  face('SB', 540, 600, 1.75); pSB(t, { eyeS: 1.2 + 0.2 * S(t * 6) }); dark(0.2);
  const g = $('wheelG'), k = back(lt / 0.35); op('wheelG', 1); g.setAttribute('transform', `translate(540 1250) scale(${0.35 + 0.65 * k})`);
  const r = spinR(lt); $('wheel').setAttribute('transform', `rotate(${-r})`);
  const fr = ((r + 20) % 40) / 40; T('wPtr', lt < SPIN_T ? -22 * Math.pow(1 - fr, 6) : 0);
  const on = Math.floor(t * 9) % 2; document.querySelectorAll('.b0').forEach(e => e.setAttribute('opacity', on ? 1 : .25)); document.querySelectorAll('.b1').forEach(e => e.setAttribute('opacity', on ? .25 : 1));
  op('wGlow', 0.4 + 0.3 * S(t * 10)); const land = pulse(lt, SPIN_T + 0.05, 0.02, 0.35); op('wHi', land * 0.55 + (lt > SPIN_T ? 0.12 : 0));
  const z = eo(lt / 0.9); cam(540, lerp(1250, 960, z), lerp(1.7, 1.0, z));
  if (lt < SPIN_T + 0.05) { const h = back((lt - 0.12) / 0.35); op('hdr', clamp((lt - 0.1) / 0.06)); T('hdr', 0, h, h); }
  else chip('JASON GOES FIRST', lt - SPIN_T - 0.05);
  RED0 = lt < SPIN_T ? 0.3 + 0.2 * S(t * 9) : 0.15; CAPY = 1770;
});
SH(3.4, (lt, t, d) => {   // nine saviours walk into the plains
  const row = ['JA', 'FR', 'MY', 'GF', 'PW', 'SL', 'CH', 'LF', 'DG'];
  row.forEach((P, i) => { const x = 150 + i * 104 - lt * 45, s = { SL: .26, CH: .17, DG: .3 }[P] || .3; stand(P, x, 1470 + (i % 2) * 40, s, false);
    if (P === 'DG') pDG(t, { walk: 1.6 }); else hum(P, t, { walk: 1.1, ph: i }); });
  cam(560, 1250, 1.12);
});
SH(6.1, (lt, t, d) => { dark(0.92); const k = back(lt / 0.35); op('qm', 1); T('qm', 0, k, k); cam(540, 960, 1); });
SH(7.7, (lt, t, d) => {   // THE RULE
  pSB(t); stand('SB', 820, 1240, .16); dark(0.45); op('rule', 1); const k = back(lt / 0.3); T('rule', 0, k, k); $('ruleT').textContent = 'LISTEN.'; cam(540, 960, 1.02 + lt * 0.02);
});
SH(9.2, (lt, t, d) => {   // loud = far
  stand('SB', 820, 1238, .16); pSB(t); rings(820, 1150, t, 700, true); tag('LOUD = FAR', lt - 0.7); cam(600, 1000, 1.05 + lt * 0.02);
});
SH(12.0, (lt, t, d) => {   // quiet = right behind you
  const k = eo((lt - 1.2) / 1.0); face('SB', lerp(1500, 700, k), 700, 2.6); pSB(t, { eyes: lt > 1.9 ? 1 : 0.15, eyeS: 1 + pulse(t, 13.95, 0.03, 0.5) * 0.4, lean: -6 });
  if (lt > 0.4) rings(lerp(1500, 700, k) - 40, 900, t, 110, false); tag(lt < 1.9 ? 'QUIET = ?' : 'QUIET = BEHIND YOU', lt < 1.9 ? lt - 0.3 : lt - 1.9, '#d01a1a');
  cam(540, 1100, 1.08 + lt * 0.03); dark(0.25 + clamp((lt - 3.3) / 0.3));
});
// ===== 1 JASON
SH(15.6, (lt, t, d) => { face('JA', 540, 760, 1.4); hum('JA', t, { armR: 18 + S(t * 3) * 4, brf: 0.9 }); chip('SAVIOUR 1 · JASON', lt); cam(540, 960, punch(lt, d)); });
SH(17.8, (lt, t, d) => {   // charges at the loud whistle
  const x = 200 + lt * 130; stand('JA', x, 1640, .62, true); hum('JA', t, { walk: 1.9, amp: 34, armR: 120, lean: -10, bob: 22 });
  stand('SB', 860, 1215, .12, true, 0.9); pSB(t); rings(860, 1150, t, 520, true, 1); cam(x + 160, 1300, 1.18);
});
SH(21.3, (lt, t, d) => {   // wrong way: he is right behind
  stand('SB', 300, 1690, 1.0, true); pSB(t, { lean: 4 }); stand('JA', 690, 1660, .62, true); hum('JA', t, { armR: 40 }); cam(500, lerp(1050, 1000, lt / d), 1.08 + lt * 0.04);
});
SH(22.6, (lt, t, d) => {   // quiet whistle, mask turns
  face('SB', 300, 520, 2.0, true); pSB(t, { armL: -40 * eo((lt - 0.8) / 0.8) }); rings(330, 640, t, 90, false);
  face('JA', 690, 900, 1.5, true); hum('JA', t, { head: -14 * eo((lt - 0.6) / 0.6), armR: 30 }); cam(540, 960, 1.02 + lt * 0.03); dark(clamp((lt - 1.9) / 0.25));
});
SH(24.9, (lt, t, d) => { item('IT_mask', 540, 1560, 2.0, -24); cam(540, lerp(1520, 1480, lt / d), 1.5 + lt * 0.04); chip('SAVIOUR 1 · JASON', lt + 1, '#d01a1a', 0.3); dark(0.15); });
// ===== 2 FREDDY
SH(28.4, (lt, t, d) => { face('FR', 540, 780, 1.4); hum('FR', t, { armR: 30 + S(t * 4) * 6, brf: 0.6 }); chip('SAVIOUR 2 · FREDDY', lt, '#d01a1a'); cam(540, 960, punch(lt, d)); });
SH(29.9, (lt, t, d) => {   // waits for him to sleep
  stand('SB', 760 - lt * 30, 1360, .36); pSB(t, { walk: 0.5 }); stand('FR', 300, 1790, .74, true); hum('FR', t, { dy: 40, lean: 8, armR: 50 + S(t * 6) * 8, head: 4 }); cam(540, 1250, 1.12 + lt * 0.02);
});
SH(33.1, (lt, t, d) => { face('SB', 540, 820, 3.0); pSB(t, { eyeS: 1.2 + 0.1 * S(t * 4) }); cam(540, 900, 1.0 + lt * 0.05); RED0 = 0.15; });
SH(35.4, (lt, t, d) => {   // he walks all night... Freddy nods off
  stand('SB', 980 - lt * 160, 1420, .42); pSB(t, { walk: 0.7 }); const z = eo((lt - 1.2) / 1.0);
  stand('FR', 230, 1800, .74, true); hum('FR', t, { dy: 40, lean: 8, head: 24 * z, armR: 10 });
  op('FR_eyes', 1 - z); if (z > 0.3) { $('FX_z').setAttribute('display', 'inline'); STAGE.appendChild($('FX_z')); $('FX_z').setAttribute('transform', 'translate(300 1280)');
    for (let i = 0; i < 3; i++) { const k = ((lt * 0.7) + i / 3) % 1; $('FX_z' + i).setAttribute('x', 20 + k * 60 + i * 10); $('FX_z' + i).setAttribute('y', -k * 160); $('FX_z' + i).setAttribute('opacity', (1 - k).toFixed(2)); } }
  cam(540, 1250, 1.12);
});
SH(38.2, (lt, t, d) => { stand('SB', 640, 1840, 1.1); pSB(t, { lean: -10, armL: 30 }); stand('FR', 300, 1800, .74, true); hum('FR', t, { dy: 40, lean: 8, head: 24 }); op('FR_eyes', 0); cam(500, 1150, 1.05); dark(clamp((lt - 0.45) / 0.2)); });
SH(38.9, (lt, t, d) => {   // the hat lands in the dirt
  const k = clamp((lt - 0.1) / 0.9), y = lerp(700, 1590, eio(k)) - (lt > 1.0 ? Math.abs(S((lt - 1.0) * 9)) * 30 * Math.exp(-(lt - 1.0) * 5) : 0);
  item('IT_hat', 540 + S(lt * 5) * 60 * (1 - k), y, 1.8, lerp(-40, 8, k) + S(lt * 6) * 20 * (1 - k)); cam(540, 1400, 1.25); chip('SAVIOUR 2 · FREDDY', lt + 1, '#d01a1a', 1.1); dark(0.1);
});
// ===== 3 MYERS
SH(41.1, (lt, t, d) => { face('MY', 540, 780, 1.4); hum('MY', t, { armR: 10, head: 8 + S(t * 0.8) * 4, brf: 0.3 }); chip('SAVIOUR 3 · MICHAEL', lt); cam(540, 960, punch(lt, d)); });
SH(42.6, (lt, t, d) => { const x = 760 - lt * 60; stand('MY', x, 1830, .78); hum('MY', t, { walk: 0.5, amp: 16, armR: 20 }); cam(x - 60, 1300, 1.22); });
SH(44.4, (lt, t, d) => {   // silence: he rises out of the grass behind him
  stand('MY', 380, 1830, .78); hum('MY', t, { armR: 20, head: -10 * eo((lt - 2.2) / 0.6) });
  const up = eo((lt - 0.6) / 1.6); stand('SB', 780, lerp(2700, 1880, up), 1.15); pSB(t, { lean: -8 * up, armL: 40 * eo((lt - 2.4) / 0.5) });
  cam(560, 1180, 1.05 + lt * 0.02); RED0 = 0.1;
});
SH(47.8, (lt, t, d) => { item('IT_knife', 560, 1560, 1.6, -78); op('IT_glint', 0.6 + 0.4 * S(t * 6)); cam(540, 1500, 1.35 + lt * 0.05); chip('SAVIOUR 3 · MICHAEL', lt + 1, '#d01a1a', 0.2); dark(0.15); });
// ===== 4 GHOSTFACE
SH(49.6, (lt, t, d) => { face('GF', 540, 780, 1.4); hum('GF', t, { armL: -14 + S(t * 2) * 3, head: 6 }); op('GF_screen', 0.6 + 0.3 * S(t * 7)); chip('SAVIOUR 4 · GHOSTFACE', lt); cam(540, 960, punch(lt, d)); });
SH(51.3, (lt, t, d) => {   // a phone rings in the dark
  stand('GF', 360, 1700, .66); hum('GF', t, { head: S(t * 0.9) * 8 }); op('GF_screen', 0.9); dark(0.55);
  item('IT_phone', 820, 1600, 0.9, 70); op('IT_screen', 0.6 + 0.4 * Math.abs(S(t * 14)));
  const r = $('FX_ring'); r.setAttribute('display', 'inline'); STAGE.appendChild(r); r.setAttribute('transform', `translate(760 ${1500 - (t * 2 % 1) * 30})`); r.setAttribute('opacity', (Math.floor(t * 4) % 2 ? 1 : 0.3).toFixed(2)); cam(560, 1350, 1.15);
});
SH(53.9, (lt, t, d) => { face('GF', 460, 820, 2.1); hum('GF', t, { head: -18 * eo((lt - 1.0) / 1.0) }); op('GF_screen', 0.9); rings(900, 720, t, 90, false); dark(0.3); cam(540, 960, 1.02 + lt * 0.03); });
SH(56.4, (lt, t, d) => { face('SB', 720, 640, 2.2); pSB(t, { lean: -10, eyeS: 1.3 }); face('GF', 330, 860, 1.9); hum('GF', t, { head: -18 }); cam(540, 960, 1.05); dark(clamp((lt - 0.7) / 0.2)); });
SH(57.3, (lt, t, d) => { item('IT_phone', 540, 1560, 1.6, 64); op('IT_screen', 0.7 + 0.3 * S(t * 3)); cam(540, 1500, 1.4); chip('SAVIOUR 4 · GHOSTFACE', lt + 1, '#d01a1a', 0.1); dark(0.35); });
// ===== 5 PENNYWISE
SH(58.2, (lt, t, d) => { face('PW', 540, 820, 1.35); hum('PW', t, { armL: -10 + S(t * 2) * 4 }); T('PW_balloon', S(t * 1.6) * 6); chip('SAVIOUR 5 · PENNYWISE', lt); cam(540, 960, punch(lt, d)); });
SH(59.3, (lt, t, d) => {   // the balloon floats toward him
  stand('PW', 220, 1800, .62); hum('PW', t, { armL: 50 }); op('PW_balloon', 0); stand('SB', 860, 1700, .9); pSB(t);
  item('IT_bal', lerp(260, 700, eio(lt / d)), lerp(1060, 960, eio(lt / d)) + S(t * 2) * 14, 1.0, S(t * 1.7) * 8); cam(540, 1150, 1.08);
});
SH(61.6, (lt, t, d) => { face('SB', 540, 760, 2.8); pSB(t, { eyeS: 1.15 }); if (lt > 0.35) rings(540, 900, t * 1.6, 380, true); cam(540, 960, 1.02 + lt * 0.04); });
SH(63.2, (lt, t, d) => {
  const popT = 0.15; if (lt < popT) item('IT_bal', 540, 1050, 2.4, S(t * 2) * 6);
  else { const e = $('FX_pop'); e.setAttribute('display', 'inline'); STAGE.appendChild(e); e.setAttribute('transform', 'translate(540 810)'); const k = eo((lt - popT) / 0.7);
    for (let i = 0; i < 10; i++) { const a = i / 10 * 2 * PI + 0.3; $('FX_p' + i).setAttribute('transform', `translate(${Math.cos(a) * 420 * k} ${Math.sin(a) * 420 * k + k * k * 200}) rotate(${i * 77 + k * 300}) scale(${2 - k})`); }
    item('IT_string', 540, 1240 + k * 300, 1.6, 0, 1); }
  cam(540, 960, 1.0);
});
SH(64.4, (lt, t, d) => {   // the clown stops smiling
  face('PW', 450, 860, 1.6); hum('PW', t, { armL: 40 }); op('PW_balloon', 0); const k = eio((lt - 0.4) / 0.7); T('PW_mouth', 0, 1, lerp(1, 0.15, k));
  face('SB', lerp(1400, 820, eo((lt - 0.8) / 0.7)), 520, 1.9); pSB(t, { lean: -6 }); dark(0.15 + 0.3 * k); cam(540, 960, 1.03 + lt * 0.03);
  if (lt > 1.9) chip('SAVIOUR 5 · PENNYWISE', lt - 1.9 + 1, '#d01a1a', 0.0);
});
// ===== 6 SLENDER MAN
SH(67.0, (lt, t, d) => { face('SL', 540, 760, 1.3); hum('SL', t, { brf: 0.25 }); T('SL_tend', S(t * 1.3) * 4, 1 + S(t * 2) * 0.04); chip('SAVIOUR 6 · SLENDER MAN', lt); cam(540, 960, punch(lt, d)); glitch(t, pulse(t, 67.05, 0.02, 0.2)); });
const tele = (P, x, fy, s, t, lt) => { const g = pulse(lt, 0.05, 0.03, 0.18); stand(P, x + noise1(t, 7) * 40 * g, fy, s, false, lt < 0.03 ? 0 : 1); hum(P, t, { brf: 0.25 }); T('SL_tend', S(t * 1.3) * 4); glitch(t, g); };
SH(68.4, (lt, t, d) => { tele('SL', 260, 1560, .42, t, lt); cam(540, 1250, 1.1); });
SH(69.9, (lt, t, d) => { tele('SL', 820, 1420, .3, t, lt); cam(540, 1250, 1.1); });
SH(71.1, (lt, t, d) => { tele('SL', 470, 1330, .22, t, lt); cam(540, 1250, 1.1); });
SH(72.2, (lt, t, d) => {   // every time he lands, the whistle is already waiting
  const land = 0.9; if (lt > land) tele('SL', 360, 1800, .66, t, lt - land); else { glitch(t, 0.15); }
  if (lt > land + 0.2) { stand('SB', 780, 1840, 1.1); pSB(t, { lean: -8 }); } cam(540, 1150, 1.06);
});
SH(74.0, (lt, t, d) => {
  face('SB', 540, 760, 2.7); pSB(t, { eyeS: 1.2 }); rings(540, 900, t, 120, false);
  const g = pulse(lt, 1.4, 0.03, 0.25); if (lt > 1.2 && lt < 1.6) { face('SL', 840 + noise1(t, 3) * 60, 900, 1.2, false, 0.8); glitch(t, g); }
  cam(540, 960, 1.02 + lt * 0.03); if (lt > 1.5) chip('SAVIOUR 6 · SLENDER MAN', lt - 1.5 + 1, '#d01a1a', 0.0);
});
// ===== 7 CHUCKY
SH(76.9, (lt, t, d) => { face('CH', 540, 820, 1.25); hum('CH', t, { armL: 30 + S(t * 5) * 10, brf: 0.9 }); chip('SAVIOUR 7 · CHUCKY', lt); cam(540, 960, punch(lt, d)); });
SH(77.7, (lt, t, d) => {   // leaps onto his back
  stand('SB', 420, 1720, .9); pSB(t);
  const k = eio(clamp((lt - 0.3) / 0.9)), hip = 1720 - 470 * .9, bx = 420 + 60 * .9, by = hip - 360 * .9;
  const x = lerp(980, bx + 30, k), y = lerp(1720 - 392 * .22, by, k) - S(k * PI) * 260; put('CH', x, y, .22, true, 1, lerp(0, -30, k)); hum('CH', t, { armL: 100, legL: 30 * k, legR: -30 * k }); cam(600, 1250, 1.12);
});
SH(79.3, (lt, t, d) => {   // he reaches over his shoulder
  const s = 1.25, hip = 2000 - 470 * s; put('SB', 420, hip, s); const r = eio((lt - 1.0) / 1.2); pSB(t, { armL: -170 * r, head: 6 * r });
  put('CH', 420 + 110 * s + noise1(t, 2) * 6, hip - 380 * s + lerp(0, -40, r), .3, true, 1, -25); hum('CH', t, { armL: 90 + S(t * 14) * 30, legL: 20, legR: -30 }); cam(560, 1000, 1.04);
});
SH(82.1, (lt, t, d) => {   // dropped into the sack
  const k = eio(clamp(lt / 0.5)); if (lt < 0.55) put('CH', 540 + S(t * 20) * 10, lerp(500, 1120, k), .32, true, 1, lt * 200);
  const w = lt > 0.5 ? pulse(lt, 0.55, 0.05, 0.6) : 0; item('IT_sack', 540, 1640, 1.4 + w * 0.08, S(t * 18) * 6 * (lt > 0.5 ? Math.exp(-(lt - 0.5) * 1.2) : 0));
  cam(540, 1350, 1.08); if (lt > 1.0) chip('SAVIOUR 7 · CHUCKY', lt - 1.0 + 1, '#d01a1a', 0.0);
});
// ===== 8 LEATHERFACE
SH(84.6, (lt, t, d) => { face('LF', 540, 760, 1.25); hum('LF', t, { armL: 10, brf: 0.8 }); T('LF_chain', 0, 1, 1, noise1(t, 4) * 3, noise1(t, 5) * 3); chip('SAVIOUR 8 · LEATHERFACE', lt); cam(540, 960, punch(lt, d)); });
SH(85.8, (lt, t, d) => {   // revs the chainsaw
  face('LF', 560, 860, 1.5); const v = clamp((lt - 0.1) / 0.2); hum('LF', t, { armL: -40 * v + noise1(t * 3, 1) * 6 * v, armR: -20 * v, head: -6 });
  T('LF_chain', 0, 1, 1, noise1(t * 4, 4) * 6 * v, noise1(t * 4, 5) * 6 * v); SHK = 8 * v;
  const e = $('FX_sawl'); e.setAttribute('display', v ? 'inline' : 'none'); STAGE.appendChild(e); e.setAttribute('transform', `translate(260 560) scale(${1 + 0.15 * S(t * 30)})`); cam(540, 960, 1.05);
});
SH(88.1, (lt, t, d) => {   // too loud to hear him coming
  stand('LF', 340, 1780, .7); hum('LF', t, { armL: -50 + S(t * 4) * 30, lean: S(t * 4) * 6 }); T('LF_chain', 0, 1, 1, noise1(t * 4, 4) * 5, noise1(t * 4, 5) * 5); SHK = 3;
  stand('SB', lerp(1000, 820, lt / d), 1780, 1.05); pSB(t, { walk: 0.5 }); cam(560, 1200, 1.06);
});
SH(90.3, (lt, t, d) => {   // and that whistle was quiet
  stand('LF', 360, 1820, .78); hum('LF', t, { armL: -50, head: -12 * eo((lt - 1.3) / 0.4) }); T('LF_chain', 0, 1, 1, noise1(t * 4, 4) * 4, 0); SHK = lt < 1.5 ? 2 : 0;
  stand('SB', 760, 1860, 1.2); pSB(t, { lean: -10 * eo((lt - 1.2) / 0.6), armL: 30 * eo((lt - 1.4) / 0.3) }); if (lt > 0.4) rings(700, 960, t, 100, false); cam(560, 1100, 1.04 + lt * 0.03); dark(clamp((lt - 1.95) / 0.2));
});
SH(92.5, (lt, t, d) => { item('IT_saw', 600, 1580, 1.1, 64); cam(540, 1500, 1.35 + lt * 0.04); chip('SAVIOUR 8 · LEATHERFACE', lt + 1, '#d01a1a', 0.1); dark(0.2); });
// ===== TWIST
SH(94.1, (lt, t, d) => {   // eight legends, none made it
  BOARD.forEach(([P, x, fy, s], i) => { stand(P, x, fy, s); hum(P, t, { ph: i }); const X = $('X' + i), k = back((lt - 0.2 - i * 0.2) / 0.25);
    op('X' + i, clamp((lt - 0.2 - i * 0.2) / 0.04)); X.setAttribute('transform', `translate(${x} ${fy - ((FOOT[P] || 400) + 230) * s}) scale(${0.3 + 0.7 * k})`); });
  op('PW_balloon', 0); dark(0.35); cam(540, 960, 1.0); RED0 = 0.3 * clamp((lt - 1.9) / 0.4);
});
SH(97.4, (lt, t, d) => { dark(0.95); const k = back(lt / 0.35); op('qm', 1); T('qm', 0, k, k); });
SH(99.0, (lt, t, d) => {   // the ninth saviour... (silhouette)
  stand('DG', 540, 1760, 1.15); pDG(t, { wag: 3, wagA: 6 }); dark(0.72); cam(540, 1500, 1.05);
});
SH(101.1, (lt, t, d) => {   // was a farm dog!
  stand('DG', 540, 1760, 1.15); pDG(t, { wag: 14, wagA: 22 }); op('warmL', 0.9); chip('SAVIOUR 9 · FARM DOG', lt, '#2aa860'); cam(540, 1460, punch(lt, d, 1.05, 1.1));
});
SH(102.4, (lt, t, d) => {   // dogs are the one thing he runs from
  stand('SB', 790, 1720, 1.0); pSB(t, { lean: 4 }); stand('DG', 320, 1800, .82, true); pDG(t, { lean: 6, dy: 10, jaw: 8 + 4 * Math.abs(S(t * 9)), wag: 0, wagA: 0, head: 4 });
  op('warmL', 0.5); cam(560, 1200, 1.04 + lt * 0.02);
});
SH(104.8, (lt, t, d) => { face('SB', 540, 760, 2.6); pSB(t, { lean: 6 * eo(lt / 0.5), eyeS: 0.85 + 0.15 * S(t * 20) }); cam(540, 960, 1.04 - lt * 0.02); });
SH(106.5, (lt, t, d) => {   // one bark... and he's gone
  const go = eio((lt - 0.9) / 1.2); stand('SB', lerp(780, 980, go), lerp(1720, 1500, go), lerp(1.0, 0.5, go), false, 1 - go); pSB(t, { lean: 10 + 10 * go, walk: go > 0 ? 0.6 : 0 });
  stand('DG', 330, 1800, .85, true); const b = pDG(t, { barks: [106.7, 107.25], lean: 4, wag: 4 });
  const e = $('FX_bark'); if (b > 0.15) { e.setAttribute('display', 'inline'); STAGE.appendChild(e); e.setAttribute('transform', `translate(${330 + 300 * .85} ${1800 - 256 * .85 - 50}) scale(${(0.8 + b * 0.6) * -1} ${0.8 + b * 0.6})`); e.setAttribute('opacity', b.toFixed(2)); }
  op('warmL', 0.5); cam(560, 1200, 1.05);
});
// ===== END
SH(109.2, (lt, t, d) => { stand('SB', 870, 1250, .14, false, 0.8); pSB(t, { eyeS: 1.6 }); stand('DG', 200, 1260, .14, true); pDG(t); cam(540, 1100, 1.0 + lt * 0.02); });
SH(110.9, (lt, t, d) => { op('warmL', 0.4 + 0.2 * S(t * 2)); stand('DG', 380, 1235, .1, true); pDG(t, { wag: 6 }); cam(lerp(420, 300, eio(lt / d)), lerp(1050, 1120, eio(lt / d)), lerp(1.3, 1.9, eio(lt / d))); });
SH(112.6, (lt, t, d) => {   // and it's quiet...
  op('bg', 0); op('fg', 0); op('fogB', 0.4); op('fogF', 0.3); const v = clamp((lt - 0.6) / 1.4); face('SB', 540, 820, 3.0, false, v * 0.9);
  pSB(t, { eyes: lt > 1.4 ? 1 : 0.2, eyeS: 1 + pulse(t, 114.0, 0.03, 0.6) * 0.5 }); cam(540, 960, 1.0 + lt * 0.04);
});
SH(115.1, (lt, t, d) => { lineup(t, { nums: true }); dark(0.3); const k = back(lt / 0.35); op('endq', 1); T('endq', 0, k, k); cam(540, 960, 1.0); });

// ---------------------------------------------------------------- HUD + captions
let capIdx = -2, CAPY = 1420, capY = -1;
function hud(t) {
  if (t < 15.6 || t >= 115.1) return; op('hud', 1);
  const n = 9 - LOST.filter(x => t >= x).length; $('hudT').textContent = n;
  let p = 0; for (const x of LOST) p = Math.max(p, pulse(t, x, 0.03, 0.25)); T('hudN', 0, 1 + p * 0.6, 1 + p * 0.6);
  for (let i = 0; i < 9; i++) $('pip' + i).setAttribute('fill', i < n ? '#6ae08a' : '#e02a2a');
}
function captions(t) {
  const CY = CAPY; PIV.cap = [540, CY]; let i = -1; for (let k = 0; k < CAPS.length; k++) if (t >= CAPS[k][0] && t < CAPS[k][1]) { i = k; break; }
  if (t >= 115.1) i = -1;
  const g = $('cap');
  if (i !== capIdx || CY !== capY) { capIdx = i; capY = CY; g.innerHTML = '';
    if (i >= 0) { const [, , txt, red] = CAPS[i]; const ws = txt.split(' '); const sz = txt.length > 11 ? 112 : 132;
      const sp = ws.map((w, j) => `<tspan fill="${red[j] ? '#ff2a2a' : '#ffffff'}">${w}</tspan>`).join(' ');
      g.innerHTML = `<text x="540" y="${CY + 12}" text-anchor="middle" font-family="Anton" font-size="${sz}" fill="#000" opacity=".7" filter="url(#blur8)">${txt}</text>` +
        `<text x="540" y="${CY}" text-anchor="middle" font-family="Anton" font-size="${sz}" stroke="#000" stroke-width="${Math.round(sz * 0.16)}" stroke-linejoin="round" paint-order="stroke" letter-spacing="2">${sp}</text>`; } }
  if (i >= 0) { const k = back((t - CAPS[i][0]) / 0.12); T('cap', 0, 0.55 + 0.45 * k, 0.55 + 0.45 * k); }
}

window.__frame = function (t) {
  resetAll(); CAPY = 1420; SHK = 0; RED0 = 0; CAM = [540, 960, 1];
  let k = 0; for (let j = 0; j < SHOTS.length; j++) if (SHOTS[j][0] <= t) k = j;
  const t0 = SHOTS[k][0], t1 = k + 1 < SHOTS.length ? SHOTS[k + 1][0] : END;
  SHOTS[k][1](t - t0, t, t1 - t0);
  applyCam(t); hud(t); captions(t);
};
window.addEventListener('load', () => { __frame(0); window.READY = true; });
