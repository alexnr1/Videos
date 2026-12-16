// ======================================================= sound for The Frozen Lake (clip starts OFF s into the race clock)
function hum2(T0, from, to, v = 1) { for (let t = from; t < to - 0.1; t += 0.5) { tone(T0 + t, 55, 0.6, { type: 'sawtooth', gain: 0.015 * v, lp: 260, a: 0.1 }); } for (let t = from; t < to - 0.1; t += 1.6) noise(T0 + t, 2.2, { type: 'bandpass', f: 500 + 300 * Math.sin(t), f2: 900, q: 3, gain: 0.09 * v, a: 0.9 }); }
function drive3(T0, from, to, v = 1, bpm = 128) {
  const b = 60 / bpm, roots = [55, 58.3, 49, 51.9];
  for (let t = from, i = 0; t < to - 0.02; t += b / 4, i++) { const r = roots[Math.floor(i / 32) % 4];
    tone(T0 + t, i % 4 === 2 ? r * 2 : r, b * 0.22, { type: 'sawtooth', gain: 0.05 * v, lp: 650 });
    if (i % 4 === 0) tone(T0 + t, 110, 0.16, { f2: 40, gain: 0.32 * v });
    if (i % 2 === 1) noise(T0 + t, 0.03, { type: 'highpass', f: 7000, gain: 0.04 * v });
    if (i % 8 === 4) noise(T0 + t, 0.14, { type: 'bandpass', f: 1800, q: 0.7, gain: 0.15 * v });
    if (i % 16 === 0) tone(T0 + t, r * 4 * 1.498, b * 2, { type: 'triangle', gain: 0.02 * v, a: 0.1 }); }
}
function ghostWhoosh(T, d) { noise(T, d, { f: 900, f2: 250, q: 1.2, gain: 0.4, a: d * 0.7 }); tone(T, 90, d + 0.3, { type: 'sawtooth', f2: 45, gain: 0.08, lp: 400, a: 0.1 }); }
function howl(T) { noise(T, 1.8, { type: 'bandpass', f: 700, f2: 1400, q: 8, gain: 0.16, a: 0.7 }); tone(T, 520, 1.6, { type: 'sine', f2: 760, gain: 0.02, a: 0.6 }); }
function tinkle(T) { for (let i = 0; i < 4; i++) tone(T + i * 0.07, 2400 + 400 * i, 0.5, { type: 'sine', gain: 0.03, a: 0.003 }); }
function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t !== null && t !== undefined && t - OFF >= 0 && t - OFF < END) fn(T0 + t - OFF, ...a); };
  hum2(T0, 0, T_WIN + 1 - OFF, 1); at(OFF, SFX.boom); at(OFF, SFX.stinger); at(OFF, SFX.roar); at(OFF + 0.05, howl);
  for (let t = OFF + 1.5; t < T_WIN; t += 3.1) at(t, howl); for (let t = OFF + 0.8; t < T_WIN; t += 2.7) at(t, tinkle);
  for (const t of [10.4, 22.6]) { at(t, SFX.creak, 1.0); at(t + 0.1, SFX.crackS); at(t + 0.2, SFX.rumble, 0.7); }
  drive3(T0, 0, 12 - OFF, 0.85, 126); drive3(T0, 12 - OFF, 26 - OFF, 0.95, 132); drive3(T0, 26 - OFF, T_WIN - 5 - OFF, 1.0, 138); drive3(T0, T_WIN - 5 - OFF, T_WIN - OFF, 1.1, 148);
  for (let t = OFF + 0.1; t < T_WIN; t += 0.16) at(t, SFX.pat); for (let t = OFF + 0.1; t < T_WIN; t += 0.32) noise(T0 + t - OFF, 0.05, { type: 'highpass', f: 3000, gain: 0.03 });
  HZ.forEach(h => { const tc = h.t;
    if (h.type === 'bomb') { at(Math.max(OFF, tc - h.fly), ghostWhoosh, h.fly + 0.1); at(Math.max(OFF, tc - h.fly) + 0.1, SFX.growl); if (h.who !== 'miss') { at(tc - 0.3, SFX.gasp); at(tc, SFX.scream, 0.7); at(tc, SFX.whomp); at(tc + 0.15, SFX.roar); } else { at(tc, SFX.whoosh, 0.3); at(tc + 0.15, SFX.ooh); } }
    if (h.type === 'geyser') { at(tc - 0.9, SFX.crackS); at(tc - 0.6, SFX.gasp); at(tc - 0.45, SFX.crackS); at(tc - 0.1, SFX.crunch); at(tc, SFX.splash); at(tc + 0.05, tinkle); at(tc + 0.1, SFX.scream, 0.6); at(tc + 0.7, SFX.plop); }
    if (h.type === 'plank') { at(tc - 0.6, SFX.creak, 0.5); at(tc - 0.05, SFX.crackS); at(tc, SFX.crunch); at(tc + 0.05, SFX.scream, 0.8); at(tc + 0.9, SFX.thud); }
    if (h.type === 'stal') { at(tc - 1.2, SFX.crackS); at(tc - 0.9, tinkle); at(tc - 0.4, SFX.gasp); at(tc - 0.35, SFX.whoosh, 0.3, false); at(tc, SFX.crash); at(tc + 0.02, tinkle); at(tc + 0.03, SFX.thud); at(tc + 0.05, SFX.crunch); }
    if (h.type === 'flow') { at(tc - 1.4, SFX.thud); at(tc - 1.3, SFX.ow); at(tc - 1.0, SFX.rumble, 1.2); at(tc - 0.6, SFX.whoosh, 0.5); at(tc - 0.2, SFX.scream, 0.5); at(tc, SFX.whomp); }
    if (h.who !== 'miss') at(tc + 0.12, SFX.stinger); });
  for (let t = 24; t < T_WIN; t += 1.1) at(t, SFX.rumble, 0.6);
  for (let t = T_WIN - 4; t < T_WIN; t += 0.5) at(t, SFX.heart);
  at(T_WIN, SFX.boom); at(T_WIN, SFX.hit); at(T_WIN + 0.05, SFX.fanfare); at(T_WIN + 0.1, SFX.cheer, 2.2); at(T_WIN + 0.2, SFX.shimmer, 1.2);
  showTune(T0, T_WIN + 0.8 - OFF, END, 0.5, 120); hum2(T0, T_WIN + 1 - OFF, END, 0.5);
  at(FREEZE, SFX.whomp); at(FREEZE + 0.05, SFX.swoosh, 0.4);
}
