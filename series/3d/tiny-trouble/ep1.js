//@END const END = 71.5, FREEZE = 99;
// =====================================================================
//  TINY TROUBLE, Part 1: WE SHRANK! Red & Blue in 3D (three.js, original)
//  Units: a tiny Red/Blue is ~2.2 tall; normal size is scale 20.
// =====================================================================
const BIG = 20;
scene.fog = null;
{ const c = document.createElement('canvas'); c.width = 4; c.height = 4; const g = c.getContext('2d'); g.fillStyle = '#fff1cf'; g.fillRect(0, 0, 4, 4);
  const tx = new T3.CanvasTexture(c); tx.colorSpace = T3.SRGBColorSpace; scene.background = tx; }
hemi.color.set('#ffffff'); hemi.groundColor.set('#e8c9a0'); hemi.intensity = 1.75;
sun.intensity = 2.1; scene.add(sun.target);
function texCanvas(w, h, draw, rep) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new T3.CanvasTexture(c); t.colorSpace = T3.SRGBColorSpace; t.anisotropy = 8;
  if (rep) { t.wrapS = t.wrapT = T3.RepeatWrapping; t.repeat.set(rep[0], rep[1]); } return t;
}
// ---------------------------------------------------------------- kitchen
const floorTex = texCanvas(256, 256, (g, w, h) => { g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h); g.fillStyle = '#bfe3ff'; g.fillRect(0, 0, w / 2, h / 2); g.fillRect(w / 2, h / 2, w / 2, h / 2);
  g.strokeStyle = 'rgba(90,120,160,.25)'; g.lineWidth = 3; g.strokeRect(0, 0, w, h); g.beginPath(); g.moveTo(w / 2, 0); g.lineTo(w / 2, h); g.moveTo(0, h / 2); g.lineTo(w, h / 2); g.stroke(); }, [20, 20]);
const floor = new T3.Mesh(new T3.PlaneGeometry(480, 480), new T3.MeshToonMaterial({ map: floorTex, gradientMap: GRAD })); floor.rotation.x = -PI / 2; floor.receiveShadow = true; scene.add(floor);
const wallM = mat('#ffe3a8');
function wall(x, z, w, h, ry) { const m = new T3.Mesh(new T3.BoxGeometry(w, h, 2), wallM); m.position.set(x, h / 2, z); m.rotation.y = ry; m.receiveShadow = true; scene.add(m); return m; }
wall(5, -60, 140, 160, 0); wall(-62, 10, 140, 160, PI / 2);
wall(72, -20, 80, 160, PI / 2); wall(72, 72, 56, 160, PI / 2); { const m = new T3.Mesh(new T3.BoxGeometry(2, 100, 26), wallM); m.position.set(72, 110, 32); scene.add(m); }
part(scene, box(1.2, 62, 1.2), '#ffffff', 0.3).position.set(71, 31, 19.4); part(scene, box(1.2, 62, 1.2), '#ffffff', 0.3).position.set(71, 31, 44.6); part(scene, box(1.2, 1.2, 26.4), '#ffffff', 0.3).position.set(71, 61.5, 32);
// skirting
for (const [x, z, w, ry] of [[5, -58.8, 140, 0], [-60.8, 10, 140, PI / 2]]) { const m = new T3.Mesh(new T3.BoxGeometry(w, 3, 0.6), mat('#ffffff')); m.position.set(x, 1.5, z); m.rotation.y = ry; scene.add(m); }
// counter + cabinets along the back wall, a fridge, a window
{ const g = new T3.Group(); g.position.set(-10, 0, -50); scene.add(g);
  part(g, box(90, 21, 18), '#7fe0c8', 0.35).position.y = 10.5;
  part(g, box(92, 2.4, 19.5), '#ffffff', 0.35).position.y = 22.2;
  for (let i = 0; i < 4; i++) { part(g, box(20, 15, 0.6), '#9cf0db', 0.25).position.set(-33.5 + i * 22.3, 11, 9.2); part(g, sph(0.8, 10), '#ffcf33', 0.2).position.set(-25 + i * 22.3, 15, 9.8); }
  const pot = part(g, cyl(4, 6, 16, 5), '#ff8a65', 0.3); pot.position.set(30, 26.4, 0);
  for (let i = 0; i < 5; i++) { const l = part(g, sph(3, 12), '#3fae4a', 0.3); l.position.set(30 + 3 * Math.cos(i * 1.3), 31 + i * 1.6, 2 * Math.sin(i * 1.3)); l.scale.set(1, 1.4, 1); }
  for (let i = 0; i < 3; i++) part(g, box(20, 14, 9), '#9cf0db', 0.3).position.set(-30 + i * 22, 62, -3); }
{ const f = new T3.Group(); f.position.set(55, 0, -46); scene.add(f);
  part(f, box(24, 80, 22), '#f4f7ff', 0.4).position.y = 40; part(f, box(1.2, 12, 1.6), '#b9c3d6', 0.25).position.set(-9, 52, 11.5); part(f, box(1.2, 18, 1.6), '#b9c3d6', 0.25).position.set(-9, 28, 11.5);
  for (const [x, y, c] of [[3, 58, '#ff4fa3'], [-2, 46, '#ffcf33'], [6, 40, '#1fd6c8']]) part(f, sph(1.6, 12), c, 0.2).position.set(x, y, 11.6); }
{ const win = new T3.Mesh(new T3.PlaneGeometry(46, 34), new T3.MeshBasicMaterial({ map: texCanvas(256, 190, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#4fb3ff'); gr.addColorStop(1, '#cdeeff'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    g.fillStyle = '#ffffff'; for (const [x, y, r] of [[60, 60, 22], [85, 55, 26], [110, 64, 18], [190, 110, 16], [210, 104, 20]]) { g.beginPath(); g.arc(x, y, r, 0, 2 * PI); g.fill(); }
    g.fillStyle = '#7fd65a'; g.beginPath(); g.ellipse(70, 200, 140, 50, 0, 0, 2 * PI); g.fill(); g.fillStyle = '#62b844'; g.beginPath(); g.ellipse(210, 205, 120, 45, 0, 0, 2 * PI); g.fill(); }) }));
  win.position.set(-12, 70, -58.9); scene.add(win);
  part(scene, box(50, 2.5, 2.5), '#ffffff', 0.3).position.set(-12, 53, -58); part(scene, box(50, 2.5, 2.5), '#ffffff', 0.3).position.set(-12, 87, -58);
  part(scene, box(2.5, 36, 2.5), '#ffffff', 0.3).position.set(-36, 70, -58); part(scene, box(2.5, 36, 2.5), '#ffffff', 0.3).position.set(12, 70, -58); part(scene, box(1.4, 34, 1.4), '#ffffff', 0.2).position.set(-12, 70, -58); }
// wall clock
{ const c = part(scene, cyl(6, 1.2, 28), '#ffffff', 0.35); c.rotation.x = PI / 2; c.position.set(40, 92, -58.5); }
// ---------------------------------------------------------------- the table + tablecloth
const Y_T = 19.15;
part(scene, box(44, 1.4, 28), '#c98b5a', 0.3).position.set(0, 18.3, 0);
for (const [x, z] of [[-20, -12], [20, -12], [-20, 12], [20, 12]]) part(scene, cyl(1.1, 17.6, 14), '#b8784a', 0.25).position.set(x, 8.8, z);
const clothTex = (rx, ry) => texCanvas(128, 128, (g, w, h) => { g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h); g.fillStyle = 'rgba(255,90,90,.75)'; g.fillRect(0, 0, w / 2, h); g.fillRect(w / 2, 0, w / 2, h / 2);
  g.fillStyle = 'rgba(255,60,60,.95)'; g.fillRect(0, 0, w / 2, h / 2); g.fillStyle = 'rgba(255,255,255,1)'; g.fillRect(w / 2, h / 2, w / 2, h / 2); }, [rx, ry]);
const clothTop = new T3.Mesh(new T3.BoxGeometry(44.6, 0.15, 28.6), new T3.MeshToonMaterial({ map: clothTex(11, 7), gradientMap: GRAD })); clothTop.position.set(0, 19.08, 0); clothTop.receiveShadow = true; scene.add(clothTop);
const flapF = new T3.Mesh(new T3.BoxGeometry(44.6, 6.6, 0.15), new T3.MeshToonMaterial({ map: clothTex(11, 1.65), gradientMap: GRAD })); flapF.position.set(0, 15.85, 14.35); flapF.castShadow = true; flapF.receiveShadow = true; scene.add(flapF);
for (const s of [-1, 1]) { const f = new T3.Mesh(new T3.BoxGeometry(0.15, 6.6, 28.6), new T3.MeshToonMaterial({ map: clothTex(7, 1.65), gradientMap: GRAD })); f.position.set(s * 22.35, 15.85, 0); f.castShadow = true; scene.add(f); }
// tabletop clutter
{ const p = part(scene, cyl(5, 0.5, 32), '#ffffff', 0.15); p.position.set(-10, 19.4, -4); const p2 = part(scene, cyl(3.6, 0.3, 32), '#e9f3ff', 0); p2.position.set(-10, 19.7, -4);
  const cup = part(scene, cyl(2.6, 6, 24, 2.9), '#ffcf33', 0.15); cup.position.set(14, 22.2, -5); const h = part(scene, o => new T3.TorusGeometry(1.6, 0.4 + o, 8, 16), '#ffcf33', 0.12); h.position.set(17.2, 22.4, -5);
  const ck = part(scene, cyl(2.4, 0.7, 20), '#d9964f', 0.15); ck.position.set(-3, 19.5, -8); for (let i = 0; i < 5; i++) part(ck, sph(0.35, 8), '#5a3320', 0).position.set(1.5 * Math.cos(i * 1.7), 0.35, 1.5 * Math.sin(i * 1.7)); }
// ---------------------------------------------------------------- chair + towel
const CH = V(-16, 0, 21), Y_S = 11.9;
part(scene, box(11, 1.2, 11), '#e3a15b', 0.25).position.set(CH.x, 11.3, CH.z);
for (const [dx, dz] of [[-4.8, -4.8], [4.8, -4.8], [-4.8, 4.8], [4.8, 4.8]]) part(scene, cyl(0.7, 10.7, 12), '#d18e48', 0.22).position.set(CH.x + dx, 5.35, CH.z + dz);
for (const [dx, dz] of [[-4.8, 0], [4.8, 0]]) part(scene, box(0.6, 0.6, 9.6), '#d18e48', 0.15).position.set(CH.x + dx, 4, CH.z + dz);
const towelTex = texCanvas(64, 128, (g, w, h) => { g.fillStyle = '#ffd23f'; g.fillRect(0, 0, w, h); g.fillStyle = '#ff6b6b'; for (let y = 10; y < h; y += 30) g.fillRect(0, y, w, 8); });
{ const t1 = new T3.Mesh(new T3.BoxGeometry(0.25, 12.2, 5.2), new T3.MeshToonMaterial({ map: towelTex, gradientMap: GRAD })); t1.position.set(CH.x + 5.65, 6.0, CH.z); t1.castShadow = true; scene.add(t1);
  const t2 = new T3.Mesh(new T3.BoxGeometry(3.2, 0.25, 5.2), new T3.MeshToonMaterial({ map: towelTex, gradientMap: GRAD })); t2.position.set(CH.x + 4.1, Y_S + 0.1, CH.z); scene.add(t2); }
// ---------------------------------------------------------------- floor props: spoon on a sugar cube, a book, a mug on its side
part(scene, box(1.4, 1.4, 1.4), '#ffffff', 0.12).position.set(-5, 0.7, 22.5);
const spoon = new T3.Group(); spoon.position.set(-5, 1.45, 22.5); scene.add(spoon);
{ const h = part(spoon, cap(0.32, 6.6), '#d6dde8', 0.1); h.rotation.x = PI / 2; h.position.z = 1.8;
  const b = part(spoon, sph(1.5, 20), '#d6dde8', 0.1); b.scale.set(1.15, 0.38, 1.4); b.position.set(0, 0.1, -3.4); }
const SP_REST = -0.42, SP_FLIP = 0.42;
part(scene, box(6, 2, 4.4), '#ffb347', 0.18).position.set(-5, 1, 30.8);
part(scene, box(5.6, 1.6, 4.5), '#fff6e0', 0).position.set(-4.85, 1, 30.8);
const MUG = V(-30, 0, 33);
const mug = new T3.Group(); mug.position.set(MUG.x, 4.5, MUG.z); mug.rotation.z = PI / 2; scene.add(mug);
{ const outer = new T3.Mesh(new T3.CylinderGeometry(4.5, 4.5, 10, 32, 1, true), new T3.MeshToonMaterial({ color: '#ff8fb1', gradientMap: GRAD, side: T3.DoubleSide })); outer.castShadow = true; outer.receiveShadow = true; mug.add(outer);
  const hull = new T3.Mesh(new T3.CylinderGeometry(4.75, 4.75, 10.1, 32, 1, true), outMat(INK)); mug.add(hull);
  const inner = new T3.Mesh(new T3.CylinderGeometry(4.15, 4.15, 9.9, 32, 1, true), new T3.MeshToonMaterial({ color: '#ffe3ec', gradientMap: GRAD, side: T3.BackSide })); inner.receiveShadow = true; mug.add(inner);
  const rim = part(mug, o => new T3.TorusGeometry(4.32, 0.25 + o, 8, 40), '#ff8fb1', 0.12); rim.rotation.x = PI / 2; rim.position.y = -5;
  const bot = part(mug, cyl(4.5, 0.4, 32), '#ff8fb1', 0.15); bot.position.y = 4.9;
  const hd = part(mug, o => new T3.TorusGeometry(2.4, 0.6 + o, 10, 20, PI), '#ff8fb1', 0.15); hd.position.set(-4.4, 0, 0); hd.rotation.set(0, PI / 2, PI / 2); }
// ---------------------------------------------------------------- the shrink ray (on the table)
const GAD = V(2, Y_T, 8);
const gad = new T3.Group(); gad.position.copy(GAD); scene.add(gad);
part(gad, box(6, 1.4, 4), '#8a4fff', 0.12).position.y = 0.7;
part(gad, box(6.2, 0.25, 4.2), '#ffcf33', 0.08).position.y = 1.45;
const dish = new T3.Group(); dish.position.set(0, 0.9, 2.0); gad.add(dish);
{ const d = part(dish, o => new T3.CylinderGeometry(1.7 + o, 0.45 + o, 1.6, 24, 1, true), '#c9d1e0', 0.08, INK, { mat: new T3.MeshToonMaterial({ color: '#c9d1e0', gradientMap: GRAD, side: T3.DoubleSide }) });
  d.rotation.x = PI / 2; d.position.z = 0.8; part(dish, sph(0.45, 14), '#ff4fd8', 0.06).position.z = 0.5; }
const ant = part(gad, cyl(0.08, 2.2, 6), '#6d7280', 0.04); ant.position.set(-2.3, 2.6, -1.4); part(ant, sph(0.35, 10), '#ff4fd8', 0.05).position.y = 1.2;
const BTNS = {};
for (const [k, x, c] of [['shrink', -0.6, '#ff3b5c'], ['grow', 2.1, '#3ee06a']]) {
  const g = new T3.Group(); g.position.set(x, 1.55, 0.2); gad.add(g); part(g, cyl(0.85, 0.2, 20), '#3a3546', 0.06).position.y = 0.1;
  const d = new T3.Group(); g.add(d); const m = part(d, o => new T3.SphereGeometry(0.68 + o, 20, 10, 0, 2 * PI, 0, PI / 2), c, 0.07); m.position.y = 0.2; m.scale.y = 0.8;
  const lab = new T3.Mesh(new T3.PlaneGeometry(1.8, 0.5), new T3.MeshBasicMaterial({ map: labelTex([k.toUpperCase()], 256, 72, '#ffcf33', '#2a2433', 58), })); lab.rotation.x = -PI / 2; lab.position.set(x, 1.6, 1.55); gad.add(lab);
  BTNS[k] = { g, d, m, c };
}
const screenTex = { ready: labelTex(['READY'], 256, 110, '#1c2b22', '#5dff6a', 70), low: labelTex(['LOW BATTERY'], 256, 110, '#2b1c1c', '#ff4040', 44), off: labelTex([''], 256, 110, '#15151a', '#15151a', 40) };
const screenM = new T3.MeshBasicMaterial({ map: screenTex.ready }); const scr3 = new T3.Mesh(new T3.PlaneGeometry(2.3, 1.0), screenM); scr3.rotation.x = -PI / 2; scr3.position.set(0.75, 1.6, -1.3); gad.add(scr3);
const btnWorld = k => { gad.updateMatrixWorld(true); const v = V(0, 0.45, 0); BTNS[k].d.localToWorld(v); return v; };
// beams
function makeBeam(col) { const m = new T3.Mesh(new T3.CylinderGeometry(1, 0.3, 1, 24, 1, true), new T3.MeshBasicMaterial({ color: col, transparent: true, opacity: 0.55, blending: T3.AdditiveBlending, depthWrite: false, side: T3.DoubleSide }));
  scene.add(m); m.visible = false; return m; }
const beamS = makeBeam('#ff4fd8'), beamG = makeBeam('#5dff6a');
function setBeam(m, from, to, r0, r1, a) { if (a <= 0) { m.visible = false; return; } m.visible = true; const d = to.clone().sub(from), L = d.length();
  m.geometry.dispose(); m.geometry = new T3.CylinderGeometry(r1, r0, L, 24, 1, true); m.position.copy(from).add(d.multiplyScalar(0.5)); m.quaternion.setFromUnitVectors(V(0, 1, 0), to.clone().sub(from).normalize()); m.material.opacity = 0.6 * a; }

// ---------------------------------------------------------------- the cat (original: a chunky orange house cat)
function makeCat() {
  const c = {}, OR = '#ffa043', WH = '#fff6e6';
  c.root = new T3.Group(); scene.add(c.root);
  c.pivot = new T3.Group(); c.pivot.position.set(0, 5.2, -3.6); c.root.add(c.pivot);
  c.body = new T3.Group(); c.body.position.set(0, 0, 3.6); c.pivot.add(c.body);
  const b = part(c.body, sph(3.2, 28), OR, 0.18); b.scale.set(1, 0.85, 1.7); b.position.y = 0.9;
  for (let i = 0; i < 3; i++) { const s = part(c.body, o => new T3.TorusGeometry(2.6, 0.32 + o, 6, 18, PI * 0.9), '#e07a22', 0); s.position.set(0, 1.0, -2.6 + i * 1.9); s.rotation.set(0, PI / 2, PI * 0.05); s.scale.set(1, 1.05, 1.2); }
  part(c.body, sph(2.1, 18), WH, 0.15).position.set(0, 0.4, 4.1);
  c.head = new T3.Group(); c.head.position.set(0, 3.0, 5.6); c.body.add(c.head);
  const hd = part(c.head, sph(3.0, 28), OR, 0.18); hd.scale.set(1.08, 0.95, 1);
  for (const s of [-1, 1]) { const e = part(c.head, cone(1.15, 2.1, 12), OR, 0.15); e.position.set(s * 1.7, 2.5, -0.2); e.rotation.z = -s * 0.35; part(e, cone(0.6, 1.2, 10), '#ff9fb6', 0).position.set(0, -0.15, 0.45); }
  c.eyes = [];
  for (const s of [-1, 1]) { const e = new T3.Group(); e.position.set(s * 1.15, 0.45, 2.55); c.head.add(e);
    part(e, sph(0.72, 18), '#9be84a', 0.1).scale.z = 0.6; const p = part(e, sph(0.5, 10), '#1a1a22', 0); p.scale.set(0.32, 1.25, 0.5); p.position.z = 0.32;
    part(e, sph(0.17, 8), '#ffffff', 0).position.set(0.22, 0.3, 0.42); c.eyes.push(e); }
  for (const s of [-1, 1]) part(c.head, sph(0.95, 16), WH, 0.1).position.set(s * 0.55, -0.85, 2.45);
  part(c.head, sph(0.38, 12), '#ff7aa0', 0.08).position.set(0, -0.3, 2.95);
  for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { const w = new T3.Mesh(new T3.CylinderGeometry(0.04, 0.04, 2.8, 4), mat('#2a2433')); w.rotation.z = PI / 2 + s * (i - 1) * 0.18; w.position.set(s * 2.4, -0.75 + (i - 1) * 0.28, 2.6); c.head.add(w); }
  c.mouth = part(c.head, sph(0.8, 14), '#5a1f24', 0); c.mouth.position.set(0, -1.35, 2.5); c.mouth.scale.set(1.2, 0.7, 0.5);
  c.fangs = []; for (const s of [-1, 1]) { const f = part(c.head, cone(0.16, 0.5, 6), '#ffffff', 0); f.rotation.x = PI; f.position.set(s * 0.45, -1.0, 2.85); c.fangs.push(f); }
  c.tongue = part(c.head, cap(0.32, 0.6), '#ff7aa0', 0.06); c.tongue.rotation.z = PI / 2;
  c.legs = [];
  for (const [x, z] of [[1.6, 3.6], [-1.6, 3.6], [1.6, -3.6], [-1.6, -3.6]]) { const g = new T3.Group(); g.position.set(x, 0, z); c.body.add(g);
    part(g, cap(0.8, 3.6), OR, 0.15).position.y = -2.4; const p = part(g, sph(0.95, 14), WH, 0.12); p.position.set(0, -4.55, 0.25); p.scale.set(1, 0.7, 1.2); c.legs.push(g); }
  c.tail = []; let par = c.body; for (let i = 0; i < 7; i++) { const g = new T3.Group(); g.position.set(0, i ? 0 : 1.6, i ? -1.1 : -5.0); par.add(g);
    part(g, sph(0.7 - i * 0.03, 12), i === 6 ? WH : OR, 0.12).position.z = -0.55; c.tail.push(g); par = g; }
  return c;
}
const cat = makeCat();
function catPose(c, p, t) {
  c.root.visible = !p.hidden;
  c.root.position.set(p.x, (p.y || 0) - (p.crouch || 0) * 1.3, p.z); c.root.rotation.set(0, p.yaw || 0, 0);
  c.pivot.rotation.x = -(p.rear || 0);
  c.head.rotation.set(p.hp || 0, p.hy || 0, p.hr || 0);
  const ph = p.walk || 0, amp = p.amp ?? (p.walk ? 0.55 : 0);
  const cr = p.crouch || 0;
  c.legs.forEach((g, i) => { const front = i < 2, off = [0, PI, PI, 0][i];
    let a = amp * Math.sin(ph + off) + (front ? cr * 0.5 : -cr * 0.5);
    if (!front) a += (p.rear || 0); else a -= (p.frontUp || 0);
    g.rotation.set(-a, 0, 0); g.scale.set(1, 1, 1); });
  if (p.reach) { const g = c.legs[0]; g.rotation.x = -(p.reach * 1.5) - (p.frontUp || 0); g.scale.y = 1 + p.reach * 0.35; }
  if (p.tuck) c.legs.forEach((g, i) => g.rotation.x = i < 2 ? -0.9 : 0.9);
  c.tail.forEach((g, i) => { g.rotation.set(i ? 0.25 + 0.12 * Math.sin(t * 3 + i * 0.7) * (p.tailFast ? 3 : 1) : -0.9 + (p.rear || 0) * 0.5, 0.18 * Math.sin(t * 2.2 + i * 0.6) * (p.tailFast ? 2.5 : 1), 0); });
  const es = p.eyes === 'narrow' ? 0.35 : p.eyes === 'wide' ? 1.3 : 1; c.eyes.forEach(e => e.scale.set(p.eyes === 'wide' ? 1.15 : 1, es, 1));
  c.mouth.visible = !!p.hiss; c.fangs.forEach(f => f.visible = !!p.hiss);
  c.tongue.visible = p.lick > 0; if (p.lick > 0) c.tongue.position.set(-1.2 + 2.4 * p.lick, -1.15, 2.75);
  c.root.scale.setScalar(p.s || 1);
}
const catHead = () => { const v = V(0, 0, 0); cat.head.getWorldPosition(v); return v; };

// ---------------------------------------------------------------- characters
const red = makeStick(RED_C); addCrown(red);
const blue = makeStick(BLUE_C);

// ---------------------------------------------------------------- helpers for motion
const yawTo = (dx, dz) => Math.atan2(dx, dz);
function path(t, keys) {          // keys: [[t,x,y,z],...]; returns {x,y,z,yaw,moving}
  if (t <= keys[0][0]) return { x: keys[0][1], y: keys[0][2], z: keys[0][3], moving: false, yaw: null };
  for (let i = 0; i < keys.length - 1; i++) { const a = keys[i], b = keys[i + 1];
    if (t <= b[0]) { const k = (t - a[0]) / (b[0] - a[0]); return { x: lerp(a[1], b[1], k), y: lerp(a[2], b[2], k), z: lerp(a[3], b[3], k), moving: true, yaw: yawTo(b[1] - a[1], b[3] - a[3]) }; } }
  const e = keys[keys.length - 1]; return { x: e[1], y: e[2], z: e[3], moving: false, yaw: null };
}
function hop(t, t0, t1, A, B, h) { const k = clamp((t - t0) / (t1 - t0)); return { x: lerp(A[0], B[0], k), y: lerp(A[1], B[1], k) + h * 4 * k * (1 - k), z: lerp(A[2], B[2], k), k }; }
const RUN = (base, t, f = 16, amp = 1) => { const q = walkP(base, t * f, amp); q.lean = (q.lean || 0) + 0.18 * amp; q.a = q.a.map(a => [a[0] * 1.4, a[1], a[2] + 0.5]); return q; };
const SNEAK = (base, t) => { const q = walkP(base, t * 9, 0.6); q.lean = 0.35; q.a = [[0.9, 0.3, 1.6], [0.9, 0.3, 1.6]]; q.y = (q.y || 0) - 0.15; return q; };
function climbP(base, t, sp = 9) { const s = Math.sin(t * sp), c2 = Math.cos(t * sp);
  return Object.assign({}, base, { ground: false, a: [[2.7 + 0.35 * s, 0.25, 0.5 + 0.4 * Math.max(0, s)], [2.7 - 0.35 * s, 0.25, 0.5 + 0.4 * Math.max(0, -s)]],
    l: [[0.7 + 0.5 * c2, 0.15, 1.3], [0.7 - 0.5 * c2, 0.15, 1.3]], lean: 0.12 }); }
const SIT = (o) => Object.assign(PS({ ground: false, y: -0.85, a: [[0.2, 0.5, 0.3], [0.2, 0.5, 0.3]], l: [[1.5, 0.25, 0.1], [1.5, 0.25, 0.1]] }), o);
const growK = (t, t0, t1) => Math.exp(Math.log(BIG) * sm((t - t0) / (t1 - t0)));

// ---------------------------------------------------------------- timeline
const T_ = { POKE: 2.75, ZAP: 3.05, SH0: 3.35, SH1: 4.55, TINY: 4.7, UP: 7.6, PLAN: 10.6, LEG: 12.2, SLIDE: 14.45, BUMP: 14.95, IDEA: 16.2, SET: 17.5, JUMP: 19.9, FLIP: 20.5, LAND: 21.8,
  THUMP: 23.6, CATIN: 24.0, KITTY: 26.6, CROUCH: 27.5, RUN: 28.25, POUNCE: 29.3, DIVE: 29.9, CLAND: 30.2, PAW: 30.5, WHIS: 33.6, CATGO: 35.0, SNEAK: 36.2, REAR: 37.0, TOWEL: 39.0, TOP: 41.0,
  FACE: 41.1, RUNC: 42.6, CLIMB: 43.0, OVER: 45.4, TRUN: 46.0, CJUMP: 47.2, PUSH: 49.6, SWAT: 52.2, GBEAM: 52.45, GR0: 52.65, GR1: 53.8, HISS: 53.5, CFLEE: 54.0, HOPD: 54.8, BACK: 55.8,
  NOWME: 57.8, PRESS: 59.9, LOW: 60.75, DEAD: 62.3, WHAT: 62.45, PEEK: 64.3, LICK: 65.6, CARD: 67.4 };
function gadState(t) {
  const spin = seg(t, T_.SWAT + 0.03, T_.SWAT + 0.3, outBack) * PI / 2;
  return { spin, slide: seg(t, T_.SWAT + 0.03, T_.SWAT + 0.3) * 0.0 };
}
function setWorld(t) {
  const gs = gadState(t); gad.rotation.y = gs.spin;
  BTNS.shrink.d.position.y = -0.18 * bump(t, T_.POKE - 0.05, T_.POKE + 0.05, T_.POKE + 0.4);
  BTNS.grow.d.position.y = -0.18 * (seg(t, T_.PUSH + 1.6, T_.PUSH + 2.4) * (1 - seg(t, T_.SWAT + 0.1, T_.SWAT + 0.3)) + bump(t, T_.PRESS + 0.35, T_.PRESS + 0.5, T_.PRESS + 0.9));
  const glow = t > T_.TINY && t < T_.DEAD ? 0.35 + 0.35 * Math.sin(t * 7) : 0;
  BTNS.grow.m.material = mat('#3ee06a', { emissive: '#3ee06a', emissiveIntensity: Math.round(glow * 10) / 10 });
  screenM.map = t > T_.DEAD ? screenTex.off : t > T_.LOW ? (Math.floor(t * 5) % 2 ? screenTex.low : screenTex.off) : screenTex.ready;
  // spoon catapult
  let sa = SP_REST; if (t > T_.FLIP) sa = lerp(SP_REST, SP_FLIP, seg(t, T_.FLIP, T_.FLIP + 0.12, outBack));
  spoon.rotation.x = sa;
  // beams
  gad.updateMatrixWorld(true); const from = V(0, 0, 0.9); dish.localToWorld(from);
  const sa1 = bump(t, T_.ZAP, T_.ZAP + 0.08, T_.SH0 + 0.35);
  setBeam(beamS, from, V(2.5, 22, 20), 0.5, 14, sa1);
  const ga = bump(t, T_.GBEAM, T_.GBEAM + 0.06, T_.GR0 + 0.4);
  setBeam(beamG, from, V(7.6, 20.4, 8.5), 0.5, 2.6, ga);
}

// ---------------------------------------------------------------- Red
const RED_N = V(-1.6, 0, 19), BLUE_N = V(6.6, 0, 19.6), BLUE_T = V(1.7, 0, 19.7);
const LEG = V(-11.15, 0, 16.0), BOWL = V(-5, 0.55, 19.4), SEAT_R = V(-15, Y_S, 20.5);
function redPose(t) {
  let q;
  if (t < T_.SH0) {                     // normal size, curious, then the poke
    q = PS({ x: RED_N.x, z: RED_N.z, s: BIG, yaw: 0.25, face: 'o', hp: 0.15 });
    if (t > 0.9) { q.yaw = lerp(0.25, -0.1, seg(t, 0.9, 1.4)); q.face = 'sly'; }
    if (t > T_.POKE - 1.15) q.yaw = lerp(q.yaw, PI + 0.15, seg(t, T_.POKE - 1.15, T_.POKE - 0.8));
    if (t > T_.POKE - 0.75) { const k = seg(t, T_.POKE - 0.75, T_.POKE - 0.1); const tg = btnWorld('shrink').add(V(0, 0.4 + 2 * (1 - seg(t, T_.POKE - 0.25, T_.POKE)), 0));
      q = Object.assign(q, { lean: 0.42 * k, hp: 0.5 * k, ikA: [null, tg], face: 'grin' }); if (k < 1) q.ikA = null, q.a = [[0.1, 0.18, 0.2], [0.1 + 1.0 * k, 0.18, 0.4]]; }
    if (t > T_.ZAP) { q.ikA = null; q.lean = 0; q.face = 'shock'; q.a = [[0.3, 1.2, 0.6], [0.3, 1.2, 0.6]]; q.yaw = lerp(PI + 0.15, 0.2, seg(t, T_.ZAP, T_.ZAP + 0.25)); }
    return q;
  }
  if (t < T_.TINY) { const s = BIG / growK(t, T_.SH0, T_.SH1); return PS({ x: RED_N.x, z: RED_N.z, s, yaw: 0.2, face: 'scream', a: [[0.4, 1.4, 0.4], [0.4, 1.4, 0.4]], hr: 0.3 * Math.sin(t * 30) }); }
  if (t < T_.LEG) {
    q = PS({ x: RED_N.x, z: RED_N.z, face: 'shock', yaw: 0.0, a: [[0.3, 1.0, 0.5], [0.3, 1.0, 0.5]] });
    if (t > 5.6) { q.hy = 0.6 * Math.sin((t - 5.6) * 3); q.hp = -0.3; }
    if (t > T_.UP) { q.yaw = PI * 0.95; q.hp = -0.6; q.face = 'o'; q.hy = 0; q.a = STAND.a; }
    if (t > T_.PLAN) { q.yaw = lerp(PI * 0.95, 0.6, seg(t, T_.PLAN, T_.PLAN + 0.3)); q.hp = 0; q.face = 'grin'; const s = seg(t, T_.PLAN + 0.2, T_.PLAN + 0.5); q.a = [[0.4, 0.5, 0.3 + 1.8 * s], [0.4, 0.5 + 0.8 * s, 0.3 + 2.0 * s]]; q.lean = -0.1 * s; }
    return q;
  }
  if (t < T_.SLIDE) {
    const p = path(t, [[T_.LEG, RED_N.x, 0, RED_N.z], [T_.LEG + 1.0, LEG.x + 0.9, 0, LEG.z + 0.2]]);
    if (p.moving) return RUN(PS({ x: p.x, z: p.z, yaw: p.yaw, face: 'grin' }), t);
    const k = seg(t, T_.LEG + 1.1, T_.SLIDE - 0.1);
    return climbP(PS({ x: LEG.x + 0.9, z: LEG.z + 0.2, y: -0.1 + 2.6 * k, yaw: yawTo(-1, -0.3), face: 'strain' }), t, 10);
  }
  if (t < T_.BUMP) { const k = seg(t, T_.SLIDE, T_.BUMP, inQ); return Object.assign(climbP(PS({ x: LEG.x + 0.9, z: LEG.z + 0.2, y: 2.5 - 2.6 * k - 0.85 * k, yaw: yawTo(-1, -0.3), face: 'scream' }), 0), { a: [[2.9, 0.3, 0.2], [2.9, 0.3, 0.2]] }); }
  if (t < T_.SET + 0.1) {
    q = SIT({ x: LEG.x + 1.2, z: LEG.z + 0.8, yaw: 0.4, face: t < T_.BUMP + 0.9 ? 'dizzy' : 'flat' });
    if (t > T_.IDEA + 0.6) { q = mixP(q, PS({ x: LEG.x + 1.2, z: LEG.z + 0.8, yaw: 0.9, face: 'o' }), seg(t, T_.IDEA + 0.6, T_.IDEA + 1.0)); }
    return q;
  }
  if (t < T_.FLIP) {
    const p = path(t, [[T_.SET + 0.1, LEG.x + 1.2, 0, LEG.z + 0.8], [T_.SET + 1.1, BOWL.x - 0.3, 0, BOWL.z + 1.6], [T_.SET + 1.5, BOWL.x, BOWL.y, BOWL.z]]);
    if (p.moving) return walkP(PS({ x: p.x, z: p.z, y: p.y, yaw: p.yaw, face: 'happy' }), t * 13, 0.9);
    q = PS({ x: BOWL.x, y: BOWL.y, z: BOWL.z, yaw: 0.6, face: 'grin', a: [[0.3, 0.4, 2.2], [2.9, 0.2, 0.1]] });
    if (t > T_.JUMP) q.face = 'o';
    return q;
  }
  if (t < T_.LAND) {
    const h = hop(t, T_.FLIP + 0.05, T_.LAND, [BOWL.x, BOWL.y, BOWL.z], [SEAT_R.x, SEAT_R.y, SEAT_R.z], 9);
    return { x: h.x, y: h.y - 1.0 * (1 - h.k) * 0, z: h.z, rx: -2 * PI * sm(h.k), ground: false, yaw: -1.2, a: [[2.8, 0.7, 0.2], [2.8, 0.7, 0.2]], l: [[0.4, 0.3, 0.6], [0.1, 0.3, 0.3]], face: 'scream' };
  }
  if (t < T_.WHIS) {
    q = PS({ x: SEAT_R.x, y: SEAT_R.y, z: SEAT_R.z, yaw: 0.5, face: 'cheer', a: [[0.3, 2.7, 0.2], [0.3, 2.7, 0.2]] });
    const land = Math.max(0, Math.sin((t - T_.LAND) * 12) * Math.exp(-(t - T_.LAND) * 6)); q.l = [[0.5 * land, 0.1, 1.0 * land], [0.5 * land, 0.1, 1.0 * land]];
    if (t > T_.THUMP) { q.face = 'o'; q.a = STAND.a; q.yaw = lerp(0.5, 1.3, seg(t, T_.THUMP, T_.THUMP + 0.4)); }
    if (t > T_.RUN) { q.face = 'fear'; q.yaw = -0.6; q.a = [[1.4, 0.3, 2.0], [1.4, 0.3, 2.0]]; }
    return q;
  }
  if (t < T_.TOP) {                      // whistles and waves, then backs away from the cat
    q = PS({ x: SEAT_R.x, y: SEAT_R.y, z: SEAT_R.z, yaw: -0.9, face: 'whistle' });
    const w = Math.sin(t * 14); q.a = [[0.3, 2.4 + 0.4 * w, 0.4], [0.3, 2.4 - 0.4 * w, 0.4]];
    if (t > T_.CATGO + 0.6) { q.face = 'fear'; q.yaw = lerp(-0.9, -1.4, seg(t, T_.CATGO + 0.6, T_.CATGO + 1.2)); q.a = [[0.5, 0.6, 0.8], [0.5, 0.6, 0.8]]; }
    if (t > T_.REAR + 0.4) { const p = path(t, [[T_.REAR + 0.4, SEAT_R.x, Y_S, SEAT_R.z], [T_.REAR + 1.6, -12.9, Y_S, 18.6]]); q.x = p.x; q.z = p.z; if (p.moving) q = walkP(q, t * 10, 0.6); q.yaw = -1.4; q.face = 'scream'; }
    return q;
  }
  if (t < T_.RUNC) { q = PS({ x: -12.9, y: Y_S, z: 18.6, yaw: -1.35, face: 'scream', a: [[0.6, 1.3, 0.5], [0.6, 1.3, 0.5]], lean: -0.15 }); if (t > T_.FACE + 0.6) { q.yaw = -2.2; q.a = [[1.2, 0.4, 0.4], [0.3, 0.2, 0.3]]; } return q; }
  if (t < T_.OVER) {
    if (t < T_.CLIMB) { const h = hop(t, T_.RUNC, T_.CLIMB, [-12.9, Y_S, 18.6], [-13.2, 12.3, 15.0], 1.5); return climbP(PS({ x: h.x, y: h.y, z: h.z, yaw: PI, face: 'scream' }), t, 12); }
    const k = seg(t, T_.CLIMB, T_.OVER, x => x); return climbP(PS({ x: -13.2, y: lerp(12.3, 17.9, k), z: 15.0, yaw: PI, face: 'strain' }), t, 12);
  }
  if (t < T_.TRUN) { const k = seg(t, T_.OVER, T_.TRUN); return PS({ x: -13.2, y: lerp(17.9, Y_T, k) + 0.8 * Math.sin(k * PI), z: lerp(15.0, 12.6, k), yaw: PI, rx: -0.6 * Math.sin(k * PI), face: 'strain', ground: k > 0.9 }); }
  const SIDE_R = V(5.9, Y_T, 8.7);
  if (t < T_.SWAT) {
    const p = path(t, [[T_.TRUN, -13.2, Y_T, 12.6], [T_.PUSH - 0.6, 6.2, Y_T, 12.6], [T_.PUSH, SIDE_R.x, Y_T, SIDE_R.z]]);
    if (p.moving) return RUN(PS({ x: p.x, y: p.y, z: p.z, yaw: p.yaw, face: t > T_.CJUMP + 1.0 ? 'scream' : 'strain' }), t, 18);
    q = PS({ x: SIDE_R.x, y: Y_T, z: SIDE_R.z, yaw: -PI / 2, face: 'happy' });
    if (t > T_.PUSH + 0.9) { const tg = btnWorld('grow').add(V(0.25, 0.2, 0.25)); q = Object.assign(q, { lean: 0.35, ikA: [tg, tg.clone().add(V(0, 0, -0.4))], face: 'strain', l: [[0.4, 0.05, 0.4], [-0.35, 0.05, 0.1]] }); }
    return q;
  }
  const GPOS = V(7.4, Y_T, 8.6);
  if (t < T_.HOPD) {
    const st = path(t, [[T_.SWAT, SIDE_R.x, Y_T, SIDE_R.z], [T_.SWAT + 0.25, GPOS.x, Y_T, GPOS.z]]);
    const s = t < T_.GR0 ? 1 : growK(t, T_.GR0, T_.GR1);
    q = PS({ x: st.x, y: Y_T, z: st.z, yaw: -PI / 2, s, face: t < T_.GR0 ? 'shock' : 'scream', a: [[0.5, 1.4, 0.4], [0.5, 1.4, 0.4]], hr: t > T_.GR0 && t < T_.GR1 ? 0.25 * Math.sin(t * 28) : 0 });
    if (t > T_.GR1) { q.face = 'shock'; q.yaw = lerp(-PI / 2, 0, seg(t, T_.GR1 + 0.2, T_.HOPD)); q.hp = 0.4; q.a = [[0.2, 0.4, 0.3], [0.2, 0.4, 0.3]]; }
    return q;
  }
  const FLOOR_R = V(5.5, 0, 22.5), PRESS_R = V(4.2, 0, 17.6);
  if (t < T_.BACK) { const h = hop(t, T_.HOPD, T_.BACK - 0.2, [GPOS.x, Y_T, GPOS.z], [FLOOR_R.x, 0, FLOOR_R.z], 9); return PS({ x: h.x, y: h.y, z: h.z, s: BIG, yaw: 0, face: 'grin', ground: false, a: [[0.4, 1.5, 0.3], [0.4, 1.5, 0.3]], l: [[0.7, 0.15, 1.2], [0.4, 0.15, 0.8]] }); }
  if (t < T_.NOWME) { const f = seg(t, T_.BACK, T_.BACK + 0.3); return PS({ x: FLOOR_R.x, z: FLOOR_R.z, s: BIG, yaw: 0, face: 'laugh', a: [[0.3, 1.5 * f + 0.2, 2.4 * f + 0.2], [0.3, 1.5 * f + 0.2, 2.4 * f + 0.2]], lean: -0.08 * f, hr: 0.08 * Math.sin(t * 9) }); }
  if (t < T_.PRESS) { const k = seg(t, T_.NOWME, T_.NOWME + 0.5); const p = path(t, [[T_.NOWME + 0.6, FLOOR_R.x, 0, FLOOR_R.z], [T_.PRESS - 0.2, PRESS_R.x, 0, PRESS_R.z]]);
    q = PS({ x: p.x, z: p.z, s: BIG, yaw: lerp(0, PI, k), face: 'o', hp: 0.45 * k }); if (p.moving) q = walkP(q, t * 9, 0.5); return q; }
  q = PS({ x: PRESS_R.x, z: PRESS_R.z, s: BIG, yaw: PI, face: 'happy', hp: 0.5 });
  if (t < T_.LOW + 0.2) { const k = seg(t, T_.PRESS, T_.PRESS + 0.35); const tg = btnWorld('grow').add(V(0, 0.4 + 2.5 * (1 - seg(t, T_.PRESS + 0.3, T_.PRESS + 0.45)), 0)); q.lean = 0.45 * k; q.ikA = k > 0.6 ? [null, tg] : null; if (!q.ikA) q.a = [[0.1, 0.18, 0.2], [0.1 + 1.3 * k, 0.18, 0.4]]; }
  else { q.face = t < T_.WHAT ? 'o' : 'flat'; q.a = [[0.3, 0.4, 0.4], [0.6, 0.3, 2.3]]; q.lean = 0.2; q.hr = t > T_.WHAT ? 0.2 : 0;
    if (t > T_.CARD) { q.yaw = lerp(PI, 0.3, seg(t, T_.CARD, T_.CARD + 0.5)); q.lean = 0; q.hp = 0.1; q.face = 'flat'; q.a = [[0.3, 0.5, 0.4], [0.5, 0.4, 2.4]]; } }
  return q;
}
// ---------------------------------------------------------------- Blue
const BOOK = V(-5, 2.0, 30.8), HANDLE = V(-5, 2.75, 25.9), INMUG = V(-31.5, 0.38, 32.5), TOWEL = V(-9.55, 0, 21.2);
function bluePose(t) {
  let q;
  if (t < T_.SH0) {
    q = PS({ x: BLUE_N.x, z: BLUE_N.z, s: BIG, yaw: -0.2, face: 'happy', a: [[0.3, 0.3, 0.3], [-0.5, 1.2, 0.3]], hp: 0.1, hy: -0.5 });
    if (t > 1.0) { q.face = 'angry'; q.hy = 0; q.a = [[0.3, 0.3, 0.3], [0.5, 0.35, 2.3 + 0.25 * Math.sin(t * 12)]]; q.yaw = -0.45; }
    if (t > T_.POKE - 0.2) { q.face = 'scream'; q.a = [[1.3, 0.3, 0.2], [1.3, 0.3, 0.2]]; q.lean = 0.15; }
    if (t > T_.ZAP) { q.face = 'shock'; q.a = [[0.3, 1.3, 0.6], [0.3, 1.3, 0.6]]; q.lean = 0; }
    return q;
  }
  if (t < T_.TINY) { const s = BIG / growK(t, T_.SH0, T_.SH1); return PS({ x: BLUE_N.x, z: BLUE_N.z, s, yaw: -0.35, face: 'scream', a: [[0.4, 1.4, 0.4], [0.4, 1.4, 0.4]], hr: -0.3 * Math.sin(t * 30) }); }
  if (t < T_.SET) {
    const bp = path(t, [[5.7, BLUE_N.x, 0, BLUE_N.z], [6.4, BLUE_T.x, 0, BLUE_T.z]]);
    q = PS({ x: bp.x, z: bp.z, yaw: -0.3, face: 'scream', a: [[0.6, 1.2, 0.5], [0.6, 1.2, 0.5]] });
    if (bp.moving) q = RUN(Object.assign(q, { yaw: bp.yaw }), t, 18);
    if (t > 6.5) { q.face = 'shock'; q.hy = -0.6 * Math.sin((t - 6.5) * 3); q.a = [[0.2, 0.6, 0.4], [0.2, 0.6, 0.4]]; }
    if (t > T_.UP) { q.yaw = PI * 1.05; q.hp = -0.6; q.face = 'o'; q.hy = 0; q.a = [[0.2, 0.3, 0.3], [2.6, 0.4, 0.1]]; }
    if (t > T_.PLAN) { q.yaw = -0.5; q.hp = 0; q.face = 'flat'; q.a = STAND.a; }
    const p = path(t, [[T_.LEG + 0.2, BLUE_T.x, 0, BLUE_T.z], [T_.LEG + 1.4, -0.5, 0, 21.0]]);
    if (t > T_.LEG + 0.2) { q.x = p.x; q.z = p.z; q.yaw = p.moving ? p.yaw : -1.2; q.face = p.moving ? 'flat' : 'o'; if (p.moving) q = walkP(q, t * 12, 0.8); }
    if (t > T_.BUMP + 0.1 && t < T_.IDEA) { q.face = 'flat'; q.ikA = [headWorld(blue).add(V(-0.25, 0.05, 0.2)), null]; q.hp = 0.25; }
    if (t > T_.IDEA) { q.face = 'grin'; q.yaw = lerp(-1.2, -2.4, seg(t, T_.IDEA, T_.IDEA + 0.3)); q.a = [[0.3, 0.2, 0.2], [1.5, 0.2, 0.0]]; q.ikA = null; }
    return q;
  }
  if (t < T_.JUMP) {
    const p = path(t, [[T_.SET, -0.5, 0, 21.0], [T_.SET + 1.4, -2.0, 0, 31.8], [T_.SET + 1.8, -4.0, 0, 33.6]]);
    if (p.moving) return walkP(PS({ x: p.x, z: p.z, yaw: p.yaw, face: 'happy' }), t * 13, 0.9);
    const h = hop(t, T_.SET + 1.9, T_.SET + 2.3, [-4.0, 0, 33.6], [BOOK.x, BOOK.y, BOOK.z + 0.8], 1.5);
    return PS({ x: h.x, y: h.y, z: h.z, yaw: PI, face: 'grin', l: h.k < 1 ? [[0.8, 0.1, 1.4], [0.8, 0.1, 1.4]] : STAND.l });
  }
  if (t < T_.FLIP + 0.2) { const h = hop(t, T_.JUMP, T_.FLIP, [BOOK.x, BOOK.y, BOOK.z + 0.8], [HANDLE.x, HANDLE.y, HANDLE.z], 3.2);
    return PS({ x: h.x, y: h.y, z: h.z, yaw: PI, face: 'cheer', ground: h.k > 0.95, a: [[2.6, 0.5, 0.2], [2.6, 0.5, 0.2]], l: [[1.0, 0.1, 1.6], [1.0, 0.1, 1.6]] }); }
  const HD = V(-5, 0.65, 26.0);
  if (t < T_.CATIN + 0.4) {
    q = PS({ x: HD.x, y: lerp(HANDLE.y, HD.y, seg(t, T_.FLIP, T_.FLIP + 0.12)), z: HD.z, yaw: PI, face: t > T_.FLIP + 0.3 ? 'cheer' : 'o', hp: -0.4, a: [[0.3, 2.7, 0.2], [0.3, 2.7, 0.2]] });
    if (t > T_.FLIP + 0.1 && t < T_.LAND) { q.yaw = lerp(PI, PI * 1.25, seg(t, T_.FLIP, T_.LAND)); q.hp = -0.6; }
    if (t > T_.LAND + 1.0) { const h = hop(t, T_.LAND + 1.0, T_.LAND + 1.4, [HD.x, HD.y, HD.z], [-1.5, 0, 27.5], 1.0); q.x = h.x; q.y = h.y; q.z = h.z; q.yaw = 0; q.hp = 0; q.face = 'happy'; q.a = STAND.a; }
    if (t > T_.THUMP) { q.face = 'o'; q.yaw = lerp(0, 1.2, seg(t, T_.THUMP + 0.4, T_.THUMP + 0.8)); q.a = [[0.4, 0.6, 0.6], [0.4, 0.6, 0.6]]; q.hr = 0.08 * Math.sin(t * 20) * (Math.abs(t - T_.THUMP - 0.6) < 1 ? 1 : 0); }
    return q;
  }
  if (t < T_.RUN) {
    q = PS({ x: -1.5, z: 27.5, yaw: 1.3, face: 'fear', a: [[0.6, 0.5, 1.2], [0.6, 0.5, 1.2]], hp: -0.2 });
    if (t > T_.KITTY) { q.face = 'happy'; q.a = [[0.3, 0.3, 0.3], [1.4, 0.4, 0.6 + 0.6 * Math.sin(t * 10)]]; }
    if (t > T_.CROUCH + 0.4) { q.face = 'scream'; q.a = [[0.6, 1.3, 0.5], [0.6, 1.3, 0.5]]; }
    return q;
  }
  if (t < T_.SNEAK) {
    const p = path(t, [[T_.RUN, -1.5, 0, 27.5], [T_.RUN + 0.5, -1.0, 0, 34.5], [T_.RUN + 0.9, -12, 0, 34], [T_.DIVE, -24.2, 0, 33]]);
    if (p.moving) return RUN(PS({ x: p.x, z: p.z, yaw: p.yaw, face: 'scream' }), t, 20, 1.2);
    if (t < T_.DIVE + 0.5) { const h = hop(t, T_.DIVE, T_.DIVE + 0.5, [-24.2, 0, 33], [INMUG.x, INMUG.y, INMUG.z], 1.6);
      return { x: h.x, y: h.y, z: h.z, yaw: -PI / 2, ground: false, rx: 1.0 * Math.sin(h.k * PI), a: [[2.9, 0.3, 0.1], [2.9, 0.3, 0.1]], l: [[0.2, 0.1, 0.4], [0.1, 0.1, 0.2]], face: 'scream' }; }
    q = PS({ x: INMUG.x - 0.8, y: INMUG.y, z: INMUG.z, yaw: PI / 2, face: 'scream', a: [[1.1, 0.5, 1.8], [1.1, 0.5, 1.8]], lean: -0.25, l: [[0.4, 0.2, 0.9], [0.4, 0.2, 0.9]] });
    if (t > T_.WHIS + 0.8) { q.face = 'o'; q.lean = 0; q.a = STAND.a; q.l = STAND.l; }
    return q;
  }
  if (t < T_.TOWEL) {
    const p = path(t, [[T_.SNEAK, INMUG.x - 0.8, INMUG.y, INMUG.z], [T_.SNEAK + 0.6, -24.0, 0, 33.6], [T_.SNEAK + 1.9, -10.0, 0, 31.0], [T_.TOWEL, TOWEL.x + 0.15, 0, TOWEL.z]]);
    if (p.moving) return SNEAK(PS({ x: p.x, y: p.y, z: p.z, yaw: p.yaw, face: 'sly' }), t);
    return PS({ x: TOWEL.x, z: TOWEL.z, yaw: -PI / 2, face: 'sly' });
  }
  if (t < T_.TOP) { const k = seg(t, T_.TOWEL, T_.TOP - 0.2, x => x);
    if (t < T_.TOP - 0.2) return climbP(PS({ x: TOWEL.x + 0.45, y: lerp(0, 10.4, k), z: TOWEL.z, yaw: -PI / 2, face: 'strain' }), t, 11);
    const h = hop(t, T_.TOP - 0.2, T_.TOP, [TOWEL.x + 0.45, 10.4, TOWEL.z], [-11.2, Y_S, TOWEL.z], 1.2); return PS({ x: h.x, y: h.y, z: h.z, yaw: -PI / 2, face: 'strain', ground: h.k > 0.9 }); }
  if (t < T_.RUNC) {
    const p = path(t, [[T_.TOP, -11.2, Y_S, TOWEL.z], [T_.TOP + 0.5, -11.2, Y_S, 18.2]]);
    q = PS({ x: p.x, y: Y_S, z: p.z, yaw: -1.3, face: 'scream', a: [[0.6, 1.3, 0.5], [0.6, 1.3, 0.5]] }); if (p.moving) q = walkP(q, t * 12, 0.7);
    if (t > T_.FACE + 0.6) { q.yaw = -2.4; q.face = 'scream'; q.a = [[1.6, 0.3, 0.3], [0.3, 0.3, 0.3]]; }
    return q;
  }
  if (t < T_.OVER) {
    if (t < T_.CLIMB) { const h = hop(t, T_.RUNC, T_.CLIMB, [-11.2, Y_S, 18.2], [-11.0, 12.3, 15.0], 1.5); return climbP(PS({ x: h.x, y: h.y, z: h.z, yaw: PI, face: 'scream' }), t + 0.3, 12); }
    const k = seg(t, T_.CLIMB, T_.OVER - 0.15, x => x); return climbP(PS({ x: -11.0, y: lerp(12.3, 17.9, k), z: 15.0, yaw: PI, face: 'strain' }), t + 0.3, 12);
  }
  if (t < T_.TRUN) { const k = seg(t, T_.OVER - 0.15, T_.TRUN); return PS({ x: -11.0, y: lerp(17.9, Y_T, k) + 0.8 * Math.sin(k * PI), z: lerp(15.0, 12.4, k), yaw: PI, rx: -0.6 * Math.sin(k * PI), face: 'strain', ground: k > 0.9 }); }
  const SIDE_B = V(5.9, Y_T, 7.3);
  if (t < T_.SWAT) {
    const p = path(t, [[T_.TRUN, -11.0, Y_T, 12.4], [T_.PUSH - 0.7, 6.0, Y_T, 12.4], [T_.PUSH - 0.1, SIDE_B.x, Y_T, SIDE_B.z]]);
    if (p.moving) return RUN(PS({ x: p.x, y: p.y, z: p.z, yaw: p.yaw, face: 'strain' }), t + 0.2, 18);
    q = PS({ x: SIDE_B.x, y: Y_T, z: SIDE_B.z, yaw: -PI / 2, face: 'grin', a: [[0.3, 0.3, 0.3], [1.4, 0.3, 0.1]] });
    if (t > T_.PUSH + 0.9) { const tg = btnWorld('grow').add(V(0.25, 0.2, -0.3)); q = Object.assign(q, { lean: 0.35, ikA: [tg.clone().add(V(0, 0, 0.35)), tg], face: 'strain', l: [[0.4, 0.05, 0.4], [-0.35, 0.05, 0.1]] }); }
    return q;
  }
  const TB = V(11.5, Y_T, 3.2);
  if (t < T_.GR1 + 0.3) { const h = hop(t, T_.SWAT + 0.03, T_.SWAT + 0.8, [SIDE_B.x, Y_T, SIDE_B.z], [TB.x, Y_T, TB.z], 2.2);
    if (h.k < 1) return { x: h.x, y: h.y, z: h.z, yaw: -1, ground: false, rx: -2 * PI * h.k, rz: 0.5, a: [[2.8, 0.8, 0.2], [2.8, 0.8, 0.2]], l: [[0.5, 0.4, 0.6], [0.2, 0.4, 0.3]], face: 'scream' };
    return SIT({ x: TB.x, y: Y_T - 0.85, z: TB.z, yaw: -0.8, face: 'dizzy' }); }
  const EDGE = V(8.2, Y_T, 12.4);
  if (t < T_.NOWME) {
    if (t < T_.BACK + 0.6) return mixP(SIT({ x: TB.x, y: Y_T - 0.85, z: TB.z, yaw: -0.8, face: 'shock' }), PS({ x: TB.x, y: Y_T, z: TB.z, yaw: -0.4, face: 'shock', hp: -0.5 }), seg(t, T_.GR1 + 0.4, T_.GR1 + 0.9));
    const p = path(t, [[T_.BACK + 0.6, TB.x, Y_T, TB.z], [T_.NOWME - 0.1, EDGE.x, Y_T, EDGE.z]]);
    q = PS({ x: p.x, y: Y_T, z: p.z, yaw: p.moving ? p.yaw : 0, face: 'happy' }); if (p.moving) q = RUN(q, t, 16); return q;
  }
  q = PS({ x: EDGE.x, y: Y_T, z: EDGE.z, yaw: 0, hp: -0.45, face: 'cheer' });
  if (t < T_.PRESS + 0.6) { const j = Math.abs(Math.sin((t - T_.NOWME) * 9)); q.y = Y_T + 0.7 * j; q.a = [[0.3, 2.6 + 0.3 * Math.sin(t * 18), 0.2], [0.3, 2.6 - 0.3 * Math.sin(t * 18), 0.2]]; q.l = [[0.3 * j, 0.1, 0.6 * j], [0.3 * j, 0.1, 0.6 * j]]; }
  else if (t < T_.WHAT) { q.face = 'o'; q.hp = -0.2; q.yaw = 2.8; q.a = STAND.a; }
  else { q.face = 'scream'; q.yaw = 0; q.hp = -0.45; q.a = [[0.4, 1.5, 0.5], [0.4, 1.5, 0.5]]; q.hr = 0.06 * Math.sin(t * 30); if (t > T_.CARD) { q.face = 'angry'; q.a = [[0.4, 0.3, 2.4], [0.4, 0.3, 2.4]]; q.hr = 0; } }
  return q;
}
// ---------------------------------------------------------------- the cat's moves
const CAT_REAR = V(-27.2, 0, 20.4);
function catState(t) {
  const H = { hidden: true };
  if (t < T_.CATIN) return H;
  if (t < T_.CROUCH) { const p = path(t, [[T_.CATIN, 80, 0, 31], [T_.CROUCH - 0.3, 15, 0, 31]]); return { x: p.x, z: p.z, yaw: -PI / 2, walk: t * 5.2, hy: p.moving ? 0 : 0.2, eyes: 'normal' }; }
  if (t < T_.POUNCE) { const c = seg(t, T_.CROUCH, T_.CROUCH + 0.4); return { x: 15, z: 31, yaw: -PI / 2, crouch: c, eyes: t > T_.CROUCH + 0.5 ? 'wide' : 'narrow', tailFast: true, hp: 0.1, walk: t * 30, amp: 0.05 * c }; }
  if (t < T_.CLAND) { const h = hop(t, T_.POUNCE, T_.CLAND, [15, 0, 31], [-17.5, 0, 32.4], 9); return { x: h.x, y: h.y, z: h.z, yaw: -PI / 2, rear: 0.25 * Math.sin(h.k * PI) - 0.1, frontUp: 0.6, eyes: 'wide', tuck: h.k > 0.2 && h.k < 0.8 }; }
  if (t < T_.CATGO) {
    const r = t > T_.PAW ? 0.55 + 0.25 * Math.sin((t - T_.PAW) * 6) : 0;
    const q = { x: -17.5, z: 32.4, yaw: -PI / 2, crouch: 0.55, reach: r * (t < T_.WHIS + 0.6 ? 1 : 1 - seg(t, T_.WHIS + 0.6, T_.WHIS + 1.0)), eyes: 'wide', hp: 0.25, tailFast: true };
    if (t > T_.WHIS + 0.5) { q.hy = 0.9 * seg(t, T_.WHIS + 0.5, T_.WHIS + 0.9); q.hp = -0.4; q.eyes = 'normal'; }
    return q;
  }
  if (t < T_.REAR) { const p = path(t, [[T_.CATGO, -17.5, 0, 32.4], [T_.CATGO + 1.2, -31, 0, 26], [T_.REAR, CAT_REAR.x, 0, CAT_REAR.z]]);
    return { x: p.x, z: p.z, yaw: p.moving ? p.yaw : PI / 2, walk: t * 6, hp: -0.3, eyes: 'narrow' }; }
  if (t < T_.CJUMP) {
    const k = seg(t, T_.REAR, T_.REAR + 0.7), k2 = seg(t, T_.FACE, T_.FACE + 0.4);
    const q = { x: CAT_REAR.x + 1.4 * k2, z: CAT_REAR.z, yaw: PI / 2, rear: 0.78 * k + 0.12 * k2, frontUp: 0.55 * k, hp: 0.35 * k + 0.25 * k2, eyes: t > T_.FACE ? 'wide' : 'narrow', hiss: t > T_.FACE + 0.1 && t < T_.FACE + 1.3, tailFast: true };
    if (t > T_.CLIMB + 0.4) { q.hy = -0.6; q.reach = 0.5 + 0.4 * Math.sin((t - T_.CLIMB) * 7); q.yaw = PI / 2 - 0.5; q.hiss = false; q.eyes = 'narrow'; }
    return q;
  }
  if (t < T_.CJUMP + 1.0) { const h = hop(t, T_.CJUMP, T_.CJUMP + 1.0, [CAT_REAR.x + 1.4, 0, CAT_REAR.z], [-15, Y_T, 5], 8); return { x: h.x, y: h.y, z: h.z, yaw: PI / 2 - 0.3, rear: 0.3 * Math.sin(h.k * PI), frontUp: 0.5, tuck: h.k > 0.2 && h.k < 0.8, eyes: 'wide' }; }
  if (t < T_.HISS) { const p = path(t, [[T_.CJUMP + 1.3, -15, Y_T, 5], [T_.SWAT - 0.3, -6.6, Y_T, 7.6]]);
    const q = { x: p.x, y: Y_T, z: p.z, yaw: PI / 2, walk: t * 5, amp: p.moving ? 0.5 : 0, eyes: 'narrow', hp: 0.1 };
    if (t > T_.SWAT - 0.25) { q.reach = bump(t, T_.SWAT - 0.25, T_.SWAT, T_.SWAT + 0.5) * 1.1; q.crouch = 0.3; }
    return q; }
  if (t < T_.CFLEE) return { x: -6.6, y: Y_T, z: 7.6, yaw: PI / 2, hiss: true, eyes: 'wide', crouch: 0.6, tailFast: true, hp: -0.25 };
  if (t < T_.CFLEE + 0.9) { const h = hop(t, T_.CFLEE, T_.CFLEE + 0.9, [-6.6, Y_T, 7.6], [-2, 0, 34], 6); return { x: h.x, y: h.y, z: h.z, yaw: 0.4, tuck: true, eyes: 'wide' }; }
  if (t < T_.CFLEE + 2.6) { const p = path(t, [[T_.CFLEE + 0.9, -2, 0, 34], [T_.CFLEE + 2.6, 90, 0, 34]]); return { x: p.x, z: p.z, yaw: PI / 2, walk: t * 9, amp: 0.8, eyes: 'wide', tailFast: true }; }
  if (t < T_.PEEK) return H;
  const k = seg(t, T_.PEEK + 0.2, T_.PEEK + 1.0);
  return { x: 79 - 2.5 * k, z: 14.5 + 1.2 * k, yaw: -PI / 2 + 0.62, hp: 0.15, hr: -0.25 * k, eyes: 'narrow', lick: t > T_.LICK && t < T_.LICK + 1.0 ? seg(t, T_.LICK, T_.LICK + 1.0, x => x) : 0, crouch: 0.2 };
}

// ---------------------------------------------------------------- camera
const O = (tg, d, yaw, pitch) => { const y = yaw * PI / 180, p = pitch * PI / 180; return [[tg[0] + d * Math.sin(y) * Math.cos(p), tg[1] + d * Math.sin(p), tg[2] + d * Math.cos(y) * Math.cos(p)], tg]; };
const K = (t, tg, d, yaw, pitch, fov) => [t, ...O(tg, d, yaw, pitch), fov];
const CAMK = [
  K(0.0, [3, 23, 14], 118, 8, 6, 46), K(2.4, [3, 23, 14], 108, 6, 6, 46),
  K(2.45, [1, 25, 12], 36, 150, 16, 42), K(3.05, [1, 25, 12], 34, 150, 16, 42),
  K(3.1, [2.3, 22, 19], 74, 0, 4, 46), K(4.55, [2.3, 1.3, 19.4], 10, 4, 4, 50),
  K(4.65, [0.6, 1.4, 19.4], 9.0, 8, 3, 50), K(7.55, [0.3, 1.4, 19.5], 7.8, 14, 3, 50),
  [7.6, [0.3, 1.0, 34], [0.3, 3.0, 20], 46], [8.9, [0.3, 1.0, 34], [0.3, 17.5, 14], 46],
  K(8.95, [3.4, 20.7, 8.2], 8.5, 30, 14, 46), K(10.5, [3.4, 20.7, 8.2], 7.5, 30, 14, 46),
  K(10.55, [0.4, 1.5, 19.6], 8.0, 14, 4, 48), K(12.15, [0.4, 1.5, 19.6], 7.6, 14, 4, 48),
  K(12.2, [-8.0, 2.0, 17.4], 10, 40, 8, 48), K(16.3, [-10.0, 2.2, 16.8], 8.5, 40, 8, 48),
  K(16.35, [-2.5, 1.5, 20.5], 9, 55, 10, 48), K(17.55, [-2.5, 1.5, 20.5], 8.6, 55, 10, 48),
  K(17.6, [-5, 1.8, 25], 22, 75, 14, 50), K(19.8, [-5, 1.8, 25], 21, 75, 14, 50),
  K(19.85, [-9.5, 6.5, 22], 27, -10, 10, 54), K(21.95, [-10, 7.5, 21.5], 26, -10, 10, 54),
  K(22.0, [-14.5, 13.2, 20.5], 10, 85, 10, 46), K(23.55, [-14.5, 13.2, 20.5], 9.5, 85, 10, 46),
  [23.6, [-9, 2.3, 26.2], [20, 4.5, 31], 50], [27.4, [-9, 2.3, 26.2], [8, 4.5, 31], 50],
  K(27.45, [-1.5, 1.6, 27.5], 6.5, 100, 6, 46), K(28.2, [-1.5, 1.6, 27.5], 6.2, 100, 6, 46),
  [28.25, [-2.2, 2.0, 27.0], [15, 6, 31], 46], [29.25, [-2.2, 2.0, 27.0], [15, 6, 31], 46],
  K(29.3, [-14, 4.5, 32], 34, 5, 8, 54), K(30.45, [-21, 4, 32.5], 30, 5, 8, 54),
  [30.5, [-34.4, 2.5, 32.0], [-25, 3.0, 33.2], 62], [33.55, [-34.4, 2.5, 32.0], [-25, 3.0, 33.2], 62],
  K(33.6, [-15, 13, 20.5], 10, -70, 8, 48), K(35.55, [-15, 13, 20.5], 9.5, -70, 8, 48),
  K(35.6, [-21, 7, 24], 31, 22, 10, 54), K(38.95, [-19, 7, 24], 30, 22, 10, 54),
  K(39.0, [-10, 5.5, 21.2], 12, 62, 6, 50), K(41.05, [-10, 10.5, 21.2], 12, 62, 6, 50),
  K(41.1, [-17.5, 14, 19.5], 19, 58, 5, 50), K(42.55, [-17.5, 14, 19.5], 18, 58, 5, 50),
  K(42.6, [-12, 15.5, 14.8], 14, 18, 6, 50), K(45.95, [-12, 18.2, 14.8], 14, 18, 6, 50),
  K(46.0, [-4, 20, 9], 24, 12, 24, 50), K(49.55, [0, 20, 9], 22, 18, 24, 50),
  K(49.6, [4.6, 20.5, 8], 9.5, 68, 14, 46), K(52.15, [4.6, 20.5, 8], 9, 68, 14, 46),
  K(52.2, [4.6, 20.5, 8], 9, 68, 14, 46), K(53.9, [5, 28, 9], 108, 18, 8, 50),
  K(54.0, [5, 26, 12], 112, 10, 6, 50), K(57.75, [5, 26, 15], 104, 10, 6, 50),
  [57.8, [9.2, 20.3, -1.5], [6.5, 31, 22], 64], [59.85, [9.2, 20.3, -1.0], [6.5, 31, 22], 64],
  K(59.9, [2.5, 23, 9], 26, 168, 22, 44), K(62.4, [2.5, 23, 9], 24, 168, 22, 44),
  K(62.45, [8.2, 20.4, 12.4], 7, 10, 8, 46), K(64.25, [8.2, 20.4, 12.4], 6.6, 10, 8, 46),
  [64.3, [50, 6, 40], [70, 7.5, 20], 40], [67.35, [52, 6, 38], [70, 7.5, 20], 40],
  K(67.4, [5, 26, 12], 112, 8, 6, 46), K(END, [5, 26, 12], 118, 8, 6, 46),
];
function camAt(t) {
  let i = 0; while (i < CAMK.length - 1 && CAMK[i + 1][0] <= t) i++;
  const a = CAMK[i], b = CAMK[Math.min(i + 1, CAMK.length - 1)];
  const k = b[0] - a[0] < 0.1 ? 0 : sm((t - a[0]) / (b[0] - a[0]));
  const pos = V(...a[1]).lerp(V(...b[1]), k), tg = V(...a[2]).lerp(V(...b[2]), k), fov = lerp(a[3], b[3], k);
  const dist = pos.distanceTo(tg);
  let sh = 0; for (const [t0, s] of [[T_.ZAP, 0.03], [T_.BUMP, 0.02], [T_.THUMP, 0.05], [T_.THUMP + 0.6, 0.05], [T_.THUMP + 1.2, 0.06], [T_.CLAND, 0.05], [T_.FACE, 0.04], [T_.CJUMP + 1.0, 0.04], [T_.SWAT, 0.03], [T_.GR0, 0.04], [T_.BACK - 0.2, 0.05]]) if (t > t0) sh += s * Math.exp(-(t - t0) * 8);
  pos.x += sh * dist * Math.sin(t * 61); pos.y += sh * dist * Math.cos(t * 53);
  cam.position.copy(pos); cam.fov = fov; cam.updateProjectionMatrix(); cam.lookAt(tg);
  // shadows follow the shot
  const size = clamp(dist * Math.tan(fov * PI / 360) * 1.6, 8, 90);
  sun.target.position.copy(tg); sun.position.copy(tg).add(V(-0.45, 1, 0.55).normalize().multiplyScalar(size * 3));
  Object.assign(sun.shadow.camera, { left: -size, right: size, top: size, bottom: -size, near: 0.5, far: size * 7 }); sun.shadow.camera.updateProjectionMatrix();
  sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.02 * size / 10;
}
const scr = v => { const p = v.clone().project(cam); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H]; };

// ---------------------------------------------------------------- 2D extras
function sparkles(c, t, t0, t1, n = 10, r = 120) { if (t < t0 || t > t1) return; const k = (t - t0) / (t1 - t0);
  for (let i = 0; i < n; i++) { const a = i / n * 2 * PI + t * 4, rr = r * (0.3 + 0.7 * hash(i)) * (1 - k * 0.5); star(c[0] + rr * Math.cos(a), c[1] + rr * Math.sin(a), 9 + 6 * Math.sin(t * 20 + i), i % 2 ? '#ff7ad1' : '#fff3a0', a); } }
function flash(t, t0, col = '255,255,255', d = 0.35) { if (t < t0 || t > t0 + d) return; ctx.fillStyle = `rgba(${col},${0.5 * (1 - (t - t0) / d)})`; ctx.fillRect(0, 0, W, H); }

// ---------------------------------------------------------------- one frame
function frame(T) {
  const t = Math.min(T, END);
  if (glc.width !== cv.width || glc.height !== cv.height) R3.setSize(cv.width, cv.height, false);
  setWorld(t);
  catPose(cat, catState(t), t);
  applyPose(red, redPose(t)); applyPose(blue, bluePose(t));
  camAt(t);
  R3.render(scene, cam);
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(glc, 0, 0, cv.width, cv.height);
  ctx.setTransform(SC, 0, 0, SC, 0, 0);
  const hb = scr(headWorld(blue)), hr = scr(headWorld(red)), hc = scr(catHead());
  // ---- the accident
  bigText('BLUE BUILT A', W / 2, 96, t, 0.05, T_.ZAP, 54);
  bigText('SHRINK RAY...', W / 2, 160, t, 0.2, T_.ZAP, 62, '#ff7ad1');
  bubble("DON'T TOUCH IT,\nRED!", hb, t, 0.9, T_.POKE - 0.25, { dx: 90, dy: 60, size: 28 });
  bubble('RED, NO!!!', hb, t, T_.POKE - 0.2, T_.ZAP + 0.2, { dx: 60, dy: 60, size: 32 });
  flash(t, T_.ZAP, '255,140,230', 0.4);
  burst('ZAP!', [W / 2, 330], t, T_.ZAP, T_.ZAP + 0.8, '#ff7ad1', 62);
  sparkles(hr, t, T_.SH0, T_.SH1 + 0.2); sparkles(hb, t, T_.SH0, T_.SH1 + 0.2);
  // ---- tiny
  bigText('WE SHRANK!!!', W / 2, 150, t, T_.TINY + 0.2, T_.UP - 0.1, 68);
  bigText('THE GROW BUTTON...', W / 2, 760, t, T_.UP + 1.2, T_.PLAN - 0.1, 46, '#5dff6a');
  bigText('IS UP THERE!', W / 2, 822, t, T_.UP + 1.5, T_.PLAN - 0.1, 50);
  bubble('I GOT THIS!', hr, t, T_.PLAN + 0.2, T_.LEG + 0.3, { dy: -110, size: 34 });
  bubble('WHEEE—', hr, t, T_.SLIDE, T_.BUMP + 0.05, { dx: 80, dy: -90, size: 30 });
  burst('BONK!', [clamp(hr[0] + 60, 140, 400), hr[1] - 40], t, T_.BUMP, T_.BUMP + 0.6, '#ff8a80', 44);
  if (t > T_.BUMP && t < T_.BUMP + 0.9) dizzy2(hr, t);
  if (t > T_.IDEA && t < T_.IDEA + 1.4) { const s = outBack(seg(t, T_.IDEA, T_.IDEA + 0.25, x => x)); lightbulb(hb[0], hb[1] - 80, s * 1.3); }
  bubble('CATAPULT!', hb, t, T_.IDEA + 0.3, T_.SET + 0.6, { dx: 30, dy: -120, size: 34 });
  burst('BOING!', [W / 2 - 40, 640], t, T_.FLIP, T_.FLIP + 0.7, '#7ec8ff', 50);
  bubble('WOOHOO!', hr, t, T_.LAND + 0.1, T_.THUMP - 0.1, { dy: -110, size: 34 });
  // ---- the cat
  burst('THUMP...', [W / 2, 280], t, T_.THUMP, T_.THUMP + 0.55, '#ffcf33', 40);
  burst('THUMP...', [W / 2 + 30, 300], t, T_.THUMP + 0.6, T_.THUMP + 1.15, '#ffcf33', 44);
  bigText('UH OH...', W / 2, 150, t, T_.CATIN + 1.0, T_.KITTY, 68, '#ff8a80');
  bubble('...nice kitty?', hb, t, T_.KITTY + 0.9, T_.RUN - 0.05, { dy: -110, size: 32 });
  bubble('AAAAH!', hb, t, T_.RUN + 0.3, T_.DIVE, { dy: -100, size: 34 });
  burst('POUNCE!', [W / 2, 300], t, T_.CLAND, T_.CLAND + 0.6, '#ffa043', 46);
  bubble('HELP!!!', hb, t, T_.PAW + 0.6, T_.WHIS, { dx: -60, dy: -110, size: 34 });
  bubble('HEY, KITTY!\nOVER HERE!', hr, t, T_.WHIS + 0.2, T_.CATGO + 0.6, { dy: -130, size: 30 });
  bubble('shhh...', hb, t, T_.SNEAK + 0.8, T_.SNEAK + 2.2, { dy: -100, size: 28 });
  burst('MEOW!!!', [clamp(hc[0], 160, 380), hc[1] - 130], t, T_.FACE + 0.1, T_.FACE + 0.9, '#ffa043', 50);
  bubble('RUN!!!', hr, t, T_.FACE + 0.6, T_.CLIMB, { dx: 60, dy: -110, size: 38 });
  bubble('CLIMB!!!', hb, t, T_.CLIMB + 0.3, T_.CLIMB + 1.5, { dx: 50, dy: -110, size: 32 });
  burst('THUD!', [W / 2, 330], t, T_.CJUMP + 1.0, T_.CJUMP + 1.6, '#ffa043', 46);
  bubble('PUSH THE\nGROW BUTTON!', hb, t, T_.PUSH + 0.1, T_.PUSH + 1.4, { dx: -40, dy: -130, size: 28 });
  bubble("IT'S STUCK!!!", hr, t, T_.PUSH + 1.5, T_.SWAT, { dx: -30, dy: -110, size: 30 });
  burst('SWAT!', [W / 2 - 60, 380], t, T_.SWAT, T_.SWAT + 0.6, '#ffa043', 48);
  flash(t, T_.GBEAM, '150,255,160', 0.4);
  if (t > T_.GR0 && t < T_.GR1 + 0.3) sparkles(hr, t, T_.GR0, T_.GR1 + 0.3, 12, 160);
  burst('HISSSS!', [clamp(hc[0], 160, 380), hc[1] - 90], t, T_.HISS, T_.HISS + 0.7, '#ffa043', 42);
  bubble("I'M BACK,\nBABY!", hr, t, T_.BACK + 0.15, T_.NOWME, { dy: -150, size: 34 });
  bubble('NOW ME!!!', hb, t, T_.NOWME + 0.2, T_.PRESS + 0.6, { dy: -110, size: 36 });
  burst('BEEP BEEP', [W / 2, 280], t, T_.LOW, T_.DEAD, '#ff5a4f', 38);
  bigText('LOW BATTERY', W / 2, 150, t, T_.LOW + 0.1, T_.WHAT, 56, '#ff5a4f');
  bubble('...WHAT?!', hb, t, T_.WHAT + 0.1, T_.PEEK, { dy: -110, size: 38 });
  bubble('uh oh...', hr, t, T_.CARD + 0.3, END + 1, { dx: -60, dy: -90, size: 30 });
  bigText('BLUE IS STILL', W / 2, 110, t, T_.PEEK + 0.3, T_.CARD, 52);
  bigText('TINY...', W / 2, 176, t, T_.PEEK + 0.5, T_.CARD, 64, '#7ec8ff');
  bigText('AND THE CAT KNOWS.', W / 2, 840, t, T_.LICK + 0.2, T_.CARD, 38, '#ffa043');
  bigText('PART 2:', W / 2, 96, t, T_.CARD + 0.2, END + 1, 46);
  bigText('THE BATTERY HUNT', W / 2, 156, t, T_.CARD + 0.35, END + 1, 52, '#5dff6a');
  bigText('FOLLOW SO YOU', W / 2, 800, t, T_.CARD + 0.9, END + 1, 40, '#fffdf6');
  bigText("DON'T MISS IT!", W / 2, 852, t, T_.CARD + 1.0, END + 1, 40, '#fffdf6');
}

//@SOUND
Object.assign(SFX, {
  zap: (T, dur = 0.5) => { tone(T, 1800, dur, { f2: 300, type: 'sawtooth', gain: 0.12, lp: 4000 }); tone(T, 900, dur, { f2: 2400, type: 'square', gain: 0.05, lp: 3000 }); noise(T, dur, { f: 3000, f2: 800, q: 2, gain: 0.25 }); },
  shrink: (T, dur) => { tone(T, 900, dur, { f2: 2400, type: 'triangle', gain: 0.12 }); for (let k = 0; k < dur; k += 0.06) tone(T + k, 1400 + 1800 * k / dur, 0.05, { type: 'square', gain: 0.03 }); },
  grow: (T, dur) => { tone(T, 1600, dur, { f2: 120, type: 'sawtooth', gain: 0.14, lp: 1600 }); tone(T, 800, dur, { f2: 70, type: 'triangle', gain: 0.18 }); noise(T, dur, { type: 'lowpass', f: 900, f2: 200, gain: 0.3, a: 0.2 }); },
  meow: (T, k = 1) => { tone(T, 520 * k, 0.55, { f2: 760 * k, type: 'sawtooth', gain: 0.1, lp: 2200, a: 0.06 }); tone(T + 0.25, 760 * k, 0.4, { f2: 430 * k, type: 'sawtooth', gain: 0.1, lp: 1800 }); },
  bigMeow: T => { tone(T, 260, 0.9, { f2: 430, type: 'sawtooth', gain: 0.2, lp: 1400, a: 0.08 }); tone(T + 0.4, 430, 0.7, { f2: 210, type: 'sawtooth', gain: 0.2, lp: 1200 }); noise(T, 1.0, { type: 'lowpass', f: 700, gain: 0.2, a: 0.1 }); },
  catHiss: (T, dur = 0.8) => { noise(T, dur, { type: 'highpass', f: 3000, gain: 0.35, a: 0.03 }); noise(T, dur, { f: 1800, q: 1, gain: 0.2 }); },
  purr: (T, dur) => { for (let k = 0; k < dur; k += 0.045) noise(T + k, 0.035, { type: 'lowpass', f: 260, gain: 0.35 }); },
  catStep: T => { tone(T, 70, 0.25, { f2: 40, gain: 0.55 }); noise(T, 0.15, { type: 'lowpass', f: 300, gain: 0.45 }); },
  climb: (T, dur) => { for (let k = 0; k < dur; k += 0.11) noise(T + k, 0.05, { f: 2200 + Math.random() * 600, q: 2, gain: 0.08 }); },
  powerDown: T => { tone(T, 600, 1.2, { f2: 60, type: 'sawtooth', gain: 0.12, lp: 1400 }); },
  lowBeep: T => tone(T, 1250, 0.12, { type: 'square', gain: 0.07, lp: 4000 }),
  tinyGib: (T, n = 4) => { for (let i = 0; i < n; i++) tone(T + i * 0.075, 1100 * (0.85 + 0.4 * Math.random()), 0.06, { type: 'triangle', gain: 0.07, f2: 1300 * (0.9 + 0.4 * Math.random()) }); },
  bigGib: (T, n = 4) => { for (let i = 0; i < n; i++) tone(T + i * 0.1, 300 * (0.85 + 0.35 * Math.random()), 0.09, { type: 'triangle', gain: 0.12, f2: 340 * (0.9 + 0.3 * Math.random()) }); },
  wobble: (T, dur) => { for (let k = 0; k < dur; k += 0.08) tone(T + k, 400 + 200 * Math.sin(k * 30), 0.07, { type: 'triangle', gain: 0.05 }); },
});
function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => fn(T0 + t, ...a);
  // music: curious bounce -> big-world wonder -> chase drums -> bounce for the ending
  music(T0, 0, T_.ZAP, 1.0, 112); arp(T0, 0, END, 0.8, 112);
  music(T0, T_.TINY + 0.5, T_.THUMP, 0.9, 112);
  music(T0, T_.RUN, T_.WHIS, 1.0, 140); battleDrums(T0, T_.RUN, T_.WHIS, 140);
  music(T0, T_.FACE + 0.5, T_.SWAT, 1.0, 140); battleDrums(T0, T_.FACE + 0.5, T_.SWAT, 140);
  music(T0, T_.BACK, T_.LOW, 1.1, 112); music(T0, T_.CARD, END, 1.0, 112);
  // the accident
  at(0.1, SFX.pop); at(0.95, SFX.bigGib, 5); at(T_.POKE - 0.25, SFX.bigGib, 3); at(T_.POKE, SFX.click); at(T_.ZAP, SFX.zap, 0.6); at(T_.SH0, SFX.shrink, T_.SH1 - T_.SH0); at(T_.SH0, SFX.tinyGib, 6);
  at(T_.TINY + 0.2, SFX.boom); at(T_.TINY + 0.3, SFX.tinyGib, 5); at(T_.UP, SFX.whoosh, 0.6); at(T_.UP + 1.2, SFX.shimmer, 1.2); at(T_.PLAN + 0.2, SFX.tinyGib, 4);
  for (let k = 0; k < 6; k++) at(T_.LEG + k * 0.16, SFX.tiptoe); at(T_.LEG + 1.1, SFX.climb, 1.2); at(T_.SLIDE, SFX.slideDown, 0.5); at(T_.BUMP, SFX.thud); at(T_.BUMP + 0.15, SFX.tweet);
  at(T_.BUMP + 0.5, SFX.raspberry); at(T_.IDEA, SFX.ding); at(T_.IDEA + 0.3, SFX.tinyGib, 4);
  for (let k = 0; k < 8; k++) at(T_.SET + k * 0.18, SFX.tiptoe); at(T_.SET + 2.0, SFX.pop); at(T_.JUMP, SFX.whee, 0.5);
  at(T_.FLIP, SFX.clang); at(T_.FLIP, SFX.sproing); at(T_.FLIP + 0.1, SFX.whee, 1.0); at(T_.LAND, SFX.thunk); at(T_.LAND + 0.1, SFX.tinyCheer); at(T_.LAND + 0.15, SFX.tinyGib, 4);
  // the cat
  for (let k = 0; k < 3; k++) at(T_.THUMP + k * 0.6, SFX.catStep); for (let k = 0; k < 5; k++) at(T_.CATIN + 1.9 + k * 0.6, SFX.catStep);
  at(T_.CATIN + 1.0, SFX.sting); at(T_.KITTY + 0.9, SFX.tinyGib, 4); at(T_.CROUCH + 0.2, SFX.purr, 1.0); at(T_.CROUCH + 0.6, SFX.meow, 0.8);
  at(T_.RUN, SFX.tinyGib, 6); for (let k = 0; k < 9; k++) at(T_.RUN + k * 0.18, SFX.tiptoe); at(T_.POUNCE, SFX.swoosh, 0.6); at(T_.CLAND, SFX.catStep); at(T_.DIVE + 0.4, SFX.thunk);
  for (let k = 0; k < 5; k++) at(T_.PAW + k * 0.52, SFX.scratch); at(T_.PAW + 0.6, SFX.tinyGib, 5);
  at(T_.WHIS, SFX.whistle); at(T_.WHIS + 0.3, SFX.tinyGib, 6); at(T_.WHIS + 0.6, SFX.meow, 1.0);
  for (let k = 0; k < 4; k++) at(T_.CATGO + 0.3 + k * 0.5, SFX.catStep); for (let k = 0; k < 10; k++) at(T_.SNEAK + k * 0.25, SFX.tiptoe);
  at(T_.REAR + 0.2, SFX.growl); at(T_.TOWEL, SFX.climb, 1.9); at(T_.FACE + 0.1, SFX.bigMeow); at(T_.FACE + 0.6, SFX.tinyGib, 6);
  at(T_.CLIMB, SFX.climb, 2.4); at(T_.CLIMB + 0.4, SFX.swoosh, 0.35); at(T_.CLIMB + 1.3, SFX.swoosh, 0.35);
  for (let k = 0; k < 14; k++) at(T_.TRUN + k * 0.22, SFX.tiptoe); at(T_.CJUMP, SFX.swoosh, 0.7); at(T_.CJUMP + 1.0, SFX.catStep);
  at(T_.PUSH + 0.1, SFX.tinyGib, 6); at(T_.PUSH + 1.5, SFX.tinyGib, 5); at(T_.PUSH + 1.1, SFX.inhale, 1.0);
  at(T_.SWAT, SFX.whomp); at(T_.SWAT + 0.05, SFX.click); at(T_.SWAT + 0.1, SFX.tinyGib, 4); at(T_.GBEAM, SFX.zap, 0.5); at(T_.GR0, SFX.grow, T_.GR1 - T_.GR0 + 0.2);
  at(T_.HISS, SFX.catHiss, 0.9); at(T_.CFLEE, SFX.meow, 1.3); for (let k = 0; k < 5; k++) at(T_.CFLEE + 0.9 + k * 0.3, SFX.catStep);
  at(T_.BACK - 0.2, SFX.boom); at(T_.BACK + 0.15, SFX.bigGib, 6); at(T_.BACK + 0.3, SFX.fanfare);
  at(T_.NOWME + 0.2, SFX.tinyGib, 6); at(T_.PRESS + 0.4, SFX.click);
  for (let k = 0; k < 7; k++) at(T_.LOW + k * 0.2, SFX.lowBeep); at(T_.DEAD - 0.1, SFX.powerDown);
  at(T_.WHAT + 0.1, SFX.tinyGib, 5); at(T_.WHAT + 0.6, SFX.sting);
  at(T_.PEEK + 0.3, SFX.purr, 1.6); at(T_.LICK, SFX.slurp); at(T_.LICK + 0.2, SFX.tension, 1.2);
  at(T_.CARD + 0.2, SFX.fanfare); at(T_.CARD + 0.3, SFX.bigGib, 3);
}
