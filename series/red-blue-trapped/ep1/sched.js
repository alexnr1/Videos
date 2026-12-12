function pad(T0, from, to, vol = 1, root = 110) {     // slow dark chord swells (original)
  const prog = [[1, 1.189, 1.498], [0.794, 1, 1.189], [0.891, 1.059, 1.335], [0.749, 0.944, 1.122]], len = 3.4;
  for (let t = from, i = 0; t < to; t += len, i++) { const ch = prog[i % 4];
    ch.forEach((m, j) => { tone(T0 + t, root * m, len + 1.2, { type: 'sawtooth', gain: 0.022 * vol, lp: 520, a: 1.1 }); tone(T0 + t + 0.02, root * m * 1.006, len + 1.2, { type: 'triangle', gain: 0.03 * vol, a: 1.1 }); });
    tone(T0 + t, root * ch[0] / 2, len + 0.8, { gain: 0.09 * vol, a: 0.6 }); }
}
function pulse(T0, from, to, vol = 1, every = 0.75) { for (let t = from; t < to; t += every) { tone(T0 + t, 62, 0.25, { f2: 44, gain: 0.2 * vol }); tone(T0 + t + 0.18, 58, 0.2, { f2: 42, gain: 0.12 * vol }); } }
function plinks(T0, from, to, vol = 1) { const n = [880, 1047, 1319, 988, 1175, 784]; for (let t = from, i = 0; t < to; t += 0.85, i++) tone(T0 + t, n[i % 6], 0.9, { type: 'triangle', gain: 0.025 * vol }); }
function lavaAmb(T0, from, to) { for (let t = from; t < to; t += 2) { noise(T0 + t, 2.4, { type: 'lowpass', f: 220, gain: 0.16, a: 0.6 }); }
  for (let t = from; t < to; t += 0.37 + (t * 7 % 0.3)) tone(T0 + t, 90 + (t * 13 % 60), 0.12, { f2: 60, gain: 0.06 }); }
function drone(T0, from, to, f = 55, vol = 1) { for (let t = from; t < to; t += 2.2) { tone(T0 + t, f, 4.6, { gain: 0.07 * vol, a: 1.6 }); tone(T0 + t + 0.3, f * 2, 4.4, { type: 'triangle', gain: 0.025 * vol, a: 1.6 }); } }
function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  const root = AC.createGain(); root.connect(master); bus = root;
  const mbus = AC.createGain(); mbus.connect(root);
  // duck the music under every voice line
  mbus.gain.setValueAtTime(1, T0);
  for (const L of LINES) { mbus.gain.setTargetAtTime(0.4, T0 + L.t0 - 0.15, 0.08); mbus.gain.setTargetAtTime(1, T0 + L.end + 0.1, 0.25); }
  const at = (t, fn, ...a) => fn(T0 + t, ...a);
  // ---- music beds
  bus = mbus;
  drone(T0, 0, S_TITLE + 1.5, 49); drone(T0, S_TITLE + 1, S_LAVA, 55, 0.9); drone(T0, S_LAVA - 1, S_ELEV, 49); drone(T0, S_DOORS - 0.5, END - 1, 46, 1.1);
  at(S_TITLE + 0.6, SFX.rumble, 2.6); at(S_TITLE + 1.3, SFX.shimmer, 1.8);
  pad(T0, 0, S_TITLE, 1.1, 98); pulse(T0, 0.2, RW0, 1, 0.62);
  at(S_TITLE + 0.55, SFX.boom); at(S_TITLE + 0.5, SFX.sting);
  pad(T0, S_WHITE, S_LAVA, 0.75, 110); plinks(T0, S_WHITE + 0.5, S_LAVA, 0.8);
  pad(T0, S_LAVA, S_ELEV, 1.0, 98); pulse(T0, T('f8'), PULL, 0.9, 0.62);
  music(T0, S_ELEV, S_DOORS - 0.3, 0.55, 100);
  pad(T0, S_DOORS, S_ENDC, 1.0, 92); pulse(T0, CD0, S_ENDC, 1.2, 0.5);
  at(S_ENDC + 0.1, SFX.sting); at(S_ENDC + 0.25, SFX.thud); at(S_ENDC + 0.45, SFX.thud); plinks(T0, S_ENDC + 0.8, END, 1.2);
  // ---- SFX
  bus = root;
  lavaAmb(T0, 0, S_TITLE); lavaAmb(T0, S_LAVA, S_ELEV);
  at(RW0, SFX.whoosh, 1.3, false); at(RW0, SFX.slideDown, 1.4);
  at(S_TITLE + 0.55, SFX.crash);
  at(S_WHITE + 0.2, SFX.snore, 0.6); at(S_WHITE + 1.8, SFX.snore, 0.6);
  at(T('a2') - 0.5, SFX.gasp);
  at(T('a5') - 0.3, SFX.flap);
  const wR = E('a5') + 0.2; for (let k = 0; k < 1.5; k += 0.19) at(wR + k, SFX.step);
  for (let k = 0; k < 2.2; k += 0.4) at(walkEnd(430, 838, wR, 270) + 0.1 + k, SFX.thunk);
  at(T('a7') - 0.45, SFX.zap || SFX.fizz, 0.25); at(T('a7') - 0.45, SFX.beep, 1);
  at(T('a9') + 0.2, SFX.shimmer, 1.6);
  at(DOOR_OPEN, SFX.rumble, 1.1); at(DOOR_OPEN + 0.9, SFX.whoosh, 0.6, true);
  for (let k = 0; k < 1.6; k += 0.2) at(T('a12') + 0.2 + k, SFX.step);
  at(S_LAVA, SFX.whoosh, 0.5, true);
  for (let k = 0; k < 1.1; k += 0.2) at(S_LAVA + k, SFX.step);
  at(T('f2') - 0.45, SFX.beep, 1);
  for (let i = 0; i < 5; i++) at(T('f2') + 1.1 + i * 0.5, SFX.tip, [660, 784, 784, 988, 660][i]);
  at(T('f4') + 0.2, SFX.click);
  for (let i = 0; i < 3; i++) at(HB[i] + 0.46, SFX.thud);
  for (const k of [HB[1] + 0.2, HB[2] + 0.2, HB[2] + 1.0]) at(k + 0.46, SFX.thud);
  at(JR, SFX.boing); at(JR + 0.46, SFX.thud); at(CRK, SFX.crunch); at(CRK + 0.25, SFX.crunch);
  at(CRUMB, SFX.crash); at(CRUMB + 0.05, SFX.fall, 0.4); at(CATCH, SFX.clap); at(CATCH, SFX.whomp);
  at(CF, SFX.slide); at(CF, SFX.fall, 0.75); at(CF + 0.77, SFX.splat); at(CF + 0.8, SFX.hiss, 1.6);
  at(PULL, SFX.inhale, 0.9); at(PULL + 1.05, SFX.thud);
  for (const k of [0, 0.8, 1.6]) at(Q0 + k + 0.46, SFX.thud); for (const k of [0.75, 1.55, 2.3]) at(Q0 + k + 0.46, SFX.thud);
  at(T('f17') - 0.2, SFX.ding); at(T('f19') + 0.1, SFX.ding); at(T('f19') + 0.1, SFX.slide);
  for (let k = 0; k < 1.3; k += 0.2) at(E('f19') + 0.15 + k, SFX.step);
  at(S_ELEV + 0.1, SFX.rumble, 2.0); at(E('e1') - 0.2, SFX.ding);
  at(T('e2') - 0.05, SFX.clang); at(T('e2'), SFX.rumble, 1.2);
  for (let k = 0; k < 1.6; k += 0.2) at(S_DOORS + k, SFX.step);
  at(GROWL, SFX.roar); at(GROWL + 0.1, SFX.thunk); at(GROWL + 0.4, SFX.thunk); at(GROWL + 0.2, SFX.gasp);
  for (let k = 0; k < 1.4; k += 0.5) at(TICK + k, SFX.click);
  for (let k = 0; k < S_ENDC - CD0 - 0.1 && k < 7.5; k += 1) at(CD0 + k, SFX.beep, 0);
}
