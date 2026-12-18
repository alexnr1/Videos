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

function scheduleSound(T0) {
  if (!AC) return; bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t >= 0 && t < END) fn(T0 + t, ...a); };
  drone(T0, 0, END - 1, 38, 1.1); wind(T0, 0, END - 0.5, 0.9);
  for (const [a, b] of [[3.4, 6.0], [7.7, 12], [24.9, 33], [35.4, 38.2], [47.8, 51.3], [57.3, 61.5], [76.9, 79.2], [92.5, 94.0], [99.0, 104.8], [108.8, 112.5]]) crickets(T0, a, b, 0.6);
  // hook
  at(0.02, SFX.boom); at(0.02, SFX.stinger); at(0.0, SFX.whoosh, 0.5);
  { let last = -1; for (let t = 0; t < SPIN_T; t += 0.004) { const n = Math.floor((spinR(t) + 20) / 40); if (n !== last) { if (last >= 0) at(t, tick, false); last = n; } } }
  at(SPIN_T + 0.05, SFX.slam); at(SPIN_T + 0.05, SFX.boom); at(SPIN_T + 0.1, SFX.ding); at(3.1, quietW);
  rustle(T0, 3.4, 6.0, 0.18, 0.8); at(6.1, SFX.stinger); at(6.1, tone, 45, 1.4, { f2: 30, gain: 0.4 });
  at(7.7, cut); at(9.4, loudW); at(12.4, quietW); heart(T0, 12.2, 13.9, 70, 110, 0.6, 1); at(13.95, scare); at(15.3, SFX.whoosh, 0.4);
  // heroes: whoosh + low hit on every punch-in
  for (const t of [15.6, 28.4, 41.1, 49.6, 58.2, 67.0, 76.9, 84.6]) at(t, cut, 0.9);
  // 1 Jason
  at(16.0, SFX.whoosh, 0.25, false); for (let t = 17.9; t < 21.2; t += 0.26) at(t, SFX.step); rustle(T0, 17.9, 21.2, 0.13, 1); at(18.25, loudW);
  at(21.4, tone, 60, 1.2, { f2: 40, gain: 0.4 }); at(22.9, quietW); heart(T0, 22.8, 24.1, 80, 120, 0.7, 1); at(24.2, scare); at(25.1, SFX.thud);
  // 2 Freddy
  at(28.9, SFX.scratch); at(30.2, teeth, 0.6); at(31.0, teeth, 0.5); at(30.6, loudW); at(33.1, SFX.whoosh, 0.5); at(33.3, SFX.shimmer, 1.0);
  for (let t = 35.5; t < 38.2; t += 0.7) at(t, stomp, 0.25); at(36.4, SFX.snore, 0.7); at(37.5, SFX.snore, 0.8);
  at(38.3, scare); at(39.95, SFX.thud); at(40.1, SFX.thunk);
  // 3 Myers (silence)
  for (let t = 42.7; t < 44.4; t += 0.95) at(t, SFX.step); at(45.3, quietW); heart(T0, 45.0, 47.1, 60, 100, 0.5, 1); at(47.2, scare); at(47.9, SFX.shimmer, 0.8);
  // 4 Ghostface
  ringP(T0, 49.9, 50.9); ringP(T0, 51.4, 53.9); at(54.25, quietW); heart(T0, 54.5, 56.4, 70, 110, 0.6, 1); at(56.5, scare); at(57.35, SFX.thud);
  // 5 Pennywise
  at(58.6, SFX.giggle); at(59.4, SFX.whoosh, 0.8); at(61.9, whistle, [[1975, 0, 0.6], [2350, 0.25, 0.45]], 1.3, 9000); at(63.35, SFX.pop); at(63.35, SFX.bang);
  at(64.6, tone, 220, 1.6, { type: 'triangle', f2: 110, gain: 0.08 }); at(65.8, scare);
  // 6 Slender
  for (const t of [67.05, 68.45, 69.95, 71.15, 73.1, 75.4]) at(t, glitchS); at(73.3, scare); at(74.2, quietW);
  // 7 Chucky
  at(77.1, SFX.giggle); at(77.9, SFX.whoosh, 0.6); at(78.95, SFX.thud); at(79.4, SFX.scratch); at(80.3, SFX.scratch); at(80.8, SFX.creak, 0.8);
  at(82.2, SFX.whoosh, 0.4); at(82.65, SFX.thud); at(82.7, noise, 0.6, { type: 'lowpass', f: 500, gain: 0.3 }); at(83.3, SFX.scratch);
  // 8 Leatherface
  at(84.6, saw, 1.2, 0.7, 0); at(85.8, saw, 4.5, 1.2, 1); at(90.3, saw, 1.6, 0.8, 0); at(90.9, quietW); at(91.9, scare); at(92.6, SFX.thud);
  // twist
  for (let i = 0; i < 8; i++) at(94.3 + i * 0.2, SFX.thunk); at(96.1, SFX.stinger); at(97.4, SFX.stinger); heart(T0, 99.0, 101.0, 60, 80, 0.6, 0.9);
  at(101.15, SFX.shimmer, 1.2); for (const [f, s] of [[523, 0], [659, 0.08], [784, 0.16]]) at(101.15 + s, tone, f, 1.4, { type: 'triangle', gain: 0.07, a: 0.05 });
  at(102.6, SFX.growl); at(103.6, SFX.growl); at(104.8, SFX.whoosh, 0.5); at(106.7, bark, 1.2); at(107.25, bark, 1.0); at(107.5, SFX.whoosh, 0.8);
  // end
  at(112.6, SFX.whoosh, 0.6); at(113.0, quietW); at(114.0, scare); at(115.1, SFX.boom); at(115.1, SFX.whoosh, 0.4);
}
