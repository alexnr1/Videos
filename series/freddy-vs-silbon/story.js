// ---------------------------------------------------------------- Freddy vs El Silbón: helpers
const BGS = ['porch', 'yard', 'boiler', 'sky'];
function setBG(n) { $('bg_' + n).removeAttribute('display'); ghostSB(false); }
function lantern(t, dim = 0) { item('IT_lant', 0, 0, 1, 0, 1); op('IT_lglow', (0.55 - dim * 0.4) * (0.88 + 0.12 * noise1(t * 1.5, 5))); T('IT_flame', 0, 1, 1 + 0.1 * noise1(t * 3, 2)); }
function faceR(P, x, hy, s, rot = 0, flip = false, o = 1) { const r = rot * PI / 180, H = (HEAD[P] || 470) * s; put(P, x - H * Math.sin(r), hy + H * Math.cos(r), s, flip, o, rot); }
const KLIE = [531, 1160, .75, 80];
function kidLie(t, o = {}) { item('IT_hamB', 0, 0, 1); put('KD', KLIE[0], KLIE[1], KLIE[2], false, 1, KLIE[3]); kd(t, { L: [-60, 0, 1], R: [60, 0, -1], ...o }); item('IT_hamF', 0, 0, 1); }
function stampT(tm, place, lt, d = 3) { $('stT').textContent = tm; $('stP').textContent = place; op('stamp', clamp(lt / 0.15) * clamp((d - lt) / 0.2)); T('stamp', 0, 1, 1, -40 * (1 - eo(lt / 0.25)), 0); }
function you(x, y, lt, d) { const k = back(lt / 0.3); op('you', clamp(lt / 0.08) * clamp((d - lt) / 0.15)); $('you').setAttribute('transform', `translate(${x} ${y + S(lt * 6) * 8}) scale(${k})`); }
function tagS(text, lt, col, size = 66) { $('tagT').setAttribute('font-size', size); tag(text, lt, col); }
function rule(n, text, lt, col, size) { chip('RULE ' + n, lt, '#d01a1a'); tagS(text, Math.max(0, lt - 0.25), col, size); if (lt < 0.25) op('tag', 0); }
function slashFX(x, y, rot, s, k, o = 1) {   // k: 0..1 draw-on, then fade
  if (k <= 0 || k >= 1.6) return; item('FX_slash', x, y, s, rot, o * clamp((1.6 - k) / 0.6));
  document.querySelectorAll('#FX_slash .sl').forEach((p, i) => { const q = clamp(k * 1.6 - i * 0.12); p.setAttribute('stroke-dasharray', '1 1'); p.setAttribute('stroke-dashoffset', (1 - q).toFixed(3)); });
}
function spark(x, y, lt, s = 1) { if (lt < 0 || lt > 0.45) return; item('FX_spark', x, y, s, lt * 90, 1 - lt / 0.45); for (let i = 0; i < 14; i++) $('FX_s' + i).setAttribute('transform', `scale(${(0.2 + 1.3 * eo(lt / 0.3)) * (0.7 + (i % 4) * 0.15)})`); }
function puff(id, n, x, y, lt, s = 1, dur = 0.9, spread = 160) {
  if (lt < 0 || lt > dur) return; item(id, x, y, s, 0, clamp((dur - lt) / (dur * 0.6)));
  const pre = id === 'FX_dust' ? 'FX_d' : 'FX_m';
  for (let i = 0; i < n; i++) { const an = i / n * 2 * PI + 0.4, r = spread * eo(lt / dur) * (0.6 + 0.4 * (i % 3) / 2); $(pre + i).setAttribute('transform', `translate(${Math.cos(an) * r} ${Math.sin(an) * r * 0.45 - lt * 60}) scale(${0.5 + eo(lt / dur)})`); }
}
function ghostSB(on) { $('SB').setAttribute('filter', on ? 'url(#ghost)' : ''); }
// bones: rest positions on the yard floor (world coords) and where they come from (the sack mouth)
const BONES = [[470, 1660, 20], [520, 1690, -35], [420, 1700, 70], [560, 1650, -80], [390, 1660, 10], [600, 1700, 45]], SKULL = [350, 1640];
function bones(t, t0, from = [520, 1630]) {
  if (t < t0) return;
  BONES.forEach(([x, y, r], i) => { const k = eo((t - t0 - i * 0.07) / 0.5); if (t - t0 - i * 0.07 < 0) return;
    item('IT_b' + i, lerp(from[0], x, k), lerp(from[1], y, k) - S(k * PI) * 60, 0.55, lerp(-60, r, k) + (1 - k) * 200, 1); });
  const ks = eo((t - t0 - 0.35) / 0.8); if (t - t0 > 0.35) item('IT_skull', lerp(from[0], SKULL[0], ks), lerp(from[1], SKULL[1], ks) - S(ks * PI) * 40, 0.75, (1 - ks) * -400, 1);
}
// ---------------------------------------------------------------- HUD: survival + whistle meter
const SURV = [[13.94, 50], [23.6, 70], [27.4, 85], [33.6, 12], [36.6, 40], [38.4, 8], [52.2, 60], [57.2, 45], [60.8, 25], [64.7, 10], [69.8, 8], [72.6, 60], [75.0, 95], [80.6, 40], [81.6, 3]];
const WHIS = [[13.94, 5], [17.27, 1], [19.3, 3], [23.6, 4], [27.36, 5], [32.9, 0], [72.2, 1], [73.0, 3], [74.0, 5], [80.5, 3], [80.9, 1], [81.2, 0]];
function key(K, t, d) { let v = K[0][1], p = K[0][1], kt = K[0][0]; for (const [a, b] of K) if (t >= a) { p = v; v = b; kt = a; } return [lerp(p, v, eo((t - kt) / d)), kt]; }
function hudState(t) {
  const on = clamp((t - 13.94) / 0.3) * clamp((83.3 - t) / 0.3); op('hud', on); if (on <= 0) return;
  const [p, kt] = key(SURV, t, 0.5), col = p >= 60 ? '#3ae07a' : p >= 30 ? '#ffc23a' : '#ff3a3a';
  $('hudPT').textContent = Math.round(p) + '%'; $('hudPT').setAttribute('fill', col); $('hudBar').setAttribute('width', (4 + 1.78 * p).toFixed(1)); $('hudBar').setAttribute('fill', col);
  const pu = pulse(t, kt + 0.05, 0.03, 0.3); T('hudP', 0, 1 + pu * 0.35, 1 + pu * 0.35);
  const [w, wt] = key(WHIS, t, 0.3);
  for (let i = 0; i < 5; i++) $('wb' + i).setAttribute('fill', i < Math.round(w) ? (w >= 3 ? '#e8d8a0' : '#ff3a3a') : '#2a2a30');
  const quiet = w < 1.5; $('hudWT').textContent = quiet ? 'QUIET' : w >= 3 ? 'LOUD' : '...'; $('hudWT').setAttribute('fill', quiet ? '#ff3a3a' : '#fff');
  const pw = pulse(t, wt + 0.05, 0.03, 0.3); T('hudW', 0, 1 + pw * 0.3, 1 + pw * 0.3);
}

// ---------------------------------------------------------------- shots
const SHOTS = [];
const SH = (t0, fn) => SHOTS.push([t0, fn]);
REDS.push(17.3, 33.6, 38.4, 49.85, 64.7, 69.8, 82.45);
FLASHES.push(9.35, 22.2, 49.35, 52.16, 54.25, 60.75, 69.8, 82.45);
SHAKES.push([9.35, 14], [17.3, 10], [49.85, 22], [52.16, 18], [54.25, 18], [55.25, 6], [55.7, 6], [56.1, 6], [60.0, 8], [60.75, 20], [64.7, 12], [69.8, 22], [82.45, 26]);

SH(0, (lt, t, d) => { dark(1); });
SH(9.2, (lt, t, d) => {   // THREE RULES
  setBG('porch'); lantern(t, 0.3); kidLie(t, { lid: 1, noBlink: true }); dark(0.45); CAPY = 5000;
  const k = back(lt / 0.3); op('title', clamp(lt / 0.08)); T('title', 0, k, k); cam(540, 1060, 1.06 + lt * 0.03);
});
SH(10.6, (lt, t, d) => {   // rule 1: Freddy, only in dreams
  setBG('boiler'); op('dreamT', 0.12); CAPY = 1680;
  const k = eo(lt / 0.7); stand('FR', 440, 1760, lerp(0.85, 0.95, k), false, k);
  const up = eo((lt - 0.6) / 0.3); pose('FR', t, { armR: lerp(-10, -128, up) + S(t * 30) * 3 * up, head: -6, lean: -2 });
  spark(930, 610, lt - 1.35, 0.8); spark(950, 560, lt - 2.2, 0.7);
  rule(1, 'ONLY IN DREAMS', lt, '#7a1aa0'); cam(540, lerp(1100, 1000, eio(lt / d)), lerp(1.0, 1.08, eio(lt / d)));
});
SH(13.94, (lt, t, d) => {   // rule 2a: loud = far
  setBG('porch'); lantern(t, 0.2); CAPY = 1560;
  sb(lerp(560, 660, lt / d), 1082, 0.085, false, { walk: 0.5 }, t); rings(lerp(560, 660, lt / d), 1030, t, 300, true, 1);
  rule(2, 'LOUD = FAR AWAY', lt, '#2a6ad0'); cam(610, 1080, 2.3);
});
SH(17.27, (lt, t, d) => {   // rule 2b: quiet = close
  setBG('porch'); lantern(t, 0.3); dark(0.25); CAPY = 1640;
  face('SB', 540, 720, 2.3); pSB(t, { eyeS: 1.25, head: -4 }); rings(560, 1000, t, 50, false, 0.6);
  rule(2, 'QUIET = RIGHT BEHIND YOU', lt, '#d01a1a', 60); RED0 = 0.25; cam(540, 960, 1.0 + lt * 0.04);
});
SH(19.3, (lt, t, d) => {   // rule 3: what you hold when you wake up comes back
  setBG('porch'); lantern(t, 0.3); CAPY = 1680;
  const wake = eo((t - 21.0) / 0.12), lift = eo((t - 21.4) / 0.4), held = t > 22.18;
  faceR('KD', 640, 900, 1.7, -10);
  kd(t, { lid: 1 - wake, noBlink: true, L: [lerp(-110, -200, lift), lerp(-40, -110, lift), 1], look: wake > .5 ? [-12, -6] : [0, 0], m: held ? 'mO' : 'mN', brow: held ? 1 : 0.2, bu: held ? 6 : 0, pup: held ? 0.7 : 1 });
  const c = Math.cos(-10 * PI / 180), sn = Math.sin(-10 * PI / 180), ox = 640 - 310 * 1.7 * sn, oy = 900 + 310 * 1.7 * c, lx = lerp(-110, -200, lift), ly = lerp(-40, -110, lift);
  const hp = [ox + (lx * c - ly * sn) * 1.7, oy + (lx * sn + ly * c) * 1.7];
  item('IT_hamF', -420, -330, 1.6); item('IT_hat', hp[0], hp[1] - 60, 1.4, -18, held ? 1 : 0.25 + 0.15 * S(t * 8)); spark(hp[0], hp[1] - 60, t - 22.2, 1.2);
  rule(3, 'WHAT YOU HOLD COMES BACK', lt, '#c07a10', 58); cam(540, 960, 1.04 + lt * 0.02);
});
SH(23.6, (lt, t, d) => {   // the ranch: you, in the hammock
  setBG('porch'); lantern(t, 0); kidLie(t, { look: [8, -4], m: 'mN', brow: 0.2 }); CAPY = 1480;
  stampT('11:52 PM', 'LOS LLANOS, VENEZUELA', lt, 3.6); you(760, 1040, lt - 0.6, 3.0);
  cam(540, 1120, lerp(1.0, 1.12, eio(lt / d)));
});
SH(27.36, (lt, t, d) => {   // the whistle is loud: he's far away
  setBG('porch'); lantern(t, 0); CAPY = 1560;
  sb(lerp(520, 700, lt / d), 1082, 0.085, false, { walk: 0.5 }, t); rings(lerp(520, 700, lt / d), 1030, t, 320, true, 1);
  cam(620, 1080, lerp(2.0, 2.4, eio(lt / d)));
});
SH(29.2, (lt, t, d) => {   // he's far: you relax
  setBG('porch'); lantern(t, 0); CAPY = 1640;
  faceR('KD', 540, 900, 2.1, 16); kd(t, { m: lt > 0.4 ? 'mH' : 'mN', brow: -0.1, lid: 0.25, look: [0, -4], dy: S(lt * 3) * 6 }); item('IT_hamF', -420, -300, 1.6);
  cam(540, 960, 1.0 + lt * 0.03);
});
SH(30.48, (lt, t, d) => {   // you fall asleep
  setBG('porch'); const dim = eo((t - 31.4) / 1.2) * 0.6; lantern(t, dim); CAPY = 1500;
  const y = t > 30.6 && t < 31.5, sl = eo((t - 31.4) / 1.0);
  kidLie(t, { m: y ? 'mO' : 'mN', lid: Math.max(sl, y ? 0.6 : 0.2), noBlink: true, brow: -0.2 });
  dark(dim * 0.4); cam(560, 1140, lerp(1.3, 1.5, eio(lt / d)));
});
SH(32.85, (lt, t, d) => {   // then the whistle goes quiet
  setBG('porch'); lantern(t, 0.6); kidLie(t, { lid: 1, noBlink: true }); CAPY = 1480;
  RED0 = 0.22 * eo((lt - 0.5) / 1.0); dark(0.25); cam(560, lerp(1100, 1120, lt / d), lerp(1.08, 1.2, eio(lt / d)));
});
SH(35.0, (lt, t, d) => {   // in your dream
  setBG('boiler'); op('dreamT', 0.12); CAPY = 1480; glitch(t, 1 - clamp(lt / 0.3));
  stand('KD', 540, 1680, 1.0); const L = eo((t - 35.6) / 0.1), R = eo((t - 36.1) / 0.1);
  kd(t, { look: [lerp(-13 * L, 13, R), 0], head: lerp(-8 * L, 8, R), brow: 1, bu: 4, m: 'mO', shiver: true, L: [-90, -40, 1], R: [90, -40, -1] });
  stampT('12:31 AM', 'YOUR DREAM', lt, 1.5); cam(540, 1300, 1.0 + lt * 0.05);
});
SH(36.52, (lt, t, d) => {   // Freddy is waiting (your saviour tips his hat)
  setBG('boiler'); op('dreamT', 0.12); CAPY = 1520;
  const k = eo(lt / 1.2); stand('FR', 650, lerp(1360, 1480, k), lerp(.55, .72, k), false, clamp(lt / 0.3));
  const tip = win(t, 37.35, 38.2, 0.12);
  pose('FR', t, { walk: lt < 1.2 ? 0.8 : 0, amp: 14, armR: lt > 1.2 ? -40 : 0, armL: -150 * tip, head: -8 * tip });
  T('FR_hat', -12 * tip, 1, 1, -20 * tip, -40 * tip);
  stand('KD', 300, 1880, 1.25); kd(t, { look: [12, -4], head: 10, brow: 1, bu: 6, m: 'mO', pup: 0.7, sweat: true, L: [-90, -40, 1], R: [70, -80, -1] });
  cam(520, 1350, 1.05);
});
SH(38.36, (lt, t, d) => {   // out there: El Silbón right over you (POV from the hammock)
  setBG('sky'); $('fgH').removeAttribute('display'); CAPY = 1640;
  faceR('SB', 560, lerp(760, 860, eio(lt / d)), 2.1, 8); pSB(t, { eyeS: 1.3, head: 4 });
  RED0 = 0.25; dark(0.15); cam(540, 960, 1.0 + lt * 0.03); SHK = 1.5;
});
SH(42.12, (lt, t, d) => {   // Freddy can't touch him... not from in here
  setBG('boiler'); op('dreamT', 0.12); CAPY = 1680;
  ghostSB(true); sb(700, 1700, 0.85, true, { op: 0.45 }, t);
  const w = S(Math.max(0, t - 42.55) * 30) * Math.exp(-Math.max(0, t - 42.55) * 4) + S(Math.max(0, t - 43.3) * 30) * Math.exp(-Math.max(0, t - 43.3) * 4) * (t > 43.3);
  T('SB_body', 0, 1 + w * 0.08, 1 - w * 0.03);
  stand('FR', 330, 1700, 0.9); const sw = (a) => t < a ? lerp(-10, -165, eo((t - (a - 0.3)) / 0.3)) : lerp(-165, -40, eo((t - a) / 0.12));
  const ar = t < 43.0 ? sw(42.55) : t < 43.8 ? sw(43.3) : lerp(-40, -110, eo((t - 43.8) / 0.3));
  pose('FR', t, { armR: ar, lean: t > 43.8 ? 0 : 6, head: t > 43.8 ? 14 : 0 });
  slashFX(700, 1150, 15, 1.0, (t - 42.5) / 0.2, 0.5); slashFX(700, 1250, -10, 1.0, (t - 43.25) / 0.2, 0.5);
  cam(520, 1300, 1.05);
});
SH(44.36, (lt, t, d) => {   // not from in here (he looks at you)
  setBG('boiler'); op('dreamT', 0.12); CAPY = 1640; face('FR', 540, 820, 2.3);
  pose('FR', t, { head: lerp(12, -4, eo(lt / 0.5)) }); op('FR_eyes', 0.8 + 0.2 * S(t * 8));
  cam(540, 960, 1.0 + lt * 0.03);
});
SH(45.88, (lt, t, d) => {   // he puts his glove in your hand
  setBG('boiler'); op('dreamT', 0.12); CAPY = 1700;
  const r = eo((t - 46.3) / 0.7);
  stand('FR', 330, 1760, 1.0); pose('FR', t, { armR: lerp(-10, -62, r), dy: 50, lean: 8, head: 10 });
  stand('KD', 760, 1760, 1.1); kd(t, { L: [lerp(-90, -200, r), lerp(-40, -150, r), 1], look: [-12, 4], head: -8, brow: 1, m: 'mO', pup: 0.8 });
  const g = eo((t - 47.0) / 0.3); cam(lerp(540, 560, g), lerp(1300, 1360, g), lerp(1.0, 1.5, eio((t - 46.8) / 1.2)));
  if (g > 0) { spark(565, 1335, (t - 47.05) % 0.5, 0.5); }
});
SH(48.52, (lt, t, d) => {   // wake up
  setBG('boiler'); op('dreamT', 0.18); CAPY = 1660; face('FR', 540, 840, 2.7);
  pose('FR', t, { head: -6 }); T('FR_eyes', 0, 1 + 0.5 * eo(lt / 0.5), 1 + 0.5 * eo(lt / 0.5)); dark(0.2 * eo(lt / 0.6));
  glitch(t, clamp((t - 49.2) / 0.1)); cam(540, 900, 1.0 + lt * 0.08);
});
SH(49.8, (lt, t, d) => {   // you wake up holding Freddy
  setBG('porch'); lantern(t, 0.5); CAPY = 1680;
  const open = eo((lt - 0.05) / 0.08);
  faceR('KD', 540, 940, 2.1, 16); kd(t, { lid: 1 - open, noBlink: true, pup: 0.5, m: open > .5 ? 'mS' : 'mN', brow: 1, bu: 8, sweat: true, shiver: true }); item('IT_hamF', -420, -300, 1.6);
  op('dEyes', 0.9 * open); T('dEyes', 0, 0.8, 0.8, 0, -560); RED0 = 0.25; cam(540, 960, 1.0 + lt * 0.05);
});
SH(51.28, (lt, t, d) => {   // he comes out with you (POV: Freddy bursts up)
  setBG('sky'); $('fgH').removeAttribute('display'); CAPY = 1680;
  faceR('SB', 560, 820, 2.1, 8); pSB(t, { eyeS: 1.3, head: lerp(4, -6, eo((lt - 0.9) / 0.3)) });
  const k = eo((lt - 0.5) / 0.4); stand('FR', 540, lerp(3200, 2250, k), 1.6); pose('FR', t, { armR: -150 * k, head: -6 });
  puff('FX_smoke', 9, 540, 1800, lt - 0.7, 1.4, 1.0, 260); cam(540, 960, 1.02);
});
SH(52.16, (lt, t, d) => {   // the yard: Freddy vs El Silbón
  setBG('yard'); CAPY = 1460;
  sb(770, 1680, 0.95, true, {}, t);
  const land = eo(lt / 0.25); stand('FR', 330, 1660 - 180 * (1 - land), 0.9); pose('FR', t, { armR: -60, dy: 30 * pulse(lt, 0.25, 0.02, 0.2), lean: 4 });
  puff('FX_smoke', 9, 330, 1620, lt, 1.0, 0.9, 200); puff('FX_dust', 7, 330, 1660, lt - 0.22, 0.9, 0.7, 180);
  stampT('12:34 AM', 'THE YARD', lt, 1.6); cam(560, 1240, 1.04);
});
SH(53.8, (lt, t, d) => {   // he slashes
  setBG('yard'); CAPY = 1460; sb(770, 1680, 0.95, true, { eyeS: 1.1 }, t);
  const wind = eo(lt / 0.3), go = eo((lt - 0.3) / 0.15), x = lerp(330, 560, go);
  const ar = lt < 0.3 ? lerp(-60, -168, wind) : lerp(-168, -42, go);
  stand('FR', x, 1660, 0.9); pose('FR', t, { armR: ar, lean: lt < 0.3 ? -8 * wind : 10 * go, dy: lt < 0.3 ? 20 * wind : 0, legL: 14 * go, legR: -10 * go });
  slashFX(740, 1060, 30, 1.2, (lt - 0.35) / 0.18); spark(760, 1080, lt - 0.45, 1.2);
  cam(lerp(540, 620, go), 1240, lerp(1.04, 1.18, go));
});
SH(55.08, (lt, t, d) => {   // sparks fly
  setBG('yard'); CAPY = 1560; sb(770, 1680, 0.95, true, { eyeS: 1.1 }, t);
  stand('FR', 560, 1660, 0.9); const ph = (lt * 2.2) % 1; pose('FR', t, { armR: ph < 0.5 ? lerp(-160, -40, eo(ph / 0.2)) : lerp(-40, -160, eo((ph - 0.5) / 0.4)), lean: 8 });
  for (const [s, x, y] of [[0.15, 740, 1000], [0.6, 790, 1120], [1.05, 720, 1180]]) { spark(x, y, lt - s, 1.3); slashFX(x, y, 20 + s * 30, 0.9, (lt - s + 0.08) / 0.15, 0.8); }
  cam(720, 1080, 2.0);
});
SH(56.68, (lt, t, d) => {   // ...but El Silbón doesn't even flinch
  setBG('yard'); CAPY = 1660; dark(0.2); face('SB', 540, 820, 2.4, true); pSB(t, { eyeS: 1.15, head: lerp(0, -7, eio(lt / d)) });
  cam(540, 960, 1.0 + lt * 0.02);
});
SH(59.4, (lt, t, d) => {   // Freddy cuts the rope, the sack hits the ground
  setBG('yard'); CAPY = 1500; sb(770, 1680, 0.95, true, { eyeS: 1.1 }, t);
  const [sx, sy] = sackXY(), j = clamp((lt - 0.1) / 0.6), jy = -S(j * PI) * 260;
  stand('FR', lerp(560, 470, j), 1660 + jy, 0.9); pose('FR', t, { armR: lt < 0.45 ? lerp(-40, -170, eo(lt / 0.35)) : lerp(-170, -30, eo((lt - 0.45) / 0.12)), lean: 6, legL: 20 * S(j * PI), legR: -20 * S(j * PI) });
  slashFX(sx + 20, sy - 60, 60, 0.8, (lt - 0.5) / 0.15);
  if (t > 60.0) { op('SB_sack', 0); const k = clamp((t - 60.0) / 0.75), e = k * k; item('IT_sack', lerp(sx, 560, k), lerp(sy + 120, 1690, e), 0.55, lerp(0, 75, k), 1); }
  puff('FX_dust', 7, 560, 1690, t - 60.75, 1.1, 0.9, 220);
  cam(lerp(600, 620, lt / d), 1250, lerp(1.2, 1.3, lt / d));
});
SH(62.76, (lt, t, d) => {   // the bones spill out
  setBG('yard'); CAPY = 1460; item('IT_sack', 560, 1690, 0.55, 75, 1); bones(t, 62.85, [500, 1640]);
  cam(480, 1640, 2.6);
});
SH(64.68, (lt, t, d) => {   // big mistake
  setBG('yard'); CAPY = 1680; dark(0.35); face('SB', 540, 880, 3.0, true); pSB(t, { eyeS: 1 + 0.8 * eo(lt / 0.4), head: -4 });
  RED0 = 0.35; cam(540, 960, 1.0 + lt * 0.05);
});
SH(66.2, (lt, t, d) => {   // out here, Freddy is just a man
  setBG('yard'); CAPY = 1500; item('IT_sack', 560, 1690, 0.55, 75, 1); bones(t, 0);
  const k = eio(lt / d); stand('FR', lerp(430, 360, k), 1660, 0.9); pose('FR', t, { armR: 115, head: 8, lean: -4, walk: 0.0, dy: S(t * 22) * 2 });
  T('FR_armR', 115 + S(t * 18) * 3); cam(400, 1240, 1.45);
});
SH(69.16, (lt, t, d) => {   // one grab... and he's in the sack
  setBG('yard'); CAPY = 1460; bones(t, 0);
  sb(770, 1680, 0.95, true, { eyeS: 1.4 }, t); const r = eo((t - 69.2) / 0.55); reach(360, 1250, t < 69.85 ? r : 1 - eo((t - 69.85) / 0.4));
  const g = clamp((t - 69.8) / 0.5);
  if (t < 69.8) { stand('FR', 360, 1660, 0.9); pose('FR', t, { armR: -40, lean: -10, head: 10, dy: S(t * 22) * 2 }); }
  else if (g < 1) { const [sx, sy] = sackXY(), e = eio(g); put('FR', lerp(360, sx, e), lerp(1300, sy, e) - S(g * PI) * 200, 0.9 * (1 - 0.9 * e), false, 1, -400 * e); pose('FR', t, { armL: 70, armR: -70, legL: 30, legR: -30 }); }
  const hf = clamp((t - 69.8) / 0.5); if (t >= 69.8) { op('FR_hat', 0); item('IT_hat', lerp(360, 330, hf), lerp(820, 1660, hf * hf), 0.9, hf * 160, 1); }
  T('SB_sack', 0, 1 + 0.15 * pulse(t, 70.3, 0.04, 0.3), 1 + 0.15 * pulse(t, 70.3, 0.04, 0.3));
  cam(560, 1250, 1.04);
});
SH(70.56, (lt, t, d) => {   // in the sack (claws poke through)
  setBG('yard'); CAPY = 1560; bones(t, 0); item('IT_hat', 330, 1660, 0.9, 160, 1);
  sb(770, 1680, 0.95, true, { eyeS: 1.2 }, t); const b = Math.max(pulse(t, 70.9, 0.05, 0.3), pulse(t, 71.4, 0.05, 0.3));
  T('SB_sack', S(t * 20) * 4 * b, 1 + 0.12 * b, 1 + 0.12 * b);
  const [sx, sy] = sackXY(); if (t > 70.85 && t < 71.8) item('IT_poke', sx - 40, sy + 20, 1.1, -70, 1);
  cam(680, 1060, 1.7);
});
SH(72.2, (lt, t, d) => {   // the whistle gets louder and louder: he's leaving
  setBG('yard'); CAPY = 1440; bones(t, 0); item('IT_hat', 330, 1660, 0.9, 160, 1);
  const k = eio(lt / d), x = lerp(720, 600, k), fy = lerp(1560, 1170, k), s = lerp(0.75, 0.1, k);
  sb(x, fy, s, false, { walk: 0.7 }, t); rings(x, fy - 1000 * s, t, lerp(120, 420, k), true, 1);
  cam(lerp(560, 580, k), lerp(1300, 1200, k), lerp(1.04, 1.25, k));
});
SH(75.0, (lt, t, d) => {   // he's leaving: you exhale
  setBG('porch'); lantern(t, 0.3); CAPY = 1460;
  stand('KD', 540, 1560, 0.9); kd(t, { m: 'mH', brow: 0.3, lid: 0.3, dy: 6 * S(lt * 3), L: [-96, 18, 1], R: [96, 18, -1] });
  cam(540, 1250, 1.2 + lt * 0.05);
});
SH(76.36, (lt, t, d) => {   // Freddy saved you... just not the way he planned
  setBG('porch'); lantern(t, 0.3); CAPY = 1680;
  face('KD', 540, 760, 2.0); kd(t, { m: 'mF', brow: 1, look: [0, 10], lid: 0.2, L: [-40, 60, 1], R: [40, 60, -1] });
  item('IT_hat', 540, 760 + (310 + 60) * 2.0 - 20, 2.0, -6, 1); cam(540, 960, 1.0 + lt * 0.03);
});
SH(78.04, (lt, t, d) => {   // the empty yard
  setBG('yard'); CAPY = 1440; bones(t, 0);
  sb(600, 1166, 0.08, false, { walk: 0.6 }, t); rings(600, 1090, t, 360, true, 1);
  cam(lerp(520, 560, lt / d), 1350, 1.15);
});
SH(80.04, (lt, t, d) => {   // but wait...
  setBG('porch'); lantern(t, 0.5); CAPY = 1640; face('KD', 540, 820, 2.3);
  const k = eo((lt - 0.5) / 0.15); kd(t, { m: k > .5 ? 'mO' : 'mN', brow: 0.5 + 0.5 * k, bu: 6 * k, look: [-12 * k, 0], pup: 1 - 0.4 * k, noBlink: true });
  cam(540, 960, 1.0 + lt * 0.06);
});
SH(81.12, (lt, t, d) => {   // ...the whistle just went quiet again
  setBG('porch'); lantern(t, 0.7); CAPY = 1680; dark(0.35);
  stand('KD', 540, 1820, 1.25); kd(t, { m: 'mW', brow: 1, bu: 8, pup: 0.45, sweat: true, noBlink: true, shiver: true });
  const e = eo((t - 81.6) / 0.6); op('dEyes', e); T('dEyes', 0, 1.25 + 0.4 * eo((t - 82.4) / 0.2), 1.25 + 0.4 * eo((t - 82.4) / 0.2), 0, -300);
  RED0 = 0.2; cam(540, 1100, 1.05 + lt * 0.04);
});
SH(83.35, (lt, t, d) => {   // end card
  setBG('porch'); lantern(t, 0.85); dark(0.62); CAPY = 1680;
  op('dEyes', 1); T('dEyes', 0, 1.3, 1.3, 0, -120);
  const k = back(lt / 0.3); op('endq', clamp(lt / 0.08)); T('endq', 0, k, k);
  if (t > 85.4) tagS('COMMENT A NAME', t - 85.4, '#d01a1a', 70);
});
