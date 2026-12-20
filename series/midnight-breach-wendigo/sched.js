// "The Wendigo" sound design (narration + ElevenLabs layers are mixed in by mix.sh)
function clackR(T, v = 1) { tone(T, 2200, 0.025, { type: 'square', gain: 0.05 * v }); noise(T, 0.03, { type: 'highpass', f: 3500, gain: 0.22 * v }); tone(T, 140, 0.06, { f2: 80, gain: 0.18 * v }); }
function cutW(T, v = 1) { SFX.whoosh(T - 0.15, 0.35); tone(T, 55, 0.6, { f2: 33, gain: 0.45 * v }); }
function scareS(T, v = 1) { SFX.hit(T); SFX.boom(T); SFX.stinger(T); tone(T, 38, 1.6, { f2: 28, gain: 0.5 * v }); }
function musicBox(T, v = 1) {   // Grandma's lullaby, a little out of tune
  const N = [[659, 0], [587, .55], [523, 1.1], [494, 1.65], [523, 2.2], [440, 2.75], [494, 3.6], [392, 4.4]];
  for (const [f, s] of N) { tone(T + s, f * 1.004, 1.1, { type: 'triangle', gain: 0.04 * v, a: 0.005 }); tone(T + s, f * 2.01, 0.5, { gain: 0.01 * v }); }
}
function clockT(T0, a, b, v = 1) { for (let t = a, i = 0; t < b; t += 0.5, i++) tone(T0 + t, i % 2 ? 2600 : 2100, 0.03, { type: 'square', gain: 0.025 * v, lp: 5000 }); }
function scheduleSound(T0) {
  if (!AC) return; bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t >= 0 && t < END) fn(T0 + t, ...a); };
  // ---- reel
  let last = Math.floor(reelIdx(0));
  for (let t = 0.3; t < RL + 0.05; t += 1 / 240) { const k = Math.floor(reelIdx(t) + 0.5); if (k !== Math.floor(last + 0.5)) at(t, clackR, t < 3 ? 0.8 : 1); last = reelIdx(t); }
  drone(T0, 0.3, RL, 46, 0.4); at(0.3, SFX.whoosh, 0.5); at(0.35, SFX.hit);
  at(RE, SFX.thud); at(RE, tone, 60, 0.4, { f2: 40, gain: 0.4 });
  heart(T0, RE + 0.2, RL - 0.1, 70, 90, 0.6, 0.9);
  at(RL, scareS, 1.1); at(RL + 0.6, SFX.whoosh, 0.6, false); at(RL + 0.7, SFX.rumble, 1.4);
  // ---- story bed
  drone(T0, T_W, END - 0.5, 36, 0.7);
  at(T_W, cutW, 0.5); at(T_SNOW, cutW, 0.3); at(T_GM1, SFX.shimmer, 1.2); musicBox(T0 + T_GM1 + 0.3, 0.9); at(T_PUMP, SFX.shimmer, 1.0);
  at(C0, cutW, 0.5); at(C0 + 0.2, SFX.creak, 0.6); at(C_WHEN, tone, 70, 1.6, { f2: 50, gain: 0.25, a: 0.3 });
  at(C_DONT + 0.08, SFX.stinger); at(C_DONT + 0.08, tone, 40, 1.4, { f2: 30, gain: 0.4 });
  at(C_REST, SFX.whoosh, 0.6, false); at(C_SCR, SFX.hit);
  at(DIN, cutW, 0.4); clockT(T0, DIN, TREES - 0.2, 1); at(SOUP + 0.4, SFX.ding); at(NOEAT, tone, 90, 1.5, { f2: 70, gain: 0.15, a: 0.4 });
  heart(T0, WATCH, TREES, 60, 72, 0.35, 0.6); at(WATCH + 0.7, tone, 3000, 2.2, { f2: 2600, gain: 0.01, a: 0.8 });
  at(TREES, cutW, 0.5); at(VOICE, SFX.inhale, 1.2);
  at(G1, scareS, 0.7); at(G1B, SFX.whoosh, 0.5, false);
  at(C5, cutW, 0.3); at(HERE, cutW, 0.35); at(TURN + 0.9, SFX.thud);
  at(G2 - 0.1, tone, 45, 3.0, { f2: 38, gain: 0.35, a: 0.3 });
  at(N0, SFX.inhale, 1.0); at(REAL + 0.2, scareS, 0.9); heart(T0, REAL + 0.4, OUT, 80, 110, 0.5, 0.9);
  at(NEVER, SFX.rumble, 3.5); at(NEVER + 1.6, SFX.stinger);
  at(OUT, cutW, 0.4); at(HAND + 0.3, SFX.creak, 0.5);
  at(B0, tone, 3200, 1.6, { gain: 0.01, a: 0.6 }); heart(T0, B0, HIT, 70, 130, 0.5, 1.1);
  at(UP + 0.1, SFX.boom); at(KEEPS, SFX.rumble, 3.8);
  at(HIT, scareS, 1.2); at(HIT + 0.1, SFX.thud); at(FACE, SFX.hit); at(FACE, tone, 34, 1.8, { f2: 26, gain: 0.5 });
  at(E1, SFX.boom); at(E1, tone, 42, 2.5, { f2: 32, gain: 0.35, a: 0.05 }); at(EC, SFX.ding);
}
