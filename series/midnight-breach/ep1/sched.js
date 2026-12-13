// ======================================================= sound for MIDNIGHT BREACH #1 (voice is mixed in afterwards)
function wind(T0, from, to, v = 1) { for (let t = from; t < to - 0.1; t += 0.6) noise(T0 + t, 1.0, { type: 'lowpass', f: 300 + 90 * Math.sin(t * 0.7), gain: 0.06 * v, a: 0.35 }); }
function scheduleSound(T0) {
  if (!AC) return;
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t >= 0 && t < END) fn(T0 + t, ...a); };
  // 1) the breach wheel
  at(0, T => noise(T, LAND, { f: 250, f2: 4200, q: 0.8, gain: 0.22, a: LAND * 0.9 }));
  at(0, SFX.whomp);
  let last = 0; for (let t = 0; t < LAND; t += 1 / 400) { const seg = Math.floor(-wheelAngle(t) / 18); if (t > 0 && seg !== last) at(t, SFX.click); last = seg; }
  at(LAND, SFX.slam); at(LAND, SFX.boom); at(LAND + 0.02, SFX.siren, T1 - LAND + 0.5);
  at(STAMP, SFX.hit); at(STAMP, SFX.stinger);
  // 2) the threat
  dread(T0, T1, T7, 0.75); wind(T0, T1, T7, 1);
  at(T1, SFX.clang); at(T1, SFX.whomp);
  for (let t = T1 + 0.4; t < T2; t += 0.85) at(t, SFX.heart);
  at(T2 + 0.05, T => tone(T, 110, 0.3, { type: 'sawtooth', f2: 420, gain: 0.07, lp: 900 }));   // spring heels
  at(T2 + 0.35, SFX.swoosh, 1.1); at(T2 + 1.4, SFX.swoosh, 0.9);
  at(T3, SFX.whomp); at(FIRE - 0.05, SFX.stinger); at(FIRE, SFX.growl);
  at(FLAME, SFX.roar); at(FLAME, T => noise(T, 1.6, { type: 'bandpass', f: 260, f2: 1600, q: 0.5, gain: 0.55, a: 0.08 })); at(FLAME + 0.1, SFX.sizzle);
  at(T4, SFX.whomp); at(SL1 - 0.03, SFX.scratch); at(SL1 - 0.03, SFX.swoosh, 0.2); at(SL2 - 0.03, SFX.scratch); at(SL2, SFX.clang);
  // 3) the street: do you run?
  for (let t = T5 + 0.2; t < WRONG - 0.4; t += 0.62) at(t, SFX.heart);
  at(WRONG - 0.36, SFX.swoosh, 0.36); at(WRONG, SFX.slam); at(WRONG, SFX.boom); at(WRONG, SFX.stinger);
  at(WRONG + 0.55, T => tone(T, 110, 0.3, { type: 'sawtooth', f2: 420, gain: 0.07, lp: 900 })); at(WRONG + 0.6, SFX.swoosh, 1.2);
  // 4) the lantern
  at(T6, SFX.whomp); at(T6, SFX.hiss, T7 - T6);
  at(LIGHT - 0.25, T => noise(T, 0.3, { f: 400, f2: 3000, q: 1, gain: 0.3, a: 0.25 })); at(LIGHT, SFX.shimmer, 1.2); at(LIGHT, SFX.whomp);
  for (let t = LIGHT; t < T7 - 0.2; t += 2.4) pad(T0 + t, [45, 52, 57, 60], 3.0, 1.4);
  at(SCREAM, SFX.hit); at(SCREAM + 0.05, SFX.growl);
  for (let i = 0; i < 4; i++) at(LAMPS + i * 0.16, SFX.click);
  at(s('l11') + 0.3, SFX.swoosh, 1.4); at(DARK - 0.2, SFX.rumble, 1.2);
  // 5) finale: contained... for now
  at(SEAL, SFX.slam); at(SEAL, SFX.boom); at(SEAL + 0.05, T => tone(T, 41, END - SEAL, { gain: 0.25, a: 0.3 }));
  at(EYES, SFX.stinger); at(EYES, SFX.hit); at(EYES, T => noise(T, 0.6, { f: 3400, f2: 1800, q: 5, gain: 0.25, a: 0.01 }));
  for (let t = EYES + 0.35; t < END; t += 0.55) at(t, SFX.heart);
  at(EYES + 0.2, T => noise(T, END - EYES, { type: 'lowpass', f: 220, gain: 0.22, a: 0.2 }));
}
