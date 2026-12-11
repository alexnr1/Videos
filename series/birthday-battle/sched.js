Object.assign(SFX, { hop: T => tone(T, 300, 0.12, { f2: 620, type: 'triangle', gain: 0.05 }), swish: T => noise(T, 0.16, { f: 900, f2: 2600, q: 1.3, gain: 0.13, a: 0.06 }) });
function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t >= 0) fn(T0 + t, ...a); };
  // the sweeper: a rumble per pass, a swish past every player, a hop for every jump
  PASSES.forEach((P, pi) => { at(Math.max(0, P.a), SFX.rumble, P.d + LAG - Math.max(0, -P.a));
    for (const k of ORDER) { const c = M[k]; P.bars.forEach(([kind], bi) => { const h = hitT(P, c.tier, bi, XS[c.i]); if (OUT_AT[k] !== undefined && h > OUT_AT[k] + 0.01) return; at(h, SFX.swish);
      const r = (REACT[k] || {})[pi + ':' + bi] || (kind === 'low' ? 'jump' : 'duck'); if (r === 'jump' || r === 'scarf' || r === 'flip') at(h - 0.32, SFX.hop); }); } });
  // outs: bonk, a yell, the splash, the crowd
  for (const k of OUT_ORDER) { const h = OUT_AT[k]; at(h, SFX.bang); at(h + 0.02, SFX.doing); if (k !== 'apr') at(h + 0.08, SFX.scream, 0.45); at(h + 0.1, SFX.ooh); at(LAND[k], SFX.splash); at(LAND[k] + 0.05, SFX.plop); at(LAND[k] + 0.1, SFX.cheer, 0.9); }
  // intro
  at(0, SFX.whoosh, 0.5); at(0.1, SFX.cheer, 1.6); at(0.35, SFX.fanfare); showTune(T0, 0.3, 7.6, 0.9, 124);
  for (let i = 0; i < 12; i++) at(3.1 + i * 0.2, SFX.ding);
  // round 1
  at(5.5, SFX.whomp); at(5.5, SFX.hit); tenseLoop(T0, 7.4, 25.6, 0.8, 132);
  at(7.4, SFX.say, 4, 1000); at(7.7, SFX.kiss); at(8.1, SFX.kiss);
  at(9.15, SFX.say, 5, 380); for (let t = 9.2; t < 10.2; t += 0.33) at(t, SFX.crunch);
  at(10.95, SFX.sniff); at(11.3, SFX.say, 4, 820);
  at(12.85, SFX.say, 3, 560);
  // round 2
  at(14.3, SFX.whomp); at(14.3, SFX.hit);
  at(16.75, SFX.say, 4, 900); at(17.3, SFX.flap); at(MAR_LUCKY, SFX.boing); at(MAR_LUCKY + 0.1, SFX.shimmer);
  at(18.0, SFX.say, 4, 420); at(OUT_AT.apr + 0.1, SFX.whee, 1.4); at(18.9, SFX.say, 3, 760); at(OUT_AT.oct, SFX.clunk);
  // round 3
  at(20.3, SFX.whomp); at(20.3, SFX.hit);
  at(22.2, SFX.say, 5, 620); at(CLOVER_T, SFX.tink); at(22.8, SFX.say, 5, 700); at(23.1, SFX.whee, 0.6); at(23.35, SFX.say, 5, 300);
  // the final
  at(25.6, SFX.stinger); dread(T0, 25.6, 30.4, 0.7); at(26.0, SFX.shiver, 1.2); at(26.05, SFX.say, 4, 900); at(27.55, SFX.say, 6, 520);
  for (let t = 25.7; t < 29.2; t += 0.8) at(t, SFX.drip);
  for (let t = 27.4, g = 0.6; t < 29.4; t += g, g = Math.max(0.36, g * 0.92)) at(t, SFX.heart);
  at(28.0, SFX.drumroll, 1.3); at(29.3, SFX.squeak); at(29.32, SFX.slide);
  // January wins
  at(30.4, SFX.fanfare); at(30.5, SFX.cheer, 3.0); showTune(T0, 30.6, 38.6, 0.9, 128);
  at(31.0, SFX.say, 3, 1000); at(31.95, SFX.boom); at(32.8, SFX.boom); at(32.0, SFX.clap); at(32.5, SFX.laughHigh); at(33.2, SFX.say, 3, 240);
  at(35.0, SFX.hit); at(35.1, SFX.fanfare); at(35.2, SFX.cheer, 1.5);
}
