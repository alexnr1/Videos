//@SOUND
function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t >= 0 && t < END) fn(T0 + t, ...a); };
  const span = (sc) => { let a = null, b = null; for (const l of LINES) if (l[1] === sc) { if (a === null) a = l[2] - 0.3; b = l[3] + 0.4; } return [a, b]; };
  const bed = (scs, fn, step) => { for (const sc of scs) { const [a, b] = span(sc); if (a === null) continue; for (let t = a; t < b; t += step) fn(t); } };
  // music: dark minor arpeggio + drone (ducks under the handle scene)
  const [ha, hb] = span('handle'); const half = 0.42, prog = [[110, 131, 165], [87, 110, 131], [98, 123, 147], [82, 104, 123]];
  for (let t = 0.3, i = 0; t < END - 0.3; t += half, i++) { if (t > ha && t < hb) continue; tone(T0 + t, prog[Math.floor(i / 8) % 4][[0, 1, 2, 1][i % 4]] * 2, half * 1.8, { type: 'triangle', gain: 0.02 }); }
  for (let t = 0; t < END - 0.5; t += 3) { tone(T0 + t, 55, 3.6, { type: 'sawtooth', gain: 0.026, lp: 260, a: 1 }); tone(T0 + t, 82.4, 3.6, { type: 'triangle', gain: 0.016, a: 1 }); }
  for (const l of LINES) { const i = LINES.indexOf(l); if (i > 0 && LINES[i - 1][1] !== l[1]) at(l[2] - 0.3, SFX.whoosh, 0.25); }
  // ambience beds
  bed(['title', 'candles', 'fire', 'handle', 'nightsplit', 'choice'], t => at(t, noise, 2.3, { type: 'bandpass', f: 2600, q: 0.4, gain: 0.05, a: 0.6 }), 2);           // rain
  bed(['streetA', 'split', 'dusk'], t => at(t, noise, 3.2, { type: 'lowpass', f: 500, gain: 0.05, a: 1 }), 3);                                                  // city wind
  bed(['school', 'crowd', 'flagpole'], t => { at(t, noise, 1.2, { type: 'bandpass', f: 520, q: 0.9, gain: 0.07, a: 0.3 }); at(t + 0.4, noise, 1.0, { type: 'bandpass', f: 900, q: 1.2, gain: 0.04, a: 0.3 }); }, 0.8);   // crowd murmur
  // hook: Jay bangs on the door
  for (let k = 0; k < 4; k++) at(ls('h1') + k * 0.75, SFX.thud);
  // path A
  at(ls('a2') + 1.5, tone, 300, 0.25, { type: 'square', gain: 0.04 }); at(ls('a2') + 2.4, noise, 0.4, { type: 'lowpass', f: 300, gain: 0.2 });
  for (let k = 0; k < 4; k++) at(ls('a3') + 3.2 + k * 1.5, SFX.tip, 600 + k * 120);
  at(EV.SURGE, SFX.crash); for (let t = EV.SURGE; t < le('a5') + 0.3; t += 0.3) at(t, noise, 0.5, { type: 'bandpass', f: 700, q: 0.8, gain: 0.12 });
  at(ls('a9') + 3.4, SFX.ding); at(ls('a9') + 5.6, SFX.ding);
  // path B: lock, failed flush, pour + flush, fridge, match strikes, fire, towel, the handle
  at(ls('b1') + 2.6, tone, 2200, 0.03, { type: 'square', gain: 0.08 }); at(ls('b1') + 2.66, tone, 1300, 0.05, { type: 'square', gain: 0.06 });
  at(ls('b2') + 1.4, tone, 180, 0.1, { type: 'square', gain: 0.06 }); at(ls('b2') + 1.5, noise, 0.15, { type: 'lowpass', f: 400, gain: 0.2 });
  at(ls('b3') + 2.6, noise, 2.2, { type: 'bandpass', f: 1400, q: 0.6, gain: 0.14, a: 0.3 }); at(EV.FLUSH2 - 0.2, noise, 1.6, { type: 'lowpass', f: 900, f2: 300, gain: 0.35, a: 0.1 });
  at(ls('b4') + 1.2, SFX.thud); for (const d of [1.0, 2.6]) { at(ls('b7') + d - 0.1, noise, 0.25, { type: 'highpass', f: 2500, gain: 0.25 }); at(ls('b7') + d, noise, 0.6, { type: 'bandpass', f: 800, gain: 0.08 }); }
  for (let t = ls('b8') - 0.3; t < EV.OUT; t += 0.11) at(t + 0.08 * Math.sin(t * 37), noise, 0.05, { type: 'highpass', f: 1800 + 900 * Math.sin(t * 13), gain: 0.12 + 0.08 * Math.sin(t * 7) });
  at(EV.SMOKE, SFX.crash); at(EV.OUT - 0.1, noise, 0.6, { type: 'lowpass', f: 600, gain: 0.5 }); at(EV.OUT, noise, 1.4, { type: 'highpass', f: 3000, f2: 6000, gain: 0.1 });
  for (let t = ls('b10'); t < le('b10b') + 0.4; t += 0.82) { at(t, tone, 60, 0.12, { gain: 0.55 }); at(t + 0.2, tone, 52, 0.14, { gain: 0.4 }); }
  at(EV.HANDLE, tone, 330, 1.6, { type: 'sawtooth', f2: 250, gain: 0.05, lp: 700 }); at(EV.HANDLE + 0.2, tone, 2600, 0.03, { type: 'square', gain: 0.05 });
  for (let k = 0; k < 5; k++) at(le('b10b') - 2.2 + k * 0.45, noise, 0.07, { type: 'lowpass', f: 700, gain: 0.3 * (1 - k / 6) });
  // radio, real, end
  at(ls('c2') - 0.2, noise, le('c2') - ls('c2') + 0.3, { type: 'bandpass', f: 1800, q: 0.7, gain: 0.05, a: 0.2 }); for (let t = ls('c2'); t < ls('c2') + 2; t += 0.12) at(t, noise, 0.03, { type: 'highpass', f: 4000, gain: 0.1 });
  at(ls('c4') + 2.4, tone, 220, 0.8, { type: 'sawtooth', f2: 110, gain: 0.06, lp: 900 }); at(ls('c7') + 0.2, SFX.ding); at(le('c7') + 1.0, SFX.whoosh, 0.4);
}
function SCN0(sc) { for (const l of LINES) if (l[1] === sc) return l[2]; return 0; }
