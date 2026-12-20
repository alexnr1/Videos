// sound design (narration is mixed in later by mix.sh)
const SCALE = [[1046.5, 0, .17], [1174.7, .19, .17], [1318.5, .38, .17], [1396.9, .57, .17], [1568, .76, .17], [1760, .95, .17], [1975.5, 1.14, .45]];
function loudW(T) { whistleE(T, SCALE, 1.1, 9000); }
function quietW(T) { whistle(T, SCALE.map(([f, s, d]) => [f * 0.5, s * 1.25, d * 1.3]), 0.32, 1800); }
function bark(T, v = 1) { for (const o of [0, 0.11]) { tone(T + o, 520, 0.13, { type: 'sawtooth', f2: 260, gain: 0.22 * v, lp: 1800 }); noise(T + o, 0.12, { type: 'bandpass', f: 900, q: 1.2, gain: 0.35 * v }); } }
function ringP(T0, a, b) { for (let t = a; t < b - 0.8; t += 2.0) for (let i = 0; i < 12; i++) tone(T0 + t + i * 0.07, i % 2 ? 1320 : 1660, 0.06, { type: 'square', gain: 0.035, lp: 3500 }); }
function saw(T, d, v = 1, rev = 0) {
  const o = AC.createOscillator(), g = AC.createGain(), f = AC.createBiquadFilter(), l = AC.createOscillator(), lg = AC.createGain();
  o.type = 'sawtooth'; f.type = 'lowpass'; f.frequency.value = rev ? 2600 : 900; o.frequency.setValueAtTime(rev ? 70 : 48, T);
  if (rev) { o.frequency.linearRampToValueAtTime(150, T + 0.5); o.frequency.setValueAtTime(150, T + d - 0.3); }
  l.frequency.value = rev ? 23 : 11; lg.gain.value = rev ? 14 : 6; l.connect(lg); lg.connect(o.frequency);
  g.gain.setValueAtTime(0.0001, T); g.gain.linearRampToValueAtTime(0.09 * v, T + 0.08); g.gain.setValueAtTime(0.09 * v, T + d - 0.08); g.gain.linearRampToValueAtTime(0.0001, T + d);
  o.connect(f); f.connect(g); g.connect(bus); o.start(T); l.start(T); o.stop(T + d + 0.05); l.stop(T + d + 0.05);
  if (rev) for (let t = 0; t < d; t += 0.05) noise(T + t, 0.06, { type: 'bandpass', f: 2400, q: 1, gain: 0.05 * v });
}
function glitchS(T) { noise(T, 0.22, { type: 'highpass', f: 2500, gain: 0.35 }); tone(T, 60, 0.2, { type: 'square', gain: 0.06 }); tone(T + 0.05, 1900, 0.08, { type: 'square', gain: 0.04 }); }
function rustle(T0, a, b, rate = 0.35, v = 1) { for (let t = a; t < b; t += rate) noise(T0 + t, 0.18, { type: 'bandpass', f: 2200 + 800 * Math.random(), q: 0.8, gain: 0.06 * v }); }
function cut(T, v = 1) { SFX.whoosh(T - 0.12, 0.3); tone(T, 52, 0.5, { f2: 34, gain: 0.5 * v }); }
function scare(T) { SFX.hit(T); SFX.boom(T); SFX.stinger(T); }

function skitter(T0, a, b, v = 1) { for (let t = a; t < b; t += 0.05 + Math.random() * 0.07) noise(T0 + t, 0.03, { type: 'highpass', f: 3000, gain: 0.12 * v }); }
function hiss(T, d = 1.0, v = 1) { noise(T, d, { type: 'highpass', f: 4000, gain: 0.25 * v, a: 0.05 }); }
function growlL(T0, a, b, v = 1) { for (let t = a; t < b; t += 0.6) SFX.growl(T0 + t, v); }
function scrape(T, d = 0.8, v = 1) { noise(T, d, { type: 'bandpass', f: 3200, f2: 5200, q: 6, gain: 0.18 * v, a: 0.05 }); tone(T, 2600, d, { type: 'sawtooth', f2: 3400, gain: 0.015 * v, lp: 6000 }); }
function taps(T, n = 6, v = 1) { for (let i = 0; i < n; i++) { tone(T + i * 0.12, 3600 + (i % 2) * 400, 0.03, { type: 'square', gain: 0.05 * v }); noise(T + i * 0.12, 0.02, { type: 'highpass', f: 5000, gain: 0.1 * v }); } }
function squeak(T, v = 1) { tone(T, 900, 0.35, { type: 'triangle', f2: 1500, gain: 0.05 * v }); }
function stepsR(T0, a, b, rate = 0.17, v = 1) { for (let t = a; t < b; t += rate) { tone(T0 + t, 90, 0.08, { f2: 60, gain: 0.22 * v }); noise(T0 + t, 0.06, { type: 'bandpass', f: 1400, q: 1, gain: 0.12 * v }); } }
function grab(T) { SFX.whoosh(T - 0.1, 0.35); tone(T + 0.3, 70, 0.35, { f2: 40, gain: 0.5 }); noise(T + 0.32, 0.35, { type: 'lowpass', f: 900, gain: 0.35 }); tone(T + 0.45, 160, 0.12, { type: 'square', f2: 90, gain: 0.04 }); }
function rooster(T, v = 1) { const f = [[600, 0, .12], [900, .12, .15], [1100, .27, .5], [800, .77, .3]]; for (const [hz, s, d] of f) tone(T + s, hz, d, { type: 'sawtooth', f2: hz * 0.9, gain: 0.03 * v, lp: 2400, a: 0.03 }); }

function rattle(T0, a, b, v = 1) { for (let t = a; t < b; t += 0.04 + Math.random() * 0.06) { tone(T0 + t, 1800 + Math.random() * 1400, 0.03, { type: 'square', gain: 0.05 * v }); noise(T0 + t, 0.025, { type: 'bandpass', f: 3000, q: 2, gain: 0.15 * v }); } }
function thump(T, v = 1) { tone(T, 80, 0.25, { f2: 45, gain: 0.45 * v }); noise(T, 0.18, { type: 'lowpass', f: 500, gain: 0.3 * v }); }
function siren(T, d = 2.0, v = 1) {   // Siren Head: a slow two-tone wail through a blown speaker
  const o = AC.createOscillator(), g = AC.createGain(), f = AC.createBiquadFilter(); o.type = 'sawtooth'; f.type = 'bandpass'; f.frequency.value = 900; f.Q.value = 1.5;
  for (let k = 0; k * 0.5 < d; k++) o.frequency.setValueAtTime(k % 2 ? 520 : 390, T + k * 0.5);
  g.gain.setValueAtTime(0.0001, T); g.gain.linearRampToValueAtTime(0.12 * v, T + 0.15); g.gain.setValueAtTime(0.12 * v, T + d - 0.2); g.gain.linearRampToValueAtTime(0.0001, T + d);
  o.connect(f); f.connect(g); g.connect(bus); o.start(T); o.stop(T + d + 0.05);
  noise(T, d, { type: 'bandpass', f: 1200, q: 0.8, gain: 0.05 * v, a: 0.1 });
}
function laughK(T, v = 1) { for (let i = 0; i < 6; i++) tone(T + i * 0.14, 520 - i * 18, 0.09, { type: 'triangle', f2: 420, gain: 0.08 * v }); }
function outHit(T) { SFX.hit(T); tone(T, 55, 0.6, { f2: 35, gain: 0.5 }); }
function safeDing(T) { SFX.ding(T); tone(T + 0.08, 1568, 0.3, { type: 'triangle', gain: 0.08 }); }
function tickC(T, v = 1) { tone(T, 2200, 0.05, { type: 'square', gain: 0.07 * v }); tone(T, 1100, 0.08, { gain: 0.06 * v }); }
function staticB(T, d = 0.8, v = 1) { noise(T, d, { type: 'bandpass', f: 2400, q: 0.6, gain: 0.32 * v, a: 0.01 }); for (let i = 0; i < d * 12; i++) noise(T + i / 12, 0.04, { type: 'highpass', f: 3000, gain: 0.25 * v * Math.random() }); }
function blare(T, d = 1.4, v = 1) { siren(T, d, v * 1.6); tone(T, 70, d, { type: 'sawtooth', gain: 0.12 * v, lp: 300 }); }
function death(T) { scare(T); blare(T - 0.05, 0.9, 1.1); noise(T, 0.5, { type: 'lowpass', f: 800, gain: 0.5 }); }
function winS(T) { SFX.ding(T); tone(T + 0.1, 784, 0.25, { type: 'triangle', gain: 0.08 }); tone(T + 0.22, 1046, 0.4, { type: 'triangle', gain: 0.08 }); }
function steps(T0, a, b, rate, v = 1, f = 90) { for (let t = a; t < b; t += rate) { tone(T0 + t, f, 0.08, { f2: 50, gain: 0.22 * v }); noise(T0 + t, 0.07, { type: 'bandpass', f: 1400, q: 1, gain: 0.08 * v }); } }
function paddle(T, v = 1) { noise(T, 0.5, { type: 'lowpass', f: 1600, f2: 400, gain: 0.22 * v, a: 0.05 }); tone(T + 0.1, 300, 0.2, { f2: 200, gain: 0.03 * v }); }
function scheduleSound(T0) {
  if (!AC) return; bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t >= 0 && t < END) fn(T0 + t, ...a); };
  const tb = s => B[s].t0, wd = (s, k) => B[s].w[k];
  drone(T0, 0, tb('SUN'), 38, 1.0); wind(T0, 0, tb('SUN'), 0.5); tenseLoop(T0, tb('PORCH'), tb('SUN'), 0.12, 112);
  // hook
  at(0.02, SFX.boom); at(0.05, blare, 1.8, 1); at(0.3, SFX.stinger);
  // cabin
  crickets(T0, 1.9, 23, 0.4); at(2.0, SFX.gasp); heart(T0, 2.2, 9, 60, 70, 0.4); at(4.4, SFX.tip, 900); at(4.45, SFX.tip, 600);
  at(5.6, creakL, 1.0, 0.5); at(wd('WAKE', 'scratched'), scrape, 0.6, 0.6);
  for (const k of ['1', '2', '3']) at(wd('RULES', k), scrape, 0.5, 0.8); at(wd('RULES', 'remember'), SFX.stinger);
  for (let i = 0; i < 6; i++) at(wd('PORCH', 'flickers') - 0.2 + i * 0.09, SFX.tip, 3000 + i * 200);
  at(wd('PORCH', 'something'), siren, 1.6, 0.25); at(wd('PORCH', 'taller'), SFX.stinger); heart(T0, wd('PORCH', 'taller'), tb('R1D'), 80, 130, 0.6, 0.9);
  // countdowns + choice pops
  for (const n of ['1', '2', '3', '4']) { const c = tb('CD' + n); for (let i = 0; i < 3; i++) { at(c + i * 1.1, tickC); } at(c + 3.3, SFX.boom); }
  for (const [s, ks] of [['OPT1', ['door', 'window', 'under']], ['OPT2', ['follow', 'whisper', 'keep']], ['OPT3', ['call', 'throw', 'sprint']], ['OPT4', ['paddle', 'stay', 'turn']]]) { at(tb(s), SFX.whoosh, 0.4); ks.forEach(k => at(wd(s, k) - 0.1, SFX.pop)); }
  // deaths + wins
  for (const s in DEATH) at(DEATH[s], death);
  WINS.forEach(x => at(x + 0.25, winS));
  // R1
  at(tb('R1D') + 0.3, creakL, 0.8, 0.8); at(tb('R1D') + 1.4, stomp, 0.6);
  at(wd('R1B', 'and') - 0.1, creakL, 1.0, 0.8); at(wd('R1B', 'coming'), scrape, 0.8, 0.8);
  at(wd('R1W', 'window') + 0.2, creakL, 0.5, 0.7); at(wd('R1W', 'drop') + 0.3, SFX.thud); steps(T0, wd('R1W', 'and'), tb('SAM') + 1.4, 0.24, 0.9);
  // woods
  crickets(T0, tb('SAM'), tb('LAKE'), 0.35); steps(T0, tb('SAM') + 1.4, tb('M1') + 0.4, 0.42, 0.6);
  steps(T0, tb('R2F'), tb('R2F') + 1.6, 0.3, 0.6); at(wd('R2F', 'sam') - 0.2, SFX.stinger);
  at(wd('R2W', 'it') - 0.2, blare, 1.0, 0.6);
  steps(T0, tb('R2K'), tb('LAKE') + 3.5, 0.42, 0.6); at(wd('R2K', 'voice'), staticB, 1.6, 0.4); at(wd('R2K', 'behind'), SFX.stinger);
  // lake
  for (let t = tb('LAKE'); t < tb('SUN'); t += 1.7 + Math.random()) at(t, drip, 0.6);
  at(wd('LAKE', 'sirens') - 0.2, siren, 2.2, 0.45); at(tb('CD3') - 1.5, siren, 1.4, 0.35);
  at(wd('R3R', 'one') - 0.1, staticB, 1.2, 1.0);
  steps(T0, tb('R3S') + 0.2, DEATH.R3S - 0.1, 0.17, 1.2, 140); for (let t = tb('R3S') + 0.2; t < DEATH.R3S; t += 0.34) at(t, knock, 0.5);
  at(wd('R3K', 'rock') + 0.05, SFX.whoosh, 0.5); at(wd('R3K', 'lands') + 0.05, SFX.thud); at(wd('R3K', 'sirens'), siren, 2.0, 0.5);
  steps(T0, wd('R3K', 'you') - 0.3, wd('R3K', 'canoe'), 0.45, 0.6, 120); at(wd('R3K', 'canoe') + 0.2, paddle, 1.2);
  // canoe
  for (let t = tb('HALF'); t < tb('OPT4'); t += 1.96) at(t + 0.3, paddle, 0.8);
  at(wd('HALF', 'flashlight'), SFX.stinger);
  at(tb('R4T') + 0.2, SFX.whoosh, 0.5);
  tone(T0 + wd('R4L', 'light2'), 220, 2.8, { f2: 660, type: 'sawtooth', gain: 0.05, lp: 1200, a: 0.5 }); at(wd('R4L', 'rises2'), siren, 1.6, 0.6);
  at(wd('R4M', 'it') - 0.3, siren, 1.8, 0.5); for (let t = tb('R4M') + 0.3; t < tb('SUN'); t += 1.96) at(t, paddle, 0.6);
  // sunrise + end
  for (let i = 0; i < 6; i++) at(tb('SUN') + 1.0 + i * 0.7, SFX.tweet); at(wd('SUN', 'survived'), SFX.fanfare);
  musicBox(T0, tb('CTA'), END - 0.3, 0.45); for (let i = 0; i < 5; i++) at(tb('CTA') + 0.12 + i * 0.08, SFX.tip, 700 + i * 90);
}
