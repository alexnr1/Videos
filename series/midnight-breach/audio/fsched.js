// ======================================================= MIDNIGHT BREACH: THE FULL NIGHT — sound (narrator mixed in later)
const NOTE = { do: 1046.5, re: 1174.7, mi: 1318.5, fa: 1396.9, sol: 1568, la: 1760, si: 1975.5 };
function whistle(T, notes, v = 1, lp = 9000) {
  const o = AC.createOscillator(), g = AC.createGain(), f = AC.createBiquadFilter(), l = AC.createOscillator(), lg = AC.createGain();
  o.type = 'sine'; f.type = 'lowpass'; f.frequency.value = lp; l.frequency.value = 5.6; lg.gain.value = notes[0][0] * 0.014; l.connect(lg); lg.connect(o.frequency);
  g.gain.setValueAtTime(0.0001, T); let end = T;
  for (const [fr, s, d] of notes) { o.frequency.setTargetAtTime(fr, T + s, 0.02); g.gain.setTargetAtTime(0.16 * v, T + s, 0.03); g.gain.setTargetAtTime(0.0001, T + s + d, 0.05); end = Math.max(end, T + s + d + 0.4); }
  o.frequency.setValueAtTime(notes[0][0] * 0.94, T); o.connect(f); f.connect(g); g.connect(bus); o.start(T); l.start(T); o.stop(end); l.stop(end); }
function whistleE(T, notes, v, lp) { whistle(T, notes, v, lp); whistle(T + 0.23, notes, v * 0.35, lp * 0.6); whistle(T + 0.5, notes, v * 0.15, lp * 0.4); }
function drone(T0, a, b, f = 41, v = 1) { for (let t = a; t < b - 0.1; t += 2) { tone(T0 + t, f, 2.6, { type: 'sawtooth', gain: 0.02 * v, lp: 200, a: 0.9 }); tone(T0 + t, f * 1.5, 2.6, { type: 'sine', gain: 0.012 * v, a: 0.9 }); } }
function wind(T0, a, b, v = 1) { for (let t = a; t < b - 0.2; t += 1.6) noise(T0 + t, 2.4, { type: 'bandpass', f: 260 + 260 * Math.random(), q: 0.7, gain: 0.07 * v, a: 1.0 }); }
function crickets(T0, a, b, v = 1) { for (let t = a; t < b; t += 0.55 + Math.random() * 0.5) for (let i = 0; i < 3; i++) tone(T0 + t + i * 0.045, 4300 + (t * 97 % 300), 0.025, { gain: 0.012 * v, a: 0.004 }); }
function beat(T, v = 1) { tone(T, 55, 0.18, { f2: 38, gain: 0.34 * v }); tone(T + 0.16, 49, 0.14, { f2: 36, gain: 0.22 * v }); }
function heart(T0, a, b, bpm0, bpm1, v0 = 1, v1 = v0) { let t = a; while (t < b) { const k = (t - a) / (b - a); beat(T0 + t, v0 + (v1 - v0) * k); t += 60 / (bpm0 + (bpm1 - bpm0) * k); } }
function tick(T, hi) { tone(T, hi ? 2400 : 1900, 0.03, { type: 'square', gain: 0.05 }); noise(T, 0.02, { type: 'highpass', f: 4000, gain: 0.06 }); }
function hum(T0, a, b, v = 1) { for (let t = a; t < b - 0.1; t += 1.2) { tone(T0 + t, 100, 1.5, { type: 'sawtooth', gain: 0.008 * v, lp: 260, a: 0.4 }); tone(T0 + t, 50, 1.5, { gain: 0.012 * v, a: 0.4 }); } }
function lap(T0, a, b, v = 1) { for (let t = a; t < b - 0.3; t += 0.9 + Math.random() * 0.7) noise(T0 + t, 0.8, { type: 'lowpass', f: 420 + 200 * Math.random(), gain: 0.07 * v, a: 0.35 }); }
function splash(T, v = 1) { noise(T, 0.9, { type: 'lowpass', f: 2600, f2: 300, gain: 0.7 * v, a: 0.01 }); noise(T + 0.05, 0.5, { type: 'bandpass', f: 1800, q: 0.6, gain: 0.3 * v }); tone(T, 90, 0.4, { f2: 40, gain: 0.4 * v }); }
function drip(T, v = 1) { tone(T, 1500 + 500 * Math.random(), 0.08, { f2: 700, gain: 0.05 * v }); }
function hoof(T, v = 1) { tone(T, 120, 0.1, { f2: 60, gain: 0.32 * v }); noise(T, 0.05, { type: 'lowpass', f: 1200, gain: 0.2 * v }); }
function gallop(T0, a, b, v = 1, rate = 0.42) { for (let t = a; t < b; t += rate) for (const d of [0, 0.07, 0.15, 0.21]) hoof(T0 + t + d, v * (d ? 0.7 : 1)); }
function snort(T, v = 1) { noise(T, 0.45, { type: 'bandpass', f: 700, q: 1.2, gain: 0.35 * v, a: 0.03 }); tone(T, 140, 0.3, { type: 'sawtooth', f2: 90, gain: 0.05 * v, lp: 600 }); }
function neigh(T, v = 1) { for (let i = 0; i < 6; i++) tone(T + i * 0.09, 700 - i * 40 + (i % 2) * 120, 0.12, { type: 'sawtooth', gain: 0.06 * v, lp: 2200 }); }
function fire(T0, a, b, v = 1) { for (let t = a; t < b; t += 0.06 + Math.random() * 0.22) noise(T0 + t, 0.03, { type: 'highpass', f: 1800 + 1500 * Math.random(), gain: (0.03 + 0.05 * Math.random()) * v }); for (let t = a; t < b - 0.3; t += 1.4) noise(T0 + t, 1.8, { type: 'lowpass', f: 300, gain: 0.05 * v, a: 0.6 }); }
function wail(T, d = 2.6, v = 1) { const o = AC.createOscillator(), g = AC.createGain(), f = AC.createBiquadFilter(); o.type = 'triangle'; f.type = 'lowpass'; f.frequency.value = 2600;
  o.frequency.setValueAtTime(520, T); o.frequency.linearRampToValueAtTime(880, T + d * 0.35); o.frequency.linearRampToValueAtTime(760, T + d * 0.6); o.frequency.linearRampToValueAtTime(420, T + d);
  g.gain.setValueAtTime(0.0001, T); g.gain.linearRampToValueAtTime(0.09 * v, T + d * 0.3); g.gain.linearRampToValueAtTime(0.0001, T + d); o.connect(f); f.connect(g); g.connect(bus); o.start(T); o.stop(T + d + 0.1);
  noise(T, d, { type: 'bandpass', f: 1400, q: 1.4, gain: 0.04 * v, a: d * 0.3 }); }
function knock(T, v = 1) { tone(T, 150, 0.12, { f2: 80, gain: 0.55 * v }); noise(T, 0.07, { type: 'lowpass', f: 1500, gain: 0.45 * v }); }
function crack(T) { noise(T, 0.25, { type: 'highpass', f: 1500, gain: 0.7 }); tone(T, 2300, 0.15, { type: 'square', f2: 900, gain: 0.08 }); tone(T, 200, 0.3, { f2: 70, gain: 0.4 }); }
function clang(T, v = 1) { for (const f of [820, 1240, 1670]) tone(T, f, 0.6, { type: 'triangle', gain: 0.05 * v }); noise(T, 0.05, { type: 'highpass', f: 3000, gain: 0.2 * v }); }
function stomp(T, v = 1) { tone(T, 50, 0.5, { f2: 28, gain: 0.8 * v }); noise(T, 0.25, { type: 'lowpass', f: 400, gain: 0.5 * v }); noise(T + 0.03, 0.4, { type: 'bandpass', f: 1500, q: 0.8, gain: 0.08 * v }); }
function bubbles(T0, a, b, v = 1) { for (let t = a; t < b; t += 0.12 + Math.random() * 0.3) tone(T0 + t, 180 + 260 * Math.random(), 0.09, { f2: 420, gain: 0.05 * v }); }
function creakL(T, d = 1.2, v = 1) { tone(T, 180, d, { f2: 300, type: 'sawtooth', gain: 0.05 * v, lp: 900, a: 0.1 }); tone(T + d * 0.3, 260, d * 0.6, { f2: 160, type: 'sawtooth', gain: 0.03 * v, lp: 800 }); }
function cackle(T, v = 1) { for (let i = 0; i < 7; i++) { tone(T + i * 0.13, 560 + (i % 2) * 140 - i * 18, 0.1, { type: 'sawtooth', gain: 0.07 * v, lp: 2400 }); noise(T + i * 0.13, 0.08, { type: 'bandpass', f: 2000, q: 2, gain: 0.05 * v }); } }
function teeth(T, v = 1) { for (let i = 0; i < 3; i++) { tone(T + i * 0.06, 3200, 0.04, { type: 'square', gain: 0.04 * v }); noise(T + i * 0.06, 0.03, { type: 'highpass', f: 3500, gain: 0.15 * v }); } }
function wrong(T) { SFX.stinger(T); SFX.boom(T); tone(T, 1000, 1.1, { gain: 0.05, type: 'sine' }); }
function closed(T) { SFX.slam(T); SFX.boom(T); clang(T + 0.02, 1.2); SFX.shimmer(T + 0.25, 1.0); tone(T + 0.3, 1320, 0.25, { gain: 0.08 }); tone(T + 0.5, 1760, 0.5, { gain: 0.07 }); }
function countdown(T0, cd) { cd.forEach((s, i) => { tick(T0 + s, i === 2); beat(T0 + s, 1.0); beat(T0 + s + 0.5, 0.7); }); }

function scheduleSound(T0) {
  if (!AC) return; bus = AC.createGain(); bus.connect(master);
  const E = HT.END, at = (t, fn, ...a) => { if (t >= 0 && t < E) fn(T0 + t, ...a); }, N = NOTE;
  // ---- hook: alarm, three doors, three teasers
  at(0.02, SFX.boom); at(0.02, SFX.whoosh, 0.4); SFX.siren(T0, 5.8); drone(T0, 0, 21, 36, 1.2); hum(T0, 0, 21, 1);
  for (const s of [0.2, 0.45, 0.7]) { at(s, SFX.creak, 0.5); at(s, clang, 0.6); }
  at(5.87, SFX.whoosh, 0.3); at(5.9, splash, 0.4); at(6.2, snort, 0.7); at(7.05, SFX.whoosh, 0.3); at(7.1, wail, 1.1, 0.8); at(8.25, SFX.whoosh, 0.3); at(8.3, stomp, 0.9); at(8.85, stomp, 0.7);
  at(9.44, SFX.hit); at(9.44, SFX.stinger); for (let t = 9.6; t < 13.6; t += 0.45) at(t, SFX.step);
  for (let t = 15.2; t < 19.6; t += 0.9) at(t, drip, 0.8); at(19.75, SFX.creak, 1.0); at(19.75, clang, 0.8);
  // ---- cell 08: the loch
  at(20.9, SFX.whoosh, 0.5); at(20.95, splash, 0.3); wind(T0, 21, 93.7, 0.8); lap(T0, 21, 93.7, 1); crickets(T0, 21, 54, 0.5); drone(T0, 21, 54.6, 39, 0.8);
  for (let t = 21.1; t < 23.4; t += 0.42) at(t, SFX.step);
  at(24.3, snort, 0.5); at(49.4, snort, 0.6); at(50.8, neigh, 0.4);
  drone(T0, 54.6, 62.8, 37, 1.3); heart(T0, 55.5, 62.6, 110, 140, 0.4, 0.7); for (let t = 54.7; t < 59.3; t += 0.6) { at(t, hoof, 0.6); at(t + 0.1, lap, 0, 0.6, 0.8); } at(59.6, snort, 1.0);
  at(62.8, SFX.sting); countdown(T0, CHOICE_T.K); at(68.8, SFX.whoosh, 0.4);
  // A: climb on
  at(72.2, SFX.whoosh, 0.3); at(72.5, neigh, 1.0); gallop(T0, 72.9, 77.4, 0.9, 0.36); heart(T0, 72.4, 77.4, 160, 200, 0.5, 0.9); at(76.4, splash, 1.2); at(76.5, SFX.whoosh, 0.5, false);
  at(77.4, wrong); drone(T0, 72.2, 93.7, 37, 1.1);
  // B: pat its neck
  at(78.7, SFX.whoosh, 0.3); at(79.4, SFX.pat); at(79.9, SFX.pat); at(80.6, SFX.gasp); at(81.2, snort, 1.0); heart(T0, 80.4, 84.2, 120, 180, 0.6, 1.0); at(82.4, splash, 0.6); at(84.2, wrong);
  // C: the bridle
  at(85.5, SFX.whoosh, 0.3); at(86.0, clang, 0.5); at(86.1, neigh, 1.2); for (const s of [86.4, 86.8]) at(s, hoof, 1.2); at(87.6, snort, 0.6); at(88.4, SFX.shimmer, 1.2);
  for (let t = 91.8; t < 93.6; t += 0.5) at(t, hoof, 0.6);
  at(93.7, SFX.whoosh, 0.35, false); at(95.6, closed); hum(T0, 93.7, 99.1, 1); for (let t = 96.5; t < 98.6; t += 0.4) at(t, SFX.step); at(98.5, SFX.creak, 0.9); at(98.5, clang, 0.7);
  // ---- cell 09: the cottage
  at(99.1, SFX.whoosh, 0.5); fire(T0, 99.1, 173.88, 1); wind(T0, 99.1, 173.88, 0.5); drone(T0, 99.1, 137.4, 40, 0.8);
  at(109.9, wail, 2.9, 0.7); at(114.96, wail, 3.6, 1.0); at(124.0, wail, 1.8, 0.35);
  at(130.86, SFX.pop); at(131.4, SFX.gasp);
  [134.45, 134.72, 134.99, 135.85, 136.12, 136.39].forEach(k => at(k, knock, 1)); heart(T0, 134.6, 137.4, 120, 150, 0.6, 0.9);
  at(137.44, SFX.sting); countdown(T0, CHOICE_T.B); at(145.2, SFX.whoosh, 0.4); drone(T0, 137.4, 173.88, 37, 1.2);
  // A: keep it and hide
  at(148.6, SFX.whoosh, 0.3); heart(T0, 148.8, 153.5, 150, 190, 0.8, 1.2); at(150.4, wail, 1.0, 0.5); at(151.5, wail, 1.0, 0.8); at(152.6, wail, 1.2, 1.4); at(152.7, SFX.hit); at(153.56, wrong);
  // B: hand it to her
  at(154.7, SFX.whoosh, 0.3); at(155.0, creakL, 0.9, 1); at(156.95, SFX.hit); at(156.95, SFX.gasp); at(157.3, wail, 1.6, 1.2); at(159.96, wrong);
  // C: the iron tongs
  at(161.1, SFX.whoosh, 0.3); at(161.3, clang, 0.5); at(164.75, clang, 0.9); at(165.9, crack); at(165.9, SFX.boom); at(166.0, wail, 1.4, 1.0); at(167.3, SFX.whoosh, 0.6, false); at(168.8, SFX.shimmer, 1.4);
  at(173.88, SFX.whoosh, 0.35, false); at(175.6, closed); hum(T0, 173.88, 180, 1); for (let t = 176.5; t < 179; t += 0.4) at(t, SFX.step); at(179.2, SFX.creak, 1.0); at(179.2, clang, 0.7);
  // ---- cell 10: the forest
  at(180.0, SFX.whoosh, 0.5); wind(T0, 180, 261.68, 0.9); crickets(T0, 180, 188, 0.4); drone(T0, 180, 261.68, 38, 1.0);
  for (let t = 180.2; t < 188.2; t += 0.5) at(t, SFX.step); for (const s of [185.6, 186.4, 187.2]) at(s, tone, 300, 0.6, { type: 'triangle', f2: 280, gain: 0.03 });
  for (const s of [188.6, 189.5, 190.4, 191.2]) at(s, stomp, 1); at(191.3, creakL, 0.8, 1); at(194.2, cackle, 0.6);
  // the three riders
  at(195.9, SFX.whoosh, 0.4); for (const [tp, v] of [[199.5, 1], [200.6, 1], [201.7, 1.1]]) { gallop(T0, tp - 1.4, tp + 1.2, v, 0.34); at(tp, SFX.whoosh, 0.5); }
  at(199.5, SFX.shimmer, 1.0); at(201.7, SFX.stinger);
  // inside the hut
  at(202.8, SFX.whoosh, 0.4); fire(T0, 202.8, 210.6, 0.8); bubbles(T0, 202.8, 210.6, 1); at(205.7, SFX.scratch); at(206.9, SFX.scratch); for (const s of [204.1, 207.4, 208.6]) at(s, SFX.tip, 500);
  at(210.6, SFX.whoosh, 0.35, false); at(219.0, teeth, 0.8); at(221.7, SFX.gasp); at(223.2, cackle, 0.8);
  at(225.4, SFX.sting); countdown(T0, CHOICE_T.Y); at(232.2, SFX.whoosh, 0.4);
  // A: the hands
  at(235.6, SFX.whoosh, 0.3); heart(T0, 236.0, 241.6, 130, 190, 0.6, 1.1); at(238.4, teeth, 1.2); at(238.4, SFX.hit); at(238.45, SFX.whoosh, 0.4); at(241.68, wrong);
  // B: the nose
  at(242.9, SFX.whoosh, 0.3); at(243.5, SFX.pop); at(244.1, teeth, 1.2); at(244.1, SFX.hit); at(246.24, wrong);
  // C: the riders
  at(247.5, SFX.whoosh, 0.3); at(249.4, cackle, 0.5); for (const tp of [250.9, 252.8, 254.9]) { gallop(T0, tp - 1.2, tp + 1.0, 0.9, 0.34); at(tp, SFX.whoosh, 0.45); }
  at(250.9, SFX.shimmer, 0.9); at(257.1, SFX.shimmer, 1.2); at(260.4, creakL, 1.0, 1); for (const s of [260.7, 261.2]) at(s, stomp, 0.6);
  at(261.68, SFX.whoosh, 0.35, false); at(263.0, closed); hum(T0, 261.68, E, 1);
  // ---- finale: dawn, then cell 07 and the whistle
  at(264.9, SFX.fanfare); at(264.9, SFX.pop); at(266.0, SFX.shimmer, 1.2); at(268.2, SFX.pop);
  for (let t = 269.3; t < 273.4; t += 0.36) at(t, SFX.step);
  at(272.3, whistle, [[N.do, 0, 0.3], [N.re, 0.36, 0.3], [N.mi, 0.72, 0.5]], 0.08, 1500); at(272.4, SFX.gasp); at(272.6, SFX.stinger); drone(T0, 272.4, E, 36, 1.2);
  at(274.3, whistleE, [[N.sol, 0, 0.25], [N.la, 0.28, 0.25], [N.si, 0.56, 0.6]], 0.5, 6000); heart(T0, 274.4, 277.2, 120, 160, 0.4, 0.8);
  at(277.3, SFX.hit); at(277.3, SFX.whoosh, 0.4); for (const s of [278.1, 278.4, 278.7]) at(s, SFX.pop);
}
const CHOICE_T = { K: [64.04, 65.52, 67.24], B: [138.64, 140.28, 142.24], Y: [226.76, 228.24, 229.92] };
