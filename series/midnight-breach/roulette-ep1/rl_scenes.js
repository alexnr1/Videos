
// ======================================================= scenes, shot list, captions
const WI = {}; WORDS.forEach(w => WI[w.c + ':' + w.i] = w);
const wt = (c, i) => WI[c + ':' + i].a, we = (c, i) => WI[c + ':' + i].b;
const easeIO = k => { k = clamp(k); return k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
function cam(x, y, z, r = 0) { ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.rotate(r); ctx.translate(-x, -y); }
const camL = (a, b, k) => [lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k)];
let SHAKE = 0;

// --------------------------------------------------------------- shared backdrops
function sky(y0 = 0, y1 = 620) { const g = ctx.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, '#04060f'); g.addColorStop(0.6, '#0d1636'); g.addColorStop(1, '#1d2a55'); ctx.fillStyle = g; ctx.fillRect(-600, y0 - 400, 1800, y1 - y0 + 400);
  for (let i = 0; i < 40; i++) { ctx.fillStyle = `rgba(220,230,255,${0.2 + 0.4 * hash(i + 2)})`; blob(-200 + hash(i) * 1000, y0 - 300 + hash(i + 1) * 600, 0.6 + 1.2 * hash(i + 3) ** 3); }
  ctx.fillStyle = 'rgba(40,52,90,.5)'; for (let k = 0; k < 3; k++) { ctx.beginPath(); ctx.ellipse(-100 + k * 360, y0 + 120 + 40 * k, 260, 40, 0, 0, 2 * PI); ctx.fill(); } }
function skyline(y, sc = 1, seed = 1, lit = 1) { ctx.fillStyle = '#0a1024'; let x = -400; let i = 0;
  while (x < 1000) { const w = (40 + 70 * hash(i + seed)) * sc, h = (60 + 160 * hash(i * 3 + seed)) * sc; ctx.fillRect(x, y - h, w, h + 400);
    if (lit) for (let r = 0; r < h / 22 - 1; r++) for (let c = 0; c < w / 16 - 1; c++) if (hash(i * 31 + r * 7 + c + seed) > 0.86) { ctx.fillStyle = 'rgba(255,200,110,.55)'; ctx.fillRect(x + 8 + c * 16, y - h + 10 + r * 22, 6 * sc, 9 * sc); ctx.fillStyle = '#0a1024'; }
    x += w + 6; i++; } }
function lampPost(x, gy, h, on, t, num, flick = 0, armDir = -1) { const hx = x + armDir * 46;
  ctx.fillStyle = '#1b2030'; ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.fillRect(x - 5, gy - h, 10, h); ctx.strokeRect(x - 5, gy - h, 10, h);
  line(x, gy - h, hx, gy - h - 10, OL, 9); line(x, gy - h, hx, gy - h - 10, '#1b2030', 5);
  const f = on * (flick ? (Math.sin(t * 37) > -0.7 ? 1 : 0.35) : 1);
  poly([[hx - 18, gy - h - 8], [hx + 18, gy - h - 8], [hx + 10, gy - h + 6], [hx - 10, gy - h + 6]], '#222838', OL, 2.5);
  ctx.fillStyle = f > 0.05 ? `rgba(255,214,140,${0.4 + 0.6 * f})` : '#2a2e3a'; ell(hx, gy - h + 7, 10, 4); ctx.fill();
  if (f > 0.05) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createLinearGradient(0, gy - h, 0, gy); g.addColorStop(0, `rgba(255,200,120,${0.28 * f})`); g.addColorStop(1, `rgba(255,200,120,${0.06 * f})`); ctx.fillStyle = g;
    ctx.beginPath(); ctx.moveTo(hx - 9, gy - h + 8); ctx.lineTo(hx + 9, gy - h + 8); ctx.lineTo(hx + 90, gy); ctx.lineTo(hx - 90, gy); ctx.fill(); glow(hx, gy - h + 6, 60, '255,210,140', 0.5 * f); ctx.restore();
    ctx.fillStyle = `rgba(255,200,120,${0.18 * f})`; ell(hx, gy + 4, 96, 14); ctx.fill(); }
  if (num) { poly([[x - 13, gy - h * 0.55 - 14], [x + 13, gy - h * 0.55 - 14], [x + 13, gy - h * 0.55 + 14], [x - 13, gy - h * 0.55 + 14]], '#d8d2c0', OL, 2.5); txt(String(num), x, gy - h * 0.55 + 1, 20, '#1a1a22'); }
}
function rain(t, k = 1, frozen = -1) { if (k <= 0) return; ctx.save(); ctx.strokeStyle = `rgba(190,210,255,${0.32 * k})`; ctx.lineWidth = 1.3; const tt = frozen >= 0 ? frozen : t;
  ctx.beginPath(); for (let i = 0; i < 150; i++) { const sp = 900 + 400 * hash(i), x = (hash(i * 3) * 700 - 80 + tt * 90) % 640 - 50, y = ((hash(i * 7) * 1100 + tt * sp) % 1100) - 70; ctx.moveTo(x, y); ctx.lineTo(x - 5, y + 24 + 10 * hash(i)); } ctx.stroke(); ctx.restore(); }
function splashes(t, y0, y1, k = 1) { ctx.strokeStyle = `rgba(200,220,255,${0.35 * k})`; ctx.lineWidth = 1.2; for (let i = 0; i < 26; i++) { const q = (t * 2.3 + hash(i)) % 1, x = hash(i + 9) * 560 - 10, y = lerp(y0, y1, hash(i + 4)); ctx.beginPath(); ctx.ellipse(x, y, 3 + 10 * q, 1 + 2.5 * q, 0, 0, 2 * PI); ctx.globalAlpha = 1 - q; ctx.stroke(); } ctx.globalAlpha = 1; }

// --------------------------------------------------------------- 1) the containment hall roulette
const CELLS = [['SPRING-HEELED JACK', 'jack'], ['BLACK SHUCK', 'dog'], ['LA LLORONA', 'veil'], ['THE MOTHMAN', 'moth'], ['BLOODY MARY', 'mirror'], ['KUCHISAKE-ONNA', 'open'], ['THE BELL WITCH', 'witch']];
const CW = 300, KCELL = 19, SPIN0 = 0.25, SPIN1 = 4.55;
const hallX = t => { const k = clamp((t - SPIN0) / (SPIN1 - SPIN0)); return lerp(1 * CW, KCELL * CW, 1 - Math.pow(1 - k, 3.2)); };
function cellArt(kind, cx, t, open) {
  const fy = 720; ctx.save();
  if (kind === 'open') { ctx.restore(); return; }
  ctx.fillStyle = '#05060a';
  if (kind === 'jack') { poly([[cx - 40, fy], [cx - 22, fy - 190], [cx + 22, fy - 190], [cx + 44, fy]], '#05060a'); blob(cx, fy - 214, 26); poly([[cx - 22, fy - 228], [cx - 30, fy - 262], [cx - 10, fy - 236]], '#05060a'); poly([[cx + 22, fy - 228], [cx + 30, fy - 262], [cx + 10, fy - 236]], '#05060a'); ctx.fillStyle = '#ff5a2a'; blob(cx - 9, fy - 216, 4); blob(cx + 9, fy - 216, 4); }
  if (kind === 'dog') { ell(cx, fy - 70, 80, 42); ctx.fill(); ell(cx + 70, fy - 110, 36, 30); ctx.fill(); for (const lx of [-50, -20, 30, 60]) ctx.fillRect(cx + lx, fy - 60, 14, 60); ctx.fillStyle = '#ff2a2a'; blob(cx + 78, fy - 116, 6); blob(cx + 94, fy - 114, 5); }
  if (kind === 'veil') { poly([[cx - 50, fy], [cx - 26, fy - 200], [cx + 26, fy - 200], [cx + 50, fy]], 'rgba(200,210,230,.35)'); ell(cx, fy - 214, 26, 30); ctx.fillStyle = 'rgba(220,225,240,.4)'; ctx.fill(); ctx.fillStyle = '#05060a'; blob(cx - 8, fy - 214, 4); blob(cx + 8, fy - 214, 4); }
  if (kind === 'moth') { for (const sg of [-1, 1]) poly([[cx, fy - 170], [cx + sg * 110, fy - 260 + 10 * Math.sin(t * 6)], [cx + sg * 90, fy - 120]], '#05060a'); ell(cx, fy - 120, 26, 90); ctx.fill(); ctx.fillStyle = '#ff2020'; blob(cx - 10, fy - 200, 7); blob(cx + 10, fy - 200, 7); }
  if (kind === 'mirror') { ctx.strokeStyle = '#7a6a4a'; ctx.lineWidth = 10; ell(cx, fy - 160, 60, 90); ctx.stroke(); ctx.fillStyle = 'rgba(120,20,30,.35)'; ctx.fill(); ctx.fillStyle = 'rgba(200,30,40,.6)'; for (let i = 0; i < 5; i++) ctx.fillRect(cx - 20 + i * 9, fy - 175, 5, 22 + 6 * hash(i)); }
  if (kind === 'witch') { poly([[cx - 60, fy], [cx - 10, fy - 170], [cx + 40, fy - 150], [cx + 60, fy]], '#05060a'); blob(cx, fy - 178, 24); ctx.fillStyle = '#8aff7a'; blob(cx - 7, fy - 180, 3); blob(cx + 7, fy - 180, 3); }
  ctx.restore();
}
function drawCell(i, t, land) {
  const [name, kind] = CELLS[i % CELLS.length], cx = i * CW, x0 = cx - 132, x1 = cx + 132, y0 = 250, y1 = 760, open = kind === 'open';
  const alarm = open ? 0.5 + 0.5 * Math.sin(t * 9) : 0;
  ctx.fillStyle = open ? '#1a0d12' : '#10141f'; ctx.fillRect(x0, y0, x1 - x0, y1 - y0);
  const g = ctx.createRadialGradient(cx, y0 + 30, 10, cx, y0 + 260, 330); g.addColorStop(0, open ? `rgba(255,40,40,${0.25 + 0.25 * alarm})` : 'rgba(170,200,255,.22)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(x0, y0, x1 - x0, y1 - y0);
  ctx.fillStyle = 'rgba(0,0,0,.35)'; for (let k = 0; k < 6; k++) ctx.fillRect(x0, y0 + 80 * k, x1 - x0, 2);
  cellArt(kind, cx, t, open);
  if (open) { ctx.fillStyle = '#0c0b10'; for (let k = 0; k < 7; k++) { ctx.save(); ctx.translate(cx - 40 + k * 13, 716); ctx.rotate(0.2 * (hash(k) - 0.5)); ctx.fillRect(0, 0, 40 + 20 * hash(k + 3), 2.5); ctx.restore(); }
    ctx.strokeStyle = 'rgba(220,220,230,.5)'; ctx.lineWidth = 2; for (let k = 0; k < 4; k++) { ctx.beginPath(); ctx.moveTo(cx + 60 + k * 9, 380); ctx.lineTo(cx + 40 + k * 9, 470); ctx.stroke(); } }
  // glass (open cell: glass slid aside)
  const gx = open ? x1 - 30 : x0; ctx.fillStyle = 'rgba(150,190,230,.10)'; ctx.fillRect(gx, y0, open ? 40 : x1 - x0, y1 - y0);
  ctx.strokeStyle = 'rgba(200,230,255,.25)'; ctx.lineWidth = 3; if (!open) { ctx.beginPath(); ctx.moveTo(x0 + 30, y0 + 40); ctx.lineTo(x0 + 110, y0 + 160); ctx.moveTo(x0 + 50, y0 + 30); ctx.lineTo(x0 + 140, y0 + 170); ctx.stroke(); }
  // frame + hazard stripes
  ctx.strokeStyle = OL; ctx.lineWidth = 6; ctx.strokeRect(x0, y0, x1 - x0, y1 - y0);
  for (const yy of [y0 - 26, y1]) { ctx.save(); ctx.beginPath(); ctx.rect(x0 - 10, yy, x1 - x0 + 20, 26); ctx.clip(); ctx.fillStyle = '#e8b81e'; ctx.fillRect(x0 - 10, yy, x1 - x0 + 20, 26); ctx.fillStyle = '#141414'; for (let s = -40; s < 300; s += 28) { ctx.beginPath(); ctx.moveTo(x0 + s, yy + 26); ctx.lineTo(x0 + s + 14, yy + 26); ctx.lineTo(x0 + s + 40, yy); ctx.lineTo(x0 + s + 26, yy); ctx.fill(); } ctx.restore(); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.strokeRect(x0 - 10, yy, x1 - x0 + 20, 26); }
  // name plate + status
  poly([[cx - 120, 182], [cx + 120, 182], [cx + 120, 214], [cx - 120, 214]], '#1c2130', OL, 3); txt(name, cx, 199, name.length > 15 ? 19 : 22, open ? '#ff4a4a' : '#d9dde8');
  const sc = open ? (alarm > 0.5 ? '#ff2a2a' : '#7a1010') : '#2aff6a'; ctx.fillStyle = sc; blob(cx, 156, 9); glow(cx, 156, 30, open ? '255,40,40' : '60,255,120', 0.5);
  txt(open ? 'BREACHED' : 'CONTAINED', cx, 790, 18, open ? '#ff4a4a' : '#6a7a8a');
}
function sceneHall(lt, d, p, t) {
  const hx = hallX(t), sp = t < SPIN1 ? Math.abs(hallX(t + 0.02) - hx) / 0.02 : 0, land = t >= SPIN1;
  const pz = land ? 1 + 0.45 * easeIO((t - SPIN1) / 0.9) + 0.06 * (t - SPIN1) : 1.06 - 0.06 * seg(t, 0, 0.5);
  ctx.save(); cam(hx, land ? lerp(480, 470, seg(t, SPIN1, SPIN1 + 1)) : 480, pz);
  ctx.fillStyle = '#0a0c14'; ctx.fillRect(hx - 800, -400, 1600, 1800);
  ctx.fillStyle = '#141824'; ctx.fillRect(hx - 800, 820, 1600, 600); ctx.strokeStyle = 'rgba(255,255,255,.04)'; ctx.lineWidth = 2; for (let x = Math.floor((hx - 800) / 80) * 80; x < hx + 800; x += 80) { ctx.beginPath(); ctx.moveTo(x, 820); ctx.lineTo(x + (x - hx) * 0.6, 1400); ctx.stroke(); }
  const i0 = Math.floor((hx - 700) / CW), i1 = Math.ceil((hx + 700) / CW);
  for (let i = Math.max(0, i0); i <= i1; i++) drawCell(i, t, land);
  for (let i = Math.max(0, i0); i <= i1; i++) { const lx = i * CW + CW / 2; ctx.fillStyle = '#1c2030'; ctx.fillRect(lx - 16, 120, 32, 720); glow(i * CW, 120, 160, '200,220,255', 0.12); }
  ctx.restore();
  // true motion blur: blend copies of the sharp frame along the motion (a 1/40 s shutter)
  const blurPx = sp * pz / 40 * SC; if (blurPx > 2) motionBlur(blurPx);

  // selector brackets (red danger highlight)
  if (!land || t < SPIN1 + 0.6) { const a = land ? 1 - seg(t, SPIN1 + 0.2, SPIN1 + 0.6) : 1, pulse = 1 + 0.03 * Math.sin(t * 20); ctx.save(); ctx.globalAlpha = a; ctx.strokeStyle = '#ff2a2a'; ctx.lineWidth = 7; ctx.translate(W / 2, 520); ctx.scale(pulse, pulse);
    for (const [sx, sy] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { ctx.beginPath(); ctx.moveTo(sx * 150, sy * 230 - sy * 40); ctx.lineTo(sx * 150, sy * 230); ctx.lineTo(sx * 150 - sx * 40, sy * 230); ctx.stroke(); } ctx.restore(); }
  if (land) { const q = t - SPIN1; if (q < 0.25) { ctx.fillStyle = `rgba(255,30,30,${0.5 * (1 - q / 0.25)})`; ctx.fillRect(0, 0, W, H); }
    ctx.fillStyle = `rgba(255,0,0,${0.08 + 0.08 * Math.sin(t * 9)})`; ctx.fillRect(0, 0, W, H);
    if (q > 0.15) stamp('ESCAPED', W / 2, 560, 64, -0.14, seg(t, SPIN1 + 0.15, SPIN1 + 0.35, outBack)); }
  header(t);
}
function header(t) { const k = 1 - seg(t, CLIP.n2 + 0.3, CLIP.n2 + 0.7); if (k <= 0) return; ctx.save(); ctx.globalAlpha = k;
  const s = 1 + 0.25 * (1 - seg(t, 0, 0.35, outQ)); ctx.translate(W / 2, 74); ctx.scale(s, s);
  ctx.fillStyle = 'rgba(0,0,0,.55)'; ctx.fillRect(-W, -70, 2 * W, 150);
  ctx.font = FA(54); const w1 = ctx.measureText('MIDNIGHT ').width, w2 = ctx.measureText('BREACH').width, x0 = -(w1 + w2) / 2;
  txt('MIDNIGHT ', x0, -10, 54, '#ffffff', 'left', 8); txt('BREACH', x0 + w1, -10, 54, '#ff2a2a', 'left', 8);
  ctx.fillStyle = '#d8141e'; ctx.beginPath(); roundRect(-150, 26, 300, 38, 6); ctx.fill(); txt('WHO GOT OUT TONIGHT?', 0, 46, 24, '#fff'); ctx.restore(); }
function stamp(s, x, y, size, a, k) { if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.rotate(a); const sc = lerp(2.2, 1, clamp(k)); ctx.scale(sc, sc); ctx.globalAlpha = clamp(k * 1.5);
  ctx.font = FA(size); const w = ctx.measureText(s).width + 36; ctx.strokeStyle = '#ff2a2a'; ctx.lineWidth = 7; ctx.strokeRect(-w / 2, -size * 0.62, w, size * 1.24); ctx.fillStyle = 'rgba(40,0,0,.45)'; ctx.fillRect(-w / 2, -size * 0.62, w, size * 1.24); txt(s, 0, 2, size, '#ff2a2a'); ctx.restore(); }

let MB = null;
function motionBlur(px) { if (!MB || MB.width !== cv.width || MB.height !== cv.height) { MB = document.createElement('canvas'); MB.width = cv.width; MB.height = cv.height; }
  const m = MB.getContext('2d'); m.setTransform(1, 0, 0, 1, 0, 0); m.clearRect(0, 0, MB.width, MB.height); m.drawImage(cv, 0, 0);
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); const N = Math.round(clamp(px / 5, 8, 48)); for (let i = 0; i < N; i++) { ctx.globalAlpha = 1 / (i + 1); ctx.drawImage(MB, (i / (N - 1) - 0.5) * px, 0); } ctx.restore(); }
// --------------------------------------------------------------- 2) case file + eyes in the dark
function sceneFile(lt, d, p, t) {
  ctx.fillStyle = '#07080d'; ctx.fillRect(0, 0, W, H); ctx.fillStyle = `rgba(255,0,0,${0.06 + 0.05 * Math.sin(t * 9)})`; ctx.fillRect(0, 0, W, H);
  const k = seg(lt, 0, 0.5, outBack); ctx.save(); ctx.translate(W / 2, 470 + (1 - k) * 600); ctx.rotate(-0.04 + 0.01 * Math.sin(t)); const s = 1 + 0.02 * lt; ctx.scale(s, s);
  poly([[-215, -300], [215, -300], [215, 300], [-215, 300]], '#d9cfb5', OL, 4); ctx.fillStyle = 'rgba(120,90,40,.15)'; ctx.fillRect(-215, 220, 430, 80);
  txt('CASE FILE 05', -190, -262, 28, '#2a2218', 'left'); txt('CLASS: HUNTER', 190, -262, 20, '#a01818', 'right');
  ctx.fillStyle = '#121620'; ctx.fillRect(-190, -232, 220, 280); ctx.save(); ctx.beginPath(); ctx.rect(-190, -232, 220, 280); ctx.clip(); glow(-80, -120, 160, '120,140,190', 0.35); drawHer(-80, 250, 1.3, { eyes: 'open', mask: 1 }, t); ctx.restore(); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.strokeRect(-190, -232, 220, 280);
  txt('NAME', 50, -220, 16, '#7a6a50', 'left'); txt('KUCHISAKE-ONNA', 50, -194, 21, '#1a1410', 'left');
  txt('ALSO', 50, -160, 16, '#7a6a50', 'left'); txt('THE SLIT-', 50, -136, 21, '#1a1410', 'left'); txt('MOUTHED WOMAN', 50, -112, 21, '#1a1410', 'left');
  txt('SEEN', 50, -78, 16, '#7a6a50', 'left'); txt('MASK, LONG COAT', 50, -54, 18, '#1a1410', 'left'); txt('SCISSORS', 50, -32, 18, '#1a1410', 'left');
  const k2 = seg(t, wt('n2', 6), wt('n2', 6) + 0.3); ctx.globalAlpha = k2; txt('PANIC: JAPAN, 1979', -190, 92, 30, '#1a1410', 'left'); ctx.globalAlpha = 1;
  txt('SHE ASKS ONE QUESTION.', -190, 140, 22, '#3a3024', 'left'); txt('ANSWER CAREFULLY.', -190, 172, 22, '#a01818', 'left');
  stamp('ESCAPED', 110, 236, 44, -0.18, seg(t, wt('n2', 13), wt('n2', 13) + 0.25, outBack));
  ctx.restore();
}
function sceneEyes(lt, d, p, t) { ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H); const k = seg(lt, 0.4, 1.6);
  ctx.save(); ctx.translate(W / 2, 470); const s = 3.6 + 0.25 * lt; ctx.scale(s, s); ctx.globalAlpha = k; glow(0, -20, 70, '90,110,160', 0.35);
  drawHerHead({ eyes: lt > 1.2 && lt < 1.32 ? 'narrow' : 'open', mask: 1 }, t); ctx.restore();
  ctx.fillStyle = `rgba(0,0,0,${0.55 - 0.3 * k})`; ctx.fillRect(0, 0, W, H); }

// --------------------------------------------------------------- 3) the bus stop
const TALLY = (t) => 0;
function busStop(t, o = {}) {
  sky(0, 640); skyline(640, 1, 3); ctx.fillStyle = 'rgba(30,40,70,.35)'; ctx.fillRect(-300, 520, 1200, 140);   // fog band
  // pavement + road
  ctx.fillStyle = '#1a2032'; ctx.fillRect(-300, 640, 1200, 120); ctx.fillStyle = '#2a3046'; ctx.fillRect(-300, 752, 1200, 12); ctx.fillStyle = '#10131c'; ctx.fillRect(-300, 764, 1200, 600);
  ctx.fillStyle = 'rgba(255,200,120,.10)'; ell(250, 800, 160, 22); ctx.fill();
  for (let x = -280; x < 900; x += 90) { ctx.fillStyle = 'rgba(230,230,200,.35)'; ctx.fillRect(x, 860, 46, 6); }
  ctx.strokeStyle = 'rgba(0,0,0,.25)'; ctx.lineWidth = 2; for (let x = -280; x < 900; x += 70) { ctx.beginPath(); ctx.moveTo(x, 640); ctx.lineTo(x - 20, 752); ctx.stroke(); }
  // next street light, far right
  lampPost(560, 700, 300, o.next ?? 1, t, 1, 0, -1);
  // shelter
  const L = 40, R = 340, top = 380, gy = 700;
  ctx.fillStyle = 'rgba(140,170,210,.10)'; ctx.fillRect(L, top + 20, R - L, gy - top - 20); ctx.strokeStyle = 'rgba(190,215,240,.35)'; ctx.lineWidth = 2; ctx.strokeRect(L, top + 20, R - L, gy - top - 60);
  if (o.tallies) { ctx.save(); ctx.globalAlpha = o.tallies; ctx.strokeStyle = 'rgba(230,235,245,.8)'; ctx.lineWidth = 1.6; for (let i = 0; i < 260; i++) { const tx = L + 10 + hash(i) * (R - L - 20), ty = top + 30 + hash(i + 50) * 220; for (let j = 0; j < 4; j++) { ctx.beginPath(); ctx.moveTo(tx + j * 4, ty); ctx.lineTo(tx + j * 4, ty + 12); ctx.stroke(); } ctx.beginPath(); ctx.moveTo(tx - 2, ty + 9); ctx.lineTo(tx + 15, ty + 3); ctx.stroke(); } ctx.restore(); }
  ctx.fillStyle = '#20263a'; ctx.strokeStyle = OL; ctx.lineWidth = 4; for (const px of [L, R]) { ctx.fillRect(px - 6, top, 12, gy - top); ctx.strokeRect(px - 6, top, 12, gy - top); }
  poly([[L - 30, top - 26], [R + 30, top - 26], [R + 30, top + 4], [L - 30, top + 4]], '#283048', OL, 4); txt('BUS STOP', (L + R) / 2, top - 11, 20, '#d9dde8');
  // timetable on the right post
  poly([[R - 64, 470], [R - 8, 470], [R - 8, 590], [R - 64, 590]], '#cfd3c4', OL, 3); ctx.fillStyle = 'rgba(0,0,0,.35)'; for (let r = 0; r < 9; r++) ctx.fillRect(R - 58, 480 + r * 11, 44, 3);
  ctx.strokeStyle = 'rgba(80,40,40,.8)'; ctx.lineWidth = 1.5; for (let r = 0; r < (o.lines ?? 2); r++) { ctx.beginPath(); ctx.moveTo(R - 58, 560 + r * 9); for (let k = 0; k < 8; k++) ctx.lineTo(R - 58 + k * 6, 560 + r * 9 + (k % 2 ? 3 : -2)); ctx.stroke(); }
  // bench
  ctx.fillStyle = '#4a3a2a'; ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.fillRect(80, 620, 200, 14); ctx.strokeRect(80, 620, 200, 14); ctx.fillRect(80, 586, 200, 10); ctx.strokeRect(80, 586, 200, 10); for (const bx of [96, 260]) { ctx.fillStyle = '#20263a'; ctx.fillRect(bx, 634, 8, 66); }
  // main light over the shelter
  lampPost(400, 700, 420, o.main ?? 1, t, 0, o.flick ?? 1, -1);
  ctx.fillStyle = 'rgba(255,220,160,.06)'; ctx.fillRect(L, top, R - L, gy - top);
}
function sceneBus(lt, d, p, t) {
  ctx.save(); const k = easeIO(lt / d), c = camL(p.c0 || [270, 520, 1], p.c1 || [270, 520, 1], k); cam(c[0], c[1], c[2]);
  busStop(t, p);
  if (p.you) { const y = p.you(lt, d, t); drawYou(y.x, y.y, y.s ?? 0.62, y, t); }
  splashes(t, 700, 960, 0.8); ctx.restore(); rain(t, 1);
}
// one-point street (looking down the line of lights). pos = where you stand, in light units
function street(t, pos, dir, o = {}) {
  const VX = 270, VY = 470; sky(0, VY); skyline(VY, 0.5, 7, 1); ctx.fillStyle = 'rgba(30,40,70,.4)'; ctx.fillRect(-300, VY - 60, 1200, 60);
  ctx.fillStyle = '#10131c'; ctx.beginPath(); ctx.moveTo(VX - 6, VY); ctx.lineTo(VX + 6, VY); ctx.lineTo(980, 1300); ctx.lineTo(-440, 1300); ctx.fill();
  ctx.fillStyle = '#1a2032'; ctx.beginPath(); ctx.moveTo(VX + 6, VY); ctx.lineTo(VX + 14, VY); ctx.lineTo(1400, 1300); ctx.lineTo(980, 1300); ctx.fill();
  ctx.fillStyle = 'rgba(230,230,200,.35)'; for (let k = 0; k < 14; k++) { const z0 = 1 / (0.3 + ((k - (pos * 2) % 1) * 0.5)), z1 = 1 / (0.3 + ((k - (pos * 2) % 1) * 0.5 + 0.22)); if (z0 <= 0 || z1 <= 0) continue; const y0 = VY + 160 * z0, y1 = VY + 160 * z1; ctx.beginPath(); ctx.moveTo(VX - 2 * z0 - 60 * z0 * 0, y0); ctx.lineTo(VX + 4 * z0, y0); ctx.lineTo(VX + 4 * z1, y1); ctx.lineTo(VX - 2 * z1, y1); ctx.fill(); }
  // houses along the right side
  const items = [];
  for (let k = 0; k <= 9; k++) { const dz = dir > 0 ? k - pos : pos - k; if (dz <= 0.12) continue; items.push(k); }
  items.sort((a, b) => Math.abs(b - pos) - Math.abs(a - pos));
  for (const k of items) { const dz = Math.abs(k - pos), z = 1 / (0.25 + dz * 0.55), gx = VX + 150 * z, gy = VY + 150 * z, h = 300 * z;
    const on = o.on ? o.on(k) : 1; if (k === 9 && dir > 0) { ctx.save(); ctx.translate(gx + 120 * z, gy); ctx.scale(z, z); house(0, 0, t); ctx.restore(); }
    ctx.save(); ctx.translate(gx, gy); ctx.scale(z, z); lampPost(0, 0, 300, on, t, o.nums ? k : 0, 0, -1); ctx.restore();
    if (o.her && k === o.her && dir > 0) { ctx.save(); ctx.globalAlpha = o.herA ?? 1; drawHer(gx - 60 * z, gy + 4 * z, 0.62 * z, { eyes: 'open', mask: 1, wind: 1 }, t); ctx.restore(); }
    if (o.pop && o.pop(k) > 0) { const q = o.pop(k); ctx.save(); ctx.translate(gx - 46 * z, gy - h - 40 * z); const s = Math.max(0.6, z) * outBack(q); ctx.scale(s, s); txt(String(k), 0, 0, 44, k === 9 ? '#ffc76a' : '#fff', 'center', 7); ctx.restore(); } }
  ctx.fillStyle = 'rgba(0,0,0,.25)'; ctx.fillRect(-300, VY - 400, 1200, 60);
}
function house(x, y, t) { poly([[x - 60, y], [x + 60, y], [x + 60, y - 110], [x - 60, y - 110]], '#2a2f44', OL, 3); poly([[x - 72, y - 108], [x, y - 170], [x + 72, y - 108]], '#1c2032', OL, 3);
  ctx.fillStyle = '#ffc76a'; ctx.fillRect(x - 14, y - 70, 28, 70); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.strokeRect(x - 14, y - 70, 28, 70); glow(x, y - 40, 70, '255,190,110', 0.35); ctx.fillStyle = '#3a2a1a'; ctx.fillRect(x - 12, y - 68, 24, 66); txt('9', x, y - 84, 18, '#ffc76a'); }
function sceneStreet(lt, d, p, t) { ctx.save(); const k = easeIO(lt / d), c = camL(p.c0 || [270, 480, 1], p.c1 || p.c0 || [270, 480, 1], k); cam(c[0], c[1], c[2]);
  street(t, typeof p.pos === 'function' ? p.pos(lt, d, t) : p.pos, p.dir, { on: p.on && (kk => p.on(kk, t)), nums: p.nums, her: p.her, herA: p.herA && p.herA(t), pop: p.pop && (kk => p.pop(kk, t)) });
  ctx.restore(); rain(t, 1); }

// --------------------------------------------------------------- close-ups
function sceneFace(lt, d, p, t) {
  ctx.save(); const k = easeIO(lt / d), z = lerp(p.z0 || 3.2, p.z1 || 3.6, k); cam(270, 500, 1);
  if (p.bg === 'room') { ctx.fillStyle = '#2a2018'; ctx.fillRect(0, 0, W, H); glow(380, 300, 420, '255,190,110', 0.35); } else { busStop(t, { main: 1 }); ctx.fillStyle = 'rgba(5,8,20,.55)'; ctx.fillRect(-300, -300, 1200, 1600); }
  ctx.restore(); ctx.save(); ctx.translate(W / 2, 470); ctx.scale(z, z); glow(0, 0, 80, '255,200,130', 0.18);
  ctx.translate(0, 4 * Math.sin(t * 1.1)); const st = p.st(lt, d, t); ctx.rotate(st.tilt || 0); drawYouHead(st, t);
  if (st.hand) { ctx.fillStyle = '#efe7d8'; ctx.strokeStyle = OL; ctx.lineWidth = 3; ell(6, 26, 16, 12); ctx.fill(); ctx.stroke(); }
  ctx.restore(); if (p.bg !== 'room') rain(t, 0.7); }
function sceneTimetable(lt, d, p, t) {
  ctx.fillStyle = '#0c1020'; ctx.fillRect(0, 0, W, H); ctx.save(); const z = 1 + 0.05 * lt; ctx.translate(W / 2, 330); ctx.scale(z, z); ctx.rotate(-0.03);
  poly([[-220, -320], [220, -320], [220, 320], [-220, 320]], '#c9cdbd', OL, 6); glow(-120, -300, 420, '255,210,150', 0.25);
  txt('ROUTE 9 · NIGHT', 0, -280, 34, '#20242c'); ctx.fillStyle = 'rgba(0,0,0,.6)'; for (let r = 0; r < 8; r++) { txt(['22:14', '22:44', '23:14', '23:44', '00:14', '--:--', '--:--', '--:--'][r], -180, -220 + r * 34, 22, '#2a2e36', 'left'); ctx.fillRect(-90, -222 + r * 34, 250 * hash(r + 2), 4); }
  ctx.fillStyle = 'rgba(80,60,40,.25)'; ctx.fillRect(-220, 60, 440, 260);
  const lines = p.lines || []; lines.forEach(([s, a, b, col], i) => { const k = seg(t, a, b, lin); if (k <= 0) return; scratch(s, -190, 110 + i * 66, 44, k, col, i); });
  ctx.restore(); if (p.key) { const kk = p.key(t); if (kk) { keysIcon(kk[0], kk[1], 1.3, -0.6); } } vignette(0.7); }
function scratch(s, x, y, size, k, col = '#f4f1e6', seed = 0) { ctx.save(); ctx.font = FA(size); ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; const w = ctx.measureText(s).width;
  ctx.beginPath(); ctx.rect(x - 4, y - size, (w + 8) * k, size * 2); ctx.clip(); ctx.translate(x, y); ctx.rotate(-0.025 + 0.02 * hash(seed));
  ctx.lineWidth = 2; ctx.strokeStyle = 'rgba(40,30,20,.7)'; ctx.strokeText(s, 1.5, 1.5); ctx.strokeStyle = col; ctx.lineWidth = 1.6; ctx.strokeText(s, 0, 0);
  ctx.fillStyle = 'rgba(240,236,220,.25)'; ctx.fillText(s, 0, 0); ctx.restore(); }
function scenePocket(lt, d, p, t) { ctx.fillStyle = '#121a2a'; ctx.fillRect(0, 0, W, H); glow(270, 420, 420, '255,200,130', 0.22);
  ctx.save(); ctx.translate(W / 2, 500); const z = 1.6 + 0.08 * lt; ctx.scale(z, z);
  ctx.fillStyle = '#2f5d6b'; ctx.strokeStyle = OL; ctx.lineWidth = 4; ctx.fillRect(-200, 60, 400, 200); ctx.strokeRect(-200, 60, 400, 200); ctx.fillStyle = '#244c58'; ctx.fillRect(-120, 60, 240, 70);
  const up = seg(lt, 0, 0.7, outQ); paperBag(-40, 40 - 40 * up, 1.4); keysIcon(80, 30 - 60 * seg(t, wt('n3', 77), wt('n3', 79)), 1.3, -0.4 + 0.1 * Math.sin(t * 3));
  ctx.fillStyle = '#efe7d8'; ctx.strokeStyle = OL; ctx.lineWidth = 3; ell(-40, 96 - 40 * up, 30, 15); ctx.fill(); ctx.stroke(); for (let f = -1; f <= 1; f++) { ell(-62 + f * 12 + 12, 84 - 40 * up, 7, 10); ctx.fill(); ctx.stroke(); } ctx.restore(); vignette(0.6); }

// --------------------------------------------------------------- the walk (side view)
const LX = k => 200 + k * 420;
function walkStreet(t, o) {
  const cx = o.camx; ctx.save(); ctx.translate(-cx * 0.2, 0); sky(0, 640); ctx.restore(); ctx.save(); ctx.translate(-cx * 0.35, 0); skyline(640, 1.1, 11); ctx.restore();
  ctx.save(); ctx.translate(-cx, 0);
  for (let i = Math.floor((cx - 400) / 260); i < (cx + 900) / 260; i++) { const x = i * 260; ctx.fillStyle = '#121626'; ctx.fillRect(x, 470, 230, 230); poly([[x - 10, 472], [x + 115, 400], [x + 240, 472]], '#0e1220', OL, 3); if (hash(i) > 0.55) { ctx.fillStyle = 'rgba(255,190,110,.35)'; ctx.fillRect(x + 40, 540, 40, 50); } ctx.fillStyle = '#0c0f1a'; ctx.fillRect(x + 150, 600, 40, 100); }
  ctx.fillStyle = '#1a2032'; ctx.fillRect(cx - 400, 700, 1400, 70); ctx.fillStyle = '#2a3046'; ctx.fillRect(cx - 400, 764, 1400, 10); ctx.fillStyle = '#10131c'; ctx.fillRect(cx - 400, 774, 1400, 400);
  for (let x = Math.floor((cx - 400) / 90) * 90; x < cx + 900; x += 90) { ctx.fillStyle = 'rgba(230,230,200,.3)'; ctx.fillRect(x, 870, 46, 6); }
  for (let k = 0; k <= 9; k++) { const x = LX(k); if (x < cx - 300 || x > cx + 900) continue; if (k === 9) house(x + 120, 700, t); if (k === 0) { ctx.fillStyle = '#283048'; ctx.fillRect(x - 210, 460, 230, 20); }
    lampPost(x, 700, 420, o.on ? o.on(k) : 1, t, k || 0, 0, -1); }
  if (o.her) { const h = o.her; drawHer(h.x, 702, 1.0, h.st, t); }
  if (o.you) drawYou(o.you.x, 704, 0.95, o.you, t);
  splashes(t, 700, 960, 0.6); ctx.restore(); rain(t, 1);
}
function sceneWalk(lt, d, p, t) { const y = p.you(lt, d, t); const camx = p.cam ? p.cam(lt, d, t, y.x) : y.x - 200; walkStreet(t, { camx, on: p.on && (k => p.on(k, t)), you: y, her: p.her && p.her(lt, d, t) }); }

// --------------------------------------------------------------- her shots
function herBack(t) { ctx.fillStyle = '#0a0e1c'; ctx.fillRect(-600, -600, 1800, 2400); glow(270, 120, 520, '255,200,130', 0.3); ctx.fillStyle = 'rgba(255,200,130,.06)'; ctx.beginPath(); ctx.moveTo(220, -100); ctx.lineTo(320, -100); ctx.lineTo(520, 1100); ctx.lineTo(20, 1100); ctx.fill(); }
function sceneHer(lt, d, p, t) { ctx.save(); const k = easeIO(lt / d), c = camL(p.c0, p.c1 || p.c0, k); cam(c[0], c[1], c[2], p.rot || 0); herBack(t);
  const st = p.st ? p.st(lt, d, t) : { eyes: 'open', mask: 1 }; drawHer(270, 900, 2.4, Object.assign({ wind: 1 }, st), t);
  if (p.you) { const y = p.you(lt, d, t); drawYou(y.x, y.y, y.s, y, t); }
  ctx.restore(); rain(t, p.rainK ?? 0.9, p.frozen ? p.frozen : -1); vignette(0.75); }
function sceneHands(lt, d, p, t) { ctx.fillStyle = '#0d1222'; ctx.fillRect(0, 0, W, H); glow(270, 300, 500, '255,200,130', 0.28);
  ctx.save(); ctx.translate(0, 40); const take = seg(t, wt('n8', 44), wt('n8', 47)), away = seg(t, wt('n8', 47), wt('n8', 47) + 1.2);
  limb([[-60, 600], [120, 520], [220 - 60 * away, 480]], '#2f5d6b', 46); ctx.fillStyle = '#efe7d8'; ctx.strokeStyle = OL; ctx.lineWidth = 4; ell(236 - 60 * away, 470, 30, 24); ctx.fill(); ctx.stroke();
  const bx = lerp(250, 330, take) + 120 * away, by = lerp(410, 380, take) - 80 * away; paperBag(bx, by, 1.6);
  const hx = lerp(640, 360, seg(lt, 0.4, 2.2)) + (take ? 0 : 0) + 140 * away, hy = 360 - 80 * away; limb([[700, 200], [520, 290], [hx + 20, hy]], '#b29e76', 54);
  ctx.fillStyle = '#e4ded2'; ctx.strokeStyle = OL; ctx.lineWidth = 3.5; ell(hx, hy + 10, 22, 28); ctx.fill(); ctx.stroke(); for (let f = -1.5; f <= 1.5; f++) limb([[hx - 14 + f * 7, hy + 30], [hx - 22 + f * 8, hy + 62 - take * 18]], '#e4ded2', 6);
  ctx.restore(); rain(t, 0.6); vignette(0.7); }
function sceneDoor(lt, d, p, t) { ctx.fillStyle = '#1a1520'; ctx.fillRect(0, 0, W, H); glow(270, 360, 420, '255,190,110', 0.4);
  poly([[90, 120], [450, 120], [450, 960], [90, 960]], '#3a2818', OL, 6); for (const [x, y, w, h] of [[130, 170, 120, 300], [290, 170, 120, 300], [130, 520, 120, 360], [290, 520, 120, 360]]) { ctx.strokeStyle = 'rgba(0,0,0,.4)'; ctx.lineWidth = 4; ctx.strokeRect(x, y, w, h); }
  txt('9', 270, 140 + 40, 40, '#d8b878'); ctx.fillStyle = '#c9a450'; ell(400, 520, 22, 22); ctx.fill(); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.stroke(); ctx.fillStyle = OL; ctx.fillRect(396, 510, 8, 20);
  const k1 = seg(t, wt('n8', 58), wt('n8', 58) + 0.35), turn = seg(t, wt('n8', 59), wt('n8', 59) + 0.3);
  ctx.save(); ctx.translate(400 + 200 * (1 - k1), 520); ctx.rotate(-0.4 + turn * 1.2); keysIcon(-16, 0, 1.3, 0); ctx.restore();
  const lk = seg(t, wt('n8', 60), wt('n8', 60) + 0.2); ctx.fillStyle = '#9a8a60'; ctx.fillRect(330, 610, 90, 26); ctx.strokeRect(330, 610, 90, 26); ctx.fillStyle = '#d8c890'; ctx.fillRect(330 + lerp(60, 0, lk), 614, 40, 18); vignette(0.6); }

// --------------------------------------------------------------- choice + fails
function choiceCard(t, a, b) { const k = seg(t, a, a + 0.35, outQ) * (1 - seg(t, b - 0.3, b)); if (k <= 0) return; ctx.save(); ctx.globalAlpha = k;
  ctx.fillStyle = 'rgba(4,4,10,.72)'; ctx.fillRect(0, 0, W, H); txt('WHAT DO YOU SAY?', W / 2, 190, 52, '#fff', 'center', 8);
  const op = [['A', 'YES'], ['B', 'NO'], ['C', "YOU'RE... AVERAGE"], ['D', 'RUN']];
  op.forEach(([l, s], i) => { const kk = seg(t, a + 0.25 + i * 0.12, a + 0.55 + i * 0.12, outBack), y = 300 + i * 92; ctx.save(); ctx.translate(W / 2 + (1 - kk) * 400, y);
    ctx.fillStyle = '#141824'; ctx.beginPath(); roundRect(-200, -34, 400, 68, 14); ctx.fill(); ctx.strokeStyle = '#ff2a2a'; ctx.lineWidth = 3; ctx.stroke();
    ctx.fillStyle = '#ff2a2a'; blob(-160, 0, 24); txt(l, -160, 2, 30, '#fff'); txt(s, -116, 2, 30, '#fff', 'left'); ctx.restore(); });
  const c0 = a + 1.4; for (let i = 0; i < 3; i++) { const ta = c0 + i, q = t - ta; if (q < 0 || q > 1) continue; const s = 1 + 0.6 * (1 - outQ(q * 3)); ctx.save(); ctx.translate(W / 2, 760); ctx.scale(s, s);
    ctx.strokeStyle = '#ff2a2a'; ctx.lineWidth = 8; ctx.beginPath(); ctx.arc(0, 0, 66, -PI / 2, -PI / 2 + 2 * PI * (1 - q)); ctx.stroke(); txt(String(3 - i), 0, 4, 84, '#fff', 'center', 8); ctx.restore(); }
  if (t > c0 + 3) txt('COMMENT YOUR ANSWER', W / 2, 760, 34, '#ffc76a', 'center', 7);
  ctx.restore(); }
function sceneChoice(lt, d, p, t) { sceneHer(lt + 30, 40, { c0: [270, 320, 2.7], st: () => ({ eyes: 'open', mask: 1, tilt: 0.12 }) }, t); choiceCard(t, CLIP.n6 + 0.2, CLIP.n6b); }
function chip(s, col, t, a) { const k = seg(t, a, a + 0.3, outBack); if (k <= 0) return; ctx.save(); ctx.translate(W / 2, 92); ctx.scale(k, k); ctx.font = FA(30); const w = ctx.measureText(s).width + 50;
  ctx.fillStyle = col; ctx.beginPath(); roundRect(-w / 2, -28, w, 56, 28); ctx.fill(); ctx.strokeStyle = '#000'; ctx.lineWidth = 4; ctx.stroke(); txt(s, 0, 2, 30, '#fff', 'center', 0); ctx.restore(); }
function wrong(t, a) { const q = t - a; if (q < 0) return; if (q < 0.18) { ctx.fillStyle = `rgba(255,20,20,${0.55 * (1 - q / 0.18)})`; ctx.fillRect(0, 0, W, H); } ctx.fillStyle = 'rgba(80,0,0,.35)'; ctx.fillRect(0, 0, W, H); stamp('WRONG ANSWER', W / 2, 470, 52, -0.12, seg(q, 0, 0.22, outBack)); }
function sceneFailA(lt, d, p, t) { const m = 1 - seg(t, wt('n6b', 4), we('n6b', 8) + 0.3), z = lerp(2.9, 3.6, seg(t, CLIP.h2, wt('n7', 8)));
  sceneHer(lt, d, { c0: [270, 330, z], st: () => ({ eyes: t > CLIP.h2 ? 'wide' : 'smile', mask: m, tilt: 0.1 + 0.1 * seg(t, CLIP.h2, CLIP.h2 + 1) }) }, t);
  chip('A · YES', '#3a3f55', t, CLIP.n6b); wrong(t, wt('n7', 9)); }
function sceneFailB(lt, d, p, t) { sceneHer(lt, d, { c0: [250, 760, 2.3], c1: [230, 800, 2.7], st: () => ({ eyes: 'narrow', mask: 1, sc: seg(t, wt('n7', 14), wt('n7', 16)) }) }, t);
  const g = t - wt('n7', 16); if (g > 0 && g < 0.6) { ctx.save(); ctx.translate(150, 640); ctx.rotate(t * 3); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = `rgba(255,255,255,${1 - g / 0.6})`; for (let i = 0; i < 4; i++) { ctx.rotate(PI / 4); ctx.fillRect(-60, -3, 120, 6); } ctx.restore(); }
  chip('B · NO', '#3a3f55', t, wt('n7', 11)); wrong(t, wt('n7', 20)); }
function sceneFailD(lt, d, p, t) { const ahead = t > wt('n7', 31);
  if (!ahead) walkStreet(t, { camx: 900 - 420 * lt, you: { x: 1200 - 420 * lt, pose: 'run', ph: t * 12, flip: 1, eyes: 'wide', mouth: 'o', worry: 1, sweat: 1 } });
  else { const x = 1200 - 420 * (wt('n7', 31) - (t - lt)); walkStreet(t, { camx: x - 300 - 30 * seg(t, wt('n7', 31), wt('n7', 31) + 0.3), you: { x: x, pose: 'stand', flip: 1, eyes: 'wide', mouth: 'o', worry: 1, sweat: 1 }, her: { x: x - 170, st: { eyes: 'smile', mask: 1, tilt: 0.2 } } }); }
  chip('D · RUN', '#3a3f55', t, wt('n7', 22)); wrong(t, wt('n7', 37)); }

// --------------------------------------------------------------- end card
function sceneEnd(lt, d, p, t) { busStop(t, { tallies: 1, lines: 3 }); ctx.fillStyle = 'rgba(4,4,12,.75)'; ctx.fillRect(0, 0, W, H); rain(t, 0.6);
  const k = seg(lt, 0, 0.5, outBack); ctx.save(); ctx.translate(W / 2, 220); ctx.scale(k, k); txt('WHAT WOULD', 0, -34, 56, '#fff', 'center', 8); txt('YOU HAVE SAID?', 0, 30, 56, '#ff2a2a', 'center', 8); ctx.restore();
  const op = [['A', 'YES'], ['B', 'NO'], ['C', "YOU'RE... AVERAGE"], ['D', 'RUN']]; op.forEach(([l, s], i) => { const kk = seg(lt, 0.3 + i * 0.12, 0.6 + i * 0.12, outBack); ctx.save(); ctx.translate(W / 2 + (1 - kk) * 400, 380 + i * 84);
    ctx.fillStyle = '#141824'; ctx.beginPath(); roundRect(-190, -30, 380, 60, 12); ctx.fill(); ctx.strokeStyle = '#ff2a2a'; ctx.lineWidth = 3; ctx.stroke(); ctx.fillStyle = '#ff2a2a'; blob(-150, 0, 21); txt(l, -150, 2, 26, '#fff'); txt(s, -112, 2, 27, '#fff', 'left'); ctx.restore(); });
  const b = 4 * Math.sin(t * 5); txt('COMMENT BELOW', W / 2, 760 + b, 40, '#ffc76a', 'center', 7);
  txt('MIDNIGHT BREACH', W / 2, 870, 26, 'rgba(255,255,255,.7)', 'center', 0); }

// ======================================================= the shot list
function vignette(a = 0.6) { const g = ctx.createRadialGradient(W / 2, H / 2, 240, W / 2, H / 2, 640); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,8,${a})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
const youWalk = (x, extra = {}) => Object.assign({ x, y: 700, s: 0.62, pose: 'walk', ph: x * 0.045, eyes: 'open', mouth: 'flat' }, extra);
const countT = [wt('n4', 0), wt('n4', 2), wt('n4', 14), wt('n4', 15), wt('n4', 37), wt('n4', 38), wt('n4', 50)];
function youX(t) { // position along the street, from the counting
  if (t < countT[0]) return LX(0.9) - 30 * (countT[0] - t); for (let i = 0; i < 6; i++) if (t < countT[i + 1]) return lerp(LX(i + 1), LX(i + 2), (t - countT[i]) / (countT[i + 1] - countT[i]));
  const stop = wt('n4', 53); if (t < stop) return lerp(LX(7), LX(7.35), clamp((t - countT[6]) / (stop - countT[6]))); return LX(7.35); }
const OFF_T = { 0: wt('n4', 23), 6: wt('n4', 43), 5: wt('n4', 47), 4: wt('n4', 47) + 0.6, 3: wt('n4', 47) + 1.1, 2: wt('n4', 47) + 1.5, 1: wt('n4', 47) + 1.8 };
const lightOn = (k, t) => (OFF_T[k] !== undefined && t > OFF_T[k] && t < CLIP.n9 ? 0 : 1);
const herPopIn = t => seg(t, wt('n4', 55), wt('n4', 57));
const SHOTS = [
  [0, sceneHall, {}],
  [wt('n2', 3) - 0.1, sceneFile, {}],
  [wt('n2', 15) - 0.05, sceneEyes, {}],
  [CLIP.n3, sceneFace, { z0: 3.4, z1: 3.0, st: (lt, d, t) => ({ eyes: t < wt('n3', 1) + 0.15 ? 'closed' : t < wt('n3', 2) + 0.4 ? 'narrow' : 'open', mouth: 'flat', worry: 0.4 }) }],
  [wt('n3', 3), sceneBus, { c0: [200, 560, 2.0], c1: [270, 520, 1.0], you: (lt, d, t) => ({ x: 150, y: 640, s: 0.62, pose: 'sit', eyes: 'open', mouth: 'flat', look: 0.4 + 0.3 * Math.sin(lt), worry: 0.3 }) }],
  [wt('n3', 17), sceneStreet, { pos: 0.2, dir: 1, c0: [270, 520, 1.15], c1: [270, 480, 1.0] }],
  [wt('n3', 32), sceneStreet, { pos: 0.2, dir: 1, nums: 1, c0: [270, 480, 1.0], c1: [300, 470, 1.6], pop: (k, t) => seg(t, wt('n3', 32) + k * 0.12, wt('n3', 32) + k * 0.12 + 0.3) }],
  [wt('n3', 46), sceneTimetable, { lines: [["DON'T SAY YES", wt('n3', 53), we('n3', 55)], ["DON'T SAY NO", wt('n3', 56), we('n3', 58)]] }],
  [wt('n3', 59), sceneFace, { z0: 3.0, z1: 3.4, st: (lt, d, t) => ({ eyes: t > wt('n3', 65) ? 'squint' : 'open', mouth: t > wt('n3', 67) ? 'frown' : 'flat', worry: 0.6, look: -0.3 }) }],
  [wt('n3', 68), scenePocket, {}],
  [wt('n3', 80), sceneBus, { c0: [270, 520, 1.0], c1: [330, 540, 1.1], you: (lt, d, t) => lt < 0.6 ? { x: 150, y: 640, s: 0.62, pose: 'sit', look: 0.6 } : youWalk(150 + 90 * (lt - 0.6), { y: 702 }) }],
  [CLIP.n4 - 0.3, sceneWalk, { you: (lt, d, t) => ({ x: youX(t), pose: 'walk', ph: youX(t) * 0.045, eyes: 'open', mouth: 'flat', worry: 0.3 }), on: lightOn }],
  [wt('n4', 16), sceneStreet, { pos: 4.2, dir: -1, nums: 1, on: lightOn, c0: [270, 470, 1.15], c1: [270, 470, 1.3] }],
  [wt('n4', 25), sceneWalk, { you: (lt, d, t) => ({ x: youX(t), pose: 'walk', ph: youX(t) * 0.05, eyes: 'open', mouth: 'frown', worry: 0.8, sweat: 0.8, look: Math.sin(lt * 2) > 0.7 ? -1 : 0 }), on: lightOn }],
  [wt('n4', 39), sceneStreet, { pos: 6.3, dir: -1, nums: 1, on: lightOn, c0: [270, 470, 1.2], c1: [270, 460, 1.5] }],
  [wt('n4', 50), sceneWalk, { you: (lt, d, t) => ({ x: youX(t), pose: 'walk', ph: youX(t) * 0.05, eyes: 'wide', mouth: 'frown', worry: 1, sweat: 1 }), on: lightOn }],
  [wt('n4', 51), sceneFace, { z0: 3.2, z1: 3.8, st: (lt, d, t) => ({ eyes: 'wide', mouth: 'small', worry: 1, sweat: 1 }) }],
  [wt('n4', 54), sceneStreet, { pos: 6.2, dir: 1, nums: 1, her: 8, herA: herPopIn, c0: [300, 500, 1.0], c1: [340, 500, 1.5] }],
  [wt('n4', 62), sceneStreet, { pos: 6.2, dir: 1, nums: 1, her: 8, c0: [345, 490, 2.4], c1: [345, 475, 3.2] }],
  [CLIP.n5, sceneHer, { c0: [270, 640, 0.72], c1: [270, 600, 0.8], st: () => ({ eyes: 'open', mask: 1 }) }],
  [wt('n5', 7), sceneHer, { c0: [270, 470, 1.25], c1: [270, 430, 1.45], st: () => ({ eyes: 'open', mask: 1 }) }],
  [wt('n5', 13), sceneHer, { c0: [270, 300, 2.6], c1: [270, 300, 3.0], st: () => ({ eyes: 'open', mask: 1 }) }],
  [wt('n5', 24), sceneHer, { c0: [270, 300, 3.3], c1: [270, 300, 3.8], st: (lt, d, t) => ({ eyes: t > wt('n5', 29) ? 'smile' : 'open', mask: 1, tilt: 0.28 * seg(t, wt('n5', 25), wt('n5', 27)) }) }],
  [wt('n5', 34), sceneHer, { c0: [270, 520, 1.05], c1: [270, 480, 1.25], st: () => ({ eyes: 'smile', mask: 1, tilt: 0.28 }), you: (lt, d, t) => ({ x: 130, y: 1080, s: 1.6, eyes: 'open', look: 0.8 }) }],
  [CLIP.h1, sceneHer, { c0: [270, 300, 3.6], c1: [270, 300, 4.4], st: () => ({ eyes: 'open', mask: 1, tilt: 0.18 }) }],
  [CLIP.n6, sceneChoice, {}],
  [CLIP.n6b, sceneFailA, {}],
  [wt('n7', 11), sceneFailB, {}],
  [wt('n7', 22), sceneFailD, {}],
  [CLIP.n8 - 0.4, sceneTimetable, { lines: [["DON'T SAY YES", 0, 0.01], ["DON'T SAY NO", 0, 0.01]], chipC: 1 }],
  [wt('n8', 11), sceneFace, { z0: 3.0, z1: 3.3, st: (lt, d, t) => ({ eyes: t > wt('n8', 14) ? 'narrow' : 'open', mouth: t > wt('n8', 14) && t < we('n8', 15) ? 'o' : 'flat', worry: 0.2 }) }],
  [wt('n8', 16), sceneHer, { c0: [270, 300, 3.4], c1: [270, 300, 3.5], frozen: 0.001, rainK: 0.9, st: () => ({ eyes: 'open', mask: 1, tilt: 0.18 }) }],
  [wt('n8', 18), sceneHer, { c0: [270, 300, 3.4], c1: [270, 300, 3.6], st: () => ({ eyes: 'narrow', mask: 1, tilt: -0.1 }) }],
  [wt('n8', 27), sceneHer, { c0: [270, 560, 1.0], c1: [270, 540, 1.1], st: () => ({ eyes: 'narrow', mask: 1, tilt: -0.1 }), you: (lt, d, t) => ({ x: 120, y: 1060, s: 1.5, eyes: 'open', look: 0.8, armOut: seg(t, wt('n8', 31), wt('n8', 33)), bag: 1 }) }],
  [wt('n8', 38), sceneHands, {}],
  [wt('n8', 48), sceneWalk, { you: (lt, d, t) => ({ x: lerp(LX(7.35), LX(9) + 60, clamp(lt / d)), pose: 'walk', ph: t * 7, eyes: 'open', mouth: 'grit', worry: 0.7, sweat: 0.6 }), her: (lt, d, t) => ({ x: LX(8) - 30, st: { eyes: 'narrow', mask: 1, arm: 'take', armK: 0.3 } }), on: lightOn, cam: (lt, d, t, x) => x - 230 }],
  [wt('n8', 58), sceneDoor, {}],
  [wt('n8', 61), sceneFace, { bg: 'room', z0: 2.6, z1: 2.9, st: (lt, d, t) => ({ eyes: lt > 0.8 ? 'closed' : 'open', mouth: 'smile', worry: 0.2 }) }],
  [CLIP.n9, sceneFace, { z0: 3.4, z1: 3.0, st: (lt, d, t) => ({ eyes: t < wt('n9', 2) + 0.1 ? 'closed' : 'wide', mouth: t > wt('n9', 4) ? 'o' : 'flat', worry: 0.8 }) }],
  [wt('n9', 5), sceneBus, { c0: [200, 560, 2.0], c1: [270, 520, 1.0], you: (lt, d, t) => ({ x: 150, y: 640, s: 0.62, pose: 'sit', eyes: 'wide', mouth: 'small', worry: 0.9, look: 0.5 }) }],
  [wt('n9', 16), sceneTimetable, { lines: [["DON'T SAY YES", 0, 0.01], ["DON'T SAY NO", 0, 0.01], ['SAY AVERAGE', wt('n9', 27), we('n9', 32), '#ffffff']], key: t => { const k = seg(t, wt('n9', 27), we('n9', 32), lin); return t > wt('n9', 18) && t < we('n9', 32) + 0.4 ? [W / 2 - 160 + 330 * k, 330 + 240] : null; } }],
  [wt('n9', 41), sceneBus, { tallies: 1, lines: 3, c0: [310, 530, 2.6], c1: [270, 520, 1.0], you: (lt, d, t) => ({ x: 150, y: 640, s: 0.62, pose: 'sit', eyes: 'open', mouth: 'frown', worry: 0.9, look: -0.5 }) }],
  [wt('n9', 45), sceneEnd, {}],
];
// captions: 1-3 words, uppercase, key words coloured
const HOT = new Set(['YES', 'NO', 'AVERAGE', 'HEELS', 'PRETTY', 'WRONG', 'ANSWER', 'KUCHISAKE-ONNA', 'SLIT-MOUTHED', 'EIGHTH', 'NINTH', 'FAMILIAR', 'BEFORE', 'RUN', 'SWEETS', 'KEYS', 'CLICK', 'OPEN', 'MASK', 'SCISSORS', 'FASTER', 'OUT', 'STOP', '1979', 'NINE', 'TIMETABLE', 'FREEZES', 'BREATHE', 'SILVER']);
const SAY = { 'KUCHI-SAKEH': 'KUCHISAKE-ONNA', 'ONNA.': '' };
const CAPS = (() => { const out = []; let cur = null;
  for (const w of WORDS) { let s = w.w.toUpperCase().replace(/\.\.\./g, '…'); if (SAY[s] !== undefined) s = SAY[s]; if (s === '') { if (cur) cur.b = w.b; continue; }
    const brk = !cur || cur.w.length >= 3 || w.a - cur.b > 0.35 || /[.?!,…]$/.test(cur.w[cur.w.length - 1]) || w.c !== cur.c;
    if (brk) { cur = { a: w.a, b: w.b, w: [s], c: w.c }; out.push(cur); } else { cur.w.push(s); cur.b = w.b; } }
  out.forEach((c, i) => { const nx = out[i + 1]; c.e = Math.min(c.b + 0.6, nx ? nx.a : c.b + 0.6); }); return out; })();
function captions(t) { if ((t > CLIP.n6 + 1.0 && t < CLIP.n6b) || t > wt('n9', 45)) return; const c = CAPS.find(c => t >= c.a - 0.05 && t < c.e); if (!c) return;
  const k = seg(t, c.a - 0.05, c.a + 0.12, outBack), s = lerp(0.6, 1, k); ctx.save(); ctx.translate(W / 2, 690); ctx.scale(s, s);
  const words = c.w.map(x => x.replace(/[.,]$/, '')); ctx.font = FA(50); const sp = 14, ws = words.map(x => ctx.measureText(x).width), tw = ws.reduce((a, b) => a + b, 0) + sp * (words.length - 1);
  const size = tw > 470 ? 50 * 470 / tw : 50; let x = -tw * size / 50 / 2;
  words.forEach((wd, i) => { const bare = wd.replace(/[^A-Z0-9'-]/g, ''); ctx.font = FA(size); const ww = ctx.measureText(wd).width;
    ctx.shadowColor = 'rgba(0,0,0,.6)'; ctx.shadowOffsetY = 4; txt(wd, x, 0, size, HOT.has(bare) ? '#ff9a2a' : '#ffffff', 'left', 10); ctx.shadowColor = 'transparent'; x += ww + sp * size / 50; });
  ctx.restore(); }
function grain(t) { ctx.save(); ctx.globalAlpha = 0.05; for (let i = 0; i < 140; i++) { ctx.fillStyle = hash(i + Math.floor(t * 24) * 13) > 0.5 ? '#fff' : '#000'; ctx.fillRect(hash(i * 3 + Math.floor(t * 24)) * W, hash(i * 7 + Math.floor(t * 24) * 3) * H, 2, 2); } ctx.restore(); }
function frame(T) {
  const t = Math.min(T, END); ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  let i = 0; while (i + 1 < SHOTS.length && SHOTS[i + 1][0] <= t) i++;
  const [a, fn, p] = SHOTS[i], b = i + 1 < SHOTS.length ? SHOTS[i + 1][0] : END;
  let sh = 0; if (t > SPIN1 && t < SPIN1 + 0.5) sh = 9 * (1 - (t - SPIN1) / 0.5); for (const w of [wt('n7', 9), wt('n7', 20), wt('n7', 37)]) if (t > w && t < w + 0.4) sh = Math.max(sh, 8 * (1 - (t - w) / 0.4)); if (t > wt('n4', 54) && t < wt('n4', 54) + 0.4) sh = 6;
  ctx.save(); ctx.translate(sh * Math.sin(t * 91), sh * Math.cos(t * 77)); fn(t - a, b - a, p, t); ctx.restore();
  if (p.chipC) chip("C · YOU'RE AVERAGE", '#1f8a4a', t, CLIP.n8);
  if (t > CLIP.n8 - 0.4 && t < wt('n8', 48)) chip("C · YOU'RE AVERAGE", '#1f8a4a', t, CLIP.n8 - 0.4);
  // cut flash: 2 frames of black between shots
  if (t - a < 0.04 && i > 0) { ctx.fillStyle = 'rgba(0,0,0,.6)'; ctx.fillRect(0, 0, W, H); }
  captions(t); grain(t); vignette(0.35);
  const fadeIn = 1 - seg(t, 0, 0.15); if (fadeIn > 0) { ctx.fillStyle = `rgba(0,0,0,${fadeIn})`; ctx.fillRect(0, 0, W, H); }
  if (t > END - 0.6) { ctx.fillStyle = `rgba(0,0,0,${seg(t, END - 0.6, END)})`; ctx.fillRect(0, 0, W, H); }
}
