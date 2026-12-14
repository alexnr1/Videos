function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t !== null && t !== undefined && t >= 0 && t < END) fn(T0 + t, ...a); };
  const B = 1.05;
  at(0, SFX.whomp); at(0.02, SFX.stinger); piano(T0, 0, 3.4, HOPE, B * 0.8, 0.9); at(1.5, SFX.clap); at(1.52, SFX.boom); at(1.55, SFX.hit);
  at(3.4, SFX.whoosh, 0.4); dread(T0, 3.4, 9.0, 0.6); at(3.7, SFX.say, 4, 400); for (const t of [6.0, 6.3]) at(t, SFX.click); at(5.7, SFX.buzz, 0.3); at(5.75, SFX.shimmer, 0.8);
  at(9.0, SFX.page); dread(T0, 9.0, 17.6, 0.85); for (let t = 9.3; t < 14.1; t += 0.6) at(t, SFX.heart); at(10.2, SFX.scribble, 0.5); at(11.6, SFX.tension, 1.4); at(12.8, SFX.stinger);
  at(14.2, SFX.boom); at(14.25, SFX.gasp); at(16.0, SFX.hit); at(16.02, SFX.stinger);
  at(17.6, SFX.whoosh, 0.3); piano(T0, 17.6, 21.6, HOPE, B, 0.8); at(17.8, SFX.say, 5, 420); at(20.1, SFX.say, 2, 520); at(20.9, SFX.whomp);
  at(21.6, SFX.whoosh, 0.4); piano(T0, 21.6, 28.6, SAD, B * 1.2, 0.7, 3); at(22.0, SFX.say, 3, 520); at(24.2, SFX.say, 6, 560); at(26.0, SFX.tension, 1.6); at(27.8, SFX.stinger);
  at(28.6, SFX.boom); at(28.65, SFX.ding); for (let t = 28.9; t < 33.5; t += 0.35) at(t, SFX.pop); drive(T0, 28.6, 37.4);
  at(33.6, SFX.whomp); at(33.65, SFX.hit); at(34.5, SFX.say, 4, 640); at(34.6, SFX.gasp);
  at(37.4, SFX.whoosh, 0.4); dread(T0, 37.4, 44.6, 0.9); at(37.9, SFX.buzz, 0.4); at(37.95, SFX.ding); at(39.2, SFX.boom); at(39.25, SFX.stinger); for (let t = 39.6; t < 44.4; t += 0.55) at(t, SFX.heart);
  at(41.4, SFX.whoosh, 0.3); at(42.6, SFX.hit);
  at(FREEZE + 0.2, SFX.whomp); [[45, 0], [57, 0.05], [60, 0.1], [64, 0.15], [69, 0.6], [72, 1.1]].forEach(([n, d]) => at(FREEZE + 0.4 + d, key, n, 3, 1));
  pad(T0 + FREEZE + 0.4, [45, 57, 64], 3.4, 1.2);
}
function drive(T0, from, to) { for (let t = from; t < to - 0.05; t += 0.47) { tone(T0 + t, 55, 0.2, { f2: 40, gain: 0.35 }); noise(T0 + t + 0.235, 0.05, { type: 'highpass', f: 6000, gain: 0.05 }); } }
