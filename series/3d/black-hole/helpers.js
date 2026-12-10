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
  ctx.save(); ctx.font = `900 24px ${FONT}`; let w = Math.max(ctx.measureText(l1).width, 220) + 40; if (l2) { ctx.font = `700 17px ${FONT}`; w = Math.max(w, ctx.measureText(l2).width + 40); ctx.font = `900 24px ${FONT}`; } ctx.translate(-(x + w + 20) * ((1 - k) + out), 0);
  ctx.fillStyle = 'rgba(8,14,34,.86)'; ctx.beginPath(); roundRect(x, y, w, l2 ? 74 : 46, 12); ctx.fill(); ctx.fillStyle = col; ctx.fillRect(x, y, 8, l2 ? 74 : 46);
  ctx.fillStyle = '#ffffff'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillText(l1, x + 22, y + 23);
  if (l2) { ctx.fillStyle = '#9fdcff'; ctx.font = `700 17px ${FONT}`; ctx.fillText(l2, x + 22, y + 54); } ctx.restore();
}
function stamp(txt, t, t0, t1, x, y, col = '#ff5a4f') { if (t < t0 || t > t1) return; const k = seg(t, t0, t0 + 0.18, lin), s = lerp(2.4, 1, k), a = Math.min(1, k * 2) * (1 - seg(t, t1 - 0.25, t1));
  ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y); ctx.rotate(-0.18); ctx.scale(s, s); ctx.font = `900 34px ${FONT}`; const w = ctx.measureText(txt).width + 30;
  ctx.strokeStyle = col; ctx.lineWidth = 5; ctx.strokeRect(-w / 2, -26, w, 52); ctx.fillStyle = col; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(txt, 0, 2); ctx.restore(); }
function poofFx(c, t, t0) { if (t < t0 || t > t0 + 0.8) return; const k = (t - t0) / 0.8; ctx.save(); for (let i = 0; i < 12; i++) { const a = i / 12 * 2 * PI; ctx.globalAlpha = 1 - k; ctx.fillStyle = '#ffffff'; ctx.strokeStyle = INK; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.arc(c[0] + Math.cos(a) * (40 + 120 * k), c[1] + Math.sin(a) * (40 + 120 * k), 22 * (1 - k * 0.5), 0, 2 * PI); ctx.fill(); ctx.stroke(); } ctx.restore(); }
function vign(a) { if (a <= 0) return; const g = ctx.createRadialGradient(W / 2, H / 2, 160, W / 2, H / 2, 600); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${a})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
