function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t !== null && t !== undefined && t >= 0 && t < END) fn(T0 + t, ...a); };
  const B = 1.05;
  at(0, SFX.tension, 0.35); at(0.35, SFX.boom); at(0.36, SFX.knock); at(0.38, SFX.hit); at(0.4, SFX.stinger); at(0.55, SFX.ooh);
  dread(T0, 0.4, 9.0, 0.8); at(3.4, SFX.whoosh, 0.4); at(3.9, SFX.say, 4, 380); at(6.4, SFX.say, 4, 380); at(7.6, SFX.snicker); at(7.9, SFX.stinger);
  at(9.0, SFX.whoosh, 0.3); piano(T0, 9.0, 12.6, SAD, B * 1.2, 0.7, 3); for (let t = 9.4; t < 12.4; t += 0.65) at(t, SFX.heart);
  at(12.6, SFX.slam); at(12.65, SFX.boom); at(12.7, SFX.gasp); at(13.3, SFX.hit); at(13.32, SFX.stinger); at(13.9, SFX.say, 2, 520);
  piano(T0, 14.6, 20.8, HOPE, B, 0.8); at(15.3, SFX.say, 5, 300); at(18.4, SFX.say, 5, 300);
  at(20.8, SFX.page); at(21.3, SFX.stamp || SFX.thud); at(21.32, SFX.hit); dread(T0, 20.8, 25.6, 0.7);
  at(23.6, SFX.whoosh, 0.3); at(23.9, SFX.say, 3, 520); at(25.0, SFX.click);
  at(25.6, SFX.boom); at(25.7, SFX.say, 6, 440); for (let t = 26.0; t < 29.4; t += 0.35) at(t, SFX.pop); drive(T0, 25.6, 29.6);
  at(29.6, SFX.gasp); at(29.65, SFX.ooh); at(30.2, SFX.tension, 1.2); at(31.5, SFX.say, 5, 260); for (let t = 30.0; t < 33.8; t += 0.5) at(t, SFX.heart);
  at(34.0, SFX.tension, 0.3); at(34.3, SFX.boom); at(34.31, SFX.knock); at(34.33, SFX.hit); at(34.4, SFX.fanfare); at(34.5, SFX.cheer, 2.6); at(34.6, SFX.shimmer, 1.2);
  piano(T0, 34.3, 41.4, HOPE, B * 0.9, 0.9);
  at(37.6, SFX.whoosh, 0.3); at(37.9, SFX.ding); at(38.9, SFX.ding); at(39.4, SFX.shimmer, 0.8);
  at(41.4, SFX.whoosh, 0.4); dread(T0, 41.4, 44.6, 1.0); at(41.9, SFX.buzz, 0.4); at(41.95, SFX.ding); at(42.5, SFX.stinger); at(42.55, SFX.gasp);
  at(FREEZE + 0.2, SFX.whomp); [[45, 0], [57, 0.05], [60, 0.1], [64, 0.15], [69, 0.6], [72, 1.1]].forEach(([n, d]) => at(FREEZE + 0.4 + d, key, n, 3, 1));
  pad(T0 + FREEZE + 0.4, [45, 57, 64], 3.4, 1.2);
}
function drive(T0, from, to) { for (let t = from; t < to - 0.05; t += 0.47) { tone(T0 + t, 55, 0.2, { f2: 40, gain: 0.35 }); noise(T0 + t + 0.235, 0.05, { type: 'highpass', f: 6000, gain: 0.05 }); } }
