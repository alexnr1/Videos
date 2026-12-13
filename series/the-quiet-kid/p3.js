// ======================================================= THE QUIET KID, PART 3
FREEZE = 44.0; END = 47.6;
function gymBack(t) {
  let g = ctx.createLinearGradient(0, 0, 0, 700); g.addColorStop(0, '#f4b37a'); g.addColorStop(1, '#e98a6a'); ctx.fillStyle = g; ctx.fillRect(-300, -200, 1200, 900);
  ctx.fillStyle = '#9a4a3a'; ctx.fillRect(-300, 160, 1200, 540);
  ctx.strokeStyle = 'rgba(60,20,10,.35)'; ctx.lineWidth = 3;
  for (let y = 160, r = 0; y < 700; y += 30, r++) { ctx.beginPath(); ctx.moveTo(-300, y); ctx.lineTo(900, y); ctx.stroke(); for (let x = -300 + (r % 2) * 40; x < 900; x += 80) { ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + 30); ctx.stroke(); } }
  ctx.fillStyle = '#e8e2d4'; ctx.fillRect(330, 260, 150, 60); ctx.fillStyle = '#7a2a2a'; ctx.font = FONT(30, 900); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('GYM', 405, 292);
  ctx.fillStyle = '#3a6a4a'; rr(-60, 520, 200, 180, 8); ctx.fill(); ctx.fillStyle = '#2a5038'; ctx.fillRect(-70, 510, 220, 22);
  g = ctx.createLinearGradient(0, 700, 0, 1100); g.addColorStop(0, '#8a8a8e'); g.addColorStop(1, '#6a6a70'); ctx.fillStyle = g; ctx.fillRect(-300, 700, 1200, 500);
  ctx.fillStyle = 'rgba(0,0,0,.12)'; for (let i = 0; i < 5; i++) ell(100 + i * 110, 900 + hash(i) * 120, 30 + hash(i + 3) * 30, 8), ctx.fill();
}
function oldNews(k) {     // the old article about Jake's dad
  ctx.save(); ctx.translate(270, 470); ctx.scale(k, k); ctx.rotate(-0.03);
  ctx.fillStyle = 'rgba(0,0,0,.3)'; ctx.fillRect(-206, -146, 420, 300); ctx.fillStyle = '#efe6cf'; ctx.fillRect(-210, -150, 420, 300);
  ctx.fillStyle = '#1a1d27'; ctx.textAlign = 'center'; ctx.font = FONT(15, 800); ctx.fillText('THE DAILY GAZETTE  ·  2016', 0, -124);
  ctx.font = FONT(25, 900); ctx.fillText('Local dad loses his own', 0, -86); ctx.fillText('game to Nova Games', 0, -56);
  ctx.fillStyle = '#9a9488'; ctx.fillRect(-180, -30, 150, 120); ctx.fillStyle = CH.jake.hair; blob(-105, 0, 26); ctx.fillStyle = CH.jake.skin; blob(-105, 18, 24); ctx.fillStyle = '#4a5568'; ctx.fillRect(-140, 44, 70, 46);
  ctx.fillStyle = '#c8c0ac'; for (let i = 0; i < 6; i++) ctx.fillRect(-10, -26 + i * 20, 180 - (i % 2) * 30, 8);
  ctx.restore();
}
function contract7(t, u) {
  ctx.fillStyle = '#6a4a2e'; ctx.fillRect(-300, -200, 1200, 1400);
  ctx.save(); ctx.translate(270, 470); ctx.rotate(0.02);
  ctx.fillStyle = 'rgba(0,0,0,.25)'; ctx.fillRect(-196, -276, 404, 560); ctx.fillStyle = '#fbf8ef'; ctx.fillRect(-200, -280, 400, 560);
  ctx.fillStyle = '#1a1d27'; ctx.textAlign = 'center'; ctx.font = FONT(16, 800); ctx.fillText('PAGE 7 OF 7', 0, -244);
  ctx.fillStyle = '#c8c4b8'; for (let i = 0; i < 14; i++) ctx.fillRect(-170, -210 + i * 22, 340 - (i % 3) * 50, 7);
  const k = seg(u, 1.2, 1.8); ctx.fillStyle = `rgba(255,230,60,${0.75 * k})`; ctx.fillRect(-178, 110, 356 * k, 70);
  ctx.fillStyle = '#1a1d27'; ctx.font = FONT(13, 700); ctx.fillText('14.3 The Seller agrees to make games ONLY for', 0, 132); ctx.fillText('Nova Games for 10 years, and may never', 0, 150); ctx.fillText('publish under his own name again.', 0, 168);
  ctx.fillStyle = '#c8c4b8'; for (let i = 0; i < 3; i++) ctx.fillRect(-170, 200 + i * 22, 300 - i * 60, 7);
  ctx.restore();
}
const CUTS3 = [4.2, 9.4, 13.8, 18.6, 21.4, 27.0, 31.4, 36.6, 40.2];
function frame(T) {
  const t = Math.min(T, FREEZE); T_NOW = t; ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  ctx.save();
  if (t < 4.2) { const u = t; ctx.save(); cam(1.0, 270, 480); contract(t, 3, 'sign'); ctx.restore(); ctx.fillStyle = 'rgba(0,0,0,.5)'; ctx.fillRect(0, 0, W, H); cam(lerp(1.12, 1.0, sm(u / 4.2)), 270, 480);
    phone(270, 520, 1.35, () => { lockBg('12:58'); notif(-110, 'Unknown number', 'DON’T SIGN.', 1, '#3a3f4f'); notif(-30, 'Unknown number', 'They’re lying to you.', 1, '#3a3f4f'); }, u < 0.5 ? 1 : 0); }
  else if (t < 9.4) { const u = t - 4.2; cam(lerp(1.0, 1.1, u / 5.2), 300, 570); office(t);
    person(CH.principal, { x: 310, y: 740, s: 0.95, pose: 'stand', look: -0.6, face: u > 2.6 ? 'sus' : 'smile', seed: 11, hands: [[-50, -20], [50, -20]] }, t);
    person(CH.rep, { x: 460, y: 745, s: 0.98, pose: 'stand', look: -0.9, face: u > 2.2 ? 'angry' : 'smile', seed: 13, talk: u > 2.9 && u < 4.6 }, t);
    officeDesk(); person(CH.leo, { x: 115, y: 770, s: 1.0, pose: 'stand', dir: 1, look: 0.7, face: 'neutral', seed: 1, talk: u > 0.4 && u < 2.2 }, t); }
  else if (t < 13.8) { const u = t - 9.4; cam(lerp(1.05, 1.15, u / 4.4), 290, 600); hallway(t);
    const walking = u < 1.6; person(CH.leo, { x: walking ? lerp(40, 250, u / 1.6) : 250, y: 760, s: 0.95, pose: walking ? 'walk' : 'stand', ph: u * 1.8, dir: 1, look: walking ? 0.5 : 0, lookY: walking ? 0 : 1, face: walking ? 'neutral' : (u > 2.2 ? 'shock' : 'neutral'), hold: walking ? null : 'phone', hands: walking ? null : [[-16, -50], [16, -50]], seed: 1 }, t); }
  else if (t < 18.6) { const u = t - 13.8; cam(lerp(1.0, 1.12, u / 4.8), 270, 560); gymBack(t);
    const stepOut = seg(u, 2.0, 3.2); ctx.save(); if (u < 3.6) { ctx.filter = `brightness(${lerp(0.05, 1, seg(u, 3.0, 3.6))})`; }
    person(CH.jake, { x: lerp(620, 410, stepOut), y: 780, s: 1.0, pose: stepOut > 0 && stepOut < 1 ? 'walk' : 'stand', ph: u * 1.8, dir: -1, look: -0.7, face: 'sus', seed: 3, hands: [[-56, -6], [56, -6]] }, t); ctx.restore();
    person(CH.leo, { x: 140, y: 790, s: 1.0, pose: 'stand', look: u > 2.0 ? 0.8 : 0.2, lookY: 0.1, face: u > 3.3 ? 'shock' : 'neutral', seed: 1 }, t); }
  else if (t < 21.4) { const u = t - 18.6; cam(lerp(1.0, 1.08, u / 2.8), 270, 470); gymBack(t); person(CH.jake, { x: 270, y: 1040, s: 2.4, face: u < 1.4 ? 'sus' : 'sad', look: -0.4, lookY: 0.3, seed: 3, talk: u > 0.3 && u < 1.3 }, t); }
  else if (t < 27.0) { const u = t - 21.4; cam(lerp(1.15, 1.25, u / 5.6), 300, 600); gymBack(t);
    person(CH.jake, { x: 410, y: 780, s: 1.0, pose: 'stand', look: -0.6, lookY: 0.6, face: 'sad', seed: 3, talk: (u > 0.2 && u < 2.4) || (u > 2.8 && u < 5.2) }, t);
    person(CH.leo, { x: 170, y: 790, s: 1.0, pose: 'stand', look: 0.8, face: 'shock', seed: 1 }, t); }
  else if (t < 31.4) { const u = t - 27.0; ctx.fillStyle = '#2a2420'; ctx.fillRect(-300, -200, 1200, 1400); cam(lerp(1.0, 1.15, u / 4.4), 270, 480); oldNews(seg(u, 0, 0.5, outBack)); }
  else if (t < 36.6) { const u = t - 31.4; cam(lerp(1.0, 1.15, sm(u / 5.2)), 270, lerp(480, 600, sm(u / 5.2))); contract7(t, u); }
  else if (t < 40.2) { const u = t - 36.6; cam(lerp(1.0, 1.1, sm(u / 3.6)), 270, 470); gymBack(t); person(CH.leo, { x: 270, y: 1040, s: 2.5, face: 'shock', look: 0.1, lookY: 0.2, seed: 1 }, t); }
  else { const u = t - 40.2; cam(lerp(1.15, 1.22, u / 3.8), 300, 600); gymBack(t);
    person(CH.jake, { x: 410, y: 780, s: 1.0, pose: 'stand', look: -0.6, face: 'smirk', seed: 3, hands: [[-56, -6], [-70, -40]], talk: u > 0.2 && u < 2.0 }, t);
    person(CH.leo, { x: 170, y: 790, s: 1.0, pose: 'stand', look: 0.8, face: u > 1.8 ? 'sus' : 'neutral', seed: 1 }, t); }
  ctx.restore();
  const v = ctx.createRadialGradient(W / 2, H / 2, 260, W / 2, H / 2, 640); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.45)'); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
  for (const c of CUTS3) { const q = t - c; if (q >= 0 && q < 0.18) { ctx.fillStyle = `rgba(0,0,0,${0.8 * (1 - q / 0.18)})`; ctx.fillRect(0, 0, W, H); } }
  if (t < 3.6) { const k = 1 - seg(t, 3.2, 3.6, lin); ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(0,0,0,.55)'; rr(W / 2 - 140, 112, 280, 36, 18); ctx.fill(); ctx.fillStyle = '#ffd36a'; ctx.font = FONT(17, 900); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('THE QUIET KID · PART 3', W / 2, 130); ctx.restore(); }
  caption(t, 0.4, 2.2, 'Someone warned him.', 830, 40); caption(t, 2.3, 4.1, 'So he didn’t sign.', 830, 40);
  bubble(t, 4.6, 6.6, 'I need a day\nto think.', 150, 430);
  bubble(t, 7.1, 9.2, 'The offer ends\ntonight.', 450, 440);
  caption(t, 10.9, 13.6, '“Behind the gym. 3:15.”', 200, 36);
  caption(t, 14.0, 16.0, 'Someone was\nalready there.', 200);
  if (t > 17.2 && t < 18.6) popText('JAKE?!', W / 2, 300, t, 17.2, 18.6, 72);
  bubble(t, 18.9, 20.0, 'Yeah. It was me.', 300, 230);
  bubble(t, 21.6, 23.8, 'Nova did the same\nthing to my dad.', 400, 390);
  bubble(t, 24.2, 26.8, 'They took his game…\nand he got nothing.', 400, 390);
  caption(t, 27.4, 31.2, 'Jake wasn’t a bully\nfor no reason.', 830, 36);
  caption(t, 31.6, 33.6, 'Page 7.\nThe tiny print.', 150, 36);
  caption(t, 36.8, 39.9, 'They wanted SkyDash…\nand Leo.', 200, 38);
  bubble(t, 40.4, 42.4, 'So… want my help?', 420, 390);
  if (T >= FREEZE) { const k = seg(T, FREEZE, FREEZE + 0.5, lin); ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(5,6,10,.72)'; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = '#ffd36a'; ctx.font = FONT(24, 900); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('THE QUIET KID', W / 2, 300);
    const s = 1 + 0.15 * (1 - seg(T, FREEZE, FREEZE + 0.5, outQ)); ctx.save(); ctx.translate(W / 2, 380); ctx.scale(s, s); ctx.fillStyle = '#fff'; ctx.font = FONT(96); ctx.fillText('PART 4', 0, 0); ctx.restore();
    ctx.font = FONT(28, 800); ctx.fillStyle = '#e8e8ee'; ctx.fillText('Should Leo trust Jake?', W / 2, 470);
    ctx.font = FONT(24, 700); ctx.fillStyle = '#9ad0ff'; ctx.fillText('A: Trust him   ·   B: It’s a trap', W / 2, 512); ctx.restore(); }
}
