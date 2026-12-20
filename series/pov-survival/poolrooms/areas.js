// ---------------------------------------------------------------- lights: 4 area lights + 3 pool lights follow the camera, snapping to the nearest lit fixtures
const HEMI = new THREE.HemisphereLight(0x8ab8c8, 0x203038, 0.35); SC.add(HEMI);
const RECTS = [0, 1, 2, 3].map(() => { const l = new THREE.RectAreaLight(0xe8f4ff, 6, 2.4, 0.6); l.rotation.x = -PI / 2; SC.add(l); return l; });
const ULS = [0, 1, 2].map(() => { const l = new THREE.PointLight(0x40e0ff, 8, 14, 1.6); SC.add(l); return l; });
const WARM = new THREE.PointLight(0xffc888, 0, 18, 1.6); SC.add(WARM);
const SUN = new THREE.DirectionalLight(0xffd8a8, 0); SUN.position.set(30, 20, 10); SC.add(SUN); SC.add(SUN.target);
const PANELS = [], ULIGHTS = [];
function panel(x, y, z, area, dead = 0.12, w = 2.4, d = 0.6) {
  const p = new THREE.Mesh(new THREE.PlaneGeometry(w, d), MAT.panel); p.rotation.x = PI / 2; p.position.set(x, y - 0.012, z); SC.add(p);
  tbox(w + 0.14, 0.05, d + 0.14, MAT.panelOff, x, y + 0.01, z);
  const r = rnd(); PANELS.push({ m: p, x, y, z, w, d, area, base: r < dead ? 0 : r < dead + 0.06 ? 2 : 1, ph: rnd() * 50 });
}
function ulight(x, y, z, ry, area) { const u = new THREE.Mesh(new THREE.CircleGeometry(0.16, 20), MAT.ulight); u.position.set(x, y, z); u.rotation.y = ry; SC.add(u); ULIGHTS.push({ m: u, x, y, z, area }); }
let PANEL_FN = null;   // optional (panel, t) -> 0..1 override (lights dying)
function lightRig(area, fx, fz, t, rectI = 6, ulI = 8) {
  const on = []; for (const p of PANELS) { if (p.area !== area) continue; let v = p.base === 2 ? (S(t * 23 + p.ph) + S(t * 7.1 + p.ph * 2) > 0.6 ? 0.15 : 1) : p.base;
    if (PANEL_FN) v *= PANEL_FN(p, t); p.m.material = v > 0.5 ? MAT.panel : MAT.panelOff; if (v > 0.5) on.push([Math.hypot(p.x - fx, p.z - fz), p, v]); }
  on.sort((a, b) => a[0] - b[0]);
  RECTS.forEach((l, i) => { const q = on[i]; if (!q || q[0] > 22) { l.intensity = 0; return; } const p = q[1]; l.position.set(p.x, p.y - 0.03, p.z); l.width = p.w; l.height = p.d; l.intensity = rectI * q[2]; });
  const us = ULIGHTS.filter(u => u.area === area).map(u => [Math.hypot(u.x - fx, u.z - fz), u]).sort((a, b) => a[0] - b[0]);
  ULS.forEach((l, i) => { const q = us[i * 2]; if (!q) { l.intensity = 0; return; } l.position.set(q[1].x, q[1].y - 0.3, q[1].z); l.intensity = ulI; });
}

// ---------------------------------------------------------------- the rules sign (redrawn once the Anton font is loaded)
const SIGNC = canvas(512, 680), SIGNT = mkTex(SIGNC); SIGNT.wrapS = SIGNT.wrapT = THREE.ClampToEdgeWrapping; SIGNT.anisotropy = 8;
function drawSign() { const g = SIGNC.getContext('2d'); SEED = 5;
  g.fillStyle = '#e9e4d6'; g.fillRect(0, 0, 512, 680); g.fillStyle = '#b8160f'; g.fillRect(0, 0, 512, 150);
  g.fillStyle = '#fff'; g.font = '92px Anton'; g.textAlign = 'center'; g.fillText('POOL RULES', 256, 118);
  g.fillStyle = '#141414'; g.textAlign = 'left'; const L = [['1.', 'NO RUNNING'], ['2.', 'NEVER SWIM IN', 'DARK WATER'], ['3.', 'THE WATER', 'NEVER LIES']]; let y = 232;
  for (const [n, a, b] of L) { g.font = '58px Anton'; g.fillStyle = '#b8160f'; g.fillText(n, 34, y); g.fillStyle = '#141414'; g.fillText(a, 104, y); if (b) { y += 66; g.fillText(b, 104, y); } y += 92; }
  g.font = '24px Anton'; g.fillStyle = '#555'; g.textAlign = 'center'; g.fillText('BY ORDER OF THE LIFEGUARD', 256, 650);
  for (let i = 0; i < 40; i++) { const x = rnd() * 512, y = rnd() * 680, r = 8 + rnd() * 60, gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, `rgba(90,80,50,${0.05 + rnd() * 0.12})`); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(x - r, y - r, 2 * r, 2 * r); }
  g.strokeStyle = 'rgba(60,40,20,.5)'; g.lineWidth = 6; g.strokeRect(3, 3, 506, 674); SIGNT.needsUpdate = true; }
const SIGN = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 2.0), new THREE.MeshStandardMaterial({ map: SIGNT, roughness: 0.55 }));
SIGN.position.set(-8.78, 2.3, -6); SIGN.rotation.y = PI / 2; SC.add(SIGN);
for (const [dx, dy] of [[-0.68, 0.92], [0.68, 0.92], [-0.68, -0.92], [0.68, -0.92]]) { const b = new THREE.Mesh(new THREE.SphereGeometry(0.025, 8, 6), MAT.steel); b.position.set(-8.76, 2.3 + dy, -6 - dx); SC.add(b); }
function decal(txt, w, h, col = '#b8160f', bg = null, size = 120) { const c = canvas(512, Math.round(512 * h / w)), g = c.getContext('2d'); if (bg) { g.fillStyle = bg; g.fillRect(0, 0, c.width, c.height); }
  g.fillStyle = col; g.font = `${size}px Anton, Impact`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 256, c.height / 2 + 4);
  const t = mkTex(c); t.wrapS = t.wrapT = THREE.ClampToEdgeWrapping; const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: t, transparent: !bg, roughness: 0.3, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 })); SC.add(m); m.userData.draw = () => { g.clearRect(0, 0, c.width, c.height); if (bg) { g.fillStyle = bg; g.fillRect(0, 0, c.width, c.height); } g.fillStyle = col; g.font = `${size}px Anton`; g.fillText(txt, 256, c.height / 2 + 4); t.needsUpdate = true; }; DECALS.push(m); return m; }
const DECALS = [];

// ---------------------------------------------------------------- HALL A: the long pool hall (start)
const FLOAT = [];
const HA = { x0: -9, x1: 9, z0: 6, z1: -56, h: 6.2, px: 4.2 };
(() => {
  tbox(HA.x1 - HA.px, 0.4, HA.z0 - HA.z1, MAT.floor, (HA.x1 + HA.px) / 2, -0.32, (HA.z0 + HA.z1) / 2);
  tbox(HA.x1 - HA.px, 0.4, HA.z0 - HA.z1, MAT.floor, -(HA.x1 + HA.px) / 2, -0.32, (HA.z0 + HA.z1) / 2);
  tbox(2 * HA.px, 0.3, 50, MAT.pool, 0, -2.6, -21);
  tbox(0.3, 2.5, 50, MAT.pool, -HA.px + 0.15, -1.3, -21); tbox(0.3, 2.5, 50, MAT.pool, HA.px - 0.15, -1.3, -21);
  tbox(2 * HA.px, 2.5, 0.3, MAT.pool, 0, -1.3, 4.1); tbox(2 * HA.px, 2.5, 0.3, MAT.pool, 0, -1.3, -46.1);
  for (const s of [-1, 1]) tbox(0.35, 0.12, 50.6, MAT.wall, s * (HA.px + 0.02), -0.06, -21);
  for (let z = 0; z > -46; z -= 6) for (const s of [-1, 1]) ulight(s * (HA.px - 0.31), -1.0, z - 1, -s * PI / 2, 'A');
  caustic(2 * HA.px - 0.6, 49.4, 0, -2.44, -21); caustic(HA.x1 - HA.px, HA.z0 - HA.z1, (HA.x1 + HA.px) / 2, -0.11, (HA.z0 + HA.z1) / 2); caustic(HA.x1 - HA.px, HA.z0 - HA.z1, -(HA.x1 + HA.px) / 2, -0.11, (HA.z0 + HA.z1) / 2);
  tbox(0.4, HA.h + 0.6, HA.z0 - HA.z1, MAT.wall, HA.x0 - 0.2, HA.h / 2 - 0.3, (HA.z0 + HA.z1) / 2);
  tbox(0.4, HA.h + 0.6, HA.z0 + 18.5, MAT.wall, HA.x1 + 0.2, HA.h / 2 - 0.3, (HA.z0 - 18.5) / 2);
  tbox(0.4, HA.h + 0.6, -23.5 - HA.z1, MAT.wall, HA.x1 + 0.2, HA.h / 2 - 0.3, (-23.5 + HA.z1) / 2);
  tbox(0.4, HA.h - 3.2, 5, MAT.wall, HA.x1 + 0.2, 3.2 + (HA.h - 3.2) / 2 - 0.3, -21);
  // the dark tunnel (black tiles, no light: dark water)
  tbox(22, 0.3, 5.4, MAT.wallDark, HA.x1 + 11.2, -1.5, -21); tbox(22, 0.3, 5.4, MAT.wallDark, HA.x1 + 11.2, 3.15, -21);
  tbox(22, 4.6, 0.3, MAT.wallDark, HA.x1 + 11.2, 0.9, -18.35); tbox(22, 4.6, 0.3, MAT.wallDark, HA.x1 + 11.2, 0.9, -23.65); tbox(0.3, 4.6, 5.4, MAT.black, HA.x1 + 22, 0.9, -21);
  const tg = decal('DANGER', 1.6, 0.45, '#fff', '#b8160f', 150); tg.position.set(HA.x1 - 0.01, 3.6, -21); tg.rotation.y = -PI / 2;
  tbox(HA.x1 - HA.x0, HA.h + 0.6, 0.4, MAT.wall, 0, HA.h / 2 - 0.3, HA.z0 + 0.2);
  tbox((HA.x1 - HA.x0) / 2 - 1.1, HA.h + 0.6, 0.4, MAT.wall, HA.x0 + ((HA.x1 - HA.x0) / 2 - 1.1) / 2, HA.h / 2 - 0.3, HA.z1 - 0.2);
  tbox((HA.x1 - HA.x0) / 2 - 1.1, HA.h + 0.6, 0.4, MAT.wall, HA.x1 - ((HA.x1 - HA.x0) / 2 - 1.1) / 2, HA.h / 2 - 0.3, HA.z1 - 0.2);
  tbox(2.2, HA.h - 2.6, 0.4, MAT.wall, 0, 2.6 + (HA.h - 2.6) / 2 - 0.3, HA.z1 - 0.2);
  const door = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 2.9), new THREE.MeshBasicMaterial({ color: new THREE.Color(1, 0.75, 0.45).multiplyScalar(3) })); door.position.set(0, 1.15, HA.z1 - 0.5); SC.add(door);
  tbox(HA.x1 - HA.x0, 0.3, HA.z0 - HA.z1, MAT.ceil, 0, HA.h + 0.15, (HA.z0 + HA.z1) / 2);
  for (let z = 2; z > HA.z1 + 2; z -= 8) for (const s of [-1, 1]) { tbox(0.7, HA.h, 0.7, MAT.wall, s * 6.2, HA.h / 2 - 0.3, z); ao(0.7, 0.9, s * 6.2, -0.1, z + 0.8, 0, -PI / 2, 0.4); }
  for (let z = 2; z > HA.z1 + 2; z -= 8) tbox(HA.x1 - HA.x0, 0.5, 0.5, MAT.wall, 0, HA.h - 0.25, z);
  ao(HA.z0 - HA.z1, 1.2, HA.x0 + 0.6, -0.11, (HA.z0 + HA.z1) / 2, PI / 2, -PI / 2, 0.5); ao(HA.z0 - HA.z1, 1.2, HA.x1 - 0.6, -0.11, (HA.z0 + HA.z1) / 2, -PI / 2, -PI / 2, 0.5);
  SEED = 77; for (let z = HA.z0 - 2; z > HA.z1; z -= 4) for (const x of [-3.2, 3.2]) panel(x, HA.h, z, 'A', 0.14);
  for (let z = HA.z0 - 4; z > HA.z1; z -= 8) for (const x of [-7.6, 7.6]) panel(x, HA.h, z, 'A', 0.2);
  // a pool float drifting near the start + a lane rope
  const fl = new THREE.Mesh(new THREE.TorusGeometry(0.42, 0.16, 12, 28), new THREE.MeshStandardMaterial({ color: 0xd8402a, roughness: 0.35 })); fl.rotation.x = PI / 2; fl.position.set(1.6, 0.04, -3); SC.add(fl); FLOAT.push(fl);
})();
const WATER_A = water(HA.x1 - HA.x0 + 26, HA.z0 - HA.z1, 8, 0, (HA.z0 + HA.z1) / 2, [[-4, -46, 4, 4]], [[9.6, -23.4, 40, -18.6]]);

// ---------------------------------------------------------------- ROOM B: two doorways + the deep end (x ~100)
const BX = 100;
(() => {
  const x0 = BX - 8, x1 = BX + 8, z0 = 2, z1 = -16, h = 5;
  // floor around the pit (pit: x 102..107, z -3..-9)
  tbox(16, 0.4, 5, MAT.floor, BX, -0.32, -0.5); tbox(16, 0.4, 7, MAT.floor, BX, -0.32, -12.5); tbox(10, 0.4, 6, MAT.floor, BX - 3, -0.32, -6); tbox(1, 0.4, 6, MAT.floor, BX + 7.5, -0.32, -6);
  const PX = BX + 4.5; tbox(5, 0.3, 6, MAT.wallDark, PX, -7.2, -6); tbox(0.3, 7, 6, MAT.wallDark, PX - 2.65, -3.6, -6); tbox(0.3, 7, 6, MAT.wallDark, PX + 2.65, -3.6, -6);
  tbox(5, 7, 0.3, MAT.wallDark, PX, -3.6, -2.85); tbox(5, 7, 0.3, MAT.wallDark, PX, -3.6, -9.15);
  for (const [x, z, w, d] of [[PX, -2.9, 5.4, 0.3], [PX, -9.1, 5.4, 0.3], [PX - 2.6, -6, 0.3, 6], [PX + 2.6, -6, 0.3, 6]]) tbox(w, 0.12, d, MAT.wall, x, -0.06, z);
  const dz = decal('DEEP END', 2.2, 0.5, '#b8160f', null, 130); dz.position.set(PX - 3.1, 0.005, -6); dz.rotation.set(-PI / 2, 0, PI / 2);
  for (const s of [-1, 1]) { const r = new THREE.Mesh(new THREE.TorusGeometry(0.35, 0.03, 8, 16, PI), MAT.steel); r.position.set(PX + s * 0.3, 0.65, -2.6); r.rotation.y = PI / 2; SC.add(r);
    const p = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 2.2, 8), MAT.steel); p.position.set(PX + s * 0.3, -0.8, -2.95); SC.add(p); }
  caustic(16, 18, BX, -0.11, -7);
  // walls
  tbox(0.4, h + 0.6, z0 - z1, MAT.wall, x0 - 0.2, h / 2 - 0.3, (z0 + z1) / 2); tbox(0.4, h + 0.6, z0 - z1, MAT.wall, x1 + 0.2, h / 2 - 0.3, (z0 + z1) / 2);
  tbox(16, h + 0.6, 0.4, MAT.wall, BX, h / 2 - 0.3, z0 + 0.2);
  // far wall with 2 identical doorways (x 96, 104), corridors behind
  for (const [x, w] of [[BX - 6.5, 3], [BX, 6], [BX + 6.5, 3]]) tbox(w, h + 0.6, 0.4, MAT.wall, x, h / 2 - 0.3, z1 - 0.2);
  for (const dx of [-4, 4]) { tbox(2, h - 3.0, 0.4, MAT.wall, BX + dx, 3.0 + (h - 3) / 2 - 0.3, z1 - 0.2);
    const cx = BX + dx; tbox(2.2, 0.4, 10, MAT.floor, cx, -0.32, z1 - 5.2); tbox(0.3, 3.4, 10, MAT.wall, cx - 1.25, 1.4, z1 - 5.2); tbox(0.3, 3.4, 10, MAT.wall, cx + 1.25, 1.4, z1 - 5.2);
    tbox(2.6, 0.3, 10, MAT.ceil, cx, 3.15, z1 - 5.2); const e = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 3.2), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.85, 0.95, 1).multiplyScalar(1.6) })); e.position.set(cx, 1.4, z1 - 10); SC.add(e);
    panel(cx, 3.0, z1 - 3, 'B', 0, 1.2, 0.4); panel(cx, 3.0, z1 - 7, 'B', 0, 1.2, 0.4);
    const ex = decal('EXIT', 0.9, 0.32, '#fff', '#127a3a', 150); ex.position.set(cx, 3.35, z1 + 0.01); }
  tbox(16, 0.3, z0 - z1, MAT.ceil, BX, h + 0.15, (z0 + z1) / 2);
  SEED = 88; for (let z = z0 - 2.5; z > z1; z -= 4.5) for (const x of [BX - 4, BX + 4]) panel(x, h, z, 'B', 0.1);
  for (const s of [-1, 1]) for (const z of [-3, -13]) tbox(0.6, h, 0.6, MAT.wall, BX + s * 7.7, h / 2 - 0.3, z);
  ao(18, 1.0, x0 + 0.5, -0.11, (z0 + z1) / 2, PI / 2, -PI / 2, 0.5); ao(18, 1.0, x1 - 0.5, -0.11, (z0 + z1) / 2, -PI / 2, -PI / 2, 0.5); ao(16, 1.0, BX, -0.11, z1 + 0.5, 0, -PI / 2, 0.5);
})();
const WATER_B = water(16.5, 30, BX, 0, -10, [], [[BX + 2, -9, BX + 7, -3]]);

// ---------------------------------------------------------------- HALL C: the lights die (x ~200), a glowing pool on the left, a dark alcove on the right
const CX = 200, CL = 74;
(() => {
  const x0 = CX - 6, x1 = CX + 6, z0 = 2, z1 = -CL, h = 4.6, pe = CX - 1;   // pool from x0..pe
  tbox(x1 - pe, 0.4, z0 - z1, MAT.floor, (x1 + pe) / 2, -0.32, (z0 + z1) / 2);
  tbox(pe - x0, 0.3, z0 - z1, MAT.pool, (x0 + pe) / 2, -2.6, (z0 + z1) / 2); tbox(0.3, 2.5, z0 - z1, MAT.pool, pe - 0.15, -1.3, (z0 + z1) / 2);
  tbox(0.35, 0.12, z0 - z1, MAT.wall, pe + 0.02, -0.06, (z0 + z1) / 2);
  for (let z = 0; z > z1; z -= 5) { ulight(x0 + 0.01, -1.1, z - 2, PI / 2, 'C'); ulight(pe - 0.31, -1.1, z - 4.5, -PI / 2, 'C'); }
  caustic(pe - x0, z0 - z1, (x0 + pe) / 2, -2.44, (z0 + z1) / 2); caustic(x1 - pe, z0 - z1, (x1 + pe) / 2, -0.11, (z0 + z1) / 2);
  tbox(0.4, h + 3.2, z0 - z1, MAT.wall, x0 - 0.2, h / 2 - 1.6, (z0 + z1) / 2);
  tbox(0.4, h + 0.6, 30, MAT.wall, x1 + 0.2, h / 2 - 0.3, z0 - 15); tbox(0.4, h + 0.6, -33 - z1, MAT.wall, x1 + 0.2, h / 2 - 0.3, (-33 + z1) / 2); tbox(0.4, h - 2.8, 5, MAT.wall, x1 + 0.2, 2.8 + (h - 2.8) / 2 - 0.3, -30.5);
  tbox(6, 0.4, 6, MAT.wallDark, x1 + 3, -0.32, -30.5); tbox(0.3, h, 6, MAT.black, x1 + 6, h / 2 - 0.3, -30.5); tbox(6, h, 0.3, MAT.wallDark, x1 + 3, h / 2 - 0.3, -27.5); tbox(6, h, 0.3, MAT.wallDark, x1 + 3, h / 2 - 0.3, -33.5); tbox(6, 0.3, 6, MAT.wallDark, x1 + 3, h, -30.5);
  tbox(x1 - x0, h + 3.2, 0.4, MAT.wall, CX, h / 2 - 1.6, z0 + 0.2); tbox(x1 - x0, h + 3.2, 0.4, MAT.wall, CX, h / 2 - 1.6, z1 - 0.2);
  tbox(x1 - x0, 0.3, z0 - z1, MAT.ceil, CX, h + 0.15, (z0 + z1) / 2);
  for (let z = 0; z > z1; z -= 6) { tbox(0.5, h, 0.5, MAT.wall, x1 - 0.25, h / 2 - 0.3, z); tbox(x1 - x0, 0.35, 0.4, MAT.wall, CX, h - 0.17, z); }
  ao(z0 - z1, 1.0, x1 - 0.5, -0.11, (z0 + z1) / 2, -PI / 2, -PI / 2, 0.5);
  SEED = 99; for (let z = z0 - 2; z > z1; z -= 3) for (const x of [CX - 3.5, CX + 2.5]) panel(x, h, z, 'C', 0.04);
})();
const WATER_C = water(12.5, CL + 4, CX, 0, -CL / 2, [[CX - 6, -CL, CX - 1, 2]], [[CX + 6.2, -33.5, CX + 14, -27.5]]);

// ---------------------------------------------------------------- ROOM D: the tall shaft: ladder to a hatch of "daylight", a lit drain at the bottom of a deep pool (x ~300)
const DX = 300, DH = 9;
const HATCH = {};
(() => {
  const x0 = DX - 8, x1 = DX + 8, z0 = 9, z1 = -14, h = DH;
  tbox(16, 0.4, 11, MAT.floor, DX, -0.32, 3.5); tbox(16, 0.4, 4, MAT.floor, DX, -0.32, -12); tbox(3, 0.4, 8, MAT.floor, DX - 6.5, -0.32, -6); tbox(3, 0.4, 8, MAT.floor, DX + 6.5, -0.32, -6);
  tbox(10, 0.3, 8, MAT.pool, DX, -7.2, -6); tbox(0.3, 7, 8, MAT.pool, DX - 5.15, -3.6, -6); tbox(0.3, 7, 8, MAT.pool, DX + 5.15, -3.6, -6); tbox(10, 7, 0.3, MAT.pool, DX, -3.6, -1.85); tbox(10, 7, 0.3, MAT.pool, DX, -3.6, -10.15);
  for (const [x, z, w, d] of [[DX, -1.9, 10.4, 0.3], [DX, -10.1, 10.4, 0.3], [DX - 5.1, -6, 0.3, 8], [DX + 5.1, -6, 0.3, 8]]) tbox(w, 0.12, d, MAT.wall, x, -0.06, z);
  for (const y of [-1.5, -4.5]) for (const z of [-3.5, -6, -8.5]) { ulight(DX - 4.99, y, z, PI / 2, 'D'); ulight(DX + 4.99, y, z, -PI / 2, 'D'); }
  // the drain: a glowing round opening in the pool floor
  const dr = new THREE.Mesh(new THREE.CircleGeometry(1.1, 40), new THREE.MeshBasicMaterial({ color: new THREE.Color(1, 0.92, 0.75).multiplyScalar(6) })); dr.rotation.x = -PI / 2; dr.position.set(DX, -7.03, -6); SC.add(dr);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(1.15, 0.09, 10, 40), MAT.steel); ring.rotation.x = PI / 2; ring.position.set(DX, -7.02, -6); SC.add(ring);
  for (let i = 0; i < 6; i++) { const b = new THREE.Mesh(new THREE.BoxGeometry(2.2, 0.05, 0.07), MAT.steel); b.position.set(DX, -7.0, -6); b.rotation.y = i * PI / 6; SC.add(b); }
  caustic(10, 8, DX, -7.04, -6); caustic(16, 16, DX, -0.11, -6);
  tbox(0.4, h + 0.6, z0 - z1, MAT.wall, x0 - 0.2, h / 2 - 0.3, (z0 + z1) / 2); tbox(0.4, h + 0.6, z0 - z1, MAT.wall, x1 + 0.2, h / 2 - 0.3, (z0 + z1) / 2);
  tbox(16, h + 0.6, 0.4, MAT.wall, DX, h / 2 - 0.3, z0 + 0.2); 
  tbox(16, 0.3, 24, MAT.ceil, DX, h + 0.15, -2.5);
  for (const [x, w] of [[DX - 4.6, 6.8], [DX + 4.6, 6.8]]) tbox(w, h + 0.6, 0.4, MAT.wall, x, h / 2 - 0.3, z1 - 0.2);
  tbox(2.4, 3.5, 0.4, MAT.wall, DX, 1.45, z1 - 0.2); tbox(2.4, h - 5.5, 0.4, MAT.wall, DX, 5.5 + (h - 5.5) / 2, z1 - 0.2);
  tbox(2.4, 2.6, 0.3, MAT.wall, DX, 4.35, z1 - 1.6);
  // an opening high in the far wall: daylight seen directly (layer 1); dark + the Lifeguard standing in it in the reflection (layer 2)
  const oy = 3.2, oh = 2.3, ow = 1.6, wz = z1;
  HATCH.y = oy; HATCH.h = oh; HATCH.z = wz;
  const ledge = tbox(2.4, 0.2, 1.2, MAT.wall, DX, oy - 0.1, wz + 0.4); ao(2.4, 0.5, DX, oy + 0.01, wz + 0.25, 0, -PI / 2, 0.4);
  for (const [x, y, w, hh] of [[DX - ow / 2 - 0.06, oy + oh / 2, 0.12, oh + 0.12], [DX + ow / 2 + 0.06, oy + oh / 2, 0.12, oh + 0.12], [DX, oy + oh + 0.06, ow + 0.24, 0.12]]) { const f = new THREE.Mesh(new THREE.BoxGeometry(w, hh, 0.5), MAT.steel); f.position.set(x, y, wz + 0.05); SC.add(f); }
  HATCH.day = new THREE.Mesh(new THREE.PlaneGeometry(ow, oh), new THREE.MeshBasicMaterial({ color: new THREE.Color(1, 0.96, 0.88).multiplyScalar(3.2) })); HATCH.day.position.set(DX, oy + oh / 2, wz - 0.05); SC.add(HATCH.day); HATCH.day.layers.set(1);
  HATCH.dark = new THREE.Mesh(new THREE.PlaneGeometry(ow, oh), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.5, 0.03, 0.02) })); HATCH.dark.position.set(DX, oy + oh / 2, wz - 1.4); SC.add(HATCH.dark); HATCH.dark.layers.set(2);
  for (const s of [-1, 1]) { const sd = new THREE.Mesh(new THREE.PlaneGeometry(0.7, oh), MAT.black); sd.position.set(DX + s * ow / 2, oy + oh / 2, wz - 0.75); sd.scale.x = 2; sd.rotation.y = PI / 2; SC.add(sd); sd.layers.set(2); }
  const beamM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, uniforms: { amt: { value: 1 } },
    vertexShader: `varying float vY; varying vec3 vN, vV; void main(){ vY = uv.y; vec4 wp = modelMatrix*vec4(position,1.0); vN = normalize(mat3(modelMatrix)*normal); vV = normalize(cameraPosition - wp.xyz); gl_Position = projectionMatrix*viewMatrix*wp; }`,
    fragmentShader: `uniform float amt; varying float vY; varying vec3 vN, vV; void main(){ float e = pow(abs(dot(vN, vV)), 2.0); gl_FragColor = vec4(vec3(1.0,0.95,0.85)*e*pow(vY,1.5)*0.14*amt, 1.0); }` });
  HATCH.beam = new THREE.Mesh(new THREE.CylinderGeometry(0.7, 2.2, 9, 24, 1, true), beamM); HATCH.beam.rotation.x = -1.0; HATCH.beam.position.set(DX, oy + oh / 2 - 2.0, wz + 3.6); SC.add(HATCH.beam); HATCH.beam.layers.set(1);
  // ladder up the wall
  for (const s of [-1, 1]) { const r = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, HATCH.y + 0.9, 8), MAT.steel); r.position.set(DX + s * 0.3, (HATCH.y + 0.9) / 2 - 0.4, -13.6); SC.add(r); }
  for (let y = 0.2; y < HATCH.y; y += 0.35) { const r = new THREE.Mesh(new THREE.CylinderGeometry(0.022, 0.022, 0.6, 6), MAT.steel); r.rotation.z = PI / 2; r.position.set(DX, y, -13.6); SC.add(r); }
  SEED = 111; for (const z of [6.5, 1.5, -3.5, -8.5]) for (const x of [DX - 5, DX + 5]) panel(x, h, z, 'D', 0.3);
  for (let y = 3; y < h; y += 3) tbox(16, 0.3, 0.3, MAT.wall, DX, y, z1 + 0.1);
})();
const WATER_D = water(16.5, 24, DX, 0, -2.5, [[DX - 5, -10, DX + 5, -2]], []);

// ---------------------------------------------------------------- ROOM E: a normal swim club at sunrise (x ~400)
const EX = 400;
(() => {
  const x0 = EX - 10, x1 = EX + 10, z0 = 4, z1 = -30, h = 7;
  tbox(3, 0.4, z0 - z1, MAT.floor, x0 + 1.5, -0.12, (z0 + z1) / 2); tbox(3, 0.4, z0 - z1, MAT.floor, x1 - 1.5, -0.12, (z0 + z1) / 2);
  tbox(14, 0.4, 4, MAT.floor, EX, -0.12, 2); tbox(14, 0.4, 5, MAT.floor, EX, -0.12, -27.5);
  tbox(14, 0.3, 25, MAT.pool, EX, -2.1, -12.5); for (const s of [-1, 1]) tbox(0.3, 2, 25, MAT.pool, EX + s * 7.15, -1.0, -12.5);
  for (const s of [-1, 1]) tbox(14.6, 2, 0.3, MAT.pool, EX, -1.0, s > 0 ? -0.15 : -24.85);
  for (const [x, z, w, d] of [[EX, 0, 14.6, 0.35], [EX, -25, 14.6, 0.35], [EX - 7.2, -12.5, 0.35, 25], [EX + 7.2, -12.5, 0.35, 25]]) tbox(w, 0.12, d, MAT.wall, x, 0.12, z);
  caustic(14, 25, EX, -1.94, -12.5);
  // lane ropes: red / white floats
  const fr = new THREE.MeshStandardMaterial({ color: 0xc82a20, roughness: 0.4 }), fw = new THREE.MeshStandardMaterial({ color: 0xe8e8e8, roughness: 0.4 }), fb = new THREE.MeshStandardMaterial({ color: 0x1a5ac8, roughness: 0.4 });
  for (const lx of [-3.5, 0, 3.5]) { const n = 100; for (const [mat, f] of [[fr, i => i < 12 || i > 88], [fw, i => !(i < 12 || i > 88) && i % 2 === 0], [fb, i => !(i < 12 || i > 88) && i % 2 === 1]]) {
    const idx = []; for (let i = 0; i < n; i++) if (f(i)) idx.push(i); const im = new THREE.InstancedMesh(new THREE.SphereGeometry(0.11, 10, 8), mat, idx.length); const o = new THREE.Object3D();
    idx.forEach((i, k) => { o.position.set(EX + lx, 0.03, -0.1 - i * 0.249); o.scale.set(1, 1, 1.15); o.updateMatrix(); im.setMatrixAt(k, o.matrix); }); SC.add(im); } }
  // windows on the right wall: dawn light
  tbox(0.4, h + 0.6, z0 - z1, MAT.wall, x0 - 0.2, h / 2, (z0 + z1) / 2);
  tbox(0.4, 1.2, z0 - z1, MAT.wall, x1 + 0.2, 0.6, (z0 + z1) / 2); tbox(0.4, 1.4, z0 - z1, MAT.wall, x1 + 0.2, h - 0.4, (z0 + z1) / 2);
  const winM = new THREE.MeshBasicMaterial({ color: new THREE.Color(1, 0.78, 0.55).multiplyScalar(2.6) });
  for (let z = z0 - 1; z > z1; z -= 3.4) { tbox(0.5, h, 0.5, MAT.wall, x1 + 0.2, h / 2, z); const wv = new THREE.Mesh(new THREE.PlaneGeometry(2.9, h - 2.6), winM); wv.position.set(x1 + 0.3, 1.2 + (h - 2.6) / 2, z - 1.7); wv.rotation.y = -PI / 2; SC.add(wv); }
  tbox(20, h + 0.6, 0.4, MAT.wall, EX, h / 2, z0 + 0.2); tbox(20, h + 0.6, 0.4, MAT.wall, EX, h / 2, z1 - 0.2);
  tbox(20, 0.3, z0 - z1, MAT.ceil, EX, h + 0.15, (z0 + z1) / 2);
  // an empty lifeguard chair on the left deck
  const wc = new THREE.MeshStandardMaterial({ color: 0xe6e2d8, roughness: 0.5 }), cg = grp(SC, x0 + 1.4, 0.08, -12);
  for (const [dx, dz] of [[-0.4, -0.35], [0.4, -0.35], [-0.4, 0.35], [0.4, 0.35]]) { const l = new THREE.Mesh(new THREE.BoxGeometry(0.08, 2.4, 0.08), wc); l.position.set(dx * (dz > 0 ? 1.3 : 1), 1.2, dz); l.rotation.x = dz > 0 ? -0.12 : 0; cg.add(l); }
  const seat = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.08, 0.7), wc); seat.position.set(0, 2.35, -0.05); cg.add(seat); const bk = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.8, 0.06), wc); bk.position.set(0, 2.8, -0.4); cg.add(bk);
  for (let y = 0.4; y < 2.3; y += 0.45) { const r = new THREE.Mesh(new THREE.BoxGeometry(1.0, 0.05, 0.06), wc); r.position.set(0, y, 0.38 + y * 0.05); cg.add(r); }
  cg.rotation.y = PI / 2; const rb = new THREE.Mesh(new THREE.TorusGeometry(0.3, 0.09, 10, 24), new THREE.MeshStandardMaterial({ color: 0xe0302a, roughness: 0.4 })); rb.position.set(x0 + 0.25, 1.6, -9.5); rb.rotation.y = PI / 2; SC.add(rb);
  for (const fz of [-4, -21]) { const n = 26; for (let i = 0; i < n; i++) { const f = new THREE.Mesh(new THREE.ConeGeometry(0.18, 0.32, 3), i % 3 === 0 ? fr : i % 3 === 1 ? fw : fb); f.rotation.x = PI; f.position.set(EX - 9.5 + i * 0.76, 3.6 - Math.abs(S(i / (n - 1) * PI)) * 0.25, fz); SC.add(f); } }
  const ck = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.45, 0.08, 32), new THREE.MeshStandardMaterial({ color: 0xf2efe6, roughness: 0.4 })); ck.rotation.x = PI / 2; ck.position.set(EX - 6, 4.4, z1 + 0.05); SC.add(ck);
  for (const [a, l] of [[-0.4, 0.3], [1.9, 0.36]]) { const hd = new THREE.Mesh(new THREE.BoxGeometry(0.03, l, 0.02), MAT.black); hd.geometry.translate(0, l / 2, 0); hd.position.set(EX - 6, 4.4, z1 + 0.11); hd.rotation.z = a; SC.add(hd); }
  const ban = decal('PINEWOOD SWIM CLUB', 7, 0.9, '#f2efe6', '#1a4a8a', 52); ban.position.set(EX + 1, 5.7, z1 + 0.03);
  SEED = 123; for (let z = z0 - 3; z > z1; z -= 5) for (const x of [EX - 5, EX + 5]) panel(x, h, z, 'E', 0);
})();
const WATER_E = water(20.5, 34.5, EX, 0, -13, [[EX - 7, -25, EX + 7, 0]], []);

// ---------------------------------------------------------------- THE LIFEGUARD: a tall, wet, pale rig (goggles, whistle, red shorts)
const SKINT = (() => { SEED = 606; const c = canvas(256, 256), g = c.getContext('2d'); g.fillStyle = '#a3ada6'; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 140; i++) { const x = rnd() * 256, y = rnd() * 256, r = 6 + rnd() * 30, gr = g.createRadialGradient(x, y, 0, x, y, r); const d = rnd() < 0.5;
    gr.addColorStop(0, d ? `rgba(70,84,80,${0.15 + rnd() * 0.2})` : `rgba(210,214,200,${0.1 + rnd() * 0.15})`); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(x - r, y - r, 2 * r, 2 * r); }
  g.strokeStyle = 'rgba(60,70,90,.35)'; for (let i = 0; i < 26; i++) { g.lineWidth = 0.6 + rnd() * 1.2; g.beginPath(); let x = rnd() * 256, y = rnd() * 256; g.moveTo(x, y); for (let k = 0; k < 6; k++) { x += (rnd() - 0.5) * 30; y += rnd() * 22; g.lineTo(x, y); } g.stroke(); }
  return mkTex(c); })();
const LGM = { skin: new THREE.MeshStandardMaterial({ color: 0xa9b0a4, map: SKINT, roughness: 0.28, metalness: 0.0, envMapIntensity: 0.25 }), red: new THREE.MeshStandardMaterial({ color: 0x7a1410, roughness: 0.8 }),
  cap: new THREE.MeshStandardMaterial({ color: 0xd8d4c8, roughness: 0.45 }), lens: new THREE.MeshStandardMaterial({ color: 0x050607, roughness: 0.03, metalness: 1.0 }), strap: new THREE.MeshStandardMaterial({ color: 0x141416, roughness: 0.6 }),
  mouth: new THREE.MeshBasicMaterial({ color: 0x000000 }), wh: new THREE.MeshStandardMaterial({ color: 0xd8a018, roughness: 0.3, metalness: 0.3 }), cord: new THREE.MeshStandardMaterial({ color: 0xd8d8d0, roughness: 0.8 }) };
function capsule(r, len, mat, par, seg = 12) { const m = new THREE.Mesh(new THREE.CapsuleGeometry(r, len, 6, seg), mat); par.add(m); return m; }
function knob(par, r, y, mat = LGM.skin) { const k = new THREE.Mesh(new THREE.SphereGeometry(r, 12, 10), mat); k.position.y = y; par.add(k); return k; }
function limbJ(par, x, y, z, len, r, mat, r2 = 0.62) { const j = grp(par, x, y, z); const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r * r2, len, 14), mat); m.position.y = -len / 2; j.add(m);
  const a = new THREE.Mesh(new THREE.SphereGeometry(r, 14, 10), mat); j.add(a); const b = new THREE.Mesh(new THREE.SphereGeometry(r * r2, 14, 10), mat); b.position.y = -len; j.add(b); return j; }
const LG = (() => {
  const root = grp(SC), hips = grp(root, 0, 1.46, 0), o = { root, hips };
  const sh = capsule(0.15, 0.1, LGM.red, hips); sh.scale.set(1.28, 1, 0.82); sh.position.y = -0.04;
  o.leg = [-1, 1].map(s => { const th = limbJ(hips, s * 0.11, -0.04, 0, 0.66, 0.072, LGM.skin, 0.62); const sl = capsule(0.078, 0.1, LGM.red, th); sl.position.y = -0.08;
    knob(th, 0.05, -0.7); const sn = limbJ(th, 0, -0.72, 0, 0.64, 0.05, LGM.skin, 0.6); const ft = new THREE.Mesh(new THREE.BoxGeometry(0.09, 0.045, 0.3), LGM.skin); ft.position.set(0, -0.69, 0.09); sn.add(ft); return { th, sn }; });
  const spine = grp(hips, 0, 0.02, 0); o.spine = spine;
  const prof = [[0.0, -0.02], [0.11, 0.0], [0.085, 0.16], [0.08, 0.24], [0.125, 0.36], [0.145, 0.5], [0.15, 0.6], [0.13, 0.7], [0.07, 0.76], [0.0, 0.78]].map(([r, y]) => new THREE.Vector2(r, y));
  const tor = new THREE.Mesh(new THREE.LatheGeometry(prof, 28), LGM.skin); tor.scale.set(1.3, 1, 0.68); spine.add(tor);
  for (let i = 0; i < 5; i++) { const rb = new THREE.Mesh(new THREE.TorusGeometry(0.15 - i * 0.008, 0.011, 5, 18, PI * 0.9), LGM.skin); rb.rotation.set(PI / 2 - 0.25, 0, PI * 0.05 + PI); rb.scale.set(1.18, 0.7, 1); rb.position.set(0, 0.56 - i * 0.065, 0.005); spine.add(rb); }
  for (const s of [-1, 1]) { const cb = capsule(0.018, 0.16, LGM.skin, spine); cb.rotation.z = s * 1.35; cb.position.set(s * 0.1, 0.7, 0.05); knob(spine, 0.045, 0.69).position.x = s * 0.235; }
  const neck = grp(spine, 0, 0.74, 0); o.neck = neck; const nk = capsule(0.045, 0.14, LGM.skin, neck); nk.position.y = 0.08;
  const head = grp(neck, 0, 0.25, 0.02); o.head = head;
  const sk = new THREE.Mesh(new THREE.SphereGeometry(0.13, 28, 20), LGM.skin); sk.scale.set(0.86, 1.32, 0.95); head.add(sk);
  const cp = new THREE.Mesh(new THREE.SphereGeometry(0.137, 28, 14, 0, PI * 2, 0, PI * 0.42), LGM.cap); cp.scale.set(0.88, 1.32, 0.98); cp.position.y = 0.01; cp.rotation.x = -0.18; head.add(cp);
  for (const s of [-1, 1]) { const l = new THREE.Mesh(new THREE.SphereGeometry(0.046, 18, 14), LGM.lens); l.scale.set(1, 0.72, 0.5); l.position.set(s * 0.05, 0.03, 0.107); head.add(l); }
  const strap = new THREE.Mesh(new THREE.TorusGeometry(0.118, 0.011, 6, 30), LGM.strap); strap.rotation.x = PI / 2 - 0.1; strap.scale.set(0.92, 1, 1); strap.position.y = 0.03; head.add(strap);
  const mo = new THREE.Mesh(new THREE.SphereGeometry(0.03, 16, 12), LGM.mouth); mo.scale.set(1.35, 2.3, 0.32); mo.position.set(0, -0.085, 0.112); head.add(mo); o.mouth = mo;
  const cord = new THREE.Mesh(new THREE.TorusGeometry(0.1, 0.005, 5, 24), LGM.cord); cord.position.set(0, 0.62, 0.05); cord.rotation.x = 1.2; spine.add(cord);
  const whs = new THREE.Mesh(new THREE.CylinderGeometry(0.017, 0.017, 0.065, 10), LGM.wh); whs.rotation.z = PI / 2; whs.position.set(0, 0.53, 0.12); spine.add(whs);
  o.arm = [-1, 1].map(s => { const up = limbJ(spine, s * 0.24, 0.68, 0, 0.66, 0.046, LGM.skin, 0.6); knob(up, 0.033, -0.7); const fo = limbJ(up, 0, -0.7, 0, 0.66, 0.034, LGM.skin, 0.62);
    const hand = grp(fo, 0, -0.7, 0); const pm = new THREE.Mesh(new THREE.BoxGeometry(0.055, 0.12, 0.024), LGM.skin); pm.position.y = -0.045; hand.add(pm);
    const f = [-0.02, -0.007, 0.007, 0.02].map((dx, i) => limbJ(hand, dx, -0.1, 0, 0.16 + (i === 1 || i === 2 ? 0.05 : 0), 0.009, LGM.skin, 0.7));
    return { up, fo, hand, f }; });
  return o;
})();
const FACE = (() => { const g = grp(SC); const h = LG.head.clone(true); h.position.set(0, 0, 0); h.rotation.set(PI / 2, 0, 0); g.add(h);
  const nk = capsule(0.04, 0.5, LGM.skin, g); nk.position.set(0, 0.28, -0.12);
  for (const s of [-1, 1]) { const hd = LG.arm[0].hand.clone(true); hd.position.set(s * 0.6, 0.08, 0.1); hd.rotation.set(0, 0, s * 0.3); g.add(hd); }
  g.visible = false; return g; })();
function setLayer(o, l) { o.traverse(c => { if (c.layers) c.layers.set(l); }); }
// pose: x,z,rot | walk phase | wave 0..1 | reach [l,r] | hunch | look yaw | tilt | nod | crouch | y
function lgPose(p = {}) {
  p = Object.assign({ x: 0, y: 0, z: 0, rot: 0, t: 0, walk: null, wave: 0, reach: [0, 0], hunch: 0.25, yaw: 0, tilt: 0, nod: 0, crouch: 0, vis: true, layer: 0, scale: 1, smile: 1 }, p);
  const L = LG; L.root.visible = p.vis; L.root.position.set(p.x, p.y, p.z); L.root.rotation.y = p.rot; L.root.scale.setScalar(p.scale); setLayer(L.root, p.layer);
  const br = S(p.t * 1.6) * 0.02, w = p.walk;
  L.hips.position.y = 1.46 - p.crouch * 0.55 + (w != null ? Math.abs(S(w * PI)) * 0.04 - 0.03 : 0);
  L.spine.rotation.set(p.hunch + br + p.crouch * 0.5, 0, 0); L.neck.rotation.set(-p.hunch * 0.6 + p.nod - p.crouch * 0.3, 0, 0); L.head.rotation.set(0, p.yaw, p.tilt + S(p.t * 0.8) * 0.03);
  L.leg.forEach((g, i) => { const s = i ? 1 : -1, ph = w != null ? S(w * PI + i * PI) : 0; g.th.rotation.set(-ph * 0.45 - p.crouch * 1.2, 0, s * 0.03); g.sn.rotation.set(Math.max(0, -C(w != null ? w * PI + i * PI : 0)) * (w != null ? 0.6 : 0) + p.crouch * 1.9, 0, 0); });
  L.arm.forEach((g, i) => { const s = i ? 1 : -1, sw = w != null ? S(w * PI + i * PI + PI) * 0.35 : 0, r = p.reach[i];
    g.up.rotation.set(sw - r * 1.45 - p.crouch * 0.4 + br, 0, s * (0.14 + S(p.t * 1.1 + i) * 0.02)); g.fo.rotation.set(-0.25 - r * 0.1, 0, 0); g.hand.rotation.set(0, 0, 0);
    g.f.forEach((f, k) => f.rotation.set(-0.15 - r * 0.25 - S(p.t * 2 + k) * 0.05, 0, (k - 1.5) * 0.06)); });
  if (p.wave > 0) { const g = L.arm[1], k = p.wave; g.up.rotation.set(-0.3 * k, 0, lerp(0.14, 2.5, k)); g.fo.rotation.set(0, 0, 0); g.fo.rotation.z = (0.5 + 0.45 * S(p.t * 7)) * k; g.f.forEach(f => f.rotation.set(0, 0, 0)); }
  L.mouth.scale.set(1.15, 2.8 * p.smile, 0.5);
}

// ---------------------------------------------------------------- underwater: surface seen from below + bubbles
const UNDER = new THREE.Mesh(new THREE.PlaneGeometry(60, 80), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide,
  uniforms: { time: { value: 0 } },
  vertexShader: `varying vec3 vW; void main(){ vec4 wp = modelMatrix*vec4(position,1.0); vW = wp.xyz; gl_Position = projectionMatrix*viewMatrix*wp; }`,
  fragmentShader: `uniform float time; varying vec3 vW;
    void main(){ vec2 p = vW.xz; float r = sin(p.x*2.1 + time*1.3 + sin(p.y*1.7 + time))*0.5 + sin(p.y*2.7 - time*1.1 + sin(p.x*1.3))*0.5;
      float s = pow(abs(sin(p.x*5.0 + r*2.0 + time) * sin(p.y*4.0 - r*2.0 - time*0.8)), 6.0);
      vec3 c = vec3(0.35, 0.85, 0.95)*(0.6 + 0.3*r) + vec3(0.7,1.0,1.0)*s*1.4;
      gl_FragColor = vec4(c, 0.42 + 0.25*s); }` }));
UNDER.rotation.x = -PI / 2; UNDER.visible = false; SC.add(UNDER);
const BUB = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 8, 6), new THREE.MeshBasicMaterial({ color: 0xd8ffff, transparent: true, opacity: 0.55, fog: false }), 60); BUB.visible = false; BUB.frustumCulled = false; SC.add(BUB);
function bubbles(cx, cy, cz, t, amt = 1) { const o = new THREE.Object3D(); SEED = 4242;
  for (let i = 0; i < 60; i++) { const bx = (rnd() - 0.5) * 2.4, bz = (rnd() - 0.5) * 2.4 - 0.8, sp = 0.6 + rnd() * 1.2, ph = rnd() * 3, sz = 0.008 + rnd() * 0.03, k = ((t * sp * 0.5 + ph) % 3) / 3;
    o.position.set(cx + bx + S(t * 3 + i) * 0.05, cy - 1.2 + k * 2.6, cz + bz); o.scale.setScalar(i < 60 * amt ? sz : 0); o.updateMatrix(); BUB.setMatrixAt(i, o.matrix); }
  BUB.instanceMatrix.needsUpdate = true; BUB.visible = true; }
