// ======================================================= sound for The Facility
function drive(T0, from, to, v = 1, bpm = 128, snare = true) {   // a dark driving pulse (original)
  const b = 60 / bpm, roots = [55, 55, 65.4, 49];
  for (let t = from, i = 0; t < to - 0.02; t += b / 4, i++) { const r = roots[Math.floor(i / 32) % 4];
    tone(T0 + t, i % 4 === 2 ? r * 2 : r, b * 0.22, { type: 'sawtooth', gain: 0.055 * v, lp: 700 });
    if (i % 4 === 0) { tone(T0 + t, 110, 0.16, { f2: 40, gain: 0.32 * v }); }
    if (i % 2 === 1) noise(T0 + t, 0.03, { type: 'highpass', f: 7000, gain: 0.05 * v });
    if (snare && i % 8 === 4) noise(T0 + t, 0.14, { type: 'bandpass', f: 1800, q: 0.7, gain: 0.16 * v });
    if (i % 16 === 0) tone(T0 + t, r * 4 * 1.5, b * 2, { type: 'triangle', gain: 0.025 * v, a: 0.1 }); }
}
function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t !== null && t !== undefined && t >= 0 && t < END) fn(T0 + t, ...a); };
  // intro: drone, heartbeat, countdown
  dread(T0, 0, GO, 0.8); for (let t = 0.3; t < GO; t += 0.8) { at(t, SFX.heart); }
  for (const a of [1.5, 2.5, 3.5]) at(a, SFX.beep); at(GO, SFX.beep, 1); at(GO, SFX.boom); at(GO + 0.02, SFX.whomp);
  // score
  drive(T0, GO, 14, 0.8, 124, false); drive(T0, 14, STAGES[3][2], 0.9, 128); drive(T0, STAGES[3][2], E.sep.door0, 1.0, 136); drive(T0, E.sep.door0, T_WIN, 1.1, 150);
  dread(T0, STAGES[4][2], E.sep.door0, 0.6);
  // stage cards
  OPEN.forEach(o => { at(o - 1.2, SFX.beep); at(o - 0.6, SFX.beep); at(o, SFX.beep, 1); at(o, SFX.whomp); at(o + 0.02, SFX.swoosh, 0.3); });
  for (const s of STAGES) { at(s[2], SFX.whomp); at(s[2], SFX.swoosh, 0.35); }
  // the floor collapses
  at(5.2, SFX.crackS); at(5.25, SFX.rumble, (CL_END + 820) / 135);
  for (let s = -1024; s <= CL_END - TILE; s += TILE) { const tf = 5.2 + (s + TILE + 820) / 135; if (tf < 16 && tf > 5.25) at(tf, SFX.crumble); }
  at(8.0, SFX.thud); at(8.05, SFX.gasp);
  // lasers: hum while on, near the pack
  for (const g of LAS) { const a = leadT(g.s - 500), b2 = Math.max(...LINEUP.map(k => crossT(k, g.s + 60) ?? (E[k].out ?? 0)));
    for (let t = Math.ceil(a); t < b2; t += 0.05) { const on = lOn(g, t), was = lOn(g, t - 0.05); if (on && !was) { at(t, SFX.click); at(t, SFX.buzz, LP - LOFF); } if (!on && was) at(t, SFX.click); } }
  // crushers: every slam while the pack is near
  for (const c of CRU) { const a = leadT(c.s - 500), b2 = Math.max(...LINEUP.map(k => crossT(k, c.s + 60) ?? (E[k].out ?? 0)));
    for (let t = a; t < b2 + 1; t += 1 / 60) { const u = cU(c, t), up = cU(c, t - 1 / 60); if (u >= 1.42 && up < 1.42) { at(t, SFX.slam); at(t, SFX.clang); } if (u >= 1.95 && up < 1.95) at(t, SFX.creak, 0.45); } }
  // the gap
  for (const k of LINEUP) { const tj = crossT(k, G0 - 12); if (tj !== null && (E[k].out === undefined || tj < E[k].out)) at(tj, SFX.whoosh, 0.25); }
  at(E.nov.wait, SFX.gasp); at(E.mar.teeter, SFX.thud); at(E.mar.teeter + 0.05, SFX.creak, 0.6);
  // the door
  at(DOOR.c0, SFX.siren, DOOR.c1 - DOOR.c0 + 0.6); at(DOOR.c0, SFX.rumble, DOOR.c1 - DOOR.c0); at(DOOR.c1, SFX.slam); at(DOOR.c1, SFX.boom); at(DOOR.c1 + 0.02, SFX.clang);
  for (const k of ['jul', 'apr']) if (E[k].door !== undefined) for (let t = E[k].door + 0.2; t < DOOR.drop - 0.1; t += 0.35) at(t, SFX.knock);
  at(DOOR.drop - 0.1, SFX.crackS); at(DOOR.drop, SFX.crumble);
  // eliminations
  for (const k of OUT_ORDER) { const t = OUT_AT[k], h = E[k].how;
    if (h === 'zap') { at(t, SFX.zap); at(t, SFX.sizzle); at(t + 0.02, SFX.hit); }
    else if (h === 'crush') { at(t, SFX.crash); at(t + 0.1, SFX.fall, 0.9); }
    else { at(t, SFX.fall, 1.0); }
    at(t + 0.15, SFX.stinger); }
  // the finish
  for (let t = E.sep.door0 + 0.4; t < T_WIN; t += 0.6) at(t, SFX.heart);
  at(T_WIN, SFX.boom); at(T_WIN, SFX.hit); at(T_WIN + 0.05, SFX.fanfare); at(T_WIN + 0.1, SFX.cheer, 2.2);
  musicBox(T0, T_WIN + 1.2, END, 0.6, 96); dread(T0, T_WIN + 0.3, END, 0.35);
  at(FREEZE, SFX.whomp); at(FREEZE + 0.05, SFX.swoosh, 0.4);
}
