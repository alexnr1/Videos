// ======================================================= MIDNIGHT BREACH #1: Spring-heeled Jack (canvas compositor)
const W = 1080, H = 1920;
const I = {}; let nLoaded = 0;
for (const n in SRC) { const im = new Image(); im.onload = () => { if (++nLoaded === Object.keys(SRC).length) document.fonts.load('100px Anton').then(() => { window.READY = true; }); }; im.src = SRC[n]; I[n] = im; }
const s = id => VT[id][0], e = id => VT[id][1];
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const eout = x => 1 - Math.pow(1 - clamp(x), 3), ein = x => Math.pow(clamp(x), 3);
const eio = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const lerp = (a, b, t) => a + (b - a) * t;
const hash = n => { const x = Math.sin(n * 12.9898) * 43758.5453; return x - Math.floor(x); };
const chunkT = sub => { const c = CH.find(c => c.txt.includes(sub)); return c ? c.s : 0; };

// ---- timeline
const LAND = 1.75, STAMP = LAND + 0.12;
const T1 = s('l02') - 0.05, T2 = s('l03') - 0.1, T3 = s('l04') - 0.1, T4 = s('l06') - 0.1, T5 = s('l07') - 0.1, T6 = s('l09') - 0.15, T7 = s('l12') - 0.25;
const WRONG = s('l08') + 0.02, SEAL = s('l12') + 0.02, EYES = s('l13') - 0.1;
const FIRE = chunkT('FIRE'), FLAME = s('l05') + 0.05, SL1 = s('l06') + 0.1, SL2 = chunkT('METAL'), LIGHT = chunkT('LIGHT'), SCREAM = chunkT('SCREAM'), LAMPS = chunkT('LAMPS'), DARK = chunkT('DARK');
const HITS = [[LAND, 26, .35], [STAMP, 34, .45], [T1, 10, .25], [FIRE, 12, .3], [FLAME, 22, .7], [SL1, 18, .3], [SL2, 24, .35], [WRONG, 40, .55], [LIGHT, 16, .35], [SCREAM, 22, .4], [SEAL, 30, .4], [EYES, 26, .35]];
const CUTS = [T1, T2, T3, T4, T5, T6, T7];
function wheelAngle(t) {   // degrees: spins hard, lands on 13 at LAND, tiny settle
  if (t < LAND) return -(1 - eout(t / LAND)) * 1926;
  const u = t - LAND; return 3.5 * Math.sin(u * 24) * Math.exp(-u * 9);
}

// ---- drawing helpers (world = 1080x1920 layer space)
function L(n, a = 1) { ctx.globalAlpha = a; ctx.drawImage(I[n], 0, 0, W, H); ctx.globalAlpha = 1; }
function LA(n, ax, ay, x, y, sc = 1, rot = 0, a = 1) {   // draw a layer so its anchor (ax,ay) lands at (x,y)
  ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y); ctx.rotate(rot * Math.PI / 180); ctx.scale(sc, sc); ctx.drawImage(I[n], -ax, -ay, W, H); ctx.restore();
}
function glow(x, y, r, col, a) { const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, col.replace('A', a)); g.addColorStop(1, col.replace('A', 0)); ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); }
function camera(t, z, fx, fy) {
  let sx = 0, sy = 0, rot = 0;
  for (const [h, st, d] of HITS) { const u = t - h; if (u >= 0 && u < d) { const k = st * Math.pow(1 - u / d, 2); const f = Math.floor(t * 30); sx += (hash(f + h) * 2 - 1) * k; sy += (hash(f * 1.7 + h) * 2 - 1) * k; rot += (hash(f * 2.3 + h) * 2 - 1) * k * 0.0009; } }
  ctx.translate(540 + sx, 960 + sy); ctx.rotate(rot); ctx.scale(z, z); ctx.translate(-fx, -fy);
}

// ---- shots
function shotWheel(t) {
  const z = t < 0.5 ? lerp(1.5, 1.0, eout(t / 0.5)) : t < LAND ? 1.0 : lerp(1.0, 1.05, eout((t - LAND) / 0.25));
  camera(t, z, 540, t < LAND ? 960 : lerp(960, 930, eout((t - LAND) / .25)));
  L('w_bg');
  for (const [bx, dir] of [[90, 1], [990, -1]]) {   // rotating red beacon beams
    ctx.save(); ctx.translate(bx, 330); ctx.rotate(dir * t * 3.2 + (dir < 0 ? Math.PI : 0));
    const g = ctx.createLinearGradient(0, 0, 1300, 0); g.addColorStop(0, 'rgba(255,40,30,.5)'); g.addColorStop(1, 'rgba(255,40,30,0)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(1300, -240); ctx.lineTo(1300, 240); ctx.closePath(); ctx.fill(); ctx.restore();
    glow(bx, 330, 170, 'rgba(255,59,48,A)', .55 + .35 * Math.sin(t * 14));
  }
  glow(540, 905, 520, 'rgba(255,26,26,A)', t > LAND ? .35 + .2 * Math.sin(t * 16) : .18);
  const ang = wheelAngle(t);
  ctx.save(); ctx.translate(540, 905); ctx.rotate(ang * Math.PI / 180); ctx.translate(-540, -905);
  L('w_ring');
  if (t < LAND) L(Math.floor(t / 0.07) % 2 ? 'w_bulbs0' : 'w_bulbs1'); else { if (Math.floor((t - LAND) / 0.12) % 2 === 0) { L('w_bulbs0'); L('w_bulbs1'); } }
  ctx.restore();
  if (t < LAND) {   // motion-blur arcs while spinning
    const sp = (1 - eout(t / LAND)); ctx.strokeStyle = `rgba(255,255,255,${0.10 * sp})`; ctx.lineWidth = 12; ctx.lineCap = 'round';
    for (let k = 0; k < 7; k++) { const r = 226 + k * 26, a0 = -ang * Math.PI / 180 * 0 + t * 9 + k; ctx.beginPath(); ctx.arc(540, 905, r, a0, a0 + 1.3 * sp + 0.2); ctx.stroke(); }
  }
  if (t >= LAND) L('w_hot', clamp((t - LAND) / 0.05) * (Math.floor((t - LAND) / 0.09) < 3 ? (Math.floor((t - LAND) / 0.09) % 2 ? .3 : 1) : 1));
  L('w_hub');
  if (t >= STAMP) { const u = (t - STAMP) / 0.13; LA('stamp', 540, 960, 560, 1470, lerp(2.4, 1, eout(u)), 0, clamp(u * 1.5)); }
}
function shotCell(t) {
  const u = (t - T1) / (T2 - T1);
  camera(t, lerp(1.0, 1.06, eio(u)), 540, lerp(960, 880, eio(u)));
  L('cell');
  const p = .55 + .45 * Math.sin(t * 5);
  for (const x of [484.6, 595.4]) glow(x, 559, 70, 'rgba(255,60,30,A)', .5 * p);
  glow(90, 150, 260, 'rgba(255,40,30,A)', .35 + .3 * Math.sin(t * 13)); glow(990, 150, 260, 'rgba(255,40,30,A)', .35 + .3 * Math.cos(t * 13));
}
function jackPass(t, t0, dur, x0, y0, x1, y1, lift, sc, rot0, rot1, layer = 'jdive_cool') {
  const p = (t - t0) / dur; if (p < -0.05 || p > 1.05) return;
  for (let k = 6; k >= 1; k--) {   // blue fire trail
    const q = p - k * 0.028; if (q < 0) continue;
    const x = lerp(x0, x1, q), y = lerp(y0, y1, q) - lift * Math.sin(Math.PI * q);
    glow(x, y - 160 * sc, 60 * sc * (1 - k / 8) + 20, 'rgba(111,208,255,A)', .5 * (1 - k / 7));
  }
  const x = lerp(x0, x1, p), y = lerp(y0, y1, p) - lift * Math.sin(Math.PI * p);
  LA(layer, 540, 960, x, y, sc, lerp(rot0, rot1, p));
}
function shotSky(t) {
  const u = t - T2;
  const p = clamp((u - 0.1) / 2.5); const jx = lerp(-260, 1340, p);
  camera(t, 1.05, 540 + (jx - 540) * 0.06, 960);
  L('sky');
  jackPass(t, T2 + 0.1, 2.5, -260, 1350, 1340, 1150, 820, 1.0, -28, 26);
}
function shotFace(t) {
  const u = (t - T3) / (T4 - T3);
  camera(t, lerp(1.0, 1.16, eio(u)), 540, lerp(700, 760, eio(u)));
  ctx.drawImage(I.zface, 0, 0, W, H);
  const fl = t > FIRE - .05 ? Math.exp(-(t - FIRE) * 2.2) : 0;
  const p = .6 + .4 * Math.sin(t * 7);
  for (const x of [429, 651]) { glow(x, 538, 120 + 160 * fl, 'rgba(255,50,20,A)', .45 * p + .55 * fl); glow(x, 538, 34, 'rgba(255,240,200,A)', .35 * fl); }
  if (t >= FLAME) {   // blue fire bursting out of the grin, at the camera
    const v = t - FLAME;
    for (let i = 0; i < 70; i++) {
      const born = hash(i) * 1.4; const a = v - born; if (a < 0 || a > 0.9) continue;
      const ang = Math.PI / 2 + (hash(i + 7) - 0.5) * 1.6, sp = 500 + hash(i + 3) * 700;
      const x = 540 + Math.cos(ang) * sp * a + (hash(i + 9) - .5) * 40, y = 902 + Math.sin(ang) * sp * a * 0.8;
      const r = 30 + a * 260 * (0.6 + hash(i + 5));
      glow(x, y, r, i % 3 ? 'rgba(80,190,255,A)' : 'rgba(225,250,255,A)', .55 * (1 - a / 0.9));
    }
    ctx.fillStyle = `rgba(110,200,255,${0.35 * Math.exp(-v * 4)})`; ctx.fillRect(-200, -200, W + 400, H + 400);
  }
}
function slash(t, t0, seed) {
  const v = t - t0; if (v < 0) return;
  const grow = eout(v / 0.1), fade = clamp(1 - (v - 0.15) / 1.2);
  for (let k = 0; k < 3; k++) {
    const x0 = 150 + k * 90 + seed * 120, y0 = 500 + k * 40, x1 = x0 + 620, y1 = y0 + 760;
    const xe = lerp(x0, x1, grow), ye = lerp(y0, y1, grow);
    ctx.lineCap = 'round';
    ctx.strokeStyle = `rgba(255,40,30,${0.6 * fade})`; ctx.lineWidth = 46; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(xe, ye); ctx.stroke();
    ctx.strokeStyle = `rgba(10,0,0,${0.95 * fade})`; ctx.lineWidth = 22; ctx.stroke();
    ctx.strokeStyle = `rgba(255,240,220,${Math.max(0, 1 - v * 5)})`; ctx.lineWidth = 8; ctx.stroke();
  }
}
function shotClaw(t) {
  const u = (t - T4) / (T5 - T4);
  camera(t, lerp(1.0, 1.1, eio(u)), 540, 960);
  ctx.drawImage(I.zclaw, 0, 0, W, H);
  slash(t, SL1, 0); slash(t, SL2, 1.3);
}
function shotStreet(t) {
  let z = 1.08, fx = 540, fy = 1000;
  if (t > WRONG) { z = lerp(1.08, 1.0, eout((t - WRONG) / 0.4)); }
  camera(t, z, fx, fy);
  L('street');
  const sw0 = WRONG - 0.36;
  if (t < sw0) LA('jdive', 540, 960, 170, 610 + Math.sin(t * 3.2) * 5, 0.42, -6);
  else if (t < WRONG + 0.25) { const q = ein((t - sw0) / 0.36); LA('jdive', 540, 960, lerp(170, 560, q), lerp(610, 1050, q), lerp(0.42, 3.2, q), lerp(-6, 14, q), clamp(1 - (t - WRONG) / 0.25)); }
  else jackPass(t, WRONG + 0.55, 1.5, 170, 610, 1010, 720, 300, 0.48, -20, 20, 'jdive');
  if (t > WRONG + 2.05) LA('jdive', 540, 960, 1010, 720 + Math.sin(t * 3.2) * 4, 0.48, 20);
  if (t >= WRONG) {
    const v = t - WRONG;
    ctx.fillStyle = `rgba(255,20,20,${0.55 * Math.exp(-v * 5)})`; ctx.fillRect(-200, -200, W + 400, H + 400);
    const k = eout(v / 0.13); LA('wrong', 540, 960, 540, 860, lerp(2.6, 1, k), 0, clamp(v * 8) * clamp(1 - (v - 1.9) / 0.4));
  }
}
const WINDOWS = [[700, 860], [900, 830], [700, 1130], [900, 1110]];
function shotLantern(t) {
  const v = t - T6;
  let z, fx, fy;
  if (t < LIGHT) { z = lerp(1.16, 1.1, clamp(v / 2)); fx = 680; fy = 900; }
  else if (t < s('l11')) { const q = eout((t - LIGHT) / 0.3); z = lerp(1.1, 1.0, q); fx = lerp(680, 540, q); fy = lerp(900, 960, q); }
  else { const q = eio((t - s('l11')) / (T7 - s('l11'))); z = lerp(1.0, 1.08, q); fx = lerp(540, 480, q); fy = lerp(960, 820, q); }
  camera(t, z, fx, fy);
  L('street');
  // lamps coming on in the windows
  WINDOWS.forEach(([x, y], i) => {
    const a = clamp((t - LAMPS - i * 0.16) / 0.12); if (a <= 0) return;
    ctx.globalAlpha = a; const g = ctx.createLinearGradient(x, y, x, y + 190); g.addColorStop(0, '#ffe0a0'); g.addColorStop(1, '#e08a3a');
    ctx.fillStyle = g; ctx.fillRect(x + 4, y + 4, 112, 182); ctx.fillStyle = '#2a2228'; ctx.fillRect(x + 57, y, 6, 190); ctx.fillRect(x, y + 92, 120, 6); ctx.globalAlpha = 1;
    glow(x + 60, y + 95, 220, 'rgba(255,190,110,A)', .45 * a);
  });
  const flick = 0.92 + 0.08 * Math.sin(t * 31) * Math.sin(t * 17);
  const la = (t < LIGHT ? 0.32 : lerp(0.32, 1, eout((t - LIGHT) / 0.25))) * flick;
  L('light', la);
  // Jack: hovering in, blasted back by the light, then retreating into the dark
  let jx = lerp(250, 330, eout(v / 1.6)), jy = lerp(430, 510, eout(v / 1.6)), js = 1.08, jr = 24, ja = 1;
  jy += Math.sin(t * 3) * 6;
  if (t > LIGHT) { const q = eout((t - LIGHT) / 0.35); jx = lerp(jx, 260, q); jy = lerp(jy, 440, q); jr = lerp(24, 8, q); }
  if (t > SCREAM) { const q = eout((t - SCREAM) / 0.3); jx -= 40 * q; jy -= 30 * q; }
  if (t > s('l11')) { const q = eio((t - s('l11')) / (DARK + 0.4 - s('l11'))); jx = lerp(jx - 40, -260, q); jy = lerp(jy - 30, 40, q); js = lerp(1.08, 0.45, q); jr = lerp(8, -20, q); ja = 1 - clamp((q - 0.6) / 0.4); }
  if (ja > 0) LA('jdive', 540, 960, jx, jy, js, jr, ja);
  L('cst');
  if (t >= LIGHT) { const q = t - LIGHT; ctx.fillStyle = `rgba(255,235,190,${0.6 * Math.exp(-q * 6)})`; ctx.fillRect(-200, -200, W + 400, H + 400); }
}
function shotFinale(t) {
  camera(t, 1.0, 540, 960);
  L('fin_bg');
  if (t >= EYES) {
    const v = t - EYES, o = eout(v / 0.07);
    ctx.save(); ctx.translate(540, 860); ctx.scale(1, Math.max(0.02, o)); ctx.translate(-540, -860); L('fin_eyes'); ctx.restore();
    ctx.fillStyle = `rgba(255,30,20,${0.35 * Math.exp(-v * 8)})`; ctx.fillRect(-200, -200, W + 400, H + 400);
  }
  if (t >= SEAL) { const u = (t - SEAL) / 0.13; LA('seal', 540, 960, 540, 1390, lerp(2.3, 1, eout(u)), 0, clamp(u * 1.6)); }
}

// ---- captions
function caption(t, y) {
  const c = CH.find(c => t >= c.s && t < c.e); if (!c) return;
  const pop = 1 + 0.28 * (1 - eout((t - c.s) / 0.09));
  const words = c.txt.split(' ').map(w => ({ red: w.startsWith('*'), w: w.replace(/\*/g, '') }));
  let size = 128; ctx.font = `${size}px Anton`;
  const sp = ctx.measureText(' ').width; let tw = words.reduce((a, w) => a + ctx.measureText(w.w).width, 0) + sp * (words.length - 1);
  if (tw > 980) { size = size * 980 / tw; ctx.font = `${size}px Anton`; tw = 980; }
  const sp2 = ctx.measureText(' ').width;
  ctx.save(); ctx.translate(540, y); ctx.scale(pop, pop); ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
  let x = -tw / 2;
  for (const w of words) {
    const ww = ctx.measureText(w.w).width;
    ctx.fillStyle = 'rgba(0,0,0,.55)'; ctx.fillText(w.w, x + 4, 12);
    ctx.strokeStyle = '#000'; ctx.lineWidth = size * 0.17; ctx.strokeText(w.w, x, 0);
    ctx.fillStyle = w.red ? '#ff3b30' : '#ffffff'; ctx.fillText(w.w, x, 0);
    x += ww + sp2;
  }
  ctx.restore();
}

// ---- one frame
window.__frame = function (t) {
  const k = cv.width / W;
  ctx.setTransform(k, 0, 0, k, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  ctx.save();
  let capY = 1600, red = 0;
  if (t < T1) { shotWheel(t); capY = 1745; red = t > LAND ? 1 : .5; }
  else if (t < T2) { shotCell(t); capY = 1560; red = .4; }
  else if (t < T3) { shotSky(t); capY = 1640; }
  else if (t < T4) { shotFace(t); capY = 1640; red = .3; }
  else if (t < T5) { shotClaw(t); capY = 1640; red = .4; }
  else if (t < T6) { shotStreet(t); capY = 1600; red = t > WRONG && t < WRONG + 2.2 ? 1 : 0; }
  else if (t < T7) { shotLantern(t); capY = 1740; }
  else { shotFinale(t); capY = 1790; red = 1; }
  ctx.restore();
  // grade: vignette + living grain, red danger edges
  const f = Math.floor(t * 30); ctx.drawImage(I.grade, -8 + hash(f) * 16, -8 + hash(f + .5) * 16, W + 16, H + 16);
  if (red) L('redvig', red);
  if (t < T1) { const v = clamp(t / 0.2); ctx.save(); ctx.translate(540, 160); const sc = lerp(1.35, 1, eout(v)); ctx.scale(sc, sc); ctx.translate(-540, -160); L('w_head', v); ctx.restore(); }
  for (const c of CUTS) { const v = t - c; if (v >= 0 && v < 0.1) { ctx.fillStyle = `rgba(255,255,255,${0.5 * (1 - v / 0.1)})`; ctx.fillRect(0, 0, W, H); } }
  caption(t, capY);
};
