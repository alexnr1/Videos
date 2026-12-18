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
function scheduleSound(T0) {
  if (!AC) return; bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t >= 9.0 && t < END) fn(T0 + t, ...a); };
  drone(T0, 9.0, END - 1, 38, 1.0); wind(T0, 9.0, END - 0.5, 0.8);
  for (const [a, b] of [[13.9, 18.0], [34.4, 38.2], [47.5, 50.5]]) crickets(T0, a, b, 0.6);
  for (const t of [9.0, 13.9, 21.6, 25.0, 34.3, 42.5, 47.5, 58.3]) at(t, cut, 0.8);
  // rule 1 + rule 2
  at(9.4, SFX.giggle); at(12.95, glitchS); at(13.35, glitchS); at(15.6, loudW); at(18.9, quietW);
  heart(T0, 19.0, 20.85, 70, 120, 0.6, 1); at(20.9, scare);
  // spider
  at(23.1, glitchS); at(23.5, SFX.boom); at(23.5, SFX.stinger); at(23.55, hiss, 1.2); skitter(T0, 23.6, 27.2, 1);
  at(25.0, tone, 45, 1.6, { f2: 32, gain: 0.35 });
  // darkness
  at(27.6, tone, 40, 2.4, { f2: 28, gain: 0.5, a: 0.4 }); at(27.6, SFX.whoosh, 1.2); for (let t = 29.3; t < 31.5; t += 0.7) at(t, stomp, 0.3);
  // quiet
  at(32.0, quietW); heart(T0, 32.2, 33.45, 80, 130, 0.6, 1); at(33.5, scare); at(34.3, SFX.thud);
  // legend: three fears
  at(37.0, SFX.slam); at(37.05, SFX.ding); at(38.75, crack); at(39.62, fire, 0.0, 0.8); at(39.62, SFX.whoosh, 0.3); at(41.15, bark, 1.0);
  // dog
  rustle(T0, 42.6, 44.2, 0.14, 1); growlL(T0, 43.6, 44.6, 0.9); at(44.8, bark, 1.2); at(45.3, bark, 1.0);
  at(45.6, whistle, SCALE.map(([f, s, d]) => [f, s, d]), 0.5, 5000); at(46.8, whistle, SCALE.map(([f, s, d]) => [f * 0.5, s * 1.3, d]), 0.18, 1500);
  at(47.6, SFX.shimmer, 1.0); for (const [f, s] of [[523, 0], [659, 0.08], [784, 0.16]]) at(47.6 + s, tone, f, 1.4, { type: 'triangle', gain: 0.07, a: 0.05 });
  // look closer
  at(51.6, tone, 1240, 1.4, { type: 'sine', f2: 1180, gain: 0.05, a: 0.2 }); heart(T0, 50.8, 52.4, 60, 80, 0.5, 0.8);
  at(52.6, tone, 900, 0.25, { f2: 1500, type: 'triangle', gain: 0.07 }); at(53.4, SFX.stinger); at(53.6, SFX.giggle);
  // pennywise reveal
  at(54.75, SFX.boom); at(54.75, SFX.hit); at(54.8, cackle, 1.1); at(56.0, cackle, 0.8); at(57.4, quietW);
  // end
  at(58.3, SFX.boom); at(61.9, SFX.ding);
}
