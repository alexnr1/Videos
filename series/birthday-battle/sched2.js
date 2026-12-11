Object.assign(SFX, { hop: T => tone(T, 300, 0.12, { f2: 620, type: 'triangle', gain: 0.045 }), swish: T => noise(T, 0.16, { f: 900, f2: 2600, q: 1.3, gain: 0.12, a: 0.06 }),
  pat: T => noise(T, 0.05, { type: 'lowpass', f: 900, gain: 0.07 }), tramp: T => { tone(T, 140, 0.35, { f2: 420, gain: 0.16 }); tone(T + 0.05, 260, 0.3, { f2: 700, type: 'triangle', gain: 0.06 }); } });
const crossT = (k, xf, from = 0) => { for (let t = from; t < 52.9; t += 1 / 60) if (xAt(k, t) >= xf) return t; return null; };
function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t !== null && t !== undefined && t >= 0) fn(T0 + t, ...a); };
  const atW = (tw, fn, ...a) => { if (tw === null || tw === undefined) return; at(tw < PF ? tw : tw + HOLD, fn, ...a); };
  const alive = (k, tw) => E[k].out === undefined || tw < E[k].out;
  // intro and countdown
  at(0.05, SFX.cheer, 1.6); at(0.1, SFX.fanfare); showTune(T0, 0.2, 4.4, 0.8, 124);
  for (const a of [1.6, 2.5, 3.4]) { at(a, SFX.beep); at(a, SFX.tip, 880); }
  at(GO, SFX.bang); at(GO, SFX.tip, 1320); at(GO + 0.05, SFX.cheer, 1.8);
  // race music
  showTune(T0, GO + 0.2, 14.5, 0.85, 140); tenseLoop(T0, 14.5, 42.0, 0.75, 132); showTune(T0, 42.0, PF, 0.95, 152);
  for (let t = GO + 0.3; t < PF; t += 0.125) at(t, SFX.pat); for (let t = PF + HOLD; t < PF + HOLD + 1.6; t += 0.2) at(t, SFX.pat);
  // jumps: hurdles, stones, trampoline
  for (const k of ORDER) { for (let j = 0; j < 3; j++) { if (k === 'feb' && j === 1) continue; const c = crossT(k, HURD[j] - 50); if (c !== null && alive(k, c)) atW(c, SFX.hop); }
    for (let j = 1; j < PTS.length; j++) { const c = crossT(k, PTS[j]); if (c !== null && alive(k, c) && c < 30) atW(c, SFX.tip, 380 + 40 * (j % 3)); }
    const c = crossT(k, TX - 10, 30); if (c !== null && alive(k, c + 0.01)) atW(c, SFX.tramp); }
  // the sweeper
  for (const r of ROLL) { at(r.t0, SFX.rumble, (r.x0 - RMIN) / RV); }
  for (const k of ORDER) for (let j = 0; j < 2; j++) { const c = E[k]['c' + j]; if (c !== undefined) { atW(c, SFX.swish); if (!(E[k].out !== undefined && Math.abs(E[k].out - c) < 0.01)) atW(c - 0.3, SFX.hop); } }
  // gags
  const ev = k => E[k];
  at(4.5, SFX.say, 4, 360); for (let t = 4.6; t < 5.6; t += 0.3) at(t, SFX.crunch);
  at(8.6, SFX.say, 3, 1000);
  at(ev('feb').selfie, SFX.say, 4, 1100); at(ev('feb').selfie + 0.5, SFX.camera); at(ev('feb').selfie + 1.0, SFX.camera);
  at(ev('feb').trip, SFX.clunk); at(ev('feb').trip + 0.4, SFX.thud); at(ev('feb').trip + 0.45, SFX.ow); at(ev('feb').trip + 0.85, SFX.say, 5, 1000);
  at(ev('jun').hang - 1.2, SFX.say, 4, 420); at(ev('jun').hang, SFX.whistle); at(ev('jun').hang + 0.15, SFX.say, 2, 380); at(ev('jun').out, SFX.fall, 0.55);
  at(ev('may').stop - 1.5, SFX.shimmer); at(ev('may').stop + 0.1, SFX.say, 5, 960); at(ev('may').out, SFX.fall, 0.55);
  at(ev('dec').crack, SFX.crackS); at(ev('dec').crack + 0.1, SFX.crumble); at(ev('dec').crack + 0.15, SFX.say, 4, 300);
  at(ev('apr').out - 1.55, SFX.flap); at(ev('apr').out - 1.5, SFX.say, 4, 880); at(ev('apr').out + 0.05, SFX.whee, 1.6); at(ev('sep').out - 0.6, SFX.say, 5, 330);
  at(ev('nov').out + 0.05, SFX.say, 3, 560);
  at(ev('jul').out - 1.6, SFX.say, 4, 640); at(ev('jul').out, SFX.splat); at(ev('jul').out + 0.1, SFX.slideDown, 0.8);
  at(ev('aug').top + 0.05, SFX.say, 3, 760); at(ev('aug').top + 0.55, SFX.wail, 0.9); at(ev('aug').top + 0.5, SFX.squeak);
  { const tm = crossT('mar', TX + 170, 30); at(tm - 0.3, SFX.boing); at(tm - 0.2, SFX.shimmer); }
  at(42.0, SFX.whomp); at(42.0, SFX.hit);
  at(44.6, SFX.say, 5, 1000); at(46.2, SFX.say, 4, 500); at(CLOVER_T, SFX.tink); at(CLOVER_T + 0.1, SFX.say, 3, 720); at(E.mar.trip, SFX.slide); at(E.mar.trip + 0.05, SFX.gasp);
  for (const k of ['jun', 'may', 'dec', 'apr', 'sep', 'nov', 'jul', 'aug']) at(OUT_AT[k] + 0.05, SFX.ooh);
  for (const k of ['sep', 'nov']) { at(OUT_AT[k], SFX.bang); at(OUT_AT[k] + 0.02, SFX.doing); at(OUT_AT[k] + 0.08, SFX.scream, 0.45); }
  for (const k of OUT_ORDER) { at(LANDS[k].t, SFX.splash); at(LANDS[k].t + 0.05, SFX.plop); at(LANDS[k].t + 0.1, SFX.cheer, 0.9); }
  // photo finish
  at(PF, SFX.camera); at(PF, SFX.hit); at(PF + 0.1, SFX.ooh); at(PF + 0.3, SFX.drumroll, 1.6); dread(T0, PF + 0.2, PF + 2.0, 0.6);
  at(PF + 2.0, SFX.fanfare); at(PF + 2.0, SFX.cheer, 2.4); at(PF + 2.05, SFX.boom);
  showTune(T0, PF + 2.3, END, 0.9, 128);
  atW(PF + 0.05, SFX.say, 4, 1100); atW(PF + 0.1, SFX.boom); atW(PF + 0.95, SFX.say, 5, 480); atW(PF + 1.95, SFX.shiver, 0.6); atW(PF + 1.95, SFX.say, 3, 900); atW(PF + 2.65, SFX.say, 4, 700);
  at(FREEZE, SFX.hit); at(FREEZE + 0.1, SFX.fanfare); at(FREEZE + 0.2, SFX.cheer, 1.5);
}
