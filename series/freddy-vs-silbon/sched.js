// sound design (narration is mixed in later by mix.sh)
const SCALE = [[1046.5, 0, .17], [1174.7, .19, .17], [1318.5, .38, .17], [1396.9, .57, .17], [1568, .76, .17], [1760, .95, .17], [1975.5, 1.14, .45]];
function loudW(T) { whistleE(T, SCALE, 1.1, 9000); }
function quietW(T) { whistle(T, SCALE.map(([f, s, d]) => [f * 0.5, s * 1.25, d * 1.3]), 0.32, 1800); }
function bark(T, v = 1) { for (const o of [0, 0.11]) { tone(T + o, 520, 0.13, { type: 'sawtooth', f2: 260, gain: 0.22 * v, lp: 1800 }); noise(T + o, 0.12, { type: 'bandpass', f: 900, q: 1.2, gain: 0.35 * v }); } }
function ringP(T0, a, b) { for (let t = a; t < b - 0.8; t += 2.0) for (let i = 0; i < 12; i++) tone(T0 + t + i * 0.07, i % 2 ? 1320 : 1660, 0.06, { type: 'square', gain: 0.035, lp: 3500 }); }
function saw(T, d, v = 1, rev = 0) {
  const o = AC.createOscillator(), g = AC.createGain(), f = AC.createBiquadFilter(), l = AC.createOscillator(), lg = AC.createGain();
  o.type = 'sawtooth'; f.type = 'lowpass'; f.frequency.value = rev ? 2600 : 900; o.frequency.setValueAtTime(rev ? 70 : 48, T);
  if (rev) { o.frequency.linearRampToValueAtTime(150, T + 0.5); o.frequency.setValueAtTime(150, T + d - 0.3); }
  l.frequency.value = rev ? 23 : 11; lg.gain.value = rev ? 14 : 6; l.connect(lg); lg.connect(o.frequency);
  g.gain.setValueAtTime(0.0001, T); g.gain.linearRampToValueAtTime(0.09 * v, T + 0.08); g.gain.setValueAtTime(0.09 * v, T + d - 0.08); g.gain.linearRampToValueAtTime(0.0001, T + d);
  o.connect(f); f.connect(g); g.connect(bus); o.start(T); l.start(T); o.stop(T + d + 0.05); l.stop(T + d + 0.05);
  if (rev) for (let t = 0; t < d; t += 0.05) noise(T + t, 0.06, { type: 'bandpass', f: 2400, q: 1, gain: 0.05 * v });
}
function glitchS(T) { noise(T, 0.22, { type: 'highpass', f: 2500, gain: 0.35 }); tone(T, 60, 0.2, { type: 'square', gain: 0.06 }); tone(T + 0.05, 1900, 0.08, { type: 'square', gain: 0.04 }); }
function rustle(T0, a, b, rate = 0.35, v = 1) { for (let t = a; t < b; t += rate) noise(T0 + t, 0.18, { type: 'bandpass', f: 2200 + 800 * Math.random(), q: 0.8, gain: 0.06 * v }); }
function cut(T, v = 1) { SFX.whoosh(T - 0.12, 0.3); tone(T, 52, 0.5, { f2: 34, gain: 0.5 * v }); }
function scare(T) { SFX.hit(T); SFX.boom(T); SFX.stinger(T); }

function skitter(T0, a, b, v = 1) { for (let t = a; t < b; t += 0.05 + Math.random() * 0.07) noise(T0 + t, 0.03, { type: 'highpass', f: 3000, gain: 0.12 * v }); }
function hiss(T, d = 1.0, v = 1) { noise(T, d, { type: 'highpass', f: 4000, gain: 0.25 * v, a: 0.05 }); }
function growlL(T0, a, b, v = 1) { for (let t = a; t < b; t += 0.6) SFX.growl(T0 + t, v); }
function scrape(T, d = 0.8, v = 1) { noise(T, d, { type: 'bandpass', f: 3200, f2: 5200, q: 6, gain: 0.18 * v, a: 0.05 }); tone(T, 2600, d, { type: 'sawtooth', f2: 3400, gain: 0.015 * v, lp: 6000 }); }
function taps(T, n = 6, v = 1) { for (let i = 0; i < n; i++) { tone(T + i * 0.12, 3600 + (i % 2) * 400, 0.03, { type: 'square', gain: 0.05 * v }); noise(T + i * 0.12, 0.02, { type: 'highpass', f: 5000, gain: 0.1 * v }); } }
function squeak(T, v = 1) { tone(T, 900, 0.35, { type: 'triangle', f2: 1500, gain: 0.05 * v }); }
function stepsR(T0, a, b, rate = 0.17, v = 1) { for (let t = a; t < b; t += rate) { tone(T0 + t, 90, 0.08, { f2: 60, gain: 0.22 * v }); noise(T0 + t, 0.06, { type: 'bandpass', f: 1400, q: 1, gain: 0.12 * v }); } }
function grab(T) { SFX.whoosh(T - 0.1, 0.35); tone(T + 0.3, 70, 0.35, { f2: 40, gain: 0.5 }); noise(T + 0.32, 0.35, { type: 'lowpass', f: 900, gain: 0.35 }); tone(T + 0.45, 160, 0.12, { type: 'square', f2: 90, gain: 0.04 }); }
function rooster(T, v = 1) { const f = [[600, 0, .12], [900, .12, .15], [1100, .27, .5], [800, .77, .3]]; for (const [hz, s, d] of f) tone(T + s, hz, d, { type: 'sawtooth', f2: hz * 0.9, gain: 0.03 * v, lp: 2400, a: 0.03 }); }

function rattle(T0, a, b, v = 1) { for (let t = a; t < b; t += 0.04 + Math.random() * 0.06) { tone(T0 + t, 1800 + Math.random() * 1400, 0.03, { type: 'square', gain: 0.05 * v }); noise(T0 + t, 0.025, { type: 'bandpass', f: 3000, q: 2, gain: 0.15 * v }); } }
function thump(T, v = 1) { tone(T, 80, 0.25, { f2: 45, gain: 0.45 * v }); noise(T, 0.18, { type: 'lowpass', f: 500, gain: 0.3 * v }); }
function scheduleSound(T0) {
  if (!AC) return; bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t >= 9.2 && t < END) fn(T0 + t, ...a); };
  drone(T0, 9.2, 83.3, 38, 1.0); wind(T0, 9.2, END - 0.5, 0.7);
  for (const [a, b] of [[23.6, 32.85], [75.0, 80.04]]) crickets(T0, a, b, 0.55);
  // three rules
  at(9.3, SFX.boom); at(9.35, SFX.hit); at(10.6, SFX.whoosh, 0.5); fire(T0, 10.6, 13.9, 0.5); at(11.95, scrape, 0.7); at(12.8, scrape, 0.6);
  at(14.0, loudW); at(17.35, cut, 0.6); at(17.6, quietW); heart(T0, 17.6, 19.2, 80, 100, 0.5, 0.7);
  at(21.0, SFX.gasp); at(22.2, SFX.shimmer, 1.0); at(22.2, SFX.pop);
  // the ranch
  at(24.0, SFX.creak, 0.6); at(26.2, SFX.creak, 0.5); at(27.5, loudW); at(29.6, noise, 0.8, { type: 'lowpass', f: 700, gain: 0.08, a: 0.2 });
  at(30.6, tone, 220, 0.8, { type: 'triangle', f2: 140, gain: 0.03, a: 0.1 }); at(31.8, SFX.creak, 0.6);
  at(33.3, quietW); heart(T0, 33.6, 35.0, 60, 70, 0.4, 0.6);
  // the dream
  at(35.0, glitchS); at(35.05, SFX.whoosh, 0.6); fire(T0, 35.0, 49.8, 0.45); at(35.6, hiss, 1.2); at(36.0, drip); at(36.8, drip);
  at(36.9, scrape, 0.8); at(37.35, SFX.tip, 500); at(37.6, cackle, 0.5);
  at(38.36, cut, 0.8); at(38.8, quietW); heart(T0, 39.0, 42.1, 70, 90, 0.6, 0.8);
  at(42.35, SFX.whoosh, 0.25); at(42.55, SFX.shimmer, 0.4); at(43.1, SFX.whoosh, 0.25); at(43.3, SFX.shimmer, 0.4);
  at(44.4, tone, 60, 1.0, { f2: 45, gain: 0.25 }); at(47.0, SFX.shimmer, 1.2); at(48.6, tone, 880, 0.8, { type: 'triangle', f2: 1200, gain: 0.03 });
  at(49.2, glitchS); at(49.35, SFX.boom);
  // wake up
  at(49.85, SFX.gasp); at(49.85, scare); heart(T0, 50.0, 53.8, 110, 130, 0.8, 1);
  at(51.5, SFX.whoosh, 0.6); at(51.9, SFX.boom); at(52.16, SFX.hit); at(52.25, thump, 1);
  // the fight
  at(53.85, SFX.whoosh, 0.25); at(54.15, SFX.whoosh, 0.15); at(54.25, SFX.hit); at(54.3, clang, 1);
  for (const s of [55.23, 55.68, 56.13]) { at(s - 0.08, SFX.whoosh, 0.12); at(s, clang, 0.9); at(s, scrape, 0.25, 0.6); }
  at(56.9, tone, 50, 2.2, { f2: 40, gain: 0.3 });
  at(59.5, SFX.whoosh, 0.4); at(59.9, SFX.whoosh, 0.15); at(60.0, crack); at(60.75, thump, 1.3); at(60.75, SFX.boom);
  rattle(T0, 62.85, 63.7, 1); at(63.7, tone, 300, 0.3, { type: 'square', f2: 200, gain: 0.02 });
  at(64.7, SFX.stinger); at(64.7, SFX.boom); at(64.75, SFX.groan, 0.7, 1.4, 0.8);
  heart(T0, 66.2, 69.2, 120, 140, 0.8, 1);
  at(69.3, SFX.whoosh, 0.5); at(69.8, grab); at(69.8, scare); at(70.25, thump, 0.6);
  at(70.9, thump, 0.7); at(71.0, scrape, 0.4, 0.7); at(71.4, thump, 0.7);
  at(72.4, loudW); at(73.7, loudW); stepsR(T0, 72.2, 74.8, 0.5, 0.35);
  // relief
  at(75.2, noise, 1.0, { type: 'lowpass', f: 700, gain: 0.09, a: 0.2 });
  for (const [f, s] of [[392, 0], [494, 0.15], [587, 0.3]]) at(76.4 + s, tone, f, 2.0, { type: 'triangle', gain: 0.035, a: 0.1 });
  at(78.3, loudW);
  // quiet again
  at(80.6, quietW); heart(T0, 81.0, 82.4, 80, 120, 0.7, 1); at(82.45, scare); at(82.45, glitchS);
  at(83.35, SFX.boom); at(83.4, SFX.whoosh, 0.4); at(85.4, SFX.pop);
}
