// =====================================================================
//  THE BLACKOUT, Episode 1: DAY 1  (16:9, original second-person survival story)
//  Red = you. Blue = Jay, the neighbour across the hall.
// =====================================================================
const FNT = (s, w = 900) => `${w} ${s}px "Inter Display", Inter, "DejaVu Sans", sans-serif`;
const LT = {}, LS = {}; for (const l of LINES) { LT[l[0]] = [l[2], l[3]]; LS[l[0]] = l[1]; }
const ls = id => LT[id][0], le = id => LT[id][1];
const lineAt = t => { let c = LINES[0]; for (const l of LINES) if (t >= l[2] - 0.3) c = l; return c; };
const OL = '#0b0d16';
function fs(fill, lw = 3) { ctx.fillStyle = fill; ctx.fill(); ctx.strokeStyle = OL; ctx.lineWidth = lw; ctx.stroke(); }
function txt(s, x, y, size, col = '#fff', al = 'center', sw = 8, w = 900) { ctx.font = FNT(size, w); ctx.textAlign = al; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
  if (sw) { ctx.lineWidth = sw; ctx.strokeStyle = OL; ctx.strokeText(s, x, y); } ctx.fillStyle = col; ctx.fillText(s, x, y); }
function blob(x, y, r) { ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * PI); ctx.fill(); }
function rect(x, y, w, h, fill, lw = 3) { ctx.beginPath(); ctx.rect(x, y, w, h); fs(fill, lw); }
function glowC(x, y, r, rgb, a) { const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`); ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); }
function guy(x, y, s, p, col, dk, t) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(0, -G); solve(p); drawFigure(p, col, dk, t); ctx.restore(); return p; }
const YOU = (x, y, s, p, t) => guy(x, y, s, p, RED_C, RED_D, t), JAY = (x, y, s, p, t) => guy(x, y, s, p, BLUE_C, BLUE_D, t);
const GREY = (x, y, s, p, t) => guy(x, y, s, p, '#6a7088', '#454a5e', t);
function stars(t, n = 120, a = 1) { for (let i = 0; i < n; i++) { const tw = 0.5 + 0.5 * Math.sin(t * (1 + 2 * hash(i + 5)) + i); ctx.fillStyle = `rgba(220,230,255,${a * (0.25 + 0.6 * tw * hash(i + 9))})`; blob(hash(i) * W, hash(i + 3) * H * 0.7, 0.6 + 1.3 * hash(i + 11)); } }
function chip(s, x, y, col = '#ffcf33', size = 22, bg = 'rgba(8,10,20,.82)') { ctx.font = FNT(size); const w = ctx.measureText(s).width + 28; ctx.fillStyle = bg; roundRect(x - w / 2, y - size * 0.8, w, size * 1.6, size * 0.8); ctx.fill(); ctx.strokeStyle = col; ctx.lineWidth = 3; ctx.stroke(); txt(s, x, y + 1, size, col, 'center', 0); }
const popK = (t, t0, d = 0.25) => t < t0 ? 0 : outBack(clamp((t - t0) / d));
function popAt(t, t0, x, y, fn, d) { const k = popK(t, t0, d); if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.scale(k, k); fn(); ctx.restore(); }
function shake(a, t) { if (a > 0) ctx.translate(a * Math.sin(t * 91), a * Math.cos(t * 73)); }
function vignette(a = 0.55) { const g = ctx.createRadialGradient(W / 2, H / 2, 240, W / 2, H / 2, 620); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${a})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
const lineK = (id, a = 0, b = 1) => k => 0;
const prog = (t, id) => clamp((t - ls(id)) / (le(id) - ls(id)));

// ---------------------------------------------------------------- darkness with light holes (torch cones, candles)
const dk = document.createElement('canvas'); let dg = dk.getContext('2d');
function darkness(a, lights = [], tint = '3,5,14') {
  if (dk.width !== cv.width || dk.height !== cv.height) { dk.width = cv.width; dk.height = cv.height; dg = dk.getContext('2d'); }
  dg.setTransform(1, 0, 0, 1, 0, 0); dg.globalCompositeOperation = 'source-over'; dg.clearRect(0, 0, dk.width, dk.height); dg.fillStyle = `rgba(${tint},${a * 0.82})`; dg.fillRect(0, 0, dk.width, dk.height);
  dg.globalCompositeOperation = 'destination-out'; dg.setTransform(SC, 0, 0, SC, 0, 0);
  for (const L of lights) {
    if (L.cone) { const [x, y] = L.at, ang = L.ang, len = L.len || 420, sp = L.sp || 0.32; const g = dg.createRadialGradient(x, y, 0, x, y, len); g.addColorStop(0, 'rgba(0,0,0,1)'); g.addColorStop(0.7, 'rgba(0,0,0,.85)'); g.addColorStop(1, 'rgba(0,0,0,0)');
      dg.fillStyle = g; dg.beginPath(); dg.moveTo(x, y); dg.arc(x, y, len, ang - sp, ang + sp); dg.closePath(); dg.fill(); }
    const r = L.r || 90, k = L.k ?? 1, g = dg.createRadialGradient(L.at[0], L.at[1], 0, L.at[0], L.at[1], r); g.addColorStop(0, `rgba(0,0,0,${k})`); g.addColorStop(1, 'rgba(0,0,0,0)'); dg.fillStyle = g; dg.fillRect(L.at[0] - r, L.at[1] - r, 2 * r, 2 * r);
  }
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(dk, 0, 0); ctx.restore();
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; for (const L of lights) if (L.warm) glowC(L.at[0], L.at[1], (L.r || 90) * 0.8, L.warm, 0.18); ctx.restore();
}
const flick = t => 0.85 + 0.15 * Math.sin(t * 13) * Math.sin(t * 7.3);

// ---------------------------------------------------------------- props
function torch(x, y, ang, s = 1) { ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s); ctx.beginPath(); roundRect(-26, -7, 30, 14, 4); fs('#3a3f55', 2.5); ctx.beginPath(); ctx.moveTo(4, -9); ctx.lineTo(14, -12); ctx.lineTo(14, 12); ctx.lineTo(4, 9); ctx.closePath(); fs('#5a607a', 2.5); ctx.fillStyle = '#fff6c8'; ctx.fillRect(13, -10, 3, 20); ctx.restore(); }
function candle(x, y, t, s = 1) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.beginPath(); roundRect(-6, -26, 12, 26, 3); fs('#f4ecd8', 2); const f = flick(t); ctx.fillStyle = '#ffb347'; ctx.beginPath(); ctx.ellipse(0, -34, 4.5 * f, 9 * f, 0, 0, 2 * PI); ctx.fill(); ctx.fillStyle = '#fff3c0'; ctx.beginPath(); ctx.ellipse(0, -32, 2, 5, 0, 0, 2 * PI); ctx.fill(); ctx.restore(); }
function phoneProp(x, y, ang, s = 1, lit = 1) { ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s); ctx.beginPath(); roundRect(-9, -16, 18, 32, 4); fs('#1a1c26', 2); if (lit) { ctx.fillStyle = 'rgba(160,200,255,.9)'; ctx.fillRect(-6, -12, 12, 24); } ctx.restore(); }
function room(t, o = {}) {   // the apartment: kitchen on the left, door in the middle, window on the right
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#2a3354'); g.addColorStop(1, '#1a2038'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.strokeStyle = 'rgba(255,255,255,.04)'; ctx.lineWidth = 2; for (let x = 0; x < W; x += 48) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, G); ctx.stroke(); }   // wallpaper lines
  ctx.fillStyle = '#2e2620'; ctx.fillRect(0, G, W, H - G); ctx.fillStyle = '#3a3028'; for (let x = 0; x < W; x += 120) ctx.fillRect(x, G, 2, H - G); ctx.fillStyle = OL; ctx.fillRect(0, G - 3, W, 6);
  // kitchen: counter, stove with pot, fridge
  rect(40, G - 210, 92, 210, '#d8dce6'); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(40, G - 130); ctx.lineTo(132, G - 130); ctx.stroke(); ctx.fillStyle = '#8a90a0'; ctx.fillRect(118, G - 190, 6, 40); ctx.fillRect(118, G - 115, 6, 40);
  if (o.fridgeOpen) { ctx.fillStyle = '#fff8d8'; ctx.fillRect(44, G - 206, 84, 74); }
  rect(140, G - 92, 160, 92, '#4a4f66'); rect(132, G - 100, 176, 12, '#6a7088'); rect(196, G - 128, 44, 30, '#8a90a0'); ctx.fillStyle = '#5a607a'; ctx.fillRect(236, G - 122, 26, 5);
  if (o.pan) for (let i = 0; i < 3; i++) { const q = (t * 0.7 + i / 3) % 1; ctx.fillStyle = `rgba(255,255,255,${0.25 * (1 - q)})`; blob(218 + 8 * Math.sin(i + t * 2), G - 135 - q * 50, 8 + 8 * q); }
  rect(150, G - 300, 140, 70, '#3a4058'); ctx.fillStyle = '#2a2f40'; ctx.fillRect(218, G - 230, 4, 8);   // cupboard
  // door
  rect(420, G - 250, 120, 250, '#5a3a2a'); ctx.fillStyle = '#d8b04a'; blob(522, G - 120, 6); ctx.strokeStyle = 'rgba(0,0,0,.35)'; ctx.lineWidth = 2; ctx.strokeRect(436, G - 234, 88, 100); ctx.strokeRect(436, G - 120, 88, 104);
  // ceiling lamp
  ctx.strokeStyle = '#1a1c26'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(360, 0); ctx.lineTo(360, 60); ctx.stroke(); ctx.beginPath(); ctx.moveTo(330, 84); ctx.quadraticCurveTo(360, 48, 390, 84); ctx.closePath(); fs(o.lampOn ? '#ffe9a8' : '#3a3f55');
  // window with the city
  const wx = 640, wy = 70, ww = 260, wh = 230; ctx.save(); ctx.beginPath(); ctx.rect(wx, wy, ww, wh); ctx.clip();
  const sk = ctx.createLinearGradient(0, wy, 0, wy + wh); sk.addColorStop(0, o.dawn ? '#5a6a8a' : '#0a1028'); sk.addColorStop(1, o.dawn ? '#c8a080' : '#1e2850'); ctx.fillStyle = sk; ctx.fillRect(wx, wy, ww, wh); if (!o.dawn) stars(t, 30, 0.6);
  for (let i = 0; i < 8; i++) { const bx = wx + i * 34 - 6, bh = 70 + 100 * hash(i + 40); rect(bx, wy + wh - bh, 32, bh, '#141a30', 2); const on = o.city === undefined ? 1 : o.city(i);
    for (let r = 0; r < bh / 18 - 1; r++) for (let c = 0; c < 2; c++) if (hash(i * 13 + r * 3 + c) < 0.55) { ctx.fillStyle = on > 0.5 ? 'rgba(255,214,120,.9)' : 'rgba(30,34,50,.9)'; ctx.fillRect(bx + 6 + c * 12, wy + wh - bh + 8 + r * 18, 7, 9); } }
  ctx.restore(); ctx.strokeStyle = '#c8ccd8'; ctx.lineWidth = 8; ctx.strokeRect(wx, wy, ww, wh); ctx.beginPath(); ctx.moveTo(wx + ww / 2, wy); ctx.lineTo(wx + ww / 2, wy + wh); ctx.stroke(); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.strokeRect(wx - 5, wy - 5, ww + 10, wh + 10);
  // sofa
  rect(620, G - 70, 260, 70, '#4a3a5a'); rect(610, G - 110, 30, 110, '#4a3a5a'); rect(860, G - 110, 30, 110, '#4a3a5a');
}
// HUD: day, clock and phone battery
const CLOCK = { a: '7:45 PM', b: '8:10 PM', c: '8:40 PM', d: '9:05 PM', e: '10:30 PM', f: '11:20 PM', g: '12:00 AM', k: '8:00 AM' };
function hud(t) { const l = lineAt(t), id = l[0], c = id[0]; if (!(c in CLOCK)) return; let clock = CLOCK[c]; if (id === 'g3' || id === 'g4') clock = '12:40 AM'; if (id === 'k4' || id === 'k5') clock = '1:15 PM';
  const bat = c === 'k' ? 9 : c === 'a' ? 14 : c === 'b' ? 13 : c === 'c' || c === 'd' ? 12 : 11;
  ctx.save(); ctx.fillStyle = 'rgba(6,8,18,.75)'; roundRect(16, 14, 196, 54, 12); ctx.fill(); ctx.strokeStyle = '#ffcf33'; ctx.lineWidth = 2.5; ctx.stroke();
  txt('DAY 1', 30, 30, 14, '#ffcf33', 'left', 0); txt(clock, 30, 52, 22, '#fff', 'left', 0);
  ctx.translate(150, 41); ctx.beginPath(); roundRect(0, -9, 34, 18, 4); ctx.strokeStyle = '#fff'; ctx.lineWidth = 2; ctx.stroke(); ctx.fillStyle = '#fff'; ctx.fillRect(35, -4, 3, 8); ctx.fillStyle = bat < 10 ? '#ff4a4a' : '#ffcf33'; ctx.fillRect(3, -6, 28 * bat / 100 + 2, 12); txt(bat + '%', 17, 19, 11, '#fff', 'center', 0); ctx.restore(); }

// ---------------------------------------------------------------- captions (bottom, from the narration)
const HL = /(\d[\d,.:]*\s*(?:%|PM|AM|percent|liters|hours|days|million)?|carbon monoxide|Milky Way|water|cash|flashlight|a plan|text|Jay|A to go|B to stay|Day 3)/g;
function captions(t) { const c = CAPS.find(c => t >= c[0] && t < c[1]); if (!c) return; const k = seg(t, c[0], c[0] + 0.12, lin);
  ctx.save(); ctx.globalAlpha = k; ctx.font = FNT(30, 800); const s = c[2]; const parts = []; let last = 0; s.replace(HL, (m, _g, off) => { parts.push([s.slice(last, off), 0]); parts.push([m, 1]); last = off + m.length; return m; }); parts.push([s.slice(last), 0]);
  const w = parts.reduce((a, p) => a + ctx.measureText(p[0]).width, 0); let x = W / 2 - w / 2; const y = H - 40;
  ctx.fillStyle = 'rgba(5,7,15,.6)'; roundRect(W / 2 - w / 2 - 18, y - 26, w + 36, 52, 14); ctx.fill();
  ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round'; for (const [p, h] of parts) { ctx.lineWidth = 7; ctx.strokeStyle = OL; ctx.strokeText(p, x, y); ctx.fillStyle = h ? '#ffcf33' : '#fff'; ctx.fillText(p, x, y); x += ctx.measureText(p).width; } ctx.restore(); }

// ---------------------------------------------------------------- poses
function holdTorch(x, f, face, o = {}) { const p = standPose(x, f, Object.assign({ face }, o)); p.hands = [Hrel(p, 34, 42), Hrel(p, 22, 50)]; return p; }
function info(t, title, col = '#ffcf33') { const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#0e1630'); g.addColorStop(1, '#05070f'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.strokeStyle = 'rgba(120,150,220,.07)'; ctx.lineWidth = 1; for (let x = 0; x < W; x += 40) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); } for (let y = 0; y < H; y += 40) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
  if (title) txt(title, W / 2, 62, 34, col); }
function bigNum(s, x, y, t, t0, col = '#ffcf33', size = 64, sub) { popAt(t, t0, x, y, () => { txt(s, 0, 0, size, col, 'center', 10); if (sub) txt(sub, 0, size * 0.75, 20, '#c8d4ff', 'center', 5, 800); }); }

// ---------------------------------------------------------------- scenes
const CUT = EV.CUT;
function sApt(t) {   // cooking, then the lights die
  const off = t >= CUT, fl = t > CUT - 0.5 && t < CUT && Math.sin(t * 70) > 0.2;
  room(t, { lampOn: !off && !fl, pan: true, city: () => 1 });
  const p = standPose(0, -1, { face: off ? 'shock' : 'happy' }); p.hands = [Hrel(p, 40, 10), Hrel(p, 30, 30)]; YOU(280, G, 1.0, p, t);
  if (!off) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; glowC(360, 90, 380, '255,220,150', fl ? 0.05 : 0.22); ctx.restore(); }
  else darkness(0.9, [{ at: [218, G - 115], r: 40, k: 0.5 }, { at: [770, 185], r: 160, k: 0.6 }]);
  if (off) { const k = 1 - seg(t, CUT, CUT + 0.25, lin); ctx.fillStyle = `rgba(0,0,0,${k})`; ctx.fillRect(0, 0, W, H); }
}
function sWindow(t) {   // looking out: the city goes dark, block by block
  const q = prog(t, 'h2'); room(t, { city: i => (i / 8 > q * 1.6 - 0.2 ? 1 : 0) });
  const p = standPose(0, 1, { face: 'shock' }); YOU(700, G, 1.0, p, t); phoneProp(730, G - 110, -0.3, 1, 1);
  darkness(0.88, [{ at: [770, 185], r: 200, k: 0.75 }, { at: [732, G - 112], r: 50, k: 0.6 }]);
}
const LAND = (() => { const b = [[180, 260], [240, 150], [360, 110], [480, 140], [600, 100], [720, 150], [800, 230], [780, 330], [690, 400], [560, 420], [470, 380], [340, 420], [230, 390], [160, 330]], o = []; for (let i = 0; i < b.length; i++) { const p = b[i], q = b[(i + 1) % b.length]; for (let k = 0; k < 6; k++) { const f = k / 6; o.push([lerp(p[0], q[0], f) + 10 * Math.sin(i * 7 + k * 2.1), lerp(p[1], q[1], f) + 10 * Math.cos(i * 5 + k * 1.7)]); } } return o; })();
function sMap(t) {   // an imagined country seen from space: every city light goes out
  ctx.fillStyle = '#03050d'; ctx.fillRect(0, 0, W, H); stars(t, 120, 0.7);
  ctx.beginPath(); LAND.forEach((p, i) => i ? ctx.lineTo(p[0], p[1] + 10) : ctx.moveTo(p[0], p[1] + 10)); ctx.closePath(); fs('#121a30', 3); ctx.save(); ctx.strokeStyle = 'rgba(120,170,255,.35)'; ctx.lineWidth = 8; ctx.stroke(); ctx.restore();
  const q = seg(t, ls('h3') + 0.6, ls('h3') + 3.2, lin);
  for (let i = 0; i < 160; i++) { const x = 190 + hash(i) * 600, y = 130 + hash(i + 1) * 280; if (!ctx.isPointInPath(x, y)) continue; const on = hash(i + 2) > q; ctx.fillStyle = on ? `rgba(255,210,120,${0.6 + 0.4 * hash(i + 3)})` : 'rgba(40,46,70,.8)'; blob(x, y, on ? 1.5 + 2.5 * hash(i + 4) : 1.5); if (on && hash(i + 5) > 0.85) glowC(x, y, 26, '255,200,110', 0.3); }
  if (q > 0.5) popAt(t, ls('h3') + 2.0, W / 2, 60, () => chip('NATIONWIDE BLACKOUT', 0, 0, '#ff4a4a', 28));
}
function sTitle(t) { ctx.fillStyle = '#04060c'; ctx.fillRect(0, 0, W, H); const u = t - ls('h4');
  const p = holdTorch(0, 1, 'fear'); YOU(300, 470, 1.1, p, t); torch(300 + 44, 470 - 104, -0.25, 1.1);
  darkness(0.92, [{ at: [352, 362], cone: 1, ang: -0.25, len: 560, sp: 0.22 }]);
  const fl = u < 0.6 ? (Math.sin(u * 60) > 0 ? 1 : 0.2) : 1; ctx.save(); ctx.globalAlpha = fl; txt('THE BLACKOUT', 620, 230, 76, '#fff', 'center', 12); txt('DAY 1: THE FIRST 24 HOURS', 620, 300, 28, '#ffcf33', 'center', 7); ctx.restore(); }
function sDark(t) {   // standing still in the dark; later, a real flashlight
  room(t, { city: () => 0 }); const id = lineAt(t)[0], lit = id === 'a5' && t > ls('a5') + 1.2;
  const p = lit ? holdTorch(0, 1, 'proud') : standPose(0, 1, { face: 'squint' }); YOU(330, G, 1.05, p, t);
  if (lit) { torch(374, G - 116, -0.2, 1.05); darkness(0.86, [{ at: [384, G - 120], cone: 1, ang: -0.2, len: 560, sp: 0.3 }]); }
  else { darkness(0.94, [{ at: [770, 185], r: 120, k: 0.4 }]); ctx.fillStyle = '#fff'; blob(339, G - 104, 3); blob(351, G - 104, 3); }
  if (id === 'a5') popAt(t, ls('a5') + 1.4, 700, 420, () => chip('SAVE THE PHONE', 0, 0, '#ffcf33', 24));
}
function sEyes(t) { info(t, 'YOUR EYES IN THE DARK'); const q = seg(t, ls('a2') + 0.3, le('a2') - 0.5);
  ctx.save(); ctx.translate(330, 290); ctx.beginPath(); ctx.ellipse(0, 0, 170, 100, 0, 0, 2 * PI); fs('#f4f0e6', 5); ctx.save(); ctx.clip(); ctx.beginPath(); ctx.arc(0, 0, 78, 0, 2 * PI); fs('#4a7ab8', 4); ctx.fillStyle = '#05070f'; blob(0, 0, lerp(18, 60, q)); ctx.fillStyle = '#fff'; blob(-24, -26, 12); ctx.restore(); ctx.restore();
  ctx.save(); ctx.translate(720, 290); ctx.strokeStyle = 'rgba(255,255,255,.15)'; ctx.lineWidth = 16; ctx.beginPath(); ctx.arc(0, 0, 90, 0, 2 * PI); ctx.stroke(); ctx.strokeStyle = '#ffcf33'; ctx.beginPath(); ctx.arc(0, 0, 90, -PI / 2, -PI / 2 + 2 * PI * q); ctx.stroke(); txt(Math.round(20 * q) + ' MIN', 0, 0, 40, '#fff'); ctx.restore();
  popAt(t, ls('a2') + 0.5, 330, 430, () => chip('PUPILS OPEN WIDE', 0, 0, '#7fd4ff', 20)); }
function phoneUI(t, id) {   // the phone, full screen
  ctx.fillStyle = '#05060c'; ctx.fillRect(0, 0, W, H); glowC(W / 2, 270, 380, '120,160,255', 0.18);
  const x = W / 2 - 130, y = 20, w = 260, h = 470; ctx.beginPath(); roundRect(x - 12, y - 12, w + 24, h + 24, 36); fs('#14161f', 4); ctx.save(); ctx.beginPath(); roundRect(x, y, w, h, 26); ctx.clip();
  const lp = id !== 'a3' && !(id === 'a4' && t < ls('a4') + 3.2), br = id === 'a3' ? 1 : id === 'a4' ? 1 - 0.6 * seg(t, ls('a4') + 1.8, ls('a4') + 2.8) : 0.45;
  const g = ctx.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, `rgba(40,70,140,${br})`); g.addColorStop(1, `rgba(20,30,70,${br})`); ctx.fillStyle = '#05070f'; ctx.fillRect(x, y, w, h); ctx.fillStyle = g; ctx.fillRect(x, y, w, h);
  const bat = id[0] === 'b' ? 13 : 14; txt(id[0] === 'b' ? '8:10' : '7:45', x + 30, y + 26, 16, '#fff', 'left', 0); ctx.strokeStyle = '#fff'; ctx.lineWidth = 2; ctx.strokeRect(x + w - 62, y + 18, 30, 15); ctx.fillStyle = lp ? '#ffcf33' : '#ff4a4a'; ctx.fillRect(x + w - 60, y + 20, 26 * bat / 100 + 2, 11); txt(bat + '%', x + w - 70, y + 26, 13, '#fff', 'right', 0);
  if (id === 'a3' || id === 'a4') { txt(id === 'a3' ? 'FLASHLIGHT' : 'SETTINGS', x + w / 2, y + 90, 22, '#fff', 'center', 0);
    if (id === 'a3') { ctx.beginPath(); ctx.arc(x + w / 2, y + 230, 60, 0, 2 * PI); fs('#fff6c8', 4); torch(x + w / 2 - 6, y + 230, -PI / 2, 2); bigNum('14%', x + w / 2, y + 370, t, ls('a3') + 2.2, '#ff4a4a', 56); }
    else { const row = (yy, label, on, t0) => { txt(label, x + 24, yy, 18, '#fff', 'left', 0); ctx.beginPath(); roundRect(x + w - 80, yy - 14, 56, 28, 14); ctx.fillStyle = t > t0 ? (on ? '#ffcf33' : '#3a3f55') : '#3a3f55'; ctx.fill(); ctx.fillStyle = '#fff'; blob(x + w - (t > t0 && on ? 38 : 66), yy, 11); };
      txt('Brightness', x + 24, y + 150, 18, '#fff', 'left', 0); ctx.fillStyle = '#3a3f55'; ctx.fillRect(x + 24, y + 176, w - 48, 8); ctx.fillStyle = '#fff'; ctx.fillRect(x + 24, y + 176, (w - 48) * br, 8); blob(x + 24 + (w - 48) * br, y + 180, 11);
      txt('Apps open: ' + (t > ls('a4') + 2.8 ? 0 : 7), x + 24, y + 240, 18, '#fff', 'left', 0); row(y + 300, 'Low Power Mode', 1, ls('a4') + 3.2); } }
  if (id === 'b1') { txt('Mum', x + w / 2, y + 130, 34, '#fff', 'center', 0); const f = t > ls('b1') + 1.2; txt(f ? 'Call Failed' : 'Calling...', x + w / 2, y + 175, 20, f ? '#ff6a6a' : '#c8d4ff', 'center', 0); ctx.beginPath(); ctx.arc(x + w / 2, y + 380, 34, 0, 2 * PI); fs('#e8413c', 3); }
  if (id === 'b3') { txt('Mum', x + w / 2, y + 70, 22, '#fff', 'center', 0); const k = popK(t, ls('b3') + 1.6); if (k > 0) { ctx.save(); ctx.translate(x + w - 30, y + 200); ctx.scale(k, k); ctx.beginPath(); roundRect(-190, -40, 190, 80, 18); fs('#2f7fe0', 0); txt("I'm okay. Power's out.", -95, -12, 15, '#fff', 'center', 0); txt('Love you ❤️', -95, 14, 15, '#fff', 'center', 0); ctx.restore(); }
    if (t > le('b3') - 0.6) txt('Delivered', x + w - 30, y + 260, 13, '#c8d4ff', 'right', 0); }
  ctx.restore();
}
function sPhone(t) { phoneUI(t, lineAt(t)[0]); if (lineAt(t)[0] === 'a4') popAt(t, ls('a4') + 0.4, 160, 120, () => chip('RULE 1', 0, 0, '#ffcf33', 28)); }
function sTower(t) { ctx.fillStyle = '#060a18'; ctx.fillRect(0, 0, W, H); stars(t, 80, 0.6); ctx.fillStyle = '#0c1020'; ctx.fillRect(0, 440, W, 100);
  ctx.strokeStyle = '#8a90a0'; ctx.lineWidth = 5; const tx = 480; ctx.beginPath(); ctx.moveTo(tx - 60, 440); ctx.lineTo(tx, 120); ctx.lineTo(tx + 60, 440); ctx.stroke(); for (let i = 1; i < 6; i++) { const y = 440 - i * 55, hw = 60 * (1 - i * 55 / 320); ctx.beginPath(); ctx.moveTo(tx - hw, y); ctx.lineTo(tx + hw, y + 55); ctx.moveTo(tx + hw, y); ctx.lineTo(tx - hw, y + 55); ctx.stroke(); }
  rect(tx - 30, 120, 18, 40, '#c8ccd8', 2); rect(tx + 12, 120, 18, 40, '#c8ccd8', 2);
  rect(tx + 90, 380, 70, 60, '#3a3f55'); ctx.strokeStyle = '#fff'; ctx.lineWidth = 2; ctx.strokeRect(tx + 108, 396, 34, 18); ctx.fillStyle = '#5dff9a'; ctx.fillRect(tx + 110, 398, 20, 14); txt('BACKUP', tx + 125, 428, 11, '#fff', 'center', 0);
  for (let i = 0; i < 30; i++) { const a = hash(i) * 2 * PI, d = 180 + 220 * ((t * 0.5 + hash(i + 1)) % 1), x = tx + Math.cos(a) * d * 1.6, y = 200 + Math.sin(a) * d * 0.6; phoneProp(x, y, 0, 0.8, 1); ctx.strokeStyle = 'rgba(255,90,90,.5)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(lerp(x, tx, 0.5), lerp(y, 150, 0.5)); ctx.stroke(); }
  popAt(t, ls('b2') + 2.5, 790, 110, () => chip('NETWORK JAMMED', 0, 0, '#ff4a4a', 24)); }
function sDoor(t) { const id = lineAt(t)[0]; room(t, { city: () => 0 });
  // the door is open; Jay in the hall with a candle
  ctx.fillStyle = '#0a0b12'; ctx.fillRect(420, G - 250, 120, 250); const jp = standPose(0, -1, { face: id === 'c4' ? 'shock' : 'fear' }); jp.hands = [Hrel(jp, 30, 10), Hrel(jp, 10, 40)]; JAY(478, G, 0.95, jp, t); candle(456, G - 104, t);
  const yp = holdTorch(0, 1, id === 'c4' ? 'shock' : 'neutral'); YOU(330, G, 1.0, yp, t); torch(372, G - 112, 0.05);
  darkness(0.88, [{ at: [456, G - 140], r: 140, k: 0.9, warm: '255,180,90' }, { at: [380, G - 112], cone: 1, ang: 0.05, len: 300, sp: 0.25 }]);
  if (id === 'c2') { const icons = [['TRAFFIC LIGHTS', ls('c2') + 1.0], ['CARD MACHINES', ls('c2') + 2.4], ['GAS PUMPS', ls('c2') + 3.6]]; icons.forEach(([s, t0], i) => popAt(t, t0, 760, 140 + i * 60, () => chip('✕ ' + s, 0, 0, '#ff6a6a', 20))); }
  if (id === 'c4') popAt(t, ls('c4') + 0.4, W / 2, 140, () => txt('WATER.', 0, 0, 80, '#7fd4ff', 'center', 12)); }
function sGas(t) { info(t, 'NO POWER = NO...', '#ff6a6a'); const items = [['GAS PUMPS', '⛽'], ['ATMS', '🏧'], ['CARD MACHINES', '💳'], ['WATER PUMPS', '💧']];
  items.forEach(([s, e], i) => { const t0 = ls('c3') + 0.4 + i * 1.1, x = 150 + i * 220; popAt(t, t0, x, 270, () => { ctx.beginPath(); roundRect(-90, -100, 180, 200, 22); fs('#16203a', 3); txt(e, 0, -20, 64, '#fff', 'center', 0); txt(s, 0, 60, 18, '#fff', 'center', 5); ctx.strokeStyle = '#ff4a4a'; ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(-60, -80); ctx.lineTo(60, 40); ctx.stroke(); }); }); }
function bathroom(t, fill = 0) { const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#2a3a4a'); g.addColorStop(1, '#1a2430'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.strokeStyle = 'rgba(255,255,255,.06)'; ctx.lineWidth = 2; for (let y = 0; y < G; y += 40) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); } for (let x = 0; x < W; x += 40) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, G); ctx.stroke(); }
  ctx.fillStyle = '#2e3440'; ctx.fillRect(0, G, W, H - G);
  ctx.beginPath(); ctx.moveTo(380, G - 140); ctx.lineTo(860, G - 140); ctx.lineTo(840, G); ctx.lineTo(400, G); ctx.closePath(); fs('#f0f2f6', 4);
  ctx.save(); ctx.beginPath(); ctx.moveTo(392, G - 128); ctx.lineTo(848, G - 128); ctx.lineTo(830, G - 10); ctx.lineTo(410, G - 10); ctx.closePath(); ctx.clip(); ctx.fillStyle = '#c8ccd8'; ctx.fillRect(380, G - 140, 480, 140); ctx.fillStyle = 'rgba(80,160,230,.85)'; ctx.fillRect(380, G - 10 - 118 * fill, 480, 140); ctx.restore();
  rect(800, G - 190, 14, 56, '#8a90a0', 2); rect(780, G - 196, 50, 12, '#8a90a0', 2); }
function sBath(t) { const id = lineAt(t)[0];
  const fill = id === 'd1' ? 0 : id === 'd3' ? 0.15 + 0.6 * prog(t, 'd3') : 0.9; bathroom(t, fill);
  const run = id !== 'd1' || t > ls('d1') + 1.2; if (run) { ctx.fillStyle = 'rgba(120,190,255,.85)'; ctx.fillRect(803, G - 134, 8, 124 - 118 * fill); }
  if (id === 'd3') { const items = ['pot', 'bottle', 'jug', 'bottle', 'pot', 'jug']; items.forEach((s, i) => { const t0 = ls('d3') + 2 + i * 0.4; popAt(t, t0, 60 + i * 52, G - 4, () => { const h = s === 'bottle' ? 60 : s === 'jug' ? 50 : 36, w = s === 'bottle' ? 20 : s === 'jug' ? 34 : 44; rect(-w / 2, -h, w, h, 'rgba(200,220,240,.5)', 2); ctx.fillStyle = 'rgba(80,160,230,.85)'; ctx.fillRect(-w / 2 + 2, -h * 0.75, w - 4, h * 0.75 - 2); }); }); }
  const p = holdTorch(0, 1, id === 'd5' ? 'grin' : 'focus'); YOU(id === 'd3' ? 330 : 700, G, 1.0, p, t); torch((id === 'd3' ? 330 : 700) + 42, G - 112, id === 'd3' ? 0.4 : 0.6);
  if (id === 'd5') { const jp = standPose(0, -1, { face: 'laugh' }); jp.hands = [Hrel(jp, 14, 44), Hrel(jp, 20, 40)]; JAY(250, G, 0.95, jp, t); candle(228, G - 104, t); }
  darkness(0.84, [{ at: [id === 'd3' ? 372 : 742, G - 112], cone: 1, ang: id === 'd3' ? 0.4 : 0.6, len: 420, sp: 0.35 }, ...(id === 'd5' ? [{ at: [228, G - 140], r: 130, warm: '255,180,90' }] : [])]);
  if (id === 'd1') popAt(t, ls('d1') + 2.8, W / 2, 110, () => chip('FOR NOW...', 0, 0, '#7fd4ff', 28)); }
function sWtower(t) { const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#0a1028'); g.addColorStop(1, '#1e2850'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); stars(t, 80, 0.6);
  ctx.fillStyle = '#121a2e'; ctx.beginPath(); ctx.moveTo(0, 400); ctx.quadraticCurveTo(220, 250, 420, 330); ctx.quadraticCurveTo(700, 430, W, 420); ctx.lineTo(W, H); ctx.lineTo(0, H); ctx.fill();
  const lvl = 1 - 0.85 * seg(t, ls('d2') + 4, le('d2') - 0.5); const tx = 220, ty = 140;
  ctx.strokeStyle = '#8a90a0'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(tx - 40, 290); ctx.lineTo(tx - 20, 200); ctx.moveTo(tx + 40, 290); ctx.lineTo(tx + 20, 200); ctx.stroke();
  ctx.beginPath(); ctx.ellipse(tx, ty + 30, 70, 70, 0, 0, 2 * PI); fs('#c8ccd8', 4); ctx.save(); ctx.beginPath(); ctx.ellipse(tx, ty + 30, 66, 66, 0, 0, 2 * PI); ctx.clip(); ctx.fillStyle = '#4fa4ff'; ctx.fillRect(tx - 70, ty + 100 - 132 * lvl, 140, 140); ctx.restore(); txt('WATER', tx, ty + 30, 16, '#fff', 'center', 4);
  ctx.strokeStyle = '#4fa4ff'; ctx.lineWidth = 8; ctx.setLineDash([16, 12]); ctx.lineDashOffset = -t * 60 * lvl; ctx.beginPath(); ctx.moveTo(tx, 290); ctx.quadraticCurveTo(tx + 80, 440, 560, 440); ctx.lineTo(820, 440); ctx.stroke(); ctx.setLineDash([]);
  for (let i = 0; i < 4; i++) { const hx = 560 + i * 90; rect(hx - 30, 380, 60, 50, '#3a4058'); ctx.beginPath(); ctx.moveTo(hx - 36, 380); ctx.lineTo(hx, 352); ctx.lineTo(hx + 36, 380); ctx.closePath(); fs('#5a3a2a'); }
  popAt(t, ls('d2') + 1.4, 420, 160, () => chip('GRAVITY ↓', 0, 0, '#7fd4ff', 24));
  if (t > ls('d2') + 4.5) { popAt(t, ls('d2') + 4.5, 760, 200, () => { rect(-40, -30, 80, 60, '#3a3f55'); txt('PUMP', 0, 0, 16, '#fff', 'center', 0); ctx.strokeStyle = '#ff4a4a'; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(-34, -24); ctx.lineTo(34, 24); ctx.moveTo(34, -24); ctx.lineTo(-34, 24); ctx.stroke(); }); } }
function sInfoWater(t) { info(t, 'HOW MUCH WATER?', '#7fd4ff'); const t0 = ls('d4');
  const p = standPose(0, 1, { face: 'happy' }); YOU(230, 420, 1.0, p, t);
  popAt(t, t0 + 1.0, 420, 300, () => { rect(-36, -70, 72, 110, 'rgba(120,190,255,.85)', 3); rect(-14, -86, 28, 18, '#c8ccd8', 2); txt('4 L', 0, -10, 30, '#fff', 'center', 6); });
  bigNum('4 LITERS / DAY', 680, 220, t, t0 + 1.4, '#7fd4ff', 50, 'drinking + staying clean');
  popAt(t, t0 + 4.5, 680, 380, () => chip('BATHTUB = DAYS OF WATER', 0, 0, '#5dff9a', 24)); }
function sKitchen(t) { const id = lineAt(t)[0]; room(t, { city: () => 0, fridgeOpen: false });
  const p = id === 'e4' ? sitPose(0, 1, { face: 'happy' }) : holdTorch(0, -1, id === 'e1' ? 'focus' : 'neutral'); if (id === 'e1') p.hands[1] = Hrel(p, 50, -30);
  if (id === 'e4') { rect(560, G - 60, 60, 60, '#5a3a2a'); YOU(600, G, 1.0, p, t); ctx.beginPath(); ctx.ellipse(650, G - 66, 26, 8, 0, 0, 2 * PI); fs('#f4f0e6', 2); ctx.fillStyle = '#e8c070'; blob(645, G - 70, 8); blob(655, G - 70, 7); rect(670, G - 74, 26, 8, '#5aa040', 2); candle(700, G - 60, t); }
  else { YOU(190, G, 1.0, p, t); torch(190 - 42, G - 112, PI + 0.1); }
  darkness(0.86, id === 'e4' ? [{ at: [700, G - 100], r: 180, warm: '255,180,90' }] : [{ at: [150, G - 114], cone: 1, ang: PI + 0.5, len: 220, sp: 0.4 }, { at: [100, G - 170], r: 90, k: 0.8 }]);
  if (id === 'e1') popAt(t, ls('e1') + 2.4, 300, 150, () => txt('WAIT.', 0, 0, 54, '#ff6a6a', 'center', 10));
  if (id === 'e3') { ['1. FRESH FOOD FIRST', '2. CANS + DRY FOOD LATER', '3. OPEN THE DOOR ONCE'].forEach((s, i) => popAt(t, ls('e3') + 1 + i * 1.3, 700, 140 + i * 56, () => chip(s, 0, 0, i < 2 ? '#5dff9a' : '#ffcf33', 20))); } }
function sInfoFridge(t) { info(t, 'THE FRIDGE CLOCK', '#7fd4ff'); const t0 = ls('e2'), open = t < t0 + 2.6;
  ctx.save(); ctx.translate(250, 300); rect(-90, -170, 180, 330, '#e8ecf4', 4); ctx.strokeStyle = OL; ctx.beginPath(); ctx.moveTo(-90, -60); ctx.lineTo(90, -60); ctx.stroke(); txt('FREEZER', 0, -115, 16, '#3a4058', 'center', 0); txt('FRIDGE', 0, 40, 16, '#3a4058', 'center', 0);
  if (open) { ctx.fillStyle = 'rgba(160,220,255,.5)'; for (let i = 0; i < 6; i++) { const q = (t * 0.8 + i / 6) % 1; blob(90 + q * 160, 40 + 30 * Math.sin(i * 2 + t * 3), 10 + q * 26); } txt('COLD AIR OUT', 190, -10, 18, '#7fd4ff', 'center', 5); }
  ctx.restore(); bigNum('4 HOURS', 650, 230, t, t0 + 3.2, '#ffcf33', 60, 'closed fridge'); bigNum('2 DAYS', 650, 380, t, t0 + 5.2, '#7fd4ff', 60, 'full freezer'); }
function sCold(t) { const id = lineAt(t)[0]; room(t, { city: () => 0 }); const q = id === 'f1' ? prog(t, 'f1') : 1;
  if (id === 'f5') { for (const [x, who] of [[300, 0], [500, 1]]) { const p = standPose(0, who ? -1 : 1, { face: 'happy' }); p.hands = [Hrel(p, 10, 30), Hrel(p, 16, 26)]; (who ? JAY : YOU)(x, G, 1.0, p, t); ctx.save(); ctx.fillStyle = who ? 'rgba(40,90,170,.85)' : 'rgba(170,50,50,.85)'; ctx.beginPath(); roundRect(x - 30, G - 168, 60, 90, 22); ctx.fill(); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.stroke(); for (let k = 0; k < 3; k++) { ctx.strokeStyle = 'rgba(255,255,255,.25)'; ctx.beginPath(); ctx.moveTo(x - 26, G - 150 + k * 24); ctx.lineTo(x + 26, G - 150 + k * 24); ctx.stroke(); } ctx.restore(); }
    candle(400, G - 4, t, 1.2); darkness(0.82, [{ at: [400, G - 50], r: 260, warm: '255,180,90' }]); ['LAYER 3: JACKET', 'LAYER 2: HOODIE', 'LAYER 1: T-SHIRT'].forEach((s, i) => popAt(t, ls('f5') + 3 + i * 0.7, 760, 150 + i * 54, () => chip(s, 0, 0, '#ffcf33', 18))); return; }
  const p = standPose(0, 1, { face: 'fear' }); p.hands = [Hrel(p, 14, 10), Hrel(p, 10, 14)]; YOU(330 + 2 * Math.sin(t * 40), G, 1.0, p, t);
  for (let i = 0; i < 3; i++) { const qq = (t * 0.7 + i / 3) % 1; ctx.fillStyle = `rgba(220,230,255,${0.4 * (1 - qq)})`; blob(355 + qq * 30, G - 112 - qq * 20, 5 + qq * 10); }
  darkness(0.88, [{ at: [770, 185], r: 140, k: 0.4 }, { at: [350, G - 110], r: 110, k: 0.5 }]);
  ctx.save(); ctx.translate(800, 380); rect(-12, -120, 24, 130, '#f2f4f8'); ctx.fillStyle = '#4fb4ff'; ctx.fillRect(-6, -10 - 100 * lerp(0.6, 0.2, q), 12, 100 * lerp(0.6, 0.2, q) + 10); ctx.beginPath(); ctx.arc(0, 14, 18, 0, 2 * PI); fs('#4fb4ff'); ctx.restore(); }
function sStove(t) { const id = lineAt(t)[0]; room(t, { city: () => 0 });
  const jp = standPose(0, 1, { face: id === 'f3' ? 'shock' : 'grin' }); jp.hands = [Hrel(jp, 36, 30), Hrel(jp, 30, 34)]; JAY(460, G, 1.0, jp, t);
  rect(500, G - 40, 50, 40, '#5a607a', 2); const f = flick(t); ctx.fillStyle = '#4fa4ff'; ctx.beginPath(); ctx.ellipse(525, G - 52, 12 * f, 14 * f, 0, 0, 2 * PI); ctx.fill(); ctx.fillStyle = '#ffb347'; ctx.beginPath(); ctx.ellipse(525, G - 58, 6, 10, 0, 0, 2 * PI); ctx.fill();
  const yp = holdTorch(0, 1, id === 'f3' ? 'fear' : 'neutral'); YOU(280, G, 1.0, yp, t); torch(322, G - 112, 0.15);
  darkness(0.85, [{ at: [525, G - 60], r: 150, warm: '255,170,80' }, { at: [330, G - 112], cone: 1, ang: 0.15, len: 300, sp: 0.25 }]);
  if (id === 'f3') { const a = 0.5 + 0.5 * Math.sin(t * 9); ctx.fillStyle = `rgba(200,0,0,${0.25 * a})`; ctx.fillRect(0, 0, W, H); popAt(t, ls('f3') + 0.2, W / 2, 120, () => { txt('⚠ DEADLY MISTAKE', 0, 0, 54, '#ff4a4a', 'center', 10); }); } }
function sInfoCO(t) { info(t, 'CARBON MONOXIDE (CO)', '#ff6a6a'); const t0 = ls('f4');
  [['STOVES', 0], ['GRILLS', 1], ['GENERATORS', 2]].forEach(([s, i]) => popAt(t, t0 + 0.3 + i * 0.9, 180 + i * 300, 170, () => chip(s, 0, 0, '#ffcf33', 24)));
  const q = seg(t, t0 + 3, le('f4'), lin); ctx.save(); ctx.globalAlpha = 0.45; for (let i = 0; i < 26; i++) { const x = 80 + ((hash(i) * 800 + t * 30 * (0.5 + hash(i + 1))) % 800), y = 470 - q * 220 * hash(i + 2) - 20 * Math.sin(t + i); ctx.fillStyle = '#9aa0b8'; blob(x, y, 20 + 20 * hash(i + 3)); } ctx.restore();
  const p = lyingPose(0, { face: 'sleep' }); YOU(480, 430, 0.9, p, t);
  if (t > t0 + 3.5) txt('NO SMELL. NO COLOR.', W / 2, 260, 30, '#fff');
  popAt(t, le('f4') - 1.2, W / 2, 330, () => chip('NO FLAMES INDOORS', 0, 0, '#ff4a4a', 30)); }
function sNight(t) { const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#04060e'); g.addColorStop(1, '#101830'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); stars(t, 160, 0.9);
  ctx.fillStyle = '#e8ecf4'; blob(800, 90, 26); for (let i = 0; i < 12; i++) { const bx = i * 84 - 10, bh = 120 + 180 * hash(i + 60); rect(bx, 440 - bh, 76, bh, '#0c1020', 2); for (let r = 0; r < bh / 26 - 1; r++) for (let c = 0; c < 3; c++) { ctx.fillStyle = 'rgba(30,34,50,.9)'; ctx.fillRect(bx + 10 + c * 22, 440 - bh + 12 + r * 26, 10, 12); } }
  ctx.fillStyle = '#0a0c16'; ctx.fillRect(0, 440, W, 100); for (let x = 80; x < W; x += 260) { ctx.fillStyle = '#1a1e2e'; ctx.fillRect(x, 300, 6, 140); ctx.fillRect(x, 298, 30, 6); }
  popAt(t, ls('g1') + 0.6, W / 2, 120, () => txt('12:00 AM', 0, 0, 50, '#fff', 'center', 10)); }
function sSky(t) { const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#02030a'); g.addColorStop(1, '#0c1430'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); stars(t, 400, 1);
  ctx.save(); ctx.translate(W / 2, 200); ctx.rotate(-0.35); const k = seg(t, ls('g2'), ls('g2') + 2.5); for (let i = 0; i < 260; i++) { const x = (hash(i + 500) - 0.5) * 1300, y = (hash(i + 600) - 0.5) * 120 * (0.4 + hash(i + 700)); ctx.fillStyle = `rgba(230,220,255,${k * 0.6 * hash(i + 800)})`; blob(x, y, 0.8 + 1.5 * hash(i + 900)); }
  const gg = ctx.createLinearGradient(0, -80, 0, 80); gg.addColorStop(0, 'rgba(160,140,220,0)'); gg.addColorStop(0.5, `rgba(200,180,240,${0.18 * k})`); gg.addColorStop(1, 'rgba(160,140,220,0)'); ctx.fillStyle = gg; ctx.fillRect(-700, -80, 1400, 160); ctx.restore();
  for (let i = 0; i < 12; i++) { const bx = i * 84 - 10, bh = 80 + 120 * hash(i + 60); rect(bx, H - bh, 76, bh, '#05070f', 2); }
  if (t > ls('g2b')) { popAt(t, ls('g2b') + 0.8, 760, 360, () => chip('LOS ANGELES, 1994', 0, 0, '#ffcf33', 22)); popAt(t, ls('g2b') + 4.5, 760, 410, () => chip('"WHAT IS THAT CLOUD?"', 0, 0, '#c8d4ff', 20)); }
  popAt(t, ls('g2') + 1.5, 260, 120, () => chip('THE MILKY WAY', 0, 0, '#c8b4ff', 24)); }
function sUnplug(t) { info(t, 'UNPLUG EVERYTHING'); const q = seg(t, ls('g3') + 1.0, ls('g3') + 1.6, outQ);
  rect(380, 200, 200, 150, '#e8ecf4', 4); ctx.fillStyle = OL; ctx.fillRect(440, 250, 12, 30); ctx.fillRect(508, 250, 12, 30);
  ctx.save(); ctx.translate(-q * 220, 0); rect(410, 240, 140, 60, '#3a3f55', 3); ctx.strokeStyle = '#3a3f55'; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(410, 270); ctx.quadraticCurveTo(300, 270, 200, 400); ctx.stroke(); ctx.restore();
  if (t > ls('g3') + 2.4) { ctx.strokeStyle = '#ffcf33'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(700, 160); ctx.lineTo(660, 250); ctx.lineTo(700, 250); ctx.lineTo(650, 360); ctx.stroke(); chip('POWER SURGE', 700, 400, '#ffcf33', 22); } }
function sSleep(t) { room(t, { city: () => 0 }); const p = lyingPose(0, { face: 'sleep' }); YOU(760, G - 66, 0.85, p, t); ctx.fillStyle = 'rgba(170,50,50,.9)'; ctx.beginPath(); ctx.ellipse(740, G - 90, 60, 16, 0, 0, 2 * PI); ctx.fill();
  darkness(0.8, [{ at: [770, 185], r: 200, k: 0.6 }, { at: [760, G - 90], r: 160, k: 0.55 }]); for (let i = 0; i < 3; i++) { const q = (t * 0.5 + i / 3) % 1; txt('z', 720 - q * 40, G - 120 - q * 80, 18 + 14 * q, `rgba(255,255,255,${1 - q})`, 'center', 0); } }
function sMorning(t) { room(t, { city: () => 0, dawn: 1 }); ctx.fillStyle = 'rgba(40,50,80,.45)'; ctx.fillRect(0, 0, W, H);
  const p = standPose(0, 1, { face: 'yawn' }); p.hands = [Hrel(p, 30, -10), Hrel(p, 10, 50)]; YOU(500, G, 1.0, p, t); phoneProp(536, G - 120, -0.2, 1.2, 1);
  popAt(t, ls('k1') + 2.6, 500, 140, () => txt('9%', 0, 0, 70, '#ff4a4a', 'center', 10)); }
function street(t, day = 1) { const g = ctx.createLinearGradient(0, 0, 0, 400); g.addColorStop(0, day ? '#6a7a9a' : '#0b1230'); g.addColorStop(1, day ? '#b8a890' : '#2a2f5a'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, 400);
  for (let i = 0; i < 10; i++) { const bx = i * 100 - 20, bh = 140 + 120 * hash(i + 70); rect(bx, 400 - bh, 92, bh, ['#5a6078', '#6a6070', '#585e70'][i % 3], 2); for (let r = 0; r < bh / 30 - 1; r++) for (let c = 0; c < 3; c++) { ctx.fillStyle = 'rgba(30,34,50,.7)'; ctx.fillRect(bx + 12 + c * 26, 400 - bh + 14 + r * 30, 12, 16); } }
  ctx.fillStyle = '#3a3e4e'; ctx.fillRect(0, 400, W, 140); ctx.fillStyle = '#4a4e5e'; ctx.fillRect(0, 400, W, 24); ctx.fillStyle = '#d8c84a'; for (let x = 0; x < W; x += 120) ctx.fillRect(x, 490, 60, 5); }
function car(x, y, s, col) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.beginPath(); roundRect(-80, -50, 160, 36, 10); fs(col); ctx.beginPath(); ctx.moveTo(-46, -50); ctx.lineTo(-28, -80); ctx.lineTo(34, -80); ctx.lineTo(52, -50); ctx.closePath(); fs(col);
  ctx.fillStyle = '#9ac4e8'; ctx.fillRect(-24, -74, 24, 20); ctx.fillRect(6, -74, 24, 20); ctx.fillStyle = '#1a1c26'; blob(-46, -14, 18); blob(46, -14, 18); ctx.fillStyle = '#8a90a0'; blob(-46, -14, 7); blob(46, -14, 7); ctx.restore(); }
function sCar(t) { const id = lineAt(t)[0]; street(t, 1); car(560, 480, 1.4, '#2f6ab0');
  for (let i = 0; i < 4; i++) { const q = (t * 0.6 + i / 4) % 1; ctx.fillStyle = `rgba(200,200,210,${0.4 * (1 - q)})`; blob(420 - q * 80, 470 - q * 20, 8 + q * 18); }
  const jp = standPose(0, 1, { face: 'grin' }); JAY(700, 480, 1.0, jp, t); const yp = standPose(0, 1, { face: id === 'k3' ? 'fear' : 'happy' }); yp.hands = [Hrel(yp, 30, 10), Hrel(yp, 20, 20)]; YOU(300, 480, 1.0, yp, t); phoneProp(330, 480 - 110, 0, 1.1, 1);
  ctx.strokeStyle = '#1a1c26'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(334, 480 - 96); ctx.quadraticCurveTo(420, 460, 500, 440); ctx.stroke();
  if (id === 'k2') popAt(t, ls('k2') + 4.2, W / 2, 110, () => chip('OUTSIDE ONLY. NEVER IN A GARAGE.', 0, 0, '#ff6a6a', 24));
  if (id === 'k3') { for (let i = 0; i < 3; i++) { const q = (t * 1.2 + i / 3) % 1; ctx.strokeStyle = `rgba(255,207,51,${1 - q})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(560, 400, 20 + q * 60, -2.4, -0.7); ctx.stroke(); } popAt(t, ls('k3') + 1.4, W / 2, 110, () => chip('📻 "MASSIVE GRID FAILURE"', 0, 0, '#ffcf33', 26)); } }
function sShop(t) { street(t, 1); rect(560, 220, 300, 180, '#7a3a2a'); rect(580, 270, 120, 130, '#1a1c26'); rect(720, 270, 120, 80, '#9ac4e8'); rect(560, 196, 300, 34, '#c8302a'); txt('CORNER SHOP', 710, 214, 20, '#fff', 'center', 0);
  popAt(t, ls('k4') + 2.6, 780, 310, () => { rect(-56, -26, 112, 52, '#fff6d8', 3); txt('CASH ONLY', 0, 2, 17, '#c8302a', 'center', 0); });
  for (let i = 0; i < 7; i++) { const p = standPose(0, 1, { face: i % 2 ? 'frown' : 'neutral' }); GREY(520 - i * 62, 480, 0.85, p, t + i); }
  const yp = standPose(0, 1, { face: 'frown' }); yp.hands = [Hrel(yp, 30, 0), Hrel(yp, 30, 4)]; YOU(80, 480, 0.9, yp, t); if (t > ls('k4') + 4) popAt(t, ls('k4') + 4, 120, 240, () => chip('WALLET: $0', 0, 0, '#ff6a6a', 20)); }
function sLesson(t) { info(t, 'DAY 1 LESSON'); const items = [['💧', 'WATER'], ['💵', 'CASH'], ['🔦', 'FLASHLIGHT'], ['📋', 'A PLAN']]; const t0 = ls('k5') + 3.6;
  items.forEach(([e, s], i) => popAt(t, t0 + i * 0.6, 150 + i * 220, 280, () => { ctx.beginPath(); roundRect(-90, -100, 180, 200, 22); fs('#16203a', 3); txt(e, 0, -20, 64, '#fff', 'center', 0); txt(s, 0, 60, 22, '#5dff9a', 'center', 5); })); }
function sReal(t) { const id = lineAt(t)[0]; info(t, id === 'r1' ? 'THIS HAS HAPPENED' : '', '#ff6a6a');
  if (id === 'r1') { popAt(t, ls('r1') + 2.0, 260, 270, () => { ctx.beginPath(); roundRect(-180, -110, 360, 220, 20); fs('#16203a', 3); txt('2003', 0, -50, 54, '#ffcf33', 'center', 8); txt('50 MILLION PEOPLE', 0, 10, 24, '#fff', 'center', 5); txt('US & CANADA', 0, 50, 20, '#c8d4ff', 'center', 5); });
    popAt(t, ls('r1') + 6.4, 700, 270, () => { ctx.beginPath(); roundRect(-180, -110, 360, 220, 20); fs('#16203a', 3); txt('2025', 0, -50, 54, '#ffcf33', 'center', 8); txt('SPAIN & PORTUGAL', 0, 10, 24, '#fff', 'center', 5); txt('DARK IN SECONDS', 0, 50, 20, '#c8d4ff', 'center', 5); }); }
  else { stars(t, 80, 0.7); popAt(t, ls('r2') + 2.0, W / 2, 260, () => { txt('BUT WHAT IF', 0, -30, 50, '#fff', 'center', 10); txt('THIS ONE DOESN\'T?', 0, 34, 56, '#ff4a4a', 'center', 10); }); } }
function sChoice(t) { const id = lineAt(t)[0];
  if (id === 'z1' || id === 'z1b') { room(t, { city: () => 0, dawn: 1 }); ctx.fillStyle = 'rgba(30,40,70,.4)'; ctx.fillRect(0, 0, W, H); ctx.fillStyle = '#0a0b12'; ctx.fillRect(420, G - 250, 120, 250);
    const jp = standPose(0, -1, { face: 'shock', lean: -0.1 }); jp.hands = [Hrel(jp, 40, -40), Hrel(jp, 30, 20)]; JAY(478 + 3 * Math.sin(t * 30), G, 0.95, jp, t); const yp = standPose(0, 1, { face: 'fear' }); YOU(330, G, 1.0, yp, t);
    popAt(t, ls('z1') + 0.4, 600, 120, () => chip('3:00 PM', 0, 0, '#ffcf33', 24)); return; }
  // the split: A go to the school / B stay home
  ctx.save(); ctx.beginPath(); ctx.rect(0, 0, W / 2, H); ctx.clip(); street(t, 1); rect(80, 210, 320, 190, '#8a6a4a'); rect(80, 190, 320, 30, '#5a3a2a'); txt('SCHOOL', 240, 206, 20, '#fff', 'center', 0); rect(210, 300, 60, 100, '#2a2030');
    for (let i = 0; i < 8; i++) { const p = standPose(0, i % 2 ? 1 : -1, { face: 'frown' }); GREY(40 + i * 56, 480 + (i % 2) * 14, 0.7, p, t + i); } const jp = standPose(0, 1, { face: 'grin' }); JAY(330, 500, 0.85, jp, t); ctx.restore();
  ctx.save(); ctx.beginPath(); ctx.rect(W / 2, 0, W / 2, H); ctx.clip(); ctx.translate(W / 2 - 300, 0); room(t, { city: () => 0 }); ctx.restore();
  ctx.save(); ctx.beginPath(); ctx.rect(W / 2, 0, W / 2, H); ctx.clip(); const yp = standPose(0, -1, { face: 'squint' }); YOU(760, G, 1.0, yp, t); rect(860, G - 60, 70, 60, 'rgba(120,190,255,.6)'); ctx.fillStyle = 'rgba(0,0,0,.35)'; ctx.fillRect(W / 2, 0, W / 2, H); ctx.restore();
  ctx.fillStyle = OL; ctx.fillRect(W / 2 - 3, 0, 6, H);
  txt('A: GO', W / 4, 70, 56, '#ffcf33', 'center', 10); txt('B: STAY', W * 3 / 4, 70, 56, '#7fd4ff', 'center', 10);
  if (id === 'z3') popAt(t, ls('z3') + 0.2, W / 2, 150, () => chip('COMMENT A OR B 👇', 0, 0, '#fff', 28));
  if (t > le('z3') + 0.5) { ctx.fillStyle = `rgba(0,0,0,${seg(t, le('z3') + 0.5, le('z3') + 1.3) * 0.75})`; ctx.fillRect(0, 0, W, H); popAt(t, le('z3') + 1.0, W / 2, 250, () => { txt('NEXT: DAY 3', 0, -20, 60, '#fff', 'center', 10); txt('YOUR VOTE DECIDES', 0, 40, 26, '#ffcf33', 'center', 6); }); }
}
const SC_FN = { apt: sApt, window: sWindow, map: sMap, title: sTitle, dark: sDark, eyes: sEyes, phone: sPhone, tower: sTower, door: sDoor, gas: sGas, bath: sBath, wtower: sWtower, info_water: sInfoWater, kitchen: sKitchen, info_fridge: sInfoFridge, cold: sCold, stove: sStove, info_co: sInfoCO, night: sNight, sky: sSky, unplug: sUnplug, sleep: sSleep, morning: sMorning, car: sCar, shop: sShop, lesson: sLesson, real: sReal, choice: sChoice };
let lastScene = null;
function frame(T) {
  const t = Math.min(T, END); ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  const l = lineAt(t), s = l[1]; ctx.save(); const z = 1 + 0.03 * clamp((t - l[2]) / 8); ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-W / 2, -H / 2);   // slow push-in on every line
  if (s === 'apt' && Math.abs(t - CUT) < 0.4) shake(6, t); if (s === 'stove' && l[0] === 'f3') shake(3, t);
  SC_FN[s](t); ctx.restore();
  // quick fade on scene changes
  const i = LINES.indexOf(l); if (i > 0 && LINES[i - 1][1] !== s) { const q = t - (l[2] - 0.3); if (q >= 0 && q < 0.25) { ctx.fillStyle = `rgba(0,0,0,${0.8 * (1 - q / 0.25)})`; ctx.fillRect(0, 0, W, H); } }
  vignette(0.4); hud(t); captions(t);
}
//@SOUND
function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t >= 0 && t < END) fn(T0 + t, ...a); };
  // the fridge/house hum until the cut, then silence and a dark drone
  for (let t = 0; t < CUT; t += 1) { tone(T0 + t, 50, 1.1, { type: 'sawtooth', gain: 0.02, lp: 200, a: 0.05 }); }
  at(CUT, tone, 120, 0.6, { f2: 30, gain: 0.5 }); at(CUT, noise, 0.3, { type: 'lowpass', f: 400, gain: 0.4 });
  const half = 0.42, prog = [[110, 131, 165], [87, 110, 131], [98, 123, 147], [82, 104, 123]];
  for (let t = CUT + 1.5, i = 0; t < END - 0.3; t += half, i++) tone(T0 + t, prog[Math.floor(i / 8) % 4][[0, 1, 2, 1][i % 4]] * 2, half * 1.8, { type: 'triangle', gain: 0.022 });
  for (let t = CUT + 0.5; t < END - 0.5; t += 3) { tone(T0 + t, 55, 3.6, { type: 'sawtooth', gain: 0.026, lp: 260, a: 1 }); tone(T0 + t, 82.4, 3.6, { type: 'triangle', gain: 0.016, a: 1 }); }
  for (const l of LINES) { const i = LINES.indexOf(l); if (i > 0 && LINES[i - 1][1] !== l[1]) at(l[2] - 0.3, SFX.whoosh, 0.25); }
  at(ls('a3') + 0.8, tone, 1800, 0.05, { type: 'square', gain: 0.05 }); at(ls('a5') + 1.2, tone, 1400, 0.05, { type: 'square', gain: 0.06 });
  for (let k = 0; k < 2; k++) { at(ls('b1') + 1.2 + k * 2.2, tone, 480, 0.2, { type: 'square', gain: 0.05 }); at(ls('b1') + 1.45 + k * 2.2, tone, 380, 0.3, { type: 'square', gain: 0.05 }); }
  at(ls('b3') + 1.6, SFX.pop || SFX.tip); at(ls('c1'), SFX.thud); at(ls('c1') + 0.45, SFX.thud);
  at(ls('d1') + 1.2, noise, 2.5, { type: 'bandpass', f: 2500, q: 0.5, gain: 0.12, a: 0.2 }); at(ls('d3'), noise, le('d3') - ls('d3'), { type: 'bandpass', f: 2200, q: 0.5, gain: 0.12, a: 0.2 });
  for (let t = SCN0('cold'); t < SCN0('night'); t += 2) at(t, noise, 2.4, { type: 'bandpass', f: 400, q: 0.6, gain: 0.06, a: 0.8 });
  at(ls('f3'), SFX.crash); at(ls('f3'), tone, 220, 0.8, { type: 'sawtooth', f2: 110, gain: 0.06, lp: 900 });
  at(ls('g3') + 1.2, SFX.pop || SFX.tip); at(ls('k3'), noise, 2.5, { type: 'bandpass', f: 1500, q: 0.8, gain: 0.1 });
  for (let t = ls('k4'); t < le('k4'); t += 0.5) at(t, noise, 0.6, { type: 'bandpass', f: 600, q: 0.7, gain: 0.05 });
  at(ls('z1'), SFX.thud); at(ls('z1') + 0.25, SFX.thud); at(ls('z1') + 0.5, SFX.thud); at(ls('z2'), SFX.ding); at(le('z3') + 1.0, SFX.whoosh, 0.4);
}
function SCN0(sc) { for (const l of LINES) if (l[1] === sc) return l[2]; return 0; }
