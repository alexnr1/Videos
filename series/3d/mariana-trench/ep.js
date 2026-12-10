// =====================================================================
//  WHAT IF YOU FELL INTO THE MARIANA TRENCH?  (16:9, three.js, original)
//  Red sinks from a boat to the Challenger Deep. Everything is placed relative to Red,
//  who stays near the origin; the depth readout carries the real numbers.
//  Units: Red is scale 10 (~22 tall), so 1 m ~ 12.5 units.
// =====================================================================
const UNIT = 12.5, RS = 10;
const handW = (c, i) => { c.root.updateMatrixWorld(true); return c.arms[i].lo.localToWorld(V(0, -c.arms[i].b, 0)); };
const yawTo = (dx, dz) => Math.atan2(dx, dz);
R3.shadowMap.enabled = false; sun.castShadow = false;
cam.near = 0.5; cam.far = 6000; cam.updateProjectionMatrix();
scene.fog = new T3.Fog('#2aa0dc', 40, 700);
const BG = (() => { const c = document.createElement('canvas'); c.width = 4; c.height = 4; const t = new T3.CanvasTexture(c); t.colorSpace = T3.SRGBColorSpace; t._c = c; return t; })();
scene.background = BG;
function setBg(col) { const g = BG._c.getContext('2d'); g.fillStyle = col; g.fillRect(0, 0, 4, 4); BG.needsUpdate = true; }
scene.add(sun.target);
function texCanvas(w, h, draw, rep) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new T3.CanvasTexture(c); t.colorSpace = T3.SRGBColorSpace; t.anisotropy = 8;
  if (rep) { t.wrapS = t.wrapT = T3.RepeatWrapping; t.repeat.set(rep[0], rep[1]); } return t;
}
const toonTex = map => new T3.MeshToonMaterial({ map, gradientMap: GRAD });
function lighten(c, k) { const v = new T3.Color(c); v.lerp(new T3.Color('#ffffff'), k); return '#' + v.getHexString(); }
const glow = (c, o = 1) => new T3.MeshBasicMaterial({ color: c, fog: false, transparent: o < 1, opacity: o, depthWrite: o >= 1 });
const FONT = '"Trebuchet MS", Verdana, sans-serif';

// ---------------------------------------------------------------- timeline (from the narration)
const cs = (k, i) => { const c = CAPS.find(c => c[3] === k && c[4] === i); if (!c) throw new Error('cap ' + k + i); return c[0]; };
for (const c of CAPS) c[5] = c[1];
for (let i = 0; i < CAPS.length - 1; i++) if (CAPS[i + 1][0] - CAPS[i][1] < 0.7) CAPS[i][1] = CAPS[i + 1][0];
const TAKE_END = k => { const l = CAPS.filter(c => c[3] === k); return l[l.length - 1][5]; };
const ce = (k, i) => CAPS.find(c => c[3] === k && c[4] === i)[5];
const T_ = {
  SPLASH: 1.0, SINK: cs('1', 6) + 0.6, TITLE0: cs('1', 7) + 1.2, HUD: cs('1', 8) - 0.2, TEN: cs('1', 11), EARS: cs('1', 13), LUNG: cs('1', 14), TWENTY: cs('1', 15),
  FORTY: cs('1', 17), DRUNK: cs('1', 18), NARC: cs('1', 19), FREE: cs('1', 20), BOAT: cs('1', 23), PAUSE: cs('1', 24) + 0.15, SUIT: cs('1', 25) + 0.1, AIR: cs('1', 26),
  LAMP: cs('1', 27) + 0.25, NEED: cs('1', 28), SUN0: TAKE_END('1') + 0.3,
  SUNZ: cs('2', 0), LIFE: cs('2', 2), TURT: cs('2', 3), PLANT: cs('2', 4), H100: cs('2', 5), REDL: cs('2', 7), GREY: cs('2', 8), H200: cs('2', 9), TWIZ: cs('2', 11),
  EIF: cs('2', 12), SCUBA: cs('2', 13), MIGR: cs('2', 14), K500: cs('2', 19), SUB: cs('2', 20), LOOK: cs('2', 21), BARREL: cs('2', 22), FORE: cs('2', 23), LIGHT: cs('2', 26), BURJ: cs('2', 27), K1: cs('2', 29), GONE: cs('2', 30),
  MID0: TAKE_END('2') + 0.4, MIDZ: cs('3', 0), PRESS: cs('3', 3), TEMP: cs('3', 4), ANG: cs('3', 6), LURE: cs('3', 8), PREY: cs('3', 10), CHOMP: ce('3', 11) + 0.2,
  K2: cs('3', 12), WHALE: cs('3', 13), SOME: cs('3', 16), SQUID: cs('3', 17), K3: cs('3', 18), BEAK: cs('3', 20), TITAN: cs('3', 22), ATL: cs('3', 23),
  ABY0: TAKE_END('3') + 0.4, ABYZ: cs('4', 0), AVG: cs('4', 1), BELOW: cs('4', 3), COLD: cs('4', 4), FOOD: cs('4', 5), SNOW: cs('4', 6), FLAP: cs('4', 8), DUMBO: cs('4', 9), K6: cs('4', 12), EDGE: cs('4', 13), INTO: cs('4', 14),
  HAD0: TAKE_END('4') + 0.4, HADZ: cs('5', 0), K83: cs('5', 3), SNAIL: cs('5', 4), EVER: cs('5', 7), STILL: cs('5', 9), K1000: cs('5', 10), ELE: cs('5', 11), SUITC: cs('5', 12), WHILE: cs('5', 14), Y1960: cs('5', 16),
  THEN: cs('5', 17), FINALLY: cs('5', 18), DEEP: cs('5', 19), CHAL: cs('5', 20), BOTTOM: cs('5', 21), FREEZE: cs('5', 22), MUD: cs('5', 24), SCAV: cs('5', 25), BAG: cs('5', 26), REALLY: cs('5', 27),
  SPACE: cs('5', 28), ENJOY: cs('5', 30), BACK: cs('5', 31), HOURS: cs('5', 32), NEXT: cs('5', 33), COMM: cs('5', 34) };
T_.LAND = T_.FINALLY + 1.05;
const DK = [[0, 0], [T_.SINK, 0], [T_.HUD, 4], [T_.TEN + 0.8, 10], [T_.TWENTY + 0.6, 20], [T_.FORTY + 1.0, 40], [T_.BOAT, 58], [T_.PAUSE, 58.2], [T_.SUN0 + 1.0, 58.3], [T_.SUNZ, 60],
  [T_.H100 + 0.6, 100], [T_.H200 + 0.5, 200], [T_.EIF + 0.8, 330], [T_.K500 + 0.8, 500], [T_.LOOK, 590], [T_.LIGHT, 700], [T_.BURJ + 0.7, 828], [T_.K1 + 0.8, 1000], [T_.MIDZ, 1040],
  [T_.ANG, 1300], [T_.K2 + 1.0, 2000], [T_.K3 + 1.2, 2950], [T_.TITAN + 1.6, 3800], [T_.ABYZ - 0.6, 3930], [T_.ABYZ + 0.8, 4000], [T_.FLAP, 4600], [T_.K6 + 0.8, 6000], [T_.HADZ, 6350],
  [T_.K83 + 1.0, 8300], [T_.EVER + 1.2, 8849], [T_.K1000, 9450], [T_.WHILE, 10200], [T_.THEN, 10870], [T_.LAND, 10935]];
function depth(t) {
  if (t <= DK[0][0]) return DK[0][1];
  for (let i = 0; i < DK.length - 1; i++) { const a = DK[i], b = DK[i + 1];
    if (t <= b[0]) { const k = (t - a[0]) / (b[0] - a[0]); return lerp(a[1], b[1], i === DK.length - 2 ? outQ(k) : k); } }
  return DK[DK.length - 1][1];
}
// a calm "visual" sinking offset for particles and passing scenery (the real depth is far too fast to show)
const frozen = t => t > T_.PAUSE && t < T_.SUN0 + 0.6;
function S(t) { const a = Math.max(0, Math.min(t, T_.PAUSE) - T_.SINK), b = Math.max(0, Math.min(t, T_.LAND) - (T_.SUN0 + 0.6)); return 11 * (a + b); }
const WSTOPS = [[0, '#3cc0ee'], [25, '#1d97d6'], [100, '#0d5fae'], [200, '#0a3d86'], [500, '#061f4f'], [800, '#030e26'], [1000, '#01060f'], [4000, '#010309'], [11000, '#010206']];
const _ca = new T3.Color(), _cb = new T3.Color();
function stops(L, d) { for (let i = 0; i < L.length - 1; i++) if (d <= L[i + 1][0]) { const k = (d - L[i][0]) / (L[i + 1][0] - L[i][0]); return '#' + _ca.set(L[i][1]).lerp(_cb.set(L[i + 1][1]), k).getHexString(); } return L[L.length - 1][1]; }
const TEMP = [[0, 28], [60, 27], [200, 18], [500, 8], [1000, 4], [3000, 2], [4000, 1.5], [11000, 1.5]];
const tempAt = d => { for (let i = 0; i < TEMP.length - 1; i++) if (d <= TEMP[i + 1][0]) return lerp(TEMP[i][1], TEMP[i + 1][1], (d - TEMP[i][0]) / (TEMP[i + 1][0] - TEMP[i][0])); return 1.5; };

// ---------------------------------------------------------------- the surface: sky, sea, boat
const SURF = new T3.Group(); scene.add(SURF);
const seaTex = texCanvas(256, 256, (g, w, h) => { g.fillStyle = '#2aa3e0'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(255,255,255,.45)'; g.lineWidth = 3;
  for (let i = 0; i < 26; i++) { const x = hash(i * 3) * w, y = hash(i * 7) * h; g.beginPath(); g.arc(x, y, 10 + 10 * hash(i), 1.1 * PI, 1.9 * PI); g.stroke(); } }, [40, 40]);
const seaTop = new T3.Mesh(new T3.PlaneGeometry(4000, 4000), toonTex(seaTex)); seaTop.rotation.x = -PI / 2; SURF.add(seaTop);
const seaBot = new T3.Mesh(new T3.PlaneGeometry(4000, 4000), new T3.MeshBasicMaterial({ color: '#c9f6ff', side: T3.BackSide })); seaBot.rotation.x = -PI / 2; seaBot.position.y = -0.05; SURF.add(seaBot);
const BOAT = new T3.Group(); SURF.add(BOAT);
{ const hull = part(BOAT, box(30, 4.5, 11), '#ffffff', 0.18); hull.position.y = 1.5; part(BOAT, box(30.2, 1.2, 11.2), '#e8413c', 0.1).position.y = 0.2;
  const bow = part(BOAT, cyl(5.5, 4.5, 3, 0.5), '#ffffff', 0.18); bow.rotation.z = -PI / 2; bow.position.set(16.2, 1.5, 0); bow.scale.set(1, 1, 1);
  part(BOAT, box(9, 6, 8), '#ffd23f', 0.14).position.set(-6, 6.5, 0); part(BOAT, box(9.6, 0.8, 8.6), '#e8413c', 0.1).position.set(-6, 9.8, 0);
  part(BOAT, box(3, 2.6, 0.3), '#8fd3ff', 0.06).position.set(-1.4, 7, 0); for (const z of [-5.2, 5.2]) part(BOAT, box(28, 1.4, 0.5), '#ffffff', 0.08).position.set(1, 4.4, z); }
BOAT.position.set(-26, 0, -6); BOAT.rotation.y = 0.25;
const SKY = texCanvas(4, 256, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#2f8ff0'); gr.addColorStop(0.6, '#8fd0ff'); gr.addColorStop(1, '#e8f8ff'); g.fillStyle = gr; g.fillRect(0, 0, w, h); });

// ---------------------------------------------------------------- particles (plankton / marine snow) and sun rays
const NP = 1400, PBOX = [340, 300, 340];
const pGeo = new T3.BufferGeometry(), pPos = new Float32Array(NP * 3), pBase = new Float32Array(NP * 3);
for (let i = 0; i < NP; i++) { pBase[i * 3] = (hash(i * 1.3) - 0.5) * PBOX[0]; pBase[i * 3 + 1] = hash(i * 2.9 + 1) * PBOX[1]; pBase[i * 3 + 2] = (hash(i * 4.7 + 2) - 0.5) * PBOX[2]; }
pGeo.setAttribute('position', new T3.BufferAttribute(pPos, 3));
const dotTex = texCanvas(32, 32, (g, w, h) => { const gr = g.createRadialGradient(16, 16, 0, 16, 16, 16); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.5, 'rgba(255,255,255,.6)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
const pMat = new T3.PointsMaterial({ map: dotTex, size: 1.6, transparent: true, depthWrite: false, color: '#ffffff', opacity: 0.6, fog: true });
const pts = new T3.Points(pGeo, pMat); pts.frustumCulled = false; scene.add(pts);
function updParticles(t, d) {
  const s = S(t), sway = t * 0.6;
  for (let i = 0; i < NP; i++) { const b = i * 3; pPos[b] = pBase[b] + 3 * Math.sin(sway + i); pPos[b + 1] = ((pBase[b + 1] + s * (0.8 + 0.4 * hash(i))) % PBOX[1]) - PBOX[1] * 0.45; pPos[b + 2] = pBase[b + 2]; }
  pGeo.attributes.position.needsUpdate = true;
  const snow = seg(d, 3900, 4400) * (1 - 0.4 * seg(d, 6000, 7000)), plank = bump(d, 40, 75, 200);
  pMat.size = 1.3 + 1.2 * snow + 0.8 * plank; pMat.opacity = d < 0.5 ? 0 : 0.35 + 0.35 * snow + 0.3 * plank;
  pMat.color.set(plank > 0.3 ? '#bfffb0' : '#ffffff');
}
const RAYS = new T3.Group(); scene.add(RAYS);
{ const rt = texCanvas(64, 256, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, 'rgba(255,255,255,.55)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    g.globalCompositeOperation = 'destination-in'; const gx = g.createLinearGradient(0, 0, w, 0); gx.addColorStop(0, 'rgba(0,0,0,0)'); gx.addColorStop(0.5, 'rgba(0,0,0,1)'); gx.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gx; g.fillRect(0, 0, w, h); });
  for (let i = 0; i < 7; i++) { const m = new T3.Mesh(new T3.PlaneGeometry(26 + 20 * hash(i), 420), new T3.MeshBasicMaterial({ map: rt, transparent: true, depthWrite: false, blending: T3.AdditiveBlending, fog: false, side: T3.DoubleSide }));
    m.position.set(-120 + i * 42, 60, -60 - 50 * hash(i * 3)); m.rotation.z = 0.28; m.rotation.y = 0.3 * hash(i * 5); RAYS.add(m); } }

// ---------------------------------------------------------------- Red and his suit
const red = makeStick(RED_C); addCrown(red);
const REDM = mat(RED_C), REDBASE = new T3.Color(RED_C);
const SUIT = new T3.Group(); red.head.add(SUIT);
const helmM = new T3.MeshToonMaterial({ color: '#d8f6ff', gradientMap: GRAD, transparent: true, opacity: 0.26, depthWrite: false });
{ const hm = new T3.Mesh(new T3.SphereGeometry(0.5, 28, 20), helmM); hm.position.y = D.headR + 0.02; hm.renderOrder = 4; SUIT.add(hm);
  const sh = new T3.Mesh(new T3.SphereGeometry(0.09, 10, 8), new T3.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 0.8 })); sh.scale.set(1, 1.8, 0.5); sh.position.set(-0.26, D.headR + 0.28, 0.36); sh.rotation.z = 0.5; SUIT.add(sh);
  const col = part(SUIT, o => new T3.TorusGeometry(0.24, 0.045 + o, 8, 20), '#c9d3e3', 0.02); col.rotation.x = PI / 2; col.position.y = 0.02;
  const lp = part(SUIT, cyl(0.075, 0.16, 12), '#4a4458', 0.015); lp.rotation.x = PI / 2 - 0.5; lp.position.set(0, D.headR + 0.44, 0.27); }
const lampLens = new T3.Mesh(new T3.SphereGeometry(0.06, 10, 8), glow('#fff3b0')); lampLens.position.set(0, D.headR + 0.48, 0.35); SUIT.add(lampLens);
const spot = new T3.SpotLight('#fff1cf', 0, 300, 0.55, 0.6, 2.0); spot.position.set(0, D.headR + 0.48, 0.35); SUIT.add(spot);
const spotT = new T3.Object3D(); spotT.position.set(0, -0.8, 3); SUIT.add(spotT); spot.target = spotT;
const tank = new T3.Group(); red.torso.add(tank);
{ part(tank, cap(0.12, 0.34), '#ffd23f', 0.015).position.set(0, D.torso * 0.6, -0.16); part(tank, cyl(0.04, 0.12, 8), '#c9d3e3', 0.01).position.set(0, D.torso * 0.6 + 0.3, -0.16); }
const suitGlow = new T3.PointLight('#ffe2b0', 0, 70, 1.3); suitGlow.position.set(0, 0.3, 0.6); red.torso.add(suitGlow);
const headW = () => { const v = V(0, 0, 0); red.headBall.getWorldPosition(v); return v; };

// ---------------------------------------------------------------- the cast of the deep
const PP = (parent, make, c, ol = 0.08, opts) => part(parent, make, c, ol, INK, opts);
function makeFish(col, s = 1, stripe) { const g = new T3.Group(); const b = PP(g, sph(1, 14), col, 0.12); b.scale.set(0.45, 0.7, 1.3);
  const tl = PP(g, cone(0.55, 1.1, 8), stripe || col, 0.1); tl.rotation.x = PI / 2; tl.position.z = -1.55; tl.scale.set(0.3, 1, 1);
  const e = PP(g, sph(0.15, 8), '#ffffff', 0.05); e.position.set(0.32, 0.2, 0.75); const e2 = e.clone(); e2.position.x = -0.32; g.add(e2);
  if (stripe) { const st = PP(g, sph(1.02, 12), stripe, 0); st.scale.set(0.46, 0.72, 0.25); st.position.z = 0.1; }
  g.scale.setScalar(s); g.tail = tl; scene.add(g); return g; }
const SCHOOL = []; for (let i = 0; i < 34; i++) SCHOOL.push(makeFish(['#ffd23f', '#5fd0ff', '#ff8a65'][i % 3], 1.6 + 0.5 * hash(i), i % 3 === 0 ? '#3b6fd8' : null));
function makeTurtle() { const g = new T3.Group();
  const shT = texCanvas(64, 64, (c, w, h) => { c.fillStyle = '#4f9a3a'; c.fillRect(0, 0, w, h); c.strokeStyle = '#2f6a22'; c.lineWidth = 3; for (let y = 0; y < 3; y++) for (let x = 0; x < 3; x++) { c.beginPath(); for (let k = 0; k < 6; k++) { const a = k / 6 * 2 * PI; c.lineTo(10 + x * 22 + 9 * Math.cos(a), 10 + y * 22 + 9 * Math.sin(a)); } c.closePath(); c.stroke(); } });
  const sh = PP(g, sph(4, 20), '#4f9a3a', 0.25, { mat: toonTex(shT) }); sh.scale.set(1, 0.45, 1.2);
  PP(g, sph(3.9, 18), '#e8d9a0', 0.2).scale.set(0.95, 0.25, 1.15);
  const hd = PP(g, sph(1.3, 14), '#9ccc65', 0.15); hd.position.set(0, 0.4, 5.4); hd.scale.z = 1.2;
  for (const s of [-1, 1]) { const e = PP(g, sph(0.25, 8), '#1c1630', 0); e.position.set(s * 0.75, 0.75, 6.1); }
  g.fl = []; for (const [x, z, l] of [[1, 2.4, 4.4], [-1, 2.4, 4.4], [1, -3, 2.4], [-1, -3, 2.4]]) { const p = new T3.Group(); p.position.set(x * 3.2, 0, z); g.add(p); const f = PP(p, sph(1, 10), '#9ccc65', 0.12); f.scale.set(l / 2, 0.22, 0.9); f.position.x = x * l / 2; g.fl.push(p); p.userData.s = x; }
  scene.add(g); return g; }
const turtle = makeTurtle();
function makeShark() { const g = new T3.Group();
  const b = PP(g, sph(1, 18), '#8fa3b8', 0.3); b.scale.set(3.2, 3.6, 14); const bl = PP(g, sph(1, 16), '#eef3f8', 0); bl.scale.set(2.8, 2.2, 12.5); bl.position.y = -1.6;
  const df = PP(g, cone(2.6, 6, 4), '#8fa3b8', 0.25); df.position.set(0, 5.2, 0); df.scale.z = 0.35;
  g.tail = new T3.Group(); g.tail.position.z = -13; g.add(g.tail); const t1 = PP(g.tail, cone(1.8, 7, 4), '#8fa3b8', 0.25); t1.rotation.x = -2.2; t1.position.set(0, 2.5, -2); t1.scale.z = 0.3; const t2 = PP(g.tail, cone(1.5, 5, 4), '#8fa3b8', 0.25); t2.rotation.x = -0.9; t2.position.set(0, -1.6, -1.6); t2.scale.z = 0.3;
  for (const s of [-1, 1]) { const p = PP(g, cone(1.6, 6, 4), '#8fa3b8', 0.22); p.rotation.set(0.6, 0, s * 1.9); p.position.set(s * 3.6, -1.8, 3); p.scale.z = 0.3; const e = PP(g, sph(0.45, 8), '#1c1630', 0); e.position.set(s * 2.2, 1.2, 10.4); }
  scene.add(g); return g; }
const shark = makeShark();
// a scuba diver (blue)
const diver = makeStick(BLUE_C);
{ const mk = part(diver.head, box(0.42, 0.2, 0.16), '#5fd0ff', 0.03); mk.position.set(0, D.headR + 0.08, 0.25); part(diver.torso, cap(0.11, 0.34), '#c9d3e3', 0.015).position.set(0, D.torso * 0.6, -0.15);
  for (let i = 0; i < 2; i++) { const f = part(diver.legs[i].lo, box(0.2, 0.05, 0.42), '#ffd23f', 0.015); f.position.set(0, -D.sk - 0.02, 0.2); } }
// the submarine
const SUBM = new T3.Group(); scene.add(SUBM);
{ const hull = PP(SUBM, cap(70, 820), '#4a5670', 1.2); hull.rotation.z = PI / 2; const sail = PP(SUBM, box(110, 90, 36), '#4a5670', 1.0); sail.position.set(180, 95, 0);
  for (const s of [-1, 1]) { const pl = PP(SUBM, box(70, 6, 46), '#4a5670', 0.8); pl.position.set(180, 110, s * 40); }
  const pr = PP(SUBM, cone(40, 60, 12), '#4a5670', 1.0); pr.rotation.z = PI / 2; pr.position.set(-470, 0, 0); for (let i = 0; i < 6; i++) { const b = PP(SUBM, box(4, 50, 14), '#4a5262', 0.6); b.position.set(-505, 0, 0); b.rotation.x = i / 6 * PI; } }
SUBM.traverse(o => { if (o.material && o.material.emissive) { o.material = o.material.clone(); o.material.emissive.set('#26324a'); } });
// the barreleye
const BARR = new T3.Group(); scene.add(BARR);
const domeM = new T3.MeshToonMaterial({ color: '#bff6ff', gradientMap: GRAD, transparent: true, opacity: 0.3, depthWrite: false, emissive: '#5fd0ff', emissiveIntensity: 0.1 });
{ const b = PP(BARR, sph(1, 16), '#5a4a5a', 0.1); b.scale.set(0.9, 1.0, 2.6); b.position.z = -1.2;
  const tl = PP(BARR, cone(0.9, 1.8, 8), '#5a4a5a', 0.08); tl.rotation.x = -PI / 2; tl.position.z = -4.4; tl.scale.set(0.25, 1, 1); BARR.tail = tl;
  for (const s of [-1, 1]) { const f = new T3.Mesh(new T3.SphereGeometry(1, 12, 8), domeM); f.scale.set(0.1, 1.4, 1.1); f.position.set(s * 1.1, -0.4, -0.6); f.rotation.z = s * 0.4; BARR.add(f); }
  const dome = new T3.Mesh(new T3.SphereGeometry(1.45, 22, 16), domeM); dome.scale.set(0.9, 1.1, 1.2); dome.position.set(0, 0.7, 0.9); dome.renderOrder = 4; BARR.add(dome);
  BARR.eyes = []; for (const s of [-1, 1]) { const e = new T3.Group(); e.position.set(s * 0.42, 0.55, 1.0); BARR.add(e); const tb = PP(e, cyl(0.32, 1.0, 14), '#7be07a', 0.04); tb.position.y = 0.5; const ln = new T3.Mesh(new T3.SphereGeometry(0.3, 12, 8), glow('#c8ff9a')); ln.position.y = 1.0; e.add(ln); BARR.eyes.push(e); }
  for (const s of [-1, 1]) { const n = PP(BARR, sph(0.12, 6), '#1c1630', 0); n.position.set(s * 0.35, 0.0, 2.2); }
  const m = PP(BARR, box(0.5, 0.08, 0.2), '#2a2433', 0); m.position.set(0, -0.55, 2.0); }
// glowing jellies
const JELLY = []; for (let i = 0; i < 14; i++) { const c = ['#ff7ad1', '#5fd0ff', '#7bff9a', '#b388ff'][i % 4]; const g = new T3.Group(); scene.add(g);
  const bell = new T3.Mesh(new T3.SphereGeometry(2.2, 18, 10, 0, 2 * PI, 0, PI / 2), glow(c, 0.75)); g.add(bell); const core = new T3.Mesh(new T3.SphereGeometry(1.0, 12, 8), glow(lighten(c, 0.6))); core.position.y = 0.5; g.add(core);
  g.ten = []; for (let k = 0; k < 6; k++) { const tn = new T3.Mesh(new T3.CylinderGeometry(0.07, 0.03, 6, 5), glow(c, 0.6)); const a = k / 6 * 2 * PI; tn.position.set(1.3 * Math.cos(a), -3, 1.3 * Math.sin(a)); g.add(tn); g.ten.push(tn); }
  g.bell = bell; JELLY.push(g); }
// the anglerfish and its supper
const ANG = new T3.Group(); scene.add(ANG);
const angM = new T3.MeshToonMaterial({ color: '#3b2f45', gradientMap: GRAD, emissive: '#1b1430', emissiveIntensity: 0.6 });
{ const b = new T3.Mesh(new T3.SphereGeometry(4, 22, 16), angM); b.scale.set(1, 0.95, 1.15); ANG.add(b); b.add(new T3.Mesh(new T3.SphereGeometry(4.25, 22, 16), outMat(INK)));
  ANG.jaw = new T3.Group(); ANG.jaw.position.set(0, -0.8, 2.2); ANG.add(ANG.jaw);
  const jw = new T3.Mesh(new T3.SphereGeometry(3.3, 18, 10, 0, 2 * PI, PI / 2, PI / 2), angM); jw.scale.set(1.05, 0.8, 1.05); jw.position.set(0, 0.6, 0.6); ANG.jaw.add(jw);
  for (let i = 0; i < 9; i++) { const a = -0.9 + i * 0.225; const th = new T3.Mesh(new T3.ConeGeometry(0.22, 1.3, 6), glow('#f4f1e8')); th.position.set(3.2 * Math.sin(a), 1.2, 0.6 + 3.2 * Math.cos(a) * 0.9); ANG.jaw.add(th);
    const tu = new T3.Mesh(new T3.ConeGeometry(0.2, 1.2, 6), glow('#f4f1e8')); tu.rotation.x = PI; tu.position.set(3.3 * Math.sin(a), -0.3, 2.6 + 3.2 * Math.cos(a) * 0.55); ANG.add(tu); }
  for (const s of [-1, 1]) { const e = PP(ANG, sph(0.55, 10), '#fffdf6', 0.06); e.position.set(s * 1.8, 2.2, 3.1); const pu = PP(ANG, sph(0.28, 8), '#1c1630', 0); pu.position.set(s * 1.85, 2.2, 3.55); }
  const tl = PP(ANG, cone(2.4, 3.2, 8), '#3b2f45', 0.12, { mat: angM }); tl.rotation.x = -PI / 2; tl.position.z = -5.6; tl.scale.set(0.3, 1, 1); ANG.tail = tl;
  ANG.rod = new T3.Group(); ANG.rod.position.set(0, 3.6, 1.6); ANG.add(ANG.rod);
  const r1 = PP(ANG.rod, cyl(0.12, 4.5, 6), '#3b2f45', 0.05); r1.position.set(0, 2.1, 0.8); r1.rotation.x = 0.4;
  ANG.bulb = new T3.Mesh(new T3.SphereGeometry(0.75, 14, 10), glow('#d6fbff')); ANG.bulb.position.set(0, 4.3, 2.9); ANG.rod.add(ANG.bulb);
  ANG.halo = new T3.Mesh(new T3.SphereGeometry(1.5, 14, 10), glow('#7fe7ff', 0.25)); ANG.bulb.add(ANG.halo);
  ANG.light = new T3.PointLight('#8ff0ff', 0, 40, 1.5); ANG.bulb.add(ANG.light); }
const prey = makeFish('#c9d3e3', 2.0, '#8fa3b8');
// the sperm whale and the giant squid
function makeWhale(col, len, o = {}) { const g = new T3.Group(); scene.add(g); const wm = new T3.MeshToonMaterial({ color: col, gradientMap: GRAD, emissive: o.em || '#101828', emissiveIntensity: 0.7 });
  const ol = len * 0.006;
  if (o.sperm) { const head = part(g, box(len * 0.16, len * 0.2, len * 0.36), col, ol, INK, { mat: wm }); head.position.z = len * 0.24; }
  const body = part(g, sph(1, 22), col, ol / (len * 0.12), INK, { mat: wm }); body.scale.set(len * 0.12, len * 0.13, len * 0.42); body.position.z = o.sperm ? -len * 0.05 : 0;
  if (o.beak) { const bk = part(g, cone(len * 0.05, len * 0.14, 12), col, ol, INK, { mat: wm }); bk.rotation.x = PI / 2; bk.position.z = len * 0.46; }
  const jaw = part(g, box(len * 0.05, len * 0.03, len * 0.28), lighten(col, 0.4), ol); jaw.position.set(0, -len * 0.1, len * 0.24); jaw.visible = !!o.sperm;
  g.tail = new T3.Group(); g.tail.position.z = -len * 0.42; g.add(g.tail);
  const ped = part(g.tail, cone(len * 0.07, len * 0.22, 12), col, ol, INK, { mat: wm }); ped.rotation.x = -PI / 2; ped.position.z = -len * 0.08;
  for (const s of [-1, 1]) { const f = part(g.tail, sph(1, 12), col, ol / (len * 0.05), INK, { mat: wm }); f.scale.set(len * 0.12, len * 0.015, len * 0.06); f.position.set(s * len * 0.1, 0, -len * 0.2); f.rotation.y = s * 0.5; }
  for (const s of [-1, 1]) { const e = part(g, sph(len * 0.012, 8), '#fffdf6', 0); e.position.set(s * len * (o.sperm ? 0.082 : 0.11), len * 0.02, len * (o.sperm ? 0.12 : 0.3)); const fl = part(g, sph(1, 10), col, 0.0, INK, { mat: wm }); fl.scale.set(len * 0.07, len * 0.01, len * 0.03); fl.position.set(s * len * 0.13, -len * 0.06, len * 0.1); fl.rotation.y = s * 0.6; }
  return g; }
const whale = makeWhale('#7d8aa3', 200, { sperm: true, em: '#2a3550' });
const beaked = makeWhale('#b0a394', 80, { beak: true, em: '#3a3028' });
const SQUID = new T3.Group(); scene.add(SQUID);
const sqM = new T3.MeshToonMaterial({ color: '#d0563c', gradientMap: GRAD, emissive: '#3a0c08', emissiveIntensity: 0.6 });
{ const m = new T3.Mesh(new T3.ConeGeometry(9, 55, 18), sqM); m.rotation.x = PI / 2; m.position.z = -30; SQUID.add(m); m.add(new T3.Mesh(new T3.ConeGeometry(9.5, 56.5, 18), outMat(INK)));
  const hd = new T3.Mesh(new T3.SphereGeometry(8, 16, 12), sqM); hd.scale.z = 1.3; SQUID.add(hd);
  for (const s of [-1, 1]) { const e = PP(SQUID, sph(3.2, 14), '#fffdf6', 0.2); e.position.set(s * 6.5, 1.5, 1); const pu = PP(SQUID, sph(1.8, 10), '#1c1630', 0); pu.position.set(s * 7.6, 1.5, 2.2); }
  SQUID.arms = []; for (let i = 0; i < 10; i++) { const tube = new T3.Mesh(new T3.TubeGeometry(new T3.CatmullRomCurve3([V(0, 0, 0), V(0, 0, 10), V(0, 0, 20), V(0, 0, 30)]), 16, i < 8 ? 1.2 : 0.7, 6), sqM); SQUID.add(tube); SQUID.arms.push(tube); } }
function setArm(tube, pts, r) { tube.geometry.dispose(); tube.geometry = new T3.TubeGeometry(new T3.CatmullRomCurve3(pts), 16, r, 6); }
// the Titanic, as a hologram (it is really in the Atlantic)
const TITAN = new T3.Group(); scene.add(TITAN);
{ const lm = new T3.LineBasicMaterial({ color: '#7fe7ff', transparent: true, opacity: 0.85, fog: false }), fm = new T3.MeshBasicMaterial({ color: '#2fb6ff', transparent: true, opacity: 0.12, fog: false, depthWrite: false, side: T3.DoubleSide });
  const add = (geo, x, y, z, rx = 0, rz = 0) => { const m = new T3.Mesh(geo, fm); m.position.set(x, y, z); m.rotation.set(rx, 0, rz); TITAN.add(m); const e = new T3.LineSegments(new T3.EdgesGeometry(geo), lm); e.position.copy(m.position); e.rotation.copy(m.rotation); TITAN.add(e); };
  const hullS = new T3.Shape(); hullS.moveTo(-440, 40); hullS.lineTo(440, 40); hullS.lineTo(470, 60); hullS.lineTo(400, -40); hullS.lineTo(-400, -40); hullS.lineTo(-460, 25); hullS.lineTo(-440, 40);
  add(new T3.ExtrudeGeometry(hullS, { depth: 90, bevelEnabled: false }), 0, 0, -45);
  add(new T3.BoxGeometry(620, 50, 80), -10, 65, 0); add(new T3.BoxGeometry(420, 30, 70), -30, 105, 0);
  for (let i = 0; i < 4; i++) add(new T3.CylinderGeometry(16, 16, 90, 12), -230 + i * 140, 160, 0, 0, 0.12);
  for (const x of [-380, 380]) add(new T3.CylinderGeometry(3, 3, 160, 6), x, 120, 0);
  for (let i = 0; i < 26; i++) { const w = new T3.Mesh(new T3.CircleGeometry(4, 8), glow('#bff6ff', 0.7)); w.position.set(-400 + i * 31, 10, 45.5); TITAN.add(w); } }
// the dumbo octopus
const DUMBO = new T3.Group(); scene.add(DUMBO);
const duM = new T3.MeshToonMaterial({ color: '#ffb3c8', gradientMap: GRAD, emissive: '#5a2a3a', emissiveIntensity: 0.4 });
{ const b = new T3.Mesh(new T3.SphereGeometry(3.4, 22, 16), duM); b.scale.set(1, 1.15, 1); b.position.y = 1.5; DUMBO.add(b); b.add(new T3.Mesh(new T3.SphereGeometry(3.6, 22, 16), outMat(INK)));
  const sk = new T3.Mesh(new T3.ConeGeometry(4.6, 4, 16, 1, true), duM); sk.position.y = -1.8; sk.rotation.x = PI; DUMBO.add(sk); DUMBO.skirt = sk;
  DUMBO.ears = []; for (const s of [-1, 1]) { const e = new T3.Group(); e.position.set(s * 2.9, 3.2, 0); DUMBO.add(e); const f = new T3.Mesh(new T3.SphereGeometry(1.8, 14, 10), duM); f.scale.set(1.3, 0.25, 1); f.position.x = s * 1.6; e.add(f); f.add(new T3.Mesh(new T3.SphereGeometry(1.9, 14, 10), outMat(INK))); e.userData.s = s; DUMBO.ears.push(e); }
  for (const s of [-1, 1]) { const e = PP(DUMBO, sph(0.75, 12), '#fffdf6', 0.06); e.position.set(s * 1.3, 2.0, 2.8); const p = PP(DUMBO, sph(0.42, 10), '#1c1630', 0); p.position.set(s * 1.35, 2.0, 3.35); }
  const sm = part(DUMBO, o => new T3.TorusGeometry(0.5, 0.1 + o, 6, 12, PI), INK, 0); sm.rotation.z = PI; sm.position.set(0, 0.6, 3.25); }
// trench walls and the floor
const rockTex = texCanvas(128, 128, (g, w, h) => { g.fillStyle = '#4a4458'; g.fillRect(0, 0, w, h); for (let i = 0; i < 40; i++) { g.fillStyle = ['#3a3448', '#5a5468', '#433d52'][i % 3]; g.beginPath(); g.ellipse(hash(i) * w, hash(i * 3) * h, 6 + 14 * hash(i * 5), 4 + 8 * hash(i * 7), hash(i) * PI, 0, 2 * PI); g.fill(); } }, [3, 8]);
const rockM = new T3.MeshToonMaterial({ map: rockTex, gradientMap: GRAD });
const WALLS = new T3.Group(); scene.add(WALLS);
const WALL = []; for (const [x, sx] of [[-150, -1], [260, 1]]) for (let k = 0; k < 2; k++) { const w = new T3.Mesh(new T3.BoxGeometry(200, 700, 600), rockM); w.userData = { x0: x, k, sx }; WALLS.add(w); WALL.push(w);
  for (let i = 0; i < 6; i++) { const r = part(w, sph(14 + 16 * hash(i + k * 7 + x), 7), '#3a3448', 0.6); r.position.set(-sx * 100, -300 + 110 * i + 30 * hash(i * 3 + x), 80 - 140 * hash(i * 5 + k)); r.scale.set(0.6, 1, 1); } }
const plain = new T3.Mesh(new T3.BoxGeometry(900, 300, 700), [rockM, rockM, new T3.MeshToonMaterial({ color: '#a59fb2', gradientMap: GRAD, emissive: '#2a2838' }), rockM, rockM, rockM]); scene.add(plain);
const mudTex = texCanvas(128, 128, (g, w, h) => { g.fillStyle = '#7c7a80'; g.fillRect(0, 0, w, h); for (let i = 0; i < 60; i++) { g.fillStyle = ['#6e6c72', '#8a888e', '#747278'][i % 3]; g.beginPath(); g.arc(hash(i) * w, hash(i * 3) * h, 2 + 5 * hash(i * 5), 0, 2 * PI); g.fill(); } }, [12, 12]);
const FLOOR = new T3.Mesh(new T3.PlaneGeometry(900, 900), toonTex(mudTex)); FLOOR.rotation.x = -PI / 2; scene.add(FLOOR);
const ROCKS = new T3.Group(); scene.add(ROCKS); for (let i = 0; i < 9; i++) { const r = part(ROCKS, sph(3 + 5 * hash(i * 2), 8), '#5f5a68', 0.3); r.scale.y = 0.55; r.position.set((hash(i * 4) - 0.5) * 160, 0, -30 - 90 * hash(i * 6)); }
// the snailfish, the scavengers and the bag
const SNAIL = new T3.Group(); scene.add(SNAIL);
const snM = new T3.MeshToonMaterial({ color: '#ffd6e0', gradientMap: GRAD, transparent: true, opacity: 0.85, emissive: '#6a3a48', emissiveIntensity: 0.5 });
{ const h = new T3.Mesh(new T3.SphereGeometry(1.6, 16, 12), snM); h.scale.set(1, 0.9, 1.1); SNAIL.add(h); h.add(new T3.Mesh(new T3.SphereGeometry(1.7, 16, 12), outMat(INK)));
  const b = new T3.Mesh(new T3.ConeGeometry(1.3, 6, 12), snM); b.rotation.x = -PI / 2; b.position.z = -3.4; SNAIL.add(b); SNAIL.tail = b;
  for (const s of [-1, 1]) { const e = PP(SNAIL, sph(0.22, 8), '#1c1630', 0); e.position.set(s * 0.8, 0.4, 1.4); } }
const AMPH = []; for (let i = 0; i < 6; i++) { const g = new T3.Group(); scene.add(g); for (let k = 0; k < 5; k++) { const sgm = PP(g, sph(0.55 - k * 0.06, 8), '#f2efe6', 0.05); sgm.position.set(0, 0.5 + 0.1 * Math.sin(k), 0.9 - k * 0.45); }
  for (let k = 0; k < 4; k++) for (const s of [-1, 1]) { const l = PP(g, cyl(0.06, 0.8, 4), '#f2efe6', 0.02); l.position.set(s * 0.45, 0.2, 0.6 - k * 0.4); l.rotation.z = s * 0.7; }
  const an = PP(g, cyl(0.04, 1.6, 4), '#f2efe6', 0.02); an.position.set(0, 1.0, 1.6); an.rotation.x = 1.0; g.scale.setScalar(1.4); AMPH.push(g); }
const BAG = new T3.Group(); scene.add(BAG);
{ const bm = new T3.MeshToonMaterial({ color: '#f4f8ff', gradientMap: GRAD, transparent: true, opacity: 0.75, side: T3.DoubleSide, depthWrite: false });
  const geo = new T3.PlaneGeometry(6, 8, 6, 8); const p = geo.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, 0.8 * Math.sin(p.getX(i) * 1.3) + 0.5 * Math.cos(p.getY(i) * 1.1)); geo.computeVertexNormals();
  const bg = new T3.Mesh(geo, bm); BAG.add(bg); for (const s of [-1, 1]) { const hnd = new T3.Mesh(new T3.TorusGeometry(1.0, 0.18, 6, 12, PI), bm); hnd.position.set(s * 1.8, 4, 0); BAG.add(hnd); } }
// critters on the great nightly migration
const MIG = []; for (let i = 0; i < 46; i++) MIG.push(i % 3 ? makeFish(['#9fb7d0', '#c9d3e3', '#ff9a7a'][i % 3], 0.8 + 0.5 * hash(i)) : (() => { const g = new T3.Group(); scene.add(g); for (let k = 0; k < 4; k++) { const s = PP(g, sph(0.45 - k * 0.07, 8), '#ff9a7a', 0.04); s.position.z = -k * 0.45; } return g; })());
// silt clouds at the landing
const SILT = []; for (let i = 0; i < 16; i++) { const m = new T3.Mesh(new T3.SphereGeometry(1, 10, 8), new T3.MeshToonMaterial({ color: '#8a8890', gradientMap: GRAD, transparent: true, opacity: 0.7, depthWrite: false })); scene.add(m); SILT.push(m); }
// bubbles
const BUB = []; for (let i = 0; i < 14; i++) { const b = new T3.Mesh(new T3.SphereGeometry(0.35, 10, 8), new T3.MeshBasicMaterial({ color: '#e6fbff', transparent: true, opacity: 0.7, fog: false })); scene.add(b); BUB.push(b); }

// ---------------------------------------------------------------- Red's poses
function sinkP(t, o = {}) {
  return Object.assign(PS({ x: 0.8 * Math.sin(t * 0.37), y: -10 + 0.5 * Math.sin(t * 0.8), z: 0, yaw: 0.3 * Math.sin(t * 0.21), s: RS, ground: false, lean: 0.06 * Math.sin(t * 0.6), roll: 0.07 * Math.sin(t * 0.45),
    a: [[0.35 + 0.15 * Math.sin(t * 1.3), 1.05 + 0.15 * Math.sin(t * 1.1), 0.5], [0.35 + 0.15 * Math.sin(t * 1.3 + 1), 1.05 + 0.15 * Math.sin(t * 1.2 + 2), 0.5]],
    l: [[0.25 + 0.12 * Math.sin(t * 1.0), 0.12, 0.45 + 0.15 * Math.sin(t * 1.2)], [0.1 + 0.12 * Math.sin(t * 1.0 + 2), 0.1, 0.3 + 0.15 * Math.sin(t * 1.3 + 1)]], face: 'o', hp: 0.15 }), o);
}
const DECK = 11.5;
function redPose(t) {
  if (t < T_.SPLASH) { const k = seg(t, 0, T_.SPLASH, x => x);
    const q = PS({ x: lerp(-17, -2, k), y: lerp(DECK, -14, inQ(k)) + 7 * Math.sin(k * PI), z: lerp(-4, 0, k), yaw: 1.3, s: RS, ground: t < 0.15, face: 'scream', rz: -1.4 * k, lean: -0.3,
      a: [[2.4 + 0.6 * Math.sin(t * 30), 0.9, 0.3], [2.0 + 0.6 * Math.sin(t * 30 + 2), 0.9, 0.3]], l: [[0.8 * Math.sin(t * 25), 0.2, 0.4], [-0.6, 0.2, 0.8]] });
    if (t > 0.15) q.ground = false; return q; }
  if (t < T_.SINK) { const up = seg(t, T_.SPLASH, T_.SPLASH + 0.9, outBack);
    const q = PS({ x: 0, y: lerp(-16, -10, up) + 0.35 * Math.sin(t * 2.2), z: 0, yaw: 0.2, s: RS, ground: false, face: t < T_.SPLASH + 1.6 ? 'shock' : 'happy',
      a: [[0.25, 1.35 + 0.35 * Math.sin(t * 4), 0.4], [0.25, 1.35 + 0.35 * Math.sin(t * 4 + 1), 0.4]], l: [[0.5 * Math.sin(t * 5), 0.1, 0.5], [-0.5 * Math.sin(t * 5), 0.1, 0.5]] });
    if (t > cs('1', 1) && t < cs('1', 4)) { q.face = 'o'; q.hp = 0.55; }
    if (t > cs('1', 4)) { q.face = 'fear'; q.hp = 0.4; q.hy = 0.25 * Math.sin(t * 3); }
    return q; }
  const tt = frozen(t) ? T_.PAUSE : t;
  const q = sinkP(tt);
  if (tt < T_.TEN) { q.face = tt > cs('1', 8) ? 'happy' : 'fear'; if (tt > cs('1', 8)) { q.a = [[0.2, 1.6, 0.3], [0.2, 1.6, 0.3]]; q.l = [[0.5, 0.3, 0.2], [0.5, 0.3, 0.2]]; q.lean = -0.25; q.hp = -0.3; q.face = 'happy'; } }
  else if (tt < T_.TWENTY) { q.face = 'strain'; if (tt > T_.EARS - 0.3) { const h = headW(); q.ikA = [h.clone().add(V(4.2, 0.3, 0)), h.clone().add(V(-4.2, 0.3, 0))]; } }
  else if (tt < T_.FORTY) { q.face = 'fear'; q.a = [[2.6 + 0.3 * Math.sin(tt * 7), 0.5, 0.2], [2.6 + 0.3 * Math.sin(tt * 7 + 1), 0.5, 0.2]]; q.hp = 0.4; }
  else if (tt < T_.FREE) { q.face = 'o'; q.hy = 0.7; }
  else if (tt < T_.BOAT) { q.face = 'strain'; }
  else q.face = 'shock';
  if (t > T_.SUIT) { const k = seg(t, T_.SUIT, T_.SUIT + 0.5); q.face = t < T_.AIR + 0.2 ? 'shock' : t < T_.LAMP + 0.4 ? 'laugh' : 'happy'; if (t > T_.NEED) { q.face = 'o'; q.hp = 0.5; }
    if (t < T_.LAMP + 0.5) { q.a = [[0.4 + 0.6 * k, 1.5, 0.3], [0.4 + 0.6 * k, 1.5, 0.3]]; } }
  // the sunlight zone and the twilight
  if (t > T_.SUNZ - 0.5 && t < T_.MID0) {
    q.face = 'happy'; q.hp = 0.0;
    if (t > T_.LIFE && t < T_.H100) { q.face = 'cheer'; q.hy = 0.5 * Math.sin(t * 0.9); }
    if (t > T_.GREY && t < T_.H200) { const h = headW(); q.ikA = [h.clone().add(V(2.2, -1.5, 4.5)), h.clone().add(V(-2.2, -1.5, 4.5))]; q.face = 'shock'; q.hp = 0.35; }
    if (t > T_.EIF && t < T_.MIGR) q.face = 'o';
    if (t > T_.MIGR && t < T_.SUB) { q.face = 'shock'; q.hy = 0.6 * Math.sin(t * 2); q.a = [[0.3, 1.4, 0.4], [0.3, 1.4, 0.4]]; }
    if (t > T_.SUB - 0.8 && t < T_.LOOK) { q.face = 'o'; q.hy = -0.7; q.hp = 0.1; }
    if (t > T_.LOOK && t < T_.LIGHT) { q.face = t > T_.FORE + 1.5 ? 'happy' : 'o'; q.hy = 0.35; q.hp = 0.25; if (t > T_.FORE + 1.5 && t < T_.LIGHT - 0.3) q.a = [[2.4, 0.5, 0.2 + 0.6 * Math.abs(Math.sin(t * 6))], q.a[1]]; }
    if (t > T_.LIGHT && t < T_.BURJ) { q.face = 'cheer'; q.hy = 0.5 * Math.sin(t * 0.7); }
    if (t > T_.K1) { q.face = 'fear'; q.hy = 0.4 * Math.sin(t * 2.5); }
  }
  // the midnight zone
  if (t >= T_.MID0 && t < T_.ABY0) {
    q.face = 'o';
    if (t > T_.ANG && t < T_.K2) { q.face = t < T_.CHOMP ? 'o' : t < T_.CHOMP + 1.6 ? 'scream' : 'fear'; q.hy = -0.5; q.hp = 0.15; }
    if (t > T_.K2 && t < T_.K3) { q.face = t > T_.SOME ? 'scream' : 'shock'; q.hy = -0.4 + 0.8 * seg(t, T_.WHALE, T_.WHALE + 5); q.hp = 0.5; }
    if (t > T_.K3 && t < T_.TITAN) { q.face = 'o'; q.hp = -0.4; q.hy = 0.6; }
    if (t > T_.TITAN) { q.face = 'o'; q.hy = Math.PI * 0.0 - 0.3; q.hp = 0.1; }
  }
  // the abyss
  if (t >= T_.ABY0 && t < T_.HAD0) {
    q.face = 'flat';
    if (t > T_.BELOW && t < T_.COLD) { q.face = 'laugh'; q.a = [[2.6, 0.6, 0.2], [2.6, 0.6, 0.2]]; }
    if (t > T_.COLD && t < T_.SNOW) { q.face = 'strain'; q.a = [[0.6, 0.3, 2.0], [0.6, 0.3, 2.0]]; }
    if (t > T_.FLAP && t < T_.K6) { q.face = t > T_.DUMBO + 0.5 ? 'aww' : 'o'; q.hy = -0.45; if (t > T_.DUMBO + 1.2) q.a = [[2.4, 0.5, 0.2 + 0.6 * Math.abs(Math.sin(t * 6))], q.a[1]]; }
    if (t > T_.EDGE) { q.face = 'scream'; q.a = [[2.7, 0.4, 0.2], [2.7, 0.4, 0.2]]; }
  }
  // the hadal zone and the bottom
  if (t >= T_.HAD0) {
    q.face = 'o';
    if (t > T_.SNAIL && t < T_.EVER) { q.face = 'aww'; q.hy = 0.5; }
    if (t > T_.EVER && t < T_.ELE) q.face = 'shock';
    if (t > T_.SUITC && t < T_.WHILE) { q.face = 'fear'; q.hy = 0.3 * Math.sin(t * 9); }
    if (t > T_.WHILE && t < T_.THEN) { q.face = 'flat'; q.a = [[0.2, 0.3, 2.2], [0.2, 0.3, 2.2]]; }
    if (t > T_.THEN) { q.face = 'o'; q.hp = 0.6; q.a = [[0.3, 1.3, 0.4], [0.3, 1.3, 0.4]]; q.l = [[0.05, 0.1, 0.1], [0.05, 0.1, 0.1]]; }
    if (t >= T_.LAND) {
      const k = seg(t, T_.LAND, T_.LAND + 0.25), sq = bump(t, T_.LAND, T_.LAND + 0.15, T_.LAND + 0.6);
      const st = PS({ x: 0, y: -9.4, z: 0, yaw: 0.2, s: RS, face: 'shock', a: [[0.3, 1.3, 0.4], [0.3, 1.3, 0.4]], l: [[0.5 * sq, 0.12, 1.0 * sq], [0.5 * sq, 0.12, 1.0 * sq]] });
      if (t > T_.DEEP) { st.face = 'o'; st.hy = 0.6 * Math.sin((t - T_.DEEP) * 0.8); st.a = [[0.1, 0.2, 0.2], [0.1, 0.2, 0.2]]; }
      if (t > T_.FREEZE) { st.face = 'strain'; st.a = [[0.6, 0.3, 2.0], [0.6, 0.3, 2.0]]; st.hy = 0; }
      if (t > T_.MUD) { st.face = 'flat'; st.hp = 0.6; st.a = [[0.1, 0.25, 0.2], [0.1, 0.25, 0.2]]; }
      if (t > T_.SCAV) { st.face = 'o'; st.hp = 0.7; st.hy = -0.5; }
      if (t > T_.BAG + 0.9) { st.face = 'flat'; st.hp = 0; st.hy = 0; const h = headW(); st.ikA = [h.clone().add(V(2.5, 2.5, 3)), null]; }
      if (t > T_.REALLY + 0.4) { st.face = 'flat'; st.ikA = [h2(), null]; }
      if (t > T_.SPACE) { st.face = 'o'; st.hp = -0.6; st.ikA = null; }
      if (t > T_.ENJOY) { st.face = 'happy'; st.hp = 0; st.a = [[2.6, 0.5, 0.2 + 0.6 * Math.abs(Math.sin(t * 5))], [0.1, 0.25, 0.2]]; }
      if (t > T_.BACK) { st.face = 'flat'; st.hp = -0.8; st.a = [[0.1, 0.25, 0.2], [0.1, 0.25, 0.2]]; }
      if (t > T_.NEXT) { st.face = 'happy'; st.hp = 0; }
      return k < 1 ? mixP(q, st, k) : st;
    }
  }
  return q;
}
const h2 = () => headW().add(V(3.2, -2.5, 4));

// ---------------------------------------------------------------- the world each frame
const vis = (t, a, b) => t > a && t < b;
function setWorld(t) {
  const d = depth(t), below = d > 0.01 || t > T_.SPLASH + 0.05;
  // the surface
  const surfY = 7 + d * UNIT;
  SURF.visible = surfY < 1400; SURF.position.y = surfY; BOAT.position.y = 0.6 * Math.sin(t * 1.4); BOAT.rotation.z = 0.04 * Math.sin(t * 1.1);
  seaTex.offset.set(t * 0.01, t * 0.006);
  // light and water
  const dayK = clamp(1 - d / 900), sunK = clamp(1 - d / 700);
  hemi.intensity = 0.4 + 1.35 * dayK * dayK; hemi.color.set(d > 600 ? '#8fb4ff' : '#d8f2ff'); hemi.groundColor.set(d > 600 ? '#203060' : '#1f5f9a');
  sun.color.set('#e8fbff'); sun.intensity = 2.0 * sunK * sunK; sun.position.copy(cam.position).add(V(-30, 120, 40)); sun.target.position.copy(cam.position);
  RAYS.visible = d > 0.5 && d < 180; for (const r of RAYS.children) r.material.opacity = 0.7 * clamp(1 - d / 160) * (0.7 + 0.3 * Math.sin(t * 0.7 + r.position.x));
  RAYS.position.set(cam.position.x * 0.5, 30, 0);
  updParticles(t, d);
  const suitOn = t > T_.SUIT; SUIT.visible = suitOn; tank.visible = suitOn;
  const lampOn = t > T_.LAMP; spot.intensity = lampOn ? (d < 100 ? 300 : 1400) : 0; lampLens.material.color.set(lampOn ? '#fff3b0' : '#6a6458');
  suitGlow.intensity = suitOn ? lerp(0, 60, seg(d, 150, 900)) : 0;
  // Red turns grey when red light is gone
  REDM.color.copy(REDBASE).lerp(_ca.set('#4c4a5c'), bump(t, T_.GREY - 0.3, T_.GREY + 1.2, T_.H200 + 1.5) * 0.95);
  // the scuba diver
  diver.root.visible = vis(t, T_.FORTY - 1.2, T_.FREE + 1.5);
  if (diver.root.visible) { const up = seg(t, T_.FREE - 0.3, T_.FREE + 1.5, inQ) * 120, dz = T_.DRUNK + 0.3;
    const q = PS({ x: 17, y: -6 + 0.6 * Math.sin(t * 1.3) + up, z: -6, yaw: -1.15, s: RS, ground: false, rx: 0.15, lean: 0.2, face: 'o', a: [[0.4, 0.4, 0.4], [0.4, 0.4, 0.4]], l: [[0.3 * Math.sin(t * 4), 0.1, 0.3], [-0.3 * Math.sin(t * 4), 0.1, 0.3]] });
    if (t > T_.FORTY - 0.2 && t < dz) { q.a = [[1.9, 0.3, 0.1], [0.4, 0.4, 0.4]]; q.face = 'flat'; }
    if (t > dz) { q.face = 'laugh'; q.rz = 0.4 * Math.sin((t - dz) * 2.5); q.hr = 0.3 * Math.sin(t * 3); q.a = [[2.6, 0.6, 0.3 + 0.5 * Math.sin(t * 7)], [0.5, 1.2, 0.4]]; }
    applyPose(diver, q); }
  // sunlight-zone life
  const schoolOn = vis(t, T_.SUNZ - 1.5, T_.H100 + 1.0);
  SCHOOL.forEach((f, i) => { f.visible = schoolOn; if (!schoolOn) return; const a = t * 0.35 + i / SCHOOL.length * 2 * PI + 0.2 * hash(i), r = 34 + 10 * hash(i * 2), ring = i % 2;
    f.position.set(r * Math.cos(a), 4 + 16 * (hash(i * 3) - 0.5) + 3 * Math.sin(t + i), -30 + r * Math.sin(a) * 0.6 - ring * 12); f.rotation.set(0, -a, 0); f.tail.rotation.y = 0.5 * Math.sin(t * 12 + i); });
  turtle.visible = vis(t, T_.LIFE - 0.5, T_.H100 + 2);
  if (turtle.visible) { const k = (t - T_.LIFE + 0.5) / 9; turtle.position.set(lerp(70, -60, k), 14 - 6 * k, 14); turtle.rotation.set(0.1, -PI / 2, 0.08 * Math.sin(t * 2)); turtle.fl.forEach((p, i) => p.rotation.z = p.userData.s * (0.35 * Math.sin(t * 3 + (i > 1 ? 1 : 0)))); turtle.scale.setScalar(1.3); }
  shark.visible = vis(t, T_.LIFE, T_.H100 + 1);
  if (shark.visible) { const k = (t - T_.LIFE) / 8; shark.position.set(lerp(-160, 160, k), -10, -95); shark.rotation.y = PI / 2; shark.tail.rotation.y = 0.35 * Math.sin(t * 5); }
  // the great migration
  const migOn = vis(t, T_.MIGR - 0.3, T_.SUB + 0.3);
  MIG.forEach((f, i) => { f.visible = migOn; if (!migOn) return; const yy = ((hash(i * 5) * 260 + (t - T_.MIGR) * (55 + 25 * hash(i))) % 260) - 130, a = hash(i * 7) * 2 * PI, r = 14 + 60 * hash(i * 9);
    f.position.set(r * Math.cos(a), yy, r * Math.sin(a) - 10); f.rotation.set(-PI / 2 + 0.2, a, 0); f.scale.setScalar(2.2 + hash(i)); if (f.tail) f.tail.rotation.y = 0.6 * Math.sin(t * 16 + i); });
  // the submarine
  SUBM.visible = vis(t, T_.SUB - 2.5, T_.LOOK + 0.5);
  if (SUBM.visible) { const k = (t - T_.SUB + 2.5) / (T_.LOOK + 0.5 - T_.SUB + 2.5); SUBM.position.set(lerp(-260, 330, k), 45 + 15 * k, -110); SUBM.rotation.set(0, 0.2, 0.03); SUBM.scale.setScalar(0.42); }
  // the barreleye
  BARR.visible = vis(t, T_.LOOK - 0.5, T_.LIGHT + 0.2);
  if (BARR.visible) { const k = seg(t, T_.LOOK - 0.5, T_.LOOK + 1.2, outQ); BARR.position.set(lerp(-30, 16, k), 9 + 0.4 * Math.sin(t * 1.4), 6); BARR.rotation.set(0, lerp(PI / 2, -0.4, seg(t, T_.LOOK + 0.8, T_.LOOK + 1.6)), 0.05 * Math.sin(t * 2)); BARR.scale.setScalar(2.2);
    const up = t < T_.FORE + 1.2 ? 0 : seg(t, T_.FORE + 1.2, T_.FORE + 1.6); BARR.eyes.forEach(e => e.rotation.x = lerp(1.3, 0, up)); BARR.tail.rotation.y = 0.4 * Math.sin(t * 6); }
  // glowing jellies
  const jOn = vis(t, T_.LIGHT - 0.8, T_.BURJ + 1.5);
  JELLY.forEach((j, i) => { j.visible = jOn; if (!jOn) return; const a = i / JELLY.length * 2 * PI + 0.4 * hash(i), r = 22 + 30 * hash(i * 3), pul = Math.sin(t * 3 + i);
    j.position.set(r * Math.cos(a) + 4, 14 * (hash(i * 5) - 0.5) + 5 + 2 * pul + ((t - T_.LIGHT) * 6) % 40 - 10, r * Math.sin(a) * 0.7 - 6); j.bell.scale.set(1 + 0.15 * pul, 1 - 0.2 * pul, 1 + 0.15 * pul);
    const fl = 0.5 + 0.5 * Math.max(0, Math.sin(t * 2.2 + i * 1.7)); j.bell.material.opacity = 0.35 + 0.5 * fl * seg(t, T_.LIGHT - 0.8 + i * 0.12, T_.LIGHT + i * 0.12); j.ten.forEach((tn, k) => tn.rotation.z = 0.25 * Math.sin(t * 3 + k)); });
  // the anglerfish
  ANG.visible = vis(t, T_.ANG - 1.0, T_.K2 + 0.2);
  prey.visible = vis(t, T_.PREY - 0.6, T_.CHOMP + 0.12);
  if (ANG.visible) { const k = seg(t, T_.ANG - 1.0, T_.ANG + 1.2, outQ); ANG.position.set(lerp(-40, -11, k), 2 + 0.6 * Math.sin(t * 1.1), 9 - 4 * k); ANG.rotation.set(0, 1.1 + 0.08 * Math.sin(t), 0); ANG.scale.setScalar(1.0);
    ANG.tail.rotation.y = 0.3 * Math.sin(t * 4); const bit = bump(t, T_.CHOMP - 0.15, T_.CHOMP, T_.CHOMP + 0.35); ANG.jaw.rotation.x = 0.55 * bit + 0.06 * Math.sin(t * 1.3); ANG.rod.rotation.x = 0.1 * Math.sin(t * 1.6);
    const pulse = 0.75 + 0.25 * Math.sin(t * 5); ANG.halo.scale.setScalar(pulse); ANG.light.intensity = 160 * seg(t, T_.ANG - 1.0, T_.LURE) * pulse; ANG.bulb.visible = true;
    if (prey.visible) { ANG.updateMatrixWorld(true); const lure = ANG.bulb.getWorldPosition(V(0, 0, 0)); const kp = seg(t, T_.PREY - 0.6, T_.CHOMP, x => x); const st = lure.clone().add(V(8, -12, 16));
      prey.position.copy(st.lerp(lure.clone().add(V(1.2, -0.5, 0.8)), kp)); prey.rotation.set(0, yawTo(lure.x - prey.position.x, lure.z - prey.position.z), 0); prey.tail.rotation.y = 0.5 * Math.sin(t * 18); } }
  // the sperm whale and the giant squid
  whale.visible = vis(t, T_.K2 - 0.5, T_.K3 + 0.3); SQUID.visible = vis(t, T_.SOME - 0.6, T_.K3 + 0.3);
  if (whale.visible) { whale.position.set(lerp(-330, -40, seg(t, T_.K2 - 0.5, T_.SOME, outQ)) + 30 * seg(t, T_.SOME, T_.K3 + 0.3, lin) + 200 * seg(t, T_.K3 - 0.6, T_.K3 + 0.3, inQ), -10, -60); whale.rotation.set(-0.12, PI / 2, 0.05 * Math.sin(t)); whale.tail.rotation.x = 0.35 * Math.sin(t * 1.8);
    if (SQUID.visible) { whale.updateMatrixWorld(true); const hp = whale.localToWorld(V(0, 0, 62)); const fight = Math.sin(t * 3);
      SQUID.position.copy(hp).add(V(48, 6 + 4 * fight, 18)); SQUID.rotation.set(0.2 * fight, -PI / 2 - 0.4, 0.15 * fight);
      SQUID.updateMatrixWorld(true);
      SQUID.arms.forEach((tb, i) => { const a = i / 10 * 2 * PI, base = V(7 * Math.cos(a), 7 * Math.sin(a), 6), loc = SQUID.worldToLocal(whale.localToWorld(V(22 * Math.cos(a + t * 0.6), 22 * Math.sin(a + t * 0.6), 70 + 10 * (i % 3))));
        const mid = base.clone().lerp(loc, 0.5).add(V(6 * Math.sin(t * 4 + i), 6 * Math.cos(t * 3 + i), 0)); setArm(tb, [base, base.clone().lerp(mid, 0.5), mid, loc], i < 8 ? 1.6 : 0.9); }); } }
  // the beaked whale
  beaked.visible = vis(t, T_.K3 - 0.2, T_.TITAN + 0.5);
  if (beaked.visible) { const k = (t - T_.K3 + 0.2) / (T_.TITAN + 0.7 - T_.K3); beaked.position.set(lerp(-110, 100, k), lerp(45, -25, k), -10); beaked.rotation.set(0.55, PI / 2, 0); beaked.tail.rotation.x = 0.4 * Math.sin(t * 2.4); }
  // the Titanic hologram
  TITAN.visible = vis(t, T_.TITAN - 0.3, T_.ABYZ - 0.2);
  if (TITAN.visible) { const a = seg(t, T_.TITAN - 0.3, T_.TITAN + 1.2) * (1 - seg(t, T_.ABY0 - 0.6, T_.ABYZ - 0.2)); TITAN.position.set(40, -40, -900); TITAN.rotation.set(0.05, 0.35 + 0.02 * (t - T_.TITAN), -0.06);
    TITAN.traverse(o => { if (o.material && o.material.userData.base == null) o.material.userData.base = o.material.opacity; if (o.material) o.material.opacity = o.material.userData.base * a * (0.85 + 0.15 * Math.sin(t * 9 + o.id)); }); }
  // the dumbo octopus
  DUMBO.visible = vis(t, T_.FLAP - 1.0, T_.K6 + 0.6);
  if (DUMBO.visible) { const k = seg(t, T_.FLAP - 1.0, T_.DUMBO + 0.6, outQ); DUMBO.position.set(lerp(-40, -9, k), lerp(-12, 6, k) + 1.4 * Math.sin(t * 2.4), 9); DUMBO.rotation.set(0.1 * Math.sin(t * 2.4), 0.6, 0);
    DUMBO.ears.forEach(e => e.rotation.z = e.userData.s * 0.55 * Math.sin(t * 4.8)); DUMBO.skirt.scale.set(1 + 0.1 * Math.sin(t * 4.8), 1, 1 + 0.1 * Math.sin(t * 4.8)); }
  // over the edge and into the trench
  const edgeK = t - T_.K6;
  plain.visible = vis(t, T_.K6 - 3, T_.HADZ + 2);
  if (plain.visible) { const top = t < T_.EDGE ? lerp(-75, -35, seg(t, T_.K6 - 3, T_.EDGE, lin)) : -35 + 30 * (t - T_.EDGE); plain.position.set(lerp(-435, -510, seg(t, T_.K6, T_.EDGE + 1.5)), top - 150, -80); }
  WALLS.visible = t > T_.EDGE - 1 && t < T_.LAND;
  if (WALLS.visible) { const s = S(t) * 1.6, close = seg(t, T_.HADZ, T_.LAND);
    for (const w of WALL) { const off = w.userData.sx < 0 ? 0 : 230, y = (((s + off + w.userData.k * 700) % 1400) + 1400) % 1400 - 700;
      w.position.set(w.userData.sx < 0 ? lerp(-170, -135, close) : lerp(280, 170, close), y, -60); } }
  // the bottom
  const floorY = -9.6 - (10935 - d) * UNIT; FLOOR.visible = floorY > -1600; FLOOR.position.y = floorY; ROCKS.visible = FLOOR.visible; ROCKS.position.y = floorY;
  // the snailfish
  SNAIL.visible = vis(t, T_.SNAIL - 1.2, T_.EVER + 0.6);
  if (SNAIL.visible) { const k = seg(t, T_.SNAIL - 1.2, T_.SNAIL + 0.6, outQ); SNAIL.position.set(lerp(40, 16, k), 4 + 0.5 * Math.sin(t * 2), 5); SNAIL.rotation.set(0, -PI / 2 - 0.3, 0.06 * Math.sin(t * 3)); SNAIL.tail.rotation.y = 0.3 * Math.sin(t * 6); SNAIL.scale.setScalar(1.3); }
  // scavengers and the plastic bag
  AMPH.forEach((a, i) => { a.visible = t > T_.LAND - 1; if (!a.visible) return; const k = seg(t, T_.SCAV - 1.5 + i * 0.2, T_.SCAV + 2.0 + i * 0.2), ang = i / AMPH.length * 2 * PI + 0.4;
    const r = lerp(34, 7 + 1.5 * (i % 3), k); a.position.set(r * Math.cos(ang), -9.6 + 0.1 * Math.abs(Math.sin(t * 9 + i)), r * Math.sin(ang) + 2); a.rotation.y = yawTo(-Math.cos(ang), -Math.sin(ang)); });
  BAG.visible = t > T_.BAG - 2.2;
  if (BAG.visible) { const k = seg(t, T_.BAG - 2.2, T_.BAG + 0.9, x => x); const top = headW().add(V(0, 3.2, 0));
    if (t < T_.BAG + 0.9) { BAG.position.set(lerp(-8, top.x, k) + 3 * Math.sin(t * 2), lerp(40, top.y, k), lerp(4, top.z, k)); BAG.rotation.set(0.4 * Math.sin(t * 1.7), t * 0.5, 0.3 * Math.sin(t * 2.3)); }
    else if (t < T_.REALLY + 0.4) { BAG.position.copy(top); BAG.rotation.set(-0.3, 0, 0.1); }
    else { red.root.updateMatrixWorld(true); const hw = handW(red, 0); BAG.position.copy(hw).add(V(0, -3, 0)); BAG.rotation.set(0.1, 0.4, 0.15 * Math.sin(t * 2)); }
    BAG.scale.setScalar(0.9); }
  // silt
  SILT.forEach((m, i) => { const k = (t - T_.LAND) / 3.5; m.visible = k > 0 && k < 1; if (!m.visible) return; const a = i / SILT.length * 2 * PI;
    m.position.set((6 + 26 * outQ(k)) * Math.cos(a), -9 + 5 * outQ(k) * hash(i), (6 + 26 * outQ(k)) * Math.sin(a)); m.scale.setScalar(3 + 6 * k); m.material.opacity = 0.65 * (1 - k); });
  // bubbles
  BUB.forEach((b, i) => { const per = t < T_.SUIT ? 3.2 : 1.6, ph = ((t + i * per / BUB.length) % per) / per; const on = below && t > T_.SPLASH + 0.6 && !frozen(t) && t < T_.LAND + 4 && (t < T_.SUIT ? i % 4 === 0 : true);
    b.visible = on; if (!on) return; red.root.updateMatrixWorld(true); const h = headW(); const src = t < T_.SUIT ? h.add(V(0, -0.6, 3.2)) : h.add(V(-1.5, -3.2, -2.6));
    b.position.copy(src).add(V(2 * Math.sin(ph * 9 + i), ph * 60, 0)); b.scale.setScalar(0.6 + 0.8 * hash(i)); });
  // water colour, fog and sky
  const camUnder = cam.position.y < surfY - 0.2;
  if (!camUnder) { scene.background = SKY; scene.fog.color.set('#cfeeff'); scene.fog.near = 200; scene.fog.far = 2600; }
  else { const wc = stops(WSTOPS, d); scene.background = BG; setBg(wc); scene.fog.color.set(wc);
    const fk = clamp(d / 1000); scene.fog.near = lerp(30, 4, fk); scene.fog.far = lerp(700, 520, fk); }
  seaBot.visible = camUnder; seaTop.visible = !camUnder;
}

// ---------------------------------------------------------------- cameras
const O = (tg, dd, yaw, pitch) => { const y = yaw * PI / 180, p = pitch * PI / 180; return [[tg[0] + dd * Math.sin(y) * Math.cos(p), tg[1] + dd * Math.sin(p), tg[2] + dd * Math.cos(y) * Math.cos(p)], tg]; };
const K = (t, tg, dd, yaw, pitch, fov) => [t, ...O(tg, dd, yaw, pitch), fov];
const RC = [0, 2, 0];   // Red's middle
const CAMK = [
  // surface
  K(0, [-8, 8, -2], 58.0, 35, 12, 36), K(T_.SPLASH - 0.05, [-4, 6, -1], 54.0, 35, 12, 36),
  K(T_.SPLASH, [0, 6, 0], 46.0, 25, 10, 36), K(cs('1', 1) - 0.05, [0, 7, 0], 40.0, 20, 10, 34),
  K(cs('1', 1), [0, 7, 0], 70.0, 10, 32, 38), K(cs('1', 5) - 0.05, [0, 7, 0], 74.0, 5, 32, 38),
  K(cs('1', 5), [0, 8, 0], 30.0, 15, 8, 34), K(T_.SINK - 0.05, [0, 8, 0], 26.0, 15, 8, 34),
  K(T_.SINK, [0, 2, 0], 34.0, 0, -28, 40), K(T_.HUD - 0.05, [0, 0, 0], 42.0, 0, -32, 42),
  // without the suit
  K(T_.HUD, [0, 5, 0], 48.6, 22, 8, 34), K(T_.TEN - 0.05, [0, 5, 0], 43.2, 22, 6, 34),
  K(T_.TEN, [0, 9, 0], 29.7, 10, 4, 32), K(T_.TWENTY - 0.05, [0, 9, 0], 24.8, 10, 4, 32),
  K(T_.TWENTY, [0, 5, 0], 59.4, -10, 18, 36), K(T_.FORTY - 0.9, [0, 5, 0], 54.0, -10, 24, 36),
  K(T_.FORTY - 0.85, [8, 2, -3], 44.0, 5, 6, 34), K(T_.FREE - 0.05, [8, 2, -3], 40.0, 5, 6, 34),
  K(T_.FREE, [0, 5, 0], 40.5, 30, 10, 34), K(T_.BOAT - 0.05, [0, 5, 0], 35.1, 30, 10, 34),
  K(T_.BOAT, [0, 9, 0], 23.1, 8, 4, 32), K(T_.SUIT - 0.05, [0, 9, 0], 22.3, 8, 4, 32),
  K(T_.SUIT, [0, 5, 0], 26.0, 15, 6, 34), K(T_.LAMP - 0.05, [0, 6, 0], 22.0, 15, 6, 34),
  K(T_.LAMP, [0, 9, 0], 26.4, -25, 10, 32), K(T_.SUN0 - 0.05, [0, 9, 0], 24.8, -25, 10, 32),
  K(T_.SUN0, [0, 5, 0], 54.0, 0, -18, 38), K(T_.SUNZ - 0.05, [0, 5, 0], 48.6, 0, -18, 38),
  // the sunlight zone
  K(T_.SUNZ, [0, 4, -14], 70.0, 10, 6, 38), K(T_.LIFE + 2, [0, 6, -12], 62.0, 20, 6, 38),
  K(T_.TURT - 0.4, [-10, 10, 8], 40.0, 15, 4, 34), K(T_.H100 - 0.05, [-24, 9, 10], 38.0, 25, 4, 34),
  K(T_.H100, [0, 5, 0], 67.5, -20, 4, 36), K(T_.GREY - 0.05, [0, 5, 0], 59.4, -20, 4, 36),
  K(T_.GREY, [0, 6, 0], 30, 12, 6, 32), K(T_.H200 - 0.05, [0, 6, 0], 28, 12, 6, 32),
  K(T_.H200, [0, 5, 0], 51.3, 0, -45, 38), K(T_.TWIZ - 0.05, [0, 5, 0], 70.2, 0, -55, 40),
  K(T_.TWIZ, [0, 5, 0], 54.0, 25, 6, 36), K(T_.MIGR - 0.05, [0, 5, 0], 48.6, 25, 6, 36),
  K(T_.MIGR, [0, 5, 0], 78.3, 10, -6, 40), K(T_.SUB - 2.4, [0, 5, 0], 72.9, 10, -4, 40),
  K(T_.SUB - 2.35, [20, 25, -40], 160, 15, 2, 42), K(T_.LOOK - 0.05, [40, 25, -40], 150, 15, 2, 42),
  K(T_.LOOK, [8, 6, 4], 50, -15, 4, 36), K(T_.BARREL - 0.05, [8, 6, 4], 46, -18, 4, 36),
  K(T_.BARREL, [10, 9, 4], 34, -22, 8, 34), K(T_.LIGHT - 0.05, [10, 9, 4], 31, -28, 10, 34),
  K(T_.LIGHT, [0, 5, 0], 94.5, 0, 6, 40), K(T_.BURJ - 0.05, [0, 5, 0], 81.0, 10, 6, 40),
  K(T_.BURJ, [0, 5, 0], 48.6, -15, 4, 36), K(T_.K1 - 0.05, [0, 5, 0], 43.2, -15, 4, 36),
  K(T_.K1, [0, 9, 0], 26.4, 0, 4, 32), K(T_.MIDZ - 0.05, [0, 9, 0], 36.3, 0, 4, 34),
  // the midnight zone
  K(T_.MIDZ, [0, 5, 0], 45.9, 20, 6, 36), K(T_.ANG - 1.05, [0, 5, 0], 40.5, 20, 6, 36),
  K(T_.ANG - 1.0, [-6, 5, 6], 44, 40, 6, 34), K(T_.PREY - 0.05, [-8, 5, 6], 40, 40, 6, 34),
  K(T_.PREY, [-4, 6, 10], 40, 60, 6, 34), K(T_.CHOMP + 0.8, [-8, 5, 8], 30, 60, 6, 34),
  K(T_.CHOMP + 0.85, [-4, 4, 4], 34.0, 30, 6, 34), K(T_.K2 - 0.05, [-4, 4, 4], 32.0, 30, 6, 34),
  K(T_.K2, [0, -5, -60], 180.0, 10, 6, 42), K(T_.SOME - 0.05, [20, -5, -80], 170.0, 10, 6, 42),
  K(T_.SOME, [45, 0, -60], 130, 15, 6, 40), K(T_.K3 - 0.05, [60, 0, -60], 120, 15, 6, 40),
  K(T_.K3, [0, 10, -20], 90.0, 10, 2, 40), K(T_.TITAN - 0.05, [0, 0, -20], 90.0, 10, 2, 40),
  K(T_.TITAN, [0, -20, -400], 470.0, 8, 4, 42), K(T_.ABY0 - 0.05, [0, -20, -400], 440.0, 12, 4, 42),
  K(T_.ABY0, [0, 5, 0], 54.0, 0, 10, 38), K(T_.ABYZ + 1, [0, 5, 0], 48.6, 0, 10, 38),
  // the abyss
  K(T_.ABYZ + 1.05, [0, 5, 0], 40.5, 25, 4, 34), K(T_.COLD - 0.05, [0, 5, 0], 35.1, 25, 4, 34),
  K(T_.COLD, [0, 9, 0], 24.8, -15, 4, 32), K(T_.SNOW - 0.05, [0, 9, 0], 23.1, -15, 4, 32),
  K(T_.SNOW, [0, 5, 0], 81.0, 10, 20, 40), K(T_.FLAP - 1.05, [0, 5, 0], 70.2, 10, 20, 40),
  K(T_.FLAP - 1.0, [-4, 5, 5], 46, 35, 6, 34), K(T_.K6 - 0.05, [-4, 5, 5], 42, 35, 6, 34),
  K(T_.K6, [-20, -10, 0], 95, 50, 14, 42), K(T_.HAD0 - 0.05, [-10, -8, 0], 85, 45, 10, 42),
  // the hadal zone
  K(T_.HAD0, [0, 5, 0], 81.0, 0, -40, 42), K(T_.K83 - 0.05, [0, 5, 0], 67.5, 0, -40, 42),
  K(T_.K83, [8, 6, 3], 44, 30, 6, 34), K(T_.EVER - 0.05, [9, 6, 3], 40, 30, 6, 34),
  K(T_.EVER, [0, 5, 0], 62.1, -20, 8, 36), K(T_.ELE - 0.05, [0, 5, 0], 56.7, -20, 8, 36),
  K(T_.ELE, [0, 9, 0], 26.4, 10, 4, 32), K(T_.WHILE - 0.05, [0, 9, 0], 24.8, 10, 4, 32),
  K(T_.WHILE, [0, 5, 0], 54.0, 15, 10, 36), K(T_.THEN - 0.05, [0, 5, 0], 45.9, 15, 10, 36),
  K(T_.THEN, [0, -2, 0], 44.0, 10, 20, 38), K(T_.LAND + 0.6, [0, -4, 0], 50.0, 10, 18, 38),
  // the bottom of the world
  K(T_.LAND + 0.65, [0, 0, 0], 70.0, 0, 12, 40), K(T_.FREEZE - 0.05, [0, 0, 0], 62.0, 8, 12, 40),
  K(T_.FREEZE, [0, 3, 0], 46, 20, 6, 34), K(T_.MUD - 0.05, [0, 3, 0], 42, 20, 6, 34),
  K(T_.MUD, [0, -6, 2], 46, 25, 22, 34), K(T_.BAG - 2.3, [0, -6, 2], 42, 25, 22, 34),
  K(T_.BAG - 2.25, [0, 2, 0], 44, 15, 8, 34), K(T_.SPACE - 0.05, [0, 1, 0], 40, 15, 8, 34),
  K(T_.SPACE, [0, -2, 0], 64, 0, 8, 38), K(T_.BACK - 0.05, [0, -2, 0], 58, 0, 8, 38),
  K(T_.BACK, [0, 18, 0], 48, 0, -24, 42), K(T_.NEXT - 0.05, [0, 22, 0], 52, 0, -26, 44),
  K(T_.NEXT, [0, 0, 0], 50.0, 10, 8, 38), K(END, [0, 0, 0], 58.0, 10, 8, 38),
];
function camAt(t) {
  let i = 0; while (i < CAMK.length - 1 && CAMK[i + 1][0] <= t) i++;
  const a = CAMK[i], b = CAMK[Math.min(i + 1, CAMK.length - 1)];
  const k = b[0] - a[0] < 0.1 ? 0 : sm((t - a[0]) / (b[0] - a[0]));
  const pos = V(...a[1]).lerp(V(...b[1]), k), tg = V(...a[2]).lerp(V(...b[2]), k), fov = lerp(a[3], b[3], k);
  const dist = pos.distanceTo(tg);
  let sh = 0; for (const [t0, s] of [[T_.SPLASH, 0.03], [T_.CHOMP, 0.03], [T_.EDGE, 0.02], [T_.LAND, 0.05]]) if (t > t0) sh += s * Math.exp(-(t - t0) * 6);
  pos.x += sh * dist * Math.sin(t * 61) + 0.005 * dist * Math.sin(t * 0.9); pos.y += sh * dist * Math.cos(t * 53) + 0.004 * dist * Math.sin(t * 1.3 + 1);
  cam.position.copy(pos); cam.fov = fov; cam.updateProjectionMatrix(); cam.lookAt(tg);
}
const scr = v => { const p = v.clone().project(cam); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H]; };

// ---------------------------------------------------------------- 2D overlays
function wrapLines(txt, maxW) { const words = txt.split(' '), out = []; let cur = '';
  for (const w of words) { const tr = cur ? cur + ' ' + w : w; if (ctx.measureText(tr).width > maxW && cur) { out.push(cur); cur = w; } else cur = tr; } if (cur) out.push(cur); return out; }
function caption(t) {
  const c = CAPS.find(c => t >= c[0] && t < c[1]); if (!c) return;
  const a = seg(t, c[0], c[0] + 0.1) * (1 - seg(t, c[1] - 0.1, c[1]));
  ctx.save(); ctx.globalAlpha = a; ctx.font = `800 25px ${FONT}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  const L = wrapLines(c[2], 640); const y0 = 500 - (L.length - 1) * 30;
  ctx.lineJoin = 'round'; ctx.lineWidth = 6.5; ctx.strokeStyle = 'rgba(10,14,30,.92)'; ctx.fillStyle = '#ffffff';
  L.forEach((l, i) => { ctx.strokeText(l, W / 2 - 40, y0 + i * 30); ctx.fillText(l, W / 2 - 40, y0 + i * 30); }); ctx.restore();
}
function smallText(txt, x, y, t, t0, t1, size = 22, col = '#ffffff', wob = 0) { if (t < t0 || t > t1) return; const a = seg(t, t0, t0 + 0.12) * (1 - seg(t, t1 - 0.12, t1));
  ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y + wob * Math.sin(t * 20)); ctx.font = `italic 900 ${size}px ${FONT}`; ctx.textAlign = 'center';
  ctx.lineWidth = size * 0.22; ctx.strokeStyle = INK; ctx.lineJoin = 'round'; ctx.fillStyle = col; ctx.strokeText(txt, 0, 0); ctx.fillText(txt, 0, 0); ctx.restore(); }
function panel(x, y, w, h, a = 0.78) { ctx.fillStyle = `rgba(8,14,34,${a})`; ctx.beginPath(); roundRect(x, y, w, h, 14); ctx.fill(); ctx.strokeStyle = 'rgba(127,231,255,.55)'; ctx.lineWidth = 2; ctx.stroke(); }
const fmt = n => Math.round(n).toLocaleString('en-US');
const ZONES = [[0, 200, 'SUNLIGHT', '#3cc0ee'], [200, 1000, 'TWILIGHT', '#1f5fae'], [1000, 4000, 'MIDNIGHT', '#14204a'], [4000, 6000, 'ABYSS', '#0c1230'], [6000, 11000, 'HADAL', '#06081a']];
const gy = d => 74 + 352 * Math.sqrt(clamp(d / 11000));
function hud(t, d) {
  const a = seg(t, T_.HUD, T_.HUD + 0.6) * (1 - seg(t, T_.NEXT - 0.2, T_.NEXT + 0.4)); if (a <= 0) return;
  ctx.save(); ctx.globalAlpha = a;
  // gauge
  const gx = 912; panel(882, 58, 64, 384, 0.6);
  for (const [z0, z1, , c] of ZONES) { ctx.fillStyle = c; ctx.fillRect(gx - 9, gy(z0), 18, gy(z1) - gy(z0)); }
  ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 2; ctx.strokeRect(gx - 9, gy(0), 18, gy(11000) - gy(0));
  for (const [dd, lab] of [[330, 'Eiffel'], [828, 'Burj'], [3800, 'Titanic'], [8849, 'Everest']]) { if (d < dd - 20) continue; ctx.fillStyle = '#ffcf33'; ctx.fillRect(gx - 14, gy(dd) - 1, 28, 2); }
  const my = gy(d); ctx.fillStyle = '#ff5a4f'; ctx.beginPath(); ctx.moveTo(gx - 16, my); ctx.lineTo(gx - 30, my - 9); ctx.lineTo(gx - 30, my + 9); ctx.fill(); ctx.strokeStyle = '#ffffff'; ctx.stroke();
  ctx.fillStyle = 'rgba(255,90,79,.35)'; ctx.fillRect(gx - 9, gy(0), 18, my - gy(0));
  ctx.font = `800 12px ${FONT}`; ctx.fillStyle = '#ffffff'; ctx.textAlign = 'center'; ctx.fillText('0 m', gx, 70); ctx.fillText('11 km', gx, 438);
  // readout
  panel(690, 16, 180, 132);
  const zone = ZONES.find(z => d < z[1]) || ZONES[4];
  ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#7fe7ff'; ctx.font = `800 13px ${FONT}`; ctx.fillText(zone[2] + ' ZONE', 706, 34);
  ctx.fillStyle = '#ffffff'; ctx.font = `900 34px ${FONT}`; ctx.fillText(fmt(d) + ' m', 704, 66);
  const pp = 1 + d / 10, pk = bump(t, T_.PRESS - 0.1, T_.PRESS + 0.3, T_.PRESS + 2.5) + bump(t, T_.K1000 - 0.1, T_.K1000 + 0.3, T_.K1000 + 3) + bump(t, T_.TEN, T_.TEN + 0.3, T_.TEN + 2.5);
  ctx.font = `800 16px ${FONT}`; ctx.fillStyle = pk > 0.05 ? '#ffcf33' : '#ffffff'; ctx.fillText('PRESSURE  x' + (pp < 10 ? pp.toFixed(1) : fmt(pp)), 706, 97 - 2 * pk);
  const tk = bump(t, T_.TEMP - 0.1, T_.TEMP + 0.3, T_.TEMP + 2.5) + bump(t, T_.COLD - 0.1, T_.COLD + 0.3, T_.COLD + 2.5);
  ctx.fillStyle = tk > 0.05 ? '#7fe7ff' : '#ffffff'; ctx.fillText('WATER  ' + Math.round(tempAt(d)) + '°C', 706, 117);
  const secs = d / 0.65, hh = Math.floor(secs / 3600), mm = Math.floor(secs % 3600 / 60), yk = bump(t, T_.Y1960, T_.Y1960 + 0.3, T_.THEN);
  ctx.fillStyle = yk > 0.05 ? '#ffcf33' : 'rgba(255,255,255,.75)'; ctx.font = `800 ${13 + 3 * yk}px ${FONT}`; ctx.fillText('FALLING FOR  ' + hh + 'h ' + String(mm).padStart(2, '0') + 'm', 706, 136 - 0 * yk);
  ctx.restore();
}
function zoneCard(t, t0, t1, name, range, col) {
  if (t < t0 || t > t1) return; const a = seg(t, t0, t0 + 0.3) * (1 - seg(t, t1 - 0.4, t1));
  ctx.save(); ctx.globalAlpha = a; const k = seg(t, t0, t0 + 0.6, outQ);
  const g = ctx.createLinearGradient(0, 150, 0, 330); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(0.5, 'rgba(4,8,22,.7)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(0, 150, W, 180);
  ctx.strokeStyle = col; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(W / 2 - 40 - 200 * k, 282); ctx.lineTo(W / 2 - 40 + 200 * k, 282); ctx.stroke(); ctx.restore();
  bigText(name, W / 2 - 40, 232, t, t0 + 0.1, t1, 54, col);
  ctx.save(); ctx.globalAlpha = a * seg(t, t0 + 0.4, t0 + 0.7); ctx.textAlign = 'center'; ctx.font = `800 24px ${FONT}`; ctx.fillStyle = '#ffffff'; ctx.fillText(range, W / 2 - 40, 312); ctx.restore();
}
function label(t, t0, t1, l1, l2, x = 40, y = 360, col = '#ffcf33') {
  if (t < t0 || t > t1) return; const k = seg(t, t0, t0 + 0.35, outBack), out = seg(t, t1 - 0.3, t1);
  ctx.save(); ctx.translate(-460 * (1 - k) - 460 * out, 0); ctx.font = `900 24px ${FONT}`; const w = Math.max(ctx.measureText(l1).width, 220) + 40;
  ctx.fillStyle = 'rgba(8,14,34,.86)'; ctx.beginPath(); roundRect(x, y, w, l2 ? 74 : 46, 12); ctx.fill(); ctx.fillStyle = col; ctx.fillRect(x, y, 8, l2 ? 74 : 46);
  ctx.fillStyle = '#ffffff'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillText(l1, x + 22, y + 23);
  if (l2) { ctx.fillStyle = '#9fdcff'; ctx.font = `700 17px ${FONT}`; ctx.fillText(l2, x + 22, y + 54); } ctx.restore();
}
// the opening cross-section of the trench, with Everest inside it
function crossSection(t, t0, t1) {
  if (t < t0 || t > t1) return; const a = seg(t, t0, t0 + 0.4) * (1 - seg(t, t1 - 0.4, t1));
  const E0 = cs('1', 4);
  ctx.save(); ctx.globalAlpha = a;
  const sk = ctx.createLinearGradient(0, 0, 0, 110); sk.addColorStop(0, '#5fb8ff'); sk.addColorStop(1, '#cdeeff'); ctx.fillStyle = sk; ctx.fillRect(0, 0, W, 110);
  const wa = ctx.createLinearGradient(0, 110, 0, H); wa.addColorStop(0, '#2aa3e0'); wa.addColorStop(0.3, '#0d4f96'); wa.addColorStop(1, '#020818'); ctx.fillStyle = wa; ctx.fillRect(0, 110, W, H - 110);
  const top = 110, bot = 430, depthPx = d => top + (bot - top) * d / 11000;
  ctx.fillStyle = '#3a3448'; ctx.beginPath(); ctx.moveTo(0, H); ctx.lineTo(0, depthPx(4200)); ctx.lineTo(260, depthPx(4500)); ctx.lineTo(380, depthPx(6200)); ctx.lineTo(450, depthPx(10935)); ctx.lineTo(500, depthPx(10935)); ctx.lineTo(560, depthPx(6800)); ctx.lineTo(640, depthPx(3500)); ctx.lineTo(760, depthPx(3000)); ctx.lineTo(W, depthPx(4000)); ctx.lineTo(W, H); ctx.fill();
  ctx.strokeStyle = '#7f7896'; ctx.lineWidth = 3; ctx.stroke();
  // Everest dropped in
  const ek = seg(t, E0 + 0.6, E0 + 1.6, outQ), base = depthPx(10935), ht = (bot - top) * 8849 / 11000, ey = lerp(-ht - 20, 0, ek);
  if (t > E0 + 0.5) { ctx.save(); ctx.translate(0, ey); ctx.fillStyle = '#8a8296'; ctx.beginPath(); ctx.moveTo(400, base); ctx.lineTo(440, base - ht * 0.7); ctx.lineTo(462, base - ht); ctx.lineTo(486, base - ht * 0.72); ctx.lineTo(540, base); ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 3; ctx.stroke();
    ctx.fillStyle = '#ffffff'; ctx.beginPath(); ctx.moveTo(449, base - ht * 0.82); ctx.lineTo(462, base - ht); ctx.lineTo(477, base - ht * 0.84); ctx.lineTo(468, base - ht * 0.8); ctx.lineTo(458, base - ht * 0.86); ctx.fill(); ctx.restore(); }
  // labels
  ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.font = `900 20px ${FONT}`;
  const lk = seg(t, t0 + 1.0, t0 + 1.5); ctx.globalAlpha = a * lk; ctx.strokeStyle = '#ffcf33'; ctx.lineWidth = 3; ctx.setLineDash([8, 6]); ctx.beginPath(); ctx.moveTo(475, 112); ctx.lineTo(475, depthPx(10935)); ctx.stroke(); ctx.setLineDash([]);
  ctx.fillStyle = '#ffcf33'; ctx.fillText('10,935 m', 600, depthPx(10935) - 10); ctx.font = `800 16px ${FONT}`; ctx.fillStyle = '#ffffff'; ctx.fillText('CHALLENGER DEEP', 600, depthPx(10935) + 14);
  if (t > E0 + 1.6) { ctx.globalAlpha = a * seg(t, E0 + 1.6, E0 + 2.0); ctx.font = `900 18px ${FONT}`; ctx.fillStyle = '#ffffff'; ctx.textAlign = 'right'; ctx.fillText('MOUNT EVEREST 8,849 m', 430, base - ht * 0.5);
    ctx.fillStyle = '#7fe7ff'; ctx.fillText('still 2 km underwater!', 430, base - ht - 14); }
  ctx.globalAlpha = a; ctx.textAlign = 'center'; ctx.font = `900 18px ${FONT}`; ctx.fillStyle = '#e8413c'; ctx.beginPath(); ctx.arc(475, 108, 7, 0, 2 * PI); ctx.fill(); ctx.fillStyle = INK; ctx.fillText('YOU', 475, 86);
  ctx.restore();
}
function edgeInset(t, t0, t1) { if (t < t0 || t > t1) return; const a = seg(t, t0, t0 + 0.3) * (1 - seg(t, t1 - 0.3, t1));
  ctx.save(); ctx.globalAlpha = a; panel(40, 100, 300, 230); ctx.save(); ctx.beginPath(); roundRect(42, 102, 296, 226, 12); ctx.clip();
  const g = ctx.createLinearGradient(0, 102, 0, 328); g.addColorStop(0, '#0c1a3a'); g.addColorStop(1, '#02040c'); ctx.fillStyle = g; ctx.fillRect(42, 102, 296, 226);
  ctx.fillStyle = '#5a5468'; ctx.strokeStyle = '#a59fb2'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(42, 330); ctx.lineTo(42, 190); ctx.lineTo(180, 190); ctx.lineTo(205, 330); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(340, 330); ctx.lineTo(340, 200); ctx.lineTo(300, 200); ctx.lineTo(268, 330); ctx.closePath(); ctx.fill(); ctx.stroke();
  const k = seg(t, t0 + 0.3, t1 - 0.4, lin), px = lerp(150, 236, seg(k, 0, 0.45)), py = k < 0.45 ? lerp(130, 176, k / 0.45) : lerp(176, 320, (k - 0.45) / 0.55);
  ctx.strokeStyle = 'rgba(255,90,79,.6)'; ctx.setLineDash([5, 5]); ctx.beginPath(); ctx.moveTo(150, 130); ctx.lineTo(236, 176); ctx.lineTo(236, 320); ctx.stroke(); ctx.setLineDash([]);
  ctx.fillStyle = '#ff5a4f'; ctx.beginPath(); ctx.arc(px, py, 8, 0, 2 * PI); ctx.fill(); ctx.strokeStyle = '#fff'; ctx.lineWidth = 2; ctx.stroke();
  ctx.font = `800 13px ${FONT}`; ctx.fillStyle = '#fff'; ctx.textAlign = 'left'; ctx.fillText('SEA FLOOR 6,000 m', 52, 180); ctx.fillStyle = '#ffcf33'; ctx.textAlign = 'center'; ctx.fillText('THE TRENCH', 236, 120);
  ctx.restore(); ctx.restore(); }
function lungs(t, t0, t1) { if (t < t0 || t > t1) return; const a = seg(t, t0, t0 + 0.3) * (1 - seg(t, t1 - 0.3, t1)), k = seg(t, t0 + 0.6, t0 + 2.2);
  ctx.save(); ctx.globalAlpha = a; panel(40, 120, 230, 220); ctx.textAlign = 'center'; ctx.font = `900 20px ${FONT}`; ctx.fillStyle = '#ffffff'; ctx.fillText('YOUR LUNGS', 155, 146);
  const s = lerp(1, 0.62, k); for (const sx of [-1, 1]) { ctx.save(); ctx.translate(155 + sx * 40, 236); ctx.scale(s, s); ctx.fillStyle = '#ff8fb1'; ctx.strokeStyle = INK; ctx.lineWidth = 4; ctx.beginPath(); ctx.ellipse(0, 0, 32, 58, sx * 0.2, 0, 2 * PI); ctx.fill(); ctx.stroke(); ctx.restore(); }
  ctx.strokeStyle = INK; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(155, 170); ctx.lineTo(155, 200); ctx.stroke();
  ctx.font = `900 26px ${FONT}`; ctx.fillStyle = k > 0.9 ? '#ffcf33' : '#ffffff'; ctx.fillText(Math.round(lerp(100, 50, k)) + '%', 155, 322); ctx.restore(); }
function tower(t, t0, t1, kind) { if (t < t0 || t > t1) return; const a = seg(t, t0, t0 + 0.4) * (1 - seg(t, t1 - 0.4, t1));
  ctx.save(); ctx.globalAlpha = a * 0.9; ctx.strokeStyle = '#bfefff'; ctx.fillStyle = 'rgba(191,239,255,.12)'; ctx.lineWidth = 2.5; const x = 120, b = 470, h = 380, grow = seg(t, t0, t0 + 1.2, outQ);
  ctx.save(); ctx.beginPath(); ctx.rect(0, b - h * grow - 10, W, h + 20); ctx.clip();
  if (kind === 'eiffel') { ctx.beginPath(); ctx.moveTo(x - 70, b); ctx.quadraticCurveTo(x - 20, b - 160, x - 6, b - h); ctx.lineTo(x + 6, b - h); ctx.quadraticCurveTo(x + 20, b - 160, x + 70, b); ctx.closePath(); ctx.fill(); ctx.stroke();
    for (const [yy, ww] of [[b - 110, 44], [b - 230, 20]]) { ctx.beginPath(); ctx.moveTo(x - ww, yy); ctx.lineTo(x + ww, yy); ctx.stroke(); }
    ctx.beginPath(); ctx.arc(x, b, 34, PI, 2 * PI); ctx.stroke(); for (let i = 0; i < 10; i++) { const yy = b - 20 - i * 34; ctx.beginPath(); ctx.moveTo(x - 50 + i * 4.5, yy); ctx.lineTo(x + 50 - i * 4.5, yy - 30); ctx.stroke(); } }
  else { ctx.beginPath(); ctx.moveTo(x - 46, b); ctx.lineTo(x - 40, b - 160); ctx.lineTo(x - 24, b - 160); ctx.lineTo(x - 18, b - 280); ctx.lineTo(x - 8, b - 280); ctx.lineTo(x - 3, b - h); ctx.lineTo(x + 3, b - h); ctx.lineTo(x + 8, b - 280); ctx.lineTo(x + 18, b - 280); ctx.lineTo(x + 24, b - 160); ctx.lineTo(x + 40, b - 160); ctx.lineTo(x + 46, b); ctx.closePath(); ctx.fill(); ctx.stroke();
    for (let i = 0; i < 16; i++) { const yy = b - 12 - i * 18; ctx.beginPath(); ctx.moveTo(x - 30, yy); ctx.lineTo(x + 30, yy); ctx.stroke(); } }
  ctx.restore(); ctx.restore(); }
function everest(t, t0, t1) { if (t < t0 || t > t1) return; const a = seg(t, t0, t0 + 0.4) * (1 - seg(t, t1 - 0.4, t1)), k = seg(t, t0, t0 + 1.4, outQ);
  ctx.save(); ctx.globalAlpha = a * 0.92; ctx.translate(0, (1 - k) * 260); ctx.fillStyle = 'rgba(191,239,255,.16)'; ctx.strokeStyle = '#bfefff'; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.moveTo(-20, H); ctx.lineTo(90, 300); ctx.lineTo(150, 340); ctx.lineTo(230, 170); ctx.lineTo(300, 260); ctx.lineTo(380, 230); ctx.lineTo(520, H); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.fillStyle = 'rgba(255,255,255,.7)'; ctx.beginPath(); ctx.moveTo(205, 222); ctx.lineTo(230, 170); ctx.lineTo(258, 210); ctx.lineTo(240, 204); ctx.lineTo(228, 216); ctx.fill();
  ctx.strokeStyle = '#ffcf33'; ctx.beginPath(); ctx.moveTo(230, 170); ctx.lineTo(230, 140); ctx.stroke(); ctx.fillStyle = '#e8413c'; ctx.beginPath(); ctx.moveTo(230, 140); ctx.lineTo(250, 147); ctx.lineTo(230, 154); ctx.fill(); ctx.restore(); }
function elephant(t, t0, t1) { if (t < t0 || t > t1) return; const a = seg(t, t0, t0 + 0.3) * (1 - seg(t, t1 - 0.3, t1)), drop = seg(t, t0 + 0.3, t0 + 0.9, outBack);
  ctx.save(); ctx.globalAlpha = a; panel(40, 110, 250, 250); const cx = 165, by = 300;
  ctx.fillStyle = '#ffcf33'; ctx.fillRect(cx - 14, by, 28, 28); ctx.strokeStyle = INK; ctx.lineWidth = 3; ctx.strokeRect(cx - 14, by, 28, 28);
  ctx.save(); ctx.translate(cx, lerp(140, by, drop)); ctx.fillStyle = '#a9a3b8'; ctx.strokeStyle = INK; ctx.lineWidth = 4;
  ctx.beginPath(); ctx.ellipse(0, -62, 62, 42, 0, 0, 2 * PI); ctx.fill(); ctx.stroke(); for (const x of [-38, -14, 14, 38]) { ctx.fillRect(x - 8, -30, 16, 30); ctx.strokeRect(x - 8, -30, 16, 30); }
  ctx.beginPath(); ctx.ellipse(56, -82, 28, 26, 0, 0, 2 * PI); ctx.fill(); ctx.stroke(); ctx.beginPath(); ctx.moveTo(78, -76); ctx.quadraticCurveTo(100, -40, 86, -18); ctx.lineWidth = 10; ctx.stroke(); ctx.lineWidth = 4;
  ctx.fillStyle = '#c9c3d8'; ctx.beginPath(); ctx.ellipse(40, -86, 16, 22, 0.3, 0, 2 * PI); ctx.fill(); ctx.stroke(); ctx.fillStyle = INK; ctx.beginPath(); ctx.arc(64, -88, 4, 0, 2 * PI); ctx.fill(); ctx.restore();
  ctx.font = `900 17px ${FONT}`; ctx.textAlign = 'center'; ctx.fillStyle = '#ffffff'; ctx.fillText('1 square inch', cx, 352); ctx.restore(); }
function spaceVsHere(t, t0, t1) { if (t < t0 || t > t1) return; const a = seg(t, t0, t0 + 0.3) * (1 - seg(t, t1 - 0.3, t1));
  ctx.save(); ctx.globalAlpha = a; panel(40, 110, 300, 230); ctx.textAlign = 'center'; ctx.font = `900 19px ${FONT}`;
  ctx.fillStyle = '#ffffff'; ctx.fillText('BEEN TO SPACE', 115, 138); ctx.fillText('BEEN HERE', 265, 138);
  const n1 = Math.floor(seg(t, t0 + 0.3, t0 + 1.6) * 60), n2 = Math.floor(seg(t, t0 + 0.6, t0 + 1.6) * 6);
  for (let i = 0; i < n1; i++) { ctx.fillStyle = '#7fe7ff'; ctx.beginPath(); ctx.arc(70 + (i % 10) * 10, 172 + Math.floor(i / 10) * 22, 3.6, 0, 2 * PI); ctx.fill(); ctx.fillRect(68 + (i % 10) * 10, 177 + Math.floor(i / 10) * 22, 4, 8); }
  for (let i = 0; i < n2; i++) { ctx.fillStyle = '#ffcf33'; ctx.beginPath(); ctx.arc(240 + (i % 3) * 25, 186 + Math.floor(i / 3) * 34, 6, 0, 2 * PI); ctx.fill(); ctx.fillRect(237 + (i % 3) * 25, 194 + Math.floor(i / 3) * 34, 6, 14); }
  ctx.font = `800 15px ${FONT}`; ctx.fillStyle = '#9fdcff'; ctx.fillText('hundreds of people', 115, 322); ctx.fillText('a few dozen', 265, 322); ctx.restore(); }
function stamp(txt, t, t0, t1, x, y, col = '#ff5a4f') { if (t < t0 || t > t1) return; const k = seg(t, t0, t0 + 0.18, lin), s = lerp(2.4, 1, k), a = Math.min(1, k * 2) * (1 - seg(t, t1 - 0.25, t1));
  ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y); ctx.rotate(-0.18); ctx.scale(s, s); ctx.font = `900 34px ${FONT}`; const w = ctx.measureText(txt).width + 30;
  ctx.strokeStyle = col; ctx.lineWidth = 5; ctx.strokeRect(-w / 2, -26, w, 52); ctx.fillStyle = col; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(txt, 0, 2); ctx.restore(); }
function pauseOverlay(t) { if (!frozen(t) || t > T_.SUIT) return; ctx.save(); ctx.fillStyle = 'rgba(255,255,255,.9)'; ctx.fillRect(40, 40, 14, 44); ctx.fillRect(62, 40, 14, 44); ctx.font = `900 30px ${FONT}`; ctx.textBaseline = 'middle'; ctx.fillText('PAUSE', 92, 64);
  ctx.globalAlpha = 0.08; for (let y = 0; y < H; y += 4) ctx.fillRect(0, y, W, 1); ctx.restore(); }
function poofFx(c, t, t0) { if (t < t0 || t > t0 + 0.8) return; const k = (t - t0) / 0.8; ctx.save(); for (let i = 0; i < 12; i++) { const a = i / 12 * 2 * PI; ctx.globalAlpha = 1 - k; ctx.fillStyle = '#ffffff'; ctx.strokeStyle = INK; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.arc(c[0] + Math.cos(a) * (40 + 120 * k), c[1] + Math.sin(a) * (40 + 120 * k), 22 * (1 - k * 0.5), 0, 2 * PI); ctx.fill(); ctx.stroke(); } ctx.restore(); }
function vign(a) { if (a <= 0) return; const g = ctx.createRadialGradient(W / 2, H / 2, 160, W / 2, H / 2, 600); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${a})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
function splash(c, t, t0) { if (t < t0 || t > t0 + 1.0) return; const k = (t - t0); ctx.save(); for (let i = 0; i < 16; i++) { const a = -PI * (0.1 + 0.8 * hash(i)), sp = 160 + 140 * hash(i * 3); ctx.globalAlpha = 1 - k;
  ctx.fillStyle = i % 2 ? '#ffffff' : '#bff3ff'; ctx.beginPath(); ctx.arc(c[0] + Math.cos(a) * sp * k, c[1] + Math.sin(a) * sp * k + 300 * k * k, 7 + 5 * hash(i), 0, 2 * PI); ctx.fill(); } ctx.restore(); }

// ---------------------------------------------------------------- one frame
function frame(T) {
  const t = Math.min(T, END);
  if (glc.width !== cv.width || glc.height !== cv.height) R3.setSize(cv.width, cv.height, false);
  applyPose(red, redPose(t));
  camAt(t);
  setWorld(t);
  R3.render(scene, cam);
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(glc, 0, 0, cv.width, cv.height);
  ctx.setTransform(SC, 0, 0, SC, 0, 0);
  const d = depth(t), hr = scr(headW());
  vign(clamp(d / 1500) * 0.55 + 0.15);
  // the hook
  splash(hr, t, T_.SPLASH);
  bigText('WHAT IF YOU FELL IN', W / 2, 62, t, 0.05, T_.SPLASH + 2.6, 46);
  bigText('HERE?', W / 2, 118, t, 0.25, T_.SPLASH + 2.6, 58, '#7fe7ff');
  burst('SPLASH!', [W / 2 + 140, 200], t, T_.SPLASH, T_.SPLASH + 0.7, '#7fe7ff', 46);
  crossSection(t, cs('1', 1) - 0.2, cs('1', 5) - 0.1);
  // the title
  if (t > T_.TITLE0 && t < T_.HUD + 0.3) { const a = seg(t, T_.TITLE0, T_.TITLE0 + 0.4) * (1 - seg(t, T_.HUD - 0.3, T_.HUD + 0.3)); ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = 'rgba(2,10,30,.55)'; ctx.fillRect(0, 0, W, H); ctx.restore(); }
  bigText('WHAT IF YOU FELL INTO', W / 2, 200, t, T_.TITLE0 + 0.1, T_.HUD + 0.2, 44, '#ffffff');
  bigText('THE MARIANA TRENCH?', W / 2, 262, t, T_.TITLE0 + 0.3, T_.HUD + 0.2, 62, '#ffcf33');
  // the descent without a suit
  lungs(t, T_.LUNG - 0.2, T_.TWENTY);
  if (t > T_.EARS && t < T_.TWENTY) { smallText('ouch!', hr[0] + 120, hr[1] - 30, t, T_.EARS, T_.EARS + 1.6, 26, '#ffcf33', 2); }
  if (diver.root.visible) { diver.root.updateMatrixWorld(true); const dh = scr(diver.headBall.getWorldPosition(V(0, 0, 0)));
    if (t > T_.DRUNK + 0.3 && t < T_.FREE) dizzy2(dh, t); bubble('TURN BACK!', dh, t, T_.FORTY - 0.1, T_.DRUNK, { dy: -80, size: 22 }); }
  label(t, T_.FORTY + 0.2, T_.DRUNK + 0.5, 'SCUBA DIVING LIMIT', 'about 40 m for most divers');
  label(t, T_.FREE + 0.1, T_.BOAT - 0.2, 'FREEDIVING RECORDS', 'over 200 m on one breath');
  pauseOverlay(t);
  poofFx(hr, t, T_.SUIT);
  label(t, T_.SUIT + 0.3, T_.SUN0 - 0.2, 'INDESTRUCTIBLE SUIT', 'unlimited air  +  headlamp', 40, 360, '#ff5a4f');
  // zones
  zoneCard(t, T_.SUN0, T_.SUNZ + 1.6, 'THE SUNLIGHT ZONE', '0 – 200 m', '#7fe7ff');
  zoneCard(t, T_.TWIZ - 0.5, T_.TWIZ + 2.4, 'THE TWILIGHT ZONE', '200 – 1,000 m', '#5fa8ff');
  zoneCard(t, T_.MID0, T_.MIDZ + 2.2, 'THE MIDNIGHT ZONE', '1,000 – 4,000 m', '#b388ff');
  zoneCard(t, T_.ABY0, T_.ABYZ + 2.0, 'THE ABYSS', '4,000 – 6,000 m', '#ff8fb1');
  zoneCard(t, T_.HAD0, T_.HADZ + 2.2, 'THE HADAL ZONE', '6,000 – 11,000 m', '#ff5a4f');
  // sunlight zone
  label(t, T_.PLANT, T_.H100 - 0.2, 'PHYTOPLANKTON', 'make about half our oxygen', 40, 360, '#7bff9a');
  if (t > T_.GREY - 0.2 && t < T_.H200) smallText('?!', hr[0] + 60, hr[1] - 70, t, T_.GREY + 0.4, T_.H200, 34, '#ffcf33', 2);
  label(t, T_.H200 + 0.2, T_.TWIZ - 0.6, 'ONLY 1% OF SUNLIGHT LEFT', null);
  tower(t, T_.EIF, T_.MIGR - 0.2, 'eiffel'); label(t, T_.EIF + 0.3, T_.MIGR - 0.3, 'EIFFEL TOWER: 330 m', 'deepest scuba dive ever: ~332 m', 240, 380);
  label(t, T_.MIGR + 0.3, T_.SUB - 0.3, 'THE BIGGEST MIGRATION ON EARTH', 'up every night, down every morning');
  label(t, T_.SUB, T_.LOOK - 0.3, 'MILITARY SUBMARINES', 'most stop around 500 m');
  label(t, T_.BARREL, T_.LIGHT - 0.3, 'BARREL EYE', 'a fish with a see-through head', 40, 360, '#7bff9a');
  label(t, T_.LIGHT + 0.2, T_.BURJ - 0.3, '3 IN 4 ANIMALS GLOW', 'bioluminescence', 40, 360, '#ff7ad1');
  tower(t, T_.BURJ, T_.K1 - 0.1, 'burj'); label(t, T_.BURJ + 0.3, T_.K1 - 0.2, 'TALLEST BUILDING: 828 m', null, 240, 380);
  // midnight zone
  label(t, T_.ANG + 0.4, T_.CHOMP - 0.2, 'ANGLERFISH', 'its lure glows with bacteria', 40, 360, '#7fe7ff');
  burst('CHOMP!', [W / 2 - 160, 210], t, T_.CHOMP, T_.CHOMP + 0.7, '#ffcf33', 50);
  if (t > T_.K2 && t < T_.WHALE + 0.4) for (let i = 0; i < 3; i++) smallText('click', 200 + i * 130 + 40 * Math.sin(i * 3), 150 + 50 * hash(i), t, T_.K2 + 0.2 + i * 0.45, T_.K2 + 0.7 + i * 0.45, 22, '#bfefff');
  label(t, T_.WHALE + 0.2, T_.SOME - 0.2, 'SPERM WHALE', 'holds its breath over an hour', 40, 360, '#bfefff');
  label(t, T_.SQUID, T_.K3 - 0.2, 'VS. GIANT SQUID', null, 40, 360, '#ff5a4f');
  label(t, T_.BEAK - 0.2, T_.TITAN - 0.2, "CUVIER'S BEAKED WHALE", 'deepest mammal dive: ~3,000 m', 40, 360, '#ffcf33');
  label(t, T_.TITAN + 0.4, T_.ABY0 - 0.2, 'TITANIC WRECK: 3,800 m', '(really in the Atlantic Ocean)', 40, 360, '#7fe7ff');
  // abyss
  label(t, T_.AVG + 0.2, T_.BELOW, 'AVERAGE OCEAN DEPTH', 'about 3,700 m', 40, 360);
  stamp('BELOW AVERAGE', t, T_.BELOW + 0.1, T_.COLD + 0.4, W / 2 - 40, 150);
  smallText('*grumble*', hr[0] + 80, hr[1] + 40, t, T_.FOOD, T_.SNOW, 22, '#ffcf33', 2);
  label(t, T_.SNOW + 0.2, T_.FLAP - 0.3, 'MARINE SNOW', 'falling food (made of dead things)', 40, 360, '#ffffff');
  label(t, T_.DUMBO, T_.K6 - 0.2, 'DUMBO OCTOPUS', 'the deepest-living octopus', 40, 360, '#ff8fb1');
  edgeInset(t, T_.K6 + 0.2, T_.HAD0 - 0.1);
  // hadal
  label(t, T_.SNAIL, T_.EVER - 0.2, 'SNAILFISH: 8,336 m', 'the deepest fish ever filmed', 40, 360, '#ffd6e0');
  everest(t, T_.EVER, T_.K1000); label(t, T_.EVER + 1.2, T_.K1000, 'MOUNT EVEREST: 8,849 m', 'and you are still sinking', 560, 380, '#bfefff');
  elephant(t, T_.ELE - 0.1, T_.SUITC + 0.6);
  smallText('*creak*', hr[0] - 90, hr[1] - 40, t, T_.SUITC + 0.6, T_.WHILE, 24, '#ffcf33', 2);
  label(t, T_.Y1960, T_.THEN - 0.2, '1960: FIRST DIVE TO THE BOTTOM', 'almost 5 hours just to get down', 40, 360, '#ffcf33');
  // the bottom
  burst('THUD', [W / 2 - 40, 380], t, T_.LAND, T_.LAND + 0.6, '#c9c3d8', 40);
  bigText('10,935 m', W / 2 - 40, 150, t, T_.DEEP, T_.FREEZE - 0.1, 66, '#ffcf33');
  bigText('THE CHALLENGER DEEP', W / 2 - 40, 214, t, T_.CHAL, T_.FREEZE - 0.1, 40, '#ffffff');
  bigText('THE BOTTOM OF THE WORLD', W / 2 - 40, 262, t, T_.BOTTOM, T_.FREEZE - 0.1, 28, '#7fe7ff');
  label(t, T_.SCAV, T_.BAG - 0.1, 'AMPHIPODS', 'shrimp-like scavengers', 40, 360, '#ffffff');
  label(t, T_.BAG + 0.4, T_.SPACE - 0.2, 'A PLASTIC BAG', 'found at almost 11,000 m', 40, 360, '#ff5a4f');
  spaceVsHere(t, T_.SPACE, T_.ENJOY);
  if (t > T_.BACK && t < T_.NEXT) { const k = seg(t, T_.BACK, T_.BACK + 0.8); ctx.save(); ctx.strokeStyle = '#ffcf33'; ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.globalAlpha = k * (1 - seg(t, T_.NEXT - 0.3, T_.NEXT));
    ctx.beginPath(); ctx.moveTo(150, 430); ctx.lineTo(150, 430 - 340 * k); ctx.stroke(); ctx.beginPath(); ctx.moveTo(130, 120); ctx.lineTo(150, 90); ctx.lineTo(170, 120); ctx.stroke(); ctx.font = `900 22px ${FONT}`; ctx.fillStyle = '#ffffff'; ctx.textAlign = 'left'; ctx.fillText('10.9 km to go...', 172, 250); ctx.restore(); }
  // end card
  if (t > T_.NEXT) { ctx.fillStyle = `rgba(2,6,18,${0.55 * seg(t, T_.NEXT, T_.NEXT + 0.5)})`; ctx.fillRect(0, 0, W, H); }
  bigText('WHAT SHOULD WE FALL INTO NEXT?', W / 2, 150, t, T_.NEXT + 0.1, END + 1, 40, '#ffcf33');
  for (const [i, s] of [[0, 'A BLACK HOLE?'], [1, 'A VOLCANO?'], [2, 'THE SUN?']]) bigText(s, W / 2 + (i - 1) * 280, 250, t, T_.NEXT + 0.6 + i * 0.3, END + 1, 30, ['#b388ff', '#ff8a65', '#ffd23f'][i]);
  bigText('TELL ME IN THE COMMENTS', W / 2, 350, t, T_.COMM, END + 1, 30, '#ffffff');
  hud(t, d);
  caption(t);
  if (t < 0.12) { ctx.fillStyle = `rgba(0,0,0,${1 - t / 0.12})`; ctx.fillRect(0, 0, W, H); }
  if (t > END - 0.8) { ctx.fillStyle = `rgba(0,0,0,${seg(t, END - 0.8, END)})`; ctx.fillRect(0, 0, W, H); }
}

//@SOUND
function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => fn(T0 + t, ...a);
  liveVO(T0);
  // ---- music and ambience
  at(0, pad, 220, T_.SPLASH + 0.2, { gain: 0.03, a: 0.05, r: 0.2 });
  for (let k = 0; k < T_.SINK - 0.5; k += 2.6) at(k, SFX.whoosh, 1.6, false);
  music(T0, 0.0, T_.SPLASH + 0.3, 0.6, 128);
  wonder(T0, T_.SPLASH + 0.4, T_.TITLE0, 0.8);
  at(T_.TITLE0, SFX.shimmerUp, 1.2); at(T_.TITLE0 + 0.2, SFX.boomLow);
  wonder(T0, T_.HUD, T_.BOAT, 0.7);
  at(T_.SINK, pad, 50, END - T_.SINK - 4, { gain: 0.06, a: 3, r: 3, lp: 220 });   // the underwater rumble
  for (let k = T_.SINK; k < T_.LAND; k += 7.1) at(k, SFX.whoosh, 3.0, false);
  sneak(T0, T_.SUIT + 0.6, T_.SUN0 + 0.2, 0.7, 100);
  wonder(T0, T_.SUN0, T_.TWIZ - 0.4, 1.0);
  wonder(T0, T_.TWIZ - 0.4, T_.MID0, 0.85, true);
  drone(T0, T_.MID0, T_.ABY0, 0.9);
  for (let k = T_.MID0 + 1; k < T_.ABY0; k += 3.1) at(k, tone, [784, 659, 587, 523, 494][Math.floor(k) % 5], 1.6, { type: 'triangle', gain: 0.025, a: 0.01 });
  wonder(T0, T_.ABY0, T_.HAD0, 0.6, true); drone(T0, T_.ABY0, T_.HAD0, 0.5);
  drone(T0, T_.HAD0, T_.LAND, 1.1); at(T_.HAD0, SFX.boomLow);
  at(T_.EVER, SFX.shimmerUp, 1.2);
  wonder(T0, T_.LAND + 2.2, T_.NEXT, 0.55, true);
  music(T0, T_.NEXT + 0.1, END - 0.3, 0.75, 112);
  // ---- the surface
  at(0.0, SFX.slide); at(0.25, SFX.gasp); at(T_.SPLASH, SFX.splat); at(T_.SPLASH, SFX.whomp); at(T_.SPLASH + 0.6, SFX.blop); at(T_.SPLASH + 0.9, SFX.tweet);
  at(cs('1', 1), SFX.swoosh, 0.5); at(cs('1', 4) + 0.6, SFX.whoosh, 0.6, false); at(cs('1', 4) + 1.6, SFX.thud);
  at(T_.SINK, SFX.blop); at(T_.SINK + 0.3, SFX.blop);
  // ---- no suit
  at(T_.EARS, tone, 3500, 1.8, { gain: 0.015, a: 0.3 }); at(T_.LUNG + 0.6, SFX.squish);
  at(T_.FORTY - 0.1, SFX.tinyVoice); at(T_.DRUNK + 0.3, SFX.laughHigh); at(T_.DRUNK + 0.5, SFX.shimmer, 1.2);
  at(T_.BOAT, SFX.gulp);
  at(T_.PAUSE, SFX.click); at(T_.PAUSE, pad, 110, 0.4, { gain: 0.04, a: 0.01, r: 0.3, type: 'square', lp: 800 });
  at(T_.SUIT, SFX.poof); at(T_.SUIT + 0.1, SFX.ding2); at(T_.AIR + 0.2, SFX.inhale, 0.8); at(T_.LAMP, SFX.click2); at(T_.LAMP + 0.05, SFX.shimmer, 0.5);
  // ---- sunlight + twilight
  at(T_.SUN0, SFX.swoosh, 0.6); at(T_.SUN0 + 0.2, SFX.ding2);
  for (let k = 0; k < 4; k++) at(T_.LIFE + k * 1.1, SFX.blop);
  at(T_.PLANT, SFX.shimmer, 1.5);
  at(T_.GREY + 0.4, SFX.gasp);
  at(T_.TWIZ - 0.5, SFX.swoosh, 0.6); at(T_.TWIZ - 0.4, SFX.boomLow);
  at(T_.EIF, SFX.shimmerUp, 1.0);
  for (let k = 0; k < 14; k++) at(T_.MIGR + k * 0.22, SFX.whoosh, 0.25, true);
  at(T_.SUB - 1.5, SFX.beep, 1); at(T_.SUB + 0.6, SFX.beep, 1); at(T_.SUB + 1.2, SFX.creak); at(T_.SUB + 2.2, SFX.creak);
  at(T_.BARREL + 0.4, SFX.boing); at(T_.FORE + 1.2, SFX.slideDown, 0.3);
  at(T_.LIGHT, SFX.shimmer, 2.0); at(T_.BURJ, SFX.shimmerUp, 1.0);
  at(T_.K1 + 0.6, SFX.whomp); at(T_.GONE, tone, 220, 1.4, { f2: 80, gain: 0.08 });
  // ---- midnight
  at(T_.MID0, SFX.boomLow); at(T_.PRESS, SFX.creak); at(T_.ANG - 0.8, SFX.hiss, 0.8); at(T_.LURE, SFX.shimmer, 0.8);
  at(T_.CHOMP, SFX.chomp); at(T_.CHOMP + 0.1, SFX.crunch); at(T_.CHOMP + 0.5, SFX.gulp);
  for (let k = 0; k < 22; k++) at(T_.K2 + 0.2 + k * 0.17 + (k > 10 ? 0.6 : 0), SFX.click2);
  at(T_.WHALE + 0.4, SFX.rumble, 2.0); at(T_.SQUID, SFX.whoosh, 0.6); at(T_.SQUID + 0.3, SFX.splat); at(T_.SQUID + 0.8, SFX.roar);
  at(T_.BEAK, SFX.whoosh, 0.8, false);
  at(T_.TITAN, SFX.shimmerUp, 1.5); at(T_.TITAN + 0.6, SFX.creak); at(T_.ATL + 1.5, tone, 98, 3.0, { gain: 0.05, a: 0.6, type: 'triangle' });
  // ---- abyss
  at(T_.ABY0, SFX.boomLow); at(T_.BELOW + 0.1, SFX.thunk); at(T_.BELOW + 0.15, SFX.laughLow); at(T_.FOOD, SFX.rumble, 0.8);
  for (let k = 0; k < 6; k++) at(T_.FLAP + k * 0.42, SFX.flap);
  at(T_.DUMBO + 0.8, SFX.aww);
  at(T_.EDGE - 0.4, SFX.rumble, 2.5); at(T_.EDGE, SFX.fall, 2.0); at(T_.INTO, SFX.whoosh, 1.5, false);
  // ---- hadal
  at(T_.SNAIL, SFX.blop); at(T_.ELE + 0.5, SFX.thud); at(T_.SUITC + 0.6, SFX.creak); at(T_.SUITC + 1.2, SFX.creak);
  at(T_.Y1960, SFX.tick); at(T_.Y1960 + 0.5, SFX.tick);
  at(T_.LAND, SFX.thud); at(T_.LAND, SFX.boomLow); at(T_.LAND + 0.1, SFX.whomp);
  at(T_.DEEP, SFX.ding2); at(T_.CHAL, SFX.shimmerUp, 1.2);
  for (let k = 0; k < 10; k++) at(T_.SCAV + k * 0.18, SFX.tinyGib, 1);
  at(T_.BAG - 1.2, SFX.rub, 1.0); at(T_.BAG + 0.9, SFX.rub, 0.4); at(T_.BAG + 1.2, SFX.sting);
  at(T_.SPACE + 0.3, SFX.drumroll, 1.2);
  at(T_.BACK + 0.6, tone, 330, 1.2, { f2: 220, type: 'triangle', gain: 0.07 });
  at(T_.NEXT, SFX.fanfare);
}
