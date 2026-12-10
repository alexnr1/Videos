const T3 = THREE;
const glc = document.createElement('canvas');
const R3 = new T3.WebGLRenderer({ canvas: glc, antialias: true, preserveDrawingBuffer: true });
R3.shadowMap.enabled = true; R3.shadowMap.type = T3.PCFSoftShadowMap;
R3.outputColorSpace = T3.SRGBColorSpace;
const scene = new T3.Scene();
const cam = new T3.PerspectiveCamera(48, W / H, 0.1, 900);
const V = (x, y, z) => new T3.Vector3(x, y, z);

// ---------------------------------------------------------------- sky, light, materials
{
  const c = document.createElement('canvas'); c.width = 4; c.height = 512; const g = c.getContext('2d');
  const gr = g.createLinearGradient(0, 0, 0, 512); gr.addColorStop(0, '#3a9cf2'); gr.addColorStop(0.55, '#8fd0ff'); gr.addColorStop(1, '#d9f3ff');
  g.fillStyle = gr; g.fillRect(0, 0, 4, 512);
  const tx = new T3.CanvasTexture(c); tx.colorSpace = T3.SRGBColorSpace; scene.background = tx;
}
scene.fog = new T3.Fog('#cfeeff', 30, 90);
const hemi = new T3.HemisphereLight('#ffffff', '#7fae5a', 1.5); scene.add(hemi);
const sun = new T3.DirectionalLight('#fff6e0', 2.4); sun.position.set(6, 12, 8); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -9, right: 9, top: 11, bottom: -6, near: 1, far: 40 });
sun.shadow.bias = -0.0008; sun.shadow.normalBias = 0.02; scene.add(sun);
const GRAD = (() => { const t = new T3.DataTexture(new Uint8Array([110, 190, 255]), 3, 1, T3.RedFormat); t.minFilter = t.magFilter = T3.NearestFilter; t.needsUpdate = true; return t; })();
const MATS = {};
const mat = (c, o = {}) => { const k = c + JSON.stringify(o); return MATS[k] || (MATS[k] = new T3.MeshToonMaterial(Object.assign({ color: c, gradientMap: GRAD }, o))); };
const OUTM = {};
const outMat = c => OUTM[c] || (OUTM[c] = new T3.MeshBasicMaterial({ color: c, side: T3.BackSide }));
// a toon part with an outline hull; make(o) builds the geometry grown by o
function part(parent, make, color, o = 0.022, oc = INK, opts = {}) {
  const m = new T3.Mesh(make(0), opts.mat || mat(color));
  m.castShadow = opts.shadow !== false; m.receiveShadow = true; parent.add(m);
  if (o > 0) { const h = new T3.Mesh(make(o), outMat(oc)); m.add(h); }
  return m;
}
const box = (w, h, d) => o => new T3.BoxGeometry(w + 2 * o, h + 2 * o, d + 2 * o);
const cyl = (r, h, s = 24, r2) => o => new T3.CylinderGeometry((r2 ?? r) + o, r + o, h + 2 * o, s);
const sph = (r, s = 24) => o => new T3.SphereGeometry(r + o, s, Math.round(s * 0.7));
const cap = (r, l) => o => new T3.CapsuleGeometry(r + o, l, 4, 12);
const cone = (r, h, s = 16) => o => new T3.ConeGeometry(r + o * 1.4, h + o * 2.4, s);

// ---------------------------------------------------------------- faces (drawn like the 2D shows)
const FACES = {};
function faceTex(name) {
  if (FACES[name]) return FACES[name];
  const c = document.createElement('canvas'); c.width = 320; c.height = 200; const g = c.getContext('2d');
  g.strokeStyle = INK; g.fillStyle = INK; g.lineWidth = 9; g.lineCap = 'round'; g.lineJoin = 'round';
  const cx = 160, ey = 82, ex = 40;
  const dot = (x, y, r) => { g.beginPath(); g.arc(x, y, r, 0, 2 * PI); g.fill(); };
  const line = pts => { g.beginPath(); g.moveTo(pts[0][0], pts[0][1]); for (const q of pts.slice(1)) g.lineTo(q[0], q[1]); g.stroke(); };
  const arcS = (x, y, r, a0, a1) => { g.beginPath(); g.arc(x, y, r, a0, a1); g.stroke(); };
  const eyes = (r = 13) => { dot(cx - ex, ey, r); dot(cx + ex, ey, r); };
  const shine = (r = 5) => { g.fillStyle = '#fff'; dot(cx - ex + 4, ey - 5, r); dot(cx + ex + 4, ey - 5, r); g.fillStyle = INK; };
  const mouthO = (w, h, y = 138) => { g.fillStyle = '#5a1f24'; g.beginPath(); g.ellipse(cx, y, w, h, 0, 0, 2 * PI); g.fill(); g.fillStyle = INK; };
  const brows = (dy1, dy2) => { line([[cx - ex - 18, ey - 30 + dy1], [cx - ex + 16, ey - 30 + dy2]]); line([[cx + ex - 16, ey - 30 + dy2], [cx + ex + 18, ey - 30 + dy1]]); };
  switch (name) {
    case 'happy': eyes(); shine(); arcS(cx, 108, 30, 0.18 * PI, 0.82 * PI); break;
    case 'grin': eyes(); shine(); g.fillStyle = '#5a1f24'; g.beginPath(); g.moveTo(cx - 36, 114); g.quadraticCurveTo(cx, 170, cx + 36, 114); g.closePath(); g.fill(); break;
    case 'shock': eyes(17); shine(6); brows(-8, -2); mouthO(17, 24); break;
    case 'scream': eyes(17); shine(6); brows(-10, 6); mouthO(26, 34, 142); break;
    case 'fear': eyes(17); g.fillStyle = '#fff'; dot(cx - ex, ey, 6); dot(cx + ex, ey, 6); g.fillStyle = INK; brows(6, -6);
      line([[cx - 34, 140], [cx - 20, 130], [cx - 6, 140], [cx + 8, 130], [cx + 22, 140], [cx + 34, 132]]); break;
    case 'dizzy': g.lineWidth = 8; for (const x of [cx - ex, cx + ex]) { g.beginPath(); for (let a = 0; a < 4 * PI; a += 0.2) { const r = 2 + a * 1.4; g.lineTo(x + r * Math.cos(a), ey + r * Math.sin(a)); } g.stroke(); }
      g.lineWidth = 9; line([[cx - 30, 140], [cx - 15, 130], [cx, 140], [cx + 15, 130], [cx + 30, 140]]); break;
    case 'o': eyes(); shine(); mouthO(11, 14, 136); break;
    case 'focus': eyes(); shine(); brows(4, 10); line([[cx - 10, 136], [cx + 18, 132]]); g.fillStyle = '#ff7a8a'; g.beginPath(); g.ellipse(cx + 24, 140, 10, 7, 0.3, 0, 2 * PI); g.fill(); break;
    case 'squint': line([[cx - ex - 14, ey + 2], [cx - ex + 14, ey - 2]]); line([[cx + ex - 14, ey - 2], [cx + ex + 14, ey + 2]]); brows(10, 2); line([[cx - 22, 136], [cx + 22, 136]]); break;
    case 'angry': eyes(); shine(); g.lineWidth = 11; brows(-4, 14); g.lineWidth = 9; arcS(cx, 162, 28, 1.2 * PI, 1.8 * PI); break;
    case 'laugh': arcS(cx - ex, ey + 6, 14, 1.1 * PI, 1.9 * PI); arcS(cx + ex, ey + 6, 14, 1.1 * PI, 1.9 * PI);
      g.fillStyle = '#5a1f24'; g.beginPath(); g.moveTo(cx - 40, 112); g.lineTo(cx + 40, 112); g.quadraticCurveTo(cx, 186, cx - 40, 112); g.fill(); break;
    case 'sly': eyes(); line([[cx - ex - 16, ey - 6], [cx - ex + 16, ey - 10]]); line([[cx + ex - 16, ey - 10], [cx + ex + 16, ey - 6]]);
      g.beginPath(); g.moveTo(cx - 28, 132); g.quadraticCurveTo(cx + 6, 148, cx + 34, 118); g.stroke(); break;
    case 'flat': eyes(); shine(); line([[cx - 20, 136], [cx + 20, 136]]); break;
    case 'strain': line([[cx - ex - 16, ey - 12], [cx - ex + 10, ey], [cx - ex - 16, ey + 12]]); line([[cx + ex + 16, ey - 12], [cx + ex - 10, ey], [cx + ex + 16, ey + 12]]);
      g.fillStyle = '#fffdf6'; g.fillRect(cx - 34, 120, 68, 30); g.strokeRect(cx - 34, 120, 68, 30); line([[cx - 34, 135], [cx + 34, 135]]); break;
    case 'whistle': eyes(); shine(); g.lineWidth = 7; g.beginPath(); g.arc(cx + 18, 136, 9, 0, 2 * PI); g.stroke(); break;
    case 'cheer': arcS(cx - ex, ey + 6, 14, 1.1 * PI, 1.9 * PI); arcS(cx + ex, ey + 6, 14, 1.1 * PI, 1.9 * PI); mouthO(24, 20, 136); break;
    case 'sleep': line([[cx - ex - 15, ey + 4], [cx - ex + 15, ey + 4]]); line([[cx + ex - 15, ey + 4], [cx + ex + 15, ey + 4]]); g.lineWidth = 6; g.beginPath(); g.arc(cx + 6, 138, 8, 0, 2 * PI); g.stroke(); break;
    case 'aww': arcS(cx - ex, ey + 8, 14, 1.1 * PI, 1.9 * PI); arcS(cx + ex, ey + 8, 14, 1.1 * PI, 1.9 * PI); arcS(cx, 112, 26, 0.2 * PI, 0.8 * PI);
      g.fillStyle = 'rgba(255,110,140,.55)'; g.beginPath(); g.ellipse(cx - ex - 22, ey + 34, 18, 10, 0, 0, 2 * PI); g.fill(); g.beginPath(); g.ellipse(cx + ex + 22, ey + 34, 18, 10, 0, 0, 2 * PI); g.fill(); g.fillStyle = INK; break;
    case 'confused': eyes(); shine(); line([[cx - ex - 16, ey - 26], [cx - ex + 16, ey - 30]]); line([[cx + ex - 16, ey - 40], [cx + ex + 16, ey - 30]]);
      line([[cx - 26, 138], [cx - 10, 132], [cx + 6, 140], [cx + 24, 132]]); break;
    default: eyes(); shine(); line([[cx - 20, 136], [cx + 20, 136]]);
  }
  const tx = new T3.CanvasTexture(c); tx.colorSpace = T3.SRGBColorSpace; tx.anisotropy = 4; FACES[name] = tx; return tx;
}

// ---------------------------------------------------------------- the stickman rig (3D)
const D = { torso: 0.6, sh: 0.56, headR: 0.29, ua: 0.4, fa: 0.38, th: 0.47, sk: 0.46, r: 0.068 };
function makeStick(col) {
  const c = { col };
  c.root = new T3.Group(); c.spin = new T3.Group(); c.spin.position.y = 1.0; c.root.add(c.spin);
  c.pelvis = new T3.Group(); c.spin.add(c.pelvis);
  c.torso = new T3.Group(); c.pelvis.add(c.torso);
  part(c.torso, cap(D.r, D.torso), col).position.y = D.torso / 2;
  c.head = new T3.Group(); c.head.position.y = D.torso + 0.04; c.torso.add(c.head);
  const hd = part(c.head, sph(D.headR, 32), '#fffdf6', 0.04, col); hd.position.y = D.headR + 0.02;
  c.faceMat = new T3.MeshBasicMaterial({ map: faceTex('happy'), transparent: true, depthWrite: false });
  c.face = new T3.Mesh(new T3.SphereGeometry(D.headR * 1.01, 32, 16, PI / 2 - PI * 0.42, PI * 0.84, PI * 0.22, PI * 0.56), c.faceMat);
  c.face.renderOrder = 2; hd.add(c.face);
  c.headBall = hd;
  const limb = (parent, x, y, a, b, end) => {
    const up = new T3.Group(); up.position.set(x, y, 0); up.rotation.order = 'ZYX'; parent.add(up);
    part(up, cap(D.r, a), col).position.y = -a / 2;
    const lo = new T3.Group(); lo.position.y = -a; up.add(lo);
    part(lo, cap(D.r, b), col).position.y = -b / 2;
    if (end === 'hand') part(lo, sph(0.085), col).position.y = -b;
    else { const f = part(lo, cap(D.r * 1.1, 0.12), col); f.rotation.x = PI / 2; f.position.set(0, -b, 0.07); }
    return { up, lo, a, b };
  };
  c.arms = [limb(c.torso, 0.05, D.sh, D.ua, D.fa, 'hand'), limb(c.torso, -0.05, D.sh, D.ua, D.fa, 'hand')];
  c.legs = [limb(c.pelvis, 0.08, 0, D.th, D.sk, 'foot'), limb(c.pelvis, -0.08, 0, D.th, D.sk, 'foot')];
  scene.add(c.root);
  return c;
}
function addCrown(c) {
  const g = new T3.Group(); g.position.set(0, D.headR * 2 + 0.02, 0); g.rotation.z = -0.12; c.headBall.add(g); g.position.y = D.headR * 0.92;
  part(g, cyl(0.2, 0.13, 20), '#ffc933', 0.018, '#8a6408').position.y = 0.05;
  for (let i = 0; i < 6; i++) { const a = i / 6 * 2 * PI; const k = part(g, cone(0.055, 0.16, 8), '#ffc933', 0.014, '#8a6408'); k.position.set(0.18 * Math.cos(a), 0.18, 0.18 * Math.sin(a));
    const b = part(k, sph(0.035, 10), '#fff3a0', 0); b.position.y = 0.09; }
  const gem = part(g, sph(0.045, 12), '#e8413c', 0.01); gem.position.set(0, 0.05, 0.2);
  c.crown = g;
}
// pose: {x,y,z,yaw, rx,rz, lean,roll,twist, hp,hy,hr, a:[[f,o,e],[f,o,e]], l:[[f,o,k],[f,o,k]], face, ground}
const STAND = { a: [[0.1, 0.18, 0.2], [0.1, 0.18, 0.2]], l: [[0, 0.06, 0], [0, 0.06, 0]] };
function mixP(p, q, k) {
  if (k <= 0) return p; if (k >= 1) return q;
  const o = {};
  for (const key of new Set([...Object.keys(p), ...Object.keys(q)])) {
    const a = p[key], b = q[key];
    if (key === 'face' || key === 'ikA' || key === 'hidden' || key === 'ikL' || key === 'parent') o[key] = k < 0.5 ? (a ?? b) : (b ?? a);
    else if (Array.isArray(a) || Array.isArray(b)) {
      const A = a || b, B = b || a; o[key] = A.map((r, i) => r.map((v, j) => lerp(v, B[i][j], k)));
    } else o[key] = lerp(a ?? 0, b ?? 0, k);
  }
  return o;
}
const PS = (o) => Object.assign({}, STAND, o);
function legDrop(l) { const [f, o, k] = l; return (D.th * Math.cos(f) + D.sk * Math.cos(f - k)) * Math.cos(o) + 0.08; }
function solveLimb(g, d, knee) {
  const a = g.a, b = g.b; let L = d.length(); L = clamp(L, Math.abs(a - b) + 1e-3, a + b - 1e-3); d = d.clone().setLength(L);
  const e = Math.acos(clamp((L * L - a * a - b * b) / (2 * a * b), -1, 1));
  const th = knee ? e : -e; g.lo.rotation.x = th;
  const wy = -a - b * Math.cos(th), wz = -b * Math.sin(th);
  const r = Math.hypot(d.x, d.y);
  g.up.rotation.set(Math.atan2(d.z, -r) - Math.atan2(wz, wy), 0, Math.atan2(d.x, -d.y));
}
function applyPose(c, p) {
  const want = p.parent || scene; if (c.root.parent !== want) want.add(c.root);
  c.root.visible = p.hidden ? false : true;
  const hipY = p.ground === false ? 1.0 : Math.max(legDrop(p.l[0]), legDrop(p.l[1]));
  c.root.position.set(p.x, p.y || 0, p.z); c.root.rotation.set(0, p.yaw || 0, 0); c.root.scale.setScalar(p.s || 1);
  c.spin.rotation.set(p.rx || 0, 0, p.rz || 0); c.pelvis.position.y = hipY - 1.0;
  c.torso.rotation.set(p.lean || 0, p.twist || 0, p.roll || 0);
  c.head.rotation.set(p.hp || 0, p.hy || 0, p.hr || 0);
  for (let i = 0; i < 2; i++) {
    const s = i ? -1 : 1, [f, o, e] = p.a[i]; c.arms[i].up.rotation.set(-f, 0, s * o); c.arms[i].lo.rotation.x = -e;
    const [lf, lo, k] = p.l[i]; c.legs[i].up.rotation.set(-lf, 0, s * lo); c.legs[i].lo.rotation.x = k;
  }
  if (p.ikA) {
    c.root.updateMatrixWorld(true);
    for (let i = 0; i < 2; i++) if (p.ikA[i]) {
      const g = c.arms[i], tgt = p.ikA[i].clone(); g.up.parent.worldToLocal(tgt); tgt.sub(g.up.position); solveLimb(g, tgt, false);
    }
  }
  c.faceMat.map = faceTex(p.face || 'happy');
  if (c.crown) c.crown.rotation.z = -0.12 + (p.crownTilt || 0);
}
const headWorld = c => { const v = V(0, 0, 0); c.headBall.getWorldPosition(v); return v; };
// walking cycle on top of a pose
function walkP(base, ph, amp = 1) {
  const s = Math.sin(ph), q = Math.cos(ph);
  return Object.assign({}, base, {
    a: [[-0.5 * s * amp, 0.15, 0.35], [0.5 * s * amp, 0.15, 0.35]],
    l: [[0.55 * s * amp, 0.04, 0.5 * Math.max(0, -q) * amp + 0.1], [-0.55 * s * amp, 0.04, 0.5 * Math.max(0, q) * amp + 0.1]],
    y: (base.y || 0) + 0.04 * Math.abs(q) * amp,
  });
}
function labelTex(lines, w, h, bg, fg, size, border) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d');
  g.fillStyle = bg; g.fillRect(0, 0, w, h); if (border) { g.strokeStyle = border; g.lineWidth = 18; g.strokeRect(9, 9, w - 18, h - 18); }
  g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `900 ${size}px "Trebuchet MS", Verdana, sans-serif`;
  lines.forEach((l, i) => g.fillText(l, w / 2, h / 2 + (i - (lines.length - 1) / 2) * size * 1.05));
  const t = new T3.CanvasTexture(c); t.colorSpace = T3.SRGBColorSpace; t.anisotropy = 4; return t;
}
// ---------------------------------------------------------------- 2D overlays
function bigText(txt, x, y, t, t0, t1, size = 56, fill = '#ffcf33', rot = 0) {
  if (t < t0 || t > t1) return;
  const s = outBack(seg(t, t0, t0 + 0.25, x => x)) * (1 - seg(t, t1 - 0.15, t1));
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); ctx.font = `900 ${size}px "Trebuchet MS", Verdana, sans-serif`;
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineWidth = size * 0.2; ctx.strokeStyle = INK; ctx.lineJoin = 'round';
  ctx.shadowColor = 'rgba(20,10,40,.45)'; ctx.shadowBlur = 10; ctx.shadowOffsetY = 4; ctx.strokeText(txt, 0, 0); ctx.shadowColor = 'rgba(0,0,0,0)'; ctx.fillStyle = fill; ctx.fillText(txt, 0, 0); ctx.restore();
}
function bubble(txt, anchor, t, t0, t1, o = {}) {
  if (t < t0 || t > t1) return;
  const size = o.size || 30, s = outBack(seg(t, t0, t0 + 0.2, x => x)) * (1 - seg(t, t1 - 0.12, t1));
  ctx.save(); ctx.font = `900 ${size}px "Trebuchet MS", Verdana, sans-serif`;
  const lines = txt.split('\n'), w = Math.max(...lines.map(l => ctx.measureText(l).width)) + 34, h = lines.length * size * 1.12 + 22;
  const bx = clamp(anchor[0] + (o.dx || 0), w / 2 + 12, W - w / 2 - 12), by = anchor[1] + (o.dy ?? -110);
  ctx.translate(bx, by); ctx.scale(s, s);
  ctx.fillStyle = '#fffdf6'; ctx.strokeStyle = INK; ctx.lineWidth = 5; ctx.lineJoin = 'round';
  const tx = clamp(anchor[0] - bx, -w / 2 + 22, w / 2 - 22), ty = anchor[1] - by - 16;
  ctx.beginPath(); roundRect(-w / 2, -h / 2, w, h, 20); ctx.fill(); ctx.stroke();
  if (o.tail !== false) { ctx.beginPath(); ctx.moveTo(tx - 13, h / 2 - 3); ctx.lineTo(tx * 0.6 + (ty > 0 ? 0 : 0), Math.max(h / 2 + 22, Math.min(ty, h / 2 + 40))); ctx.lineTo(tx + 13, h / 2 - 3); ctx.fill(); ctx.stroke();
    ctx.fillRect(tx - 11, h / 2 - 8, 22, 6); }
  ctx.fillStyle = o.col || INK; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  lines.forEach((l, i) => ctx.fillText(l, 0, (i - (lines.length - 1) / 2) * size * 1.12));
  ctx.restore();
}
function burst(txt, c, t, t0, t1, col = '#ffcf33', size = 54) {
  if (t < t0 || t > t1) return;
  const k = seg(t, t0, t0 + 0.18, x => x), s = outBack(k) * (1 - seg(t, t1 - 0.12, t1));
  ctx.save(); ctx.translate(c[0], c[1]); ctx.rotate(-0.12); ctx.scale(s, s);
  ctx.fillStyle = '#fffdf6'; ctx.strokeStyle = INK; ctx.lineWidth = 5; ctx.beginPath();
  for (let i = 0; i < 24; i++) { const r = i % 2 ? 62 : 98, a = i / 24 * 2 * PI; ctx.lineTo(r * 1.35 * Math.cos(a), r * 0.8 * Math.sin(a)); }
  ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore();
  bigText(txt, c[0], c[1], t, t0, t1, size, col, -0.12);
}
function wrongX(t, t0) {
  if (t < t0 || t > t0 + 1.0) return;
  const s = outBack(seg(t, t0, t0 + 0.2, x => x)) * (1 - seg(t, t0 + 0.85, t0 + 1.0));
  ctx.save(); ctx.translate(W / 2, 250); ctx.scale(s * 0.8, s * 0.8); ctx.lineCap = 'round';
  ctx.strokeStyle = INK; ctx.lineWidth = 46; ctx.beginPath(); ctx.moveTo(-95, -95); ctx.lineTo(95, 95); ctx.moveTo(95, -95); ctx.lineTo(-95, 95); ctx.stroke();
  ctx.strokeStyle = '#ff3b3b'; ctx.lineWidth = 30; ctx.stroke(); ctx.restore();
  bigText('WRONG!', W / 2, 400, t, t0 + 0.05, t0 + 1.0, 64, '#ff5a4f');
}
function dizzy2(h, t, n = 3) { for (let i = 0; i < n; i++) { const a = t * 5 + i * 2 * PI / n; star(h[0] + 42 * Math.cos(a), h[1] - 52 + 10 * Math.sin(a), 11, '#ffcf33', a); } }
function sweat(h, t, side = 1) { const ph = (t * 1.3) % 1; ctx.save(); ctx.globalAlpha = 1 - ph; ctx.fillStyle = '#7ec8ff'; ctx.strokeStyle = INK; ctx.lineWidth = 2.5;
  const x = h[0] + side * 46, y = h[1] - 30 + ph * 40; ctx.beginPath(); ctx.moveTo(x, y - 16); ctx.quadraticCurveTo(x - 11, y + 2, x, y + 6); ctx.quadraticCurveTo(x + 11, y + 2, x, y - 16); ctx.fill(); ctx.stroke(); ctx.restore(); }
function speed(c, t, a) { ctx.save(); ctx.globalAlpha = a; ctx.strokeStyle = '#fffdf6'; ctx.lineWidth = 5; ctx.lineCap = 'round';
  for (let i = 0; i < 6; i++) { const ang = i / 6 * 2 * PI + t * 3, r1 = 70, r2 = 110 + 20 * hash(i); ctx.beginPath(); ctx.moveTo(c[0] + r1 * Math.cos(ang), c[1] + r1 * Math.sin(ang)); ctx.lineTo(c[0] + r2 * Math.cos(ang), c[1] + r2 * Math.sin(ang)); ctx.stroke(); } ctx.restore(); }
function vignette(a) { const g = ctx.createRadialGradient(W / 2, H / 2, 200, W / 2, H / 2, 620); g.addColorStop(0, 'rgba(20,10,30,0)'); g.addColorStop(1, `rgba(20,10,30,${a})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
