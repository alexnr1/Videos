Object.assign(SFX, {
  buzzer: T => { tone(T, 98, 0.75, { type: 'square', gain: 0.13, lp: 1400 }); tone(T, 104, 0.75, { type: 'sawtooth', gain: 0.1, lp: 1200 }); },
  tick: T => { tone(T, 1500, 0.06, { type: 'square', gain: 0.06, lp: 4000 }); noise(T, 0.03, { type: 'highpass', f: 3000, gain: 0.2 }); },
  bigTick: T => { tone(T, 880, 0.18, { type: 'triangle', gain: 0.22 }); tone(T, 1760, 0.12, { gain: 0.08 }); },
  bonk: T => { tone(T, 520, 0.12, { f2: 260, type: 'triangle', gain: 0.35 }); tone(T, 140, 0.25, { f2: 60, gain: 0.6 }); noise(T, 0.12, { type: 'lowpass', f: 2000, gain: 0.6 }); },
  chain: (T, dur) => { for (let k = 0; k < dur; k += 0.045) noise(T + k, 0.03, { f: 3500 + Math.random() * 2500, q: 6, gain: 0.16 }); },
  creak: T => { tone(T, 210, 0.55, { f2: 330, type: 'sawtooth', gain: 0.07, lp: 900, a: 0.05 }); tone(T + 0.12, 260, 0.4, { f2: 200, type: 'sawtooth', gain: 0.05, lp: 800 }); },
  drumroll: (T, dur) => { for (let k = 0, i = 0; k < dur; k += 0.055, i++) noise(T + k, 0.05, { f: 1600, q: 0.8, gain: 0.06 + 0.16 * (k / dur) }); },
  blop: T => { tone(T, 180 + Math.random() * 120, 0.12, { f2: 520, gain: 0.12 }); },
  gib: (T, n = 4, base = 600) => { for (let i = 0; i < n; i++) tone(T + i * 0.085, base * (0.85 + 0.35 * Math.random()), 0.07, { type: 'triangle', gain: 0.07, f2: base * (0.9 + 0.4 * Math.random()) }); },
  disco: (T0, dur) => { const b = 60 / 128; for (let k = 0, i = 0; k < dur; k += b / 2, i++) {
    if (i % 2 === 0) tone(T0 + k, 70, 0.16, { f2: 40, gain: 0.38 }); else noise(T0 + k, 0.05, { type: 'highpass', f: 6000, gain: 0.12 });
    tone(T0 + k, [110, 110, 165, 147][Math.floor(i / 2) % 4] * (i % 2 ? 2 : 1), b * 0.45, { type: 'sawtooth', gain: 0.06, lp: 1100 });
    if (i % 4 === 2) noise(T0 + k, 0.12, { f: 1800, q: 0.7, gain: 0.18 }); } },
  sproing: T => { tone(T, 150, 0.5, { f2: 900, type: 'triangle', gain: 0.3 }); for (let i = 0; i < 5; i++) tone(T + 0.15 + i * 0.07, 420 - i * 30, 0.07, { type: 'triangle', gain: 0.1 * (1 - i / 5) }); },
});
