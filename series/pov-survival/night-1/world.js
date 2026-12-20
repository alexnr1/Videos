// ---------------------------------------------------------------- Night 1: the 3D world (three.js, low-poly horror look)
const $ = id => document.getElementById(id);
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const eo = x => 1 - Math.pow(1 - clamp(x), 3), eio = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const back = x => { x = clamp(x); const c = 2.2; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const S = Math.sin, C = Math.cos, PI = Math.PI, lerp = (a, b, k) => a + (b - a) * k;
const noise1 = (t, k) => S(t * 12.9 + k) * 0.5 + S(t * 31.7 + k * 2.1) * 0.3 + S(t * 57.3 + k * 3.7) * 0.2;
const pulse = (t, t0, a = 0.04, d = 0.22) => t < t0 - a ? 0 : t < t0 ? (t - t0 + a) / a : Math.exp(-(t - t0) / d);
const win = (t, a, b, f = 0.15) => clamp((t - a) / f) * clamp((b - t) / f);
let SEED = 1234567; const rnd = () => { SEED = (SEED * 16807) % 2147483647; return (SEED - 1) / 2147483646; };
const V = (x, y, z) => new THREE.Vector3(x, y, z);

var RULESDRAW;
const GLW = 540, GLH = 960;
const R = new THREE.WebGLRenderer({ canvas: $('gl'), antialias: false, preserveDrawingBuffer: true });
R.setPixelRatio(1); R.setSize(GLW, GLH, false); R.outputColorSpace = THREE.SRGBColorSpace; R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.45;
const SC = new THREE.Scene(); const FOG = new THREE.FogExp2(0x070b18, 0.05); SC.fog = FOG; SC.background = new THREE.Color(0x070b18);
const CAM = new THREE.PerspectiveCamera(72, GLW / GLH, 0.03, 500); SC.add(CAM);

// ---------------------------------------------------------------- canvas textures (drawn in code)
function ctex(w, h, draw, rx = 1, ry = 1) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); draw(g, w, h);
  const t = new THREE.CanvasTexture(c); t.magFilter = THREE.NearestFilter; t.minFilter = THREE.LinearMipmapLinearFilter;
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry); t.colorSpace = THREE.SRGBColorSpace; return t;
}
function planks(g, w, h, base, n = 8, vert = false) {
  const ph = (vert ? w : h) / n;
  for (let i = 0; i < n; i++) {
    const k = 0.75 + rnd() * 0.4, [r, gg, b] = base.map(v => Math.round(v * k));
    g.fillStyle = `rgb(${r},${gg},${b})`; vert ? g.fillRect(i * ph, 0, ph, h) : g.fillRect(0, i * ph, w, ph);
    g.strokeStyle = 'rgba(0,0,0,.22)'; g.lineWidth = 1;
    for (let j = 0; j < 5; j++) { g.beginPath(); const o = rnd() * ph; if (vert) { g.moveTo(i * ph + o, 0); g.bezierCurveTo(i * ph + o + 3, h * .3, i * ph + o - 3, h * .6, i * ph + o, h); } else { g.moveTo(0, i * ph + o); g.bezierCurveTo(w * .3, i * ph + o + 3, w * .6, i * ph + o - 3, w, i * ph + o); } g.stroke(); }
    g.fillStyle = 'rgba(0,0,0,.6)'; vert ? g.fillRect(i * ph, 0, 2, h) : g.fillRect(0, i * ph, w, 2);
    g.fillStyle = 'rgba(20,16,12,.9)'; for (let j = 0; j < 2; j++) { const x = vert ? i * ph + ph / 2 : (j + 0.5) * w / 2, y = vert ? (j + 0.5) * h / 2 : i * ph + ph / 2; g.fillRect(x - 1, y - 1, 2, 2); }
    if (rnd() < 0.5) { g.fillStyle = 'rgba(0,0,0,.25)'; g.beginPath(); g.ellipse(vert ? i * ph + ph / 2 : rnd() * w, vert ? rnd() * h : i * ph + ph / 2, 4, 2.5, 0, 0, 7); g.fill(); }
  }
}
function speckle(g, w, h, base, cols, n) { g.fillStyle = base; g.fillRect(0, 0, w, h); for (let i = 0; i < n; i++) { g.fillStyle = cols[Math.floor(rnd() * cols.length)]; const s = 1 + rnd() * 3; g.fillRect(rnd() * w, rnd() * h, s, s * (0.5 + rnd())); } }
const TX = {
  wall: ctex(128, 128, (g, w, h) => planks(g, w, h, [96, 70, 48], 8), 3, 1.5),
  floor: ctex(128, 128, (g, w, h) => planks(g, w, h, [80, 58, 40], 6, true), 3, 4),
  dock: ctex(128, 128, (g, w, h) => planks(g, w, h, [92, 84, 72], 6, true), 1, 6),
  ground: ctex(256, 256, (g, w, h) => speckle(g, w, h, '#1f2616', ['#2a3320', '#161c10', '#3a3424', '#2e2a1c', '#4a3e2a', '#1a2414'], 2600), 60, 60),
  path: ctex(128, 128, (g, w, h) => speckle(g, w, h, '#3a3022', ['#4a3e2c', '#2c2418', '#5a4c36', '#30281c'], 900), 1, 20),
  bark: ctex(32, 64, (g, w, h) => { g.fillStyle = '#3a2a1e'; g.fillRect(0, 0, w, h); g.fillStyle = '#24180f'; for (let i = 0; i < 9; i++) g.fillRect(rnd() * w, 0, 2, h); }, 1, 3),
  blanket: ctex(64, 64, (g, w, h) => { g.fillStyle = '#5a2424'; g.fillRect(0, 0, w, h); g.fillStyle = '#3a1616'; for (let i = 0; i < 8; i++) { g.fillRect(i * 8, 0, 3, h); g.fillRect(0, i * 8, w, 3); } }, 2, 2),
  skin: ctex(64, 128, (g, w, h) => { speckle(g, w, h, '#5e574c', ['#4a443a', '#6e665a', '#3a342c', '#544c40', '#7a7062'], 500); g.strokeStyle = 'rgba(30,24,18,.5)'; for (let i = 0; i < 10; i++) { g.lineWidth = 1 + rnd() * 2; g.beginPath(); const x = rnd() * w; g.moveTo(x, 0); g.bezierCurveTo(x + 6, h * .3, x - 6, h * .7, x + rnd() * 8, h); g.stroke(); } }, 1, 2),
  rules: ctex(256, 256, RULESDRAW = (g, w, h) => {
    planks(g, w, h, [96, 70, 48], 8);
    g.font = 'bold 21px Anton, Impact, sans-serif'; g.textAlign = 'left';
    const L = ['1. NEVER ANSWER', '   A VOICE IN THE TREES', '2. IT HUNTS BY SOUND', '3. IT WON\'T CROSS', '   THE WATER'];
    L.forEach((s, i) => { for (let k = 0; k < 3; k++) { g.fillStyle = k === 2 ? 'rgba(230,220,200,.95)' : 'rgba(0,0,0,.55)'; g.fillText(s, 18 + k * 0.8, 52 + i * 40 + k * 0.6); } });
    g.strokeStyle = 'rgba(230,220,200,.8)'; g.lineWidth = 2; g.beginPath(); g.moveTo(16, 230); g.lineTo(240, 226); g.stroke();
    g.fillStyle = 'rgba(120,20,16,.8)'; g.font = 'bold 26px Anton, Impact, sans-serif'; g.fillText('- SAM', 160, 222);
  }),
};
TX.rules.wrapS = TX.rules.wrapT = THREE.ClampToEdgeWrapping;
function redrawRules() { const c = TX.rules.image, g = c.getContext('2d'); SEED = 99; RULESDRAW(g, c.width, c.height); TX.rules.needsUpdate = true; }

// ---------------------------------------------------------------- materials + mesh helpers
const M = (color, o = {}) => new THREE.MeshLambertMaterial(Object.assign({ color, flatShading: true }, o));
const MAT = {
  wall: M(0xffffff, { map: TX.wall }), floor: M(0xffffff, { map: TX.floor }), dock: M(0xffffff, { map: TX.dock }),
  ground: M(0xffffff, { map: TX.ground }), path: M(0xffffff, { map: TX.path }), bark: M(0xffffff, { map: TX.bark }),
  pine: M(0x1c3a26), pine2: M(0x16301f), pine3: M(0x204430), wood: M(0x5a4030), dark: M(0x2a2420), metal: M(0x4c4c4a), rust: M(0x6a4a36),
  skin: M(0x9a9080, { map: TX.skin }), skin2: M(0x857c6c, { map: TX.skin }), sleeve: M(0x2a3a5a), hand: M(0xd8a080), torch: M(0x26262a), blanket: M(0xffffff, { map: TX.blanket }),
  mattress: M(0x8a8474), canoe: M(0x8a2a1e), canoeIn: M(0x5a1a12, { side: THREE.DoubleSide }), rock: M(0x6a6a70), radio: M(0x3a3a2a),
  glass: new THREE.MeshBasicMaterial({ color: 0x1a2440, transparent: true, opacity: 0.25 }),
  bulb: new THREE.MeshBasicMaterial({ color: 0xffd890, fog: false }),
  siren: new THREE.MeshBasicMaterial({ color: 0x220806 }),
  rules: M(0xffffff, { map: TX.rules }),
};
function box(w, h, d, mat, x = 0, y = 0, z = 0, par = SC) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); par.add(m); return m; }
function cyl(r1, r2, h, mat, seg = 7, par = null) { const m = new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, seg), mat); if (par) par.add(m); return m; }
function grp(par = SC, x = 0, y = 0, z = 0) { const g = new THREE.Group(); g.position.set(x, y, z); par.add(g); return g; }
function limb(par, len, r1, r2, mat, seg = 6) { const j = grp(par); const m = cyl(r1, r2, len, mat, seg, j); m.position.y = -len / 2; return j; }   // pivot at top, hangs down -y

// ---------------------------------------------------------------- lights
const HEMI = new THREE.HemisphereLight(0x4a5a90, 0x0c0c14, 0.9); SC.add(HEMI);
const MOON = new THREE.DirectionalLight(0x8a9ad8, 0.7); MOON.position.set(-200, 70, 25); SC.add(MOON);
const TORCH = new THREE.SpotLight(0xffe0b0, 40, 30, 0.42, 0.6, 1.4); CAM.add(TORCH); TORCH.position.set(0.18, -0.2, 0); CAM.add(TORCH.target); TORCH.target.position.set(0.05, -0.3, -6);
const PORCH = new THREE.PointLight(0xffb060, 30, 22, 1.4); PORCH.position.set(0.6, 2.5, -4.6); SC.add(PORCH);
const MOONWIN = new THREE.SpotLight(0x7a8ad0, 25, 12, 0.5, 0.7, 1.2); MOONWIN.position.set(-6, 4, -1); MOONWIN.target.position.set(0, 0, -0.5); SC.add(MOONWIN, MOONWIN.target);
const SHL = new THREE.PointLight(0xff2a1a, 0, 30, 1.2); SC.add(SHL);
const KEY = new THREE.SpotLight(0xffb070, 0, 40, 0.28, 0.8, 1.0); SC.add(KEY, KEY.target);
const SUN = new THREE.DirectionalLight(0xffa060, 0); SUN.position.set(-100, 8, 0); SC.add(SUN);

// ---------------------------------------------------------------- ground, path, lake, sky
const GROUND = new THREE.Mesh(new THREE.PlaneGeometry(600, 600), MAT.ground); GROUND.rotation.x = -PI / 2; SC.add(GROUND);
const PATHPTS = []; for (let x = -4; x >= -68; x -= 2) PATHPTS.push([x, 2.2 * S(x * 0.09)]);
PATHPTS.forEach(([x, z], i) => { if (!i) return; const [x0, z0] = PATHPTS[i - 1]; const m = new THREE.Mesh(new THREE.PlaneGeometry(2.6, Math.hypot(x - x0, z - z0) + 0.3), MAT.path); m.rotation.x = -PI / 2; m.rotation.z = Math.atan2(x - x0, z - z0); m.position.set((x + x0) / 2, 0.01 + i * 0.0001, (z + z0) / 2); SC.add(m); });
const pathZ = x => 2.2 * S(x * 0.09);
const LAKE0 = -70, LAKE1 = -150;
const WGEO = new THREE.PlaneGeometry(LAKE0 - LAKE1, 200, 48, 48); WGEO.rotateX(-PI / 2);
const WATER = new THREE.Mesh(WGEO, new THREE.MeshPhongMaterial({ color: 0x0c1830, specular: 0x8a9ad8, shininess: 60, flatShading: true })); WATER.position.set((LAKE0 + LAKE1) / 2, 0.06, 0); SC.add(WATER);
const WBASE = WGEO.attributes.position.array.slice();
function waves(t, a = 0.06) { const p = WGEO.attributes.position.array; for (let i = 0; i < p.length; i += 3) p[i + 1] = WBASE[i + 1] + a * (S(WBASE[i] * 0.7 + t * 1.3) + S(WBASE[i + 2] * 0.9 - t * 1.1)); WGEO.attributes.position.needsUpdate = true; WGEO.computeVertexNormals(); }
// moon + glow sprites
function glowTex(r, g, b) { return ctex(64, 64, (c, w) => { const gr = c.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, `rgba(${r},${g},${b},1)`); gr.addColorStop(0.25, `rgba(${r},${g},${b},.55)`); gr.addColorStop(1, `rgba(${r},${g},${b},0)`); c.fillStyle = gr; c.fillRect(0, 0, 64, 64); }); }
const spr = (tex, s, x, y, z, o = 1) => { const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: false, fog: false, opacity: o, blending: THREE.AdditiveBlending })); m.scale.set(s, s, 1); m.position.set(x, y, z); SC.add(m); return m; };
const MOONS = spr(ctex(64, 64, c => { c.fillStyle = '#e8ecff'; c.beginPath(); c.arc(32, 32, 26, 0, 7); c.fill(); c.fillStyle = '#c8cce0'; [[24, 26, 5], [38, 36, 4], [30, 42, 3]].forEach(([x, y, r]) => { c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); }); }), 22, -300, 80, 30, 1);
const MOONG = spr(glowTex(150, 170, 255), 110, -300, 80, 30, 0.5);
const MREF = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: glowTex(170, 190, 255), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0.55, fog: false })); MREF.rotation.x = -PI / 2; MREF.scale.set(70, 7, 1); MREF.position.set(-150, 0.12, 12); SC.add(MREF);
const PORCHG = spr(glowTex(255, 180, 90), 3, 0.6, 2.5, -4.62, 0.9);
const FLASHG = spr(glowTex(255, 245, 220), 6, LAKE1 + 18, 13, 6, 0);
const SUNS = spr(glowTex(255, 170, 90), 90, -300, 10, 0, 0);

{ const p = []; for (let i = 0; i < 700; i++) { const a = rnd() * PI * 2, e = 0.05 + rnd() * 1.4; p.push(300 * C(a) * C(e), 300 * S(e), 300 * S(a) * C(e)); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3));
  STARS = new THREE.Points(g, new THREE.PointsMaterial({ color: 0xc8d0ff, size: 1.6, sizeAttenuation: false, fog: false, transparent: true, opacity: 0.85 })); SC.add(STARS); }
{ const geo = new THREE.ConeGeometry(0.09, 0.45, 3), n = 9000, im = new THREE.InstancedMesh(geo, M(0x2a3a1c), n), d = new THREE.Object3D(); let k = 0;
  while (k < n) { const x = -120 + rnd() * 140, z = -45 + rnd() * 90; if (x < LAKE0 + 1 && x > LAKE1 - 1) continue; if (Math.abs(x) < 3.5 && Math.abs(z) < 4.6) continue;
    d.position.set(x, 0.2, z); d.rotation.set((rnd() - 0.5) * 0.5, rnd() * 6, (rnd() - 0.5) * 0.5); d.scale.setScalar(0.6 + rnd() * 1.2); d.updateMatrix(); im.setMatrixAt(k++, d.matrix); }
  SC.add(im); }
var STARS;
// ---------------------------------------------------------------- pines (instanced: trunk + 3 cones)
const TREES = [];
for (let i = 0; i < 2400 && TREES.length < 700; i++) {
  const x = -190 + rnd() * 240, z = -90 + rnd() * 180;
  if (Math.hypot(x, z) < 10) continue;                           // cabin clearing
  if (x > -70 && x < -2 && Math.abs(z - pathZ(x)) < 2.6) continue;  // path
  if (x < LAKE0 + 2 && x > LAKE1 - 2 && Math.abs(z) < 98) continue;  // lake
  if (Math.hypot(x + 64, z - 4) < 9) continue;   // clearing at the dock
  TREES.push([x, z, 0.75 + rnd() * 0.6, rnd() * 6]);
}
TREES.push([-25.5, 9.5, 1.0, 1], [-31.5, 7.8, 1.1, 2], [-34, 11, 0.9, 3], [-25, 14.5, 1.2, 4]);
for (let i = TREES.length - 5; i >= 0; i--) { const [x, z] = TREES[i]; if (Math.hypot(x + 29, z - 13) < 4.5) TREES.splice(i, 1); }   // the stand Sam's voice comes from
function forest() {
  const parts = [[cyl(0.22, 0.3, 4, MAT.bark, 6).geometry, MAT.bark, 2], [new THREE.ConeGeometry(2.4, 4.2, 7), MAT.pine, 4.2], [new THREE.ConeGeometry(1.9, 3.6, 7), MAT.pine3, 6.3], [new THREE.ConeGeometry(1.3, 3.0, 7), MAT.pine2, 8.2]];
  const d = new THREE.Object3D();
  for (const [geo, mat, y] of parts) {
    const im = new THREE.InstancedMesh(geo, mat, TREES.length);
    TREES.forEach(([x, z, s, r], i) => { d.position.set(x, y * s, z); d.rotation.set(0, r, 0); d.scale.set(s, s, s); d.updateMatrix(); im.setMatrixAt(i, d.matrix); });
    SC.add(im);
  }
}
forest();

// ---------------------------------------------------------------- the cabin (inside x -3..3, z -4..4, y 0..2.8)
const CAB = grp();
(function cabin() {
  const T = 0.18, H = 2.8;
  box(6.4, 0.1, 8.4, MAT.floor, 0, 0.05, 0, CAB);
  box(6.4, 0.12, 8.4, MAT.dark, 0, H, 0, CAB);
  // back wall (+z) and right wall (+x)
  box(6.4, H, T, MAT.wall, 0, H / 2, 4.1, CAB); box(T, H, 8.4, MAT.wall, 3.1, H / 2, 0, CAB);
  // front wall (-z) with a door (x 0.1..1.1) and a window (x -2.2..-1 , y 1.0..2.1)
  const fz = -4.1;
  box(1.9, H, T, MAT.wall, 2.15, H / 2, fz, CAB); box(0.6, H, T, MAT.wall, -0.2, H / 2, fz, CAB);
  box(1.0, 0.7, T, MAT.wall, 0.6, H - 0.35, fz, CAB);
  box(1.2, 1.0, T, MAT.wall, -1.6, 0.5, fz, CAB); box(1.2, 0.7, T, MAT.wall, -1.6, H - 0.35, fz, CAB); box(1.0, H, T, MAT.wall, -2.7, H / 2, fz, CAB);
  const rules = new THREE.Mesh(new THREE.PlaneGeometry(1.7, 1.7), MAT.rules); rules.position.set(2.15, 1.45, fz + 0.1); CAB.add(rules);
  // window frame + glass on the front window
  for (const [w, h, x, y] of [[1.3, 0.08, -1.6, 1.0], [1.3, 0.08, -1.6, 2.1], [0.08, 1.1, -2.2, 1.55], [0.08, 1.1, -1.0, 1.55]]) box(w, h, 0.1, MAT.dark, x, y, fz, CAB);
  // left wall (-x) with the escape window (z -0.4..0.8, y 0.9..2.0)
  const lx = -3.1;
  box(T, H, 3.6, MAT.wall, lx, H / 2, -2.2, CAB); box(T, H, 3.4, MAT.wall, lx, H / 2, 2.5, CAB);
  box(T, 0.9, 1.2, MAT.wall, lx, 0.45, 0.2, CAB); box(T, 0.8, 1.2, MAT.wall, lx, H - 0.4, 0.2, CAB);
  for (const [h, d, y, z] of [[0.07, 1.25, 0.9, 0.2], [0.07, 1.25, 2.0, 0.2], [1.1, 0.07, 1.45, -0.4], [1.1, 0.07, 1.45, 0.8], [0.04, 1.2, 1.45, 0.2]]) box(0.1, h, d, MAT.dark, lx, y, z, CAB);
  // outside shell + roof + porch
  box(6.8, 0.3, 9, MAT.dark, 0, 0.0, 0, CAB);
  const roof = box(4.6, 0.2, 9.4, MAT.dark, -1.6, 3.6, 0, CAB); roof.rotation.z = 0.45; const roof2 = box(4.6, 0.2, 9.4, MAT.dark, 1.6, 3.6, 0, CAB); roof2.rotation.z = -0.45;
  box(3.2, 0.15, 2.2, MAT.dock, 0.9, 0.25, -5.3, CAB); box(0.16, 2.6, 0.16, MAT.wood, 2.4, 1.4, -6.3, CAB); box(0.16, 2.6, 0.16, MAT.wood, -0.6, 1.4, -6.3, CAB);
  box(3.4, 0.16, 2.4, MAT.dark, 0.9, 2.75, -5.3, CAB);
  const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.09, 6, 4), MAT.bulb); bulb.position.set(0.6, 2.5, -4.35); CAB.add(bulb);
  // bunks
  const bunk = (x, z, rot, made = true) => { const b = grp(CAB, x, 0, z); b.rotation.y = rot;
    for (const [px, pz] of [[-0.45, -1], [0.45, -1], [-0.45, 1], [0.45, 1]]) box(0.09, 2.0, 0.09, MAT.wood, px, 1.0, pz, b);
    for (const y of [0.45, 1.5]) { box(1.0, 0.1, 2.05, MAT.wood, 0, y, 0, b); box(0.85, 0.16, 1.9, MAT.mattress, 0, y + 0.12, 0, b);
      const bl = box(0.92, 0.07, 1.2, MAT.blanket, 0.02, y + 0.23, 0.3, b); bl.rotation.y = made ? 0 : 0.25; bl.rotation.z = made ? 0 : 0.08; box(0.5, 0.1, 0.3, M(0xd8d4c8), 0, y + 0.25, -0.75, b); }
    return b; };
  bunk(2.4, 2.8, 0, false); bunk(-2.4, 2.8, 0); bunk(2.4, -1.4, 0); bunk(-2.4, -2.4, 0, false); bunk(0, 2.9, PI / 2);
  box(0.8, 0.6, 0.5, MAT.wood, 0.9, 0.3, 3.7, CAB);   // footlocker
  // door (pivot on its hinge at x=0.1)
  DOOR = grp(CAB, 0.1, 0, fz); box(1.0, 2.1, 0.08, MAT.wood, 0.5, 1.05, 0, DOOR); box(0.07, 0.07, 0.1, MAT.metal, 0.88, 1.0, 0.05, DOOR);
  box(0.4, 0.3, 0.09, M(0x0c1020), 0.5, 1.65, 0, DOOR);
})();
var DOOR;

// ---------------------------------------------------------------- dock, radio, canoe, rock
const DOCK = grp(SC, LAKE0, 0, 0);
box(14, 0.12, 2.0, MAT.dock, -6, 0.42, 0, DOCK); for (let i = 0; i < 6; i++) for (const z of [-0.9, 0.9]) box(0.18, 1.2, 0.18, MAT.wood, 0.5 - i * 2.6, 0.1, z, DOCK);
const RADIO = grp(SC, LAKE0 + 2.2, 0, -1.6); box(0.12, 1.1, 0.12, MAT.wood, 0, 0.55, 0, RADIO); box(0.42, 0.28, 0.2, MAT.radio, 0, 1.2, 0, RADIO); box(0.14, 0.14, 0.02, MAT.metal, -0.1, 1.2, 0.11, RADIO);
const RADIOL = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.05, 0.02), new THREE.MeshBasicMaterial({ color: 0x40ff60 })); RADIOL.position.set(0.1, 1.24, 0.11); RADIO.add(RADIOL); cyl(0.01, 0.01, 0.6, MAT.metal, 4, RADIO).position.set(0.15, 1.6, 0);
function canoeMesh(par) { const g = grp(par); const hull = new THREE.Mesh(new THREE.SphereGeometry(1, 12, 6, 0, PI * 2, PI / 2, PI / 2), MAT.canoeIn); hull.scale.set(0.5, 0.35, 2.4); g.add(hull);
  const rim = new THREE.Mesh(new THREE.TorusGeometry(1, 0.06, 4, 16), MAT.canoe); rim.rotation.x = PI / 2; rim.scale.set(0.5, 2.4, 1); g.add(rim); box(0.9, 0.05, 0.2, MAT.wood, 0, -0.1, 0.9, g); box(0.9, 0.05, 0.2, MAT.wood, 0, -0.1, -0.9, g); return g; }
const CANOE = canoeMesh(SC); CANOE.position.set(LAKE0 - 13.5, 0.38, 1.9); CANOE.rotation.y = PI / 2;
const ROCK = new THREE.Mesh(new THREE.IcosahedronGeometry(0.16, 0), M(0x9a9aa4)); SC.add(ROCK); ROCK.visible = false;

// ---------------------------------------------------------------- Siren Head (12 m)
function sirenHead() {
  const g = grp(); const J = { root: g, glows: [] };
  J.hip = grp(g, 0, 5.6, 0);
  const legs = [-1, 1].map(s => { const th = limb(J.hip, 2.9, 0.2, 0.15, MAT.skin); th.position.x = s * 0.32; const kn = limb(th, 2.8, 0.14, 0.09, MAT.skin2); kn.position.y = -2.9; const kb = new THREE.Mesh(new THREE.IcosahedronGeometry(0.19, 0), MAT.skin2); kn.add(kb); box(0.22, 0.12, 0.55, MAT.skin2, 0, -2.85, 0.15, kn); return [th, kn]; });
  J.legs = legs;
  J.torso = grp(J.hip, 0, 0, 0);
  const sp = cyl(0.42, 0.26, 4.6, MAT.skin, 7, J.torso); sp.position.y = 2.3;
  for (let i = 0; i < 5; i++) { const r = new THREE.Mesh(new THREE.TorusGeometry(0.4 - i * 0.015, 0.035, 4, 12, PI * 0.9), MAT.skin2); r.position.set(0, 2.2 + i * 0.36, 0); r.rotation.set(PI / 2 + 0.25, 0, PI * 0.05); J.torso.add(r); }
  const belly = cyl(0.3, 0.36, 1.4, MAT.skin2, 7, J.torso); belly.position.y = 0.9;
  for (const [x, y] of [[-0.78, 4.4], [0.78, 4.4]]) { const b = new THREE.Mesh(new THREE.IcosahedronGeometry(0.2, 0), MAT.skin2); b.position.set(x, y, 0); J.torso.add(b); }
  box(1.5, 0.3, 0.45, MAT.skin, 0, 4.4, 0, J.torso);
  J.arms = [-1, 1].map(s => { const up = limb(J.torso, 3.3, 0.13, 0.1, MAT.skin); up.position.set(s * 0.78, 4.4, 0); const fo = limb(up, 3.2, 0.1, 0.07, MAT.skin2); fo.position.y = -3.3; fo.add(new THREE.Mesh(new THREE.IcosahedronGeometry(0.15, 0), MAT.skin2));
    const hd = grp(fo, 0, -3.2, 0); box(0.22, 0.32, 0.1, MAT.skin2, 0, -0.1, 0, hd); for (let f = 0; f < 4; f++) { const fi = limb(hd, 0.7, 0.03, 0.015, MAT.skin2, 4); fi.position.set(-0.09 + f * 0.06, -0.25, 0); fi.rotation.z = (f - 1.5) * 0.08; } return [up, fo, hd]; });
  J.neck = grp(J.torso, 0, 4.5, 0); const pole = cyl(0.09, 0.11, 1.9, MAT.metal, 6, J.neck); pole.position.y = 0.95;
  const bar = box(1.5, 0.1, 0.1, MAT.rust, 0, 1.6, 0, J.neck);
  J.sirens = [-1, 1].map(s => { const sg = grp(J.neck, s * 0.75, 1.75, 0.05); sg.rotation.y = s * 0.35;
    const body = cyl(0.26, 0.26, 0.45, MAT.metal, 9, sg); body.rotation.z = PI / 2; const horn = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.24, 0.8, 10, 1, true), M(0x5a5a58, { side: THREE.DoubleSide })); horn.rotation.z = -s * PI / 2; horn.position.x = s * 0.6; sg.add(horn);
    const disc = new THREE.Mesh(new THREE.CircleGeometry(0.5, 10), MAT.siren); disc.position.x = s * 0.62; disc.rotation.y = s * PI / 2; sg.add(disc);
    const gs = new THREE.Sprite(new THREE.SpriteMaterial({ map: GLOWR, transparent: true, depthWrite: false, fog: false, blending: THREE.AdditiveBlending, opacity: 0 })); gs.position.x = s * 0.9; gs.scale.set(4, 4, 1); sg.add(gs); J.glows.push(gs); return sg; });
  // the sirens also face forward a little so you can see the glow from the front
  return J;
}
const GLOWR = glowTex(255, 60, 40), GLOWW = glowTex(255, 240, 215);
const SH = sirenHead();
function shPose(o = {}) {   // pose Siren Head: x,z,rot (facing), walk phase, bend, head turn, arm reach, glow 0..1
  const J = SH; J.root.position.set(o.x ?? 0, o.y ?? 0, o.z ?? 0); J.root.rotation.y = o.rot ?? 0; J.root.visible = o.vis ?? true;
  const ph = o.walk ?? 0, sw = o.walk != null ? 0.32 : 0;
  J.legs.forEach(([th, kn], i) => { const s = i ? 1 : -1; th.rotation.x = sw * S(ph + i * PI) + (o.crouch || 0) * -0.6; kn.rotation.x = Math.max(0, sw * 1.2 * -S(ph + i * PI + 0.6)) + (o.crouch || 0) * 1.0; th.rotation.z = s * 0.04; });
  J.hip.position.y = 5.6 - (o.crouch || 0) * 1.4 - (sw ? Math.abs(C(ph)) * 0.12 : 0);
  J.torso.rotation.x = (o.bend || 0) + (o.t != null ? S(o.t * 0.7) * 0.03 : 0);
  J.torso.rotation.z = o.t != null ? S(o.t * 0.5) * 0.03 : 0;
  J.neck.rotation.y = o.head || 0; J.neck.rotation.x = o.nod || 0; J.neck.rotation.z = o.tilt || 0;
  J.arms.forEach(([up, fo, hd], i) => { const s = i ? 1 : -1; const r = (o.reach || [0, 0])[i];
    up.rotation.z = s * (0.08 + (o.t != null ? S(o.t * 0.9 + i) * 0.03 : 0)); up.rotation.x = -r * 1.3 + (sw ? -sw * 0.5 * S(ph + i * PI) : 0); fo.rotation.x = -r * 0.5 - 0.15; hd.rotation.x = -r * 0.3; });
  const gl = o.glow || 0; MAT.siren.color.setRGB(0.13 + gl * 0.87, 0.03 + gl * 0.25 * (o.white || 0) + gl * 0.05, 0.02 + gl * 0.2 * (o.white || 0));
  J.glows.forEach(g => { g.material.opacity = gl * 0.95; g.material.map = (o.white || 0) > 0.5 ? GLOWW : GLOWR; g.scale.setScalar(2.5 + gl * 3); });
  SHL.intensity = gl * 60; J.neck.updateWorldMatrix(true, false); SHL.position.setFromMatrixPosition(J.neck.matrixWorld).add(V(0, 1.8, 0));
}

// ---------------------------------------------------------------- first-person hands
const HANDS = grp(CAM);
const RH = grp(HANDS, 0.26, -0.3, -0.42);  // right hand with the flashlight
box(0.11, 0.11, 0.42, MAT.sleeve, 0.02, -0.03, 0.22, RH); box(0.1, 0.09, 0.13, MAT.hand, 0, 0, 0, RH); box(0.03, 0.03, 0.08, MAT.hand, -0.055, 0.03, -0.03, RH);
const tch = cyl(0.026, 0.034, 0.2, MAT.torch, 8, RH); tch.rotation.x = PI / 2; tch.position.set(0, 0.06, -0.08);
const lens = new THREE.Mesh(new THREE.CircleGeometry(0.03, 8), new THREE.MeshBasicMaterial({ color: 0xfff4d0 })); lens.position.set(0, 0.06, -0.181); RH.add(lens);
const LH = grp(HANDS, -0.28, -0.34, -0.45);  // left hand (reaching, throwing, pushing)
box(0.11, 0.11, 0.42, MAT.sleeve, -0.02, -0.03, 0.22, LH); box(0.1, 0.08, 0.13, MAT.hand, 0, 0, 0, LH); for (let f = 0; f < 4; f++) box(0.022, 0.022, 0.07, MAT.hand, -0.035 + f * 0.024, 0.01, -0.09, LH);
const PADDLE = grp(HANDS, 0, -0.3, -0.5); cyl(0.022, 0.022, 1.6, MAT.wood, 6, PADDLE).rotation.z = PI / 2; const blade = box(0.42, 0.18, 0.03, MAT.wood, 0.95, 0, 0, PADDLE);
box(0.1, 0.09, 0.13, MAT.hand, -0.35, 0, 0, PADDLE); box(0.1, 0.09, 0.13, MAT.hand, 0.3, 0, 0, PADDLE); box(0.11, 0.11, 0.4, MAT.sleeve, -0.36, -0.03, 0.24, PADDLE); box(0.11, 0.11, 0.4, MAT.sleeve, 0.32, -0.03, 0.24, PADDLE);
const BOW = canoeMesh(CAM); BOW.position.set(0, -0.8, -1.6); BOW.scale.set(1.15, 1, 0.9);
const REACH = grp(SC);   // a long arm that reaches under the bed
{ const a = cyl(0.12, 0.09, 5, MAT.skin2, 6, REACH); a.rotation.x = PI / 2; a.position.z = 2.5; box(0.3, 0.08, 0.36, MAT.skin2, 0, 0, -0.1, REACH); for (let f = 0; f < 4; f++) { const fi = cyl(0.03, 0.015, 0.8, MAT.skin2, 4, REACH); fi.rotation.x = PI / 2 - 0.15; fi.position.set(-0.11 + f * 0.075, -0.03, -0.6); } }

function hands(o = {}) {   // o: torch (0/1), left [x,y,z,rx], paddle phase, bow, bob
  HANDS.visible = true; RH.visible = o.torch ?? true; LH.visible = !!o.left; PADDLE.visible = o.paddle != null; BOW.visible = !!o.bow;
  const b = o.bob || 0; RH.position.set(0.26 + b * 0.012, -0.3 + Math.abs(b) * 0.02 + (o.ry || 0), -0.42); RH.rotation.set(o.rx || 0, 0, (o.rz || 0) + b * 0.04);
  if (o.left) { LH.position.set(o.left[0], o.left[1], o.left[2]); LH.rotation.set(o.left[3] || 0, 0, o.left[4] || 0); }
  if (o.paddle != null) { const p = o.paddle; PADDLE.position.set(0.05 * S(p), -0.33 - 0.05 * S(p), -0.55); PADDLE.rotation.set(0.3 + 0.35 * S(p), 0.2 * C(p), -0.45 + 0.12 * C(p)); }
  TORCH.intensity = (o.torch ?? 1) ? (o.light ?? 40) : 0; TORCH.visible = (o.torch ?? true) || !!o.light;
}

// ---------------------------------------------------------------- camera + per-frame look
let SHK = 0;
function look(px, py, pz, lx, ly, lz, fov = 72, t = 0, roll = 0) {
  const sh = SHK; CAM.position.set(px + noise1(t * 2.1, 1) * sh * 0.012, py + noise1(t * 2.3, 2) * sh * 0.012, pz);
  CAM.up.set(S(roll), C(roll), 0); CAM.lookAt(lx, ly, lz); if (sh) CAM.rotateZ(noise1(t * 1.7, 5) * sh * 0.002);
  if (CAM.fov !== fov) { CAM.fov = fov; CAM.updateProjectionMatrix(); }
}
function mood(o) {   // fog / sky / light mood
  FOG.color.set(o.fog ?? 0x070b18); FOG.density = o.dens ?? 0.05; SC.background.set(o.sky ?? o.fog ?? 0x070b18);
  HEMI.intensity = o.hemi ?? 0.9; HEMI.color.set(o.hemiC ?? 0x4a5a90); MOON.intensity = o.moon ?? 0.7; MOONWIN.intensity = o.moonwin ?? 0;
  KEY.intensity = o.key ?? 0; if (o.keyP) { KEY.position.set(...o.keyP); KEY.target.position.set(...o.keyT); }
  PORCH.intensity = o.porch ?? 0; PORCHG.material.opacity = clamp((o.porch ?? 0) / 30); SUN.intensity = o.sun ?? 0; SUNS.material.opacity = o.sunO ?? 0;
  MOONS.material.opacity = o.moonO ?? 1; STARS.material.opacity = 0.85 * (o.moonO ?? 1); MREF.material.opacity = 0.5 * (o.moonO ?? 1) * (o.mref ?? 1); MOONG.material.opacity = (o.moonO ?? 1) * 0.5; FLASHG.material.opacity = o.flash ?? 0;
}
function glowFit() { const p = V(0, 0, 0); SH.glows.forEach(g => { g.getWorldPosition(p); const d = p.distanceTo(CAM.position); g.scale.setScalar(Math.min(g.scale.x, 0.12 + d * 0.22)); }); }
function resetWorld() {
  SHK = 0; mood({}); hands({}); shPose({ vis: false }); DOOR.rotation.y = 0; ROCK.visible = false; REACH.visible = false; CANOE.visible = true; RADIOL.visible = true; FLASHG.position.set(LAKE1 + 18, 13, 6); FLASHG.scale.set(6, 6, 1);
}
