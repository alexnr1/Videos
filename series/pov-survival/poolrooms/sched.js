// Poolrooms sound design (narration mixed later by mix.sh)
function lgWhistle(T, v = 1, d = 0.55) {   // the Lifeguard's pea whistle: shrill trill with a fast warble
  const o = AC.createOscillator(), o2 = AC.createOscillator(), g = AC.createGain(), f = AC.createBiquadFilter(), l = AC.createOscillator(), lg = AC.createGain();
  o.type = 'triangle'; o2.type = 'sine'; o.frequency.value = 2950; o2.frequency.value = 3010; f.type = 'bandpass'; f.frequency.value = 3000; f.Q.value = 2;
  l.type = 'square'; l.frequency.value = 34; lg.gain.value = 140; l.connect(lg); lg.connect(o.frequency); lg.connect(o2.frequency);
  g.gain.setValueAtTime(0.0001, T); g.gain.linearRampToValueAtTime(0.09 * v, T + 0.02); g.gain.setValueAtTime(0.09 * v, T + d - 0.06); g.gain.linearRampToValueAtTime(0.0001, T + d);
  o.connect(f); o2.connect(f); f.connect(g); g.connect(bus); for (const x of [o, o2, l]) { x.start(T); x.stop(T + d + 0.05); }
  noise(T, d, { type: 'bandpass', f: 3200, q: 3, gain: 0.06 * v, a: 0.01 });
  for (const [dl, k] of [[0.19, 0.3], [0.41, 0.14], [0.7, 0.06]]) noise(T + dl, d, { type: 'bandpass', f: 2900, q: 5, gain: 0.05 * v * k, a: 0.02 });   // tiled-room echo
}
function slosh(T, v = 1) { noise(T, 0.45, { type: 'lowpass', f: 1100, f2: 350, gain: 0.16 * v, a: 0.06 }); noise(T + 0.05, 0.2, { type: 'bandpass', f: 2200, q: 1, gain: 0.04 * v }); }
function wadeL(T0, a, b, rate = 0.75, v = 1) { for (let t = a; t < b; t += rate) slosh(T0 + t, v * (0.8 + 0.4 * Math.random())); }
function slap(T, v = 1) {   // wet running step in a tiled hall, with echo
  for (const [dl, k] of [[0, 1], [0.16, 0.3], [0.34, 0.12]]) { tone(T + dl, 110, 0.07, { f2: 60, gain: 0.25 * v * k }); noise(T + dl, 0.07, { type: 'bandpass', f: 1600, q: 0.8, gain: 0.22 * v * k }); }
}
function runL(T0, a, b, rate = 0.3, v = 1) { for (let t = a; t < b; t += rate) slap(T0 + t, v); }
function under(T0, a, b, v = 1) { for (let t = a; t < b - 0.1; t += 1.5) { noise(T0 + t, 2.0, { type: 'lowpass', f: 260, gain: 0.32 * v, a: 0.6 }); tone(T0 + t, 46, 2.0, { gain: 0.05 * v, a: 0.6 }); } bubblesS(T0, a, b, 0.7 * v); }
function plunge(T, v = 1) { splash(T, v); noise(T + 0.15, 1.4, { type: 'lowpass', f: 600, f2: 180, gain: 0.35 * v, a: 0.05 }); for (let i = 0; i < 8; i++) tone(T + 0.2 + i * 0.07 + Math.random() * 0.05, 500 + Math.random() * 700, 0.06, { f2: 1200, gain: 0.04 * v }); }
function surface(T, v = 1) { noise(T, 0.6, { type: 'bandpass', f: 1400, f2: 2600, q: 0.6, gain: 0.3 * v, a: 0.02 }); SFX.gasp(T + 0.1); }
function clunk(T, v = 1) { tone(T, 70, 0.3, { f2: 45, gain: 0.4 * v }); noise(T, 0.12, { type: 'bandpass', f: 1200, q: 1, gain: 0.25 * v }); tone(T + 0.02, 120, 0.4, { type: 'sawtooth', f2: 60, gain: 0.02 * v, lp: 400 }); }
function buzz(T, d = 0.5, v = 1) { for (let t = 0; t < d; t += 0.06) tone(T + t, 120, 0.04, { type: 'sawtooth', gain: 0.03 * v * Math.random(), lp: 2400 }); }
function poolAmb(T0, a, b, v = 1) { hum(T0, a, b, 1.1 * v); lap(T0, a, b, 0.9 * v); for (let t = a + 0.5; t < b; t += 1.3 + Math.random() * 1.6) drip(T0 + t, 0.7 * v); }
function wet(T, v = 1) { noise(T, 0.35, { type: 'lowpass', f: 900, gain: 0.25 * v, a: 0.01 }); tone(T, 60, 0.3, { f2: 40, gain: 0.3 * v }); }
function lgScream(T, v = 1) { SFX.hit(T); SFX.stinger(T); lgWhistle(T - 0.05, 1.3 * v, 0.9); tone(T, 180, 0.9, { type: 'sawtooth', f2: 90, gain: 0.08 * v, lp: 1400 }); noise(T, 0.7, { type: 'lowpass', f: 700, gain: 0.45 * v }); }
function winS(T) { SFX.ding(T); tone(T + 0.1, 784, 0.25, { type: 'triangle', gain: 0.08 }); tone(T + 0.22, 1046, 0.4, { type: 'triangle', gain: 0.08 }); }
function tickC(T, v = 1) { tone(T, 2200, 0.05, { type: 'square', gain: 0.07 * v }); tone(T, 1100, 0.08, { gain: 0.06 * v }); }

function scheduleSound(T0) {
  if (!AC) return; bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t >= 0 && t < END) fn(T0 + t, ...a); };
  const tb = s => B[s].t0, wd = (s, k) => B[s].w[k];
  // hook: whistle blast + boom on the push-in
  at(0.02, SFX.boom); at(0.02, lgWhistle, 1.2, 0.8); at(0.3, SFX.stinger); drone(T0, 0, tb('SURF'), 37, 1.0);
  // Hall A
  under(T0, 1.9, wd('WAKE', 'woke') - 0.1, 1); at(wd('WAKE', 'woke') - 0.15, surface, 1); poolAmb(T0, wd('WAKE', 'woke'), tb('TWO'), 1);
  at(wd('WAKE', 'endless') - 0.3, slosh, 0.6); at(wd('WAKE', 'back') + 0.2, SFX.whoosh, 0.4);
  for (const k of ['one', 'two', 'three']) at(wd('RULES', k), SFX.thud); at(wd('RULES', 'remember'), SFX.stinger);
  at(wd('HALL', 'then') + 0.6, splash, 0.9); at(wd('HALL', 'splashes'), SFX.stinger); heart(T0, wd('HALL', 'splashes'), tb('R1R'), 80, 130, 0.5, 0.9);
  // countdowns + choice pops
  for (const n of ['1', '2', '3', '4']) { const c = tb('CD' + n); for (let i = 0; i < 3; i++) at(c + i * 1.1, tickC); at(c + 3.3, SFX.boom); }
  for (const [s, ks] of [['OPT1', ['run', 'swim', 'wade']], ['OPT2', ['follow', 'take', 'dive']], ['OPT3', ['run', 'hide', 'jump']], ['OPT4', ['climb', 'swim', 'run']]]) { at(tb(s), SFX.whoosh, 0.4); ks.forEach(k => at(wd(s, k) - 0.1, SFX.pop)); }
  for (const s in DEATH) { at(DEATH[s], lgScream); at(DEATH[s] + 0.1, SFX.boom); }
  WINS.forEach(x => at(x + 0.25, winS));
  // R1
  runL(T0, tb('R1R') + 0.2, DEATH.R1R - 0.1, 0.28, 1.1); at(wd('R1R', 'heard') - 0.2, lgWhistle, 0.5, 0.4);
  at(tb('R1T') + 0.2, plunge, 0.9); under(T0, tb('R1T') + 0.4, tb('R1W'), 0.9); at(DEATH.R1T - 0.1, wet, 1.2);
  wadeL(T0, tb('R1W') + 0.2, tb('TWO') - 0.6, 0.8, 0.9); at(wd('R1W', 'door') - 0.2, SFX.shimmer, 1.2);
  // Room B
  poolAmb(T0, tb('TWO'), tb('HALLC'), 0.9); at(wd('TWO', 'lifeguard') - 0.1, SFX.stinger); at(tb('M1') - 0.3, lgWhistle, 0.25, 0.3);
  at(wd('R2L', 'reflection') - 0.4, SFX.stinger); at(tb('R2D') + 0.3, plunge, 0.9); under(T0, tb('R2D') + 0.5, tb('R2R'), 1);
  for (let t = tb('R2R') + 0.3; t < tb('HALLC') - 0.4; t += 0.55) at(t, SFX.step);
  // Hall C: lights die one by one
  poolAmb(T0, tb('HALLC'), tb('LADDER'), 0.8); for (let i = 0; i < 6; i++) { const t = wd('HALLC', 'lights') + i * 0.75; at(t, clunk, 0.8); at(t - 0.25, buzz, 0.25, 0.7); }
  for (let t = wd('HALLC', 'walking') - 0.2; t < tb('OPT3') + 3; t += 0.9) at(t, slap, 0.45); heart(T0, wd('HALLC', 'something'), tb('R3R'), 90, 140, 0.5, 0.9);
  runL(T0, tb('R3R') + 0.1, DEATH.R3R - 0.1, 0.28, 1.1);
  for (let t = tb('R3H') + 0.4; t < DEATH.R3H; t += 0.6) at(t, slap, 0.6);
  at(wd('R3J', 'jump') + 0.2, plunge, 1.1); under(T0, wd('R3J', 'jump') + 0.4, tb('LADDER') - 0.3, 1); at(wd('R3J', 'stops') - 0.2, slap, 0.5); at(wd('R3J', 'light') + 0.2, SFX.shimmer, 1.0);
  // Room D
  at(tb('LADDER') - 0.3, surface, 0.8); poolAmb(T0, tb('LADDER'), tb('SURF'), 0.8); at(wd('LADDER', 'daylight'), SFX.shimmer, 1.2); at(tb('M2') - 0.2, lgWhistle, 0.2, 0.3);
  at(wd('BOTTOM', 'light'), SFX.shimmer, 1.0);
  runL(T0, tb('R4B') + 0.1, DEATH.R4B - 0.1, 0.28, 1.0);
  for (let t = tb('R4L') + 0.2; t < wd('R4L', 'he'); t += 0.9) at(t, slosh, 0.7); at(wd('R4L', 'reflection') - 0.1, SFX.stinger); heart(T0, wd('R4L', 'reflection'), DEATH.R4L, 110, 170, 0.6, 1.0);
  at(tb('R4S') + 0.2, plunge, 1.0); under(T0, tb('R4S') + 0.4, tb('SURF'), 1); at(wd('R4S', 'light'), SFX.shimmer, 1.5);
  // Room E: morning
  at(tb('SURF') + 0.1, surface, 1.2); lap(T0, tb('SURF'), END, 0.7); for (let i = 0; i < 6; i++) at(tb('SURF') + 1.4 + i * 0.8, SFX.tweet);
  at(wd('SURF', 'morning'), SFX.fanfare); drone(T0, tb('LOOKW') - 0.3, END, 34, 1.4); at(wd('LOOKW', 'water') + 0.1, SFX.stinger); at(wd('LOOKW', 'water') + 0.15, lgWhistle, 0.35, 0.5);
  for (let i = 0; i < 5; i++) at(tb('CTA') + 0.12 + i * 0.08, SFX.tip, 700 + i * 90);
}
