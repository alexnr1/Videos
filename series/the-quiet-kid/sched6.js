function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t !== null && t !== undefined && t >= 0 && t < END) fn(T0 + t, ...a); };
  const B = 1.05;
  // ---- Jake comes over
  murmur(T0, 0, 6.4, 0.9); piano(T0, 0, 11.4, SAD, B, 0.85); softKick(T0, 0.4, 6.4, 0.525, 0.45);
  for (let t = 0.05; t < 1.2; t += 0.3) at(t, SFX.step); at(1.3, SFX.slam); at(1.35, SFX.gasp);
  at(0.5, SFX.say, 5, 520); at(2.7, SFX.say, 5, 500); at(2.9, SFX.snicker); at(4.6, SFX.tension, 1.6);
  // ---- put me in your game / you're already in it
  at(6.4, SFX.whoosh, 0.4); at(6.6, SFX.say, 7, 540); dread(T0, 8.9, 11.4, 0.7); at(9.3, SFX.stinger); at(9.35, key, 45, 2.5, 1.1);
  // ---- the boss
  at(11.4, SFX.whoosh, 0.5); at(11.5, SFX.tap || SFX.click); for (let t = 11.6; t < 16.5; t += 0.21) at(t, SFX.tink); at(12.0, SFX.rumble, 1.4); at(12.2, SFX.roar);
  softKick(T0, 11.4, 16.6, 0.42, 0.9); bleeps(T0, 11.6, 16.5, 1.3); at(13.5, SFX.boom); at(13.6, SFX.zap); at(13.6, SFX.shimmer, 1.2); at(15.0, SFX.zap);
  // ---- OHHH
  at(16.6, SFX.ooh); at(16.7, SFX.cheer, 1.6); at(16.8, SFX.laughLow); at(17.1, SFX.laughHigh); at(17.5, SFX.clap); at(17.8, SFX.clap); at(18.2, SFX.snicker);
  piano(T0, 16.6, 19.8, UP, B, 0.9); softKick(T0, 16.6, 19.8, 0.525, 0.8);
  // ---- PA
  at(19.8, SFX.buzz, 0.35); at(19.85, SFX.ding); at(20.2, SFX.say, 9, 360); at(22.4, SFX.gasp); murmur(T0, 22.4, 24.2, 0.5); pad(T0 + 19.8, [45, 52, 57], 4.4, 1.2);
  // ---- the office
  at(24.2, SFX.creak); at(24.3, SFX.knock); piano(T0, 24.2, 34.6, HOPE, B * 1.15, 0.85); at(25.0, SFX.say, 4, 300); at(27.0, SFX.say, 4, 620); at(29.0, SFX.say, 3, 600);
  at(30.6, SFX.page); at(31.0, SFX.shimmer, 1.2); at(31.05, SFX.ding); at(32.8, SFX.tension, 1.8);
  // ---- the text
  at(34.6, SFX.whomp); at(34.9, SFX.buzz, 0.5); at(34.92, SFX.ding); dread(T0, 34.6, 41.8, 0.9); for (let t = 35.0; t < 41.6; t += 0.6) at(t, SFX.heart);
  at(36.8, SFX.buzz, 0.5); at(36.82, SFX.ding); at(37.0, SFX.stinger); at(39.4, SFX.boom); at(39.5, SFX.gasp);
  // ---- end card
  at(FREEZE + 0.2, SFX.whomp); [[45, 0], [57, 0.05], [60, 0.1], [64, 0.15], [69, 0.6], [72, 1.1]].forEach(([n, d]) => at(FREEZE + 0.4 + d, key, n, 3, 1));
  pad(T0 + FREEZE + 0.4, [45, 57, 64], 3.4, 1.2);
}
