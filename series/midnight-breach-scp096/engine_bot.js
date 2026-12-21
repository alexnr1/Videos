// ---------------------------------------------------------------- captions: 1-3 words (one orange keyword) + a small sentence line
let capIdx = -2, CAPY = 1420, capY = -1, subIdx = -2, subY = -1;
function captions(t) {
  const CY = CAPY; PIV.cap = [540, CY]; let i = -1; for (let k = 0; k < CAPS.length; k++) if (t >= CAPS[k][0] && t < CAPS[k][1]) { i = k; break; }
  const g = $('cap');
  if (i !== capIdx || CY !== capY) { capIdx = i; capY = CY; g.innerHTML = '';
    if (i >= 0) { const [, , txt, red] = CAPS[i]; const ws = txt.split(' '); const sz = txt.length > 12 ? 104 : 124;
      const sp = ws.map((w, j) => `<tspan fill="${red[j] ? '#ff8a1e' : '#ffffff'}">${w}</tspan>`).join(' ');
      g.innerHTML = `<text x="540" y="${CY + 12}" text-anchor="middle" font-family="Anton" font-size="${sz}" fill="#000" opacity=".7" filter="url(#blur8)">${txt}</text>` +
        `<text x="540" y="${CY}" text-anchor="middle" font-family="Anton" font-size="${sz}" stroke="#000" stroke-width="${Math.round(sz * 0.16)}" stroke-linejoin="round" paint-order="stroke" letter-spacing="2">${sp}</text>`; } }
  if (i >= 0) { const k = back((t - CAPS[i][0]) / 0.12); T('cap', 0, 0.55 + 0.45 * k, 0.55 + 0.45 * k); }
  let j = -1; for (let k = 0; k < SUBS.length; k++) if (t >= SUBS[k][0] && t < SUBS[k][1]) { j = k; break; }
  const s = $('sub');
  if (j !== subIdx || CY !== subY) { subIdx = j; subY = CY; s.innerHTML = '';
    if (j >= 0 && CY < 2000) { const txt = SUBS[j][2].toUpperCase(); const sz = txt.length > 40 ? 34 : 40;
      s.innerHTML = `<text x="540" y="${CY + 92}" text-anchor="middle" font-family="Anton" font-size="${sz}" fill="#d6dbe4" stroke="#000" stroke-width="9" stroke-linejoin="round" paint-order="stroke" letter-spacing="1.5">${txt}</text>`; } }
}
const KDRIM = $('KD_body').firstElementChild;
window.__frame = function (t) {
  resetAll(); $('S9').removeAttribute('filter'); KDRIM.setAttribute('filter', 'url(#rimRedR)');
  CAPY = 1420; SHK = 0; RED0 = 0; CAM = [540, 960, 1];
  let k = 0; for (let j = 0; j < SHOTS.length; j++) if (SHOTS[j][0] <= t) k = j;
  const t0 = SHOTS[k][0], t1 = k + 1 < SHOTS.length ? SHOTS[k + 1][0] : END;
  SHOTS[k][1](t - t0, t, t1 - t0);
  applyCam(t); captions(t);
};
window.addEventListener('load', () => { __frame(0); window.READY = true; });
