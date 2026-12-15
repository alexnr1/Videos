// =====================================================================
//  PICK WISELY #1: "THE POWER IS OUT"  (9:16, original riddle; the clue is in line 2)
// =====================================================================
const FNT = (s, w = 900) => `${w} ${s}px "Inter Display", Inter, "DejaVu Sans", sans-serif`;
const LT = {}; for (const l of LINES) LT[l[0]] = [l[1], l[2]];
const ls = id => LT[id][0], le = id => LT[id][1];
const OL = '#0b0d16';
function fs(fill, lw = 3) { ctx.fillStyle = fill; ctx.fill(); ctx.strokeStyle = OL; ctx.lineWidth = lw; ctx.stroke(); }
function txt(s, x, y, size, col = '#fff', sw = 9, w = 900, al = 'center') { ctx.font = FNT(size, w); ctx.textAlign = al; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
  if (sw) { ctx.lineWidth = sw; ctx.strokeStyle = OL; ctx.strokeText(s, x, y); } ctx.fillStyle = col; ctx.fillText(s, x, y); }
function blob(x, y, r) { ctx.beginPath(); ctx.arc(x, y, r, 0, 2 * PI); ctx.fill(); }
function glowC(x, y, r, rgb, a) { const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`); ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); }
function guy(x, y, s, p, col, dk, t) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(0, -G); solve(p); drawFigure(p, col, dk, t); ctx.restore(); return p; }
const RED = (x, y, s, p, t) => guy(x, y, s, p, RED_C, RED_D, t);
const popK = (t, t0, d = 0.22) => t < t0 ? 0 : outBack(clamp((t - t0) / d));
function shake(a, t) { if (a > 0) ctx.translate(a * Math.sin(t * 91), a * Math.cos(t * 73)); }
function vignette(a = 0.6, rgb = '0,0,0') { const g = ctx.createRadialGradient(W / 2, H / 2, 240, W / 2, H / 2, 640); g.addColorStop(0, `rgba(${rgb},0)`); g.addColorStop(1, `rgba(${rgb},${a})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
function chip(s, x, y, col = '#ffcf33', size = 24, bg = 'rgba(8,10,20,.85)') { ctx.font = FNT(size); const w = ctx.measureText(s).width + 30; ctx.fillStyle = bg; roundRect(x - w / 2, y - size * 0.85, w, size * 1.7, size * 0.85); ctx.fill(); ctx.strokeStyle = col; ctx.lineWidth = 3.5; ctx.stroke(); txt(s, x, y + 1, size, col, 0); }
function stamp(s, x, y, t, t0, col = '#ff3b3b', size = 64, rot = -0.12) { const k = popK(t, t0, 0.18); if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.rotate(rot); const z = 1 + 1.2 * (1 - clamp((t - t0) / 0.15)); ctx.scale(k * z, k * z);
  ctx.font = FNT(size); const w = ctx.measureText(s).width + 40; ctx.strokeStyle = col; ctx.lineWidth = 7; roundRect(-w / 2, -size * 0.75, w, size * 1.5, 12); ctx.stroke(); txt(s, 0, 4, size, col, 8); ctx.restore(); }

// ---------------------------------------------------------------- timing
const T_PICK = ls('c1'), T_R1 = ls('r1'), T_R2 = ls('r2'), T_R4 = ls('r4'), T_R3 = ls('r3'), T_END = ls('e1');
const DOOR_T = [ls('d1'), ls('d2'), ls('d3'), ls('d4')];
const DX = [78, 206, 334, 462], DY = 560, DW = 104, DH = 210;   // the four doors in the hallway (bottom-centre anchor)
const NAMES = ['LAVA', 'STARVING BEAR', 'ELECTRIC FLOOR', 'ANGRY WASPS'];

// ---------------------------------------------------------------- the hallway
function hallway(t, emerg = 1) {
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#0a0f1f'); g.addColorStop(0.55, '#141a30'); g.addColorStop(1, '#07090f'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.strokeStyle = 'rgba(255,255,255,.04)'; ctx.lineWidth = 2; for (let y = 180; y < DY; y += 34) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); for (let x = (y / 34 % 2) * 40; x < W; x += 80) { ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + 34); ctx.stroke(); } }   // brick wall
  ctx.fillStyle = '#10131f'; ctx.fillRect(0, DY, W, H - DY); ctx.strokeStyle = 'rgba(120,140,200,.12)'; for (let i = -6; i <= 6; i++) { ctx.beginPath(); ctx.moveTo(W / 2 + i * 30, DY); ctx.lineTo(W / 2 + i * 140, H); ctx.stroke(); }
  ctx.fillStyle = '#05060a'; ctx.fillRect(0, DY - 4, W, 8);
  // dead ceiling lamp + red emergency light (the power is out)
  ctx.strokeStyle = '#2a2f40'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(W / 2, 150); ctx.lineTo(W / 2, 205); ctx.stroke(); ctx.beginPath(); ctx.moveTo(W / 2 - 40, 225); ctx.quadraticCurveTo(W / 2, 190, W / 2 + 40, 225); ctx.closePath(); fs('#2a2f40');
  ctx.fillStyle = '#1c1f2a'; blob(W / 2, 228, 11);
  const blink = 0.55 + 0.45 * Math.sin(t * 5); ctx.beginPath(); roundRect(W - 70, 175, 40, 22, 6); fs('#3a0b0b'); ctx.fillStyle = `rgba(255,40,40,${blink})`; ctx.fillRect(W - 64, 180, 28, 12); glowC(W - 50, 186, 260, '255,30,30', 0.22 * blink * emerg);
}
function powerIcon(x, y, t, big = 1) {   // the clue: a dead plug, "POWER: OFF"
  ctx.save(); ctx.translate(x, y); ctx.scale(big, big); ctx.fillStyle = 'rgba(8,10,20,.85)'; roundRect(-70, -20, 140, 40, 20); ctx.fill(); ctx.strokeStyle = '#ff5a5a'; ctx.lineWidth = 2.5; ctx.stroke();
  ctx.fillStyle = '#ff5a5a'; ctx.fillRect(-56, -9, 16, 14); ctx.fillRect(-53, -15, 3, 6); ctx.fillRect(-46, -15, 3, 6); ctx.fillRect(-50, 5, 4, 7);
  ctx.strokeStyle = '#ff5a5a'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-62, 12); ctx.lineTo(-34, -14); ctx.stroke();
  txt('POWER: OFF', 14, 1, 17, '#ff8a8a', 0); ctx.restore(); }

// ---------------------------------------------------------------- what is behind each door (drawn inside a clip)
function lava(x, y, w, h, t) { const g = ctx.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, '#3a0a00'); g.addColorStop(0.5, '#c82a00'); g.addColorStop(1, '#ff9a1a'); ctx.fillStyle = g; ctx.fillRect(x, y, w, h);
  for (let i = 0; i < 10; i++) { const q = (t * 0.6 + hash(i)) % 1; ctx.fillStyle = `rgba(255,${200 - 80 * q},60,${1 - q})`; blob(x + w * hash(i + 3), y + h * (0.95 - 0.5 * q), w * 0.05 * (1 + hash(i + 5))); }
  ctx.strokeStyle = 'rgba(255,230,120,.6)'; ctx.lineWidth = 3; for (let i = 0; i < 4; i++) { ctx.beginPath(); for (let k = 0; k <= 10; k++) ctx.lineTo(x + w * k / 10, y + h * (0.55 + i * 0.12) + 6 * Math.sin(k + t * 3 + i)); ctx.stroke(); }
  glowC(x + w / 2, y + h * 0.8, w, '255,120,20', 0.5); }
function bear(x, y, w, h, t, lunge = 0) { ctx.fillStyle = '#1a120c'; ctx.fillRect(x, y, w, h); glowC(x + w / 2, y + h * 0.4, w * 0.8, '120,70,30', 0.35);
  const cx = x + w / 2, cy = y + h * 0.58, s = w / 300 * (1 + lunge * 0.8);
  ctx.save(); ctx.translate(cx, cy + lunge * 40); ctx.scale(s, s);
  ctx.beginPath(); ctx.ellipse(0, 90, 120, 110, 0, 0, 2 * PI); fs('#6b4226', 5);            // body
  ctx.strokeStyle = 'rgba(30,15,5,.6)'; ctx.lineWidth = 5; for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.arc(0, 90, 60 + i * 12, -2.4, -0.7); ctx.stroke(); }   // ribs: starving
  for (const sx of [-1, 1]) { ctx.beginPath(); ctx.arc(sx * 62, -78, 26, 0, 2 * PI); fs('#6b4226', 5); ctx.fillStyle = '#3a2214'; blob(sx * 62, -78, 12); }
  ctx.beginPath(); ctx.ellipse(0, -20, 88, 78, 0, 0, 2 * PI); fs('#7a4c2c', 5);
  ctx.fillStyle = '#fff'; for (const sx of [-1, 1]) { ctx.beginPath(); ctx.ellipse(sx * 32, -44, 14, 11, 0, 0, 2 * PI); ctx.fill(); ctx.fillStyle = '#ff2a2a'; blob(sx * 32 + 2, -44, 6); ctx.fillStyle = '#fff'; }
  ctx.strokeStyle = OL; ctx.lineWidth = 6; for (const sx of [-1, 1]) { ctx.beginPath(); ctx.moveTo(sx * 52, -66); ctx.lineTo(sx * 16, -54); ctx.stroke(); }
  const mo = 20 + 26 * (0.5 + 0.5 * Math.sin(t * 6)) + lunge * 40; ctx.beginPath(); ctx.ellipse(0, 18, 46, mo * 0.7, 0, 0, 2 * PI); fs('#2a0808', 5);
  ctx.fillStyle = '#f4f0e0'; for (let i = -3; i <= 3; i++) { ctx.beginPath(); ctx.moveTo(i * 12 - 5, 18 - mo * 0.7 + 2); ctx.lineTo(i * 12 + 5, 18 - mo * 0.7 + 2); ctx.lineTo(i * 12, 18 - mo * 0.7 + 18); ctx.fill(); }
  ctx.fillStyle = '#1a0a05'; ctx.beginPath(); ctx.ellipse(0, -8, 20, 13, 0, 0, 2 * PI); ctx.fill();
  ctx.fillStyle = 'rgba(180,220,255,.8)'; const dq = (t * 1.2) % 1; ctx.beginPath(); ctx.ellipse(28, 30 + mo * 0.5 + dq * 40, 5, 9 + dq * 6, 0, 0, 2 * PI); ctx.fill();   // drool
  ctx.restore(); }
function eFloor(x, y, w, h, t, live = 1) { ctx.fillStyle = '#0e1626'; ctx.fillRect(x, y, w, h);
  const fy = y + h * 0.55; ctx.fillStyle = '#26324a'; ctx.fillRect(x, fy, w, h - (fy - y)); ctx.strokeStyle = '#4a5a7a'; ctx.lineWidth = 2;
  for (let i = 0; i <= 10; i++) { ctx.beginPath(); ctx.moveTo(x + w * i / 10, fy); ctx.lineTo(x + w / 2 + (i - 5) * w * 0.2, y + h); ctx.stroke(); } for (let j = 0; j < 5; j++) { const yy = fy + (h - (fy - y)) * (j / 5) ** 1.4; ctx.beginPath(); ctx.moveTo(x, yy); ctx.lineTo(x + w, yy); ctx.stroke(); }
  // warning sign; its lamp is dark when the power is out
  const sx = x + w / 2, sy = y + h * 0.28; ctx.beginPath(); ctx.moveTo(sx, sy - w * 0.16); ctx.lineTo(sx + w * 0.18, sy + w * 0.13); ctx.lineTo(sx - w * 0.18, sy + w * 0.13); ctx.closePath(); fs('#ffcf33', 4);
  ctx.fillStyle = OL; ctx.beginPath(); ctx.moveTo(sx + 3, sy - w * 0.08); ctx.lineTo(sx - w * 0.05, sy + w * 0.02); ctx.lineTo(sx + 2, sy + w * 0.02); ctx.lineTo(sx - 4, sy + w * 0.1); ctx.lineTo(sx + w * 0.06, sy - w * 0.01); ctx.lineTo(sx - 1, sy - w * 0.01); ctx.closePath(); ctx.fill();
  if (live > 0) { ctx.strokeStyle = `rgba(140,220,255,${live})`; ctx.lineWidth = 3; for (let i = 0; i < 6; i++) { const bx = x + w * hash(i + Math.floor(t * 8)), by = fy + (h - (fy - y)) * hash(i + 2 + Math.floor(t * 8)); ctx.beginPath(); ctx.moveTo(bx, by); for (let k = 0; k < 4; k++) ctx.lineTo(bx + (hash(i * 9 + k + Math.floor(t * 8)) - 0.5) * w * 0.2, by - k * 8); ctx.stroke(); } glowC(x + w / 2, fy + 40, w * 0.7, '120,200,255', 0.25 * live); }
  txt('10,000 V', sx, sy + w * 0.24, Math.max(12, w * 0.075), '#ffcf33', 4); }
function wasps(x, y, w, h, t, n = 26) { ctx.fillStyle = '#1e1a08'; ctx.fillRect(x, y, w, h); glowC(x + w / 2, y + h * 0.4, w * 0.8, '200,170,40', 0.2);
  ctx.save(); ctx.translate(x + w * 0.5, y + h * 0.18); ctx.beginPath(); ctx.ellipse(0, 0, w * 0.13, w * 0.17, 0, 0, 2 * PI); fs('#b8913a', 3); ctx.strokeStyle = 'rgba(60,40,10,.7)'; for (let i = -2; i <= 2; i++) { ctx.beginPath(); ctx.moveTo(-w * 0.12, i * w * 0.05); ctx.lineTo(w * 0.12, i * w * 0.05); ctx.stroke(); } ctx.fillStyle = OL; blob(0, w * 0.06, w * 0.03); ctx.restore();
  for (let i = 0; i < n; i++) { const a = t * (2 + 3 * hash(i)) + i, bx = x + w * (0.5 + 0.38 * Math.sin(a + i) * hash(i + 4)), by = y + h * (0.45 + 0.35 * Math.cos(a * 1.3 + i) * hash(i + 6)); wasp(bx, by, w / 260, t + i); } }
function wasp(x, y, s, t) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = 'rgba(230,240,255,.7)'; const fl = Math.sin(t * 60) * 0.4; ctx.beginPath(); ctx.ellipse(-3, -9, 7, 4, -0.6 + fl, 0, 2 * PI); ctx.ellipse(5, -9, 7, 4, 0.6 - fl, 0, 2 * PI); ctx.fill();
  ctx.beginPath(); ctx.ellipse(0, 0, 13, 7, 0, 0, 2 * PI); fs('#ffcf1a', 2.5); ctx.fillStyle = OL; ctx.fillRect(-4, -6, 3, 12); ctx.fillRect(3, -6, 3, 12); blob(12, 0, 4); ctx.restore(); }
const INSIDE = [(x, y, w, h, t) => lava(x, y, w, h, t), (x, y, w, h, t) => bear(x, y, w, h, t), (x, y, w, h, t, live) => eFloor(x, y, w, h, t, live), (x, y, w, h, t) => wasps(x, y, w, h, t, 14)];

// a door: frame, number, and the swing (open 0..1); inside is drawn behind it
function door(cx, by, w, h, k, open, t, hi = 0, live = 1, dim = 0) {
  const x = cx - w / 2, y = by - h;
  ctx.beginPath(); ctx.rect(x - 9, y - 9, w + 18, h + 9); fs('#2a2230', 4);
  ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip(); if (open > 0) INSIDE[k](x, y, w, h, t, live); else { ctx.fillStyle = '#000'; ctx.fillRect(x, y, w, h); } ctx.restore();
  if (open < 1) { const dw = w * (1 - open); ctx.beginPath(); ctx.rect(x, y, dw, h); fs(dim ? '#3a2a24' : '#5a3a2a', 3);
    ctx.strokeStyle = 'rgba(0,0,0,.35)'; ctx.lineWidth = 2; ctx.strokeRect(x + dw * 0.14, y + h * 0.08, dw * 0.72, h * 0.36); ctx.strokeRect(x + dw * 0.14, y + h * 0.52, dw * 0.72, h * 0.38);
    ctx.fillStyle = '#d8b04a'; blob(x + dw * 0.84, y + h * 0.55, Math.max(2, w * 0.045)); }
  const nx = cx, ny = y - h * 0.16; ctx.beginPath(); ctx.arc(nx, ny, w * 0.2, 0, 2 * PI); fs(hi ? '#ff3b3b' : '#f4f0e6', 3); txt(String(k + 1), nx, ny + 1, w * 0.24, hi ? '#fff' : OL, 0);
  if (hi) { ctx.strokeStyle = `rgba(255,50,50,${0.6 + 0.4 * Math.sin(t * 20)})`; ctx.lineWidth = 6; ctx.strokeRect(x - 14, y - 14, w + 28, h + 14); glowC(cx, by - h / 2, w * 1.2, '255,40,40', 0.35); }
}

// ---------------------------------------------------------------- big pop captions (1-3 words, from the narration's word times)
function captions(t) { const c = WORDS.find(c => t >= c[0] && t < c[1]); if (!c) return; const k = popK(t, c[0], 0.14);
  ctx.save(); ctx.translate(W / 2, 668); ctx.scale(0.75 + 0.25 * k, 0.75 + 0.25 * k); let size = 52; ctx.font = FNT(size); while (ctx.measureText(c[2]).width > 500) { size -= 2; ctx.font = FNT(size); }
  ctx.shadowColor = 'rgba(0,0,0,.8)'; ctx.shadowOffsetY = 5; ctx.shadowBlur = 0; ctx.lineWidth = 12; ctx.strokeStyle = '#000'; ctx.lineJoin = 'round'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.strokeText(c[2], 0, 0); ctx.shadowColor = 'transparent';
  ctx.fillStyle = /DOOR|ONE|TWO|THREE|FOUR|POWER|OUT|WRONG|CLUE|LAVA|BEAR|WASPS|ELECTRIC/.test(c[2]) ? '#ffcf33' : '#fff'; ctx.fillText(c[2], 0, 0); ctx.restore(); }

// ---------------------------------------------------------------- the scenes
function hallShot(t, o = {}) {   // the four doors, Red with a torch in front
  hallway(t);
  for (let k = 0; k < 4; k++) door(DX[k], DY, DW, DH, k, o.open ? o.open[k] : 0, t, o.hi === k ? 1 : 0, o.live ?? 1, o.dim ? o.dim[k] : 0);
  // torch beam from Red
  const rx = o.rx ?? 270; ctx.save(); ctx.globalCompositeOperation = 'lighter'; const bx = o.beam ?? DX[Math.floor(t * 0.8) % 4]; const g = ctx.createLinearGradient(rx, 760, bx, 470); g.addColorStop(0, 'rgba(255,240,190,.35)'); g.addColorStop(1, 'rgba(255,240,190,.05)'); ctx.fillStyle = g;
  ctx.beginPath(); ctx.moveTo(rx + 22, 735); ctx.lineTo(bx - 70, 420); ctx.lineTo(bx + 70, 420); ctx.closePath(); ctx.fill(); ctx.restore();
  if (!o.noRed) { const p = standPose(0, 1, { face: o.face || 'fear' }); p.hands = [Hrel(p, 30, -6), Hrel(p, 26, -2)]; RED(rx, 900, 0.95, p, t); ctx.fillStyle = '#3a3f55'; ctx.save(); ctx.translate(rx + 30, 748); ctx.rotate(-0.6); ctx.fillRect(-6, -18, 12, 30); ctx.fillStyle = '#fff3c0'; ctx.fillRect(-7, -22, 14, 6); ctx.restore(); }
}
function header(t, s1, s2, col2 = '#ff3b3b', t0 = 0) { const k = popK(t, t0, 0.3); ctx.save(); ctx.translate(W / 2, 104); ctx.scale(k, k); txt(s1, 0, -30, 46, '#fff', 10); txt(s2, 0, 26, 52, col2, 10); ctx.restore(); }
function bigDoor(k, t, t0, open = 1, live = 1) {   // zoom into one door, preview inside
  const z = seg(t, t0 - 0.05, t0 + 0.35, outQ); hallway(t, 0.6); ctx.fillStyle = 'rgba(0,0,0,.55)'; ctx.fillRect(0, 0, W, H);
  const w = lerp(DW, 380, z), h = lerp(DH, 460, z), cx = lerp(DX[k], W / 2, z), by = lerp(DY, 770, z);
  door(cx, by, w, h, k, open * seg(t, t0 + 0.25, t0 + 0.7, outQ), t, 0, live);
  const kk = popK(t, t0 + 0.45); if (kk > 0) { ctx.save(); ctx.translate(W / 2, 830); ctx.scale(kk, kk); chip(NAMES[k], 0, 0, ['#ff8a3a', '#d8a06a', '#7fd4ff', '#ffcf1a'][k], 30); ctx.restore(); }
}
function sHook(t) {
  const z = lerp(1.35, 1, seg(t, 0, 0.9, outQ)); ctx.save(); ctx.translate(W / 2, 470); ctx.scale(z, z); ctx.translate(-W / 2, -470);
  const hi = t < ls('l2') ? Math.floor(t * 9) % 4 : -1;   // roulette
  hallShot(t, { hi, beam: hi >= 0 ? DX[hi] : DX[Math.floor(t * 0.8) % 4] }); ctx.restore();
  header(t, 'MOST PEOPLE PICK', 'THE WRONG DOOR', '#ff3b3b', 0.05);
  if (t > ls('l2') + 0.2) { const kk = popK(t, ls('l2') + 0.25); ctx.save(); ctx.translate(W / 2, 250); ctx.scale(kk, kk); powerIcon(0, 0, t, 1.25); ctx.restore(); }
  if (t > ls('l2') && t < ls('l2') + 0.5 && Math.sin(t * 60) > 0) { ctx.fillStyle = 'rgba(0,0,0,.6)'; ctx.fillRect(0, 0, W, H); }   // lights cut
}
function sDoors(t) { const k = DOOR_T.filter(x => t >= x - 0.15).length - 1; bigDoor(k, t, DOOR_T[k] - 0.15);
  header(t, 'DOOR ' + (k + 1), ['LAVA FLOOR', 'STARVING BEAR', 'ELECTRIC FLOOR', 'ANGRY WASPS'][k], '#ffcf33', DOOR_T[k] - 0.15);
  if (k === 1) chip('HASN\'T EATEN IN A WEEK', W / 2, 885, '#ff8a8a', 20); }
function sPick(t) { const u = t - T_PICK;
  hallShot(t, { hi: Math.floor(t * 7) % 4, face: 'strain' });
  ctx.fillStyle = `rgba(160,0,0,${0.18 + 0.12 * Math.sin(t * 12)})`; ctx.fillRect(0, 0, W, H);
  header(t, 'PICK ONE', 'NOW!', '#ff3b3b', T_PICK);
  const words = WORDS.filter(w => w[0] >= T_PICK && w[0] < T_R1); const n = ['3', '2', '1'], tt = [ls('c1') + 0.8, ls('c1') + 1.5, ls('c1') + 2.2];
  // the number pops on the spoken word
  const W3 = words.filter(w => /^(THREE|TWO|ONE)$/.test(w[2])); for (let i = 0; i < 3; i++) if (W3[i]) tt[i] = W3[i][0];
  for (let i = 2; i >= 0; i--) if (t >= tt[i]) { const k = popK(t, tt[i], 0.2), a = 1 - seg(t, tt[i] + 0.5, tt[i] + 0.7, lin); ctx.save(); ctx.globalAlpha = a; ctx.translate(W / 2, 380); ctx.scale(k * 1.4, k * 1.4); txt(n[i], 0, 0, 150, '#fff', 14); ctx.restore(); break; }
}
function sReveal(t) {
  // three wrong doors, one after the other
  const R = [[T_R1, 0], [T_R2, 1], [T_R4, 3]]; let cur = R[0]; for (const r of R) if (t >= r[0] - 0.2) cur = r; const [t0, k] = cur, u = t - t0 + 0.2;
  ctx.save(); if (u > 0.55 && u < 1.1) shake(10 * (1 - (u - 0.55) / 0.55), t);
  const x = 0, y = 0; if (k === 0) { lava(0, 0, W, H, t); }
  if (k === 1) { bear(0, -60, W, H + 60, t, seg(u, 0.35, 0.65, outQ)); }
  if (k === 3) { wasps(0, 0, W, H, t, 60); }
  // Red's fate
  const fall = seg(u, 0.2, 0.7, inQ);
  if (k === 0) { const p = standPose(0, 1, { face: u > 0.6 ? 'dizzy' : 'shock' }); p.hands = [Hrel(p, -30, -60), Hrel(p, 30, -66)]; ctx.save(); ctx.globalAlpha = 1; guy(270, 640 + fall * 120, 1.2, p, u > 0.6 ? '#2a2420' : RED_C, u > 0.6 ? '#141010' : RED_D, t); ctx.restore();
    if (u > 0.6) for (let i = 0; i < 6; i++) { const q = (t * 0.8 + i / 6) % 1; ctx.fillStyle = `rgba(60,60,60,${0.6 * (1 - q)})`; blob(270 + 20 * Math.sin(i + t * 2), 520 - q * 220, 16 + 26 * q); } }
  if (k === 1) { const p = standPose(0, -1, { face: 'shock' }); p.hands = [Hrel(p, -30, -66), Hrel(p, 30, -70)]; const fl = seg(u, 0.45, 0.8, inQ); ctx.save(); ctx.translate(lerp(380, 280, fl), lerp(900, 520, fl)); ctx.rotate(fl * 2); ctx.scale(1 - 0.7 * fl, 1 - 0.7 * fl); guy(0, 0, 1.1, p, RED_C, RED_D, t); ctx.restore(); }
  if (k === 3) { const run = (u * 260) % 700 - 80, p = gaitPose(0, u * 260, -1, { face: 'fear' }); shiftPose(p, -p.x, 0); guy(W - run, 880, 1.05, p, RED_C, RED_D, t); ctx.fillStyle = '#ff6a6a'; for (let i = 0; i < 5; i++) blob(W - run + 10 * Math.sin(i * 2), 880 - 120 - i * 18, 7); for (let i = 0; i < 18; i++) wasp(W - run + 40 * Math.sin(t * 7 + i), 720 + 50 * Math.cos(t * 9 + i * 2), 1.4, t + i); }
  ctx.restore(); vignette(0.5);
  stamp(['TOAST', 'BEAR SNACK', '', 'NOPE'][k], W / 2, 300, t, t0 + 0.55);
  chip('DOOR ' + (k + 1), W / 2, 120, '#fff', 30, 'rgba(160,20,20,.9)');
}
function sWin(t) { const u = t - T_R3;
  // the electric floor, with the power out: dead. Red walks across to a lit exit.
  eFloor(0, -150, W, H + 150, t, 0); ctx.fillStyle = 'rgba(0,0,0,.25)'; ctx.fillRect(0, 0, W, H);
  const ex = W / 2, ey = 460; ctx.fillStyle = '#fff6d8'; ctx.beginPath(); ctx.rect(ex - 50, ey - 130, 100, 130); ctx.fill(); glowC(ex, ey - 60, 260, '255,240,190', 0.5 * seg(u, 1.5, 3));
  ctx.strokeStyle = OL; ctx.lineWidth = 4; ctx.strokeRect(ex - 50, ey - 130, 100, 130); txt('EXIT', ex, ey - 100, 26, '#1a9a4a', 0);
  const walk = seg(u, 0.6, 4.6, lin), s = lerp(1.2, 0.42, walk), p = gaitPose(0, u * 90, 1, { face: walk > 0.8 ? 'happy' : 'squint' }); shiftPose(p, -p.x, 0); guy(lerp(170, ex, walk), lerp(900, ey, walk), s, p, RED_C, RED_D, t);
  if (u > 0.3) { const kk = popK(t, T_R3 + 0.3); ctx.save(); ctx.translate(W / 2, 560); ctx.scale(kk, kk); powerIcon(0, 0, t, 1.5); ctx.restore(); }
  if (u < 2.4) stamp('SAFE!', W / 2, 760, t, T_R3 + 0.2, '#3dff8a', 70, -0.08);
  chip('DOOR 3', W / 2, 40, '#fff', 30, 'rgba(20,140,60,.92)');
  if (u > 1.0) { const flash = 1 - seg(u, 1.0, 1.4, lin); ctx.fillStyle = `rgba(255,255,255,${0.5 * flash})`; ctx.fillRect(0, 0, W, H); }
}
function sEnd(t) { const u = t - T_END;
  hallShot(t, { open: [0, 0, 0, 0], face: 'grin', hi: -1 });
  header(t, 'DID YOU CATCH', 'THE CLUE?', '#ffcf33', T_END);
  powerIcon(W / 2, 250, t, 1.25);
  if (t > le('e1')) { const kk = popK(t, le('e1')); ctx.save(); ctx.translate(W / 2, 600); ctx.scale(kk, kk); chip('COMMENT YOUR DOOR 👇', 0, 0, '#ffcf33', 30); ctx.restore(); }
}
function frame(T) { const t = Math.min(T, END); ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  ctx.save();
  if (t < DOOR_T[0] - 0.15) sHook(t); else if (t < T_PICK - 0.1) sDoors(t); else if (t < T_R1 - 0.2) sPick(t); else if (t < T_R3 - 0.1) sReveal(t); else if (t < T_END - 0.1) sWin(t); else sEnd(t);
  ctx.restore(); vignette(0.45);
  const cutAt = [DOOR_T[0] - 0.15, T_PICK - 0.1, T_R1 - 0.2, T_R2 - 0.2, T_R4 - 0.2, T_R3 - 0.1, T_END - 0.1]; for (const c of cutAt) if (t >= c && t < c + 0.12) { ctx.fillStyle = `rgba(255,255,255,${0.35 * (1 - (t - c) / 0.12)})`; ctx.fillRect(0, 0, W, H); }
  captions(t);
}
//@SOUND
function scheduleSound(T0) {
  if (!AC) return;
  if (bus) { const old = bus; old.gain.setValueAtTime(0, AC.currentTime); setTimeout(() => old.disconnect(), 300); }
  bus = AC.createGain(); bus.connect(master);
  const at = (t, fn, ...a) => { if (t >= 0 && t < END) fn(T0 + t, ...a); };
  // a tense bed: low drone + heartbeat, faster at the countdown
  for (let t = 0; t < END - 0.5; t += 2) { tone(T0 + t, 55, 2.6, { type: 'sawtooth', gain: 0.035, lp: 300, a: 0.6 }); tone(T0 + t, 82.4, 2.6, { type: 'triangle', gain: 0.025, a: 0.6 }); }
  for (let t = 0.1, i = 0; t < END - 0.5; i++) { const fast = t > T_PICK && t < T_R1; tone(T0 + t, 60, 0.16, { f2: 40, gain: 0.32 }); tone(T0 + t + 0.18, 55, 0.14, { f2: 38, gain: 0.2 }); t += fast ? 0.5 : 0.9; }
  { const half = 0.25, prog = [[220, 262, 330], [175, 220, 262], [196, 247, 294], [165, 208, 247]]; for (let t = 0.1, i = 0; t < END - 0.3; t += half, i++) tone(T0 + t, prog[Math.floor(i / 8) % 4][[0, 1, 2, 1][i % 4]], half * 1.7, { type: 'triangle', gain: 0.025 }); }
  for (let t = 0.05; t < ls('l2'); t += 1 / 9) at(t, tone, 1400, 0.04, { type: 'square', gain: 0.03 });   // roulette ticks
  at(ls('l2'), noise, 0.4, { type: 'lowpass', f: 300, gain: 0.5 }); at(ls('l2'), tone, 120, 0.5, { f2: 40, gain: 0.4 });   // power cut
  DOOR_T.forEach(d => { at(d - 0.15, SFX.whoosh, 0.35); at(d + 0.25, tone, 180, 0.4, { type: 'square', f2: 90, gain: 0.05, lp: 900 }); });
  at(DOOR_T[0] + 0.4, noise, 1.2, { type: 'lowpass', f: 600, gain: 0.2 }); at(DOOR_T[1] + 0.4, noise, 1.0, { type: 'bandpass', f: 180, q: 2, gain: 0.5 }); at(DOOR_T[1] + 0.4, tone, 90, 0.9, { type: 'sawtooth', f2: 60, gain: 0.08, lp: 400 });
  at(DOOR_T[2] + 0.4, tone, 120, 1.0, { type: 'sawtooth', gain: 0.05, lp: 2000 }); for (let i = 0; i < 6; i++) at(DOOR_T[2] + 0.4 + i * 0.15, noise, 0.05, { type: 'highpass', f: 4000, gain: 0.2 });
  for (let i = 0; i < 8; i++) at(DOOR_T[3] + 0.4 + i * 0.12, tone, 220 + 40 * (i % 3), 0.14, { type: 'sawtooth', gain: 0.03, lp: 1500 });
  at(T_PICK, SFX.ding); for (let i = 0; i < 12; i++) at(T_PICK + 0.6 + i * 0.2, tone, 1500, 0.04, { type: 'square', gain: 0.035 });
  [[T_R1, 0], [T_R2, 1], [T_R4, 3]].forEach(([t0, k]) => { at(t0 - 0.2, SFX.whoosh, 0.4); at(t0 + 0.55, SFX.crash); at(t0 + 0.55, SFX.thud);
    if (k === 0) at(t0 + 0.4, noise, 1.2, { type: 'lowpass', f: 900, f2: 200, gain: 0.5 }); if (k === 1) at(t0 + 0.4, noise, 0.8, { type: 'bandpass', f: 160, q: 1.5, gain: 0.7 }); if (k === 3) for (let i = 0; i < 10; i++) at(t0 + 0.2 + i * 0.1, tone, 230 + 30 * (i % 4), 0.12, { type: 'sawtooth', gain: 0.04, lp: 1600 }); });
  at(T_R3, SFX.ding); at(T_R3 + 1.0, tone, 523, 0.3, { type: 'triangle', gain: 0.12 }); at(T_R3 + 1.15, tone, 659, 0.3, { type: 'triangle', gain: 0.12 }); at(T_R3 + 1.3, tone, 784, 0.5, { type: 'triangle', gain: 0.14 });
  at(T_END, SFX.whoosh, 0.35);
}
