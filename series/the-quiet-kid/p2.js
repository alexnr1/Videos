// ======================================================= THE QUIET KID, PART 2
FREEZE = 42.0; END = 45.6;
CH.principal = { skin: '#e9b892', skinD: '#c98f6a', hair: '#b8b8bc', hairD: '#8a8a90', style: 'short', top: '#4a5568', topD: '#323b4a', pants: '#2b2f38', iris: '#4a3a2a' };
CH.rep = { skin: '#c48a62', skinD: '#a06a48', hair: '#1b1410', hairD: '#0b0806', style: 'pony', top: '#1f2330', topD: '#121520', pants: '#1f2330', iris: '#3a2618', lashes: true };

// Jake walks over to Leo's table
function sceneConfront(t, u, mode) {
  cafeteria(t);
  // crowd: phones down, watching; laughing on cue
  const laugh = mode === 'roast';
  table(-40, 470, 620, 0.55);
  for (let i = 0; i < 6; i++) { const c = EXTRA[i], x = 10 + i * 100;
    person(c, { x, y: 482, s: 0.5, face: laugh ? (i % 2 ? 'laugh' : 'happy') : (u > 2 && mode === 'pa' ? 'shock' : 'sus'), look: -0.7, lookY: 0.3, seed: i + 20 }, t); }
  const jx = mode === 'walk' ? lerp(640, 400, seg(u, 0, 1.2)) : 400;
  const jFace = mode === 'roast' ? (u < 0.4 ? 'shock' : 'angry') : mode === 'pa' ? 'sus' : (u > 1.2 ? 'laugh' : 'smirk');
  const jHands = mode === 'walk' && u > 1.3 ? [[-56, -6], [-50, -70]] : null;
  person(CH.jake, { x: jx, y: 790, s: 1.0, pose: mode === 'walk' && u < 1.2 ? 'walk' : 'stand', ph: u * 1.8, dir: -1, look: -0.8, face: jFace, seed: 3, hands: jHands, talk: mode === 'walk' && ((u > 0.5 && u < 2.3) || (u > 2.7 && u < 4.4)) }, t);
  if (jHands) { ctx.save(); ctx.translate(jx - 50, 700); ctx.rotate(-0.2); ctx.fillStyle = '#16181f'; rr(-16, -28, 32, 56, 6); ctx.fill(); ctx.fillStyle = '#5fb4ff'; rr(-13, -24, 26, 48, 4); ctx.fill(); ctx.restore(); }
  const lf = mode === 'roast' ? 'smirk' : mode === 'pa' ? 'shock' : 'sad';
  leoTable(t, { face: lf, look: mode === 'pa' ? 0.2 : 0.4, lookY: mode === 'pa' ? -0.2 : 0.5, hands: [[-40, -36], [36, -40]] });
}
// the game's final boss
function bossScreen(u) {
  const g = ctx.createLinearGradient(0, -300, 0, 300); g.addColorStop(0, '#3a2a6a'); g.addColorStop(1, '#8a5ac0'); ctx.fillStyle = g; ctx.fillRect(-150, -300, 300, 600);
  for (let i = 0; i < 6; i++) { ctx.fillStyle = 'rgba(255,255,255,.18)'; const x = ((i * 70 - u * 120) % 360 + 360) % 360 - 180; ell(x, 140 + (i % 3) * 50, 40, 14); ctx.fill(); }
  // storm cloud body
  const by = -70 + Math.sin(u * 3) * 6, k = seg(u, 0.3, 1.0, outBack);
  ctx.save(); ctx.translate(0, by); ctx.scale(k, k);
  ctx.fillStyle = '#3a3448'; for (const [x, y, r] of [[-90, 10, 60], [90, 10, 60], [-60, 70, 58], [60, 70, 58], [0, 90, 60], [-120, 70, 42], [120, 70, 42], [0, -30, 62]]) blob(x, y, r);
  ctx.save(); ctx.translate(0, 176 * 0.95 + 10); ctx.scale(0.95, 0.95); head(CH.jake, { face: 'smirk', look: 0, lookY: 0.2, seed: 3 }, u, 0); ctx.restore();
  // lightning
  if (Math.sin(u * 9) > 0.6) { ctx.strokeStyle = '#ffe15a'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(-60, 90); ctx.lineTo(-74, 130); ctx.lineTo(-58, 130); ctx.lineTo(-76, 175); ctx.stroke(); }
  ctx.restore();
  // health bar
  ctx.fillStyle = 'rgba(0,0,0,.5)'; rr(-120, -268, 240, 54, 10); ctx.fill(); ctx.fillStyle = '#ff5a4a'; ctx.font = FONT(15, 900); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('FINAL BOSS: JAKE', 0, -252);
  ctx.fillStyle = '#2a1a1a'; rr(-104, -238, 208, 14, 7); ctx.fill(); ctx.fillStyle = '#ff5a4a'; rr(-104, -238, 208 * (1 - 0.3 * seg(u, 2.2, 2.6)), 14, 7); ctx.fill();
  // the player's plane
  ctx.save(); ctx.translate(-70 + Math.sin(u * 2) * 20, 220 + Math.cos(u * 2.5) * 10); ctx.rotate(-0.3); planeIcon(0, 0, 22, '#fff'); ctx.restore();
  if (u > 2.1 && u < 2.5) { ctx.fillStyle = '#ffe15a'; for (let i = 0; i < 3; i++) blob(-50 + (u - 2.1) * 300 + i * 20, 180 - (u - 2.1) * 500 - i * 30, 5); }
}
function speaker(t, u) {
  ctx.fillStyle = '#efe3c6'; ctx.fillRect(-300, -200, 1200, 1400);
  ctx.fillStyle = '#ddcca6'; ctx.fillRect(-300, 700, 1200, 600);
  ctx.save(); ctx.translate(270, 420); const s = 1 + 0.02 * Math.sin(u * 40) * (u < 3 ? 1 : 0); ctx.scale(s, s);
  ctx.fillStyle = '#e8e4da'; rr(-120, -120, 240, 240, 26); ctx.fill(); ctx.strokeStyle = '#b8ae98'; ctx.lineWidth = 6; ctx.stroke();
  ctx.fillStyle = '#4a4a50'; for (let y = -84; y <= 84; y += 24) for (let x = -84; x <= 84; x += 24) if (x * x + y * y < 96 * 96) blob(x, y, 6);
  ctx.restore();
  for (let i = 0; i < 3; i++) { const ph = (u * 1.6 + i / 3) % 1; ctx.strokeStyle = `rgba(80,70,50,${0.6 * (1 - ph)})`; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(270, 420, 150 + ph * 120, -0.5, 0.5); ctx.stroke(); ctx.beginPath(); ctx.arc(270, 420, 150 + ph * 120, PI - 0.5, PI + 0.5); ctx.stroke(); }
}
function office(t) {
  let g = ctx.createLinearGradient(0, 0, 0, 700); g.addColorStop(0, '#d9cfbb'); g.addColorStop(1, '#c9bda5'); ctx.fillStyle = g; ctx.fillRect(-300, -200, 1200, 900);
  ctx.fillStyle = '#9a8a6a'; ctx.fillRect(330, 120, 200, 220); ctx.fillStyle = '#bfe0f5'; ctx.fillRect(342, 132, 176, 196);
  ctx.fillStyle = 'rgba(255,255,255,.55)'; for (let y = 140; y < 326; y += 16) ctx.fillRect(342, y, 176, 7);
  ctx.fillStyle = '#7a5a3a'; ctx.fillRect(20, 150, 150, 190); ctx.fillStyle = '#5a3f26'; for (let y = 196; y < 340; y += 48) ctx.fillRect(20, y, 150, 8);
  const bc = ['#c0392b', '#2f7bff', '#3a8a5a', '#f2c14e', '#8a5ac0']; for (let r = 0; r < 3; r++) for (let i = 0; i < 6; i++) { ctx.fillStyle = bc[(i + r * 2) % 5]; ctx.fillRect(28 + i * 22, 160 + r * 48, 16, 34); }
  ctx.fillStyle = '#fff'; ctx.fillRect(220, 160, 80, 60); ctx.strokeStyle = '#b8860b'; ctx.lineWidth = 5; ctx.strokeRect(220, 160, 80, 60); ctx.fillStyle = '#b8860b'; ctx.font = FONT(10, 800); ctx.textAlign = 'center'; ctx.fillText('PRINCIPAL', 260, 194);
  g = ctx.createLinearGradient(0, 700, 0, 1100); g.addColorStop(0, '#8a6a4a'); g.addColorStop(1, '#6a4e34'); ctx.fillStyle = g; ctx.fillRect(-300, 700, 1200, 500);
}
function officeDesk() {
  ctx.fillStyle = '#5a3a22'; ctx.fillRect(180, 700, 400, 34); ctx.fillStyle = '#4a2e1a'; ctx.fillRect(190, 734, 380, 200);
  ctx.fillStyle = '#fbf8ef'; ctx.save(); ctx.translate(300, 706); ctx.rotate(-0.06); ctx.fillRect(-46, -8, 92, 12); ctx.restore();
  ctx.fillStyle = '#16181f'; rr(450, 688, 60, 14, 4); ctx.fill();
}
function sceneOffice(t, u, mode) {
  office(t);
  const leoP = { x: 115, y: 770, s: 1.0, pose: 'stand', dir: 1, look: 0.7, lookY: 0.1, face: mode === 'text' ? 'shock' : 'neutral', seed: 1 };
  if (mode === 'offer' && u > 3.3) leoP.face = 'shock';
  person(CH.principal, { x: 310, y: 740, s: 0.95, pose: 'stand', look: -0.6, face: 'smile', seed: 11, hands: [[-50, -20], [50, -20]], talk: mode === 'enter' && u > 0.3 && u < 2.0 }, t);
  person(CH.rep, { x: 460, y: 745, s: 0.98, pose: 'stand', look: -0.9, face: mode === 'offer' && u > 3.3 ? 'smirk' : 'smile', seed: 13, hands: mode === 'offer' && u > 0.6 ? [[-56, -6], [-40, -60]] : null, talk: mode === 'offer' && ((u > 0.6 && u < 2.6) || (u > 3.3 && u < 5.0)) }, t);
  officeDesk();
  person(CH.leo, leoP, t);
}
function contract(t, u, mode) {       // top view of the contract on the desk
  ctx.fillStyle = '#6a4a2e'; ctx.fillRect(-300, -200, 1200, 1400); ctx.strokeStyle = 'rgba(0,0,0,.12)'; ctx.lineWidth = 3; for (let y = -200; y < 1200; y += 38) { ctx.beginPath(); ctx.moveTo(-300, y + 10 * Math.sin(y)); ctx.lineTo(900, y); ctx.stroke(); }
  ctx.save(); ctx.translate(270, 470); ctx.rotate(-0.03);
  ctx.fillStyle = 'rgba(0,0,0,.25)'; ctx.fillRect(-196, -276, 404, 560); ctx.fillStyle = '#fbf8ef'; ctx.fillRect(-200, -280, 400, 560);
  ctx.fillStyle = '#1a1d27'; ctx.textAlign = 'center'; ctx.font = FONT(24, 900); ctx.fillText('PURCHASE AGREEMENT', 0, -226);
  ctx.fillStyle = '#e0503a'; ctx.font = FONT(16, 800); ctx.fillText('NOVA GAMES', 0, -196);
  ctx.fillStyle = '#c8c4b8'; for (let i = 0; i < 6; i++) ctx.fillRect(-160, -160 + i * 22, 320 - (i % 3) * 40, 8);
  ctx.fillStyle = '#1a1d27'; ctx.font = FONT(18, 700); ctx.fillText('Buyer receives all rights to SkyDash', 0, 0);
  const k = seg(u, 0.4, 0.8, outBack); ctx.save(); ctx.translate(0, 70); ctx.scale(k, k); ctx.fillStyle = '#1e8a4a'; ctx.font = FONT(56, 900); ctx.fillText('$1,000,000', 0, 0); ctx.restore();
  ctx.fillStyle = '#c8c4b8'; for (let i = 0; i < 3; i++) ctx.fillRect(-160, 120 + i * 20, 300 - i * 50, 7);
  ctx.strokeStyle = '#1a1d27'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-40, 230); ctx.lineTo(160, 230); ctx.stroke(); ctx.font = FONT(13, 700); ctx.textAlign = 'left'; ctx.fillText('SIGN HERE  ✕', -150, 228);
  ctx.restore();
  if (mode === 'sign') {           // the pen comes in
    const p = seg(u, 0.2, 1.6), px = lerp(620, 340, p), py = lerp(980, 700, p) + (u > 1.6 && u < 2.0 ? -4 * Math.sin(u * 30) : 0);
    ctx.save(); ctx.translate(px, py); ctx.rotate(-0.7); ctx.fillStyle = '#1a1d27'; rr(-8, 0, 16, 190, 6); ctx.fill(); ctx.fillStyle = '#d0a040'; ctx.fillRect(-8, 0, 16, 14); ctx.fillStyle = '#c0c0c8'; ctx.beginPath(); ctx.moveTo(-8, 0); ctx.lineTo(0, -26); ctx.lineTo(8, 0); ctx.fill(); ctx.restore();
    ctx.fillStyle = CH.leo.skin; blob(px + 60, py + 70, 34);
  }
}

// ======================================================= one frame (Part 2)
const CUTS = [6.4, 11.4, 16.6, 19.8, 24.2, 30.6, 34.6, 39.4];
function frame(T) {
  const t = Math.min(T, FREEZE); T_NOW = t; ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  ctx.save();
  if (t < 6.4) { const u = t; cam(lerp(1.28, 1.18, sm(u / 6.4)), lerp(300, 280, u / 6.4), lerp(640, 620, u / 6.4)); sceneConfront(t, u, 'walk'); }
  else if (t < 11.4) { const u = t - 6.4; if (u < 2.6) { cam(lerp(1.0, 1.1, u / 2.6), 270, 480); sceneJake(t, 3.2); } else { cam(lerp(1.0, 1.1, sm((u - 2.6) / 2.4)), 270, 480); sceneLeoClose(t, u - 2.6); } }
  else if (t < 16.6) { const u = t - 11.4; ctx.fillStyle = '#1a1d27'; ctx.fillRect(0, 0, W, H); cam(lerp(1.0, 1.25, sm(u / 5.2)), 270, lerp(480, 420, u / 5.2)); phone(270, 500, 1.35, () => bossScreen(u)); }
  else if (t < 19.8) { const u = t - 16.6; cam(lerp(1.35, 1.5, u / 3.2), 330, 610); sceneConfront(t, u, 'roast'); }
  else if (t < 24.2) { const u = t - 19.8; if (u < 2.6) { cam(1.0 + 0.04 * u, 270, 480); speaker(t, u); } else { cam(1.25, 260, 640); sceneConfront(t, u, 'pa'); } }
  else if (t < 30.6) { const u = t - 24.2; cam(lerp(1.0, 1.1, u / 6.4), 300, lerp(560, 580, u / 6.4)); sceneOffice(t, u, u < 1.2 ? 'enter' : 'offer'); }
  else if (t < 34.6) { const u = t - 30.6; cam(lerp(1.0, 1.1, u / 4), 270, 480); contract(t, u + 1, 'sign'); }
  else if (t < 39.4) { const u = t - 34.6; ctx.save(); cam(1.0, 270, 480); contract(t, 3, 'sign'); ctx.restore(); ctx.fillStyle = 'rgba(0,0,0,.5)'; ctx.fillRect(0, 0, W, H); cam(lerp(1.0, 1.1, u / 4.8), 270, 480);
    phone(270, 520, 1.35, () => { lockBg('12:58'); notif(-110, 'Unknown number', 'DON’T SIGN.', (u - 0.3) * 3, '#3a3f4f'); notif(-30, 'Unknown number', 'They’re lying to you.', (u - 2.2) * 3, '#3a3f4f'); }, (u > 0.3 && u < 0.8) || (u > 2.2 && u < 2.7) ? 1 : 0); }
  else { const u = t - 39.4; cam(lerp(1.0, 1.15, sm(u / 2.5)), 270, 470); cafeteria(t); ctx.fillStyle = 'rgba(30,20,10,.25)'; ctx.fillRect(-300, -200, 1200, 1400);
    person(CH.leo, { x: 270, y: 1040, s: 2.5, face: 'shock', look: 0.1, lookY: 0.4, hands: [[-40, -36], [36, -40]], seed: 1 }, t); }
  ctx.restore();
  const v = ctx.createRadialGradient(W / 2, H / 2, 260, W / 2, H / 2, 640); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.45)'); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
  for (const c of CUTS) { const q = t - c; if (q >= 0 && q < 0.18) { ctx.fillStyle = `rgba(0,0,0,${0.8 * (1 - q / 0.18)})`; ctx.fillRect(0, 0, W, H); } }
  // series tag
  if (t < 3.4) { const k = 1 - seg(t, 3.0, 3.4, lin); ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(0,0,0,.55)'; rr(W / 2 - 140, 112, 280, 36, 18); ctx.fill(); ctx.fillStyle = '#ffd36a'; ctx.font = FONT(17, 900); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('THE QUIET KID · PART 2', W / 2, 130); ctx.restore(); }
  // words
  bubble(t, 0.5, 2.4, 'YOU made SkyDash?', 380, 520);
  bubble(t, 2.7, 4.5, 'Nobody would\nbelieve that.', 380, 520);
  caption(t, 4.6, 6.3, 'Everyone was\nwatching.');
  bubble(t, 6.6, 9.0, 'If you really made it…\nput ME in your game.', 300, 300);
  bubble(t, 9.3, 11.3, 'You’re already\nin it.', 330, 270);
  caption(t, 11.6, 13.4, 'He opened the\nlast level…', 830, 40);
  caption(t, 13.6, 16.4, 'The final boss\nwas Jake.', 830, 40);
  if (t > 16.7 && t < 19.6) popText('OHHHH!', W / 2, 260, t, 16.7, 19.6, 64);
  caption(t, 19.9, 22.4, '“Leo Park, to the\nprincipal’s office.”', 760, 34);
  caption(t, 22.5, 24.1, 'Nobody had ever\nheard his name.', 200);
  caption(t, 24.4, 25.6, 'Nova Games came\nin person.', 160, 34);
  bubble(t, 25.0, 26.8, 'Leo! Come in.', 300, 530);
  bubble(t, 27.0, 28.8, 'We want SkyDash.', 420, 532);
  bubble(t, 29.0, 30.5, 'Sign today.', 450, 532);
  caption(t, 30.7, 32.6, 'One million dollars.', 140);
  caption(t, 32.8, 34.5, 'He picked up the pen…', 140, 34);
  caption(t, 35.0, 36.9, 'Then his phone\nbuzzed.', 830, 34);
  caption(t, 39.6, 41.6, 'Who sent it?', 230, 44);
  if (T >= FREEZE) { const k = seg(T, FREEZE, FREEZE + 0.5, lin); ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(5,6,10,.72)'; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = '#ffd36a'; ctx.font = FONT(24, 900); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('THE QUIET KID', W / 2, 330);
    const s = 1 + 0.15 * (1 - seg(T, FREEZE, FREEZE + 0.5, outQ)); ctx.save(); ctx.translate(W / 2, 410); ctx.scale(s, s); ctx.fillStyle = '#fff'; ctx.font = FONT(96); ctx.fillText('PART 3', 0, 0); ctx.restore();
    ctx.font = FONT(26, 700); ctx.fillStyle = '#e8e8ee'; ctx.fillText('Who sent the text? Comment', W / 2, 500); ctx.fillText('your guess ↓', W / 2, 536); ctx.restore(); }
}
