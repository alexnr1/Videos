// =====================================================================
//  WHAT IF YOU FELL INTO A BLACK HOLE?  (16:9, three.js + a ray-traced black hole, original)
//  An astronaut falls into Sagittarius A*. The black hole is drawn by a small geodesic ray
//  tracer (units: Schwarzschild radius = 1); the astronaut and props are toon 3D on top.
// =====================================================================
R3.shadowMap.enabled = false; sun.castShadow = false; scene.fog = null;
cam.near = 0.3; cam.far = 4000; cam.updateProjectionMatrix();
const FONT = '"Trebuchet MS", Verdana, sans-serif';
const VERT = window.VERT || null, VSC = 1.3, VOX = 540 - 440 * VSC, VOY = 470;
const pX = x => VERT ? ((x + 1) / 2 * 1080 - VOX) / VSC : (x + 1) / 2 * W, pY = y => VERT ? ((1 - y) / 2 * 1920 - VOY) / VSC : (1 - y) / 2 * H;
const glow = (c, o = 1) => new T3.MeshBasicMaterial({ color: c, fog: false, transparent: o < 1, opacity: o, depthWrite: o >= 1 });
const addGlow = (c, o = 1) => new T3.MeshBasicMaterial({ color: c, transparent: true, opacity: o, depthWrite: false, blending: T3.AdditiveBlending });
const texCanvas = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T3.CanvasTexture(c); t.colorSpace = T3.SRGBColorSpace; return t; };
const halo = texCanvas(128, 128, (g, w) => { const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.25, 'rgba(255,255,255,.55)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, w); });
const sprite = (c, s, o = 1) => { const m = new T3.Sprite(new T3.SpriteMaterial({ map: halo, color: c, transparent: true, opacity: o, depthWrite: false, blending: T3.AdditiveBlending })); m.scale.setScalar(s); return m; };

// ---------------------------------------------------------------- timeline from the narration
const cs = (k, i) => { const c = CAPS.find(c => c[3] === k && c[4] === i); if (!c) throw new Error('cap ' + k + i); return c[0]; };
const ce = (k, i) => CAPS.find(c => c[3] === k && c[4] === i)[1];
const TAKE_END = k => { const l = CAPS.filter(c => c[3] === k); return l[l.length - 1][1]; };
for (let i = 0; i < CAPS.length - 1; i++) if (CAPS[i + 1][0] - CAPS[i][1] < 0.7) CAPS[i][1] = CAPS[i + 1][0];
const T_ = {
  HERE: cs('1', 2), HEAVY: cs('1', 3), CANT: cs('1', 4), SHADOW: cs('1', 7), GAS: cs('1', 8), WHAT: cs('1', 9), FUEL: cs('1', 10), COLL: cs('1', 11), SQUEEZE: cs('1', 12), STRONG: cs('1', 13),
  FELL: cs('1', 14), FIND: cs('1', 15), GET: cs('1', 16), SOL: cs('1', 17), YEARS: cs('1', 18), CHEAT: cs('1', 19), SHIP: cs('1', 20), SUIT: cs('1', 21), AIR: cs('1', 22), GO: cs('1', 23),
  APP0: TAKE_END('1') + 1.0, APPZ: cs('2', 0), VAC: cs('2', 1), SUNBH: cs('2', 3), SAME: cs('2', 4), ORBIT: cs('2', 5), COLD: cs('2', 6), WORRY: cs('2', 7), CLOSEST: cs('2', 8), FAR: cs('2', 10),
  BIG: cs('2', 11), FEELS: cs('2', 12), LOOK: cs('2', 13), S2: cs('2', 14), SIXTEEN: cs('2', 15), CLOSE: cs('2', 16), KMS: cs('2', 17), CROSS: cs('2', 18), FALL: cs('2', 19), WEIRD: cs('2', 21), FEEL: cs('2', 22), FREE: cs('2', 23),
  DISK0: TAKE_END('2') + 0.4, DISKZ: cs('3', 0), GASD: cs('3', 1), HOT: cs('3', 4), QUASAR: cs('3', 5), QNAME: cs('3', 6), PICKY: cs('3', 7), DIM: cs('3', 8), STRANGE: cs('3', 9), BENT: cs('3', 10), DOESNT: cs('3', 13),
  BRIGHT: cs('3', 15), TOWARD: cs('3', 16), PIC: cs('3', 17), TELE: cs('3', 18), PLANET: cs('3', 19), EDGE: cs('3', 20), KM25: cs('3', 21), SUN18: cs('3', 22), MERC: cs('3', 23), NOTBIG: cs('3', 24), BIGGEST: cs('3', 25),
  PS0: TAKE_END('3') + 0.4, PSZ: cs('4', 0), PHOTON: cs('4', 1), LIGHTC: cs('4', 2), THEORY: cs('4', 4), HEAD: cs('4', 5), HALF: cs('4', 6), TIME: cs('4', 7), WATCH: cs('4', 8), CLOCK: cs('4', 9), REDDER: cs('4', 10), FREEZE: cs('4', 11),
  NOTHINGF: cs('4', 12), GOOD: cs('4', 13), SMALL: cs('4', 14), DEAD: cs('4', 15), PULL: cs('4', 16), NOODLE: cs('4', 18), SPAG: cs('4', 19), GENTLE: cs('4', 20), ALLIN: cs('4', 21),
  THEN: cs('5', 0), CROSSH: cs('5', 1), NOTHING: cs('5', 2), NOFLASH: cs('5', 3), NEVER: cs('5', 4), NOTEVEN: cs('5', 5), BEHIND: cs('5', 6), SWAP: cs('5', 7), CENTRE: cs('5', 8), TOMORROW: cs('5', 9), TURN: cs('5', 10),
  MINUTE: cs('5', 11), CLOSEC: cs('5', 12), SPAG2: cs('5', 13), SING: cs('5', 14), PHYS: cs('5', 15), NEXTQ: cs('5', 16), NOBODY: cs('5', 17), EVAP0: cs('5', 18), EVAP: cs('5', 19), POWER: cs('5', 20), ZEROS: cs('5', 21), NEXT: cs('5', 22), COMM: cs('5', 23) };
T_.XING = T_.CROSSH + 1.1;                       // the moment we cross the event horizon
T_.SINGT = T_.SING + 0.6;                        // the moment we reach the singularity
T_.TITLE0 = T_.FIND + 0.9; T_.TITLE1 = T_.GET - 0.1;
const kfr = (keys, t, ease = sm) => { if (t <= keys[0][0]) return keys[0][1]; for (let i = 0; i < keys.length - 1; i++) { const a = keys[i], b = keys[i + 1]; if (t <= b[0]) return lerp(a[1], b[1], ease((t - a[0]) / (b[0] - a[0]))); } return keys[keys.length - 1][1]; };
// how far the camera is from the black hole in the ray tracer (Rs); artistic, not to scale
const DVK = [[0, 34], [T_.HERE, 30], [T_.WHAT - 0.2, 26], [T_.FELL, 24], [T_.GET - 0.3, 22], [T_.GET, 1e6], [T_.APP0 + 0.3, 1e6], [T_.APP0 + 0.35, 50], [T_.APPZ + 3, 42], [T_.LOOK, 36], [T_.FREE + 3, 30],
  [T_.DISK0, 24], [T_.DISKZ, 18], [T_.STRANGE, 14], [T_.PIC, 11.5], [T_.EDGE, 10], [TAKE_END('3') + 1, 7.5], [T_.PSZ, 3.0], [T_.PHOTON + 0.8, 1.8], [T_.TIME, 1.65], [T_.ALLIN + 2, 1.4], [T_.CROSSH, 1.15], [T_.XING, 1.0]];
const Dv = t => t >= T_.EVAP0 - 0.3 ? lerp(22, 34, seg(t, T_.EVAP0 - 0.3, END, lin)) : t < T_.XING ? Math.exp(kfr(DVK.map(k => [k[0], Math.log(k[1])]), t)) : 1.0;
// the real distance shown in the HUD (Rs = 12.7 million km)
const RK = [[T_.APPZ, 3000], [T_.LOOK, 1400], [T_.FREE + 3, 300], [T_.DISKZ, 40], [T_.HOT, 14], [T_.NOTBIG, 4], [T_.PSZ, 2.2], [T_.PHOTON + 0.8, 1.5], [T_.GOOD, 1.35], [T_.ALLIN + 2, 1.15], [T_.CROSSH, 1.04], [T_.XING, 1.0]];
const rReal = t => Math.exp(kfr(RK.map(k => [k[0], Math.log(k[1])]), t, lin));
const inside = t => t >= T_.XING && t < T_.EVAP0 - 0.3;

// ---------------------------------------------------------------- the black hole ray tracer
const BW = 960, BHh = 540;
const bhRT = new T3.WebGLRenderTarget(BW, BHh, { type: T3.UnsignedByteType, depthBuffer: false }); bhRT.texture.colorSpace = T3.SRGBColorSpace;
const BHU = { uPos: { value: V(0, 0, 0) }, uR: { value: V(1, 0, 0) }, uU: { value: V(0, 1, 0) }, uF: { value: V(0, 0, -1) }, uTan: { value: 0.36 }, uAsp: { value: W / H }, uTime: { value: 0 },
  uDisk: { value: 1 }, uFar: { value: 60 }, uInside: { value: 0 }, uCone: { value: 1.4 }, uExpo: { value: 1 }, uRout: { value: 15 }, uOut: { value: V(0, 0, 1) }, uWhite: { value: 0 }, uTint: { value: V(1, 1, 1) }, uSA: { value: new T3.Vector2(-1, -1) }, uSB: { value: new T3.Vector2(2, 2) } };
const bhMat = new T3.ShaderMaterial({ uniforms: BHU, depthTest: false, depthWrite: false,
  vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }',
  fragmentShader: `
uniform vec3 uPos, uR, uU, uF, uOut, uTint; uniform vec2 uSA, uSB; uniform float uTan, uAsp, uTime, uDisk, uFar, uInside, uCone, uExpo, uRout, uWhite;
varying vec2 vUv;
float h31(vec3 p){ p = fract(p * 0.3183099 + 0.1); p *= 17.0; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
float vn(vec3 x){ vec3 i = floor(x), f = fract(x); f = f * f * (3.0 - 2.0 * f);
  return mix(mix(mix(h31(i), h31(i + vec3(1,0,0)), f.x), mix(h31(i + vec3(0,1,0)), h31(i + vec3(1,1,0)), f.x), f.y),
             mix(mix(h31(i + vec3(0,0,1)), h31(i + vec3(1,0,1)), f.x), mix(h31(i + vec3(0,1,1)), h31(i + vec3(1,1,1)), f.x), f.y), f.z); }
float fbm(vec3 p){ float a = 0.5, s = 0.0; for (int i = 0; i < 4; i++){ s += a * vn(p); p *= 2.03; a *= 0.5; } return s; }
vec3 sky(vec3 d){
  vec3 n = normalize(vec3(0.35, 1.0, 0.25));
  float b = dot(d, n), band = exp(-b * b * 12.0);
  float nz = fbm(d * 3.5 + 3.0), nz2 = fbm(d * 9.0 + 1.0);
  vec3 c = vec3(0.005, 0.006, 0.016);
  c += band * (0.025 + 0.16 * nz * nz2) * vec3(0.55, 0.58, 0.95);
  c += band * band * smoothstep(0.42, 0.8, nz) * 0.12 * vec3(1.0, 0.68, 0.45);
  c -= band * smoothstep(0.55, 0.75, fbm(d * 6.0 + 7.0)) * 0.05;
  c += smoothstep(0.6, 0.9, fbm(d * 2.2 + 11.0)) * vec3(0.12, 0.03, 0.15) * 0.7;
  c += smoothstep(0.62, 0.92, fbm(d * 1.7 + 23.0)) * vec3(0.02, 0.06, 0.14) * 0.8;
  for (int L = 0; L < 2; L++){
    float sc = L == 0 ? 80.0 : 190.0;
    vec3 q = d * sc, id = floor(q), f = fract(q) - 0.5;
    float h = h31(id);
    if (h > (L == 0 ? 0.955 : 0.97)){
      vec3 off = vec3(h31(id + 1.3), h31(id + 2.7), h31(id + 4.1)) - 0.5;
      float dd = length(f - off * 0.5);
      float br = (L == 0 ? 1.5 : 0.8) * (0.25 + pow(h31(id + 7.0), 5.0) * 4.0) * (1.0 + 0.6 * band);
      vec3 sc2 = mix(vec3(1.0, 0.76, 0.58), vec3(0.68, 0.8, 1.0), h31(id + 9.0));
      c += sc2 * br * smoothstep(0.34, 0.0, dd);
    }
  }
  return max(c, 0.0);
}
vec3 diskCol(vec3 q, vec3 v, float r, out float a){
  float phi = atan(q.z, q.x), om = 1.3 * pow(3.0 / r, 1.5), an = phi - uTime * om;
  float s1 = 0.5 + 0.5 * sin(an * 2.0 + r * 3.1 + 1.7 * sin(an * 3.0 - r * 0.7));
  float s2 = 0.5 + 0.5 * sin(an * 5.0 - r * 5.3 + 2.0 * sin(an + r * 1.9));
  float s3 = vn(vec3(r * 3.0, cos(an) * 2.5, sin(an) * 2.5));
  float dens = 0.3 + 0.7 * (0.45 * s1 + 0.25 * s2 + 0.3 * s3);
  float edge = smoothstep(2.6, 3.3, r) * smoothstep(uRout, uRout * 0.5, r);
  float prof = pow(3.0 / r, 1.6) * edge;
  vec3 vd = normalize(vec3(-q.z, 0.0, q.x));
  float beta = clamp(sqrt(0.5 / max(r - 1.0, 0.6)), 0.0, 0.6), cs = dot(vd, -normalize(v));
  float dop = sqrt(1.0 - beta * beta) / (1.0 - beta * cs);
  float g = dop * sqrt(max(1.0 - 1.0 / r, 0.05));
  float I = prof * dens * pow(g, 3.0) * 2.4;
  float temp = clamp(prof * 1.3 * g, 0.0, 2.0);
  vec3 col = mix(vec3(1.0, 0.3, 0.05), vec3(1.0, 0.7, 0.32), smoothstep(0.0, 0.6, temp));
  col = mix(col, vec3(1.0, 0.95, 0.88), smoothstep(0.6, 1.3, temp));
  col = mix(col, vec3(0.78, 0.86, 1.0), smoothstep(1.3, 2.0, temp));
  a = clamp(I * 1.4, 0.0, 0.93) * uDisk;
  return col * I * uDisk;
}
void main(){
  vec2 sc = uSA + vUv * uSB;
  vec3 dir = normalize(uF + sc.x * uTan * uAsp * uR + sc.y * uTan * uU);
  vec3 col = vec3(0.0);
  if (uInside > 0.5){
    float cang = acos(clamp(dot(dir, uOut), -1.0, 1.0)), k = cang / uCone;
    if (k < 1.0){
      vec3 side = dir - uOut * dot(dir, uOut); float ls = length(side); side = ls > 1e-4 ? side / ls : vec3(1.0, 0.0, 0.0);
      vec3 d2 = uOut * cos(k * 3.14159) + side * sin(k * 3.14159);
      col = sky(d2) * 2.2 + vec3(0.25, 0.35, 0.6) * 0.08;
      col += vec3(1.0, 0.85, 0.7) * smoothstep(0.7, 1.0, k) * 0.8;
    }
    col += vec3(1.0, 0.5, 0.18) * exp(-pow((k - 1.0) * 5.0, 2.0)) * 0.5;
    float st = fbm(dir * 5.0 + vec3(0.0, uTime * 0.5, 0.0));
    col += vec3(0.55, 0.14, 0.05) * pow(st, 3.0) * 0.6 * (1.0 - clamp(k, 0.0, 1.0));
  } else {
    vec3 p = uPos, v = dir, hv = cross(p, v);
    float h2 = dot(hv, hv), trans = 1.0;
    for (int i = 0; i < 230; i++){
      float r = length(p);
      if (r < 1.0){ trans = 0.0; break; }
      if (r > uFar && dot(p, v) > 0.0) break;
      float dt = clamp(0.07 * r, 0.01, 6.0) * (r < 4.0 ? 0.45 : 1.0);
      v += (-1.5 * h2 * p / pow(r, 5.0)) * dt;
      vec3 pn = p + v * dt;
      if (p.y * pn.y < 0.0){
        vec3 q = mix(p, pn, p.y / (p.y - pn.y)); float rq = length(q);
        if (rq > 2.4 && rq < uRout){ float a; col += trans * diskCol(q, v, rq, a); trans *= 1.0 - a; if (trans < 0.02) break; }
      }
      p = pn;
    }
    if (trans > 0.0) col += trans * sky(normalize(v));
  }
  col *= uExpo * uTint;
  col = 1.0 - exp(-col * 1.2);
  col = mix(col, vec3(1.0), uWhite);
  gl_FragColor = vec4(col, 1.0);
}` });
const bhScene = new T3.Scene(), bhCam = new T3.OrthographicCamera(-1, 1, 1, -1, 0, 1);
{ const q = new T3.Mesh(new T3.PlaneGeometry(2, 2), bhMat); q.frustumCulled = false; bhScene.add(q); }
const DIR = V(0, -0.17, -1).normalize();          // from the astronaut towards the black hole (world)
const _m = new T3.Matrix4();
function renderBH(t) {
  const d = Dv(t);
  cam.updateMatrixWorld(true); const e = cam.matrixWorld.elements;
  BHU.uR.value.set(e[0], e[1], e[2]); BHU.uU.value.set(e[4], e[5], e[6]); BHU.uF.value.set(-e[8], -e[9], -e[10]);
  BHU.uTan.value = Math.tan(cam.fov * PI / 360); BHU.uAsp.value = W / H;
  if (VERT) { BHU.uSA.value.set(-VOX / VSC / 480 - 1, 1 - (1920 - VOY) / VSC / 270); BHU.uSB.value.set(1080 / VSC / 480, 1920 / VSC / 270); } BHU.uTime.value = t;
  const par = d > 6 ? 0.003 : 0;
  BHU.uPos.value.copy(DIR).multiplyScalar(-d).addScaledVector(cam.position, par);
  BHU.uFar.value = Math.max(1.4 * d, 40);
  BHU.uInside.value = inside(t) ? 1 : 0;
  BHU.uDisk.value = t > T_.EVAP0 - 0.3 ? 1 - 0.8 * seg(t, T_.EVAP, T_.ZEROS) + 0.5 * seg(t, T_.NEXT, T_.NEXT + 2) : 1;
  BHU.uCone.value = lerp(1.35, 0.2, seg(t, T_.BEHIND - 0.5, T_.BEHIND + 3.5)) * (1 - 0.6 * seg(t, T_.CLOSEC, T_.SINGT));
  BHU.uOut.value.copy(DIR).negate();
  BHU.uExpo.value = (t > T_.GET - 0.3 && t < T_.APP0 + 0.35 ? 0.8 : 1) * (1 + 0.6 * bump(t, T_.HOT, T_.HOT + 0.8, T_.HOT + 3));
  BHU.uWhite.value = Math.max(bump(t, T_.APP0, T_.APP0 + 0.3, T_.APP0 + 1.2), bump(t, T_.SINGT - 0.5, T_.SINGT, T_.SINGT + 1.6), bump(t, T_.XING - 0.08, T_.XING, T_.XING + 0.35) * 0.35);
  const imag = bump(t, T_.SMALL - 0.4, T_.SMALL + 0.3, T_.GENTLE + 0.3);
  BHU.uTint.value.set(1 - 0.25 * imag, 1 - 0.45 * imag, 1 + 0.2 * imag);
  R3.setRenderTarget(bhRT); R3.render(bhScene, bhCam); R3.setRenderTarget(null);
}
scene.background = null;
const cpyScene = new T3.Scene(); { const q = new T3.Mesh(new T3.PlaneGeometry(2, 2), new T3.MeshBasicMaterial({ map: bhRT.texture, depthTest: false, depthWrite: false, toneMapped: false })); q.frustumCulled = false; cpyScene.add(q); }
// where the black hole's centre lands on screen (for overlays)
const bhScreen = () => { const p = DIR.clone().multiplyScalar(5000).add(cam.position).project(cam); return [pX(p.x), pY(p.y), p.z < 1]; };

// ---------------------------------------------------------------- light
hemi.color.set('#c9d4ff'); hemi.groundColor.set('#ffc49a'); hemi.intensity = 1.0;
sun.color.set('#ffb47a'); sun.intensity = 2.3; scene.add(sun.target);
const rim = new T3.DirectionalLight('#9fc4ff', 1.2); scene.add(rim); scene.add(rim.target);

// ---------------------------------------------------------------- the astronaut (new character)
const SUITC = '#eef1f8', ORANGE = '#ff8a3d';
function makeAstro() {
  const c = makeStick(SUITC);
  part(c.torso, cap(0.17, 0.3), SUITC, 0.02).position.y = D.torso * 0.52;
  const belt = part(c.torso, cyl(0.185, 0.07, 24), ORANGE, 0.012); belt.position.y = 0.06;
  const panelM = part(c.torso, box(0.2, 0.13, 0.05), '#33405c', 0.012); panelM.position.set(0, 0.36, 0.16);
  c.lights = [];
  for (const [x, col] of [[-0.06, '#ff5a4f'], [0, '#7bff9a'], [0.06, '#ffd23f']]) { const b = new T3.Mesh(new T3.SphereGeometry(0.022, 8, 6), glow(col)); b.position.set(x, 0.37, 0.19); c.torso.add(b); c.lights.push(b); }
  const pack = part(c.torso, box(0.36, 0.44, 0.18), '#d6dbe6', 0.02); pack.position.set(0, 0.36, -0.22);
  for (const x of [-0.1, 0.1]) { const n = part(c.torso, cyl(0.045, 0.08, 12), '#5a6378', 0.01); n.position.set(x, 0.1, -0.24); }
  const ant = part(c.torso, cyl(0.012, 0.3, 6), '#8a93a8', 0.006); ant.position.set(0.12, 0.72, -0.26);
  c.beacon = new T3.Mesh(new T3.SphereGeometry(0.03, 8, 6), glow('#ff5a4f')); c.beacon.position.set(0.12, 0.88, -0.26); c.torso.add(c.beacon);
  for (const L of [...c.arms, ...c.legs]) {
    const s1 = part(L.up, cap(0.1, L.a * 0.62), SUITC, 0.018); s1.position.y = -L.a / 2;
    const s2 = part(L.lo, cap(0.095, L.b * 0.6), SUITC, 0.018); s2.position.y = -L.b / 2;
    const ring = part(L.up, cyl(0.106, 0.045, 16), ORANGE, 0.008); ring.position.y = -L.a * 0.45;
  }
  for (const A of c.arms) { const gl = part(A.lo, sph(0.105, 14), ORANGE, 0.014); gl.position.y = -A.b - 0.01; const cf = part(A.lo, cyl(0.1, 0.06, 14), '#c9d0de', 0.01); cf.position.y = -A.b * 0.82; }
  for (const Lg of c.legs) { const bt = part(Lg.lo, box(0.19, 0.16, 0.3), '#5a6378', 0.016); bt.position.set(0, -Lg.b - 0.02, 0.05); const sole = part(Lg.lo, box(0.2, 0.05, 0.31), ORANGE, 0.01); sole.position.set(0, -Lg.b - 0.1, 0.05); }
  c.helmet = new T3.Group(); c.head.add(c.helmet);
  const gm = new T3.MeshToonMaterial({ color: '#cfe8ff', gradientMap: GRAD, transparent: true, opacity: 0.22, depthWrite: false });
  const hm = new T3.Mesh(new T3.SphereGeometry(0.46, 32, 22), gm); hm.position.y = D.headR + 0.03; hm.renderOrder = 5; c.helmet.add(hm);
  const hl = new T3.Mesh(new T3.SphereGeometry(0.47, 32, 22), new T3.MeshBasicMaterial({ color: INK, side: T3.BackSide, transparent: true, opacity: 0.55 })); hl.position.copy(hm.position); c.helmet.add(hl);
  const shine = new T3.Mesh(new T3.SphereGeometry(0.1, 10, 8), new T3.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 0.35 })); shine.scale.set(0.22, 0.75, 0.12); shine.position.set(-0.24, D.headR + 0.2, 0.38); shine.rotation.z = 0.5; c.helmet.add(shine);
  const col = part(c.helmet, o => new T3.TorusGeometry(0.27, 0.06 + o, 10, 24), '#c9d0de', 0.014); col.rotation.x = PI / 2; col.position.y = 0.02;
  return c;
}
const astro = makeAstro();
const ghost = makeAstro();          // the back of your own head
const RS = 10;
const handW = (c, i) => { c.root.updateMatrixWorld(true); return c.arms[i].lo.localToWorld(V(0, -c.arms[i].b, 0)); };
const headW = c => { const v = V(0, 0, 0); c.headBall.getWorldPosition(v); return v; };

// ---------------------------------------------------------------- the spaceship
const SHIP = new T3.Group(); scene.add(SHIP);
{ const body = part(SHIP, cap(2.2, 9), '#f2f4f8', 0.14); body.rotation.x = PI / 2;
  const nose = part(SHIP, cone(2.2, 4.5, 24), '#ff8a3d', 0.14); nose.rotation.x = PI / 2; nose.position.z = 8.0;
  const band = part(SHIP, cyl(2.28, 1.0, 24), '#ff8a3d', 0.06); band.rotation.x = PI / 2; band.position.z = -2.5;
  const dome = new T3.Mesh(new T3.SphereGeometry(1.5, 24, 16, 0, 2 * PI, 0, PI / 2), new T3.MeshToonMaterial({ color: '#8fd3ff', gradientMap: GRAD, transparent: true, opacity: 0.6 })); dome.position.set(0, 1.7, 3.2); dome.scale.set(1, 0.8, 1.5); SHIP.add(dome);
  for (let i = 0; i < 3; i++) { const a = i / 3 * 2 * PI; const f = part(SHIP, box(0.35, 3.2, 3.6), '#ff8a3d', 0.08); f.position.set(2.4 * Math.sin(a), 2.4 * Math.cos(a), -5.2); f.rotation.z = -a; }
  for (let i = 0; i < 4; i++) { const w = new T3.Mesh(new T3.CircleGeometry(0.42, 16), glow('#9fe0ff')); const a = PI / 2 + (i - 1.5) * 0.35; w.position.set(2.25 * Math.cos(a), 0.3, 1.5 - i * 1.6); w.rotation.y = PI / 2; SHIP.add(w); }
  const bell = part(SHIP, cyl(1.6, 2.0, 20, 1.0), '#5a6378', 0.1); bell.rotation.x = PI / 2; bell.position.z = -7.6;
  SHIP.flame = new T3.Mesh(new T3.ConeGeometry(1.4, 7, 18), addGlow('#ffb14a', 0.85)); SHIP.flame.rotation.x = -PI / 2; SHIP.flame.position.z = -12; SHIP.add(SHIP.flame);
  SHIP.fl2 = sprite('#ff8a3d', 9, 0.9); SHIP.fl2.position.z = -9.5; SHIP.add(SHIP.fl2); }
// Earth and the Sun (the trip there, and the Sun-to-black-hole idea)
const EARTH = new T3.Group(); scene.add(EARTH);
const earthTex = texCanvas(512, 256, (g, w, h) => { g.fillStyle = '#1f6fd6'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 18; i++) { g.fillStyle = ['#3d9b4f', '#58b35a', '#9a8656'][i % 3]; g.beginPath(); const x = hash(i) * w, y = 50 + hash(i * 3) * (h - 100); for (let k = 0; k < 12; k++) { const a = k / 12 * 2 * PI, r = 8 + 22 * hash(i * 7 + k); g.lineTo(x + r * Math.cos(a) * 1.4, y + r * Math.sin(a)); } g.fill(); }
  g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, 16); g.fillRect(0, h - 18, w, 18);
  g.globalAlpha = 0.55; for (let i = 0; i < 40; i++) { g.beginPath(); g.ellipse(hash(i * 11) * w, hash(i * 13) * h, 30 + 40 * hash(i), 6 + 6 * hash(i * 2), 0, 0, 2 * PI); g.fill(); } });
{ const e = new T3.Mesh(new T3.SphereGeometry(60, 48, 32), new T3.MeshToonMaterial({ map: earthTex, gradientMap: GRAD })); EARTH.add(e); EARTH.ball = e;
  const at = new T3.Mesh(new T3.SphereGeometry(63, 48, 32), new T3.MeshBasicMaterial({ color: '#7fc8ff', transparent: true, opacity: 0.18, side: T3.BackSide, blending: T3.AdditiveBlending })); EARTH.add(at); }
// S2, the speeding star
const S2 = new T3.Group(); scene.add(S2);
{ S2.add(new T3.Mesh(new T3.SphereGeometry(3, 24, 16), glow('#eaf3ff'))); S2.add(sprite('#9fc8ff', 26, 1)); S2.add(sprite('#ffffff', 12, 1));
  S2.trail = new T3.Mesh(new T3.PlaneGeometry(1, 1), new T3.MeshBasicMaterial({ map: texCanvas(256, 16, (g, w, h) => { const gr = g.createLinearGradient(0, 0, w, 0); gr.addColorStop(0, 'rgba(160,200,255,0)'); gr.addColorStop(1, 'rgba(220,235,255,.85)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); }), transparent: true, depthWrite: false, blending: T3.AdditiveBlending, side: T3.DoubleSide }));
  scene.add(S2.trail); }
// a photon on its circular orbit
const PHOT = new T3.Group(); scene.add(PHOT);
{ PHOT.add(sprite('#fff1c0', 5, 1)); PHOT.add(new T3.Mesh(new T3.SphereGeometry(0.5, 10, 8), glow('#ffffff'))); }
const PTRAIL = []; for (let i = 0; i < 26; i++) { const s = sprite('#ffd27a', 3.2 * (1 - i / 30), 0.8 * (1 - i / 26)); scene.add(s); PTRAIL.push(s); }
// infalling sparks (gas falling past you near the end)
const SPARK = []; for (let i = 0; i < 40; i++) { const s = sprite(i % 3 ? '#ff9a4a' : '#ffe2a0', 1.2 + 1.5 * hash(i), 0.9); scene.add(s); SPARK.push(s); }

// ---------------------------------------------------------------- poses
function floatP(t, o = {}) {
  return Object.assign(PS({ x: 0.6 * Math.sin(t * 0.31), y: -10 + 0.6 * Math.sin(t * 0.7), z: 0, yaw: 0.25 * Math.sin(t * 0.17), s: RS, ground: false, lean: 0.08 * Math.sin(t * 0.5), roll: 0.08 * Math.sin(t * 0.37),
    a: [[0.4 + 0.12 * Math.sin(t * 1.1), 0.9 + 0.12 * Math.sin(t * 0.9), 0.6], [0.4 + 0.12 * Math.sin(t * 1.1 + 1), 0.9 + 0.12 * Math.sin(t * 1.0 + 2), 0.6]],
    l: [[0.3 + 0.1 * Math.sin(t * 0.8), 0.14, 0.5 + 0.12 * Math.sin(t)], [0.12 + 0.1 * Math.sin(t * 0.8 + 2), 0.12, 0.35 + 0.12 * Math.sin(t * 1.1 + 1)]], face: 'o', hp: 0.1 }), o);
}
function astroPose(t) {
  const q = floatP(t);
  const H = () => headW(astro);
  // take 1
  if (t < T_.GET) { q.face = t < T_.HERE ? 'happy' : t < T_.CANT ? 'shock' : t < T_.WHAT ? 'o' : 'focus'; q.yaw = PI + 0.3 * Math.sin(t * 0.2); q.hp = -0.05;
    if (t > T_.HERE && t < T_.CANT) { q.a = [[2.3, 0.4, 0.2], q.a[1]]; }
    if (t > T_.FELL && t < T_.GET) { q.face = 'grin'; q.yaw = PI * 0.15; } }
  else if (t < T_.APP0) {
    q.yaw = 0.6; q.face = 'happy';
    if (t > T_.YEARS && t < T_.CHEAT) { q.face = 'shock'; }
    if (t > T_.CHEAT && t < T_.SHIP + 0.5) { q.face = 'sly'; q.a = [[2.6, 0.5, 0.3], q.a[1]]; }
    if (t > T_.SUIT - 0.1) q.face = 'cheer';
    if (t > T_.GO) { q.hidden = true; }
  } else {
    q.yaw = PI + 0.2 * Math.sin(t * 0.21); q.face = 'o';
    if (t < T_.SUNBH) { q.face = t > T_.VAC ? 'laugh' : 'o'; }
    else if (t < T_.BIG) { q.face = 'happy'; }
    else if (t < T_.FALL) { q.yaw = PI + 0.9; q.face = t > T_.KMS ? 'shock' : 'o'; q.hy = 0.4; if (t > T_.LOOK && t < T_.S2 + 1) q.a = [[2.3, 0.6, 0.2], q.a[1]]; }
    else if (t < T_.DISK0) { q.face = t > T_.FEEL ? 'sleep' : 'happy';
      if (t > T_.FEEL) { const h = H(); q.ikA = [h.clone().add(V(4, 4, -3)), h.clone().add(V(-4, 4, -3))]; q.l = [[0.9, 0.1, 1.2], [0.4, 0.1, 0.2]]; q.lean = -0.3; } }
    else if (t < T_.PS0) { q.face = t > T_.HOT && t < T_.QUASAR ? 'strain' : t > T_.PICKY && t < T_.STRANGE ? 'laugh' : 'o';
      if (t > T_.BRIGHT && t < T_.PIC) { q.a = [[2.4, 0.4, 0.2], q.a[1]]; q.face = 'focus'; } }
    else if (t < T_.THEN) {
      q.face = 'o';
      if (t > T_.THEORY && t < T_.HALF) { q.yaw = PI - PI / 2; q.hy = 0.6; q.face = t > T_.HEAD + 0.4 ? 'shock' : 'squint'; }
      if (t > T_.HALF && t < T_.TIME) q.face = 'fear';
      if (t > T_.NOTHINGF && t < T_.GOOD) { q.face = 'flat'; q.a = [[0.5, 1.6, 1.3], [0.5, 1.6, 1.3]]; }
      if (t > T_.SMALL && t < T_.GENTLE) { q.face = t > T_.DEAD ? 'scream' : 'fear'; }
      if (t > T_.GENTLE) { q.face = 'happy'; }
    } else {
      q.face = 'o';
      if (t > T_.NOTHING && t < T_.NEVER) { q.face = 'confused'; q.hy = 0.5 * Math.sin(t * 2); }
      if (t > T_.NEVER && t < T_.BEHIND) { q.face = 'fear'; }
      if (t > T_.BEHIND && t < T_.SWAP) { q.yaw = PI + PI; q.face = 'aww'; }
      if (t > T_.SWAP && t < T_.MINUTE) { q.face = 'confused'; }
      if (t > T_.MINUTE && t < T_.CLOSEC) { q.face = 'fear'; }
      if (t > T_.CLOSEC) { q.face = 'scream'; q.a = [[2.8, 0.3, 0.1], [2.8, 0.3, 0.1]]; q.l = [[0, 0.05, 0], [0, 0.05, 0]]; q.lean = 0; q.roll = 0; }
      if (t > T_.SINGT) q.hidden = true;
    }
  }
  return q;
}

// ---------------------------------------------------------------- the world each frame
const vis = (t, a, b) => t > a && t < b;
function setWorld(t) {
  // light: the disk glows from the black hole's direction
  const k1 = t > T_.GET - 0.3 && t < T_.APP0 + 0.35;
  sun.position.copy(DIR).multiplyScalar(80).add(V(0, -20, 0)); sun.target.position.set(0, 0, 0);
  sun.color.set(k1 ? '#fff4dc' : '#ffdcb8'); sun.intensity = k1 ? 2.2 : 1.7 + 0.8 * clamp(10 / Dv(t)) + 1.0 * bump(t, T_.HOT, T_.HOT + 0.8, T_.HOT + 3);
  if (k1) sun.position.set(80, 40, 60);
  rim.position.set(-40, 50, 60); rim.intensity = 1.1;
  hemi.intensity = inside(t) ? 0.8 : 1.0; hemi.groundColor.set(inside(t) ? '#ff8a5a' : '#ffc49a');
  astro.lights.forEach((b, i) => b.material.color.set(Math.sin(t * 4 + i * 2) > 0 ? ['#ff5a4f', '#7bff9a', '#ffd23f'][i] : '#3a3448'));
  astro.beacon.visible = Math.sin(t * 5) > 0;
  // the stretch (imagined, then real)
  const st = Math.max(bump(t, T_.NOODLE - 0.3, T_.NOODLE + 0.6, T_.GENTLE + 0.2) * 1.0, seg(t, T_.CLOSEC + 0.3, T_.SING - 0.2));
  astro.root.scale.set(RS * (1 - 0.62 * st), RS * (1 + 2.6 * st), RS * (1 - 0.62 * st));
  if (st > 0) astro.root.position.y += -20 * st;
  astro.root.visible = astro.root.visible && !(t > T_.SINGT);
  // the back of your own head
  ghost.root.visible = vis(t, T_.THEORY + 0.3, T_.HALF);
  if (ghost.root.visible) { const q = floatP(t); q.x = 38; q.yaw = PI / 2; q.z = 0; q.face = 'o'; applyPose(ghost, q); }
  // the ship
  SHIP.visible = vis(t, T_.SHIP - 0.2, T_.APP0);
  if (SHIP.visible) { const pop = seg(t, T_.SHIP - 0.2, T_.SHIP + 0.4, outBack), go = seg(t, T_.GO + 0.5, T_.APP0 - 0.5, x => Math.pow(clamp(x), 3));
    SHIP.position.set(-28 - 0.93 * 900 * go, -2, -12 - 0.36 * 900 * go); SHIP.rotation.set(0, PI + 1.2, 0.12 * Math.sin(t * 0.8)); SHIP.scale.setScalar(pop * 1.6);
    const fk = t > T_.GO ? 1 + 1.5 * seg(t, T_.GO, T_.GO + 1) : 0.4; SHIP.flame.scale.set(1, fk * (1 + 0.15 * Math.sin(t * 40)), 1); SHIP.flame.position.z = -8.5 - 3.5 * fk; SHIP.fl2.scale.setScalar(6 + 5 * fk); }
  // Earth (the trip)
  EARTH.visible = vis(t, T_.GET - 0.3, T_.APP0);
  if (EARTH.visible) { EARTH.position.set(-75, -25, -300); EARTH.ball.rotation.y = t * 0.05; }
  // S2
  S2.visible = vis(t, T_.LOOK - 1.5, T_.CROSS + 0.8); S2.trail.visible = S2.visible;
  if (S2.visible) { const k = (t - T_.LOOK + 1.5) / (T_.CROSS + 0.8 - T_.LOOK + 1.5); const a = lerp(-1.3, 1.6, k);
    const p = V(200 * Math.sin(a) + 30, 18 + 25 * Math.cos(a) - 20, -230 + 120 * Math.cos(a)); S2.position.copy(p);
    const back = V(200 * Math.sin(a - 0.25) + 30, 18 + 25 * Math.cos(a - 0.25) - 20, -230 + 120 * Math.cos(a - 0.25));
    const mid = p.clone().add(back).multiplyScalar(0.5), len = p.distanceTo(back); S2.trail.position.copy(mid); S2.trail.scale.set(len, 2.6, 1);
    S2.trail.lookAt(cam.position); const dirv = p.clone().sub(back).normalize(); const right = V(0, 0, 0).setFromMatrixColumn(S2.trail.matrixWorld, 0); S2.trail.rotateZ(Math.atan2(dirv.dot(V(0, 1, 0).applyQuaternion(S2.trail.quaternion)), dirv.dot(right))); }
  // the photon orbit
  const pOn = vis(t, T_.LIGHTC - 0.3, T_.THEORY + 0.5); PHOT.visible = pOn; PTRAIL.forEach(s => s.visible = pOn);
  if (pOn) { const R = 26; PTRAIL.forEach((s, i) => { const a = (t - i * 0.03) * 2.6; s.position.set(R * Math.cos(a), 2 + 3 * Math.sin(a * 0.5), R * Math.sin(a)); }); const a = t * 2.6; PHOT.position.set(R * Math.cos(a), 2 + 3 * Math.sin(a * 0.5), R * Math.sin(a)); }
  // sparks falling past (close to the horizon and inside)
  const spOn = t > T_.PSZ && t < T_.SINGT;
  SPARK.forEach((s, i) => { s.visible = spOn; if (!spOn) return; const ph = ((t * (0.25 + 0.2 * hash(i)) + hash(i * 3)) % 1); const a = hash(i * 7) * 2 * PI, r = 30 + 60 * hash(i * 5);
    s.position.copy(DIR).multiplyScalar(lerp(-120, 220, ph)).add(V(r * Math.cos(a), r * Math.sin(a) * 0.6, 0)); s.material.opacity = 0.9 * Math.sin(ph * PI); });
}

// ---------------------------------------------------------------- cameras
const O = (tg, dd, yaw, pitch) => { const y = yaw * PI / 180, p = pitch * PI / 180; return [[tg[0] + dd * Math.sin(y) * Math.cos(p), tg[1] + dd * Math.sin(p), tg[2] + dd * Math.cos(y) * Math.cos(p)], tg]; };
const K = (t, tg, dd, yaw, pitch, fov) => [t, ...O(tg, dd, yaw, pitch), fov];
const A0 = [0, 1, 0];                 // the astronaut's middle
const KP = (t, pos, tg, fov) => [t, pos, tg, fov];
const CAMK = [
  K(0, [0, -60, -400], 200, 8, 4, 50), K(T_.HERE - 0.05, [0, -40, -400], 150, 4, 3, 46),
  K(T_.HERE, [0, 4, 0], 70, 20, 4, 44), K(T_.CANT - 0.05, [0, 4, 0], 64, 14, 4, 44),
  K(T_.CANT, [0, -30, -300], 120, -6, 4, 48), K(T_.WHAT - 0.05, [0, -30, -300], 110, -8, 4, 48),
  K(T_.WHAT, A0, 60, 0, 4, 44), K(T_.FELL - 0.05, A0, 56, 0, 4, 44),
  K(T_.FELL, [0, 4, 0], 44, 20, 4, 40), K(T_.GET - 0.35, [0, 4, 0], 40, 25, 4, 40),
  KP(T_.GET - 0.3, [-10, 6, 44], [0, -4, -100], 46), KP(T_.SHIP - 0.05, [-8, 5, 40], [0, -4, -100], 46),
  KP(T_.SHIP, [-40, 6, 50], [-14, 0, -6], 44), KP(T_.SUIT - 0.05, [-36, 6, 46], [-14, 0, -6], 44),
  K(T_.SUIT, [0, 6, 0], 30, 30, 6, 38), K(T_.GO - 0.05, [0, 6, 0], 28, 35, 6, 38),
  KP(T_.GO, [9, 6, 2], [-307, -2, -120], 46), KP(T_.APP0 - 0.05, [7, 6, 1], [-307, -2, -120], 50),
  // the approach
  K(T_.APP0, [-10, 1, 0], 80, 0, 6, 46), K(T_.SUNBH - 0.05, [-10, 1, 0], 62, 0, 4, 44),
  K(T_.SUNBH, [-11, 1, 0], 62, 0, 4, 44), K(T_.BIG - 0.05, [-11, 1, 0], 60, 4, 4, 44),
  K(T_.BIG, A0, 46, -20, 6, 42), K(T_.LOOK - 1.55, A0, 44, -20, 6, 42),
  K(T_.LOOK - 1.5, [20, 0, -60], 130, 30, 6, 50), K(T_.CROSS + 0.75, [20, 0, -60], 125, 35, 6, 50),
  K(T_.CROSS + 0.8, A0, 40, 30, 10, 40), K(T_.FEEL - 0.05, A0, 36, 30, 10, 40),
  K(T_.FEEL, [0, 2, 0], 50, -25, 12, 40), K(T_.DISK0 - 0.05, [0, 2, 0], 46, -30, 12, 40),
  // the disk
  K(T_.DISK0, A0, 70, 0, 2, 46), K(T_.HOT - 0.05, A0, 60, 0, 2, 46),
  K(T_.HOT, [-30, -14, -100], 150, -10, 2, 50), K(T_.STRANGE - 0.05, [-30, -14, -100], 140, -6, 2, 50),
  K(T_.STRANGE, A0, 90, 0, 0, 48), K(T_.BRIGHT - 0.05, A0, 84, 0, 0, 48),
  K(T_.BRIGHT, A0, 60, 0, 2, 46), K(T_.PIC - 0.05, A0, 56, 0, 2, 46),
  K(T_.PIC, A0, 40, 25, 6, 40), K(T_.EDGE - 0.05, A0, 38, 25, 6, 40),
  K(T_.EDGE, [0, -20, -200], 200, -5, 4, 46), K(T_.PS0 - 0.05, [0, -20, -200], 190, -8, 4, 46),
  // the photon sphere
  K(T_.PS0, A0, 50, 40, 6, 46), K(T_.LIGHTC - 0.35, A0, 46, 62, 6, 46),
  K(T_.LIGHTC - 0.3, A0, 72, 70, 20, 46), K(T_.THEORY - 0.05, A0, 68, 80, 20, 46),
  KP(T_.THEORY, [-20, 8, 30], [20, 2, 0], 46), KP(T_.HALF - 0.05, [-18, 8, 27], [20, 2, 0], 46),
  K(T_.HALF, A0, 90, 78, 8, 56), K(T_.TIME - 0.05, A0, 86, 84, 8, 56),
  K(T_.TIME, A0, 50, 72, 6, 42), K(T_.SMALL - 0.05, A0, 46, 78, 6, 42),
  K(T_.SMALL, [0, -6, 0], 64, 80, 6, 44), K(T_.GENTLE - 0.05, [0, -6, 0], 60, 86, 6, 44),
  K(T_.GENTLE, A0, 50, 82, 8, 46), K(T_.THEN - 0.05, A0, 44, 92, 8, 46),
  // the event horizon and inside
  K(T_.THEN, A0, 60, 100, 6, 46), K(T_.XING - 0.05, A0, 40, 122, 6, 46),
  K(T_.XING, A0, 36, 180, 4, 44), K(T_.BEHIND - 0.05, A0, 34, 180, 4, 44),
  K(T_.BEHIND, A0, 60, 180, 6, 50), K(T_.SWAP - 0.05, A0, 70, 180, 6, 50),
  K(T_.SWAP, A0, 46, 150, 6, 44), K(T_.CLOSEC - 0.05, A0, 42, 160, 6, 44),
  K(T_.CLOSEC, [0, -10, 0], 90, 170, 4, 48), K(T_.SINGT - 0.05, [0, -20, 0], 100, 175, 4, 48),
  K(T_.SINGT, A0, 60, 180, 4, 46), K(T_.EVAP0 - 0.05, A0, 60, 180, 4, 46),
  K(T_.EVAP0, [0, -40, -300], 260, 5, 4, 46), K(T_.NEXT - 0.05, [0, -40, -300], 320, 0, 4, 46),
  K(T_.NEXT, [0, -40, -300], 330, 0, 4, 46), K(END, [0, -40, -300], 360, 0, 4, 46),
];
function camAt(t) {
  let i = 0; while (i < CAMK.length - 1 && CAMK[i + 1][0] <= t) i++;
  const a = CAMK[i], b = CAMK[Math.min(i + 1, CAMK.length - 1)];
  const k = b[0] - a[0] < 0.1 ? 0 : sm((t - a[0]) / (b[0] - a[0]));
  const pos = V(...a[1]).lerp(V(...b[1]), k), tg = V(...a[2]).lerp(V(...b[2]), k); let fov = lerp(a[3], b[3], k);
  if (VERT && !cam.view) cam.setViewOffset(W, H, -VOX / VSC, -VOY / VSC, 1080 / VSC, 1920 / VSC);
  const dist = pos.distanceTo(tg);
  let sh = 0; for (const [t0, s] of [[T_.APP0, 0.02], [T_.XING, 0.03], [T_.SINGT, 0.04], [T_.HOT, 0.01]]) if (t > t0) sh += s * Math.exp(-(t - t0) * 5);
  sh += 0.004 * seg(t, T_.CLOSEC, T_.SINGT) + 0.006 * bump(t, T_.GO + 0.4, T_.APP0 - 1, T_.APP0);
  pos.x += sh * dist * Math.sin(t * 61) + 0.004 * dist * Math.sin(t * 0.7); pos.y += sh * dist * Math.cos(t * 53) + 0.003 * dist * Math.sin(t * 1.1 + 1);
  cam.position.copy(pos); cam.fov = fov; cam.updateProjectionMatrix(); cam.lookAt(tg);
}
const scr = v => { const p = v.clone().project(cam); return [pX(p.x), pY(p.y)]; };

// ---------------------------------------------------------------- 2D helpers
@HELPERS@
const fmt = n => Math.round(n).toLocaleString('en-US');
function dist(km) { if (km >= 1e9) return (km / 1e9).toFixed(km < 1e10 ? 1 : 0) + ' billion km'; if (km >= 1e6) return (km / 1e6).toFixed(km < 1e7 ? 1 : 0) + ' million km'; return fmt(km) + ' km'; }
const fadeA = (t, t0, t1, f = 0.3) => seg(t, t0, t0 + f) * (1 - seg(t, t1 - f, t1));
function txtC(s, x, y, size, col = '#ffffff', w = 900, align = 'center') { ctx.font = `${w} ${size}px ${FONT}`; ctx.textAlign = align; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round'; ctx.lineWidth = size * 0.2; ctx.strokeStyle = 'rgba(8,10,24,.95)'; ctx.strokeText(s, x, y); ctx.fillStyle = col; ctx.fillText(s, x, y); }
function glowDot(x, y, r, col, a = 1) { const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, col); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.save(); ctx.globalAlpha = a; ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); ctx.restore(); }
function bhIcon(x, y, r, a = 1) { ctx.save(); ctx.globalAlpha = a; glowDot(x, y, r * 2.6, 'rgba(255,160,70,.9)'); ctx.fillStyle = '#000'; ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * PI); ctx.fill(); ctx.strokeStyle = '#ffd08a'; ctx.lineWidth = Math.max(1.5, r * 0.12); ctx.beginPath(); ctx.arc(x, y, r * 1.08, 0, 2 * PI); ctx.stroke(); ctx.restore(); }
function arrow(x0, y0, x1, y1, col = '#ffcf33', w = 4) { const a = Math.atan2(y1 - y0, x1 - x0); ctx.save(); ctx.strokeStyle = col; ctx.fillStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke(); ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x1 - 14 * Math.cos(a - 0.45), y1 - 14 * Math.sin(a - 0.45)); ctx.lineTo(x1 - 14 * Math.cos(a + 0.45), y1 - 14 * Math.sin(a + 0.45)); ctx.closePath(); ctx.fill(); ctx.restore(); }
function card(x, y, w, h, a) { ctx.globalAlpha = a; panel(x, y, w, h, 0.84); }
function earthIcon(x, y, r, a = 1, frozen = 0) { ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = frozen > 0.5 ? '#bfe6ff' : '#2f86e8'; ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * PI); ctx.fill();
  ctx.fillStyle = frozen > 0.5 ? '#ffffff' : '#4fbf5a'; ctx.beginPath(); ctx.arc(x - r * 0.3, y - r * 0.2, r * 0.38, 0, 2 * PI); ctx.arc(x + r * 0.35, y + r * 0.3, r * 0.3, 0, 2 * PI); ctx.fill(); ctx.strokeStyle = INK; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * PI); ctx.stroke(); ctx.restore(); }
function sunIcon(x, y, r, a = 1) { ctx.save(); ctx.globalAlpha = a; glowDot(x, y, r * 2.4, 'rgba(255,200,80,.9)'); ctx.fillStyle = '#ffd23f'; ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * PI); ctx.fill(); ctx.strokeStyle = '#ff9a2a'; ctx.lineWidth = 3; ctx.stroke(); ctx.restore(); }

// the galaxy map (where we are, and the trip there)
function galaxy(t, t0, t1, mode) {
  if (t < t0 || t > t1) return; const a = fadeA(t, t0, t1, 0.35);
  ctx.save(); ctx.globalAlpha = a; const cx = mode === 'trip' ? W / 2 - 40 : 190, cy = mode === 'trip' ? 215 : 290, R = mode === 'trip' ? 175 : 120, sc = mode === 'trip' ? 1 : 0.7;
  if (mode === 'trip') { ctx.fillStyle = 'rgba(2,4,14,.92)'; ctx.fillRect(0, 0, W, H); } else panel(cx - R - 20, cy - R - 20, 2 * R + 40, 2 * R + 60, 0.82);
  ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 900; i++) { const arm = i % 4, u = hash(i * 1.7), r = R * Math.pow(u, 0.75), ang = arm * PI / 2 + r / R * 4.2 + 0.5 * (hash(i * 3.1) - 0.5) + t * 0.02;
    const x = cx + r * Math.cos(ang) + 8 * (hash(i * 5) - 0.5), y = cy + r * Math.sin(ang) * 0.92 + 8 * (hash(i * 7) - 0.5);
    ctx.fillStyle = `rgba(${170 + 80 * hash(i)},${170 + 60 * hash(i * 2)},255,${0.5 * (1 - u * 0.6)})`; ctx.fillRect(x, y, 1.6 * sc + 1, 1.6 * sc + 1); }
  glowDot(cx, cy, 70 * sc, 'rgba(255,220,150,.9)'); ctx.globalCompositeOperation = 'source-over';
  const ex = cx + R * 0.56 * Math.cos(2.4), ey = cy + R * 0.56 * Math.sin(2.4) * 0.92;
  ctx.fillStyle = '#7fe7ff'; ctx.beginPath(); ctx.arc(ex, ey, 6, 0, 2 * PI); ctx.fill(); txtC('EARTH', ex, ey + 20, 15 * (mode === 'trip' ? 1.3 : 1), '#7fe7ff');
  ctx.fillStyle = '#ff5a4f'; ctx.beginPath(); ctx.arc(cx, cy, 6, 0, 2 * PI); ctx.fill(); txtC(mode === 'trip' ? 'SAGITTARIUS A*' : 'YOU ARE HERE', cx, cy - 22, 15 * (mode === 'trip' ? 1.3 : 1), '#ffcf33');
  const k = mode === 'trip' ? seg(t, t0 + 0.8, t1 - 0.6, lin) : seg(t, t0 + 0.6, t0 + 2.0);
  ctx.setLineDash([6, 6]); ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(ex, ey); ctx.lineTo(lerp(ex, cx, k), lerp(ey, cy, k)); ctx.stroke(); ctx.setLineDash([]);
  if (mode === 'trip') { const px = lerp(ex, cx, k), py = lerp(ey, cy, k); glowDot(px, py, 26, 'rgba(255,255,200,1)'); txtC('TRAVELLING AT THE SPEED OF LIGHT...', W / 2 - 40, 438, 20, '#ffffff', 800);
    txtC(fmt(26000 * k) + ' YEARS', W / 2 - 40, 402, 40, '#ffcf33'); }
  else txtC('26,000 light-years', (ex + cx) / 2 - 10, (ey + cy) / 2 + 22, 15, '#ffffff', 800);
  ctx.restore();
}
// what a black hole is: a star collapses
function collapse(t, t0, t1) {
  if (t < t0 || t > t1) return; const a = fadeA(t, t0, t1, 0.35);
  ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = 'rgba(2,4,14,.86)'; ctx.fillRect(0, 0, W, H); const cx = W / 2 - 40, cy = 215;
  const swell = seg(t, T_.FUEL, T_.FUEL + 1.2), col = seg(t, T_.COLL + 0.2, T_.COLL + 1.0, inQ), bh = seg(t, T_.STRONG - 0.2, T_.STRONG + 0.4);
  const r = lerp(lerp(70, 105, swell), 6, col);
  if (bh < 1) { ctx.globalAlpha = a * (1 - bh); glowDot(cx, cy, r * 2.4, swell > 0.5 ? 'rgba(255,110,60,.9)' : 'rgba(255,210,90,.9)'); ctx.fillStyle = swell > 0.3 ? `rgb(255,${Math.round(lerp(200, 110, swell))},${Math.round(lerp(80, 60, swell))})` : '#ffd23f'; ctx.beginPath(); ctx.arc(cx, cy, r, 0, 2 * PI); ctx.fill(); }
  if (t > T_.SQUEEZE) { const f = bump(t, T_.SQUEEZE, T_.SQUEEZE + 0.15, T_.SQUEEZE + 0.9); glowDot(cx, cy, 260 * f + 20, 'rgba(255,255,255,1)', f); }
  if (bh > 0) { ctx.globalAlpha = a * bh; for (let i = 0; i < 7; i++) { const yy = cy - 120 + i * 40; ctx.strokeStyle = 'rgba(255,240,200,.8)'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(cx - 300, yy);
      const bend = 9000 / (Math.abs(yy - cy) + 30); ctx.quadraticCurveTo(cx - 40, yy + Math.sign(cy - yy) * bend * 0.7, Math.abs(yy - cy) < 50 ? cx - 30 : cx + 300, Math.abs(yy - cy) < 50 ? cy : yy + Math.sign(cy - yy) * bend); ctx.stroke(); }
    bhIcon(cx, cy, 34, 1); }
  ctx.globalAlpha = a;
  txtC(t < T_.FUEL ? 'A GIANT STAR' : t < T_.COLL ? 'RUNS OUT OF FUEL...' : t < T_.STRONG ? 'COLLAPSES!' : 'BLACK HOLE', cx, 385, 38, t < T_.STRONG ? '#ffcf33' : '#ff8a3d');
  if (t > T_.STRONG + 0.5) txtC('not even light can escape', cx, 424, 22, '#ffffff', 800);
  ctx.restore();
}
function sunToBH(t, t0, t1) {
  if (t < t0 || t > t1) return; const a = fadeA(t, t0, t1); ctx.save(); card(40, 100, 330, 270, a);
  const cx = 205, cy = 225, k = seg(t, T_.SAME, T_.SAME + 0.8), fr = seg(t, T_.COLD + 0.3, T_.COLD + 1.2);
  ctx.strokeStyle = 'rgba(255,255,255,.35)'; ctx.setLineDash([5, 6]); ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(cx, cy, 120, 60, 0, 0, 2 * PI); ctx.stroke(); ctx.setLineDash([]);
  if (k < 1) sunIcon(cx, cy, lerp(28, 4, k), a * (1 - k)); if (k > 0) bhIcon(cx, cy, 5, a * k);
  const ang = (t - t0) * 1.3; earthIcon(cx + 120 * Math.cos(ang), cy + 60 * Math.sin(ang), 12, a, fr);
  if (fr > 0) { ctx.fillStyle = `rgba(0,0,10,${0.45 * fr})`; ctx.beginPath(); roundRect(42, 102, 326, 266, 12); ctx.fill(); }
  txtC(k < 0.5 ? 'OUR SUN' : 'SAME MASS, BUT A BLACK HOLE', cx, 136, 17, '#ffcf33');
  txtC(fr > 0.5 ? 'cold and dark, but still orbiting!' : 'Earth keeps orbiting', cx, 340, 16, '#ffffff', 800); ctx.restore();
}
function closest(t, t0, t1) {
  if (t < t0 || t > t1) return; const a = fadeA(t, t0, t1); ctx.save(); card(40, 120, 600, 150, a);
  earthIcon(110, 195, 22, a); bhIcon(560, 195, 18, a); const k = seg(t, t0 + 0.4, t0 + 1.6);
  ctx.strokeStyle = '#ffffff'; ctx.setLineDash([8, 8]); ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(140, 195); ctx.lineTo(lerp(140, 535, k), 195); ctx.stroke(); ctx.setLineDash([]);
  txtC('EARTH', 110, 238, 15, '#7fe7ff'); txtC('CLOSEST KNOWN BLACK HOLE', 520, 145, 15, '#ffcf33'); txtC('~1,500 light-years', 340, 175, 22, '#ffffff'); ctx.restore();
  stamp('WAY TOO FAR', t, T_.FAR, t1, 340, 300, '#7bff9a');
}
function earthCross(t, t0, t1) {
  if (t < t0 || t > t1) return; const a = fadeA(t, t0, t1); ctx.save(); card(40, 100, 300, 260, a);
  earthIcon(190, 230, 80, a); const k = ((t - t0 - 0.4) % 2.2) / 1.7; if (k >= 0 && k <= 1) { const x = lerp(100, 280, k); glowDot(x, 230, 40, 'rgba(200,225,255,1)'); ctx.strokeStyle = 'rgba(200,225,255,.8)'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(x - 90, 230); ctx.lineTo(x, 230); ctx.stroke(); }
  txtC('S2 CROSSES EARTH IN', 190, 130, 18, '#ffffff'); txtC('UNDER 2 SECONDS', 190, 335, 22, '#ffcf33'); ctx.restore();
}
function quasar(t, t0, t1) {
  if (t < t0 || t > t1) return; const a = fadeA(t, t0, t1); ctx.save(); card(40, 100, 320, 260, a); ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 400; i++) { const r = 110 * Math.pow(hash(i), 0.8), an = hash(i * 3) * 2 * PI; ctx.fillStyle = `rgba(180,170,255,${0.4 * (1 - r / 120)})`; ctx.fillRect(200 + r * Math.cos(an), 230 + r * Math.sin(an) * 0.35, 2, 2); }
  for (const s of [-1, 1]) { const g = ctx.createLinearGradient(200, 230, 200, 230 + s * 110); g.addColorStop(0, 'rgba(160,220,255,.95)'); g.addColorStop(1, 'rgba(160,220,255,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(194, 230); ctx.lineTo(206, 230); ctx.lineTo(212, 230 + s * 110); ctx.lineTo(188, 230 + s * 110); ctx.fill(); }
  glowDot(200, 230, 60 + 8 * Math.sin(t * 8), 'rgba(255,255,255,1)'); ctx.globalCompositeOperation = 'source-over';
  txtC('QUASAR', 200, 128, 26, '#ffcf33'); txtC('brighter than a whole galaxy', 200, 340, 16, '#ffffff', 800); ctx.restore();
}
function dimMeter(t, t0, t1) {
  if (t < t0 || t > t1) return; const a = fadeA(t, t0, t1); ctx.save(); card(40, 130, 340, 150, a);
  txtC('HOW MUCH IT EATS', 210, 158, 17, '#ffcf33');
  for (const [i, n, v, c] of [[0, 'QUASAR', 1, '#7fe7ff'], [1, 'SGR A*', 0.03, '#ff8a3d']]) { const y = 200 + i * 44; txtC(n, 60, y, 16, '#ffffff', 800, 'left'); ctx.fillStyle = 'rgba(255,255,255,.12)'; ctx.fillRect(150, y - 10, 210, 20); ctx.fillStyle = c; ctx.fillRect(150, y - 10, 210 * v * seg(t, t0 + 0.3 + i * 0.4, t0 + 1.2 + i * 0.4), 20); }
  ctx.restore(); }
function bentDiagram(t, t0, t1) {
  if (t < t0 || t > t1) return; const a = fadeA(t, t0, t1); ctx.save(); card(40, 90, 340, 240, a);
  const cx = 250, cy = 210; ctx.strokeStyle = '#ff9a4a'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(130, cy); ctx.lineTo(370, cy); ctx.stroke(); bhIcon(cx, cy, 26, a);
  const k = seg(t, T_.DOESNT + 0.3, T_.DOESNT + 2.2, lin); ctx.strokeStyle = '#fff3c0'; ctx.lineWidth = 3; ctx.setLineDash([7, 6]); ctx.beginPath();
  for (let i = 0; i <= 40 * k; i++) { const u = i / 40, x = lerp(345, 70, u), y = cy - 4 - 70 * Math.sin(u * PI) * (u < 0.5 ? 1 : 1) + (u > 0.5 ? 0 : 0); if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y); } ctx.stroke(); ctx.setLineDash([]);
  ctx.font = '30px sans-serif'; txtC('👁', 70, cy - 4, 30); txtC('SIDE VIEW', 205, 112, 16, '#ffcf33'); txtC('back of the disk', 330, cy + 30, 14, '#ff9a4a', 800); txtC('light bends over the top', 210, 305, 16, '#ffffff', 800); ctx.restore();
}
function ehtImage(t, t0, t1) {
  if (t < t0 || t > t1) return; const a = fadeA(t, t0, t1); ctx.save(); card(40, 90, 330, 300, a);
  const cx = 205, cy = 225; ctx.save(); ctx.beginPath(); ctx.rect(60, 115, 290, 220); ctx.clip(); ctx.fillStyle = '#100400'; ctx.fillRect(60, 115, 290, 220);
  ctx.globalCompositeOperation = 'lighter'; for (let i = 0; i < 60; i++) { const an = i / 60 * 2 * PI, br = 0.5 + 0.5 * (Math.sin(an * 3 + 1) > 0.3 ? 1 : 0.3); glowDot(cx + 70 * Math.cos(an), cy + 70 * Math.sin(an), 34, `rgba(255,${Math.round(120 + 60 * br)},40,${0.22 * br})`); } ctx.restore();
  txtC('FIRST REAL PICTURE (2022)', cx, 112, 17, '#ffcf33'); txtC('Event Horizon Telescope', cx, 360, 15, '#ffffff', 800);
  if (t > T_.TELE) { const k = fadeA(t, T_.TELE, t1); ctx.globalAlpha = k; card(400, 90, 260, 300, k); earthIcon(530, 240, 95, k);
    const pts = [[470, 190], [600, 210], [520, 300], [575, 280], [500, 230], [560, 170]]; ctx.strokeStyle = '#ffcf33'; ctx.lineWidth = 2;
    for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) { if (seg(t, T_.TELE + 0.3 + (i + j) * 0.1, T_.TELE + 0.6 + (i + j) * 0.1) <= 0) continue; ctx.beginPath(); ctx.moveTo(...pts[i]); ctx.lineTo(...pts[j]); ctx.stroke(); }
    pts.forEach(p => { ctx.fillStyle = '#ffffff'; ctx.beginPath(); ctx.arc(p[0], p[1], 5, 0, 2 * PI); ctx.fill(); }); txtC('ONE EARTH-SIZED TELESCOPE', 530, 112, 15, '#ffcf33'); }
  ctx.restore();
}
function sizeCompare(t, t0, t1) {
  if (t < t0 || t > t1) return; const a = fadeA(t, t0, t1); ctx.save(); card(40, 70, 380, 380, a); const cx = 230, cy = 270;
  const kM = seg(t, T_.MERC, T_.MERC + 0.8);
  if (kM > 0) { ctx.globalAlpha = a * kM; ctx.strokeStyle = '#9fb7d0'; ctx.setLineDash([6, 6]); ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(cx, cy, 150, 0, 2 * PI); ctx.stroke(); ctx.setLineDash([]); const ma = t * 0.6; ctx.fillStyle = '#c9b29a'; ctx.beginPath(); ctx.arc(cx + 150 * Math.cos(ma), cy + 150 * Math.sin(ma), 5, 0, 2 * PI); ctx.fill(); txtC("MERCURY'S ORBIT", cx, cy - 162, 14, '#9fb7d0', 800); }
  ctx.globalAlpha = a; bhIcon(cx, cy, 33 * seg(t, t0, t0 + 0.6, outBack), a); txtC('25 million km', cx, cy + 52, 15, '#ffffff', 800);
  if (t > T_.SUN18) { const ks = seg(t, T_.SUN18, T_.SUN18 + 0.4); ctx.globalAlpha = a * ks; sunIcon(cx + 80, cy - 40, 2.2, a * ks); arrow(cx + 140, cy - 80, cx + 86, cy - 44, '#ffd23f', 3); txtC('THE SUN', cx + 150, cy - 92, 14, '#ffd23f'); }
  ctx.globalAlpha = a; txtC('EVENT HORIZON', cx, 100, 18, '#ffcf33'); ctx.restore();
}
function biggest(t, t0, t1) {
  if (t < t0 || t > t1) return; const a = fadeA(t, t0, t1); ctx.save(); card(40, 70, 380, 380, a); ctx.beginPath(); roundRect(42, 72, 376, 376, 12); ctx.clip();
  const g = seg(t, T_.BIGGEST, T_.BIGGEST + 2.5, outQ); bhIcon(230, 270, lerp(6, 420, g), a); bhIcon(110, 120, 6, a); txtC('SGR A*', 110, 100, 13, '#ffffff', 800);
  ctx.globalAlpha = a * seg(t, T_.BIGGEST + 0.5, T_.BIGGEST + 1); txtC('BILLIONS OF SUNS', 230, 400, 26, '#ffcf33'); ctx.restore();
}
function clocks(t, t0, t1) {
  if (t < t0 || t > t1) return; const a = fadeA(t, t0, t1); ctx.save(); card(40, 90, 420, 250, a);
  const slow = seg(t, T_.CLOCK, T_.FREEZE + 2, lin), red = seg(t, T_.REDDER, T_.FREEZE + 1), fade = seg(t, T_.FREEZE + 0.6, T_.FREEZE + 2.6);
  const angY = (t - t0) * 2.2, angF = (t0 + 0.0) * 2.2 + (t - t0) * 2.2 * Math.pow(1 - slow, 3);
  const clock = (x, ang, col, lab, k = 1) => { ctx.globalAlpha = a * k; ctx.fillStyle = '#fffdf6'; ctx.strokeStyle = INK; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(x, 200, 52, 0, 2 * PI); ctx.fill(); ctx.stroke();
    for (let i = 0; i < 12; i++) { const q = i / 12 * 2 * PI; ctx.beginPath(); ctx.moveTo(x + 42 * Math.cos(q), 200 + 42 * Math.sin(q)); ctx.lineTo(x + 48 * Math.cos(q), 200 + 48 * Math.sin(q)); ctx.stroke(); }
    ctx.strokeStyle = col; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(x, 200); ctx.lineTo(x + 40 * Math.sin(ang), 200 - 40 * Math.cos(ang)); ctx.stroke(); txtC(lab, x, 122, 15, '#ffffff', 800); };
  clock(140, angY, '#ff5a4f', 'YOUR CLOCK');
  clock(360, angF, '#2f7fe0', 'SEEN FROM FAR AWAY', 1);
  // the faraway view of you: redder and fading
  ctx.globalAlpha = a * (1 - fade); const fx = 360, fy = 300; ctx.fillStyle = `rgb(${Math.round(lerp(240, 220, red))},${Math.round(lerp(240, 60, red))},${Math.round(lerp(250, 40, red))})`;
  ctx.beginPath(); ctx.arc(fx, fy - 14, 9, 0, 2 * PI); ctx.fill(); ctx.fillRect(fx - 4, fy - 6, 8, 22);
  ctx.globalAlpha = a; txtC(fade > 0.5 ? '...gone' : red > 0.3 ? 'redder & slower' : 'you', 250, 300, 16, red > 0.3 ? '#ff8a6a' : '#ffffff', 800); ctx.restore();
}
function noodle(t) {
  const k = bump(t, T_.SMALL - 0.3, T_.SMALL + 0.3, T_.GENTLE + 0.1); if (k <= 0) return;
  ctx.save(); ctx.globalAlpha = k; ctx.strokeStyle = 'rgba(255,255,255,.75)'; ctx.lineWidth = 8; ctx.setLineDash([18, 14]); ctx.beginPath(); roundRect(14, 14, W - 28, H - 28, 30); ctx.stroke(); ctx.setLineDash([]);
  txtC('IMAGINE: A SMALL BLACK HOLE', W / 2 - 80, 50, 22, '#ffffff'); ctx.restore();
  bigText('SPAGHETTIFICATION', W / 2 - 40, 130, t, T_.SPAG, T_.GENTLE, 46, '#ffcf33');
  if (t > T_.PULL && t < T_.NOODLE + 0.4) { const ah = fadeA(t, T_.PULL, T_.NOODLE + 0.4); ctx.save(); ctx.globalAlpha = ah; arrow(200, 250, 200, 440, '#ff5a4f', 8); txtC('FEET: PULLED HARDER', 200, 470, 18, '#ff5a4f');
    arrow(200, 230, 200, 160, '#7fe7ff', 4); txtC('HEAD', 200, 140, 16, '#7fe7ff'); ctx.restore(); }
}
function noExit(t, t0, t1) { if (t < t0 || t > t1) return; const a = fadeA(t, t0, t1); ctx.save(); ctx.globalAlpha = a; ctx.translate(780, 170); ctx.rotate(-0.06);
  ctx.fillStyle = '#c81e2a'; ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 5; ctx.beginPath(); roundRect(-110, -36, 220, 72, 12); ctx.fill(); ctx.stroke(); txtC('NO EXIT', 0, 0, 34, '#ffffff'); ctx.restore(); }
function checklist(t) {
  if (t < T_.NOTHING + 0.7 || t > T_.NEVER + 0.2) return; const a = fadeA(t, T_.NOTHING + 0.7, T_.NEVER + 0.2); ctx.save(); card(40, 120, 230, 170, a);
  [['NO WALL', T_.NOTHING + 0.9], ['NO FLASH', T_.NOFLASH], ['NO BUMP', T_.NOFLASH + 0.9]].forEach(([s, t0], i) => { if (t < t0) return; const k = seg(t, t0, t0 + 0.2); ctx.globalAlpha = a * k; txtC('✕', 75, 160 + i * 46, 28, '#ff5a4f'); txtC(s, 105, 160 + i * 46, 24, '#ffffff', 900, 'left'); });
  ctx.restore();
}
function swap(t, t0, t1) {
  if (t < t0 || t > t1) return; const a = fadeA(t, t0, t1); ctx.save(); card(40, 100, 380, 230, a);
  const k = seg(t, T_.SWAP + 0.6, T_.SWAP + 1.8); const x1 = lerp(130, 330, k), x2 = lerp(330, 130, k), arc = Math.sin(k * PI) * 50;
  const tile = (x, y, s, c) => { ctx.fillStyle = c; ctx.beginPath(); roundRect(x - 75, y - 28, 150, 56, 10); ctx.fill(); txtC(s, x, y, 26, '#ffffff'); };
  if (t < T_.CENTRE) { tile(x1, 180 - arc, 'SPACE', '#2f7fe0'); tile(x2, 180 + arc, 'TIME', '#e8413c'); txtC('⇄', 230, 296, 34, '#ffcf33'); }
  else { txtC('THE CENTRE', 230, 150, 30, '#ffcf33'); txtC('=', 230, 195, 34, '#ffffff'); txtC(t > T_.TOMORROW + 0.6 ? 'TOMORROW' : 'A MOMENT IN TIME', 230, 245, 30, '#7fe7ff'); }
  ctx.restore();
}
function errorBox(t, t0, t1) { if (t < t0 || t > t1) return; const s = seg(t, t0, t0 + 0.2, outBack) * (1 - seg(t, t1 - 0.2, t1));
  ctx.save(); ctx.translate(W / 2 - 40, 230); ctx.scale(s, s); ctx.fillStyle = '#e9ecf2'; ctx.strokeStyle = INK; ctx.lineWidth = 4; ctx.beginPath(); roundRect(-230, -90, 460, 180, 10); ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#2f5fd0'; ctx.fillRect(-228, -88, 456, 36); txtC('physics.exe', -150, -70, 18, '#ffffff', 800);
  ctx.fillStyle = '#ff3b3b'; ctx.beginPath(); ctx.arc(-170, 10, 26, 0, 2 * PI); ctx.fill(); txtC('!', -170, 10, 30, '#ffffff');
  ctx.font = `800 20px ${FONT}`; ctx.fillStyle = '#1c1630'; ctx.textAlign = 'left'; ctx.fillText('Physics has stopped working.', -128, -4); ctx.font = `600 16px ${FONT}`; ctx.fillText('Everything we know breaks here.', -128, 22);
  ctx.fillStyle = '#c9d0de'; ctx.fillRect(110, 46, 90, 30); ctx.strokeRect(110, 46, 90, 30); ctx.fillStyle = '#1c1630'; ctx.textAlign = 'center'; ctx.fillText('OK', 155, 62); ctx.restore(); }
function zeros(t, t0, t1) { if (t < t0 || t > t1) return; const a = fadeA(t, t0, t1); const s = '1' + ',000'.repeat(29); ctx.save(); ctx.globalAlpha = a;
  ctx.font = `900 46px ${FONT}`; const w = ctx.measureText(s).width; const x = lerp(W * 0.15, W * 0.85 - w, seg(t, t0 + 0.4, t1 - 0.3, lin)); ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.lineWidth = 8; ctx.strokeStyle = 'rgba(8,10,24,.95)'; ctx.strokeText(s, x, 230); ctx.fillStyle = '#ffffff'; ctx.fillText(s, x, 230);
  txtC('YEARS', W / 2 - 40, 300, 34, '#ffcf33'); ctx.restore(); }

// ---------------------------------------------------------------- HUD
const MARKS = [[1400, 'S2 ORBIT'], [14, 'DISK'], [1.5, 'PHOTON SPHERE'], [1, 'EVENT HORIZON']];
const gyR = r => 80 + 330 * (1 - Math.log(r) / Math.log(4000));
function hud(t) {
  const a = seg(t, T_.APPZ - 0.3, T_.APPZ + 0.4) * (1 - seg(t, T_.SINGT - 0.4, T_.SINGT)); if (a <= 0) return;
  ctx.save(); ctx.globalAlpha = a; const r = rReal(t), ins = t >= T_.XING;
  panel(880, 60, 66, 380, 0.6); ctx.fillStyle = 'rgba(255,255,255,.12)'; ctx.fillRect(904, 80, 18, 330);
  const g = ctx.createLinearGradient(0, 80, 0, 410); g.addColorStop(0, '#1d2a5a'); g.addColorStop(0.7, '#ff8a3d'); g.addColorStop(1, '#000000'); ctx.fillStyle = g; ctx.fillRect(904, 80, 18, 330);
  for (const [m, lab] of MARKS) { const y = gyR(m); ctx.fillStyle = '#ffcf33'; ctx.fillRect(898, y - 1, 30, 2); }
  const my = ins ? 410 + 18 * seg(t, T_.XING, T_.SINGT) : gyR(r); ctx.fillStyle = '#ff5a4f'; ctx.beginPath(); ctx.moveTo(898, my); ctx.lineTo(884, my - 9); ctx.lineTo(884, my + 9); ctx.fill();
  ctx.font = `800 11px ${FONT}`; ctx.fillStyle = '#ffffff'; ctx.textAlign = 'center'; ctx.fillText('FAR', 913, 72); ctx.fillText('EDGE', 913, 432);
  panel(664, 16, 206, 132);
  ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  if (!ins) {
    const nm = r > 100 ? 'APPROACH' : r > 2.6 ? 'ACCRETION DISK' : r > 1.2 ? 'PHOTON SPHERE' : 'EVENT HORIZON';
    ctx.fillStyle = '#7fe7ff'; ctx.font = `800 13px ${FONT}`; ctx.fillText(nm, 680, 34);
    ctx.fillStyle = '#ffffff'; ctx.font = `800 12px ${FONT}`; ctx.fillText('TO THE EDGE', 680, 52);
    ctx.font = `900 24px ${FONT}`; ctx.fillText(dist((r - 1) * 12.7e6), 680, 74);
    const beta = Math.min(0.999, Math.sqrt(1 / r)), td = 1 / (1 - 1 / r);
    ctx.font = `800 15px ${FONT}`; ctx.fillText('SPEED  ' + (beta * 100).toFixed(beta > 0.1 ? 0 : 1) + '% of light', 680, 102);
    ctx.fillStyle = td > 2 ? '#ffcf33' : '#ffffff'; ctx.fillText('YOUR 1s = ' + (td < 10 ? td.toFixed(td < 1.1 ? 3 : 1) : fmt(td)) + 's on Earth', 680, 126);
  } else {
    const left = Math.max(0, T_.SINGT - t);
    ctx.fillStyle = '#ff8a6a'; ctx.font = `800 13px ${FONT}`; ctx.fillText('INSIDE THE EVENT HORIZON', 680, 34);
    ctx.fillStyle = '#ffffff'; ctx.font = `800 12px ${FONT}`; ctx.fillText('TIME LEFT', 680, 56);
    const mk = bump(t, T_.MINUTE, T_.MINUTE + 0.3, T_.MINUTE + 3); ctx.fillStyle = mk > 0.05 || left < 10 ? '#ff5a4f' : '#ffffff'; ctx.font = `900 ${34 + 6 * mk}px ${FONT}`;
    ctx.fillText('0:' + String(Math.floor(left)).padStart(2, '0') + '.' + Math.floor((left % 1) * 10), 680, 88);
    ctx.font = `800 14px ${FONT}`; ctx.fillStyle = '#ffcf33'; ctx.fillText('WAY OUT:  NONE', 680, 124);
  }
  ctx.restore();
}

// ---------------------------------------------------------------- vertical Shorts overlay (hook title, big captions, end prompt)
function vText(s, x, y, size, col, w = 900, lw = 0.2) { ctx.font = `${w} ${size}px ${FONT}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round'; ctx.lineWidth = size * lw; ctx.strokeStyle = 'rgba(6,6,18,.96)'; ctx.strokeText(s, x, y); ctx.fillStyle = col; ctx.fillText(s, x, y); }
function vOverlay(t) {
  const P = VERT.find(p => t >= p.a - 0.05 && t <= p.b + 0.05); if (!P) return;
  const L = t - P.a, left = P.b - t;
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  // the part pill and the hook title (on screen from the very first frame)
  ctx.font = `900 30px ${FONT}`; const pill = 'FALLING INTO A BLACK HOLE  ·  PART ' + P.n, pw = ctx.measureText(pill).width + 44;
  ctx.fillStyle = 'rgba(255,90,79,.95)'; ctx.beginPath(); roundRect(540 - pw / 2, 140, pw, 52, 26); ctx.fill(); ctx.fillStyle = '#ffffff'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(pill, 540, 167);
  const sc = 1 + 0.12 * Math.max(0, 1 - L / 0.35) * Math.sin(L * 18);
  ctx.save(); ctx.translate(540, 300); ctx.scale(sc, sc); vText(P.l1, 0, -44, 66, '#ffffff'); vText(P.l2, 0, 40, 76, '#ffcf33'); ctx.restore();
  // the distance readout, big enough for a phone
  if (t > T_.APPZ && t < T_.SINGT) { let s1;
    if (t < T_.XING) { const r = rReal(t); s1 = dist((r - 1) * 12.7e6) + ' TO THE EDGE   \u00b7   ' + Math.round(Math.min(0.999, Math.sqrt(1 / r)) * 100) + '% LIGHT SPEED'; vText(s1, 540, 418, 32, '#7fe7ff', 800); }
    else { const left = Math.max(0, T_.SINGT - t); vText('INSIDE   \u00b7   TIME LEFT 0:' + String(Math.floor(left)).padStart(2, '0') + '.' + Math.floor((left % 1) * 10) + '   \u00b7   NO WAY OUT', 540, 418, 32, '#ff7a6a', 800); } }
  // big captions under the picture
  const c = CAPS.find(c => t >= c[0] && t < c[1]);
  if (c && t < P.b - 0.05) { const a = seg(t, c[0], c[0] + 0.08) * (1 - seg(t, c[1] - 0.08, c[1])); ctx.globalAlpha = a; ctx.font = `900 50px ${FONT}`;
    const lines = wrapLines(c[2], 860); lines.forEach((l, i) => vText(l, 520, 1250 + i * 62, 50, '#ffffff', 900, 0.22)); ctx.globalAlpha = 1; }
  // end prompt
  if (left < 2.4) { const k = seg(left, 2.4, 2.0); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(4,6,18,.78)'; ctx.beginPath(); roundRect(140, 1400, 800, P.next ? 140 : 100, 24); ctx.fill();
    if (P.next) { vText('PART ' + (P.n + 1) + ':  ' + P.next, 540, 1444, 40, '#ffcf33'); vText('FULL VIDEO  \u2193', 540, 1500, 32, '#ffffff'); }
    else vText('FULL VIDEO  \u2193', 540, 1450, 44, '#ffffff'); }
  ctx.restore();
}

// ---------------------------------------------------------------- bloom (cheap: blurred bright pass, added)
const bl = document.createElement('canvas'); bl.width = 480; bl.height = 270; const blx = bl.getContext('2d');
function bloomGrab() { blx.globalCompositeOperation = 'copy'; blx.filter = 'brightness(0.9) contrast(2.2) blur(6px)'; blx.drawImage(glc, 0, 0, bl.width, bl.height); blx.filter = 'none'; }
function bloom(k = 0.65) {
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = k; ctx.drawImage(bl, 0, 0, cv.width, cv.height); ctx.restore();
}

// ---------------------------------------------------------------- one frame
function frame(T) {
  const t = Math.min(T, END);
  if (VERT && bhRT.width !== 608) { bhRT.setSize(608, 1080); bl.width = 270; bl.height = 480; }
  if (glc.width !== cv.width || glc.height !== cv.height) R3.setSize(cv.width, cv.height, false);
  applyPose(astro, astroPose(t));
  camAt(t); setWorld(t);
  renderBH(t);
  R3.render(cpyScene, bhCam); bloomGrab();
  R3.autoClear = false; R3.clearDepth(); R3.render(scene, cam); R3.autoClear = true;
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(glc, 0, 0, cv.width, cv.height);
  bloom(t > T_.GET - 0.3 && t < T_.APP0 ? 0.35 : 0.6);
  if (VERT) { const g = ctx.createRadialGradient(540, 960, 400, 540, 960, 1150); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.5)'); ctx.fillStyle = g; ctx.fillRect(0, 0, 1080, 1920);
    ctx.setTransform(VSC, 0, 0, VSC, VOX, VOY); } else { ctx.setTransform(SC, 0, 0, SC, 0, 0); vign(0.45); }
  const hd = scr(headW(astro));
  // the hook and the intro
  bigText('WHAT IF YOU FELL', W / 2, 70, t, 0.05, T_.HERE - 0.2, 46, '#ffffff');
  bigText('INTO THIS?', W / 2, 128, t, 0.3, T_.HERE - 0.2, 60, '#ffcf33');
  galaxy(t, 1.6, T_.HERE - 0.1, 'map');
  label(t, T_.HERE + 0.3, T_.CANT - 0.2, 'SAGITTARIUS A*', '4,000,000 times heavier than the Sun', 40, 360, '#ff8a3d');
  if (t > T_.SHADOW - 0.2 && t < T_.WHAT - 0.2) { const b = bhScreen(), a = fadeA(t, T_.SHADOW - 0.2, T_.WHAT - 0.2); ctx.save(); ctx.globalAlpha = a; arrow(b[0] - 240, b[1] - 150, b[0] - 40, b[1] - 30, '#ffffff', 4); txtC('SHADOW', b[0] - 260, b[1] - 170, 24, '#ffffff');
    if (t > T_.GAS) { arrow(b[0] + 290, b[1] - 160, b[0] + 160, b[1] - 20, '#ffcf33', 4); txtC('GLOWING GAS', b[0] + 300, b[1] - 182, 24, '#ffcf33'); } ctx.restore(); }
  collapse(t, T_.WHAT - 0.1, T_.FELL - 0.1);
  if (t > T_.TITLE0 && t < T_.TITLE1 + 0.3) { const a = fadeA(t, T_.TITLE0, T_.TITLE1 + 0.3); ctx.save(); ctx.globalAlpha = a * 0.5; ctx.fillStyle = '#02040e'; ctx.fillRect(0, 0, W, H); ctx.restore(); }
  bigText('WHAT IF YOU FELL INTO', W / 2, 205, t, T_.TITLE0 + 0.05, T_.TITLE1 + 0.2, 44, '#ffffff');
  bigText('A BLACK HOLE?', W / 2, 268, t, T_.TITLE0 + 0.25, T_.TITLE1 + 0.2, 70, '#ffcf33');
  galaxy(t, T_.SOL - 0.2, T_.CHEAT - 0.05, 'trip');
  poofFx(scr(SHIP.position), t, T_.SHIP - 0.15);
  label(t, T_.SHIP + 0.3, T_.SUIT - 0.1, 'A SPACESHIP', 'a little bit faster than light (cheating)', 40, 360, '#7fe7ff');
  poofFx(hd, t, T_.SUIT - 0.05);
  label(t, T_.SUIT + 0.2, T_.GO - 0.1, 'THE MAGIC SUIT', 'unlimited air · uncrushable · fireproof · freezeproof', 40, 360, '#ff8a3d');
  if (t > T_.GO + 0.5 && t < T_.APP0 + 0.2) { const k = seg(t, T_.GO + 0.5, T_.APP0, x => clamp(x) * clamp(x)); ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = `rgba(200,225,255,${0.7 * k})`; ctx.lineCap = 'round';
    for (let i = 0; i < 120; i++) { const an = hash(i) * 2 * PI, r0 = 40 + 400 * ((hash(i * 3) + t * (0.6 + 2 * k)) % 1), len = 30 + 400 * k * hash(i * 5); ctx.lineWidth = 1 + 2 * hash(i * 7);
      ctx.beginPath(); ctx.moveTo(W / 2 + r0 * Math.cos(an), H / 2 + r0 * Math.sin(an)); ctx.lineTo(W / 2 + (r0 + len) * Math.cos(an), H / 2 + (r0 + len) * Math.sin(an)); ctx.stroke(); } ctx.restore(); }
  // the approach
  zoneCard(t, T_.APP0 + 0.5, T_.APPZ + 1.8, 'THE APPROACH', 'Sagittarius A*', '#7fe7ff');
  if (t > T_.VAC && t < T_.SUNBH - 0.1) { const a = fadeA(t, T_.VAC, T_.SUNBH - 0.1); ctx.save(); ctx.globalAlpha = a; card(40, 120, 240, 170, a); txtC('🧹', 160, 190, 60); txtC('NOT A VACUUM', 160, 260, 20, '#ffffff'); ctx.restore(); if (t > T_.VAC + 1.2) { ctx.save(); ctx.globalAlpha = a; ctx.strokeStyle = '#ff3b3b'; ctx.lineWidth = 12; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(100, 140); ctx.lineTo(220, 240); ctx.moveTo(220, 140); ctx.lineTo(100, 240); ctx.stroke(); ctx.restore(); } }
  sunToBH(t, T_.SUNBH - 0.1, T_.WORRY - 0.1);
  closest(t, T_.CLOSEST - 0.2, T_.BIG - 0.1);
  label(t, T_.BIG + 0.2, T_.LOOK - 0.3, '4,000,000 SUNS', 'of mass, in one place', 40, 360, '#ff8a3d');
  if (S2.visible && t < T_.CROSS) { const p = scr(S2.position); txtC('S2', p[0], p[1] - 40, 26, '#cfe3ff'); }
  label(t, T_.SIXTEEN, T_.CROSS - 0.2, 'STAR S2', 'one orbit every 16 years', 40, 360, '#cfe3ff');
  if (t > T_.KMS && t < T_.CROSS) { const a = fadeA(t, T_.KMS, T_.CROSS); ctx.save(); ctx.globalAlpha = a; txtC(fmt(7650 * seg(t, T_.KMS, T_.KMS + 1.5)) + ' km/s', W / 2 - 40, 120, 54, '#ffcf33'); ctx.restore(); }
  earthCross(t, T_.CROSS, T_.FALL + 0.5);
  label(t, T_.FREE, T_.DISK0 - 0.2, 'FREE FALL = WEIGHTLESS', 'you feel nothing at all', 40, 360, '#7bff9a');
  // the disk
  zoneCard(t, T_.DISK0, T_.DISKZ + 2.0, 'THE ACCRETION DISK', 'gas spinning near light speed', '#ff9a4a');
  if (t > T_.HOT && t < T_.QUASAR) bigText('MILLIONS OF °C', W / 2 - 40, 110, t, T_.HOT + 0.6, T_.QUASAR - 0.1, 50, '#ff8a3d');
  quasar(t, T_.QUASAR, T_.PICKY - 0.1); dimMeter(t, T_.PICKY, T_.STRANGE - 0.1);
  bentDiagram(t, T_.BENT, T_.BRIGHT - 0.1);
  if (t > T_.BRIGHT && t < T_.PIC - 0.1) { const a = fadeA(t, T_.BRIGHT, T_.PIC - 0.1); ctx.save(); ctx.globalAlpha = a; arrow(250, 360, 120, 300, '#ffffff', 5); txtC('COMING TOWARDS YOU', 170, 255, 19, '#ffcf33'); txtC('= BRIGHTER', 170, 280, 19, '#ffcf33');
    arrow(640, 300, 760, 360, '#9fb7d0', 3); txtC('GOING AWAY = DIMMER', 700, 270, 17, '#9fb7d0'); ctx.restore(); }
  ehtImage(t, T_.PIC, T_.EDGE - 0.1);
  sizeCompare(t, T_.EDGE, T_.NOTBIG - 0.1); biggest(t, T_.NOTBIG, T_.PS0 - 0.1);
  // the photon sphere
  zoneCard(t, T_.PS0, T_.PSZ + 1.8, 'THE PHOTON SPHERE', 'where light goes in circles', '#ffd27a');
  label(t, T_.LIGHTC, T_.THEORY - 0.1, 'LIGHT ORBITING', 'gravity bends it into a circle', 40, 360, '#ffd27a');
  if (ghost.root.visible) bubble('?!', hd, t, T_.HEAD + 0.3, T_.HALF - 0.1, { dy: -90, size: 34 });
  label(t, T_.HEAD, T_.HALF - 0.1, 'THE BACK OF YOUR OWN HEAD', 'light that went all the way around', 40, 360, '#ffd27a');
  if (t > T_.HALF && t < T_.TIME) bigText('HALF THE SKY IS BLACK', W / 2 - 60, 90, t, T_.HALF + 0.2, T_.TIME - 0.1, 34, '#ffffff');
  clocks(t, T_.WATCH - 0.1, T_.NOTHINGF - 0.1);
  noodle(t);
  if (t > T_.GENTLE && t < T_.THEN) bigText('PHEW', W / 2 - 40, 120, t, T_.GENTLE + 0.1, T_.ALLIN, 60, '#7bff9a');
  // the event horizon
  if (t > T_.XING - 0.15 && t < T_.XING + 2.6) zoneCard(t, T_.XING - 0.1, T_.XING + 2.6, 'THE EVENT HORIZON', 'the point of no return', '#ff5a4f');
  checklist(t); noExit(t, T_.NEVER, T_.BEHIND - 0.1);
  if (t > T_.BEHIND && t < T_.SWAP) label(t, T_.BEHIND + 0.4, T_.SWAP - 0.1, 'THE WHOLE UNIVERSE', 'squeezed into one bright circle', 40, 360, '#7fe7ff');
  swap(t, T_.SWAP, T_.MINUTE - 0.1);
  if (t > T_.MINUTE && t < T_.CLOSEC) bigText('< 1 MINUTE LEFT', W / 2 - 40, 110, t, T_.MINUTE + 0.2, T_.CLOSEC - 0.1, 50, '#ff5a4f');
  if (t > T_.SPAG2 && t < T_.SING) bigText('SPAGHETTI TIME', W / 2 - 40, 100, t, T_.SPAG2 + 0.8, T_.SING - 0.1, 44, '#ffcf33');
  bigText('THE SINGULARITY', W / 2 - 40, 90, t, T_.SING + 0.2, T_.PHYS + 0.5, 50, '#ffffff');
  errorBox(t, T_.PHYS + 0.4, T_.NEXTQ - 0.1);
  bigText('???', W / 2 - 40, 230, t, T_.NEXTQ + 0.1, T_.EVAP0 - 0.2, 110, '#ffcf33');
  // evaporating: Hawking sparkles leaking off the edge
  if (t > T_.EVAP0 && t < T_.NEXT + 1) { const b = bhScreen(), a = fadeA(t, T_.EVAP0, T_.NEXT + 1, 0.6); ctx.save(); ctx.globalAlpha = a;
    for (let i = 0; i < 60; i++) { const ph = (t * (0.15 + 0.1 * hash(i)) + hash(i * 3)) % 1, an = hash(i * 7) * 2 * PI, r = 60 + 260 * ph; glowDot(b[0] + r * Math.cos(an), b[1] + r * Math.sin(an) * 0.8, 6 + 6 * hash(i), 'rgba(190,220,255,1)', 1 - ph); } ctx.restore(); }
  label(t, T_.EVAP + 0.1, T_.POWER - 0.1, 'HAWKING RADIATION', 'black holes slowly leak away', 40, 360, '#7fe7ff');
  if (t > T_.POWER && t < T_.ZEROS) { ctx.save(); const a = fadeA(t, T_.POWER, T_.ZEROS); ctx.globalAlpha = a; txtC('10', W / 2 - 70, 230, 120, '#ffffff'); txtC('87', W / 2 + 40, 180, 60, '#ffcf33'); txtC('YEARS', W / 2 - 40, 320, 40, '#ffffff'); ctx.restore(); }
  zeros(t, T_.ZEROS, T_.NEXT - 0.1);
  // the end card
  if (t > T_.NEXT) { ctx.fillStyle = `rgba(2,4,14,${0.55 * seg(t, T_.NEXT, T_.NEXT + 0.5)})`; ctx.fillRect(0, 0, W, H); }
  bigText('WHAT SHOULD WE FALL INTO NEXT?', W / 2, 140, t, T_.NEXT + 0.1, END + 1, 40, '#ffcf33');
  for (const [i, s] of [[0, 'A VOLCANO?'], [1, 'THE SUN?'], [2, 'A NEUTRON STAR?']]) bigText(s, W / 2 + (i - 1) * 290, 245, t, T_.NEXT + 0.5 + i * 0.3, END + 1, 30, ['#ff8a65', '#ffd23f', '#b388ff'][i]);
  bigText('TELL ME IN THE COMMENTS', W / 2, 350, t, T_.COMM, END + 1, 30, '#ffffff');
  if (!VERT) hud(t);
  if (VERT) vOverlay(t); else caption(t);
  if (t < 0.12) { ctx.fillStyle = `rgba(0,0,0,${1 - t / 0.12})`; ctx.fillRect(0, 0, W, H); }
  if (t > END - 0.8) { ctx.fillStyle = `rgba(0,0,0,${seg(t, END - 0.8, END)})`; ctx.fillRect(0, 0, W, H); }
}

//@SOUND
Object.assign(SFX, {
  whomp: T => { tone(T, 90, 0.9, { f2: 40, gain: 0.45 }); noise(T, 0.6, { type: 'lowpass', f: 400, f2: 120, gain: 0.25, a: 0.08 }); },
  boom: T => { tone(T, 60, 2.2, { f2: 28, gain: 0.6 }); noise(T, 1.4, { type: 'lowpass', f: 900, f2: 150, gain: 0.45 }); },
  rumble: (T, dur = 2) => { noise(T, dur, { type: 'lowpass', f: 160, gain: 0.35, a: dur * 0.3 }); tone(T, 45, dur, { gain: 0.25, a: dur * 0.3 }); },
  swoosh: (T, dur = 0.6) => noise(T, dur, { f: 600, f2: 3000, q: 1.0, gain: 0.18, a: dur * 0.5 }),
  inhale: (T, dur = 0.8) => noise(T, dur, { f: 900, f2: 2400, q: 1.5, gain: 0.08, a: dur * 0.7 }),
  shiver: T => { for (let k = 0; k < 0.8; k += 0.08) tone(T + k, 300 + 40 * Math.sin(k * 40), 0.07, { type: 'triangle', gain: 0.04 }); },
  fizz: T => noise(T, 1.2, { type: 'highpass', f: 3000, gain: 0.08, a: 0.2 }),
  shimmer: (T, dur = 2) => { for (let k = 0, i = 0; k < dur; k += 0.12, i++) tone(T + k, [1047, 1319, 1568, 2093][i % 4], 0.6, { type: 'triangle', gain: 0.025 }); },
});
function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => fn(T0 + t, ...a);
  liveVO(T0);
  // ---- music and the hum of space
  at(0, pad, 41, END - 2, { gain: 0.06, a: 3, r: 3, lp: 160, type: 'sawtooth' });
  at(0, pad, 82.4, END - 2, { gain: 0.025, a: 4, r: 3, lp: 400 });
  wonder(T0, 0.2, T_.WHAT, 0.75, true);
  at(0.05, SFX.boomLow); at(T_.HERE, SFX.shimmerUp, 1.4);
  drone(T0, T_.WHAT, T_.FELL, 0.6);
  at(T_.TITLE0, SFX.boomLow); at(T_.TITLE0, SFX.shimmerUp, 1.2);
  wonder(T0, T_.GET, T_.GO, 0.8);
  sneak(T0, T_.CHEAT, T_.GO, 0.55, 100);
  wonder(T0, T_.APP0 + 0.5, T_.DISK0, 0.7, true);
  wonder(T0, T_.DISK0 + 0.2, T_.PS0, 0.75);
  drone(T0, T_.PS0, T_.XING, 0.8); wonder(T0, T_.PS0, T_.SMALL, 0.45, true);
  drone(T0, T_.XING, T_.SINGT, 1.2); at(T_.XING, pad, 30, T_.SINGT - T_.XING, { gain: 0.09, a: 1, r: 0.5, lp: 120, type: 'sawtooth' });
  for (let k = T_.CLOSEC; k < T_.SINGT; k += 0.5) at(k, tone, 60 + (k - T_.CLOSEC) * 40, 0.4, { type: 'sawtooth', gain: 0.03, lp: 800 });
  wonder(T0, T_.EVAP0, T_.NEXT, 0.6, true);
  music(T0, T_.NEXT + 0.1, END - 0.3, 0.7, 108);
  // ---- moments
  at(T_.SHADOW, SFX.whomp); at(T_.FUEL + 0.3, tone, 300, 1.2, { f2: 180, type: 'triangle', gain: 0.08 });
  at(T_.COLL + 0.2, tone, 400, 0.8, { f2: 50, type: 'sawtooth', gain: 0.12, lp: 1200 }); at(T_.SQUEEZE, SFX.boom); at(T_.STRONG, SFX.whomp);
  at(T_.SOL, SFX.whoosh, 1.0, false); for (let k = 0; k < 8; k++) at(T_.SOL + 0.5 + k * 0.6, SFX.tick);
  at(T_.SHIP - 0.15, SFX.poof); at(T_.SHIP + 0.1, SFX.ding2); at(T_.SUIT - 0.05, SFX.poof); at(T_.SUIT + 0.2, SFX.zip); at(T_.AIR + 0.2, SFX.inhale, 0.8);
  at(T_.GO, SFX.click2); at(T_.GO + 0.4, SFX.rumble, 2.0); at(T_.GO + 1.2, SFX.whoosh, 2.5, false); at(T_.APP0 - 0.6, SFX.whoosh, 0.8, true); at(T_.APP0, SFX.boomLow);
  at(T_.APP0 + 0.5, SFX.swoosh, 0.6); at(T_.VAC + 1.2, SFX.buzzer);
  at(T_.SAME, tone, 500, 0.7, { f2: 120, type: 'triangle', gain: 0.1 }); at(T_.COLD + 0.3, SFX.shiver);
  at(T_.FAR, SFX.thud); at(T_.LOOK - 1.2, SFX.whoosh, 2.2, false); at(T_.KMS, SFX.shimmerUp, 1.2);
  for (let k = 0; k < 3; k++) at(T_.CROSS + 0.4 + k * 2.2, SFX.whoosh, 0.6, true);
  at(T_.FEEL, SFX.snore);
  at(T_.DISK0, SFX.swoosh, 0.6); at(T_.DISK0 + 0.2, SFX.boomLow); at(T_.HOT, SFX.fizz); at(T_.QUASAR, SFX.shimmerUp, 1.0); at(T_.PICKY + 0.5, SFX.munch, 0.6);
  at(T_.DOESNT + 0.3, SFX.whoosh, 1.8, false); at(T_.PIC, SFX.click2); at(T_.PIC + 0.1, SFX.ding2); at(T_.SUN18, SFX.pop); at(T_.BIGGEST, SFX.rumble, 2.5);
  at(T_.PS0, SFX.swoosh, 0.6); at(T_.PS0 + 0.2, SFX.boomLow); at(T_.LIGHTC, SFX.shimmer, 2.0); at(T_.HEAD + 0.3, SFX.gasp);
  for (let k = 0; k < 10; k++) at(T_.CLOCK + k * (0.4 + k * 0.1), SFX.tick);
  at(T_.SMALL - 0.2, SFX.shimmerUp, 0.8); at(T_.NOODLE, SFX.stretchS, 1.8); at(T_.GENTLE, SFX.poof); at(T_.GENTLE + 0.1, SFX.boing);
  at(T_.THEN, SFX.inhale, 0.8); at(T_.XING - 0.1, SFX.whomp); at(T_.XING, tone, 60, 2.5, { f2: 30, gain: 0.25 });
  at(T_.NOTHING + 0.9, SFX.buzzer); at(T_.NOFLASH, SFX.buzzer); at(T_.NOFLASH + 0.9, SFX.buzzer); at(T_.NEVER, SFX.bonk);
  at(T_.BEHIND, SFX.whoosh, 3.0, false); at(T_.SWAP + 0.6, SFX.swoosh, 0.8); at(T_.TOMORROW + 0.6, SFX.ding2);
  at(T_.MINUTE, SFX.sting); at(T_.SPAG2, SFX.stretchS, 2.5); at(T_.SING, SFX.boom); at(T_.SINGT, SFX.boomLow);
  at(T_.PHYS + 0.4, tone, 880, 0.25, { type: 'square', gain: 0.06, lp: 3000 }); at(T_.PHYS + 0.7, tone, 660, 0.35, { type: 'square', gain: 0.06, lp: 3000 });
  at(T_.NEXTQ + 0.1, SFX.boing);
  at(T_.EVAP0, SFX.shimmer, 2.0); at(T_.POWER, SFX.ding2); at(T_.ZEROS, SFX.drumroll, 2.4);
  at(T_.NEXT, SFX.fanfare);
}
