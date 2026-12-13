function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t !== null && t !== undefined && t >= 0 && t < END) fn(T0 + t, ...a); };
  const B = 1.05;
  dread(T0, 0, 4.2, 0.8); for (let t = 0.1; t < 4.1; t += 0.6) at(t, SFX.heart); at(0.05, SFX.buzz, 0.4); at(2.3, SFX.page);
  piano(T0, 4.2, 13.8, SAD, B * 1.15, 0.8); at(4.6, SFX.say, 4, 520); at(6.8, SFX.stinger); at(7.1, SFX.say, 5, 560); at(8.8, SFX.creak);
  for (let t = 9.5; t < 11.0; t += 0.32) at(t, SFX.step); at(11.0, SFX.buzz, 0.4); at(11.02, SFX.ding); murmur(T0, 9.4, 13.8, 0.4);
  at(13.8, SFX.whoosh, 0.4); dread(T0, 13.8, 18.6, 0.9); for (let t = 15.8; t < 17.0; t += 0.35) at(t, SFX.step); at(17.1, SFX.boom); at(17.2, SFX.stinger); at(17.25, SFX.gasp);
  dread(T0, 18.6, 21.7, 0.55); at(19.9, SFX.heart); at(20.5, SFX.heart); at(21.1, SFX.heart);
  at(18.9, SFX.say, 3, 380); pad(T0 + 18.6, [45, 52, 57], 2.8, 1.2);
  piano(T0, 21.4, 31.4, SAD, B * 1.3, 0.75, 3); melody(T0, 21.6, [64, 0, 62, 60, 0, 59, 57, 0], B * 0.65, 0.7);
  at(21.6, SFX.say, 4, 380); at(24.2, SFX.say, 5, 360); at(27.0, SFX.page); at(27.1, SFX.whoosh, 0.4);
  at(31.4, SFX.page); at(31.5, SFX.tension, 1.4); at(32.6, SFX.scribble, 0.6); at(33.0, SFX.stinger); dread(T0, 31.4, 40.2, 0.8); for (let t = 33.2; t < 40.1; t += 0.55) at(t, SFX.heart);
  at(36.6, SFX.boom); at(36.7, SFX.gasp);
  at(40.2, SFX.whoosh, 0.3); piano(T0, 40.2, 44.2, HOPE, B, 0.8); at(40.4, SFX.say, 4, 400);
  at(FREEZE + 0.2, SFX.whomp); [[45, 0], [57, 0.05], [60, 0.1], [64, 0.15], [69, 0.6], [72, 1.1]].forEach(([n, d]) => at(FREEZE + 0.4 + d, key, n, 3, 1));
  pad(T0 + FREEZE + 0.4, [45, 57, 64], 3.4, 1.2);
}
