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
  drone(T0, 9.2, 83.3, 36, 0.9); wind(T0, 9.2, END - 0.5, 0.45);
  // three rules
  at(9.3, SFX.boom); at(9.35, SFX.hit); at(10.85, SFX.whoosh, 0.5);
  at(13.85, cut, 0.6); at(15.4, SFX.shimmer, 0.6); at(16.96, SFX.hit); at(16.96, SFX.stinger);
  at(17.7, cut, 0.6); heart(T0, 18.2, 21.2, 70, 80, 0.5, 0.7);
  // 1577
  at(21.3, SFX.boom); at(21.35, SFX.pop); at(22.2, SFX.shimmer, 0.8);
  at(26.15, SFX.whoosh, 0.5); skitter(T0, 26.3, 30.9, 0.6);
  at(31.35, cut, 0.5); at(31.9, SFX.pop); at(32.4, SFX.creak, 0.5); heart(T0, 33.9, 36.3, 80, 100, 0.5, 0.8);
  // the doors / the eyes
  at(38.85, tone, 45, 3.0, { f2: 38, gain: 0.3, a: 0.3 }); at(39.7, SFX.stinger); at(39.75, SFX.shimmer, 0.6); at(40.1, SFX.hit);
  heart(T0, 42.4, 44.9, 120, 135, 0.8, 1); at(42.66, SFX.gasp);
  // myers walks in
  at(47.5, SFX.whoosh, 0.3); at(49.6, tone, 60, 1.6, { f2: 48, gain: 0.22 });
  // the stare
  at(52.3, cut, 0.7); at(53.6, tone, 880, 1.6, { type: 'triangle', f2: 1250, gain: 0.025, a: 0.3 });
  at(55.65, SFX.whoosh, 0.4); at(55.75, SFX.boom); at(58.4, SFX.whoosh, 0.25); at(58.5, tone, 40, 1.5, { f2: 32, gain: 0.35 });
  at(60.25, cut, 0.6); heart(T0, 60.4, 62.4, 110, 130, 0.7, 0.9);
  // the lunge
  at(62.5, SFX.whoosh, 0.6); at(62.96, scare); at(62.98, thump, 1.3);
  at(64.2, SFX.hit); at(64.2, SFX.boom); at(64.22, thump, 1.4); at(64.3, scrape, 0.5, 0.7);
  at(65.85, tone, 52, 1.6, { f2: 44, gain: 0.3 });
  // lightning, the dog flees
  at(68.7, SFX.whoosh, 0.5); skitter(T0, 68.8, 70.8, 0.8);
  at(71.35, SFX.boom); at(71.4, SFX.pop); at(72.2, SFX.shimmer, 0.8); at(73.6, scrape, 0.8, 0.5);
  // myers turns
  at(75.8, cut, 0.6); at(76.0, SFX.creak, 0.4); heart(T0, 76.0, 77.4, 70, 90, 0.6, 0.8);
  at(77.45, SFX.whoosh, 0.3); at(78.3, SFX.stinger); at(78.3, SFX.hit);
  // end card
  at(79.4, SFX.boom); at(79.45, glitchS); at(81.5, SFX.pop); at(82.6, SFX.tip, 600);
}
