// =====================================================================
//  THE BLACKOUT, Episode 2: DAY 2, TWO PATHS (16:9, upgraded look: textures, volumetric light, rain, grade, grain)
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
function guy(x, y, s, p, col, dk, t, sh = 1) { if (sh) { ctx.save(); const g = ctx.createRadialGradient(x + p.x * s, y, 0, x + p.x * s, y, 40 * s); g.addColorStop(0, 'rgba(0,0,0,.45)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.translate(x + p.x * s, y); ctx.scale(1, 0.18); ctx.translate(-x - p.x * s, -y); ctx.fillRect(x + p.x * s - 40 * s, y - 40 * s, 80 * s, 80 * s); ctx.restore(); } ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(0, -G); solve(p); drawFigure(p, col, dk, t); ctx.restore(); return p; }
const YOU = (x, y, s, p, t) => guy(x, y, s, p, RED_C, RED_D, t), JAY = (x, y, s, p, t) => guy(x, y, s, p, BLUE_C, BLUE_D, t);
const GREY = (x, y, s, p, t) => guy(x, y, s, p, '#6a7088', '#454a5e', t), SHADE = (x, y, s, p, t, c = '#2c3042', d = '#1e2130') => guy(x, y, s, p, c, d, t, 0);
const hpos = (x, y, s, p, i) => [x + p.hands[i][0] * s, y + (p.hands[i][1] - G) * s];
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
function bigNum(s, x, y, t, t0, col = '#ffcf33', size = 64, sub) { popAt(t, t0, x, y, () => { txt(s, 0, 0, size, col, 'center', 10); if (sub) txt(sub, 0, size * 0.75, 20, '#c8d4ff', 'center', 5, 800); }); }
