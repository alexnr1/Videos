// ---------------------------------------------------------------- Michael Myers vs Black Shuck: helpers
const BGS = ['nave', 'altar', 'town', 'doorScorch'];
function setBG(n) { $('bg_' + n).removeAttribute('display'); }
const dep = y => 1 + (y - 1120) / 250;                       // nave perspective: scale factor at floor y
function stampT(tm, place, lt, d = 3) { $('stT').textContent = tm; $('stP').textContent = place; op('stamp', clamp(lt / 0.15) * clamp((d - lt) / 0.2)); T('stamp', 0, 1, 1, -40 * (1 - eo(lt / 0.25)), 0); }
function you(x, y, lt, d) { const k = back(lt / 0.3); op('you', clamp(lt / 0.08) * clamp((d - lt) / 0.15)); $('you').setAttribute('transform', `translate(${x} ${y + S(lt * 6) * 8}) scale(${k})`); }
function tagS(text, lt, col, size = 66) { $('tagT').setAttribute('font-size', size); tag(text, lt, col); }
function rule(n, text, lt, col, size) { chip('RULE ' + n, lt, '#d01a1a'); tagS(text, Math.max(0, lt - 0.25), col, size); if (lt < 0.25) op('tag', 0); }
function spark(x, y, lt, s = 1) { if (lt < 0 || lt > 0.45) return; item('FX_spark', x, y, s, lt * 90, 1 - lt / 0.45); for (let i = 0; i < 14; i++) $('FX_s' + i).setAttribute('transform', `scale(${(0.2 + 1.3 * eo(lt / 0.3)) * (0.7 + (i % 4) * 0.15)})`); }
function puff(id, n, x, y, lt, s = 1, dur = 0.9, spread = 160) {
  if (lt < 0 || lt > dur) return; item(id, x, y, s, 0, clamp((dur - lt) / (dur * 0.6)));
  const pre = id === 'FX_dust' ? 'FX_d' : 'FX_m';
  for (let i = 0; i < n; i++) { const an = i / n * 2 * PI + 0.4, r = spread * eo(lt / dur) * (0.6 + 0.4 * (i % 3) / 2); $(pre + i).setAttribute('transform', `translate(${Math.cos(an) * r} ${Math.sin(an) * r * 0.45 - lt * 60}) scale(${0.5 + eo(lt / dur)})`); }
}
// Black Shuck: origin at the feet, faces left; head at about (-300, -300)
function pSH(t, o = {}) {
  const w = o.walk || 0, ph = t * 2 * PI * w, A = w ? (o.amp ?? 22) : 0, br = S(t * 2 * PI * 0.5);
  T('SH_body', o.lean || 0, 1, 1 + br * 0.015, 0, -br * 3 - (w ? Math.abs(S(ph)) * 10 : 0) + (o.dy || 0));
  T('SH_legFN', S(ph) * A + (o.fl || 0)); T('SH_legBF', S(ph) * A + (o.bl || 0)); T('SH_legFF', -S(ph) * A + (o.fl || 0)); T('SH_legBN', -S(ph) * A + (o.bl || 0));
  T('SH_tail', S(t * 1.6) * 7 + (o.tail || 0));
  let g = 0; for (const s of o.growls || []) g = Math.max(g, pulse(t, s, 0.05, 0.35));
  T('SH_head', (o.head || 0) + S(t * 1.2) * 2 + noise1(t, 4) * g * 3, 1, 1, o.hx || 0, o.hy || 0); T('SH_jaw', -(o.jaw || 0) - g * 18);
  op('SH_eyes', (o.eyes ?? 1) * (0.8 + 0.2 * S(t * 6))); T('SH_eyes', 0, o.eyeS || 1, o.eyeS || 1);
  op('SH_smoke', o.smoke ?? 0.8);
}
const shuck = (x, fy, s, flip = false, o = {}, t = 0, opac = 1) => { put('SH', x, fy, s, flip, opac, o.rot || 0); pSH(t, o); };
const myers = (x, fy, s, flip = false, o = {}, t = 0, opac = 1) => { stand('MY', x, fy, s, flip, opac); pose('MY', t, { brf: 0.25, amp: o.walk ? 14 : 0, bob: 6, ...o }); };
function doors(t, k) {   // 0 closed .. 1 wide open (leaves swing in toward us)
  item('IT_out', 0, 0, 1, 0, 1); op('IT_outL', LF * 0.9);
  const sx = lerp(1, 0.12, k); item('IT_doorL', 0, 0, 1); item('IT_doorR', 0, 0, 1); T('IT_doorL', 0, sx, 1 + 0.05 * k); T('IT_doorR', 0, sx, 1 + 0.05 * k);
}
function rain(v, t, sp = 1500) { op('rain', v); const y = (t * sp) % 1920; $('rain0').setAttribute('y', y.toFixed(0)); $('rain1').setAttribute('y', (y - 1920).toFixed(0)); }
function bolt(x, y, s, lt) { if (lt < 0 || lt > 0.35) return; item('FX_bolt', x, y, s, 0, lt < 0.08 ? 1 : clamp((0.35 - lt) / 0.27)); }
// lightning: global window glow + sky flash
const LIGHTS = [10.2, 12.95, 22.0, 25.6, 30.5, 34.6, 36.5, 44.9, 53.2, 67.5, 68.0, 77.6];
let LF = 0;
const KAR = $('KD_armR'), KAR_N = KAR.nextSibling;
function lightning(t) { KAR.parentNode.insertBefore(KAR, KAR_N); LF = 0; for (const s of LIGHTS) LF = Math.max(LF, pulse(t, s, 0.02, 0.18) + 0.5 * pulse(t, s + 0.16, 0.02, 0.12)); LF = clamp(LF); op('winL', LF * 0.35); op('lflash', LF * 0.28); }
// ---------------------------------------------------------------- HUD: survival + storm meter
const SURV = [[21.5, 50], [33.9, 40], [36.5, 30], [39.3, 15], [42.4, 20], [47.6, 55], [52.4, 45], [56.2, 70], [62.6, 25], [64.1, 80], [67.5, 90], [75.9, 60], [77.6, 10]];
const STORM = [[21.5, 3], [33.9, 4], [36.5, 5], [52.4, 4], [67.5, 5], [71.4, 2], [75.9, 3], [77.6, 5]];
function key(K, t, d) { let v = K[0][1], p = K[0][1], kt = K[0][0]; for (const [a, b] of K) if (t >= a) { p = v; v = b; kt = a; } return [lerp(p, v, eo((t - kt) / d)), kt]; }
function hudState(t) {
  const on = clamp((t - 21.5) / 0.3) * clamp((79.4 - t) / 0.3); op('hud', on); if (on <= 0) return;
  const [p, kt] = key(SURV, t, 0.5), col = p >= 60 ? '#3ae07a' : p >= 30 ? '#ffc23a' : '#ff3a3a';
  $('hudPT').textContent = Math.round(p) + '%'; $('hudPT').setAttribute('fill', col); $('hudBar').setAttribute('width', (4 + 1.78 * p).toFixed(1)); $('hudBar').setAttribute('fill', col);
  const pu = pulse(t, kt + 0.05, 0.03, 0.3); T('hudP', 0, 1 + pu * 0.35, 1 + pu * 0.35);
  const [w, wt] = key(STORM, t, 0.3);
  for (let i = 0; i < 5; i++) $('wb' + i).setAttribute('fill', i < Math.round(w) ? (w >= 4 ? '#9ab8ff' : '#e8d8a0') : '#2a2a30');
  $('hudWT').textContent = w >= 4 ? 'STORM' : w >= 2.5 ? 'RAIN' : 'CALM'; $('hudWT').setAttribute('fill', w >= 4 ? '#9ab8ff' : '#fff');
  const pw = pulse(t, wt + 0.05, 0.03, 0.3); T('hudW', 0, 1 + pw * 0.3, 1 + pw * 0.3);
}

// ---------------------------------------------------------------- shots
const SHOTS = [];
const SH = (t0, fn) => SHOTS.push([t0, fn]);
REDS.push(16.96, 40.1, 62.96, 78.3);
FLASHES.push(9.3, 36.5, 37.94, 62.96, 64.2, 67.5);
SHAKES.push([9.3, 12], [36.5, 16], [37.94, 18], [42.66, 6], [62.96, 24], [64.2, 26], [67.5, 18], [69.3, 10], [71.0, 8], [78.3, 10]);

SH(0, (lt, t, d) => { dark(1); });
SH(9.25, (lt, t, d) => {   // THREE RULES over the dark nave
  setBG('nave'); doors(t, 0); dark(0.5); CAPY = 5000; rain(0, t);
  const k = back(lt / 0.3); op('title', clamp(lt / 0.08)); T('title', 0, k, k); cam(540, 1000, 1.1 + lt * 0.04);
});
SH(10.9, (lt, t, d) => {   // rule 1: only with a storm
  setBG('town'); rain(0.8, t); CAPY = 1680; bolt(300, 0, 1.1, t - 12.95); bolt(820, 40, 0.8, t - 10.2);
  shuck(lerp(900, 640, lt / d), 1580, 0.66, false, { walk: 0.8, smoke: 0.9, growls: [12.4] }, t);
  rule(1, 'ONLY IN A STORM', lt, '#2a4ad0'); cam(lerp(600, 640, lt / d), lerp(1150, 1100, eio(lt / d)), lerp(1.05, 1.2, eio(lt / d)));
});
SH(13.9, (lt, t, d) => {   // rule 2: his red eyes
  setBG('altar'); dark(0.55); CAPY = 1700; rain(0, t);
  put('SH', 1040, 1500, 1.9); pSH(t, { eyeS: 1 + 0.6 * eo((t - 15.4) / 0.5), growls: [16.3], jaw: 6 });
  rule(2, "DON'T LOOK IN HIS EYES", lt, '#d01a1a', 62); RED0 = 0.3 * eo((t - 15.4) / 0.6); cam(lerp(500, 430, eio(lt / d)), lerp(950, 920, lt / d), lerp(1.0, 1.25, eio(lt / d)));
});
SH(17.75, (lt, t, d) => {   // rule 3: Myers never runs
  setBG('nave'); doors(t, 0); dark(0.2); CAPY = 1700;
  const y = lerp(1300, 1520, lt / d); myers(lerp(560, 540, lt / d), y, 0.21 * dep(y), false, { walk: 0.55, armR: 8, head: -3 }, t);
  rule(3, 'MYERS NEVER RUNS', lt, '#3a3a4a'); cam(540, lerp(1150, 1200, lt / d), lerp(1.1, 1.3, eio(lt / d)));
});
SH(21.3, (lt, t, d) => {   // August 1577, Bungay, England
  setBG('town'); rain(0.8, t); CAPY = 1640; bolt(220, 0, 1.0, t - 22.0); bolt(900, 0, 1.2, t - 25.6);
  stampT('AUGUST 1577', 'BUNGAY, ENGLAND', lt - 0.6, 4.4); cam(lerp(540, 700, eio(lt / d)), lerp(1000, 950, eio(lt / d)), lerp(1.0, 1.35, eio(lt / d)));
});
SH(26.2, (lt, t, d) => {   // the legend: a huge black dog burst into the church during a storm
  setBG('town'); rain(0.85, t); CAPY = 1640; bolt(400, 0, 1.2, t - 30.5);
  const k = clamp((t - 27.4) / 2.6), x = lerp(-80, 740, eio(k)), fy = lerp(1720, 1365, eio(k)), s = lerp(0.95, 0.2, eio(k));
  if (t > 27.2 && t < 30.3) shuck(x, fy, s, true, { walk: 1.6, amp: 30, smoke: 1 }, t, clamp((30.3 - t) / 0.2));
  cam(lerp(560, 700, eio(lt / d)), 1180, lerp(1.0, 1.3, eio(lt / d)));
});
SH(31.4, (lt, t, d) => {   // tonight... you're in that church
  setBG('nave'); doors(t, 0); CAPY = 1460;
  stand('KD', 600, 1880, 1.05); kd(t, { look: [0, -6], head: -4, brow: 0.6, m: 'mN', L: [-96, 18, 1], R: [96, 18, -1] });
  you(600, 1080, lt - 0.3, 2.3); cam(560, lerp(1250, 1300, lt / d), lerp(1.0, 1.1, eio(lt / d)));
});
SH(33.9, (lt, t, d) => {   // and the storm just started
  setBG('altar'); CAPY = 1680; const fl = clamp((t - 34.6) / 0.1);
  face('KD', 540, 820, 2.2); kd(t, { look: [fl ? 8 : 0, fl ? -10 : -4], head: fl ? 6 : 0, brow: 0.4 + 0.6 * fl, bu: 6 * fl, m: fl ? 'mO' : 'mN', pup: 1 - 0.3 * fl, noBlink: fl > 0 });
  cam(540, 960, 1.0 + lt * 0.03);
});
SH(36.45, (lt, t, d) => {   // Thunder.
  setBG('altar'); CAPY = 1680; face('KD', 540, 820, 2.4); kd(t, { m: 'mS', brow: 1, bu: 8, pup: 0.55, sweat: true, shiver: true, L: [-70, -160, 1], R: [70, -160, -1], noBlink: true });
  cam(540, 960, punch(lt, d));
});
SH(37.55, (lt, t, d) => {   // the doors slam open
  setBG('nave'); CAPY = 1460; const k = eo((t - 37.94) / 0.22); doors(t, k); rain(0.25 * k, t, 2200);
  puff('FX_dust', 7, 540, 1110, t - 38.0, 0.6, 0.8, 200); cam(540, lerp(1000, 980, lt / d), lerp(1.7, 1.55, eio(lt / d)));
});
SH(38.85, (lt, t, d) => {   // two red eyes... in the dark
  setBG('nave'); CAPY = 1480; doors(t, 1); rain(0.2, t, 2200); dark(0.25);
  const e = eo((t - 39.7) / 0.5); shuck(600, 1118, 0.42, false, { eyes: e, eyeS: 1.2, smoke: 0.9, head: 4 }, t, 0.1 + 0.25 * LF); item('IT_eyes', 540, 1000, 0.8 + 0.06 * S(t * 3), 0, e * (0.85 + 0.15 * S(t * 7)));
  RED0 = 0.15 * e; cam(540, lerp(980, 990, lt / d), lerp(1.6, 2.6, eio(lt / d)));
});
SH(42.4, (lt, t, d) => {   // don't look. don't look at them.
  setBG('altar'); CAPY = 1680; dark(0.2); const c = eo((t - 42.7) / 0.25);
  face('KD', 540, 820, 2.3); { const ar = $('KD_armR'); ar.parentNode.appendChild(ar); } kd(t, { lid: c, noBlink: true, m: c > .5 ? 'mW' : 'mS', brow: 1, bu: 8, sweat: true, shiver: true, L: [lerp(-70, -40, c), lerp(-120, -300, c), 1], R: [lerp(70, 40, c), lerp(-120, -300, c), -1] });
  RED0 = 0.18; cam(540, 960, 1.0 + lt * 0.05);
});
SH(44.95, (lt, t, d) => {   // then, slow footsteps (the dog creeps in; something walks behind)
  setBG('nave'); CAPY = 1480; doors(t, 1); rain(0.2, t, 2200); dark(0.15);
  const y = lerp(1150, 1260, lt / d); shuck(lerp(610, 640, lt / d), y, 0.42 * dep(y), false, { walk: 0.35, amp: 14, growls: [45.6], eyeS: 1.1 }, t);
  cam(560, lerp(1120, 1150, lt / d), lerp(1.4, 1.5, lt / d));
});
SH(47.55, (lt, t, d) => {   // Michael Myers walks in... and stands between you and the dog
  setBG('nave'); CAPY = 1500; doors(t, 1); rain(0.15, t, 2200);
  shuck(640, 1260, 0.42 * dep(1260), false, { growls: [50.3], jaw: 4, eyeS: 1.1 }, t);
  const w = eio((t - 47.7) / 2.0), mx = lerp(1250, 600, w), my = 1560; myers(mx, my, 0.21 * dep(my), true, { walk: w < 1 ? 0.55 : 0, armR: 10, head: lerp(0, -6, w) }, t);
  stand('KD', 330, 1960, 1.05); kd(t, { lid: 1, noBlink: true, m: 'mW', brow: 1, bu: 8, shiver: true, L: [-40, -300, 1], R: [40, -300, -1] });
  cam(lerp(620, 560, eio(lt / d)), 1330, lerp(1.05, 1.15, eio(lt / d)));
});
SH(52.35, (lt, t, d) => {   // Black Shuck stares straight into his eyes
  setBG('altar'); CAPY = 1700; dark(0.4); put('SH', 1060, 1520, 2.0); pSH(t, { eyeS: 1 + 0.9 * eo((t - 53.6) / 1.2), growls: [53.4], jaw: 4 });
  RED0 = 0.25; cam(lerp(430, 380, lt / d), 900, lerp(1.15, 1.45, eio(lt / d)));
});
SH(55.7, (lt, t, d) => {   // ...but there's nothing there. Just a mask.
  setBG('nave'); CAPY = 1700; doors(t, 1); dark(0.25); face('MY', 540, 820, 2.5); pose('MY', t, { head: -2, armR: 10 });
  cam(540, 960, 1.0 + lt * 0.03);
});
SH(58.45, (lt, t, d) => {   // two black holes
  setBG('nave'); CAPY = 1700; doors(t, 1); dark(0.35); face('MY', 540, 900, 2.5); pose('MY', t, { head: -2 });
  cam(540, lerp(900, 860, eio(lt / 0.6)), lerp(1.6, 2.6, eio(lt / 0.6)));
});
SH(60.3, (lt, t, d) => {   // he can't catch Myers' eyes (side by side)
  setBG('altar'); CAPY = 1700; dark(0.2);
  myers(300, 1720, 0.9, false, { armR: 15, head: 0 }, t);
  shuck(1010, 1720, 1.0, false, { head: 8 * S(t * 3), eyeS: 1.1 + 0.2 * S(t * 9), growls: [61.0, 61.8], jaw: 6 }, t);
  cam(560, 1250, 1.0 + lt * 0.03);
});
SH(62.5, (lt, t, d) => {   // so he lunges
  setBG('altar'); CAPY = 1700; const j = eio((t - 62.7) / 0.35);
  myers(300, 1720, 0.9, false, { armR: lerp(15, -60, j), lean: -4 * j }, t);
  shuck(lerp(1010, 640, j), 1720 - S(clamp((t - 62.7) / 0.5) * PI) * 260, 1.0, false, { jaw: 30 * j, fl: -30 * j, bl: 30 * j, rot: -10 * j, eyeS: 1.4 }, t);
  cam(lerp(560, 520, j), 1250, lerp(1.0, 1.15, j));
});
SH(64.05, (lt, t, d) => {   // Myers doesn't run (the impact: he doesn't move)
  setBG('altar'); CAPY = 1700; const b = eo(lt / 0.35);
  myers(300, 1720, 0.9, false, { armR: lerp(-60, -150, eo(lt / 0.2)), lean: 3 * S(lt * 20) * Math.exp(-lt * 5) }, t);
  shuck(lerp(640, 980, b), 1720, 1.0, false, { rot: lerp(-10, 12, b), jaw: lerp(30, 4, b), growls: [64.3], eyeS: 1.2 }, t);
  spark(560, 1260, lt - 0.12, 1.4); cam(520, 1250, punch(lt, d, 1.1, 1.12));
});
SH(65.85, (lt, t, d) => {   // he never runs (the head tilt)
  setBG('altar'); CAPY = 1700; dark(0.3); face('MY', 540, 820, 2.3); pose('MY', t, { head: lerp(0, -16, eio((t - 66.2) / 0.9)) });
  cam(540, 960, 1.0 + lt * 0.04);
});
SH(67.45, (lt, t, d) => {   // LIGHTNING: the dog recoils
  setBG('altar'); CAPY = 1700; myers(300, 1720, 0.9, false, { armR: -40 }, t);
  shuck(lerp(980, 1060, eo(lt / 0.4)), 1720, 1.0, false, { rot: 10, jaw: 24, eyes: 0.6, growls: [67.6] }, t);
  cam(560, 1250, punch(lt, d, 1.0, 1.05));
});
SH(68.75, (lt, t, d) => {   // the dog crashes out through the door
  setBG('nave'); CAPY = 1480; rain(0.2, t, 2200); const k = eio(lt / 1.8), y = lerp(1500, 1125, k);
  const shut = eo((t - 71.0) / 0.2); doors(t, 1 - shut);
  if (t < 70.9) shuck(lerp(500, 560, k), y, 0.42 * dep(y), true, { walk: 1.6, amp: 30, smoke: 1 }, t, clamp((70.9 - t) / 0.2));
  else op('SH', 0);
  myers(860, 1780, 0.21 * dep(1780), true, { armR: -30 }, t);
  puff('FX_smoke', 9, 560, 1100, t - 70.6, 0.7, 0.9, 200); cam(lerp(560, 540, k), lerp(1300, 1100, k), lerp(1.0, 1.4, k));
});
SH(71.35, (lt, t, d) => {   // the scorch marks still on a church door in Blythburgh today
  setBG('doorScorch'); CAPY = 1760; stampT('TODAY', 'BLYTHBURGH, ENGLAND', lt - 2.4, 1.9);
  cam(lerp(470, 520, eio(lt / d)), lerp(1050, 1150, eio(lt / d)), lerp(1.6, 1.15, eio(lt / d)));
});
SH(75.85, (lt, t, d) => {   // Myers turns to you
  setBG('altar'); CAPY = 1700; const tr = eio((t - 76.3) / 0.8);
  myers(540, 1760, 0.95, tr < 0.5, { head: lerp(0, -6, tr), armR: 8 }, t);
  stand('KD', 860, 2050, 1.1); kd(t, { look: [-12, -8], head: -6, brow: 1, bu: 6, m: 'mO', pup: 0.7, sweat: true, L: [-96, 18, 1], R: [96, 18, -1] });
  cam(600, lerp(1250, 1200, lt / d), lerp(1.0, 1.08, lt / d));
});
SH(77.5, (lt, t, d) => {   // don't look at his eyes either
  setBG('altar'); CAPY = 1700; dark(0.35); face('MY', 540, 860, 2.6); pose('MY', t, { head: lerp(-4, -14, eio(lt / 1.2)) });
  RED0 = 0.25; cam(540, lerp(900, 880, eio(lt / 1.0)), lerp(1.4, 2.2, eio(lt / 1.4)));
});
SH(79.45, (lt, t, d) => {   // end card
  setBG('nave'); doors(t, 0); dark(0.62); CAPY = 1680;
  const k = back(lt / 0.3); op('endq', clamp(lt / 0.08)); T('endq', 0, k, k);
  if (t > 81.5) tagS('COMMENT A NAME', t - 81.5, '#d01a1a', 70);
  cam(540, 1000, 1.05 + lt * 0.02);
});
