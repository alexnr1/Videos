// ---------------------------------------------------------------- "The Wendigo": helpers
function setBG(n) { $('bg_' + n).removeAttribute('display'); }
const norm = s => s.toUpperCase().replace(/[^A-Z0-9']/g, '');
function w(c, word, n = 0, end = false) {   // absolute time of the n-th occurrence of a word in clip c (or a word index)
  const L = WT[c]; if (typeof word === 'number') return L[word][end ? 2 : 1];
  let k = 0; for (const x of L) if (norm(x[0]) === norm(word)) { if (k === n) return x[end ? 2 : 1]; k++; }
  console.error('no word', c, word, n); return 0;
}
const rnd = t => { const x = Math.sin(t * 997.13) * 43758.5453; return x - Math.floor(x); };
function moveInto(P, parent, x, y, s, flip = false, o = 1) { const e = $(P); e.setAttribute('display', 'inline'); $(parent).appendChild(e); e.setAttribute('transform', `translate(${x} ${y}) scale(${flip ? -s : s} ${s})`); e.setAttribute('opacity', o); }
// Grandma's extra faces live inside her head group
for (const id of ['GM_stare', 'GM_open', 'GM_frown', 'GM_snow']) { const e = $(id); $('GM_head').appendChild(e); const i = ORDER.indexOf(e); if (i >= 0) ORDER.splice(i, 1); }
const fl = (t, k) => 0.5 + 0.5 * noise1(t * 0.6, k);   // 0..1 flicker

// ---- firelight
function hearth(x, y, s, t, v = 1) {
  item('IT_fire', x, y, s, 0, 1);
  for (let k = 0; k < 3; k++) T('FL' + k, noise1(t * 0.8, k) * 4 * v, (1 + 0.06 * noise1(t, k + 3)) * v, (1 + 0.16 * noise1(t * 1.3, k + 6)) * v);
  op('FIREglow', (0.7 + 0.3 * fl(t, 2)) * v);
  for (let k = 0; k < 10; k++) { const p = (t * 0.45 + k * 0.137) % 1; $('EM' + k).setAttribute('transform', `translate(${((rnd(k) - 0.5) * 170 + S(t * 3 + k) * 22).toFixed(1)} ${(-30 - p * 380).toFixed(1)})`); op('EM' + k, (1 - p) * v); }
  op('warmv', (0.22 + 0.1 * fl(t, 4)) * v);
}
function steam(t, on = [1, 1]) {
  for (let k = 0; k < 2; k++) for (let j = 0; j < 3; j++) { const p = (t * 0.35 + j / 3 + k * 0.17) % 1, e = 'ST' + k + '_' + j;
    T(e, S(t + j) * 5, 1, 1, S(t * 1.3 + j) * 10, -p * 70); op(e, on[k] * 0.5 * S(p * PI)); }
}
const table = (x, y, s, t, on) => { item('IT_table', x, y, s); steam(t, on); op('LMPglow', 0.45 + 0.12 * fl(t, 7)); };
function rock(x, y, s, t, o = {}) {
  item('IT_rock', x, y, s, S(t * 1.7) * 2.5 * (o.rock ?? 1));
  const r = o.rise || 0; T('RKfig', 0, 1 - r * 0.15, 1 + r * 0.55, 0, -r * 160);
}
function snow(t, v = 1, wind = 1) {   // screen-space flakes (call after cam())
  const [cx, cy, z] = CAM, hw = 540 / z, hh = 960 / z, x = clamp(cx, hw, 1080 - hw), y = clamp(cy, hh, 1920 - hh);
  const e = $('FX_snow'); e.setAttribute('display', 'inline'); STAGE.appendChild(e); e.setAttribute('opacity', v);
  e.setAttribute('transform', `translate(${x} ${y}) scale(${1 / z}) translate(-540 -960)`);
  for (let k = 0; k < 90; k++) { const sz = k % 4, vy = 90 + sz * 70 + rnd(k + 0.5) * 60;
    const fx = ((rnd(k) * 1200 + t * wind * (30 + sz * 25) + 26 * S(t * 0.9 + k)) % 1200) - 60, fy = ((rnd(k + 0.3) * 2000 + t * vy) % 2000) - 40;
    const c = $('SN' + k); c.setAttribute('cx', fx.toFixed(1)); c.setAttribute('cy', fy.toFixed(1)); c.setAttribute('opacity', (0.35 + 0.15 * sz).toFixed(2)); }
}
function smoke(x, y, t) { item('IT_smoke', x, y, 1);
  for (let k = 0; k < 7; k++) { const p = (t * 0.22 + k / 7) % 1; $('SMK' + k).setAttribute('transform', `translate(${(p * 150 + S(t + k) * 16).toFixed(1)} ${(-p * 440).toFixed(1)}) scale(${(0.7 + p * 1.8).toFixed(2)})`); op('SMK' + k, 0.45 * (1 - p) * clamp(p / 0.1)); } }
function dust(x, y, lt) { if (lt < 0 || lt > 2.5) return; item('FX_dust', x, y, 1);
  for (let k = 0; k < 24; k++) { const dt = Math.max(0, lt - rnd(k) * 0.5), px = (rnd(k + 0.2) - 0.5) * 420 + S(dt * 3 + k) * 14, py = 700 * dt * dt + rnd(k + 0.7) * 30;
    $('DU' + k).setAttribute('transform', `translate(${px.toFixed(1)} ${py.toFixed(1)}) rotate(${(dt * 300 + k * 40).toFixed(0)})`); op('DU' + k, clamp(1 - dt / 2.2)); } }
function carve(g0, g1, g2) { op('CVg0', g0); op('CVg1', g1); op('CVg2', g2); }
// ---- rigs
function pGM(t, o = {}) {
  const br = S(t * 2 * PI * 0.3);
  T('GM_body', (o.lean || 0) + S(t * 0.7) * 0.6, 1, 1 + br * 0.008); T('GM_head', (o.head || 0) + S(t * 0.9) * 1.5 + (o.shake ? noise1(t * 3, 2) * 2 : 0));
  T('GM_armL', o.armL || 0); T('GM_armR', (o.armR || 0) + S(t * 1.1) * 1.5); op('GM_glint', o.glint || 0); op('GM_tape', 0);
  op('GM_stare', o.stare || 0); op('GM_open', o.open || 0); op('GM_frown', o.frown || 0); op('GM_snow', o.snow || 0); op('GM_smile', o.frown ? 0 : 1);
}
const gran = (x, fy, s, o = {}, t = 0, opac = 1) => { stand('GM', x, fy, s, false, opac); pGM(t, o); };
const granF = (x, hy, s, o = {}, t = 0, opac = 1) => { face('GM', x, hy, s, false, opac); pGM(t, o); };
const kid = (x, fy, s, o = {}, t = 0, opac = 1) => { stand('KD', x, fy, s, false, opac); kd(t, o); };
function pWG(t, o = {}) {
  T('WG_body', (o.lean || 0) + S(t * 0.7) * 1.2, 1, 1 + S(t * 1.8) * 0.01);
  T('WG_armL', 3 + S(t * 0.9) * 3 + (o.armL || 0)); T('WG_armR', -3 - S(t * 0.8 + 1) * 3 + (o.armR || 0));
  T('WG_foreL', S(t * 1.1) * 4 + (o.foreL || 0)); T('WG_foreR', -S(t * 1.2) * 4 + (o.foreR || 0));
  T('WG_head', (o.head || 0) + noise1(t * 0.5, 3) * 3 + (o.twitch ? noise1(t * 4, 5) * 5 : 0));
  T('WG_jaw', 0, 1, 1 + (o.jaw || 0) * 0.25, 0, (o.jaw || 0) * 22); op('WG_eyes', o.eye ?? 1);
  T('WG_ant', o.scrape ? noise1(t * 7, 1) * 2.5 : 0); T('WG_legL', o.legL || 0); T('WG_legR', o.legR || 0);
}
function wgAt(x, fy, sx, sy, o = {}, t = 0, silh = false) {
  const e = $('WG'); e.setAttribute('display', 'inline'); STAGE.appendChild(e); e.setAttribute('opacity', o.op ?? 1);
  e.setAttribute('transform', `translate(${x} ${fy}) scale(${sx} ${sy})`); if (silh) e.setAttribute('filter', 'url(#silh)'); pWG(t, o);
}
function eyesAt(x, fy, sx, sy, head, v) {   // glowing eyes over a silhouette (follows the head tilt)
  const a = head * PI / 180, dy = -118, ey = fy + (-1330 + dy * Math.cos(a)) * sy, ex = x - dy * Math.sin(a) * sx;
  item('IT_eyes', ex, ey, sx * 52 / 48, head, v);
}

// ---------------------------------------------------------------- the reel (opener)
const STEPX = 470, R0 = 0.3, RE = w('c1', 'empty.') - 0.05, RH = w('c1', 'Tonight') - 0.05, RL = w('c1', 'Wendigo.');
function reelIdx(t) {
  if (t < R0) return WIN - 40;
  if (t < RE) return WIN - 40 + 39 * (1 - Math.pow(1 - (t - R0) / (RE - R0), 3.4));
  if (t < RH) return WIN - 1 + 0.03 * S((t - RE) * 14) * Math.exp(-(t - RE) * 3);
  if (t < RL) return WIN - 1 + eio((t - RH) / (RL - RH)) * 1.0;
  return WIN;
}
function reelFrame(t) {
  $('reel').setAttribute('display', 'inline'); const idx = reelIdx(t);
  for (let i = 0; i < NCELL; i++) { const x = 540 + (i - idx) * STEPX, e = $('cell' + i);
    if (Math.abs(x - 540) > 800) continue; e.setAttribute('display', 'inline'); e.setAttribute('transform', `translate(${x.toFixed(1)} 0)`); }
  const z = 1 + 0.18 * (1 - eo(t / 0.5)) + (t > RL ? 0.9 * eio((t - RL - 0.05) / 0.6) : 0);
  const sh = 22 * pulse(t, RL, 0.02, 0.3) + 8 * pulse(t, RE, 0.02, 0.2);
  $('reel').setAttribute('transform', `translate(${540 + noise1(t, 1) * sh} ${960 + noise1(t, 2) * sh}) scale(${z}) translate(-540 ${-960 - (t > RL ? 60 * eio((t - RL) / 0.6) : 0)})`);
}

// ---------------------------------------------------------------- shots
const SHOTS = [];
const SH = (t0, fn) => SHOTS.push([t0, fn]);
const T_W = w('c2', 'Winter.') - 0.1, T_SNOW = w('c2', 'snow') - 0.25, T_GM1 = w('c2', 'Grandma') - 0.1, T_PK = w('c2', "She's") - 0.1, T_PUMP = w('c2', 'Pumpkin.');
const C0 = w('c3', 'Carved') - 0.15, C_OLD = w('c3', 'older') - 0.1, C_WHEN = w('c3', 'When') - 0.1, C_DONT = w('c3', "don't") - 0.1, C_REST = w('c3', 'rest') - 0.3, C_SCR = w('c3', 'scratched');
const DIN = w('c4', 'Dinner.') - 0.15, SOUP = w('c4', 'Soup') - 0.1, NOEAT = w('c4', 'Grandma') - 0.1, WATCH = w('c4', 'She') - 0.1, TREES = w('c4', 'Then,') - 0.1, VOICE = w('c4', 'a') - 0.1;
const G1 = w('g1', 0) - 0.15, G1B = w('g1', 1) - 0.1;
const C5 = w('c5', 0) - 0.15, HERE = w('c5', 'But') - 0.1, TURN = w('c5', 'She') - 0.1;
const G2 = w('g2', 0) - 0.2;
const N0 = w('c6', 'Then') - 0.15, REAL = w('c6', 'Your', 1) - 0.12, NEVER = w('c6', 'Grandma') - 0.15;
const OUT = w('c7', 0) - 0.15, HAND = w('c7', 'voice') - 0.1;
const G3 = w('g3', 0) - 0.15, KN1 = w('g3', 'Open'), KN2 = w('g3', 'door.');
const B0 = w('c8', 'Behind') - 0.15, ONE = w('c8', 'the') - 0.1, UP = w('c8', 'stands') - 0.1, KEEPS = w('c8', 'And') - 0.05, HIT = w('c8', 'ceiling.') + 0.05, FACE = HIT + 0.75;
const E1 = w('c9', 0) - 0.15, EC = w('c9', 'Comment') - 0.1;
const STUBS = [RL, C_DONT, G1, REAL, HIT];
REDS.push(RL + 0.02, C_SCR, G1 + 0.15, REAL + 0.2, NEVER + 1.6, HIT, FACE);
FLASHES.push(RL, REAL + 0.2, HIT);
SHAKES.push([RL, 18], [C_DONT + 0.1, 6], [G1 + 0.15, 10], [REAL + 0.2, 12], [KN1, 6], [KN2, 7], [UP + 0.1, 8], [HIT, 26], [FACE, 12]);

// 0 ---- the reel, the reveal
SH(0, (lt, t, d) => { reelFrame(t); CAPY = 1760; });
SH(RL + 0.62, (lt, t, d) => {   // reveal: the Wendigo alone in its cell, tilt up its body, title
  $('reveal').setAttribute('display', 'inline'); CAPY = 5000;
  const ty = lerp(0, 1100, eio((lt - 0.05) / 1.3)); $('reveal').setAttribute('transform', `translate(0 ${ty})`);
  moveInto('WG', 'reveal', 540, 1690, 1.45); pWG(t, { eye: clamp((lt - 1.05) / 0.2), twitch: lt > 1.05, head: 4 });
  const k = back((lt - 0.55) / 0.3); op('title', clamp((lt - 0.55) / 0.06)); T('title', 0, k, k);
  RED0 = 0.25 * clamp((lt - 1.0) / 0.3);
});
// c2 ---- winter, the cabin
SH(T_W, (lt, t, d) => {   // tilt down from the moon to the cabin in the blizzard
  setBG('ext'); CAPY = 1500; const k = eio(lt / d);
  cam(540, lerp(640, 1180, k), lerp(1.3, 1.22, k)); smoke(735, 690, t); snow(t, 1, 1.4);
});
SH(T_SNOW, (lt, t, d) => {   // three days of snow: you at the window
  setBG('win'); CAPY = 1560; snow(t, 1, 0.6); item('IT_winF', 0, 0, 1);
  kid(780, 1990, 1.6, { look: [-14, -10], brow: 0.3, L: [-60, -150, 1], R: [96, 18, -1] }, t);
  cam(lerp(560, 600, lt / d), lerp(980, 1060, lt / d), lerp(1.0, 1.08, eio(lt / d))); op('warmv', 0.15);
});
SH(T_GM1, (lt, t, d) => {   // Grandma, warm, smiling
  setBG('logs'); CAPY = 1560; op('warmv', 0.25 + 0.08 * fl(t, 4)); cam(540, lerp(980, 940, lt / d), lerp(1.0, 1.1, eio(lt / d)));
  granF(540, 860, 2.1, { glint: 0.3 + 0.5 * pulse(t, T_GM1 + 1.2, 0.05, 0.4), head: -3 }, t);
});
SH(T_PK, (lt, t, d) => {   // the sampler on the wall: MY LITTLE PUMPKIN
  setBG('logs'); CAPY = 1560; op('warmv', 0.25 + 0.08 * fl(t, 4)); cam(540, lerp(960, 900, lt / d), lerp(1.0, 1.18, eio(lt / d)));
  item('IT_stitch', 540, 880, 1.7, -2); RED0 = 0;
});
// c3 ---- the door
SH(C0, (lt, t, d) => { setBG('door'); CAPY = 1680; cam(540, lerp(1020, 960, lt / d), lerp(1.0, 1.06, lt / d)); item('IT_carve', 0, 0, 1); carve(0, 0, 0); op('warmv', 0.12 + 0.06 * fl(t, 3)); });
SH(C_OLD, (lt, t, d) => { setBG('door'); CAPY = 1300; cam(lerp(420, 640, eio(lt / d)), 740, lerp(1.55, 1.7, lt / d)); item('IT_carve', 0, 0, 1); carve(0, 0, 0); op('warmv', 0.12 + 0.06 * fl(t, 3)); });
SH(C_WHEN, (lt, t, d) => { setBG('door'); CAPY = 1300; cam(540, lerp(660, 780, eio(lt / d)), 1.6); item('IT_carve', 0, 0, 1);
  carve(0.8 * clamp((t - C_WHEN) / 0.3), 0.8 * clamp((t - w('c3', 'your')) / 0.3), 0); });
SH(C_DONT, (lt, t, d) => { setBG('door'); CAPY = 1300; cam(540, 1000, lerp(2.1, 2.2, lt / d)); item('IT_carve', 0, 0, 1); carve(0.4, 0.4, 0.95 * clamp(lt / 0.15)); RED0 = 0.15; });
SH(C_REST, (lt, t, d) => {   // ...the rest: gouged out by claws
  setBG('door'); CAPY = 1680; const k = eio(lt / 1.4); cam(540, lerp(1000, 1330, k), lerp(2.0, 1.35, k)); item('IT_carve', 0, 0, 1); carve(0.25, 0.25, 0.5 * (1 - k));
  RED0 = 0.2 * clamp((t - C_SCR) / 0.3);
});
// c4 ---- dinner
const FX = 270, FY = 1430;
SH(DIN, (lt, t, d) => {
  setBG('int'); CAPY = 1300; hearth(FX, FY, 0.62, t); cam(540, lerp(1230, 1260, lt / d), lerp(1.0, 1.06, eio(lt / d)));
  gran(480, 1830, 0.75, { glint: 0.3 }, t); kid(860, 1715, 0.95, { look: [-10, 4], brow: 0.1, m: 'mH', L: [-70, -40, 1], R: [80, -30, -1] }, t); table(680, 1560, 1, t, [1, 1]);
});
SH(SOUP, (lt, t, d) => { setBG('int'); CAPY = 1760; hearth(FX, FY, 0.62, t); cam(lerp(400, 470, lt / d), 1400, 1.9);
  gran(480, 1830, 0.75, { glint: 0.3 }, t); kid(860, 1715, 0.95, { look: [-10, 4] }, t); table(680, 1560, 1, t, [1, 1]); });
SH(NOEAT, (lt, t, d) => {   // she doesn't eat
  setBG('int'); CAPY = 1680; hearth(FX, FY, 0.62, t); cam(430, lerp(1300, 1260, lt / d), lerp(2.0, 2.2, eio(lt / d)));
  gran(480, 1830, 0.75, { glint: 0.2, head: 2 }, t); table(680, 1560, 1, t, [1, 1]);
});
SH(WATCH, (lt, t, d) => {   // she just... watches you
  setBG('logs'); CAPY = 1600; op('warmv', 0.3 + 0.12 * fl(t, 4)); cam(540, lerp(960, 900, lt / d), lerp(1.0, 1.32, eio(lt / d)));
  granF(540, 860, 2.2, { stare: clamp((t - w('c4', 'watches')) / 0.25), head: lerp(0, 7, clamp(lt / 2)) }, t);
});
SH(TREES, (lt, t, d) => { setBG('trees'); CAPY = 1500; cam(540, lerp(1150, 1080, lt / d), lerp(1.0, 1.25, eio(lt / d))); snow(t, 0.9, 2.2); dark(0.15); });
SH(VOICE, (lt, t, d) => { setBG('trees'); CAPY = 1500; cam(560, 1040, lerp(1.7, 1.95, lt / d)); snow(t, 0.9, 2.2); dark(0.25); });
// g1 ---- "Pumpkin! Help me!"
SH(G1, (lt, t, d) => {   // your head snaps to the window
  setBG('logs'); CAPY = 1300; op('warmv', 0.2); cam(540, 960, 1); const k = eo(lt / 0.2);
  kid(540, 1640, 2.3, { look: [lerp(0, 18, k), -4], head: lerp(0, -6, k), brow: 0.9, m: 'mO', pup: 0.75, bu: 6 }, t);
});
SH(G1B, (lt, t, d) => {   // out in the snow: a fallen lantern by the trees
  setBG('trees'); CAPY = 1500; cam(lerp(700, 680, lt / d), 1300, lerp(1.6, 1.85, eio(lt / d))); item('IT_lantern', 700, 1300, 0.45, 0, 1); op('LTglow', 0.6 + 0.3 * fl(t, 5)); snow(t, 0.9, 2.2); dark(0.15);
});
// c5 ---- but Grandma is right here
SH(C5, (lt, t, d) => { setBG('logs'); CAPY = 1300; op('warmv', 0.2); cam(540, 960, 1.05); kid(540, 1640, 2.3, { look: [16, -4], brow: 1, m: 'mS', head: -6 + 6 * eio((lt - 0.6) / 0.6) }, t); });
SH(HERE, (lt, t, d) => {   // Grandma in her rocking chair, her back to you, by the fire
  setBG('int'); CAPY = 1300; hearth(FX, FY, 0.62, t); cam(lerp(480, 340, eio(lt / d)), lerp(1250, 1300, lt / d), lerp(1.0, 1.3, eio(lt / d)));
  rock(300, 1935, 1.15, t);
});
SH(TURN, (lt, t, d) => { setBG('int'); CAPY = 1680; hearth(FX, FY, 0.62, t, 0.9); cam(300, lerp(1200, 1170, lt / d), lerp(2.0, 2.2, lt / d)); rock(300, 1935, 1.15, t, { rock: clamp(1 - lt / 1.0) }); });
// g2 ---- "Don't answer that. It copies voices."
SH(G2, (lt, t, d) => { setBG('int'); CAPY = 1300; hearth(FX, FY, 0.62, t, 0.85); cam(330, 1230, lerp(1.5, 1.6, lt / d)); rock(300, 1935, 1.15, t, { rock: 0 }); dark(0.15); });
// c6 ---- your real name
SH(N0, (lt, t, d) => { setBG('logs'); CAPY = 1300; op('warmv', 0.15); cam(540, 960, 1.05); kid(540, 1640, 2.3, { look: [14, 0], brow: 1, m: 'mO', pup: lerp(1, 0.7, clamp(lt)), bu: 4 }, t); });
SH(REAL, (lt, t, d) => {   // "your REAL name": your eyes, the cold
  setBG('logs'); CAPY = 1560; op('cold', clamp(lt / 0.5) * 0.9); RED0 = 0.15; cam(540, lerp(900, 880, lt / d), lerp(1.8, 2.0, lt / d));
  kid(540, 1640, 2.3, { look: [12, 0], brow: 1, m: 'mW', pup: 0.5, shiver: 1, sweat: 1, noBlink: true }, t);
});
SH(NEVER, (lt, t, d) => {   // her shadow on the logs... with antlers
  setBG('logs'); CAPY = 1680; op('warmv', 0.3 + 0.15 * fl(t, 4)); dark(0.2); const k = eio(lt / d);
  cam(lerp(560, 600, k), lerp(1300, 760, k), lerp(1.05, 1.2, k));
  const fs = 1 + 0.04 * noise1(t * 0.8, 2); item('IT_shadow', 600 + noise1(t * 0.5, 4) * 10, 1350, 2.3 * fs, noise1(t * 0.4, 1) * 1.5, 0.85);
  RED0 = 0.2 * clamp((lt - 1.6) / 0.4);
});
// c7 ---- the voice is at the window
SH(OUT, (lt, t, d) => { setBG('win'); CAPY = 1560; snow(t, 1, 2.6); item('IT_winF', 0, 0, 1); cam(540, lerp(860, 820, lt / d), lerp(1.0, 1.12, eio(lt / d))); op('cold', 0.4); });
SH(HAND, (lt, t, d) => {   // a hand on the glass... Grandma, outside, snow in her hair
  setBG('win'); CAPY = 1560; op('cold', 0.4); snow(t, 1, 2.6);
  granF(540, 900, 1.55, { frown: 1, open: 1, snow: 1, armR: lerp(0, -150, eo((lt - 0.2) / 0.5)), shake: 1 }, t, 0.85 * clamp(lt / 0.8));
  item('IT_winF', 0, 0, 1); item('IT_hprint', 640, 820, 1, 10, clamp((lt - 0.6) / 0.4));
  cam(540, 840, lerp(1.15, 1.25, lt / d));
});
// g3 ---- "Pumpkin... please. Open the door."
SH(G3, (lt, t, d) => {
  setBG('win'); CAPY = 1560; op('cold', 0.4); snow(t, 1, 2.6); const kn = Math.max(pulse(t, KN1, 0.05, 0.15), pulse(t, KN2, 0.05, 0.15));
  granF(540, 900, 1.55, { frown: 1, open: 1, snow: 1, armR: -150 + kn * 14, shake: 1, head: 3 }, t, 0.88);
  item('IT_winF', 0, 0, 1); item('IT_hprint', 640, 820, 1, 10, 1);
  cam(540, lerp(860, 840, lt / d), lerp(1.6, 1.85, eio(lt / d)));
});
// c8 ---- the one by the fire stands up
SH(B0, (lt, t, d) => {   // behind you...
  setBG('logs'); CAPY = 1300; op('cold', 0.8); dark(0.25); cam(540, 960, lerp(1.05, 1.15, lt / d));
  kid(540, 1640, 2.3, { look: [lerp(0, -18, eio((lt - 0.2) / 0.5)), 0], brow: 1, m: 'mS', pup: 0.6, shiver: 1, sweat: 1, noBlink: true }, t);
});
SH(ONE, (lt, t, d) => { setBG('int'); CAPY = 1300; hearth(FX, FY, 0.62, t, 0.65); dark(0.35); op('cold', 0.5); cam(420, 1250, lerp(1.15, 1.2, lt / d)); rock(300, 1935, 1.15, t, { rock: 0 }); });
SH(UP, (lt, t, d) => { setBG('int'); CAPY = 1300; hearth(FX, FY, 0.62, t, 0.6); dark(0.4); op('cold', 0.5); cam(400, lerp(1250, 1180, lt / d), 1.2); rock(300, 1935, 1.15, t, { rock: 0, rise: eio(lt / 0.8) }); });
SH(KEEPS, (lt, t, d) => {   // ...and keeps standing up, until its antlers scrape the ceiling
  setBG('int'); CAPY = 1300; hearth(FX, FY, 0.62, t, 0.55); dark(0.4); op('cold', 0.55);
  const k = eio(clamp((t - KEEPS) / (HIT - KEEPS))), sx = lerp(0.6, 0.74, k), sy = lerp(0.42, 0.83, k), hd = t > HIT ? 9 * eo((t - HIT) / 0.4) : 0;
  cam(lerp(400, 330, k), lerp(1300, 900, k), lerp(1.2, 1.0, k));
  wgAt(300, 1935, sx, sy, { head: hd, scrape: t > HIT, eye: 0 }, t, true);
  eyesAt(300, 1935, sx, sy, hd, clamp((t - KEEPS - 1.2) / 0.6));
  dust(300, 384, t - HIT); RED0 = 0.25 * clamp((t - HIT) / 0.2);
});
SH(FACE, (lt, t, d) => {   // it looks down at you
  setBG('int'); CAPY = 1680; dark(0.65); op('cold', 0.8); RED0 = 0.3; const k = eio(lt / d);
  cam(540, 960, 1); face('WG', 540, lerp(980, 1000, k), lerp(1.35, 1.5, k), false, 1); pWG(t, { eye: 1, jaw: clamp((lt - 0.4) / 0.5), head: 6, twitch: 1 });
});
// c9 ---- which one would you open the door for?
SH(E1, (lt, t, d) => {
  setBG('door'); CAPY = 5000; dark(0.35); op('cold', 0.5); cam(540, 1000, lerp(1.05, 1.12, lt / d)); item('IT_carve', 0, 0, 1); carve(0.15, 0.15, 0.3);
  const k = back(lt / 0.3); op('endq', clamp(lt / 0.08)); T('endq', 0, k, k);
  const c = back((t - EC) / 0.3); op('endc', clamp((t - EC) / 0.08)); T('endc', 0, c, c);
});
