// Midnight Breach 60s format: the 0-10 s hook. Every rig part is live; __frame(t) poses the whole SVG.
const END = 10.0;
const $ = id => document.getElementById(id);
const PIV = {}; document.querySelectorAll('[data-px]').forEach(e => PIV[e.id] = [+e.dataset.px, +e.dataset.py]);
function T(id, r = 0, sx = 1, sy = 1, tx = 0, ty = 0) {
  const e = $(id); if (!e) return; const [px, py] = PIV[id] || [0, 0];
  e.setAttribute('transform', `translate(${tx} ${ty}) translate(${px} ${py}) rotate(${r}) scale(${sx} ${sy}) translate(${-px} ${-py})`);
}
const op = (id, v) => { const e = $(id); if (e) e.setAttribute('opacity', Math.max(0, Math.min(1, v)).toFixed(3)); };
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const eo = x => 1 - Math.pow(1 - clamp(x), 3), eio = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const back = x => { x = clamp(x); const c = 2.2; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const S = Math.sin, PI = Math.PI;
const noise1 = (t, k) => S(t * 12.9 + k) * 0.5 + S(t * 31.7 + k * 2.1) * 0.3 + S(t * 57.3 + k * 3.7) * 0.2;
const pulse = (t, t0, a = 0.04, d = 0.22) => t < t0 - a ? 0 : t < t0 ? (t - t0 + a) / a : Math.exp(-(t - t0) / d);   // 0..1 spike
// blink: lid closed for ~0.12 s around each time
const blink = (t, times) => { let v = 0; for (const b of times) { const x = Math.abs(t - b); if (x < 0.07) v = Math.max(v, 1 - x / 0.07); } return Math.max(0.001, v); };

// ---------------------------------------------------------------- rig poses
function poseJack(P, t, k = 1, snap = []) {   // flying/hovering: wings beat, claws rake, jaw snaps
  const w = S(t * 2 * PI * 1.7), lift = S(t * 2 * PI * 1.7 + 0.9);
  T(P + '_body', S(t * 2.1) * 3 * k, 1, 1, 0, -lift * 22 * k);
  T(P + '_wingL', -w * 22 * k - 4, 1, 1 + w * 0.06); T(P + '_wingR', w * 22 * k + 4, 1, 1 + w * 0.06);
  T(P + '_armL', -10 + S(t * 3.4) * 14 * k); T(P + '_armR', 10 - S(t * 3.4 + 1) * 14 * k);
  T(P + '_clawL', S(t * 6.1) * 12); T(P + '_clawR', -S(t * 6.1 + .7) * 12);
  T(P + '_legL', S(t * 2 * PI * 1.7 + 2) * 9 * k); T(P + '_legR', -S(t * 2 * PI * 1.7 + 2.5) * 9 * k);
  T(P + '_head', S(t * 1.6) * 5 + noise1(t, 3) * 1.5);
  let j = 0.12 + 0.08 * S(t * 9); for (const s of snap) j = Math.max(j, pulse(t, s, 0.05, 0.16));
  T(P + '_jaw', 0, 1, 1 + j * 0.9);
  T(P + '_lid', 0, 1, blink(t, [0.9, 3.1, 5.6, 8.4]));
  op(P + '_eyes', 0.78 + 0.22 * S(t * 7.3));
  op(P + '_fire', 0.65 + 0.35 * Math.abs(noise1(t, 1)));
}
function poseShuck(P, t, k = 1, snap = [], stare = -9) {   // prowling hound: breath, tail lash, paw lift, jaw snaps
  const br = S(t * 2 * PI * 0.9);
  T(P + '_body', 0, 1, 1 + br * 0.015, 0, -br * 4);
  T(P + '_tail', S(t * 4.2) * 14 * k - 6);
  T(P + '_legFN', -Math.max(0, S(t * 2.4)) * 16 * k); T(P + '_legFF', Math.max(0, S(t * 2.4 + 2)) * 8 * k);
  T(P + '_legBN', S(t * 2.4 + 1) * 3); T(P + '_legBF', -S(t * 2.4 + 1) * 3);
  let j = 0; for (const s of snap) j = Math.max(j, pulse(t, s, 0.06, 0.2));
  const growl = 0.25 + 0.15 * Math.abs(S(t * 5.3));
  T(P + '_head', S(t * 1.7) * 4 - j * 8 + noise1(t, 5) * 1.2, 1.22, 1.22, -j * 18, br * 3);
  T(P + '_jaw', -10 * growl * 2 - j * 26);
  T(P + '_smoke', 0, 1 + 0.1 * S(t * 1.3), 1, -S(t * .9) * 18, -t * 6 % 30);
  op(P + '_smoke', 0.6 + 0.3 * S(t * 2));
  const st = pulse(t, stare, 0.05, 0.6);
  op(P + '_eyes', 0.75 + 0.25 * S(t * 6.1) + st); T(P + '_eyes', 0, 1 + st * 0.35, 1 + st * 0.35);
  T(P + '_lid', 0, 1, blink(t, [2.2, 7.7]));
}
function poseCst(P, t, k = 1, raise = -9, shout = []) {   // constable: breathing, coat sway, lantern raised high
  const br = S(t * 2 * PI * 0.55);
  T(P + '_body', 0, 1, 1 + br * 0.01, 0, -br * 3);
  T(P + '_skirt', S(t * 2.3) * 2.5 * k, 1 + S(t * 3.1) * 0.015, 1);
  const up = eo((t - raise) / 0.35);
  T(P + '_armL', -6 + up * 24 + S(t * 1.9) * 3);
  T(P + '_lantern', S(t * 2.6) * 9 * (1 - up * 0.5) - up * 20);
  op(P + '_lglow', (0.45 + 0.15 * noise1(t, 9) + up * 0.4));
  T(P + '_lglow', 0, 1 + up * 0.5, 1 + up * 0.5);
  T(P + '_armT', S(t * 1.5) * 4); T(P + '_armT2', S(t * 1.5) * 4 - up * 8);
  T(P + '_head', S(t * 1.2) * 2 + noise1(t, 7));
  let m = 0.001; for (const s of shout) { const x = t - s; if (x > -0.03 && x < 0.45) m = Math.max(m, x < 0 ? 0.001 : Math.min(1, x / 0.05) * (x > 0.35 ? (0.45 - x) / 0.1 : 1)); }
  T(P + '_mouth', 0, 1, m);
  T(P + '_lid', 0, 1, blink(t, [1.4, 6.9, 9.0]));
}

// ---------------------------------------------------------------- captions (1-2 words, y=1300, white/red)
const CAPS = window.CAPS || [];
const NS = 'http://www.w3.org/2000/svg';
const capG = $('cap');
function caption(t) {
  const c = CAPS.find(c => t >= c[0] && t < c[1]);
  if (!c) { capG.innerHTML = ''; capG.dataset.k = ''; return; }
  const key = c[0] + c[2];
  if (capG.dataset.k !== key) {
    capG.dataset.k = key;
    const words = c[2].split(' '), red = c[3] || [];
    let spans = words.map((w, i) => `<tspan fill="${red.includes(i) ? '#ff2a2a' : '#ffffff'}">${w}</tspan>`).join(' ');
    const size = c[2].length > 11 ? 118 : 150;
    capG.innerHTML = `<text x="540" y="1312" text-anchor="middle" font-family="Anton" font-size="${size}" fill="#000" opacity=".7" filter="url(#blur8)">${c[2]}</text>` +
      `<text x="540" y="1300" text-anchor="middle" font-family="Anton" font-size="${size}" stroke="#000" stroke-width="${size * 0.16}" stroke-linejoin="round" paint-order="stroke" letter-spacing="2">${spans}</text>`;
  }
  const p = (t - c[0]) / 0.09, s = p < 1 ? 1.35 - 0.35 * eo(p) : 1;
  capG.setAttribute('transform', `translate(540 1260) scale(${s}) translate(-540 -1260)`);
}

// ---------------------------------------------------------------- the edit
const CUT = [0, 2.35, 4.42, 6.32, 8.08, 9.0, END];   // lineup | jack | shuck | constable | lineup (dim) | dark
const scenes = ['sc_lineup', 'sc_jack', 'sc_shuck', 'sc_cst', 'sc_lineup', 'sc_dark'];
function cam(z, fx, fy, sh, t) {
  const dx = noise1(t * 2.3, 1) * sh, dy = noise1(t * 2.3, 2) * sh, r = noise1(t * 1.7, 4) * sh * 0.04;
  $('cam').setAttribute('transform', `translate(${540 + dx} ${960 + dy}) rotate(${r}) scale(${z}) translate(${-fx} ${-fy})`);
}
window.__frame = function (t) {
  let si = 0; for (let i = 0; i < CUT.length - 1; i++) if (t >= CUT[i]) si = i;
  const sc = scenes[si], lt = t - CUT[si];
  for (const s of new Set(scenes)) $(s).setAttribute('display', s === sc ? 'inline' : 'none');
  let flash = 0, shake = 0, red = 0;
  const cutPunch = eo(lt / 0.28);   // every cut lands with a zoom punch
  if (si === 0) {   // ---- instant all-monsters lineup
    const z = 1.45 - 0.45 * eo(t / 0.4) + 0.05 * eio((t - 0.4) / 1.1) + 0.14 * eo((t - 1.55) / 0.2);
    const fy = 960 - 40 * eo((t - 1.55) / 0.2);
    shake = 26 * pulse(t, 0.02, 0.02, 0.3) + 18 * pulse(t, 1.55, 0.02, 0.35);
    flash = 0.3 * pulse(t, 0.034, 0.001, 0.07) + 0.45 * pulse(t, 1.55, 0.02, 0.08) + 0.25 * pulse(t, 1.78, 0.02, 0.06);
    op('boltA', pulse(t, 1.55, 0.02, 0.12) * 1.2); op('boltB', pulse(t, 1.78, 0.02, 0.1) * 1.2 + pulse(t, 0.02, .02, .1));
    cam(z, 540, fy, shake, t);
    for (let i = 0; i < 3; i++) { const p = back((t - 0.12 - i * 0.12) / 0.3); T('L_tag' + i, 0, p, p); op('L_tag' + i, clamp((t - 0.12 - i * 0.12) / 0.08)); T('L_spot' + i, S(t * 1.3 + i * 2) * 4); op('L_spot' + i, 1); }
    poseJack('L0', t, 1, [0.05, 1.56]); poseShuck('L1', t, 1, [0.05, 1.0]); poseCst('L2', t, 1, 1.0);
  } else if (si === 1) {   // ---- Jack: wide, then on his face
    const close = lt > 1.0, l2 = lt - 1.0;
    const z = close ? 1.75 + 0.15 * eo(l2 / 1.0) + 0.25 * (1 - cutPunch) : 1.3 + 0.1 * eio(lt / 1.0) + 0.3 * (1 - cutPunch);
    shake = 14 * pulse(lt, 0.0, 0.02, 0.25) + (close ? 20 * pulse(l2, 0.0, .02, .25) : 0) + 4;
    cam(z, 540, close ? 720 : 860, shake, t);
    poseJack('J', t, 1.2, [CUT[1] + 0.5, CUT[1] + 1.05, CUT[1] + 1.6]);
    flash = 0.35 * pulse(lt, 0.0, 0.02, 0.08);
  } else if (si === 2) {   // ---- Black Shuck at the scorched church door
    const close = lt > 0.95, l2 = lt - 0.95;
    const z = close ? 1.9 + 0.2 * eo(l2 / 0.95) + 0.25 * (1 - cutPunch) : 1.0 + 0.08 * eio(lt / 1) + 0.3 * (1 - cutPunch);
    const DIE = CUT[2] + 1.43;
    shake = 14 * pulse(lt, 0, .02, .25) + 30 * pulse(t, DIE, 0.02, 0.35) + 3;
    flash = 0.4 * pulse(t, DIE, 0.02, 0.07) + 0.3 * pulse(lt, 0.0, 0.02, 0.08);
    op('boltC', pulse(t, DIE, 0.02, 0.12) * 1.2 + pulse(lt, 0.02, 0.02, 0.1));
    red = 0.8 * pulse(t, DIE, 0.02, 0.5);
    cam(z, close ? 400 : 560, close ? 1180 : 1150, shake, t);
    poseShuck('S', t, 1.2, [CUT[2] + 0.2, DIE], CUT[2] + 0.94);
  } else if (si === 3) {   // ---- the Constable raises the lantern
    const close = lt > 0.85, l2 = lt - 0.85;
    const SHIELD = CUT[3] + 0.97;
    const z = close ? 1.55 + 0.12 * eo(l2 / 0.9) + 0.25 * (1 - cutPunch) : 1.0 + 0.08 * eio(lt / 0.85) + 0.3 * (1 - cutPunch);
    shake = 12 * pulse(lt, 0, .02, .25) + 12 * pulse(t, SHIELD, 0.02, 0.3) + 2;
    flash = 0.25 * pulse(lt, 0, .02, .08) + 0.3 * pulse(t, SHIELD, 0.03, 0.25);
    op('C_light', 0.45 + 0.1 * noise1(t, 3) + 0.5 * eo((t - SHIELD) / 0.3));
    cam(z, close ? 640 : 600, close ? 820 : 1000, shake, t);
    poseCst('C', t, 1.2, SHIELD - 0.1, [CUT[3] + 0.05]);
  } else if (si === 4) {   // ---- stakes: the lineup again, dimming, lantern dying
    const z = 1.12 + 0.12 * eio(lt / 0.9) + 0.2 * (1 - cutPunch);
    shake = 10 * pulse(lt, 0, .02, .25) + 3;
    cam(z, 540, 1000, shake, t);
    const dim = 0.5 + 0.5 * (S(t * 40) > 0.2 ? 1 : 0.25) * (1 - eo(lt / 0.92));
    for (let i = 0; i < 3; i++) { T('L_tag' + i, 0, 1, 1); op('L_tag' + i, 0); T('L_spot' + i, S(t * 1.3 + i * 2) * 4); op('L_spot' + i, i === 2 ? dim : 1); }
    op('boltA', 0); op('boltB', 0);
    poseJack('L0', t, 1, [CUT[4] + 0.05]); poseShuck('L1', t, 1, [CUT[4] + 0.3]); poseCst('L2', t, 0.6, -9);
    op('L2_lglow', 0.6 * dim * (S(t * 31) > -0.3 ? 1 : 0.2));
    red = 0.5 + 0.3 * S(t * 9);
  } else {   // ---- the light goes out: eyes in the dark
    const z = 1.0 + 0.06 * eio(lt / 1.0);
    shake = 22 * pulse(t, CUT[5] + 0.15, 0.02, 0.3) + 14 * pulse(t, CUT[5] + 0.42, 0.02, 0.3);
    cam(z, 540, 960, shake, t);
    const ej = eo((t - CUT[5] - 0.15) / 0.12), es = eo((t - CUT[5] - 0.42) / 0.12);
    T('D_j', 0, 1, Math.max(0.001, ej) * (1 - 0.95 * blink(t, [9.75]) + 0.05)); op('D_j', ej);
    T('D_s', 0, 1, Math.max(0.001, es)); op('D_s', es * (0.8 + 0.2 * S(t * 11)));
    red = 0.4 * ej;
  }
  const hp = si === 0 ? back(t / 0.3) : 0; $('hdr').setAttribute('transform', `translate(540 200) scale(${hp}) translate(-540 -200)`); op('hdr', si === 0 ? 1 : 0);
  op('flash', flash); op('redv', red);
  caption(t);
};

window.READY = false;
document.fonts.ready.then(() => { window.__frame(+(new URLSearchParams(location.search).get('t') || 0)); window.READY = true; });
