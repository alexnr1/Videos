// ======================================================= sound for The Burning Castle (zodiac) (clip starts OFF s into the race clock)
function hum2(T0, from, to, v = 1) { for (let t = from; t < to - 0.1; t += 0.5) { tone(T0 + t, 60, 0.6, { type: 'sawtooth', gain: 0.02 * v, lp: 300, a: 0.1 }); noise(T0 + t, 0.9, { type: 'lowpass', f: 240, gain: 0.07 * v, a: 0.3 }); } }
function drive3(T0, from, to, v = 1, bpm = 128) {
  const b = 60 / bpm, roots = [55, 58.3, 49, 51.9];
  for (let t = from, i = 0; t < to - 0.02; t += b / 4, i++) { const r = roots[Math.floor(i / 32) % 4];
    tone(T0 + t, i % 4 === 2 ? r * 2 : r, b * 0.22, { type: 'sawtooth', gain: 0.05 * v, lp: 650 });
    if (i % 4 === 0) tone(T0 + t, 110, 0.16, { f2: 40, gain: 0.32 * v });
    if (i % 2 === 1) noise(T0 + t, 0.03, { type: 'highpass', f: 7000, gain: 0.04 * v });
    if (i % 8 === 4) noise(T0 + t, 0.14, { type: 'bandpass', f: 1800, q: 0.7, gain: 0.15 * v });
    if (i % 16 === 0) tone(T0 + t, r * 4 * 1.498, b * 2, { type: 'triangle', gain: 0.02 * v, a: 0.1 }); }
}
function ghostWhoosh(T, d) { noise(T, d, { f: 700, f2: 250, q: 1.0, gain: 0.35, a: d * 0.7 }); for (let k = 0; k < d; k += 0.14) SFX.flap(T + k); SFX.roar(T + d * 0.3); }
function crackle(T0, from, to) { for (let t = from; t < to; t += 0.07) if (Math.random() < 0.45) noise(T0 + t, 0.02, { type: 'highpass', f: 3000 + 2000 * Math.random(), gain: 0.06 * Math.random() }); }
function ping(T) { tone(T, 1320, 1.1, { type: 'sine', gain: 0.07, a: 0.005 }); tone(T + 0.35, 1320, 0.6, { type: 'sine', gain: 0.025, a: 0.005 }); }
function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t !== null && t !== undefined && t - OFF >= 0 && t - OFF < END) fn(T0 + t - OFF, ...a); };
  hum2(T0, 0, T_WIN + 1 - OFF, 1); at(OFF, SFX.boom); at(OFF, SFX.stinger); at(OFF + 0.05, SFX.roar); crackle(T0, 0, T_WIN + 1 - OFF);
  
  for (const t of [5.0, 10.4, 16.0, 22.6, 27.0]) { at(t, SFX.creak, 1.0); at(t + 0.2, SFX.crumble); at(t + 0.4, SFX.sizzle); }
  drive3(T0, 0, 12 - OFF, 0.85, 126); drive3(T0, 12 - OFF, 26 - OFF, 0.95, 132); drive3(T0, 26 - OFF, T_WIN - 5 - OFF, 1.0, 138); drive3(T0, T_WIN - 5 - OFF, T_WIN - OFF, 1.1, 148);
  for (let t = OFF + 0.1; t < T_WIN; t += 0.16) at(t, SFX.pat);
  HZ.forEach(h => { const tc = h.t;
    if (h.type === 'bomb') { at(Math.max(OFF, tc - h.fly), ghostWhoosh, h.fly + 0.1); if (h.who !== 'miss') { at(tc - 0.3, SFX.gasp); at(tc, SFX.scream, 0.7); at(tc, SFX.whomp); at(tc + 0.1, SFX.roar); } else { at(tc, SFX.whoosh, 0.3); at(tc + 0.15, SFX.ooh); } }
    if (h.type === 'geyser') { at(tc - 0.9, SFX.creak, 0.8); at(tc - 0.6, SFX.gasp); at(tc - 0.5, SFX.rumble, 0.6); at(tc - 0.1, SFX.crunch); at(tc, SFX.whoosh, 0.5); at(tc, SFX.sizzle); at(tc + 0.1, SFX.scream, 0.6); at(tc + 0.7, SFX.thud); }
    if (h.type === 'plank') { at(tc - 0.6, SFX.creak, 0.5); at(tc - 0.05, SFX.crackS); at(tc, SFX.crumble); at(tc + 0.05, SFX.scream, 0.8); at(tc + 0.55, SFX.sizzle); }
    if (h.type === 'stal') { at(tc - 1.2, SFX.buzz, 0.5); at(tc - 0.4, SFX.gasp); at(tc - 0.35, SFX.whoosh, 0.3, false); at(tc, SFX.crash); at(tc + 0.03, SFX.thud); at(tc + 0.05, SFX.tink); at(tc + 0.12, SFX.tink); }
    if (h.type === 'flow') { at(tc - 1.4, SFX.thud); at(tc - 1.3, SFX.ow); at(tc - 1.0, SFX.rumble, 1.2); at(tc - 0.6, SFX.whoosh, 0.6); at(tc - 0.2, SFX.scream, 0.5); at(tc, SFX.sizzle); }
    if (h.who !== 'miss') at(tc + 0.12, SFX.stinger); });
  for (let t = 24; t < T_WIN; t += 1.1) at(t, SFX.rumble, 0.6);
  for (let t = T_WIN - 4; t < T_WIN; t += 0.5) at(t, SFX.heart);
  at(T_WIN, SFX.boom); at(T_WIN, SFX.hit); at(T_WIN + 0.05, SFX.fanfare); at(T_WIN + 0.1, SFX.cheer, 2.2); at(T_WIN + 0.2, SFX.shimmer, 1.2);
  showTune(T0, T_WIN + 0.8 - OFF, END, 0.5, 120); hum2(T0, T_WIN + 1 - OFF, END, 0.5);
  at(FREEZE, SFX.whomp); at(FREEZE + 0.05, SFX.swoosh, 0.4);
}
