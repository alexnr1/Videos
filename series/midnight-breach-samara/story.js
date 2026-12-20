// ---------------------------------------------------------------- "Samara": helpers
const BGS = ['attic', 'living', 'dark'];
function setBG(n) { $('bg_' + n).removeAttribute('display'); }
const norm = s => s.toUpperCase().replace(/[^A-Z0-9']/g, '');
function w(c, word, n = 0, end = false) {   // absolute time of the n-th occurrence of a word in clip c (or a word index)
  const L = WT[c]; if (typeof word === 'number') return L[word][end ? 2 : 1];
  let k = 0; for (const x of L) if (norm(x[0]) === norm(word)) { if (k === n) return x[end ? 2 : 1]; k++; }
  console.error('no word', c, word, n); return 0;
}
const we = (c, word, n = 0) => w(c, word, n, true);
const rnd = t => { const x = Math.sin(t * 997.13) * 43758.5453; return x - Math.floor(x); };
function moveInto(P, parent, x, y, s, flip = false, o = 1) { const e = $(P); e.setAttribute('display', 'inline'); $(parent).appendChild(e); e.setAttribute('transform', `translate(${x} ${y}) scale(${flip ? -s : s} ${s})`); e.setAttribute('opacity', o); }
// ---- TV: mode = off | static | ring | ladder | well | black
function tvAt(x, y, s, mode, t, glow = 1) {
  item('IT_tv', x, y, s);
  for (const k of ['TVring', 'TVladder', 'TVwell']) $(k).setAttribute('display', 'none');
  $('TVstatic').setAttribute('display', mode === 'static' ? 'inline' : 'none');
  if (mode === 'ring' || mode === 'ladder' || mode === 'well') $('TV' + mode).setAttribute('display', 'inline');
  op('TVblack', mode === 'off' || mode === 'black' ? (mode === 'off' ? 0.85 : 1) : 0);
  $('TVnoise').setAttribute('x', (-400 + rnd(t) * 200).toFixed(0)); $('TVnoise').setAttribute('y', (-300 + rnd(t + 1) * 160).toFixed(0));
  op('TVglow', mode === 'off' || mode === 'black' ? 0 : glow * (0.85 + 0.15 * rnd(t + 2))); op('TVled', mode === 'off' ? 0.3 : 1);
}
function staticFX(v, t) { op('static', v); $('stN').setAttribute('x', (-1080 + rnd(t) * 900).toFixed(0)); $('stN').setAttribute('y', (-1920 + rnd(t + 3) * 1600).toFixed(0)); }
function dayCard(n, lt, d, col = '#ff8a1e') { $('dayT').textContent = 'DAY ' + n; $('dayU').setAttribute('fill', col); const k = back(lt / 0.25); op('day', clamp(lt / 0.06) * clamp((d - lt) / 0.2)); T('day', 0, k, k); }
function photos(b) { document.querySelectorAll('.phB').forEach(e => e.setAttribute('opacity', b.toFixed(3))); document.querySelectorAll('.phS').forEach(e => e.setAttribute('opacity', (1 - b).toFixed(3))); }
function clock(x, y, s, h, m) { item('IT_clock', x, y, s); $('CKh').setAttribute('transform', `rotate(${(h % 12) * 30 + m * 0.5})`); $('CKm').setAttribute('transform', `rotate(${m * 6})`); }
function breath(x, y, lt, s = 1) { if (lt < 0 || lt > 1.6) return; item('FX_breath', x, y, s, 0, clamp((1.6 - lt) / 0.8));
  for (let i = 0; i < 5; i++) { const k = clamp(lt / 1.2 - i * 0.08); $('BR' + i).setAttribute('transform', `translate(${-k * 120 - i * 10} ${-k * 60 + i * 6}) scale(${0.6 + k * 1.4})`); } }
function prints(x, y, s, rot, n) { item('IT_prints', x, y, s, rot); for (let i = 0; i < 8; i++) op('FP' + i, clamp(n - i)); }
function puddle(x, y, s, t, o = 1) { item('IT_puddle', x, y, s, 0, o); const k = (t * 0.7) % 1; $('ripple').setAttribute('rx', (40 + k * 200).toFixed(0)); $('ripple').setAttribute('ry', (10 + k * 45).toFixed(0)); $('ripple').setAttribute('opacity', (0.6 * (1 - k)).toFixed(2)); }
function phone(x, y, s, mode, t, rot = 0) { item('IT_phone', x, y, s, rot + (mode === 'call' ? S(t * 60) * 3 : 0)); $('PHcall').setAttribute('display', mode === 'call' ? 'inline' : 'none'); $('PHtext').setAttribute('display', mode === 'text' ? 'inline' : 'none'); }
function sepia(v) { op('sep', v); }
// ---- rigs
function pSM(t, o = {}) {
  T('SM_body', (o.lean || 0) + S(t * 0.9) * 1.2, 1, 1 + S(t * 2.4) * 0.006, 0, o.dy || 0);
  T('SM_armL', (o.armL || 0) + S(t * 1.1) * 2); T('SM_armR', (o.armR || 0) + S(t * 1.3 + 1) * 2);
  T('SM_head', (o.head || 0) + noise1(t * 0.6, 4) * 2 + (o.twitch ? noise1(t * 4, 9) * 6 : 0)); T('SM_hair', S(t * 0.8) * 1.5);
  op('SM_eye', o.eye || 0);
}
const samS = (x, fy, s, flip = false, o = {}, t = 0, opac = 1) => { stand('SM', x, fy, s, flip, opac); pSM(t, o); };
function pSC(t, o = {}) {
  const ph = t * 2 * PI * (o.crawl ?? 0.7), A = o.crawl === 0 ? 0 : 14;
  T('SC_body', (o.lean || 0) + S(ph * 2) * 1.2, 1, 1, 0, -Math.abs(S(ph)) * 8 + (o.dy || 0));
  T('SC_armN', S(ph) * A + (o.armN || 0)); T('SC_armF', -S(ph) * A); T('SC_legN', -S(ph) * A * 0.6); T('SC_legF', S(ph) * A * 0.6);
  T('SC_head', S(ph * 2) * 3 + (o.head || 0) + (o.twitch ? noise1(t * 4, 2) * 8 : 0)); T('SC_hair', S(t * 1.6) * 2);
  op('SC_eye', o.eye || 0);
}
const samC = (x, fy, s, flip = false, o = {}, t = 0, opac = 1) => { put('SC', x, fy, s, flip, opac); pSC(t, o); };
function pGM(t, o = {}) {
  const br = S(t * 2 * PI * 0.3);
  T('GM_body', (o.lean || 0) + S(t * 0.7) * 0.6, 1, 1 + br * 0.008); T('GM_head', (o.head || 0) + S(t * 0.9) * 1.5);
  T('GM_armL', o.armL || 0); T('GM_armR', (o.armR || 0) + S(t * 1.1) * 1.5); op('GM_glint', o.glint || 0); op('GM_tape', o.tape ?? 1);
}
const gran = (x, fy, s, flip = false, o = {}, t = 0, opac = 1) => { stand('GM', x, fy, s, flip, opac); pGM(t, o); };
const kid = (x, fy, s, o = {}, t = 0, opac = 1) => { stand('KD', x, fy, s, false, opac); kd(t, o); };
// living room anchors
const TVX = 400, TVS = 0.55, TVYc = 1040 - 232 * TVS;
const sofa = () => item('IT_sofa', 0, 0, 1);

// ---------------------------------------------------------------- the reel (opener)
const STEPX = 470, R0 = 0.3, RE = 5.25, RH = 6.45, RL = 7.86;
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
const T_ATT = w('c2', "You're") - 0.05, T_BOX = w('c2', 'Under') - 0.1, T_TAPE = w('c2', 'old') - 0.15, T_LBL = w('c2', 'No') - 0.1, T_WATCH = w('c2', 'You', 0) - 0.08;
const T_RING = w('c2', 'ring') - 0.25, T_LAD = w('c2', 'ladder') - 0.2, T_WELL = w('c2', 'well') - 0.2, T_BLK = w('c2', 'screen') - 0.15, T_PH = w('c2', 'phone') - 0.35;
const T_7 = w('c3', 0) - 0.3;
const D1 = w('c4', 'Day', 0) - 0.1, D1TV = w('c4', 'TV', 0) - 0.4, D3 = w('c4', 'Day', 1) - 0.1, D3W = w('c4', 'Wet') - 0.1, D5 = w('c4', 'Day', 2) - 0.1, D5P = w('c4', 'Every') - 0.1;
const D6 = w('c4', 'Day', 3) - 0.1, D7 = w('c4', 'Day', 4) - 0.15;
const M0 = w('c5', 'Midnight') - 0.1, MTV = w('c5', 'TV') - 0.4, MWELL = w('c5', 'well') - 0.3, MCLIMB = w('c5', 'Something') - 0.1, MHAIR = w('c5', 'Long') - 0.1;
const MCRAWL = w('c5', 'crawls') - 0.35, MTHRU = w('c5', 'then') - 0.2, MWATER = w('c5', 'Water') - 0.1, MMOVE = w('c5', "can't") - 0.25, MCOLD = w('c5', 'room') - 0.4;
const MBREATH = w('c5', 'breath') - 0.3, MBEHIND = w('c5', 'Someone') - 0.15;
const G0 = w('c6', 'Grandma', 0) - 0.5, GSC = w('c6', 'scared') - 0.6, GHOLD = w('c6', 'holding') - 0.3, GCOPY = w('c6', 'copy') - 0.3, GASK = w('c6', 'Seven', 0) - 0.1;
const GWATCH = w('c6', 'Seven', 1) - 0.1, GLEFT = w('c6', 'didn\'t') - 0.2, GPAST = w('c6', 'Samara') - 0.1, GLOOK = w('c6', 'even') - 0.3, GSAFE = w('c6', "Grandma's") - 0.1, GNOT = w('c6', "You're") - 0.15;
const E0 = w('c7', 'screen') - 0.25, E1 = w('c7', 'Would') - 0.2, E2 = w('c7', 'Comment') - 0.1;
const STUBS = [RL, T_PH, D1TV, MTV, MTHRU, MBEHIND, GNOT];
REDS.push(RL + 0.02, w('c3', 0), MTHRU + 0.3, MBEHIND + 0.6, GNOT + 0.25);
FLASHES.push(RL, MTHRU + 0.3, GNOT + 0.4);
SHAKES.push([RL, 18], [MTHRU + 0.3, 16], [MBEHIND + 0.6, 10], [GNOT + 0.4, 20]);

// 0 ---- the reel
SH(0, (lt, t, d) => { reelFrame(t); CAPY = 1760; });
SH(RL + 0.62, (lt, t, d) => {   // reveal: Samara alone in her cell, tilt up her, title
  $('reveal').setAttribute('display', 'inline'); CAPY = 5000;
  const ty = lerp(0, 820, eio((lt - 0.1) / 1.2)); $('reveal').setAttribute('transform', `translate(0 ${ty})`);
  moveInto('SM', 'reveal', 540, 1690 - 400 * 2.0, 2.0); pSM(t, { eye: clamp((lt - 1.1) / 0.25), twitch: lt > 1.1 });
  const k = back((lt - 0.55) / 0.3); op('title', clamp((lt - 0.55) / 0.06)); T('title', 0, k, k);
  RED0 = 0.25 * clamp((lt - 1.0) / 0.3);
});
// c2 ---- grandma's attic
SH(T_ATT, (lt, t, d) => {
  setBG('attic'); CAPY = 1500; cam(lerp(540, 560, lt / d), lerp(1150, 1220, lt / d), lerp(1.05, 1.18, eio(lt / d)));
  kid(560, 1560, 0.85, { look: [-10, -4], R: [150, -80, -1], L: [-96, 18, 1], brow: 0.2 }, t); item('IT_torch', 560 + 150 * 0.85, 1560 - 230 * 0.85 - 80 * 0.85, 0.8, -8 + S(t * 0.7) * 6);
});
SH(T_BOX, (lt, t, d) => {   // lift the last box... a tape underneath
  setBG('attic'); CAPY = 1560; const k = eio((lt - 0.4) / 0.9);
  cam(lerp(500, 470, k), lerp(1400, 1520, k), lerp(1.4, 1.75, k));
  item('IT_tape', 440, 1610, 0.55, -6);
  kid(560, 1640, 0.85, { crouch: 0.5 * (1 - k), L: [-120, lerp(40, -120, k), 1], R: [120, lerp(40, -120, k), -1], look: [-12, 10], brow: 0.4, m: 'mO' }, t);
  item('IT_box', 560, lerp(1560, 1380, k), 0.8, lerp(0, -8, k));
});
SH(T_TAPE, (lt, t, d) => {   // the tape on the boards
  setBG('attic'); CAPY = 1450; cam(440, lerp(1600, 1610, lt / d), lerp(2.2, 2.7, eio(lt / d)));
  item('IT_tape', 440, 1610, 0.55, -6);
  for (let i = 0; i < 6; i++) { const k = ((t * 0.12 + i * 0.17) % 1); item('FX_breath', 380 + i * 20, 1560 - k * 60, 0.3, 0, 0.2 * (1 - k)); }
});
SH(T_LBL, (lt, t, d) => {   // no label: extreme close
  setBG('dark'); CAPY = 1500; cam(540, 960, 1); item('IT_tape', 540, 960, 3.2 + lt * 0.15, -4);
});
SH(T_WATCH, (lt, t, d) => {   // you watch it: grandma's old TV on a crate
  setBG('attic'); CAPY = 1680; cam(560, lerp(1300, 1260, lt / d), lerp(1.15, 1.3, eio(lt / d)));
  tvAt(330, 1180, 0.6, 'static', t, 0.8); item('IT_box', 330, 1405, 0.9);
  kid(760, 1620, 0.85, { sit: 1, look: [-14, -2], brow: 0.3, L: [-60, -20, 1], R: [60, -20, -1] }, t);
});
SH(T_RING, (lt, t, d) => { setBG('dark'); CAPY = 1560; cam(540, 960, 1); tvAt(540, 900, 2.25 + lt * 0.05, 'ring', t); });
SH(T_LAD, (lt, t, d) => { setBG('dark'); CAPY = 1560; cam(540, 960, 1); tvAt(540, 900, 2.35 + lt * 0.05, 'ladder', t); });
SH(T_WELL, (lt, t, d) => { setBG('dark'); CAPY = 1560; cam(540, 960, 1); tvAt(540, 900, 2.45 + lt * 0.06, 'well', t); });
SH(T_BLK, (lt, t, d) => {   // black screen, your face in the glass
  setBG('attic'); CAPY = 1680; dark(0.35); cam(560, 1300, lerp(1.35, 1.5, lt / d));
  tvAt(330, 1180, 0.6, lt < 0.3 ? 'well' : 'black', t, 0.8); item('IT_box', 330, 1405, 0.9);
  kid(760, 1620, 0.85, { sit: 1, look: [-14, -2], brow: 0.6, m: 'mS', L: [-60, -20, 1], R: [60, -20, -1] }, t);
});
SH(T_PH, (lt, t, d) => {   // the phone rings
  setBG('attic'); CAPY = 1680; dark(0.3); cam(720, 1250, lerp(1.9, 2.1, lt / d));
  tvAt(330, 1180, 0.6, 'black', t); item('IT_box', 330, 1405, 0.9);
  kid(760, 1620, 0.85, { sit: 1, look: [10, 10], brow: 0.8, m: 'mO', pup: 0.8, L: [-60, -20, 1], R: [110, -120, -1] }, t);
  phone(760 + 110 * 0.85, 1620 - 230 * 0.85 + 150 * 0.85 - 120 * 0.85 - 30, 0.5, 'call', t);
});
SH(T_7, (lt, t, d) => {   // "Seven days."
  setBG('dark'); CAPY = 1560; dark(0.2); cam(540, 900, lerp(1.0, 1.12, lt / d)); staticFX(0.12 * (1 - lt / d), t);
  kid(540, 1500, 2.4, { look: [0, 0], brow: 1, m: 'mS', pup: 0.6, R: [150, -230, -1], L: [-96, 18, 1], shiver: 1, sweat: 1 }, t);
  phone(540 + 150 * 2.4, 1500 - 230 * 2.4 - 230 * 2.4 + 20, 1.2, 'call', t, -20);
});
// c4 ---- the days
function living(t, tvMode = 'off', glow = 1) { setBG('living'); tvAt(TVX, TVYc, TVS, tvMode, t, glow); sofa(); }
SH(D1 - 0.35, (lt, t, d) => {
  living(t, t > D1TV + 0.3 ? 'static' : 'off'); CAPY = 1480; dark(0.15);
  cam(540, lerp(1150, 1180, lt / d), lerp(1.0, 1.08, eio(lt / d))); dayCard(1, lt - 0.3, D1TV + 0.2 - D1);
  const jump = pulse(t, D1TV + 0.32, 0.03, 0.3);
  kid(830, 1640, 0.7, { sit: 1, look: t > D1TV + 0.3 ? [-16, -2] : [0, 0], brow: t > D1TV + 0.3 ? 0.8 : 0, m: t > D1TV + 0.3 ? 'mO' : 'mN', dy: -jump * 60 }, t);
});
SH(D3, (lt, t, d) => {
  living(t, 'static', 0.6); CAPY = 1480; dayCard(3, lt, 0.9);
  const k = clamp((t - D3W) / 2.2); cam(lerp(480, 600, k), lerp(1300, 1420, k), lerp(1.5, 1.7, k));
  prints(TVX + 10, 1275, 0.75, -38, lerp(0, 8, k)); puddle(TVX, 1270, 0.5, t, 0.8);
});
SH(D5, (lt, t, d) => {   // photos: yours blurred, grandma's sharp
  setBG('dark'); CAPY = 1500; dayCard(5, lt, 0.9); cam(540, 900, lerp(1.0, 1.1, lt / d));
  item('IT_photos', 540, 900, 1.25); photos(clamp((t - D5P - 0.2) / 0.8));
});
SH(D6, (lt, t, d) => {   // you don't sleep
  living(t, 'static', 0.8); CAPY = 1480; dayCard(6, lt, 0.9); dark(0.25);
  cam(800, 1380, lerp(1.6, 1.75, lt / d)); clock(860, 700, 0.6, 3, 33);
  kid(830, 1640, 0.7, { sit: 1, look: [-16, 0], brow: 0.7, lid: 0.45, m: 'mF', noBlink: true }, t);
});
SH(D7, (lt, t, d) => {   // DAY SEVEN
  living(t, 'off'); CAPY = 1480; dark(0.4); dayCard(7, lt, 1.6, '#ff2a2a'); RED0 = 0.25 * clamp(lt / 0.5);
  cam(TVX, lerp(1000, 960, lt / d), lerp(1.3, 1.6, eio(lt / d)));
});
// c5 ---- midnight
SH(M0, (lt, t, d) => { living(t, 'off'); CAPY = 1480; dark(0.35); cam(860, 720, 2.6); clock(860, 700, 0.6, 0, 0); });
SH(MTV, (lt, t, d) => {
  living(t, lt > 0.5 ? 'static' : 'off'); CAPY = 1480; dark(0.25); cam(lerp(560, 500, lt / d), 1200, lerp(1.0, 1.1, lt / d));
  kid(830, 1640, 0.7, { sit: 1, look: [-16, -2], brow: 1, m: lt > 0.5 ? 'mO' : 'mN', pup: 0.7 }, t);
});
SH(MWELL, (lt, t, d) => { setBG('dark'); CAPY = 1560; cam(540, 960, 1); tvAt(540, 900, 2.45 + lt * 0.08, 'well', t); });
SH(MCLIMB, (lt, t, d) => {   // she climbs out of the well (inside the screen)
  setBG('dark'); CAPY = 1560; cam(540, 960, 1); tvAt(540, 900, 2.55 + lt * 0.06, 'well', t);
  const k = eio(lt / 1.8); moveInto('SM', 'TVup', 0, lerp(130, 62, k), 0.2); pSM(t, { armL: lerp(-160, -20, k), armR: lerp(-160, -20, k), twitch: 1 });
});
SH(MHAIR, (lt, t, d) => { setBG('dark'); CAPY = 1560; cam(540, 960, 1); tvAt(540, 900, 2.7 + lt * 0.1, 'well', t); moveInto('SM', 'TVup', 0, 66 - lt * 4, 0.24 + lt * 0.01); pSM(t, { twitch: 1, eye: clamp((lt - 0.6) / 0.2) }); });
SH(MCRAWL, (lt, t, d) => {   // crawling toward the screen
  setBG('dark'); CAPY = 1560; cam(540, 960, 1); tvAt(540, 900, 2.7, 'well', t);
  const k = clamp(lt / d); moveInto('SC', 'TVin', lerp(-30, -10, k), lerp(60, 160, k), lerp(0.08, 0.5, k * k), true); pSC(t, { crawl: 0.8 });
});
SH(MTHRU, (lt, t, d) => {   // ...and through it
  living(t, 'static'); CAPY = 1480; dark(0.2); staticFX(0.5 * pulse(t, MTHRU + 0.3, 0.02, 0.5), t);
  const k = eio((lt - 0.1) / 1.2); cam(lerp(TVX + 40, TVX + 120, k), lerp(1050, 1200, k), lerp(1.9, 1.6, k));
  samC(lerp(TVX - 20, TVX + 170, k), lerp(TVYc + 60, 1330, k), lerp(0.22, 0.52, k), true, { crawl: 0.6, twitch: 1 }, t);
  kid(830, 1640, 0.7, { sit: 1, look: [-16, 2], brow: 1, m: 'mS', pup: 0.6, shiver: 1 }, t);
});
SH(MWATER, (lt, t, d) => {   // water across the floor
  living(t, 'static', 0.8); CAPY = 1480; dark(0.2); cam(560, 1400, 1.45);
  puddle(TVX + 160, 1360, lerp(0.5, 1.3, eio(lt / d)), t); samC(TVX + 200, 1360, 0.52, true, { crawl: 0.3, twitch: 1 }, t);
});
SH(MMOVE, (lt, t, d) => {   // you can't move
  setBG('living'); CAPY = 1560; dark(0.35); cam(540, 960, 1);
  kid(540, 1640, 2.3, { look: [-14, 0], brow: 1, m: 'mW', pup: 0.55, shiver: 1, sweat: 1, noBlink: true }, t);
});
SH(MCOLD, (lt, t, d) => {   // the room goes cold
  living(t, 'static', 0.7); CAPY = 1480; dark(0.25); op('cold', clamp(lt / 1.0) * 0.9); cam(700, 1300, lerp(1.2, 1.3, lt / d));
  kid(830, 1640, 0.7, { sit: 1, look: [-16, 2], brow: 1, m: 'mS', shiver: 1 }, t); samC(TVX + 110, 1380, 0.52, true, { crawl: 0, twitch: 1 }, t);
});
SH(MBREATH, (lt, t, d) => {
  setBG('living'); CAPY = 1560; dark(0.3); op('cold', 0.9); cam(540, 960, 1);
  kid(540, 1640, 2.3, { look: [-6, 0], brow: 1, m: 'mO', shiver: 1, noBlink: true }, t); breath(500, 1640 - 2.3 * (230 + 250), (lt - 0.3) % 1.6, 1.6);
});
SH(MBEHIND, (lt, t, d) => {   // someone is standing behind you
  setBG('living'); CAPY = 1480; dark(0.55); op('cold', 0.9); cam(lerp(420, 300, eio(lt / d)), lerp(1250, 1000, eio(lt / d)), lerp(1.05, 1.7, eio(lt / d)));
  tvAt(TVX, TVYc, TVS, 'static', t, 0.6); sofa();
  gran(170, 1250, 0.62, false, { tape: 1 }, t, 0.95); op('GM', 0.95); $('GM').setAttribute('filter', 'url(#silh)');
  kid(830, 1640, 0.7, { sit: 1, look: [10, 2], brow: 1, m: 'mS', shiver: 1 }, t);
});
// c6 ---- grandma
SH(G0, (lt, t, d) => {   // it's grandma: the hall light comes on behind her
  setBG('living'); CAPY = 1560; dark(0.3); op('cold', 0.7); cam(170, lerp(980, 940, lt / d), lerp(2.0, 2.2, eio(lt / d)));
  item('IT_hall', 0, 0, 1, 0, clamp(lt / 0.4)); gran(170, 1250, 0.62, false, { glint: 0.4 * clamp(lt - 0.6) }, t);
});
SH(GSC, (lt, t, d) => {   // she isn't scared: calm face close-up
  setBG('dark'); CAPY = 1760; cam(540, 960, 1); item('IT_hall', -900, -2500, 4, 0, 1);
  gran(540, 2980, 2.6, false, { glint: 0.5 + 0.5 * pulse(t, GSC + 0.9, 0.05, 0.4) }, t);
});
SH(GHOLD, (lt, t, d) => {   // the tape box... and a second tape. A copy.
  setBG('dark'); CAPY = 1600; item('IT_hall', -900, -2500, 4, 0, 1); cam(lerp(500, 540, lt / d), lerp(860, 900, lt / d), lerp(1.7, 1.9, eio(lt / d)));
  gran(540, 1800, 1.5, false, { tape: 1 }, t); item('IT_copy', 660, 1250, 1.0 * eo((t - GCOPY + 0.6) / 0.4), -8);
});
SH(GASK, (lt, t, d) => {   // seven days ago: her text
  setBG('dark'); CAPY = 1600; sepia(0.85); cam(540, 900, lerp(1.0, 1.08, lt / d)); phone(540, 900, 3.0, 'text', t);
});
SH(GWATCH, (lt, t, d) => {   // seven days ago she watched it first (sepia attic)
  setBG('attic'); CAPY = 1680; sepia(0.85); cam(500, 1250, lerp(1.2, 1.35, lt / d));
  tvAt(330, 1180, 0.6, 'ring', t, 0.8); item('IT_box', 330, 1405, 0.9); gran(720, 1640, 0.55, false, { tape: 1, head: -6 }, t);
});
SH(GLEFT, (lt, t, d) => {   // she left it there. For you.
  setBG('attic'); CAPY = 1620; sepia(0.85); const k = eio(lt / 1.6);
  cam(lerp(560, 480, k), lerp(1350, 1480, k), lerp(1.3, 1.7, k));
  gran(600, 1640, 0.72, false, { tape: 0, head: k > 0.8 ? -10 : 0, glint: clamp((lt - 2.4) / 0.3) }, t);
  item('IT_tape', lerp(500, 440, k), lerp(1470, 1610, k), 0.55, -6); item('IT_box', 300, 1560, 0.8);
});
SH(GPAST, (lt, t, d) => {   // Samara crawls right past her
  living(t, 'static', 0.7); CAPY = 1480; dark(0.3); op('cold', 0.7); item('IT_hall', 0, 0, 1, 0, 1); cam(lerp(420, 620, lt / d), 1300, 1.15);
  gran(170, 1250, 0.62, false, { glint: 0.5 }, t);
  samC(lerp(230, 640, lt / d), lerp(1310, 1460, lt / d), lerp(0.5, 0.62, lt / d), true, { crawl: 0.9 }, t);
  kid(830, 1640, 0.7, { sit: 1, look: [-16, 2], brow: 1, m: 'mW', shiver: 1, sweat: 1 }, t);
});
SH(GLOOK, (lt, t, d) => {   // doesn't even look at her
  setBG('living'); CAPY = 1600; dark(0.3); item('IT_hall', 0, 0, 1, 0, 1); cam(200, 1000, 2.2);
  gran(170, 1250, 0.62, false, { glint: 0.5, head: 4 }, t); samC(lerp(140, 420, lt / d), 1330, 0.5, true, { crawl: 1 }, t);
});
SH(GSAFE, (lt, t, d) => {   // grandma's safe now: smile, glint
  setBG('dark'); CAPY = 1760; item('IT_hall', -900, -2500, 4, 0, 1); cam(540, 960, lerp(1.0, 1.08, lt / d));
  gran(540, 2980, 2.6, false, { glint: 1, head: -4 }, t);
});
SH(GNOT, (lt, t, d) => {   // you're not
  setBG('living'); CAPY = 1300; dark(0.4); op('cold', 0.9); cam(540, 960, 1); RED0 = 0.35;
  kid(540, 1640, 2.3, { look: [0, 6], brow: 1, m: 'mW', pup: 0.5, shiver: 1, sweat: 1, tear: 1, noBlink: true }, t);
  const k = eo((lt - 0.1) / 0.5); item('IT_hand', lerp(250, 330, k), lerp(2900, 1640, k), 1.9, 16 + S(t * 3) * 3);
  staticFX(clamp((lt - 1.0) / 0.3), t);
});
// c7 ---- end
SH(E0, (lt, t, d) => { setBG('dark'); CAPY = 1300; staticFX(lt < 0.6 ? 1 : 0, t); dark(lt < 0.6 ? 0 : 1); });
SH(E1, (lt, t, d) => {
  setBG('dark'); CAPY = 1300; dark(0.3); cam(540, 960, 1);
  item('IT_copy', 540, 1000, 2.6 + lt * 0.05, -4 + S(t) * 1.5); const k = back(lt / 0.3); op('endq', clamp(lt / 0.08)); T('endq', 0, k, k);
});
