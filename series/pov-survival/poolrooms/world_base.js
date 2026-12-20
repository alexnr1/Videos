// ---------------------------------------------------------------- Poolrooms: the 3D world (three.js + bloom + reflections + caustics, all built in code)
const $ = id => document.getElementById(id);
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const eo = x => 1 - Math.pow(1 - clamp(x), 3), eio = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const back = x => { x = clamp(x); const c = 2.2; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const S = Math.sin, C = Math.cos, PI = Math.PI, lerp = (a, b, k) => a + (b - a) * k;
const pulse = (t, t0, a = 0.04, d = 0.22) => t < t0 - a ? 0 : t < t0 ? (t - t0 + a) / a : Math.exp(-(t - t0) / d);
const win = (t, a, b, f = 0.15) => clamp((t - a) / f) * clamp((b - t) / f);
let SEED = 1234567; const rnd = () => { SEED = (SEED * 16807) % 2147483647; return (SEED - 1) / 2147483646; };
const V = (x, y, z) => new THREE.Vector3(x, y, z);

const GLW = 720, GLH = 1280;
const R = new THREE.WebGLRenderer({ canvas: $('gl'), antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
R.setPixelRatio(1); R.setSize(GLW, GLH, false); R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.0;
ADD.RectAreaLightUniformsLib.init();
const SC = new THREE.Scene(); const FOG = new THREE.FogExp2(0x06121a, 0.035); SC.fog = FOG; SC.background = new THREE.Color(0x05080c);
const CAM = new THREE.PerspectiveCamera(70, GLW / GLH, 0.03, 300); SC.add(CAM); CAM.layers.enable(1);
{ const pm = new THREE.PMREMGenerator(R); SC.environment = pm.fromScene(new ADD.RoomEnvironment(), 0.04).texture; SC.environmentIntensity = 0.22; }

// ---------------------------------------------------------------- canvas textures (tiles drawn in code: colour, normal, roughness)
function mkTex(c, srgb = true, rep = 1) { const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.repeat.set(rep, rep); return t; }
function canvas(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
// one texture = 1 m x 1 m of tiles; returns {map, normalMap, roughnessMap}
function tileSet({ n = 6, size = 512, base = [232, 234, 228], vary = 10, grout = '#8e9a98', grime = 0.25, seed = 7, accent = null, accentEvery = 0 }) {
  SEED = seed; const col = canvas(size, size), hc = canvas(size, size), rc = canvas(size, size);
  const g = col.getContext('2d'), h = hc.getContext('2d'), r = rc.getContext('2d'), ts = size / n, gw = Math.max(3, size / 110);
  g.fillStyle = grout; g.fillRect(0, 0, size, size); h.fillStyle = '#000'; h.fillRect(0, 0, size, size); r.fillStyle = 'rgb(0,215,0)'; r.fillRect(0, 0, size, size);
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
    const x = i * ts + gw / 2, y = j * ts + gw / 2, s = ts - gw; let [cr, cg, cb] = (accent && accentEvery && (i + j * 3) % accentEvery === 0) ? accent : base;
    const k = (rnd() - 0.5) * vary; cr += k; cg += k + (rnd() - 0.5) * 3; cb += k + (rnd() - 0.5) * 4;
    const gr = g.createLinearGradient(x, y, x + s, y + s); gr.addColorStop(0, `rgb(${cr + 6 | 0},${cg + 6 | 0},${cb + 6 | 0})`); gr.addColorStop(1, `rgb(${cr - 8 | 0},${cg - 8 | 0},${cb - 7 | 0})`);
    g.fillStyle = gr; g.fillRect(x, y, s, s);
    // height: bevelled tile
    for (let b = 0; b < 4; b++) { const v = 120 + b * 40; h.fillStyle = `rgb(${v},${v},${v})`; h.fillRect(x + b, y + b, s - 2 * b, s - 2 * b); }
    const rv = 30 + rnd() * 35 | 0; r.fillStyle = `rgb(0,${rv},0)`; r.fillRect(x + 2, y + 2, s - 4, s - 4);
    if (rnd() < 0.07) { g.strokeStyle = 'rgba(60,60,50,.35)'; g.lineWidth = 1.2; g.beginPath(); let px = x + rnd() * s, py = y; g.moveTo(px, py); for (let q = 0; q < 5; q++) { px += (rnd() - 0.5) * s * 0.4; py += s / 5; g.lineTo(px, py); } g.stroke(); }
  }
  // grime: soft stains collected along grout + random blotches
  for (let q = 0; q < 60 * grime; q++) { const x = rnd() * size, y = rnd() * size, rr = 10 + rnd() * size * 0.12; const gr = g.createRadialGradient(x, y, 0, x, y, rr);
    gr.addColorStop(0, `rgba(${110 + rnd() * 40 | 0},${110 + rnd() * 30 | 0},${80 + rnd() * 20 | 0},${0.10 + rnd() * 0.1})`); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(x - rr, y - rr, rr * 2, rr * 2); }
  // normal map from height (sobel)
  const hd = h.getImageData(0, 0, size, size).data, nc = canvas(size, size), nx = nc.getContext('2d'), nim = nx.createImageData(size, size), H = (x, y) => hd[(((y + size) % size) * size + ((x + size) % size)) * 4] / 255;
  for (let y = 0; y < size; y++) for (let x = 0; x < size; x++) { const dx = (H(x + 1, y) - H(x - 1, y)) * 2.2, dy = (H(x, y + 1) - H(x, y - 1)) * 2.2, l = Math.hypot(dx, dy, 1), o = (y * size + x) * 4;
    nim.data[o] = (-dx / l * 0.5 + 0.5) * 255; nim.data[o + 1] = (dy / l * 0.5 + 0.5) * 255; nim.data[o + 2] = (1 / l * 0.5 + 0.5) * 255; nim.data[o + 3] = 255; }
  nx.putImageData(nim, 0, 0);
  return { map: mkTex(col), normalMap: mkTex(nc, false), roughnessMap: mkTex(rc, false) };
}
const TS = {
  wall: tileSet({ n: 6, base: [226, 230, 222], grime: 0.35, seed: 11 }),
  floor: tileSet({ n: 5, base: [214, 220, 214], grime: 0.8, seed: 23, grout: '#7a8682' }),
  pool: tileSet({ n: 6, base: [150, 210, 214], vary: 14, grime: 0.2, seed: 31, grout: '#6a9a9c', accent: [110, 180, 196], accentEvery: 7 }),
  ceil: tileSet({ n: 3, base: [200, 204, 200], vary: 6, grime: 0.5, seed: 41, grout: '#7a7e7a' }),
};
function tileMat(set, o = {}) { return new THREE.MeshStandardMaterial(Object.assign({ map: set.map, normalMap: set.normalMap, roughnessMap: set.roughnessMap, roughness: 1, metalness: 0, normalScale: new THREE.Vector2(0.7, 0.7) }, o)); }
const MAT = {
  wall: tileMat(TS.wall), floor: tileMat(TS.floor), pool: tileMat(TS.pool), ceil: tileMat(TS.ceil),
  dark: new THREE.MeshStandardMaterial({ color: 0x0a0e10, roughness: 0.9 }),
  wallDark: tileMat(TS.wall, { color: 0x1c2224 }), black: new THREE.MeshBasicMaterial({ color: 0x000000 }),
  steel: new THREE.MeshStandardMaterial({ color: 0xd0d6da, roughness: 0.18, metalness: 1 }),
  panel: new THREE.MeshBasicMaterial({ color: new THREE.Color(1, 1, 1).multiplyScalar(4.0) }),
  panelOff: new THREE.MeshStandardMaterial({ color: 0x40464a, roughness: 0.5 }),
  ulight: new THREE.MeshBasicMaterial({ color: new THREE.Color(0.5, 1, 1).multiplyScalar(5) }),
};

// box with UVs in metres on every face (so tiles keep their size)
function tbox(w, h, d, mat, x = 0, y = 0, z = 0, par = SC) {
  const g = new THREE.BoxGeometry(w, h, d), uv = g.attributes.uv, dims = [[d, h], [d, h], [w, d], [w, d], [w, h], [w, h]];
  for (let f = 0; f < 6; f++) for (let k = 0; k < 4; k++) { const i = f * 4 + k; uv.setXY(i, uv.getX(i) * dims[f][0], uv.getY(i) * dims[f][1]); }
  const m = new THREE.Mesh(g, mat); m.position.set(x, y, z); par.add(m); return m;
}
function grp(par = SC, x = 0, y = 0, z = 0) { const g = new THREE.Group(); g.position.set(x, y, z); par.add(g); return g; }
// soft contact shadow strip (fake AO) laid on a surface
const AOTEX = (() => { const c = canvas(4, 64), g = c.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 64); gr.addColorStop(0, 'rgba(0,0,0,1)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, 4, 64); return mkTex(c, false); })();
const AOM = new THREE.MeshBasicMaterial({ map: AOTEX, transparent: true, opacity: 0.55, depthWrite: false, color: 0x000000, alphaMap: AOTEX });
AOM.map = null; AOTEX.wrapS = AOTEX.wrapT = THREE.ClampToEdgeWrapping;
function ao(len, wid, x, y, z, ry = 0, rx = -PI / 2, o = 0.55) { const m = new THREE.Mesh(new THREE.PlaneGeometry(len, wid), AOM.clone()); m.material.opacity = o; m.position.set(x, y, z); m.rotation.set(rx, ry, 0, 'YXZ'); SC.add(m); m.renderOrder = 1; return m; }

// ---------------------------------------------------------------- water: reflector + ripples + fresnel + depth tint (custom shader)
const WATER_SHADER = {
  name: 'PoolWater',
  uniforms: Object.assign({}, THREE.UniformsLib.fog, { color: { value: null }, tDiffuse: { value: null }, textureMatrix: { value: null }, time: { value: 0 },
    shallow: { value: new THREE.Color(0.10, 0.32, 0.34) }, deep: { value: new THREE.Color(0.0, 0.16, 0.22) }, dark: { value: new THREE.Color(0.0, 0.005, 0.01) },
    pools: { value: [new THREE.Vector4(-4, -46, 4, 0), new THREE.Vector4(0, 0, 0, 0), new THREE.Vector4(0, 0, 0, 0), new THREE.Vector4(0, 0, 0, 0)] },
    darks: { value: [new THREE.Vector4(8, -27, 30, -15), new THREE.Vector4(0, 0, 0, 0)] }, rip: { value: 1.0 }, glowAmt: { value: 1.0 }, mirror: { value: 0.55 } }),
  vertexShader: `uniform mat4 textureMatrix; varying vec4 vUv; varying vec3 vW;
    #include <common>
    #include <fog_pars_vertex>
    void main(){ vUv = textureMatrix * vec4(position,1.0); vec4 wp = modelMatrix*vec4(position,1.0); vW = wp.xyz; vec4 mvPosition = viewMatrix*wp; gl_Position = projectionMatrix*mvPosition;
    #include <fog_vertex>
    }`,
  fragmentShader: `uniform sampler2D tDiffuse; uniform float time, rip, glowAmt, mirror; uniform vec3 shallow, deep, dark; uniform vec4 pools[4]; uniform vec4 darks[2]; varying vec4 vUv; varying vec3 vW;
    #include <common>
    #include <fog_pars_fragment>
    float inR(vec4 r, vec2 p, float soft){ vec2 a = smoothstep(r.xy - soft, r.xy + soft, p) * (1.0 - smoothstep(r.zw - soft, r.zw + soft, p)); return a.x*a.y; }
    vec2 wav(vec2 p, float t){ vec2 n = vec2(0.0);
      n += vec2(cos(p.x*1.7 + t*1.1 + p.y*0.6), sin(p.y*1.9 - t*0.9 + p.x*0.4)) * 0.5;
      n += vec2(cos(p.x*4.3 - t*1.7 + p.y*2.1), sin(p.y*3.7 + t*1.5 - p.x*1.3)) * 0.25;
      n += vec2(sin(p.x*9.1 + p.y*7.3 + t*2.3), cos(p.y*8.7 - p.x*6.1 - t*2.7)) * 0.10;
      return n; }
    void main(){
      vec2 n = wav(vW.xz, time) * rip;
      vec3 N = normalize(vec3(n.x*0.06, 1.0, n.y*0.06));
      vec3 Vv = normalize(cameraPosition - vW);
      float fres = 0.04 + 0.96*pow(1.0 - max(dot(N, Vv), 0.0), 5.0);
      vec4 uv = vUv; uv.xy += n * 0.012 * uv.w;
      vec3 refl = texture2DProj(tDiffuse, uv).rgb;
      float dp = 0.0; for (int i=0;i<4;i++) dp = max(dp, inR(vec4(pools[i].xy, pools[i].zw), vW.xz, 0.12));
      float dk = 0.0; for (int i=0;i<2;i++) dk = max(dk, inR(darks[i], vW.xz, 0.45));
      vec3 body = mix(shallow, deep, dp); body = mix(body, dark, dk);
      float a = mix(mix(0.30, 0.55, dp), 0.97, dk);
      float rk = mix(mix(mirror, 1.0, fres), 0.08 + fres*0.7, dk);
      vec3 col = body*(1.0-rk)*glowAmt + refl*rk;
      gl_FragColor = vec4(col, clamp(a + fres*0.6 + max(mirror - 0.55, 0.0)*1.6*(1.0-dk), 0.0, 1.0));
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
      #include <fog_fragment>
    }`,
};
const WATERS = [];
function water(w, d, x, y, z, pools = [], darks = []) {
  const m = new ADD.Reflector(new THREE.PlaneGeometry(w, d), { textureWidth: GLW / 2, textureHeight: GLH / 2, clipBias: 0.003, shader: WATER_SHADER, multisample: 0 });
  m.material.transparent = true; m.material.fog = true; m.material.depthWrite = false; m.rotation.x = -PI / 2; m.position.set(x, y, z); m.renderOrder = 2; SC.add(m);
  m.camera.layers.set(0); m.camera.layers.enable(2);   // layer 1 = only seen directly, layer 2 = only in the reflection
  const U = m.material.uniforms; U.pools.value = [0, 1, 2, 3].map(i => pools[i] ? new THREE.Vector4(...pools[i]) : new THREE.Vector4(0, 0, 0, 0));
  U.darks.value = [0, 1].map(i => darks[i] ? new THREE.Vector4(...darks[i]) : new THREE.Vector4(0, 0, 0, 0));
  U.shallow.value = U.shallow.value.clone(); U.deep.value = U.deep.value.clone(); WATERS.push(m); return m;
}
// caustics: additive shader plane on underwater floors
const CAUS = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: true,
  uniforms: Object.assign({}, THREE.UniformsLib.fog, { time: { value: 0 }, amt: { value: 1 }, tint: { value: new THREE.Color(0.55, 1.0, 1.0) } }),
  vertexShader: `varying vec3 vW;
    #include <common>
    #include <fog_pars_vertex>
    void main(){ vec4 wp = modelMatrix*vec4(position,1.0); vW = wp.xyz; vec4 mvPosition = viewMatrix*wp; gl_Position = projectionMatrix*mvPosition;
    #include <fog_vertex>
    }`,
  fragmentShader: `uniform float time, amt; uniform vec3 tint; varying vec3 vW;
    #include <common>
    #include <fog_pars_fragment>
    float caus(vec2 p, float t){ vec2 i = p; float c = 1.0; float inten = .005;
      for (int n = 0; n < 4; n++){ float tt = t * (1.0 - (3.5 / float(n+1))); i = p + vec2(cos(tt - i.x) + sin(tt + i.y), sin(tt - i.y) + cos(tt + i.x)); c += 1.0/length(vec2(p.x / (sin(i.x+tt)/inten), p.y / (cos(i.y+tt)/inten))); }
      c /= 4.0; c = 1.17 - pow(c, 1.4); return pow(abs(c), 8.0); }
    void main(){ vec2 p = vW.xz * 1.3; float c = caus(mod(p, 6.2831853) - 250.0, time*0.6);
      gl_FragColor = vec4(tint * clamp(c, 0.0, 1.5) * amt * 0.55, 1.0);
      #include <fog_fragment>
    }` });
function caustic(w, d, x, y, z) { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), CAUS); m.rotation.x = -PI / 2; m.position.set(x, y, z); m.renderOrder = 1; SC.add(m); return m; }

