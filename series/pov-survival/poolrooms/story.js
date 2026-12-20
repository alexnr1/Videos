// ---------------------------------------------------------------- Poolrooms: overlay UI, choices, captions, shots
const PIV = {}; document.querySelectorAll('[data-px]').forEach(e => PIV[e.id] = [+e.dataset.px, +e.dataset.py]);
function T(id, r = 0, sx = 1, sy = 1, tx = 0, ty = 0) { const e = $(id); if (!e) return; const [px, py] = PIV[id] || [0, 0];
  e.setAttribute('transform', `translate(${(px + tx).toFixed(1)} ${(py + ty).toFixed(1)}) rotate(${r.toFixed(2)}) scale(${sx.toFixed(3)} ${sy.toFixed(3)}) translate(${-px} ${-py})`); }
const op = (id, v) => { const e = $(id); if (e) e.setAttribute('opacity', clamp(v).toFixed(3)); };
const w = (s, k) => B[s].w[k], t0 = s => B[s].t0, v1 = s => B[s].v1;
const SHOTS = []; const SHOT = (t, fn) => SHOTS.push([t, fn]);
const FLASHES = [], REDS = [], SHAKES = [];
let CAPY = 1580, RED0 = 0, BLK = 0, WHITE = 0;

const CHS = [{ seg: 'OPT1', cd: 'CD1', said: [['OPT1', 'run'], ['OPT1', 'swim'], ['OPT1', 'wade']], res: [['R1R', 0], ['R1T', 1], ['R1W', 2]] },
             { seg: 'OPT2', cd: 'CD2', said: [['OPT2', 'follow'], ['OPT2', 'take'], ['OPT2', 'dive']], res: [['R2L', 0], ['R2D', 2], ['R2R', 1]] },
             { seg: 'OPT3', cd: 'CD3', said: [['OPT3', 'run'], ['OPT3', 'hide'], ['OPT3', 'jump']], res: [['R3R', 0], ['R3H', 1], ['R3J', 2]] },
             { seg: 'OPT4', cd: 'CD4', said: [['OPT4', 'climb'], ['OPT4', 'swim'], ['OPT4', 'run']], res: [['R4B', 2], ['R4L', 0], ['R4S', 1]] }];
const RIGHT = [2, 1, 2, 1];
const DEATH = {};
const WINS = CHS.map(c => t0(c.res[2][0]) + 0.05);
function ui(t) {
  op('hud', win(t, t0('WAKE') + 0.3, t0('CTA'), 0.3));
  const score = WINS.filter(x => t >= x).length;
  for (let i = 0; i < 4; i++) { op('pipV' + i, i < score ? 1 : 0); $('pip' + i).firstChild.setAttribute('fill', i < score ? '#2ad06a' : '#222'); const p = pulse(t, WINS[i], 0.03, 0.3); T('pip' + i, 0, 1 + p * 0.5, 1 + p * 0.5); }
  op('rules', win(t, t0('RULES'), t0('HALL'), 0.2));
  [['RULES', 'one'], ['RULES', 'two'], ['RULES', 'three']].forEach(([s, k], i) => { const ts = w(s, k) - 0.1, kk = back((t - ts) / 0.25); op('rl' + i, clamp((t - ts) / 0.08)); T('rl' + i, 0, kk, kk); });
  let on = -1; CHS.forEach((c, i) => { if (t >= t0(c.seg) - 0.05 && t < t0(c.res[0][0]) - 0.05) on = i; });
  op('choice', on >= 0 ? 1 : 0); op('ring', 0);
  if (on >= 0) {
    const c = CHS[on]; $('chT').textContent = `CHOICE ${on + 1} OF 4`; const kh = back((t - t0(c.seg) + 0.05) / 0.25); T('chHead', 0, kh, kh);
    c.said.forEach(([s, k], j) => { const ts = w(s, k) - 0.12; $('cdT' + j).textContent = CHO[on][j]; $('cdT' + j).setAttribute('font-size', CHO[on][j].length > 19 ? 52 : CHO[on][j].length > 15 ? 58 : 64);
      const kk = back((t - ts) / 0.22); op('cd' + j, clamp((t - ts) / 0.06)); T('cd' + j, 0, kk, kk); });
    const cd0 = t0(c.cd), lt = t - cd0;
    if (lt >= 0) { op('ring', clamp(lt / 0.15)); const n = Math.max(1, 3 - Math.floor(lt / 1.1)); $('ringT').textContent = n; $('ringA').setAttribute('stroke-dashoffset', (722.6 * clamp(lt / 3.3)).toFixed(1));
      const p = 1 + 0.25 * Math.exp(-((lt % 1.1) / 0.18)); T('ring', 0, p, p); }
  }
  op('ban', 0); op('stamp', 0);
  CHS.forEach((c, i) => c.res.forEach(([s, j], r) => {
    const a = t0(s), b = r < 2 ? t0(c.res[r + 1][0]) : v1(s) + 0.6; if (t < a - 0.05 || t >= b) return;
    const ok = j === RIGHT[i], lt = t - a, k = back(lt / 0.22);
    op('ban', clamp(lt / 0.06) * clamp((b - t) / 0.12)); T('ban', 0, k, k);
    $('banLT').textContent = 'ABC'[j]; $('banT').textContent = CHO[i][j]; $('banT').setAttribute('font-size', CHO[i][j].length > 19 ? 54 : 62);
    $('banR').setAttribute('stroke', ok ? '#2ad06a' : '#ff2a2a'); $('banL').setAttribute('fill', ok ? '#2ad06a' : '#c8101a');
    const ts = ok ? a + 0.25 : DEATH[s]; if (ts != null && t >= ts && t < ts + (ok ? 1.3 : 1.1)) {
      const sk = back((t - ts) / 0.18); op('stamp', clamp((t - ts) / 0.04)); T('stamp', ok ? 0 : -4, sk, sk);
      $('stT').textContent = ok ? 'SURVIVED' : 'YOU DIED'; $('stT').setAttribute('fill', ok ? '#2ad06a' : '#ff2a2a'); $('stR').setAttribute('stroke', ok ? '#2ad06a' : '#ff2a2a'); }
  }));
}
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
const lids = v => { T('lidT', 0, 1, 1, 0, v * 960); T('lidB', 0, 1, 1, 0, -v * 960); };
function die(seg, ts, amp = 30) { DEATH[seg] = ts; FLASHES.push(ts); REDS.push(ts); SHAKES.push([ts, amp]); }
const bob = (t, r = 1.7, a = 0.05) => Math.abs(S(t * r * PI)) * a;
// underwater: hide that area's reflector, show the surface from below, cyan fog, bubbles
function uw(area, water, fx, fz, t, o = {}, sx = fx, sz = fz) {
  mood(area, Object.assign({ fog: 0x0a5a66, dens: 0.13, hemi: 0.5, env: 0.25, bloom: 0.7 }, o), fx, fz, t); water.visible = false; UNDER.visible = true; UNDER.position.set(sx, -0.01, sz);
}
// a lunge: the Lifeguard rushes the camera along its view direction, lit red
function lunge(c, tg, t, ts, o = {}) {
  const k = eio((t - ts + 0.4) / 0.4), dx = tg[0] - c[0], dz = tg[2] - c[2], L = Math.hypot(dx, dz) || 1, d = lerp(o.d0 || 3.2, o.d1 || 0.75, k);
  const x = c[0] + dx / L * d, z = c[2] + dz / L * d;
  lgPose(Object.assign({ x, z, y: o.y || 0, rot: Math.atan2(c[0] - x, c[2] - z), t, reach: [0.9 * k, 0.95 * k], hunch: 0.5, nod: 0.35 * k, crouch: 0.15 * k, tilt: 0.3 * S(t * 3), layer: o.layer || 0 }, o.pose || {}));
  WARM.color.set(0xff2a14); WARM.intensity = 32 * k; for (const r of RECTS) r.intensity *= 1 - 0.85 * k; HEMI.intensity *= 1 - 0.8 * k; R.toneMappingExposure *= 1 - 0.25 * k; RED0 = Math.max(RED0, 0.25 * k); WARM.position.set(c[0] + dx / L * 0.4, (o.y || 0) + 0.35, c[2] + dz / L * 0.4);
  return [x, (o.y || 0) + lerp(2.4, 2.1, k), z];
}

// ---------------------------------------------------------------- HOOK: the Lifeguard at the end of the endless pool
SHOT(0, (lt, t, d) => {
  mood('A', { exp: 1.05 }, 0, -40, t); const z = eo(lt / 1.2);
  lgPose({ x: 0, z: -50, rot: 0, t, hunch: 0.35, tilt: 0.25 + 0.05 * S(t * 3), reach: [0.1, 0.15] });
  look(0, 1.3, lerp(-2, -36, z), 0, 1.9, -50, lerp(60, 30, z), t); CAPY = 5000; LENS.uniforms.red.value = 0.15;
  const k = back((lt - 0.15) / 0.25); op('hdr', clamp((lt - 0.15) / 0.06) * clamp((d - lt) / 0.15)); T('hdr', 0, k, k); RED0 = 0.12;
});
FLASHES.push(0.02); SHAKES.push([0.05, 14]);

// ---------------------------------------------------------------- WAKE: underwater -> surface -> the endless hall
SHOT(t0('WAKE'), (lt, t, d) => {
  const rise = eio((t - w('WAKE', 'woke') + 0.2) / 0.8);
  const y = lerp(-1.7, 0.32, rise) + (rise >= 1 ? S(t * 1.6) * 0.04 : 0);
  if (y < 0) { uw('A', WATER_A, 0.6, -6, t); bubbles(0.6, y + 0.4, -2.5, t, 1); }
  else { mood('A', {}, 0, -8, t); FLOAT[0].position.set(1.6 + S(t * 0.4) * 0.2, 0.04 + S(t * 1.3) * 0.02, -3); }
  lids(lt < 0.35 ? 1 : lt < 0.6 ? 0.4 : lt < 0.75 ? 0.8 : clamp(1 - (lt - 0.75) / 0.4) * 0.2);
  const pan = eio((t - w('WAKE', 'endless2') + 0.3) / 1.6), back2 = eio((t - w('WAKE', 'no') + 0.1) / 1.2);
  let tx = lerp(0.6, 0.3, rise), ty = lerp(1.5, 0.9, rise), tz = -12;
  tx = lerp(tx, -9, pan * 0.7); tz = lerp(tz, -10, pan);
  tx = lerp(tx, 1, back2); tz = lerp(tz, 6, back2); ty = lerp(ty, 1.4, back2);
  look(0.6 - back2 * 0.4, y, -2.5 + back2 * 0.5, tx, ty, tz, 72, t, rise < 1 ? S(t * 2) * 0.05 : 0);
});
SHOT(t0('SIGN'), (lt, t, d) => {
  mood('A', {}, -5, -6, t); const k = eio(lt / 2.0);
  const x = lerp(0.2, -6.6, k), y = lerp(0.32, 1.6, eio((lt - 0.6) / 1.2)), z = lerp(-2.0, -5.6, k);
  look(x, y + bob(t, 1.6, 0.04) * k, z, lerp(-2, -8.78, k), lerp(0.9, 2.2, k), lerp(-8, -6, k), lerp(72, 60, k), t);
});
SHOT(t0('RULES'), (lt, t, d) => {
  mood('A', {}, -5, -8, t); const k = eio(lt / 11);
  look(lerp(-3.6, -5.2, k), 1.6 + bob(t, 1.4, 0.03), lerp(-0.5, -3.2, k), lerp(-7.6, -7.9, k), 1.9, lerp(-9.5, -12, k), 66, t);
});
// ---------------------------------------------------------------- HALL: a glowing door far away... and a splash behind you
SHOT(t0('HALL'), (lt, t, d) => {
  mood('A', {}, -4, -14, t); const turn = eio((t - w('HALL', 'behind') + 0.15) / 0.45), sink = clamp((t - w('HALL', 'splashes') + 0.1) / 0.7), push = eio(lt / 3.5);
  lgPose({ x: 1.2, y: lerp(-2.42, -3.3, sink), z: 1.0, rot: PI + 0.2, t, hunch: 0.1, nod: -0.1 });
  if (turn > 0.5) SHK = Math.max(SHK, 4 * (1 - sink));
  const cx = -6.4, cz = lerp(-6.5, -8, push);
  const fwd = [0, 1.4, -56], bk = [1.2, 0.2, 1.0];
  look(cx, 1.6 + bob(t, 1.2, 0.02), cz, lerp(fwd[0], bk[0], turn), lerp(fwd[1], bk[1], turn), lerp(fwd[2], bk[2], turn), lerp(64, 50, turn), t);
});
SHOT(t0('OPT1'), (lt, t, d) => {
  mood('A', {}, -2, -18, t); CAPY = 5000; const cd = clamp((t - t0('CD1')) / 3.4);
  look(-6.4, 1.6, -8.5 - lt * 0.15, 1.5, 1.1, -32, 66 - cd * 8, t); BLK = 0.12 * cd;
});
// R1R: run -> it heard you
SHOT(t0('R1R'), (lt, t, d) => {
  mood('A', {}, -5, -20, t); const ts = w('R1R', 'you') + 0.3; if (!DEATH.R1R) die('R1R', ts);
  const k = clamp(lt / 3.6), z = lerp(-9, -21, k), c = [-6.4, 1.6 + bob(t, 3.2, 0.09), z]; SHK = Math.max(SHK, 7);
  const turn = eio((t - w('R1R', 'heard') + 0.1) / 0.3);
  const tg = [lerp(-6, -2, turn), lerp(1.4, 1.9, turn), lerp(z - 10, z - 2.5, turn)];
  let lk = tg; if (t > ts - 0.45) lk = lunge(c, tg, t, ts); else lgPose({ x: -2.2, y: lerp(-2.6, 0, eio((t - w('R1R', 'heard')) / 0.5)), z: z - 3, rot: -PI * 0.75, t, reach: [0.5, 0.7], hunch: 0.5 });
  look(c[0], c[1], c[2], lk[0], lk[1], lk[2], 72, t); BLK = clamp((t - ts - 0.6) / 0.3);
});
// R1T: the dark tunnel -> pulled under
SHOT(t0('R1T'), (lt, t, d) => {
  const ts = w('R1T', 'you') + 0.2; if (!DEATH.R1T) die('R1T', ts); const k = clamp(lt / 2.6), x = lerp(5.5, 13, k), pull = eio((t - ts + 0.5) / 0.35);
  const y = lerp(0.3, -1.0, pull);
  if (y < 0) { uw('A', WATER_A, x, -21, t, { fog: 0x010708, dens: 0.4 }); bubbles(x, -0.5, -21, t, 1); } else mood('A', { dens: 0.05 }, 4, -21, t);
  const down = eio((t - w('R1T', 'under') + 0.2) / 0.5);
  if (pull > 0) { const L = lunge([x, -1.0, -21], [x + 3, -1.4, -21], t, ts, { y: -2.6, d0: 3, d1: 0.9 }); }
  look(x, y + S(t * 1.3) * 0.03, -21 + S(t * 0.9) * 0.1, x + 6, lerp(0.2, -1.6, down) - pull * 0.2, -21, 70, t, pull * 0.6); BLK = clamp((t - ts - 0.6) / 0.3);
});
// R1W: wade slowly along the wall... and reach the door
SHOT(t0('R1W'), (lt, t, d) => {
  const arr = eio((t - w('R1W', 'make') + 0.1) / 1.6);
  if (arr <= 0) { mood('A', {}, -6, -14, t); const z = lerp(-8.5, -14, clamp(lt / 3)); look(-8.0, 1.55 + bob(t, 0.9, 0.03), z, -7.2, 1.4, z - 10, 66, t, -0.02); }
  else { mood('A', {}, 0, -50, t); const z = lerp(-44, -54.2, arr); look(0, 1.6 + bob(t, 0.9, 0.03), z, 0, 1.4, -60, 66, t); WHITE = clamp((arr - 0.6) / 0.4) * 0.9; }
});

// ---------------------------------------------------------------- ROOM B: two doorways, a lifeguard waving in the left one (no reflection)
const LGB = (t, o = {}) => lgPose(Object.assign({ x: BX - 4, z: -14.6, rot: 0.08, t, wave: 1, layer: 1, hunch: 0.2, tilt: 0.25 + 0.05 * S(t * 1.3) }, o));
SHOT(t0('TWO'), (lt, t, d) => {
  mood('B', {}, BX, -8, t); LGB(t); const z = eio((t - w('TWO', 'left') + 0.2) / 1.4);
  look(lerp(BX, BX - 1.2, z), 1.6 + bob(t, 1.1, 0.02) * (1 - z), lerp(1.5, -1, eio(lt / 2)), lerp(BX, BX - 4, z), lerp(1.5, 1.9, z), lerp(-16, -14.6, z), lerp(72, 34, z), t);
});
SHOT(t0('M1'), (lt, t, d) => {
  mood('B', {}, BX, -8, t); LGB(t, { tilt: 0.35 + 0.1 * S(t * 2), nod: 0.1 }); const k = eio(lt / 3);
  look(BX - 1.2, 1.6, -1 - k * 0.8, BX - 4, 1.95, -14.6, 34 - k * 6, t);
});
SHOT(t0('OPT2'), (lt, t, d) => {
  mood('B', {}, BX, -8, t); LGB(t); CAPY = 5000; const cd = clamp((t - t0('CD2')) / 3.4), k = eio(lt / 4);
  look(BX - 0.3, 1.45, lerp(0.5, -1.0, k), BX - 0.3, lerp(0.6, 0.1, cd), -16, 74, t); BLK = 0.1 * cd;
});
// R2L: follow the lifeguard -> look at the water: no reflection -> lunge
SHOT(t0('R2L'), (lt, t, d) => {
  mood('B', {}, BX - 3, -10, t); const ts = w('R2L', 'reflection') + 0.45; if (!DEATH.R2L) die('R2L', ts);
  const walk = eio(lt / 1.3), down = eio((t - w('R2L', 'look') + 0.1) / 0.7);
  const c = [lerp(BX - 0.5, BX - 3.3, walk), 1.6 + bob(t, 1.2, 0.03) * (1 - down), lerp(-1, -10.6, walk)];
  let tg = [BX - 4, lerp(1.8, 0.15, down), lerp(-14.6, -14.3, down)], fov = lerp(60, 54, down);
  if (t > ts - 0.45) { tg = lunge(c, [BX - 4, 1.8, -14.6], t, ts, { layer: 1 }); fov = 66; }
  else LGB(t, { wave: 1 - down * 0.7, tilt: 0.25 + down * 0.4 });
  look(c[0], c[1], c[2], tg[0], tg[1], tg[2], fov, t); BLK = clamp((t - ts - 0.6) / 0.3);
});
// R2D: the deep end -> dark water -> something lives in it
SHOT(t0('R2D'), (lt, t, d) => {
  const ts = w('R2D', 'it') + 0.3; if (!DEATH.R2D) die('R2D', ts); const PXX = BX + 4.5;
  const sink = eio((t - w('R2D', 'dark') + 0.1) / 1.0), y = lerp(1.6, -1.4, sink);
  if (y < 0) { uw('B', WATER_B, PXX, -6, t, { fog: 0x010304, dens: 0.35 }, PXX, -6); bubbles(PXX, y + 0.4, -6, t, 0.6); } else mood('B', {}, PXX, -6, t);
  let tg = [PXX + 0.3, lerp(-1.5, -6, sink), -6.5];
  if (t > ts - 0.45) tg = lunge([PXX - 0.2, y, -4.2], [PXX, y - 0.6, -7.8], t, ts, { y: -3.6, d0: 3.4, d1: 0.9 });
  look(lerp(PXX - 2.9, PXX - 0.2, sink), y, lerp(-6, -4.2, sink), tg[0], tg[1], tg[2], 70, t, sink * S(t * 2) * 0.05); BLK = clamp((t - ts - 0.6) / 0.3);
});
// R2R: the right door -> its reflection was real
SHOT(t0('R2R'), (lt, t, d) => {
  mood('B', {}, BX + 4, -16, t); const k = clamp(lt / (d + 0.3)), dn = eio((t - w('R2R', 'reflection') + 0.3) / 0.8) * (1 - eio((t - w('R2R', 'real') - 0.4) / 0.6));
  const z = lerp(-6, -21, k);
  look(BX + 4, 1.6 + bob(t, 1.4, 0.035), z, BX + 4, lerp(1.5, -2.5, dn), z - 8, 66, t);
});

// ---------------------------------------------------------------- HALL C: the lights die behind you
let LF0 = 0;   // time the lights start dying
const lightsFront = t => 3 - Math.max(0, t - LF0) * 2.2;   // panels with z > front are off
function darkC(t, extra = 0) { PANEL_FN = p => p.area === 'C' ? (p.z > lightsFront(t) + extra ? 0 : 1) : 1; }
SHOT(t0('HALLC'), (lt, t, d) => {
  LF0 = w('HALLC', 'lights'); darkC(t);
  const walk = clamp(lt / 2.8), turn = eio((t - w('HALLC', 'behind') + 0.2) / 0.7), z = lerp(-26, -36, eio(walk));
  mood('C', {}, CX + 1, z + 6 - turn * 12, t);
  const lgv = eio((t - w('HALLC', 'something') + 0.2) / 1.0);
  lgPose({ x: CX + 2.6, z: lerp(-4, -9, clamp((t - w('HALLC', 'something')) / 6)), rot: PI, t, walk: t * 1.3, hunch: 0.4, tilt: 0.2, vis: lgv > 0 });
  const fwd = [CX + 2, 1.4, z - 20], bk = [CX + 1.5, lerp(1.4, 1.8, lgv), 0];
  look(CX + 3, 1.6 + bob(t, 1.5, 0.04) * (1 - turn), z, lerp(fwd[0], bk[0], turn), lerp(fwd[1], bk[1], turn), lerp(fwd[2], bk[2], turn), lerp(66, 58, lgv * turn), t);
});
SHOT(t0('OPT3'), (lt, t, d) => {
  darkC(t); mood('C', {}, CX + 1, -30, t); CAPY = 5000; const cd = clamp((t - t0('CD3')) / 3.4);
  lgPose({ x: CX + 2.6, z: lerp(-9, -17, clamp((t - w('HALLC', 'something')) / 12)), rot: PI, t, walk: t * 1.3, hunch: 0.4, tilt: 0.2 });
  look(CX + 3.2, 1.6, -36.5, CX + 1.2, 1.2, -10, 72 - cd * 6, t); BLK = 0.1 * cd;
});
// R3R: run -> the dark catches up
SHOT(t0('R3R'), (lt, t, d) => {
  const ts = w('R3R', '1') + 0.35; if (!DEATH.R3R) die('R3R', ts);
  PANEL_FN = p => p.area === 'C' ? (p.z > -36 - lt * 9 ? 0 : 1) : 1; const z = lerp(-37, -48, clamp(lt / 2.2));
  mood('C', {}, CX + 1, z - 6, t); const c = [CX + 3, 1.6 + bob(t, 3.2, 0.09), z]; SHK = Math.max(SHK, 7);
  let tg = [CX + 2.5, 1.4, z - 12]; if (t > ts - 0.45) tg = lunge(c, tg, t, ts);
  look(c[0], c[1], c[2], tg[0], tg[1], tg[2], 72, t); BLK = clamp((t - ts - 0.6) / 0.3);
});
// R3H: hide in the dark alcove -> it walks in
SHOT(t0('R3H'), (lt, t, d) => {
  const ts = w('R3H', 'walking') + 0.3; if (!DEATH.R3H) die('R3H', ts); PANEL_FN = p => p.area === 'C' ? (p.z > -24 ? 0 : 1) : 1;
  const go = eio(lt / 1.4), tn = eio((lt - 1.2) / 0.8), cx = lerp(CX + 3.5, CX + 9.5, go), cz = lerp(-36, -30.5, go);
  mood('C', { hemi: 0.03 }, CX + 1, -32, t);
  let tg = [lerp(CX + 12, CX + 3, tn), 1.4, lerp(-30.5, -30.5, tn)];
  if (t > ts - 0.45) tg = lunge([cx, 1.6, cz], [CX + 5, 1.6, -30.5], t, ts); else lgPose({ x: lerp(CX + 2.6, CX + 5.6, clamp((t - w('R3H', 'that\'s') + 0.5) / 1.5)), z: -30.5, rot: PI / 2, t, walk: t * 1.2, hunch: 0.45, tilt: 0.3 });
  look(cx, 1.6, cz, tg[0], tg[1], tg[2], 68, t); BLK = clamp((t - ts - 0.6) / 0.3);
});
// R3J: jump into the glowing pool -> it stops at the edge
SHOT(t0('R3J'), (lt, t, d) => {
  PANEL_FN = p => p.area === 'C' ? (p.z > -46 ? 0 : 1) : 1;
  const j = clamp(lt / 0.7), y = lerp(1.6, -1.5, eio(j)) + S(j * PI) * 0.4, x = lerp(CX + 1.2, CX - 3.2, eio(j));
  if (y < 0) { uw('C', WATER_C, CX - 3, -36, t, { dens: 0.1 }, CX - 3, -36); bubbles(x, y + 0.3, -36, t, lt < 2 ? 1 : 0.35); } else mood('C', {}, CX, -36, t);
  if (j > 0.6 && j < 1) WHITE = Math.max(WHITE, 0.35 * (1 - j) / 0.4);
  const arrive = eio((t - w('R3J', 'it') + 0.2) / 1.6);
  lgPose({ x: CX - 0.5, z: lerp(-30, -35.4, arrive), rot: PI * 1.0 + 0.0, t, walk: arrive < 1 ? t * 1.2 : null, hunch: 0.5, nod: 0.5 * arrive, tilt: 0.3 * arrive });
  if (arrive > 0) LG.root.rotation.y = PI + PI / 2 * arrive;
  const up = eio((lt - 0.7) / 0.8);
  look(x, y, -36, lerp(x - 3, CX - 1.0, up), lerp(y - 0.5, 1.6, up), lerp(-36, -35.3, up), 74, t, up * S(t * 1.1) * 0.04);
});

// ---------------------------------------------------------------- ROOM D: the ladder, a doorway of daylight, a light at the bottom
const LGD = t => lgPose({ x: DX, z: -14.6, y: HATCH.y, rot: 0, t, layer: 2, crouch: 0.25, scale: 0.82, nod: 0.5, hunch: 0.3, reach: [0.3, 0.3] });
SHOT(t0('LADDER'), (lt, t, d) => {
  mood('D', {}, DX, -2, t); LGD(t); const up = eio((t - w('LADDER', 'ladder') + 0.2) / 1.8);
  look(DX - 0.5, 1.6 + bob(t, 1.2, 0.03), lerp(8, 4, eio(lt / 3)), DX, lerp(1.4, 4.2, up), -14, 66, t);
});
SHOT(t0('M2'), (lt, t, d) => {
  mood('D', {}, DX, -6, t); LGD(t); const k = eio(lt / 2.5); HATCH.day.material.color.setScalar(3.2 * (S(t * 40) > -0.3 || lt > 0.4 ? 1 : 0.4));
  look(DX - 0.5, 1.6, lerp(4, 2.5, k), DX, 4.3, -14, lerp(66, 44, k), t);
});
SHOT(t0('BOTTOM'), (lt, t, d) => {
  mood('D', {}, DX, -6, t); LGD(t); const k = eio(lt / 1.2);
  look(DX - 0.3, 1.6, lerp(2.5, -0.9, k), DX, lerp(2, -7, k), lerp(-14, -6, k), lerp(52, 62, k), t);
});
SHOT(t0('OPT4'), (lt, t, d) => {
  mood('D', {}, DX, -6, t); LGD(t); CAPY = 5000; const cd = clamp((t - t0('CD4')) / 3.4), k = eio(lt / 1.2);
  look(DX, 1.6, lerp(3, 6.5, k), DX, lerp(-0.4, -1.1, k), -14, 66, t); BLK = 0.08 * cd;
});
// R4B: run back -> it is behind you
SHOT(t0('R4B'), (lt, t, d) => {
  mood('D', {}, DX, 4, t); const ts = w('R4B', 'one') + 0.3; if (!DEATH.R4B) die('R4B', ts); SHK = Math.max(SHK, 6);
  const turn = eio(lt / 0.4), c = [DX + 0.5, 1.6 + bob(t, 3, 0.08), lerp(3.0, 4.6, clamp(lt / 1.5))];
  let tg = [DX + 0.5, 1.5, lerp(-14, 30, turn)]; if (t > ts - 0.45) tg = lunge(c, [DX + 0.5, 1.5, 12], t, ts, { d0: 2.0, d1: 0.7 });
  look(c[0], c[1], c[2], tg[0], tg[1], tg[2], 70, t); BLK = clamp((t - ts - 0.6) / 0.3);
});
// R4L: climb the ladder -> look at its reflection -> he was in the doorway the whole time
SHOT(t0('R4L'), (lt, t, d) => {
  mood('D', {}, DX, -8, t); const ts = w('R4L', 'time') + 0.3; if (!DEATH.R4L) die('R4L', ts);
  const sw = eio(lt / 2.4), down = eio((t - w('R4L', 'look') + 0.1) / 0.6), up = eio((t - w('R4L', 'he') + 0.15) / 0.55);
  const c = [DX + 0.1, 0.55 + S(t * 2.2) * 0.05, lerp(-1.0, -6.5, sw)];
  if (up > 0) { HATCH.day.visible = false; HATCH.beam.visible = false; lgPose({ x: DX, z: -14.55, y: HATCH.y, rot: 0, t, crouch: 0.35, scale: 0.85, nod: 0.6, hunch: 0.5, reach: [0.6 * up, 0.9 * up], tilt: 0.3 }); LG.root.traverse(o => o.layers && o.layers.set(0));
    WARM.color.set(0xff2a14); WARM.intensity = 30 * up; WARM.position.set(DX, HATCH.y + 0.4, -12.5); } else LGD(t);
  let tg = [DX, lerp(lerp(3.6, -4.3, down), 4.3, up), lerp(-14, -15.2, down * (1 - up)) + up * 0.5], fov = lerp(lerp(66, 52, down), 48, up);
  if (t > ts - 0.45) { tg = lunge(c, [DX, 0.6, -14], t, ts, { d0: 3.0, d1: 0.7 }); fov = 66; }
  look(c[0], c[1], c[2], tg[0], tg[1], tg[2], fov, t, S(t * 1.1) * 0.03); BLK = clamp((t - ts - 0.6) / 0.3);
});
// R4S: swim down into the light
SHOT(t0('R4S'), (lt, t, d) => {
  const dive = eio(lt / 0.8), y = lerp(1.6, -2.5, dive) - clamp((lt - 0.8) / 2) * 3.4;
  if (y < 0) { uw('D', WATER_D, DX, -6, t, { fog: 0x0a6070, dens: 0.09 }, DX, -6); bubbles(DX, y + 0.4, -5.5, t, 1); } else mood('D', {}, DX, -6, t);
  LGD(t); look(DX, y, lerp(-0.5, -5.2, dive), DX, y - 4, -6.2, 70, t, lt * 0.15); WHITE = clamp((lt - 1.6) / 1.0);
});

// ---------------------------------------------------------------- ROOM E: your own pool, morning... but look at the water
SHOT(t0('SURF'), (lt, t, d) => {
  const rise = eio((t - w('SURF', 'come') + 0.1) / 0.6), y = lerp(-1.3, 0.38, rise) + (rise >= 1 ? S(t * 1.5) * 0.03 : 0);
  if (y < 0) { uw('E', WATER_E, EX, -10, t, { fog: 0x3a7a80, dens: 0.09, hemi: 0.9 }); bubbles(EX, y + 0.4, -10.5, t, 1); } else mood('E', {}, EX, -10, t);
  WHITE = clamp(1 - lt / 0.8); const look1 = eio((t - w('SURF', 'morning') + 0.4) / 1.8), back2 = eio((t - w('SURF', 'out')) / 1.2);
  look(EX - 0.6, y, -10, lerp(EX + 1, EX + 9, look1 * (1 - back2)) , lerp(1.4, 2.0, look1), lerp(-20, -14, look1 * (1 - back2)), 72, t, rise < 1 ? 0.05 : 0);
});
SHOT(t0('LOOKW'), (lt, t, d) => {
  mood('E', {}, EX, -12, t); const dn = eio((t - w('LOOKW', 'look') + 0.1) / 0.7), up = eio((t - w('LOOKW', 'water') - 0.9) / 0.25);
  WATER_E.material.uniforms.mirror.value = 0.92; lgPose({ x: EX - 0.4, z: -13.3, rot: 0.1, t, layer: 2, hunch: 0.35, nod: 0.35, tilt: 0.3, reach: [0.2, 0.3] });
  look(EX - 0.6, 0.38 + S(t * 1.5) * 0.03, -10, EX - 0.5, lerp(1.6, -1.4, dn * (1 - up)) + up * 0.4, -13.2, lerp(72, 62, dn), t);
  if (up > 0) SHK = Math.max(SHK, 6 * (1 - up));
});
SHOT(t0('CTA'), (lt, t, d) => {
  mood('E', {}, EX, -12, t); look(EX - 0.6, 0.38 + S(t * 1.5) * 0.03, -10, EX - 0.4, 1.4, -20, 72, t);
  const ce = clamp(lt / 0.3); op('endc', ce); CAPY = 5000;
  for (let i = 0; i < 5; i++) { const kk = back((lt - 0.1 - i * 0.08) / 0.25); T('sc' + i, 0, kk, kk); }
  const kc = back((t - w('CTA', 'comment') + 0.1) / 0.25); T('endCta', 0, kc, kc);
});

// ---------------------------------------------------------------- frame
function shake(t) { let s = 0; for (const [x, a] of SHAKES) s = Math.max(s, a * pulse(t, x, 0.02, 0.35)); return s; }
function fx(t) {
  let f = 0, r = RED0; for (const x of FLASHES) f = Math.max(f, pulse(t, x, 0.02, 0.18)); for (const x of REDS) r = Math.max(r, pulse(t, x, 0.03, 0.6) * 0.9);
  op('flash', Math.max(f * 0.85, WHITE)); op('redv', r); op('tint', r * 0.35); op('blk', BLK); LENS.uniforms.red.value = Math.max(LENS.uniforms.red.value, r * 0.5);
}
const ME0 = WATER_E.material.uniforms.mirror.value;
window.__frame = function (t) {
  resetWorld(); WARM.color.set(0xffc888); HATCH.day.visible = true; HATCH.beam.visible = true; WATER_E.material.uniforms.mirror.value = ME0; HATCH.day.material.color.setScalar(3.2).multiply(new THREE.Color(1, 0.96, 0.88));
  CAPY = 1580; RED0 = 0; BLK = 0; WHITE = 0; lids(0); op('hdr', 0); op('endc', 0);
  let k = 0; for (let j = 0; j < SHOTS.length; j++) if (SHOTS[j][0] <= t) k = j;
  const a = SHOTS[k][0], b = k + 1 < SHOTS.length ? SHOTS[k + 1][0] : END;
  SHK = shake(t); setTime(t); SHOTS[k][1](t - a, t, b - a); fx(t); ui(t); captions(t); COMP.render();
};
for (const [a, fn] of SHOTS) { try { fn(0.001, a + 0.001, 1); } catch (e) { } }
window.addEventListener('load', async () => { await document.fonts.load('40px Anton'); drawSign(); DECALS.forEach(d => d.userData.draw()); __frame(0); window.READY = true; });
