let texReady = false;

// ================================================================ shots, HUD, frame
const SUB = { w1: 'bathA', w2: 'bathA', w3: 'bathA', w4: 'bathT', w5: 'bathH', w6: 'bathC', w7: 'bathC', w8: 'bathF', m1: 'mtn', m2: 'mtn', m3: 'mtn', m4: 'pliny', m5: 'pliny', m6: 'ship', m7: 'ash',
  x1: 'grass', x2: 'dig', x3: 'dig', x4: 'cast', x5: 'cast', x6: 'cast', z1: 'ruins', z2: 'ruins', z3: 'obs', z4: 'good', z5: 'good', z6: 'good', a1: 'amphOut', a2: 'amphOut', a3: 'amphIn', a4: 'riot', a5: 'riot', a6: 'amphIn', n1: 'nightSt', n2: 'nightSt', n3: 'nightSt', n4: 'nightSt', n5: 'nightBay', n6: 'nightBay' };
const KEY = l => SUB[l[0]] || l[1];
const SHOTS = {
  bay: (t) => bayView(t, 'night', {}), title: (t, id, u) => { bayView(t, 'night', { lights: 0.7 }); titleCard(t, u); },
  dawn: dawnRoom, domus: atrium, street: streetShot, bakery, forum, thermo, bathA, bathT, bathH, bathC, bathF, amphOut, amphIn, riot, garden, dinner,
  nightSt, nightBay: (t) => bayView(t, 'night', { lights: 0.15, boats: 0 }), mtn, pliny, ship: shipShot, ash: ashShot, grass, dig, cast, ruins, obs, good: goodnight };
// line -> run of shots, for slow camera moves and crossfades
const RUNS = []; { let cur = null; for (const l of LINES) { const k = KEY(l); if (!cur || cur.key !== k) { cur = { key: k, a: l[2] - 1.6, b: l[3], first: l[0] }; RUNS.push(cur); } cur.b = l[3]; } RUNS.forEach((r, i) => r.b = i + 1 < RUNS.length ? RUNS[i + 1].a + 1.6 : END); }
function SCN0(key) { for (const r of RUNS) if (r.key === key) return r.a; for (const l of LINES) if (l[1] === key) return l[2]; return 0; }
function runAt(t) { let r = RUNS[0]; for (const q of RUNS) if (t >= q.a) r = q; return r; }
function lineIn(t, r) { let c = null; for (const l of LINES) if (KEY(l) === r.key && l[2] - 1.6 <= t && l[2] - 1.6 >= r.a - 0.01) c = l; return c || LINES.find(l => l[0] === r.first); }
// focus point + slow push for each shot
const CAM = { bay: [560, 300, 0.06], title: [480, 270, 0.04], dawn: [480, 220, 0.07], domus: [480, 300, 0.05], street: [480, 300, 0.02], bakery: [400, 340, 0.06], forum: [480, 240, 0.08], thermo: [480, 300, 0.05], bathA: [480, 300, 0.05], bathT: [480, 320, 0.05], bathH: [400, 400, 0.04], bathC: [600, 300, 0.06], bathF: [480, 400, 0.06],
  amphOut: [480, 260, 0.06], amphIn: [480, 340, 0.06], riot: [480, 250, 0.08], garden: [300, 380, 0.06], dinner: [480, 380, 0.05], nightSt: [480, 300, 0.03], nightBay: [640, 260, 0.08], mtn: [640, 220, 0.07], pliny: [600, 300, 0.06], ship: [480, 300, 0.05], ash: [480, 300, 0.05], grass: [480, 300, 0.05], dig: [480, 340, 0.05], cast: [480, 380, 0.06], ruins: [480, 300, 0.04], obs: [480, 260, 0.06], good: [480, 280, 0.05] };
const LOC = { bay: ['THE BAY OF NAPLES', 'southern Italy · 79 AD'], dawn: ['BEFORE SUNRISE', 'your bedroom'], domus: ['THE ATRIUM', 'the heart of a Roman house'], street: ['THE STREET', 'basalt stones · stepping stones'], bakery: ['THE BAKERY', 'pistrinum'], forum: ['THE FORUM', 'the centre of town'],
  thermo: ['A STREET COUNTER', 'thermopolium'], bathA: ['THE PUBLIC BATHS', 'changing room · apodyterium'], bathT: ['THE WARM ROOM', 'tepidarium'], bathH: ['UNDER THE FLOOR', 'hypocaust'], bathC: ['THE HOT ROOM', 'caldarium'], bathF: ['THE COLD POOL', 'frigidarium'], amphOut: ['THE AMPHITHEATRE', 'the edge of town'],
  garden: ['THE GARDEN', 'peristyle'], dinner: ['DINNER', 'triclinium'], nightSt: ['NIGHT', 'no street lights'], mtn: ['VESUVIUS', 'what came next'], grass: ['CENTURIES LATER', ''], ruins: ['POMPEII TODAY', ''] };
const HOUR = { domus: 1, street: 2, bakery: 2.6, forum: 3.6, thermo: 4.6, bathA: 7, bathT: 7.3, bathH: 7.5, bathC: 7.8, bathF: 8.2, amphOut: 10, amphIn: 10.4, riot: 10.4, garden: 11, dinner: 11.8 };
const ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII'];
function locChip(t, r) { const L = LOC[r.key]; if (!L) return; const u = t - r.a, a = seg(u, 1.8, 3.2) * (1 - seg(u, 10, 12)); if (a <= 0) return;
  ctx.save(); ctx.globalAlpha = a; ctx.translate(40, 560); ctx.scale(1, 0.35); const g = ctx.createRadialGradient(0, 0, 0, 0, 0, 420); g.addColorStop(0, 'rgba(0,0,0,.5)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(-420, -420, 840, 840); ctx.restore();
  stxt(L[0], 46, 482, 24, '#f4e6c8', 'left', 5, a); ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = 'rgba(232,196,120,.85)'; ctx.fillRect(46, 500, 60 + 80 * seg(u, 1.8, 3.6), 1.5); ctx.restore(); if (L[1]) { ctx.save(); ctx.font = `italic 400 15px "Bitstream Charter", "DejaVu Serif", serif`; ctx.globalAlpha = a * 0.9; ctx.fillStyle = '#e8dcc0'; ctx.textBaseline = 'middle'; ctx.shadowColor = 'rgba(0,0,0,.8)'; ctx.shadowBlur = 8; ctx.fillText(L[1], 46, 518); ctx.restore(); } }
function hourDial(t, r, a0 = 1) { const h = HOUR[r.key]; if (h === undefined) return; const pr = RUNS[RUNS.indexOf(r) - 1], fromH = pr && HOUR[pr.key] !== undefined ? HOUR[pr.key] : 0, hh = lerp(fromH, h, seg(t, r.a, r.a + 4)), a = a0 * (pr && HOUR[pr.key] !== undefined ? 1 : seg(t, r.a + 0.5, r.a + 2.5)) * 0.92;
  const cx = 884, cy = 74, R = 36; ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = 'rgba(10,8,14,.45)'; ctx.beginPath(); ctx.arc(cx, cy, R + 16, PI, 0); ctx.lineTo(cx + R + 16, cy + 24); ctx.lineTo(cx - R - 16, cy + 24); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = 'rgba(232,200,130,.55)'; ctx.lineWidth = 1.2; ctx.beginPath(); ctx.arc(cx, cy, R, PI, 0); ctx.stroke(); for (let i = 0; i <= 12; i++) { const an = PI + PI * i / 12; ctx.beginPath(); ctx.moveTo(cx + Math.cos(an) * (R - 4), cy + Math.sin(an) * (R - 4)); ctx.lineTo(cx + Math.cos(an) * (R + 3), cy + Math.sin(an) * (R + 3)); ctx.stroke(); }
  const an = PI + PI * clamp(hh / 12); ctx.strokeStyle = 'rgba(244,230,200,.8)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + Math.cos(an) * (R - 8), cy + Math.sin(an) * (R - 8)); ctx.stroke(); ctx.fillStyle = '#ffd27a'; blob(cx + Math.cos(an) * (R + 9), cy + Math.sin(an) * (R + 9), 4.5); bloom(cx + Math.cos(an) * (R + 9), cy + Math.sin(an) * (R + 9), 16, '255,200,110', 0.5); ctx.restore();
  stxt('HORA ' + ROMAN[Math.max(0, Math.min(11, Math.ceil(hh) - 1))], cx, cy + 13, 12, '#f0d79a', 'center', 2, a); }
function titleCard(t, u) { const a = seg(u, 0.5, 3.5); ctx.save(); ctx.globalAlpha = a * 0.55; const g = ctx.createRadialGradient(480, 200, 20, 480, 200, 420); g.addColorStop(0, 'rgba(0,0,0,.7)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
  stxt('FALL ASLEEP IN', 480, 128, 20, '#e8d4a8', 'center', 8, a, 400); stxt('POMPEII', 480, 190, 84, '#f6ead0', 'center', 22, a); ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = 'rgba(232,196,120,.85)'; const w = 200 * seg(u, 1.5, 4); ctx.fillRect(480 - w, 244, 2 * w, 1.5); ctx.restore();
  stxt('one ordinary day · 79 AD', 480, 272, 20, '#e8dcc0', 'center', 3, seg(u, 2.2, 4.5), 400); }
function streetShot(t, id, u) { const r = runAt(t), k = (t - r.a) / (r.b - r.a); const camT = 30 + 1350 * sm(k * 1.02); const yx = (() => { const keys = [[0, 120]]; for (const [lid, x] of [['s1', 380], ['s3', 520], ['s5', 900], ['s8', 1150], ['s10', 1400], ['s11', 1600], ['s12', 1800]]) keys.push([ls(lid) - r.a + 0.5, x]); return walker(t - r.a, keys, 40); })();
  street(t, Math.max(0, yx.x - 360 + 20 * Math.sin((t - r.a) * 0.05)), 0, { people: () => {
    for (let i = 0; i < 3; i++) { const p = standPose(0, i === 1 ? -1 : 1, { face: id === 's7' ? (i === 0 ? 'angry' : 'laugh') : 'happy' }); if (i !== 1) p.hands[1] = Hrel(p, 20, 20); CIT(930 + i * 60, 350, 0.62, p, t + i, i + 1, { hold: i !== 1 ? (e) => amphora(e[0], e[1] + 24, 0.4, '#c8784a') : null }); }
    if (id === 's4' || id === 's3') { const cx = 300 + (t - ls('s3')) * 26; donkey(cx + 120, 432, 0.7, t, 1); ctx.save(); ctx.translate(cx, 432); rect(-80, -64, 160, 40, '#6a4024', 3); for (let k2 = 0; k2 < 3; k2++) amphora(-50 + k2 * 50, -64, 0.6); for (const wx of [-50, 50]) { ctx.beginPath(); ctx.arc(wx, -12, 22, 0, 2 * PI); fs('#5a3418', 3); ctx.save(); ctx.translate(wx, -12); ctx.rotate(t * 1.2); ctx.strokeStyle = '#2a160a'; ctx.lineWidth = 3; for (let k3 = 0; k3 < 4; k3++) { ctx.rotate(PI / 4); ctx.beginPath(); ctx.moveTo(-20, 0); ctx.lineTo(20, 0); ctx.stroke(); } ctx.restore(); } ctx.restore(); }
    for (let i = 0; i < 5; i++) { const x = 200 + i * 400 + 40 * Math.sin(t * 0.15 + i), p = standPose(0, Math.sin(t * 0.15 + i) > 0 ? 1 : -1, {}); CIT(x, 352, 0.6, p, t + i * 2, i + 4); }
    const p = walkPose(yx, { face: 'happy', face2: 1 }); if (id === 's9' || id === 's8') { p.headTilt = -0.15; p.face = 'focus'; } if (id === 's11') p.headTilt = -0.25; YOUr(yx.x, 516, 1.0, p, t);
  } }); }
// ---------------------------------------------------------------- frame: slow push, crossfades between shots, soft grade
const MOOD = { bay: 'night', title: 'night', dawn: 'dawn', nightSt: 'night', nightBay: 'night', good: 'night', mtn: 'dusk', ash: 'muted', cast: 'muted', pliny: 'warm', ship: 'muted', bathF: 'cool' };
function pgrade(mood) { ctx.save(); ctx.globalCompositeOperation = 'soft-light'; const g = ctx.createLinearGradient(0, 0, 0, H);
  const M = { night: ['rgba(60,90,200,.45)', 'rgba(20,30,90,.4)'], dawn: ['rgba(200,140,200,.35)', 'rgba(255,170,110,.3)'], dusk: ['rgba(140,90,170,.35)', 'rgba(255,150,90,.35)'], muted: ['rgba(120,120,130,.4)', 'rgba(80,70,70,.4)'], cool: ['rgba(120,170,230,.3)', 'rgba(200,170,140,.2)'], warm: ['rgba(255,190,120,.35)', 'rgba(140,70,60,.35)'] }[mood] || ['rgba(255,190,120,.35)', 'rgba(140,70,60,.35)'];
  g.addColorStop(0, M[0]); g.addColorStop(1, M[1]); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore(); }
const buf = document.createElement('canvas');
function drawShot(t, r) { const l = lineIn(t, r), id = l[0], u = t - l[2], k = clamp((t - r.a) / Math.max(1, r.b - r.a)), [fx, fy, zz] = CAM[r.key] || [480, 270, 0.05];
  ctx.save(); let ty = 0; if (r.key === 'domus') ty = -150 * bump(t, ls('h3') - 0.6, ls('h3') + 2.5, le('h3') + 1.2); if (r.key === 'nightBay') ty = 0;
  const z = 1.02 + zz * sm(k); ctx.translate(fx, fy); ctx.scale(z, z); ctx.translate(-fx + 1.5 * Math.sin(t * 0.21), -fy + ty + 1.2 * Math.sin(t * 0.17 + 1));
  SHOTS[r.key](t, id, u); ctx.restore(); pgrade(MOOD[r.key] || 'warm'); }
function frame(T) {
  if (!texReady) { buildTextures(); buildRoman(); texReady = true; }
  const t = Math.min(T, END); ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  const r = runAt(t), i = RUNS.indexOf(r), cf = clamp((t - r.a) / 2.2);
  if (i > 0 && cf < 1) { drawShot(t, RUNS[i - 1]); if (buf.width !== cv.width) { buf.width = cv.width; buf.height = cv.height; } const bg = buf.getContext('2d'); bg.setTransform(1, 0, 0, 1, 0, 0); bg.clearRect(0, 0, buf.width, buf.height); bg.drawImage(cv, 0, 0);
    ctx.setTransform(SC, 0, 0, SC, 0, 0); drawShot(t, r); ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1 - sm(cf); ctx.drawImage(buf, 0, 0); ctx.restore(); ctx.setTransform(SC, 0, 0, SC, 0, 0); }
  else drawShot(t, r);
  vignette(0.5); hourDial(t, r); locChip(t, r);
  ctx.save(); ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = 0.05; ctx.fillStyle = GRAIN[0]; ctx.scale(1 / SC, 1 / SC); ctx.fillRect(0, 0, W * SC, H * SC); ctx.restore();
  const fi = 1 - seg(t, 0, 2.5), fo = seg(t, END - 6, END - 1); if (fi > 0 || fo > 0) { ctx.fillStyle = `rgba(0,0,0,${Math.max(fi, fo)})`; ctx.fillRect(0, 0, W, H); }
}
