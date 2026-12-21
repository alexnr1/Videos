// ---------------------------------------------------------------- "SCP-096: The Shy Guy": rigs, effects, shots
const kid = (x, fy, s, o = {}, t = 0, opac = 1) => { stand('KD', x, fy, s, false, opac); kd(t, { m: 'mF', ...o }); };
function pS9(t, o = {}) {   // SCP-096: o.walk (Hz), o.back (back view), o.cover (hands over face), o.shiver, o.jaw (0..1)
  const w = o.walk || 0, ph = t * 2 * PI * w, br = S(t * 2 * PI * 0.35), sh = o.shiver ? noise1(t * 3, 4) * o.shiver : 0;
  const sob = o.sob ? Math.max(0, S(t * 2 * PI * 1.6)) * o.sob : 0;
  T('S9_body', (o.lean || 0) + sh * 1.4 + S(t * 0.9) * 0.8, 1, 1 + br * 0.01 - sob * 0.012, 0, (w ? -Math.abs(S(ph)) * 16 : 0) + sob * 8);
  T('S9_legL', (w ? S(ph) * 14 : 0) + (o.legL || 0)); T('S9_legR', (w ? -S(ph) * 14 : 0) + (o.legR || 0));
  T('S9_shinL', w ? Math.max(0, -S(ph)) * 26 : 0); T('S9_shinR', w ? Math.max(0, S(ph)) * 26 : 0);
  T('S9_armL', (o.armL || 0) - (w ? S(ph) * 16 : 0) + S(t * 1.1) * 2); T('S9_armR', (o.armR || 0) + (w ? S(ph) * 16 : 0) - S(t * 1.2 + 1) * 2);
  T('S9_foreL', (o.foreL || 0) + S(t * 1.3) * 3); T('S9_foreR', (o.foreR || 0) - S(t * 1.4) * 3);
  T('S9_head', (o.head || 0) + S(t * 0.8) * 1.5 + sh * 2.5);
  T('S9_jaw', 0, 1, 1 + (o.jaw || 0) * 0.7, 0, (o.jaw || 0) * 36); T('S9_mouth', 0, 1 + (o.jaw || 0) * 0.5, 1 + (o.jaw || 0) * 6);
  const bk = !!o.back; op('S9_back', bk ? 1 : 0); op('S9_front', bk ? 0 : 1); op('S9_headB', bk ? 1 : 0);
  op('S9_cover', o.cover ? 1 : 0); op('S9_face', o.cover || bk ? 0 : 1); if (o.cover) { op('S9_armL', 0); op('S9_armR', 0); }
}
const s9 = (x, fy, s, o = {}, t = 0, opac = 1, flip = false) => { stand('S9', x, fy, s, flip, opac); pS9(t, o); };
const nv = () => $('S9').setAttribute('filter', 'url(#nvF)');

// ---- the bodycam screen
const TS0 = 3 * 3600 + 14 * 60 + 7 - 42;
const p2 = n => String(n).padStart(2, '0');
function ts(t) { const s = Math.floor(TS0 + t); return `2026-12-22  ${p2(Math.floor(s / 3600))}:${p2(Math.floor(s / 60) % 60)}:${p2(s % 60)}`; }
function scr(t, o = {}) {
  $('screen').setAttribute('display', 'inline'); $('SCR_ts').textContent = ts(o.ts ?? t);
  op('SCR_rec', o.pause ? 0 : ((t * 1.2) % 1 < 0.6 ? 1 : 0.12)); op('SCR_pause', o.pause ? 1 : 0);
  const f = o.pause ? 7 : Math.floor(t * 24); T('SCR_noise', 0, 1, 1, (rnd(f) - 0.5) * 1000, (rnd(f + 0.37) - 0.5) * 1800); op('SCR_noise', o.noise ?? 0.14);
}
function walkV(bg, lt, d, t, z0, z1, rate = 1.8, amp = 10, tx = 540, ty = 850) {   // walking forward on the screen: zoom into the corridor with a step bob
  setBG(bg); const ph = t * 2 * PI * rate, k = clamp(lt / d);
  cam(tx + S(ph / 2) * amp * 0.9, ty + Math.abs(S(ph)) * amp, lerp(z0, z1, k));
}
// ---- effects
function motes(t, v = 0.35, x0 = 0, y0 = 0, W = 1080, H = 1920) {
  item('FX_mote', 0, 0, 1);
  for (let k = 0; k < 36; k++) { const e = $('MO' + k);
    e.setAttribute('cx', (x0 + ((rnd(k) * W + t * (8 + rnd(k + .1) * 16) + 30 * S(t * .4 + k)) % W)).toFixed(1));
    e.setAttribute('cy', (y0 + (((rnd(k + .2) * H - t * (6 + rnd(k + .5) * 12)) % H) + H) % H).toFixed(1));
    e.setAttribute('opacity', ((0.25 + 0.75 * rnd(k + .7)) * v * (0.55 + 0.45 * S(t * 0.8 + k))).toFixed(3)); }
}
function ash(x, y, t, v = 1) {
  item('FX_ash', x, y, 1);
  for (let k = 0; k < 22; k++) { const p = (t * 0.22 + rnd(k)) % 1;
    $('ASH' + k).setAttribute('transform', `translate(${((rnd(k + .3) - .5) * 560 + S(t * 1.3 + k) * 30).toFixed(1)} ${(p * 760).toFixed(1)}) rotate(${(t * 90 + k * 40) % 360})`);
    op('ASH' + k, S(p * PI) * v); }
}
function beacon(x, y, s, t, rate = 200) {   // returns 0..1: how much the beam faces us
  item('IT_beacon', x, y, s); const a = (t * rate) % 360; T('BC_beam', a);
  const f = Math.pow(Math.max(0, Math.cos((a - 90) * PI / 180)), 3) + Math.pow(Math.max(0, Math.cos((a - 270) * PI / 180)), 3);
  op('BC_glow', 0.45 + 0.55 * f); return f;
}
function camIt(x, y, s, t, rot = 0, glow = 0.6) {   // the bodycam + green screen glow + blinking LED
  if (glow) { item('IT_gglow', x, y - 40 * s, s * 1.3, 0, glow * (0.85 + 0.15 * noise1(t, 5))); }
  item('IT_cam', x, y, s, rot); const on = (t * 1.2) % 1 < 0.6; op('CAM_led', on ? 1 : 0.25); op('CAM_ledG', on ? 0.9 : 0.1); op('CAM_rec', on ? 1 : 0.2);
}
function kidCam(x, fy, s, o, t, glow = 0.6) {   // you, holding the bodycam in front of your chest
  kid(x, fy, s, { L: [-60, -44, 1], R: [60, -44, -1], look: [0, 12], ...o }, t);
  camIt(x, fy - 230 * s - 44 * s, s * 0.62, t, S(t * 1.3) * 1.5, glow);
}
const KCU = [540, 1640, 2.3];   // the close-up framing: head centre at y 398, eyes at y 421

// ---------------------------------------------------------------- the reel (opener) and the next-episode reel
const STEPX = 470, R0 = 0.3, RE = w('c1', 'empty.') - 0.05, RH = w('c1', 'Tonight') - 0.05, RL = w('c1', 'S.C.P.');
const TZ0 = w('t1', 0) - 0.1, TZE = w('t1', 'Tonight') - 0.05, TZL = w('t1', "it's") + 0.3;
function reelIdx(t) {
  if (t >= TZ0 - 0.2) {
    if (t < TZE) return WIN2 - 16 + 15 * (1 - Math.pow(1 - clamp((t - TZ0) / (TZE - TZ0)), 3.2));
    if (t < TZL - 0.45) return WIN2 - 1 + 0.03 * S((t - TZE) * 14) * Math.exp(-(t - TZE) * 3);
    if (t < TZL) return WIN2 - 1 + eio((t - TZL + 0.45) / 0.45);
    return WIN2;
  }
  if (t < R0) return WIN - 40;
  if (t < RE) return WIN - 40 + 39 * (1 - Math.pow(1 - (t - R0) / (RE - R0), 3.4));
  if (t < RH) return WIN - 1 + 0.03 * S((t - RE) * 14) * Math.exp(-(t - RE) * 3);
  if (t < RL) return WIN - 1 + eio((t - RH) / (RL - RH)) * 1.0;
  return WIN;
}
function reelFrame(t, land, start) {
  $('reel').setAttribute('display', 'inline'); const idx = reelIdx(t), lt = t - start;
  $('reelSub').textContent = t > 100 ? 'NEXT TIME...' : 'WHO IS IT TONIGHT?';
  for (let i = 0; i < NCELL; i++) { const x = 540 + (i - idx) * STEPX, e = $('cell' + i);
    if (Math.abs(x - 540) > 800) continue; e.setAttribute('display', 'inline'); e.setAttribute('transform', `translate(${x.toFixed(1)} 0)`); }
  const z = 1 + 0.18 * (1 - eo(lt / 0.5)) + (t > land ? 0.9 * eio((t - land - 0.05) / 0.6) : 0);
  const sh = 22 * pulse(t, land, 0.02, 0.3) + 8 * pulse(t, start < 100 ? RE : TZE, 0.02, 0.2);
  $('reel').setAttribute('transform', `translate(${540 + noise1(t, 1) * sh} ${960 + noise1(t, 2) * sh}) scale(${z}) translate(-540 ${-960 - (t > land ? 60 * eio((t - land) / 0.6) : 0)})`);
}

// ---------------------------------------------------------------- times (all keyed to the narration)
const SHOTS = [];
const SH = (t0, fn) => SHOTS.push([t0, fn]);
const A = (c, wd, n = 0, d = -0.1) => w(c, wd, n) + d;
const C2 = A('c2', 0, 0, -0.12), RED = A('c2', 'Red'), ALM = A('c2', 'An'), CELL = A('c2', 'And');
const C3 = A('c3', 0, 0, -0.12), DONT = A('c3', 'Do'), PHO = A('c3', 'Not', 1), TORN = A('c3', 'The', 1), PHOX = w('c3', 'pho...') + 0.14;
const C4 = A('c4', 0, 0, -0.12), STILL = A('c4', 'Still'), PITCH = A('c4', 'The'), USE = A('c4', 'so'), SCRON = w('c4', 'see.') + 0.1;
const C5 = A('c5', 0, 0, -0.12), TEN = A('c5', 'Ten'), CNT = A('c5', 'You', 1), ONE = A('c5', 'One');
const C6 = A('c6a', 0, 0, -0.1), DARK = A('c6a', 'from'), CRY = A('c6a', 'someone'), CRYA = w('c6a', 'crying.', 0) + 0.5;
const STOP = A('c6b', 0), STOPS = A('c6c', 0), STOPX = w('c6c', 'stops.') + 0.05, EYES = w('c6c', 'stops.') + 0.55;
const C7 = A('c7', 0), DLB = A('c7', "Don't"), KEEP = A('c7', 'Keep');
const C8 = A('c8', 0), MIR = A('c8', 'On'), PALE = w('c8', 'something') + 0.05, PALEX = w('c8', 'behind') + 0.35, BACK = A('c8', 'Its'), DTA = A('c8', 'You', 1);
const C9 = A('c9', 0), NINE = A('c9', 'Nine.'), TEN2 = A('c9', 'Ten.'), DOOR = A('c9', 'The'), BAR = w('c9', 'door.') + 0.15, DAY = A('c9', 'Daylight.'), MADE = A('c9', 'You');
const C10 = A('c10', 0), LAST = A('c10', 'The', 1), CORN = A('c10', 'In'), FACE = w('c10', 'long,') - 0.1, LENS = A('c10', 'Looking'), STR = A('c10', 'Straight', 1), HORR = w('c10', 'you.', 1, true) + 0.25;
const C11 = A('c11', 0, 0, -0.12), SCRM = w('c11', 'scream.'), RUN = A('c11', "It's"), JUMP = w('c11', 'running.') + 0.55, BLACK = JUMP + 0.3;
const C12 = A('c12', 0, 0, -0.25), CMT = A('c12', 'Comment');
REDS.push(RL + 0.02, w('c3', 'face.'), PHOX, STOPX, STR + 0.05, SCRM, JUMP);
FLASHES.push(RL, DAY, JUMP);
SHAKES.push([RL, 18], [w('c3', 'face.'), 5], [PHOX, 7], [STOPX, 6], [BAR, 14], [STR + 0.05, 9], [SCRM, 16], [SCRM + 0.6, 8], [JUMP, 24]);

// 0 ---- the reel, the reveal
SH(0, (lt, t, d) => { reelFrame(t, RL, 0); CAPY = 1760; });
SH(RL + 0.62, (lt, t, d) => {   // reveal: SCP-096 alone in its cell, hands over its face, crying; height marks; title
  $('reveal').setAttribute('display', 'inline'); CAPY = 5000;
  const z = lerp(1.9, 1.0, eio((lt - 0.05) / 1.7)), up = lerp(0, -40, lt / d);
  $('reveal').setAttribute('transform', `translate(540 ${1690 + up}) scale(${z}) translate(-540 -1690)`);
  moveInto('S9', 'reveal', 540, 1690, 1.0); pS9(t, { cover: 1, shiver: 1, sob: 1 });
  const k = back((lt - 1.3) / 0.3); op('title', clamp((lt - 1.3) / 0.06)); T('title', 0, k, k);
  op('hmark', clamp((lt - 1.8) / 0.2)); RED0 = 0.22 * clamp((lt - 1.0) / 0.3);
});
// c2 ---- waking up in the facility
SH(C2, (lt, t, d) => {   // top-down: you, lying on cold concrete, eyes opening; a red beacon sweeps over you
  item('IT_floor', 0, 0, 1); const sw = Math.max(0, S(t * 2 * PI * 0.55));
  op('FL_red', 0.18 + 0.6 * sw); T('FL_red', 0, 1, 1, S(t * 2 * PI * 0.275) * 260, 0); op('redwash', 0.25 * sw);
  kid(540, 1740, 1.9, { lid: 1 - eo((t - 13.8) / 0.45), noBlink: t < 14.4, look: [0, -2], brow: 0.35 + 0.4 * clamp((t - 14.6) / 0.3), L: [-150, 70, 1], R: [140, 90, -1], legL: 10, legR: -14, head: -4 }, t); $('KD').setAttribute('transform', `translate(600,1180) rotate(-58) scale(1.45) translate(0,40)`);   // lying diagonally across the floor
  cam(540, lerp(960, 1180, eio((lt - 1.4) / 2.0)), lerp(1.5, 1.0, eio((lt - 1.4) / 2.0)));
  motes(t, 0.3);
});
SH(RED, (lt, t, d) => {   // the red beacon turning
  setBG('wall'); const f = beacon(540, 640, 1.5, t, 210); op('redwash', 0.3 * f); RED0 = 0.15 * f;
  cam(540, 720, lerp(1.25, 1.45, eio(lt / d))); motes(t, 0.3);
});
SH(ALM, (lt, t, d) => {   // the corridor, an alarm pulsing far away
  setBG('corrA'); const wh = win(t, 18.05, 19.6, 0.3) + win(t, 22.8, 24.3, 0.3);
  dark(0.4 - 0.25 * wh * (0.6 + 0.4 * S(t * 18))); RED0 = 0.35 * wh; op('redwash', 0.25 * wh);
  cam(540, 860, lerp(1.2, 1.5, eio(lt / d))); motes(t, 0.25, 200, 300, 680, 1200);
});
SH(CELL, (lt, t, d) => {   // a cell door hanging open
  setBG('cell'); const f = Math.max(0, S(t * 2 * PI * 0.55)); op('redwash', 0.22 * f);
  cam(lerp(560, 530, lt / d), lerp(1100, 1180, eio(lt / d)), lerp(1.04, 1.32, eio(lt / d))); motes(t, 0.35, 300, 600, 480, 900);
});
// c3 ---- the burnt sign
const SGX = 540, SGY = 860;
SH(C3, (lt, t, d) => {
  setBG('sign'); item('IT_sign', SGX, SGY, 1.0); ash(SGX + 60, SGY + 200, t, 0.7); motes(t, 0.3);
  cam(540, lerp(960, 900, eio(lt / d)), lerp(1.0, 1.12, eio(lt / d))); op('redwash', 0.12 + 0.1 * Math.max(0, S(t * 3.4)));
});
SH(DONT, (lt, t, d) => {
  setBG('sign'); item('IT_sign', SGX, SGY, 1.0); ash(SGX + 60, SGY + 200, t, 0.7);
  op('SG0', 0.55 * clamp(lt / 0.3) * (0.8 + 0.2 * S(t * 9)));
  cam(540, lerp(900, SGY - 40, eo(lt / 0.5)), punch(lt, d, 1.5, 1.62));
});
SH(PHO, (lt, t, d) => {
  setBG('sign'); item('IT_sign', SGX, SGY, 1.0); ash(SGX + 60, SGY + 200, t, 0.9);
  op('SG1', 0.6 * clamp(lt / 0.3)); cam(lerp(540, 470, eo(lt / 0.6)), SGY + 120, punch(lt, d, 1.85, 1.95));
});
SH(TORN, (lt, t, d) => {   // tilt down to the burnt edge, ash falling
  setBG('sign'); item('IT_sign', SGX, SGY, 1.0); ash(SGX + 60, SGY + 200, t, 1);
  cam(lerp(470, 620, eio(lt / d)), lerp(SGY + 120, SGY + 300, eio(lt / d)), lerp(1.95, 2.15, eio(lt / d)));
});
// c4 ---- the bodycam
SH(C4, (lt, t, d) => {   // on the floor next to you: a guard's helmet, flashlight, keycard and the bodycam, still recording
  setBG('wall'); CAPY = 980; item('IT_gear', 430, 1690, 0.95); camIt(820, 1600, 0.85, t, -14, 0.25); motes(t, 0.3);
  cam(lerp(560, 700, eio(lt / d)), lerp(1460, 1540, eio(lt / d)), lerp(1.3, 1.7, eio(lt / d)));
});
SH(STILL, (lt, t, d) => { setBG('wall'); CAPY = 1720; item('IT_gear', 430, 1690, 0.95); camIt(820, 1600, 0.85, t, -14, 0.3); cam(830, 1540, punch(lt, d, 3.0, 3.25)); });
SH(PITCH, (lt, t, d) => { setBG('corrA'); dark(0.86 + 0.05 * noise1(t, 3)); cam(540, 860, lerp(1.15, 1.3, lt / d)); });
SH(USE, (lt, t, d) => {   // you lift it; the screen lights your face green
  setBG('corrB', 0.45); dark(0.12); kidCam(...KCU, { brow: 0.6, look: [0, 12] }, t, 0.7 * clamp(lt / 0.4));
  cam(540, lerp(760, 700, lt / d), lerp(1.0, 1.08, eio(lt / d))); motes(t, 0.2);
});
SH(SCRON, (lt, t, d) => {   // the screen powers on: night vision
  setBG('corrA_nv'); scr(t, { noise: 0.14 + 0.5 * (1 - eo(lt / 0.6)) }); op('flash', 0.5 * (1 - eo(lt / 0.25)));
  cam(540, 850, lerp(1.15, 1.2, lt / d));
});
// c5 ---- ten lights, counting
SH(C5, (lt, t, d) => {   // push toward the exit at the far end
  setBG('corrA_nv'); scr(t); const k = eio(lt / d); cam(540, lerp(850, 864, k), lerp(1.2, 2.3, k));
});
SH(TEN, (lt, t, d) => {   // the ten emergency lights, tilt down the corridor
  setBG('corrA'); const k = eio(lt / d); cam(540, lerp(420, 820, k), lerp(1.75, 1.25, k)); RED0 = 0.1 + 0.08 * S(t * 4); motes(t, 0.25);
});
SH(CNT, (lt, t, d) => {
  setBG('corrB', 0.45); dark(0.12); const talk = (t > 50.06 && t < 50.9) ? ((t * 7) % 1 < 0.5 ? 'mO' : 'mN') : 'mN';
  kidCam(...KCU, { brow: -0.4, m: talk }, t); cam(540, 720, lerp(1.05, 1.15, eio(lt / d)));
});
SH(ONE, (lt, t, d) => { walkV('corrA_nv', lt, d, t, 1.2, 2.05, 1.7, 12); scr(t); });
// c6 ---- the crying
SH(C6, (lt, t, d) => {   // you freeze; the view drifts right, toward the open cell
  setBG('corrA_nv'); scr(t, { noise: 0.14 + 0.06 * lt }); const k = eio((lt - 1.0) / 2.6);
  cam(lerp(540, 700, k), lerp(850, 900, k), lerp(2.05, 2.25, k));
});
SH(CRY, (lt, t, d) => {   // you clamp a hand over your mouth
  setBG('corrB', 0.4); dark(0.15); kid(...KCU, { R: [10, -262, -1], L: [-60, -44, 1], brow: 1, bu: 6, pup: 0.75, shiver: 1, noBlink: true, look: [8, 0] }, t);
  camIt(KCU[0] - 60 * 2.3 + 40, KCU[1] - 230 * 2.3 - 44 * 2.3, 1.2, t, -8, 0.5); cam(540, 640, lerp(1.1, 1.25, eio(lt / d)));
});
SH(CRYA, (lt, t, d) => {   // only the crying: the open cell
  setBG('cell'); dark(0.25); const f = Math.max(0, S(t * 2 * PI * 0.55)); op('redwash', 0.2 * f);
  cam(540, 1190, lerp(1.25, 1.7, eio(lt / d))); motes(t, 0.35, 300, 600, 480, 900);
});
SH(STOP, (lt, t, d) => {   // you stop
  setBG('corrB', 0.4); dark(0.15); kidCam(...KCU, { brow: 1, pup: 0.7, sweat: 1, shiver: 0.6, noBlink: true, look: [-6, 4], m: 'mW' }, t, 0.6);
  cam(540, lerp(620, 520, eio(lt / d)), lerp(1.2, 1.5, eio(lt / d)));
});
SH(STOPS, (lt, t, d) => {   // the crying stops: the screen glitches, then holds
  setBG('corrA_nv'); scr(t, { noise: 0.2 + 0.6 * pulse(t, STOPX, 0.02, 0.3) }); cam(700 + 30 * pulse(t, STOPX, 0.02, 0.2) * noise1(t, 2), 900, 2.25);
});
SH(EYES, (lt, t, d) => {   // dead silence: your eyes
  setBG('corrB', 0.4); dark(0.15); kid(...KCU, { brow: 1, pup: 0.6, sweat: 1, noBlink: true, look: [lerp(-14, 14, eio((lt - 0.4) / 1.0)), 0], L: [-60, -44, 1], R: [60, -44, -1] }, t);
  cam(540, 410, lerp(3.0, 3.3, lt / d)); op('IT_gglow', 0);
});
// c7 ---- four, five, six
SH(C7, (lt, t, d) => { walkV('corrB_nv', lt, d, t, 1.2, 2.1, 2.1, 13); scr(t); });
SH(DLB, (lt, t, d) => {   // don't look back: your eyes dart sideways, then back to the screen
  setBG('corrB', 0.4); dark(0.15); const dart = win(t, DLB + 0.2, DLB + 0.85, 0.08);
  kidCam(...KCU, { brow: 1, pup: 0.7, shiver: 0.7, look: [lerp(0, -20, dart), lerp(12, 0, dart)], head: -5 * dart, sweat: 1 }, t);
  cam(540, 560, punch(lt, d, 1.35, 1.45));
});
SH(KEEP, (lt, t, d) => {   // the screen, in your hands
  setBG('corrB', 0.3); dark(0.15); camIt(540, 900, 3.2, t, S(t * 1.3) * 2, 0.8); cam(540, 960, lerp(1.0, 1.1, eio(lt / d)));
});
// c8 ---- seven: the mirror
const MX = GEO.mirror['6.0'][0], MY = GEO.mirror['6.0'][1], MS = GEO.mirror['6.0'][2] / 112;
SH(C8, (lt, t, d) => { walkV('corrC_nv', lt, d, t, 1.2, 1.5, 1.8, 11); scr(t); item('IT_mirror', MX, MY, MS); });
SH(MIR, (lt, t, d) => {   // the security mirror: something long and pale crosses behind you, its back turned
  setBG('corrC_nv'); item('IT_mirror', MX, MY, MS); const k = eio(lt / 2.4);
  cam(lerp(540, MX, k), lerp(860, MY + 10, k), lerp(1.5, 5.6, k)); scr(t, { noise: 0.16 });
  if (t > PALE && t < PALEX) { const p = (t - PALE) / (PALEX - PALE);
    moveInto('S9', 'MIR_in', lerp(-170, 170, p), 96, 0.105); pS9(t, { walk: 0.75, back: 1 }); nv(); }
});
SH(BACK, (lt, t, d) => {   // its back is turned: you hold your breath
  setBG('corrB', 0.4); dark(0.15); kidCam(...KCU, { brow: 1, pup: 0.65, sweat: 1, noBlink: true, m: 'mW', look: [0, 12] }, t);
  cam(540, 600, lerp(1.3, 1.45, eio(lt / d)));
});
SH(DTA, (lt, t, d) => {   // you don't turn around: far behind you, out of focus, something pale stands with its back turned
  setBG('corrB', 0.45); dark(0.12); s9(730, 1190, 0.3, { back: 1 }, t, 0.92); $('S9').setAttribute('filter', 'url(#blur3)');
  kidCam(380, KCU[1], KCU[2], { brow: 1, pup: 0.65, sweat: 1, shiver: 0.8, look: [0, 12] }, t);
  cam(lerp(500, 540, lt / d), lerp(700, 640, lt / d), lerp(1.0, 1.12, eio(lt / d)));
});
// c9 ---- eight, nine, ten: running
SH(C9, (lt, t, d) => { walkV('corrC_nv', lt, d, t, 1.25, 2.1, 3.0, 20); scr(t); SHK = 3; });
SH(NINE, (lt, t, d) => { walkV('corrD_nv', lt, d, t, 1.2, 1.6, 3.0, 20); scr(t); SHK = 3; });
SH(TEN2, (lt, t, d) => { walkV('corrD_nv', lt, d, t, 1.6, 2.6, 3.0, 18, 540, 936); scr(t); SHK = 4; });
SH(DOOR, (lt, t, d) => {   // the emergency exit, the push bar
  setBG('exit'); cam(540, lerp(1000, 1080, eio(lt / d)), punch(lt, d, 1.1, 1.3)); motes(t, 0.25);
  op('flash', 0.25 * pulse(t, BAR, 0.02, 0.25));
});
SH(DAY, (lt, t, d) => {   // daylight
  setBG('day'); op('dayv', 0.55 - 0.25 * eo(lt / 1.0)); KDRIM.setAttribute('filter', 'url(#rimDay)');
  kid(300, 1830, 0.95, { brow: 0.4, lean: -3, shiver: 0.4, m: 'mO' }, t); cam(lerp(560, 480, eio(lt / d)), 1100, lerp(1.0, 1.1, eio(lt / d))); motes(t, 0.35);
});
SH(MADE, (lt, t, d) => {   // you made it
  setBG('day'); op('dayv', 0.3); KDRIM.setAttribute('filter', 'url(#rimDay)');
  kidCam(...KCU, { brow: 0.5, lid: 0.35, m: 'mN', look: [0, -6], noBlink: true }, t, 0.15);
  cam(540, 720, lerp(1.0, 1.08, eio(lt / d))); motes(t, 0.3);
});
// c10 ---- the last frame
SH(C10, (lt, t, d) => {   // you look down at the bodycam
  setBG('day'); op('dayv', 0.3); KDRIM.setAttribute('filter', 'url(#rimDay)');
  kidCam(...KCU, { brow: 0.3, look: [0, 16], head: 3 }, t, 0.25); const k = eio((lt - 0.4) / (d - 0.4));
  cam(540, lerp(640, 960, k), lerp(1.08, 1.9, k));
});
const FX = 215, FY = 350, FS = 2.8;   // the face, close to the lens in the top-left corner
function lastFrame(t, faceO, zoom) {
  setBG('corrD_nv'); scr(t, { pause: true, ts: 91.0, noise: 0.12 });
  face('S9', FX, FY, FS, false, faceO, 16); pS9(0.4, {}); nv(); cam(...zoom);
}
SH(LAST, (lt, t, d) => lastFrame(t, 0.13, [540, 960, 1.0 + 0.04 * eo(lt / d)]));
SH(CORN, (lt, t, d) => { const k = eio(lt / (FACE - CORN)); lastFrame(t, lerp(0.13, 0.22, k), [lerp(540, 380, k), lerp(960, 640, k), lerp(1.04, 1.5, k)]); });
SH(FACE, (lt, t, d) => { const k = eio(lt / d); lastFrame(t, lerp(0.22, 1, eo(lt / 0.8)), [lerp(380, FX + 20, k), lerp(640, FY + 40, k), lerp(1.5, 2.1, k)]); });
SH(LENS, (lt, t, d) => { const k = eio(lt / d); lastFrame(t, 1, [lerp(FX + 20, FX + 10, k), lerp(FY + 40, FY + 10, k), lerp(2.1, 2.9, k)]); });
SH(STR, (lt, t, d) => { lastFrame(t, 1, [FX + 10, FY + 10, punch(lt, d, 3.4, 3.7)]); RED0 = 0.3; });
SH(HORR, (lt, t, d) => {   // you, in daylight, understanding
  setBG('day'); op('dayv', 0.25); KDRIM.setAttribute('filter', 'url(#rimDay)');
  kidCam(...KCU, { brow: 1, bu: 8, pup: 0.5, m: 'mO', noBlink: true, shiver: 1, look: [0, 4] }, t, 0.2);
  cam(540, lerp(600, 470, eio(lt / d)), lerp(1.15, 1.75, eio(lt / d)));
});
// c11 ---- the scream; the lights go out toward you
const LBN = Object.keys(GEO.light.back).map(Number).sort((a, b) => a - b);   // 1 = deepest ... 10 = nearest the door
SH(C11, (lt, t, d) => {
  setBG('back'); item('IT_lightsB', 0, 0, 1); item('IT_lightsD', 0, 0, 1); KDRIM.setAttribute('filter', 'url(#rimDay)');
  let out = 0;
  LBN.forEach((n, i) => { const tOff = SCRM + 0.1 + i * 0.21, fl = t > tOff - 0.25 && t < tOff ? (rnd(Math.floor(t * 30) + n) > 0.5 ? 1 : 0.2) : 1;
    const o = t >= tOff ? 0 : fl; op('LB' + n, 0.85 * o); op('LD' + n, t >= tOff ? 0.95 : 0); if (t >= tOff) out++; });
  op('IT_dark', 0.0); item('IT_dark', 0, 0, 1, 0, 0.35 * (out > 0) + 0.6 * out / LBN.length); SHK = out && out < LBN.length ? 3 : 0;   // every lamp that dies takes a clear bite out of the light
  op('dayv', 0.2); cam(540, lerp(980, 1010, eio(lt / d)), lerp(1.0, t > RUN ? 1.4 : 1.2, eio(lt / d)) + (t > RUN ? 0.25 * eio((t - RUN) / 1.4) : 0));
  if (t > JUMP - 0.22 && t < BLACK) { const k = clamp((t - JUMP + 0.22) / 0.34);   // it rushes the doorway, mouth open
    face('S9', 540 + noise1(t, 8) * 10, lerp(900, 760, eio(k)), lerp(0.5, 3.4, eio(k)), false, 1, noise1(t * 2, 3) * 6); pS9(t, { jaw: 1, armL: -40, armR: 40, shiver: 2 }); op('redwash', 0.5); }
  if (t >= BLACK) dark(1);
});
// c12 ---- end card over the last frame
SH(C12, (lt, t, d) => {
  lastFrame(t, 0.8, [FX + 60, FY + 120, 1.6]); dark(0.62); CAPY = 5000;
  const k = back((lt - 0.1) / 0.3); op('endq', clamp((lt - 0.1) / 0.06)); T('endq', 0, k, k);
  const k2 = back((t - CMT) / 0.3); op('endc', clamp((t - CMT) / 0.06)); T('endc', 0, k2, k2);
});
// t1 ---- the next one
SH(TZ0, (lt, t, d) => { reelFrame(t, TZL, TZ0); CAPY = 1760; if (t > TZL + 0.75) dark(clamp((t - TZL - 0.75) / 0.2)); });
