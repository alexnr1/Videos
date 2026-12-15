// ======================================================= THE QUIET KID, PART 5 (the comments said: A, take Nova to court)
FREEZE = 44.6; END = 48.2;
CH.dad = { skin: '#f0c8a8', skinD: '#d39f80', hair: '#b8a070', hairD: '#8a7448', style: 'short', top: '#3a4458', topD: '#262e3e', pants: '#262e3e', iris: '#4a7ab0' };
CH.judge = { skin: '#6e4530', skinD: '#55331f', hair: '#e2e2e2', hairD: '#a8a8a8', style: 'short', top: '#17181f', topD: '#0b0c10', pants: '#17181f', iris: '#2a1a10' };
CH.lawyer = { skin: '#e9c4a0', skinD: '#c99f7c', hair: '#1a1410', hairD: '#0a0806', style: 'swoop', top: '#2b2f3c', topD: '#1a1d26', pants: '#1a1d26', iris: '#3a2a1a' };
function courtroom(t) {   // warm wood panels, the seal, tall windows
  let g = ctx.createLinearGradient(0, -200, 0, 720); g.addColorStop(0, '#3a2618'); g.addColorStop(1, '#6a4a30'); ctx.fillStyle = g; ctx.fillRect(-300, -200, 1200, 920);
  ctx.strokeStyle = 'rgba(0,0,0,.25)'; ctx.lineWidth = 3; for (let x = -300; x < 900; x += 90) { ctx.strokeRect(x + 10, 360, 70, 300); }
  for (const wx of [-40, 520]) { ctx.fillStyle = '#c9dcf0'; ctx.fillRect(wx, 40, 90, 240); ctx.fillStyle = 'rgba(255,255,255,.35)'; for (let y = 50; y < 280; y += 30) ctx.fillRect(wx + 6, y, 78, 3); ctx.strokeStyle = '#2a1a10'; ctx.lineWidth = 6; ctx.strokeRect(wx, 40, 90, 240); }
  ctx.fillStyle = '#d4a020'; blob(270, 170, 66); ctx.fillStyle = '#7a5a10'; blob(270, 170, 56); ctx.fillStyle = '#e8c35a'; blob(270, 170, 50);   // the seal: scales of justice
  ctx.strokeStyle = '#5a400c'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(270, 136); ctx.lineTo(270, 200); ctx.moveTo(240, 148); ctx.lineTo(300, 148); ctx.moveTo(250, 206); ctx.lineTo(290, 206); ctx.stroke();
  for (const sx of [240, 300]) { ctx.beginPath(); ctx.moveTo(sx, 148); ctx.lineTo(sx - 10, 176); ctx.moveTo(sx, 148); ctx.lineTo(sx + 10, 176); ctx.stroke(); ctx.beginPath(); ctx.arc(sx, 176, 11, 0, PI); ctx.stroke(); }
  for (const fx of [120, 420]) { ctx.fillStyle = '#5a4630'; ctx.fillRect(fx - 3, 160, 6, 260); ctx.fillStyle = fx < 270 ? '#2f4a8a' : '#8a2a2a'; ctx.beginPath(); ctx.moveTo(fx + 3, 166); ctx.quadraticCurveTo(fx + 40, 186, fx + 60, 170); ctx.lineTo(fx + 56, 250); ctx.quadraticCurveTo(fx + 36, 262, fx + 3, 244); ctx.closePath(); ctx.fill(); }
  g = ctx.createLinearGradient(0, 700, 0, 1100); g.addColorStop(0, '#5a3a24'); g.addColorStop(1, '#3a2416'); ctx.fillStyle = g; ctx.fillRect(-300, 700, 1200, 500);
  const L = ctx.createRadialGradient(270, 200, 40, 270, 300, 520); L.addColorStop(0, 'rgba(255,230,170,.18)'); L.addColorStop(1, 'rgba(255,230,170,0)'); ctx.fillStyle = L; ctx.fillRect(-300, -200, 1200, 1200);
}
function bench(x = 270, y = 520, w = 260) {   // the judge's bench, in front of the judge
  ctx.fillStyle = '#4a2e1a'; ctx.fillRect(x - w / 2, y, w, 200); ctx.fillStyle = '#5e3c22'; ctx.fillRect(x - w / 2 - 10, y - 14, w + 20, 18);
  ctx.strokeStyle = 'rgba(0,0,0,.3)'; ctx.lineWidth = 3; ctx.strokeRect(x - w / 2 + 16, y + 24, w / 2 - 24, 150); ctx.strokeRect(x + 8, y + 24, w / 2 - 24, 150);
  ctx.fillStyle = '#d4a020'; ctx.fillRect(x - 40, y + 4, 80, 14); ctx.fillStyle = '#2a1a0c'; ctx.font = FONT(10, 900); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('JUDGE', x, y + 11);
}
function courtTable(x, y, w) { ctx.fillStyle = '#5e3c22'; ctx.fillRect(x - w / 2, y, w, 22); ctx.fillStyle = '#4a2e1a'; ctx.fillRect(x - w / 2 + 10, y + 22, w - 20, 220); ctx.fillStyle = '#fbf8ef'; ctx.fillRect(x - 30, y - 6, 50, 8); }
function gavel(x, y, a, s = 1) {   // head centre at (x, y), handle down-right, rotated by a
  ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(s, s);
  ctx.fillStyle = '#6a3e1e'; ctx.strokeStyle = '#1a0c04'; ctx.lineWidth = 4; rr(-8, 0, 16, 150, 6); ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#7a4a24'; rr(-58, -26, 116, 52, 12); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#d4a020'; ctx.fillRect(-46, -26, 10, 52); ctx.fillRect(36, -26, 10, 52); ctx.fillStyle = 'rgba(255,255,255,.18)'; ctx.fillRect(-50, -20, 100, 6);
  ctx.restore();
}
function gavelShot(t, u, t0) {   // close on the block: the gavel comes down at t0
  courtroom(t); ctx.fillStyle = 'rgba(10,6,4,.55)'; ctx.fillRect(-300, -200, 1200, 1400);
  ctx.fillStyle = '#5e3c22'; ctx.fillRect(-300, 760, 1200, 400); ctx.fillStyle = '#7a4a24'; ell(270, 760, 110, 26); ctx.fill(); ctx.fillStyle = '#5a3418'; ctx.fillRect(160, 760, 220, 30); ell(270, 790, 110, 26); ctx.fill();
  const q = u - t0, a = q < 0 ? lerp(-0.9, -1.25, clamp((u) / Math.max(0.01, t0))) : -0.12 + 0.05 * Math.exp(-q * 9) * Math.sin(q * 40), y = q < 0 ? lerp(520, 440, clamp(u / Math.max(0.01, t0))) : 706;
  gavel(q < 0 ? 330 : 300, y, a, 1.25);
  if (q >= 0 && q < 0.5) { ctx.strokeStyle = `rgba(255,240,200,${1 - q / 0.5})`; ctx.lineWidth = 5; for (let i = 0; i < 8; i++) { const an = PI + i / 7 * PI; ctx.beginPath(); ctx.moveTo(270 + Math.cos(an) * (120 + 200 * q), 770 + Math.sin(an) * (40 + 90 * q)); ctx.lineTo(270 + Math.cos(an) * (170 + 260 * q), 770 + Math.sin(an) * (60 + 120 * q)); ctx.stroke(); } }
}
function wideCourt(t, P) {   // the whole room: judge up front, Nova on the right, Leo and Jake on the left
  courtroom(t);
  person(CH.judge, { x: 270, y: 600, s: 0.95, pose: 'stand', look: P.judgeLook || 0, face: P.judgeFace || 'neutral', seed: 7, talk: P.judgeTalk, hands: [[-40, -40], [40, -40]] }, t); bench();
  person(CH.lawyer, { x: 430, y: 800, s: 0.92, pose: 'stand', look: P.lawLook ?? -0.6, face: P.lawFace || 'smirk', seed: 21, talk: P.lawTalk, hands: P.lawHands }, t);
  person(CH.rep, { x: 515, y: 805, s: 0.88, pose: 'stand', look: -0.7, face: P.repFace || 'smirk', seed: 13 }, t);
  courtTable(460, 790, 200);
  person(CH.jake, { x: 30, y: 805, s: 0.9, pose: 'stand', look: 0.6, face: P.jakeFace || 'neutral', seed: 3, talk: P.jakeTalk, hold: P.jakeHold, hands: P.jakeHands }, t);
  person(CH.leo, { x: 120, y: 800, s: 0.92, pose: 'stand', look: P.leoLook ?? 0.7, face: P.leoFace || 'sus', seed: 1, talk: P.leoTalk, hands: P.leoHands }, t);
  courtTable(80, 790, 200);
}
function storeBack(u) {   // SkyDash is back: #1
  ctx.fillStyle = '#f4f6fa'; ctx.fillRect(-150, -300, 300, 600); appIcon(0, -150, 46);
  ctx.fillStyle = '#1a1d27'; ctx.font = FONT(30); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('SkyDash', 0, -70);
  ctx.fillStyle = '#2f7bff'; rr(-60, -44, 120, 40, 20); ctx.fill(); ctx.fillStyle = '#fff'; ctx.font = FONT(20); ctx.fillText('GET', 0, -24);
  const k = seg(u, 0.4, 0.8, outBack); ctx.save(); ctx.translate(0, 50); ctx.scale(k, k); ctx.fillStyle = '#ffcf33'; rr(-110, -32, 220, 64, 16); ctx.fill(); ctx.fillStyle = '#1a1d27'; ctx.font = FONT(30); ctx.fillText('#1 in Games', 0, 2); ctx.restore();
  const n = Math.floor(lerp(12000, 2400000, inQ(clamp(u / 3.4)))); ctx.fillStyle = '#3a3f4f'; ctx.font = FONT(17, 800); ctx.fillText(n.toLocaleString('en-US') + ' downloads', 0, 124);
  ctx.fillStyle = '#e8b400'; ctx.font = FONT(22); ctx.fillText('★★★★★', 0, 160);
}
function dmScreen(u) {   // a message from R. Vance
  lockBg('9:41'); notif(-150, 'R. Vance', '$1,000,000 for SkyDash.', seg(u, 0.2, 0.5), '#1a1d27');
  if (u > 1.0) notif(-70, 'R. Vance', 'Final offer. Tonight only.', seg(u, 1.0, 1.3), '#1a1d27');
}
const CUTS5 = [3.4, 9.0, 12.6, 17.6, 20.8, 23.6, 25.6, 29.6, 34.0, 37.6, 41.4];
function frame(T) {
  const t = Math.min(T, FREEZE); T_NOW = t; ctx.setTransform(SC, 0, 0, SC, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  let shk = 0; for (const s of [0.35, 34.3]) { const q = t - s; if (q > 0 && q < 0.35) shk = 10 * (1 - q / 0.35); }
  ctx.save(); ctx.translate(shk * Math.sin(t * 90), shk * Math.cos(t * 70));
  if (t < 3.4) { const u = t; cam(lerp(1.35, 1.12, outQ(clamp(u / 0.6))), 270, 620); gavelShot(t, u, 0.35); }
  else if (t < 9.0) { const u = t - 3.4; cam(lerp(1.0, 1.08, u / 5.6), 270, 560);
    wideCourt(t, { lawTalk: (u > 0.4 && u < 2.4) || (u > 2.9 && u < 5.2), lawHands: u > 2.9 ? [[-70, -80], [40, -10]] : [[-60, -20], [40, -10]], leoFace: u > 3.2 ? 'shock' : 'sus', jakeFace: u > 3.2 ? 'angry' : 'neutral' }); }
  else if (t < 12.6) { const u = t - 9.0; cam(lerp(1.0, 1.1, u / 3.6), 270, 470); courtroom(t); ctx.fillStyle = 'rgba(20,30,60,.3)'; ctx.fillRect(-300, -200, 1200, 1400);
    person(CH.leo, { x: 270, y: 1040, s: 2.5, face: 'sad', look: 0, lookY: 0.4, seed: 1 }, t); }
  else if (t < 17.6) { const u = t - 12.6; cam(lerp(1.0, 1.06, u / 5), 270, 560); courtroom(t);
    ctx.fillStyle = 'rgba(255,240,200,' + (0.25 * seg(u, 0.1, 0.4) * (1 - seg(u, 1.4, 2.4))) + ')'; ctx.fillRect(-300, -200, 1200, 1400);   // the doors swing open: daylight
    const dx = lerp(-80, 180, outQ(clamp((u - 0.3) / 1.6)));
    person(CH.dad, { x: dx, y: 790, s: 0.98, pose: u < 1.9 ? 'walk' : 'stand', ph: u * 2.2, look: 0.6, face: u > 2.2 ? 'focus' : 'neutral', seed: 5, talk: u > 2.6 && u < 4.8 }, t);
    person(CH.jake, { x: 400, y: 805, s: 0.95, pose: 'stand', look: -0.8, face: 'shock', seed: 3, talk: u > 1.0 && u < 1.8 }, t);
    person(CH.leo, { x: 490, y: 800, s: 0.95, pose: 'stand', look: -0.8, face: u > 1.0 ? 'shock' : 'sus', seed: 1 }, t); courtTable(450, 790, 220); }
  else if (t < 20.8) { const u = t - 17.6; cam(lerp(1.05, 1.15, u / 3.2), 270, 600); courtroom(t);   // the witness stand
    person(CH.judge, { x: 420, y: 590, s: 0.95, pose: 'stand', look: -0.6, face: 'focus', seed: 7, hands: [[-40, -40], [40, -40]] }, t); bench(420, 510, 220);
    person(CH.dad, { x: 200, y: 760, s: 1.0, pose: 'stand', look: 0.3, face: u > 1.8 ? 'angry' : 'focus', seed: 5, talk: u > 0.3 && u < 2.9, hands: u > 1.8 ? [[-60, -20], [70, -90]] : [[-50, -10], [50, -10]] }, t);
    ctx.fillStyle = '#5e3c22'; ctx.fillRect(90, 700, 220, 22); ctx.fillStyle = '#4a2e1a'; ctx.fillRect(100, 722, 200, 260); ctx.fillStyle = '#d4a020'; ctx.fillRect(160, 740, 80, 14); ctx.fillStyle = '#2a1a0c'; ctx.font = FONT(10, 900); ctx.textAlign = 'center'; ctx.fillText('WITNESS', 200, 748); }
  else if (t < 23.6) { const u = t - 20.8; cam(lerp(1.0, 1.1, sm(u / 2.8)), 270, lerp(470, 430, sm(u / 2.8))); screenFrame(() => emailScreen(4));
    const k = seg(u, 0.5, 0.75, outBack); if (k > 0) { ctx.save(); ctx.translate(390, 220); ctx.rotate(-0.18); ctx.scale(1.6 - 0.6 * k, 1.6 - 0.6 * k); ctx.globalAlpha = clamp(k * 2); ctx.strokeStyle = '#d0202a'; ctx.lineWidth = 6; rr(-110, -34, 220, 68, 10); ctx.stroke(); ctx.fillStyle = '#d0202a'; ctx.font = FONT(38); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('EXHIBIT A', 0, 2); ctx.restore(); } }
  else if (t < 25.6) { const u = t - 23.6; cam(lerp(1.1, 1.18, u / 2), 200, 600); wideCourt(t, { jakeFace: 'smirk', jakeTalk: u > 0.2 && u < 1.6, jakeHold: 'phone', jakeHands: [[20, -100], [34, -104]], leoFace: 'smirk', lawFace: 'sus', repFace: 'sus' }); }
  else if (t < 29.6) { const u = t - 25.6; ctx.fillStyle = '#20232c'; ctx.fillRect(-300, -200, 1200, 1400); cam(lerp(1.0, 1.1, u / 4), 270, 480); phone(270, 480, 1.45, () => liveScreen(t, 0.6 + u * 0.45)); }
  else if (t < 34.0) { const u = t - 29.6; cam(lerp(1.0, 1.1, u / 4.4), 330, 560);
    wideCourt(t, { lawFace: 'shock', lawLook: -0.2, repFace: 'angry', judgeFace: u > 1.6 ? 'angry' : 'shock', judgeLook: 0.5, judgeTalk: u > 1.8 && u < 4.0, leoFace: 'sus', jakeFace: 'smirk', jakeHold: 'phone', jakeHands: [[20, -90], [34, -94]] });
    if (u < 1.4) { ctx.fillStyle = 'rgba(160,220,255,.9)'; for (let i = 0; i < 3; i++) { const q = (u * 1.6 + i / 3) % 1; ell(410 + 6 * i, 600 + 60 * q, 4, 7); ctx.fill(); } } }   // the lawyer sweating
  else if (t < 37.6) { const u = t - 34.0; cam(lerp(1.08, 1.0, outQ(clamp(u / 0.6))), 270, 560); courtroom(t);   // the verdict
    person(CH.judge, { x: 270, y: 600, s: 0.95, pose: 'stand', face: 'focus', seed: 7, hands: [[-40, -40], [40, -40]] }, t); bench();
    const up = 6 * Math.sin(u * 14);
    person(CH.dad, { x: 70, y: 800, s: 0.9, pose: 'stand', look: 0.4, face: 'smile', seed: 5, hands: [[-50, -10], [50, -10]] }, t);
    person(CH.jake, { x: 190, y: 805, s: 0.95, pose: 'stand', look: 0.4, face: 'laugh', seed: 3, hands: [[-78, -205 + up], [78, -205 - up]] }, t);
    person(CH.leo, { x: 330, y: 800, s: 0.98, pose: 'stand', look: -0.3, face: 'happy', seed: 1, hands: [[-78, -205 - up], [78, -205 + up]] }, t);
    person(CH.rep, { x: 500, y: 805, s: 0.9, pose: 'stand', look: -0.7, face: 'angry', seed: 13 }, t);
    for (let i = 0; i < 40; i++) { const q = (u * 0.5 + hash(i)) % 1; ctx.fillStyle = ['#ffcf33', '#ff4d6d', '#5fb4ff', '#5fd35a'][i % 4]; ctx.save(); ctx.translate(hash(i + 3) * 540, -40 + q * 1000); ctx.rotate(u * 5 + i); ctx.fillRect(-5, -3, 10, 6); ctx.restore(); } }
  else if (t < 41.4) { const u = t - 37.6; ctx.fillStyle = '#10131c'; ctx.fillRect(-300, -200, 1200, 1400); cam(lerp(1.0, 1.08, u / 3.8), 270, 500);
    phone(270, 500, 1.35, () => { if (u < 1.3) { lockBg('8:15'); notif(-110, 'App Store', 'SkyDash is back! 🎉', seg(u, 0.3, 0.6), '#2f7bff'); } else storeBack(u - 1.3); }); }
  else { const u = t - 41.4; cam(lerp(1.0, 1.08, u / 3.2), 270, 470); bedroom(t, true);
    person(CH.leo, { x: 270, y: 1040, s: 2.5, face: u > 1.0 ? 'shock' : 'smile', look: 0, lookY: 0.2, seed: 1 }, t);
    ctx.save(); ctx.translate(W / 2, 140); ctx.scale(1.25, 1.25); notif(0, 'R. Vance', '$1,000,000 for SkyDash.', seg(u, 0.5, 0.8), '#1a1d27'); ctx.restore(); }
  ctx.restore();
  const v = ctx.createRadialGradient(W / 2, H / 2, 260, W / 2, H / 2, 640); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.45)'); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
  for (const c of CUTS5) { const q = t - c; if (q >= 0 && q < 0.18) { ctx.fillStyle = `rgba(0,0,0,${0.8 * (1 - q / 0.18)})`; ctx.fillRect(0, 0, W, H); } }
  for (const s of [0.35, 34.3]) { const q = t - s; if (q >= 0 && q < 0.12) { ctx.fillStyle = `rgba(255,250,230,${0.6 * (1 - q / 0.12)})`; ctx.fillRect(0, 0, W, H); } }
  if (t < 3.2) { const k = 1 - seg(t, 2.9, 3.2, lin); ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(0,0,0,.55)'; rr(W / 2 - 140, 112, 280, 36, 18); ctx.fill(); ctx.fillStyle = '#ffd36a'; ctx.font = FONT(17, 900); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('THE QUIET KID · PART 5', W / 2, 130); ctx.restore(); }
  caption(t, 0.0, 0.35, 'You voted A.', 214, 44);
  if (t > 0.35 && t < 3.3) { popText('LEO', W / 2, 220, t, 0.35, 3.3, 60, '#5fb4ff'); popText('vs.', W / 2, 282, t, 0.45, 3.3, 40, '#ffffff'); popText('NOVA GAMES', W / 2, 344, t, 0.55, 3.3, 60, '#ff4d5a'); }
  bubble(t, 3.8, 6.0, 'He\'s 15.\nHe has NO case.', 400, 440);
  bubble(t, 6.3, 8.8, 'And that old email?\nFAKE.', 400, 440);
  caption(t, 9.2, 10.8, 'No proof…', 200, 44); caption(t, 10.9, 12.5, 'no SkyDash.\nForever.', 200, 40);
  if (t > 13.3 && t < 14.8) popText('DAD?!', W / 2, 260, t, 13.3, 14.8, 72);
  bubble(t, 15.2, 17.4, 'That email is real.\nI was there.', 180, 400);
  caption(t, 17.8, 19.0, '2016.', 200, 44);
  bubble(t, 18.3, 20.6, 'The “Miller game”…\nwas MY game.', 230, 380);
  caption(t, 21.0, 23.4, 'Nova buried his game…\nto save their own.', 830, 34);
  bubble(t, 23.8, 25.4, 'And we have\nTHIS.', 120, 420);
  caption(t, 25.8, 29.4, '“Once you sign, kid…\nSkyDash disappears.”', 186, 34);
  bubble(t, 31.4, 33.8, 'Nova Games…\nI’ve seen enough.', 330, 380);
  if (t > 34.3 && t < 37.5) { popText('LEO', W / 2, 220, t, 34.3, 37.5, 76, '#5fb4ff'); popText('WINS', W / 2, 300, t, 34.45, 37.5, 76, '#ffcf33'); }
  caption(t, 37.8, 39.4, 'That night…', 830, 40); caption(t, 39.5, 41.2, 'the whole world\nplayed SkyDash.', 820, 36);
  caption(t, 42.6, 44.4, 'Then HE texted.', 830, 44);
  if (T >= FREEZE) { const k = seg(T, FREEZE, FREEZE + 0.5, lin); ctx.save(); ctx.globalAlpha = k; ctx.fillStyle = 'rgba(5,6,10,.72)'; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = '#ffd36a'; ctx.font = FONT(24, 900); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText('THE QUIET KID', W / 2, 300);
    const s = 1 + 0.15 * (1 - seg(T, FREEZE, FREEZE + 0.5, outQ)); ctx.save(); ctx.translate(W / 2, 380); ctx.scale(s, s); ctx.fillStyle = '#fff'; ctx.font = FONT(96); ctx.fillText('PART 6', 0, 0); ctx.restore();
    ctx.font = FONT(28, 800); ctx.fillStyle = '#e8e8ee'; ctx.fillText('What should Leo do?', W / 2, 470);
    ctx.font = FONT(22, 700); ctx.fillStyle = '#9ad0ff'; ctx.fillText('A: Say NO. Take down Vance.', W / 2, 512); ctx.fillText('B: Take the $1,000,000', W / 2, 546); ctx.restore(); }
}
