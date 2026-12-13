// sound for the hook (the voice is mixed in afterwards)
function sub(T, f = 46, d = 1.4, g = 0.8) { tone(T, f + 40, d, { f2: f * 0.6, gain: g, a: 0.005 }); noise(T, 0.35, { type: 'lowpass', f: 380, gain: 0.6 }); }
function thunder(T, d = 1.8, g = 1) { noise(T, 0.25, { f: 2600, f2: 900, q: 0.6, gain: 0.45 * g }); noise(T + 0.05, d, { type: 'lowpass', f: 420, f2: 90, gain: 0.7 * g, a: 0.08 }); tone(T, 60, d * 0.7, { f2: 32, gain: 0.45 * g }); }
function flap(T, g = 1) { noise(T, 0.16, { type: 'lowpass', f: 700, f2: 240, gain: 0.32 * g, a: 0.04 }); }
function wsh(T, d = 0.32) { noise(T, d, { f: 300, f2: 3600, q: 0.9, gain: 0.42, a: d * 0.85 }); }
function snarl(T, d = 0.6, g = 1) { tone(T, 72, d, { type: 'sawtooth', f2: 58, gain: 0.16 * g, lp: 520, a: 0.05 }); noise(T, d, { f: 340, q: 3, gain: 0.22 * g, a: 0.06 }); }
function snap(T) { noise(T, 0.07, { f: 2600, q: 1.2, gain: 0.6 }); tone(T, 160, 0.09, { type: 'square', f2: 60, gain: 0.12 }); }
function scheduleSound(T0) {
  if (!AC) return;
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t >= 0 && t < END) fn(T0 + t, ...a); };
  // drone bed the whole way
  dread(T0, 0, 9.0, 0.9); for (let t = 0; t < 9; t += 2.0) pad(T0 + t, [33, 40, 45, 46], 2.4, 1.6);
  // 0.0 instant lineup: boom + thunder crack
  at(0, sub, 42, 1.8, 0.95); at(0, SFX.slam); at(0, SFX.stinger); at(0.02, thunder, 1.4, 0.6);
  for (let t = 0.1; t < 2.3; t += 0.59) at(t, flap, 0.5);
  at(0.08, snarl, 0.8, 0.7);
  at(1.53, thunder, 1.6, 1); at(1.55, sub, 38, 1.2, 0.7); at(1.78, T => noise(T, 0.12, { f: 3200, q: 0.7, gain: 0.35 }));
  // every cut: whoosh in, hit on the cut
  for (const c of [2.35, 3.35, 4.42, 5.37, 6.32, 7.17, 8.08]) { at(c - 0.3, wsh, 0.32); at(c, sub, 52, 0.5, 0.55); }
  // Jack
  at(2.37, T => { tone(T, 110, 0.3, { type: 'sawtooth', f2: 420, gain: 0.08, lp: 900 }); });
  for (let t = 2.4; t < 4.4; t += 0.59) at(t, flap, 1.1);
  at(2.85, snap); at(3.4, snap); at(3.95, snap); at(2.86, T => noise(T, 0.5, { f: 1800, f2: 600, q: 2, gain: 0.18, a: 0.05 }));
  at(3.36, SFX.hiss || (() => {}), 0.8);
  // Black Shuck
  at(4.44, snarl, 1.0, 1.3); at(4.62, snap); at(5.37, SFX.stinger); at(5.4, snarl, 0.5, 1.2);
  at(5.85, snap); at(5.85, sub, 40, 1.3, 1); at(5.84, thunder, 1.4, 0.9); at(5.9, SFX.growl || snarl);
  // the Constable
  at(6.34, T => tone(T, 880, 0.08, { type: 'square', gain: 0.03 })); for (let t = 6.4; t < 8.0; t += 0.6) at(t, T => noise(T, 0.05, { type: 'lowpass', f: 600, gain: 0.25 }));
  at(7.22, SFX.shimmer || (() => {}), 1.2); at(7.29, T => noise(T, 0.6, { f: 500, f2: 5000, q: 0.8, gain: 0.3, a: 0.1 })); at(7.29, sub, 60, 0.7, 0.5);
  for (const n of [57, 64, 69]) at(7.29, T => tone(T, NOTE(n), 0.7, { type: 'triangle', gain: 0.05, a: 0.05 }));
  // the stakes
  for (const t of [8.12, 8.5, 8.8]) at(t, SFX.heart);
  for (let t = 8.15; t < 8.98; t += 0.11) at(t, T => noise(T, 0.03, { f: 3000 + Math.random() * 2000, q: 4, gain: 0.08 }));
  // lights out
  at(8.98, T => noise(T, 0.08, { f: 1200, q: 2, gain: 0.4 })); at(9.0, sub, 36, 1.2, 1); at(9.0, SFX.slam);
  at(9.15, SFX.stinger); at(9.15, T => noise(T, 0.5, { f: 3400, f2: 1800, q: 5, gain: 0.22, a: 0.01 })); at(9.42, sub, 44, 0.6, 0.6); at(9.44, snarl, 0.55, 1.4);
}
