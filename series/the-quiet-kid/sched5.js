// ======================================================= sound for The Quiet Kid, Part 1 (all original, synthesized)
const NOTE = n => 440 * Math.pow(2, (n - 69) / 12);
function key(T, n, dur = 1.6, v = 1) {      // a soft piano-ish note
  const f = NOTE(n); tone(T, f, dur, { gain: 0.11 * v, a: 0.006 }); tone(T, f * 2, dur * 0.5, { type: 'triangle', gain: 0.025 * v, a: 0.004 }); tone(T, f * 3, dur * 0.22, { gain: 0.01 * v, a: 0.003 });
}
function pad(T, notes, dur, v = 1) { for (const n of notes) tone(T, NOTE(n), dur, { type: 'triangle', gain: 0.022 * v, a: dur * 0.35, lp: 1400 }); }
const SAD = [[45, [57, 60, 64]], [41, [57, 60, 65]], [48, [55, 60, 64]], [43, [55, 59, 62]]];     // Am F C G
const UP = [[41, [57, 60, 65]], [48, [55, 60, 64]], [43, [55, 59, 62]], [45, [57, 60, 64]]];      // F C G Am
const HOPE = [[48, [60, 64, 67]], [43, [59, 62, 67]], [45, [60, 64, 69]], [41, [60, 65, 69]]];    // C G Am F
function piano(T0, from, to, prog, bar, v = 1, notesPerBar = 4, padOn = true) {
  let i = 0; for (let t = from; t < to - 0.1; t += bar, i++) { const [b, ch] = prog[i % prog.length], st = bar / notesPerBar;
    key(T0 + t, b, bar * 1.4, v * 1.1); key(T0 + t, b + 12, bar, v * 0.5); if (padOn) pad(T0 + t, ch, bar * 1.05, v);
    const pat = [0, 1, 2, 1, 2, 0, 1, 2]; for (let k = 0; k < notesPerBar; k++) if (t + k * st < to - 0.05) key(T0 + t + k * st, ch[pat[k % pat.length]] + (k === notesPerBar - 1 && notesPerBar > 3 ? 12 : 0), st * 3, v * (k ? 0.62 : 0.8)); }
}
function melody(T0, from, notes, step, v = 1) { notes.forEach((n, i) => { if (n) key(T0 + from + i * step, n + 12, step * 2.5, v * 0.75); }); }
function murmur(T0, from, to, v = 1) { for (let t = from; t < to - 0.1; t += 0.35) { noise(T0 + t, 0.6, { type: 'bandpass', f: 380 + 260 * Math.random(), q: 1.4, gain: 0.05 * v, a: 0.2 });
  if (Math.random() < 0.3) tone(T0 + t, 180 + 120 * Math.random(), 0.18, { type: 'sawtooth', gain: 0.008 * v, lp: 700, f2: 150 + 100 * Math.random() }); } }
function bleeps(T0, from, to, v = 1) { for (let t = from; t < to; t += 0.23 + 0.2 * Math.random()) tone(T0 + t, [880, 1046, 1318, 1568][Math.floor(Math.random() * 4)], 0.06, { type: 'square', gain: 0.012 * v, lp: 3000 }); }
function softKick(T0, from, to, beat, v = 1) { for (let t = from; t < to - 0.05; t += beat) { tone(T0 + t, 90, 0.22, { f2: 45, gain: 0.22 * v }); } for (let t = from + beat / 2; t < to - 0.05; t += beat) noise(T0 + t, 0.05, { type: 'highpass', f: 7000, gain: 0.03 * v }); }
function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t !== null && t !== undefined && t >= 0 && t < END) fn(T0 + t, ...a); };
  const B = 1.05;                                      // one bar of piano
  // ---- hook: now, everyone plays his game
  murmur(T0, 0, 4.2, 1.1); bleeps(T0, 0.1, 4.1, 1);
  piano(T0, 0, 4.2, SAD, B, 0.9); at(3.1, SFX.whoosh, 0.25);
  // ---- 3 months earlier
  at(4.2, SFX.hit); at(4.22, SFX.whoosh, 0.8, false); at(4.3, key, 33, 2.5, 1.2);
  // ---- the cafeteria (past) + hallway: the sad theme
  piano(T0, 5.1, 17.6, SAD, B * 1.2, 0.95); melody(T0, 5.1 + B * 4.8, [64, 0, 62, 60, 59, 0, 57, 0, 60, 0, 59, 57, 55, 0, 57, 0], B * 0.3, 0.9);
  murmur(T0, 5.1, 11, 0.85); murmur(T0, 11, 17.6, 0.55);
  at(7.15, SFX.whoosh, 0.45); at(7.75, SFX.pat); at(7.76, SFX.tip, 1400); at(7.85, SFX.laughLow); at(8.05, SFX.snicker); at(8.35, SFX.laughHigh); at(8.9, SFX.snicker);
  for (let t = 11.1; t < 12.6; t += 0.31) at(t, SFX.step); for (let t = 11.2; t < 12.6; t += 0.33) at(t, SFX.step);
  at(12.55, SFX.thud); at(12.6, SFX.knock); at(12.62, SFX.swoosh, 0.6); at(12.7, SFX.page); at(12.85, SFX.page); at(13.0, SFX.page); at(12.6, SFX.gasp);
  at(12.5, SFX.say, 4, 520); at(13.2, SFX.laughLow);
  for (let t = 14.2; t < 14.8; t += 0.3) at(t, SFX.step); at(15.2, SFX.page); at(16.0, SFX.shimmer, 0.8); at(16.1, key, 76, 1.5, 0.6); at(16.4, key, 79, 1.5, 0.5);
  // ---- the bedroom at night: ticking clock, typing
  at(17.6, SFX.whoosh, 0.3, false); piano(T0, 17.6, 25, SAD, B * 1.2, 0.7, 4); pad(T0 + 17.6, [45, 52], 7.4, 1.5);
  for (let t = 17.7; t < 22; t += 1) at(t, SFX.tip, 2400);
  for (let t = 17.9; t < 24.9; t += 0.07 + 0.11 * Math.random()) if (Math.random() < 0.82) at(t, SFX.click);
  at(20.0, SFX.click); at(21.2, SFX.tink);
  softKick(T0, 22, 25, 0.63, 0.7); at(24.3, SFX.tension, 1.2);
  // ---- publish
  pad(T0 + 25, [57, 64, 69], 1.6, 1.2); at(25.2, SFX.whoosh, 0.4); at(25.6, SFX.tension, 0.95); at(26.5, SFX.click); at(26.52, SFX.thunk);
  at(27.4, SFX.shimmer, 1.2); at(27.4, SFX.ding); at(27.42, SFX.fanfare);
  // ---- it blows up: the hopeful theme
  piano(T0, 27.4, 33.4, HOPE, B, 1.05, 4); softKick(T0, 28.2, 33.4, 0.525, 0.8);
  melody(T0, 28.2, [72, 0, 74, 76, 0, 79, 76, 74, 72, 0, 74, 0, 76, 0, 0, 0], 0.2625, 0.8);
  for (const t of [28.4, 29.1, 29.8, 30.5]) { at(t, SFX.ding); at(t, SFX.buzz, 0.18); }
  at(30.5, SFX.cheer, 1.0);
  at(31.6, SFX.whoosh, 0.3); at(31.65, SFX.gasp); at(32.0, SFX.tweet); at(32.6, SFX.tweet); at(32.4, SFX.giggle);
  // ---- back at school: they love the game
  murmur(T0, 33.4, 39, 0.8); bleeps(T0, 33.5, 39, 1.2); piano(T0, 33.4, 39, UP, B, 0.8, 4); softKick(T0, 33.4, 39, 0.525, 0.5);
  at(34.4, SFX.say, 5, 560); at(35.4, SFX.say, 3, 600); at(36.7, SFX.say, 4, 680); at(37.95, SFX.whoosh, 0.6); at(38.4, key, 69, 2, 0.8); at(38.4, key, 76, 2, 0.6);
  // ---- the offer
  at(39, SFX.whomp); pad(T0 + 39, [45, 57, 64], 2.6, 1.3); at(39.25, SFX.buzz, 0.3); at(39.3, SFX.ding); at(39.9, SFX.hit); at(39.95, SFX.shimmer, 1.0); at(40.0, SFX.drumroll, 1.4);
  // ---- someone found out
  at(41.6, SFX.boom); dread(T0, 41.6, 46.4, 0.7); for (let t = 42.0; t < 46.3; t += 0.62) at(t, SFX.heart);
  at(41.7, SFX.page); at(43.0, SFX.gasp); at(43.8, SFX.stinger); at(44.6, SFX.whoosh, 0.5, false); at(45.0, SFX.tension, 1.3); at(46.3, SFX.boom); at(46.3, SFX.hit);
  // ---- end card
  at(FREEZE + 0.2, SFX.whomp); [[45, 0], [57, 0.05], [60, 0.1], [64, 0.15], [69, 0.6], [72, 1.1]].forEach(([n, d]) => at(FREEZE + 0.4 + d, key, n, 3, 1));
  pad(T0 + FREEZE + 0.4, [45, 57, 64], 3.4, 1.2);
}
