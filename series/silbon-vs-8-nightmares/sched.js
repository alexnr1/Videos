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
function scheduleSound(T0) {
  if (!AC) return; bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t >= 11.0 && t < END) fn(T0 + t, ...a); };
  drone(T0, 11.0, 79.0, 38, 1.0); wind(T0, 11.0, END - 0.5, 0.8);
  for (const [a, b] of [[11.6, 23.4], [41.9, 45.0], [79.5, 92]]) crickets(T0, a, b, 0.55);
  // wake + cane
  at(11.2, SFX.whoosh, 0.6); at(11.6, tone, 220, 0.5, { type: 'triangle', f2: 330, gain: 0.03 }); rustle(T0, 12.1, 13.6, 0.4, 0.6);
  at(13.8, tone, 520, 0.12, { type: 'triangle', gain: 0.04 }); at(14.0, tone, 640, 0.12, { type: 'triangle', gain: 0.04 });
  for (let t = 14.8; t < 15.8; t += 0.14) at(t, noise, 0.06, { type: 'bandpass', f: 600, q: 1, gain: 0.08 });
  stepsR(T0, 16.0, 17.5, 0.42, 0.5); at(17.7, SFX.whoosh, 0.4); at(17.75, tone, 55, 1.0, { f2: 40, gain: 0.3 });
  for (const s of [19.8, 20.7, 22.0, 22.35]) { at(s, noise, 0.2, { type: 'bandpass', f: 1800, q: 2, gain: 0.25 }); at(s, tone, 120, 0.15, { f2: 80, gain: 0.25 }); }
  at(20.0, quietW);
  // the cane moves
  rustle(T0, 23.8, 25.3, 0.1, 1.4); at(25.5, SFX.whoosh, 0.2); at(26.4, SFX.whoosh, 0.2); heart(T0, 25.0, 27.4, 70, 90, 0.5, 0.7);
  at(27.5, cut, 0.6); at(27.9, scrape, 1.1); at(29.35, cut, 0.6); at(29.45, taps, 8); at(30.9, squeak); at(31.6, SFX.giggle);
  heart(T0, 33.8, 35.3, 90, 120, 0.8, 1); at(35.3, SFX.stinger); stepsR(T0, 35.35, 37.7, 0.17, 0.9); at(36.8, cut, 0.8);
  at(38.0, tone, 45, 1.2, { f2: 30, gain: 0.45 }); at(38.05, SFX.stinger);
  for (let i = 0; i < 8; i++) { at(39.4 + i * 0.14, tone, 60, 0.3, { f2: 40, gain: 0.25 }); at(39.4 + i * 0.14, SFX.whoosh, 0.15); }
  at(39.4, SFX.boom); heart(T0, 39.6, 41.9, 100, 130, 0.8, 1);
  // he's here
  at(42.9, quietW); at(43.9, quietW); heart(T0, 44.6, 46.6, 70, 120, 0.6, 1); at(46.7, scare); at(46.7, cackle, 0.6);
  // the fight
  stepsR(T0, 47.9, 48.6, 0.15, 0.8); at(48.5, SFX.whoosh, 0.5); at(50.2, SFX.hit); at(50.2, crack); at(51.25, grab);
  at(53.15, SFX.giggle); at(53.4, SFX.whoosh, 0.6); at(54.2, grab);
  at(55.6, SFX.scratch); at(55.95, SFX.scratch); at(56.5, grab);
  at(57.85, saw, 0.6, 0.6, 0); at(58.4, saw, 2.9, 1.3, 1); at(60.4, quietW); at(61.3, grab);
  ringP(T0, 62.7, 64.6); at(64.7, SFX.thunk); at(64.9, tone, 1400, 0.1, { type: 'square', gain: 0.03 }); at(65.55, grab);
  for (let t = 66.6; t < 67.3; t += 0.7) at(t, SFX.step); at(67.4, grab);
  at(68.8, SFX.giggle); at(69.0, glitchS); at(69.4, SFX.boom); at(69.4, SFX.stinger); at(69.45, hiss, 1.2); skitter(T0, 69.5, 71.0, 1);
  at(71.1, tone, 45, 1.2, { f2: 32, gain: 0.35 }); at(72.4, SFX.pop); at(72.7, grab);
  at(74.3, glitchS); at(74.6, glitchS); at(76.0, quietW); at(77.7, grab); at(77.75, SFX.boom);
  // sunrise
  at(79.0, SFX.shimmer, 1.4); for (const [f, s] of [[523, 0], [659, 0.1], [784, 0.2], [1047, 0.3]]) at(79.0 + s, tone, f, 1.8, { type: 'triangle', gain: 0.06, a: 0.08 });
  at(79.6, rooster, 1.0); for (let t = 80.6; t < 83.3; t += 0.35) at(t, noise, 0.2, { type: 'lowpass', f: 600, gain: 0.12 }); at(81.5, SFX.giggle);
  at(83.6, tone, 880, 0.2, { type: 'triangle', gain: 0.04 }); for (let t = 85.0; t < 87.1; t += 0.55) at(t, SFX.step);
  at(88.8, quietW); heart(T0, 89.4, 90.9, 70, 110, 0.6, 1); at(91.06, scare);
  at(92.25, SFX.boom); at(92.3, SFX.whoosh, 0.4); at(94.4, SFX.ding);
}
