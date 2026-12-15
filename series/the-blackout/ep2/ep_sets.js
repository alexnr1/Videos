
// ================================================================ SETS (upgraded): the apartment, the bathroom, the street
const STOPPED = '7:42';
function wallClock(x, y, r = 22) { ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * PI); fs('#e8e2d0', 3); ctx.strokeStyle = OL; ctx.lineWidth = 2; for (let i = 0; i < 12; i++) { const a = i / 12 * 2 * PI; ctx.beginPath(); ctx.moveTo(x + Math.cos(a) * r * 0.78, y + Math.sin(a) * r * 0.78); ctx.lineTo(x + Math.cos(a) * r * 0.9, y + Math.sin(a) * r * 0.9); ctx.stroke(); }
  const hand = (a, L, w) => { ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + Math.cos(a - PI / 2) * L, y + Math.sin(a - PI / 2) * L); ctx.stroke(); }; hand((7 + 42 / 60) / 12 * 2 * PI, r * 0.5, 3); hand(42 / 60 * 2 * PI, r * 0.75, 2); }
function windowSky(t, wx, wy, ww, wh, o) { const sky = o.sky || 'night'; const sk = ctx.createLinearGradient(0, wy, 0, wy + wh);
  if (sky === 'day') { sk.addColorStop(0, '#6c7a96'); sk.addColorStop(1, '#a8a49c'); } else if (sky === 'dusk') { sk.addColorStop(0, '#3a2c5a'); sk.addColorStop(1, '#e48a54'); } else { sk.addColorStop(0, '#070b1e'); sk.addColorStop(1, '#18203e'); }
  ctx.fillStyle = sk; ctx.fillRect(wx, wy, ww, wh); if (sky === 'night' && !o.rain) stars(t, 30, 0.6); if (sky === 'day') clouds(t, wy + 10, 'rgba(200,205,215,.35)', 1, 4, 0.5);
  for (let i = 0; i < 9; i++) { const bx = wx + i * 32 - 8, bh = 70 + 110 * hash(i + 40); ctx.fillStyle = sky === 'day' ? '#4a5268' : sky === 'dusk' ? '#2a2238' : '#0e1428'; ctx.fillRect(bx, wy + wh - bh, 30, bh);
    for (let r = 0; r < bh / 16 - 1; r++) for (let c = 0; c < 2; c++) if (hash(i * 13 + r * 3 + c) < 0.55) { ctx.fillStyle = sky === 'day' ? 'rgba(30,34,50,.55)' : 'rgba(30,34,50,.9)'; ctx.fillRect(bx + 5 + c * 12, wy + wh - bh + 7 + r * 16, 7, 8); } }
  if (o.rain) { rain(t, 0.35, wx, wy, ww, wh, 50); glassDrops(t, wx, wy, ww, wh); } }
function room(t, o = {}) {   // the apartment: kitchen left, door middle, window right (same layout as Day 1, now textured)
  tex('wall', 0, 0, W, G); aoBand(0, 0, W, 70, 0.55, 0);
  ctx.fillStyle = '#20263e'; ctx.fillRect(0, G - 112, W, 112); for (let x = 14; x < W; x += 92) { ctx.strokeStyle = 'rgba(0,0,0,.35)'; ctx.lineWidth = 2; ctx.strokeRect(x, G - 98, 74, 80); ctx.strokeStyle = 'rgba(255,255,255,.05)'; ctx.strokeRect(x + 2, G - 96, 74, 80); }
  rect(0, G - 118, W, 8, '#3a4264', 2);
  tex('wood', 0, G, W, H - G); const fg = ctx.createLinearGradient(0, G, 0, H); fg.addColorStop(0, 'rgba(0,0,0,.45)'); fg.addColorStop(1, 'rgba(0,0,0,.05)'); ctx.fillStyle = fg; ctx.fillRect(0, G, W, H - G);
  rect(0, G - 12, W, 13, '#1a1f33', 2); aoBand(0, G - 40, W, 28, 0.25, 1);
  // rug
  ctx.save(); ctx.beginPath(); ctx.ellipse(740, G + 30, 210, 22, 0, 0, 2 * PI); ctx.fillStyle = '#5a2e36'; ctx.fill(); ctx.strokeStyle = '#8a5a4a'; ctx.lineWidth = 3; ctx.setLineDash([6, 5]); ctx.beginPath(); ctx.ellipse(740, G + 30, 196, 16, 0, 0, 2 * PI); ctx.stroke(); ctx.restore();
  // kitchen: tiled backsplash, cupboard, counter, stove, fridge
  tex('tile', 132, G - 230, 176, 130); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.strokeRect(132, G - 230, 176, 130);
  rect(150, G - 318, 140, 76, '#3a4058'); shadeRect(150, G - 318, 140, 76); ctx.strokeStyle = 'rgba(0,0,0,.4)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(220, G - 318); ctx.lineTo(220, G - 242); ctx.stroke(); ctx.fillStyle = '#9aa0b0'; ctx.fillRect(208, G - 284, 4, 12); ctx.fillRect(228, G - 284, 4, 12); aoBand(150, G - 242, 140, 14, 0.4, 0);
  rect(140, G - 92, 160, 92, '#454a62'); shadeRect(140, G - 92, 160, 92); rect(132, G - 102, 176, 12, '#7a8098'); for (let k = 0; k < 2; k++) { ctx.fillStyle = '#2a2e40'; ctx.fillRect(152 + k * 74, G - 80, 62, 70); ctx.fillStyle = '#9aa0b0'; ctx.fillRect(178 + k * 74, G - 70, 10, 3); }
  rect(196, G - 128, 44, 28, '#8a90a0'); ctx.fillStyle = '#5a607a'; ctx.fillRect(236, G - 122, 26, 5);
  if (o.pan) for (let i = 0; i < 3; i++) { const q = (t * 0.7 + i / 3) % 1; ctx.fillStyle = `rgba(255,255,255,${0.25 * (1 - q)})`; blob(218 + 8 * Math.sin(i + t * 2), G - 135 - q * 50, 8 + 8 * q); }
  rect(40, G - 214, 92, 214, '#d4d8e2'); shadeRect(40, G - 214, 92, 214, 0.45); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(40, G - 132); ctx.lineTo(132, G - 132); ctx.stroke();
  ctx.fillStyle = '#7a8090'; ctx.fillRect(118, G - 196, 6, 44); ctx.fillRect(118, G - 118, 6, 48); [['#e85a4a', 62, G - 180], ['#4ab0e8', 82, G - 168], ['#f0c040', 70, G - 100]].forEach(([c, x, y]) => { ctx.fillStyle = c; ctx.fillRect(x, y, 9, 9); });
  if (o.fridgeOpen) { rect(44, G - 210, 82, 76, '#1c2030', 2); ctx.fillStyle = '#3a3f55'; ctx.fillRect(48, G - 172, 74, 3); rect(54, G - 200, 16, 26, '#f4f0e6', 2); rect(76, G - 194, 30, 20, '#c86060', 2); ctx.beginPath(); ctx.ellipse(94, G - 160, 16, 6, 0, 0, 2 * PI); fs('#e0c080', 2);
    ctx.save(); ctx.translate(40, G - 210); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-46, -14); ctx.lineTo(-46, 90); ctx.lineTo(0, 76); ctx.closePath(); fs('#c4c8d4', 3); ctx.restore(); }
  // door + frame
  rect(410, G - 262, 140, 262, '#2a2030', 3); ctx.save(); ctx.translate(o.doorDx || 0, 0); rect(420, G - 252, 120, 252, '#6a4630'); ctx.save(); ctx.beginPath(); ctx.rect(420, G - 252, 120, 252); ctx.clip(); ctx.globalAlpha = 0.35; tex('wood', 420, G - 252, 120, 252); ctx.restore();
  shadeRect(420, G - 252, 120, 252, 0.4); for (const [y, h] of [[G - 236, 100], [G - 122, 106]]) { ctx.strokeStyle = 'rgba(0,0,0,.45)'; ctx.lineWidth = 3; ctx.strokeRect(436, y, 88, h); ctx.strokeStyle = 'rgba(255,255,255,.1)'; ctx.lineWidth = 2; ctx.strokeRect(439, y + 3, 88, h); }
  ctx.fillStyle = '#d8b04a'; blob(522, G - 120, 6); rect(514, G - 160, 14, 10, '#b89030', 2); ctx.restore();
  wallClock(480, G - 300);
  // ceiling lamp
  ctx.strokeStyle = '#1a1c26'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(360, 0); ctx.lineTo(360, 60); ctx.stroke(); ctx.beginPath(); ctx.moveTo(328, 86); ctx.quadraticCurveTo(360, 46, 392, 86); ctx.closePath(); fs(o.lampOn ? '#ffe9a8' : '#3a3f55');
  // framed picture
  rect(568, G - 250, 50, 62, '#8a6a3a', 3); ctx.fillStyle = '#2a4a5a'; ctx.fillRect(575, G - 243, 36, 48); ctx.fillStyle = '#4a7a6a'; ctx.beginPath(); ctx.moveTo(575, G - 205); ctx.lineTo(590, G - 225); ctx.lineTo(611, G - 200); ctx.lineTo(611, G - 195); ctx.lineTo(575, G - 195); ctx.fill();
  // window: sky, curtains, sill
  const wx = 650, wy = 70, ww = 250, wh = 220; ctx.save(); ctx.beginPath(); ctx.rect(wx, wy, ww, wh); ctx.clip(); windowSky(t, wx, wy, ww, wh, o); ctx.restore();
  ctx.strokeStyle = '#c8ccd8'; ctx.lineWidth = 8; ctx.strokeRect(wx, wy, ww, wh); ctx.beginPath(); ctx.moveTo(wx + ww / 2, wy); ctx.lineTo(wx + ww / 2, wy + wh); ctx.moveTo(wx, wy + wh / 2); ctx.lineTo(wx + ww, wy + wh / 2); ctx.stroke(); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.strokeRect(wx - 5, wy - 5, ww + 10, wh + 10);
  rect(wx - 16, wy + wh + 4, ww + 32, 12, '#c8ccd8', 3); aoBand(wx - 16, wy + wh + 16, ww + 32, 18, 0.35, 0);
  for (const [cx, f] of [[wx - 30, 1], [wx + ww + 30, -1]]) { ctx.save(); ctx.beginPath(); ctx.moveTo(cx - 22, wy - 22); ctx.lineTo(cx + 22, wy - 22); ctx.quadraticCurveTo(cx + 10 * f, wy + 140, cx + 26, wy + wh + 40); ctx.lineTo(cx - 26, wy + wh + 40); ctx.quadraticCurveTo(cx - 10 * f, wy + 140, cx - 22, wy - 22); ctx.closePath(); ctx.fillStyle = '#5a2e46'; ctx.fill(); ctx.clip();
    for (let k = -2; k <= 2; k++) { const g = ctx.createLinearGradient(cx + k * 10 - 5, 0, cx + k * 10 + 5, 0); g.addColorStop(0, 'rgba(0,0,0,.3)'); g.addColorStop(0.5, 'rgba(255,255,255,.08)'); g.addColorStop(1, 'rgba(0,0,0,.3)'); ctx.fillStyle = g; ctx.fillRect(cx + k * 10 - 5, wy - 30, 10, wh + 80); } ctx.restore(); ctx.strokeStyle = OL; ctx.lineWidth = 2.5; ctx.stroke(); }
  rect(wx - 60, wy - 30, ww + 120, 8, '#3a3040', 2);
  // sofa with cushions, coffee table
  rect(612, G - 118, 30, 118, '#4a3456'); rect(858, G - 118, 30, 118, '#4a3456'); ctx.save(); ctx.beginPath(); roundRect(632, G - 150, 236, 80, 14); ctx.fillStyle = '#54405e'; ctx.fill(); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.stroke(); ctx.restore();
  rect(630, G - 74, 240, 74, '#5a466a'); shadeRect(630, G - 74, 240, 74, 0.35, 1); ctx.strokeStyle = 'rgba(0,0,0,.35)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(750, G - 74); ctx.lineTo(750, G - 20); ctx.stroke();
  ctx.save(); ctx.beginPath(); roundRect(648, G - 140, 54, 46, 12); fs('#c8a24a', 2.5); ctx.restore();
  if (o.table !== false) { rect(690, G - 44, 150, 10, '#6a4a32', 2.5); rect(702, G - 34, 8, 34, '#4a3222', 2); rect(820, G - 34, 8, 34, '#4a3222', 2); }
  aoBand(0, G, W, 18, 0.35, 0);
}
function bathroom(t, o = {}) {   // tiles, a toilet (left), the filled bathtub (right), a small frosted window
  tex('tile', 0, 0, W, G); aoBand(0, 0, W, 80, 0.5, 0); tex('floortile', 0, G, W, H - G); aoBand(0, G, W, 30, 0.45, 0);
  const fx = 560, fy = 50; rect(fx, fy, 160, 90, '#c8d0e0', 4); const fg = ctx.createLinearGradient(0, fy, 0, fy + 90); fg.addColorStop(0, o.night ? '#1c2440' : '#b8c4d8'); fg.addColorStop(1, o.night ? '#121830' : '#8a98b0'); ctx.fillStyle = fg; ctx.fillRect(fx + 6, fy + 6, 148, 78); ctx.fillStyle = 'rgba(255,255,255,.12)'; for (let i = 0; i < 40; i++) blob(fx + 10 + hash(i) * 140, fy + 10 + hash(i + 1) * 70, 2 + 2 * hash(i + 2));
  // bathtub (filled on Day 1)
  ctx.beginPath(); ctx.moveTo(420, G - 140); ctx.lineTo(900, G - 140); ctx.lineTo(880, G); ctx.lineTo(440, G); ctx.closePath(); fs('#eef0f4', 4); shadeRect(420, G - 140, 480, 140, 0.25, 1);
  ctx.save(); ctx.beginPath(); ctx.moveTo(432, G - 128); ctx.lineTo(888, G - 128); ctx.lineTo(870, G - 12); ctx.lineTo(450, G - 12); ctx.closePath(); ctx.clip(); ctx.fillStyle = '#c4c8d4'; ctx.fillRect(420, G - 140, 480, 140);
  const lv = o.tub ?? 0.82; const wg = ctx.createLinearGradient(0, G - 12 - 116 * lv, 0, G); wg.addColorStop(0, 'rgba(110,180,240,.95)'); wg.addColorStop(1, 'rgba(40,100,170,.95)'); ctx.fillStyle = wg; ctx.fillRect(420, G - 12 - 116 * lv, 480, 140);
  ctx.strokeStyle = 'rgba(255,255,255,.35)'; ctx.lineWidth = 2; for (let k = 0; k < 4; k++) { ctx.beginPath(); const y = G - 10 - 116 * lv + 3; ctx.moveTo(460 + k * 110 + 10 * Math.sin(t + k), y); ctx.lineTo(500 + k * 110 + 10 * Math.sin(t + k), y); ctx.stroke(); } ctx.restore();
  rect(840, G - 196, 14, 58, '#8a90a0', 2); rect(820, G - 202, 50, 12, '#9aa0b0', 2);
  // toilet
  const x = o.tx ?? 250; rect(x - 40, G - 190, 80, 66, '#eef0f4'); shadeRect(x - 40, G - 190, 80, 66, 0.35); rect(x - 44, G - 198, 88, 10, '#f4f6f8'); rect(x - 52, G - 178, 14, 6, '#9aa0b0', 2);
  if (o.cut) { ctx.save(); ctx.beginPath(); ctx.rect(x - 32, G - 182, 64, 50); ctx.clip(); ctx.fillStyle = '#1a2030'; ctx.fillRect(x - 32, G - 182, 64, 50); ctx.fillStyle = 'rgba(80,160,230,.85)'; ctx.fillRect(x - 32, G - 132 - 46 * (o.cut === 'full' ? 1 : 0.05), 64, 60); ctx.restore(); ctx.strokeStyle = '#ff4a4a'; ctx.lineWidth = 3; ctx.strokeRect(x - 32, G - 182, 64, 50); }
  ctx.beginPath(); ctx.moveTo(x - 52, G - 112); ctx.lineTo(x + 52, G - 112); ctx.quadraticCurveTo(x + 48, G - 60, x + 18, G - 50); ctx.lineTo(x + 22, G); ctx.lineTo(x - 22, G); ctx.lineTo(x - 18, G - 50); ctx.quadraticCurveTo(x - 48, G - 60, x - 52, G - 112); ctx.closePath(); fs('#eef0f4', 3.5); shadeRect(x - 52, G - 112, 104, 112, 0.3);
  rect(x - 56, G - 124, 112, 12, '#f8f9fb', 3); ctx.fillStyle = 'rgba(70,140,210,.8)'; ctx.beginPath(); ctx.ellipse(x, G - 116, 40, 3, 0, 0, 2 * PI); ctx.fill();
  rect(28, G - 80, 46, 80, '#3a4058'); shadeRect(28, G - 80, 46, 80); ctx.fillStyle = '#e8e4d8'; ctx.beginPath(); ctx.ellipse(51, G - 92, 14, 14, 0, 0, 2 * PI); ctx.fill(); ctx.strokeStyle = OL; ctx.lineWidth = 2; ctx.stroke();
}
// street with brick buildings, a far skyline, sidewalk and asphalt.  tod: day | dusk | night.  off scrolls (parallax)
function sky(t, tod) { const g = ctx.createLinearGradient(0, 0, 0, 400);
  if (tod === 'dusk') { g.addColorStop(0, '#221c48'); g.addColorStop(0.55, '#a8505a'); g.addColorStop(1, '#f2a25a'); } else if (tod === 'night') { g.addColorStop(0, '#04060f'); g.addColorStop(1, '#141c3a'); } else { g.addColorStop(0, '#56627e'); g.addColorStop(1, '#a49c96'); }
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, 410);
  if (tod === 'dusk') { bloom(760, 330, 260, '255,190,110', 0.5); ctx.fillStyle = '#ffd88a'; blob(760, 330, 34); clouds(t, 60, 'rgba(120,60,90,.55)', 1, 5, 0.8); }
  else if (tod === 'night') stars(t, 90, 0.7); else clouds(t, 40, 'rgba(190,195,205,.45)', 1, 6, 1); }
function street(t, o = {}) { const tod = o.tod || 'day', off = o.off || 0; sky(t, tod);
  const far = tod === 'dusk' ? '#4a3050' : tod === 'night' ? '#0a0f22' : '#6a7288';
  for (let i = Math.floor(off * 0.3 / 70) - 1; i < Math.floor(off * 0.3 / 70) + 16; i++) { const bx = i * 70 - off * 0.3, bh = 120 + 130 * hash(i + 300); ctx.fillStyle = far; ctx.fillRect(bx, 400 - bh, 64, bh); if (hash(i + 301) > 0.6) ctx.fillRect(bx + 26, 400 - bh - 24, 4, 24); }
  if (tod !== 'night') fog(t, 250, 120, tod === 'dusk' ? 0.12 : 0.2, tod === 'dusk' ? '255,170,140' : '190,195,210');
  for (let i = Math.floor(off / 124) - 1; i < Math.floor(off / 124) + 10; i++) { const bx = i * 124 - off, bh = 180 + 120 * hash(i + 70), bw = 118; ctx.save(); ctx.beginPath(); ctx.rect(bx, 400 - bh, bw, bh); ctx.clip(); tex('brick', bx, 400 - bh, bw, bh, ['rgba(20,30,60,.25)', 'rgba(60,20,20,.15)', 'rgba(40,40,60,.35)'][Math.abs(i) % 3]);
      for (let r = 0; r < (bh - 60) / 44; r++) for (let c = 0; c < 3; c++) { const wx = bx + 12 + c * 36, wy = 400 - bh + 22 + r * 44; ctx.fillStyle = '#1a1e2c'; ctx.fillRect(wx, wy, 24, 30); ctx.fillStyle = 'rgba(160,180,220,.12)'; ctx.beginPath(); ctx.moveTo(wx, wy + 30); ctx.lineTo(wx + 24, wy); ctx.lineTo(wx + 24, wy + 10); ctx.lineTo(wx + 8, wy + 30); ctx.fill(); ctx.fillStyle = '#8a8478'; ctx.fillRect(wx - 3, wy + 30, 30, 3); }
      ctx.restore(); rect(bx, 400 - bh, bw, bh, 'rgba(0,0,0,0)', 3); rect(bx - 3, 400 - bh - 8, bw + 6, 10, '#3a3040', 2); shadeRect(bx, 400 - bh, bw, bh, 0.3);
      if (hash(i + 71) > 0.55) { ctx.beginPath(); ctx.moveTo(bx + 10, 336); ctx.lineTo(bx + bw - 10, 336); ctx.lineTo(bx + bw, 356); ctx.lineTo(bx, 356); ctx.closePath(); fs(['#8a2a2a', '#2a5a4a', '#2a3a6a'][Math.abs(i) % 3], 2.5); for (let k = 0; k < 6; k++) { ctx.fillStyle = 'rgba(255,255,255,.12)'; ctx.fillRect(bx + 4 + k * 20, 340, 8, 15); } }
      rect(bx + 46, 352, 26, 48, '#22202a', 2); }
  aoBand(0, 360, W, 40, 0.3, 1);
  tex('concrete', -(off % 120), 398, W + 120, 36); rect(-4, 432, W + 8, 6, '#6a6e78', 2); tex('asphalt', -(off % 96), 438, W + 96, H - 438); ctx.fillStyle = 'rgba(0,0,0,.25)'; ctx.fillRect(0, 438, W, 12);
  ctx.fillStyle = '#c8b84a'; for (let x = -(off % 140); x < W; x += 140) ctx.fillRect(x, 500, 70, 5);
  for (let x = 90 - (off % 330); x < W + 40; x += 330) { rect(x, 236, 7, 164, '#2a2e3c', 2); rect(x - 26, 232, 34, 8, '#2a2e3c', 2); ctx.beginPath(); ctx.ellipse(x - 24, 244, 12, 6, 0, 0, 2 * PI); fs('#3a3f55', 2); }
  if (tod === 'dusk') { ctx.fillStyle = 'rgba(255,160,90,.08)'; ctx.fillRect(0, 0, W, H); }
}
function car(x, y, s, col, f = 1, o = {}) { ctx.save(); ctx.translate(x, y); ctx.scale(s * f, s); const g = ctx.createRadialGradient(0, -6, 0, 0, -6, 100); g.addColorStop(0, 'rgba(0,0,0,.45)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.save(); ctx.scale(1, 0.15); ctx.fillStyle = g; ctx.fillRect(-100, -140, 200, 200); ctx.restore();
  ctx.beginPath(); roundRect(-84, -52, 168, 38, 12); fs(col); ctx.beginPath(); ctx.moveTo(-48, -52); ctx.lineTo(-28, -84); ctx.lineTo(36, -84); ctx.lineTo(56, -52); ctx.closePath(); fs(col); shadeRect(-84, -84, 168, 70, 0.3, 1);
  ctx.fillStyle = '#7a9ab8'; ctx.beginPath(); ctx.moveTo(-26, -78); ctx.lineTo(-2, -78); ctx.lineTo(-2, -56); ctx.lineTo(-40, -56); ctx.closePath(); ctx.fill(); ctx.beginPath(); ctx.moveTo(4, -78); ctx.lineTo(32, -78); ctx.lineTo(46, -56); ctx.lineTo(4, -56); ctx.closePath(); ctx.fill(); ctx.fillStyle = 'rgba(255,255,255,.25)'; ctx.fillRect(8, -76, 6, 18);
  ctx.fillStyle = '#1a1c26'; blob(-50, -14, 18); blob(50, -14, 18); ctx.fillStyle = '#8a90a0'; blob(-50, -14, 7); blob(50, -14, 7);
  ctx.fillStyle = o.brake ? '#ff3030' : '#7a2020'; ctx.fillRect(-86, -46, 8, 10); ctx.fillStyle = '#fff6c8'; ctx.fillRect(78, -46, 8, 10); ctx.restore();
  if (o.brake) bloom(x - 82 * s * f, y - 41 * s, 40 * s, '255,40,40', 0.5); if (o.lights) bloom(x + 82 * s * f, y - 41 * s, 50 * s, '255,240,200', 0.35); }
function schoolFront(t, x0, tod = 'day') { ctx.save(); ctx.beginPath(); ctx.rect(x0, 150, 560, 250); ctx.clip(); tex('brick', x0, 150, 560, 250, tod === 'dusk' ? 'rgba(80,30,40,.3)' : 'rgba(30,20,20,.1)'); ctx.restore(); rect(x0, 150, 560, 250, 'rgba(0,0,0,0)', 3); shadeRect(x0, 150, 560, 250, 0.25);
  rect(x0 - 8, 136, 576, 18, '#5a4a40', 3); for (let r = 0; r < 2; r++) for (let c = 0; c < 6; c++) { if (r === 1 && (c === 2 || c === 3)) continue; const wx = x0 + 24 + c * 88, wy = 180 + r * 100; rect(wx, wy, 60, 64, '#1c2232', 3); ctx.strokeStyle = '#c8c0b0'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(wx + 30, wy); ctx.lineTo(wx + 30, wy + 64); ctx.moveTo(wx, wy + 32); ctx.lineTo(wx + 60, wy + 32); ctx.stroke(); ctx.fillStyle = 'rgba(170,190,230,.12)'; ctx.fillRect(wx + 4, wy + 4, 22, 24); }
  rect(x0 + 200, 286, 160, 114, '#3a2a2a'); rect(x0 + 214, 300, 62, 100, '#22202a', 2); rect(x0 + 284, 300, 62, 100, '#22202a', 2); rect(x0 + 190, 262, 180, 26, '#e8e0c8', 3); txt('PUBLIC SCHOOL', x0 + 280, 276, 17, '#2a2433', 'center', 0); }
function flag(t, x, y, w = 70, h = 44) { ctx.save(); ctx.beginPath(); for (let i = 0; i <= 12; i++) { const u = i / 12, dy = 5 * Math.sin(t * 5 - u * 6) * u; i ? ctx.lineTo(x + u * w, y + dy) : ctx.moveTo(x, y); } for (let i = 12; i >= 0; i--) { const u = i / 12, dy = 5 * Math.sin(t * 5 - u * 6) * u; ctx.lineTo(x + u * w, y + h + dy); } ctx.closePath(); ctx.fillStyle = '#2a5aa8'; ctx.fill(); ctx.clip();
  ctx.fillStyle = 'rgba(255,255,255,.85)'; for (let k = 0; k < 3; k++) ctx.fillRect(x, y + 8 + k * 13, w, 4); ctx.fillStyle = '#ffcf33'; blob(x + 14, y + 12, 6); ctx.restore(); ctx.strokeStyle = OL; ctx.lineWidth = 2; ctx.stroke(); }
function flagpole(t, x, base) { rect(x - 3, base - 300, 6, 300, '#b8bcc8', 2); ctx.fillStyle = '#ffcf33'; blob(x, base - 302, 6); flag(t, x + 3, base - 290); rect(x - 22, base - 10, 44, 10, '#6a6e78', 2); }
function truck(x, y, s = 1) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); const g = ctx.createRadialGradient(0, 0, 0, 0, 0, 140); g.addColorStop(0, 'rgba(0,0,0,.4)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.save(); ctx.scale(1, 0.12); ctx.fillStyle = g; ctx.fillRect(-150, -150, 300, 300); ctx.restore();
  rect(-130, -150, 190, 126, '#e8e8ec'); shadeRect(-130, -150, 190, 126, 0.3); rect(60, -110, 70, 86, '#3a6aa8'); ctx.fillStyle = '#9ac4e8'; ctx.fillRect(84, -102, 36, 30); txt('WATER', -35, -110, 30, '#2a5aa8', 'center', 0); ctx.fillStyle = '#2a5aa8'; ctx.fillRect(-120, -78, 170, 6);
  ctx.fillStyle = '#1a1c26'; blob(-90, -20, 20); blob(90, -20, 20); ctx.fillStyle = '#8a90a0'; blob(-90, -20, 8); blob(90, -20, 8); ctx.restore(); }
function waterPack(x, y, s = 1) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); rect(-20, -16, 40, 26, 'rgba(160,210,255,.55)', 2); for (let k = 0; k < 3; k++) { ctx.fillStyle = 'rgba(70,150,230,.9)'; ctx.fillRect(-16 + k * 12, -12, 8, 20); ctx.fillStyle = '#e8f0ff'; ctx.fillRect(-15 + k * 12, -16, 6, 4); } ctx.restore(); }
function radio(x, y, s = 1, t = 0, on = 0, crank = 0) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.strokeStyle = '#8a90a0'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(30, -30); ctx.lineTo(52, -88); ctx.stroke(); ctx.beginPath(); roundRect(-46, -32, 92, 56, 10); fs('#d86a2a', 3); shadeRect(-46, -32, 92, 56, 0.3, 1);
  ctx.fillStyle = '#1a1c26'; for (let i = 0; i < 5; i++) for (let j = 0; j < 4; j++) blob(-30 + i * 7, -18 + j * 8, 2); ctx.beginPath(); roundRect(6, -20, 32, 18, 4); fs(on ? '#f4e8a0' : '#3a3f55', 2); if (on) bloom(22, -11, 30, '255,230,150', 0.3); ctx.fillStyle = OL; ctx.fillRect(20 + 6 * Math.sin(t), -19, 2, 16);
  ctx.save(); ctx.translate(48, 8); ctx.rotate(crank); ctx.strokeStyle = '#3a3f55'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(18, 0); ctx.stroke(); ctx.fillStyle = '#3a3f55'; blob(18, 0, 4); ctx.restore(); ctx.restore(); }
function towel(x, y, ang, s = 1) { ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s); ctx.beginPath(); ctx.moveTo(-30, -8); ctx.quadraticCurveTo(0, -16, 30, -8); ctx.lineTo(34, 18); ctx.quadraticCurveTo(0, 12, -34, 18); ctx.closePath(); fs('#4a8ac8', 2.5); ctx.fillStyle = 'rgba(255,255,255,.2)'; ctx.fillRect(-26, 4, 52, 3); ctx.restore(); }
function flame(x, y, s, t, seed = 0) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); for (const [c, k] of [['#ff6a1a', 1], ['#ffb02a', 0.65], ['#fff2a0', 0.35]]) { ctx.fillStyle = c; ctx.beginPath(); const w = 14 * k, h = 40 * k * (0.85 + 0.15 * Math.sin(t * 17 + seed)); ctx.moveTo(-w, 0); ctx.quadraticCurveTo(-w * 1.1, -h * 0.5, 3 * Math.sin(t * 9 + seed), -h); ctx.quadraticCurveTo(w * 1.1, -h * 0.5, w, 0); ctx.closePath(); ctx.fill(); } ctx.restore(); }
