// ---------------------------------------------------------------- Night 1: overlay helpers, choices, captions, shots
const PIV = {}; document.querySelectorAll('[data-px]').forEach(e => PIV[e.id] = [+e.dataset.px, +e.dataset.py]);
function T(id, r = 0, sx = 1, sy = 1, tx = 0, ty = 0) { const e = $(id); if (!e) return; const [px, py] = PIV[id] || [0, 0];
  e.setAttribute('transform', `translate(${(px + tx).toFixed(1)} ${(py + ty).toFixed(1)}) rotate(${r.toFixed(2)}) scale(${sx.toFixed(3)} ${sy.toFixed(3)}) translate(${-px} ${-py})`); }
const op = (id, v) => { const e = $(id); if (e) e.setAttribute('opacity', clamp(v).toFixed(3)); };
const w = (s, k) => B[s].w[k], t0 = s => B[s].t0, v1 = s => B[s].v1;
const SHOTS = []; const SHOT = (t, fn) => SHOTS.push([t, fn]);
const FLASHES = [], REDS = [], SHAKES = [];   // [t] , [t], [t, amp]
let CAPY = 1580, RED0 = 0, BLK = 0;

// ---------------------------------------------------------------- choices: when each option is said, which result segment plays which option
const CHS = [{ seg: 'OPT1', cd: 'CD1', said: [['OPT1', 'door'], ['OPT1', 'window'], ['OPT1', 'under']], res: [['R1D', 0], ['R1B', 2], ['R1W', 1]] },
             { seg: 'OPT2', cd: 'CD2', said: [['OPT2', 'follow'], ['OPT2', 'whisper'], ['OPT2', 'keep']], res: [['R2F', 0], ['R2W', 1], ['R2K', 2]] },
             { seg: 'OPT3', cd: 'CD3', said: [['OPT3', 'call'], ['OPT3', 'throw'], ['OPT3', 'sprint']], res: [['R3R', 0], ['R3S', 2], ['R3K', 1]] },
             { seg: 'OPT4', cd: 'CD4', said: [['OPT4', 'paddle'], ['OPT4', 'stay'], ['OPT4', 'turn']], res: [['R4T', 2], ['R4L', 0], ['R4M', 1]] }];
const RIGHT = [1, 2, 1, 1];
const DEATH = {};   // result seg -> time of the death hit
const WINS = CHS.map(c => t0(c.res[2][0]) + 0.05);   // the correct one is always the third result played
function ui(t) {
  // HUD: on after the hook until the end card
  op('hud', win(t, t0('WAKE') + 0.3, t0('CTA'), 0.3));
  const score = WINS.filter(x => t >= x).length;
  for (let i = 0; i < 4; i++) { op('pipV' + i, i < score ? 1 : 0); $('pip' + i).firstChild.setAttribute('fill', i < score ? '#2ad06a' : '#222'); const p = pulse(t, WINS[i], 0.03, 0.3); T('pip' + i, 0, 1 + p * 0.5, 1 + p * 0.5); }
  const bat = 4 - Math.floor(clamp((t - 10) / 140) * 3.2); for (let i = 0; i < 4; i++) { const e = $('bat' + i); e.setAttribute('fill', i < bat ? (bat <= 1 ? '#ff3a2a' : '#7ce05a') : '#333'); }
  // rules list while read
  op('rules', win(t, t0('RULES'), t0('PORCH'), 0.2));
  [['RULES', '1'], ['RULES', '2'], ['RULES', '3']].forEach(([s, k], i) => { const ts = w(s, k) - 0.1, kk = back((t - ts) / 0.25); op('rl' + i, clamp((t - ts) / 0.08)); T('rl' + i, 0, kk, kk); });
  // choice panel
  let on = -1; CHS.forEach((c, i) => { if (t >= t0(c.seg) - 0.05 && t < t0(c.res[0][0]) - 0.05) on = i; });
  op('choice', on >= 0 ? 1 : 0); op('ring', 0);
  if (on >= 0) {
    const c = CHS[on]; $('chT').textContent = `CHOICE ${on + 1} OF 4`; const kh = back((t - t0(c.seg) + 0.05) / 0.25); T('chHead', 0, kh, kh);
    c.said.forEach(([s, k], j) => { const ts = w(s, k) - 0.12; $('cdT' + j).textContent = CHO[on][j]; $('cdT' + j).setAttribute('font-size', CHO[on][j].length > 15 ? 60 : 70);
      const kk = back((t - ts) / 0.22); op('cd' + j, clamp((t - ts) / 0.06)); T('cd' + j, 0, kk, kk); op('cdX' + j, 0); op('cdV' + j, 0); });
    const cd0 = t0(c.cd), lt = t - cd0;
    if (lt >= 0) { op('ring', clamp(lt / 0.15)); const n = Math.max(1, 3 - Math.floor(lt / 1.1)); $('ringT').textContent = n; $('ringA').setAttribute('stroke-dashoffset', (942.5 * clamp(lt / 3.3)).toFixed(1));
      const p = 1 + 0.25 * Math.exp(-((lt % 1.1) / 0.18)); T('ring', 0, p, p); }
  }
  // result banner + stamps
  op('ban', 0); op('stamp', 0);
  CHS.forEach((c, i) => c.res.forEach(([s, j], r) => {
    const a = t0(s), b = r < 2 ? t0(c.res[r + 1][0]) : v1(s) + 0.6; if (t < a - 0.05 || t >= b) return;
    const ok = j === RIGHT[i], lt = t - a, k = back(lt / 0.22);
    op('ban', clamp(lt / 0.06) * clamp((b - t) / 0.12)); T('ban', 0, k, k);
    $('banLT').textContent = 'ABC'[j]; $('banT').textContent = CHO[i][j]; $('banT').setAttribute('font-size', CHO[i][j].length > 15 ? 58 : 66);
    $('banR').setAttribute('stroke', ok ? '#2ad06a' : '#ff2a2a'); $('banL').setAttribute('fill', ok ? '#2ad06a' : '#c8101a');
    const ts = ok ? a + 0.25 : DEATH[s]; if (ts != null && t >= ts && t < ts + (ok ? 1.3 : 1.1)) {
      const sk = back((t - ts) / 0.18); op('stamp', clamp((t - ts) / 0.04)); T('stamp', ok ? 0 : -4, sk * 1.0, sk * 1.0);
      $('stT').textContent = ok ? 'SURVIVED' : 'YOU DIED'; $('stT').setAttribute('fill', ok ? '#2ad06a' : '#ff2a2a'); $('stR').setAttribute('stroke', ok ? '#2ad06a' : '#ff2a2a'); }
  }));
}

// ---------------------------------------------------------------- captions (1-3 words, pop)
let capIdx = -2, capY = -1;
function captions(t) {
  const CY = CAPY; PIV.cap = [540, CY]; let i = -1; for (let k = 0; k < CAPS.length; k++) if (t >= CAPS[k][0] && t < CAPS[k][1]) { i = k; break; }
  const g = $('cap');
  if (i !== capIdx || CY !== capY) { capIdx = i; capY = CY; g.innerHTML = '';
    if (i >= 0) { const [, , txt, red] = CAPS[i]; const ws = txt.split(' '); const sz = txt.length > 11 ? 112 : 132;
      const sp = ws.map((x, j) => `<tspan fill="${red[j] ? '#ff2a2a' : '#ffffff'}">${x}</tspan>`).join(' ');
      g.innerHTML = `<text x="540" y="${CY + 12}" text-anchor="middle" font-family="Anton" font-size="${sz}" fill="#000" opacity=".7" filter="url(#blur8)">${txt}</text>` +
        `<text x="540" y="${CY}" text-anchor="middle" font-family="Anton" font-size="${sz}" stroke="#000" stroke-width="${Math.round(sz * 0.16)}" stroke-linejoin="round" paint-order="stroke" letter-spacing="2">${sp}</text>`; } }
  if (i >= 0) { const k = back((t - CAPS[i][0]) / 0.12); T('cap', 0, 0.55 + 0.45 * k, 0.55 + 0.45 * k); }
}

// ---------------------------------------------------------------- shot helpers
const lids = v => { T('lidT', 0, 1, 1, 0, v * 960); T('lidB', 0, 1, 1, 0, -v * 960); };   // v=1 closed, 0 open
function walkCam(t, x0, x1, a, d, eye = 1.6, rate = 1.9) { const k = clamp(a / d), x = lerp(x0, x1, k), ph = t * rate * 2 * PI; return [x, eye + Math.abs(S(ph)) * 0.06, pathZ(x), S(ph)]; }
function die(seg, ts, amp = 30) { DEATH[seg] = ts; FLASHES.push(ts); REDS.push(ts); SHAKES.push([ts, amp]); }
const SHX = -1.7, SHZ = -11;
const cabinNight = (o = {}) => mood(Object.assign({ fog: 0x101830, dens: 0.04, moonwin: 40, porch: 0, hemi: 0.9, mref: 0 }, o));
const woodsNight = (o = {}) => mood(Object.assign({ fog: 0x16203a, dens: 0.045, hemi: 1.1, moon: 0.9, mref: 0 }, o));
const lakeNight = (o = {}) => mood(Object.assign({ fog: 0x18223e, sky: 0x101830, dens: 0.016, hemi: 1.1, moon: 1.3 }, o));
const porchOn = t => 30 * (t < 0 ? 0 : t < 0.5 ? (S(t * 60) > 0.2 ? 1 : 0.1) : t < 0.9 ? (S(t * 40) > -0.5 ? 1 : 0.3) : 1) * (0.92 + 0.08 * S(t * 23));

// ---------------------------------------------------------------- HOOK: Siren Head in the porch light, through the front window
SHOT(0, (lt, t, d) => {
  SH.root.scale.setScalar(1);
  cabinNight({ porch: 30 * (0.9 + 0.1 * S(t * 31)), hemi: 0.7, key: 900, keyP: [1.5, 1.2, -5.5], keyT: [SHX, 7, SHZ] }); hands({ torch: false });
  shPose({ x: SHX, z: SHZ, rot: 0.15, t, glow: 0.7 + 0.3 * S(t * 9), head: 0.15, nod: 0.15 }); CAPY = 5000;
  const z = eo(lt / 0.55); look(lerp(4.6, 3.4, z), 0.7, lerp(-5, -6.4, z), SHX, lerp(5, 7.6, z), SHZ, lerp(118, 92, z) - lt * 3, t);
  const k = back((lt - 0.15) / 0.25); op('hdr', clamp((lt - 0.15) / 0.06) * clamp((d - lt) / 0.15)); T('hdr', 0, k, k); RED0 = 0.2;
});
FLASHES.push(0.02); SHAKES.push([0.05, 14]);

// ---------------------------------------------------------------- WAKE: eyes open on the bottom bunk, every bed is empty
SHOT(t0('WAKE'), (lt, t, d) => {
  cabinNight(); hands({ torch: lt > 2.6, light: 34 });
  const open = lt < 0.4 ? 1 : lt < 0.7 ? 0.35 : lt < 0.85 ? 0.8 : clamp(1 - (lt - 0.85) / 0.4) * 0.15; lids(open);
  const sit = eio((lt - 1.3) / 1.2), pan = eio((t - w('WAKE', 'every') + 0.3) / 2.2), turn = eio((t - w('WAKE', 'scratched') + 0.6) / 1.4);
  let px = lerp(2.25, 1.75, sit), py = lerp(0.82, 1.2, sit), pz = lerp(2.3, 2.4, sit);
  let lx = lerp(-2.5, 0.5, sit), ly = lerp(0.9, 1.0, sit), lz = lerp(0.4, -1, sit);
  lx = lerp(lx, -2.4, pan); lz = lerp(lz, lerp(-1, 2.6, pan * 0.5), pan); ly = lerp(ly, 0.9, pan);
  px = lerp(px, 2.0, turn); pz = lerp(pz, 0.2, turn); py = lerp(py, 1.45, turn); lx = lerp(lx, 2.15, turn); ly = lerp(ly, 1.4, turn); lz = lerp(lz, -4, turn);
  look(px, py, pz, lx, ly, lz, 74, t, lerp(0.5, 0, sit));
});
// RULES: the scratched wall
SHOT(t0('RULES'), (lt, t, d) => {
  cabinNight(); hands({ torch: true, light: 30, rz: 0.05 }); CAPY = 1640;
  const yy = [2.02, 1.5, 1.08]; const r = [w('RULES', '1'), w('RULES', '2'), w('RULES', '3'), w('RULES', 'remember')];
  let k = 0; for (let i = 0; i < 3; i++) if (t >= r[i] - 0.2) k = i; const nx = r[k + 1] || t0('PORCH'), kk = eio((t - (r[k] - 0.2)) / 0.5);
  const ly = lerp(k ? yy[k - 1] : 2.1, yy[k], kk), pull = eio((t - r[3]) / 1.2);
  look(2.0, 1.45 + (ly - 1.45) * 0.3, -2.55 + pull * 0.7, 2.15, lerp(ly, 1.45, pull), -4.1, 62 + pull * 10, t);
});
// PORCH: the light flickers on, something stands in it
SHOT(t0('PORCH'), (lt, t, d) => {
  SH.root.scale.setScalar(1);
  const on = porchOn(t - w('PORCH', 'flickers') + 0.2); cabinNight({ porch: on, key: on * 30, keyP: [1.5, 1.2, -5.5], keyT: [SHX, 7, SHZ] }); hands({ torch: true, light: 26 });
  const turn = eio(lt / 1.4), app = eio((t - w('PORCH', 'something')) / 1.6), up = eio((t - w('PORCH', 'taller')) / 2.2), back2 = eio((t - w('PORCH', 'you') + 0.2) / 0.8);
  let px = lerp(2.0, -0.6, turn), pz = lerp(-2.2, -1.5, turn); px = lerp(px, -1.6, app); pz = lerp(pz, -3.78, app);
  shPose({ x: SHX, z: SHZ, rot: 0, t, glow: 0.12 + 0.3 * up, head: 0.05 }); if (back2 > 0 && back2 < 1) SHK = Math.max(SHK, 6); let ly = lerp(1.4, 1.6, turn) + up * 7.5; px = lerp(px, 0.4, back2); pz = lerp(pz, -0.6, back2); ly = lerp(ly, 1.4, back2);
  look(px, 1.5, pz, lerp(-1.8, SHX, app), ly, SHZ, 72 - app * 6 + back2 * 6, t);
  RED0 = 0.25 * up * (1 - back2);
});
// OPT1 + countdown: the room, door + window, under the bed
SHOT(t0('OPT1'), (lt, t, d) => {
  SH.root.scale.setScalar(1);
  cabinNight({ porch: 30 * (0.92 + 0.08 * S(t * 23)) }); hands({ torch: true, light: 26 }); CAPY = 5000;
  shPose({ x: SHX, z: SHZ, rot: 0, t, glow: 0.15 + 0.1 * S(t * 3), head: 0.05 });
  const cd = clamp((t - t0('CD1')) / 3.4);
  look(1.6, 1.4, 1.6 - cd * 0.8, -0.5, 1.25, -4.1, 76 - cd * 10, t); BLK = 0.15 * cd;
});
// R1D: the door -> step onto the porch -> look up
SHOT(t0('R1D'), (lt, t, d) => {
  cabinNight({ porch: 30, key: 30, keyP: [1.5, 1.2, -5.5], keyT: [0.6, 7, -8.5] }); hands({ torch: true, light: 30, left: [-0.2, -0.25, lerp(-0.45, -0.75, eio(lt / 0.6)), 0.2] }); CAPY = 1640;
  DOOR.rotation.y = 1.5 * eio((lt - 0.3) / 0.6);
  const ts = w('R1D', 'porch') + 0.25; if (!DEATH.R1D) die('R1D', ts);
  const out = eio((lt - 0.6) / 1.0), up = eio((t - w('R1D', 'waiting') + 0.1) / 0.9), bend = eio((t - ts + 0.5) / 0.5);
  shPose({ x: 0.6, z: -11.5, rot: 0, t, glow: 0.4 + 0.6 * up, bend: 0.65 * bend, nod: -0.5 * bend, reach: [0.4 * bend, 0.7 * bend] });
  look(0.6, 1.55, lerp(-2.9, -6.9, out), 0.6, lerp(1.5, 12, up) - bend * 3, lerp(-8, -11.5, up), 74 + up * 8, t);
  BLK = clamp((t - ts - 0.6) / 0.3);
});
// R1B: under the bed
SHOT(t0('R1B'), (lt, t, d) => {
  cabinNight({ porch: 30, hemi: 1.0 }); hands({ torch: true, light: 45, rx: 0.15 });
  const op1 = eio((t - w('R1B', 'and')) / 0.6), ts = w('R1B', 'in') + 0.3; if (!DEATH.R1B) die('R1B', ts);
  DOOR.rotation.y = 1.4 * op1; REACH.visible = true; REACH.rotation.y = PI; REACH.position.set(0.6 + 1.6 * eio((t - ts + 1.2) / 1.2), 0.18, lerp(-6, 1.9, eio((t - ts + 1.4) / 1.4)));
  look(2.4, 0.22, 3.2, 0.6, 0.35, -4.1, 70, t); BLK = clamp((t - ts - 0.6) / 0.3);
});
// R1W: the window: out, drop, run for the trees
SHOT(t0('R1W'), (lt, t, d) => {
  const out = eio((t - w('R1W', 'drop') + 0.2) / 0.7), run = clamp((t - w('R1W', 'and')) / 2.2);
  cabinNight({ porch: 18, dens: 0.05 }); hands({ torch: true, light: 26, left: [-0.25, -0.2, -0.55, 0.3], bob: run ? S(t * 14) : 0 });
  if (out < 1) look(lerp(-2.3, -3.8, out), lerp(1.45, 1.6, out) - S(out * PI) * 0.5, 0.2, -7, 1.2 - out * 0.4, lerp(0.2, 0.6, out), 74, t);
  else { const [x, y, z] = walkCam(t, -4, -13, t - w('R1W', 'and'), 2.4, 1.6, 2.6); SHK = Math.max(SHK, 3); look(x, y, z, x - 8, 1.4, pathZ(x - 8), 76, t); }
});

// ---------------------------------------------------------------- the woods: Sam's voice
SHOT(t0('SAM'), (lt, t, d) => {
  woodsNight(); const a = t - t0('SAM'), stop = t0('M1') + 0.4;
  const [x, y, z, ph] = walkCam(Math.min(t, stop), -14, -26, Math.min(t, stop) - t0('SAM'), stop - t0('SAM'), 1.6, 1.7);
  const turn = eio((t - t0('M1') - 0.2) / 1.0); hands({ torch: true, light: 30, bob: t < stop ? ph : 0 });
  look(x, y, z, lerp(x - 8, -29, turn), lerp(1.5, 2.0, turn), lerp(pathZ(x - 8), 10, turn), 74, t);
  CAPY = t >= t0('OPT2') ? 5000 : 1580; BLK = 0.15 * clamp((t - t0('CD2')) / 3.4);
});
// R2F: follow the voice
SHOT(t0('R2F'), (lt, t, d) => {
  woodsNight(); const k = eio(lt / 1.6), x = lerp(-26, -28.2, k), z = lerp(pathZ(-26), 9.0, k);
  hands({ torch: true, light: 30, bob: k < 1 ? S(t * 11) : 0 });
  const ts = w('R2F', 'there') + 0.55; if (!DEATH.R2F) die('R2F', ts); const up = eio((t - ts + 0.9) / 0.7);
  shPose({ x: -29, z: 15, rot: PI * 0.97, t, glow: up, nod: -0.4 * up, bend: 0.45 * up });
  const sc = lerp(0, 1, 1); look(x, 1.6, z, lerp(-30, -29, up), lerp(1.6, 12.5, up), lerp(12, 14.5, up), 80, t); BLK = clamp((t - ts - 0.6) / 0.3);
});
// R2W: whisper back
SHOT(t0('R2W'), (lt, t, d) => {
  woodsNight(); hands({ torch: true, light: 30 });
  const ts = w('R2W', 'you') + 0.55; if (!DEATH.R2W) die('R2W', ts); const turn = eio((t - w('R2W', 'it') + 0.4) / 0.9), lunge = eio((t - ts + 0.35) / 0.35);
  shPose({ x: lerp(-31, -28, lunge), z: lerp(17, 9, lunge), rot: PI * 0.92, t, glow: turn, head: lerp(1.2, 0, turn), bend: 0.6 * lunge, nod: -0.3 * lunge });
  look(-26, 1.6, pathZ(-26), lerp(-30, -29, lunge), lerp(3, 12.5, turn) - lunge * 3, lerp(16, 12, lunge), 74 - turn * 10, t); BLK = clamp((t - ts - 0.6) / 0.3);
});
// R2K: keep walking ... and look back
SHOT(t0('R2K'), (lt, t, d) => {
  woodsNight(); const [x, y, z, ph] = walkCam(t, -26, -44, lt, d + 0.4, 1.6, 1.7); hands({ torch: true, light: 30, bob: ph });
  const bk = eio((t - w('R2K', 'behind')) / 0.9);
  shPose({ x: -14, z: pathZ(-14) - 3, rot: -PI / 2, t, glow: 0.35 + 0.2 * S(t * 5), tilt: 0.25, head: 0.3 });
  look(x, y, z, lerp(x - 8, x + 10, bk), lerp(1.5, 3.5, bk), lerp(pathZ(x - 8), pathZ(x + 10) - 1.5, bk), 74, t, bk * 0.05);
});

// ---------------------------------------------------------------- the lake: dock, canoe, radio, sirens closer
SHOT(t0('LAKE'), (lt, t, d) => {
  lakeNight(); waves(t); hands({ torch: true, light: 30 });
  const cl = clamp((t - t0('LAKE')) / (t0('R3R') - t0('LAKE')));
  shPose({ x: lerp(-48, -55, cl), z: lerp(34, 24, cl), rot: -PI * 0.75, walk: t * 1.4, t, glow: 0.55 + 0.45 * S(t * 4), head: 0.2 * S(t * 0.7) });
  const [x, y, z, ph] = walkCam(Math.min(t, t0('OPT3')), -60, -66.5, Math.min(lt, 3.5), 3.5, 1.6, 1.6);
  const side = eio((t - w('LAKE', 'sirens') + 0.3) / 1.0) * (1 - eio((t - t0('OPT3')) / 1.0));
  look(x, y, z, lerp(-80, -55, side), lerp(0.8, 11, side), lerp(0.5, 26, side), 74, t);
  CAPY = t >= t0('OPT3') ? 5000 : 1580; BLK = 0.15 * clamp((t - t0('CD3')) / 3.4);
});
// R3R: the radio
SHOT(t0('R3R'), (lt, t, d) => {
  lakeNight(); waves(t); const knob = eio((lt - 0.2) / 0.4), ts = w('R3R', 'are') + 0.35; if (!DEATH.R3R) die('R3R', ts);
  hands({ torch: true, light: 26, left: [-0.18, -0.22, lerp(-0.5, -0.62, knob), 0.4, knob * -0.8] }); RADIOL.visible = S(t * 30) > 0;
  const turn = eio((t - w('R3R', 'knows') + 0.2) / 0.6);
  shPose({ x: -60, z: 3, rot: -PI / 2, t, glow: 1, bend: 0.8, crouch: 0.4, nod: -0.5, reach: [0.6, 0.8] });
  look(-66.6, 1.45, -1.0, lerp(-68.2, -58, turn), lerp(1.2, 6.5, turn), lerp(-1.6, 2.4, turn), 72, t); BLK = clamp((t - ts - 0.6) / 0.3);
});
// R3S: sprint down the dock
SHOT(t0('R3S'), (lt, t, d) => {
  lakeNight(); waves(t); const ts = w('R3S', 'loud') + 0.5; if (!DEATH.R3S) die('R3S', ts);
  const k = clamp(lt / 2.4), x = lerp(-67, -77, k); hands({ torch: true, light: 30, bob: S(t * 18) }); SHK = Math.max(SHK, 6);
  shPose({ x: -76, z: 7, rot: PI, t, glow: 1, bend: 0.9, crouch: 0.5, nod: -0.4, reach: [0.9, 0.3] });
  const yank = eio((t - ts + 0.3) / 0.3);
  look(x, 1.6 + Math.abs(S(t * 18)) * 0.08 + yank * 1.5, 0, lerp(x - 8, -76, yank), lerp(1.4, 8, yank), lerp(0, 6, yank), 74, t, yank * 0.5); BLK = clamp((t - ts - 0.6) / 0.3);
});
// R3K: throw the rock -> the sirens turn away -> into the canoe
SHOT(t0('R3K'), (lt, t, d) => {
  lakeNight(); waves(t);
  const th = clamp((t - w('R3K', 'rock') + 0.1) / 0.35), fly = clamp((t - w('R3K', 'rock') - 0.25) / 1.6);
  hands({ torch: true, light: 30, left: [-0.25 + th * 0.1, -0.3 + S(th * PI) * 0.35, lerp(-0.4, -0.8, th), -th * 1.2] });
  ROCK.visible = fly > 0 && fly < 1; const rp = [lerp(-66.2, -44, fly), 1.8 + S(fly * PI) * 9, lerp(-0.3, 34, fly)]; ROCK.position.set(...rp); ROCK.rotation.set(t * 9, t * 7, 0);
  const turned = eio((t - w('R3K', 'sirens')) / 1.6);
  shPose({ x: -55, z: 24 + turned * 2, rot: lerp(-PI * 0.75, PI * 0.2, turned), walk: t * 1.2, t, glow: 0.9 - turned * 0.4, head: 0.2 });
  const go = eio((t - w('R3K', 'you') + 0.3) / 1.6), follow = fly > 0 ? 1 - eio((t - w('R3K', 'you') + 0.6) / 0.6) : 0;
  const x = lerp(-66.5, -83, go), y = lerp(1.6, 1.05, eio((go - 0.8) / 0.2));
  const fl = clamp(fly * 1.15), tgt = fly < 1 ? [lerp(-60, rp[0], fl), lerp(3, rp[1], fl), lerp(10, rp[2], fl)] : [-55, lerp(10, 12, turned), 24];
  look(x, y, lerp(0, 1.4, go), lerp(lerp(-80, tgt[0], follow), -110, go), lerp(lerp(1.2, tgt[1], follow), 1.0, go), lerp(lerp(0.3, tgt[2], follow), 1.4, go), 74, t);
  CANOE.visible = go < 0.9;
});
// ---------------------------------------------------------------- the canoe: a "flashlight" on the far shore
const LIGHTX = LAKE1 - 3, LIGHTZ = 6;
function farSH(t, rise = 0, glowW = 1, vis = true) { SH.root.scale.setScalar(1.25); shPose({ x: LIGHTX, z: LIGHTZ, rot: PI / 2, t, glow: glowW, white: 1, crouch: 1 - rise, vis }); }
SHOT(t0('HALF'), (lt, t, d) => {
  lakeNight({ flash: 0.9 + 0.1 * S(t * 7) }); waves(t); hands({ torch: false, paddle: t < t0('OPT4') ? t * 3.2 : 0.6, bow: true });
  farSH(t, 0, 0.05); FLASHG.position.set(LIGHTX + 1, 13.6 + S(t * 1.3) * 0.15 + (t > t0('M2') ? S(t * 9) * 0.25 : 0), LIGHTZ); FLASHG.scale.set(5, 5, 1);
  const k = clamp(lt / 6), x = lerp(-90, -104, k);
  look(x, 0.95 + S(t * 1.6) * 0.03, 0.3, LIGHTX, lerp(4, 8, eio((t - w('HALF', 'flashlight')) / 1.4)), LIGHTZ, 72, t, S(t * 1.1) * 0.03);
  CAPY = t >= t0('OPT4') ? 5000 : 1580; BLK = 0.15 * clamp((t - t0('CD4')) / 3.4);
});
// R4T: turn back -> it is on the near shore
SHOT(t0('R4T'), (lt, t, d) => {
  lakeNight({ flash: 0 }); waves(t); hands({ torch: false, paddle: 0.6, bow: true }); SH.root.scale.setScalar(1.25);
  const turn = eio(lt / 0.9), ts = w('R4T', 'shore') + 0.3; if (!DEATH.R4T) die('R4T', ts);
  shPose({ x: -69, z: 2, rot: -PI / 2, t, glow: 1, bend: 0.3 });
  const yaw = lerp(PI, 0, turn); look(-104, 0.95, 0.3, -104 + 10 * C(yaw), lerp(3, 7, eio((t - ts + 0.6) / 0.5)), 0.3 + 10 * S(yaw) * 0.2, 72 - eio((t - ts + 0.5) / 0.4) * 22, t);
  BLK = clamp((t - ts - 0.6) / 0.3);
});
// R4L: the light rises... it was never a flashlight
SHOT(t0('R4L'), (lt, t, d) => {
  lakeNight({ flash: 1 }); waves(t); hands({ torch: false, paddle: 0.6, bow: true });
  const rise = eio((t - w('R4L', 'light2') + 0.2) / 2.6), zoom = eio((t - w('R4L', 'look')) / 1.2), ts = w('R4L', 'flashlight') + 0.4; if (!DEATH.R4L) die('R4L', ts);
  farSH(t, rise, 0.2 + 0.8 * rise); SHL.color.set(0xfff0d8);
  FLASHG.position.set(LIGHTX + 1, 13.6 + rise * 2.3, LIGHTZ);
  look(-104, 0.95, 0.3, LIGHTX, lerp(8, 9 - rise * 2, zoom), LIGHTZ, lerp(72, 22, zoom) + rise * 12, t); BLK = clamp((t - ts - 0.6) / 0.3);
});
// R4M: stay in the middle: it stops at the water's edge
SHOT(t0('R4M'), (lt, t, d) => {
  lakeNight({ flash: 0 }); waves(t); hands({ torch: false, paddle: 0.6, bow: true }); SH.root.scale.setScalar(1.25); SHL.color.set(0xff2a1a);
  const k = eio(lt / 1.6); shPose({ x: lerp(LIGHTX - 3, LAKE1 + 0.5, k), z: LIGHTZ - 2, rot: PI / 2, walk: k < 1 ? t * 2 : null, t, glow: 0.7 + 0.3 * S(t * 6), reach: [0.4, 0.2], bend: 0.15 });
  look(-104, 0.95, 0.3, LAKE1, 5.5, LIGHTZ - 2, 50, t, S(t * 1.1) * 0.03);
});
// ---------------------------------------------------------------- SUN + CTA
SHOT(t0('SUN'), (lt, t, d) => {
  const k = eio(lt / 3.5); waves(t, 0.04);
  mood({ fog: new THREE.Color(0x0a1024).lerp(new THREE.Color(0xc0706a), k).getHex(), sky: new THREE.Color(0x0a1024).lerp(new THREE.Color(0xe8906a), k).getHex(), dens: 0.016, hemi: 0.9 + k * 0.6, hemiC: 0xffb080, moon: 0.8 * (1 - k), moonO: 1 - k, sun: 1.6 * k, sunO: k });
  hands({ torch: false, paddle: t * 1.2, bow: true });
  look(-104, 0.95, 0.3, -300, 6 + k * 2, 0, 72, t, S(t * 1.1) * 0.03);
  const ce = clamp((t - t0('CTA')) / 0.3); op('endc', ce); CAPY = ce ? 1560 : 1580;
  for (let i = 0; i < 5; i++) { const kk = back((t - t0('CTA') - 0.1 - i * 0.08) / 0.25); T('sc' + i, 0, kk, kk); }
  const kc = back((t - w('CTA', 'comment') + 0.1) / 0.25); T('endCta', 0, kc, kc);
});

// ---------------------------------------------------------------- frame
function shake(t) { let s = 0; for (const [x, a] of SHAKES) s = Math.max(s, a * pulse(t, x, 0.02, 0.35)); return s; }
function fx(t) {
  let f = 0, r = RED0; for (const x of FLASHES) f = Math.max(f, pulse(t, x, 0.02, 0.18)); for (const x of REDS) r = Math.max(r, pulse(t, x, 0.03, 0.6) * 0.9);
  op('flash', f * 0.85); op('redv', r); op('tint', r * 0.35); op('blk', BLK);
}
const GRAIN = [0, 1, 2].map(k => { const c = document.createElement('canvas'); c.width = 270; c.height = 480; const g = c.getContext('2d'), im = g.createImageData(270, 480);
  for (let i = 0; i < im.data.length; i += 4) { const v = rnd() * 255; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; } g.putImageData(im, 0, 0); return c.toDataURL(); });
window.__frame = function (t) {
  $('grain').setAttribute('href', GRAIN[Math.floor(t * 30) % 3]);
  resetWorld(); SH.root.scale.setScalar(1.25); SHL.color.set(0xff2a1a); CAPY = 1580; RED0 = 0; BLK = 0; lids(0); op('hdr', 0); op('endc', 0);
  let k = 0; for (let j = 0; j < SHOTS.length; j++) if (SHOTS[j][0] <= t) k = j;
  const a = SHOTS[k][0], b = k + 1 < SHOTS.length ? SHOTS[k + 1][0] : END;
  SHK = shake(t); SHOTS[k][1](t - a, t, b - a); glowFit(); fx(t); ui(t); captions(t); R.render(SC, CAM);
};
// deaths are registered by their shots: dry-run every shot once so the HUD knows them from frame 0
for (const [a, fn] of SHOTS) { try { fn(0.001, a + 0.001, 1); } catch (e) { } }
window.addEventListener('load', async () => { await document.fonts.load('40px Anton'); redrawRules(); __frame(0); window.READY = true; });
