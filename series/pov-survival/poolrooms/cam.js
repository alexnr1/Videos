// ---------------------------------------------------------------- camera + per-frame world state
let SHK = 0;
function look(px, py, pz, tx, ty, tz, fov = 70, t = 0, roll = 0) {
  const sx = SHK * 0.004 * (S(t * 61) + S(t * 37) * 0.5), sy = SHK * 0.004 * (C(t * 53) + S(t * 29) * 0.5);
  const hx = S(t * 0.9) * 0.012 + S(t * 2.1) * 0.006, hy = S(t * 1.3) * 0.01;
  CAM.position.set(px + sx, py + sy + hy, pz); CAM.lookAt(tx + hx * 10, ty + hy * 8, tz); CAM.rotateZ(roll + S(t * 0.7) * 0.004); CAM.fov = fov; CAM.updateProjectionMatrix();
}
function setTime(t) { WATERS.forEach(w => w.material.uniforms.time.value = t); CAUS.uniforms.time.value = t; LENS.uniforms.time.value = t; UNDER.material.uniforms.time.value = t; }
const MOODS = {
  A: { fog: 0x061219, dens: 0.032, hemi: 0.25, rect: 7, ul: 9, env: 0.18, bloom: 0.5, exp: 1.0 },
  B: { fog: 0x050e14, dens: 0.03, hemi: 0.2, rect: 7, ul: 0, env: 0.15, bloom: 0.5, exp: 1.0 },
  C: { fog: 0x040c12, dens: 0.03, hemi: 0.08, rect: 7, ul: 10, env: 0.08, bloom: 0.55, exp: 1.0 },
  D: { fog: 0x03080c, dens: 0.03, hemi: 0.08, rect: 8, ul: 10, env: 0.08, bloom: 0.45, exp: 0.95 },
  E: { fog: 0x1a1612, dens: 0.014, hemi: 0.35, rect: 4, ul: 3, env: 0.25, bloom: 0.45, exp: 0.76, warm: 22, sun: 1.3 },
  U: { fog: 0x0a5a66, dens: 0.11, hemi: 0.6, rect: 4, ul: 12, env: 0.3, bloom: 0.7, exp: 1.0 },
};
let AREA = 'A';
function mood(area, o = {}, fx = 0, fz = 0, t = 0) {
  AREA = area; o = Object.assign({ warm: 0, sun: 0 }, MOODS[area], o);
  FOG.color.set(o.fog); FOG.density = o.dens; HEMI.intensity = o.hemi; SC.environmentIntensity = o.env; BLOOM.strength = o.bloom; R.toneMappingExposure = o.exp;
  WARM.intensity = o.warm; SUN.intensity = o.sun; lightRig(o.zone || area, fx, fz, t, o.rect, o.ul);
}
function resetWorld() {
  WATER_B.material.uniforms.mirror.value = 0.8; WATER_D.material.uniforms.mirror.value = 0.8;
  LG.root.visible = false; FACE.visible = false; UNDER.visible = false; BUB.visible = false; WATERS.forEach(w => w.visible = true); PANEL_FN = null; SHK = 0;
  LENS.uniforms.red.value = 0; LENS.uniforms.blk.value = 0;
}
