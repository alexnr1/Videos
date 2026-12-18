// El Silbón vs 9 Saviours: the whole timeline. __frame(t) poses every rig and sets every shot.
const END = 64.5;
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
const LOCS = { drain: 'bgD', barn: 'bgB', porch: 'bgH' };
function loc(n, lt, when, where) {   // swap the set; optional time/place stamp
  if (LOCS[n]) { $(LOCS[n]).setAttribute('display', 'inline'); op('bg', 0); op('fg', 0); op('fogB', 0.45); op('fogF', 0.35); }
  if (when) { $('locA').textContent = when; $('locB').textContent = where; op('locG', clamp(lt / 0.15) * clamp((2.6 - lt) / 0.3)); T('locG', 0, 1, 1, -40 * (1 - eo(lt / 0.3)), 0); }
}
const SHOTS = [];
const SH = (t0, fn) => SHOTS.push([t0, fn]);
const LOST = [];
REDS.push(20.9, 33.5, 53.4, 54.75);
FLASHES.push(9.0, 23.5, 33.5, 54.75);
SHAKES.push([9.0, 10], [20.9, 26], [23.5, 30], [33.5, 24], [44.8, 14], [54.75, 26]);
function sp(t, o = {}) {   // spider pose: legs crawl, body bob
  T('SP_body', S(t * 2) * 2, 1, 1 + S(t * 3) * 0.02, 0, S(t * 4) * 6);
  for (let n = 0; n < 8; n++) { const side = n < 4 ? -1 : 1; T('SP_leg' + n, side * (S(t * 6 + n * 1.3) * 8 + (o.rear || 0))); }
}
function spPut(x, y, s, o = 1) { const e = $('SP'); e.setAttribute('display', 'inline'); STAGE.appendChild(e); e.setAttribute('transform', `translate(${x} ${y}) scale(${s})`); e.setAttribute('opacity', o); }
function tagT(text, lt, col, size = 66) { $('tagT').setAttribute('font-size', size); tag(text, lt, col); }
const dogMouth = (x, fy, s) => [x + 300 * s, fy - 256 * s - 30 * s];   // flipped dog, facing right

SH(9.0, (lt, t, d) => {   // rule 1: Pennywise becomes your worst fear
  loc('drain', lt, '11:47 PM', 'THE STORM DRAIN');
  const g = pulse(t, 12.95, 0.03, 0.25) + pulse(t, 13.35, 0.03, 0.2);
  face('PW', 540 + noise1(t, 3) * 30 * g, 820, 1.35, false, 1 - 0.5 * g); hum('PW', t, { armL: -10 + S(t * 2) * 4 }); T('PW_balloon', S(t * 1.6) * 6);
  glitch(t, g); if (lt > 3.6) { /* flicker of the spider */ if (g > 0.4) spPut(540, 900, 1.2, 0.6); sp(t); }
  if (lt > 1.2) tagT('RULE 1: HE BECOMES YOUR FEAR', lt - 1.2, '#7a2ad0', 60); cam(540, 960, punch(lt, d));
});
SH(13.9, (lt, t, d) => { loc('', lt, '11:52 PM', 'THE PLAINS'); stand('SB', 820, 1238, .16); pSB(t); rings(820, 1150, t, 650, true); if (lt > 1.8) tagT('RULE 2: LOUD = FAR AWAY', lt - 1.8, '#2aa860', 64); cam(620, 1000, 1.05 + lt * 0.02); });
SH(18.3, (lt, t, d) => {   // quiet = right behind you
  stand('PW', 380, 1820, .74); hum('PW', t, { head: S(t * 1.4) * 10, armL: 20 }); op('PW_balloon', 1);
  const up = eo((lt - 0.8) / 1.6); stand('SB', 790, lerp(2700, 1880, up), 1.15); pSB(t, { lean: -8 * up, armL: 40 * eo((lt - 2.4) / 0.4), eyeS: 1 + pulse(t, 20.9, 0.03, 0.5) * 0.4 });
  if (lt > 0.3) rings(760, 1000, t, 110, false); tagT('QUIET = RIGHT BEHIND YOU', lt - 0.4, '#d01a1a', 60); cam(560, 1150, 1.05 + lt * 0.02); dark(clamp((lt - 3.0) / 0.3));
});
SH(21.6, (lt, t, d) => {   // a giant spider
  loc('barn', lt, '12:03 AM', 'THE OLD BARN');
  const tr = 1.9; if (lt < tr) { face('PW', 540, 820, 1.35); hum('PW', t, { armL: -40, head: -6 }); glitch(t, clamp((lt - 1.3) / 0.6) * 0.6); cam(540, 960, punch(lt, d)); }
  else { const k = back((lt - tr) / 0.5); spPut(560, 720, 1.7 * k); sp(t, { rear: 10 * Math.abs(S(t * 3)) }); stand('SB', 880, 1900, .55); pSB(t); cam(560, 1000, 1.05); }
});
SH(25.0, (lt, t, d) => { loc('barn'); spPut(80, 260, 2.4, 0.9); sp(t); face('SB', 560, 820, 2.8); pSB(t, { eyeS: 1.15 }); cam(540, 960, 1.0 + lt * 0.04); });
SH(27.3, (lt, t, d) => {   // he tries the dark
  loc('barn');
  stand('PW', 330, 1800, .74); hum('PW', t, { armL: lerp(0, 150, eo(lt / 0.6)), armR: lerp(0, -150, eo(lt / 0.6)) }); stand('SB', 820, 1700, .9); pSB(t);
  dark(eo((lt - 0.4) / 0.9) * 0.93); cam(560, 1150, 1.05);
});
SH(29.1, (lt, t, d) => {   // he lives in the dark
  op('bg', 0); op('fg', 0.25); op('fogB', 0.5); op('fogF', 0.4); const k = lt / d; face('SB', 540, lerp(900, 760, k), lerp(1.6, 2.3, k)); pSB(t, { walk: 0.5, amp: 10, eyeS: 1.3 }); cam(540, 960, 1.0);
});
SH(31.6, (lt, t, d) => {   // the whistle goes quiet
  loc('barn');
  face('PW', 430, 860, 1.6); hum('PW', t, { armL: 40, head: -8 * eo((lt - 0.9) / 0.6) }); op('PW_balloon', 0); T('PW_mouth', 0, 1, lerp(1, 0.2, clamp((lt - 0.8) / 0.8)));
  if (lt > 0.4) rings(900, 760, t, 90, false); if (lt > 1.6) { face('SB', lerp(1400, 830, eo((lt - 1.6) / 0.4)), 520, 1.9); pSB(t, { lean: -6 }); }
  dark(0.15 + clamp((lt - 2.4) / 0.25)); cam(540, 960, 1.03 + lt * 0.02);
});
SH(34.3, (lt, t, d) => {   // the legend: three fears
  stand('SB', 540, 1930, 1.2); pSB(t, { walk: 0.3, amp: 6 }); dark(0.35); const k = back((lt - 2.7) / 0.35); op('rule', clamp((lt - 2.7) / 0.06)); T('rule', 0, k, k);
  $('ruleH').textContent = 'THE LEGEND'; $('ruleT').textContent = '3 FEARS'; cam(540, 1000, 1.03 + lt * 0.02);
});
SH(38.4, (lt, t, d) => {
  stand('SB', 540, 1900, 1.1, false, 0.9); pSB(t); dark(0.55);
  [38.75, 39.62, 41.15].forEach((s, i) => { const k = back((t - s) / 0.3); op('FC' + i, clamp((t - s) / 0.05)); T('FC' + i, (i - 1) * 4, 0.3 + 0.7 * k, 0.3 + 0.7 * k); });
  cam(540, 960, 1.0);
});
SH(42.5, (lt, t, d) => {   // a dog steps out of the grass
  loc('', lt, 'THE LEGEND', 'THE LLANOS');
  stand('SB', 770, 1780, 1.05); pSB(t, { lean: 8 * eo((lt - 1.6) / 0.4) }); const x = lerp(-150, 300, eo(lt / 1.6));
  stand('DG', x, 1820, .82, true); pDG(t, { walk: lt < 1.6 ? 1.4 : 0, jaw: lt > 1.3 ? 8 + 4 * Math.abs(S(t * 9)) : 0, wag: 0, wagA: 0, lean: 4 }); cam(560, 1200, 1.04);
});
SH(44.6, (lt, t, d) => {   // he runs, the whistle fades
  const go = eio(lt / 2.4); stand('SB', lerp(770, 960, go), lerp(1780, 1260, go), lerp(1.05, 0.16, go), false, 1 - clamp((lt - 2.3) / 0.5)); pSB(t, { walk: 1.2, amp: 22, lean: 10 });
  if (lt > 1.0) rings(lerp(770, 960, go), lerp(1780, 1260, go) - 600 * lerp(1.05, 0.16, go), t, 500, true, 0.8);
  stand('DG', 300, 1820, .82, true); const b = pDG(t, { barks: [44.8, 45.3], lean: 4, wag: 6 });
  const e = $('FX_bark'); if (b > 0.15) { e.setAttribute('display', 'inline'); STAGE.appendChild(e); const [mx, my] = dogMouth(300, 1820, .82); e.setAttribute('transform', `translate(${mx} ${my}) scale(${-(0.8 + b * 0.6)} ${0.8 + b * 0.6})`); e.setAttribute('opacity', b.toFixed(2)); }
  cam(560, 1200, 1.04);
});
SH(47.5, (lt, t, d) => { CAPY = 700; loc('porch', lt, 'LAST EPISODE', 'THE FARMHOUSE'); op('warmL', 0.4); stand('DG', 470, 1840, 1.5, true); pDG(t, { wag: 14, wagA: 22 }); chip('LAST TIME: THE FARM DOG', lt - 0.2, '#2aa860'); cam(540, 1300, 1.05 + lt * 0.02); });
SH(50.6, (lt, t, d) => {   // look closer...
  CAPY = 700; loc('porch'); op('warmL', 0.3); stand('DG', 470, 1840, 1.5, true); pDG(t, { wag: 2, wagA: 6, head: 3 }); op('DG_peye', clamp((lt - 1.0) / 0.4));
  const [mx, my] = dogMouth(470, 1840, 1.5); const k = eio(lt / d); cam(lerp(540, mx - 80, k), lerp(1300, my - 40, k), lerp(1.05, 1.8, k));
});
SH(52.1, (lt, t, d) => {   // ...holding a red balloon
  CAPY = 700; loc('porch'); op('warmL', 0.2); stand('DG', 470, 1840, 1.5, true); pDG(t, { wag: 0, wagA: 0, head: 3, jaw: 6 }); op('DG_peye', 1);
  const [mx, my] = dogMouth(470, 1840, 1.5), r = eo((lt - 0.4) / 1.4); item('IT_bal', mx - 10, my - 215 + (1 - r) * 120 - r * 30 + S(t * 2) * 8, 1.0, S(t * 1.5) * 6);
  const k = eio((lt - 0.2) / 1.2); cam(lerp(mx - 80, 600, k), lerp(my - 40, 1150, k), lerp(1.8, 1.05, k)); RED0 = 0.2 * r;
  if (lt > 2.65) { op('flash', 0); }
});
SH(54.7, (lt, t, d) => {   // it was Pennywise all along
  loc('porch');
  face('PW', 540, 800, 1.4); hum('PW', t, { armL: -30 + S(t * 3) * 6, head: S(t * 9) * 4 * clamp(1 - lt / 2) }); T('PW_balloon', S(t * 1.6) * 6);
  chip('WINNER: PENNYWISE', lt - 0.6, '#c8901a'); if (lt > 2.6) { stand('SB', 900, 1240, .14, false, 0.7); pSB(t, { eyeS: 1.8 }); }
  cam(540, 960, punch(lt, d, 1.0, 1.08));
});
SH(58.3, (lt, t, d) => { stand('SB', 540, 1880, 1.0); pSB(t, { eyeS: 1.1 }); dark(0.25); const k = back(lt / 0.35); op('endq', 1); T('endq', 0, k, k); if (lt > 3.5) tagT('COMMENT A NAME', lt - 3.5, '#2aa860', 70); cam(540, 1000, 1.0 + lt * 0.015); });

// ---------------------------------------------------------------- HUD + captions
let capIdx = -2, CAPY = 1420, capY = -1;
function hud(t) {
  return;
  const n = 9 - LOST.filter(x => t >= x).length; $('hudT').textContent = n;
  let p = 0; for (const x of LOST) p = Math.max(p, pulse(t, x, 0.03, 0.25)); T('hudN', 0, 1 + p * 0.6, 1 + p * 0.6);
  for (let i = 0; i < 9; i++) $('pip' + i).setAttribute('fill', i < n ? '#6ae08a' : '#e02a2a');
}
function captions(t) {
  const CY = CAPY; PIV.cap = [540, CY]; let i = -1; for (let k = 0; k < CAPS.length; k++) if (t >= CAPS[k][0] && t < CAPS[k][1]) { i = k; break; }
  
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
