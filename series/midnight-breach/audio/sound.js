// ======================================================= sound (made in the browser, no files)
let AC = null, master = null, bus = null, noiseBuf = null, muted = false;
function initAudio() {
  if (AC) return; const Ctor = window.AudioContext || window.webkitAudioContext; if (!Ctor) return;
  AC = new Ctor(); master = AC.createGain(); master.gain.value = muted ? 0 : 0.9;
  const comp = AC.createDynamicsCompressor(); comp.threshold.value = -14; comp.ratio.value = 4; master.connect(comp); comp.connect(AC.destination);
  noiseBuf = AC.createBuffer(1, AC.sampleRate * 2, AC.sampleRate); const d = noiseBuf.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
}
function env(g, T, peak, a, dur) { g.gain.setValueAtTime(0.0001, T); g.gain.linearRampToValueAtTime(peak, T + a); g.gain.exponentialRampToValueAtTime(0.0001, T + dur); }
function tone(T, f, dur, o = {}) {
  const osc = AC.createOscillator(), g = AC.createGain(); osc.type = o.type || 'sine'; osc.frequency.setValueAtTime(f, T);
  if (o.f2) osc.frequency.exponentialRampToValueAtTime(o.f2, T + dur);
  env(g, T, o.gain ?? 0.2, o.a ?? 0.01, dur); let node = osc;
  if (o.lp) { const fl = AC.createBiquadFilter(); fl.type = 'lowpass'; fl.frequency.value = o.lp; osc.connect(fl); node = fl; }
  node.connect(g); g.connect(bus); osc.start(T); osc.stop(T + dur + 0.05);
}
function noise(T, dur, o = {}) {
  const src = AC.createBufferSource(); src.buffer = noiseBuf; const fl = AC.createBiquadFilter(), g = AC.createGain();
  fl.type = o.type || 'bandpass'; fl.frequency.setValueAtTime(o.f || 1000, T); if (o.f2) fl.frequency.exponentialRampToValueAtTime(o.f2, T + dur); fl.Q.value = o.q ?? 1;
  env(g, T, o.gain ?? 0.2, o.a ?? 0.005, dur); src.connect(fl); fl.connect(g); g.connect(bus); src.start(T, Math.random()); src.stop(T + dur + 0.05);
}
const SFX = {
  step: T => { noise(T, 0.06, { type: 'lowpass', f: 900, gain: 0.16 }); },
  tip: (T, f = 700) => tone(T, f, 0.14, { type: 'triangle', gain: 0.16 }),
  thud: T => { tone(T, 110, 0.32, { f2: 40, gain: 0.7 }); noise(T, 0.18, { type: 'lowpass', f: 500, gain: 0.45 }); },
  ding: T => { tone(T, 1320, 0.7, { gain: 0.16 }); tone(T, 1980, 0.5, { gain: 0.07 }); },
  poof: T => { noise(T, 0.5, { f: 1400, f2: 300, q: 0.8, gain: 0.45 }); tone(T, 700, 0.3, { type: 'triangle', f2: 180, gain: 0.12 }); },
  scribble: (T, dur) => { for (let k = 0; k < dur; k += 0.075) noise(T + k, 0.065, { f: 2600 + Math.random() * 1600, q: 3, gain: 0.05 + Math.random() * 0.06 }); },
  chomp: T => { noise(T, 0.09, { type: 'lowpass', f: 1800, gain: 0.5 }); tone(T, 220, 0.06, { type: 'square', gain: 0.05 }); },
  gulp: T => tone(T, 320, 0.16, { f2: 140, gain: 0.25 }),
  pat: T => noise(T, 0.06, { type: 'lowpass', f: 700, gain: 0.3 }),
  burp: T => tone(T, 120, 0.45, { type: 'sawtooth', f2: 75, gain: 0.22, lp: 700 }),
  whoosh: (T, dur = 0.3, up = true) => noise(T, dur, { f: up ? 400 : 2200, f2: up ? 2200 : 400, q: 1.2, gain: 0.25, a: dur * 0.4 }),
  boing: T => { tone(T, 180, 0.18, { f2: 520, gain: 0.2 }); tone(T + 0.18, 520, 0.22, { f2: 260, gain: 0.16 }); },
  sputter: T => { for (let i = 0; i < 4; i++) { noise(T + i * 0.09, 0.06, { type: 'lowpass', f: 320, gain: 0.5 }); tone(T + i * 0.09, 55, 0.06, { type: 'square', gain: 0.08 }); } },
  rev: (T, dur) => tone(T, 55, dur, { type: 'sawtooth', f2: 150, gain: 0.2, lp: 900, a: 0.2 }),
  vroom: T => tone(T, 150, 0.4, { type: 'sawtooth', f2: 260, gain: 0.28, lp: 1400 }),
  crash: T => { noise(T, 0.9, { type: 'lowpass', f: 4000, f2: 500, gain: 0.9 }); tone(T, 80, 0.5, { f2: 30, gain: 0.8 });
    for (const f of [930, 1290, 1720]) tone(T + Math.random() * 0.05, f, 0.25, { type: 'square', gain: 0.03 }); },
  fall: (T, dur) => tone(T, 1900, dur, { f2: 420, gain: 0.1, a: 0.05 }),
  tweet: T => { tone(T, 2600, 0.07, { f2: 3400, gain: 0.07 }); tone(T + 0.1, 2800, 0.07, { f2: 3600, gain: 0.06 }); },
  pop: T => tone(T, 450, 0.09, { f2: 950, gain: 0.25 }),
  snore: (T, loud = 1) => { noise(T, 1.0, { type: 'lowpass', f: 260, f2: 520, gain: 0.22 * loud, a: 0.5 }); tone(T, 70, 0.9, { type: 'sawtooth', gain: 0.04 * loud, lp: 300, a: 0.5 }); },
  gasp: T => noise(T, 0.22, { f: 3200, q: 2, gain: 0.18, a: 0.03 }),
  sting: T => { [[196, 0], [185, 0.32], [147, 0.64]].forEach(([f, d], i) => tone(T + d, f, i === 2 ? 1.0 : 0.28, { type: 'sawtooth', gain: 0.2, lp: 900 })); },
  fanfare: T => { [[523, 0, 0.14], [659, 0.15, 0.14], [784, 0.3, 0.5]].forEach(([f, d, l]) => tone(T + d, f, l, { type: 'square', gain: 0.07, lp: 2400 })); },
  yawn: T => tone(T, 330, 0.9, { f2: 170, gain: 0.08, a: 0.2 }),
  scratch: T => noise(T, 0.35, { f: 3000, f2: 500, q: 2, gain: 0.4 }),
  tbc: T => { [[110, 0], [131, 0.3], [147, 0.6], [165, 0.9], [147, 1.2], [131, 1.5], [110, 1.8]].forEach(([f, d]) => tone(T + d, f, 0.32, { type: 'triangle', gain: 0.35 })); },
};
function music(T0, from, to, vol = 1, bpm = 116) {          // jaunty little loop: bass + plucks (original)
  const beat = 60 / bpm, prog = [[131, [262, 330, 392]], [175, [349, 440, 523]], [196, [392, 494, 587]], [131, [262, 330, 392]]];
  let i = 0;
  for (let t = from; t < to; t += beat, i++) {
    const bar = Math.floor(i / 4) % 4, b = i % 4, [root, ch] = prog[bar];
    if (b === 0 || b === 2) tone(T0 + t, b === 0 ? root : root * 1.5, beat * 0.9, { type: 'triangle', gain: 0.11 * vol });
    else ch.forEach((f, j) => tone(T0 + t + j * 0.012, f, 0.16, { type: 'square', gain: 0.018 * vol, lp: 2200 }));
  }
}
Object.assign(SFX, {
  clack: T => { noise(T, 0.05, { type: 'highpass', f: 1500, gain: 0.35 }); tone(T, 180, 0.08, { type: 'square', gain: 0.06 }); },
  squeak: T => { for (let i = 0; i < 4; i++) tone(T + i * 0.07, 1800 + (i % 2) * 300, 0.06, { type: 'triangle', gain: 0.07 }); },
  rub: (T, dur) => { for (let k = 0; k < dur; k += 0.07) tone(T + k, 1500 + (Math.floor(k / 0.07) % 2) * 350, 0.05, { type: 'triangle', gain: 0.06 }); },
  raspberry: T => { tone(T, 95, 0.45, { type: 'sawtooth', gain: 0.18, lp: 900 }); noise(T, 0.45, { type: 'lowpass', f: 700, gain: 0.25 }); },
  snicker: T => { for (let i = 0; i < 4; i++) tone(T + i * 0.11, 900 - i * 40, 0.07, { type: 'triangle', gain: 0.08 }); },
  stomp: T => { tone(T, 70, 0.18, { f2: 40, gain: 0.45 }); noise(T, 0.08, { type: 'lowpass', f: 400, gain: 0.3 }); },
  hiss: (T, dur = 0.5) => noise(T, dur, { type: 'highpass', f: 2500, gain: 0.12, a: 0.05 }),
  growl: T => tone(T, 75, 0.6, { type: 'sawtooth', gain: 0.12, lp: 400, a: 0.05 }),
  doing: T => { for (let i = 0; i < 6; i++) tone(T + i * 0.08, 240 + (i % 2) * 40, 0.08, { type: 'triangle', gain: 0.12 * (1 - i / 6) }); },
  slide: T => tone(T, 900, 0.25, { f2: 400, gain: 0.08, type: 'triangle' }),
  tension: (T, dur) => { for (let k = 0; k < dur; k += 0.25) { const f = k % 1 < 0.5 ? 131 : 139; tone(T + k, f, 0.22, { type: 'sawtooth', gain: 0.09, lp: 1200 }); tone(T + k, f * 2, 0.18, { type: 'triangle', gain: 0.07 }); } },
  clang: T => { for (const [f, g] of [[620, 0.16], [1013, 0.1], [1460, 0.07], [2210, 0.04]]) tone(T, f, 1.1, { type: 'triangle', gain: g }); noise(T, 0.08, { type: 'highpass', f: 2000, gain: 0.5 }); tone(T, 90, 0.3, { f2: 45, gain: 0.5 }); },
  roar: T => { tone(T, 110, 1.3, { type: 'sawtooth', f2: 70, gain: 0.32, lp: 700, a: 0.12 }); tone(T, 165, 1.2, { type: 'sawtooth', f2: 95, gain: 0.16, lp: 900, a: 0.12 });
    noise(T, 1.3, { type: 'lowpass', f: 900, f2: 300, gain: 0.5, a: 0.12 }); },
  rumble: (T, dur) => { noise(T, dur, { type: 'lowpass', f: 160, gain: 0.5, a: 0.3 }); tone(T, 48, dur, { gain: 0.25, a: 0.3 }); },
  giggle: T => { for (let i = 0; i < 7; i++) tone(T + i * 0.12, (i % 2 ? 720 : 860) - i * 15, 0.09, { type: 'triangle', gain: 0.13, f2: (i % 2 ? 640 : 780) }); },
  inhale: (T, dur) => noise(T, dur, { f: 500, f2: 2400, q: 1.5, gain: 0.22, a: dur * 0.8 }),
  shimmer: (T, dur) => { for (let k = 0, i = 0; k < dur; k += 0.11, i++) tone(T + k, [1568, 1760, 2093, 2349, 2637][i % 5], 0.35, { gain: 0.05 }); },
  whomp: T => { tone(T, 200, 0.35, { f2: 55, gain: 0.55 }); noise(T, 0.3, { type: 'lowpass', f: 700, gain: 0.4 }); },
  swoosh: (T, dur = 0.4) => { noise(T, dur, { f: 300, f2: 3500, q: 1.4, gain: 0.45, a: dur * 0.5 }); },
  sniff: T => { for (let i = 0; i < 3; i++) noise(T + i * 0.16, 0.1, { f: 1600, q: 2, gain: 0.2, a: 0.04 }); },
  flap: T => noise(T, 0.18, { type: 'lowpass', f: 600, gain: 0.35, a: 0.05 }),
  fizz: (T, dur) => noise(T, dur, { type: 'highpass', f: 4000, gain: 0.06 }),
  boom: T => { tone(T, 60, 0.6, { f2: 30, gain: 0.8 }); noise(T, 0.7, { type: 'lowpass', f: 800, f2: 120, gain: 0.8 }); },
  kiss: T => { noise(T, 0.05, { type: 'highpass', f: 2000, gain: 0.3 }); tone(T + 0.02, 1400, 0.08, { f2: 2000, gain: 0.08 }); },
  slideDown: (T, dur) => tone(T, 700, dur, { type: 'triangle', f2: 180, gain: 0.07, a: 0.05 }),
  splat: T => { noise(T, 0.35, { type: 'lowpass', f: 900, f2: 200, gain: 0.9 }); tone(T, 140, 0.25, { f2: 50, gain: 0.6 }); },
});
function arp(T0, from, to, vol, bpm = 116) {    // soft running arpeggio under the music, so it never drops out
  const half = 30 / bpm, prog = [[262, 330, 392], [349, 440, 523], [392, 494, 587], [262, 330, 392]];
  for (let t = from, i = 0; t < to; t += half, i++) { const ch = prog[Math.floor(i / 8) % 4]; tone(T0 + t, ch[[0, 1, 2, 1][i % 4]], half * 1.6, { type: 'triangle', gain: 0.035 * vol }); }
}
function battleDrums(T0, from, to, bpm) {      // kick + snare under the item barrage
  const beat = 60 / bpm; for (let t = from, i = 0; t < to; t += beat, i++) {
    if (i % 2 === 0) tone(T0 + t, 90, 0.18, { f2: 45, gain: 0.3 }); else noise(T0 + t, 0.1, { f: 1800, q: 0.7, gain: 0.13 });
  }
}

Object.assign(SFX, {
  click: T => { noise(T, 0.03, { type: 'highpass', f: 3000, gain: 0.5 }); tone(T, 1800, 0.06, { type: 'square', gain: 0.05 }); tone(T + 0.04, 2400, 0.05, { type: 'square', gain: 0.04 }); },
  slurp: T => { tone(T, 260, 0.35, { f2: 900, gain: 0.12, type: 'triangle' }); noise(T, 0.3, { f: 600, f2: 2000, q: 3, gain: 0.12 }); },
  crunch: T => { for (let i = 0; i < 4; i++) noise(T + i * 0.045, 0.05, { type: 'lowpass', f: 2500 - i * 300, gain: 0.55 }); tone(T, 140, 0.12, { f2: 70, gain: 0.3 }); },
  clap: T => { noise(T, 0.07, { f: 1500, q: 0.8, gain: 0.7 }); noise(T + 0.012, 0.05, { type: 'highpass', f: 2500, gain: 0.35 }); },
  burpBig: T => { tone(T, 95, 0.95, { type: 'sawtooth', f2: 58, gain: 0.3, lp: 600, a: 0.04 }); noise(T, 0.9, { type: 'lowpass', f: 500, gain: 0.3, a: 0.05 }); },
  pitter: T => tone(T, 1500 + Math.random() * 400, 0.03, { type: 'triangle', gain: 0.07 }),
  thunk: T => { tone(T, 160, 0.2, { f2: 60, gain: 0.5 }); noise(T, 0.06, { type: 'lowpass', f: 1200, gain: 0.4 }); },
  tinyVoice: (T, up = 1) => tone(T, 1100, 0.12, { f2: 1100 + 500 * up, type: 'triangle', gain: 0.08 }),
});
Object.assign(SFX, {
  laughLow: T => { for (let i = 0; i < 6; i++) tone(T + i * 0.13, (i % 2 ? 300 : 360) - i * 6, 0.1, { type: 'triangle', gain: 0.12, f2: i % 2 ? 260 : 320 }); },
  laughHigh: T => { for (let i = 0; i < 6; i++) tone(T + i * 0.12, (i % 2 ? 560 : 660) - i * 8, 0.09, { type: 'triangle', gain: 0.11, f2: i % 2 ? 500 : 600 }); },
  tinyCheer: T => { for (let i = 0; i < 3; i++) tone(T + i * 0.07, 1200 + i * 200 + Math.random() * 120, 0.09, { type: 'triangle', gain: 0.07, f2: 1700 + i * 200 }); },
  whistle: T => { tone(T, 1800, 0.14, { f2: 2500, gain: 0.08 }); tone(T + 0.18, 1800, 0.22, { f2: 2700, gain: 0.08 }); },
  chatter: (T, dur) => { for (let k = 0; k < dur; k += 0.07) noise(T + k, 0.03, { type: 'highpass', f: 2500, gain: 0.2 }); },
  roarTail: T => { tone(T, 78, 0.5, { type: 'sawtooth', f2: 66, gain: 0.28, lp: 700 }); tone(T, 112, 0.45, { type: 'sawtooth', f2: 92, gain: 0.12, lp: 900 }); },
  tiptoe: T => tone(T, 1300 + Math.random() * 200, 0.05, { type: 'triangle', gain: 0.06 }),
  hurk: T => { tone(T, 190, 0.2, { f2: 110, type: 'sawtooth', gain: 0.16, lp: 800 }); noise(T, 0.14, { type: 'lowpass', f: 600, gain: 0.35 }); },
  ptoo: T => { noise(T, 0.12, { f: 1800, q: 1.5, gain: 0.4 }); tone(T, 560, 0.12, { f2: 220, gain: 0.16 }); },
  plop: T => { tone(T, 320, 0.14, { f2: 120, gain: 0.4 }); noise(T, 0.07, { type: 'lowpass', f: 900, gain: 0.45 }); },
  whee: (T, dur) => tone(T, 600, dur, { f2: 1500, type: 'triangle', gain: 0.1 }),
  pant: (T, dur) => { for (let k = 0; k < dur; k += 0.17) noise(T + k, 0.09, { f: 1100, q: 1.2, gain: 0.16, a: 0.03 }); },
  wail: (T, dur) => { for (let k = 0; k < dur; k += 0.7) { tone(T + k, 520, 0.62, { f2: 360, type: 'sawtooth', gain: 0.07, lp: 1300, a: 0.06 }); tone(T + k, 780, 0.6, { f2: 540, type: 'triangle', gain: 0.05, a: 0.06 }); } },
  sobTiny: (T, dur) => { for (let k = 0; k < dur; k += 0.45) tone(T + k, 1500, 0.3, { f2: 1100, type: 'triangle', gain: 0.04, a: 0.03 }); },
});
Object.assign(SFX, {
  beep: (T, hi = 0) => tone(T, hi ? 1760 : 880, hi ? 0.4 : 0.18, { type: 'square', gain: 0.06, lp: 3000 }),
  shutter: T => { noise(T, 0.05, { type: 'highpass', f: 2500, gain: 0.6 }); noise(T + 0.07, 0.06, { type: 'highpass', f: 2000, gain: 0.5 }); tone(T, 2400, 0.25, { f2: 600, gain: 0.05 }); },
  shiver: (T, dur) => { for (let k = 0; k < dur; k += 0.05) tone(T + k, 900 + (Math.floor(k / 0.05) % 2) * 60, 0.04, { type: 'triangle', gain: 0.04 }); },
  aww: T => { tone(T, 620, 0.55, { f2: 440, type: 'triangle', gain: 0.1, a: 0.08 }); },
});

Object.assign(SFX, {
  groan: (T, p = 1, dur = 0.8, v = 1) => { tone(T, 92 * p, 0.2, { type: 'sawtooth', f2: 150 * p, gain: 0.14 * v, lp: 800, a: 0.04 });
    tone(T + 0.16, 150 * p, dur, { type: 'sawtooth', f2: 96 * p, gain: 0.18 * v, lp: 900, a: 0.08 }); tone(T + 0.16, 226 * p, dur, { type: 'triangle', f2: 140 * p, gain: 0.07 * v, a: 0.1 });
    noise(T, dur + 0.2, { type: 'lowpass', f: 650, gain: 0.1 * v, a: 0.1 }); },
  meteor: (T, dur) => { noise(T, dur, { f: 3500, f2: 350, q: 0.7, gain: 0.45, a: dur * 0.6 }); tone(T, 1500, dur, { f2: 110, type: 'triangle', gain: 0.09, a: dur * 0.5 }); },
  mow: (T, dur) => { for (let k = 0; k < dur; k += 0.055) tone(T + k, 62 + 6 * Math.sin(k * 30), 0.05, { type: 'square', gain: 0.05, lp: 420 }); noise(T, dur, { type: 'lowpass', f: 320, gain: 0.1, a: 0.1 }); },
  zap: T => { tone(T, 1700, 0.45, { f2: 260, type: 'square', gain: 0.04, lp: 3200 }); noise(T, 0.4, { type: 'highpass', f: 3500, gain: 0.08 }); tone(T, 880, 0.3, { f2: 1760, gain: 0.05 }); },
  slam: T => { tone(T, 90, 0.45, { f2: 38, gain: 0.85 }); noise(T, 0.3, { type: 'lowpass', f: 1600, f2: 300, gain: 0.8 }); noise(T, 0.05, { type: 'highpass', f: 2000, gain: 0.5 }); },
  knock: T => { tone(T, 210, 0.1, { f2: 120, gain: 0.45 }); noise(T, 0.04, { type: 'lowpass', f: 1500, gain: 0.5 }); },
  bang: T => { tone(T, 110, 0.3, { f2: 45, gain: 0.7 }); noise(T, 0.2, { type: 'lowpass', f: 900, gain: 0.6 }); },
  splash: T => { noise(T, 0.45, { f: 1300, f2: 350, q: 0.6, gain: 0.55 }); tone(T, 300, 0.16, { f2: 110, gain: 0.3 }); },
  shuffle: T => noise(T, 0.14, { type: 'lowpass', f: 500, gain: 0.13, a: 0.04 }),
  ow: T => tone(T, 420, 0.3, { f2: 200, type: 'sawtooth', gain: 0.08, lp: 1200 }),
  creak: (T, dur = 0.4) => tone(T, 300, dur, { f2: 520, type: 'sawtooth', gain: 0.04, lp: 1400, a: 0.05 }),
  say: (T, n = 3, f = 700) => { for (let i = 0; i < n; i++) tone(T + i * 0.09, f * (1 + 0.12 * Math.sin(i * 2.3 + f)), 0.07, { type: 'triangle', gain: 0.1 }); },
});
function musicZ(T0, from, to, vol = 1, bpm = 100) {        // the zombie theme: same little band, in a minor key (original)
  const beat = 60 / bpm, prog = [[110, [220, 262, 330]], [87.3, [175, 220, 262]], [98, [196, 247, 294]], [82.4, [165, 208, 247]]];
  let i = 0;
  for (let t = from; t < to - 0.01; t += beat, i++) {
    const bar = Math.floor(i / 4) % 4, b = i % 4, [root, ch] = prog[bar];
    if (b === 0 || b === 2) tone(T0 + t, b === 0 ? root : root * 1.5, beat * 0.9, { type: 'triangle', gain: 0.12 * vol });
    else ch.forEach((f, j) => tone(T0 + t + j * 0.012, f, 0.16, { type: 'square', gain: 0.018 * vol, lp: 2000 }));
  }
}
function arpZ(T0, from, to, vol, bpm = 100) {
  const half = 30 / bpm, prog = [[220, 262, 330], [175, 220, 262], [196, 247, 294], [165, 208, 247]];
  for (let t = from, i = 0; t < to - 0.01; t += half, i++) { const ch = prog[Math.floor(i / 8) % 4]; tone(T0 + t, ch[[0, 1, 2, 1][i % 4]] * 2, half * 1.6, { type: 'triangle', gain: 0.035 * vol }); }
}

Object.assign(SFX, {
  buzz: (T, dur = 0.12) => { tone(T, 120, dur, { type: 'sawtooth', gain: 0.1, lp: 1800 }); noise(T, dur, { type: 'highpass', f: 3000, gain: 0.12 }); },
  tink: T => { tone(T, 2350, 0.25, { type: 'triangle', gain: 0.12 }); tone(T, 3520, 0.15, { gain: 0.04 }); },
  blorp: (T, big = 1) => { tone(T, 220 * big, 0.35, { f2: 70, gain: 0.4 }); noise(T, 0.3, { type: 'lowpass', f: 700, f2: 200, gain: 0.35 }); tone(T + 0.18, 420, 0.12, { f2: 900, gain: 0.08, type: 'triangle' }); },
  drip: T => { tone(T, 1500, 0.12, { f2: 500, gain: 0.12 }); tone(T + 0.04, 900, 0.08, { gain: 0.05, type: 'triangle' }); },
  heart: T => { tone(T, 58, 0.14, { f2: 40, gain: 0.55 }); tone(T + 0.2, 52, 0.14, { f2: 36, gain: 0.42 }); },
  clunk: T => { tone(T, 70, 0.6, { f2: 32, gain: 0.8 }); noise(T, 0.25, { type: 'lowpass', f: 600, gain: 0.6 }); tone(T, 180, 0.08, { type: 'square', gain: 0.08 }); },
  scream: (T, dur = 0.7) => { tone(T, 640, dur, { type: 'sawtooth', f2: 820, gain: 0.07, lp: 2400, a: 0.03 }); tone(T, 960, dur, { type: 'triangle', f2: 1240, gain: 0.05, a: 0.03 }); },
  stinger: T => { for (const f of [110, 116.5, 233, 349]) tone(T, f, 1.6, { type: 'sawtooth', gain: 0.07, lp: 1500, a: 0.02 }); noise(T, 0.6, { type: 'lowpass', f: 1200, gain: 0.3 }); },
});
function hum(T0, from, to, v = 1) { for (let t = from; t < to - 0.05; t += 0.45) { tone(T0 + t, 60, 0.6, { type: 'sawtooth', gain: 0.03 * v, lp: 320, a: 0.12 }); tone(T0 + t, 120, 0.6, { type: 'triangle', gain: 0.02 * v, a: 0.12 }); } }
function dread(T0, from, to, v = 1) { for (let t = from; t < to - 0.05; t += 0.9) { tone(T0 + t, 55, 1.2, { type: 'sawtooth', gain: 0.07 * v, lp: 260, a: 0.3 }); tone(T0 + t, 82.4, 1.2, { type: 'triangle', gain: 0.05 * v, a: 0.3 }); noise(T0 + t, 1.0, { type: 'lowpass', f: 200, gain: 0.12 * v, a: 0.3 }); } }
function musicBox(T0, from, to, v = 1, bpm = 100) {   // a wind-up music box in A minor (original melody)
  const beat = 60 / bpm / 2, mel = [880, 1047, 988, 880, 659, 0, 784, 740, 659, 587, 659, 0, 523, 587, 659, 880, 831, 659, 0, 0, 880, 1047, 1319, 1175, 988, 880, 831, 0, 659, 740, 831, 880];
  const bass = [220, 220, 175, 175, 196, 196, 165, 165];
  for (let t = from, i = 0; t < to - 0.02; t += beat, i++) {
    const n = mel[i % mel.length]; if (n) { tone(T0 + t, n, 0.9, { type: 'triangle', gain: 0.07 * v }); tone(T0 + t, n * 2.003, 0.4, { gain: 0.018 * v }); }
    if (i % 4 === 0) tone(T0 + t, bass[Math.floor(i / 4) % 8], beat * 4, { type: 'sine', gain: 0.12 * v, a: 0.02 });
  }
}
function staticHiss(T0, from, to, v = 1) { for (let t = from; t < to - 0.05; t += 0.3) noise(T0 + t, 0.4, { type: 'bandpass', f: 2800, q: 0.4, gain: 0.07 * v, a: 0.05 }); }
Object.assign(SFX, {
  siren: (T, dur) => { for (let t = 0; t < dur - 0.05; t += 0.5) { tone(T + t, 620, 0.5, { type: 'sawtooth', f2: 920, gain: 0.05, lp: 2200 }); } },
  sizzle: T => { noise(T, 0.9, { type: 'highpass', f: 2500, gain: 0.35, a: 0.01 }); noise(T, 0.5, { type: 'bandpass', f: 1200, f2: 4000, q: 0.6, gain: 0.25 }); tone(T, 180, 0.25, { f2: 70, gain: 0.25 }); },
  plunk: T => { tone(T, 320, 0.22, { f2: 110, gain: 0.3 }); noise(T, 0.25, { type: 'lowpass', f: 900, gain: 0.25 }); },
  crumble: T => { for (let k = 0; k < 9; k++) noise(T + k * 0.045 + 0.02 * Math.sin(k * 7), 0.08, { type: 'bandpass', f: 700 + 900 * ((k * 37) % 5) / 5, q: 1.2, gain: 0.25 }); tone(T, 110, 0.35, { f2: 50, gain: 0.25 }); },
  crackS: T => { noise(T, 0.12, { type: 'highpass', f: 1800, gain: 0.55, a: 0.002 }); tone(T, 160, 0.25, { type: 'square', f2: 60, gain: 0.12, lp: 900 }); },
  ooh: (T, up = 1) => { for (const [f, d] of [[220, 0], [277, 0.01], [330, 0.02], [262, 0.015]]) tone(T + d, f, 1.0, { type: 'sawtooth', f2: f * (up > 0 ? 0.82 : 1.15), gain: 0.025, lp: 700, a: 0.12 }); noise(T, 0.9, { type: 'bandpass', f: 500, q: 1.2, gain: 0.06, a: 0.15 }); },
  cheer: (T, dur = 1.4) => { noise(T, dur, { type: 'bandpass', f: 1400, q: 0.5, gain: 0.16, a: 0.15 }); for (let k = 0; k < 10; k++) tone(T + k * 0.11, 500 + 300 * ((k * 13) % 7) / 7, 0.18, { type: 'triangle', f2: 800, gain: 0.02 }); },
  drumroll: (T, dur) => { for (let t = 0; t < dur; t += 0.045) noise(T + t, 0.05, { type: 'bandpass', f: 1600, q: 0.8, gain: 0.05 + 0.1 * t / dur }); },
  hit: T => { tone(T, 70, 0.5, { f2: 35, gain: 0.5 }); noise(T, 0.35, { type: 'lowpass', f: 1500, gain: 0.35 }); },
  camera: T => { noise(T, 0.03, { type: 'highpass', f: 3000, gain: 0.3 }); noise(T + 0.08, 0.05, { type: 'highpass', f: 2200, gain: 0.25 }); },
  psst: T => noise(T, 0.5, { type: 'highpass', f: 4000, gain: 0.12, a: 0.05 }),
  page: T => noise(T, 0.18, { type: 'bandpass', f: 3200, f2: 1800, q: 0.7, gain: 0.18 }),
});
function lavaBed(T0, from, to, v = 1) {          // bubbling, glooping lava under everything once the floor melts
  for (let t = from; t < to - 0.05; t += 0.6) { noise(T0 + t, 0.9, { type: 'lowpass', f: 260, gain: 0.14 * v, a: 0.25 }); }
  for (let t = from, k = 0; t < to - 0.1; t += 0.23 + 0.3 * ((k * 7) % 5) / 5, k++) tone(T0 + t, 140 + 90 * ((k * 11) % 7) / 7, 0.09, { f2: 320, gain: 0.05 * v });
}
function showTune(T0, from, to, v = 1, bpm = 124) { music(T0, from, to, v, bpm); arp(T0, from, to, v, bpm); }
function tenseLoop(T0, from, to, v = 1, bpm = 132) {  // a pulsing minor loop for the rounds (original)
  const beat = 60 / bpm, bass = [110, 110, 131, 98];
  for (let t = from, i = 0; t < to - 0.02; t += beat / 2, i++) { const b = bass[Math.floor(i / 8) % 4];
    tone(T0 + t, i % 2 ? b * 2 : b, beat * 0.45, { type: 'sawtooth', gain: 0.05 * v, lp: 900 });
    if (i % 4 === 2) tone(T0 + t, b * 4 * (i % 8 === 2 ? 1.5 : 1.19), beat * 0.4, { type: 'triangle', gain: 0.04 * v }); }
  battleDrums(T0, from, to, bpm);
}
