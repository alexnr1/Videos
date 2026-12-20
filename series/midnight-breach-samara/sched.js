// "Samara" sound design (narration + ElevenLabs layers are mixed in by mix.sh)
function clackR(T, v = 1) { tone(T, 2200, 0.025, { type: 'square', gain: 0.05 * v }); noise(T, 0.03, { type: 'highpass', f: 3500, gain: 0.22 * v }); tone(T, 140, 0.06, { f2: 80, gain: 0.18 * v }); }
function cutW(T, v = 1) { SFX.whoosh(T - 0.15, 0.35); tone(T, 55, 0.6, { f2: 33, gain: 0.45 * v }); }
function scareS(T, v = 1) { SFX.hit(T); SFX.boom(T); SFX.stinger(T); tone(T, 38, 1.6, { f2: 28, gain: 0.5 * v }); }
function statS(T, d, v = 1) { noise(T, d, { type: 'highpass', f: 1800, gain: 0.12 * v, a: 0.03 }); }
function musicBox(T, v = 1) { // slow, out-of-tune lullaby for Grandma
  const N = [[659, 0], [587, .55], [523, 1.1], [494, 1.65], [523, 2.2], [440, 2.75], [494, 3.6], [392, 4.4]];
  for (const [f, s] of N) { tone(T + s, f * 1.004, 1.1, { type: 'triangle', gain: 0.045 * v, a: 0.005 }); tone(T + s, f * 2.01, 0.5, { gain: 0.012 * v }); }
}
function clockT(T0, a, b, v = 1) { for (let t = a, i = 0; t < b; t += 0.5, i++) tone(T0 + t, i % 2 ? 2600 : 2100, 0.03, { type: 'square', gain: 0.03 * v, lp: 5000 }); }
function scheduleSound(T0) {
  if (!AC) return; bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t >= 0 && t < END) fn(T0 + t, ...a); };
  // ---- reel: a clack every time a cell passes the pointer
  let last = Math.floor(reelIdx(0));
  for (let t = 0.3; t < RL + 0.05; t += 1 / 240) { const k = Math.floor(reelIdx(t) + 0.5); if (k !== Math.floor(last + 0.5)) at(t, clackR, t < 3 ? 0.8 : 1); last = reelIdx(t); }
  drone(T0, 0.3, 7.8, 46, 0.4); at(0.3, SFX.whoosh, 0.5); at(0.35, SFX.hit);
  at(RE, SFX.thud); at(RE, tone, 60, 0.4, { f2: 40, gain: 0.4 });            // nearly stops on EMPTY
  heart(T0, RE + 0.2, RL - 0.1, 70, 90, 0.6, 0.9);
  at(RL, scareS, 1.1); at(RL + 0.6, SFX.whoosh, 0.6, false); at(RL + 0.7, SFX.rumble, 1.4);
  // ---- story bed
  drone(T0, 9.4, 106.0, 38, 0.8); wind(T0, 9.4, 47.0, 0.25);
  at(10.15, cutW, 0.5); at(12.72, SFX.creak, 0.6); at(13.2, SFX.thud); at(14.69, SFX.shimmer, 0.5);
  at(17.14, cutW, 0.4); at(18.39, SFX.shimmer, 0.7); at(21.1, tone, 70, 1.2, { f2: 45, gain: 0.25, a: 0.2 });
  at(22.21, SFX.clunk); at(22.25, tone, 50, 0.8, { f2: 30, gain: 0.4 });     // screen goes black
  at(26.0, SFX.stinger); at(26.0, tone, 36, 2.2, { f2: 30, gain: 0.45, a: 0.05 });   // "Seven days."
  // days: a hit on every day card
  for (const d of [28.8, 34.26, 39.1, 43.0]) { at(d, cutW, 0.55); at(d + 0.05, SFX.tip, 300); }
  at(45.85, scareS, 0.7); heart(T0, 46.2, 47.4, 60, 70, 0.4, 0.5);
  at(40.44, SFX.whoosh, 0.8, false);
  clockT(T0, 43.0, 45.7, 1);
  // midnight
  at(47.5, SFX.ding); at(47.5, tone, 41, 2.0, { f2: 33, gain: 0.35 });
  at(52.08, SFX.creak, 0.7); at(54.3, SFX.whoosh, 0.6, false);
  heart(T0, 56.0, 68.4, 70, 120, 0.5, 1.0);
  at(58.84, scareS, 1.0);
  at(64.56, tone, 3000, 2.6, { f2: 2200, gain: 0.012, a: 0.8 }); at(66.56, SFX.inhale, 1.2);
  at(69.13, scareS, 0.9);
  // grandma
  at(71.58, SFX.creak, 0.5); musicBox(T0 + 72.6, 1.0); musicBox(T0 + 78.0, 0.8);
  at(77.84, SFX.shimmer, 0.5); at(79.06, cutW, 0.4); at(82.74, SFX.whoosh, 0.5); at(85.94, cutW, 0.5);
  heart(T0, 90.0, 96.0, 60, 90, 0.35, 0.8);
  at(94.44, SFX.shimmer, 0.4); at(96.28, scareS, 1.1);
  at(97.93, SFX.clunk); at(97.95, tone, 45, 1.4, { f2: 30, gain: 0.4 });
  at(99.88, tone, 3200, 3.0, { gain: 0.008, a: 1.0 });
  at(103.54, SFX.ding);
}
