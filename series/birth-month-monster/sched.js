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
function siren(T, d = 2.0, v = 1) {   // Siren Head: a slow two-tone wail through a blown speaker
  const o = AC.createOscillator(), g = AC.createGain(), f = AC.createBiquadFilter(); o.type = 'sawtooth'; f.type = 'bandpass'; f.frequency.value = 900; f.Q.value = 1.5;
  for (let k = 0; k * 0.5 < d; k++) o.frequency.setValueAtTime(k % 2 ? 520 : 390, T + k * 0.5);
  g.gain.setValueAtTime(0.0001, T); g.gain.linearRampToValueAtTime(0.12 * v, T + 0.15); g.gain.setValueAtTime(0.12 * v, T + d - 0.2); g.gain.linearRampToValueAtTime(0.0001, T + d);
  o.connect(f); f.connect(g); g.connect(bus); o.start(T); o.stop(T + d + 0.05);
  noise(T, d, { type: 'bandpass', f: 1200, q: 0.8, gain: 0.05 * v, a: 0.1 });
}
function laughK(T, v = 1) { for (let i = 0; i < 6; i++) tone(T + i * 0.14, 520 - i * 18, 0.09, { type: 'triangle', f2: 420, gain: 0.08 * v }); }
function outHit(T) { SFX.hit(T); tone(T, 55, 0.6, { f2: 35, gain: 0.5 }); }
function safeDing(T) { SFX.ding(T); tone(T + 0.08, 1568, 0.3, { type: 'triangle', gain: 0.08 }); }
function scheduleSound(T0) {
  if (!AC) return; bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t >= 0 && t < END) fn(T0 + t, ...a); };
  drone(T0, 0, B.CTA.t0, 38, 1.0); wind(T0, 0, END - 0.5, 0.6); tenseLoop(T0, 5.9, B.END.t0, 0.16, 120);
  crickets(T0, 0, 5.9, 0.5); fire(T0, 0, 2.85, 0.8);
  // hook
  at(0.02, SFX.whoosh, 0.6); at(0.05, SFX.boom); at(0.3, SFX.stinger); at(2.85, outHit); at(3.85, outHit); at(4.7, outHit); at(4.5, SFX.boom);
  // JAN
  stepsR(T0, 6.0, 9.4, 0.42, 0.6); heart(T0, 8.6, 9.6, 90, 130, 0.6); at(9.8, glitchS); at(9.8, scare); at(10.15, glitchS); at(10.15, SFX.hit); at(10.55, outHit);
  // FEB
  at(11.8, scrape, 0.9, 0.6); at(12.9, scrape, 0.7, 0.5); at(13.8, SFX.snore); at(14.75, SFX.gasp);
  for (let k = 0; k < 6; k++) { at(15.3 + k * 0.22, SFX.gulp); at(15.3 + k * 0.22, SFX.pop); } at(16.5, safeDing);
  // MAR
  wind(T0, 17.7, 22.9, 0.4); at(20.6, SFX.whoosh, 0.5); at(21.25, splash); bubbles(T0, 21.5, 22.0, 0.6); at(21.5, laughK, 0.5); at(21.9, SFX.stinger); at(22.15, splash, 1.2); bubbles(T0, 22.2, 22.9, 1);
  at(22.3, outHit);
  // APR
  fire(T0, 22.95, 29.1, 0.8); at(23.3, SFX.boom); at(24.0, cackle, 0.6); heart(T0, 25.2, 26.8, 90, 140, 0.6); at(27.3, laughK); at(27.75, laughK, 0.9); at(27.6, squeak, 1.4); at(28.05, SFX.pop); at(28.2, safeDing);
  // MAY
  ringP(T0, 29.1, 32.3); at(32.45, SFX.tip, 500); at(32.9, hiss, 0.8, 0.5); at(33.45, SFX.stinger); at(33.65, outHit);
  // JUN
  stepsR(T0, 35.0, 37.0, 0.45, 0.5); at(37.0, wail, 1.2, 0.5); at(39.6, SFX.boing); stepsR(T0, 40.4, 42.0, 0.5, 0.4); at(41.3, safeDing);
  // JUL
  stepsR(T0, 42.8, 45.4, 0.45, 0.5); musicBox(T0, 44.8, 47.4, 0.5); at(47.2, cackle, 0.8); at(47.35, SFX.stinger); at(47.55, outHit);
  // AUG
  at(48.5, stomp, 0.7); at(49.6, stomp, 0.6); at(50.5, siren, 2.4, 0.8); heart(T0, 51.6, 53.2, 110, 130, 0.5); at(53.6, stomp, 0.5); at(54.3, stomp, 0.4); at(54.2, safeDing);
  // SEP
  for (let t = 55.4; t < 59.4; t += 0.9) at(t, drip); at(59.5, SFX.tip, 300); at(59.88, SFX.tip, 280); at(60.26, SFX.tip, 260); at(60.35, SFX.whoosh, 0.4); at(60.5, wail, 1.0, 0.6); at(60.5, scare); at(61.25, outHit);
  // OCT
  at(63.0, SFX.burp); crickets(T0, 62.5, 66.4, 0.5); stepsR(T0, 66.3, 67.0, 0.2, 0.5); at(67.0, knock, 1.6); at(67.0, SFX.boom); at(67.15, saw, 1.0, 1.0, 1); at(67.95, SFX.whoosh, 0.4); at(68.2, outHit);
  // NOV
  fire(T0, 69.8, 75.0, 0.7); stepsR(T0, 69.9, 72.8, 0.6, 0.6); at(72.85, SFX.boing); at(72.9, SFX.thud); at(73.2, SFX.thud); at(74.2, creakL, 0.6, 0.6); at(74.7, SFX.stinger); at(74.95, outHit);
  // DEC
  crickets(T0, 75.9, 78.0, 0.5); at(76.3, loudW); at(77.4, loudW); quietW(T0 + 78.3); heart(T0, 78.6, 80.0, 100, 150, 0.6, 0.9); at(79.95, SFX.stinger); at(81.3, SFX.whoosh, 0.6); stepsR(T0, 81.3, 82.4, 0.13, 0.8); at(81.9, safeDing);
  // END: sunrise, the yawn
  at(83.0, rooster, 0.8); at(83.2, SFX.fanfare); at(87.9, SFX.yawn); at(88.6, scrape, 0.6, 0.8); at(88.95, scare); at(89.3, outHit);
  // end card
  musicBox(T0, B.CTA.t0, END - 0.3, 0.45); for (let i = 0; i < 12; i++) at(B.CTA.t0 + 0.25 + i * 0.06, SFX.tip, 600 + i * 40); at(B.CTA.t0 + 1.5, SFX.ding);
}
