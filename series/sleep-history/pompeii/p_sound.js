//@SOUND
function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t >= 0 && t < END) fn(T0 + t, ...a); };
  const spans = keys => RUNS.filter(q => keys.includes(q.key)).map(q => [q.a, q.b]);
  const bed = (keys, fn, step) => { for (const [a, b] of spans(keys)) for (let t = a, i = 0; t < b; t += step, i++) fn(t, i); };
  const sadA = SCN0('mtn'), sadB = SCN0('ruins');
  // music: a slow warm pad, long attacks; minor colour for the eruption and the casts
  const MAJ = [[130.81, 164.81, 196, 246.94], [110, 130.81, 164.81, 196], [87.31, 110, 130.81, 164.81], [98, 123.47, 146.83, 164.81]];
  const MIN = [[110, 130.81, 164.81, 220], [87.31, 110, 130.81, 164.81], [98, 116.54, 146.83, 196], [82.41, 98, 123.47, 164.81]];
  for (let t = 0.5, i = 0; t < END - 2; t += 8, i++) { const sad = t > sadA - 2 && t < sadB - 2, ch = (sad ? MIN : MAJ)[i % 4], g = sad ? 0.014 : 0.016;
    for (const f of ch) { tone(T0 + t, f, 10.5, { type: 'sine', gain: g, a: 3.2 }); tone(T0 + t + 0.4, f * 2, 9, { type: 'triangle', gain: g * 0.35, a: 3.5, lp: 1200 }); }
    tone(T0 + t, ch[0] / 2, 10, { type: 'sine', gain: 0.02, a: 3 });
    for (let k = 0; k < 2; k++) { const n = ch[Math.floor(hash(i * 7 + k) * 4)] * 4; tone(T0 + t + 2 + k * 3.2 + hash(i + k), n, 3.4, { type: 'sine', gain: 0.008, a: 0.02 }); } }
  // ambience
  bed(['bay', 'title', 'nightBay', 'good', 'mtn', 'pliny', 'ship'], (t, i) => at(t, noise, 4.2, { type: 'lowpass', f: 380 + 200 * hash(i), gain: 0.06, a: 1.8 }), 2.6);
  bed(['dawn', 'street', 'forum', 'garden', 'amphOut', 'grass', 'ruins', 'obs'], (t, i) => { if (hash(i + 3) < 0.55) { const f = 2600 + 1600 * hash(i); for (let k = 0; k < 2 + (i % 3); k++) at(t + k * 0.12, tone, f + k * 180, 0.07, { f2: f * 1.25, gain: 0.018 }); } }, 1.7);
  bed(['domus', 'street', 'garden'], (t) => at(t, noise, 2.2, { type: 'bandpass', f: 3200, q: 0.6, gain: 0.018, a: 0.6 }), 1.6);
  bed(['forum', 'thermo', 'street', 'bathA'], (t, i) => at(t, noise, 1.3, { type: 'bandpass', f: 420 + 260 * hash(i), q: 1.1, gain: 0.022, a: 0.4 }), 0.9);
  bed(['nightSt', 'dinner', 'good'], (t, i) => { if (hash(i + 9) < 0.6) for (let k = 0; k < 3; k++) at(t + k * 0.07, tone, 4300, 0.035, { type: 'square', gain: 0.0035 }); }, 0.9);
  bed(['bakery', 'dinner', 'bathH'], (t, i) => at(t + hash(i) * 0.3, noise, 0.04, { type: 'highpass', f: 2500, gain: 0.03 * hash(i + 1) }), 0.37);
  bed(['bakery'], (t) => at(t, noise, 3.2, { type: 'lowpass', f: 260, gain: 0.04, a: 1 }), 2.8);
  bed(['bathC'], (t) => at(t, noise, 3, { type: 'highpass', f: 4500, gain: 0.008, a: 1 }), 2.5);
  bed(['bathC', 'bathF'], (t, i) => at(t + hash(i), tone, 1300, 0.12, { f2: 600, gain: 0.03 }), 2.1);
  // carts on the stones, a dog
  const cart = (t, d = 5) => { at(t, noise, d, { type: 'lowpass', f: 220, gain: 0.07, a: 1.5 }); for (let k = 0; k < d / 0.55; k++) at(t + 0.6 + k * 0.55, noise, 0.05, { type: 'lowpass', f: 700, gain: 0.05 }); };
  cart(ls('d1') + 1.2); cart(ls('s3') + 2, 8); cart(ls('n4') - 0.5, 7); cart(ls('z5') + 2.5, 5);
  at(ls('d2') + 0.3, tone, 420, 0.12, { type: 'sawtooth', f2: 300, gain: 0.025, lp: 900 });
  // fountain splash, pour of plaster: nothing sharp, nothing loud
  at(ls('w8') + 1.5, noise, 1.6, { type: 'lowpass', f: 900, f2: 300, gain: 0.05, a: 0.3 });
}
