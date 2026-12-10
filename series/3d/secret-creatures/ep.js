//@END const END = 76.0, FREEZE = 99;
// =====================================================================
//  SECRET CREATURES OF YOUR HOUSE #1: THE SOCK GOBLIN (three.js, original)
//  A nature-documentary parody. Units: Red is scale 10 (~22 tall), 1 unit ~ 8 cm.
// =====================================================================
const RS = 10;
scene.fog = null;
cam.near = 0.3; cam.updateProjectionMatrix();
const BG = (() => { const c = document.createElement('canvas'); c.width = 4; c.height = 4; const t = new T3.CanvasTexture(c); t.colorSpace = T3.SRGBColorSpace; t._c = c; return t; })();
scene.background = BG;
function setBg(col) { if (BG._col === col) return; BG._col = col; const g = BG._c.getContext('2d'); g.fillStyle = col; g.fillRect(0, 0, 4, 4); BG.needsUpdate = true; }
scene.add(sun.target);
function texCanvas(w, h, draw, rep) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new T3.CanvasTexture(c); t.colorSpace = T3.SRGBColorSpace; t.anisotropy = 8;
  if (rep) { t.wrapS = t.wrapT = T3.RepeatWrapping; t.repeat.set(rep[0], rep[1]); } return t;
}
const toonTex = (map) => new T3.MeshToonMaterial({ map, gradientMap: GRAD });

// ---------------------------------------------------------------- the laundry room
const floorTex = texCanvas(256, 256, (g, w, h) => {
  for (let i = 0; i < 4; i++) { g.fillStyle = ['#efc48a', '#e7b97c', '#f2cb94', '#e9bd82'][i]; g.fillRect(0, i * 64, w, 64); }
  g.strokeStyle = 'rgba(140,90,40,.45)'; g.lineWidth = 3; for (let i = 0; i <= 4; i++) { g.beginPath(); g.moveTo(0, i * 64); g.lineTo(w, i * 64); g.stroke(); }
  for (let i = 0; i < 4; i++) { const x = (i * 97 + 40) % w; g.beginPath(); g.moveTo(x, i * 64); g.lineTo(x, i * 64 + 64); g.stroke(); }
}, [10, 10]);
const floor = new T3.Mesh(new T3.PlaneGeometry(240, 240), toonTex(floorTex)); floor.rotation.x = -PI / 2; floor.receiveShadow = true; scene.add(floor);
const wallTex = texCanvas(128, 128, (g, w, h) => { g.fillStyle = '#c9f2e4'; g.fillRect(0, 0, w, h); g.fillStyle = '#b6e9d8'; g.fillRect(0, 0, 32, h); g.fillRect(64, 0, 32, h);
  g.fillStyle = '#ffffff'; for (let y = 16; y < h; y += 64) for (let x = 48; x < w; x += 64) { g.beginPath(); g.arc(x, y, 4, 0, 2 * PI); g.fill(); } }, [16, 6]);
const wallM = toonTex(wallTex);
for (const [x, z, w, ry] of [[10, -27, 120, 0], [-31, 10, 120, PI / 2]]) { const m = new T3.Mesh(new T3.BoxGeometry(w, 60, 2), wallM); m.position.set(x, 30, z); m.rotation.y = ry; m.receiveShadow = true; scene.add(m);
  const sk = new T3.Mesh(new T3.BoxGeometry(w, 1.6, 0.6), mat('#ffffff')); sk.position.set(x + (ry ? 1.25 : 0), 0.8, z + (ry ? 0 : 1.25)); sk.rotation.y = ry; scene.add(sk); }
// window on the back wall: day sky or night sky
const winDay = texCanvas(256, 200, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#4fb3ff'); gr.addColorStop(1, '#cdeeff'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  g.fillStyle = '#ffffff'; for (const [x, y, r] of [[60, 60, 22], [85, 55, 26], [110, 64, 18], [190, 120, 16], [210, 114, 20]]) { g.beginPath(); g.arc(x, y, r, 0, 2 * PI); g.fill(); }
  g.fillStyle = '#7fd65a'; g.beginPath(); g.ellipse(70, 210, 140, 50, 0, 0, 2 * PI); g.fill(); });
const winNight = texCanvas(256, 200, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#1b2350'); gr.addColorStop(1, '#3b3f8a'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  g.fillStyle = '#fff6c8'; g.beginPath(); g.arc(190, 60, 24, 0, 2 * PI); g.fill(); g.fillStyle = '#2a3266'; g.beginPath(); g.arc(202, 52, 22, 0, 2 * PI); g.fill();
  g.fillStyle = '#ffffff'; for (let i = 0; i < 26; i++) { g.globalAlpha = 0.4 + 0.6 * hash(i); g.fillRect(hash(i * 3) * w, hash(i * 7) * h * 0.8, 2.5, 2.5); } g.globalAlpha = 1;
  g.fillStyle = '#26305e'; g.beginPath(); g.ellipse(70, 210, 140, 50, 0, 0, 2 * PI); g.fill(); });
const winM = new T3.MeshBasicMaterial({ map: winDay });
{ const win = new T3.Mesh(new T3.PlaneGeometry(18, 13), winM); win.position.set(14, 22, -25.9); scene.add(win);
  for (const [x, y, w, h] of [[14, 15.3, 19.5, 1.2], [14, 28.7, 19.5, 1.2], [4.6, 22, 1.2, 14.6], [23.4, 22, 1.2, 14.6], [14, 22, 0.7, 13]]) part(scene, box(w, h, 1), '#ffffff', 0.15).position.set(x, y, -25.6); }
// a shelf with a clock
{ const c = part(scene, cyl(2.4, 0.5, 24), '#ffffff', 0.15); c.rotation.x = PI / 2; c.position.set(-14, 26, -25.7);
  const hd = part(scene, box(0.25, 1.7, 0.2), INK, 0); hd.position.set(-14, 26.7, -25.3); const hd2 = part(scene, box(1.2, 0.25, 0.2), INK, 0); hd2.position.set(-13.5, 26, -25.3); }

// ---------------------------------------------------------------- washing machine (it moves at the reveal)
const WASH = new T3.Group(); WASH.position.set(0, 0, -16.25); scene.add(WASH);
{ part(WASH, box(7.5, 10.4, 7.5), '#f7f9ff', 0.14).position.y = 5.3;
  part(WASH, box(7.5, 1.7, 0.3), '#dfe6f2', 0.1).position.set(0, 9.35, 3.8);
  for (const [x, c] of [[-2.6, '#ff8fb1'], [-1.5, '#ffd23f']]) { const k = part(WASH, cyl(0.38, 0.4, 14), c, 0.06); k.rotation.x = PI / 2; k.position.set(x, 9.35, 4.0); }
  const dsp = part(WASH, box(2.2, 0.9, 0.15), '#5fd0ff', 0.06); dsp.position.set(1.6, 9.35, 4.0);
  const ring = part(WASH, o => new T3.TorusGeometry(2.35, 0.36 + o, 10, 32), '#c9d3e3', 0.08); ring.position.set(0, 4.6, 3.78);
  const glass = part(WASH, cyl(2.1, 0.2, 32), '#8fd3ff', 0); glass.rotation.x = PI / 2; glass.position.set(0, 4.6, 3.72);
  const shine = part(WASH, box(0.35, 1.6, 0.05), '#e6f6ff', 0); shine.position.set(-0.8, 5.2, 3.85); shine.rotation.z = -0.6; }
// cabinet left of the washer (the slot between them is the goblin's door)
{ part(scene, box(8.6, 14, 7.5), '#ffd59a', 0.14).position.set(-11.1, 7, -16.25);
  part(scene, box(3.9, 11.8, 0.25), '#ffe2b5', 0.06).position.set(-13.15, 6.4, -12.45); part(scene, box(3.9, 11.8, 0.25), '#ffe2b5', 0.06).position.set(-9.05, 6.4, -12.45);
  for (const x of [-11.6, -10.6]) part(scene, sph(0.35, 10), '#ffcf33', 0.05).position.set(x, 7.5, -12.2);
  for (const [x, c, h] of [[-13.5, '#5fb8ff', 3.4], [-11.2, '#ff7ad1', 2.6], [-9.2, '#7be07a', 3.0]]) { const b = part(scene, cyl(0.9, h, 16), c, 0.08); b.position.set(x, 14 + h / 2, -16.5);
    part(scene, cyl(0.45, 0.6, 12), '#ffffff', 0.05).position.set(x, 14 + h + 0.3, -16.5); } }
// darkness inside the slot (only for the opening)
const slotDark = new T3.Group(); scene.add(slotDark);
{ const back = new T3.Mesh(new T3.PlaneGeometry(3.6, 12), new T3.MeshBasicMaterial({ color: '#1d1730' })); back.position.set(-5.25, 6, -17.4); slotDark.add(back);
  const fl = new T3.Mesh(new T3.PlaneGeometry(3.0, 5), new T3.MeshBasicMaterial({ map: texCanvas(16, 64, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, 'rgba(29,23,48,1)'); gr.addColorStop(1, 'rgba(29,23,48,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); }), transparent: true, depthWrite: false }));
  fl.rotation.x = -PI / 2; fl.position.set(-5.25, 0.03, -14.9); slotDark.add(fl);
  for (const x of [-6.72, -3.78]) { const s = new T3.Mesh(new T3.PlaneGeometry(4.6, 12), new T3.MeshBasicMaterial({ map: texCanvas(64, 16, (g, w, h) => { const gr = g.createLinearGradient(0, 0, w, 0); gr.addColorStop(0, 'rgba(29,23,48,1)'); gr.addColorStop(1, 'rgba(29,23,48,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); }), transparent: true, depthWrite: false, side: T3.DoubleSide }));
    s.rotation.y = x < -5 ? PI / 2 : -PI / 2; s.position.set(x, 6, -15.0); slotDark.add(s); } }

// ---------------------------------------------------------------- socks
const SOCKT = {};
function sockTex(a, b, kind) {
  const k = a + b + kind; if (SOCKT[k]) return SOCKT[k];
  const t = texCanvas(64, 64, (g, w, h) => { g.fillStyle = a; g.fillRect(0, 0, w, h); g.fillStyle = b;
    if (kind === 'stripe') { g.fillRect(0, 8, w, 14); g.fillRect(0, 40, w, 14); }
    else if (kind === 'dots') { for (const [x, y] of [[12, 12], [44, 12], [28, 34], [12, 54], [44, 54]]) { g.beginPath(); g.arc(x, y, 6, 0, 2 * PI); g.fill(); } }
    else if (kind === 'argyle') { g.beginPath(); g.moveTo(32, 2); g.lineTo(60, 32); g.lineTo(32, 62); g.lineTo(4, 32); g.closePath(); g.fill(); g.strokeStyle = '#e9d9a8'; g.lineWidth = 2; g.beginPath(); g.moveTo(0, 0); g.lineTo(64, 64); g.moveTo(64, 0); g.lineTo(0, 64); g.stroke(); }
    else if (kind === 'heel') { g.fillRect(0, 0, w, 20); }
  }, [2, 2]);
  SOCKT[k] = t; return t;
}
function makeSock(a, b, kind, o = {}) {
  const g = new T3.Group(); const m = toonTex(sockTex(a, b, kind)); const ol = o.ol ?? 0.09;
  const leg = part(g, cyl(0.85, 3.2, 16), a, ol, INK, { mat: m }); leg.position.y = -1.7;
  const foot = part(g, cap(0.85, 1.5), a, ol, INK, { mat: m }); foot.rotation.x = PI / 2; foot.position.set(0, -3.3, 0.75);
  const toe = part(g, sph(0.88, 14), b, 0); toe.scale.set(1, 1, 0.6); toe.position.set(0, -3.3, 1.95);
  const cuff = part(g, cyl(0.92, 0.55, 16), b, ol * 0.6); cuff.position.y = -0.2;
  const hole = part(g, cyl(0.7, 0.05, 16), '#3a2f48', 0); hole.position.y = 0.06;
  g.leg = leg; scene.add(g); return g;
}
const PAL = [['#ffd23f', '#3b6fd8', 'stripe'], ['#ff7ad1', '#ffffff', 'stripe'], ['#5fd0ff', '#ffffff', 'dots'], ['#7be07a', '#2f7f3a', 'stripe'], ['#b388ff', '#ffd23f', 'dots'],
  ['#ff8a65', '#fff1cf', 'stripe'], ['#ffffff', '#e8413c', 'heel'], ['#4dd0e1', '#ff7ad1', 'stripe'], ['#ffb347', '#7a4fd8', 'dots'], ['#f06292', '#fff6a0', 'dots'], ['#9ccc65', '#ffffff', 'heel'], ['#7986cb', '#ffcf33', 'stripe']];
// the sock pile behind the washer
const MC = V(0, 0, -23.2), MR = [3.6, 4.6, 3.0];
const PILE = [];
const moundY = (x, z) => MR[1] * Math.sqrt(Math.max(0, 1 - (x / MR[0]) ** 2 - ((z - MC.z) / MR[2]) ** 2));
{ const patch = texCanvas(128, 128, (g, w, h) => { for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) { g.fillStyle = PAL[(i * 3 + j * 5) % PAL.length][(i + j) % 2]; g.fillRect(i * 16, j * 16, 16, 16); } }, [3, 3]);
  const m = new T3.Mesh(new T3.SphereGeometry(1, 28, 18), toonTex(patch)); m.scale.set(...MR); m.position.copy(MC); m.receiveShadow = true; scene.add(m); PILE.push(m);
  let n = 0;
  for (let i = 0; i < 90 && n < 44; i++) {
    const x = (hash(i * 1.7 + 3) * 2 - 1) * 3.2, z = MC.z + (hash(i * 2.3 + 9) * 2 - 1) * 2.7;
    const y = moundY(x, z); if (y < 0.6 || z < -25.6 || (z > -21.6 && x < 1.5)) continue;
    const p = PAL[n % PAL.length]; const s = makeSock(p[0], p[1], p[2], { ol: 0.06 }); n++; PILE.push(s);
    s.position.set(x, y + 0.35, z); s.rotation.set(PI / 2 + (hash(i * 5) - 0.5) * 0.8, hash(i * 3.3) * 2 * PI, (hash(i * 7.7) - 0.5) * 0.6, 'YXZ'); s.scale.setScalar(0.75);
  } }

// ---------------------------------------------------------------- laundry basket
const BSK = V(7.5, 0, -6);
{ const weave = texCanvas(64, 64, (g, w, h) => { g.fillStyle = '#e0a868'; g.fillRect(0, 0, w, h); g.strokeStyle = '#b47b3e'; g.lineWidth = 4; for (let y = 0; y <= h; y += 16) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
    for (let x = 0; x < w; x += 16) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); } }, [8, 2]);
  const b = new T3.Mesh(new T3.CylinderGeometry(3.8, 3.3, 3.8, 28, 1, true), new T3.MeshToonMaterial({ map: weave, gradientMap: GRAD, side: T3.DoubleSide })); b.position.set(BSK.x, 1.9, BSK.z); b.castShadow = true; b.receiveShadow = true; scene.add(b);
  b.add(new T3.Mesh(new T3.CylinderGeometry(3.9, 3.4, 3.9, 28, 1, true), outMat(INK)));
  const rim = part(scene, o => new T3.TorusGeometry(3.8, 0.3 + o, 8, 32), '#c98b4a', 0.08); rim.rotation.x = PI / 2; rim.position.set(BSK.x, 3.8, BSK.z);
  part(scene, cyl(3.5, 0.3, 28), '#fff1cf', 0).position.set(BSK.x, 3.0, BSK.z);
  for (const [dx, dz, c, r] of [[-1.0, 1.2, '#7986cb', 1.4], [1.2, -0.8, '#ff8a65', 1.6], [0.3, 1.8, '#fff6a0', 1.1], [1.6, 1.4, '#9ccc65', 1.0], [-1.1, -1.5, '#f06292', 1.2]]) { const s = part(scene, sph(r, 14), c, 0.07); s.scale.y = 0.45; s.position.set(BSK.x + dx, 3.25, BSK.z + dz); } }
const RIM = V(BSK.x - 3.85, 3.95, BSK.z + 0.6);

// ---------------------------------------------------------------- armchair, footstool, floor lamp
{ const C = V(31.5, 0, -6);
  part(scene, box(9, 5.2, 8.6), '#ff8a65', 0.14).position.set(C.x, 2.6, C.z);
  part(scene, box(8, 1.0, 7.2), '#ffb199', 0.1).position.set(C.x - 0.4, 5.6, C.z);
  part(scene, box(2.4, 13, 8.6), '#ff8a65', 0.14).position.set(C.x + 3.4, 6.5, C.z);
  for (const s of [-1, 1]) { part(scene, box(9, 7.4, 1.8), '#ff7a55', 0.14).position.set(C.x, 3.7, C.z + s * 5.2); const r = part(scene, cyl(0.95, 9, 16), '#ff7a55', 0.12); r.rotation.z = PI / 2; r.position.set(C.x, 7.4, C.z + s * 5.2); }
  part(scene, box(6, 3.6, 5.4), '#7a6cf0', 0.12).position.set(20.5, 1.8, -6); part(scene, box(6.3, 0.6, 5.7), '#9a8ff7', 0.1).position.set(20.5, 3.75, -6);
  part(scene, cyl(0.35, 19, 12), '#4a4458', 0.08).position.set(35, 9.5, -15); part(scene, cyl(2.2, 0.5, 20), '#4a4458', 0.08).position.set(35, 0.25, -15); }
const shadeM = mat('#ffe9a8', { emissive: '#ffd36b', emissiveIntensity: 0 });
{ const sh = part(scene, cyl(3.6, 4.4, 24, 2.2), '#ffe9a8', 0.1, INK, { mat: shadeM }); sh.position.set(35, 20, -15); }
const lampL = new T3.PointLight('#ffc46b', 0, 90, 1.2); lampL.position.set(35, 18, -13); scene.add(lampL);

// ---------------------------------------------------------------- the sock goblin
function lighten(c, k) { const v = new T3.Color(c); v.lerp(new T3.Color('#ffffff'), k); return '#' + v.getHexString(); }
const DARKM = new T3.MeshBasicMaterial({ color: '#2b2340' });
function makeGob(col, o = {}) {
  const g = { s: o.s || 1, parts: [], dark: false }; const sd = o.seed || 0;
  g.root = new T3.Group(); g.root.scale.setScalar(g.s); scene.add(g.root);
  g.body = new T3.Group(); g.root.add(g.body);
  const P = (parent, make, c, ol = 0.08) => { const m = part(parent, make, c, ol); g.parts.push([m, m.material]); return m; };
  const b = P(g.body, sph(1.75, 28), col, 0.1); b.scale.set(1, 1.04, 0.94);
  const nT = o.baby ? 10 : 24;
  for (let i = 0; i < nT; i++) {
    const th = hash(i * 3.1 + sd) * 2 * PI, cy = -0.55 + 1.45 * hash(i * 5.7 + sd + 2), cz = Math.cos(th);
    if (cz > 0.45 && cy > -0.75) continue;
    const rr = Math.sqrt(Math.max(0, 1 - cy * cy)), r = 0.42 + 0.22 * hash(i * 9.3 + sd);
    P(g.body, sph(r, 12), col, 0.08).position.set(1.62 * rr * Math.sin(th), 1.66 * cy, 1.5 * rr * cz);
  }
  for (const [x, y, z, r] of [[0, 1.72, 0.1, 0.55], [0.45, 1.6, 0.45, 0.42], [-0.4, 1.66, 0.35, 0.45]]) P(g.body, sph(r, 12), col, 0.08).position.set(x, y, z);
  const bel = P(g.body, sph(1.05, 20), lighten(col, 0.45), 0); bel.scale.set(1, 0.95, 0.5); bel.position.set(0, -0.62, 1.2);
  g.eyes = []; g.pupils = [];
  for (const s of [-1, 1]) {
    const eg = new T3.Group(); eg.position.set(s * 0.62, 0.48, 1.36); g.body.add(eg);
    const w = part(eg, sph(0.6, 20), '#ffffff', 0.07); w.scale.z = 0.72;
    const pg = new T3.Group(); eg.add(pg); part(pg, sph(0.33, 16), '#1c1630', 0).position.z = 0.3;
    part(pg, sph(0.1, 8), '#ffffff', 0).position.set(0.1, 0.13, 0.6);
    g.eyes.push(eg); g.pupils.push(pg);
  }
  g.brows = [];
  if (!o.baby) for (const s of [-1, 1]) { const bg = new T3.Group(); bg.position.set(s * 0.62, 1.22, 1.42); g.body.add(bg); const br = part(bg, cap(0.085, 0.46), INK, 0); br.rotation.z = PI / 2; g.brows.push(bg); }
  P(g.body, sph(0.2, 12), '#ff8fb1', 0.05).position.set(0, 0.0, 1.73);
  g.smile = part(g.body, o2 => new T3.TorusGeometry(0.34, 0.075 + o2, 8, 16, PI), INK, 0); g.smile.rotation.set(-0.15, 0, PI); g.smile.position.set(0, -0.3, 1.63);
  g.open = part(g.body, sph(0.34, 16), '#5a1f24', 0.05); g.open.scale.set(1, 0.75, 0.45); g.open.position.set(0, -0.48, 1.58);
  g.tooth = part(g.body, box(0.17, 0.2, 0.08), '#ffffff', 0.03); g.tooth.position.set(0.17, -0.36, 1.66);
  g.ears = [];
  for (const s of [-1, 1]) { const e = new T3.Group(); e.position.set(s * 1.28, 0.85, -0.1); g.body.add(e);
    P(e, cone(0.42, 1.9, 12), col, 0.08).position.y = 0.95; part(e, cone(0.22, 1.25, 10), '#ffb3d1', 0).position.set(0, 0.8, 0.25); e.userData.s = s; g.ears.push(e); }
  if (o.hat) { const h = new T3.Group(); h.position.set(0.1, 1.5, -0.05); h.rotation.z = -0.32; g.body.add(h);
    const ht = toonTex(sockTex(o.hat[0], o.hat[1], 'stripe'));
    part(h, o2 => new T3.CylinderGeometry(0.3 + o2, 1.32 + o2, 2.1 + 2 * o2, 18), o.hat[0], 0.08, INK, { mat: ht }).position.y = 1.0;
    part(h, cyl(1.4, 0.5, 18), o.hat[1], 0.07).position.y = 0.05;
    const tip = new T3.Group(); tip.position.y = 2.0; tip.rotation.z = -0.9; h.add(tip);
    part(tip, o2 => new T3.CylinderGeometry(0.12 + o2, 0.32 + o2, 1.1, 12), o.hat[0], 0.06, INK, { mat: ht }).position.y = 0.5;
    part(tip, sph(0.42, 12), o.hat[1], 0.06).position.y = 1.15; g.hat = h; }
  const limb = (parent, x, y, z, a, b, r) => {
    const up = new T3.Group(); up.position.set(x, y, z); up.rotation.order = 'ZYX'; parent.add(up);
    P(up, cap(r, a * 0.8), col, 0.07).position.y = -a / 2;
    const lo = new T3.Group(); lo.position.y = -a; up.add(lo);
    P(lo, cap(r * 0.95, b * 0.8), col, 0.07).position.y = -b / 2;
    P(lo, sph(0.3, 12), lighten(col, 0.2), 0.07).position.y = -b;
    return { up, lo, a, b };
  };
  g.arms = [limb(g.body, 1.5, -0.25, 0.25, 1.15, 1.15, 0.17), limb(g.body, -1.5, -0.25, 0.25, 1.15, 1.15, 0.17)];
  g.legs = [];
  for (const s of [1, -1]) { const lg = new T3.Group(); lg.position.set(s * 0.72, 1.0, 0); g.root.add(lg);
    P(lg, cap(0.24, 0.42), col, 0.07).position.y = -0.33; const f = P(lg, sph(0.46, 14), lighten(col, 0.15), 0.07); f.scale.set(0.9, 0.5, 1.45); f.position.set(0, -0.78, 0.28); g.legs.push(lg); }
  return g;
}
const GOB_C = '#b9a7ef';
const gob = makeGob(GOB_C, { hat: ['#2ec4b6', '#ffd23f'], seed: 1 });
const babies = [makeGob('#ffb3d1', { baby: true, s: 0.42, seed: 3 }), makeGob('#9be7c4', { baby: true, s: 0.42, seed: 5 }), makeGob('#ffe08a', { baby: true, s: 0.42, seed: 7 }), makeGob('#a9d4ff', { baby: true, s: 0.42, seed: 9 })];
const GPOSE = { a: [[0.15, 0.35, 0.3], [0.15, 0.35, 0.3]] };
function applyGob(g, p) {
  g.root.visible = !p.hide; if (p.hide) return;
  g.root.position.set(p.x, p.y || 0, p.z); g.root.rotation.set(0, p.yaw || 0, 0);
  let bob = p.bob || 0, legA = [0, 0], sw = [0, 0];
  if (p.walk != null) { const s = Math.sin(p.walk), amp = p.amp ?? 1; bob += 0.24 * Math.abs(Math.cos(p.walk)) * amp; legA = [0.8 * s * amp, -0.8 * s * amp]; sw = [-0.7 * s * amp, 0.7 * s * amp]; }
  g.body.position.y = 2.36 + bob; g.body.rotation.set(p.lean || 0, p.turn || 0, p.roll || 0, 'YXZ');
  const sq = p.sq || 0; g.body.scale.set(1 + sq * 0.5, 1 - sq, 1 + sq * 0.5);
  for (let i = 0; i < 2; i++) { g.legs[i].rotation.set(-(legA[i] + (p.lf ? p.lf[i] : 0)), 0, (i ? -1 : 1) * (p.lo || 0)); g.legs[i].visible = !p.noLegs; }
  const A = p.a || GPOSE.a;
  for (let i = 0; i < 2; i++) { const s = i ? -1 : 1, [f, o, e] = A[i]; g.arms[i].up.rotation.set(-(f + sw[i]), 0, s * o); g.arms[i].lo.rotation.x = -e; g.arms[i].up.visible = !p.noArms; }
  if (p.ikA) { g.root.updateMatrixWorld(true); for (let i = 0; i < 2; i++) if (p.ikA[i]) { const arm = g.arms[i], tg = p.ikA[i].clone(); arm.up.parent.worldToLocal(tg); tg.sub(arm.up.position); solveLimb(arm, tg, false); } }
  const ey = { open: 1, closed: 0.1, narrow: 0.48, wide: 1.22 };
  for (let i = 0; i < 2; i++) { let k = ey[p.eyes || 'open']; if (p.wink && i === 1) k = 0.1; const w = p.eyes === 'wide' ? 1.15 : 1; g.eyes[i].scale.set(w, k, w);
    const lk = p.look || [0, 0]; g.pupils[i].position.set(lk[0] * 0.17, lk[1] * 0.14, 0); }
  for (let i = 0; i < g.brows.length; i++) { const s = i ? 1 : -1, b = p.brow || 0; g.brows[i].rotation.z = s * b * 0.5; g.brows[i].position.y = 1.22 - 0.06 * Math.abs(b) + (p.eyes === 'wide' ? 0.15 : 0); }
  const m = p.mouth || 'smile';
  g.smile.visible = m === 'smile' || m === 'grin' || m === 'flat'; g.smile.scale.set(1, m === 'flat' ? 0.25 : 1, 1); g.tooth.visible = m === 'grin';
  g.open.visible = m === 'open' || m === 'o'; g.open.scale.set(m === 'o' ? 0.6 : 1, m === 'o' ? 0.6 : 0.75, 0.45);
  for (const e of g.ears) e.rotation.set(0, 0, -e.userData.s * (0.95 + 0.85 * (p.ears || 0)));
  const dk = !!p.dark; if (dk !== g.dark) { g.dark = dk; for (const [mm, mt] of g.parts) mm.material = dk ? DARKM : mt; if (g.hat) g.hat.visible = !dk; }
}
const gobHand = (g, i) => { g.root.updateMatrixWorld(true); return g.arms[i].lo.localToWorld(V(0, -g.arms[i].b, 0)); };
const gobHead = g => { const v = V(0, 1.2, 0); g.root.updateMatrixWorld(true); return g.body.localToWorld(v); };
const gL = (g, x, y, z) => { g.root.updateMatrixWorld(true); return g.root.localToWorld(V(x, y, z)); };

// ---------------------------------------------------------------- Red (a normal-sized human here) and his socks
const red = makeStick(RED_C); addCrown(red);
const RSOCK = [];
for (let i = 0; i < 2; i++) { const lo = red.legs[i].lo, m = toonTex(sockTex('#ffffff', '#e8413c', 'stripe')); const g = new T3.Group(); lo.add(g);
  const sh = part(g, cyl(0.098, 0.2, 14), '#ffffff', 0.012, INK, { mat: m }); sh.position.y = -0.35;
  const ft = part(g, cap(0.098, 0.13), '#ffffff', 0.012, INK, { mat: m }); ft.rotation.x = PI / 2; ft.position.set(0, -0.46, 0.07);
  part(g, cyl(0.104, 0.05, 14), '#e8413c', 0.008).position.y = -0.25; g.foot = ft; RSOCK.push(g); }
const handW = (c, i) => { c.root.updateMatrixWorld(true); return c.arms[i].lo.localToWorld(V(0, -c.arms[i].b, 0)); };
const footW = (c, i) => { c.root.updateMatrixWorld(true); return c.legs[i].lo.localToWorld(V(0, -0.47, 0.16)); };

// ---------------------------------------------------------------- loose socks with a story
const sockH = makeSock('#ff7ad1', '#ffffff', 'stripe');       // the hook sock
const sockA = makeSock('#ffd23f', '#3b6fd8', 'stripe');       // the pair: A is stolen
const sockB = makeSock('#ffd23f', '#3b6fd8', 'stripe');       //            B is left behind
const sockR = makeSock('#ffffff', '#e8413c', 'stripe');       // Red's right sock, after the snap
const sockL = makeSock('#ffffff', '#e8413c', 'stripe');       // Red's left sock, the gift
const sockN = makeSock('#8d6e63', '#ffcc80', 'argyle');       // the narrator's
const bagCols = [['#5fd0ff', '#ffffff', 'dots'], ['#ff8a65', '#fff1cf', 'stripe'], ['#b388ff', '#ffd23f', 'dots']];
const bags = bagCols.map(c => makeSock(c[0], c[1], c[2]));
// stretchy sock tube (the big pull)
const stretchM = toonTex(sockTex('#ffffff', '#e8413c', 'stripe').clone()); stretchM.map.wrapS = stretchM.map.wrapT = T3.RepeatWrapping;
const stretchG = new T3.CylinderGeometry(0.62, 0.95, 1, 16, 1, true); stretchG.translate(0, 0.5, 0);
const stretch = new T3.Mesh(stretchG, stretchM); stretch.castShadow = true; scene.add(stretch);
{ const sg = new T3.CylinderGeometry(0.7, 1.05, 1, 16, 1, true); sg.translate(0, 0.5, 0); stretch.add(new T3.Mesh(sg, outMat(INK))); }
function setTube(m, A, B) { const d = B.clone().sub(A), L = d.length(); m.position.copy(A); m.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize()); m.scale.set(1, L, 1); m.material.map.repeat.set(2, L / 1.6); }
function placeSock(s, P, rx = 0, ry = 0, rz = 0, sc0 = 1, vis = true) { s.visible = vis; if (!vis) return; s.position.copy(P); s.rotation.set(rx, ry, rz, 'YXZ'); s.scale.setScalar(sc0 * 0.8); }

// ---------------------------------------------------------------- motion helpers
const yawTo = (dx, dz) => Math.atan2(dx, dz);
function path(t, keys) {
  if (t <= keys[0][0]) return { x: keys[0][1], y: keys[0][2], z: keys[0][3], moving: false, yaw: null };
  for (let i = 0; i < keys.length - 1; i++) { const a = keys[i], b = keys[i + 1];
    if (t <= b[0]) { const k = (t - a[0]) / (b[0] - a[0]); return { x: lerp(a[1], b[1], k), y: lerp(a[2], b[2], k), z: lerp(a[3], b[3], k), moving: true, yaw: yawTo(b[1] - a[1], b[3] - a[3]) }; } }
  const e = keys[keys.length - 1]; return { x: e[1], y: e[2], z: e[3], moving: false, yaw: null };
}
const RUN = (base, t, f = 16, amp = 1) => { const q = walkP(base, t * f, amp); q.lean = (q.lean || 0) + 0.18 * amp; q.a = q.a.map(a => [a[0] * 1.4, a[1], a[2] + 0.5]); return q; };

// ---------------------------------------------------------------- timeline (matches the narration placement in clips.py)
const T_ = { YANK: 0.75, OUT: 6.7, SHY: 8.34, FLUFF: 9.8, HUNGRY: 12.0, SNEAK: 13.0, BASK: 16.0, LIFT: 16.6, INSP: 17.5, PLACE: 19.7, ONE: 20.4, BACKG: 21.1,
  REDIN: 21.3, PICK: 23.0, LOOK: 23.6, SNICK: 25.5, SHRUG: 26.3, NEST: 27.7, CLIMBN: 28.5, DROP: 30.4, LIE: 30.9, COUNT: 32.4, PAIRS: 35.6, NIGHT: 37.3, BOLD: 38.7, POV: 41.0, SNEAK2: 43.8,
  STOOL: 47.3, GRAB: 47.7, PULL: 48.4, HOPB: 49.35, SNAP: 50.15, WAKE: 50.4, CHASE: 51.0, DIVE: 52.3, OHD: 52.9, TOFRONT: 53.0, DRAG: 54.0, DRAG1: 55.6, AROUND: 55.6, SEE: 56.7,
  PROTECT: 56.6, POP1: 58.9, POP2: 59.45, POP3: 60.0, AWW: 61.0, KNEEL: 62.5, TUG: 63.2, GIVE: 63.9, TUCK: 65.2, HUG: 65.6, TURN: 69.0, YOINK: 70.65, SHOW: 70.9, RUNOFF: 72.4, CARD: 72.9 };
const SLOT = V(-5.25, 0, -15.4), OUTP = V(-5.25, 0, -9.4), GB = V(1.75, 0, -6.0), PEEK = V(5.4, 0, -14.6), BEHIND = V(5.4, 0, -22.4), TOP = V(-0.2, 0, -22.7);
const WASH_Z0 = -16.25, WASH_Z1 = -9.0;
const washZ = t => lerp(WASH_Z0, WASH_Z1, seg(t, T_.DRAG, T_.DRAG1, x => x));
const SEAT_Y = 5.6 + 0.78 - RS;
const SITR = o => Object.assign(PS({ x: 29.4, y: SEAT_Y, z: -6, yaw: -PI / 2, ground: false, lean: -0.28, hp: 0.3, hr: 0.25, face: 'sleep',
  a: [[0.25, 0.45, 0.9], [0.25, 0.45, 0.9]], l: [[1.43, 0.07, 0.04], [1.43, 0.07, 0.04]] }), o);
const KNEELP = o => Object.assign(PS({ lean: 0.32, l: [[1.3, 0.16, 2.35], [0.3, 0.12, 1.95]], a: [[0.4, 0.3, 0.6], [0.4, 0.3, 0.6]] }), o);
const NEST_YAW = -PI / 2;
const RK = V(8.6, 0, -22.6), RST = V(8.4, 0, -22.4);   // where Red kneels / stands
const B4 = V(2.5, 0, -21.5);   // the sockless baby
const BAGP = [V(-2.0, 0, -21.0), V(0.4, 0, -20.7), V(-0.9, 0, -22.9)];
const kneeW = (c, i) => { c.root.updateMatrixWorld(true); return c.legs[i].lo.localToWorld(V(0, 0, 0)); };

function redPose(t) {
  if (t < T_.REDIN || (t > T_.SHRUG + 1.4 && t < T_.NIGHT)) return PS({ x: 60, z: 0, hidden: true });
  if (t < T_.NIGHT) {     // the day: a confused human
    const base = { x: 4.9, z: 0.9, yaw: yawTo(RIM.x - 4.9, RIM.z - 0.9) };
    if (t < T_.PICK) { const p = path(t, [[T_.REDIN, 40, 0, 1.5], [T_.PICK, base.x, 0, base.z]]); return walkP(PS({ x: p.x, z: p.z, yaw: p.yaw ?? base.yaw, face: 'happy', s: RS }), t * 10); }
    const q = PS(Object.assign({}, base, { face: 'happy', s: RS }));
    if (t < T_.LOOK) { const k = bump(t, T_.PICK, T_.PICK + 0.3, T_.LOOK); q.lean = 0.95 * k; q.hp = 0.3 * k; if (k > 0.05) q.ikA = [RIM.clone().add(V(0.3, 0.6, 0)), null]; q.face = 'o'; return q; }
    q.face = 'confused'; q.yaw = base.yaw + 2.2;
    if (t < T_.SHRUG) { q.a = [[1.75, 0.25, 0.35], [0.2, 0.25, 0.4]]; q.hy = 0.55 * Math.sin((t - T_.LOOK) * 3.2); q.hp = -0.1; return q; }
    const k = seg(t, T_.SHRUG, T_.SHRUG + 0.3); q.a = [[lerp(1.75, 0.35, k), lerp(0.25, 1.0, k), lerp(0.35, 1.7, k)], [0.35, lerp(0.25, 1.0, k), lerp(0.4, 1.7, k)]]; q.hr = 0.25 * k; return q;
  }
  // the night
  if (t < T_.WAKE) { const q = SITR({ s: RS }); q.lean += 0.025 * Math.sin(t * 2.4);
    if (t > T_.PULL && t < T_.SNAP) { q.face = 'squint'; q.l = [[1.43 + 0.05 * Math.sin(t * 22), 0.07, 0.04], [1.43, 0.07, 0.04]]; }
    return q; }
  if (t < T_.CHASE) { const k = seg(t, T_.WAKE + 0.15, T_.CHASE); const q = mixP(SITR({ s: RS, face: 'shock', hp: 0, hr: 0, lean: 0 }), PS({ x: 27, z: -5, yaw: -PI / 2, face: 'shock', s: RS, a: [[0.4, 1.3, 0.4], [0.4, 1.3, 0.4]] }), k);
    q.face = t < T_.WAKE + 0.35 ? 'shock' : 'angry'; q.s = RS; return q; }
  if (t < T_.OHD) { const p = path(t, [[T_.CHASE, 27, 0, -5], [T_.CHASE + 0.8, 15, 0, -12.5], [T_.DIVE + 0.3, 6.8, 0, -11.6]]);
    if (p.moving) return RUN(PS({ x: p.x, z: p.z, yaw: p.yaw, face: 'angry', s: RS }), t, 15); return PS({ x: p.x, z: p.z, yaw: yawTo(-4.6, -10), lean: 0.3, face: 'angry', s: RS }); }
  const wz = washZ(t), wf = wz + 3.75;
  if (t < T_.DRAG) {
    if (t < T_.TOFRONT + 0.25) return PS({ x: 6.8, z: -11.6, yaw: yawTo(-4.6, -10), lean: 0.3, face: 'angry', s: RS });
    const p = path(t, [[T_.TOFRONT + 0.25, 6.8, 0, -11.6], [T_.DRAG - 0.2, 0, 0, wf + 2.3]]);
    const q = PS({ x: p.x, z: p.z, yaw: p.moving ? p.yaw : PI, face: 'angry', s: RS }); if (p.moving) return walkP(q, t * 12);
    q.lean = 0.45; q.ikA = [V(2.4, 10.5, wf + 0.1), V(-2.4, 10.5, wf + 0.1)]; return q; }
  if (t < T_.DRAG1) { const q = walkP(PS({ x: 0, z: wf + 2.3, yaw: PI, face: 'strain', s: RS }), t * 9, 0.6); q.lean = -0.25; q.ikA = [V(2.4, 10.5, wf + 0.1), V(-2.4, 10.5, wf + 0.1)]; return q; }
  if (t < T_.SEE) { const p = path(t, [[T_.DRAG1 + 0.05, 0, 0, wf + 2.3], [T_.DRAG1 + 0.35, 7.8, 0, wf + 1.0], [T_.SEE - 0.05, RST.x, 0, RST.z]]);
    return RUN(PS({ x: p.x, z: p.z, yaw: p.yaw ?? NEST_YAW, face: 'flat', s: RS }), t, 14, 0.8); }
  const at = { x: RST.x, z: RST.z, yaw: NEST_YAW, s: RS };
  if (t < T_.AWW) { const q = PS(Object.assign({}, at, { face: 'shock', a: [[0.6, 1.25, 0.5], [0.6, 1.25, 0.5]], hp: 0.25 })); if (t > T_.POP1 - 0.1) { q.face = 'o'; q.a = [[0.3, 0.45, 0.4], [0.3, 0.45, 0.4]]; } return q; }
  if (t < T_.KNEEL) return PS(Object.assign({}, at, { face: 'aww', a: [[0.55, 0.12, 1.7], [0.55, 0.12, 1.7]], hp: 0.25, hr: 0.18 * Math.sin((t - T_.AWW) * 2.2) }));
  const kn = PS({ x: lerp(RST.x, RK.x, seg(t, T_.KNEEL, T_.KNEEL + 0.5)), z: RK.z, yaw: NEST_YAW, lean: 0.35, l: [[1.25, 0.15, 2.3], [1.25, 0.15, 2.3]], a: [[0.4, 0.3, 0.6], [0.4, 0.3, 0.6]], s: RS });
  const q = mixP(PS(Object.assign({}, at, { a: [[0.95, 0.15, 2.0], [0.95, 0.15, 2.0]] })), kn, seg(t, T_.KNEEL, T_.KNEEL + 0.6)); q.s = RS; q.face = 'happy'; q.yaw = NEST_YAW; q.hp = 0.25;
  if (t > T_.TUG - 0.3 && t < T_.GIVE) { q.face = 'strain'; q.lean = 0.6; const f = footW(red, 1); q.ikA = [f.add(V(0.5, 0.8, 0)), null]; return q; }
  if (t >= T_.GIVE && t < T_.TUCK + 0.3) { const k = seg(t, T_.GIVE, T_.TUCK - 0.2); q.face = 'happy'; q.lean = 0.75;
    const hi = B4.clone().add(V(1.2, 7.0, 0)), lo2 = B4.clone().add(V(0.3, moundY(B4.x, B4.z) + 3.8, 0)); q.ikA = [k < 0.6 ? hi : hi.clone().lerp(lo2, (k - 0.6) / 0.4), null]; return q; }
  q.face = t > T_.HUG ? 'aww' : 'happy'; if (t > T_.CARD) q.face = 'happy'; return q;
}

function gobPose(t) {
  const G = (o) => Object.assign({ eyes: 'open', mouth: 'smile' }, o);
  // the hook: a hand in the dark
  if (t < T_.OUT) {
    const q = G({ x: SLOT.x, z: SLOT.z, yaw: 0, dark: true, mouth: 'flat' });
    if (t < T_.YANK + 0.35) { const sk = V(-5.2, 1.0, -10.4); q.ikA = [t < T_.YANK ? SLOT.clone().add(V(0.5, 2.6, 1.6)).lerp(sk, seg(t, 0.15, T_.YANK - 0.05)) : sk.clone().lerp(SLOT.clone().add(V(0.5, 2.2, 1.2)), seg(t, T_.YANK, T_.YANK + 0.3)), null]; q.lean = 0.2; }
    if (Math.abs(t - 3.9) < 0.09 || Math.abs(t - 5.4) < 0.09 || Math.abs(t - 5.62) < 0.09) q.eyes = 'closed';
    q.look = [0.3 * Math.sin(t * 0.9), -0.2]; return q;
  }
  if (t < T_.SNEAK) {
    const p = path(t, [[T_.OUT, SLOT.x, 0, SLOT.z], [T_.OUT + 1.1, OUTP.x, 0, OUTP.z]]);
    const q = G({ x: p.x, z: p.z, yaw: 0, dark: p.z < -13.2, look: [0, 0] });
    if (p.moving) { q.walk = t * 11; q.amp = 0.8; return q; }
    if (t < T_.SHY) { q.mouth = 'grin'; q.ears = 0; return q; }
    if (t < T_.FLUFF - 0.1) { q.turn = 0.55; q.look = [-0.6, -0.6]; q.ears = 0.9; q.roll = 0.12; q.mouth = 'smile';
      q.ikA = [gL(gob, 0.9, 2.6, 1.4), gL(gob, -0.9, 2.6, 1.4)]; return q; }
    if (t < T_.FLUFF + 0.9) { const k = bump(t, T_.FLUFF - 0.05, T_.FLUFF + 0.1, T_.FLUFF + 0.9); q.roll = 0.32 * k * Math.sin(t * 46); q.turn = 0.2 * k * Math.sin(t * 31); q.eyes = 'closed'; q.mouth = 'grin';
      q.ears = 0.5 + 0.5 * Math.sin(t * 40) * k; q.a = [[0.4, 0.9, 0.5], [0.4, 0.9, 0.5]]; return q; }
    if (t < T_.HUNGRY) { q.mouth = 'smile'; q.look = [0.2, 0]; return q; }
    q.turn = 1.0 * seg(t, T_.HUNGRY, T_.HUNGRY + 0.3); q.eyes = 'wide'; q.mouth = 'o'; q.look = [1, 0]; q.ikA = [gL(gob, 0.55, 1.5, 1.7), gL(gob, -0.55, 1.3, 1.75)]; q.sq = 0.04 * Math.sin(t * 20); return q;
  }
  if (t < T_.BASK) { const p = path(t, [[T_.SNEAK, OUTP.x, 0, OUTP.z], [T_.BASK - 0.1, GB.x, 0, GB.z]]);
    return G({ x: p.x, z: p.z, yaw: p.yaw ?? PI / 2, walk: t * 7, amp: 1.2, lean: 0.25, eyes: 'narrow', look: [0, 0], mouth: 'grin', a: [[1.2, 0.3, 1.5], [1.2, 0.3, 1.5]] }); }
  if (t < T_.BACKG) {
    const inB = V(BSK.x - 2.9, 3.3, BSK.z);
    if (t < T_.LIFT + 0.3) { const k = seg(t, T_.BASK, T_.LIFT); return G({ x: GB.x, z: GB.z, yaw: PI / 2, lean: 0.35 * k, bob: 0.5 * k, ikA: [inB.clone().add(V(0, 0, 0.8)), inB.clone().add(V(0, 0, -0.8))], eyes: 'narrow', mouth: 'grin', look: [0, -0.5] }); }
    const yawC = 0.3, tw = seg(t, T_.LIFT + 0.3, T_.LIFT + 0.8), back = seg(t, T_.PLACE - 0.1, T_.PLACE + 0.2) * (1 - seg(t, T_.ONE - 0.15, T_.ONE + 0.1));
    const yaw = lerp(lerp(PI / 2, yawC, tw), PI / 2, back);
    const q = G({ x: GB.x, z: GB.z, yaw, look: [0, 0.3] });
    if (t < T_.INSP) { q.mouth = 'open'; q.eyes = 'wide'; q.ikA = [gL(gob, 1.9, 4.7, 0.6), gL(gob, -1.9, 4.7, 0.6)]; return q; }
    if (t < T_.PLACE) { const w = Math.sin((t - T_.INSP) * 2.6); q.turn = 0.45 * w; q.look = [w, 0.6]; q.eyes = 'narrow'; q.mouth = 'flat'; q.lean = -0.1 + 0.15 * Math.max(0, Math.sin((t - T_.INSP) * 5));
      q.ikA = [gL(gob, 2.1, 4.7, 0.6), gL(gob, -2.1, 4.7, 0.6)]; return q; }
    if (t < T_.ONE) { const k = seg(t, T_.PLACE, T_.PLACE + 0.4); q.ikA = [gL(gob, 0.8, 4.0, -1.3), RIM.clone().add(V(0.1, 0.4, -0.3))]; q.look = [-0.5, -0.2]; q.mouth = 'smile'; q.lean = 0.2 * k; return q; }
    q.mouth = 'grin'; q.eyes = 'open'; q.look = [0, 0]; q.ikA = [gL(gob, 0.9, 5.4, 0.7), null]; q.a = [[0.1, 0.4, 0.3], [0.2, 0.5, 0.4]]; q.bob = 0.3 * Math.abs(Math.sin((t - T_.ONE) * 7)); return q;
  }
  if (t < T_.NEST) {
    const p = path(t, [[T_.BACKG, GB.x, 0, GB.z], [T_.BACKG + 1.0, PEEK.x, 0, PEEK.z]]);
    if (p.moving) return G({ x: p.x, z: p.z, yaw: p.yaw, walk: t * 13, amp: 1, mouth: 'grin', a: [[0.6, 0.3, 0.4], [0.6, 0.3, 0.4]] });
    const q = G({ x: PEEK.x, z: PEEK.z, yaw: 0.5, look: [0.4, 0.2], roll: -0.15, mouth: 'smile' });
    if (t > T_.SNICK && t < T_.SHRUG + 0.2) { q.yaw = -0.3; q.eyes = 'closed'; q.mouth = 'grin'; q.ikA = [gL(gob, 0.35, 1.9, 1.9), gL(gob, -0.35, 1.9, 1.9)]; q.bob = 0.12 * Math.abs(Math.sin(t * 18)); q.roll = 0.08 * Math.sin(t * 18); }
    return q;
  }
  if (t < T_.NIGHT) {
    const p = path(t, [[T_.NEST, PEEK.x, 0, PEEK.z], [T_.NEST + 0.8, BEHIND.x, 0, BEHIND.z], [T_.CLIMBN + 1.2, TOP.x + 1.2, moundY(TOP.x + 1.2, TOP.z) - 0.3, TOP.z], [T_.DROP, TOP.x, moundY(TOP.x, TOP.z) - 0.4, TOP.z]]);
    if (t < T_.DROP) return G({ x: p.x, y: p.y, z: p.z, yaw: p.yaw ?? -PI / 2, walk: t * 12, amp: 0.9, mouth: 'grin', a: [[0.6, 0.3, 0.4], [0.6, 0.3, 0.4]] });
    const y0 = moundY(TOP.x, TOP.z) - 0.4;
    if (t < T_.LIE) return G({ x: TOP.x, y: y0, z: TOP.z, yaw: 0.6, mouth: 'grin', a: [[2.6, 0.3, 0.2], [0.2, 0.4, 0.3]] });
    const k = seg(t, T_.LIE, T_.LIE + 0.5);
    return G({ x: TOP.x, y: y0 - 0.6 * k, z: TOP.z, yaw: 0.6, lean: -1.25 * k, eyes: t > T_.PAIRS && t < T_.PAIRS + 1.2 ? 'narrow' : 'closed', mouth: 'smile', lf: [1.3 * k, 1.1 * k], a: [[0.9, 0.5, 1.6], [0.9, 0.5, 1.6]], bob: 0.05 * Math.sin(t * 2.5) });
  }
  // the night
  if (t < T_.SNEAK2) { const q = G({ x: PEEK.x, z: PEEK.z, yaw: -0.2, eyes: 'narrow', brow: 0.9, mouth: 'grin', look: [0.6, 0.1], roll: -0.18 });
    q.ikA = [gL(gob, 0.25 + 0.2 * Math.sin(t * 14), 1.4, 1.9), gL(gob, -0.25 - 0.2 * Math.sin(t * 14), 1.4, 1.9)]; return q; }
  if (t < T_.STOOL) { const p = path(t, [[T_.SNEAK2, PEEK.x, 0, PEEK.z], [T_.SNEAK2 + 0.8, 1.6, 0, -9.6], [T_.SNEAK2 + 1.6, 2.6, 0, 0.6], [T_.SNEAK2 + 2.7, 13.6, 0, 0.8], [T_.STOOL, 16.4, 0, -6.2]]);
    return G({ x: p.x, z: p.z, yaw: p.yaw ?? PI / 2, walk: t * 7, amp: 1.3, lean: 0.3, eyes: 'narrow', brow: 0.6, mouth: 'grin', a: [[1.3, 0.3, 1.6], [1.3, 0.3, 1.6]] }); }
  const toe = footW(red, 0);
  if (t < T_.SNAP) {
    let x = 16.4, y = 0, z = -6.2;
    if (t < T_.GRAB) { const k = seg(t, T_.STOOL, T_.GRAB, x => x); x = lerp(16.4, 18.3, k); y = 4.05 * Math.sin(k * PI / 2) + 1.2 * Math.sin(k * PI); }
    else if (t < T_.HOPB) { x = lerp(18.3, 17.9, seg(t, T_.PULL, T_.HOPB)); y = 4.05; }
    else { const k = seg(t, T_.HOPB, T_.SNAP - 0.1, x => x); x = lerp(17.9, 14.9, k); y = 4.05 * (1 - k) + 1.6 * Math.sin(k * PI); }
    const q = G({ x, y, z, yaw: PI / 2, eyes: 'narrow', brow: 0.6, mouth: 'flat', look: [0, 0.4] });
    if (t >= T_.GRAB) { q.ikA = [toe.clone().add(V(0.4, 0.2, 0.35)), toe.clone().add(V(0.4, -0.1, -0.35))]; q.turn = -0.75; if (t > T_.PULL) { q.lean = -0.45; q.mouth = 'grin'; q.eyes = 'closed'; q.sq = 0.06 * Math.sin(t * 30); } }
    if (t > T_.HOPB) { const hp = stretchEnd(t); q.ikA = [hp.clone().add(V(0, 0, 0.35)), hp.clone().add(V(0, 0, -0.35))]; q.lean = -0.6; q.turn = -0.75; q.mouth = 'open'; q.eyes = 'wide'; }
    return q;
  }
  if (t < T_.CHASE) { const k = seg(t, T_.SNAP, T_.SNAP + 0.5, x => x); return G({ x: lerp(14.9, 13.4, k), y: 1.0 * Math.sin(k * PI), z: -6.2, yaw: PI / 2, lean: -2 * PI * k, eyes: k < 1 ? 'wide' : 'open', mouth: k < 1 ? 'open' : 'grin', a: [[2.6, 0.3, 0.2], [0.4, 0.9, 0.3]] }); }
  if (t < T_.DIVE + 0.1) { const p = path(t, [[T_.CHASE, 13.4, 0, -6.2], [T_.CHASE + 0.4, 13.0, 0, -11.8], [T_.CHASE + 0.85, 5.4, 0, -13.2], [T_.DIVE, BEHIND.x, 0, BEHIND.z]]);
    return G({ x: p.x, z: p.z, yaw: p.yaw, walk: t * 18, amp: 1.2, lean: 0.3, eyes: 'wide', mouth: 'open', a: [[2.6, 0.3, 0.2], [0.6, 0.6, 0.4]] }); }
  if (t < T_.PROTECT) return G({ hide: true, x: 0, z: 0 });
  // on the pile, guarding the babies
  const tp = V(-2.4, moundY(-2.4, -23.4) - 0.3, -23.4), fy = PI / 2;
  if (t < T_.POP1) { const k = seg(t, T_.PROTECT, T_.PROTECT + 0.3, outBack); return G({ x: tp.x, y: tp.y - 2 * (1 - k), z: tp.z, yaw: fy, eyes: 'wide', brow: -0.8, mouth: 'flat', ears: 0.3, a: [[0.4, 1.4, 0.2], [0.4, 1.4, 0.2]] }); }
  if (t < T_.HUG) return G({ x: tp.x, y: tp.y, z: tp.z, yaw: fy, brow: -0.4, mouth: 'smile', ears: 0.2, look: [0.6, -0.5], turn: 0.4 + 0.15 * Math.sin(t * 1.5), a: [[0.3, 0.5, 0.4], [0.3, 0.5, 0.4]] });
  const hugP = V(4.4, 0, -19.4);
  if (t < T_.TURN) { const p = path(t, [[T_.HUG, tp.x, tp.y, tp.z], [T_.HUG + 0.7, hugP.x, 0, hugP.z]]);
    if (p.moving) return G({ x: p.x, y: p.y + 1.5 * Math.sin(seg(t, T_.HUG, T_.HUG + 0.7, x => x) * PI), z: p.z, yaw: p.yaw, eyes: 'closed', mouth: 'grin', a: [[2.4, 0.4, 0.2], [2.4, 0.4, 0.2]] });
    const kn = kneeW(red, 0); return G({ x: hugP.x, z: hugP.z, yaw: yawTo(kn.x - hugP.x, kn.z - hugP.z), eyes: 'closed', mouth: 'grin', ears: 0.4, roll: 0.06 * Math.sin(t * 3), ikA: [kn.clone().add(V(0.9, -1.5, 0.4)), kn.clone().add(V(-0.9, -1.5, 0.4))] }); }
  // "...I seem to be missing a sock."
  const camYaw = -20 * PI / 180, G2 = V(3.4, 0, -16.8);
  if (t < T_.SHOW) { const p = path(t, [[T_.TURN + 0.3, hugP.x, 0, hugP.z], [T_.TURN + 1.3, G2.x, 0, G2.z]]);
    const q = G({ x: p.x, z: p.z, yaw: p.moving ? p.yaw : camYaw, walk: p.moving ? t * 9 : null, eyes: 'narrow', brow: 0.7, mouth: 'grin', look: [0, 0] });
    if (t > T_.TURN + 1.4) { const k = seg(t, T_.YOINK - 0.25, T_.YOINK, x => x); q.ikA = [gL(gob, 0.8, 3.2, 1.6 + 2.2 * k), null]; q.lean = 0.25 * k; q.eyes = k > 0 ? 'wide' : 'narrow'; }
    return q; }
  if (t < T_.RUNOFF) return G({ x: G2.x, z: G2.z, yaw: camYaw, eyes: 'open', wink: t > T_.SHOW + 0.5 && t < T_.SHOW + 1.2, brow: 0.3, mouth: 'grin', ikA: [gL(gob, 1.3, 5.6, 0.8), null], a: [[0.2, 0.4, 0.3], [0.3, 0.7, 1.2]] });
  if (t < T_.CARD) { const p = path(t, [[T_.RUNOFF, G2.x, 0, G2.z], [T_.CARD, -2, 0, -15]]); return G({ x: p.x, z: p.z, yaw: p.yaw, walk: t * 16, mouth: 'grin', a: [[2.5, 0.3, 0.2], [0.6, 0.6, 0.4]] }); }
  const y0 = moundY(TOP.x, TOP.z) - 1.0;
  return G({ x: TOP.x, y: y0, z: TOP.z, yaw: 0.6, lean: -1.2, eyes: 'closed', mouth: 'smile', lf: [1.3, 1.1], a: [[0.9, 0.5, 1.6], [0.9, 0.5, 1.6]], bob: 0.05 * Math.sin(t * 2.5) });
}
// where the stretching sock ends (the goblin's hands)
function stretchEnd(t) { const toe = footW(red, 0); const k = seg(t, T_.HOPB, T_.SNAP - 0.1, x => x);
  return V(lerp(17.9, 14.9, k) - 0.2, 4.05 * (1 - k) + 1.6 * Math.sin(k * PI) + 3.0, -6.2); }

function babyPose(i, t) {
  if (t < T_.PROTECT) return { hide: true, x: 0, z: 0 };
  const fy = 0.9;
  if (i < 3) { const P = BAGP[i], pop = [T_.POP1, T_.POP2, T_.POP3][i], k = seg(t, pop, pop + 0.35, outBack);
    const top = moundY(P.x, P.z) + 1.0; const yawn = i === 2 && t > pop + 0.5 && t < pop + 1.6;
    return { x: P.x, y: top + 0.8 - 0.99 - 1.4 * (1 - k), z: P.z, yaw: fy + (i - 1) * 0.3, noArms: true, noLegs: true, eyes: t > pop + 0.25 && !yawn ? 'closed' : 'open', mouth: yawn ? 'open' : 'smile', ears: 0.5, roll: 0.1 * Math.sin(t * 1.3 + i), hide: t < pop - 0.05 }; }
  const y = moundY(B4.x, B4.z) - 0.2;
  if (t < T_.TUCK) return { x: B4.x, y, z: B4.z, yaw: fy - 0.2, eyes: 'open', mouth: 'flat', ears: 0.8, roll: 0.05 * Math.sin(t * 40), look: [0, 0.5], a: [[0.6, 0.15, 2.2], [0.6, 0.15, 2.2]] };
  const k = seg(t, T_.TUCK, T_.TUCK + 0.3);
  return { x: B4.x, y: y + 0.85 * k, z: B4.z, yaw: fy - 0.2, noArms: true, noLegs: k > 0.5, eyes: 'closed', mouth: 'smile', ears: 0.5, roll: 0.08 * Math.sin(t * 1.4) };
}

function setWorld(t) {
  // light: day or a lamp-lit night
  const nt = t >= T_.NIGHT;
  hemi.color.set(nt ? '#c9c4ff' : '#ffffff'); hemi.groundColor.set(nt ? '#8f6a7a' : '#e8c9a0'); hemi.intensity = nt ? 0.72 : 1.75;
  sun.color.set(nt ? '#a9b8ff' : '#fff6e0'); sun.intensity = nt ? 0.45 : 2.1;
  lampL.intensity = nt ? 90 : 0; shadeM.emissiveIntensity = nt ? 0.9 : 0;
  setBg(nt ? '#2a2550' : '#fff1cf'); winM.map = nt ? winNight : winDay;
  slotDark.visible = t < T_.OUT + 0.6; for (const p of PILE) p.visible = t > T_.NEST - 0.05;
  WASH.position.z = washZ(t);
  // socks
  placeSock(sockH, t < T_.YANK ? V(-5.2, 0.85, -10.4) : V(-5.2, 0.85, -10.4).lerp(V(-5.3, 0.85, -15.6), seg(t, T_.YANK, T_.YANK + 0.25)), 0, -0.2, PI / 2, 1, t < T_.YANK + 0.3);
  const inB = V(BSK.x - 1.4, 3.6, BSK.z);
  if (t < T_.LIFT) { placeSock(sockA, inB.clone().add(V(0, 0, 0.6)), 0, PI / 2, 0, 1, true); placeSock(sockB, inB.clone().add(V(0, 0, -0.6)), 0, PI / 2, 0, 1, true); }
  else if (t < T_.BACKG + 1.0 || (t < T_.DROP && t >= T_.NEST)) placeSock(sockA, gobHand(gob, 0), 0, PI / 2 + 0.3, 0.2, 1, true);
  else if (t < T_.NEST) placeSock(sockA, gobHand(gob, 0), 0, 1.4, 0.3, 1, true);
  else { const y = moundY(TOP.x + 0.4, TOP.z) + 0.2; placeSock(sockA, V(TOP.x + 1.6, y + 0.6, TOP.z + 0.6), PI / 2 - 0.2, 0.6, 0.15, 1, true); }
  if (t >= T_.LIFT) {
    if (t < T_.PLACE + 0.4) placeSock(sockB, gobHand(gob, 1), 0, PI / 2 - 0.3, -0.2, 1, true);
    else if (t < T_.PICK + 0.35) placeSock(sockB, RIM.clone().add(V(0.1, 0.25, 0)), 0, -PI / 2, -0.25, 1, true);
    else if (t < T_.NIGHT) placeSock(sockB, handW(red, 0), 0, -1.2, 0.2, 1, true);
    else placeSock(sockB, V(0, 0, 0), 0, 0, 0, 1, false);
  }
  // Red's socks + the stretch
  RSOCK[0].visible = t < T_.SNAP; RSOCK[0].foot.visible = !(t > T_.PULL && t < T_.SNAP);
  RSOCK[1].visible = t < T_.TUG + 0.45;
  stretch.visible = t > T_.PULL && t < T_.SNAP;
  if (stretch.visible) { const A = footW(red, 0); const B = t < T_.HOPB ? gobHand(gob, 0).lerp(gobHand(gob, 1), 0.5) : stretchEnd(t); setTube(stretch, A, B); }
  if (t >= T_.SNAP && t < T_.DIVE + 0.1) placeSock(sockR, gobHand(gob, 0), 0, 0.8, 0.4, 1, true);
  else if (t >= T_.PROTECT) placeSock(sockR, V(-2.6, moundY(-2.6, -23.3) + 0.4, -23.3), PI / 2 - 0.3, 1.2, 0.2, 1, true);
  else placeSock(sockR, V(0, 0, 0), 0, 0, 0, 1, false);
  // the gift
  if (t >= T_.TUG + 0.45 && t < T_.TUCK) placeSock(sockL, handW(red, 0), 0, NEST_YAW, 0.15, 1, true);
  else if (t >= T_.TUCK) placeSock(sockL, V(B4.x, moundY(B4.x, B4.z) + 1.0 + 0.25 * seg(t, T_.TUCK, T_.TUCK + 0.3), B4.z), -0.3, 0.9, 0, 1, true);
  else placeSock(sockL, V(0, 0, 0), 0, 0, 0, 1, false);
  // sleeping bags
  for (let i = 0; i < 3; i++) { const P = BAGP[i]; placeSock(bags[i], V(P.x, moundY(P.x, P.z) + 1.0, P.z), -0.35, 0.9 + (i - 1) * 0.3, 0, 1, t >= T_.PROTECT); }
  // the narrator's sock
  if (t >= T_.SHOW && t < T_.CARD) placeSock(sockN, gobHand(gob, 0), 0, 0.8, 0, 1, true);
  else if (t >= T_.CARD) placeSock(sockN, V(TOP.x - 1.2, moundY(TOP.x - 1.2, TOP.z) + 0.7, TOP.z + 0.4), PI / 2 - 0.4, NEST_YAW - 0.6, 0, 1, true);
  else placeSock(sockN, V(0, 0, 0), 0, 0, 0, 1, false);
}

// ---------------------------------------------------------------- camera
const O = (tg, d, yaw, pitch) => { const y = yaw * PI / 180, p = pitch * PI / 180; return [[tg[0] + d * Math.sin(y) * Math.cos(p), tg[1] + d * Math.sin(p), tg[2] + d * Math.cos(y) * Math.cos(p)], tg]; };
const K = (t, tg, d, yaw, pitch, fov) => [t, ...O(tg, d, yaw, pitch), fov];
const CAMK = [
  K(0.0, [-5.2, 2.4, -12.0], 14, 22, 10, 46), K(2.55, [-5.2, 2.4, -12.0], 12.5, 18, 10, 46),
  K(2.6, [-5.25, 3.6, -15.4], 13, 0, 4, 44), K(6.6, [-5.25, 3.6, -15.4], 8.5, 0, 4, 44),
  K(6.65, [-5.25, 3.4, -10.2], 17, 16, 8, 44), K(8.25, [-5.25, 3.4, -9.6], 15, 16, 8, 44),
  K(8.3, [-5.25, 3.3, -9.4], 11.5, 8, 6, 44), K(12.95, [-5.25, 3.3, -9.4], 10.5, 8, 6, 44),
  K(13.0, [-2, 4.5, -8], 34, 10, 12, 46), K(15.6, [2, 4.5, -7], 30, 5, 12, 46),
  K(15.65, [2.8, 3.8, -6.0], 16, -6, 9, 44), K(20.35, [2.6, 3.8, -6.0], 14.5, -6, 9, 44),
  K(20.4, [2.2, 4.4, -5.6], 10.5, 8, 4, 42), K(21.05, [2.2, 4.4, -5.6], 10, 8, 4, 42),
  K(21.1, [14, 11, -2], 54, 4, 6, 46), K(23.2, [6, 10.5, -2], 46, 4, 6, 46),
  K(23.25, [5, 11.5, -1.5], 40, 10, 6, 44), K(25.45, [5, 11.5, -1.5], 37, 10, 6, 44),
  K(25.5, [5.4, 3.3, -14.6], 11, -30, 6, 42), K(26.25, [5.4, 3.3, -14.6], 10, -30, 6, 42),
  K(26.3, [5, 11.5, -1.5], 36, 14, 6, 44), K(27.65, [5, 11.5, -1.5], 34, 14, 6, 44),
  K(27.7, [4.5, 4, -17], 22, 50, 18, 46), K(28.7, [3, 4, -20], 22, 40, 35, 46), K(30.3, [0.5, 4, -22.5], 20, 25, 58, 46), K(32.35, [0.5, 4, -22.5], 18, 25, 58, 46),
  K(32.4, [0, 3, -23], 24, 15, 68, 48), K(37.25, [0, 3, -23], 32, 15, 72, 50),
  K(37.3, [22, 9, -6], 44, -20, 10, 46), K(38.65, [22, 9, -6], 41, -20, 10, 46),
  K(38.7, [5.4, 3.3, -14.6], 11, -30, 6, 42), K(40.95, [5.4, 3.3, -14.6], 9.5, -30, 6, 42),
  [41.0, [6.2, 4.2, -13.6], [20.4, 4.8, -6.0], 50], [43.75, [6.2, 4.2, -13.6], [20.4, 4.8, -6.0], 34],
  [43.8, [-1, 7, 15], [3, 3, -4], 46], [45.4, [1, 7, 16], [4, 3, -1], 46], [47.25, [12, 7, 15], [14, 3, -2], 46],
  K(47.3, [18.0, 4.8, -6], 17, 35, 8, 44), K(49.3, [17.6, 4.8, -6], 16, 35, 8, 44), K(50.25, [16.6, 4.5, -6], 21, 32, 8, 44),
  K(50.3, [23, 9, -5], 46, 0, 10, 46), K(51.0, [23, 9, -5], 46, 0, 10, 46), K(52.8, [9, 8, -9], 44, 10, 10, 46),
  K(52.85, [5, 9, -10], 36, 20, 10, 46), K(53.25, [4, 9, -10], 38, 20, 10, 46),
  K(53.3, [1, 8, -9], 44, 70, 10, 46), K(56.35, [2, 8, -9], 44, 70, 10, 46),
  K(56.4, [2.0, 5, -21.8], 36, 12, 26, 46), K(58.4, [2.0, 5, -21.8], 31, 12, 24, 46),
  K(58.45, [-0.5, 3.4, -21.4], 13, 18, 26, 44), K(60.95, [-0.5, 3.4, -21.4], 11.5, 18, 26, 44),
  K(61.0, [RST.x, 14.5, RST.z], 21, -45, 6, 44), K(62.35, [RST.x, 14.5, RST.z], 20, -45, 6, 44),
  K(62.4, [3.6, 6, -21.6], 31, -15, 26, 46), K(68.95, [3.6, 6, -21.6], 28, -15, 26, 46),
  K(69.0, [3.4, 3.4, -16.8], 14, -20, 6, 42), K(70.6, [3.4, 3.4, -16.8], 10.5, -20, 6, 42),
  K(70.9, [3.4, 4.6, -16.8], 12, -20, 6, 42), K(72.85, [3.4, 4.6, -16.8], 11.5, -20, 6, 42),
  K(72.9, [3.0, 6, -21.6], 38, -15, 26, 46), K(END, [3.0, 6, -21.6], 42, -15, 26, 46),
];
function camAt(t) {
  let i = 0; while (i < CAMK.length - 1 && CAMK[i + 1][0] <= t) i++;
  const a = CAMK[i], b = CAMK[Math.min(i + 1, CAMK.length - 1)];
  const k = b[0] - a[0] < 0.1 ? 0 : sm((t - a[0]) / (b[0] - a[0]));
  const pos = V(...a[1]).lerp(V(...b[1]), k), tg = V(...a[2]).lerp(V(...b[2]), k), fov = lerp(a[3], b[3], k);
  const dist = pos.distanceTo(tg);
  let sh = 0; for (const [t0, s] of [[T_.YANK, 0.025], [T_.SNAP, 0.05], [T_.YOINK, 0.06], [T_.DIVE, 0.02]]) if (t > t0) sh += s * Math.exp(-(t - t0) * 8);
  if (t > T_.DRAG && t < T_.DRAG1) sh += 0.006;
  pos.x += sh * dist * Math.sin(t * 61); pos.y += sh * dist * Math.cos(t * 53);
  cam.position.copy(pos); cam.fov = fov; cam.updateProjectionMatrix(); cam.lookAt(tg);
  const size = clamp(dist * Math.tan(fov * PI / 360) * 1.6, 5, 60);
  sun.target.position.copy(tg); sun.position.copy(tg).add(V(-0.45, 1, 0.55).normalize().multiplyScalar(size * 3));
  Object.assign(sun.shadow.camera, { left: -size, right: size, top: size, bottom: -size, near: 0.5, far: size * 7 }); sun.shadow.camera.updateProjectionMatrix();
  sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.02 * size / 10;
}
const scr = v => { const p = v.clone().project(cam); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H]; };

// ---------------------------------------------------------------- 2D overlays
const CAPS = [[0.58, 2.6, 'Every home has one.'], [2.99, 6.35, 'But almost nobody... has ever seen it.'], [6.85, 7.85, 'The sock goblin.'], [8.34, 9.1, 'Shy.'], [9.8, 10.5, 'Fluffy.'],
  [10.95, 12.75, 'And always... hungry.'], [13.16, 15.35, 'It only hunts when the house is quiet.'], [15.76, 17.45, 'And watch closely.'], [17.78, 19.8, 'It never takes both socks.'],
  [20.42, 21.15, 'Only one.'], [21.58, 22.6, 'Why only one?'], [23.35, 24.6, 'Scientists believe...'], [24.6, 27.3, 'it simply enjoys our confusion.'],
  [27.76, 29.72, 'Back in its nest, behind the washing machine,'], [29.72, 32.2, 'it adds the prize to its collection.'], [32.44, 34.8, 'Four hundred and twelve socks.'],
  [35.63, 37.05, 'And not one matching pair.'], [37.4, 38.0, 'But tonight...'], [38.76, 40.6, 'the goblin is feeling bold.'], [41.0, 43.85, 'It has spotted the rarest prize of all.'],
  [44.67, 45.3, 'A sock...'], [45.84, 47.15, 'that is still being worn.'], [47.64, 48.1, 'Careful.'], [48.84, 49.3, 'Careful...'], [52.94, 53.45, 'Oh dear.'],
  [53.94, 55.65, 'For the first time in history,'], [56.14, 58.1, 'a human has found the nest.'], [58.54, 59.85, 'But the socks were never food.'], [60.71, 62.0, 'They were sleeping bags.'],
  [62.44, 64.5, 'So the next time a sock goes missing...'], [65.24, 68.6, 'someone very small is probably very warm.'], [69.04, 70.8, "Now, if you'll excuse me..."], [71.18, 72.7, 'I seem to be missing a sock.']];
for (let i = 0; i < CAPS.length - 1; i++) if (CAPS[i + 1][0] - CAPS[i][1] < 0.7) CAPS[i][1] = CAPS[i + 1][0];
function wrapLines(txt, maxW) { const words = txt.split(' '), out = []; let cur = '';
  for (const w of words) { const tr = cur ? cur + ' ' + w : w; if (ctx.measureText(tr).width > maxW && cur) { out.push(cur); cur = w; } else cur = tr; } if (cur) out.push(cur); return out; }
function caption(t) {
  const c = CAPS.find(c => t >= c[0] && t < c[1]); if (!c) return;
  const a = seg(t, c[0], c[0] + 0.12) * (1 - seg(t, c[1] - 0.1, c[1]));
  ctx.save(); ctx.globalAlpha = a; ctx.font = '800 29px "Trebuchet MS", Verdana, sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  const L = wrapLines(c[2], 470); const y0 = 872 - (L.length - 1) * 18;
  ctx.lineJoin = 'round'; ctx.lineWidth = 7; ctx.strokeStyle = 'rgba(25,18,35,.92)'; ctx.fillStyle = '#ffffff';
  L.forEach((l, i) => { ctx.strokeText(l, W / 2, y0 + i * 36); ctx.fillText(l, W / 2, y0 + i * 36); }); ctx.restore();
}
function lowerThird(t, t0, t1, title, sub) {
  if (t < t0 || t > t1) return; const k = seg(t, t0, t0 + 0.35, outBack), out = seg(t, t1 - 0.3, t1);
  ctx.save(); ctx.translate(-360 * (1 - k) - 360 * out, 0);
  ctx.fillStyle = 'rgba(25,18,35,.86)'; ctx.beginPath(); roundRect(24, 676, 360, 92, 14); ctx.fill();
  ctx.fillStyle = '#ffcf33'; ctx.fillRect(24, 676, 10, 92);
  ctx.fillStyle = '#ffffff'; ctx.font = '900 34px "Trebuchet MS", Verdana, sans-serif'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillText(title, 50, 707);
  ctx.fillStyle = '#c9bdf5'; ctx.font = 'italic 600 23px Georgia, "Times New Roman", serif'; ctx.fillText(sub, 52, 746); ctx.restore();
}
function recBadge(t) {
  if (t > T_.CARD) return;
  ctx.save(); ctx.font = '800 17px "Trebuchet MS", Verdana, sans-serif'; ctx.textBaseline = 'middle'; ctx.textAlign = 'left';
  ctx.fillStyle = 'rgba(25,18,35,.55)'; ctx.beginPath(); roundRect(16, 18, t >= T_.NIGHT ? 192 : 160, 32, 10); ctx.fill();
  if (Math.floor(t * 1.6) % 2 === 0) { ctx.fillStyle = '#ff3b3b'; ctx.beginPath(); ctx.arc(32, 34, 6, 0, 2 * PI); ctx.fill(); }
  ctx.fillStyle = '#ffffff'; ctx.fillText(t >= T_.NIGHT ? 'REC  CAM 2  11:47 PM' : 'REC  CAM 1  3:12 PM', 44, 35); ctx.restore();
}
function sparkles(c, t, t0, t1, n = 10, r = 120) { if (t < t0 || t > t1) return; const k = (t - t0) / (t1 - t0);
  for (let i = 0; i < n; i++) { const a = i / n * 2 * PI + t * 3, rr = r * (0.35 + 0.65 * hash(i)) * (1 - k * 0.3); star(c[0] + rr * Math.cos(a), c[1] + rr * Math.sin(a), 8 + 6 * Math.sin(t * 16 + i), i % 2 ? '#fff3a0' : '#ffffff', a); } }
function fluff(c, t, t0, t1) { if (t < t0 || t > t1) return; for (let i = 0; i < 9; i++) { const ph = ((t - t0) * 1.4 + hash(i)) % 1, a = hash(i * 3) * 2 * PI;
  ctx.save(); ctx.globalAlpha = 1 - ph; ctx.fillStyle = '#e4dcff'; ctx.strokeStyle = INK; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(c[0] + Math.cos(a) * (60 + 70 * ph), c[1] + Math.sin(a) * (60 + 70 * ph) + 30 * ph, 7 + 4 * hash(i * 5), 0, 2 * PI); ctx.fill(); ctx.stroke(); ctx.restore(); } }
function zzz(c, t) { for (let i = 0; i < 3; i++) { const ph = (t * 0.55 + i / 3) % 1; ctx.save(); ctx.globalAlpha = Math.min(1, (1 - ph) * 1.6); ctx.font = `900 ${20 + 16 * ph}px "Trebuchet MS", Verdana, sans-serif`;
  ctx.textAlign = 'center'; ctx.lineWidth = 5; ctx.strokeStyle = INK; ctx.fillStyle = '#ffffff'; const x = c[0] + 30 + 40 * ph, y = c[1] - 40 - 90 * ph; ctx.strokeText('Z', x, y); ctx.fillText('Z', x, y); ctx.restore(); } }
function smallText(txt, x, y, t, t0, t1, size = 26, col = '#ffffff', wob = 0) { if (t < t0 || t > t1) return; const a = seg(t, t0, t0 + 0.12) * (1 - seg(t, t1 - 0.12, t1));
  ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y + wob * Math.sin(t * 20)); ctx.rotate(wob * 0.03 * Math.sin(t * 13)); ctx.font = `italic 900 ${size}px "Trebuchet MS", Verdana, sans-serif`; ctx.textAlign = 'center';
  ctx.lineWidth = size * 0.22; ctx.strokeStyle = INK; ctx.lineJoin = 'round'; ctx.fillStyle = col; ctx.strokeText(txt, 0, 0); ctx.fillText(txt, 0, 0); ctx.restore(); }

// ---------------------------------------------------------------- one frame
function frame(T) {
  const t = Math.min(T, END);
  if (glc.width !== cv.width || glc.height !== cv.height) R3.setSize(cv.width, cv.height, false);
  WASH.position.z = washZ(t);
  applyPose(red, redPose(t));
  applyGob(gob, gobPose(t));
  for (let i = 0; i < 4; i++) applyGob(babies[i], babyPose(i, t));
  setWorld(t);
  camAt(t);
  R3.render(scene, cam);
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(glc, 0, 0, cv.width, cv.height);
  ctx.setTransform(SC, 0, 0, SC, 0, 0);
  const hr = scr(headWorld(red)), hg = scr(gobHead(gob));
  recBadge(t);
  // the hook
  bigText('WHERE YOUR SOCKS', W / 2, 118, t, 0.1, 6.5, 48);
  bigText('ACTUALLY GO...', W / 2, 178, t, 0.3, 6.5, 58, '#ff7ad1');
  burst('SHLOOP!', [W / 2 + 40, 520], t, T_.YANK, T_.YANK + 0.65, '#ff7ad1', 46);
  lowerThird(t, 7.0, 11.9, 'THE SOCK GOBLIN', 'Soccus pilferus');
  fluff(hg, t, T_.FLUFF, T_.FLUFF + 1.0);
  smallText('*grumble*', hg[0] + 10, hg[1] + 170, t, T_.HUNGRY + 0.2, T_.SNEAK, 26, '#ffcf33', 3);
  bigText('ONLY ONE.', W / 2, 150, t, T_.ONE + 0.05, T_.BACKG + 0.1, 60);
  if (t > T_.LOOK && t < T_.NEST) for (let i = 0; i < 3; i++) smallText('?', hr[0] + (i - 1) * 46, hr[1] - 90 - 14 * Math.sin(t * 5 + i * 2), t, T_.LOOK + i * 0.25, T_.NEST, 40 + 6 * i, '#ffcf33');
  smallText('hehehe', hg[0], hg[1] - 120, t, T_.SNICK + 0.1, T_.SHRUG, 30, '#e4dcff', 2);
  bigText('412 SOCKS', W / 2, 130, t, T_.COUNT + 0.1, T_.NIGHT - 0.05, 64);
  bigText('0 PAIRS', W / 2, 205, t, T_.PAIRS, T_.NIGHT - 0.05, 56, '#ff5a4f');
  // the night
  if (t > T_.NIGHT && t < T_.SNAP && hr[1] > -50 && hr[0] > -60 && hr[0] < W + 60) zzz(hr, t);
  smallText('*rub rub*', hg[0], hg[1] - 130, t, T_.BOLD + 0.3, T_.POV, 26, '#e4dcff', 2);
  if (t > T_.POV) sparkles(scr(footW(red, 0)), t, T_.POV + 0.8, T_.SNEAK2, 10, 60 + 50 * seg(t, T_.POV, T_.SNEAK2));
  bigText('THE RAREST PRIZE', W / 2, 150, t, T_.POV + 1.2, T_.SNEAK2, 46, '#ffcf33');
  smallText('*tug*', hg[0] - 40, hg[1] - 110, t, T_.PULL, T_.PULL + 0.45, 28, '#ffffff', 2);
  smallText('*tuuug*', hg[0] - 40, hg[1] - 120, t, T_.PULL + 0.5, T_.HOPB, 32, '#ffffff', 3);
  burst('SNAP!', [W / 2, 330], t, T_.SNAP, T_.SNAP + 0.65, '#ff5a4f', 56);
  bubble('HEY!!!', hr, t, T_.WAKE + 0.2, T_.CHASE + 0.7, { dy: -120, size: 40 });
  // the nest
  bubble('MY SOCKS?!', hr, t, T_.SEE + 0.15, T_.POP1 - 0.1, { dy: -130, size: 36 });
  if (t > T_.AWW && t < T_.KNEEL) for (let i = 0; i < 3; i++) { const ph = ((t - T_.AWW) * 0.9 + i / 3) % 1; heart(hr[0] + (i - 1) * 60, hr[1] - 80 - 80 * ph, 1.1, 1 - ph); }
  if (t > T_.TUCK && t < T_.TURN) { const c = scr(gobHead(babies[3])); smallText('aww...', c[0], c[1] - 70, t, T_.TUCK + 0.2, T_.TUCK + 1.6, 26, '#ffd1e3', 1);
    for (let i = 0; i < 4; i++) { const ph = ((t - T_.HUG) * 0.7 + i / 4) % 1; if (t > T_.HUG) heart(W / 2 + (i - 1.5) * 90, 520 - 220 * ph, 1.2, 1 - ph); } }
  burst('YOINK!', [W / 2, 420], t, T_.YOINK, T_.YOINK + 0.6, '#ffcf33', 56);
  // end card
  if (t > T_.CARD) { ctx.fillStyle = `rgba(25,18,35,${0.35 * seg(t, T_.CARD, T_.CARD + 0.4)})`; ctx.fillRect(0, 0, W, H); }
  bigText('SECRET CREATURES', W / 2, 112, t, T_.CARD + 0.1, END + 1, 50);
  bigText('OF YOUR HOUSE', W / 2, 170, t, T_.CARD + 0.25, END + 1, 46, '#fffdf6');
  bigText('#1  THE SOCK GOBLIN', W / 2, 226, t, T_.CARD + 0.4, END + 1, 30, '#c9bdf5');
  bigText('NEXT: THE REMOTE GOBLIN', W / 2, 770, t, T_.CARD + 1.0, END + 1, 34, '#5dff6a');
  bigText('WHERE DO YOUR SOCKS GO?', W / 2, 830, t, T_.CARD + 1.5, END + 1, 32, '#fffdf6');
  caption(t);
}

//@SOUND
function pad(T, f, dur, o = {}) {
  const osc = AC.createOscillator(), g = AC.createGain(); osc.type = o.type || 'sine'; osc.frequency.setValueAtTime(f, T);
  const a = o.a ?? 1, r = o.r ?? 1, pk = o.gain ?? 0.1;
  g.gain.setValueAtTime(0.0001, T); g.gain.linearRampToValueAtTime(pk, T + a); g.gain.setValueAtTime(pk, T + Math.max(a, dur - r)); g.gain.linearRampToValueAtTime(0.0001, T + dur);
  let node = osc; if (o.lp) { const fl = AC.createBiquadFilter(); fl.type = 'lowpass'; fl.frequency.value = o.lp; osc.connect(fl); node = fl; }
  node.connect(g); g.connect(bus); osc.start(T); osc.stop(T + dur + 0.05);
}
// sneaky pizzicato (original): staccato minor walk + a high answer
const SN_B = [146.8, 0, 174.6, 0, 220, 0, 174.6, 0, 164.8, 0, 196, 0, 233.1, 220, 196, 174.6];
const SN_H = [587.3, 0, 0, 0, 698.5, 0, 0, 659.3, 0, 0, 554.4, 0, 587.3, 0, 0, 0];
function sneak(T0, from, to, vol = 1, bpm = 100) { const st = 60 / bpm / 2; let i = 0;
  for (let t = from; t < to - 0.05; t += st, i++) { const b = SN_B[i % 16], h = SN_H[i % 16];
    if (b) { tone(T0 + t, b, 0.16, { type: 'triangle', gain: 0.16 * vol, a: 0.003 }); tone(T0 + t, b * 2, 0.07, { gain: 0.05 * vol, a: 0.002 }); }
    if (h && Math.floor(i / 16) % 2 === 1) tone(T0 + t, h, 0.12, { type: 'triangle', gain: 0.07 * vol, a: 0.002 });
    if (i % 4 === 2) noise(T0 + t, 0.03, { type: 'highpass', f: 6000, gain: 0.04 * vol }); } }
// warm music-box lullaby (original, major)
const LUL = [784, 659.3, 523.3, 659.3, 698.5, 587.3, 493.9, 587.3, 659.3, 523.3, 392, 523.3, 587.3, 493.9, 523.3, 0];
function lullaby(T0, from, to, vol = 1) { const st = 0.4; let i = 0;
  for (let t = from; t < to - 0.1; t += st, i++) { const f = LUL[i % 16]; if (!f) continue; tone(T0 + t, f, 1.2, { type: 'triangle', gain: 0.06 * vol, a: 0.004 }); tone(T0 + t, f * 2.01, 0.5, { gain: 0.02 * vol, a: 0.004 }); }
  const CH = [[261.6, 329.6, 392], [220, 261.6, 329.6], [174.6, 220, 261.6], [196, 246.9, 293.7]];
  for (let t = from, j = 0; t < to - 0.2; t += 1.6, j++) for (const f of CH[j % 4]) pad(T0 + t, f / 2, Math.min(1.7, to - t), { gain: 0.03 * vol, a: 0.4, r: 0.5, lp: 900 }); }
Object.assign(SFX, {
  tinyGib: (T, n = 4) => { for (let i = 0; i < n; i++) tone(T + i * 0.075, 1100 * (0.85 + 0.4 * Math.random()), 0.06, { type: 'triangle', gain: 0.07, f2: 1300 * (0.9 + 0.4 * Math.random()) }); },
  bigGib: (T, n = 4) => { for (let i = 0; i < n; i++) tone(T + i * 0.1, 300 * (0.85 + 0.35 * Math.random()), 0.09, { type: 'triangle', gain: 0.12, f2: 340 * (0.9 + 0.3 * Math.random()) }); },
  shloop: T => { tone(T, 300, 0.28, { f2: 1400, type: 'triangle', gain: 0.22 }); noise(T, 0.25, { f: 1200, f2: 4000, q: 1.5, gain: 0.25 }); },
  tummy: T => { for (let k = 0; k < 0.7; k += 0.09) tone(T + k, 70 + 25 * Math.sin(k * 30), 0.1, { type: 'sawtooth', gain: 0.12, lp: 300 }); },
  stretch: (T, dur) => { tone(T, 120, dur, { f2: 520, type: 'sawtooth', gain: 0.07, lp: 900, a: 0.1 }); for (let k = 0; k < dur; k += 0.13) tone(T + k, 300 + 300 * k / dur, 0.08, { type: 'triangle', gain: 0.04 }); },
  snap: T => { noise(T, 0.08, { type: 'highpass', f: 2500, gain: 0.7 }); tone(T, 900, 0.4, { f2: 120, type: 'triangle', gain: 0.3 }); },
  scrape: (T, dur) => { for (let k = 0; k < dur; k += 0.07) noise(T + k, 0.09, { f: 500 + Math.random() * 400, q: 3, gain: 0.22 }); },
  babyYawn: T => { tone(T, 900, 0.6, { f2: 600, type: 'triangle', gain: 0.07, a: 0.08 }); },
  babyCoo: T => { tone(T, 1200, 0.18, { f2: 1600, type: 'triangle', gain: 0.06 }); tone(T + 0.18, 1500, 0.2, { f2: 1100, type: 'triangle', gain: 0.05 }); },
  heartPop: T => { tone(T, 880, 0.12, { f2: 1320, gain: 0.08 }); },
});
function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => fn(T0 + t, ...a);
  if (!(AC instanceof OfflineAudioContext) && window.VO_B64) {              // narration for live playback (the MP4 mixes it separately)
    const bin = atob(window.VO_B64), u8 = new Uint8Array(bin.length); for (let i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);
    const myBus = bus; AC.decodeAudioData(u8.buffer).then(buf => { if (bus !== myBus) return; const s = AC.createBufferSource(), g = AC.createGain(); g.gain.value = 1.6; s.buffer = buf; s.connect(g); g.connect(bus); s.start(T0); });
  }
  // music
  at(0, pad, 110, 6.5, { gain: 0.05, a: 0.3, r: 1, lp: 600 });
  sneak(T0, 6.6, T_.NEST, 0.9, 100); sneak(T0, T_.NEST, T_.NIGHT - 0.1, 0.7, 100);
  at(T_.NIGHT, pad, 73.4, T_.SNAP - T_.NIGHT, { gain: 0.05, a: 0.8, r: 0.3, lp: 500 });
  sneak(T0, T_.NIGHT + 0.2, T_.PULL, 0.6, 84); at(T_.PULL - 0.6, SFX.tension, T_.SNAP - T_.PULL + 0.5);
  music(T0, T_.CHASE, T_.OHD, 1.0, 150); battleDrums(T0, T_.CHASE, T_.OHD, 150);
  at(T_.DRAG, pad, 98, T_.POP1 - T_.DRAG, { gain: 0.05, a: 0.5, r: 0.4, lp: 600 });
  lullaby(T0, T_.POP1 - 0.2, T_.TURN + 0.3, 1.0);
  sneak(T0, T_.TURN + 0.3, T_.CARD, 0.8, 100); music(T0, T_.CARD + 0.1, END, 0.8, 112);
  // the hook
  at(0.2, SFX.squeak); at(T_.YANK, SFX.shloop); at(T_.YANK + 0.3, SFX.tinyGib, 3); at(3.9, SFX.tinyGib, 2); at(5.45, SFX.blink || SFX.click);
  for (let k = 0; k < 4; k++) at(T_.OUT + 0.1 + k * 0.27, SFX.tiptoe); at(T_.OUT + 1.3, SFX.tinyGib, 4);
  at(T_.SHY, SFX.giggle); at(T_.FLUFF, SFX.shiver, 0.8); at(T_.FLUFF, SFX.rub, 0.8); at(T_.HUNGRY + 0.1, SFX.tummy);
  for (let k = 0; k < 9; k++) at(T_.SNEAK + 0.1 + k * 0.33, SFX.tiptoe);
  at(T_.BASK + 0.2, SFX.rub, 0.5); at(T_.LIFT + 0.2, SFX.pop); at(T_.LIFT + 0.4, SFX.tinyGib, 4); at(T_.INSP + 0.4, SFX.sniff); at(T_.INSP + 1.3, SFX.sniff);
  at(T_.PLACE + 0.35, SFX.plop); at(T_.ONE, SFX.ding); at(T_.ONE + 0.1, SFX.tinyGib, 5);
  for (let k = 0; k < 5; k++) at(T_.BACKG + k * 0.2, SFX.tiptoe);
  // Red, confused
  for (let k = 0; k < 6; k++) at(T_.REDIN + 0.1 + k * 0.29, SFX.step); at(T_.PICK + 0.3, SFX.pop); at(T_.LOOK + 0.2, SFX.bigGib, 3); at(T_.SNICK + 0.1, SFX.snicker); at(T_.SNICK + 0.4, SFX.giggle);
  at(T_.SHRUG + 0.1, SFX.bigGib, 2);
  // the nest
  for (let k = 0; k < 6; k++) at(T_.NEST + k * 0.25, SFX.tiptoe); at(T_.CLIMBN, SFX.rub, 1.0); at(T_.DROP + 0.1, SFX.plop); at(T_.LIE + 0.2, SFX.yawn);
  at(T_.COUNT + 0.1, SFX.ding); at(T_.PAIRS, SFX.sting);
  // the night
  for (let k = 0; k < 6; k++) at(T_.NIGHT + 0.3 + k * 2.3, SFX.snore, 0.8);
  at(T_.BOLD + 0.3, SFX.rub, 1.4); at(T_.BOLD + 0.5, SFX.snicker); at(T_.POV + 0.8, SFX.shimmer, 2.2); at(T_.POV + 1.2, SFX.ding);
  for (let k = 0; k < 9; k++) at(T_.SNEAK2 + 0.1 + k * 0.38, SFX.tiptoe); at(T_.STOOL, SFX.boing);
  at(T_.PULL, SFX.stretch, T_.SNAP - T_.PULL); at(T_.HOPB, SFX.whoosh, 0.5); at(T_.SNAP, SFX.snap); at(T_.SNAP + 0.05, SFX.sproing); at(T_.SNAP + 0.4, SFX.thud);
  at(T_.WAKE, SFX.gasp); at(T_.WAKE + 0.25, SFX.bigGib, 4); at(T_.CHASE, SFX.tinyGib, 6); for (let k = 0; k < 7; k++) at(T_.CHASE + k * 0.21, SFX.stomp);
  at(T_.DIVE, SFX.whoosh, 0.4); at(T_.OHD, SFX.bigGib, 2);
  at(T_.DRAG, SFX.scrape, T_.DRAG1 - T_.DRAG); at(T_.SEE, SFX.gasp); at(T_.SEE + 0.2, SFX.bigGib, 4); at(T_.PROTECT, SFX.tinyGib, 5);
  at(T_.POP1, SFX.pop); at(T_.POP2, SFX.pop); at(T_.POP3, SFX.pop); at(T_.POP3 + 0.5, SFX.babyYawn); at(T_.POP1 + 0.3, SFX.babyCoo); at(T_.AWW, SFX.aww);
  at(T_.TUG + 0.1, SFX.rub, 0.4); at(T_.TUG + 0.45, SFX.pop); at(T_.TUCK, SFX.plop); at(T_.TUCK + 0.3, SFX.babyCoo); at(T_.HUG, SFX.heartPop); at(T_.HUG + 0.5, SFX.heartPop); at(T_.HUG + 0.4, SFX.aww);
  // the button
  for (let k = 0; k < 4; k++) at(T_.TURN + 0.35 + k * 0.25, SFX.tiptoe); at(T_.YOINK - 0.1, SFX.whoosh, 0.3); at(T_.YOINK, SFX.shloop); at(T_.SHOW + 0.5, SFX.kiss); at(T_.SHOW + 0.6, SFX.snicker);
  at(T_.RUNOFF, SFX.tinyGib, 4); at(T_.CARD + 0.1, SFX.fanfare);
}
