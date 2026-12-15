
// ================================================================ HUD + captions
const CLK = { h1: '3:00 PM', h2: '3:00 PM', a1: '3:10 PM', a2: '3:15 PM', a4: '3:40 PM', a5: '4:05 PM', a8: '4:10 PM', a9: '4:30 PM', a10: '6:45 PM', b1: '3:01 PM', b2: '4:00 PM', b3: '4:02 PM', b4: '5:30 PM', b6: '6:10 PM', b7: '8:30 PM', b8: '11:50 PM', b10: '2:00 AM', b10b: '2:00 AM', c1: '11:00 PM', c2: '11:00 PM' };
const BAT = { h1: 46, h2: 46, a1: 45, a2: 45, a4: 43, a5: 42, a8: 42, a9: 41, a10: 38, b1: 46, b2: 45, b3: 45, b4: 44, b6: 43, b7: 41, b8: 40, b10: 39, b10b: 39, c1: 37, c2: 37 };
function hud(t) { const id = lineAt(t)[0]; if (!(id in CLK)) return; const bat = BAT[id], path = id[0] === 'a' ? ['PATH A', '#ffcf33'] : id[0] === 'b' ? ['PATH B', '#7fd4ff'] : null;
  ctx.save(); ctx.fillStyle = 'rgba(6,8,18,.78)'; roundRect(16, 14, 196, 54, 12); ctx.fill(); ctx.strokeStyle = '#ffcf33'; ctx.lineWidth = 2.5; ctx.stroke();
  txt('DAY 2', 30, 30, 14, '#ffcf33', 'left', 0); txt(CLK[id], 30, 52, 22, '#fff', 'left', 0);
  ctx.translate(150, 41); ctx.beginPath(); roundRect(0, -9, 34, 18, 4); ctx.strokeStyle = '#fff'; ctx.lineWidth = 2; ctx.stroke(); ctx.fillStyle = '#fff'; ctx.fillRect(35, -4, 3, 8); ctx.fillStyle = '#ffcf33'; ctx.fillRect(3, -6, 28 * bat / 100 + 2, 12); txt(bat + '%', 17, 19, 11, '#fff', 'center', 0); ctx.restore();
  if (path) chip(path[0], 270, 41, path[1], 18); }
const HL = /(\d[\d,.:]*\s*(?:%|PM|AM|million|degrees Celsius|hours)?|Path A|Path B|Jay|flagpole|stop sign|like a boxer|sideways|toward the edge|When in doubt, throw it out|carbon monoxide|Texas|flashlights|water|A if you went|B if you stayed|Day \d)/g;
function captions(t) { const c = CAPS.find(c => t >= c[0] && t < c[1]); if (!c) return; const k = seg(t, c[0], c[0] + 0.12, lin);
  ctx.save(); ctx.globalAlpha = k; ctx.font = FNT(30, 800); const s = c[2]; const parts = []; let last = 0; s.replace(HL, (m, _g, off) => { parts.push([s.slice(last, off), 0]); parts.push([m, 1]); last = off + m.length; return m; }); parts.push([s.slice(last), 0]);
  const w = parts.reduce((a, p) => a + ctx.measureText(p[0]).width, 0); let x = W / 2 - w / 2; const y = H - 40;
  ctx.fillStyle = 'rgba(5,7,15,.62)'; roundRect(W / 2 - w / 2 - 18, y - 26, w + 36, 52, 14); ctx.fill();
  ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round'; for (const [p, h] of parts) { ctx.lineWidth = 7; ctx.strokeStyle = OL; ctx.strokeText(p, x, y); ctx.fillStyle = h ? '#ffcf33' : '#fff'; ctx.fillText(p, x, y); x += ctx.measureText(p).width; } ctx.restore(); }
function holdTorch(x, f, face, o = {}) { const p = standPose(x, f, Object.assign({ face }, o)); p.hands = [Hrel(p, 34, 42), Hrel(p, 22, 50)]; return p; }
function info(t, title, col = '#ffcf33') { const g = ctx.createRadialGradient(W / 2, H * 0.45, 40, W / 2, H / 2, 620); g.addColorStop(0, '#16213f'); g.addColorStop(1, '#04060d'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.strokeStyle = 'rgba(120,150,220,.06)'; ctx.lineWidth = 1; for (let x = 0; x < W; x += 40) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); } for (let y = 0; y < H; y += 40) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
  for (let i = 0; i < 40; i++) { ctx.fillStyle = `rgba(180,200,255,${0.15 * (0.5 + 0.5 * Math.sin(t + i))})`; blob((hash(i) * W + t * 6 * hash(i + 1)) % W, (hash(i + 2) * H - t * 4) % H + (hash(i + 2) * H - t * 4 < 0 ? H : 0), 1 + hash(i + 3)); }
  if (title) { txt(title, W / 2, 62, 34, col); ctx.fillStyle = col; ctx.globalAlpha = 0.8; ctx.fillRect(W / 2 - 40, 88, 80, 4); ctx.globalAlpha = 1; } }
function card(x, y, w, h, col = '#16203a', edge = OL) { ctx.save(); ctx.fillStyle = 'rgba(0,0,0,.35)'; roundRect(x - w / 2 + 6, y - h / 2 + 8, w, h, 20); ctx.fill(); ctx.beginPath(); roundRect(x - w / 2, y - h / 2, w, h, 20); const g = ctx.createLinearGradient(0, y - h / 2, 0, y + h / 2); g.addColorStop(0, '#1e2a4a'); g.addColorStop(1, col); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = edge; ctx.lineWidth = 3; ctx.stroke(); ctx.restore(); }
function pathCard(t, t0, label, sub, col) { const u = t - t0; if (u < 0 || u > 1.7) return; const k = u < 0.25 ? outQ(u / 0.25) : u > 1.35 ? 1 - (u - 1.35) / 0.35 : 1;
  ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(4,6,12,.75)'; ctx.fillRect(0, 0, W, H); const bw = W * outQ(clamp(u / 0.3)); ctx.fillStyle = col; ctx.fillRect(W / 2 - bw / 2, H / 2 - 74, bw, 148);
  txt(label, W / 2, H / 2 - 14, 76, '#fff', 'center', 12); txt(sub, W / 2, H / 2 + 46, 26, '#0b0d16', 'center', 0); ctx.restore(); }
function xMark(x, y, r = 30) { ctx.strokeStyle = '#ff4a4a'; ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x - r, y - r); ctx.lineTo(x + r, y + r); ctx.moveTo(x + r, y - r); ctx.lineTo(x - r, y + r); ctx.stroke(); ctx.lineCap = 'butt'; }
function tick(x, y, r = 30) { ctx.strokeStyle = '#5dff9a'; ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x - r, y); ctx.lineTo(x - r * 0.3, y + r * 0.7); ctx.lineTo(x + r, y - r * 0.7); ctx.stroke(); ctx.lineCap = 'butt'; }
const winLight = (k = 0.6) => ({ at: [775, 180], r: 230, k });

// ================================================================ SCENES
function sHook(t) { const id = lineAt(t)[0], u = t - ls('h1'), d = le('h1') - ls('h1'), knocking = u < d * 0.55; const bang = knocking && (u % 0.75) < 0.1;
  room(t, { sky: 'day', doorDx: bang ? 3 * Math.sin(u * 90) : 0 });
  const p = standPose(0, 1, { face: u > d * 0.5 ? 'fear' : 'shock', lean: 0.05 }); YOU(300, G, 1.05, p, t);
  darkness(0.62, [winLight(0.75), { at: [300, G - 100], r: 140, k: 0.35 }]); shaft(t, [[660, 90], [900, 90], [640, H], [280, H]], 0.08);
  if (knocking) for (let k = 0; k < 4; k++) popAt(t, ls('h1') + k * 0.75, 480 + (k % 2 ? 40 : -40), 150 + (k % 2) * 30, () => { if (u - k * 0.75 < 0.45) txt('BANG', 0, 0, 40, '#ff6a6a', 'center', 8); }, 0.12);
  popAt(t, ls('h1') + d * 0.64, 230, 170, () => chip('A: GO', 0, 0, '#ffcf33', 30)); popAt(t, ls('h1') + d * 0.86, 730, 170, () => chip('B: STAY', 0, 0, '#7fd4ff', 30)); }
function sSplit(t) { const u = t - ls('h2'), k = outQ(clamp(u / 0.6)), mid = W / 2;
  ctx.save(); ctx.beginPath(); ctx.rect(0, 0, mid * k + (1 - k) * W, H); ctx.clip(); const off = t * 50; street(t, { tod: 'day', off });
  const jp = gaitPose(0, off, 1, { face: 'grin' }); shiftPose(jp, -jp.x, 0); JAY(250, 440, 0.95, jp, t); const yp = gaitPose(0, off + 20, 1, { face: 'focus' }); shiftPose(yp, -yp.x, 0); YOU(150, 440, 0.95, yp, t);
  ctx.fillStyle = 'rgba(255,190,80,.1)'; ctx.fillRect(0, 0, W, H); ctx.restore();
  if (k > 0.02) { ctx.save(); ctx.beginPath(); ctx.rect(mid * k + (1 - k) * W, 0, W, H); ctx.clip(); ctx.translate(240, 0); room(t, { sky: 'day' }); const yp2 = standPose(0, 1, { face: 'squint' }); yp2.hands[1] = Hrel(yp2, 44, 30); YOU(400, G, 1.0, yp2, t); ctx.translate(-240, 0);
    darkness(0.6, [{ at: [1015, 180], r: 200, k: 0.7 }]); ctx.fillStyle = 'rgba(80,150,255,.08)'; ctx.fillRect(0, 0, W, H); ctx.restore(); ctx.fillStyle = OL; ctx.fillRect(mid * k + (1 - k) * W - 3, 0, 6, H); }
  popAt(t, ls('h2') + 0.5, W / 4, 110, () => chip('PATH A: GO', 0, 0, '#ffcf33', 30)); popAt(t, ls('h2') + 1.5, W * 3 / 4, 110, () => chip('PATH B: STAY', 0, 0, '#7fd4ff', 30));
  if (t > le('h2') - 1.6) popAt(t, le('h2') - 1.6, W / 2, 230, () => txt('LIVE BOTH.', 0, 0, 64, '#fff', 'center', 12)); }
function sTitle(t) { const u = t - ls('h3'); ctx.fillStyle = '#03050b'; ctx.fillRect(0, 0, W, H); rain(t, 0.22); fog(t, 380, 120, 0.12);
  const p = holdTorch(0, 1, 'fear'); YOU(290, 470, 1.1, p, t); torch(290 + 44, 470 - 104, -0.22, 1.1);
  darkness(0.9, [{ at: [342, 362], cone: 1, ang: -0.22, len: 620, sp: 0.2 }]); beam(t, 344, 364, -0.22, 620, 0.2, 0.16);
  const fl = u < 0.6 ? (Math.sin(u * 60) > 0 ? 1 : 0.2) : 1; ctx.save(); ctx.globalAlpha = fl; txt('THE BLACKOUT', 640, 220, 76, '#fff', 'center', 12); ctx.restore();
  popAt(t, ls('h3') + 0.7, 640, 292, () => { txt('DAY 2:', -120, 0, 32, '#fff', 'center', 7); txt('TWO PATHS', 60, 0, 32, '#ffcf33', 'center', 7); }); }
function walkers(t, off, xs, face = ['focus', 'grin'], y = 440, s = 0.95, f = 1) { const yp = gaitPose(0, off + 20, f, { face: face[0] }); shiftPose(yp, -yp.x, 0); const jp = gaitPose(0, off, f, { face: face[1] }); shiftPose(jp, -jp.x, 0); JAY(xs[1], y, s, jp, t); YOU(xs[0], y, s, yp, t); return [yp, jp]; }
function sStreetA(t) { const id = lineAt(t)[0];
  if (id === 'a1') { const off = (t - ls('a1')) * 55; street(t, { tod: 'day', off }); const [yp] = walkers(t, off, [360, 460]); const h = hpos(360, 440, 0.95, yp, 1); torch(h[0], h[1], 0.1, 0.8); fog(t, 420, 80, 0.1); pathCard(t, ls('a1') - 0.1, 'PATH A: GO', 'TO THE SCHOOL', '#e0a81e'); return; }
  const u = t - ls('a2'); street(t, { tod: 'day', off: 700 });
  rect(760, 120, 8, 280, '#2a2e3c', 2); rect(600, 120, 168, 8, '#2a2e3c', 2); ctx.beginPath(); roundRect(600, 128, 34, 86, 6); fs('#1c1f2a', 3); for (let k = 0; k < 3; k++) { ctx.fillStyle = ['#3a1a1a', '#3a321a', '#1a3a22'][k]; blob(617, 146 + k * 26, 10); }
  const c1 = 1000 - 160 * Math.min(u, 1.5) - 80 * Math.max(0, Math.min(u - 3, 2)), c2 = -120 + 150 * Math.min(Math.max(u - 1, 0), 1.6);
  car(c2, 520, 1.15, '#8a3a3a', 1, { brake: u > 2.4 && u < 4, lights: 1 }); car(c1, 478, 1.0, '#2f6ab0', -1, { brake: u > 1.5 && u < 3, lights: 1 });
  const yp = standPose(0, 1, { face: 'squint' }); YOU(250, 436, 0.95, yp, t); const jp = standPose(0, 1, { face: 'frown' }); JAY(330, 436, 0.95, jp, t);
  popAt(t, ls('a2') + 1.0, 617, 250, () => chip('✕ DEAD', 0, 0, '#ff4a4a', 20)); if (u > 2.6) popAt(t, ls('a2') + 2.6, 480, 80, () => chip('WHO GOES FIRST?', 0, 0, '#ffcf33', 28)); }
function topCar(x, y, ang, col) { ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.beginPath(); roundRect(-26, -14, 52, 28, 7); fs(col, 2.5); ctx.fillStyle = 'rgba(160,200,240,.7)'; ctx.fillRect(4, -10, 10, 20); ctx.fillRect(-18, -10, 7, 20); ctx.fillStyle = '#fff6c8'; ctx.fillRect(22, -11, 4, 5); ctx.fillRect(22, 6, 4, 5); ctx.restore(); }
function stopSign(x, y, r = 18) { ctx.save(); ctx.translate(x, y); ctx.beginPath(); for (let i = 0; i < 8; i++) { const a = (i + 0.5) / 8 * 2 * PI; ctx.lineTo(Math.cos(a) * r, Math.sin(a) * r); } ctx.closePath(); fs('#d82a2a', 2.5); txt('STOP', 0, 1, r * 0.55, '#fff', 'center', 0); ctx.restore(); }
function sInfoJunction(t) { info(t, 'DEAD LIGHT = STOP SIGN'); const cx = W / 2, cy = 300, R = 60;
  ctx.save(); ctx.beginPath(); ctx.rect(cx - 400, cy - R, 800, 2 * R); ctx.rect(cx - R, 110, 2 * R, 420); ctx.clip(); tex('asphalt', 0, 0, W, H); ctx.restore(); ctx.strokeStyle = OL; ctx.lineWidth = 3; ctx.strokeRect(cx - 400, cy - R, 800, 2 * R); ctx.strokeRect(cx - R, 110, 2 * R, 420);
  ctx.fillStyle = 'rgba(255,255,255,.75)'; for (let k = -4; k <= 4; k++) { ctx.fillRect(cx - R - 22, cy - 50 + k * 0 + (k + 4) * 12.5 - 50 + 50, 14, 6); } ctx.fillStyle = '#fff'; ctx.fillRect(cx - R - 6, cy, 4, R); ctx.fillRect(cx + R + 2, cy - R, 4, R); ctx.fillRect(cx - R, cy - R - 6, R, 4); ctx.fillRect(cx, cy + R + 2, R, 4);
  ctx.beginPath(); roundRect(cx - 10, cy - 24, 20, 48, 5); fs('#1c1f2a', 2); for (let k = 0; k < 3; k++) { ctx.fillStyle = '#2a2a2a'; blob(cx, cy - 14 + k * 14, 5); }
  stopSign(cx - R - 34, cy + R + 30); stopSign(cx + R + 34, cy - R - 30); stopSign(cx - R - 34, cy - R - 30); stopSign(cx + R + 34, cy + R + 30);
  const t0 = ls('a3') + 3.2, arr = [[-1, 0], [0, -1], [1, 0], [0, 1]], col = ['#e8413c', '#2f7fe0', '#5aa040', '#d8a020'];
  arr.forEach(([dx, dy], i) => { const go = t0 + i * 1.5, q = clamp((t - go) / 1.4), side = [[0, 1], [-1, 0], [0, -1], [1, 0]][i], lane = 30;
    const sx = cx + dx * (R + 50) + side[0] * lane, sy = cy + dy * (R + 50) + side[1] * lane; const app = clamp((t - ls('a3') - 0.4) / 1.6), ox = -dx * (1 - outQ(app)) * 200, oy = -dy * (1 - outQ(app)) * 120; const k = inOutQ(q);
    const x = sx + ox - dx * k * 2 * (R + 50) * 1.6 * 0 - dx * k * (2 * R + 160), y = sy + oy - dy * k * (2 * R + 160); topCar(x - ox * 0 , y, Math.atan2(-dy, -dx), col[i]);
    if (t > t0 - 0.5 && q < 1) popAt(t, t0 - 0.5, sx + side[0] * 34 - dx * 10, sy + side[1] * 34 - dy * 10, () => { ctx.beginPath(); ctx.arc(0, 0, 14, 0, 2 * PI); fs(q > 0 ? '#5dff9a' : '#fff', 2); txt(String(i + 1), 0, 1, 16, OL, 'center', 0); }); });
  popAt(t, ls('a3') + 1.2, cx + 260, 160, () => chip('STOP. LOOK. GO.', 0, 0, '#5dff9a', 22)); }
const inOutQ = k => { k = clamp(k); return k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; };
function queue(t, n, x0, dx, y, s, rows = 2) { for (let r = rows - 1; r >= 0; r--) for (let i = 0; i < n; i++) { const p = standPose(0, 1, { face: hash(i + r * 50) > 0.6 ? 'frown' : 'neutral', lean: 0.03 * Math.sin(t + i) }); p.headTilt = 0.05 * Math.sin(t * 0.8 + i); GREY(x0 + i * dx + r * 18, y + r * 26, s * (1 + r * 0.1), p, t + i * 3); } }
function sSchool(t) { const u = t - ls('a4'), pan = 30 * seg(t, ls('a4'), le('a4'), lin); ctx.save(); ctx.translate(-pan, 0); sky(t, 'day'); ctx.fillStyle = '#5a6278'; for (let i = 0; i < 14; i++) ctx.fillRect(i * 80, 260 - 60 * hash(i + 300), 72, 160);
  schoolFront(t, 340); tex('concrete', 0, 400, W + 60, H - 400); aoBand(0, 400, W + 60, 20, 0.4, 0); flagpole(t, 250, 420); truck(860, 470, 0.95);
  queue(t, 10, 190, 64, 452, 0.62); const yp = standPose(0, 1, { face: 'shock' }); YOU(120, 474, 0.74, yp, t); const jp = standPose(0, 1, { face: 'frown' }); JAY(66, 474, 0.74, jp, t); ctx.restore();
  fog(t, 320, 80, 0.12, '200,205,215'); popAt(t, ls('a4') + 1.4, 300, 80, () => chip('HUNDREDS OF PEOPLE', 0, 0, '#ffcf33', 24)); popAt(t, ls('a4') + 3.4, 720, 80, () => chip('1 TRUCK OF WATER', 0, 0, '#7fd4ff', 24)); }
function sCrowd(t) { const id = lineAt(t)[0], S = EV.SURGE, surge = id === 'a5' ? seg(t, S - 0.2, S + 0.4) * (1 - 0.6 * seg(t, S + 2.5, le('a5'))) : 0.25, sway = (x, i) => x + surge * (36 + 14 * Math.sin(t * 6 + i)) + 4 * Math.sin(t * 1.3 + i);
  ctx.save(); ctx.beginPath(); ctx.rect(0, 0, W, H); ctx.clip(); tex('brick', 0, 0, W, 330, 'rgba(20,20,40,.35)'); for (let c = 0; c < 6; c++) rect(40 + c * 160, 60, 90, 90, '#1c2232', 3); aoBand(0, 250, W, 80, 0.5, 1); tex('concrete', 0, 330, W, H - 330);
  for (let i = 0; i < 12; i++) { const p = standPose(0, i % 2 ? 1 : -1, { face: 'frown' }); p.hands = [Hrel(p, 10, 20 + 20 * hash(i)), Hrel(p, -6, 30)]; SHADE(sway(i * 86 - 10, i), 380, 0.8, p, t + i, '#4a5066', '#363a4c'); }
  for (let i = 0; i < 11; i++) { if (i === 5 || i === 6) continue; const p = standPose(0, i % 2 ? 1 : -1, { face: surge > 0.5 ? 'fear' : 'frown', lean: surge * 0.15 }); p.hands = [Hrel(p, 24, 20), Hrel(p, 16, 30)]; GREY(sway(i * 96 - 20, i + 20), 450, 0.95, p, t + i); }
  const jx = id === 'a8' ? 560 + 420 * seg(t, ls('a8'), ls('a8') + 2.2) : sway(560, 3); const jp = standPose(0, -1, { face: id === 'a8' ? 'shock' : 'fear', lean: surge * 0.15 }); jp.hands = [Hrel(jp, 30, -10), Hrel(jp, 20, 30)]; JAY(jx, 450, 0.95, jp, t);
  const look = id === 'a8' && t > ls('a8') + 1.2 ? (Math.sin((t - ls('a8')) * 2.2) > 0 ? 1 : -1) : 1; const yp = standPose(0, look, { face: surge > 0.5 ? 'strain' : id === 'a8' ? 'fear' : 'squint', lean: surge * 0.15 }); yp.hands = surge > 0.5 ? [Hrel(yp, 26, 34), Hrel(yp, 30, 26)] : [Hrel(yp, 10, 40), Hrel(yp, 4, 50)]; YOU(sway(470, 7), 450, 1.0, yp, t);
  for (let i = 0; i < 10; i++) { const p = standPose(0, i % 2 ? 1 : -1, {}); SHADE(sway(i * 104 - 30, i + 40), 600, 1.3, p, t + i, '#14161f', '#0c0d14'); } ctx.restore();
  if (id === 'a5' && t > S) { ctx.fillStyle = `rgba(220,20,20,${0.18 * (0.5 + 0.5 * Math.sin(t * 10))})`; ctx.fillRect(0, 0, W, H); popAt(t, S + 0.1, W / 2, 110, () => txt('PUSH →', 0, 0, 64, '#ff4a4a', 'center', 12)); }
  if (id === 'a5' && t < S) popAt(t, ls('a5') + 0.6, W / 2, 100, () => chip('"IT\'S RUNNING OUT!"', 0, 0, '#ffcf33', 26));
  if (id === 'a8') { popAt(t, ls('a8') + 1.0, 800, 120, () => chip('JAY?!', 0, 0, '#7fd4ff', 26)); if (t > ls('a8') + 3.4) popAt(t, ls('a8') + 3.4, 300, 140, () => { ctx.beginPath(); ctx.ellipse(0, 0, 150, 70, 0, 0, 2 * PI); fs('rgba(240,240,250,.95)', 3); blob(110, 70, 10); blob(130, 92, 6); flagpole(t, -70, 50); txt('MEET AT THE', 40, -14, 20, OL, 'center', 0); txt('FLAGPOLE', 40, 14, 26, '#c8302a', 'center', 0); }); } }
function lungs(x, y, k) { ctx.save(); ctx.translate(x, y); for (const f of [-1, 1]) { ctx.beginPath(); ctx.ellipse(f * 30 * k, 10, 24 * k, 44 * k, f * 0.15, 0, 2 * PI); fs(k < 0.8 ? '#e86a6a' : '#f0a0a0', 3); } ctx.strokeStyle = OL; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(0, -50); ctx.lineTo(0, -20); ctx.moveTo(0, -20); ctx.lineTo(-16, -6); ctx.moveTo(0, -20); ctx.lineTo(16, -6); ctx.stroke(); ctx.restore(); }
function sInfoCrowd(t) { const id = lineAt(t)[0];
  if (id === 'a6') { info(t, 'THE REAL DANGER', '#ff6a6a'); const q = seg(t, ls('a6') + 1.0, ls('a6') + 4, inOutQ), sq = q + 0.04 * Math.sin(t * 8) * q;
    for (let i = 0; i < 3; i++) { const p = standPose(0, 1, {}); SHADE(120 + i * 50 + sq * 100, 440, 1.0, p, t, '#4a5066', '#363a4c'); const p2 = standPose(0, -1, {}); SHADE(840 - i * 50 - sq * 100, 440, 1.0, p2, t, '#4a5066', '#363a4c'); }
    const yp = standPose(0, 1, { face: q > 0.5 ? 'strain' : 'fear' }); yp.hands = [Hrel(yp, 8, 30), Hrel(yp, -4, 34)]; ctx.save(); ctx.translate(330, 0); ctx.scale(1 - 0.12 * sq, 1); ctx.translate(-330, 0); YOU(330, 440, 1.0, yp, t); ctx.restore();
    ctx.fillStyle = '#ff6a6a'; for (const f of [-1, 1]) { ctx.save(); ctx.translate(330 + f * (150 - sq * 60), 280); ctx.scale(-f, 1); ctx.beginPath(); ctx.moveTo(-30, -14); ctx.lineTo(10, -14); ctx.lineTo(10, -30); ctx.lineTo(40, 0); ctx.lineTo(10, 30); ctx.lineTo(10, 14); ctx.lineTo(-30, 14); ctx.closePath(); ctx.fill(); ctx.restore(); }
    card(720, 290, 260, 260); lungs(720, 280, 1 - 0.4 * q); popAt(t, ls('a6') + 3.6, 720, 400, () => chip("CAN'T BREATHE", 0, 0, '#ff4a4a', 22)); return; }
  info(t, 'HOW TO SURVIVE A CRUSH', '#5dff9a'); const yp = standPose(0, 1, { face: 'focus' }); yp.hands = [Hrel(yp, 30, 20), Hrel(yp, 34, 12)]; YOU(220, 450, 1.25, yp, t);
  popAt(t, ls('a7') + 1.4, 220, 140, () => chip('ARMS UP, LIKE A BOXER', 0, 0, '#5dff9a', 22));
  card(640, 300, 420, 330); const cx = 640, cy = 300; for (let i = 0; i < 70; i++) { const a = hash(i) * 2 * PI, r = 130 * Math.sqrt(hash(i + 1)); ctx.fillStyle = '#6a7088'; blob(cx + Math.cos(a) * r * 1.3, cy + Math.sin(a) * r * 0.9, 6); }
  ctx.fillStyle = '#e8413c'; blob(cx, cy, 9); const t1 = ls('a7') + (le('a7') - ls('a7')) * 0.5;
  if (t > t1 - 1.5) { ctx.strokeStyle = 'rgba(255,90,90,.9)'; ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(cx - 170, cy - 140); ctx.lineTo(cx + 120, cy - 140); ctx.stroke(); ctx.fillStyle = 'rgba(255,90,90,.9)'; ctx.beginPath(); ctx.moveTo(cx + 140, cy - 140); ctx.lineTo(cx + 112, cy - 156); ctx.lineTo(cx + 112, cy - 124); ctx.fill(); txt('PUSH', cx - 30, cy - 162, 18, '#ff6a6a', 'center', 4); }
  if (t > t1) { const q = clamp((t - t1) / 1.2); ctx.strokeStyle = '#5dff9a'; ctx.lineWidth = 7; ctx.setLineDash([12, 8]); ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + 80 * q, cy + 130 * q); ctx.stroke(); ctx.setLineDash([]); if (q > 0.9) chip('SIDEWAYS TO THE EDGE', cx + 60, cy + 150, '#5dff9a', 18); }
  if (t > t1 + 2.4) { ctx.strokeStyle = 'rgba(255,74,74,.9)'; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx - 130, cy); ctx.stroke(); xMark(cx - 80, cy, 18); chip('NEVER AGAINST IT', cx - 120, cy - 40, '#ff6a6a', 18); } }
function sFlagpole(t) { const u = t - ls('a9'); sky(t, 'day'); ctx.fillStyle = 'rgba(255,170,100,.12)'; ctx.fillRect(0, 0, W, 400); ctx.fillStyle = '#5a6278'; for (let i = 0; i < 14; i++) ctx.fillRect(i * 80, 260 - 60 * hash(i + 300), 72, 160); schoolFront(t, -260);
  tex('concrete', 0, 400, W, H - 400); aoBand(0, 400, W, 20, 0.4, 0); flagpole(t, 560, 452); const jp = standPose(0, -1, { face: u > 1.6 ? 'laugh' : 'neutral' }); jp.hands = u > 1.6 ? [Hrel(jp, 30, -30), Hrel(jp, -10, 50)] : jp.hands; JAY(620, 470, 1.0, jp, t);
  const walk = clamp(u / 1.6), x = lerp(-60, 470, outQ(walk)); let yp; if (walk < 1) { yp = gaitPose(0, x, 1, { face: 'happy' }); shiftPose(yp, -yp.x, 0); } else yp = standPose(0, 1, { face: 'happy' }); yp.hands = [Hrel(yp, 30, 40), Hrel(yp, 22, 52)]; YOU(x, 470, 1.0, yp, t);
  const h0 = hpos(x, 470, 1, yp, 0); waterPack(h0[0] + 6, h0[1] + 6, 1.1); const h1 = hpos(x, 470, 1, yp, 1); radio(h1[0] - 20, h1[1] + 18, 0.4, t);
  popAt(t, ls('a9') + 3.4, 760, 150, () => chip('+2 PACKS OF WATER', 0, 0, '#5dff9a', 22)); popAt(t, ls('a9') + 5.6, 760, 205, () => chip('+1 WIND-UP RADIO', 0, 0, '#5dff9a', 22)); }
function sDusk(t) { const off = 400 - (t - ls('a10')) * 50; street(t, { tod: 'dusk', off }); const [yp, jp] = walkers(t, -off * 1, [520, 430], ['neutral', 'neutral'], 440, 0.95, -1);
  const h = hpos(520, 440, 0.95, yp, 0); waterPack(h[0], h[1] + 6, 1); const h2 = hpos(430, 440, 0.95, jp, 0); waterPack(h2[0], h2[1] + 6, 1);
  ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = 'rgba(120,80,110,.35)'; ctx.fillRect(0, 0, W, H); ctx.restore(); popAt(t, ls('a10') + 3.4, 760, 120, () => chip('THE LINE KEEPS GROWING', 0, 0, '#ffcf33', 22)); }
function sStay(t) { const u = t - ls('b1'); room(t, { sky: 'day' }); const lock = u > 2.6; const yp = standPose(0, u > 4.2 ? -1 : 1, { face: u > 4.2 ? 'neutral' : 'focus' }); if (u < 4.2) yp.hands[1] = Hrel(yp, 46, 4); YOU(440, G, 1.05, yp, t);
  darkness(0.6, [winLight(0.75), { at: [470, G - 150], r: 120, k: 0.3 }]); shaft(t, [[660, 90], [900, 90], [640, H], [300, H]], 0.08);
  if (lock) popAt(t, ls('b1') + 2.6, 600, 200, () => { chip('🔒 LOCKED', 0, 0, '#7fd4ff', 24); }); if (u > 4.4) popAt(t, ls('b1') + 4.4, 250, 140, () => txt('...quiet.', 0, 0, 34, '#c8d4ff', 'center', 7, 800));
  pathCard(t, ls('b1') - 0.1, 'PATH B: STAY', 'LOCK THE DOOR', '#2f8ae0'); }
function sToilet(t) { const id = lineAt(t)[0], u = t - ls(id); bathroom(t, { cut: id === 'b2' && u > 2.5 ? 'empty' : 0, tub: id === 'b3' ? 0.82 - 0.08 * clamp(u / 2) : 0.82 });
  if (id === 'b2') { const yp = standPose(0, -1, { face: u > 2 ? 'frown' : 'neutral' }); if (u > 1.2 && u < 2.2) yp.hands[0] = Hrel(yp, 40, 10); YOU(340, G, 1.0, yp, t); if (u > 2.2) popAt(t, ls('b2') + 2.2, 250, 220, () => txt('...NOTHING.', 0, 0, 40, '#ff6a6a', 'center', 8)); popAt(t, ls('b2') + 4.0, 560, 200, () => chip('NO PRESSURE = NO REFILL', 0, 0, '#ff6a6a', 22)); }
  else { const pour = clamp((u - 2.4) / 2); const yp = standPose(0, -1, { face: pour > 0.8 ? 'proud' : 'focus', lean: 0.15 * pour }); yp.hands = [Hrel(yp, 40, 4), Hrel(yp, 30, 30)]; YOU(380, G, 1.0, yp, t); const h = hpos(380, G, 1, yp, 0);
    ctx.save(); ctx.translate(h[0] - 10, h[1] + 10); ctx.rotate(-0.9 * pour); ctx.beginPath(); ctx.moveTo(-22, -30); ctx.lineTo(22, -30); ctx.lineTo(16, 10); ctx.lineTo(-16, 10); ctx.closePath(); fs('#5a8ac8', 3); ctx.fillStyle = 'rgba(110,180,240,.9)'; ctx.fillRect(-18, -24, 36, 10); ctx.restore();
    if (pour > 0.2 && u < 4.8) { ctx.strokeStyle = 'rgba(120,190,255,.9)'; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(h[0] - 34, h[1] - 6); ctx.quadraticCurveTo(h[0] - 70, h[1] + 10, 262, G - 118); ctx.stroke(); }
    if (u > 4.4) { for (let k = 0; k < 3; k++) { ctx.strokeStyle = `rgba(160,210,255,${0.8 - k * 0.2})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(250, G - 116, 30 - k * 9, 3, 0, t * 6 + k, t * 6 + k + 4); ctx.stroke(); } popAt(t, Math.max(EV.FLUSH2, ls('b3') + 4.4), 250, 220, () => chip('FLUSHED ✓', 0, 0, '#5dff9a', 26)); } }
  darkness(0.55, [{ at: [640, 95], r: 300, k: 0.7 }]); shaft(t, [[565, 140], [715, 140], [520, H], [120, H]], 0.07); }
function sKitchenB(t) { const id = lineAt(t)[0], u = t - ls(id); ctx.save(); ctx.translate(2, -165); ctx.scale(1.45, 1.45);
  if (id === 'b4') { room(t, { sky: 'dusk', fridgeOpen: u > 1.2 }); const yp = standPose(0, -1, { face: u > 2 ? 'squint' : 'neutral' }); if (u > 0.8) yp.hands[0] = Hrel(yp, 44, 0); YOU(210, G, 1.0, yp, t);
    if (u > 1.6) for (let k = 0; k < 3; k++) { ctx.strokeStyle = `rgba(140,220,120,${0.6})`; ctx.lineWidth = 2.5; ctx.beginPath(); for (let y = 0; y < 40; y += 4) ctx.lineTo(70 + k * 18 + 4 * Math.sin(y * 0.3 + t * 4 + k), G - 150 - y - 10 * ((t + k) % 1)); ctx.stroke(); }
    ctx.restore(); darkness(0.6, [{ at: [600, 110], r: 360, k: 0.55 }]); popAt(t, ls('b4') + 2.2, 640, 150, () => chip('OFF FOR ~20 HOURS', 0, 0, '#ff6a6a', 24)); return; }
  room(t, { sky: 'dusk' }); rect(250, G - 70, 90, 10, '#6a4a32', 2.5); rect(290, G - 60, 10, 60, '#4a3222', 2); const yp = sitPose(0, 1, { face: 'happy' }); yp.hands = [Hrel(yp, 30, 26), Hrel(yp, 24, 40)]; rect(180, G - 52, 50, 52, '#4a3222', 2); YOU(210, G, 1.0, yp, t);
  const h = hpos(210, G, 1, yp, 1); rect(h[0] - 8, h[1] - 6, 16, 20, '#b8bcc8', 2); ctx.fillStyle = '#c85a2a'; ctx.fillRect(h[0] - 8, h[1] - 2, 16, 8); candle(300, G - 70, t); ctx.restore();
  darkness(0.62, [{ at: [437, 320], r: 220, warm: '255,180,90' }, { at: [600, 110], r: 300, k: 0.4 }]); popAt(t, ls('b6') + 2.6, 700, 150, () => txt('★★★★★', 0, 0, 40, '#ffcf33', 'center', 7)); }
function sInfoFood(t) { info(t, 'THE 2-HOUR RULE', '#ff6a6a'); const t0 = ls('b5'), d = le('b5') - t0;
  ctx.save(); ctx.translate(170, 300); rect(-16, -170, 32, 250, '#f2f4f8', 4); const lv = lerp(0.3, 0.85, seg(t, t0 + 1.5, t0 + d * 0.45)); ctx.fillStyle = lv > 0.5 ? '#ff4a4a' : '#4fb4ff'; ctx.fillRect(-8, 70 - 236 * lv, 16, 236 * lv); ctx.beginPath(); ctx.arc(0, 96, 30, 0, 2 * PI); fs(lv > 0.5 ? '#ff4a4a' : '#4fb4ff', 4);
  ctx.strokeStyle = '#ffcf33'; ctx.lineWidth = 3; ctx.setLineDash([6, 5]); ctx.beginPath(); ctx.moveTo(-40, 70 - 236 * 0.5); ctx.lineTo(60, 70 - 236 * 0.5); ctx.stroke(); ctx.setLineDash([]); txt('4°C / 40°F', 120, 70 - 118, 22, '#ffcf33', 'center', 5); ctx.restore();
  const tc = t0 + d * 0.38; popAt(t, tc, 470, 270, () => { ctx.beginPath(); ctx.arc(0, 0, 70, 0, 2 * PI); fs('#16203a', 4); const q = clamp((t - tc) / 2); ctx.fillStyle = 'rgba(255,90,90,.6)'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, 62, -PI / 2, -PI / 2 + q * PI / 3); ctx.closePath(); ctx.fill(); txt('2 H', 0, 4, 34, '#fff', 'center', 6); });
  [['🥩', 'MEAT'], ['🥛', 'MILK'], ['🍝', 'LEFTOVERS']].forEach(([e, s], i) => { const ti = t0 + d * 0.5 + i * 0.5; popAt(t, ti, 680 + (i - 1) * 0, 160 + i * 100, () => { card(0, 0, 220, 80); txt(e, -60, 0, 40, '#fff', 'center', 0); txt(s, 30, 2, 20, '#fff', 'center', 5); if (t > ti + 0.6) xMark(80, 0, 16); }); });
  if (t > t0 + d * 0.78) popAt(t, t0 + d * 0.78, W / 2, 470, () => { ctx.rotate(-0.04); ctx.beginPath(); roundRect(-300, -30, 600, 60, 10); ctx.strokeStyle = '#ff4a4a'; ctx.lineWidth = 5; ctx.stroke(); txt('WHEN IN DOUBT, THROW IT OUT', 0, 2, 32, '#ff4a4a', 'center', 6); }); }
function livingNight(t, o = {}) { room(t, Object.assign({ sky: 'night', rain: 1 }, o)); }
function sCandles(t) { const u = t - ls('b7'), n = u > 2.6 ? 2 : u > 1.0 ? 1 : 0, lie = u > 4.2; livingNight(t); rect(740, G - 50, 50, 6, '#e8e0c8', 1.5); ctx.fillStyle = '#c84a4a'; ctx.fillRect(744, G - 50, 20, 6);
  const lights = [{ at: [775, 180], r: 120, k: 0.3 }]; for (let i = 0; i < 2; i++) { const cx = 712 + i * 100; ctx.save(); if (i >= n) { candle(cx, G - 44, t); ctx.restore(); continue; } candle(cx, G - 44, t); ctx.restore(); lights.push({ at: [cx, G - 80], r: 200 * flick(t + i), warm: '255,170,80' }); }
  if (lie) { const p = lyingPose(0, { face: 'sleep', breath: 0.02 * Math.sin(t * 2) }); YOU(710, G - 74, 0.85, p, t); } else { const p = sitPose(0, 1, { face: 'neutral' }); if (u < 3) p.hands[0] = Hrel(p, 40, 40); YOU(660, G - 64, 0.9, p, t); }
  darkness(0.88, lights); if (lie) for (let i = 0; i < 3; i++) { const q = (t * 0.5 + i / 3) % 1; txt('z', 690 - q * 30, G - 120 - q * 70, 16 + 12 * q, `rgba(255,255,255,${1 - q})`, 'center', 0); } }
function sFire(t) { const u = t - ls('b8'), S = EV.SMOKE, O = EV.OUT, burning = t < O, gr = clamp((t - ls('b8') + 0.5) / 4); livingNight(t);
  const smoke = clamp((t - ls('b8') + 1) / 3) * (1 - 0.3 * clamp((t - O) / 3)); ctx.save(); ctx.globalAlpha = 0.85 * smoke; const sg = ctx.createLinearGradient(0, 0, 0, 300); sg.addColorStop(0, '#3a3a44'); sg.addColorStop(1, 'rgba(58,58,68,0)'); ctx.fillStyle = sg; ctx.fillRect(0, 0, W, 300);
  for (let i = 0; i < 16; i++) { ctx.fillStyle = 'rgba(70,70,80,.5)'; blob(((hash(i) * W + t * 12) % (W + 100)) - 50, 60 + 150 * hash(i + 1) * smoke, 30 + 40 * hash(i + 2)); } ctx.restore();
  candle(712, G - 44, t); ctx.save(); ctx.translate(782, G - 48); ctx.rotate(PI / 2); candle(0, 0, 0); ctx.restore(); rect(760, G - 50, 64, 6, '#2a2420', 1.5);
  const wake = t > S + 0.6, smother = t > O - 1.0; let p; if (!wake) p = lyingPose(0, { face: 'sleep' }); else { p = standPose(0, -1, { face: burning ? 'shock' : 'strain' }); p.hands = smother ? [Hrel(p, 50, 40), Hrel(p, 40, 46)] : [Hrel(p, 20, 0), Hrel(p, 10, 30)]; }
  if (!wake) YOU(710, G - 74, 0.85, p, t); else YOU(smother ? 850 : 880, G, 1.0, p, t); const lights = [{ at: [712, G - 80], r: 160, warm: '255,170,80' }];
  if (burning) { const fs2 = 0.5 + 0.9 * gr; flame(790, G - 50, fs2, t, 1); flame(770, G - 50, fs2 * 0.7, t, 3); flame(808, G - 50, fs2 * 0.6, t, 5); lights.push({ at: [790, G - 90], r: 240 * fs2 * flick(t), warm: '255,120,40' }); ctx.fillStyle = `rgba(255,60,20,${0.12 * (0.5 + 0.5 * Math.sin(t * 9))})`; ctx.fillRect(0, 0, W, H); }
  if (smother) { const k = clamp((t - (O - 1.0)) / 0.8); const h = hpos(850, G, 1, p, 0); towel(lerp(h[0], 792, k), lerp(h[1], G - 56, k), 0.2 * (1 - k), 1.2); }
  if (!burning) for (let i = 0; i < 6; i++) { const q = ((t - O) * 0.6 + i / 6) % 1; ctx.fillStyle = `rgba(200,200,210,${0.45 * (1 - q) * clamp(1 - (t - O) / 4)})`; blob(790 + 10 * Math.sin(i + t), G - 60 - q * 90, 10 + q * 22); }
  darkness(0.86, lights); if (burning && t > S) popAt(t, S, W / 2, 120, () => txt('FIRE!', 0, 0, 64, '#ff6a2a', 'center', 12)); if (!burning) popAt(t, O + 0.2, W / 2, 120, () => chip('OUT.', 0, 0, '#5dff9a', 32)); }
function sInfoCandle(t) { info(t, 'CANDLES VS FLASHLIGHTS'); const t0 = ls('b9');
  popAt(t, t0 + 0.3, 260, 270, () => { card(0, 0, 300, 300); candle(0, 50, t, 3); bloom(0, -50, 120, '255,170,80', 0.25); if (t > t0 + 1.4) xMark(100, -100, 24); txt('THOUSANDS OF', 0, 104, 20, '#fff', 'center', 5); txt('HOUSE FIRES A YEAR', 0, 130, 20, '#ff6a6a', 'center', 5); });
  popAt(t, t0 + 3.6, 700, 270, () => { card(0, 0, 300, 300); torch(-20, 0, -0.3, 3.2); beam(t, 30, -14, -0.3, 160, 0.3, 0.25); tick(100, -100, 24); txt('USE THESE', 0, 120, 26, '#5dff9a', 'center', 6); });
  popAt(t, le('b9') - 2.6, W / 2, 470, () => chip('NEVER SLEEP WITH A FLAME BURNING', 0, 0, '#ffcf33', 24)); }
function sHandle(t) { const u = t - ls('b10'), Hh = EV.HANDLE, away = le('b10b') - 2.2, turn = t < Hh ? 0 : t < away - 0.8 ? clamp((t - Hh) / 1.8) * (1 + 0.08 * Math.sin(t * 22)) : clamp(1 - (t - (away - 0.8)) / 0.5);
  ctx.fillStyle = '#0c0f1c'; ctx.fillRect(0, 0, W, H); ctx.save(); ctx.beginPath(); ctx.rect(250, 0, 500, 470); ctx.clip(); ctx.fillStyle = '#4a3222'; ctx.fillRect(250, 0, 500, 470); ctx.globalAlpha = 0.45; tex('wood', 250, 0, 500, 470); ctx.globalAlpha = 1; ctx.strokeStyle = 'rgba(0,0,0,.5)'; ctx.lineWidth = 5; ctx.strokeRect(300, 40, 400, 170); ctx.strokeRect(300, 250, 400, 200); ctx.restore(); rect(250, 0, 500, 470, 'rgba(0,0,0,0)', 4);
  tex('wood', 0, 470, W, 70, 'rgba(0,0,0,.5)'); const gap = ctx.createLinearGradient(0, 466, 0, 474); gap.addColorStop(0, 'rgba(255,220,150,.9)'); gap.addColorStop(1, 'rgba(255,220,150,0)'); ctx.fillStyle = gap; ctx.fillRect(250, 466, 500, 10);
  const fx = t < away ? 470 : 470 + 400 * clamp((t - away) / 1.6); if (fx < 760) { ctx.fillStyle = '#0c0f1c'; ctx.fillRect(fx, 464, 40, 8); ctx.fillRect(fx + 70, 464, 40, 8); }
  ctx.save(); ctx.translate(660, 250); rect(-18, -40, 36, 80, '#b89a4a', 3); ctx.rotate(turn * 0.6); ctx.beginPath(); roundRect(-10, -10, 110, 20, 10); fs('#d8b85a', 3); ctx.fillStyle = 'rgba(255,255,255,.4)'; ctx.fillRect(0, -7, 90, 4); ctx.beginPath(); ctx.arc(0, 0, 18, 0, 2 * PI); fs('#c8a84a', 3); ctx.restore();
  rect(645, 150, 30, 30, '#c8a84a', 3); ctx.fillStyle = OL; ctx.fillRect(656, 156, 8, 18);
  const yp = standPose(0, 1, { face: 'fear', crouch: 0 }); ctx.save(); ctx.translate(0, 0); YOU(120, 1080, 3.2, yp, t); ctx.restore(); ctx.fillStyle = '#fff';
  darkness(0.8, [{ at: [500, 470], r: 260, k: 0.6, warm: '255,200,120' }, { at: [660, 250], r: 140, k: 0.45 }]); const hb = 0.5 + 0.5 * Math.sin(t * 7.4); ctx.fillStyle = `rgba(120,0,0,${0.12 * hb})`; ctx.fillRect(0, 0, W, H);
  if (t > Hh) popAt(t, Hh, 760, 100, () => txt('*click*', 0, 0, 30, '#c8d4ff', 'center', 6, 800)); if (t > away) popAt(t, away, 800, 420, () => txt('...steps fade', 0, 0, 22, '#c8d4ff', 'center', 5, 800)); }
function sNightSplit(t) { const mid = W / 2; for (const side of [0, 1]) { ctx.save(); ctx.beginPath(); ctx.rect(side * mid, 0, mid, H); ctx.clip(); ctx.translate(side ? 0 : -400, 0); livingNight(t);
    const yp = standPose(0, 1, { face: 'neutral' }); YOU(side ? 720 : 720, G, 1.0, yp, t); if (!side) { radio(780, G - 58, 0.7, t, 1); waterPack(840, G - 52, 1.2); } else { towel(800, G - 50, 0.1, 1); rect(770, G - 50, 50, 6, '#2a2420', 1.5); }
    darkness(0.8, [{ at: [775, 180], r: 220, k: 0.6 }, ...(side ? [] : [{ at: [780, G - 70], r: 90, warm: '255,220,140' }])]); ctx.restore(); }
  ctx.fillStyle = 'rgba(255,190,80,.08)'; ctx.fillRect(0, 0, mid, H); ctx.fillStyle = 'rgba(80,150,255,.08)'; ctx.fillRect(mid, 0, mid, H); ctx.fillStyle = OL; ctx.fillRect(mid - 3, 0, 6, H);
  chip('PATH A', W / 4, 110, '#ffcf33', 24); chip('PATH B', W * 3 / 4, 110, '#7fd4ff', 24); }
function sRadio(t) { const u = t - ls('c2'); ctx.fillStyle = '#080a14'; ctx.fillRect(0, 0, W, H); tex('wood', 0, 360, W, 180, 'rgba(0,0,0,.45)'); aoBand(0, 360, W, 30, 0.5, 0);
  radio(480, 330, 3.0, t * 0.4, 1, t * 5); for (let i = 0; i < 3; i++) { const q = (t * 0.9 + i / 3) % 1; ctx.strokeStyle = `rgba(255,207,51,${0.8 * (1 - q)})`; ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(390, 300, 60 + q * 160, 2.3, 3.9); ctx.stroke(); }
  darkness(0.6, [{ at: [546, 297], r: 260, warm: '255,220,140' }]); popAt(t, ls('c2') + 1.6, 720, 110, () => chip('"WORSE THAN WE THOUGHT"', 0, 0, '#ffcf33', 24)); popAt(t, ls('c2') + 4.2, 720, 170, () => chip('UP TO 1 WEEK WITHOUT POWER', 0, 0, '#ff4a4a', 24)); }
const TX = [[0.30, 0], [0.48, 0], [0.48, 0.30], [0.60, 0.34], [0.75, 0.36], [0.95, 0.38], [0.97, 0.62], [0.90, 0.70], [0.80, 0.78], [0.72, 0.88], [0.68, 1.0], [0.58, 0.92], [0.50, 0.78], [0.42, 0.66], [0.32, 0.62], [0.24, 0.52], [0.12, 0.44], [0.02, 0.40], [0.30, 0.40]];
function sReal(t) { const id = lineAt(t)[0];
  if (id === 'c3') { info(t, 'THIS HAPPENED', '#ff6a6a'); const x0 = 120, y0 = 110, s = 330; ctx.beginPath(); TX.forEach(([a, b], i) => i ? ctx.lineTo(x0 + a * s, y0 + b * s) : ctx.moveTo(x0 + a * s, y0 + b * s)); ctx.closePath(); fs('#1c2a4a', 4); ctx.save(); ctx.clip();
    const q = seg(t, ls('c3') + 2.5, ls('c3') + 5, lin); for (let i = 0; i < 120; i++) { const on = hash(i + 2) > q; ctx.fillStyle = on ? 'rgba(255,210,120,.9)' : 'rgba(40,46,70,.8)'; blob(x0 + hash(i) * s, y0 + hash(i + 1) * s, on ? 2.5 : 1.5); } ctx.restore();
    for (let i = 0; i < 40; i++) { ctx.fillStyle = 'rgba(230,240,255,.8)'; blob(x0 - 40 + hash(i) * (s + 80), (hash(i + 1) * 400 + t * 40 * (0.5 + hash(i + 2))) % 420 + 100, 1.5 + 1.5 * hash(i + 3)); } txt('TEXAS', x0 + 0.6 * s, y0 + 0.55 * s, 26, '#fff', 'center', 6);
    popAt(t, ls('c3') + 1.0, 700, 170, () => chip('FEBRUARY 2021 · WINTER STORM', 0, 0, '#7fd4ff', 22)); bigNum('~4.5 MILLION', 700, 290, t, ls('c3') + 4.0, '#ffcf33', 58, 'homes & businesses without power'); popAt(t, le('c3') - 1.4, 700, 420, () => chip('SOME FOR DAYS', 0, 0, '#ff6a6a', 22)); return; }
  info(t, 'THE DAY 1 MISTAKE', '#ff6a6a'); ctx.save(); ctx.translate(320, 300); ctx.beginPath(); ctx.moveTo(-200, -60); ctx.lineTo(0, -170); ctx.lineTo(200, -60); ctx.lineTo(200, 150); ctx.lineTo(-200, 150); ctx.closePath(); fs('#2a3048', 4); rect(-150, -40, 300, 190, '#14161f', 3); ctx.restore(); car(320, 445, 0.9, '#6a6a80', 1);
  const q = seg(t, ls('c4') + 1.5, le('c4'), lin); ctx.save(); ctx.globalAlpha = 0.5; for (let i = 0; i < 20; i++) { ctx.fillStyle = '#9aa0b8'; blob(190 + hash(i) * 260, 440 - q * 160 * hash(i + 1) - 10 * Math.sin(t + i), 14 + 16 * hash(i + 2)); } ctx.restore();
  popAt(t, ls('c4') + 2.4, 720, 200, () => chip('CARBON MONOXIDE', 0, 0, '#ff4a4a', 28)); popAt(t, ls('c4') + 4.6, 720, 270, () => chip('NO FLAMES OR ENGINES INDOORS', 0, 0, '#ffcf33', 20)); }
function sLesson(t) { info(t, 'DAY 2 LESSON'); const t0 = ls('c5'), d = le('c5') - t0;
  popAt(t, t0 + d * 0.3, 260, 290, () => { card(0, 0, 340, 280, '#16203a', '#ffcf33'); txt('A: GO', 0, -96, 38, '#ffcf33', 'center', 8); txt('+ SUPPLIES', 0, -20, 26, '#5dff9a', 'center', 6); txt('− CROWDS & RISK', 0, 30, 26, '#ff6a6a', 'center', 6); waterPack(0, 100, 1.4); });
  popAt(t, t0 + d * 0.62, 700, 290, () => { card(0, 0, 340, 280, '#16203a', '#7fd4ff'); txt('B: STAY', 0, -96, 38, '#7fd4ff', 'center', 8); txt('+ SAFE INSIDE', 0, -20, 26, '#5dff9a', 'center', 6); txt('− FIRE, NO FLUSH,', 0, 30, 24, '#ff6a6a', 'center', 6); txt('STRANGERS', 0, 62, 24, '#ff6a6a', 'center', 6); }); }
function sChoice(t) { const id = lineAt(t)[0], mid = W / 2;
  ctx.save(); ctx.beginPath(); ctx.rect(0, 0, mid, H); ctx.clip(); ctx.save(); ctx.translate(-260, 0); sky(t, 'dusk'); schoolFront(t, 300, 'dusk'); tex('concrete', 0, 400, W + 260, H - 400); flagpole(t, 860, 452); ctx.restore();
  const yp = standPose(0, 1, { face: 'proud' }); YOU(260, 470, 0.95, yp, t); const h = hpos(260, 470, 0.95, yp, 0); waterPack(h[0], h[1] + 6, 1); const jp = standPose(0, -1, { face: 'grin' }); JAY(340, 470, 0.95, jp, t); ctx.restore();
  ctx.save(); ctx.beginPath(); ctx.rect(mid, 0, mid, H); ctx.clip(); ctx.translate(40, 0); livingNight(t); const y2 = standPose(0, -1, { face: 'squint' }); YOU(720, G, 1.0, y2, t); candle(780, G - 44, t); darkness(0.8, [{ at: [780, G - 80], r: 200, warm: '255,170,80' }, { at: [775, 180], r: 200, k: 0.5 }]); ctx.restore();
  ctx.fillStyle = OL; ctx.fillRect(mid - 3, 0, 6, H); txt('A: GO', W / 4, 70, 56, '#ffcf33', 'center', 10); txt('B: STAY', W * 3 / 4, 70, 56, '#7fd4ff', 'center', 10);
  if (id === 'c6') popAt(t, ls('c6') + 0.6, W / 2, 160, () => chip('YOUR DAY 1 VOTES DECIDE DAY 3', 0, 0, '#fff', 24));
  if (id === 'c7') { popAt(t, ls('c7') + 0.2, W / 2, 160, () => chip('COMMENT A OR B 👇', 0, 0, '#fff', 28)); popAt(t, ls('c7') + 3.2, W / 2, 220, () => chip('WHO SURVIVES THE WEEK?', 0, 0, '#ffcf33', 24)); }
  if (t > le('c7') + 0.5) { ctx.fillStyle = `rgba(0,0,0,${seg(t, le('c7') + 0.5, le('c7') + 1.3) * 0.78})`; ctx.fillRect(0, 0, W, H); popAt(t, le('c7') + 1.0, W / 2, 240, () => { txt('NEXT: DAY 3', 0, -20, 60, '#fff', 'center', 10); txt('YOUR VOTE DECIDES', 0, 40, 26, '#ffcf33', 'center', 6); }); popAt(t, le('c7') + 2.2, W / 2, 380, () => chip('SUBSCRIBE SO YOU DON\'T MISS IT', 0, 0, '#ff4a4a', 24)); } }
const SC_FN = { hook: sHook, split: sSplit, title: sTitle, streetA: sStreetA, info_junction: sInfoJunction, school: sSchool, crowd: sCrowd, info_crowd: sInfoCrowd, flagpole: sFlagpole, dusk: sDusk, stay: sStay, toilet: sToilet, kitchenB: sKitchenB, info_food: sInfoFood, candles: sCandles, fire: sFire, info_candle: sInfoCandle, handle: sHandle, nightsplit: sNightSplit, radio: sRadio, real: sReal, lesson: sLesson, choice: sChoice };
const MOOD = { dusk: 'warm', fire: 'red', flagpole: 'warm', kitchenB: 'warm' };
let texReady = false;
function frame(T) {
  if (!texReady) { buildTextures(); texReady = true; }
  const t = Math.min(T, END); ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  const l = lineAt(t), s = l[1], u = t - l[2]; ctx.save(); let z = 1 + 0.035 * clamp(u / 8); if (l[0] === 'h1') z = 1.2 - 0.2 * outQ(clamp(u / 1.2)) + 0.03 * clamp(u / 8);
  ctx.translate(W / 2 + 2.2 * Math.sin(t * 0.6), H / 2 + 1.6 * Math.sin(t * 0.83 + 1)); ctx.scale(z, z); ctx.translate(-W / 2, -H / 2);
  if (s === 'hook' && u < 0.5) shake(5 * (1 - u / 0.5), t); if (s === 'crowd' && l[0] === 'a5' && t > EV.SURGE) shake(4, t); if (s === 'fire' && t > EV.SMOKE && t < EV.OUT) shake(2, t); if (s === 'handle' && t > EV.HANDLE && t < EV.HANDLE + 1.8) shake(1.2, t);
  SC_FN[s](t); ctx.restore();
  grade(t, MOOD[s] || 'cool');
  const i = LINES.indexOf(l); if (i > 0 && LINES[i - 1][1] !== s) { const q = t - (l[2] - 0.3); if (q >= 0 && q < 0.25) { ctx.fillStyle = `rgba(0,0,0,${0.8 * (1 - q / 0.25)})`; ctx.fillRect(0, 0, W, H); } }
  vignette(0.45); hud(t); captions(t);
}
