// ======================================================= sound for The Pirate Ship
function seaBed(T0, from, to, v = 1) { for (let t = from; t < to - 0.1; t += 0.5) { noise(T0 + t, 0.9, { type: 'lowpass', f: 260 + 120 * Math.sin(t * 0.8), gain: (0.12 + 0.06 * Math.sin(t * 0.9)) * v, a: 0.3 }); } }
function drive2(T0, from, to, v = 1, bpm = 128) {
  const b = 60 / bpm, roots = [55, 55, 65.4, 49];
  for (let t = from, i = 0; t < to - 0.02; t += b / 4, i++) { const r = roots[Math.floor(i / 32) % 4];
    tone(T0 + t, i % 4 === 2 ? r * 2 : r, b * 0.22, { type: 'sawtooth', gain: 0.05 * v, lp: 700 });
    if (i % 4 === 0) tone(T0 + t, 110, 0.16, { f2: 40, gain: 0.32 * v });
    if (i % 2 === 1) noise(T0 + t, 0.03, { type: 'highpass', f: 7000, gain: 0.04 * v });
    if (i % 8 === 4) noise(T0 + t, 0.14, { type: 'bandpass', f: 1800, q: 0.7, gain: 0.15 * v });
    if (i % 16 === 0) tone(T0 + t, r * 4 * 1.5, b * 2, { type: 'triangle', gain: 0.022 * v, a: 0.1 }); }
}
function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t !== null && t !== undefined && t >= 0 && t < END) fn(T0 + t, ...a); };
  seaBed(T0, 0, T_WIN + 1, 0.9); at(0, SFX.boom); at(0.05, SFX.rumble, 1.2);
  for (const t of [2.2, 7.7, 13.0, 19.4, 23.0, 27.0]) at(t, SFX.creak, 0.6);
  drive2(T0, 0, 12, 0.85, 124); drive2(T0, 12, 26, 0.95, 130); drive2(T0, 26, T_WIN - 5, 1.0, 136); drive2(T0, T_WIN - 5, T_WIN, 1.1, 146);
  for (let t = 0.1; t < T_WIN; t += 0.16) at(t, SFX.pat);
  HZ.forEach(h => { const tc = h.t;
    if (h.type === 'bomb') { at(tc - h.fly, SFX.boom); at(tc - h.fly + 0.1, SFX.fall, h.fly - 0.1); if (h.who !== 'miss') at(tc - 0.3, SFX.gasp); at(tc, SFX.crash); at(tc, SFX.boom); at(tc + 0.05, SFX.crunch); if (h.who === 'miss') at(tc + 0.15, SFX.ooh); }
    if (h.type === 'geyser') { at(tc - 0.9, SFX.creak, 0.8); at(tc - 0.6, SFX.gasp); at(tc - 0.5, SFX.rumble, 0.6); at(tc, SFX.crunch); at(tc, SFX.splash); at(tc + 0.05, SFX.whoosh, 0.5); at(tc + 0.1, SFX.scream, 0.6); at(tc + 0.9, SFX.slurp); }
    if (h.type === 'plank') { at(tc - 0.6, SFX.creak, 0.5); at(tc - 0.05, SFX.crackS); at(tc, SFX.crunch); at(tc + 0.05, SFX.scream, 0.6); at(tc + 0.5, SFX.splash); }
    if (h.type === 'stal') { at(tc - 1.2, SFX.creak, 0.7); at(tc - 0.4, SFX.gasp); at(tc - 0.35, SFX.whoosh, 0.3, false); at(tc, SFX.crash); at(tc + 0.03, SFX.thud); at(tc + 0.05, SFX.crunch); }
    if (h.type === 'flow') { at(tc - 1.4, SFX.thud); at(tc - 1.3, SFX.ow); at(tc - 1.0, SFX.rumble, 1.2); at(tc - 0.2, SFX.scream, 0.5); at(tc, SFX.splash); at(tc + 0.05, SFX.blorp, 1.4); }
    if (h.who !== 'miss') at(tc + 0.12, SFX.stinger); });
  for (let t = 24; t < T_WIN; t += 1.3) at(t, SFX.splash);
  for (let t = T_WIN - 4; t < T_WIN; t += 0.5) at(t, SFX.heart);
  at(T_WIN, SFX.boom); at(T_WIN, SFX.hit); at(T_WIN + 0.05, SFX.fanfare); at(T_WIN + 0.1, SFX.cheer, 2.2); at(T_WIN + 0.2, SFX.shimmer);
  showTune(T0, T_WIN + 0.8, END, 0.55, 120); seaBed(T0, T_WIN + 1, END, 0.5);
  at(FREEZE, SFX.whomp); at(FREEZE + 0.05, SFX.swoosh, 0.4);
}
