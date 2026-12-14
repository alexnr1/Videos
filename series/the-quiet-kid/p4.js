// ======================================================= THE QUIET KID, PART 4 (the comments said: trust Jake)
FREEZE = 44.6; END = 48.2;
function jakeRoom(t) {   // Jake's room at night: same layout as Leo's, red and gold, a trophy shelf
  bedroom(t, true); ctx.fillStyle = 'rgba(120,20,30,.18)'; ctx.fillRect(-300, -200, 1200, 1000);
  ctx.save(); ctx.translate(470, 210); ctx.fillStyle = '#d4a020'; ctx.fillRect(-20, 0, 40, 10); ctx.fillRect(-6, -30, 12, 30); ctx.beginPath(); ctx.moveTo(-22, -60); ctx.lineTo(22, -60); ctx.lineTo(12, -30); ctx.lineTo(-12, -30); ctx.closePath(); ctx.fill(); ctx.restore();
}
function oldLaptop(x, y, s, glow) {   // dad's old laptop, chunky and grey, screen facing the camera
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ctx.fillStyle = '#4a4d55'; ctx.beginPath(); ctx.moveTo(-110, 0); ctx.lineTo(110, 0); ctx.lineTo(100, -140); ctx.lineTo(-100, -140); ctx.closePath(); ctx.fill();
  ctx.fillStyle = glow ? '#cfe3ff' : '#1a1d24'; ctx.fillRect(-88, -128, 176, 116); if (glow) { ctx.fillStyle = '#3a4a6a'; for (let i = 0; i < 6; i++) ctx.fillRect(-76, -116 + i * 16, 140 - (i % 3) * 30, 6); ctx.fillStyle = 'rgba(255,230,60,.8)'; ctx.fillRect(-80, -54, 160, 14); }
  ctx.fillStyle = '#35373e'; ctx.fillRect(-122, 0, 244, 12); ctx.fillStyle = '#8a8d95'; ctx.font = FONT(10, 800); ctx.textAlign = 'center'; ctx.fillText('2016', 0, -2);
  if (glow) { const g = ctx.createRadialGradient(0, -70, 10, 0, -70, 260); g.addColorStop(0, 'rgba(170,210,255,.35)'); g.addColorStop(1, 'rgba(170,210,255,0)'); ctx.fillStyle = g; ctx.fillRect(-260, -330, 520, 520); }
  ctx.restore();
}
function emailScreen(u) {   // the 2016 email on dad's laptop
  ctx.fillStyle = '#f4f6fa'; ctx.fillRect(-10, 70, 560, 820); ctx.fillStyle = '#dde3ee'; ctx.fillRect(-10, 70, 560, 48);
  ctx.fillStyle = '#5a6380'; ctx.font = FONT(16, 800); ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillText('Mail  ·  Archive 2016', 24, 95);
  ctx.fillStyle = '#1a1d27'; ctx.font = FONT(15, 700);
  [['From:', 'R. Vance, CEO, Nova Games'], ['To:', 'Legal Team'], ['Date:', 'March 3, 2016'], ['Subject:', 'Re: the Miller game']].forEach(([a, b], i) => { ctx.fillStyle = '#7a8299'; ctx.fillText(a, 28, 160 + i * 30); ctx.fillStyle = '#1a1d27'; ctx.fillText(b, 110, 160 + i * 30); });
  ctx.fillStyle = '#c8ccd6'; ctx.fillRect(24, 286, 492, 2);
  const L = ['We are NOT releasing his game.', '', 'We just need it off the market', 'before it beats ours.', '', 'Bury it. Same plan for anyone', 'who gets too good.'];
  ctx.font = FONT(22, 800); L.forEach((s, i) => { const y = 340 + i * 40; const hl = (i === 0 && u > 1.2) || (i >= 5 && u > 2.6); if (hl) { const k = seg(u, i === 0 ? 1.2 : 2.6, i === 0 ? 1.7 : 3.1); ctx.fillStyle = `rgba(255,230,60,${0.8 * k})`; ctx.fillRect(22, y - 18, (ctx.measureText(s).width + 12) * k, 36); }
    ctx.fillStyle = '#1a1d27'; ctx.fillText(s, 28, y); });
  ctx.fillStyle = '#7a8299'; ctx.font = FONT(16, 600); ctx.fillText('— R.V.', 28, 640);
}
function liveScreen(t, u) {   // Jake's phone, streaming from the doorway
  ctx.save(); ctx.scale(0.62, 0.62); ctx.translate(-330, -560); office(t); person(CH.rep, { x: 330, y: 745, s: 1.0, pose: 'stand', look: -0.6, face: u < 2.4 ? 'smirk' : 'shock', seed: 13, talk: u < 1.6 }, t); officeDesk(); ctx.restore();
  ctx.fillStyle = 'rgba(0,0,0,.25)'; ctx.fillRect(-150, -300, 300, 600);
  ctx.fillStyle = '#ff2a3a'; rr(-130, -250, 70, 28, 8); ctx.fill(); ctx.fillStyle = '#fff'; ctx.font = FONT(16, 900); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('LIVE', -95, -236);
  const n = Math.floor(lerp(2341, 48902, inQ(clamp(u / 4.6)))); ctx.fillStyle = 'rgba(0,0,0,.5)'; rr(-52, -250, 120, 28, 8); ctx.fill(); ctx.fillStyle = '#fff'; ctx.fillText('👁 ' + n.toLocaleString('en-US'), 8, -236);
  const C = [['maya.k', 'NOVA IS DONE 💀'], ['dev_tom', 'clip this NOW'], ['zoe', 'protect leo at all costs'], ['kyle22', 'JAKE THE GOAT'], ['ana', 'she really said that on camera'], ['mo', 'bury it?? BURY IT??'], ['lil.b', '#SaveSkyDash'], ['rj', 'trust jake was right']];
  ctx.save(); ctx.beginPath(); ctx.rect(-150, 20, 300, 230); ctx.clip(); const sc = u * 52;
  C.forEach(([a, b], i) => { const y = 240 + i * 40 - sc; if (y < 0 || y > 260) return; ctx.textAlign = 'left'; ctx.font = FONT(13, 900); ctx.fillStyle = 'rgba(0,0,0,.45)'; rr(-138, y - 14, 276, 28, 10); ctx.fill(); ctx.fillStyle = '#ffd36a'; ctx.fillText(a, -132, y); const aw = ctx.measureText(a).width; ctx.font = FONT(14, 700); a = ''; ctx.fillStyle = '#fff'; ctx.fillText(b, -132 + aw + 10, y); return; ctx.fillStyle = '#fff'; ctx.fillText(b, -132 + ctx.measureText(a).width + 10, y); });
  ctx.restore();
  for (let i = 0; i < 5; i++) { const ph = (u * 0.9 + i / 5) % 1; ctx.globalAlpha = 1 - ph; ctx.font = FONT(22); ctx.fillText(['❤️', '🔥', '😱', '❤️', '💀'][i], 110 - 10 * Math.sin(ph * 6 + i), 250 - 200 * ph); } ctx.globalAlpha = 1;
}
function storeGone(u) {   // the app store page, the morning after
  ctx.fillStyle = '#f4f6fa'; ctx.fillRect(-150, -300, 300, 600); appIcon(0, -150, 46); ctx.save(); ctx.globalAlpha = 0.6; ctx.fillStyle = '#f4f6fa'; blob(0, -150, 60); ctx.restore();
  ctx.fillStyle = '#1a1d27'; ctx.font = FONT(30); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('SkyDash', 0, -70);
  ctx.fillStyle = '#ff3346'; rr(-124, -36, 248, 94, 14); ctx.fill(); ctx.fillStyle = '#fff'; ctx.font = FONT(17, 900); ctx.fillText('This app is no longer', 0, -6); ctx.fillText('available.', 0, 18);
  ctx.fillStyle = '#7a8299'; ctx.font = FONT(13, 700); ctx.fillText('Removed after a copyright claim', 0, 86); ctx.fillText('by NOVA GAMES', 0, 106);
}
const CUTS4 = [3.4, 9.0, 14.2, 17.6, 21.6, 28.6, 33.6, 37.4, 41.4];
function frame(T) {
  const t = Math.min(T, FREEZE); T_NOW = t; ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  ctx.save();
  if (t < 3.4) { const u = t, z = lerp(1.6, 1.25, outQ(clamp(u / 0.5))) + 0.06 * u / 3.4, hit = seg(u, 1.3, 1.6); cam(z, 270, 620); gymBack(t);   // the handshake, from frame 1
    person(CH.jake, { x: 345, y: 790, s: 1.0, pose: 'stand', look: -0.7, face: 'smirk', seed: 3, hands: [[-75 + 6 * (1 - hit), -70 + 6 * Math.sin(u * 20) * hit], [56, -6]] }, t);
    person(CH.leo, { x: 195, y: 795, s: 1.0, pose: 'stand', look: 0.8, face: u > 1.5 ? 'smile' : 'sus', seed: 1, hands: [[-30, 20], [lerp(30, 75, hit), lerp(10, -70, hit) + 6 * Math.sin(u * 20) * hit]] }, t);
    if (u > 1.5 && u < 2.1) { ctx.strokeStyle = '#fff'; ctx.lineWidth = 4; for (let i = 0; i < 6; i++) { const a = i / 6 * 2 * PI, q = (u - 1.5) / 0.6; ctx.beginPath(); ctx.moveTo(270 + Math.cos(a) * 30 * (1 + q), 615 + Math.sin(a) * 30 * (1 + q)); ctx.lineTo(270 + Math.cos(a) * 50 * (1 + q), 615 + Math.sin(a) * 50 * (1 + q)); ctx.stroke(); } } }
  else if (t < 9.0) { const u = t - 3.4; cam(lerp(1.05, 1.15, u / 5.6), 280, 600); jakeRoom(t); desk(t, true); oldLaptop(300, 770, 0.95, u > 2.3);
    person(CH.jake, { x: 430, y: 770, s: 0.95, pose: 'stand', look: -0.6, lookY: 0.4, face: 'neutral', seed: 3, talk: u > 0.4 && u < 2.2, hands: [[-60, -10], [40, -10]] }, t);
    person(CH.leo, { x: 140, y: 775, s: 0.95, pose: 'stand', look: 0.7, lookY: u > 2.3 ? 0.6 : 0, face: u > 4.2 ? 'shock' : 'neutral', seed: 1 }, t); }
  else if (t < 14.2) { const u = t - 9.0; cam(lerp(1.0, 1.12, sm(u / 5.2)), 270, lerp(480, 420, sm(u / 5.2))); screenFrame(() => emailScreen(u)); }
  else if (t < 17.6) { const u = t - 14.2; cam(lerp(1.0, 1.1, u / 3.4), 270, 470); jakeRoom(t); ctx.fillStyle = 'rgba(170,210,255,.18)'; ctx.fillRect(-300, -200, 1200, 1400);
    person(CH.leo, { x: 270, y: 1040, s: 2.5, face: u > 1.6 ? 'angry' : 'shock', look: 0.1, lookY: 0.5, seed: 1 }, t); }
  else if (t < 21.6) { const u = t - 17.6; cam(lerp(1.15, 1.25, u / 4.0), 290, 600); jakeRoom(t); desk(t, true); oldLaptop(300, 770, 0.95, true);
    person(CH.jake, { x: 430, y: 770, s: 0.95, pose: 'stand', look: -0.7, face: 'smirk', seed: 3, talk: u > 0.2 && u < 2.2, hold: u > 0.6 ? 'phone' : null, hands: u > 0.6 ? [[-20, -60], [10, -64]] : [[-60, -10], [40, -10]] }, t);
    person(CH.leo, { x: 140, y: 775, s: 0.95, pose: 'stand', look: 0.8, face: u > 2.4 ? 'smirk' : 'sus', seed: 1, talk: u > 2.5 && u < 3.6 }, t); }
  else if (t < 28.6) { const u = t - 21.6; cam(lerp(1.0, 1.12, u / 7), 300, 570); office(t);
    person(CH.rep, { x: 440, y: 745, s: 0.98, pose: 'stand', look: -0.9, face: u > 2.4 ? 'smirk' : 'smile', seed: 13, talk: u > 2.6 && u < 6.0, hands: [[-60, -30], [40, -20]] }, t);
    officeDesk(); person(CH.leo, { x: 115, y: 770, s: 1.0, pose: 'stand', dir: 1, look: 0.7, face: u > 5.6 ? 'smirk' : 'sus', seed: 1, talk: u > 0.4 && u < 2.1 }, t); }
  else if (t < 33.6) { const u = t - 28.6; ctx.fillStyle = '#20232c'; ctx.fillRect(-300, -200, 1200, 1400); cam(lerp(1.0, 1.12, u / 5), 270, 480); phone(270, 480, 1.45, () => liveScreen(t, u)); }
  else if (t < 37.4) { const u = t - 33.6; cam(lerp(1.0, 1.08, u / 3.8), 270, 560); office(t);
    person(CH.rep, { x: 440, y: 745, s: 0.98, pose: 'stand', look: -0.9, face: 'angry', seed: 13, talk: u > 0.9 && u < 2.6, hands: [[-80, -110], [40, -20]] }, t);
    officeDesk(); person(CH.leo, { x: 250, y: 770, s: 0.95, pose: 'stand', look: -0.7, face: 'smirk', seed: 1 }, t);
    person(CH.jake, { x: 80, y: 775, s: 1.0, pose: 'stand', look: 0.8, face: 'smirk', seed: 3, hold: 'phone', hands: [[20, -90], [34, -94]] }, t);
    if (u > 0.1 && u < 1.4) popText('48K WATCHING', W / 2, 250, t, 33.7, 35.0, 52, '#ff3346'); }
  else if (t < 41.4) { const u = t - 37.4; ctx.fillStyle = '#10131c'; ctx.fillRect(-300, -200, 1200, 1400); cam(lerp(1.12, 1.0, sm(u / 4)), 270, 500);
    phone(270, 500, 1.35, () => { if (u < 1.8) { lockBg('7:02'); notif(-110, 'App Store', 'SkyDash was removed.', seg(u, 0.5, 0.8), '#2f7bff'); } else storeGone(u); }, u > 0.5 && u < 1.0 ? 1 : 0); }
  else { const u = t - 41.4; cam(lerp(1.0, 1.08, u / 3.2), 270, 470); bedroom(t, false); ctx.fillStyle = 'rgba(30,40,80,.35)'; ctx.fillRect(-300, -200, 1200, 1400);
    person(CH.leo, { x: 270, y: 1040, s: 2.5, face: u > 1.2 ? 'angry' : 'sad', look: 0, lookY: 0.2, seed: 1 }, t); }
  ctx.restore();
  const v = ctx.createRadialGradient(W / 2, H / 2, 260, W / 2, H / 2, 640); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.45)'); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
  for (const c of CUTS4) { const q = t - c; if (q >= 0 && q < 0.18) { ctx.fillStyle = `rgba(0,0,0,${0.8 * (1 - q / 0.18)})`; ctx.fillRect(0, 0, W, H); } }
  if (t < 3.2) { const k = 1 - seg(t, 2.9, 3.2, lin); ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(0,0,0,.55)'; rr(W / 2 - 140, 112, 280, 36, 18); ctx.fill(); ctx.fillStyle = '#ffd36a'; ctx.font = FONT(17, 900); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('THE QUIET KID · PART 4', W / 2, 130); ctx.restore(); }
  caption(t, 0.05, 1.5, 'You said:\ntrust Jake.', 214, 44); if (t > 1.5 && t < 3.3) popText('DEAL.', W / 2, 260, t, 1.5, 3.3, 76);
  bubble(t, 3.7, 5.7, 'My dad kept\neverything.', 400, 420);
  caption(t, 6.0, 8.8, 'Even his old laptop.', 200, 38);
  caption(t, 9.2, 11.4, '2016. From the\nboss of Nova.', 830, 36);
  caption(t, 14.4, 15.9, 'They never wanted\nSkyDash…', 200, 38); caption(t, 16.0, 17.5, 'They wanted it\nGONE.', 200, 44);
  bubble(t, 17.8, 19.9, 'So we make them\nsay it. On camera.', 400, 380);
  bubble(t, 20.1, 21.4, '…Live.', 150, 400);
  caption(t, 21.8, 23.6, 'Next day.\nThe “signing.”', 170, 36);
  bubble(t, 22.0, 23.9, 'Why page 7?', 130, 430);
  bubble(t, 24.2, 27.8, 'Once you sign, kid…\nSkyDash disappears.', 400, 410);
  caption(t, 28.8, 31.0, 'Jake was streaming.', 190, 38); caption(t, 31.1, 33.4, 'The whole time.', 190, 42);
  bubble(t, 34.5, 36.4, 'Turn that OFF!', 420, 400);
  caption(t, 37.6, 39.0, 'The next morning…', 830, 38);
  caption(t, 39.3, 41.2, 'Nova struck back.', 820, 42);
  caption(t, 41.6, 44.4, 'This isn’t over.', 200, 44);
  if (T >= FREEZE) { const k = seg(T, FREEZE, FREEZE + 0.5, lin); ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(5,6,10,.72)'; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = '#ffd36a'; ctx.font = FONT(24, 900); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('THE QUIET KID', W / 2, 300);
    const s = 1 + 0.15 * (1 - seg(T, FREEZE, FREEZE + 0.5, outQ)); ctx.save(); ctx.translate(W / 2, 380); ctx.scale(s, s); ctx.fillStyle = '#fff'; ctx.font = FONT(96); ctx.fillText('PART 5', 0, 0); ctx.restore();
    ctx.font = FONT(28, 800); ctx.fillStyle = '#e8e8ee'; ctx.fillText('What should Leo do?', W / 2, 470);
    ctx.font = FONT(22, 700); ctx.fillStyle = '#9ad0ff'; ctx.fillText('A: Take Nova to court', W / 2, 512); ctx.fillText('B: Build SkyDash 2 with Jake', W / 2, 546); ctx.restore(); }
}
