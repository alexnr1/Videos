// Midnight Breach engine: canvas core. Everything is drawn into C (a 1080x1920 2D context, or episode.json "size"); __jpg(t) returns a finished frame.
const [W, H] = window.SIZE || [1080, 1920], OL = '#05050a', { sin, cos, PI, abs, max, min, floor, hypot, atan2 } = Math, TAU = PI * 2;
const { END, CUE, CAPS, SUBS, WT } = TIMING;
const clamp = (x, a = 0, b = 1) => max(a, min(b, x)), lerp = (a, b, k) => a + (b - a) * k;
const eo = x => 1 - (1 - clamp(x)) ** 3, ei = x => clamp(x) ** 3, eio = x => { x = clamp(x); return x < .5 ? 4 * x ** 3 : 1 - (-2 * x + 2) ** 3 / 2; };
const back = x => { x = clamp(x); return 1 + 3.2 * (x - 1) ** 3 + 2.2 * (x - 1) ** 2; };
const rnd = n => { const x = sin(n * 127.1 + 311.7) * 43758.5453; return x - floor(x); };                       // stable per-seed random
const wob = (t, k = 0) => sin(t * 12.9 + k) * .5 + sin(t * 31.7 + k * 2.1) * .3 + sin(t * 57.3 + k * 3.7) * .2;     // fast noise
const pulse = (t, t0, a = .04, d = .22) => t < t0 - a ? 0 : t < t0 ? (t - t0 + a) / a : Math.exp(-(t - t0) / d);
const cue = n => { if (!(n in CUE)) throw new Error('unknown cue ' + n); return CUE[n]; };
const mix = (c1, c2, k) => { const p = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16)), a = p(c1), b = p(c2); return '#' + a.map((v, i) => Math.round(lerp(v, b[i], clamp(k))).toString(16).padStart(2, '0')).join(''); };
const rgba = (c, a) => `rgba(${[1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16)).join(',')},${a})`;

// ---------------------------------------------------------------- canvases and drawing helpers
const mk = (w = W, h = H) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c.getContext('2d'); };
const MAIN = mk(); let C = MAIN;
const G = (x, y, s, rot, fn, flip = false) => { C.save(); C.translate(x, y); if (rot) C.rotate(rot * PI / 180); C.scale(flip ? -s : s, s); fn(); C.restore(); };
const lin = (x0, y0, x1, y1, ...st) => { const g = C.createLinearGradient(x0, y0, x1, y1); st.forEach((c, i) => Array.isArray(c) ? g.addColorStop(c[0], c[1]) : g.addColorStop(i / (st.length - 1), c)); return g; };
const rad = (x, y, r, ...st) => { const g = C.createRadialGradient(x, y, 0, x, y, max(.01, r)); st.forEach((c, i) => Array.isArray(c) ? g.addColorStop(c[0], c[1]) : g.addColorStop(i / (st.length - 1), c)); return g; };
const D = d => new Path2D(d);
const poly = pts => { const p = new Path2D(); pts.forEach(([x, y], i) => i ? p.lineTo(x, y) : p.moveTo(x, y)); p.closePath(); return p; };
const smooth = (pts, closed = true) => { const p = new Path2D(), n = pts.length, q = i => closed ? pts[(i + n) % n] : pts[clamp(i, 0, n - 1)]; p.moveTo(...pts[0]);
  for (let i = 0; i < (closed ? n : n - 1); i++) { const [a, b, c, d] = [q(i - 1), q(i), q(i + 1), q(i + 2)]; p.bezierCurveTo(b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6, c[0] - (d[0] - b[0]) / 6, c[1] - (d[1] - b[1]) / 6, c[0], c[1]); } if (closed) p.closePath(); return p; };
const oval = (x, y, rx, ry = rx, rot = 0) => { const p = new Path2D(); p.ellipse(x, y, abs(rx), abs(ry), rot, 0, TAU); return p; };
const box = (x, y, w, h, r = 0) => { const p = new Path2D(); r ? p.roundRect(x, y, w, h, r) : p.rect(x, y, w, h); return p; };
const ink = (p, fill, sw = 5, col = OL) => { if (fill) { C.fillStyle = fill; C.fill(p); } if (sw) { C.lineWidth = sw; C.strokeStyle = col; C.lineJoin = 'round'; C.lineCap = 'round'; C.stroke(p); } };
const line = (p, sw, col, a = 1) => { C.save(); C.globalAlpha *= a; C.lineWidth = sw; C.strokeStyle = col; C.lineCap = 'round'; C.lineJoin = 'round'; C.stroke(typeof p === 'string' ? D(p) : p); C.restore(); };
const fade = (a, fn, op) => { if (a <= 0.003) return; C.save(); C.globalAlpha *= clamp(a); if (op) C.globalCompositeOperation = op; fn(); C.restore(); };
const clipTo = (p, fn) => { C.save(); C.clip(p); fn(); C.restore(); };
const fillAll = (c, a = 1, op) => fade(a, () => { C.setTransform(1, 0, 0, 1, 0, 0); C.fillStyle = c; C.fillRect(0, 0, W, H); }, op);
const limb = (pts, w0, w1, fill, sw = 5) => { const L = [], R = [], n = pts.length;      // tapered limb through joints, rounded ends and joints (no puppet knobs)
  for (let i = 0; i < n; i++) { const a = pts[max(0, i - 1)], b = pts[min(n - 1, i + 1)], d = hypot(b[0] - a[0], b[1] - a[1]) || 1, w = lerp(w0, w1, i / (n - 1)) / 2, nx = -(b[1] - a[1]) / d * w, ny = (b[0] - a[0]) / d * w; L.push([pts[i][0] + nx, pts[i][1] + ny]); R.push([pts[i][0] - nx, pts[i][1] - ny]); }
  const cap = (p, a, w) => [p[0] + (p[0] - a[0]) / (hypot(p[0] - a[0], p[1] - a[1]) || 1) * w * .4, p[1] + (p[1] - a[1]) / (hypot(p[0] - a[0], p[1] - a[1]) || 1) * w * .4];
  ink(smooth([...L, cap(pts[n - 1], pts[n - 2], w1), ...R.reverse(), cap(pts[0], pts[1], w0)]), fill, sw); };
const bend = (a, c, L1, L2, dir) => {      // two-bone IK: the middle joint between a and c, and the reached end
  const dx = c[0] - a[0], dy = c[1] - a[1], d0 = hypot(dx, dy) || 1, d = min(d0, (L1 + L2) * .999), ux = dx / d0, uy = dy / d0, A = (L1 * L1 - L2 * L2 + d * d) / (2 * d), h = Math.sqrt(max(0, L1 * L1 - A * A)) * dir;
  return [[a[0] + ux * A - uy * h, a[1] + uy * A + ux * h], [a[0] + ux * d, a[1] + uy * d]]; };
const txt = (s, x, y, size, fill = '#fff', o = {}) => { C.save(); C.font = `${size}px Anton`; C.textAlign = o.align || 'center'; C.letterSpacing = (o.ls ?? 2) + 'px'; C.globalAlpha *= o.a ?? 1;
  if (o.sw) { C.lineWidth = o.sw; C.strokeStyle = o.stroke || '#000'; C.lineJoin = 'round'; C.strokeText(s, x, y); } C.fillStyle = fill; C.fillText(s, x, y); C.restore(); };

// ---------------------------------------------------------------- cached sprites and lit actors
const CACHE = {}; const sprite = (key, w, h, draw) => { if (!CACHE[key]) { const keep = C; C = mk(w, h); draw(); CACHE[key] = C.canvas; C = keep; } return CACHE[key]; };
const LAY = [mk(), mk(), mk()]; let LI = 0;
// draw a character on its own layer, light it (rim, shade, tint), then put it on the frame.  o.rim [dx,dy,colour,alpha], o.shade [colour,alpha,fromY,toY], o.tint, o.blur, o.a
function actor(draw, o = {}) {
  const base = C, m = base.getTransform(), L = LAY[LI], X = LAY[2]; LI++; L.setTransform(1, 0, 0, 1, 0, 0); L.clearRect(0, 0, W, H); L.setTransform(m); L.globalAlpha = 1; L.globalCompositeOperation = 'source-over'; C = L; draw(); L.setTransform(1, 0, 0, 1, 0, 0);
  if (o.shade) { L.globalCompositeOperation = 'source-atop'; const [c, a, y0 = 0, y1 = H] = o.shade, g = L.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, rgba(c, 0)); g.addColorStop(1, rgba(c, a)); L.fillStyle = g; L.fillRect(0, 0, W, H); }
  if (o.side) { L.globalCompositeOperation = 'source-atop'; const [c, a, x0, x1] = o.side, g = L.createLinearGradient(x0, 0, x1, 0); g.addColorStop(0, rgba(c, 0)); g.addColorStop(1, rgba(c, a)); L.fillStyle = g; L.fillRect(0, 0, W, H); }
  if (o.tint) { L.globalCompositeOperation = 'source-atop'; L.fillStyle = rgba(o.tint[0], o.tint[1]); L.fillRect(0, 0, W, H); }
  for (const r of o.rims || (o.rim ? [o.rim] : [])) { const [dx, dy, c, a = .9] = r; X.setTransform(1, 0, 0, 1, 0, 0); X.globalCompositeOperation = 'copy'; X.drawImage(L.canvas, 0, 0); X.globalCompositeOperation = 'destination-out'; X.drawImage(L.canvas, dx, dy); X.globalCompositeOperation = 'source-in'; X.fillStyle = c; X.fillRect(0, 0, W, H);
    L.globalCompositeOperation = 'source-atop'; L.globalAlpha = a; L.drawImage(X.canvas, 0, 0); L.globalAlpha = 1; }
  L.globalCompositeOperation = 'source-over'; C = base; LI--; base.save(); base.setTransform(1, 0, 0, 1, 0, 0); base.globalAlpha *= o.a ?? 1; if (o.blur) base.filter = `blur(${o.blur}px)`; base.drawImage(L.canvas, 0, 0); base.restore();
}

// ---------------------------------------------------------------- 2D camera, shake, flashes
let CAPHOT = '#ff8a1e', SUBLINE = true, CAPON = true, GRAINA = .1;      // set once per series: the keyword colour, and whether the small sentence line shows
let SHK = 0, CAPCOL = '#fff', CAPY = 1420, VIG = 1, GRADE = ['#1c3a66', .18]; const SHAKES = [], REDS = [], FLASHES = [];
const shakeAt = t => { let a = SHK; for (const [s, k] of SHAKES) a += k * pulse(t, s, .02, .3); return [wob(t, 1) * a, wob(t, 2) * a]; };
const cam = (t, x, y, z, rot = 0) => { const [sx, sy] = shakeAt(t); C.setTransform(1, 0, 0, 1, 0, 0); C.translate(W / 2 + sx, H / 2 + sy); C.rotate(rot * PI / 180); C.scale(z, z); C.translate(-x, -y); };
const flat = () => C.setTransform(1, 0, 0, 1, 0, 0);

// ---------------------------------------------------------------- atmosphere
const glow = (x, y, r, col, a = 1) => fade(a, () => { C.fillStyle = rad(x, y, r, rgba(col, .9), [.35, rgba(col, .28)], rgba(col, 0)); C.fillRect(x - r, y - r, 2 * r, 2 * r); }, 'screen');
const motes = (t, n = 40, col = '#cfe0ff', a = .5, seed = 0, sp = 1, big = 1) => { flat(); for (let i = 0; i < n; i++) { const z = .4 + rnd(i + seed) * 1.6, x = (rnd(i * 3.1 + seed) * W + t * 14 * z * sp + sin(t * .7 + i) * 26) % W, y = (rnd(i * 7.7 + seed) * H + t * 20 * z * sp) % H, r = z * 2.2 * big; fade(a * (.35 + .65 * abs(sin(t * .9 + i * 1.7))), () => { C.fillStyle = z > 1.6 ? rad(x, y, r * 2.4, rgba(col, .8), rgba(col, 0)) : col; C.beginPath(); C.arc(x, y, z > 1.6 ? r * 2.4 : r, 0, TAU); C.fill(); }); } };
const mist = (t, y, h, col = '#7f9cc8', a = .3, sp = 1) => { flat(); const im = sprite('mist', 1080, 400, () => { for (let i = 0; i < 26; i++) { const x = rnd(i) * 1080, yy = 200 + (rnd(i + 50) - .5) * 180, r = 90 + rnd(i + 90) * 130; for (const dx of [-1080, 0, 1080]) { C.fillStyle = rad(x + dx, yy, r, 'rgba(255,255,255,.16)', 'rgba(255,255,255,0)'); C.fillRect(x + dx - r, yy - r, 2 * r, 2 * r); } } });
  const tn = sprite('mist' + col, 1080, 400, () => { C.drawImage(im, 0, 0); C.globalCompositeOperation = 'source-in'; C.fillStyle = col; C.fillRect(0, 0, 1080, 400); }); fade(a, () => { for (const [k, v] of [[1, 18], [1.4, -31]]) { const o = ((t * v * sp) % 1080 + 1080) % 1080; for (const dx of [-1080, 0]) C.drawImage(tn, o + dx, y - h * k / 2, 1081, h * k); } }); };
const dustFall = (t, t0, x, w, n = 26, y0 = 0, col = '#c8c4b8') => { const k = t - t0; if (k < 0 || k > 2.2) return; for (let i = 0; i < n; i++) { const d = rnd(i + t0) * .5, q = k - d; if (q < 0) continue; const xx = x + (rnd(i * 5 + t0) - .5) * w + sin(q * 4 + i) * 6, yy = y0 + q * q * 620 + q * 90, r = 1.5 + rnd(i * 9) * 5; fade((1 - q / 1.8) * .8, () => { C.fillStyle = col; C.fillRect(xx, yy, r, r * 1.3); }); } };

// ---------------------------------------------------------------- post: vignette, grade, flashes, film grain, captions
const VIGN = () => sprite('vig', W, H, () => { C.save(); C.scale(1, H / W); C.fillStyle = rad(W / 2, W / 2, W * .76, [0, 'rgba(0,0,0,0)'], [.52, 'rgba(0,0,0,0)'], [1, 'rgba(2,3,10,.86)']); C.fillRect(0, 0, W, W); C.restore(); });
const REDV = () => sprite('redv', W, H, () => { C.save(); C.scale(1, H / W); C.fillStyle = rad(W / 2, W / 2, W * .74, [0, 'rgba(255,20,10,0)'], [.45, 'rgba(255,20,10,0)'], [1, 'rgba(255,20,10,.8)']); C.fillRect(0, 0, W, W); C.restore(); });
const GRAIN = i => sprite('grain' + i, 540, 960, () => { const d = C.createImageData(540, 960); let s = 12345 + i * 777; for (let k = 0; k < d.data.length; k += 4) { s = (s * 16807) % 2147483647; const v = 128 + ((s / 2147483647) - .5) * 150; d.data[k] = d.data[k + 1] = d.data[k + 2] = v; d.data[k + 3] = 255; } C.putImageData(d, 0, 0); });
function post(t) {
  flat(); C.globalAlpha = 1; if (GRADE) fillAll(GRADE[0], GRADE[1], 'soft-light'); fade(VIG, () => C.drawImage(VIGN(), 0, 0));
  let r = 0; for (const s of REDS) r = max(r, pulse(t, s, .03, .7)); fade(r, () => C.drawImage(REDV(), 0, 0)); let f = 0; for (const s of FLASHES) f = max(f, pulse(t, s, .02, .12)); fillAll('#ffffff', f * .8);
  fade(GRAINA, () => { C.imageSmoothingEnabled = false; C.drawImage(GRAIN(floor(t * 15) % 4), 0, 0, W, H); C.imageSmoothingEnabled = true; }, 'overlay');
}
function captions(t) {
  if (!CAPON || CAPY > 2000 || window.NOCAP) return; flat(); const c = CAPS.find(c => t >= c[0] && t < c[1]), s = SUBS.find(s => t >= s[0] && t < s[1]);
  if (c) { const [t0, , text, hot] = c, sz = text.length > 13 ? 100 : 124, ws = text.split(' '), k = .55 + .45 * back((t - t0) / .12); C.save(); C.translate(W / 2, CAPY - 40); C.scale(k, k); C.font = `${sz}px Anton`; C.letterSpacing = '2px'; C.textAlign = 'left'; C.lineJoin = 'round';
    const wd = C.measureText(text).width, sp = C.measureText(' ').width; let x = -wd / 2; C.save(); C.shadowColor = 'rgba(0,0,0,.85)'; C.shadowBlur = 22; C.shadowOffsetY = 10; C.lineWidth = sz * .17; C.strokeStyle = '#000'; C.strokeText(text, x, 40); C.restore();
    ws.forEach((w, i) => { C.fillStyle = hot[i] ? CAPHOT : CAPCOL; C.fillText(w, x, 40); x += C.measureText(w).width + sp; }); C.restore(); }
  if (s && SUBLINE) txt(s[2].toUpperCase(), W / 2, CAPY + 92, s[2].length > 34 ? 36 : 41, '#dfe4ee', { sw: 9, ls: 1.5 });
}

// ---------------------------------------------------------------- shots.  SH('CUE' or 'CUE+0.3', (lt, t, d) => {...})   lt = seconds into the shot, d = its length
const SHOTS = []; const at = q => { if (typeof q === 'number') return q; const m = q.match(/^(\w+)([+-][\d.]+)?$/); return cue(m[1]) + (+m[2] || 0); };
const SH = (q, fn) => { const t = at(q); if (SHOTS.length && t <= SHOTS.at(-1)[0]) throw new Error(`shot ${q} (${t}) is not after the previous one (${SHOTS.at(-1)[0]})`); SHOTS.push([t, fn]); };
window.__frame = t => { SHK = 0; CAPCOL = '#fff'; CAPY = 1420; VIG = 1; GRADE = ['#1c3a66', .18]; C = MAIN; LI = 0; C.setTransform(1, 0, 0, 1, 0, 0); C.globalAlpha = 1; C.globalCompositeOperation = 'source-over'; C.filter = 'none'; C.fillStyle = '#05060c'; C.fillRect(0, 0, W, H);
  let k = 0; SHOTS.forEach((s, i) => { if (s[0] <= t + 1e-6) k = i; }); const t0 = SHOTS[k][0], t1 = SHOTS[k + 1]?.[0] ?? END; SHOTS[k][1](t - t0, t, t1 - t0); post(t); captions(t); };
window.__jpg = (t, q) => { window.__frame(t); return MAIN.canvas.toDataURL('image/jpeg', q).split(',')[1]; };
const IMG = {}; window.addEventListener('load', async () => { const f = new FontFace('Anton', `url(data:font/ttf;base64,${FONT64})`); document.fonts.add(await f.load()); await Promise.all(Object.entries(IMAGES).map(async ([k, v]) => { const i = new Image(); i.src = v; await i.decode(); IMG[k] = i; })); document.body.appendChild(MAIN.canvas); __frame(0); window.READY = true; });
