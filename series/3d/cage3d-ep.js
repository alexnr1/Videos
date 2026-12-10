//@END const END = 31.5, FREEZE = 29.0;
// =====================================================================
//  ONE BUTTON SAVES BLUE: Red & Blue in 3D (three.js, drawn live, original)
// =====================================================================
const T3 = THREE;
const glc = document.createElement('canvas');
const R3 = new T3.WebGLRenderer({ canvas: glc, antialias: true, preserveDrawingBuffer: true });
R3.shadowMap.enabled = true; R3.shadowMap.type = T3.PCFSoftShadowMap;
R3.outputColorSpace = T3.SRGBColorSpace;
const scene = new T3.Scene();
const cam = new T3.PerspectiveCamera(48, W / H, 0.1, 300);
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
    if (key === 'face' || key === 'ikA' || key === 'ikL' || key === 'parent') o[key] = k < 0.5 ? (a ?? b) : (b ?? a);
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
  c.root.position.set(p.x, p.y || 0, p.z); c.root.rotation.set(0, p.yaw || 0, 0);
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

// ---------------------------------------------------------------- the world
const ground = new T3.Mesh(new T3.PlaneGeometry(300, 300), mat('#7fd65a')); ground.rotation.x = -PI / 2; ground.receiveShadow = true; scene.add(ground);
// soft grass patches
for (let i = 0; i < 26; i++) { const m = new T3.Mesh(new T3.CircleGeometry(0.6 + hash(i) * 1.4, 20), mat('#8fe066')); m.rotation.x = -PI / 2;
  const a = hash(i + 9) * 2 * PI, r = 4 + hash(i + 3) * 18; m.position.set(r * Math.cos(a), 0.005 + i * 0.0003, r * Math.sin(a) - 4); m.receiveShadow = true; scene.add(m); }
// hills, trees, clouds
for (const [x, z, r, c] of [[-26, -45, 16, '#6cc04a'], [-4, -55, 20, '#7ccf52'], [22, -48, 17, '#62b844'], [40, -40, 12, '#78c94f'], [-42, -32, 12, '#71c64d']]) {
  const h = new T3.Mesh(new T3.SphereGeometry(r, 32, 16), mat(c)); h.scale.y = 0.45; h.position.set(x, -1, z); scene.add(h);
}
function tree(x, z, s = 1) {
  const g = new T3.Group(); g.position.set(x, 0, z); g.scale.setScalar(s); scene.add(g);
  part(g, cyl(0.16, 1.4, 10), '#8a5a35').position.y = 0.7;
  for (const [dx, dy, r] of [[0, 1.9, 0.85], [0.45, 1.55, 0.6], [-0.45, 1.6, 0.62], [0.05, 2.45, 0.55]]) part(g, sph(r, 18), '#3fae4a', 0.03).position.set(dx, dy, 0);
}
tree(-6.5, -5, 1.3); tree(5.8, -6, 1.15); tree(-9.5, -1.5, 1); tree(8.5, -2.5, 1.05); tree(-4, -11, 1.4); tree(3.5, -12, 1.3); tree(10.5, -9, 1.2); tree(-11, -9, 1.2);
const clouds = [];
for (let i = 0; i < 7; i++) {
  const g = new T3.Group(); const x = -28 + i * 9.5 + hash(i) * 4, y = 13 + hash(i + 4) * 7, z = -45 - hash(i + 2) * 12; g.position.set(x, y, z); scene.add(g);
  for (let k = 0; k < 4; k++) { const m = new T3.Mesh(new T3.SphereGeometry(1.6 + hash(i * 7 + k) * 1.3, 18, 12), new T3.MeshBasicMaterial({ color: '#ffffff' }));
    m.position.set((k - 1.5) * 1.9, hash(i + k) * 0.9, 0); m.scale.y = 0.75; g.add(m); }
  clouds.push([g, x]);
}
// slime pool
const POOL_R = 2.05;
const pool = new T3.Group(); scene.add(pool);
part(pool, o => new T3.TorusGeometry(POOL_R + 0.08, 0.2 + o, 14, 64), '#d8c49a', 0.025).rotation.x = PI / 2;
pool.children[0].position.y = 0.16;
const slimeMat = new T3.MeshToonMaterial({ color: '#79ff3e', emissive: '#2b8c00', emissiveIntensity: 0.55, gradientMap: GRAD });
const slime = new T3.Mesh(new T3.CircleGeometry(POOL_R + 0.05, 64), slimeMat); slime.rotation.x = -PI / 2; slime.position.y = 0.2; slime.receiveShadow = true; pool.add(slime);
const slimeDark = new T3.Mesh(new T3.RingGeometry(POOL_R - 0.25, POOL_R + 0.05, 64), mat('#4fd61e', { emissive: '#1d6b00', emissiveIntensity: 0.4 })); slimeDark.rotation.x = -PI / 2; slimeDark.position.y = 0.205; pool.add(slimeDark);
const bubbles = [];
for (let i = 0; i < 9; i++) { const m = part(pool, sph(0.16, 14), '#a6ff73', 0.02, '#2d7a12', { shadow: false }); m.material = mat('#a6ff73', { emissive: '#3a9a10', emissiveIntensity: 0.5 }); bubbles.push(m); }
function updBubbles(t) {
  bubbles.forEach((m, i) => {
    const per = 1.3 + hash(i) * 0.9, ph = (t + hash(i + 5) * per) / per, n = Math.floor(ph), k = ph - n;
    const a = hash(i * 13 + n) * 2 * PI, r = 0.3 + hash(i * 7 + n) * (POOL_R - 0.6);
    m.position.set(r * Math.cos(a), 0.2, r * Math.sin(a));
    const s = k < 0.85 ? 0.3 + 0.9 * sm(k / 0.85) : 1.2 * (1 - (k - 0.85) / 0.15 * 0.6); m.scale.set(s, s * 0.75, s); m.visible = k < 0.97;
  });
}
// danger sign
function labelTex(lines, w, h, bg, fg, size, border) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d');
  g.fillStyle = bg; g.fillRect(0, 0, w, h); if (border) { g.strokeStyle = border; g.lineWidth = 18; g.strokeRect(9, 9, w - 18, h - 18); }
  g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `900 ${size}px "Trebuchet MS", Verdana, sans-serif`;
  lines.forEach((l, i) => g.fillText(l, w / 2, h / 2 + (i - (lines.length - 1) / 2) * size * 1.05));
  const t = new T3.CanvasTexture(c); t.colorSpace = T3.SRGBColorSpace; t.anisotropy = 4; return t;
}
{
  const g = new T3.Group(); g.position.set(-2.55, 0, 1.6); g.rotation.y = 0.55; scene.add(g);
  part(g, cyl(0.06, 1.3, 8), '#8a5a35').position.y = 0.65;
  const b = part(g, box(1.15, 0.7, 0.06), '#ffd23f'); b.position.y = 1.35;
  const f = new T3.Mesh(new T3.PlaneGeometry(1.15, 0.7), new T3.MeshBasicMaterial({ map: labelTex(['DANGER!', 'SLIME'], 460, 280, '#ffd23f', '#2a2433', 104, '#2a2433') }));
  f.position.z = 0.035; b.add(f);
}
// crane
const crane = new T3.Group(); crane.position.set(-3.1, 0, -0.35); scene.add(crane);
part(crane, box(1.1, 0.35, 1.1), '#6d7280').position.y = 0.175;
part(crane, box(0.36, 6.9, 0.36), '#ffc83d').position.y = 3.6;
const arm = part(crane, box(3.7, 0.34, 0.34), '#ffc83d'); arm.position.set(1.65, 6.9, 0.35);
const brace = part(crane, box(0.16, 1.9, 0.16), '#ffc83d'); brace.position.set(0.62, 6.1, 0.17); brace.rotation.set(-0.15, 0, -0.85);
for (let i = 0; i < 8; i++) { const s = part(crane, box(0.37, 0.18, 0.37), '#2a2433', 0); s.position.y = 0.6 + i * 0.85; s.rotation.y = 0; s.scale.set(1.02, 1, 1.02); }
const pulley = part(scene, cyl(0.16, 0.12, 16), '#6d7280'); pulley.rotation.x = PI / 2; pulley.position.set(0, 6.72, 0);
const rope = new T3.Mesh(new T3.CylinderGeometry(0.03, 0.03, 1, 8), mat('#8a6a48')); rope.castShadow = true; scene.add(rope);
// cage
const CAGE_R = 0.78, CAGE_H = 2.6, NB = 12, DB = 2 * PI / NB;
const cage = new T3.Group(); scene.add(cage);
const swingG = cage; // alias
part(cage, cyl(CAGE_R + 0.06, 0.1, 32), '#5f6878').position.y = 0.05;
part(cage, cyl(CAGE_R + 0.04, 0.08, 32), '#5f6878').position.y = CAGE_H;
part(cage, cone(CAGE_R + 0.04, 0.35, 32), '#5f6878').position.y = CAGE_H + 0.2;
part(cage, o => new T3.TorusGeometry(0.14, 0.035 + o, 8, 20), '#5f6878').position.y = CAGE_H + 0.46;
const GAP0 = PI / 2 - 1.5 * DB, GAP1 = PI / 2 + 1.5 * DB;
for (let i = 0; i < NB; i++) { const a = i * DB + DB / 2; if (a > GAP0 && a < GAP1) continue;
  part(cage, cyl(0.032, CAGE_H, 8), '#9aa4b8', 0.014).position.set(CAGE_R * Math.cos(a), CAGE_H / 2, CAGE_R * Math.sin(a)); }
for (const y of [0.12, 1.05]) { const ringGeo = o => { const g = new T3.TorusGeometry(CAGE_R, 0.03 + o, 6, 48, 2 * PI - 3 * DB); g.rotateZ(GAP1); g.rotateX(PI / 2); return g; };
  part(cage, ringGeo, '#9aa4b8', 0.012).position.y = y; }
// the door: 3 bars + its own ring pieces, hinged at GAP1
const door = new T3.Group(); door.position.set(CAGE_R * Math.cos(GAP1), 0, CAGE_R * Math.sin(GAP1)); cage.add(door);
for (let j = 0; j < 3; j++) { const a = GAP0 + (j + 0.5) * DB; part(door, cyl(0.032, CAGE_H, 8), '#9aa4b8', 0.014).position.set(CAGE_R * Math.cos(a) - door.position.x, CAGE_H / 2, CAGE_R * Math.sin(a) - door.position.z); }
for (const y of [0.12, 1.05]) { const g2 = o => { const g = new T3.TorusGeometry(CAGE_R, 0.03 + o, 6, 16, 3 * DB); g.rotateZ(GAP0); g.rotateX(PI / 2); return g; };
  const m = part(door, g2, '#9aa4b8', 0.012); m.position.set(-door.position.x, y, -door.position.z); }
const latch = part(door, box(0.1, 0.14, 0.06), '#ffc83d', 0.015); latch.position.set(CAGE_R * Math.cos(GAP0 + 0.1) - door.position.x, 1.05, CAGE_R * Math.sin(GAP0 + 0.1) - door.position.z + 0.03);
// podium with three buttons
const POD = V(1.45, 0, 3.45);
const podium = new T3.Group(); podium.position.copy(POD); scene.add(podium);
part(podium, box(1.45, 0.78, 0.62), '#8a4fff').position.y = 0.39;
const panel = new T3.Group(); panel.position.set(0, 0.83, 0); panel.rotation.x = -0.32; podium.add(panel);
part(panel, box(1.6, 0.12, 0.78), '#ffcf33');
const BTN = [];
const BCOL = ['#ff8a1f', '#ff4fa3', '#1fd6c8'];
for (let i = 0; i < 3; i++) {
  const g = new T3.Group(); g.position.set((i - 1) * 0.48, 0.06, 0); panel.add(g);
  part(g, cyl(0.17, 0.06, 24), '#3a3546', 0.015).position.y = 0.03;
  const dome = new T3.Group(); g.add(dome);
  const d = part(dome, o => new T3.SphereGeometry(0.135 + o, 24, 12, 0, 2 * PI, 0, PI / 2), BCOL[i], 0.018); d.position.y = 0.05; d.scale.y = 0.75;
  BTN.push({ g, dome });
  const lab = new T3.Mesh(new T3.CircleGeometry(0.17, 32), new T3.MeshBasicMaterial({ map: labelTex([String(i + 1)], 160, 160, BCOL[i], '#ffffff', 120) }));
  lab.position.set((i - 1) * 0.48, 0.48, 0.312); podium.add(lab);
  const ring = new T3.Mesh(new T3.RingGeometry(0.17, 0.2, 32), new T3.MeshBasicMaterial({ color: INK })); ring.position.copy(lab.position); ring.position.z += 0.001; podium.add(ring);
}
const btnWorld = i => { podium.updateMatrixWorld(true); const v = V(0, 0.13, 0); BTN[i].dome.localToWorld(v); return v; };
// stars on the podium front
{ const t = labelTex(['?'], 120, 120, '#8a4fff', '#ffcf33', 110); const m = new T3.Mesh(new T3.PlaneGeometry(0.28, 0.28), new T3.MeshBasicMaterial({ map: t })); m.position.set(0, 0.16, 0.312); podium.add(m); }
// boxing glove on a spring (button 1), coming out of the panel toward Red
const gloveG = new T3.Group(); scene.add(gloveG);
const springPts = []; for (let i = 0; i <= 120; i++) { const a = i / 120 * 9 * 2 * PI; springPts.push(V(0.09 * Math.cos(a), i / 120, 0.09 * Math.sin(a))); }
const spring = new T3.Mesh(new T3.TubeGeometry(new T3.CatmullRomCurve3(springPts), 240, 0.018, 6), mat('#c9d1e0')); gloveG.add(spring);
const glove = new T3.Group(); gloveG.add(glove);
part(glove, sph(0.2, 20), '#ff8a1f', 0.025).scale.set(1, 1.15, 1.05);
part(glove, sph(0.09, 12), '#ff8a1f', 0.02).position.set(0.17, -0.02, 0.04);
part(glove, cyl(0.14, 0.14, 16), '#ffffff', 0.02).position.y = -0.24;
// launch plate under Red (button 3)
const plate = new T3.Group(); plate.position.set(POD.x, 0.0, POD.z - 0.62 + 0.42); scene.add(plate);  // hinge at the plate's front edge
const plateM = part(plate, box(0.84, 0.06, 0.84), '#73c94f', 0.02); plateM.position.set(0, 0.03, -0.42);
const coil = new T3.Mesh(new T3.TubeGeometry(new T3.CatmullRomCurve3(springPts), 240, 0.03, 6), mat('#c9d1e0')); coil.scale.set(2.2, 1, 2.2); plate.add(coil); coil.visible = false;

// ---------------------------------------------------------------- characters
const red = makeStick(RED_C); addCrown(red);
const blue = makeStick(BLUE_C);

// ---------------------------------------------------------------- timeline
const DROP = [2.45, 1.6, 0.78];          // cage floor height for each step
const T_ = {
  Q: 2.55, P1: 5.95, HIT: 6.2, LAND1: 7.15, BUZ1: 7.4, DROP1: 7.95, UP: 8.7, BACK: 9.7, P2: 10.9, SPIN: 11.05, SPIN1: 13.4, BUZ2: 13.6, DROP2: 14.05,
  YELL: 14.5, TENSE: 15.9, DOOR: 18.55, JUMP: 20.55, LANDB: 21.35, TURN: 21.6, ASK: 22.35, P3: 24.05, FLY: 24.15, INCAGE: 25.15, SLAM: 25.5, HEY: 25.8, FINAL: 27.4,
};
function cageState(t) {
  let y = DROP[0];
  y = lerp(y, DROP[1], seg(t, T_.DROP1, T_.DROP1 + 0.32, outBack));
  y = lerp(y, DROP[2], seg(t, T_.DROP2, T_.DROP2 + 0.32, outBack));
  const swing = 0.07 * Math.sin(t * 2.6) * (1 - 0.5 * seg(t, 2.6, 4)) + 0.05 * Math.sin((t - T_.DROP1) * 9) * Math.exp(-Math.max(0, t - T_.DROP1) * 2) * (t > T_.DROP1 ? 1 : 0)
    + 0.05 * Math.sin((t - T_.DROP2) * 9) * Math.exp(-Math.max(0, t - T_.DROP2) * 2) * (t > T_.DROP2 ? 1 : 0)
    + 0.08 * Math.sin((t - T_.SLAM) * 8) * Math.exp(-Math.max(0, t - T_.SLAM) * 1.6) * (t > T_.SLAM ? 1 : 0);
  let spinA = 0; if (t > T_.SPIN) { const u = Math.min(t, T_.SPIN1) - T_.SPIN; spinA = u * u * 2.2 + u * 3; if (t > T_.SPIN1) { const v = Math.min(t - T_.SPIN1, 0.5); const w = (T_.SPIN1 - T_.SPIN) * 4.4 + 3; spinA += w * v - w * v * v; } }
  // finish the spin facing front again
  const total = (() => { const u = T_.SPIN1 - T_.SPIN, w = u * 4.4 + 3; return u * u * 2.2 + u * 3 + w * 0.25; })();
  const snap = Math.round(total / (2 * PI)) * 2 * PI;
  if (t > T_.SPIN1) spinA = lerp(spinA, snap, seg(t, T_.SPIN1 + 0.2, T_.SPIN1 + 0.55));
  let doorA = 0;
  doorA = lerp(0, 1.9, seg(t, T_.DOOR + 0.35, T_.DOOR + 0.9, outBack));
  doorA = lerp(doorA, 0, seg(t, T_.SLAM - 0.08, T_.SLAM, inQ));
  return { y, swing, spinA, doorA };
}
function setWorld(t) {
  const cs = cageState(t);
  cage.position.set(0, cs.y, 0); cage.rotation.set(cs.swing * 0.5, cs.spinA, cs.swing);
  door.rotation.y = -cs.doorA;
  const top = cs.y + CAGE_H + 0.58, len = 6.66 - top; rope.scale.y = len; rope.position.set(0, top + len / 2, 0);
  updBubbles(t);
  clouds.forEach(([g, x], i) => g.position.x = x + t * 0.25 * (1 + hash(i) * 0.5));
  // buttons
  const press = (i, t0, t1) => seg(t, t0, t0 + 0.06) * (1 - seg(t, t1, t1 + 0.12));
  BTN[0].dome.position.y = -0.05 * press(0, T_.P1, T_.P1 + 0.35);
  BTN[1].dome.position.y = -0.05 * press(1, T_.P2, T_.P2 + 0.35);
  BTN[2].dome.position.y = -0.05 * press(2, T_.P3, T_.P3 + 0.35);
  // glove: shoots at Red's face, then sags back
  const ext = t < T_.HIT - 0.12 ? 0 : t < T_.HIT ? sm((t - (T_.HIT - 0.12)) / 0.12) : t < T_.HIT + 0.5 ? 1 + 0.12 * Math.sin((t - T_.HIT) * 30) * Math.exp(-(t - T_.HIT) * 6) : 1 - 0.75 * seg(t, T_.HIT + 0.5, T_.HIT + 1.4);
  gloveG.visible = t > T_.HIT - 0.15 && t < T_.P2;
  const base = V(POD.x - 0.48, 0.95, POD.z - 0.12), dir = V(0, 0.62, -0.78).normalize();
  const sag = seg(t, T_.HIT + 0.5, T_.HIT + 1.4); dir.y = lerp(dir.y, 0.1, sag); dir.normalize();
  const L = 0.05 + 0.95 * ext;
  gloveG.position.copy(base); gloveG.quaternion.setFromUnitVectors(V(0, 1, 0), dir);
  spring.scale.set(1, L, 1); glove.position.set(0, L + 0.12, 0); glove.rotation.set(PI, 0, 0);
  // launch plate
  const pk = t < T_.FLY - 0.05 ? 0 : t < T_.FLY + 0.12 ? sm((t - T_.FLY + 0.05) / 0.17) : 1 - 0.6 * seg(t, T_.FLY + 0.6, T_.FLY + 1.2);
  plate.rotation.x = -1.15 * pk * 0 + 1.1 * pk; coil.visible = pk > 0.02; coil.position.set(0, 0, -0.42); coil.scale.y = 0.05 + 0.5 * pk;
  return cs;
}

// ---------------------------------------------------------------- Red
const RED0 = V(POD.x, 0, POD.z - 0.72);
function redPose(t, cs) {
  const hov = i => btnWorld(i).add(V(0, 0.16, 0));
  let p = PS({ x: RED0.x, z: RED0.z, face: 'focus', hp: 0.25 });
  if (t < T_.Q) return Object.assign(PS({ x: RED0.x, z: RED0.z, face: 'shock', hp: 0, a: [[0.2, 0.9, 0.5], [0.2, 0.9, 0.5]] }), {});
  if (t < T_.P1) {               // eenie meenie over the three buttons
    const u = (t - T_.Q - 0.3) / 0.62, i = clamp(Math.floor(u), 0, 4), k = u - Math.floor(u);
    const order = [0, 1, 2, 1, 0], a = hov(order[i]), b = hov(order[Math.min(i + 1, 4)]);
    const tgt = a.clone().lerp(b, sm(clamp(k * 1.6))); tgt.y += 0.12 * Math.sin(k * PI);
    const hand = t < T_.Q + 0.3 ? hov(0).lerp(V(RED0.x + 0.1, 1.0, RED0.z + 0.1), 1 - seg(t, T_.Q, T_.Q + 0.3)) : tgt;
    return Object.assign(p, { lean: 0.18, hp: 0.35, hy: 0.25 * Math.sin(t * 5), ikA: [null, hand], a: [[0.6, 0.15, 2.5], STAND.a[1]], face: 'focus' });
  }
  if (t < T_.HIT) {
    const k = seg(t, T_.P1 - 0.15, T_.P1);
    const hand = hov(0).lerp(btnWorld(0).add(V(0, 0.04, 0)), k);
    return Object.assign(p, { lean: 0.22, hp: 0.4, ikA: [null, hand], face: 'grin', a: [[0.1, 0.25, 0.3], STAND.a[1]] });
  }
  if (t < T_.UP) {               // BONK: up, backflip, flat on the back with the head over the slime
    const k = clamp((t - T_.HIT) / (T_.LAND1 - T_.HIT));
    const flyZ = lerp(RED0.z, RED0.z - 0.85, k), flyY = 1.6 * 4 * k * (1 - k);
    if (t < T_.LAND1) return { x: RED0.x, z: flyZ, y: flyY - 0.9 * sm(clamp((k - 0.7) / 0.3)), rx: -lerp(0, 2 * PI + PI / 2, sm(k)), ground: false,
      a: [[2.6, 0.6, 0.3], [2.6, 0.6, 0.3]], l: [[0.6, 0.15, 1.0], [0.3, 0.15, 0.6]], face: 'shock', hp: -0.3 };
    const b = Math.max(0, Math.sin((t - T_.LAND1) * 14) * Math.exp(-(t - T_.LAND1) * 7)) * 0.12;
    return { x: RED0.x, z: RED0.z - 0.85, y: -0.9 + b, rx: -PI / 2, ground: false, a: [[2.9, 0.5, 0.2], [2.9, 0.5, 0.2]], l: [[0.15, 0.12, 0.2], [0.05, 0.12, 0.1]], face: 'dizzy', hp: -0.15, hr: 0.2 * Math.sin(t * 6) };
  }
  if (t < T_.BACK) {             // sit up, stand, hop back to the podium
    const k = seg(t, T_.UP, T_.UP + 0.55), k2 = seg(t, T_.UP + 0.5, T_.BACK);
    const lying = { x: RED0.x, z: RED0.z - 0.85, y: -0.9, rx: -PI / 2, ground: false, a: [[2.9, 0.5, 0.2], [2.9, 0.5, 0.2]], l: [[0.15, 0.12, 0.2], [0.05, 0.12, 0.1]], face: 'dizzy' };
    const stand = PS({ x: RED0.x, z: RED0.z - 0.85, face: 'dizzy', a: [[0.3, 0.5, 0.4], [0.3, 0.5, 0.4]] });
    let q = mixP(lying, stand, k); q.rx = lerp(-PI / 2, 0, k); q.y = lerp(-0.9, 0, k);
    if (k >= 1) { q = walkP(Object.assign(stand, { face: 'angry' }), (t - T_.UP) * 14, 0.8 * (1 - seg(t, T_.BACK - 0.2, T_.BACK))); q.z = lerp(RED0.z - 0.85, RED0.z, k2); q.hr = 0; }
    return q;
  }
  if (t < T_.SPIN) {
    const k = seg(t, T_.P2 - 0.5, T_.P2 - 0.1), hand = V(RED0.x + 0.05, 1.05, RED0.z + 0.15).lerp(hov(1), k).lerp(btnWorld(1).add(V(0, 0.04, 0)), seg(t, T_.P2 - 0.1, T_.P2));
    return Object.assign(p, { lean: 0.2, hp: 0.3, ikA: [null, hand], face: 'squint', a: [[0.1, 0.25, 0.3], STAND.a[1]] });
  }
  if (t < T_.TENSE) {           // turns to watch the cage
    const k = seg(t, T_.SPIN + 0.2, T_.SPIN + 0.6);
    const watch = PS({ x: RED0.x, z: RED0.z, yaw: -2.6 * k, hp: -0.25, face: t < T_.BUZ2 ? 'o' : 'shock', a: [[0.2, 0.6, 0.6], [0.2, 0.6, 0.6]] });
    if (t > T_.YELL) { const k2 = seg(t, T_.YELL + 0.9, T_.TENSE); watch.yaw = lerp(-2.6, 0, k2); watch.face = 'fear'; }
    return watch;
  }
  if (t < T_.TURN) {            // slowly, slowly toward button 3
    const k = seg(t, T_.TENSE + 0.2, T_.DOOR + 1.8, x => x);
    const hand = V(RED0.x + 0.1, 1.15, RED0.z + 0.2).lerp(hov(2).add(V(0, 0.05, 0)), sm(k) * 0.92);
    hand.x += 0.015 * Math.sin(t * 40);
    return Object.assign(p, { lean: 0.15, hp: 0.15, ikA: [null, hand], face: 'fear', a: [[0.1, 0.25, 0.3], STAND.a[1]] });
  }
  if (t < T_.FLY) {             // Blue is here?! then shrug
    const k = seg(t, T_.TURN, T_.TURN + 0.3);
    const q = PS({ x: RED0.x, z: RED0.z, yaw: 0.9 * k, hp: 0, face: t < T_.ASK ? 'shock' : 'o', a: [[0.2, 0.5, 0.5], [0.2, 0.5, 0.5]] });
    if (t > T_.ASK + 0.6 && t < T_.P3 - 0.2) { const s = bump(t, T_.ASK + 0.7, T_.ASK + 1.0, T_.ASK + 1.6); q.a = [[0.4, 1.2 * s + 0.4, 1.6 * s + 0.3], [0.4, 1.2 * s + 0.4, 1.6 * s + 0.3]]; q.hr = 0.25 * s; }
    return q;
  }
  // LAUNCH: off the plate, arcing back into the open cage
  const cageFloor = V(0, 0, 0); cage.updateMatrixWorld(true);
  if (t < T_.INCAGE) {
    const k = clamp((t - T_.FLY) / (T_.INCAGE - T_.FLY));
    const end = V(0.05, cs.y + 0.1, 0.05);
    const x = lerp(RED0.x, end.x, k), z = lerp(RED0.z, end.z, k), y = lerp(0, end.y, k) + 4.2 * k * (1 - k);
    return { x, z, y, rx: -lerp(0, 2 * PI, sm(k)), yaw: 0.9 * (1 - k), ground: false, a: [[2.8, 0.7, 0.2], [2.8, 0.7, 0.2]], l: [[0.3, 0.3, 0.5], [0.1, 0.3, 0.3]], face: 'scream' };
  }
  // in the cage, gripping the bars
  const q = PS({ x: 0.0, y: 0.1, z: -0.02, parent: cage, face: t < T_.HEY ? 'shock' : 'angry', hp: -0.05 });
  const land = Math.max(0, Math.sin((t - T_.INCAGE) * 12) * Math.exp(-(t - T_.INCAGE) * 6));
  q.l = [[0.2 * land, 0.1, 0.5 * land], [0.2 * land, 0.1, 0.5 * land]];
  if (t > T_.SLAM) {
    const bars = [V(0.32, 1.72, 0.66), V(-0.32, 1.72, 0.66)].map(v => { const w = v.clone(); w.y += 0.05 * Math.sin(t * 22) * (t > T_.HEY ? 1 : 0); return cage.localToWorld(w); });
    q.ikA = bars; q.lean = 0.12;
  } else q.a = [[0.4, 1.3, 0.6], [0.4, 1.3, 0.6]];
  return q;
}
// ---------------------------------------------------------------- Blue
function bluePose(t, cs) {
  cage.updateMatrixWorld(true);
  const bars = (shake) => [V(0.32, 1.72, 0.66), V(-0.32, 1.72, 0.66)].map(v => { const w = v.clone(); w.y += shake * Math.sin(t * 26); w.x += shake * 0.5 * Math.cos(t * 21); return cage.localToWorld(w); });
  if (t < T_.SPIN) {
    let face = 'fear', shake = 0.05;
    if (t < T_.Q) face = 'scream';
    if (t > T_.DROP1 && t < T_.DROP1 + 1.3) face = 'scream';
    if (t > T_.HIT && t < T_.HIT + 0.9) face = 'o';
    const q = PS({ x: 0, y: 0.1, z: 0.02, parent: cage, face, lean: 0.1, hp: -0.05 });
    q.ikA = bars(shake); q.l = [[0, 0.1, 0.1 + 0.25 * Math.abs(Math.sin(t * 9))], [0, 0.1, 0.1 + 0.25 * Math.abs(Math.cos(t * 9))]];
    return q;
  }
  if (t < T_.DOOR) {
    const sp = t < T_.SPIN1 + 0.6;
    const q = PS({ x: 0, y: 0.1, z: 0.02, parent: cage, face: sp ? (t < T_.SPIN + 0.9 ? 'grin' : 'dizzy') : (t < T_.YELL ? 'dizzy' : 'scream'), lean: sp ? -0.05 : 0.12 });
    if (sp) { q.a = [[0.5, 1.4, 0.3], [0.5, 1.4, 0.3]]; q.hr = 0.3 * Math.sin(t * 7); q.roll = 0.15 * Math.sin(t * 5); }
    else if (t < T_.YELL) { q.ikA = bars(0.0); q.hr = 0.35 * Math.sin(t * 4); q.roll = 0.1 * Math.sin(t * 3); }
    else { q.ikA = bars(0.06); q.hp = -0.15; q.l = [[0, 0.1, 0.1 + 0.3 * Math.abs(Math.sin(t * 11))], [0, 0.1, 0.1 + 0.3 * Math.abs(Math.cos(t * 11))]]; }
    return q;
  }
  if (t < T_.JUMP) {            // leans on the door... it swings open
    const k = seg(t, T_.DOOR, T_.DOOR + 0.35), k2 = seg(t, T_.DOOR + 0.35, T_.DOOR + 0.8);
    const q = PS({ x: 0, y: 0.1, z: lerp(0.02, 0.22, k) + 0.15 * k2, parent: cage, face: t < T_.DOOR + 0.9 ? 'dizzy' : t < T_.DOOR + 1.25 ? 'o' : 'flat', lean: 0.25 * k - 0.3 * k2 });
    q.a = [[lerp(0.3, 1.2, k) + 0.6 * k2, 0.2 + 1.0 * k2, 0.2], [lerp(0.3, 1.2, k) + 0.6 * k2, 0.2 + 1.0 * k2, 0.2]];
    if (t > T_.DOOR + 1.25) { q.hy = 0.5 * bump(t, T_.DOOR + 1.3, T_.DOOR + 1.5, T_.DOOR + 1.9); q.hp = 0.1; }
    q.l = [[-0.1 * k2, 0.1, 0.2 * k2], [0.25 * k2, 0.1, 0.1]];
    return q;
  }
  const LANDP = V(RED0.x + 1.3, 0, RED0.z + 0.2);
  if (t < T_.LANDB) {           // the hero leap out
    const k = clamp((t - T_.JUMP) / (T_.LANDB - T_.JUMP));
    const st = cage.localToWorld(V(0, 0.1, 0.55));
    return { x: lerp(st.x, LANDP.x, k), z: lerp(st.z, LANDP.z, k), y: lerp(st.y, 0, k) + 2.3 * k * (1 - k), yaw: lerp(0, 0.4, k), rx: lerp(0, 2 * PI, sm(k)), ground: false,
      a: [[2.6, 0.5, 0.2], [2.6, 0.5, 0.2]], l: [[1.2, 0.1, 1.9], [1.2, 0.1, 1.9]], face: 'grin' };
  }
  const land = Math.max(0, Math.sin((t - T_.LANDB) * 10) * Math.exp(-(t - T_.LANDB) * 6));
  let q = PS({ x: LANDP.x, z: LANDP.z, yaw: -0.6 * seg(t, T_.TURN, T_.TURN + 0.4), face: 'happy', a: [[0.25, 2.75, 0.15], [0.25, 2.75, 0.15]], l: [[0.3 * land, 0.12, 0.8 * land], [0.3 * land, 0.12, 0.8 * land]] });
  if (t > T_.TURN + 0.3) { q.a = mixP({ a: q.a }, { a: STAND.a }, seg(t, T_.TURN + 0.3, T_.TURN + 0.6)).a; q.face = 'happy'; }
  if (t > T_.ASK) q.face = 'sly';
  if (t > T_.P3 - 0.6 && t < T_.FINAL) {
    const k = seg(t, T_.P3 - 0.6, T_.P3 - 0.1), k2 = seg(t, T_.P3 - 0.1, T_.P3);
    const hand = V(LANDP.x - 0.1, 1.1, LANDP.z + 0.15).lerp(btnWorld(2).add(V(0, 0.18, 0)), k).lerp(btnWorld(2).add(V(0, 0.04, 0)), k2);
    q = Object.assign(q, { yaw: -1.0, lean: 0.2, ikA: [hand, null], face: 'grin' });
    if (t > T_.P3 + 0.3) { q.ikA = null; q.a = [[0.3, 0.2, 0.3], [0.3, 0.2, 0.3]]; q.yaw = lerp(-1.0, -2.3, seg(t, T_.P3 + 0.2, T_.P3 + 0.7)); q.face = 'o'; q.lean = 0; }
    if (t > T_.SLAM) { q.face = 'laugh'; q.a = [[1.6, 0.3, 2.2], [1.6, 0.3, 2.2]]; q.hp = -0.2 + 0.08 * Math.sin(t * 18); q.roll = 0.04 * Math.sin(t * 18); }
  }
  if (t >= T_.FINAL) {          // walks back to the podium and stares at the buttons
    const k = seg(t, T_.FINAL, T_.FINAL + 0.9);
    q = PS({ x: lerp(LANDP.x, POD.x + 0.05, k), z: lerp(LANDP.z, RED0.z, k), yaw: lerp(-2.3, 0, seg(t, T_.FINAL, T_.FINAL + 0.4)), face: k < 1 ? 'laugh' : 'focus', hp: 0.35 });
    if (k < 1) q = walkP(q, t * 14, 0.8);
    else { q.a = [[0.6, 0.3, 2.3], STAND.a[1]]; q.hr = 0.15; q.lean = 0.12; q.hy = 0.3 * Math.sin((t - T_.FINAL) * 3); }
  }
  return q;
}

// ---------------------------------------------------------------- camera
const WIDE = [[1.65, 2.75, 10.6], [0.85, 2.45, 0.6], 48];
const CAMK = [
  [0.0, [-0.55, 2.3, 6.6], [0, 3.6, 0], 50],
  [1.15, [-0.4, 2.4, 7.0], [0, 3.5, 0], 50],
  [2.45, ...WIDE],
  [2.55, [1.45, 2.75, 6.9], [1.45, 1.35, 3.0], 40], [5.85, [1.45, 2.55, 6.3], [1.45, 1.3, 3.0], 40],
  [5.9, [5.4, 2.1, 7.6], [1.3, 1.35, 2.3], 42], [7.6, [5.2, 2.2, 7.8], [1.1, 1.2, 2.1], 42],
  [7.65, ...WIDE], [10.4, [1.65, 2.7, 10.2], [0.85, 2.35, 0.6], 48],
  [10.45, [1.45, 2.6, 6.4], [1.45, 1.3, 3.0], 40], [11.1, [1.45, 2.5, 6.1], [1.45, 1.3, 3.0], 40],
  [11.15, [0.3, 2.6, 7.6], [-0.15, 2.75, 0], 46], [13.55, [0.2, 2.5, 6.9], [-0.15, 2.7, 0], 46],
  [13.6, ...WIDE], [15.85, [1.65, 2.6, 9.6], [0.85, 2.2, 0.6], 48],
  [15.9, [2.5, 1.95, 7.0], [1.65, 1.55, 2.95], 40], [18.45, [2.35, 1.85, 6.2], [1.65, 1.55, 2.95], 40],
  [18.5, [0.8, 2.35, 5.9], [0, 2.05, 0], 46], [20.45, [0.7, 2.3, 5.5], [0, 2.05, 0], 46],
  [20.5, [1.9, 2.3, 9.2], [1.0, 1.6, 1.2], 48], [21.45, [2.0, 2.2, 8.4], [1.4, 1.5, 1.8], 48],
  [21.5, [2.25, 2.05, 7.9], [2.15, 1.55, 2.9], 42], [24.0, [2.2, 2.0, 7.4], [2.15, 1.55, 2.9], 42],
  [24.05, [2.2, 2.5, 9.8], [0.9, 2.0, 1.0], 48], [25.4, [2.0, 2.5, 9.4], [0.6, 1.9, 0.6], 48],
  [25.45, [0.8, 2.35, 5.9], [0, 2.05, 0], 46], [27.35, [0.7, 2.3, 5.5], [0, 2.05, 0], 46],
  [27.4, [1.65, 2.3, 9.2], [0.9, 2.0, 1.0], 48], [END, [1.65, 2.75, 10.8], [0.85, 2.45, 0.6], 48],
];
function camAt(t) {
  let i = 0; while (i < CAMK.length - 1 && CAMK[i + 1][0] <= t) i++;
  const a = CAMK[i], b = CAMK[Math.min(i + 1, CAMK.length - 1)];
  const k = b[0] - a[0] < 0.1 ? 0 : sm((t - a[0]) / (b[0] - a[0]));
  const pos = V(...a[1]).lerp(V(...b[1]), k), tg = V(...a[2]).lerp(V(...b[2]), k), fov = lerp(a[3], b[3], k);
  // shake on impacts
  let sh = 0; for (const [t0, s] of [[T_.HIT, 0.06], [T_.LAND1, 0.05], [T_.DROP1, 0.06], [T_.DROP2, 0.07], [T_.SLAM, 0.07], [T_.LANDB, 0.03]]) if (t > t0) sh += s * Math.exp(-(t - t0) * 9);
  pos.x += sh * Math.sin(t * 61); pos.y += sh * Math.cos(t * 53);
  cam.position.copy(pos); cam.fov = fov; cam.updateProjectionMatrix(); cam.lookAt(tg);
}
const scr = v => { const p = v.clone().project(cam); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H]; };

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
function discoTint(t) {
  if (t < T_.SPIN || t > T_.SPIN1 + 0.4) return;
  const a = 0.22 * seg(t, T_.SPIN, T_.SPIN + 0.3) * (1 - seg(t, T_.SPIN1, T_.SPIN1 + 0.4));
  const cols = ['255,79,163', '31,214,200', '255,207,51', '138,79,255'];
  ctx.save(); ctx.globalCompositeOperation = 'screen';
  for (let i = 0; i < 4; i++) { const ang = t * 2.2 + i * PI / 2, cx = W / 2 + 260 * Math.cos(ang), cy = 380 + 200 * Math.sin(ang * 1.3);
    const g = ctx.createRadialGradient(cx, cy, 10, cx, cy, 260); g.addColorStop(0, `rgba(${cols[i]},${a * 2})`); g.addColorStop(1, `rgba(${cols[i]},0)`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
  ctx.restore();
}

// ---------------------------------------------------------------- one frame
function frame(T) {
  const t = Math.min(T, END);
  if (glc.width !== cv.width || glc.height !== cv.height) R3.setSize(cv.width, cv.height, false);
  const cs = setWorld(t);
  cage.updateMatrixWorld(true);
  applyPose(blue, bluePose(t, cs));
  applyPose(red, redPose(t, cs));
  camAt(t);
  R3.render(scene, cam);
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(glc, 0, 0, cv.width, cv.height);
  ctx.setTransform(SC, 0, 0, SC, 0, 0);
  const hb = scr(headWorld(blue)), hr = scr(headWorld(red));
  // ---- hook
  bigText('ONE BUTTON', W / 2, 118, t, 0.05, 2.5, 66);
  bigText('SAVES BLUE!', W / 2, 192, t, 0.2, 2.5, 66, '#7ec8ff');
  bubble('HELP!!!', hb, t, 0.35, 2.3, { dx: 150, dy: 20, size: 38 });
  // ---- the question + countdown
  bigText('WHICH ONE', W / 2, 112, t, T_.Q + 0.05, T_.P1 - 0.1, 58);
  bigText('WOULD YOU PRESS?', W / 2, 178, t, T_.Q + 0.15, T_.P1 - 0.1, 46);
  ['3', '2', '1'].forEach((n, i) => bigText(n, 92, 480, t, T_.Q + 0.7 + i * 0.85, T_.Q + 0.7 + i * 0.85 + 0.8, 120, '#fffdf6'));
  // ---- button 1
  burst('BONK!', [clamp(hr[0] + 150, 170, 380), hr[1] - 20], t, T_.HIT, T_.HIT + 0.75, '#ff5a4f', 58);
  if (t > T_.LAND1 && t < T_.UP + 0.5) dizzy2(hr, t);
  wrongX(t, T_.BUZ1);
  bubble('AAAH!', hb, t, T_.DROP1 + 0.1, T_.DROP1 + 1.2, { dx: 150, dy: 10, size: 38 });
  bigText('2 LEFT...', W / 2, 150, t, T_.DROP1 + 0.6, T_.P2 - 0.2, 54);
  // ---- button 2
  bigText('DISCO MODE!', W / 2, 850, t, T_.SPIN + 0.1, T_.SPIN1, 56, '#ff7ad1');
  discoTint(t);
  bubble('WHEEEE!', hb, t, T_.SPIN + 0.25, T_.SPIN + 1.2, { dy: -120, size: 36 });
  bubble('I FEEL SICK...', hb, t, T_.SPIN + 1.4, T_.SPIN1 + 0.2, { dy: -120, size: 30 });
  wrongX(t, T_.BUZ2);
  bubble('RED!!!\nPRESS 3!!!', hb, t, T_.YELL, T_.TENSE, { dy: -140, size: 36 });
  // ---- tension
  if (t > T_.TENSE && t < T_.DOOR) { vignette(0.55 * seg(t, T_.TENSE, T_.TENSE + 0.6)); sweat(hr, t, 1); sweat(hr, t + 0.5, -1); }
  bigText('LAST ONE...', W / 2, 150, t, T_.TENSE + 0.2, T_.DOOR, 56);
  // ---- the door
  bubble('...huh?', hb, t, T_.DOOR + 0.95, T_.DOOR + 1.9, { dy: -120, size: 34 });
  bigText('IT WAS NEVER', W / 2, 790, t, T_.DOOR + 1.0, T_.JUMP + 0.9, 52);
  bigText('LOCKED?!', W / 2, 856, t, T_.DOOR + 1.15, T_.JUMP + 0.9, 64, '#ff7a5a');
  bubble('BLUE?!', hr, t, T_.TURN + 0.15, T_.ASK, { dy: -110, size: 38 });
  bubble('so... what\ndoes 3 do?', hb, t, T_.ASK + 0.05, T_.P3 - 0.5, { dy: -130, size: 32 });
  // ---- button 3
  burst('BOING!', [W / 2, 640], t, T_.FLY, T_.FLY + 0.7, '#7ec8ff', 56);
  burst('CLANG!', [W / 2, 830], t, T_.SLAM, T_.SLAM + 0.75, '#ffcf33', 58);
  bubble('...HEY!!!', hr, t, T_.HEY, T_.FINAL - 0.05, { dy: -120, size: 40 });
  // ---- loop ending
  bigText('ONE BUTTON', W / 2, 118, t, T_.FINAL + 0.1, END + 1, 66);
  bigText('SAVES RED!', W / 2, 192, t, T_.FINAL + 0.25, END + 1, 66, '#ff8a80');
  bubble('hmm...', hb, t, T_.FINAL + 1.0, END + 1, { dy: -110, size: 32 });
  bigText('WHICH ONE?', W / 2, 800, t, T_.FINAL + 1.3, END + 1, 54);
  bigText('COMMENT 1, 2 OR 3!', W / 2, 865, t, T_.FINAL + 1.5, END + 1, 38, '#fffdf6');
}

//@SOUND
Object.assign(SFX, {
  buzzer: T => { tone(T, 98, 0.75, { type: 'square', gain: 0.13, lp: 1400 }); tone(T, 104, 0.75, { type: 'sawtooth', gain: 0.1, lp: 1200 }); },
  tick: T => { tone(T, 1500, 0.06, { type: 'square', gain: 0.06, lp: 4000 }); noise(T, 0.03, { type: 'highpass', f: 3000, gain: 0.2 }); },
  bigTick: T => { tone(T, 880, 0.18, { type: 'triangle', gain: 0.22 }); tone(T, 1760, 0.12, { gain: 0.08 }); },
  bonk: T => { tone(T, 520, 0.12, { f2: 260, type: 'triangle', gain: 0.35 }); tone(T, 140, 0.25, { f2: 60, gain: 0.6 }); noise(T, 0.12, { type: 'lowpass', f: 2000, gain: 0.6 }); },
  chain: (T, dur) => { for (let k = 0; k < dur; k += 0.045) noise(T + k, 0.03, { f: 3500 + Math.random() * 2500, q: 6, gain: 0.16 }); },
  creak: T => { tone(T, 210, 0.55, { f2: 330, type: 'sawtooth', gain: 0.07, lp: 900, a: 0.05 }); tone(T + 0.12, 260, 0.4, { f2: 200, type: 'sawtooth', gain: 0.05, lp: 800 }); },
  drumroll: (T, dur) => { for (let k = 0, i = 0; k < dur; k += 0.055, i++) noise(T + k, 0.05, { f: 1600, q: 0.8, gain: 0.06 + 0.16 * (k / dur) }); },
  blop: T => { tone(T, 180 + Math.random() * 120, 0.12, { f2: 520, gain: 0.12 }); },
  gib: (T, n = 4, base = 600) => { for (let i = 0; i < n; i++) tone(T + i * 0.085, base * (0.85 + 0.35 * Math.random()), 0.07, { type: 'triangle', gain: 0.07, f2: base * (0.9 + 0.4 * Math.random()) }); },
  disco: (T0, dur) => { const b = 60 / 128; for (let k = 0, i = 0; k < dur; k += b / 2, i++) {
    if (i % 2 === 0) tone(T0 + k, 70, 0.16, { f2: 40, gain: 0.38 }); else noise(T0 + k, 0.05, { type: 'highpass', f: 6000, gain: 0.12 });
    tone(T0 + k, [110, 110, 165, 147][Math.floor(i / 2) % 4] * (i % 2 ? 2 : 1), b * 0.45, { type: 'sawtooth', gain: 0.06, lp: 1100 });
    if (i % 4 === 2) noise(T0 + k, 0.12, { f: 1800, q: 0.7, gain: 0.18 }); } },
  sproing: T => { tone(T, 150, 0.5, { f2: 900, type: 'triangle', gain: 0.3 }); for (let i = 0; i < 5; i++) tone(T + 0.15 + i * 0.07, 420 - i * 30, 0.07, { type: 'triangle', gain: 0.1 * (1 - i / 5) }); },
});
function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => fn(T0 + t, ...a);
  // bed: game-show bounce, dips for the countdown and the tension, back for the twist
  music(T0, 0, T_.Q, 1.1, 120); arp(T0, 0, END, 0.9, 120);
  music(T0, T_.P1 + 0.3, T_.SPIN, 1.0, 120); music(T0, T_.SPIN1 + 0.4, T_.TENSE, 0.9, 120); music(T0, T_.JUMP, END, 1.1, 120);
  at(0.0, SFX.whoosh, 0.35); at(0.05, SFX.boom); at(0.1, SFX.chain, 0.6); at(0.4, SFX.gib, 5, 900); at(1.3, SFX.creak); at(2.45, SFX.whoosh, 0.3);
  for (let t = 0.3; t < END; t += 0.55 + 0.35 * hash(t * 10)) at(t, SFX.blop);
  [0, 1, 2].forEach(i => at(T_.Q + 0.7 + i * 0.85, SFX.bigTick)); at(T_.Q + 0.05, SFX.ding);
  for (let k = 0; k < 4; k++) at(T_.Q + 0.35 + k * 0.62, SFX.tip, 700 + 120 * (k % 3));
  at(T_.P1, SFX.click); at(T_.HIT - 0.12, SFX.sproing); at(T_.HIT, SFX.bonk); at(T_.HIT + 0.1, SFX.whee, 0.8); at(T_.LAND1, SFX.thud); at(T_.LAND1 + 0.2, SFX.tweet); at(T_.LAND1 + 0.6, SFX.tweet);
  at(T_.BUZ1, SFX.buzzer); at(T_.DROP1 - 0.05, SFX.chain, 0.4); at(T_.DROP1 + 0.3, SFX.clang); at(T_.DROP1 + 0.15, SFX.gib, 4, 1000);
  for (let i = 0; i < 6; i++) at(T_.UP + 0.6 + i * 0.16, SFX.step); at(T_.DROP1 + 0.7, SFX.whoosh, 0.25);
  at(T_.P2, SFX.click); at(T_.SPIN, SFX.disco, T_.SPIN1 - T_.SPIN); at(T_.SPIN + 0.25, SFX.whee, 1.0); at(T_.SPIN + 1.4, SFX.hurk); at(T_.SPIN1, SFX.slideDown, 0.5);
  at(T_.BUZ2, SFX.buzzer); at(T_.DROP2 - 0.05, SFX.chain, 0.4); at(T_.DROP2 + 0.3, SFX.clang); at(T_.DROP2 + 0.5, SFX.splat);
  at(T_.YELL, SFX.gib, 6, 1100); at(T_.YELL + 0.7, SFX.gib, 5, 1200);
  at(T_.TENSE, SFX.drumroll, T_.DOOR - T_.TENSE + 0.2); at(T_.TENSE, SFX.tension, T_.DOOR - T_.TENSE);
  at(T_.DOOR + 0.35, SFX.creak); at(T_.DOOR + 0.95, SFX.gib, 2, 500); at(T_.DOOR + 1.1, SFX.sting);
  at(T_.JUMP, SFX.whee, 0.7); at(T_.LANDB, SFX.stomp); at(T_.LANDB + 0.05, SFX.fanfare);
  at(T_.TURN + 0.15, SFX.gib, 3, 800); at(T_.ASK + 0.05, SFX.gib, 5, 950);
  at(T_.P3, SFX.click); at(T_.FLY, SFX.sproing); at(T_.FLY + 0.05, SFX.whee, 0.9); at(T_.INCAGE - 0.05, SFX.thud); at(T_.SLAM, SFX.clang); at(T_.SLAM + 0.02, SFX.boom);
  at(T_.HEY, SFX.gib, 5, 700); at(T_.SLAM + 0.3, SFX.laughHigh);
  at(T_.FINAL + 0.1, SFX.ding); at(T_.FINAL + 1.0, SFX.gib, 3, 900); at(T_.FINAL + 1.3, SFX.pop); at(T_.FINAL + 1.5, SFX.pop);
}
