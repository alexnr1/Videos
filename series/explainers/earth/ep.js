// =====================================================================
//  WHAT IF EARTH STOPPED SPINNING... FOR 1 SECOND?  (16:9, 2D canvas, original)
//  Red and Blue stand in for the viewer. Timing comes from the narration (LINES / CAPS).
// =====================================================================
const FNT = (s, w = 900) => `${w} ${s}px "Inter Display", Inter, "DejaVu Sans", sans-serif`;
const LT = {}; for (const l of LINES) LT[l[0]] = [l[2], l[3]];
const SCN = {}; for (const l of LINES) if (SCN[l[1]] === undefined) SCN[l[1]] = l[2] - 0.35;
const ORDER = []; for (const l of LINES) if (!ORDER.includes(l[1])) ORDER.push(l[1]);
const ls = id => LT[id][0], le = id => LT[id][1];
const sceneAt = t => { let s = ORDER[0]; for (const k of ORDER) if (t >= SCN[k]) s = k; return s; };
const sceneEnd = k => { const i = ORDER.indexOf(k); return i < ORDER.length - 1 ? SCN[ORDER[i + 1]] : END; };
const T_STOP = EV.STOP;          // "In one second." in the hook: the fling
const T_BRAKE = EV.BRAKE;         // the globe screeches to a halt
const T_FLING = EV.FLING;         // "But you don't."
const SPEEDOF = lat => Math.round(1670 * Math.cos(lat * PI / 180));

// ---------------------------------------------------------------- outline helpers
const OL = '#0d0f1a';
function fs(fill, lw = 3) { ctx.fillStyle = fill; ctx.fill(); ctx.strokeStyle = OL; ctx.lineWidth = lw; ctx.stroke(); }
function txt(s, x, y, size, col = '#fff', al = 'center', sw = 8, w = 900) { ctx.font = FNT(size, w); ctx.textAlign = al; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
  if (sw) { ctx.lineWidth = sw; ctx.strokeStyle = OL; ctx.strokeText(s, x, y); } ctx.fillStyle = col; ctx.fillText(s, x, y); }
function blob(x, y, r) { ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * PI); ctx.fill(); }
function glowC(x, y, r, rgb, a) { const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`); ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); }
function guy(x, y, s, p, col, dk, t, crown = false) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(0, -G); solve(p); drawFigure(p, col, dk, t); if (crown) crownOnHead(p); ctx.restore(); }
const RED = (x, y, s, p, t) => guy(x, y, s, p, RED_C, RED_D, t, true), BLU = (x, y, s, p, t) => guy(x, y, s, p, BLUE_C, BLUE_D, t);
function stars(t, n = 120, par = 0) { for (let i = 0; i < n; i++) { const x = ((hash(i) * W * 1.2 - par * (0.2 + hash(i + 7))) % W + W) % W, y = hash(i + 3) * H, tw = 0.5 + 0.5 * Math.sin(t * (1 + 2 * hash(i + 5)) + i);
  ctx.fillStyle = `rgba(220,230,255,${0.25 + 0.6 * tw * hash(i + 9)})`; blob(x, y, 0.6 + 1.4 * hash(i + 11)); } }
function space(t, par = 0) { const g = ctx.createRadialGradient(W * 0.6, H * 0.4, 50, W / 2, H / 2, 700); g.addColorStop(0, '#16224a'); g.addColorStop(1, '#03050d'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); stars(t, 140, par); }
function shake(a, t) { if (a > 0) ctx.translate(a * Math.sin(t * 93), a * Math.cos(t * 71)); }
function vignette(a = 0.55, rgb = '0,0,0') { const g = ctx.createRadialGradient(W / 2, H / 2, 260, W / 2, H / 2, 640); g.addColorStop(0, `rgba(${rgb},0)`); g.addColorStop(1, `rgba(${rgb},${a})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
function chip(s, x, y, col = '#ffcf33', size = 22) { ctx.font = FNT(size); const w = ctx.measureText(s).width + 28; ctx.fillStyle = 'rgba(8,10,20,.78)'; roundRect(x - w / 2, y - size * 0.8, w, size * 1.6, size * 0.8); ctx.fill(); ctx.strokeStyle = col; ctx.lineWidth = 3; ctx.stroke(); txt(s, x, y + 1, size, col, 'center', 0); }
function popIn(t, t0, d = 0.25) { return t < t0 ? 0 : outBack(clamp((t - t0) / d)); }

// ---------------------------------------------------------------- the globe (code-painted map, sphere-mapped per pixel)
const CONT = {
  na: [[-168, 66], [-140, 70], [-110, 72], [-90, 72], [-80, 63], [-64, 60], [-55, 52], [-66, 45], [-75, 38], [-81, 30], [-81, 25], [-90, 29], [-97, 26], [-97, 20], [-90, 15], [-83, 9], [-79, 8], [-86, 13], [-105, 20], [-112, 30], [-118, 34], [-124, 40], [-124, 48], [-132, 55], [-150, 60], [-165, 60]],
  sa: [[-79, 8], [-62, 11], [-50, 1], [-35, -6], [-39, -15], [-48, -26], [-58, -38], [-65, -42], [-68, -52], [-74, -50], [-72, -30], [-70, -18], [-81, -5]],
  af: [[-17, 15], [-16, 24], [-9, 33], [10, 37], [20, 32], [32, 31], [35, 25], [43, 12], [51, 12], [42, -2], [40, -15], [35, -25], [20, -35], [17, -29], [12, -17], [13, -5], [9, 4], [-8, 4], [-14, 10]],
  eu: [[-10, 36], [-9, 43], [-2, 48], [-5, 48], [2, 51], [8, 54], [10, 58], [5, 62], [15, 69], [28, 71], [40, 67], [32, 60], [45, 55], [40, 45], [28, 41], [22, 37], [12, 38], [3, 43]],
  as: [[28, 41], [40, 45], [45, 55], [32, 60], [40, 67], [60, 70], [80, 73], [100, 77], [140, 73], [180, 68], [180, 62], [160, 55], [142, 50], [135, 43], [127, 35], [122, 30], [121, 22], [108, 18], [109, 12], [105, 9], [100, 13], [98, 8], [93, 20], [88, 22], [80, 15], [77, 8], [72, 20], [67, 25], [57, 25], [52, 30], [48, 30], [56, 25], [58, 20], [52, 16], [44, 13], [38, 22], [34, 28], [35, 34], [36, 37]],
  au: [[114, -22], [122, -18], [130, -12], [137, -12], [142, -11], [146, -19], [153, -26], [151, -34], [145, -38], [138, -35], [131, -32], [116, -35], [114, -30]],
  uk: [[-5, 50], [1, 51], [-2, 56], [-5, 58], [-6, 55]], ja: [[130, 31], [140, 35], [142, 40], [141, 45], [138, 40], [132, 34]],
  mg: [[44, -25], [50, -15], [49, -12], [43, -17]], id: [[95, 5], [105, -6], [115, -8], [120, -9], [118, -3], [109, 1], [100, 2]], ng: [[131, -1], [141, -3], [150, -10], [143, -9], [135, -4]],
};
const ICE = { gl: [[-55, 60], [-42, 60], [-20, 70], [-20, 80], [-40, 83], [-65, 80], [-55, 70]] };
const TW = 1024, TH = 512;
function mkTex(draw) { const c = document.createElement('canvas'); c.width = TW; c.height = TH; const g = c.getContext('2d'); draw(g); return new Uint32Array(g.getImageData(0, 0, TW, TH).data.buffer); }
const PX = (lon, lat) => [(lon + 180) / 360 * TW, (90 - lat) / 180 * TH];
function poly(g, pts, fill, stroke) { g.beginPath(); pts.forEach((p, i) => { const q = PX(p[0], p[1]); i ? g.lineTo(q[0], q[1]) : g.moveTo(q[0], q[1]); }); g.closePath(); g.fillStyle = fill; g.fill(); if (stroke) { g.strokeStyle = stroke; g.lineWidth = 4; g.stroke(); } }
function oceanBase(g) { const gr = g.createLinearGradient(0, 0, 0, TH); gr.addColorStop(0, '#1d4f8f'); gr.addColorStop(0.5, '#2a6cc0'); gr.addColorStop(1, '#1d4f8f'); g.fillStyle = gr; g.fillRect(0, 0, TW, TH);
  g.strokeStyle = 'rgba(255,255,255,.05)'; g.lineWidth = 2; for (let y = 10; y < TH; y += 22) { g.beginPath(); for (let x = 0; x <= TW; x += 16) g.lineTo(x, y + 3 * Math.sin(x * 0.05 + y)); g.stroke(); } }
const TEX_EARTH = mkTex(g => { oceanBase(g);
  for (const k in CONT) poly(g, CONT[k], '#4daa57', '#1f5a2c');
  poly(g, [[10, 15], [35, 18], [40, 28], [50, 25], [55, 20], [30, 30], [0, 30], [-12, 22]], '#d9b66a');   // the deserts
  poly(g, [[118, -22], [135, -20], [140, -28], [128, -30], [120, -28]], '#d9b66a');
  for (const k in ICE) poly(g, ICE[k], '#f2f6fa', '#9fb4c8');
  g.fillStyle = '#f2f6fa'; g.fillRect(0, PX(0, -68)[1], TW, TH); g.fillRect(0, 0, TW, PX(0, 84)[1]);
  g.strokeStyle = '#9fb4c8'; g.lineWidth = 4; g.beginPath(); for (let x = 0; x <= TW; x += 8) g.lineTo(x, PX(0, -68)[1] + 6 * Math.sin(x * 0.04)); g.stroke(); });
const TEX_STOP = mkTex(g => { oceanBase(g);   // no spin: two polar oceans and one supercontinent round the middle
  g.fillStyle = '#4daa57'; g.strokeStyle = '#1f5a2c'; g.lineWidth = 4; g.beginPath();
  for (let x = 0; x <= TW; x += 8) g.lineTo(x, PX(0, 38 + 7 * Math.sin(x * 0.02) + 4 * Math.sin(x * 0.07))[1]);
  for (let x = TW; x >= 0; x -= 8) g.lineTo(x, PX(0, -36 - 7 * Math.sin(x * 0.025 + 1) - 4 * Math.sin(x * 0.06))[1]); g.closePath(); g.fill(); g.stroke();
  g.fillStyle = '#d9b66a'; for (let i = 0; i < 6; i++) { g.beginPath(); g.ellipse(80 + i * 170, TH / 2 + 30 * Math.sin(i * 2), 60, 34, 0, 0, 2 * PI); g.fill(); }
  g.fillStyle = '#2a6cc0'; for (let i = 0; i < 5; i++) { g.beginPath(); g.ellipse(160 + i * 200, TH / 2 - 40 + 60 * hash(i), 26, 14, 0, 0, 2 * PI); g.fill(); } });
const GS = 360, gcv = document.createElement('canvas'); gcv.width = gcv.height = GS; const gg = gcv.getContext('2d'), gimg = gg.createImageData(GS, GS), g32 = new Uint32Array(gimg.data.buffer);
const GLAT = new Float32Array(GS * GS), GLON = new Float32Array(GS * GS), GN = []; {
  const R = GS / 2 - 1; for (let y = 0; y < GS; y++) for (let x = 0; x < GS; x++) { const px = (x + 0.5 - GS / 2) / R, py = (GS / 2 - y - 0.5) / R, d = px * px + py * py, i = y * GS + x;
    if (d >= 1) { GLAT[i] = 99; continue; } const pz = Math.sqrt(1 - d); GLAT[i] = Math.asin(py); GLON[i] = Math.atan2(px, pz); GN[i] = [px, py, pz]; } }
function renderGlobe(rot, L = [-0.55, 0.35, 0.76], texA = TEX_EARTH, texB = null, mix = 0, night = 0.22) {
  const ll = Math.hypot(...L), lx = L[0] / ll, ly = L[1] / ll, lz = L[2] / ll;
  for (let i = 0; i < GS * GS; i++) { const la = GLAT[i]; if (la === 99) { g32[i] = 0; continue; }
    let u = (GLON[i] + rot) / (2 * PI); u -= Math.floor(u); const tx = Math.min(TW - 1, u * TW | 0), ty = Math.min(TH - 1, (0.5 - la / PI) * TH | 0), k = ty * TW + tx;
    let c = texA[k]; if (texB && mix > 0) { const c2 = texB[k], m = mix; c = ((((c & 255) * (1 - m) + (c2 & 255) * m) | 0)) | ((((c >> 8 & 255) * (1 - m) + (c2 >> 8 & 255) * m) | 0) << 8) | ((((c >> 16 & 255) * (1 - m) + (c2 >> 16 & 255) * m) | 0) << 16); }
    const n = GN[i], dl = n[0] * lx + n[1] * ly + n[2] * lz, lit = dl > 0 ? 0.35 + 0.75 * Math.min(1, dl * 1.4) : night + 0.13 * Math.max(0, dl + 0.15) / 0.15, rim = 1 - n[2];
    let r = (c & 255) * lit, gr = (c >> 8 & 255) * lit, b = (c >> 16 & 255) * lit + 30 * rim * rim; if (dl <= 0) { r *= 0.7; b += 22; }
    g32[i] = 0xff000000 | (Math.min(255, b) << 16) | (Math.min(255, gr) << 8) | Math.min(255, r); }
  gg.putImageData(gimg, 0, 0); return gcv;
}
function drawGlobe(cx, cy, r, rot, o = {}) {
  const c = renderGlobe(rot, o.L, o.tex || TEX_EARTH, o.texB, o.mix || 0, o.night ?? 0.22);
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(o.tilt ?? -0.2); ctx.scale(o.sx || 1, o.sy || 1);
  glowC(0, 0, r * 1.25, '90,160,255', 0.35);
  ctx.drawImage(c, -r, -r, 2 * r, 2 * r);
  ctx.strokeStyle = 'rgba(140,200,255,.55)'; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(0, 0, r + 2, 0, 2 * PI); ctx.stroke();
  ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(0, 0, r + 4, 0, 2 * PI); ctx.stroke();
  if (o.after) o.after(r); ctx.restore();
}
// a point on the globe's front, from latitude (degrees) and screen-longitude (radians from the centre)
const gPt = (r, lat, lon = 0) => { const a = lat * PI / 180; return [r * Math.cos(a) * Math.sin(lon), -r * Math.sin(a)]; };

// ---------------------------------------------------------------- props
function car(x, y, s, col, t, spin = 0) { ctx.save(); ctx.translate(x, y); ctx.rotate(spin); ctx.scale(s, s);
  ctx.beginPath(); roundRect(-46, -30, 92, 22, 8); fs(col); ctx.beginPath(); ctx.moveTo(-26, -30); ctx.lineTo(-16, -48); ctx.lineTo(18, -48); ctx.lineTo(28, -30); ctx.closePath(); fs(col);
  ctx.fillStyle = '#bfe2ff'; ctx.fillRect(-14, -44, 13, 12); ctx.fillRect(3, -44, 13, 12); ctx.fillStyle = '#1a1c26'; blob(-26, -8, 11); blob(26, -8, 11); ctx.fillStyle = '#8a90a0'; blob(-26, -8, 4); blob(26, -8, 4); ctx.restore(); }
function tree(x, y, s, bend = 0, gone = 0) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.beginPath(); ctx.moveTo(-6, 0); ctx.quadraticCurveTo(-4 + bend * 20, -40, bend * 60, -70); ctx.lineTo(bend * 60 + 8, -70); ctx.quadraticCurveTo(6 + bend * 20, -40, 6, 0); ctx.closePath(); fs('#6b4a2e', 2.5);
  if (gone < 1) { ctx.save(); ctx.translate(bend * 60 + 4 + gone * 400, -88 - gone * 60); ctx.rotate(gone * 6); ctx.beginPath(); ctx.ellipse(0, 0, 40 - bend * 6, 34, bend * 0.5, 0, 2 * PI); fs('#2f8a46'); ctx.fillStyle = 'rgba(255,255,255,.12)'; blob(-10, -10, 14); ctx.restore(); } ctx.restore(); }
function building(x, y, w, h, col, t, lit = 0.5, n = 0) { ctx.beginPath(); ctx.rect(x, y - h, w, h); fs(col);
  for (let r = 0; r < Math.floor(h / 30) - 1; r++) for (let c = 0; c < Math.floor(w / 24); c++) { const on = hash(n * 31 + r * 7 + c) < lit; ctx.fillStyle = on ? 'rgba(255,214,120,.9)' : 'rgba(10,14,30,.75)'; ctx.fillRect(x + 8 + c * 24, y - h + 14 + r * 30, 12, 16); } }
function cityBack(t, dx = 0) {   // a night skyline, far
  for (let i = 0; i < 14; i++) { const w = 60 + 50 * hash(i), h = 120 + 200 * hash(i + 4), x = ((i * 90 - dx * 0.4) % 1260 + 1260) % 1260 - 150; building(x, 400, w, h, i % 2 ? '#1e2a48' : '#243358', t, 0.35, i); }
}
function street(t, dx = 0) {
  const g = ctx.createLinearGradient(0, 0, 0, 400); g.addColorStop(0, '#0b1230'); g.addColorStop(1, '#2a2f5a'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, 400); stars(t, 60);
  ctx.fillStyle = '#f4efd0'; blob(820, 80, 30); glowC(820, 80, 90, '255,240,200', 0.25);
  cityBack(t, dx);
  ctx.fillStyle = '#2b2e3a'; ctx.fillRect(0, 400, W, 140); ctx.fillStyle = '#3a3e4e'; ctx.fillRect(0, 400, W, 26); ctx.fillStyle = '#1e2029'; ctx.fillRect(0, 424, W, 4);
  ctx.fillStyle = '#e8d24a'; for (let x = -((dx) % 120); x < W; x += 120) ctx.fillRect(x, 492, 60, 6);
  for (let x = -((dx * 1) % 300) + 80; x < W + 60; x += 300) { ctx.fillStyle = '#3a3e4e'; ctx.fillRect(x - 4, 250, 8, 152); ctx.fillStyle = '#ffd77a'; blob(x + 18, 250, 7); glowC(x + 18, 258, 120, '255,215,120', 0.18); ctx.fillStyle = '#3a3e4e'; ctx.fillRect(x, 246, 22, 6); }
}
function cup(x, y, s) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.beginPath(); ctx.moveTo(-8, -10); ctx.lineTo(8, -10); ctx.lineTo(6, 10); ctx.lineTo(-6, 10); ctx.closePath(); fs('#f4f0e8', 2); ctx.fillStyle = '#8a5a2a'; ctx.fillRect(-7, -6, 14, 5); ctx.restore(); }
function windLines(t, a, n = 40, sp = 2400, col = '220,235,255') { ctx.save(); ctx.lineCap = 'round'; for (let i = 0; i < n; i++) { const y = hash(i) * H, L = 60 + 160 * hash(i + 2), x = ((hash(i + 4) * 1400 + t * sp * (0.6 + 0.6 * hash(i + 6))) % 1400) - 200;
  ctx.strokeStyle = `rgba(${col},${a * (0.25 + 0.5 * hash(i + 8))})`; ctx.lineWidth = 1.5 + 2 * hash(i + 3); ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + L, y); ctx.stroke(); } ctx.restore(); }
function debris(t, a, n = 26, sp = 1300) { for (let i = 0; i < n; i++) { const x = ((hash(i + 40) * 1300 + t * sp * (0.5 + hash(i + 41))) % 1300) - 150, y = 60 + hash(i + 42) * 420 + 20 * Math.sin(t * 3 + i);
  ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y); ctx.rotate(t * (3 + 5 * hash(i)) + i); ctx.fillStyle = ['#6b4a2e', '#8a90a0', '#2f8a46', '#c94f3d', '#d9c9a0'][i % 5]; ctx.strokeStyle = OL; ctx.lineWidth = 2; ctx.beginPath(); ctx.rect(-8 - 6 * hash(i), -5, 16 + 12 * hash(i), 10); ctx.fill(); ctx.stroke(); ctx.restore(); } }
function wave(x, top, t, w = 900) {   // a giant wave rolling in from the left, crest at x
  ctx.save(); const g = ctx.createLinearGradient(0, top, 0, H); g.addColorStop(0, '#2e7ec8'); g.addColorStop(1, '#0b2a55'); ctx.fillStyle = g; ctx.strokeStyle = OL; ctx.lineWidth = 4;
  ctx.beginPath(); ctx.moveTo(x - w, H + 10); ctx.lineTo(x - w, top + 60);
  for (let i = 0; i <= 20; i++) { const xx = x - w + i * w / 20 * 0.8; ctx.lineTo(xx, top + 40 + 10 * Math.sin(i + t * 4)); }
  ctx.quadraticCurveTo(x + 40, top - 60, x + 110, top + 30); ctx.quadraticCurveTo(x + 70, top + 10, x + 40, top + 60); ctx.quadraticCurveTo(x + 50, top + 220, x + 90, H + 10); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.fillStyle = 'rgba(240,250,255,.9)'; for (let i = 0; i < 18; i++) { const a = i / 17; blob(x - 60 + a * 160 + 8 * Math.sin(t * 9 + i), top + 10 - 50 * Math.sin(a * PI) + 30 * a * a, 10 + 6 * hash(i)); }
  ctx.strokeStyle = 'rgba(255,255,255,.25)'; ctx.lineWidth = 3; for (let i = 0; i < 6; i++) { ctx.beginPath(); ctx.moveTo(x - w + 40, top + 100 + i * 50); ctx.quadraticCurveTo(x - 200, top + 80 + i * 50, x + 30, top + 120 + i * 60); ctx.stroke(); }
  ctx.restore(); }
function sunDisk(x, y, r, t) { glowC(x, y, r * 3, '255,200,90', 0.45); ctx.fillStyle = '#ffd34a'; blob(x, y, r); ctx.strokeStyle = '#e88a1a'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * PI); ctx.stroke(); }
function thermo(x, y, k, hot) { ctx.beginPath(); roundRect(x - 12, y - 120, 24, 130, 12); fs('#f2f4f8'); ctx.fillStyle = hot ? '#ff3b2f' : '#4fb4ff'; ctx.fillRect(x - 6, y - 10 - 100 * k, 12, 100 * k + 10); ctx.beginPath(); ctx.arc(x, y + 14, 18, 0, 2 * PI); fs(hot ? '#ff3b2f' : '#4fb4ff'); }
function penguin(x, y, s, t) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.beginPath(); ctx.ellipse(0, -30, 18, 30, 0, 0, 2 * PI); fs('#1c2030'); ctx.fillStyle = '#f4f4f4'; ctx.beginPath(); ctx.ellipse(3, -26, 11, 22, 0, 0, 2 * PI); ctx.fill();
  ctx.fillStyle = '#fff'; blob(6, -48, 4); ctx.fillStyle = '#000'; blob(7, -48, 2); ctx.fillStyle = '#f5a623'; ctx.beginPath(); ctx.moveTo(14, -44); ctx.lineTo(24, -41); ctx.lineTo(14, -38); ctx.fill(); ctx.fillStyle = '#f5a623'; ctx.fillRect(-10, -2, 8, 4); ctx.fillRect(4, -2, 8, 4); ctx.restore(); }
function volcano(x, y, s, t, erupt) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.beginPath(); ctx.moveTo(-160, 0); ctx.lineTo(-30, -150); ctx.lineTo(30, -150); ctx.lineTo(160, 0); ctx.closePath(); fs('#3a2a2a', 4);
  if (erupt > 0) { glowC(0, -170, 200 * erupt, '255,90,30', 0.5); ctx.fillStyle = '#ff6a1a'; for (let i = 0; i < 14; i++) { const q = (t * 0.9 + hash(i)) % 1; blob(-40 + 80 * hash(i + 1) + (hash(i + 2) - 0.5) * 300 * q, -160 - 260 * q * erupt + 300 * q * q, 7 * (1 - q) + 3); }
    ctx.fillStyle = '#ff4a1a'; ctx.beginPath(); ctx.moveTo(-26, -150); ctx.lineTo(26, -150); ctx.lineTo(60, -60); ctx.lineTo(30, -90); ctx.lineTo(0, -40); ctx.lineTo(-20, -100); ctx.closePath(); ctx.fill();
    ctx.fillStyle = 'rgba(40,36,40,.75)'; for (let i = 0; i < 5; i++) blob(-30 + i * 18 + 20 * Math.sin(t + i), -200 - 60 * i * erupt, 40 + 10 * i); } ctx.restore(); }
function dino(x, y, s) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.beginPath(); ctx.moveTo(-120, -60); ctx.quadraticCurveTo(-60, -90, -10, -100); ctx.lineTo(30, -150); ctx.lineTo(90, -150); ctx.lineTo(100, -130); ctx.lineTo(60, -120); ctx.lineTo(50, -100);
  ctx.quadraticCurveTo(40, -60, 20, -40); ctx.lineTo(30, 0); ctx.lineTo(10, 0); ctx.lineTo(0, -30); ctx.lineTo(-20, -30); ctx.lineTo(-20, 0); ctx.lineTo(-40, 0); ctx.lineTo(-40, -40); ctx.quadraticCurveTo(-80, -50, -120, -60); ctx.closePath(); fs('#4e8a3c', 4);
  ctx.fillStyle = '#fff'; blob(70, -138, 5); ctx.fillStyle = '#000'; blob(71, -138, 2.5); ctx.strokeStyle = OL; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(40, -95); ctx.lineTo(55, -85); ctx.stroke(); ctx.restore(); }
function clockFace(x, y, r, h, m, lbl) { ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * PI); fs('#f4f0e2', 4); ctx.strokeStyle = OL; ctx.lineCap = 'round';
  for (let i = 0; i < 12; i++) { const a = i / 12 * 2 * PI; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x + Math.sin(a) * r * 0.8, y - Math.cos(a) * r * 0.8); ctx.lineTo(x + Math.sin(a) * r * 0.9, y - Math.cos(a) * r * 0.9); ctx.stroke(); }
  const ha = (h % 12 + m / 60) / 12 * 2 * PI, ma = m / 60 * 2 * PI; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + Math.sin(ha) * r * 0.5, y - Math.cos(ha) * r * 0.5); ctx.stroke(); ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + Math.sin(ma) * r * 0.75, y - Math.cos(ma) * r * 0.75); ctx.stroke();
  if (lbl) txt(lbl, x, y + r + 26, 26, '#ffcf33', 'center', 6); }

// ---------------------------------------------------------------- the time-since-stop counter (top left)
const CHAP = () => [['a1', 'SECOND 1', '00:00:01'], ['w1', 'MINUTE 1', '00:01:00'], ['g1', 'HOUR 1', '01:00:00'], ['d1', 'DAY 1', '24:00:00']];
function chapter(t) { const C = CHAP(); for (let i = 0; i < C.length; i++) { const t0 = ls(C[i][0]) - 0.3, t1 = t0 + 2.4; if (t < t0 || t > t1) continue; const k = popIn(t, t0, 0.3) * (1 - seg(t, t1 - 0.3, t1, lin));
  ctx.save(); ctx.globalAlpha = clamp(k); ctx.translate(W / 2, 120); ctx.scale(0.6 + 0.4 * k, 0.6 + 0.4 * k); ctx.fillStyle = 'rgba(180,20,30,.92)'; roundRect(-170, -46, 340, 92, 20); ctx.fill(); ctx.strokeStyle = '#fff'; ctx.lineWidth = 4; ctx.stroke(); txt(C[i][1], 0, -6, 48, '#fff', 'center', 0); txt('AFTER THE STOP', 0, 30, 18, '#ffd0d0', 'center', 0); ctx.restore(); } }
function clockHud(t) { if (t < ls('a1') - 0.3 || t > SCN.real) return; const C = CHAP(); let s = C[0][2]; for (const c of C) if (t >= ls(c[0]) - 0.3) s = c[2];
  ctx.save(); ctx.globalAlpha = seg(t, ls('a1') - 0.3, ls('a1'), lin) * (1 - seg(t, SCN.real - 0.4, SCN.real, lin)); ctx.fillStyle = 'rgba(8,10,20,.72)'; roundRect(18, 16, 240, 56, 14); ctx.fill(); ctx.strokeStyle = '#ff4a4a'; ctx.lineWidth = 3; ctx.stroke();
  ctx.fillStyle = Math.sin(t * 6) > 0 ? '#ff4a4a' : '#7a2020'; blob(42, 44, 8); txt('TIME SINCE STOP', 58, 30, 13, '#ffb0b0', 'left', 0, 800); txt(s, 58, 54, 26, '#fff', 'left', 0); ctx.restore(); }

// ---------------------------------------------------------------- captions (from the narration)
const HL = /(\d[\d,.]*\s*(?:kilometers an hour|kilometers|km\/h|hours|milliseconds|months|kilometres)?|supersonic|one second|zero|east|poles?|equator|speed of sound|six months|a whole year)/gi;
function captions(t) { const c = CAPS.find(c => t >= c[0] && t < c[1]); if (!c) return; const k = seg(t, c[0], c[0] + 0.12, lin);
  ctx.save(); ctx.globalAlpha = k; ctx.font = FNT(30, 800); const s = c[2]; const parts = []; let last = 0; s.replace(HL, (m, _g, off) => { parts.push([s.slice(last, off), 0]); parts.push([m, 1]); last = off + m.length; }); parts.push([s.slice(last), 0]);
  const w = parts.reduce((a, p) => a + ctx.measureText(p[0]).width, 0); let x = W / 2 - w / 2; const y = H - 44;
  ctx.fillStyle = 'rgba(5,7,15,.55)'; roundRect(W / 2 - w / 2 - 18, y - 26, w + 36, 52, 14); ctx.fill();
  ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round'; for (const [p, h] of parts) { ctx.lineWidth = 7; ctx.strokeStyle = OL; ctx.strokeText(p, x, y); ctx.fillStyle = h ? '#ffcf33' : '#fff'; ctx.fillText(p, x, y); x += ctx.measureText(p).width; } ctx.restore(); }

// ---------------------------------------------------------------- scenes
const SPIN = t => t * 0.35;
function sHook(t) {
  const u = t - SCN.hook, t2 = ls('h2'), t3 = ls('h3'), t4 = ls('h4'), t5 = ls('h5');
  if (t < t2 - 0.2) {   // the globe: you are here, moving fast
    space(t, t * 20); const z = lerp(1.25, 1.0, outQ(clamp(u / 1.2)));
    ctx.save(); ctx.translate(W / 2, H / 2 + 10); ctx.scale(z, z); ctx.translate(-W / 2, -H / 2);
    drawGlobe(W / 2, 290, 220, SPIN(t) + 2.0, { tilt: 0, after: r => { const p = gPt(r, 8, 0); ctx.fillStyle = '#ff3b3b'; blob(p[0], p[1], 9); ctx.strokeStyle = '#fff'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(p[0], p[1], 9 + 10 * ((t * 1.5) % 1), 0, 2 * PI); ctx.stroke();
      ctx.strokeStyle = '#ffcf33'; ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.beginPath(); ctx.arc(0, 0, r + 26, -2.2, -0.95); ctx.stroke(); ctx.fillStyle = '#ffcf33'; const a = -0.95; ctx.beginPath(); ctx.moveTo(Math.cos(a) * (r + 26) + 14, Math.sin(a) * (r + 26) - 2); ctx.lineTo(Math.cos(a) * (r + 12), Math.sin(a) * (r + 12) - 18); ctx.lineTo(Math.cos(a) * (r + 40), Math.sin(a) * (r + 40) - 8); ctx.fill(); } });
    ctx.restore();
    { const k = popIn(t, 0.15, 0.3), pu = 1 + 0.06 * Math.sin(t * 12); ctx.save(); ctx.translate(W / 2, 40); ctx.scale(k * pu, k * pu); ctx.fillStyle = 'rgba(200,20,30,.92)'; roundRect(-250, -26, 500, 52, 26); ctx.fill(); ctx.strokeStyle = '#fff'; ctx.lineWidth = 3; ctx.stroke(); txt('⚠ EARTH STOPS IN 1 SECOND', 0, 2, 28, '#fff', 'center', 0); ctx.restore(); }
    const k = popIn(t, ls('h1') + 1.4); if (k > 0) { ctx.save(); ctx.translate(760, 150); ctx.scale(k, k); chip('YOU ARE HERE', 0, -44, '#ff6a6a', 18); txt('1,670 KM/H', 0, 6, 46, '#ffcf33'); ctx.restore(); }
    return; }
  // street level: Red and Blue with coffee. Then the stop.
  const fl = t - T_STOP, dx = fl < 0 ? t * 30 : T_STOP * 30;
  ctx.save(); if (fl > 0 && fl < 0.6) shake(14 * (1 - fl / 0.6), t);
  street(t, dx);
  const fly = fl > 0 ? 1600 * inQ(clamp(fl / 0.9)) : 0, rise = fl > 0 ? 60 * Math.sin(clamp(fl / 0.9) * PI) : 0;
  car(640 + fly * 1.1, 470, 1.2, '#c94f3d', t, fl > 0 ? fl * 2 : 0);
  const pr = fl > 0 ? (() => { const p = standPose(0, 1, { face: 'shock', lean: 0.7 }); p.feet = [[-30, G - 20], [-10, G - 4]]; p.hands = [Hrel(p, -40, -40), Hrel(p, -30, -50)]; return p; })() : standPose(0, 1, { face: t < t3 + 1.2 ? 'happy' : 'neutral' });
  const pb = fl > 0 ? (() => { const p = standPose(0, -1, { face: 'shock', lean: 0.8 }); p.feet = [[-20, G - 24], [0, G - 6]]; p.hands = [Hrel(p, 30, -40), Hrel(p, 40, -50)]; return p; })() : standPose(0, -1, { face: 'neutral' });
  if (fl <= 0) { pr.hands[1] = Hrel(pr, 20, 30); }
  RED(330 + fly, 470 - rise, 1.25, pr, t); BLU(470 + fly * 0.95, 470 - rise * 0.8, 1.25, pb, t);
  if (fl <= 0) cup(330 + 34, 470 - 125, 1.1); else cup(380 + fly * 1.3, 360 - 200 * fl, 1.1);
  if (fl > 0) { windLines(t, clamp(fl * 3), 50, 3000); debris(t, clamp(fl * 2)); }
  ctx.restore();
  if (fl > -2.2 && fl < 0) { const k = popIn(t, T_STOP - 2.2); ctx.save(); ctx.translate(W / 2, 110); ctx.scale(k, k); txt('WHAT IF EARTH', 0, -30, 46); txt('STOPPED SPINNING?', 0, 24, 52, '#ffcf33'); ctx.restore(); }
  if (t >= t4 - 0.1) { const k = popIn(t, t4 - 0.1, 0.3); ctx.fillStyle = `rgba(120,0,0,${0.45 * clamp(k)})`; ctx.fillRect(0, 0, W, H); vignette(0.7, '60,0,0'); ctx.save(); ctx.translate(W / 2, 200); ctx.scale(k, k); txt('THE WORST SECOND', 0, -30, 60, '#fff'); txt('IN HISTORY', 0, 36, 60, '#ff4a4a'); ctx.restore(); }
  if (t >= t5 - 0.2) { const k = seg(t, t5 - 0.2, t5 + 0.2, lin); ctx.fillStyle = `rgba(3,5,13,${k})`; ctx.fillRect(0, 0, W, H); if (k > 0.5) { space(t); drawGlobe(W / 2, 300, 150, SPIN(t), { tilt: -0.3 }); const kk = popIn(t, t5 + 0.1); ctx.save(); ctx.translate(W / 2, 92); ctx.scale(kk, kk); txt('WHAT IF EARTH STOPPED', 0, -24, 44); txt('SPINNING... FOR 1 SECOND?', 0, 26, 44, '#ffcf33'); ctx.restore(); } }
}
function sSpin(t) {
  space(t, t * 10); const rot = SPIN(t), t3 = ls('s3'), t4 = ls('s4'), t5 = ls('s5');
  drawGlobe(390, 290, 220, rot, { tilt: 0, after: r => {
    if (t > ls('s2')) { ctx.strokeStyle = `rgba(255,207,51,${seg(t, ls('s2'), ls('s2') + 0.5, lin)})`; ctx.lineWidth = 5; ctx.setLineDash([12, 8]); ctx.lineDashOffset = -t * 40; ctx.beginPath(); ctx.ellipse(0, 0, r, r * 0.12, 0, 0, PI); ctx.stroke(); ctx.setLineDash([]); }
    const pin = (lat, col, on) => { if (!on) return; const p = gPt(r, lat, -0.15); ctx.fillStyle = col; blob(p[0], p[1], 8); ctx.strokeStyle = '#fff'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.arc(p[0], p[1], 8, 0, 2 * PI); ctx.stroke(); ctx.strokeStyle = col; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(r + 40, p[1]); ctx.stroke(); };
    pin(2, '#ffcf33', t > t3 - 0.2); pin(51, '#7fd4ff', t > t4 - 0.2); pin(90, '#ff6a6a', t > t5 - 0.2);
    if (t > t5 - 0.2) { const p = gPt(r, 90, 0); const pp = standPose(0, Math.sin(t * 3) > 0 ? 1 : -1, { face: 'dizzy' }); ctx.save(); ctx.translate(p[0], p[1] + 2); ctx.scale(0.28, 0.28); ctx.translate(0, -G); solve(pp); drawFigure(pp, RED_C, RED_D, t); ctx.restore(); }
  } });
  const row = (y, t0, a, b, col) => { const k = popIn(t, t0); if (k <= 0) return; ctx.save(); ctx.translate(800, y); ctx.scale(k, k); txt(a, 0, -16, 20, '#c8d4ff', 'center', 5, 800); txt(b, 0, 16, 40, col); ctx.restore(); };
  if (t > ls('s2') + 0.6) { const k = popIn(t, ls('s2') + 0.6); ctx.save(); ctx.translate(160, 40); ctx.scale(k, k); chip('40,000 KM IN 24 HOURS', 0, 0, '#ffcf33', 20); ctx.restore(); }
  row(300, t3 + 0.3, 'EQUATOR', '1,670 KM/H', '#ffcf33'); row(170, t4 + 0.3, 'LONDON', '1,000+ KM/H', '#7fd4ff'); row(430, t5 + 0.6, 'NORTH POLE', '0 KM/H', '#ff6a6a');
}
function sPlane(t) {
  const t3 = ls('p3'), al = t > t3 + 0.2;
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#0a1430'); g.addColorStop(1, '#1e2a55'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  for (let i = 0; i < 3; i++) { const wx = 150 + i * 290; ctx.save(); ctx.beginPath(); roundRect(wx - 70, 110, 140, 170, 50); ctx.clip(); const gs = ctx.createLinearGradient(0, 110, 0, 280); gs.addColorStop(0, '#081028'); gs.addColorStop(1, '#2a3a70'); ctx.fillStyle = gs; ctx.fillRect(wx - 70, 110, 140, 170);
    for (let j = 0; j < 5; j++) { const cx = ((hash(j + i * 7) * 400 - t * 260) % 400 + 400) % 400 + wx - 200; ctx.fillStyle = 'rgba(200,210,240,.55)'; ctx.beginPath(); ctx.ellipse(cx, 200 + 50 * hash(j + 3), 50, 14, 0, 0, 2 * PI); ctx.fill(); }
    stars(t, 12); ctx.restore(); ctx.strokeStyle = '#c8ccd8'; ctx.lineWidth = 10; ctx.beginPath(); roundRect(wx - 70, 110, 140, 170, 50); ctx.stroke(); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.beginPath(); roundRect(wx - 76, 104, 152, 182, 54); ctx.stroke(); }
  ctx.fillStyle = '#d8dce6'; ctx.fillRect(0, 0, W, 90); ctx.fillStyle = '#b8bccb'; ctx.fillRect(0, 84, W, 10); ctx.fillStyle = '#3a3f55'; ctx.fillRect(0, 410, W, 130);
  for (let i = 0; i < 4; i++) { const sx = 110 + i * 250; ctx.beginPath(); roundRect(sx - 50, 300, 100, 140, 20); fs('#2f4f8f'); ctx.beginPath(); roundRect(sx - 56, 380, 112, 40, 12); fs('#24407a'); }
  const p = sitPose(0, 1, { face: al ? 'shock' : 'happy' }); p.hands = [Hrel(p, 26, 34), Hrel(p, 30, 24)]; BLU(330, 420, 1.0, p, t); cup(330 + 46, 420 - 110, 1.0);
  const p2 = sitPose(0, 1, { face: al ? 'shock' : 'sleep' }); RED(580, 420, 1.0, p2, t);
  chip('900 KM/H', W / 2, 52, '#ffcf33', 26);
  if (al) { const a = 0.5 + 0.5 * Math.sin(t * 10); ctx.fillStyle = `rgba(255,30,30,${0.18 * a})`; ctx.fillRect(0, 0, W, H); txt('...UNTIL IT STOPS', W / 2, 200, 52, '#ff4a4a'); }
}
function sStop(t) {
  const q = t - T_BRAKE; ctx.save(); if (q > 0 && q < 0.8) shake(16 * (1 - q / 0.8), t);
  space(t); const rot = q < 0 ? SPIN(t) * 3 : SPIN(T_BRAKE) * 3 + 0.25 * (1 - Math.exp(-q * 8));
  drawGlobe(W / 2, 290, 210, rot, { tilt: -0.2 });
  if (q < 0) { ctx.strokeStyle = 'rgba(255,255,255,.4)'; ctx.lineWidth = 4; for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.arc(W / 2, 290, 240 + i * 16, -1.2 + t * 4 + i, -0.4 + t * 4 + i); ctx.stroke(); } }
  // the big red button
  const bx = 800, by = 420, press = q > -0.15 ? 1 : 0; ctx.beginPath(); roundRect(bx - 80, by, 160, 50, 10); fs('#3a3f55'); ctx.beginPath(); ctx.ellipse(bx, by + 6 - 4 + 12 * press, 62, 22, 0, 0, 2 * PI); fs('#ff2a2a', 4); txt('STOP', bx, by + 6 + 12 * press, 24, '#fff', 'center', 0);
  const pp = standPose(0, -1, { face: q > 0 ? 'shock' : 'sly' }); pp.hands = [Hrel(pp, 40, q > -0.15 ? 24 : -10), Hrel(pp, -10, 60)]; RED(bx + 90, by + 50, 0.9, pp, t);
  if (q > 0 && q < 0.25) { ctx.fillStyle = `rgba(255,255,255,${0.7 * (1 - q / 0.25)})`; ctx.fillRect(0, 0, W, H); }
  ctx.restore();
}
function sSec1(t) {
  const fl = t - T_FLING, t3 = ls('a3'), t4 = ls('a4');
  ctx.save(); if (fl > 0 && fl < 0.7) shake(16 * (1 - fl / 0.7), t);
  if (t < t3) {   // daylight street at the equator: everything goes east
    const g = ctx.createLinearGradient(0, 0, 0, 400); g.addColorStop(0, '#2a5aa8'); g.addColorStop(1, '#f0b070'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, 400);
    for (let i = 0; i < 9; i++) building(i * 120 - 20, 400, 100, 130 + 90 * hash(i + 2), ['#7a6a8a', '#8a7a6a', '#6a7a8a'][i % 3], t, 0.2, i + 20);
    ctx.fillStyle = '#5a5e6e'; ctx.fillRect(0, 400, W, 140); ctx.fillStyle = '#6e7282'; ctx.fillRect(0, 400, W, 24); ctx.fillStyle = '#e8d24a'; for (let x = 0; x < W; x += 120) ctx.fillRect(x, 492, 60, 6);
    const fly = fl > 0 ? 2000 * inQ(clamp(fl / 1.3)) : 0;
    tree(120 + fly * 0.6, 410, 1.1, fl > 0 ? clamp(fl * 2) : 0, fl > 0 ? clamp((fl - 0.3) * 1.5) : 0);
    car(260 + fly, 470, 1.1, '#2f8ac9', t, fl > 0 ? -fl * 1.5 : 0); car(820 + fly * 1.2, 470, 1.1, '#e0a030', t, fl > 0 ? fl : 0);
    const mk = face => { const p = standPose(0, 1, { face }); if (fl > 0) { p.lean = 0.9; p.feet = [[-30, G - 20], [-10, G - 4]]; p.hands = [Hrel(p, -40, -40), Hrel(p, -30, -50)]; } return p; };
    RED(480 + fly * 0.9, 470 - (fl > 0 ? 40 : 0), 1.15, mk(fl > 0 ? 'shock' : 'neutral'), t); BLU(600 + fly * 0.85, 470 - (fl > 0 ? 50 : 0), 1.15, mk(fl > 0 ? 'shock' : 'fear'), t);
    if (fl > 0) { windLines(t, clamp(fl * 2), 60, 3200, '255,255,255'); debris(t, clamp(fl * 1.5), 30, 1800); }
    if (fl < 0) { const k = popIn(t, ls('a1') + 0.6); ctx.save(); ctx.translate(W / 2, 200); ctx.scale(k, k); txt('THE GROUND STOPS', 0, 0, 44, '#fff'); ctx.restore(); }
    if (t > ls('a2') + 0.4) { const k = popIn(t, ls('a2') + 0.4); ctx.save(); ctx.translate(W / 2, 200); ctx.scale(k, k); txt('EVERYTHING ELSE KEEPS GOING', 0, -24, 38); txt('EAST → 1,670 KM/H', 0, 26, 46, '#ffcf33'); ctx.restore(); }
  } else {   // the list, flying past on the wind
    const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#3a6ab8'); g.addColorStop(1, '#c89060'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); windLines(t, 1, 70, 3000, '255,255,255');
    const items = [['PEOPLE', 0], ['CARS', 0.55], ['TREES', 1.1], ['EVEN THE OCEAN', 1.65]];
    items.forEach(([s, d], i) => { const tt = t - t3 - d * 1.15; if (tt < 0) return; const x = -200 + 1300 * clamp(tt / 2.4), y = 120 + i * 95;
      ctx.save(); ctx.translate(x, y); ctx.rotate(-0.05 + 0.1 * Math.sin(tt * 5)); if (i === 0) { const p = standPose(0, 1, { face: 'shock', lean: 0.8 }); p.feet = [[-30, G - 20], [-10, G - 4]]; p.hands = [Hrel(p, -40, -40), Hrel(p, -30, -50)]; RED(-90, 40, 0.5, p, t); }
      if (i === 1) car(-110, 30, 0.8, '#2f8ac9', t, tt * 2); if (i === 2) tree(-110, 30, 0.6, 0.6, 0); if (i === 3) { ctx.fillStyle = '#2e7ec8'; ctx.beginPath(); ctx.ellipse(-120, 10, 70, 26, 0, 0, 2 * PI); fs('#2e7ec8'); }
      txt(s, 10, 0, 46, i === 3 ? '#7fd4ff' : '#fff', 'left'); ctx.restore(); });
    if (t > t4) { const k = popIn(t, t4 + 0.6); ctx.fillStyle = 'rgba(5,8,20,.55)'; ctx.fillRect(0, 0, W, H); ctx.save(); ctx.translate(W / 2, H / 2 - 30); ctx.scale(k, k);
      for (let i = 0; i < 5; i++) { ctx.strokeStyle = `rgba(255,255,255,${0.5 - i * 0.09})`; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(220 - i * 60, -120 - i * 10); ctx.quadraticCurveTo(-20 - i * 70, 0, 220 - i * 60, 120 + i * 10); ctx.stroke(); }
      txt('FASTER THAN', 0, -40, 44); txt('THE SPEED OF SOUND', 0, 20, 52, '#ffcf33'); ctx.restore(); }
  }
  ctx.restore();
}
function sChart(t) {
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#101a38'); g.addColorStop(1, '#05070f'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  const bars = [['STRONGEST TORNADO', 480, '#7fd4ff', ls('c1') + 2.0], ['SPEED OF SOUND', 1235, '#c8d4ff', ls('c1') + 3.0], ['EARTH STOPS', 1670, '#ff4a4a', ls('c2') + 0.2]];
  txt('WIND SPEED (KM/H)', W / 2, 70, 34, '#ffcf33');
  bars.forEach(([n, v, col, t0], i) => { const y = 150 + i * 110, k = seg(t, t0, t0 + 0.9, outQ); txt(n, 60, y, 24, '#fff', 'left', 5, 800);
    const w = 720 * v / 1670 * k; ctx.beginPath(); roundRect(60, y + 22, Math.max(1, w), 48, 10); fs(col); if (k > 0.05) txt(Math.round(v * k).toLocaleString('en-US'), 60 + w + 14, y + 47, 30, col, 'left', 6);
    if (i === 0 && k > 0) { ctx.save(); ctx.translate(60 + w - 30, y + 46); ctx.fillStyle = 'rgba(220,230,255,.8)'; for (let j = 0; j < 5; j++) { ctx.beginPath(); ctx.ellipse(4 * Math.sin(t * 8 + j), -j * 7, 18 - j * 3, 4, 0, 0, 2 * PI); ctx.fill(); } ctx.restore(); } });
  if (t > ls('c2') + 1.0) { const k = popIn(t, ls('c2') + 1.0); ctx.save(); ctx.translate(770, 110); ctx.rotate(-0.06); ctx.scale(k, k); chip('3.5× A TORNADO', 0, 0, '#ff4a4a', 28); ctx.restore(); }
}
function sWind(t) {
  const u = t - SCN.wind, sc = t > ls('w3');
  ctx.save(); shake(3 + (sc ? 3 : 0), t);
  const g = ctx.createLinearGradient(0, 0, 0, 420); g.addColorStop(0, '#5a5040'); g.addColorStop(1, '#a08060'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, 420);
  ctx.fillStyle = 'rgba(120,100,70,.5)'; for (let i = 0; i < 6; i++) { ctx.beginPath(); ctx.ellipse(((i * 260 + t * 600) % 1300) - 200, 120 + i * 50, 260, 40, 0, 0, 2 * PI); ctx.fill(); }   // dust walls
  ctx.fillStyle = '#6a5a3a'; ctx.fillRect(0, 420, W, 120);
  for (let i = 0; i < 6; i++) { const x = 80 + i * 160, gone = sc ? clamp((t - ls('w3') - i * 0.25) / 1.2) : 0; tree(x, 425, 1.0, 0.7 + 0.1 * Math.sin(t * 20 + i), gone); }
  for (let i = 0; i < 3; i++) { const hx = 180 + i * 300, roof = sc ? clamp((t - ls('w3') - 0.4 - i * 0.3) / 1) : 0; ctx.beginPath(); ctx.rect(hx - 50, 360, 100, 64); fs('#c8b090');
    ctx.save(); ctx.translate(hx + roof * 700, 360 - roof * 120); ctx.rotate(roof * 3); ctx.beginPath(); ctx.moveTo(-60, 0); ctx.lineTo(0, -44); ctx.lineTo(60, 0); ctx.closePath(); fs('#a03a2a'); ctx.restore(); }
  windLines(t, 1, 90, 3600, '240,230,210'); debris(t, 1, 40, 2200);
  ctx.restore();
  if (t > ls('w2') + 0.3) { const k = popIn(t, ls('w2') + 0.3); ctx.save(); ctx.translate(W / 2, 200); ctx.scale(k, k); txt('SUPERSONIC WIND', 0, 0, 56, '#ffcf33'); ctx.restore(); }
  vignette(0.6, '40,20,0');
}
function sOcean(t) {
  const t2 = ls('o2'), x = lerp(-300, 700, seg(t, SCN.ocean + 0.3, t2 + 4.5, sm)), hit = t > t2 + 3.8;
  ctx.save(); if (hit) shake(10, t);
  const g = ctx.createLinearGradient(0, 0, 0, 420); g.addColorStop(0, '#1a2a4a'); g.addColorStop(1, '#4a6a8a'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, 420);
  for (let i = 0; i < 7; i++) building(500 + i * 70, 430, 60, 140 + 150 * hash(i + 9), ['#3a4a6a', '#4a5a7a'][i % 2], t, 0.4, i + 50);
  ctx.fillStyle = '#d8c48a'; ctx.fillRect(0, 430, W, 110); ctx.fillStyle = '#2e6aa8'; ctx.fillRect(0, 440, 300, 100);
  const pr = standPose(0, -1, { face: x > 100 ? 'shock' : 'neutral' }); if (x > 100) { pr.hands = [Hrel(pr, 20, -60), Hrel(pr, 30, -64)]; } RED(560, 470, 0.9, pr, t);
  wave(x, lerp(320, 120, seg(t, SCN.ocean, t2 + 2.5)), t, 1200);
  ctx.restore();
  if (t > t2 + 1.2) { const k = popIn(t, t2 + 1.2); ctx.save(); ctx.translate(780, 80); ctx.scale(k, k); chip('TALLER THAN SKYSCRAPERS', 0, 0, '#7fd4ff', 22); ctx.restore(); }
}
function sPoles(t) {
  const t2 = ls('q2'), t3 = ls('q3');
  if (t < t3 - 0.2) { space(t); drawGlobe(W / 2, 285, 210, 0.6 + t * 0.05, { tilt: 0, after: r => {
      if (t > t2) { const a = seg(t, t2, t2 + 0.6, lin); ctx.fillStyle = `rgba(60,255,120,${0.35 * a})`; for (const s of [-1, 1]) { ctx.beginPath(); ctx.ellipse(0, s * r * 0.86, r * 0.48, r * 0.16, 0, 0, 2 * PI); ctx.fill(); } ctx.save(); ctx.beginPath(); ctx.arc(0, 0, r, 0, 2 * PI); ctx.clip(); ctx.fillStyle = `rgba(255,40,40,${0.25 * a})`; ctx.fillRect(-r, -r * 0.35, 2 * r, r * 0.7); ctx.restore(); } } });
    if (t > t2 + 0.5) { chip('SAFE-ISH', W / 2 + 280, 110, '#5dff9a', 26); chip('SAFE-ISH', W / 2 + 280, 460, '#5dff9a', 26); chip('DANGER', W / 2 - 300, 285, '#ff4a4a', 26); }
    return; }
  const g = ctx.createLinearGradient(0, 0, 0, 380); g.addColorStop(0, '#0e1a3a'); g.addColorStop(1, '#3a5a8a'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, 380); stars(t, 50);
  ctx.fillStyle = 'rgba(80,255,160,.18)'; for (let i = 0; i < 3; i++) { ctx.beginPath(); for (let x = 0; x <= W; x += 20) ctx.lineTo(x, 80 + i * 30 + 30 * Math.sin(x * 0.01 + t + i)); ctx.lineTo(W, 0); ctx.lineTo(0, 0); ctx.fill(); }   // aurora
  ctx.fillStyle = '#e8f0f8'; ctx.fillRect(0, 380, W, 160); ctx.strokeStyle = '#9fb4c8'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, 380); ctx.lineTo(W, 380); ctx.stroke();
  const q = t - t3 - 1.0, sh = q > 0 ? 40 * outQ(clamp(q / 0.4)) : 0;
  const p = standPose(0, 1, { face: q > 0 && q < 1.2 ? 'shock' : 'proud', lean: q > 0 && q < 0.6 ? 0.4 : 0 }); RED(420 + sh, 470, 1.1, p, t); penguin(600 + sh * 1.2, 470, 1.2, t);
  ctx.fillStyle = '#c8302a'; ctx.beginPath(); roundRect(420 + sh - 32, 470 - 160, 64, 70, 16); ctx.globalAlpha = 0; ctx.fill(); ctx.globalAlpha = 1;
  ctx.fillStyle = 'rgba(255,120,40,.35)'; ctx.fillRect(0, 300, W, 80);   // the rest of the world, burning on the horizon
  for (let i = 0; i < 6; i++) glowC(100 + i * 160, 380, 90, '255,110,40', 0.35);
  chip('0 KM/H', 260, 140, '#5dff9a', 30);
}
function sGround(t) {
  ctx.save(); shake(5 + 4 * Math.sin(t * 3), t);
  const g = ctx.createLinearGradient(0, 0, 0, 400); g.addColorStop(0, '#1a0a0a'); g.addColorStop(1, '#6a2a1a'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, 400);
  const er = seg(t, ls('g3'), ls('g3') + 1); volcano(220, 400, 1.2, t, er); volcano(760, 400, 0.9, t, seg(t, ls('g3') + 0.5, ls('g3') + 1.5));
  ctx.fillStyle = '#4a3a30'; ctx.fillRect(0, 400, W, 140);
  const ck = seg(t, ls('g2'), ls('g2') + 3); ctx.strokeStyle = '#ff6a1a'; ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.beginPath(); let x = 0, y = 470; ctx.moveTo(x, y); for (let i = 0; i < 24 * ck; i++) { x += 40; y = 470 + 30 * Math.sin(i * 1.7); ctx.lineTo(x, y); } ctx.stroke(); glowC(W / 2, 470, 400 * ck, '255,110,30', 0.25);
  const p = standPose(0, 1, { face: 'fear' }); p.hands = [Hrel(p, -20, -40), Hrel(p, 20, -50)]; BLU(480 + 6 * Math.sin(t * 40), 445, 0.9, p, t);
  ctx.restore();
  if (t > ls('g2') + 1) chip('EARTHQUAKES EVERYWHERE', W / 2, 200, '#ff8a3a', 28);
}
function sDay(t) {
  const t2 = ls('d2'), t3 = ls('d3'), t4 = ls('d4');
  if (t < t2) { street(t, 0); const p = standPose(0, 1, { face: 'dizzy' }); RED(420, 470, 1.15, p, t); dizzyStars([420, 470 - 140], t); const p2 = lyingPose(0, { face: 'dizzy' }); BLU(600, 470, 1.0, p2, t); return; }
  if (t < t4) { space(t); const cx = W / 2, cy = 280, R = 200; sunDisk(cx, cy, 46, t);   // the year-long day
    ctx.strokeStyle = 'rgba(255,255,255,.2)'; ctx.lineWidth = 2; ctx.setLineDash([6, 8]); ctx.beginPath(); ctx.ellipse(cx, cy, R * 1.6, R * 0.9, 0, 0, 2 * PI); ctx.stroke(); ctx.setLineDash([]);
    const a = (t - t2) * 0.55, ex = cx + Math.cos(a) * R * 1.6, ey = cy + Math.sin(a) * R * 0.9, L = [cx - ex, -(cy - ey), 60];
    drawGlobe(ex, ey, 56, 1.2, { tilt: 0, L, night: 0.12, after: r => { const p = gPt(r, 10, 0.2); ctx.fillStyle = '#ff3b3b'; blob(p[0], p[1], 5); } });
    if (t > t2 + 1.2) { const k = popIn(t, t2 + 1.2); ctx.save(); ctx.translate(cx, 60); ctx.scale(k, k); txt('1 DAY = 1 YEAR', 0, 0, 46, '#ffcf33'); ctx.restore(); }
    if (t > t3 + 1) { chip('6 MONTHS OF DAY', 150, 420, '#ffcf33', 22); chip('6 MONTHS OF NIGHT', 810, 420, '#7fd4ff', 22); }
    return; }
  // split screen: baking and freezing
  ctx.save(); ctx.beginPath(); ctx.rect(0, 0, W / 2, H); ctx.clip(); let g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#ff9a3a'); g.addColorStop(1, '#ffd27a'); ctx.fillStyle = g; ctx.fillRect(0, 0, W / 2, H); sunDisk(120, 90, 50, t);
  ctx.fillStyle = '#e0a860'; ctx.fillRect(0, 410, W / 2, 130); for (let i = 0; i < 6; i++) { ctx.strokeStyle = 'rgba(255,255,255,.3)'; ctx.lineWidth = 2; ctx.beginPath(); for (let x = 0; x < W / 2; x += 10) ctx.lineTo(x, 300 + i * 18 + 4 * Math.sin(x * 0.08 + t * 6)); ctx.stroke(); }
  const p = standPose(0, 1, { face: 'strain' }); RED(240, 470, 1.1, p, t); sweatDrop(solve(Object.assign({}, p))); thermo(380, 360, 0.95, true); ctx.restore();
  ctx.save(); ctx.beginPath(); ctx.rect(W / 2, 0, W / 2, H); ctx.clip(); g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#050a20'); g.addColorStop(1, '#2a4a7a'); ctx.fillStyle = g; ctx.fillRect(W / 2, 0, W / 2, H); stars(t, 40);
  ctx.fillStyle = '#dce8f4'; ctx.fillRect(W / 2, 410, W / 2, 130); const p2 = standPose(0, -1, { face: 'shiver' === 1 ? 'fear' : 'fear' }); p2.hands = [Hrel(p2, 14, 10), Hrel(p2, 10, 14)]; BLU(720 + 2 * Math.sin(t * 50), 470, 1.1, p2, t); thermo(860, 360, 0.08, false);
  ctx.fillStyle = 'rgba(255,255,255,.8)'; for (let i = 0; i < 30; i++) blob(W / 2 + hash(i) * W / 2, (hash(i + 1) * H + t * 40) % H, 2); ctx.restore();
  ctx.fillStyle = OL; ctx.fillRect(W / 2 - 3, 0, 6, H); txt('BAKE', W / 4, 120, 56, '#fff'); txt('FREEZE', W * 3 / 4, 120, 56, '#7fd4ff');
}
function sBulge(t) {
  space(t); const t2 = ls('m2'), t3 = ls('m3'), t4 = ls('m4'), sx = 1 + 0.16 * seg(t, t2, t2 + 1.0) * (1 - seg(t, t3, t3 + 1.5)), mix = seg(t, t3 + 0.5, t4 + 0.5);
  drawGlobe(W / 2, 270, 190, 2.3 + t * 0.12, { tilt: 0, sx, sy: 1 / Math.sqrt(sx), tex: TEX_EARTH, texB: TEX_STOP, mix });
  if (t > t2 + 0.8 && t < t3 + 1) { chip('+21 KM', W / 2 + 290, 285, '#ffcf33', 28); ctx.strokeStyle = '#ffcf33'; ctx.lineWidth = 3; ctx.setLineDash([8, 6]); ctx.beginPath(); ctx.ellipse(W / 2, 270, 190, 190, 0, 0, 2 * PI); ctx.stroke(); ctx.setLineDash([]); }
  if (t > t3 && t < t4) { ctx.strokeStyle = '#7fd4ff'; ctx.lineWidth = 5; ctx.lineCap = 'round'; for (const s of [-1, 1]) for (const dx of [-80, 0, 80]) { const y0 = 285 + s * 30, y1 = 285 + s * 150, k = (t * 0.8 + dx * 0.003) % 1; ctx.beginPath(); ctx.moveTo(W / 2 + dx, lerp(y0, y1, k)); ctx.lineTo(W / 2 + dx, lerp(y0, y1, k) + s * 30); ctx.stroke(); } }
  if (t > t4 + 0.8) { chip('POLAR OCEAN', W / 2, 50, '#7fd4ff', 24); chip('SUPERCONTINENT', W / 2 + 330, 285, '#5dff9a', 24); chip('POLAR OCEAN', W / 2, 455, '#7fd4ff', 24); }
}
function sMagnet(t) {
  space(t); const fade = seg(t, ls('f2') + 1.4, ls('f2') + 3); const cx = 560, cy = 280;
  ctx.save(); ctx.globalAlpha = 1 - fade * 0.85; ctx.strokeStyle = '#a06aff'; ctx.lineWidth = 3; for (let i = 1; i <= 4; i++) for (const s of [-1, 1]) { ctx.beginPath(); ctx.ellipse(cx + s * 70 * i * 0.9, cy, 70 * i * 0.9, 50 * i, 0, 0, 2 * PI); ctx.stroke(); } ctx.restore();
  drawGlobe(cx, cy, 120, 1.0 + t * 0.1, { tilt: -0.3 });
  sunDisk(-60, cy, 140, t);
  for (let i = 0; i < 40; i++) { const k = (t * 0.6 + hash(i)) % 1, y = cy - 220 + 440 * hash(i + 3), x = 90 + k * 700; let yy = y; const d = Math.abs(y - cy);
    if (fade < 0.5 && x > cx - 360 && d < 240) yy = y + Math.sign(y - cy || 1) * Math.pow(clamp((x - cx + 360) / 300), 2) * (240 - d);
    if (fade < 0.5 && x > cx - 140 && d < 240) continue; ctx.fillStyle = fade > 0.5 && Math.hypot(x - cx, yy - cy) < 130 ? '#ff4a4a' : '#ffd27a'; blob(x, yy, 3); }
  chip(fade < 0.5 ? 'MAGNETIC SHIELD' : 'SHIELD WEAKENS', cx, 46, fade < 0.5 ? '#a06aff' : '#ff4a4a', 24);
}
function sReal(t) {
  const t2 = ls('r2'), t3 = ls('r3'), t4 = ls('r4'), t5 = ls('r5');
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#0e2a3a'); g.addColorStop(1, '#05101a'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  if (t < t3) { space(t); drawGlobe(W / 2, 300, 170, t * 0.4, { tilt: -0.3 }); const k = popIn(t, ls('r1') + 0.5); ctx.save(); ctx.translate(W / 2, 80); ctx.scale(k, k); txt('GOOD NEWS:', 0, -24, 40, '#5dff9a'); txt('IT CAN\'T HAPPEN', 0, 24, 48); ctx.restore();
    const p = standPose(0, 1, { face: 'happy' }); p.hands = [Hrel(p, -40, -60), Hrel(p, 40, -66)]; RED(160, 520, 0.9, p, t); const p2 = standPose(0, -1, { face: 'laugh' }); p2.hands = [Hrel(p2, -40, -60), Hrel(p2, 40, -66)]; BLU(800, 520, 0.9, p2, t); return; }
  if (t < t5) { space(t); drawGlobe(330, 290, 150, t * 0.4, { tilt: -0.3 }); const ma = t * 0.5; ctx.fillStyle = '#c8ccd6'; blob(330 + Math.cos(ma) * 260, 290 + Math.sin(ma) * 90, 34); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(330 + Math.cos(ma) * 260, 290 + Math.sin(ma) * 90, 34, 0, 2 * PI); ctx.stroke();
    clockFace(760, 250, 100, 23, 59 + (t * 2) % 1, t > t4 ? '+2 MS / CENTURY' : 'SLOWING DOWN'); return; }
  const g2 = ctx.createLinearGradient(0, 0, 0, H); g2.addColorStop(0, '#f0a050'); g2.addColorStop(1, '#6a3a20'); ctx.fillStyle = g2; ctx.fillRect(0, 0, W, H); sunDisk(150, 120, 50, t);
  ctx.fillStyle = '#4a6a2a'; ctx.fillRect(0, 430, W, 110); for (let i = 0; i < 5; i++) { ctx.fillStyle = '#2f5a2a'; ctx.beginPath(); ctx.ellipse(80 + i * 220, 430, 60, 120, 0, PI, 2 * PI); ctx.fill(); }
  dino(330, 440, 1.3); clockFace(760, 230, 100, 23, 30, '23.5-HOUR DAYS');
}
function sOutro(t) {
  const t2 = ls('e2'), endS = t2 + 5.5;
  if (t < endS) { const g = ctx.createLinearGradient(0, 0, W, 0); g.addColorStop(0, '#ff9a3a'); g.addColorStop(0.5, '#3a3a5a'); g.addColorStop(1, '#2a6ab8'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = OL; ctx.fillRect(W / 2 - 3, 0, 6, H); txt('EQUATOR', W / 4, 90, 56, '#fff'); txt('POLES', W * 3 / 4, 90, 56, '#fff'); txt('OR', W / 2, 280, 40, '#ffcf33');
    const p = standPose(0, 1, { face: 'grin' }); p.hands = [Hrel(p, 20, -70), Hrel(p, 6, 64)]; RED(W / 4, 440, 1.2, p, t);
    const p2 = standPose(0, -1, { face: 'cool' }); p2.hands = [Hrel(p2, 20, -70), Hrel(p2, 6, 64)]; BLU(W * 3 / 4, 440, 1.2, p2, t);
    if (t > t2) { const k = popIn(t, t2); ctx.save(); ctx.translate(W / 2, 180); ctx.scale(k, k); chip('COMMENT BELOW 👇', 0, 0, '#ffcf33', 28); ctx.restore(); } return; }
  // the end screen: room for YouTube's end-screen video and subscribe cards
  space(t); drawGlobe(W / 2 + 60, 430, 56, t * 0.3, { tilt: -0.3 });
  txt('WATCH NEXT', 250, 120, 40, '#ffcf33'); ctx.strokeStyle = 'rgba(255,255,255,.5)'; ctx.lineWidth = 3; ctx.setLineDash([10, 8]); ctx.beginPath(); roundRect(70, 160, 360, 203, 16); ctx.stroke(); ctx.beginPath(); ctx.arc(780, 260, 80, 0, 2 * PI); ctx.stroke(); ctx.setLineDash([]);
  ctx.save(); ctx.beginPath(); roundRect(72, 162, 356, 199, 14); ctx.clip(); ctx.fillStyle = '#05060c'; ctx.fillRect(72, 162, 356, 199); stars(t, 30); ctx.translate(250, 262); ctx.scale(1, 0.35); for (let i = 0; i < 3; i++) { ctx.strokeStyle = ['#ffb347', '#ff7a2a', '#ffe0a0'][i]; ctx.lineWidth = 10 - i * 3; ctx.beginPath(); ctx.arc(0, 0, 120 - i * 18, t * 0.5 + i, t * 0.5 + i + 5.2); ctx.stroke(); } ctx.restore(); glowC(250, 262, 70, '255,170,80', 0.5); ctx.fillStyle = '#000'; blob(250, 262, 40); txt('BLACK HOLE', 250, 335, 22, '#ffcf33', 'center', 5);
  txt('SUBSCRIBE', 780, 380, 30, '#fff');
}
const SC_FN = { hook: sHook, spin: sSpin, plane: sPlane, stop: sStop, sec1: sSec1, chart: sChart, wind: sWind, ocean: sOcean, poles: sPoles, ground: sGround, day: sDay, bulge: sBulge, magnet: sMagnet, real: sReal, outro: sOutro };

function frame(T) {
  const t = Math.min(T, END); ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  const s = sceneAt(t); ctx.save(); SC_FN[s](t); ctx.restore();
  const q = t - SCN[s]; if (s !== 'hook' && q >= 0 && q < 0.22) { ctx.fillStyle = `rgba(0,0,0,${0.85 * (1 - q / 0.22)})`; ctx.fillRect(0, 0, W, H); }   // quick cut
  vignette(0.35); chapter(t); clockHud(t);
  if (s !== 'outro' || t < ls('e2') + 5.5) captions(t);
}
//@SOUND
function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t >= 0 && t < END) fn(T0 + t, ...a); };
  const bed = (from, to, root, v = 1) => { for (let t = from; t < to - 0.1; t += 2) { tone(T0 + t, root, 3.2, { type: 'sawtooth', gain: 0.03 * v, lp: 420, a: 0.8 }); tone(T0 + t, root * 1.5, 3.2, { type: 'triangle', gain: 0.02 * v, a: 0.8 }); } };
  { const half = 0.3, prog = [[220, 262, 330], [175, 220, 262], [262, 330, 392], [196, 247, 294]];   // a soft running minor arpeggio, so the music never drops out
    for (let t = 0.2, i = 0; t < END - 0.3; t += half, i++) { const ch = prog[Math.floor(i / 8) % 4], v = t > ls('e2') + 5.5 ? 1.6 : 1; tone(T0 + t, ch[[0, 1, 2, 1][i % 4]], half * 1.8, { type: 'triangle', gain: 0.03 * v }); } }
  const pulse = (from, to, bpm, v = 1) => { const b = 60 / bpm; for (let t = from; t < to - 0.05; t += b) { tone(T0 + t, 55, 0.18, { f2: 38, gain: 0.22 * v }); noise(T0 + t + b / 2, 0.04, { type: 'highpass', f: 6000, gain: 0.03 * v }); } };
  const ORD = ORDER; ORD.forEach((k, i) => { const a = SCN[k], b = i < ORD.length - 1 ? SCN[ORD[i + 1]] : END; at(a, SFX.whoosh, 0.35);
    const root = { hook: 55, spin: 65.4, plane: 61.7, stop: 55, sec1: 49, chart: 55, wind: 46.2, ocean: 49, poles: 65.4, ground: 43.7, day: 58.3, bulge: 65.4, magnet: 55, real: 65.4, outro: 73.4 }[k];
    bed(a, b, root, 1); if (['sec1', 'wind', 'ocean', 'ground'].includes(k)) pulse(a, b, 120, 0.8); });
  at(T_STOP - 0.4, SFX.fall, 0.5); at(T_STOP, SFX.crash); at(T_STOP + 0.05, SFX.boom || SFX.thud); at(ls('h4'), SFX.thud);
  at(T_BRAKE - 0.6, tone, 900, 0.8, { type: 'sawtooth', f2: 300, gain: 0.05, lp: 2500 }); at(T_BRAKE, SFX.crash); at(T_BRAKE, SFX.thud);
  at(T_FLING, SFX.crash); at(T_FLING, SFX.whoosh, 1.2); for (let k = 0; k < 4; k++) at(ls('a3') + k * 1.15, SFX.whoosh, 0.4);
  at(ls('a4') + 0.6, SFX.boom || SFX.thud);
  for (let t = SCN.wind; t < SCN.ocean; t += 0.9) at(t, noise, 1.0, { type: 'bandpass', f: 500 + 300 * Math.random(), q: 0.6, gain: 0.12, a: 0.3 });
  at(ls('o2') + 3.8, SFX.crash); at(ls('o2') + 3.8, noise, 2.5, { type: 'lowpass', f: 900, f2: 200, gain: 0.5, a: 0.1 });
  for (let t = SCN.ground; t < SCN.day; t += 1.3) at(t, noise, 1.2, { type: 'lowpass', f: 140, gain: 0.35, a: 0.3 });
  at(ls('g3'), SFX.crash);
  at(SCN.outro, SFX.ding);
}
