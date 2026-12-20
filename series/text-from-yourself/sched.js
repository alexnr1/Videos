// synth sound layer for "The Text From Yourself" (voice + ElevenLabs SFX are mixed in by mix.sh)
function ping(T, v = 1) { tone(T, 1318.5, 0.12, { gain: 0.06 * v }); tone(T + 0.09, 1760, 0.22, { gain: 0.05 * v }); }
function sendW(T) { SFX.whoosh(T - 0.08, 0.35); tone(T, 700, 0.18, { f2: 1600, gain: 0.04 }); }
function keys(T0, a, b) { for (let t = a; t < b; t += 0.08 + Math.random() * 0.07) { noise(T0 + t, 0.02, { type: 'highpass', f: 3500, gain: 0.08 }); tone(T0 + t, 2200, 0.015, { type: 'square', gain: 0.012 }); } }
function tapK(T, v = 1) { tone(T, 210, 0.09, { f2: 120, gain: 0.5 * v }); noise(T, 0.05, { type: 'bandpass', f: 1800, q: 1.5, gain: 0.35 * v }); }
function click(T, v = 1) { noise(T, 0.03, { type: 'highpass', f: 2500, gain: 0.5 * v }); tone(T, 1400, 0.04, { type: 'square', f2: 700, gain: 0.06 * v }); tone(T + 0.05, 180, 0.08, { f2: 90, gain: 0.25 * v }); }
function glitchS(T) { noise(T, 0.22, { type: 'highpass', f: 2500, gain: 0.3 }); tone(T, 60, 0.2, { type: 'square', gain: 0.05 }); tone(T + 0.05, 1900, 0.08, { type: 'square', gain: 0.035 }); }
function cut(T, v = 1) { SFX.whoosh(T - 0.12, 0.3 * v); tone(T, 52, 0.5, { f2: 34, gain: 0.4 * v }); }
function stab(T) { SFX.hit(T); SFX.stinger(T); tone(T, 46, 1.2, { f2: 32, gain: 0.45 }); }
function stepS(T, v = 1) { tone(T, 95, 0.1, { f2: 60, gain: 0.25 * v }); noise(T, 0.06, { type: 'lowpass', f: 700, gain: 0.15 * v }); }
function tickT(T0, a, b) { for (let t = a; t < b; t += 0.5) tick(T0 + t, ((t - a) / 0.5) % 2 < 1); }
function scheduleSound(T0) {
  if (!AC) return; bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => fn(T0 + t, ...a);
  drone(T0, 0.0, 171.0, 38, 0.8); drone(T0, 72.0, 137.5, 55, 0.35);
  // hook
  at(0.05, SFX.hit); at(0.05, tone, 41, 1.4, { f2: 33, gain: 0.45 }); at(0.3, glitchS);
  for (const m of ME) if (m.s === 'in') at(m.t, ping, m.t > 130 ? 0.7 : 1);
  for (const m of MUM) if (m.s === 'in') at(m.t, ping, 0.8);
  // typing and sending
  keys(T0, 22.2, 23.3); at(23.45, sendW); keys(T0, 64.1, 65.6); at(65.95, sendW); keys(T0, 164.1, 165.9); at(166.66, sendW);
  // cuts
  for (const c of [8.45, 15.85, 17.2, 29.9, 37.55, 55.2, 62.2, 70.95, 83.9, 87.0, 115.15, 116.45, 121.7, 124.0, 137.85, 143.9, 157.95]) at(c, cut, 0.5);
  // scares and stabs
  for (const s of [26.3, 72.2, 78.6, 101.7, 131.7, 136.16, 169.0]) at(s, stab);
  at(19.1, SFX.whoosh, 0.5); at(19.35, SFX.hit);
  at(33.15, SFX.hit); at(34.5, SFX.shimmer, 0.5); at(87.0, SFX.hit); at(88.4, SFX.shimmer, 0.5);   // rule chips
  at(38.95, tone, 880, 1.4, { type: 'triangle', f2: 1250, gain: 0.02, a: 0.3 }); at(40.4, SFX.shimmer, 0.6);
  at(42.7, SFX.hit); at(42.75, tone, 220, 0.25, { type: 'square', gain: 0.04 }); at(103.0, SFX.hit); at(104.8, SFX.hit); at(151.3, SFX.hit); at(151.35, tone, 180, 0.6, { type: 'square', f2: 90, gain: 0.05 });
  // choices: ticking timer, then the pick
  tickT(T0, 49.8, 52.2); at(52.25, SFX.pop); at(52.25, SFX.hit); tickT(T0, 111.3, 114.3); at(114.3, SFX.pop); at(114.3, SFX.hit);
  // eleven steps (the sixth is silent)
  for (const [a, n] of STEPS) if (n !== 6) at(a, stepS, 0.8); at(57.3, SFX.inhale, 0.7);
  at(62.85, click, 1.2);
  heart(T0, 27.7, 29.9, 90, 110, 0.5, 0.7); heart(T0, 49.7, 52.2, 110, 125, 0.5, 0.7); heart(T0, 83.9, 87.0, 100, 110, 0.5, 0.6);
  heart(T0, 92.2, 103.0, 110, 140, 0.6, 0.9); heart(T0, 111.3, 115.1, 130, 140, 0.7, 0.8); heart(T0, 132.5, 136.1, 70, 90, 0.7, 0.9);
  // tap... tap... tap (and every time the second one types)
  for (const a of [92.3, 93.18, 93.74, 96.3, 96.85, 97.4, 97.9, 108.1, 108.35]) at(a, tapK, a > 96 ? 0.7 : 1);
  for (let t = 79.0; t < 80.4; t += 0.09) at(t, noise, 0.03, { type: 'bandpass', f: 2600, q: 3, gain: 0.08 });   // lock rattle
  for (let t = 100.8; t < 102.4; t += 0.2) at(t, noise, 0.04, { type: 'bandpass', f: 3200, q: 4, gain: 0.12 }); at(102.4, click, 1.3);   // the lock turning
  for (const g of [72.2, 136.16, 152.75, 170.9]) at(g, glitchS);
  // reveal
  at(120.0, tone, 60, 2.5, { f2: 40, gain: 0.35, a: 0.4 }); at(120.7, SFX.boom); at(134.1, tone, 1500, 1.0, { type: 'triangle', f2: 1100, gain: 0.02, a: 0.2 });
  at(141.3, SFX.hit); at(142.8, tone, 49, 1.8, { f2: 36, gain: 0.3 });
  at(150.0, stab);
  // ending: the next night, the loop
  at(158.0, SFX.shimmer, 0.5); at(161.0, SFX.pop); at(167.5, tone, 660, 0.3, { gain: 0.04 }); at(171.0, SFX.whoosh, 0.6); at(171.15, ping);
}
