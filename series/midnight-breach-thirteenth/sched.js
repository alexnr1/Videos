// "THE THIRTEENTH": synth bed (the ElevenLabs layers are in sfx.json). Everything hangs off the cues.
function clackR(T, v = 1) { tone(T, 2200, .025, { type: 'square', gain: .05 * v }); noise(T, .03, { type: 'highpass', f: 3500, gain: .22 * v }); tone(T, 140, .06, { f2: 80, gain: .18 * v }); }
function cutW(T, v = 1) { SFX.whoosh(T - .12, .32); tone(T, 55, .6, { f2: 33, gain: .4 * v }); }
function scareS(T, v = 1) { SFX.hit(T); SFX.boom(T); SFX.stinger(T); tone(T, 38, 1.6, { f2: 28, gain: .5 * v }); }
function watchT(T, i, v = 1) { tone(T, i % 2 ? 3100 : 3700, .018, { type: 'square', gain: .045 * v }); noise(T, .012, { type: 'highpass', f: 5000, gain: .2 * v }); tone(T, 900, .03, { gain: .05 * v }); }
function stoneT(T, v = 1) { tone(T, 72, .5, { f2: 34, gain: .5 * v }); noise(T, .3, { type: 'lowpass', f: 700, gain: .4 * v }); noise(T + .02, .1, { type: 'highpass', f: 1800, gain: .12 * v }); }
function sock(T, v = 1) { noise(T, .07, { type: 'lowpass', f: 520, gain: .3 * v }); tone(T, 95, .07, { f2: 60, gain: .16 * v }); noise(T + .24, .05, { type: 'lowpass', f: 900, gain: .03 * v }); }
function choirL(T0, a, b, v = 1) { for (const f of [110, 130.8, 164.8, 155.6]) tone(T0 + a, f, b - a, { type: 'sawtooth', gain: .012 * v, lp: 520, a: (b - a) * .4 }); }
function scheduleSound(T0) { bus = AC.createGain(); bus.connect(master);
  const c = cue, at = (t, fn, ...a) => { if (t >= 0 && t < END) fn(T0 + t, ...a); }, stepsS = (a, b, hz, v) => { for (let t = a; t < b; t += 1 / (hz * 2)) at(t, sock, v); }, word = (k, i) => WT[k][i][1];
  // hook + reel
  at(.02, SFX.hit); at(.05, tone, 44, 2.6, { f2: 60, gain: .35, a: .1 }); choirL(T0, .1, 3, 1.3); at(.12, SFX.whoosh, .3); heart(T0, .5, c('ALIVE'), 70, 100, .6, .9); at(c('ALIVE'), scareS, .9);
  const reelS = (t0, t1, stop, pw = 3.2) => { let k0 = -1; const p = t => (1 - (1 - Math.min(1, (t - t0) / (t1 - t0))) ** pw) * stop; for (let t = t0 + .5; t < t1 + .02; t += 1 / 240) { const k = Math.floor(p(t) + .5); if (k !== k0) { at(t, clackR, 1.1); k0 = k; } } at(t1, clang, 1.6); at(t1, stoneT, 1); };
  reelS(c('REEL') - .5, c('RSTOP'), 12); at(c('REEL'), SFX.whoosh, .5); drone(T0, c('REEL'), c('CARD'), 46, .8); at(c('RSTOP') + .15, creakL, 1.3, 1.4);
  at(c('CARD'), cutW, .5); at(c('CARD') + .3, SFX.scribble, .5); heart(T0, c('CARD') + .3, c('REV'), 80, 110, .6, 1); at(c('REV'), scareS, 1.2); at(c('REV') + .5, SFX.rumble, 1.8); choirL(T0, c('REV') + .2, c('LIE'), 1.6); drone(T0, c('REV') + .5, c('LIE'), 34, .9);
  // the museum bed: thinner in the listening moments
  drone(T0, c('LIE'), c('STOPA'), 38, .5); drone(T0, c('SEVEN'), c('WALK2'), 36, .8); drone(T0, c('LISTEN'), c('COMING'), 38, .6); drone(T0, c('COMING'), c('HOLD') + 1, 33, 1.1); drone(T0, c('AWAY') + 1.5, c('DOWN'), 40, .4); drone(T0, c('DOWN'), c('ASK'), 34, .9); drone(T0, c('ASK'), c('NEXT'), 38, .5);
  for (const q of ['LIE', 'MUS', 'STA', 'PLAQ', 'EXITG', 'FOUR', 'SEVEN', 'BESIDE', 'EMPTY', 'DOWN', 'HALF', 'ASK']) at(c(q), cutW, .32);
  at(c('LIE') + 1.1, SFX.gasp); for (let i = 0; i < 6; i++) at(c('MUS') + i * .5, watchT, i, .35); at(c('PLAQ') + .6, clang, .25); at(c('DONT'), SFX.stinger); at(c('DONT') + .75, tone, 40, 1.4, { f2: 30, gain: .4 }); at(c('GONE') + .5, SFX.scratch);
  hum(T0, c('EXITG'), c('WALK1'), .8);
  stepsS(c('WALK1') + .1, c('FOUR'), 1.55, .8); ['ONE', 'TWO', 'THREE'].forEach(q => { at(c(q), tone, 62, .35, { f2: 42, gain: .32 }); at(c(q), SFX.tip, 520); });
  at(c('HANDS'), tone, 74, 1.6, { f2: 60, gain: .2, a: .4 }); { let i = 0; for (let t = Math.ceil((c('WRIST') + .1) * 2) / 2; t < c('FIVE') + .1; t += .5) at(t, watchT, i++, t > c('TICKING') - .9 ? 1.5 : .9); }
  stepsS(c('FIVE'), c('STOPA'), 1.6, .8); for (let i = 0; i < 3; i++) { at(word('c6', i), tone, 62, .35, { f2: 42, gain: .32 }); at(word('c6', i), SFX.tip, 520); } at(c('STOPA') + .1, tone, 50, .5, { f2: 32, gain: .35 }); heart(T0, c('STOPA') + .6, c('SEVEN'), 70, 110, .35, .7);
  at(c('SCRAPE') + .2, SFX.stinger); for (let i = 0; i < 7; i++) at(c('SEVEN') + .25 + i * .24, SFX.tip, 420 + i * 40); at(c('EIGHT') + .35, scareS, .9); choirL(T0, c('EIGHT') + .4, c('WALK2'), 1.4);
  stepsS(c('WALK2') + .05, c('STOPB') + .1, 1.55, 1); at(c('STOPB') + .12, tone, 48, .4, { f2: 32, gain: .3 }); heart(T0, c('STOPB') + .3, c('LISTEN'), 80, 125, .3, .8); at(c('SLIDE') + 1.95, stoneT, .8);
  heart(T0, c('LISTEN'), c('N8'), 100, 110, .5, .6); for (const d of [.1, .7]) at(c('FEET') + d, sock, .9);
  ['N8', 'N9', 'N10', 'N11'].forEach((q, i) => { at(c(q), SFX.whoosh, .25); at(c(q) + .02, stoneT, .6); at(c(q), tone, 66 + i * 5, .4, { f2: 44, gain: .35 }); }); stepsS(c('N8'), c('EXIT') + 1.35, 2.6, 1); heart(T0, c('N8'), c('LOCKED'), 140, 160, .5, .8); at(c('EXIT') + 1.4, knock, 1); at(c('LOCKED') - .12, closed); at(c('LOCKED') + 1.25, clang, 1); at(c('LOCKED') + 1.45, clang, .8);
  at(c('EMPTY') + .2, tone, 1320, 2, { gain: .03, a: .3 }); at(c('EMPTY') + .2, tone, 44, 2.2, { f2: 34, gain: .4, a: .1 });
  at(c('COMING'), scareS, 1); at(c('COMING'), SFX.rumble, 2.5); heart(T0, c('COMING'), c('HOLD'), 130, 150, .7, .9); heart(T0, c('HOLD'), c('ARRIVE'), 140, 60, .9, .7); at(c('CLIMB') + .1, sock, 1.2); at(c('CLIMB') + 1.2, stoneT, .4); at(c('NOWHERE'), SFX.whoosh, .4);
  at(c('ARRIVE') + .25, stoneT, 1.5); at(c('ARRIVE') + .25, SFX.boom); heart(T0, c('LEAN'), c('AWAY'), 55, 64, .75, 1); at(c('CRACK'), crack); at(c('CRACK') + .1, SFX.stinger); at(c('CRACK') + .2, tone, 1760, 2.6, { f2: 1700, gain: .018, a: .8 });
  at(c('DID'), SFX.shimmer, 1.2); for (const f of [523, 659, 784]) at(c('DID') + .1, tone, f, 1.6, { gain: .025, a: .3 });
  at(c('FOOT'), SFX.hit); at(c('FOOT'), tone, 42, 2, { f2: 30, gain: .5 }); heart(T0, c('FOOT'), c('HALF') - .2, 110, 150, .6, 1); choirL(T0, c('FOOT'), c('HALF'), 2); at(c('HALF') - .06, stoneT, 1.6); at(c('HALF') - .06, SFX.boom);
  at(c('JOIN') + .2, SFX.whoosh, .4); at(c('JOIN') + .5, clang, 1.5); at(c('JOIN') + .9, scareS, .9); at(c('FULL') + .5, clang, .7); at(c('FULL') + .5, SFX.ding); choirL(T0, c('FULL'), c('ASK'), 1.8); at(c('EYES') + .3, SFX.stinger);
  for (let i = 0; i < 4; i++) at(c('ASK') + .25 + i * .28, SFX.pop); musicBox(T0, c('ASK') + .3, c('NEXT') - .2, .5, 84); at(c('ASK') + 2.3, SFX.ding);
  reelS(c('NEXT') - .5, c('KRAMPUS'), 7, 1.7); at(c('KRAMPUS') + .2, tone, 41, 3.2, { f2: 36, gain: .3 }); drone(T0, c('KRAMPUS'), END + 1.5, 36, 1.4); at(c('NEXT'), SFX.whoosh, .5); heart(T0, c('NEXT') + 1.2, c('KRAMPUS'), 90, 120, .6, 1); at(c('KRAMPUS') - .12, SFX.hit); at(c('KRAMPUS') - .12, stoneT, 1.2); at(c('KRAMPUS') + .8, scareS, .9); for (let i = 0; i < 5; i++) at(c('KRAMPUS') + .85 + i * .14, tone, 2600 + 300 * (i % 2), .1, { type: 'triangle', gain: .05 });
}
