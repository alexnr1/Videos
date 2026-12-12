// ======================================================= THE QUIET KID, PART 1 (original 2D story, drawn in code)
// Everyone at school plays the game SkyDash. Nobody knows the quiet kid they laugh at made it.
FREEZE = 46.4; END = 50.4;
const FONT = (s, w = 900) => `${w} ${s}px "Inter Display", Inter, "DejaVu Sans", sans-serif`;
const MONO = s => `500 ${s}px "JetBrains Mono", "DejaVu Sans Mono", monospace`;
const blob = (x, y, r) => { ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * PI); ctx.fill(); };
const ell = (x, y, rx, ry, rot = 0) => { ctx.beginPath(); ctx.ellipse(x, y, rx, ry, rot, 0, 2 * PI); };
const rr = (x, y, w, h, r) => roundRect(x, y, w, h, r);

// ----------------------------------------------- the cast
const CH = {
  leo: { skin: '#f2c9a8', skinD: '#d79f80', hair: '#4a2f1e', hairD: '#2c1b10', style: 'messy', top: '#2f4269', topD: '#1f2d4a', hood: true, pants: '#3a4a66', iris: '#7a5427', freckles: true },
  jake: { skin: '#f4cfb0', skinD: '#d9a586', hair: '#e8c35a', hairD: '#b38b2c', style: 'swoop', top: '#b8283a', topD: '#86192a', sleeves: '#efe9dc', pants: '#2d3a55', iris: '#4a7ab0', jacket: true },
  tyler: { skin: '#8d5a3c', skinD: '#6b4029', hair: '#1b1410', hairD: '#0b0806', style: 'short', top: '#3a8a5a', topD: '#28663f', pants: '#333a44', iris: '#3a2618' },
  ben: { skin: '#e9b892', skinD: '#c98f6a', hair: '#7a4a2a', hairD: '#4a2a14', style: 'cap', cap: '#26303f', top: '#6a6f7a', topD: '#4c515c', pants: '#2b2f38', iris: '#5a3a1a' },
  mia: { skin: '#f6d3b8', skinD: '#dfab8c', hair: '#5a3424', hairD: '#38200f', style: 'pony', top: '#f2c14e', topD: '#cf9b25', pants: '#4a5a7a', iris: '#4f7a3a', lashes: true },
};
const EXTRA = [0, 1, 2, 3, 4, 5, 6, 7].map(i => { const sk = ['#f2c9a8', '#8d5a3c', '#e9b892', '#c48a62', '#f6d3b8', '#6e4530'][i % 6], hr = ['#2a1a10', '#111', '#7a4a2a', '#c99a4a', '#3a2418', '#5a3424'][i % 6];
  return { skin: sk, skinD: '#00000022', hair: hr, hairD: '#00000055', style: ['short', 'pony', 'messy2', 'short', 'pony', 'cap'][i % 6], cap: '#7a2a3a', top: ['#5a7ab0', '#c0567a', '#4a9a8a', '#9a7ac0', '#d08a3a', '#4a5a6a', '#7aa04a', '#b04a4a'][i], topD: '#00000033', pants: '#333', iris: '#3a2a1a', lashes: i % 3 === 1 }; });

// ----------------------------------------------- drawing a person (hips at 0,0; head centre at 0,-176)
function ik2(a, b, l1, l2, side) { const dx = b[0] - a[0], dy = b[1] - a[1]; const d = Math.min(Math.hypot(dx, dy), l1 + l2 - 0.01), ang = Math.atan2(dy, dx);
  const A = Math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)); return [[a[0] + l1 * Math.cos(ang + side * A), a[1] + l1 * Math.sin(ang + side * A)], [a[0] + d * Math.cos(ang), a[1] + d * Math.sin(ang)]]; }
const stroke = (pts, col, w) => { ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.stroke(); };
function person(c, P, t) {
  ctx.save(); ctx.translate(P.x, P.y); ctx.scale(P.s, P.s); if (P.rot) ctx.rotate(P.rot);
  const walk = P.pose === 'walk', ph = P.ph || 0; if (walk) ctx.translate(0, -Math.abs(Math.sin(ph * PI)) * 7);
  const breathe = Math.sin(t * 2.1 + (P.seed || 0)) * 1.2; ctx.translate(0, P.kneel ? 66 : 0);
  if (P.pose === 'stand' || walk) legs(c, P, ph); if (P.kneel) kneelLegs(c, P);
  // hood behind the neck
  if (c.hood) { ctx.fillStyle = c.topD; ell(0, -124 + breathe, 40, 16); ctx.fill(); }
  // torso
  const tw = 54, top = -118 + breathe;
  const g = ctx.createLinearGradient(-tw, 0, tw, 0); g.addColorStop(0, c.top); g.addColorStop(1, c.topD);
  ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-tw + 4, top); ctx.quadraticCurveTo(-tw - 4, -60, -46, 0); ctx.quadraticCurveTo(0, 8, 46, 0); ctx.quadraticCurveTo(tw + 4, -60, tw - 4, top); ctx.quadraticCurveTo(0, top - 12, -tw + 4, top); ctx.fill();
  if (c.hood) { stroke([[-8, top + 4], [-10, top + 40]], '#dfe6f2', 3); stroke([[8, top + 4], [10, top + 40]], '#dfe6f2', 3); ctx.fillStyle = c.topD; rr(-30, -46, 60, 30, 10); ctx.fill(); }
  if (c.jacket) { ctx.fillStyle = '#efe9dc'; ctx.fillRect(-3, top + 6, 6, 118); for (let i = 0; i < 4; i++) blob(-9, top + 26 + i * 24, 2.5); ctx.strokeStyle = '#efe9dc'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(-22, top + 2); ctx.quadraticCurveTo(0, top + 18, 22, top + 2); ctx.stroke(); ctx.fillStyle = '#efe9dc'; ctx.font = FONT(26); ctx.textAlign = 'center'; ctx.fillText('W', -28, top + 58); }
  // neck
  ctx.fillStyle = c.skinD; ctx.fillRect(-11, -136 + breathe, 22, 22);
  // arms
  const sh = [[-48, top + 8], [48, top + 8]], H = P.hands || [[-56, -6], [56, -6]];
  [0, 1].forEach(i => { const [el, hd] = ik2(sh[i], H[i], 50, 50, i ? -1 : 1); stroke([sh[i], el, hd], c.sleeves || c.top, 25); stroke([sh[i], el, hd], 'rgba(0,0,0,.12)', 2);
    ctx.fillStyle = c.skin; blob(hd[0], hd[1], 11.5); });
  if (P.hold === 'phone') { const hx = (H[0][0] + H[1][0]) / 2, hy = (H[0][1] + H[1][1]) / 2; ctx.save(); ctx.translate(hx, hy - 16); ctx.rotate(P.phoneRot || -0.1);
    ctx.fillStyle = '#16181f'; rr(-15, -26, 30, 52, 6); ctx.fill(); ctx.fillStyle = P.phoneCol || '#5fb4ff'; rr(-12, -22, 24, 44, 4); ctx.fill(); ctx.restore(); ctx.fillStyle = c.skin; blob(H[0][0], H[0][1], 11.5); blob(H[1][0], H[1][1], 11.5); }
  if (P.hold === 'paper') { const hd = H[1]; ctx.save(); ctx.translate(hd[0], hd[1] - 20); ctx.rotate(-0.15); ctx.fillStyle = '#fbf8ef'; ctx.fillRect(-20, -26, 40, 52); ctx.strokeStyle = '#6a8ad0'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-12, 4); ctx.lineTo(12, -6); ctx.lineTo(-4, -2); ctx.lineTo(-2, 10); ctx.closePath(); ctx.stroke(); ctx.restore(); ctx.fillStyle = c.skin; blob(hd[0], hd[1], 11.5); }
  head(c, P, t, breathe);
  ctx.restore();
}
function legs(c, P, ph) {
  const walk = P.pose === 'walk', dir = P.dir || 1;
  [-1, 1].forEach((sd, i) => { const sw = walk ? Math.sin(ph * PI + i * PI) : 0, lift = walk ? Math.max(0, Math.sin(ph * PI + i * PI)) * 18 : 0;
    const hip = [sd * 20, -4], foot = [sd * 22 + sw * 18 * dir, 150 - lift], knee = [lerp(hip[0], foot[0], 0.5) + sw * 6 * dir, 74 - lift * 0.5];
    stroke([hip, knee, foot], c.pants, 30); ctx.fillStyle = '#1d1f26'; ell(foot[0] + 6 * dir, foot[1] + 4, 19, 9); ctx.fill(); ctx.fillStyle = '#eee'; ctx.fillRect(foot[0] - 10 + 6 * dir, foot[1] + 6, 20, 3); });
}
function kneelLegs(c, P) { stroke([[-20, -4], [-34, 44], [-70, 50]], c.pants, 30); stroke([[20, -4], [30, 40], [26, 84]], c.pants, 30); ctx.fillStyle = '#1d1f26'; ell(-78, 50, 18, 9); ctx.fill(); ell(32, 88, 19, 9); ctx.fill(); }
function head(c, P, t, br) {
  ctx.save(); ctx.translate(0, br); if (P.tilt) { ctx.translate(0, -150); ctx.rotate(P.tilt); ctx.translate(0, 150); }
  const lx = (P.look || 0) * 7, ly = (P.lookY || 0) * 4, hy = -176;
  // back hair
  if (c.style === 'pony') { ctx.fillStyle = c.hairD; ell(-lx * 2 + 40, hy - 4, 16, 34, 0.3); ctx.fill(); ctx.fillStyle = c.hair; ell(-lx * 2 + 38, hy - 8, 13, 30, 0.3); ctx.fill(); }
  if (c.style === 'messy' || c.style === 'messy2') { ctx.fillStyle = c.hairD; ell(0, hy - 8, 47, 44); ctx.fill(); }
  // ears + face
  ctx.fillStyle = c.skinD; ell(-41 + lx * 0.4, hy + 4, 8, 11); ctx.fill(); ell(41 + lx * 0.4, hy + 4, 8, 11); ctx.fill();
  const g = ctx.createRadialGradient(-12 + lx, hy - 16, 6, 0, hy, 54); g.addColorStop(0, c.skin); g.addColorStop(1, c.skinD); ctx.fillStyle = g;
  ctx.beginPath(); ctx.moveTo(-40, hy - 6); ctx.bezierCurveTo(-42, hy - 56, 42, hy - 56, 40, hy - 6); ctx.bezierCurveTo(40, hy + 30, 20, hy + 46, 0, hy + 47); ctx.bezierCurveTo(-20, hy + 46, -40, hy + 30, -40, hy - 6); ctx.fill();
  // eyes
  const face = P.face || 'neutral', bl = P.blink === undefined ? blinkAt(t, P.seed || 0) : P.blink;
  const lid = { neutral: 0.12, sad: 0.42, smirk: 0.38, focus: 0.3, happy: 0.2, shock: 0, angry: 0.3, sus: 0.5, laugh: 0.6, smile: 0.25 }[face] ?? 0.12;
  const low = { smirk: 0.25, focus: 0.2, sus: 0.3, laugh: 0.5, happy: 0.25, smile: 0.15 }[face] || 0;
  for (const sx of [-16, 16]) { const ex = sx + lx, ey = hy - 2 + ly * 0.3, rx = face === 'shock' ? 9.5 : 8.5, ry = face === 'shock' ? 11.5 : 10;
    ctx.save(); ell(ex, ey, rx, ry); ctx.clip(); ctx.fillStyle = '#fbfaf6'; ctx.fillRect(ex - 12, ey - 14, 24, 28);
    const ix = ex + (P.look || 0) * 3.2, iy = ey + ly; ctx.fillStyle = c.iris; blob(ix, iy, face === 'shock' ? 5.2 : 6.3); ctx.fillStyle = '#14100c'; blob(ix, iy, face === 'shock' ? 2.6 : 3.3); ctx.fillStyle = '#fff'; blob(ix - 2, iy - 2.6, 1.9);
    const lt = Math.max(lid, bl); ctx.fillStyle = c.skinD; ctx.fillRect(ex - 12, ey - ry - 1, 24, (2 * ry + 2) * lt); if (low) ctx.fillRect(ex - 12, ey + ry + 1 - (2 * ry) * low * (1 - bl), 24, 2 * ry * low);
    ctx.restore(); ctx.strokeStyle = '#2a1c14'; ctx.lineWidth = 2.6; ctx.beginPath(); const ly2 = ey - ry + (2 * ry) * Math.max(lid, bl); ctx.moveTo(ex - rx - 1, ly2 + 1); ctx.quadraticCurveTo(ex, ly2 - 2, ex + rx + 1, ly2 + 1); ctx.stroke();
    if (c.lashes) { ctx.beginPath(); ctx.moveTo(ex + sx * 0.55, ly2); ctx.lineTo(ex + sx * 0.75, ly2 - 4); ctx.stroke(); } }
  // brows: [inner y, outer y]
  const B = { neutral: [0, 0], sad: [-7, 3], smirk: [0, -4], focus: [4, 0], happy: [-2, -2], shock: [-9, -8], angry: [7, -3], sus: [5, 1], laugh: [-3, -3], smile: [-1, -1] }[face] || [0, 0];
  ctx.strokeStyle = c.hairD === '#00000055' ? '#2a1a10' : c.hairD; ctx.lineWidth = 5.5; ctx.lineCap = 'round';
  for (const sd of [-1, 1]) { const inner = [sd * 7 + lx, hy - 18 + B[0]], outer = [sd * 25 + lx, hy - 19 + B[1] + (face === 'smirk' && sd > 0 ? -4 : 0)]; ctx.beginPath(); ctx.moveTo(inner[0], inner[1]); ctx.quadraticCurveTo((inner[0] + outer[0]) / 2, Math.min(inner[1], outer[1]) - 3, outer[0], outer[1]); ctx.stroke(); }
  // nose, freckles, blush
  ctx.strokeStyle = c.skinD; ctx.lineWidth = 2.6; ctx.beginPath(); ctx.moveTo(lx * 1.3 - 1, hy + 6); ctx.quadraticCurveTo(lx * 1.3 + 5, hy + 14, lx * 1.3 - 2, hy + 16); ctx.stroke();
  if (c.freckles) { ctx.fillStyle = 'rgba(150,90,60,.55)'; for (const [fx, fy] of [[-24, 10], [-19, 13], [-27, 14], [21, 10], [26, 13], [18, 14]]) blob(fx + lx, hy + fy, 1.5); }
  if (face === 'happy' || face === 'laugh' || face === 'smile') { ctx.fillStyle = 'rgba(240,120,110,.25)'; ell(-24 + lx, hy + 16, 8, 5); ctx.fill(); ell(24 + lx, hy + 16, 8, 5); ctx.fill(); }
  // mouth
  const mx = lx * 1.1, my = hy + 27; ctx.strokeStyle = '#5a2a22'; ctx.lineWidth = 3; ctx.lineCap = 'round'; ctx.fillStyle = '#5a1f22';
  if (P.talk && Math.sin(t * 22) > -0.2) { ell(mx, my + 2, 8, 4 + 3 * Math.abs(Math.sin(t * 13)), 0); ctx.fill(); }
  else if (face === 'smirk') { ctx.beginPath(); ctx.moveTo(mx - 9, my + 1); ctx.quadraticCurveTo(mx + 2, my + 4, mx + 11, my - 4); ctx.stroke(); }
  else if (face === 'sad') { ctx.beginPath(); ctx.moveTo(mx - 9, my + 3); ctx.quadraticCurveTo(mx, my - 3, mx + 9, my + 3); ctx.stroke(); }
  else if (face === 'happy' || face === 'smile') { ctx.beginPath(); ctx.moveTo(mx - 11, my - 2); ctx.quadraticCurveTo(mx, my + 8, mx + 11, my - 2); ctx.stroke(); }
  else if (face === 'laugh') { ctx.beginPath(); ctx.moveTo(mx - 13, my - 3); ctx.quadraticCurveTo(mx, my + 16, mx + 13, my - 3); ctx.closePath(); ctx.fill(); ctx.fillStyle = '#fff'; ctx.fillRect(mx - 9, my - 2, 18, 3); }
  else if (face === 'shock') { ell(mx, my + 2, 6, 8); ctx.fill(); }
  else if (face === 'angry' || face === 'sus') { ctx.beginPath(); ctx.moveTo(mx - 8, my + 1); ctx.lineTo(mx + 8, my); ctx.stroke(); }
  else { ctx.beginPath(); ctx.moveTo(mx - 7, my + 1); ctx.quadraticCurveTo(mx, my + 2, mx + 7, my + 1); ctx.stroke(); }
  hairFront(c, lx, hy, t);
  ctx.restore();
}
function hairFront(c, lx, hy, t) {
  ctx.fillStyle = c.hair;
  if (c.style === 'messy' || c.style === 'messy2') {
    ctx.beginPath(); ctx.ellipse(lx * 0.3, hy - 22, 45, 30, 0, PI, 2 * PI); ctx.fill();
    for (let i = 0; i < 11; i++) { const a = PI + 0.05 + i / 10 * (PI - 0.1), r = 13 + 5 * hash(i + 3); ctx.fillStyle = i % 2 ? c.hair : c.hairD; blob(lx * 0.3 + Math.cos(a) * 42, hy - 22 + Math.sin(a) * 30, r); }
    ctx.fillStyle = c.hair; for (let i = 0; i < 11; i++) { const a = PI + 0.05 + i / 10 * (PI - 0.1); blob(lx * 0.3 + Math.cos(a) * 40, hy - 24 + Math.sin(a) * 27, 12); }
    ctx.fillStyle = c.hair; for (const [bx, len, sk] of [[-26, 22, -6], [-12, 26, 4], [2, 24, -4], [16, 22, 6], [28, 16, 4]]) { ctx.beginPath(); ctx.moveTo(bx - 9 + lx * 0.6, hy - 36); ctx.quadraticCurveTo(bx + sk + lx * 0.6, hy - 30 + len * 0.4, bx + sk * 1.6 + lx * 0.6, hy - 36 + len); ctx.quadraticCurveTo(bx + 4 + lx * 0.6, hy - 28, bx + 10 + lx * 0.6, hy - 36); ctx.fill(); }
    ctx.fillStyle = 'rgba(255,255,255,.08)'; ell(-14 + lx * 0.3, hy - 42, 16, 6, -0.3); ctx.fill();
  } else if (c.style === 'swoop') {
    ctx.beginPath(); ctx.moveTo(-41, hy - 4); ctx.bezierCurveTo(-48, hy - 46, -20, hy - 64, 10, hy - 62); ctx.bezierCurveTo(40, hy - 62, 58, hy - 40, 44, hy - 6); ctx.bezierCurveTo(40, hy - 24, 30, hy - 32, 14, hy - 34); ctx.bezierCurveTo(0, hy - 30, -20, hy - 38, -30, hy - 30); ctx.quadraticCurveTo(-38, hy - 20, -41, hy - 4); ctx.fill();
    ctx.fillStyle = c.hairD; ctx.beginPath(); ctx.moveTo(-30, hy - 30); ctx.bezierCurveTo(-10, hy - 50, 20, hy - 52, 44, hy - 30); ctx.bezierCurveTo(20, hy - 44, -6, hy - 42, -30, hy - 30); ctx.fill();
    ctx.fillStyle = 'rgba(255,255,255,.35)'; ell(4, hy - 52, 18, 4, -0.15); ctx.fill();
  } else if (c.style === 'short') {
    ctx.beginPath(); ctx.ellipse(0, hy - 18, 43, 32, 0, PI * 1.02, PI * 1.98); ctx.fill(); ctx.fillRect(-42, hy - 22, 8, 22); ctx.fillRect(34, hy - 22, 8, 22);
  } else if (c.style === 'pony') {
    ctx.beginPath(); ctx.ellipse(0, hy - 18, 44, 34, 0, PI * 1.0, PI * 2.0); ctx.fill(); ctx.beginPath(); ctx.moveTo(-42, hy - 14); ctx.quadraticCurveTo(-30, hy - 50, 30, hy - 40); ctx.quadraticCurveTo(0, hy - 30, -14, hy - 8); ctx.quadraticCurveTo(-34, hy - 6, -42, hy + 10); ctx.fill();
  } else if (c.style === 'cap') {
    ctx.fillStyle = c.hair; ctx.fillRect(-42, hy - 22, 8, 22); ctx.fillRect(34, hy - 22, 8, 22);
    ctx.fillStyle = c.cap; ctx.beginPath(); ctx.ellipse(0, hy - 22, 45, 32, 0, PI, 2 * PI); ctx.fill(); ctx.beginPath(); ctx.ellipse(lx * 1.2 + 6, hy - 22, 46, 9, 0, 0, PI); ctx.fill();
  }
}
function blinkAt(t, seed) { const p = 3.1 + hash(seed) * 1.8, u = (t + seed * 1.7) % p; return u < 0.12 ? Math.sin(u / 0.12 * PI) : 0; }

// ----------------------------------------------- places
function cafeteria(t, light = 1) {
  let g = ctx.createLinearGradient(0, 0, 0, 560); g.addColorStop(0, '#efe3c6'); g.addColorStop(1, '#ddcca6'); ctx.fillStyle = g; ctx.fillRect(-300, -200, 1200, 800);
  for (let i = 0; i < 4; i++) { const x = -120 + i * 210; ctx.fillStyle = '#9a8a6a'; ctx.fillRect(x - 6, 96, 152, 214); g = ctx.createLinearGradient(0, 100, 0, 300); g.addColorStop(0, '#8fc4ef'); g.addColorStop(1, '#d6ecfa'); ctx.fillStyle = g; ctx.fillRect(x, 102, 140, 202);
    ctx.fillStyle = 'rgba(255,255,255,.7)'; ell(x + 40, 170, 30, 12); ctx.fill(); ell(x + 62, 164, 24, 12); ctx.fill(); ctx.fillStyle = '#9a8a6a'; ctx.fillRect(x + 66, 102, 8, 202); ctx.fillRect(x, 196, 140, 8);
    ctx.fillStyle = 'rgba(255,250,220,.18)'; ctx.beginPath(); ctx.moveTo(x, 304); ctx.lineTo(x + 140, 304); ctx.lineTo(x + 230, 700); ctx.lineTo(x + 60, 700); ctx.fill(); }
  ctx.fillStyle = '#6aa39f'; ctx.fillRect(-300, 430, 1200, 132); ctx.strokeStyle = 'rgba(255,255,255,.25)'; ctx.lineWidth = 2; for (let x = -300; x < 900; x += 34) { ctx.beginPath(); ctx.moveTo(x, 430); ctx.lineTo(x, 562); ctx.stroke(); } for (let y = 452; y < 562; y += 34) { ctx.beginPath(); ctx.moveTo(-300, y); ctx.lineTo(900, y); ctx.stroke(); }
  ctx.fillStyle = '#2f4a3a'; ctx.fillRect(500, 50, 150, 100); ctx.strokeStyle = '#8a6a3a'; ctx.lineWidth = 6; ctx.strokeRect(500, 50, 150, 100); ctx.fillStyle = '#e8f0e0'; ctx.font = FONT(18, 800); ctx.textAlign = 'left'; ctx.fillText('TODAY', 518, 80); ctx.font = FONT(13, 600); ctx.fillText('PIZZA  2.50', 518, 104); ctx.fillText('PASTA  3.00', 518, 124);
  ctx.fillStyle = '#fff'; blob(40, 60, 24); ctx.strokeStyle = '#333'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(40, 60, 24, 0, 2 * PI); ctx.stroke(); stroke([[40, 60], [40, 44]], '#333', 3); stroke([[40, 60], [52, 64]], '#333', 3);
  g = ctx.createLinearGradient(0, 560, 0, 1100); g.addColorStop(0, '#cfc6b2'); g.addColorStop(1, '#b9ae96'); ctx.fillStyle = g; ctx.fillRect(-300, 560, 1200, 600);
  ctx.strokeStyle = 'rgba(80,70,50,.18)'; ctx.lineWidth = 2; for (let i = -12; i < 20; i++) { ctx.beginPath(); ctx.moveTo(270 + i * 40, 560); ctx.lineTo(270 + i * 130, 1160); ctx.stroke(); } for (const y of [600, 660, 740, 850, 990]) { ctx.beginPath(); ctx.moveTo(-300, y); ctx.lineTo(900, y); ctx.stroke(); }
}
function table(x, y, w, s) { ctx.fillStyle = '#b8b8bc'; ctx.fillRect(x + 20 * s, y + 46 * s, 10 * s, 120 * s); ctx.fillRect(x + w - 30 * s, y + 46 * s, 10 * s, 120 * s);
  ctx.fillStyle = '#e4e2dc'; ctx.beginPath(); ctx.moveTo(x + 14 * s, y); ctx.lineTo(x + w - 14 * s, y); ctx.lineTo(x + w, y + 26 * s); ctx.lineTo(x, y + 26 * s); ctx.fill(); ctx.fillStyle = '#a9a7a0'; ctx.fillRect(x, y + 26 * s, w, 22 * s); }
function tray(x, y, s, food = true) { ctx.fillStyle = '#d0703a'; ctx.beginPath(); ctx.moveTo(x - 46 * s, y); ctx.lineTo(x + 46 * s, y); ctx.lineTo(x + 54 * s, y + 20 * s); ctx.lineTo(x - 54 * s, y + 20 * s); ctx.fill();
  if (food) { ctx.fillStyle = '#f2d36a'; ell(x - 16 * s, y + 9 * s, 20 * s, 7 * s); ctx.fill(); ctx.fillStyle = '#d9483a'; blob(x - 22 * s, y + 7 * s, 3 * s); blob(x - 10 * s, y + 9 * s, 3 * s); ctx.fillStyle = '#e9e2d0'; ctx.fillRect(x + 14 * s, y - 8 * s, 14 * s, 20 * s); ctx.fillStyle = '#5fa040'; ell(x + 36 * s, y + 9 * s, 9 * s, 6 * s); ctx.fill(); } }
function hallway(t) {
  let g = ctx.createLinearGradient(0, 0, 0, 640); g.addColorStop(0, '#e9e1cf'); g.addColorStop(1, '#d6ccb5'); ctx.fillStyle = g; ctx.fillRect(-300, -200, 1200, 840);
  for (let i = 0; i < 3; i++) { ctx.fillStyle = 'rgba(255,255,240,.9)'; ctx.fillRect(-40 + i * 260, 40, 160, 14); ctx.fillStyle = 'rgba(255,255,220,.12)'; ctx.beginPath(); ctx.moveTo(-40 + i * 260, 54); ctx.lineTo(120 + i * 260, 54); ctx.lineTo(180 + i * 260, 300); ctx.lineTo(-100 + i * 260, 300); ctx.fill(); }
  for (let x = -260; x < 860; x += 50) { g = ctx.createLinearGradient(x, 0, x + 48, 0); g.addColorStop(0, '#3d6fb0'); g.addColorStop(1, '#2f5a94'); ctx.fillStyle = g; ctx.fillRect(x, 290, 48, 340); ctx.strokeStyle = '#24477a'; ctx.lineWidth = 2; ctx.strokeRect(x, 290, 48, 340);
    ctx.fillStyle = '#24477a'; for (let v = 0; v < 4; v++) ctx.fillRect(x + 12, 310 + v * 8, 24, 3); ctx.fillStyle = '#c9d2de'; ctx.fillRect(x + 38, 440, 4, 26); }
  ctx.fillStyle = '#c9a26a'; ctx.fillRect(170, 120, 200, 130); ctx.strokeStyle = '#8a6a3a'; ctx.lineWidth = 5; ctx.strokeRect(170, 120, 200, 130);
  const notes = [['#f6e58d', 186, 136, -0.05, 'SCIENCE FAIR'], ['#ff9ff3', 262, 140, 0.06, 'TRYOUTS FRI'], ['#7bed9f', 196, 196, 0.04, 'CODE CLUB'], ['#70a1ff', 280, 192, -0.06, 'PROM']]; for (const [c, x, y, r, s] of notes) { ctx.save(); ctx.translate(x + 38, y + 22); ctx.rotate(r); ctx.fillStyle = c; ctx.fillRect(-38, -22, 76, 44); ctx.fillStyle = '#333'; ctx.font = FONT(10, 800); ctx.textAlign = 'center'; ctx.fillText(s, 0, 4); ctx.restore(); }
  g = ctx.createLinearGradient(0, 630, 0, 1100); g.addColorStop(0, '#b9bcc2'); g.addColorStop(1, '#9ea2aa'); ctx.fillStyle = g; ctx.fillRect(-300, 630, 1200, 600);
  ctx.fillStyle = 'rgba(255,255,255,.12)'; for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.moveTo(-40 + i * 260, 640); ctx.lineTo(120 + i * 260, 640); ctx.lineTo(160 + i * 260, 900); ctx.lineTo(-80 + i * 260, 900); ctx.fill(); }
  ctx.strokeStyle = 'rgba(0,0,0,.1)'; ctx.lineWidth = 2; for (const y of [660, 720, 810, 940]) { ctx.beginPath(); ctx.moveTo(-300, y); ctx.lineTo(900, y); ctx.stroke(); }
}
function bedroom(t, night = true) {
  let g = ctx.createLinearGradient(0, 0, 0, 760); g.addColorStop(0, night ? '#1a2140' : '#e6d6c2'); g.addColorStop(1, night ? '#252e52' : '#d4c0a6'); ctx.fillStyle = g; ctx.fillRect(-300, -200, 1200, 1000);
  // window
  ctx.fillStyle = night ? '#0b1026' : '#a8d4f2'; ctx.fillRect(40, 80, 200, 250); if (night) { ctx.fillStyle = '#fff6d8'; blob(190, 130, 22); ctx.fillStyle = night ? '#0b1026' : '#a8d4f2'; blob(200, 124, 18); for (let i = 0; i < 14; i++) { ctx.fillStyle = `rgba(255,255,255,${0.4 + 0.5 * hash(i)})`; ctx.fillRect(50 + hash(i + 3) * 180, 90 + hash(i + 9) * 120, 2, 2); }
    ctx.fillStyle = '#141a33'; for (let i = 0; i < 8; i++) { const bh = 40 + 70 * hash(i + 20); ctx.fillRect(40 + i * 25, 330 - bh, 24, bh); } ctx.fillStyle = '#ffd56a'; for (let i = 0; i < 18; i++) ctx.fillRect(46 + hash(i + 40) * 190, 300 - hash(i + 50) * 60, 3, 4); }
  else { ctx.fillStyle = '#fff3c4'; blob(80, 120, 26); ctx.fillStyle = 'rgba(255,255,255,.8)'; ell(160, 170, 40, 14); ctx.fill(); }
  ctx.strokeStyle = night ? '#3a4470' : '#f4ede2'; ctx.lineWidth = 10; ctx.strokeRect(40, 80, 200, 250); ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(140, 80); ctx.lineTo(140, 330); ctx.moveTo(40, 205); ctx.lineTo(240, 205); ctx.stroke();
  // posters: his own plane sketches
  ctx.save(); ctx.translate(380, 150); ctx.rotate(0.04); ctx.fillStyle = night ? '#2f3a66' : '#f8f4ea'; ctx.fillRect(-60, -70, 120, 150); planeIcon(0, 0, 34, night ? '#7fb2ff' : '#3a6ad0'); ctx.restore();
  ctx.save(); ctx.translate(470, 330); ctx.rotate(-0.05); ctx.fillStyle = night ? '#3a2f5a' : '#ffe9c4'; ctx.fillRect(-46, -56, 92, 112); ctx.fillStyle = night ? '#9a8ad0' : '#d07a3a'; ctx.font = FONT(14, 900); ctx.textAlign = 'center'; ctx.fillText('SKY', 0, -10); ctx.fillText('DASH', 0, 10); ctx.restore();
  ctx.fillStyle = night ? '#3a2a22' : '#9a6a4a'; ctx.fillRect(300, 430, 240, 12); for (let i = 0; i < 6; i++) { ctx.fillStyle = ['#c04a4a', '#4a7ac0', '#d0a03a', '#5a9a5a', '#8a5ab0', '#444'][i]; ctx.fillRect(310 + i * 18, 384, 14, 46); }
  
}
function desk(t, night = true) { ctx.fillStyle = night ? '#3b2a20' : '#8a5e3c'; ctx.fillRect(-300, 760, 1200, 40); ctx.fillStyle = night ? '#2a1d16' : '#6a4630'; ctx.fillRect(-300, 800, 1200, 300); }
function laptopBack(x, y, s, glow) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ctx.fillStyle = '#b9bec8'; ctx.beginPath(); ctx.moveTo(-100, 0); ctx.lineTo(100, 0); ctx.lineTo(92, -128); ctx.lineTo(-92, -128); ctx.closePath(); ctx.fill(); ctx.fillStyle = '#9aa0ab'; ctx.fillRect(-110, 0, 220, 10);
  ctx.fillStyle = '#e8ecf2'; ctx.save(); ctx.translate(0, -64); ctx.rotate(0.2); planeIcon(0, 0, 16, '#7a8494'); ctx.restore();
  if (glow) { const g = ctx.createRadialGradient(0, -150, 10, 0, -150, 260); g.addColorStop(0, `rgba(120,170,255,${0.45 * glow})`); g.addColorStop(1, 'rgba(120,170,255,0)'); ctx.fillStyle = g; ctx.fillRect(-300, -420, 600, 420); }
  ctx.restore(); }
function planeIcon(x, y, s, col) { ctx.save(); ctx.translate(x, y); ctx.fillStyle = col; ctx.beginPath(); ctx.moveTo(-s, s * 0.2); ctx.lineTo(s, -s * 0.6); ctx.lineTo(-s * 0.1, s * 0.75); ctx.lineTo(-s * 0.25, s * 0.25); ctx.closePath(); ctx.fill(); ctx.fillStyle = 'rgba(0,0,0,.2)'; ctx.beginPath(); ctx.moveTo(-s * 0.25, s * 0.25); ctx.lineTo(s, -s * 0.6); ctx.lineTo(-s * 0.1, s * 0.75); ctx.closePath(); ctx.fill(); ctx.restore(); }
function appIcon(x, y, s) { ctx.save(); ctx.translate(x, y); const g = ctx.createLinearGradient(-s, -s, s, s); g.addColorStop(0, '#5fc8ff'); g.addColorStop(1, '#3a5ae0'); ctx.fillStyle = g; rr(-s, -s, 2 * s, 2 * s, s * 0.45); ctx.fill(); planeIcon(0, 0, s * 0.62, '#fff'); ctx.restore(); }

// ----------------------------------------------- screens
function screenFrame(fn) { ctx.fillStyle = '#0d0f14'; ctx.fillRect(-300, -200, 1200, 1400); ctx.fillStyle = '#20232c'; rr(-20, 60, 580, 840, 24); ctx.fill(); ctx.save(); ctx.beginPath(); rr(-4, 76, 548, 808, 12); ctx.clip(); fn(); ctx.restore(); }
const CODE = ['class Plane {', '  constructor() {', '    this.y = 0; this.speed = 4;', '  }', '  boost() {', '    this.speed += 0.5;', '    sound.play("whoosh");', '  }', '}', '', 'function spawnClouds(level) {', '  for (let i = 0; i < level * 3; i++)', '    clouds.push(new Cloud(rand()));', '}', '', 'function update(dt) {', '  plane.y += input.tilt * dt;', '  if (hit(plane, clouds))', '    gameOver();', '  score += dt * plane.speed;', '}', '', '// v1.0 launch build', 'export default SkyDash;'];
function codeScreen(u) {
  ctx.fillStyle = '#1b1d27'; ctx.fillRect(-10, 70, 560, 820); ctx.fillStyle = '#252836'; ctx.fillRect(-10, 70, 560, 40); ctx.fillStyle = '#ff5f57'; blob(18, 90, 6); ctx.fillStyle = '#febc2e'; blob(38, 90, 6); ctx.fillStyle = '#28c840'; blob(58, 90, 6);
  ctx.fillStyle = '#9aa3c0'; ctx.font = MONO(15); ctx.textAlign = 'left'; ctx.fillText('skydash / game.js', 84, 95);
  const scroll = u * 70; ctx.save(); ctx.beginPath(); ctx.rect(-10, 112, 560, 776); ctx.clip();
  for (let i = 0; i < 60; i++) { const line = CODE[i % CODE.length], y = 150 + i * 30 - scroll; if (y < 100 || y > 900) continue; ctx.fillStyle = '#4a5070'; ctx.fillText(String(i + 1).padStart(3), 4, y);
    const col = /^\s*\/\//.test(line) ? '#6a7aa0' : /class|function|export|const|let|for|if|this/.test(line) ? '#c792ea' : '#d6deeb'; ctx.fillStyle = col; ctx.fillText(line, 50, y); }
  const cy = 150 + Math.floor((scroll + 600) / 30) * 30 - scroll; if (Math.sin(u * 12) > 0) { ctx.fillStyle = '#ffcc66'; ctx.fillRect(50 + (u * 90 % 220), cy - 15, 2, 20); }
  ctx.restore(); }
function publishScreen(u) {
  ctx.fillStyle = '#eef1f7'; ctx.fillRect(-10, 70, 560, 820); ctx.fillStyle = '#dfe4ee'; ctx.fillRect(-10, 70, 560, 50); ctx.fillStyle = '#5a6380'; ctx.font = FONT(16, 700); ctx.textAlign = 'left'; ctx.fillText('App Store Connect', 20, 102);
  appIcon(270, 290, 70); ctx.fillStyle = '#1a1d27'; ctx.textAlign = 'center'; ctx.font = FONT(40); ctx.fillText('SkyDash', 270, 412); ctx.fillStyle = '#7a8299'; ctx.font = FONT(18, 600); ctx.fillText('Version 1.0  ·  Games', 270, 444);
  const pressed = u > 1.5, done = u > 2.4;
  if (!done) { ctx.fillStyle = 'rgba(0,0,0,.08)'; rr(56, 506, 428, 220, 22); ctx.fill(); ctx.fillStyle = '#fff'; rr(50, 500, 440, 220, 22); ctx.fill(); ctx.fillStyle = '#1a1d27'; ctx.font = FONT(24, 800); ctx.fillText('Publish SkyDash?', 270, 556); ctx.fillStyle = '#6a7290'; ctx.font = FONT(17, 500); ctx.fillText('It will go live for everyone.', 270, 590);
    ctx.fillStyle = '#e4e7ef'; rr(76, 628, 180, 60, 14); ctx.fill(); ctx.fillStyle = '#5a6380'; ctx.font = FONT(20, 800); ctx.fillText('Cancel', 166, 666);
    ctx.fillStyle = pressed ? '#1f5fd0' : '#2f7bff'; rr(284 + (pressed ? 3 : 0), 628 + (pressed ? 3 : 0), 180 - (pressed ? 6 : 0), 60 - (pressed ? 6 : 0), 14); ctx.fill(); ctx.fillStyle = '#fff'; ctx.fillText(pressed ? 'Publishing…' : 'Publish', 374, 666); }
  else { const k = seg(u, 2.4, 2.7, outBack); ctx.save(); ctx.translate(270, 610); ctx.scale(k, k); ctx.fillStyle = '#28c840'; blob(0, 0, 54); ctx.strokeStyle = '#fff'; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(-24, 0); ctx.lineTo(-6, 18); ctx.lineTo(26, -16); ctx.stroke(); ctx.restore(); ctx.fillStyle = '#1a1d27'; ctx.font = FONT(30); ctx.fillText('Live on the App Store', 270, 720); }
  // cursor
  const cx = lerp(420, 380, seg(u, 0.3, 1.3)), cy = lerp(820, 662, seg(u, 0.3, 1.3)); if (!done) { ctx.fillStyle = '#111'; ctx.strokeStyle = '#fff'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx, cy + 30); ctx.lineTo(cx + 8, cy + 23); ctx.lineTo(cx + 14, cy + 36); ctx.lineTo(cx + 19, cy + 34); ctx.lineTo(cx + 13, cy + 21); ctx.lineTo(cx + 23, cy + 21); ctx.closePath(); ctx.fill(); ctx.stroke(); }
}
function phone(cx, cy, s, fn, shake = 0) {
  ctx.save(); ctx.translate(cx + shake * Math.sin(T_NOW * 80) * 3, cy); ctx.scale(s, s);
  ctx.fillStyle = 'rgba(0,0,0,.35)'; rr(-150, -296, 312, 612, 46); ctx.fill(); ctx.fillStyle = '#15161b'; rr(-156, -306, 312, 612, 46); ctx.fill();
  ctx.save(); ctx.beginPath(); rr(-144, -294, 288, 588, 36); ctx.clip(); fn(); ctx.restore(); ctx.fillStyle = '#15161b'; rr(-40, -286, 80, 22, 11); ctx.fill(); ctx.restore(); }
function lockBg(time) { const g = ctx.createLinearGradient(0, -300, 0, 300); g.addColorStop(0, '#2a3a7a'); g.addColorStop(1, '#7a4a9a'); ctx.fillStyle = g; ctx.fillRect(-150, -300, 300, 600); ctx.fillStyle = 'rgba(255,255,255,.92)'; ctx.font = FONT(64, 700); ctx.textAlign = 'center'; ctx.fillText(time, 0, -170); ctx.font = FONT(16, 600); ctx.fillText('Saturday, March 14', 0, -226); }
function notif(y, title, body, k, icon = 'app') { if (k <= 0) return; ctx.save(); ctx.globalAlpha = clamp(k * 1.5); ctx.translate(0, (1 - outBack(clamp(k))) * -30);
  ctx.fillStyle = 'rgba(245,246,250,.94)'; rr(-134, y, 268, 70, 18); ctx.fill(); if (icon === 'app') appIcon(-104, y + 35, 18); else { ctx.fillStyle = icon; rr(-122, y + 17, 36, 36, 10); ctx.fill(); ctx.fillStyle = '#fff'; ctx.font = FONT(18); ctx.textAlign = 'center'; ctx.fillText('N', -104, y + 42); }
  ctx.textAlign = 'left'; ctx.fillStyle = '#16181f'; ctx.font = FONT(14, 800); ctx.fillText(title, -76, y + 28); ctx.fillStyle = '#3a3f4f'; ctx.font = FONT(14, 500); ctx.fillText(body, -76, y + 50); ctx.restore(); }
let T_NOW = 0;

// ----------------------------------------------- text
function caption(t, a, b, s, y = 214, size = 38) { if (t < a || t > b) return; const k = seg(t, a, a + 0.25, lin) * (1 - seg(t, b - 0.25, b, lin)); ctx.save(); ctx.globalAlpha = k;
  ctx.font = FONT(size); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round'; const lines = s.split('\n');
  lines.forEach((ln, i) => { const yy = y + i * size * 1.2 + (1 - k) * 10; ctx.lineWidth = 9; ctx.strokeStyle = 'rgba(0,0,0,.85)'; ctx.strokeText(ln, W / 2, yy); ctx.fillStyle = '#fff'; ctx.fillText(ln, W / 2, yy); }); ctx.restore(); }
function bubble(t, a, b, s, x, y, tail = 'down') { if (t < a || t > b) return; const k = seg(t, a, a + 0.18, outBack) * (1 - seg(t, b - 0.15, b, lin)); ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.font = FONT(22, 800);
  const lines = s.split('\n'), w = Math.max(...lines.map(l => ctx.measureText(l).width)) + 32, h = lines.length * 28 + 20; ctx.fillStyle = '#fff'; ctx.strokeStyle = '#111'; ctx.lineWidth = 3;
  rr(-w / 2, -h, w, h, 16); ctx.fill(); ctx.stroke(); ctx.beginPath(); ctx.moveTo(-10, -2); ctx.lineTo(tail === 'left' ? -26 : 4, 18); ctx.lineTo(12, -2); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#fff'; ctx.fillRect(-12, -6, 26, 6);
  ctx.fillStyle = '#111'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; lines.forEach((l, i) => ctx.fillText(l, 0, -h + 24 + i * 28)); ctx.restore(); }
function seriesTag(t) { if (t > 4.0) return; const k = 1 - seg(t, 3.6, 4.0, lin); ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(0,0,0,.55)'; rr(W / 2 - 120, 112, 240, 36, 18); ctx.fill(); ctx.fillStyle = '#ffd36a'; ctx.font = FONT(17, 900); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('THE QUIET KID · PART 1', W / 2, 131); ctx.restore(); }

// ----------------------------------------------- scenes
const cam = (z, cx, cy) => { ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-cx, -cy); };
function crowdTable(t, phones) { table(-40, 470, 620, 0.55); for (let i = 0; i < 6; i++) { const c = EXTRA[i], x = 10 + i * 100; person(c, { x, y: 482, s: 0.5, face: phones ? 'focus' : (i % 2 ? 'laugh' : 'happy'), look: phones ? 0 : (i % 2 ? 0.6 : -0.6), lookY: phones ? 1 : 0, hold: phones ? 'phone' : null, hands: phones ? [[-14, -50], [14, -50]] : null, seed: i * 3 }, t); } table(-40, 470, 620, 0.55); }
function bullyTable(t, mode, u) {
  // mode: 'past' (laughing) or 'phones'
  const s = 0.8, y = 640;
  const jakeH = mode === 'throw' ? (u < 0 ? [[-56, -6], [40, -70]] : u < 0.35 ? [[-56, -6], [lerp(40, 70, u / 0.35), lerp(-70, -150, u / 0.35)]] : [[-56, -6], [56, -6]]) : null;
  const P = mode === 'phones';
  person(CH.ben, { x: 470, y, s, face: P ? 'focus' : 'laugh', look: P ? 0 : -0.7, lookY: P ? 1 : 0, hold: P ? 'phone' : null, hands: P ? [[-14, -50], [14, -50]] : null, seed: 7 }, t);
  person(CH.tyler, { x: 380, y, s, face: P ? (t > 36.6 && t < 38.4 ? 'happy' : 'focus') : 'laugh', look: P ? 0 : -0.8, lookY: P ? 1 : 0, talk: t > 36.7 && t < 38.2, hold: P ? 'phone' : null, hands: P ? [[-14, -50], [14, -50]] : null, seed: 5 }, t);
  person(CH.jake, { x: 290, y, s, face: P ? (t > 34.3 && t < 36.6 ? 'happy' : 'focus') : (mode === 'throw' && u < 0.5 ? 'smirk' : 'laugh'), look: P ? 0 : -0.9, lookY: P ? 1 : 0, talk: t > 34.4 && t < 36.4, hold: P ? 'phone' : null, hands: P ? [[-14, -50], [14, -50]] : jakeH, seed: 3 }, t);
  table(200, 650, 360, s); tray(290, 646, 0.8); tray(380, 648, 0.8); tray(470, 646, 0.8);
}
function leoTable(t, P) { person(CH.leo, Object.assign({ x: 150, y: 820, s: 1.05, seed: 1 }, P), t); table(-30, 812, 380, 1.05); tray(150, 806, 1.05); }
function sceneCafe(t, era, u) {   // era: 'now' or 'past'
  cafeteria(t); crowdTable(t, era === 'now');
  if (era === 'past') bullyTable(t, 'throw', u - 2.1); else bullyTable(t, 'phones', u);
  let leoP = { face: era === 'now' ? 'smirk' : 'sad', look: era === 'now' ? -0.2 : -0.1, lookY: era === 'now' ? 0.4 : 0.8, hands: [[-40, -36], [36, -40]] };
  if (era === 'past' && u > 2.65 && u < 3.3) { leoP.face = 'shock'; leoP.tilt = 0.12 * Math.sin((u - 2.65) * 14) * (1 - (u - 2.65) / 0.65); }
  if (era === 'past' && u >= 3.3) { leoP.face = 'sad'; leoP.lookY = 1; }
  if (era === 'now' && t > 38) { leoP.face = 'smirk'; leoP.look = 0.25; leoP.lookY = 0.2; }
  leoTable(t, leoP);
  // the paper ball
  if (era === 'past') { const q = (u - 2.1) / 0.55; if (q > 0 && q < 1) { const x = lerp(340, 168, q), y = lerp(510, 620, q) - 150 * Math.sin(PI * q); ctx.fillStyle = '#f4f2ea'; blob(x, y, 9); ctx.strokeStyle = '#bbb'; ctx.lineWidth = 1.5; ctx.beginPath(); ctx.moveTo(x - 5, y - 3); ctx.lineTo(x + 4, y + 2); ctx.stroke(); }
    if (q >= 1) { const r = Math.min(1, (q - 1) * 1.6); ctx.fillStyle = '#f4f2ea'; blob(lerp(168, 230, r), lerp(620, 790, r) - 60 * Math.sin(PI * r), 9); } }
}
function sceneHall(t, u) {
  hallway(t);
  // Jake walks in from the right and bumps Leo at u=1.6
  const ju = u, jx = ju < 1.6 ? lerp(560, 300, ju / 1.6) : lerp(300, -200, (ju - 1.6) / 2.2);
  const lx = u < 1.6 ? lerp(40, 236, u / 1.6) : 236 - 30 * outQ(clamp((u - 1.6) / 0.3));
  const leoKneel = u > 2.3, leo = { x: lx, y: 760, s: 0.95, pose: leoKneel ? 'stand' : (u < 1.6 ? 'walk' : 'stand'), ph: u * 1.8, dir: 1, look: 0.5, face: u < 1.6 ? 'neutral' : (u < 2.3 ? 'shock' : 'sad'), seed: 1, hands: u < 1.6 ? [[-56, -6], [30, -60]] : null };
  if (leoKneel) { leo.kneel = true; leo.pose = null; leo.lookY = 1; leo.look = 0.3; leo.hands = [[-40, 40], [44, 60]]; if (u > 5.0) { leo.look = 0.8; leo.lookY = -0.3; leo.face = 'neutral'; leo.hands = [[-40, 40], [52, -20]]; } if (u > 5.4) leo.face = 'smile'; }
  const mx = u < 3.2 ? 800 : u < 3.8 ? lerp(640, 380, (u - 3.2) / 0.6) : 380, mia = { x: mx, y: 770, s: 0.92, pose: u < 3.8 ? 'walk' : 'stand', ph: u * 1.8, dir: -1, look: -0.6, face: 'neutral', seed: 9 };
  if (u > 4.0 && u < 4.4) { mia.kneel = true; mia.pose = null; mia.lookY = 1; mia.hands = [[-50, 50], [40, 40]]; }
  if (u >= 4.4) { mia.hold = 'paper'; mia.hands = [[-56, -6], [36, -60]]; mia.lookY = 0.6; mia.face = u > 4.9 ? 'smile' : 'neutral'; }
  if (u >= 5.0) { mia.hands = [[-56, -6], [-30, -30]]; mia.hold = null; }
  // scattered sketches on the floor
  if (u > 1.6) { const k = clamp((u - 1.6) / 0.6); for (let i = 0; i < 6; i++) { if (i === 5 && u > 4.1) continue; const px = 236 + (hash(i + 2) - 0.3) * 260 * k, py = lerp(690, 870 + hash(i + 5) * 60, k) - 120 * Math.sin(PI * k) * hash(i + 8);
      ctx.save(); ctx.translate(px, py); ctx.rotate((hash(i) - 0.5) * 2 * k); ctx.fillStyle = '#fbf8ef'; ctx.fillRect(-22, -15, 44, 30); ctx.strokeStyle = '#6a8ad0'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-10, 4); ctx.lineTo(12, -6); ctx.lineTo(-2, 8); ctx.closePath(); ctx.stroke(); ctx.restore(); } }
  person(CH.leo, leo, t); person(CH.mia, mia, t);
  person(CH.jake, { x: jx, y: 790, s: 1.0, pose: 'walk', ph: u * 1.8, dir: -1, look: ju < 1.6 ? -0.7 : 0.6, face: ju < 1.4 ? 'smirk' : 'laugh', seed: 3, hands: [[-56, -6], [56, -6]] }, t);
}
function sceneRoom(t, u) {
  bedroom(t, true);
  person(CH.leo, { x: 270, y: 755, s: 1.2, face: 'focus', look: -0.1, lookY: 0.5, hands: [[-40, -10], [40, -10]], seed: 1 }, t);
  desk(t, true); laptopBack(270, 768, 0.95, 1);
  // clock on the desk
  ctx.fillStyle = '#111'; rr(380, 712, 100, 46, 8); ctx.fill(); ctx.fillStyle = '#ff5a4a'; ctx.font = MONO(24); ctx.textAlign = 'center'; ctx.fillText(u < 2.4 ? '2:47' : '3:12', 430, 744);
  ctx.fillStyle = '#e4e4ea'; ctx.fillRect(60, 712, 34, 48); ctx.fillStyle = '#c84a3a'; ctx.fillRect(60, 720, 34, 14);
}
function sceneBedMorning(t, u) {
  bedroom(t, false);
  ctx.fillStyle = '#f2f0ec'; rr(60, 600, 420, 120, 30); ctx.fill();
  person(CH.leo, { x: 270, y: 820, s: 1.25, face: u < 0.8 ? 'shock' : 'happy', look: 0, lookY: u < 0.8 ? 0.8 : 0.2, hold: 'phone', phoneCol: '#9ad0ff', hands: [[-18, -46], [18, -46]], seed: 1 }, t);
  ctx.fillStyle = '#5a7ac0'; ctx.beginPath(); ctx.moveTo(-100, 780); ctx.quadraticCurveTo(270, 720, 640, 790); ctx.lineTo(640, 1100); ctx.lineTo(-100, 1100); ctx.fill(); ctx.fillStyle = 'rgba(255,255,255,.15)'; for (let i = 0; i < 6; i++) ctx.fillRect(-60 + i * 120, 790, 50, 300);
  const g = ctx.createRadialGradient(80, 120, 20, 80, 120, 700); g.addColorStop(0, 'rgba(255,230,170,.35)'); g.addColorStop(1, 'rgba(255,230,170,0)'); ctx.fillStyle = g; ctx.fillRect(-300, -200, 1200, 1400);
}
function sceneJake(t, u) {      // close on Jake reading the article, then looking up
  cafeteria(t); ctx.save(); ctx.filter = 'blur(3px)'; crowdTable(t, true); ctx.restore();
  const look = u < 2.2 ? 0 : 0.9 * seg(u, 2.2, 3.0), face = u < 1.3 ? 'focus' : u < 2.2 ? 'shock' : 'sus';
  person(CH.jake, { x: 300, y: 1010, s: 2.4, face, look: -look, lookY: u < 2.2 ? 1 : 0, hold: 'phone', hands: [[-16, -50], [16, -50]], seed: 3 }, t);
}
function sceneLeoClose(t, u) {
  cafeteria(t); ctx.save(); ctx.filter = 'blur(3px)'; crowdTable(t, true); ctx.restore();
  const up = seg(u, 0.5, 1.4);
  person(CH.leo, { x: 270, y: 1040, s: 2.5, face: up > 0.6 ? 'neutral' : 'smirk', look: 0.35 * up, lookY: 0.9 * (1 - up) - 0.1 * up, hands: [[-40, -36], [36, -40]], seed: 1, blink: up > 0.95 ? 0 : undefined }, t);
}

// ======================================================= one frame
function frame(T) {
  const t = Math.min(T, FREEZE); T_NOW = t; ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  ctx.save();
  if (t < 4.2) { cam(lerp(1.0, 1.28, sm(t / 4.2)), lerp(270, 200, sm(t / 4.2)), lerp(500, 640, sm(t / 4.2))); sceneCafe(t, 'now', t); }
  else if (t < 5.1) { /* title card */ }
  else if (t < 11) { const u = t - 5.1; cam(lerp(1.05, 1.18, u / 5.9), lerp(300, 260, u / 5.9), lerp(560, 600, u / 5.9)); sceneCafe(t, 'past', u); }
  else if (t < 17.6) { const u = t - 11; cam(lerp(1.05, 1.2, u / 6.6), lerp(290, 300, u / 6.6), lerp(560, 620, u / 6.6)); sceneHall(t, u); }
  else if (t < 22) { const u = t - 17.6; cam(lerp(1.0, 1.35, sm(u / 4.4)), lerp(270, 280, u / 4.4), lerp(520, 600, u / 4.4)); sceneRoom(t, u); }
  else if (t < 25) { const u = t - 22; cam(lerp(1.0, 1.08, u / 3), 270, 480); screenFrame(() => codeScreen(u + 4)); }
  else if (t < 28.2) { const u = t - 25; cam(lerp(1.0, 1.06, u / 3.2), 270, 480); screenFrame(() => publishScreen(u)); }
  else if (t < 31.6) { const u = t - 28.2; ctx.fillStyle = '#c9d4ea'; ctx.fillRect(0, 0, W, H); ctx.fillStyle = 'rgba(255,255,255,.4)'; for (let i = 0; i < 8; i++) ctx.fillRect(-40 + i * 80, 0, 36, H); cam(lerp(1.0, 1.1, u / 3.4), 270, 480);
    const shake = [0.2, 0.9, 1.6, 2.3].some(a => u > a && u < a + 0.35) ? 1 : 0;
    phone(270, 500, 1.35, () => { lockBg('7:02'); notif(-110, 'SkyDash', '1,000 new downloads', (u - 0.2) * 3); notif(-30, 'SkyDash', '50,000 downloads', (u - 0.9) * 3); notif(50, 'App Store', 'SkyDash is #1 in Top Free Games', (u - 1.6) * 3); notif(130, 'SkyDash', '1,000,000 downloads', (u - 2.3) * 3); }, shake); }
  else if (t < 33.4) { const u = t - 31.6; cam(lerp(1.1, 1.3, u / 1.8), 270, 560); sceneBedMorning(t, u); }
  else if (t < 39) { const u = t - 33.4; const k = sm(clamp((u - 4.4) / 1.0)); cam(lerp(1.5, 1.45, k), lerp(380, 170, k), lerp(540, 660, k)); sceneCafe(t, 'now', u); }
  else if (t < 41.6) { const u = t - 39; ctx.save(); cam(1.3, 200, 640); sceneCafe(t, 'now', 6); ctx.restore(); ctx.fillStyle = 'rgba(0,0,0,.45)'; ctx.fillRect(0, 0, W, H); cam(lerp(1.0, 1.12, u / 2.6), 270, 480);
    phone(270, 520, 1.35, () => { lockBg('12:31'); notif(-110, 'Nova Games', 'We want to buy SkyDash.', (u - 0.25) * 3, '#e0503a'); if (u > 0.9) { const k = seg(u, 0.9, 1.3, outBack); ctx.save(); ctx.translate(0, 40); ctx.scale(k, k); ctx.fillStyle = 'rgba(245,246,250,.96)'; rr(-130, -60, 260, 130, 20); ctx.fill(); ctx.fillStyle = '#5a6070'; ctx.font = FONT(15, 700); ctx.textAlign = 'center'; ctx.fillText('OUR OFFER', 0, -24); ctx.fillStyle = '#18a34a'; ctx.font = FONT(46); ctx.fillText('$250,000', 0, 30); ctx.restore(); } }, u > 0.25 && u < 0.6 ? 1 : 0); }
  else if (t < 44.6) { const u = t - 41.6; cam(lerp(1.0, 1.12, u / 3), 270, 480); sceneJake(t, u);
    if (u < 2.0) { const k = seg(u, 0, 0.3, outBack) * (1 - seg(u, 1.7, 2.0, lin)); ctx.save(); ctx.translate(270, 330); ctx.scale(k, k); ctx.fillStyle = '#fff'; rr(-200, -110, 400, 220, 18); ctx.fill(); ctx.fillStyle = '#c0392b'; ctx.fillRect(-200, -110, 400, 46); ctx.fillStyle = '#fff'; ctx.font = FONT(20); ctx.textAlign = 'center'; ctx.fillText('WESTBROOK DAILY', 0, -80); ctx.fillStyle = '#16181f'; ctx.font = FONT(26, 900); ctx.fillText('The 16-year-old behind', 0, -20); ctx.fillText('SkyDash goes to', 0, 14); ctx.fillStyle = '#c0392b'; ctx.fillText('WESTBROOK HIGH', 0, 50); ctx.restore(); } }
  else { const u = t - 44.6; cam(lerp(1.0, 1.1, sm(u / 1.8)), 270, lerp(480, 470, u / 1.8)); sceneLeoClose(t, u); }
  ctx.restore();
  // night tint for the bedroom
  if (t >= 17.6 && t < 22) { ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = '#8f9ad8'; ctx.fillRect(0, 0, W, H); ctx.globalCompositeOperation = 'screen'; const g = ctx.createRadialGradient(270, 560, 20, 270, 560, 380); g.addColorStop(0, 'rgba(90,140,255,.26)'); g.addColorStop(1, 'rgba(90,140,255,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore(); }
  // vignette + cuts
  const v = ctx.createRadialGradient(W / 2, H / 2, 260, W / 2, H / 2, 640); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.45)'); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
  for (const c of [5.1, 11, 17.6, 22, 25, 28.2, 31.6, 33.4, 39, 41.6, 44.6]) { const q = t - c; if (q >= 0 && q < 0.18) { ctx.fillStyle = `rgba(0,0,0,${0.8 * (1 - q / 0.18)})`; ctx.fillRect(0, 0, W, H); } }
  if (t >= 4.2 && t < 5.1) { ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H); const k = seg(t, 4.25, 4.5, lin) * (1 - seg(t, 4.85, 5.1, lin)); ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = '#fff'; ctx.font = FONT(44); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('3 MONTHS EARLIER', W / 2, H / 2); ctx.restore(); }
  // words
  seriesTag(t);
  caption(t, 0.3, 2.0, 'Everyone played his game.'); caption(t, 2.0, 4.1, 'Nobody knew\nhe made it.');
  caption(t, 5.3, 8.0, 'He always ate alone.'); caption(t, 8.4, 10.9, 'And they never let\nhim forget it.');
  caption(t, 14.0, 17.4, 'He never fought back.');
  caption(t, 18.0, 20.2, 'Because every night…'); caption(t, 20.2, 21.9, 'he was building\nsomething.');
  caption(t, 23.0, 24.9, 'Night after night.', 200);
  caption(t, 25.2, 27.4, 'Then he pressed\npublish.', 128, 34);
  caption(t, 28.3, 31.4, 'By morning…', 790);
  caption(t, 39.1, 41.4, 'Then this came in.', 800);
  caption(t, 42.8, 44.5, 'And then…', 690); caption(t, 44.7, 46.4, 'someone found out.', 230);
  bubble(t, 12.5, 14.0, 'Watch it, nobody.', 300, 420);
  bubble(t, 34.4, 36.5, 'Bro, whoever made\nthis is a GENIUS.', 300, 330);
  bubble(t, 36.7, 38.3, "I'd pay to meet them.", 380, 330);
  // end card
  if (T >= FREEZE) { const k = seg(T, FREEZE, FREEZE + 0.5, lin); ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(5,6,10,.72)'; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = '#ffd36a'; ctx.font = FONT(24, 900); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('THE QUIET KID', W / 2, 330);
    const s = 1 + 0.15 * (1 - seg(T, FREEZE, FREEZE + 0.5, outQ)); ctx.save(); ctx.translate(W / 2, 410); ctx.scale(s, s); ctx.fillStyle = '#fff'; ctx.font = FONT(96); ctx.fillText('PART 2', 0, 0); ctx.restore();
    ctx.font = FONT(26, 700); ctx.fillStyle = '#e8e8ee'; ctx.fillText('Follow so you don’t miss it', W / 2, 500); ctx.restore(); }
}
