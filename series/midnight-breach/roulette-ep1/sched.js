
// ======================================================= sound design (voice is mixed in later with ffmpeg)
function rainBed(T0, a, b, v = 1, lp = 0) { for (let t = a; t < b - 0.1; t += 0.7) { noise(T0 + t, 1.25, { type: lp ? 'lowpass' : 'highpass', f: lp ? 700 : 1400, q: 0.5, gain: 0.05 * v, a: 0.5 }); if (!lp) noise(T0 + t + 0.35, 1.25, { type: 'bandpass', f: 4200, q: 0.6, gain: 0.025 * v, a: 0.5 }); } }
function drone(T0, a, b, f = 49, v = 1) { for (let t = a; t < b - 0.1; t += 2) { tone(T0 + t, f, 2.6, { type: 'sawtooth', gain: 0.022 * v, lp: 220, a: 0.9 }); tone(T0 + t, f * 1.5, 2.6, { type: 'sine', gain: 0.012 * v, a: 1 }); } }
function hum(T0, a, b, v = 1) { for (let t = a; t < b - 0.1; t += 1) { tone(T0 + t, 120, 1.15, { type: 'square', gain: 0.006 * v, lp: 500, a: 0.2 }); } }
function heel(T, v = 1) { tone(T, 1900, 0.05, { type: 'square', gain: 0.03 * v, lp: 4000 }); noise(T, 0.05, { type: 'highpass', f: 2500, gain: 0.25 * v }); tone(T, 260, 0.09, { f2: 140, gain: 0.12 * v }); }
function rtick(T) { noise(T, 0.03, { type: 'bandpass', f: 2600, q: 1.2, gain: 0.3, a: 0.003 }); tone(T, 900, 0.05, { type: 'triangle', gain: 0.06 }); }
function shing(T) { noise(T, 0.6, { type: 'highpass', f: 5000, f2: 9000, gain: 0.25, a: 0.02 }); tone(T, 3800, 0.7, { gain: 0.05, f2: 4400 }); }
function swell(T, d = 2) { noise(T, d, { f: 300, f2: 2600, q: 1, gain: 0.25, a: d * 0.85 }); tone(T, 70, d, { type: 'sawtooth', f2: 140, gain: 0.05, lp: 600, a: d * 0.8 }); }
function rustle(T) { for (let k = 0; k < 4; k++) noise(T + k * 0.07, 0.09, { f: 2500 + 900 * k, q: 2, gain: 0.12 }); }
function carve(T, d) { for (let k = 0; k < d; k += 0.11) noise(T + k, 0.1, { f: 3000 + Math.random() * 2000, q: 4, gain: 0.08 }); }
function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t >= 0 && t < END) fn(T0 + t, ...a); };
  // ---- hook: the roulette
  at(0, SFX.boom); at(0.02, SFX.whoosh, 0.4);
  let last = -1; for (let t = SPIN0; t < SPIN1; t += 0.005) { const c = Math.floor((hallX(t) + CW / 2) / CW); if (c !== last) { at(t, rtick); last = c; } }
  at(SPIN1, SFX.boom); at(SPIN1, SFX.stinger); at(SPIN1 + 0.05, SFX.siren, 2.5); at(SPIN1 + 0.15, SFX.thud);
  drone(T0, 0, CLIP.n3, 41, 1.2);
  at(wt('n2', 3) - 0.15, SFX.whoosh, 0.35); at(wt('n2', 6), SFX.thud); at(wt('n2', 13), SFX.hit);
  at(wt('n2', 15) - 0.1, swell, 2.4); at(wt('n2', 20), SFX.stinger);
  // ---- the bus stop + the walk
  rainBed(T0, CLIP.n3 - 0.6, wt('n8', 16), 1); hum(T0, CLIP.n3, wt('n3', 80) + 3, 1); drone(T0, CLIP.n3, CLIP.n5, 46, 0.8);
  at(wt('n3', 1), SFX.gasp); at(wt('n3', 46) - 0.1, SFX.whoosh, 0.3); at(wt('n3', 53), carve, 0.6); at(wt('n3', 56), carve, 0.6); at(wt('n3', 68), rustle); at(wt('n3', 78), SFX.tink); at(wt('n3', 80), SFX.shuffle);
  for (let t = CLIP.n4 - 0.3; t < wt('n4', 53); t += 0.52) at(t, SFX.step);
  // heels: far away, getting closer
  for (let t = wt('n4', 7); t < wt('n4', 53) - 0.1; t += 0.82) { const k = (t - wt('n4', 7)) / (wt('n4', 53) - wt('n4', 7)); at(t, heel, 0.25 + 0.9 * k); }
  at(wt('n4', 9), heel, 0.9); at(wt('n4', 10), heel, 0.9);
  for (const k in OFF_T) if (OFF_T[k] < CLIP.n5) at(OFF_T[k], SFX.clunk);
  at(wt('n4', 53), heel, 1.3); at(wt('n4', 55), SFX.stinger); at(wt('n4', 55), SFX.boom);
  for (let t = wt('n4', 55); t < CLIP.n6; t += 0.9) at(t, SFX.heart);
  drone(T0, CLIP.n5, CLIP.n6 + 6, 36, 1.3);
  at(CLIP.h1 - 0.6, swell, 0.7);
  // ---- the choice
  const c0 = CLIP.n6 + 0.2 + 1.4; at(CLIP.n6 + 0.2, SFX.whoosh, 0.3); for (let i = 0; i < 3; i++) { at(c0 + i, SFX.ding); at(c0 + i, SFX.heart); }
  // ---- the wrong answers
  at(wt('n6b', 4), SFX.creak, 1.2); at(CLIP.h2 - 0.2, swell, 0.5); at(wt('n7', 0), SFX.stinger);
  for (const w of [9, 20, 37]) { at(wt('n7', w), SFX.boom); at(wt('n7', w), SFX.sting); }
  at(wt('n7', 16), shing);
  for (let t = wt('n7', 22); t < wt('n7', 31); t += 0.26) at(t, SFX.step);
  at(wt('n7', 31) - 0.1, SFX.whoosh, 0.3, false); at(wt('n7', 31), SFX.hit);
  rainBed(T0, CLIP.n6b, CLIP.n8 + 0.4, 0.8); drone(T0, CLIP.n6b, CLIP.n8, 33, 1.2);
  // ---- the right answer
  at(CLIP.n8 - 0.4, SFX.whoosh, 0.3); at(CLIP.n8 - 0.4, SFX.ding);
  at(wt('n8', 16), SFX.whomp); at(wt('n8', 16), SFX.tension, 2.0);
  rainBed(T0, wt('n8', 27), wt('n8', 58) + 0.6, 1); drone(T0, wt('n8', 16), wt('n8', 61), 44, 0.9);
  at(wt('n8', 32), rustle); at(wt('n8', 46), rustle);
  for (let t = wt('n8', 48); t < wt('n8', 58); t += 0.5) at(t, SFX.step);
  at(wt('n8', 58), SFX.tink); at(wt('n8', 58) + 0.12, SFX.tink); at(wt('n8', 59), SFX.slam); at(wt('n8', 60), SFX.click);
  rainBed(T0, wt('n8', 60), CLIP.n9, 0.9, 1);
  // ---- back on the bench
  at(CLIP.n9 - 0.1, SFX.boom); at(wt('n9', 2), SFX.gasp); rainBed(T0, CLIP.n9, END, 1); hum(T0, CLIP.n9, END, 1); drone(T0, CLIP.n9, END, 41, 1);
  at(wt('n9', 18), SFX.tink); at(wt('n9', 27), carve, we('n9', 32) - wt('n9', 27));
  at(wt('n9', 41), SFX.boom); at(wt('n9', 41), SFX.stinger); at(wt('n9', 45), SFX.whoosh, 0.4); at(wt('n9', 45) + 0.1, SFX.hit);
}
