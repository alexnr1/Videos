// ======================================================= sound for The Haunted Mansion
function drive(T0, from, to, v = 1, bpm = 120, snare = true) {   // a dark driving pulse (original)
  const b = 60 / bpm, roots = [55, 55, 65.4, 49];
  for (let t = from, i = 0; t < to - 0.02; t += b / 4, i++) { const r = roots[Math.floor(i / 32) % 4];
    tone(T0 + t, i % 4 === 2 ? r * 2 : r, b * 0.22, { type: 'sawtooth', gain: 0.05 * v, lp: 650 });
    if (i % 4 === 0) tone(T0 + t, 110, 0.16, { f2: 40, gain: 0.3 * v });
    if (i % 2 === 1) noise(T0 + t, 0.03, { type: 'highpass', f: 7000, gain: 0.04 * v });
    if (snare && i % 8 === 4) noise(T0 + t, 0.14, { type: 'bandpass', f: 1800, q: 0.7, gain: 0.15 * v });
    if (i % 16 === 0) tone(T0 + t, r * 4 * 1.5, b * 2, { type: 'triangle', gain: 0.022 * v, a: 0.1 }); }
}
function wind(T0, from, to, v = 1) { for (let t = from; t < to - 0.1; t += 1.2) noise(T0 + t, 1.6, { f: 300 + 200 * Math.sin(t), f2: 600, q: 1.5, gain: 0.08 * v, a: 0.6 }); }
function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t !== null && t !== undefined && t >= 0 && t < END) fn(T0 + t, ...a); };
  // intro: wind, thunder, countdown
  wind(T0, 0, GO + 6, 1); dread(T0, 0, GO, 0.7);
  for (const l of [0.9, 3.95, 33.2]) { at(l, SFX.boom); at(l + 0.05, SFX.rumble, 1.4); }
  for (const a of [1.6, 2.6, 3.6]) { at(a, SFX.beep); at(a, SFX.heart); } at(GO, SFX.beep, 1); at(GO, SFX.creak, 0.7); at(GO + 0.05, SFX.clang); at(GO, SFX.whomp);
  // score
  drive(T0, GO, 20, 0.8, 116, false); drive(T0, 20, T_WIN - 6, 0.9, 122); drive(T0, T_WIN - 6, T_WIN, 1.05, 136);
  musicBox(T0, 30, 40, 0.5, 92); dread(T0, 40, T_WIN, 0.4);
  for (let t = GO + 0.3; t < T_WIN; t += 0.16) at(t, SFX.pat);
  // dangers
  HZ.forEach((h, j) => { const k = h.who, tc = HT[j];
    if (h.type === 'hand') { at(E[k].grab, SFX.crumble); at(E[k].grab + 0.03, SFX.gasp); at(E[k].out, SFX.thud); }
    if (h.type === 'chand') { at(tc - 1.1, SFX.creak, 0.6); at(tc - 0.5, SFX.tink); at(tc - 0.45, SFX.whoosh, 0.4, false); at(tc, SFX.crash); at(tc + 0.02, SFX.clang); at(tc + 0.1, SFX.tink); }
    if (h.type === 'shelf') { at(tc - 1.4, SFX.creak, 0.8); at(tc - 0.6, SFX.creak, 0.5); at(tc, SFX.crash); at(tc + 0.02, SFX.thud); at(tc + 0.05, SFX.crumble); }
    if (h.type === 'ghost') { at(tc - 1.0, SFX.wail, 1.3); at(tc - 0.3, SFX.whoosh, 0.35); at(tc, SFX.gasp); at(tc + 0.1, SFX.swoosh, 0.6); }
    if (h.type === 'trap') { at(E[k].out, SFX.crackS); at(E[k].out + 0.02, SFX.crunch); at(E[k].out + 0.1, SFX.fall, 0.9); }
    at(E[k].out + 0.12, SFX.stinger); });
  DECOYT.forEach(t => { at(t, SFX.crumble); });
  // the finish
  for (let t = T_WIN - 4; t < T_WIN; t += 0.55) at(t, SFX.heart);
  at(T_WIN, SFX.boom); at(T_WIN, SFX.hit); at(T_WIN + 0.05, SFX.fanfare); at(T_WIN + 0.1, SFX.cheer, 2.2);
  musicBox(T0, T_WIN + 1.0, END, 0.6, 96); wind(T0, T_WIN + 0.5, END, 0.6);
  at(FREEZE, SFX.whomp); at(FREEZE + 0.05, SFX.swoosh, 0.4);
}
