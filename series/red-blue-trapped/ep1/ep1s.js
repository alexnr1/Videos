const SHORT = true;
// ======================================================= Red & Blue: TRAPPED, Episode 1 (16:9)
const SCRIPT = [
['c1','blue','angry'],['c2','red','strain'],['c3','nar'],
['a1','nar'],['a2','red','fear'],['a3','blue','sleep'],['a4','red','shock'],['a5','blue','fear'],['a6','red','angry'],
['a7','host'],['a8','blue','o'],['a9','host'],['a10','red','frown'],['a11','host'],['a12','nar'],
['f1','blue','shock'],['f2','host'],['f3','red','shock'],['f4','host'],['f5','blue','focus'],['f6','red','sly'],['f7','blue','squint'],
['f8','nar'],['f9','red','grin'],['f10','blue','shock'],['f11','blue','strain'],['f12','red','strain'],['f13','red','shock'],
['f14','blue','strain'],['f15','red','frown'],['f16','blue','laugh'],['f17','host'],['f18','blue','frown'],['f19','host'],
['e1','nar'],['e2','nar'],
['d1','host'],['d2','red','frown'],['d3','blue','fear'],['d4','red','fear'],['d5','blue','angry'],['d6','host'],['d7','nar'],
];
const TEXT = {
c1:"Red! Don't let go!", c2:"I'm not letting go! My hand is just... very sweaty!",
c3:"Five minutes ago, Red and Blue were asleep in their own beds. So how did they end up hanging over lava? Let's go back.",
a1:"It started in a room with no windows.", a2:"Blue. Blue! Wake up!", a3:"Five more minutes...", a4:"Blue, this is not your house!",
a5:"Okay. Okay. Don't panic. Where's the door?", a6:"There's no handle! Who makes a door with no handle?!",
a7:"Good morning, contestants. Welcome to The Tower.", a8:"Contestants?", a9:"Ten floors. Ten challenges. Reach the roof... and you go home.",
a10:"And if we don't?", a11:"Let's not talk about that. Floor one begins... now.", a12:"Behind the door was a room that was very, very hot.",
f1:"The floor is lava. Like... actual lava.", f2:"Only the safe tiles will hold you. The safe tiles light up once.",
f3:"Wait, wait, wait! Play it again!", f4:"No.", f5:"It's fine. I memorized it. Left. Middle. Middle. Right. Left.",
f6:"Are you sure?", f7:"Ninety... percent sure.", f8:"Blue was right about the first three tiles.", f9:"This one looks safe!",
f10:"Red, NO!", f11:"Red! Don't let go!", f12:"I'm not letting go! My hand is just... very sweaty!", f13:"My crown! Noooo!",
f14:"Forget the crown! Pull!", f15:"That crown was my whole personality.", f16:"You'll survive. Come on. Two more tiles.",
f17:"Floor one, complete. Well done. Most contestants don't make it this far.", f18:"Most contestants? How many were there?", f19:"Going up.",
e1:"They thought floor two would be easier.", e2:"They were wrong.",
d1:"Floor two. Two doors. One of them leads up. The other one... does not.", d2:"Okay. What's behind door A?",
d3:"Something that growls. What's behind door B?", d4:"Something that... ticks? That's worse, right? Ticking is worse.",
d5:"Growling is worse! Growling has teeth!", d6:"You have ten seconds.",
d7:"Red and Blue can't agree. So this time... you decide. Door A, or door B? Tell us in the comments, and find out in episode two.",
};
const VOFILE = { c1: 'f11', c2: 'f12' };
const GAP = 0.34;
const PRE = { c1: 0.7, a1: 3.6, f1: 1.3, e1: 0.2, d1: 0.9 };
const BEAT = { c2: 0.3, c3: 1.1, a1: 0.5, a2: 0.2, a4: 0.2, a5: 1.7, a6: 0.5, a7: 0.2, a10: 0.3, a11: 1.5, a12: 0.6,
  f2: 2.6, f3: 0.2, f4: 0.8, f7: 0.3, f8: 2.2, f9: 0.1, f10: 1.5, f12: 0.1, f13: 1.1, f14: 1.7, f15: 0.3, f16: 2.7, f17: 0.2, f19: 1.5,
  e1: 0.9, e2: 1.1, d2: 1.5, d3: 1.6, d4: 0.3, d6: 1.3 };
const TL = {}, TLX = [];
(() => { let t = 0;
  for (const [id, spk, face] of SCRIPT) {
    t += PRE[id] || 0; const f = VOFILE[id] || id, dur = VOD[f][0];
    TL[id] = { id, spk, face, t0: t, dur, end: t + dur, env: VOD[f][1] };
    TLX.push({ id, file: f, t0: +t.toFixed(3) });
    t += dur + GAP + (BEAT[id] || 0);
  }
  END = t + 5.2; FREEZE = 9999; })();
const T = id => TL[id].t0, E = id => TL[id].end;
const LINES = SCRIPT.map(s => TL[s[0]]);
window.__timeline = TLX;

function lineAt(t) { for (const L of LINES) if (t >= L.t0 && t < L.end + 0.12) return L; return null; }
function ampOf(L, t) { const i = Math.floor((t - L.t0) * 30); if (i < 0 || i >= L.env.length) return 0; return (+L.env[i]) / 9; }
function talkOf(who, t) { const L = lineAt(t); if (!L || L.spk !== who) return null; return { L, a: ampOf(L, t), k: envw(t, L.t0, L.end, 0.25) }; }

// ---------------------------------------------------------------- scene timing
const S_TITLE = E('c3') + 0.5, S_WHITE = T('a1') - 0.35, S_LAVA = T('a12') + 1.8, S_ELEV = E('f19') + 1.45,
  S_DOORS = T('d1') - 0.7, S_ENDC = E('d7') + 0.35;
const RW0 = E('c3') - 1.5;                         // rewind starts on "Let's go back"
function sceneAt(t) {
  if (t < S_TITLE) return 'cold'; if (t < S_WHITE) return 'title'; if (t < S_LAVA) return 'white';
  if (t < S_ELEV) return 'lava'; if (t < S_DOORS) return 'elev'; if (t < S_ENDC) return 'doors'; return 'end';
}

// ---------------------------------------------------------------- pose helpers
function st(x, f, o = {}, t = 0) {
  const p = standPose(x, f, o); const br = Math.sin(t * 2.1 + x) * 1.3; p.y += br; p._g = 1;
  p.hands = p.hands.map((h, i) => [h[0] + Math.sin(t * 1.7 + i + x) * 1.2, h[1] + br]); return p;
}
function walk(x0, x1, t0, t, o = {}, speed = 250) {
  const d = Math.abs(x1 - x0), f = Math.sign(x1 - x0) || 1, dd = clamp((t - t0) * speed, 0, d);
  return gaitPose(x0, dd, f, Object.assign({ S: 24 }, o));
}
const walkEnd = (x0, x1, t0, speed = 250) => t0 + Math.abs(x1 - x0) / speed;
function hop(a, b, t0, t, f = 1, H = 58, dur = 0.46) {     // a, b = [x, groundDy]
  const k = clamp((t - t0) / dur), x = lerp(a[0], b[0], sm(k)), dy = lerp(a[1], b[1], k) - H * Math.sin(PI * k);
  const p = standPose(x, f, { crouch: 16 * bump(k, 0, 0.02, 0.25) + 18 * bump(k, 0.8, 1, 1.01) });
  const tuck = 26 * Math.sin(PI * k); p.feet = p.feet.map((q, i) => [q[0] - f * (6 - i * 10) * Math.sin(PI * k), q[1] - tuck]);
  p.hands = [Hrel(p, -14, 40 - 50 * Math.sin(PI * k)), Hrel(p, 18, 34 - 56 * Math.sin(PI * k))];
  return shiftPose(p, 0, dy);
}
function onTile(x, dy, f, o, t) { return shiftPose(st(x, f, o, t), 0, dy); }
function seq(t, list) {            // list of [startTime, fn(t)]; picks the last started, blends 0.3s
  let i = 0; for (let k = 0; k < list.length; k++) if (t >= list[k][0]) i = k;
  let p = list[i][1](t);
  if (i > 0 && t < list[i][0] + (list[i][2] ?? 0.3)) { const q = list[i - 1][1](list[i][0]); if (!q.hidden && !p.hidden) p = blendPose(q, p, sm((t - list[i][0]) / (list[i][2] ?? 0.3))); }
  return p;
}

// ---------------------------------------------------------------- lava floor layout + key moments
const ROWX = [330, 460, 590, 720, 850], LANE = { L: -22, M: 0, R: 22 }, LAVA_Y = G + 280;
const HB = [0, 1, 2].map(i => T('f8') + 0.35 + i * 0.85);              // Blue's three hops
const JR = T('f10') - 0.12, CRK = JR + 0.46, CRUMB = JR + 0.95, CATCH = CRUMB + 0.36;   // Red's bad jump
const CF = T('f13') - 0.3;                                              // crown falls
const PULL = E('f14') + 0.15;
const Q0 = E('f16') + 0.15;                                             // the last two tiles
const SCR_LAVA = [1240, 118], DOOR_LAVA = 1240;
const tileGone = (r, l, t) => r === 3 && l === 'M' && t > CRUMB;

function hangRed(t) {           // Red hanging under the tile gap, held by Blue
  const sw = Math.sin(t * 2.3) * 7, hx = 656, hy = G - 10;
  const p = { x: hx + sw * 0.6, y: hy + 136, lean: -sw * 0.004, f: 1, face: 'strain', look: 0, headTilt: -0.15 };
  const kick = Math.sin(t * 6.5);
  p.feet = [[p.x - 10 + kick * 9, p.y + 86], [p.x + 12 - kick * 9, p.y + 84]];
  p.hands = [[hx, hy], [p.x + 62 + Math.sin(t * 5) * 8, p.y - 70 + Math.cos(t * 4) * 14]]; return p;
}
function grabBlue(t, k = 1) {   // Blue kneeling on row 3, reaching down
  const x = 600, p = { x, y: G - 46, lean: 0.9 * k, f: 1, face: 'strain', look: 1, headTilt: 0 };
  p.feet = [[x - 40, G], [x - 22, G]];
  p.hands = [[656, G - 10], [640 - 10 * Math.sin(t * 3), G - 24]]; return p;
}

function lavaPoses(t) {
  let red, blue;
  const eB = walkEnd(-80, 170, S_LAVA, 210), eR = walkEnd(-190, 70, S_LAVA, 230);
  blue = seq(t, [
    [0, t => walk(-80, 170, S_LAVA, t, {}, 210)],
    [eB, t => st(170, 1, { face: 'shock' }, t)],
    [HB[0], t => hop([170, 0], [ROWX[0], LANE.L], HB[0], t)],
    [HB[0] + 0.46, t => onTile(ROWX[0], LANE.L, 1, { crouch: 4 }, t), 0.08],
    [HB[1], t => hop([ROWX[0], LANE.L], [ROWX[1], 0], HB[1], t)],
    [HB[1] + 0.46, t => onTile(ROWX[1], 0, 1, {}, t), 0.08],
    [HB[2], t => hop([ROWX[1], 0], [610, 0], HB[2], t)],
    [HB[2] + 0.46, t => onTile(610, 0, -1, { face: 'happy' }, t), 0.08],
    [T('f9') + 0.2, t => onTile(610, 0, 1, { face: 'o' }, t), 0.15],
    [CRUMB - 0.08, t => grabBlue(t, sm((t - CRUMB + 0.08) / 0.3)), 0.25],
    [PULL, t => { const k = sm((t - PULL) / 1.0); const p = grabBlue(t, 1 - k); p.x = lerp(600, 560, k); p.y = lerp(G - 46, G - 82, k);
      p.feet = [[p.x - 40 + 20 * k, G], [p.x - 18 + 12 * k, G]]; p.hands = [L2([656, G - 10], [p.x + 30, G - 30], k), L2([640, G - 24], [p.x + 26, G - 36], k)]; p.face = 'strain'; return p; }, 0.01],
    [PULL + 1.1, t => onTile(552, 0, 1, { face: 'happy' }, t), 0.2],
    [Q0, t => hop([552, 0], [ROWX[3], LANE.R], Q0, t)],
    [Q0 + 0.46, t => onTile(ROWX[3], LANE.R, 1, {}, t), 0.08],
    [Q0 + 0.8, t => hop([ROWX[3], LANE.R], [ROWX[4], LANE.L], Q0 + 0.8, t)],
    [Q0 + 1.26, t => onTile(ROWX[4], LANE.L, 1, {}, t), 0.08],
    [Q0 + 1.6, t => hop([ROWX[4], LANE.L], [1060, 0], Q0 + 1.6, t)],
    [Q0 + 2.06, t => st(1060, -1, { face: 'happy' }, t), 0.08],
    [T('f19') - 0.1, t => st(1060, 1, { face: 'neutral' }, t), 0.2],
    [E('f19') + 0.25, t => walk(1060, 1250, E('f19') + 0.25, t, {}, 200)],
  ]);
  const rh = [HB[1] + 0.2, HB[2] + 0.2, HB[2] + 1.0];
  red = seq(t, [
    [0, t => walk(-190, 70, S_LAVA, t, {}, 230)],
    [eR, t => st(70, 1, { face: 'fear' }, t)],
    [rh[0], t => hop([70, 0], [ROWX[0], LANE.L], rh[0], t)],
    [rh[0] + 0.46, t => onTile(ROWX[0], LANE.L, 1, {}, t), 0.08],
    [rh[1], t => hop([ROWX[0], LANE.L], [ROWX[1], 0], rh[1], t)],
    [rh[1] + 0.46, t => onTile(ROWX[1], 0, 1, {}, t), 0.08],
    [rh[2], t => hop([ROWX[1], 0], [560, 0], rh[2], t)],
    [rh[2] + 0.46, t => onTile(560, 0, 1, { face: 'happy' }, t), 0.08],
    [T('f9'), t => { const p = onTile(560, 0, 1, { face: 'grin' }, t); p.hands[1] = Hrel(p, 60, -6); return p; }, 0.2],
    [JR, t => hop([560, 0], [720, 0], JR, t, 1, 96, 0.46)],
    [JR + 0.46, t => { const w = Math.sin((t - CRK) * 40) * 2.5 * (t > CRK ? 1 : 0); const p = onTile(720 + w, 0, 1, { face: t > CRK ? 'shock' : 'proud', crouch: 6 }, t); p._g = 0; return p; }, 0.06],
    [CRUMB, t => { const k = clamp((t - CRUMB) / 0.36); const p = standPose(lerp(720, 662, k), 1, { face: 'shock' });
      p.hands = [Hrel(p, -10, -40), Hrel(p, 16, -46)]; p.feet = p.feet.map((q, i) => [q[0] + (i ? 14 : -10) * k, q[1] - 30 * k]); return shiftPose(p, 0, 140 * k * k); }, 0.01],
    [CATCH, t => hangRed(t), 0.12],
    [PULL, t => { const k = sm((t - PULL) / 1.0); const h = hangRed(t); const s = standPose(600, 1, { face: 'strain' }); s.y -= 10;
      const p = blendPose(h, s, k); p.face = 'strain'; return p; }, 0.01],
    [PULL + 1.1, t => { const p = sitPose(598, 1, { face: 'frown' }); p.y += Math.sin(t * 2) * 0.8; return p; }, 0.35],
    [Q0 + 0.35, t => st(598, 1, {}, t), 0.3],
    [Q0 + 0.75, t => hop([598, 0], [ROWX[3], LANE.R], Q0 + 0.75, t)],
    [Q0 + 1.21, t => onTile(ROWX[3], LANE.R, 1, {}, t), 0.08],
    [Q0 + 1.55, t => hop([ROWX[3], LANE.R], [ROWX[4], LANE.L], Q0 + 1.55, t)],
    [Q0 + 2.01, t => onTile(ROWX[4], LANE.L, 1, {}, t), 0.08],
    [Q0 + 2.3, t => hop([ROWX[4], LANE.L], [975, 0], Q0 + 2.3, t)],
    [Q0 + 2.76, t => st(975, 1, { face: 'happy' }, t), 0.08],
    [E('f19') + 0.1, t => walk(975, 1215, E('f19') + 0.1, t, {}, 200)],
  ]);
  red.crown = t < CF; return { red, blue };
}

// ---------------------------------------------------------------- white room
const SCR_WHITE = [480, 140], DOOR_W = [870, 980], DOOR_OPEN = E('a11') + 0.35;
function whitePoses(t) {
  const lieR = t => { const p = lyingPose(480, { breath: Math.sin(t * 1.5) * 0.02 }); return p; };
  const lieB = t => { const p = lyingPose(720, { breath: Math.sin(t * 1.4 + 1) * 0.02 }); return p; };
  const wR = E('a5') + 0.2, eR = walkEnd(430, 838, wR, 270);
  const red = seq(t, [
    [0, lieR],
    [T('a2') - 0.5, t => { const p = sitPose(410, 1, { face: 'fear' }); p.hands = [Hrel(p, 20, 30), Hrel(p, 40, 26)]; return p; }, 0.5],
    [T('a4') - 0.45, t => st(430, 1, { face: 'shock' }, t), 0.45],
    [wR, t => walk(430, 838, wR, t, { face: 'focus' }, 270)],
    [eR, t => { const p = st(838, 1, { face: 'angry', lean: 0.12 }, t); const pu = Math.sin(t * 9) * 4;
      p.hands = [[878 + pu, G - 128], [880 - pu, G - 104]]; return p; }, 0.15],
    [T('a7') - 0.25, t => st(830, -1, { face: 'o', headTilt: -0.2 }, t), 0.25],
    [T('a10'), t => st(830, -1, { face: 'frown' }, t), 0.2],
    [DOOR_OPEN + 0.3, t => st(800, 1, { face: 'shock' }, t), 0.3],
    [T('a12') + 0.2, t => walk(800, 1060, T('a12') + 0.2, t, {}, 230)],
  ]);
  const blue = seq(t, [
    [0, lieB],
    [T('a5') - 0.4, t => sitPose(660, -1, { face: 'fear' }), 0.45],
    [T('a5') + 0.35, t => { const p = st(650, -1, { face: 'fear' }, t); if (t > T('a5') + 1.2 && t < E('a5') - 0.3) p.f = 1; return p; }, 0.35],
    [wR + 0.3, t => st(650, 1, { face: 'o' }, t), 0.3],
    [T('a7') - 0.15, t => st(650, -1, { face: 'o', headTilt: -0.2 }, t), 0.25],
    [DOOR_OPEN + 0.4, t => st(650, 1, { face: 'shock' }, t), 0.3],
    [T('a12'), t => walk(650, 1010, T('a12'), t, {}, 230)],
  ]);
  red.crown = true; return { red, blue };
}

// ---------------------------------------------------------------- elevator + two doors
function elevPoses(t) {
  const up = t > T('e2');
  const red = st(410, 1, { face: up ? 'fear' : 'neutral', headTilt: -0.12 }, t), blue = st(560, -1, { face: up ? 'fear' : 'neutral', headTilt: -0.12 }, t);
  if (t < E('e1') - 0.4) { red.face = 'whistle'; }
  return { red, blue };
}
const DOOR_A = 300, DOOR_B = 660, SCR_DOORS = [480, 108];
const GROWL = E('d2') + 0.15, TICK = E('d3') + 0.15, CD0 = E('d6') + 0.15;
function doorsPoses(t) {
  const s = S_DOORS;
  const red = seq(t, [
    [0, t => walk(100, 420, s, t, {}, 240)],
    [walkEnd(100, 420, s, 240), t => st(420, -1, { face: 'neutral', headTilt: -0.1 }, t)],
    [T('d2'), t => walk(420, 385, T('d2'), t, { face: 'frown' }, 60)],
    [GROWL, t => { const k = clamp((t - GROWL) / 0.4); const p = st(lerp(385, 440, sm(k)), -1, { face: 'fear', lean: 0.25 * bump(k, 0, 0.3, 1) }, t);
      return shiftPose(p, 0, -40 * Math.sin(PI * k)); }, 0.05],
    [GROWL + 0.4, t => st(440, -1, { face: 'fear' }, t), 0.1],
    [TICK + 0.4, t => st(440, 1, { face: 'fear' }, t), 0.2],
    [T('d5'), t => st(445, 1, { face: 'frown', lean: -0.08 }, t), 0.2],
    [T('d7'), t => st(440, 1, { face: 'fear' }, t), 0.3],
  ]);
  const blue = seq(t, [
    [0, t => walk(180, 525, s, t, {}, 240)],
    [walkEnd(180, 525, s, 240), t => st(525, 1, { face: 'neutral', headTilt: -0.1 }, t)],
    [GROWL, t => st(525, -1, { face: 'fear' }, t), 0.15],
    [TICK, t => st(530, 1, { face: 'fear', lean: -0.1 }, t), 0.2],
    [T('d4'), t => st(525, -1, { face: 'fear' }, t), 0.2],
    [T('d5'), t => st(505, -1, { face: 'angry', lean: -0.15 }, t), 0.2],
    [T('d7'), t => st(520, -1, { face: 'fear' }, t), 0.3],
  ]);
  return { red, blue };
}

// ---------------------------------------------------------------- talk: face, lip sync, gestures
const FACEMAP = { angry: 'angry', sleep: 'sleep' };
function applyTalk(p, who, t, i) {
  if (!p || p.hidden) return p;
  const tk = talkOf(who, t); if (!tk) return p;
  if (tk.L.face) p.face = tk.L.face;
  p.talk = tk.a; p.headTilt = (p.headTilt || 0) + Math.sin(t * 8.5) * 0.045 * tk.a * tk.k;
  if (p._g) { const g = tk.k * (0.5 + 0.5 * Math.min(1, tk.a * 1.6)), ph = Math.sin(t * 3.1 + i);
    p.hands[1] = L2(p.hands[1], Hrel(p, 30 + 6 * ph, 26 - 12 * tk.a), g * 0.85);
    if (i % 3 === 0) p.hands[0] = L2(p.hands[0], Hrel(p, 18, 34 - 8 * ph), g * 0.6); }
  return p;
}

// ---------------------------------------------------------------- camera
const WIDE = { white: [600, 300, 0.86], lava: [600, 420, 0.7], elev: [485, 300, 1.12], doors: [480, 290, 0.92] };
const SHOTS = [];                    // [time, spec]
function shot(at, spec) { SHOTS.push([at, spec]); }
// default: each line cuts to its speaker
for (const L of LINES) shot(L.t0 - 0.05, L.spk === 'nar' ? 'wide' : L.spk === 'host' ? 'screen' : L.spk);
// overrides (pushed later, same time wins because we keep the last match)
shot(0, [636, G + 20, 1.3]); shot(T('c2') - 0.05, 'red'); shot(T('c3') - 0.05, [640, G + 70, 1.15]);
shot(T('a1') - 0.4, [600, 330, 1.05]); shot(T('a3') - 0.05, 'blue'); shot(T('a4') - 0.05, 'two'); shot(E('a5') + 0.3, 'wide');
shot(T('a7') - 0.6, [600, 230, 0.95]); shot(T('a7') + 0.9, 'screen'); shot(T('a9') - 0.05, [600, 250, 0.9]); shot(T('a11') - 0.05, 'screen');
shot(DOOR_OPEN - 0.1, [800, 330, 1.15]); shot(T('a12') - 0.05, 'wide');
shot(S_LAVA, [520, 420, 0.72]); shot(T('f1') - 0.05, 'blue'); shot(T('f3') - 0.05, 'red'); shot(T('f4') - 0.05, [SCR_LAVA[0] - 60, 210, 0.95]);
shot(T('f5') - 0.05, 'blue'); shot(T('f6') - 0.05, 'two'); shot(T('f7') - 0.05, 'blue'); shot(T('f8') - 0.05, [440, 400, 0.85]);
shot(T('f9') - 0.05, 'red'); shot(JR + 0.1, [640, 420, 1.0]); shot(CRUMB + 0.1, [650, G + 30, 1.25]); shot(T('f11') - 0.05, [636, G + 20, 1.3]);
shot(T('f12') - 0.05, 'red'); shot(T('f13') - 0.05, 'red'); shot(CF + 0.5, [672, LAVA_Y - 90, 1.45]); shot(T('f14') - 0.05, 'blue');
shot(PULL + 0.05, [620, G - 20, 1.1]); shot(T('f15') - 0.05, [655, G - 92, 1.45]); shot(T('f16') - 0.05, 'two'); shot(Q0 + 0.1, [820, 400, 0.85]);
shot(T('f17') - 0.05, [1150, 250, 1.0]); shot(T('f17') + 2.6, 'screen'); shot(T('f18') - 0.05, 'blue'); shot(T('f19') - 0.05, [1130, 320, 1.0]);
shot(S_ELEV, 'wide'); shot(T('e2') - 0.05, [485, 250, 1.45]);
shot(S_DOORS, 'wide'); shot(T('d1') + 3.6, 'screen'); shot(GROWL - 0.05, [DOOR_A + 40, 300, 1.35]); shot(TICK - 0.05, [DOOR_B - 20, 300, 1.35]);
shot(T('d4') - 0.05, 'two'); shot(T('d6') - 0.05, 'screen'); shot(CD0 + 0.6, 'wide'); shot(T('d7') + 3.2, [480, 270, 1.05]);
SHOTS.sort((a, b) => a[0] - b[0]);
function shotAt(t) { let s = SHOTS[0]; for (const x of SHOTS) if (t >= x[0]) s = x; return s; }
function camFor2(t, t0, P) { const a = (P.red._head || [P.red.x, P.red.y - 100]), b = (P.blue._head || [P.blue.x, P.blue.y - 100]), dx = Math.abs(a[0] - b[0]);
  return [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 110, clamp(700 / (dx + 330), 0.95, 1.6) * (1 + 0.035 * clamp((t - t0) / 6))]; }
function camFor(t, scene, P) {
  const [t0, spec] = shotAt(t); let c;
  const scr = scene === 'white' ? SCR_WHITE : scene === 'lava' || scene === 'cold' ? SCR_LAVA : SCR_DOORS;
  const head = p => p._head || [p.x, p.y - 100];
  if (SHORT && Array.isArray(spec) && spec[2] < 1.05 && (scene === 'lava' || scene === 'cold')) return camFor2(t, t0, P);
  if (Array.isArray(spec)) c = spec.slice();
  else if (spec === 'wide') c = (WIDE[scene === 'cold' ? 'lava' : scene] || [480, 270, 1]).slice();
  else if (spec === 'screen') c = scene === 'elev' ? WIDE.elev.slice() : [scr[0], scr[1] + 55, 1.45];
  else if (spec === 'two') { const a = head(P.red), b = head(P.blue), dx = Math.abs(a[0] - b[0]);
    c = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 70, clamp(860 / (dx + 430), 0.9, 1.55)]; }
  else { const p = P[spec]; if (!p || p.hidden) c = WIDE[scene].slice(); else { const h = head(p); c = [h[0] + p.f * (SHORT ? 40 : 80), h[1] + (SHORT ? 105 : 72), 1.75]; } }
  c[2] *= 1 + 0.035 * clamp((t - t0) / 6);
  return c;
}

// ---------------------------------------------------------------- shared drawing
function screenBox(cx, cy, w, h, t, on, mode) {
  ctx.save(); ctx.translate(cx, cy);
  ctx.fillStyle = '#4a4f5c'; roundRect(-w / 2 - 10, -h / 2 - 10, w + 20, h + 20, 10); ctx.fill();
  ctx.fillStyle = '#0c0d14'; roundRect(-w / 2, -h / 2, w, h, 5); ctx.fill();
  if (on > 0) {
    ctx.save(); ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w, h); ctx.clip();
    const k = clamp(on); ctx.scale(1, k < 1 ? Math.max(0.02, k) : 1);
    const g = ctx.createLinearGradient(0, -h / 2, 0, h / 2); g.addColorStop(0, '#1b2a55'); g.addColorStop(1, '#0d1430');
    ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h);
    if (mode && mode.count !== undefined) {
      ctx.fillStyle = mode.count <= 3 ? '#ff5a4f' : '#ffcf33'; ctx.font = `900 ${h * 0.62}px "Trebuchet MS", Verdana, sans-serif`;
      ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(String(mode.count), 0, 4);
    } else {
      const tk = talkOf('host', t), a = tk ? tk.a : 0, s = h / 170;
      const fx = mode && mode.tower ? -w * 0.22 : 0;
      ctx.save(); ctx.translate(fx, 0); ctx.scale(s, s);
      const happy = mode && mode.chuckle;
      ctx.strokeStyle = '#e8f0ff'; ctx.fillStyle = '#e8f0ff'; ctx.lineWidth = 7; ctx.lineCap = 'round';
      const bl = (t * 1000 % 4300) < 130;
      for (const ex of [-38, 38]) { ctx.beginPath(); if (happy) ctx.arc(ex, -18, 14, PI * 1.1, PI * 1.9); else if (bl) { ctx.moveTo(ex - 12, -20); ctx.lineTo(ex + 12, -20); } else ctx.ellipse(ex, -20, 9, 13, 0, 0, 2 * PI); happy || bl ? ctx.stroke() : ctx.fill(); }
      ctx.beginPath(); if (a > 0.08) ctx.ellipse(0, 30, 30, 4 + 20 * a, 0, 0, 2 * PI), ctx.fill(); else { ctx.moveTo(-34, 24); ctx.quadraticCurveTo(0, 46, 34, 24); ctx.stroke(); }
      ctx.restore();
      if (mode && mode.tower) {           // ten floors
        const tx = w * 0.24, fh = h * 0.07; ctx.fillStyle = '#e8f0ff';
        for (let i = 0; i < 10; i++) { const lit = (t - mode.tower) * 6 > i; ctx.globalAlpha = lit ? 1 : 0.2; ctx.fillRect(tx - 26, h * 0.36 - i * fh, 52, fh - 3); }
        ctx.globalAlpha = 1; ctx.fillStyle = '#ffcf33'; ctx.beginPath(); ctx.moveTo(tx, h * 0.36 - 10 * fh - 22); ctx.lineTo(tx + 20, h * 0.36 - 10 * fh - 14); ctx.lineTo(tx, h * 0.36 - 10 * fh - 6); ctx.fill();
        ctx.strokeStyle = '#ffcf33'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(tx, h * 0.36 - 10 * fh); ctx.lineTo(tx, h * 0.36 - 10 * fh - 22); ctx.stroke();
      }
    }
    ctx.fillStyle = 'rgba(255,255,255,.05)'; for (let y = -h / 2; y < h / 2; y += 4) ctx.fillRect(-w / 2, y, w, 1.5);
    ctx.restore();
    ctx.fillStyle = 'rgba(120,170,255,.08)'; roundRect(-w / 2 - 30, -h / 2 - 30, w + 60, h + 60, 30); ctx.fill();
  } else { ctx.fillStyle = 'rgba(255,255,255,.07)'; ctx.beginPath(); ctx.moveTo(-w / 2 + 20, -h / 2); ctx.lineTo(-w / 2 + 80, -h / 2); ctx.lineTo(-w / 2 + 20, h / 2); ctx.lineTo(-w / 2 - 0, h / 2); ctx.fill(); }
  ctx.restore();
}
function fig(p, who, t) {
  if (!p || p.hidden) return; solve(p);
  drawFigure(p, who === 'red' ? RED_C : BLUE_C, who === 'red' ? RED_D : BLUE_D, t);
  if (who === 'red' && p.crown) { const c = crownOnHead(p); drawCrown(c.pos[0], c.pos[1], 0.52, c.a); }
}
function shadow(x, y, w, a = 0.18) { ctx.fillStyle = `rgba(0,0,0,${a})`; ctx.beginPath(); ctx.ellipse(x, y, w, 6, 0, 0, 2 * PI); ctx.fill(); }

// ---------------------------------------------------------------- backgrounds
function drawWhite(t) {
  let g = ctx.createLinearGradient(0, -200, 0, G); g.addColorStop(0, '#d9dee6'); g.addColorStop(1, '#f1f3f6');
  ctx.fillStyle = g; ctx.fillRect(-900, -600, 2900, G + 600);
  ctx.strokeStyle = 'rgba(150,160,175,.25)'; ctx.lineWidth = 2;
  for (let x = -840; x < 2000; x += 120) { ctx.beginPath(); ctx.moveTo(x, -600); ctx.lineTo(x, G); ctx.stroke(); }
  for (const x of [200, 600, 1000]) { ctx.fillStyle = 'rgba(255,255,255,.9)'; roundRect(x - 90, -10, 180, 14, 6); ctx.fill(); }
  g = ctx.createLinearGradient(0, G, 0, G + 300); g.addColorStop(0, '#e6e9ee'); g.addColorStop(1, '#cfd4dc');
  ctx.fillStyle = g; ctx.fillRect(-900, G, 2900, 700);
  ctx.strokeStyle = 'rgba(140,150,165,.3)'; ctx.lineWidth = 2;
  for (let x = -900; x < 2000; x += 90) { ctx.beginPath(); ctx.moveTo(x, G); ctx.lineTo(480 + (x - 480) * 2.2, G + 400); ctx.stroke(); }
  ctx.fillStyle = '#b9c0cb'; ctx.fillRect(-900, G - 8, 2900, 8);
  // the door with no handle
  const [x0, x1] = DOOR_W, up = sm(seg(t, DOOR_OPEN, DOOR_OPEN + 1.1, x => x)) * 236;
  ctx.fillStyle = '#c3cad4'; ctx.fillRect(x0 - 12, G - 246, x1 - x0 + 24, 246);
  if (up > 0) { const hg = ctx.createLinearGradient(0, G - 234, 0, G); hg.addColorStop(0, '#ff7a1a'); hg.addColorStop(1, '#ffd24a');
    ctx.fillStyle = hg; ctx.fillRect(x0, G - 234, x1 - x0, 234);
    ctx.fillStyle = `rgba(255,150,40,${0.25 * clamp(up / 120)})`; ctx.beginPath(); ctx.ellipse((x0 + x1) / 2, G, 260, 50, 0, 0, 2 * PI); ctx.fill(); }
  ctx.save(); ctx.beginPath(); ctx.rect(x0, G - 236, x1 - x0, 236); ctx.clip();
  ctx.fillStyle = '#e4e8ee'; ctx.fillRect(x0, G - 234 - up, x1 - x0, 234); ctx.strokeStyle = '#c3cad4'; ctx.lineWidth = 3; ctx.strokeRect(x0 + 12, G - 222 - up, x1 - x0 - 24, 210);
  ctx.restore();
  const on = seg(t, T('a7') - 0.45, T('a7') - 0.15, x => x);
  screenBox(SCR_WHITE[0], SCR_WHITE[1], 300, 170, t, on, t > T('a9') + 0.2 && t < E('a9') + 0.2 ? { tower: T('a9') + 0.2 } : t > T('a11') && t < T('a11') + 1.2 ? { chuckle: 1 } : null);
}
function lavaSurface(t) {
  const g = ctx.createLinearGradient(0, LAVA_Y - 20, 0, LAVA_Y + 320); g.addColorStop(0, '#ffd23f'); g.addColorStop(0.25, '#ff7b1c'); g.addColorStop(1, '#a8240c');
  ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-900, LAVA_Y + 700);
  for (let x = -900; x <= 2200; x += 30) ctx.lineTo(x, LAVA_Y + 6 * Math.sin(x * 0.02 + t * 1.6) + 4 * Math.sin(x * 0.051 - t * 2.3));
  ctx.lineTo(2200, LAVA_Y + 700); ctx.fill();
  for (let i = 0; i < 26; i++) { const ph = (t * 0.5 + hash(i)) % 1, x = -400 + hash(i + 7) * 2200, y = LAVA_Y + 20 + hash(i + 3) * 140;
    ctx.fillStyle = `rgba(255,230,120,${0.7 * Math.sin(PI * ph)})`; ctx.beginPath(); ctx.arc(x, y, 3 + 9 * ph, 0, 2 * PI); ctx.fill(); }
}
function tile(x, dy, t, gone, crack) {
  x += dy < 0 ? 14 : dy > 0 ? -14 : 0; const y = G + dy, sh = dy < 0 ? 0.82 : dy > 0 ? 1.08 : 1;
  ctx.fillStyle = `rgb(${70 * sh},${52 * sh},${50 * sh})`; ctx.fillRect(x - 12, y + 14, 24, LAVA_Y - y);
  if (gone) return;
  ctx.fillStyle = `rgb(${128 * sh | 0},${112 * sh | 0},${104 * sh | 0})`; roundRect(x - 46, y + 4, 92, 16, 3); ctx.fill();
  ctx.fillStyle = `rgb(${176 * sh | 0},${160 * sh | 0},${150 * sh | 0})`; roundRect(x - 46, y - 4, 92, 10, 4); ctx.fill();
  ctx.fillStyle = 'rgba(255,140,50,.18)'; ctx.fillRect(x - 46, y + 14, 92, 6);
  if (crack > 0) { ctx.strokeStyle = INK; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(x - 30, y - 2); ctx.lineTo(x - 10 * crack, y + 6); ctx.lineTo(x + 6, y - 1); ctx.lineTo(x + 30 * crack, y + 12); ctx.stroke(); }
}
function drawLava(t, front) {
  if (!front) {
    let g = ctx.createLinearGradient(0, -300, 0, LAVA_Y); g.addColorStop(0, '#2a1418'); g.addColorStop(1, '#6e2412');
    ctx.fillStyle = g; ctx.fillRect(-900, -700, 3200, LAVA_Y + 700);
    ctx.strokeStyle = 'rgba(0,0,0,.18)'; ctx.lineWidth = 3;
    for (let y = -680, r = 0; y < LAVA_Y; y += 46, r++) { ctx.beginPath(); ctx.moveTo(-900, y); ctx.lineTo(2300, y); ctx.stroke();
      for (let x = -900 + (r % 2) * 50; x < 2300; x += 100) { ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + 46); ctx.stroke(); } }
    g = ctx.createLinearGradient(0, LAVA_Y - 360, 0, LAVA_Y); g.addColorStop(0, 'rgba(255,120,30,0)'); g.addColorStop(1, 'rgba(255,120,30,.45)');
    ctx.fillStyle = g; ctx.fillRect(-900, LAVA_Y - 360, 3200, 360);
    // exit wall: screen + elevator
    const dx = DOOR_LAVA, op = sm(seg(t, T('f19') + 0.1, T('f19') + 0.9, x => x)) * 60;
    ctx.fillStyle = '#3c3f4a'; ctx.fillRect(dx - 80, G - 236, 160, 236); ctx.fillStyle = '#ffe9a8'; ctx.fillRect(dx - 66, G - 222, 132, 222);
    ctx.fillStyle = '#9aa1ae'; ctx.fillRect(dx - 66 - op, G - 222, 66, 222); ctx.fillRect(dx + op, G - 222, 66, 222);
    ctx.strokeStyle = '#6c7380'; ctx.lineWidth = 2; ctx.strokeRect(dx - 66 - op, G - 222, 66, 222); ctx.strokeRect(dx + op, G - 222, 66, 222);
    screenBox(SCR_LAVA[0], SCR_LAVA[1], 220, 124, t, seg(t, T('f2') - 0.5, T('f2') - 0.2, x => x), null);
    lavaSurface(t);
    // platforms
    for (const [a, b] of [[-900, 250], [935, 2300]]) { ctx.fillStyle = '#4a3632'; ctx.fillRect(a, G + 10, b - a, LAVA_Y - G); ctx.fillStyle = '#8d7a72'; ctx.fillRect(a, G - 2, b - a, 14); ctx.fillStyle = '#a8968c'; ctx.fillRect(a, G - 4, b - a, 5); }
    for (const l of ['L', 'M', 'R']) ROWX.forEach((x, r) => tile(x, LANE[l], t, tileGone(r, l, t), r === 3 && l === 'M' ? seg(t, CRK, CRUMB) : 0));
    if (t > CRUMB && t < CRUMB + 1.4) for (let i = 0; i < 5; i++) { const k = t - CRUMB, x = ROWX[3] - 40 + i * 20 + (i - 2) * 18 * k, y = G + 6 + 420 * k * k;
      if (y < LAVA_Y) { ctx.save(); ctx.translate(x, y); ctx.rotate(k * (i - 2) * 3); ctx.fillStyle = '#9b8a80'; ctx.fillRect(-10, -6, 20, 12); ctx.restore(); } }
  } else {
    for (let i = 0; i < 30; i++) { const ph = (t * 0.12 + hash(i + 40)) % 1, x = -300 + hash(i + 9) * 1800 + 30 * Math.sin(t + i), y = LAVA_Y - ph * 700;
      ctx.fillStyle = `rgba(255,170,60,${0.8 * Math.sin(PI * ph)})`; ctx.beginPath(); ctx.arc(x, y, 2.4, 0, 2 * PI); ctx.fill(); }
    // the crown falls into the lava
    if (t > CF && t < CF + 3) { const k = t - CF, yy = Math.min(LAVA_Y, G + 60 + 420 * k * k), xx = 668 + 30 * k;
      if (yy < LAVA_Y) drawCrown(xx, yy, 0.52, k * 5);
      const hit = CF + Math.sqrt((LAVA_Y - G - 60) / 420);
      if (t > hit) { const kk = t - hit; for (let i = 0; i < 6; i++) puff(xx - 30 + i * 12 + 10 * Math.sin(i + kk * 3), LAVA_Y - 20 - kk * (50 + i * 14), 10 + 6 * kk, `rgba(240,240,240,${clamp(0.7 - kk * 0.3)})`);
        if (kk < 0.5) { ctx.fillStyle = '#ffd23f'; for (let i = 0; i < 6; i++) { const a = -PI / 2 + (i - 2.5) * 0.35; ctx.beginPath(); ctx.arc(xx + Math.cos(a) * 60 * kk, LAVA_Y + Math.sin(a) * 90 * kk + 120 * kk * kk, 5, 0, 2 * PI); ctx.fill(); } } }
    }
    const g = ctx.createRadialGradient(600, LAVA_Y, 100, 600, LAVA_Y, 900); g.addColorStop(0, 'rgba(255,140,40,.12)'); g.addColorStop(1, 'rgba(255,140,40,0)');
    ctx.fillStyle = g; ctx.fillRect(-900, -700, 3200, 1800);
  }
}
function drawElev(t) {
  const red = t > T('e2') && Math.floor(t * 7) % 3 !== 0;
  ctx.fillStyle = red ? '#5a2a2e' : '#9aa3ad'; ctx.fillRect(-500, -400, 2000, G + 400);
  ctx.fillStyle = red ? '#6b3236' : '#aeb6bf'; for (let x = 150; x < 820; x += 170) ctx.fillRect(x, 40, 150, G - 60);
  ctx.fillStyle = '#6d747d'; ctx.fillRect(-500, G - 150, 2000, 8);
  ctx.fillStyle = red ? '#3c1d20' : '#5d646c'; ctx.fillRect(-500, G, 2000, 400);
  ctx.fillStyle = '#20232a'; roundRect(410, -30, 150, 70, 8); ctx.fill();
  const fl = t < E('e1') - 0.2 ? '1' : '2', arrow = t > T('e1') + 0.5 && t < E('e1') + 0.4;
  ctx.fillStyle = '#ff5a3a'; ctx.font = '900 46px "Trebuchet MS", Verdana, sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillText(fl, 505, 6); if (arrow && Math.floor(t * 3) % 2) { ctx.beginPath(); ctx.moveTo(452, 18); ctx.lineTo(466, -4); ctx.lineTo(480, 18); ctx.fill(); }
  if (red) { ctx.fillStyle = 'rgba(255,0,0,.08)'; ctx.fillRect(-500, -400, 2000, 1200); }
}
function door(x, t, kind) {
  ctx.save(); ctx.translate(x, G);
  let sh = 0; if (kind === 'A') sh = bump(t, GROWL, GROWL + 0.1, GROWL + 1.3) * Math.sin(t * 60) * 5;
  ctx.fillStyle = '#2a2530'; ctx.fillRect(-82, -262, 164, 262);
  ctx.translate(sh, 0);
  ctx.fillStyle = kind === 'A' ? '#7a4a2a' : '#6f7a88'; ctx.fillRect(-68, -248, 136, 248);
  ctx.strokeStyle = kind === 'A' ? '#5a3418' : '#4d5664'; ctx.lineWidth = 4;
  if (kind === 'A') { for (let x = -44; x < 68; x += 34) { ctx.beginPath(); ctx.moveTo(x, -248); ctx.lineTo(x, 0); ctx.stroke(); }
    ctx.strokeStyle = '#2b1709'; ctx.lineWidth = 5; for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.moveTo(-30 + i * 16, -170); ctx.lineTo(-6 + i * 16, -96); ctx.stroke(); } }
  else { ctx.strokeRect(-56, -236, 112, 224); for (const yy of [-200, -40]) for (const xx of [-44, 44]) { ctx.fillStyle = '#4d5664'; ctx.beginPath(); ctx.arc(xx, yy, 4, 0, 2 * PI); ctx.fill(); }
    ctx.fillStyle = '#e9ecf1'; ctx.beginPath(); ctx.arc(0, -150, 30, 0, 2 * PI); ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 4; ctx.stroke();
    const a = t > TICK ? Math.floor((t - TICK) * 2) * PI / 6 : 0; ctx.beginPath(); ctx.moveTo(0, -150); ctx.lineTo(18 * Math.sin(a), -150 - 18 * Math.cos(a)); ctx.moveTo(0, -150); ctx.lineTo(12, -146); ctx.stroke(); }
  ctx.fillStyle = kind === 'A' ? '#e8413c' : '#2f7fe0'; roundRect(-26, -310, 52, 44, 8); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.font = '900 34px "Trebuchet MS", Verdana, sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(kind, 0, -287);
  if (kind === 'A' && t > GROWL && t < GROWL + 1.5) { ctx.fillStyle = `rgba(255,60,40,${0.5 * bump(t, GROWL, GROWL + 0.2, GROWL + 1.5)})`; ctx.fillRect(-68, -6, 136, 6); }
  ctx.restore();
}
function drawDoors(t) {
  let g = ctx.createLinearGradient(0, -300, 0, G); g.addColorStop(0, '#1e1a2a'); g.addColorStop(1, '#3d3550');
  ctx.fillStyle = g; ctx.fillRect(-700, -600, 2400, G + 600);
  ctx.strokeStyle = 'rgba(0,0,0,.25)'; ctx.lineWidth = 3;
  for (let y = -580, r = 0; y < G; y += 52, r++) { ctx.beginPath(); ctx.moveTo(-700, y); ctx.lineTo(1700, y); ctx.stroke(); for (let x = -700 + (r % 2) * 60; x < 1700; x += 120) { ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + 52); ctx.stroke(); } }
  ctx.fillStyle = '#2a2436'; ctx.fillRect(-700, G, 2400, 500); ctx.fillStyle = '#4a4160'; ctx.fillRect(-700, G - 4, 2400, 8);
  door(DOOR_A, t, 'A'); door(DOOR_B, t, 'B');
  const cd = t > CD0 ? Math.max(3, 10 - Math.floor(t - CD0)) : undefined;
  screenBox(SCR_DOORS[0], SCR_DOORS[1], 220, 124, t, 1, cd !== undefined ? { count: cd } : null);
  const lg = ctx.createRadialGradient(480, 200, 50, 480, 200, 700); lg.addColorStop(0, 'rgba(255,240,200,.08)'); lg.addColorStop(1, 'rgba(0,0,0,.35)');
  ctx.fillStyle = lg; ctx.fillRect(-700, -600, 2400, 1600);
}

// ---------------------------------------------------------------- HUD (screen space)
function caption(t) {
  const L = lineAt(t); if (!L) return;
  const txt = TEXT[L.id].replace(/\[[a-z]+\]\s*/g, ''); const a = envw(t, L.t0 - 0.05, L.end + 0.12, 0.08);
  ctx.save(); ctx.globalAlpha = a; ctx.font = `${L.spk === 'nar' ? 'italic ' : ''}700 ${SHORT ? 29 : 27}px "Trebuchet MS", Verdana, sans-serif`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  const words = txt.split(' '), rows = []; let cur = '';
  for (const w of words) { const n = cur ? cur + ' ' + w : w; if (ctx.measureText(n).width > (SHORT ? 470 : 760) && cur) { rows.push(cur); cur = w; } else cur = n; } rows.push(cur);
  const col = { red: '#ffd6d2', blue: '#d4e6ff', host: '#fff1b8', nar: '#ffffff' }[L.spk];
  rows.forEach((r, i) => { const y = (SHORT ? H * 0.7 : H - 34) - (rows.length - 1 - i) * 34; ctx.lineWidth = 7; ctx.strokeStyle = 'rgba(15,12,22,.92)'; ctx.lineJoin = 'round'; ctx.strokeText(r, W / 2, y); ctx.fillStyle = col; ctx.fillText(r, W / 2, y); });
  ctx.restore();
}
function tileInsert(t) {         // top view of the floor: the safe path lights up once
  const a = envw(t, T('f2') + 0.5, T('f3') - 0.1, 0.2); if (a <= 0) return;
  ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = 'rgba(20,10,10,.92)'; ctx.fillRect(0, 0, W, H); const WI = SHORT ? 960 : W; if (SHORT) { ctx.translate(-47, 300); ctx.scale(0.66, 0.66); }
  ctx.fillStyle = '#ffcf33'; ctx.font = '900 30px "Trebuchet MS", Verdana, sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('THE SAFE PATH (TOP VIEW)', WI / 2, 52);
  const path = ['L', 'M', 'M', 'R', 'L'], lanes = ['L', 'M', 'R'], cw = 120, ch = 90, x0 = WI / 2 - 2.5 * cw, y0 = 120;
  ctx.font = '700 20px "Trebuchet MS", Verdana, sans-serif';
  lanes.forEach((l, j) => { ctx.fillStyle = '#ddd'; ctx.textAlign = 'right'; ctx.fillText(['LEFT', 'MIDDLE', 'RIGHT'][j], x0 - 18, y0 + j * ch + ch / 2); });
  for (let i = 0; i < 5; i++) for (let j = 0; j < 3; j++) {
    const t0 = T('f2') + 1.1 + i * 0.5, lit = path[i] === lanes[j] && t > t0 && t < t0 + 0.45;
    const x = x0 + i * cw + 8, y = y0 + j * ch + 8;
    ctx.fillStyle = lit ? '#fff3a0' : '#7e6f69'; roundRect(x, y, cw - 16, ch - 16, 8); ctx.fill();
    if (lit) { ctx.fillStyle = 'rgba(255,240,150,.35)'; roundRect(x - 8, y - 8, cw, ch, 12); ctx.fill(); }
  }
  ctx.fillStyle = '#ff7b1c'; ctx.fillRect(x0 - 4, y0 + 3 * ch + 12, 5 * cw + 8, 10);
  ctx.textAlign = 'center'; ctx.fillStyle = '#ccc'; ctx.fillText('START', x0 - 60, y0 + 3 * ch + 40); ctx.fillText('EXIT', x0 + 5 * cw + 50, y0 + 3 * ch + 40);
  ctx.restore();
}
function thoughtGrid(p, t) {     // Blue remembering the path
  const L = TL.f5, k = clamp((t - L.t0 - L.dur * 0.3) / (L.dur * 0.66)), a = envw(t, L.t0 + 0.2, L.end + 0.4, 0.2); if (a <= 0) return;
  const h = p._head, bx = h[0] + 62, by = h[1] - 8;
  ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = '#fff'; ctx.strokeStyle = INK; ctx.lineWidth = 3;
  for (const [dx, dy, r] of [[-34, 30, 5], [-26, 18, 7]]) { ctx.beginPath(); ctx.arc(bx + dx, by + dy, r, 0, 2 * PI); ctx.fill(); ctx.stroke(); }
  roundRect(bx - 20, by - 56, 150, 96, 18); ctx.fill(); ctx.stroke();
  const path = [0, 1, 1, 2, 0], n = Math.floor(k * 5 + 0.0001);
  for (let i = 0; i < 5; i++) for (let j = 0; j < 3; j++) { const on = path[i] === j && i < n + (k > 0 ? 1 : 0);
    ctx.fillStyle = on ? '#ffb703' : '#d8d2cc'; ctx.fillRect(bx - 6 + i * 26, by - 44 + j * 26, 22, 22); }
  ctx.restore();
}
function titleCard(t) {
  const k = t - S_TITLE, d = S_WHITE - S_TITLE;
  ctx.fillStyle = '#0d0b14'; ctx.fillRect(0, 0, W, H);
  const a = envw(t, S_TITLE + 0.1, S_WHITE - 0.1, 0.3); ctx.save(); ctx.globalAlpha = a; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.font = '900 44px "Trebuchet MS", Verdana, sans-serif'; ctx.fillStyle = RED_C; ctx.fillText('RED', W / 2 - 92, 176); ctx.fillStyle = '#fff'; ctx.fillText('&', W / 2, 176); ctx.fillStyle = BLUE_C; ctx.fillText('BLUE', W / 2 + 104, 176);
  const s = outBack(seg(t, S_TITLE + 0.45, S_TITLE + 0.8, x => x)), sh = bump(t, S_TITLE + 0.6, S_TITLE + 0.7, S_TITLE + 1.1) * Math.sin(t * 80) * 6;
  ctx.save(); ctx.translate(W / 2 + sh, 268); ctx.scale(s, s); ctx.font = '900 120px "Trebuchet MS", Verdana, sans-serif'; ctx.lineWidth = 12; ctx.strokeStyle = '#ff7b1c'; ctx.strokeText('TRAPPED', 0, 0); ctx.fillStyle = '#fff'; ctx.fillText('TRAPPED', 0, 0); ctx.restore();
  ctx.globalAlpha = a * seg(t, S_TITLE + 1.2, S_TITLE + 1.6); ctx.font = '700 28px "Trebuchet MS", Verdana, sans-serif'; ctx.fillStyle = '#ffcf33'; ctx.fillText('EPISODE 1  ·  THE TOWER', W / 2, 360);
  ctx.restore();
}
function endCard(t) { if (SHORT) return endCardShort(t);
  const k = t - S_ENDC; ctx.fillStyle = '#0d0b14'; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.globalAlpha = seg(t, S_ENDC, S_ENDC + 0.3); ctx.font = '900 64px "Trebuchet MS", Verdana, sans-serif'; ctx.fillStyle = '#fff'; ctx.fillText('WHICH DOOR?', W / 2, 78);
  for (const [x, c, l, d] of [[W / 2 - 190, '#7a4a2a', 'A', 0.25], [W / 2 + 190, '#6f7a88', 'B', 0.45]]) {
    const s = outBack(seg(t, S_ENDC + d, S_ENDC + d + 0.35, x => x)); ctx.save(); ctx.translate(x, 260); ctx.scale(s, s);
    ctx.fillStyle = c; roundRect(-80, -110, 160, 220, 10); ctx.fill(); ctx.strokeStyle = '#fff'; ctx.lineWidth = 5; ctx.stroke();
    ctx.fillStyle = l === 'A' ? RED_C : BLUE_C; ctx.beginPath(); ctx.arc(0, -10, 46, 0, 2 * PI); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = '900 62px "Trebuchet MS", Verdana, sans-serif'; ctx.fillText(l, 0, -6);
    ctx.font = '700 22px "Trebuchet MS", Verdana, sans-serif'; ctx.fillText(l === 'A' ? 'it growls' : 'it ticks', 0, 80); ctx.restore(); }
  ctx.globalAlpha = seg(t, S_ENDC + 0.8, S_ENDC + 1.1); ctx.font = '900 36px "Trebuchet MS", Verdana, sans-serif'; ctx.fillStyle = '#ffcf33';
  ctx.fillText('COMMENT  A  OR  B', W / 2, 438); ctx.font = '700 24px "Trebuchet MS", Verdana, sans-serif'; ctx.fillStyle = '#ddd'; ctx.fillText('The door with the most votes decides Episode 2', W / 2, 484);
  ctx.restore();
}

// ---------------------------------------------------------------- the frame
function scenePoses(scene, t) {
  if (scene === 'white') return whitePoses(t);
  if (scene === 'lava') return lavaPoses(t);
  if (scene === 'cold') {                // the same moment as later on, plus a rewind at the end
    let tv = CATCH + 0.6 + (t - T('c1'));
    if (t > RW0) tv = CATCH + 0.6 + (RW0 - T('c1')) - (t - RW0) * 3.2;
    tv = Math.max(tv, JR - 1.2); if (t <= RW0) tv = Math.min(tv, CF - 0.1);
    const P = lavaPoses(tv); P.tv = tv; return P;
  }
  if (scene === 'elev') return elevPoses(t);
  if (scene === 'doors') return doorsPoses(t);
  return null;
}
function frameEp(t) {
  ctx.setTransform(SC, 0, 0, SC, 0, 0);
  const scene = sceneAt(t);
  if (scene === 'title') { titleCard(t); return; }
  if (scene === 'end') { endCard(t); return; }
  const P = scenePoses(scene, t), tv = P.tv ?? t;
  applyTalk(P.red, 'red', t, 1); applyTalk(P.blue, 'blue', t, 2);
  for (const p of [P.red, P.blue]) solve(p);
  const c = window.CAMO || camFor(t, scene, P);
  const shk = (scene === 'lava' || scene === 'cold') ? bump(tv, CRUMB, CRUMB + 0.05, CRUMB + 0.5) * 7 : scene === 'doors' ? bump(t, GROWL, GROWL + 0.1, GROWL + 0.9) * 6 : 0;
  const sx = shk * Math.sin(t * 70), sy = shk * Math.cos(t * 53);
  ctx.setTransform(SC * c[2], 0, 0, SC * c[2], SC * (W / 2 - c[0] * c[2] + sx), SC * (H / 2 - c[1] * c[2] + sy));
  if (scene === 'white') { drawWhite(t); }
  else if (scene === 'lava' || scene === 'cold') drawLava(tv, false);
  else if (scene === 'elev') drawElev(t);
  else drawDoors(t);
  for (const p of [P.blue, P.red]) if (p && p.y < G - 20 && p.y > G - 120) shadow(p.x, G + 1, 30);
  const order = (scene === 'lava' || scene === 'cold') && tv > CRUMB - 0.1 && tv < PULL + 0.6 ? [['red', P.red], ['blue', P.blue]] : [['blue', P.blue], ['red', P.red]];
  for (const [w, p] of order) fig(p, w, t);
  if (scene === 'lava') thoughtGrid(P.blue, t);
  if (scene === 'lava' || scene === 'cold') drawLava(tv, true);
  if (scene === 'white' && t < T('a2')) for (let i = 0; i < 2; i++) { const ph = (t * 0.7 + i * 0.5) % 1; ctx.save(); ctx.globalAlpha = Math.sin(PI * ph); ctx.fillStyle = '#7a86a0'; ctx.font = '700 22px "Trebuchet MS"'; ctx.fillText('z', [400, 640][i] - 10 + ph * 20, G - 40 - ph * 50); ctx.restore(); }
  ctx.setTransform(SC, 0, 0, SC, 0, 0);
  // heat shimmer tint, vignette
  if (scene === 'lava' || scene === 'cold') { ctx.fillStyle = 'rgba(255,110,30,.06)'; ctx.fillRect(0, 0, W, H); }
  const vg = ctx.createRadialGradient(W / 2, H / 2, H * 0.45, W / 2, H / 2, H * 1.05); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,.42)'); ctx.fillStyle = vg; ctx.fillRect(0, 0, W, H);
  if (scene === 'cold' && t > RW0) {     // rewind
    ctx.fillStyle = 'rgba(255,255,255,.08)'; for (let i = 0; i < 6; i++) { const y = (hash(Math.floor(t * 20) + i) * H); ctx.fillRect(0, y, W, 3 + hash(i + t) * 5); }
    ctx.fillStyle = '#fff'; ctx.font = '900 34px "Trebuchet MS", Verdana, sans-serif'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    if (Math.floor(t * 3) % 2) ctx.fillText('◀◀ REWIND', 40, 50);
  }
  if (scene === 'cold' && t < T('c3')) { ctx.save(); ctx.globalAlpha = 0.85; ctx.fillStyle = '#fff'; ctx.font = '700 20px "Trebuchet MS", Verdana, sans-serif'; ctx.textAlign = 'left'; ctx.fillText('FLOOR 1', 30, 40); ctx.restore(); }
  tileInsert(t);
  if (scene === 'elev' && t < T('e1') + 1.0) { ctx.save(); ctx.globalAlpha = envw(t, S_ELEV, T('e1') + 1.0, 0.2); popText('GOING UP...', W / 2, 70, t, S_ELEV, T('e1') + 1.0, 40); ctx.restore(); }
  if (!window.NOCAP) caption(t);
  // cuts between places: quick dip to black
  let blk = 0; for (const b of [S_WHITE, S_LAVA, S_ELEV, S_DOORS]) blk = Math.max(blk, 1 - Math.abs(t - b) / 0.22);
  blk = Math.max(blk, 1 - seg(t, 0, 0.35));
  if (blk > 0) { ctx.fillStyle = `rgba(0,0,0,${clamp(blk)})`; ctx.fillRect(0, 0, W, H); }
}

function endCardShort(t) {
  ctx.fillStyle = '#0d0b14'; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.globalAlpha = seg(t, S_ENDC, S_ENDC + 0.3); ctx.font = '900 30px "Trebuchet MS", Verdana, sans-serif'; ctx.fillStyle = '#ffcf33'; ctx.fillText('FLOOR 1 OF 10: CLEARED', W / 2, 200);
  ctx.font = '900 58px "Trebuchet MS", Verdana, sans-serif'; ctx.fillStyle = '#fff'; ctx.fillText('FLOOR 2:', W / 2, 270); ctx.fillText('WHICH DOOR?', W / 2, 336);
  for (const [x, c, l, d] of [[W / 2 - 120, '#7a4a2a', 'A', 0.25], [W / 2 + 120, '#6f7a88', 'B', 0.45]]) {
    const s = outBack(seg(t, S_ENDC + d, S_ENDC + d + 0.35, x => x)); ctx.save(); ctx.translate(x, 520); ctx.scale(s, s);
    ctx.fillStyle = c; roundRect(-75, -105, 150, 210, 10); ctx.fill(); ctx.strokeStyle = '#fff'; ctx.lineWidth = 5; ctx.stroke();
    ctx.fillStyle = l === 'A' ? RED_C : BLUE_C; ctx.beginPath(); ctx.arc(0, -10, 44, 0, 2 * PI); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.font = '900 58px "Trebuchet MS", Verdana, sans-serif'; ctx.fillText(l, 0, -6);
    ctx.font = '700 21px "Trebuchet MS", Verdana, sans-serif'; ctx.fillText(l === 'A' ? 'it growls' : 'it ticks', 0, 76); ctx.restore(); }
  ctx.globalAlpha = seg(t, S_ENDC + 0.8, S_ENDC + 1.1); ctx.font = '900 30px "Trebuchet MS", Verdana, sans-serif'; ctx.fillStyle = '#ffcf33';
  ctx.fillText('COMMENT  A  OR  B', W / 2, 700); ctx.font = '700 23px "Trebuchet MS", Verdana, sans-serif'; ctx.fillStyle = '#ddd'; ctx.fillText('Full Episode 1 on the channel', W / 2, 742);
  ctx.restore();
}
const SEGS = [[T('f1') - 0.3, T('f2')], [T('f2'), T('f3')], [T('f3'), E('f4') + 0.5], [T('f5'), E('f5') + 0.25], [T('f6'), E('f7') + 0.3], [T('f8'), PULL + 1.3], [T('f15'), E('f16') + 0.35], [S_ENDC, S_ENDC + 3.8]];
let SACC = 0; const SM = SEGS.map(([a, b]) => { const o = { a, b, s: SACC }; SACC += b - a; return o; });
END = SACC; FREEZE = 99999; window.__segs = SEGS;
function frame(T) {
  let m = SM[0]; for (const x of SM) if (T >= x.s) m = x;
  const t = Math.min(m.b - 1e-3, m.a + (T - m.s)); frameEp(t);
  if (T < 3.4) { ctx.setTransform(SC, 0, 0, SC, 0, 0); const k = 1 - seg(T, 3.0, 3.4); ctx.save(); ctx.globalAlpha = k; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillStyle = 'rgba(0,0,0,.55)'; roundRect(W / 2 - 200, 128, 400, 92, 18); ctx.fill();
    ctx.font = '900 24px "Trebuchet MS", Verdana, sans-serif'; ctx.fillStyle = '#ffcf33'; ctx.fillText('TRAPPED · FLOOR 1', W / 2, 154);
    ctx.font = '900 34px "Trebuchet MS", Verdana, sans-serif'; ctx.fillStyle = '#fff'; ctx.fillText('THE FLOOR IS LAVA', W / 2, 194); ctx.restore(); }
}
