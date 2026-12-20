// ---------------------------------------------------------------- HUD + captions
let capIdx = -2, CAPY = 1420, capY = -1;
function hud(t) {
  return;
  const n = 9 - LOST.filter(x => t >= x).length; $('hudT').textContent = n;
  let p = 0; for (const x of LOST) p = Math.max(p, pulse(t, x, 0.03, 0.25)); T('hudN', 0, 1 + p * 0.6, 1 + p * 0.6);
  for (let i = 0; i < 9; i++) $('pip' + i).setAttribute('fill', i < n ? '#6ae08a' : '#e02a2a');
}
function captions(t) {
  const CY = CAPY; PIV.cap = [540, CY]; let i = -1; for (let k = 0; k < CAPS.length; k++) if (t >= CAPS[k][0] && t < CAPS[k][1]) { i = k; break; }
  
  const g = $('cap');
  if (i !== capIdx || CY !== capY) { capIdx = i; capY = CY; g.innerHTML = '';
    if (i >= 0) { const [, , txt, red] = CAPS[i]; const ws = txt.split(' '); const sz = txt.length > 12 ? 104 : 124;
      const sp = ws.map((w, j) => `<tspan fill="${red[j] ? '#ff8a1e' : '#ffffff'}">${w}</tspan>`).join(' ');
      g.innerHTML = `<text x="540" y="${CY + 12}" text-anchor="middle" font-family="Anton" font-size="${sz}" fill="#000" opacity=".7" filter="url(#blur8)">${txt}</text>` +
        `<text x="540" y="${CY}" text-anchor="middle" font-family="Anton" font-size="${sz}" stroke="#000" stroke-width="${Math.round(sz * 0.16)}" stroke-linejoin="round" paint-order="stroke" letter-spacing="2">${sp}</text>`; } }
  if (i >= 0) { const k = back((t - CAPS[i][0]) / 0.12); T('cap', 0, 0.55 + 0.45 * k, 0.55 + 0.45 * k); }
}

window.__frame = function (t) {
  resetAll(); $('GM').removeAttribute('filter'); $('WG').removeAttribute('filter'); CAPY = 1420; SHK = 0; RED0 = 0; CAM = [540, 960, 1];
  let k = 0; for (let j = 0; j < SHOTS.length; j++) if (SHOTS[j][0] <= t) k = j;
  const t0 = SHOTS[k][0], t1 = k + 1 < SHOTS.length ? SHOTS[k + 1][0] : END;
  SHOTS[k][1](t - t0, t, t1 - t0);
  applyCam(t); captions(t);
};
window.addEventListener('load', () => { __frame(0); window.READY = true; });
