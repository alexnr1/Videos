// "SCP-096: The Shy Guy" synth sound design (narration + ElevenLabs layers are mixed in by mix.sh)
function clackR(T, v = 1) { tone(T, 2200, 0.025, { type: 'square', gain: 0.05 * v }); noise(T, 0.03, { type: 'highpass', f: 3500, gain: 0.22 * v }); tone(T, 140, 0.06, { f2: 80, gain: 0.18 * v }); }
function cutW(T, v = 1) { SFX.whoosh(T - 0.15, 0.35); tone(T, 55, 0.6, { f2: 33, gain: 0.45 * v }); }
function scareS(T, v = 1) { SFX.hit(T); SFX.boom(T); SFX.stinger(T); tone(T, 38, 1.6, { f2: 28, gain: 0.5 * v }); }
function beep(T, v = 1) { tone(T, 2050, 0.07, { type: 'square', gain: 0.035 * v, lp: 4000 }); }
function staticN(T, d, v = 1) { noise(T, d, { type: 'highpass', f: 2500, gain: 0.03 * v, a: 0.05 }); }
function clunk(T, v = 1) { tone(T, 90, 0.25, { f2: 45, gain: 0.45 * v }); noise(T, 0.05, { type: 'lowpass', f: 1800, gain: 0.3 * v }); tone(T, 1200, 0.04, { type: 'square', gain: 0.02 * v }); }
function reelSnd(at, a, b) {
  let last = reelIdx(a);
  for (let t = a; t < b; t += 1 / 240) { const k = Math.floor(reelIdx(t) + 0.5); if (k !== Math.floor(last + 0.5)) at(t, clackR, 1); last = reelIdx(t); }
}
function scheduleSound(T0) {
  if (!AC) return; bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t >= 0 && t < END) fn(T0 + t, ...a); };
  // ---- reel + reveal
  reelSnd(at, 0.3, RL + 0.05); drone(T0, 0.3, RL, 46, 0.4); at(0.3, SFX.whoosh, 0.5); at(0.35, SFX.hit);
  at(RE, SFX.thud); at(RE, tone, 60, 0.4, { f2: 40, gain: 0.4 }); heart(T0, RE + 0.2, RL - 0.1, 70, 90, 0.6, 0.9);
  at(RL, scareS, 1.1); at(RL + 0.6, SFX.whoosh, 0.6, false); at(RL + 0.7, SFX.rumble, 1.4); at(RL + 0.62 + 1.3, SFX.hit);
  drone(T0, RL + 0.6, C2, 34, 0.8);
  // ---- the facility bed (cut for the dead silences)
  drone(T0, C2, STOPX, 36, 0.6); drone(T0, C7, DAY, 36, 0.7); drone(T0, C10 + 3, HORR, 34, 0.5); drone(T0, C11, BLACK, 32, 1.0); drone(T0, C12, TZ0, 36, 0.5);
  at(C2, cutW, 0.5); at(RED, cutW, 0.3); at(ALM, cutW, 0.35); at(CELL, cutW, 0.35); at(CELL + 0.5, tone, 70, 1.6, { f2: 50, gain: 0.22, a: 0.3 });
  at(C3, cutW, 0.4); at(DONT, SFX.stinger); at(DONT, tone, 40, 1.4, { f2: 30, gain: 0.35 }); at(PHOX, SFX.hit); at(TORN, SFX.whoosh, 0.6, false);
  at(C4, cutW, 0.3); for (let t = STILL; t < PITCH; t += 0.84) at(t, beep, 1); at(PITCH, tone, 45, 2.2, { f2: 36, gain: 0.3, a: 0.2 });
  at(USE, SFX.whoosh, 0.3); at(SCRON, tone, 400, 0.4, { f2: 2400, type: 'sine', gain: 0.04 }); at(SCRON, staticN, 0.6, 3);
  // the screen hiss while we look through it
  for (const [a, b] of [[SCRON, TEN], [ONE, DARK + 2.2], [STOPS, EYES], [C7, DLB], [C8, BACK], [C9, DOOR], [LAST, HORR], [C12, TZ0]]) at(a, staticN, b - a, 0.5);
  at(TEN, cutW, 0.3); at(CNT, cutW, 0.25); for (const wd of ['One', 'two', 'three.']) at(w('c5', wd), tone, 60, 0.3, { f2: 40, gain: 0.25 });
  at(C6, tone, 70, 2.8, { f2: 52, gain: 0.2, a: 0.6 }); at(CRY, SFX.stinger); heart(T0, CRY, STOPX, 80, 110, 0.35, 0.6);
  at(STOPX, staticN, 0.25, 6); at(STOPX, tone, 50, 0.3, { f2: 30, gain: 0.4 });
  heart(T0, EYES + 0.4, C7 - 0.1, 110, 115, 0.55, 0.6);
  for (const wd of ['Four', 'five', 'six.']) at(w('c7', wd), tone, 60, 0.3, { f2: 40, gain: 0.25 }); at(DLB, SFX.whoosh, 0.25);
  at(w('c8', 'Seven.'), tone, 60, 0.3, { f2: 40, gain: 0.25 }); at(MIR, tone, 3000, 2.2, { f2: 2600, gain: 0.008, a: 0.8 });
  at(PALE, SFX.stinger); at(PALE, tone, 36, 3.0, { f2: 30, gain: 0.45, a: 0.2 }); heart(T0, PALE, DTA + 1.4, 90, 120, 0.4, 0.7);
  at(DTA, tone, 44, 2.6, { f2: 40, gain: 0.3, a: 0.4 });
  for (const wd of ['Eight.', 'Nine.', 'Ten.']) at(w('c9', wd), tone, 60, 0.3, { f2: 40, gain: 0.3 }); heart(T0, C9, DOOR, 130, 150, 0.6, 0.8);
  at(BAR, SFX.boom); at(DAY, SFX.shimmer, 1.4); at(DAY, tone, 660, 2.0, { gain: 0.03, a: 0.4 }); at(DAY, tone, 990, 2.0, { gain: 0.02, a: 0.5 });
  at(LAST, tone, 1800, 0.05, { type: 'square', gain: 0.03 }); at(LAST, tone, 70, 2.0, { f2: 55, gain: 0.2, a: 0.5 });
  at(FACE, scareS, 0.8); at(STR + 0.05, SFX.hit); at(STR + 0.05, SFX.boom); at(STR + 0.05, tone, 34, 1.8, { f2: 26, gain: 0.5 });
  heart(T0, HORR + 0.2, C11, 90, 120, 0.7, 0.9);
  at(C11, cutW, 0.4); at(C11, tone, 3200, 1.6, { gain: 0.01, a: 0.6 });
  LBN.forEach((n, i) => at(SCRM + 0.1 + i * 0.21, clunk, 0.8));
  at(SCRM, SFX.rumble, 2.5); at(JUMP, scareS, 1.3); at(JUMP, SFX.thud);
  at(C12, tone, 42, 2.5, { f2: 32, gain: 0.3, a: 0.05 }); at(CMT, SFX.ding);
  // ---- next episode reel
  reelSnd(at, TZ0, TZL + 0.05); at(TZ0, SFX.whoosh, 0.5); at(TZ0 + 0.05, SFX.hit); heart(T0, TZE, TZL, 80, 100, 0.6, 0.8); at(TZL, scareS, 1.0);
}
