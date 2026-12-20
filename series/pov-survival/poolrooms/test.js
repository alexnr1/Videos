const VIEWS = [
  t => { mood('B', {}, BX, -8, t); lgPose({ x: BX - 4, z: -14.6, rot: 0.1, t, wave: 1, layer: 1 }); look(BX - 0.5, 1.4, 0, BX, 0.2, -16, 74, t); },
  t => { mood('D', {}, DX, -8, t); lgPose({ x: DX, z: -14.6, y: HATCH.y, rot: 0, t, layer: 2, crouch: 0.25, scale: 0.82, nod: 0.5 }); look(DX, 1.6, 6.5, DX, 1.6, -14, 66, t); },
];
window.__frame = function (t) { resetWorld(); const v = Math.floor(t) % VIEWS.length; setTime(t); VIEWS[v](t); COMP.render(); };
window.addEventListener('load', async () => { await document.fonts.load('40px Anton'); drawSign(); DECALS.forEach(d => d.userData.draw()); __frame(0); window.READY = true; });
