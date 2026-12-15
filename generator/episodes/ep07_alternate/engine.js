// ep07 engine: D (shots, caps, hud, ev, end, floors) is defined by build.py.  window.setTime(t) draws one frame.
const $ = id => document.getElementById(id);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
// Studio Quality motion: every camera move, zoom and entrance is a CUBIC ease, never linear.
const ease = u => { u = clamp(u, 0, 1); return u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; };   // between two framings
const easeOut = u => 1 - Math.pow(1 - clamp(u, 0, 1), 3);                                                    // entrances, punch-ins, settles
const easeCos = u => -(Math.cos(Math.PI * clamp(u, 0, 1)) - 1) / 2;   // the elevator's drop physics only (keeps the approved timing)
const hash = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const E = D.ev, END_T = D.end;

// ================================================================ 2D scenes
const SHAKES = [[.35, 9], [E.stop, 44], [E.reveal, 34], [E.story, 12], [E.scare, 40], [E.boom, 56]];
D.shots.forEach(s => { if (s.t0 > E.story) SHAKES.push([s.t0, 7]); });
const PUNCH = [[E.reveal, .08], [E.scare, .07], [E.boom, .12]];
function punch(t) { let p = 0; for (const [t0, a] of PUNCH) { const d = t - t0; if (d >= 0 && d < .9) p += a * easeOut(d / .07) * Math.exp(-Math.max(0, d - .07) / .16); } return p; }
// Dutch tilt on every jumpscare / impact: eases in with the hit (0.12 s), then eases back level (0.8 s)
function tilt(t) {
  let r = 0;
  for (const [t0, a] of E.tilt) { const d = t - t0; if (d < 0 || d > .95) continue; r += a * (d < .12 ? easeOut(d / .12) : 1 - ease((d - .12) / .8)); }
  return r;
}
// a rotated frame must be scaled up to keep its corners covered (9:16: cos + 16/9 sin)
const tiltCover = r => { const a = Math.abs(r) * Math.PI / 180; return Math.cos(a) + 1920 / 1080 * Math.sin(a); };
function shake(t) {
  let x = 0, y = 0, r = 0;
  for (const [t0, a] of SHAKES) {
    const d = t - t0; if (d < 0 || d > .6) continue;
    const k = a * Math.exp(-d / .1);
    x += k * (hash(t * 60 + t0) - .5) * 2; y += k * (hash(t * 73 + t0 + 9) - .5) * 2; r += k * .02 * (hash(t * 51 + t0) - .5);
  }
  return [x, y, r];
}
function drawScene(sh, t) {
  const lt = t - sh.t0, u = lt / (sh.t1 - sh.t0);
  const el = $('sc-' + sh.scene); if (!el) return;
  el.style.display = 'block';
  const [sx, sy, sr] = shake(t);
  // handheld micro-sway: a few px of smooth, low-frequency drift (never jitter)
  const sway = [4 * Math.sin(t * .83) + 2 * Math.sin(t * 1.37 + 2), 3 * Math.sin(t * .61 + 1) + 1.5 * Math.sin(t * 1.13), .22 * Math.sin(t * .47)];
  const c = sh.cam, k = ease(u);
  const s = Math.max(1.0, c[0] + (c[3] - c[0]) * k) * (1 + punch(t));
  const fx = c[1] + (c[4] - c[1]) * k, fy = c[2] + (c[5] - c[2]) * k;
  // camera truck: each shot drifts sideways (alternating direction) on the same eased curve, so the
  // 3 depth layers slide against each other: background 0.3x, characters 1.0x, foreground 1.4x
  const dir = sh.dir || 1, trk = dir * 16 * (k - .5) * 2, ped = -6 * (k - .5) * 2;
  // Dutch tilt + roll go on the whole scene, about the centre, scaled up just enough to hide the corners
  const rot = sway[2] + sr + tilt(t);
  el.style.transform = `translate(540px,960px) rotate(${rot.toFixed(3)}deg) scale(${tiltCover(rot).toFixed(4)}) translate(-540px,-960px)`;
  const fr = Math.floor(t * 12);
  el.querySelectorAll('.L').forEach(L => {
    const d = +L.dataset.depth || 1, ov = d < .9 ? 1.08 : d > 1.1 ? 1.04 : 1;   // overscan: parallax and sway never show an edge
    const ls = (1 + (s - 1) * d) * ov;
    let lfx = 540 + (fx - 540) * d, lfy = 960 + (fy - 960) * d;
    lfx = clamp(lfx, 540 / ls + 14, 1080 - 540 / ls - 14); lfy = clamp(lfy, 960 / ls + 14, 1920 - 960 / ls - 14);
    const kd = .55 + .45 * d;   // shake parallax too
    let tf = `translate(${(540 - lfx * ls + sx * kd + (sway[0] + trk) * d).toFixed(2)}px,${(960 - lfy * ls + sy * kd + (sway[1] + ped) * d).toFixed(2)}px) scale(${ls.toFixed(5)})`;
    const has = c => L.classList.contains(c);
    if (has('brth')) tf += ` translate(540px,1920px) scale(${1 + .008 * Math.sin(t * 1.6)},${1 + .014 * Math.sin(t * 1.6)}) translate(-540px,-1920px)`;
    if (has('tall')) tf += ` translate(540px,1880px) scale(${1 + .006 * Math.sin(t * 1.2)},${1 + .012 * Math.sin(t * 1.2)}) translate(-540px,-1880px)`;
    if (has('sway')) tf += ` translate(540px,960px) rotate(${1.2 * Math.sin(t * 1.3)}deg) scale(${1 + .02 * Math.sin(t * 2.1)}) translate(-540px,-960px)`;
    if (has('shake')) tf += ` translate(${4 * (hash(fr * 3.1) - .5)}px,${4 * (hash(fr * 7.7) - .5)}px)`;
    if (has('slideL')) tf += ` translate(${-470 * ease(clamp(u / .8, 0, 1))}px,0px)`;
    if (has('slideR')) tf += ` translate(${470 * ease(clamp(u / .8, 0, 1))}px,0px)`;
    if (has('drift')) tf += ` translate(${(16 * Math.sin(t * .23) + 6 * Math.sin(t * .71)).toFixed(2)}px,${(-10 * Math.sin(t * .19 + 1) - 4 * Math.sin(t * .53)).toFixed(2)}px)`;
    if (has('ripple')) tf += ` translate(540px,980px) scale(${1 + .05 * Math.sin(t * 3)}) translate(-540px,-980px)`;
    if (has('pour')) tf += ` translate(0px,${6 * Math.sin(t * 4)}px)`;
    L.style.transform = tf;
    const LUv = sh.L0 !== undefined ? clamp((t - sh.L0) / (sh.L1 - sh.L0), 0, 1) : u;   // progress over the whole line
    let op = 1;
    if (L.dataset.cy) { const [n, q] = L.dataset.cy.split(',').map(Number); op = (fr % n === q) ? 1 : 0; }
    if (L.dataset.in) { const [a, b] = L.dataset.in.split(',').map(Number); op *= ease((LUv - a) / Math.max(.01, b - a)); }
    if (L.dataset.out) { const [a, b] = L.dataset.out.split(',').map(Number); op *= 1 - ease((LUv - a) / Math.max(.01, b - a)); }
    if (has('flick')) op *= (.86 + .14 * Math.sin(t * 13) * Math.sin(t * 5.3)) * (hash(Math.floor(t * 18)) > .12 ? 1 : .35);
    if (has('mon')) op *= .75 + .25 * Math.sin(t * 31) * Math.sin(t * 7);
    if (has('blink')) { const p = (t + 1.3) % 3.4; op = p < .13 ? 1 : 0; }
    if (has('dead')) { const x = LUv - .86; op = x < 0 ? 0 : x < .06 ? (hash(Math.floor(t * 30)) > .5 ? 1 : 0) : 1; }   // CAM 4 dies on "dead"
    if (has('die')) { const x = LUv - .3; op = x < 0 ? .85 + .15 * Math.sin(t * 9) : x < .08 ? (hash(Math.floor(t * 26)) > .55 ? 1 : 0) : 0; }
    if (has('ring')) op *= Math.floor(t * 5) % 2 ? 1 : .08;
    if (has('knock')) { let k = 0; for (const kt of E.knocks) if (t >= kt) k = Math.max(k, Math.exp(-(t - kt) / .12)); op = k; }
    if (has('haze')) op *= .8 + .2 * Math.sin(t * .4);
    if (has('emerg')) { const x = LUv; op *= x < .35 ? (hash(Math.floor(t * 14)) > .5 ? 1 : .15) : .9 + .1 * Math.sin(t * 6); }
    L.style.opacity = op;
    });
}


// ================================================================ the elevator drop
const FH = 1500, NFL = E.nfl, Y0 = 370, GT = 480, GB = 1762;
// velocity (floors/s): a jolt at 0.35 s, then the drop gathers speed; brakes bite at E.brake and it slams to a halt at E.stop
function vraw(t) {
  if (t < .35) return 0;
  const j = clamp((t - .35) / .12, 0, 1);
  const v = j * (.71 + 2.3 * easeCos((t - .35) / 4.4));
  if (t < E.brake) return v;
  if (t >= E.stop) return 0;
  const vb = .71 + 2.3 * easeCos((E.brake - .35) / 4.4), u = (t - E.brake) / (E.stop - E.brake);
  return vb * Math.pow(1 - u, 1.25);
}
const DT = 1 / 600, POS = [0];
{ let p = 0; for (let k = 1; k * DT <= E.stop + DT; k++) { p += vraw((k - .5) * DT) * DT; POS.push(p); } }
const KN = (NFL - 1) / POS[POS.length - 1];          // normalise: exactly 13 floors down
const posB = t => t <= 0 ? 0 : t >= E.stop ? NFL - 1 : POS[Math.min(POS.length - 1, Math.round(t / DT))] * KN;
// ratchet: the cage surges between floors and drags as each window passes the bars, so every creature gets a glimpse
const RA = t => .84 * clamp((t - .5) / .4, 0, 1) * clamp((E.brake - t) / .5, 0, 1);
function pos(t) { const b = posB(t), k = Math.floor(b), u = b - k; return k + u - RA(t) * Math.sin(2 * Math.PI * u) / (2 * Math.PI); }
const vel = t => (pos(t + .004) - pos(t - .004)) / .008;
let VMAX = 0; for (let t = 0; t < E.brake; t += .01) VMAX = Math.max(VMAX, vel(t));
function bounce(t) {   // the cage bobs on its cable: a kick at the release, a big one at the slam
  let y = 0;
  if (t > .35) y += 14 * Math.exp(-(t - .35) / .18) * Math.sin((t - .35) * 2 * Math.PI * 4);
  if (t > E.stop) y += -46 * Math.exp(-(t - E.stop) / .24) * Math.sin((t - E.stop) * 2 * Math.PI * 3.2);
  return y;
}
// scissor grille: 9 rusty bars + X links in three bands; slides open to the left (bunching up)
const NB = 9, BW = 18, X0 = 74, SP = (1006 - X0 - BW) / (NB - 1), BANDS = [[GT + 22, GT + 84], [1520, 1590], [GB - 74, GB - 8]];
function drawGate(t) {
  const g = ease((t - E.grille0) / .62);
  const xs = []; for (let i = 0; i < NB; i++) {
    const rat = t < E.stop && t > .35 ? (hash(Math.floor(t * 30) * 13 + i) - .5) * 2.4 : 0;   // the gate rattles on its track
    xs.push(X0 + i * (SP * (1 - g) + 13 * g) + rat);
  }
  let s = '<defs><linearGradient id="bar" x1="0" x2="1"><stop offset="0" stop-color="#3a2416"/><stop offset=".4" stop-color="#8a5a34"/><stop offset=".6" stop-color="#6a4226"/><stop offset="1" stop-color="#24160c"/></linearGradient></defs>';
  for (const [a, b] of BANDS) for (let i = 0; i < NB - 1; i++) {
    const x1 = xs[i] + BW / 2, x2 = xs[i + 1] + BW / 2;
    s += `<path d="M${x1},${a} L${x2},${b} M${x1},${b} L${x2},${a}" stroke="#0c0907" stroke-width="13" stroke-linecap="round"/>`;
    s += `<path d="M${x1},${a} L${x2},${b} M${x1},${b} L${x2},${a}" stroke="#6e4a2c" stroke-width="6" stroke-linecap="round"/>`;
  }
  for (let i = 0; i < NB; i++) {
    s += `<rect x="${xs[i]}" y="${GT}" width="${BW}" height="${GB - GT}" fill="url(#bar)" stroke="#0c0907" stroke-width="4"/>`;
    for (const [a, b] of BANDS) s += `<circle cx="${xs[i] + BW / 2}" cy="${(a + b) / 2}" r="7" fill="#5a4a3a" stroke="#0c0907" stroke-width="3"/>`;
    s += `<circle cx="${xs[i] + BW / 2}" cy="${GT - 6}" r="10" fill="#2a2420" stroke="#0c0907" stroke-width="3"/>`;   // track roller
  }
  $('gate').innerHTML = s;
}
function drawSparks(t) {
  if (t < E.brake || t > E.stop + .25) { $('sparks').innerHTML = ''; return; }
  const k = t < E.stop ? 1 : 1 - (t - E.stop) / .25, fr = Math.floor(t * 30);
  let s = '<defs><filter id="sg" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="a"/><feMerge><feMergeNode in="a"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><g filter="url(#sg)">';
  for (const [rx, side] of [[118, 1], [962, -1]]) for (const ry of [GB - 30, GT + 40]) {
    s += `<ellipse cx="${rx}" cy="${ry}" rx="${30 * k}" ry="${16 * k}" fill="#fff1c0" opacity="${.9 * k}"/>`;
    for (let i = 0; i < 16; i++) {
      const h = hash(fr * 31 + i * 7 + rx + ry), h2 = hash(fr * 17 + i * 3 + rx);
      const a = -Math.PI / 2 + side * (.15 + .9 * h) * (ry > 1000 ? 1 : -1) * .9, len = (40 + 160 * h2) * k;
      const x2 = rx + Math.cos(a) * len * (ry > 1000 ? 1 : .6), y2 = ry + Math.sin(a) * len * (ry > 1000 ? 1 : -.4);
      s += `<line x1="${rx}" y1="${ry}" x2="${x2.toFixed(0)}" y2="${y2.toFixed(0)}" stroke="${h > .5 ? '#ffd27a' : '#ff8a2a'}" stroke-width="${2 + 3 * h2}" stroke-linecap="round" opacity="${(.5 + .5 * h) * k}"/>`;
    }
  }
  $('sparks').innerHTML = s + '</g>';
}
function nixie(n, t, flash) {
  const st = String(n).padStart(2, '0');
  $('nx0').textContent = '-'; $('nx1').textContent = st[0]; $('nx2').textContent = st[1];
  const b = flash ? 1.35 : 1;
  ['nx0', 'nx1', 'nx2'].forEach((id, i) => { const e = $(id); e.style.filter = `brightness(${(b * (.92 + .08 * Math.sin(t * 40 + i))).toFixed(2)})`; });
  $('nixie').querySelector('.ar').style.opacity = t > .35 && t < E.stop && Math.floor(t * 6) % 2 ? 1 : .15;
}
function drawElev(t) {
  const p = pos(t), by = bounce(t), v = vel(t);
  for (let k = 1; k <= NFL; k++) {
    const y = Y0 + (k - 1) * FH - p * FH + by, e = $('fl' + k);
    if (y > 1920 || y < -FH) { e.style.display = 'none'; continue; }
    e.style.display = 'block'; e.style.transform = `translateY(${y.toFixed(1)}px)`;
  }
  const y14 = Y0 + (NFL - 1) * FH - p * FH + by;
  $('alt').style.transform = `translateY(${y14.toFixed(1)}px)`; $('alteyes').style.transform = `translateY(${y14.toFixed(1)}px)`;
  // motion blur from the drop speed
  const blur = Math.min(40, v * FH / 30 * .3);
  $('vbs').setAttribute('stdDeviation', `0 ${blur.toFixed(1)}`);
  $('shaft').style.filter = blur > .6 ? 'url(#vblur)' : 'none';
  drawGate(t); drawSparks(t);
  // floor indicator: the floor whose window is passing the bars
  const n = clamp(Math.floor(p + .5) + 1, 1, NFL), fl = Math.abs(p + .5 - Math.round(p + .5));
  nixie(n, t, t < E.stop && fl < .06);
  // the bulb: swings, stutters, dies
  const sw = 2.5 * Math.sin(t * 1.7) + (t > E.stop ? 14 * Math.exp(-(t - E.stop) / .6) * Math.sin((t - E.stop) * 5.2) : 0) + (t > E.brake && t < E.stop ? 4 * Math.sin(t * 23) : 0);
  let on = t < E.bulb0 ? 1 : t < E.bulb1 ? (hash(Math.floor(t * 22)) > .55 ? 1 : 0) : 0;
  if (t < E.bulb0 && t > E.brake && hash(Math.floor(t * 18) + 3) > .86) on = .5;   // the brakes make it dip
  const bl = $('bulb'); bl.style.transform = `rotate(${sw.toFixed(2)}deg)`;
  const src = on ? 'art/el_bulb_on.png' : 'art/el_bulb_off.png'; if (!bl.src.endsWith(src)) bl.src = src;
  $('bglow').style.opacity = on;
  // the Alternate is standing there once the lights start to go
  const altOn = t >= E.bulb0;
  $('alt').style.opacity = altOn ? 1 : 0;
  // darkness
  const dk = $('edark'); let o = 0, bg = '#000';
  if (t >= E.bulb0 && t < E.reveal) {
    o = on ? 0 : 1;
    bg = `radial-gradient(circle at 540px ${(y14 + 610).toFixed(0)}px, rgba(30,0,0,.55) 0px, rgba(6,0,0,.9) 260px, rgba(0,0,0,.975) 620px)`;
  } else if (t >= E.reveal) {
    const strobe = .82 + .18 * Math.sin((t - E.reveal) * 9);
    o = 1; bg = `radial-gradient(ellipse 520px 760px at 540px ${(y14 + 780).toFixed(0)}px, rgba(60,0,0,${(.05 / strobe).toFixed(2)}) 0px, rgba(30,0,0,.38) 360px, rgba(4,0,0,.9) 900px)`;
  }
  dk.style.background = bg; dk.style.opacity = o;
  const ey = t >= E.bulb1 && t < E.reveal + .3 ? clamp((t - E.bulb1) / .5, 0, 1) * (.75 + .25 * Math.sin(t * 7)) : 0;
  $('alteyes').style.opacity = ey;
  $('bglow').style.background = t >= E.reveal
    ? `radial-gradient(ellipse 560px 700px at 540px ${(y14 + 700).toFixed(0)}px, rgba(255,40,20,${(.42 + .12 * Math.sin((t - E.reveal) * 9)).toFixed(2)}) 0px, rgba(255,30,10,.12) 420px, rgba(0,0,0,0) 900px)`
    : '';
  if (t >= E.reveal) $('bglow').style.opacity = 1;
  // shake + the reveal punch-in
  let ax = 0, ay = 0, ar = 0;
  const rum = t > .35 && t < E.brake ? 1.2 + 2.6 * v / VMAX : t >= E.brake && t < E.stop ? 9 : 0;
  ax += rum * (hash(t * 61) - .5) * 2; ay += rum * (hash(t * 79 + 3) - .5) * 2;
  const [sx, sy, sr] = shake(t); ax += sx; ay += sy; ar += sr;
  let sc = 1;
  if (t >= E.reveal) sc = 1 + .3 * easeOut((t - E.reveal) / Math.max(.5, E.story - E.reveal)) + punch(t);
  ax += 3 * Math.sin(t * .83) + 1.5 * Math.sin(t * 1.37 + 2); ay += 2 * Math.sin(t * .61 + 1);   // handheld micro-sway
  ar += tilt(t); sc *= tiltCover(ar * 1.3);
  $('elev').style.transformOrigin = `540px ${(y14 + 470).toFixed(0)}px`;
  $('elev').style.transform = `translate(${ax.toFixed(1)}px,${ay.toFixed(1)}px) rotate(${ar.toFixed(3)}deg) scale(${sc.toFixed(4)})`;
}

// ================================================================ frame
function setTime(t) {
  let sh = D.shots.find(s => t >= s.t0 && t < s.t1) || D.shots[D.shots.length - 1];
  const jump = t >= E.boom && t < E.boom + .42;   // the final burst: its smile, right in your face
  document.querySelectorAll('.scene').forEach(e => e.style.display = 'none');
  const el = sh.scene === 'elevator' && !jump;
  $('elev').style.display = el ? 'block' : 'none';
  if (jump) drawScene({ scene: 'keys', t0: E.boom, t1: E.boom + .42, cam: [1.55, 540, 900, 1.8, 540, 880] }, t);
  else if (el) drawElev(t);
  else drawScene(sh, t);
  // ---- channel plaque + hook over the drop; live HUD for the story
  $('header').style.display = t < E.story && !jump ? 'block' : 'none';
  const hk = $('hook'), hookOn = t > .25 && t < E.bulb1;
  hk.style.display = hookOn ? 'block' : 'none';
  if (hookOn) hk.style.transform = `scale(${t < .45 ? 1.5 - .5 * easeOut((t - .25) / .2) : 1 + .03 * Math.sin(t * 9)})`;
  const hudOn = t >= E.story && !jump && t < E.scare - .2;
  $('hud').style.display = hudOn ? 'block' : 'none';
  if (hudOn) {
    let h = D.hud[0]; for (const x of D.hud) if (t >= x.t) h = x;
    const ck = `${D.date} · 02:${String(h.m).padStart(2, '0')} AM`;
    const cl = $('clock'); if (cl.textContent !== ck) cl.textContent = ck;
    const fl = t - h.t; cl.style.color = fl < .35 && h !== D.hud[0] && h.m !== D.hud[D.hud.indexOf(h) - 1].m ? '#ffd21c' : '#fff';
    $('loc').textContent = h.loc; $('loc').style.display = h.loc ? 'inline-block' : 'none';
    $('hud').querySelector('.p2 i').style.opacity = .55 + .45 * Math.sin(t * 6);
    $('hud').style.transform = `scale(${1.08 - .08 * easeOut((t - E.story) / .2)})`;
  }
  // ---- title card
  const inTitle = t >= E.reveal && t < E.story && !jump;
  $('title').style.display = inTitle ? 'block' : 'none';
  if (inTitle) {
    const lt = t - E.reveal, kk = clamp(lt / .16, 0, 1);
    const n = $('title').querySelector('.n');
    n.style.transform = `scale(${1.7 - .7 * (1 - Math.pow(1 - kk, 3))})`;
    const gl = hash(Math.floor(t * 20)) > .7 ? (hash(t) - .5) * 18 : 0;   // the name glitches like a bad copy
    n.querySelector('.g2').style.textShadow = `${gl}px 0 0 #ff2a1a, ${-gl}px 0 0 #2ad8ff, 0 10px 0 #000`;
    const n2 = Math.floor(clamp((lt - .08) / .22, 0, 1) * D.ev.sub.length);
    $('tc').textContent = D.ev.sub.slice(0, n2) || ' ';
    $('tc').style.visibility = lt > .08 ? 'visible' : 'hidden';
  }
  // ---- black / flash / transitions
  let blk = 0;
  for (const c0 of E.cuts) if (c0 > E.story && !E.sweep.includes(c0)) { const dd = Math.abs(t - c0); if (dd < .13) blk = Math.max(blk, 1 - dd / .13); }
  if (t > E.story - .1 && t < E.story + .1) blk = Math.max(blk, 1 - Math.abs(t - E.story) / .1);
  if (t >= E.scare - .2 && t < E.boom) blk = Math.max(blk, clamp((t - E.scare + .2) / .06, 0, 1));    // 0.5 s pitch-black cut
  if (t > E.boom + .42) blk = 1;
  $('black').style.opacity = blk;
  const tr = $('torch'); let tw_ = -1;
  for (const c0 of E.sweep) if (t >= c0 - .04 && t < c0 + .62) tw_ = t - c0;
  if (tw_ >= 0) {
    const q = ease(clamp(tw_ / .5, 0, 1)), x = -10 + 70 * q, y = 34 + 16 * Math.sin(q * 3.1), r = 160 + 900 * Math.pow(q, 2.2);
    tr.style.background = `radial-gradient(circle at ${x}% ${y}%, rgba(220,232,255,.10) 0px, rgba(0,0,0,0) ${r}px, rgba(0,0,0,.96) ${r + 140}px)`;
    tr.style.opacity = 1 - clamp((tw_ - .45) / .17, 0, 1);
  } else tr.style.opacity = 0;
  let fl = 0, fc = '#fff2dc';
  if (t >= E.stop && t < E.stop + .1) { fl = .35 * (1 - (t - E.stop) / .1); fc = '#ffd8a0'; }
  if (t >= E.reveal && t < E.reveal + .16) { fl = .75 * (1 - (t - E.reveal) / .16); fc = '#ff9a8a'; }
  if (t >= E.boom && t < E.boom + .18) { fl = .75 * (1 - (t - E.boom) / .18); fc = '#ffffff'; }
  $('flash').style.opacity = fl; $('flash').style.background = fc;
  // ---- caption (scaled down to fit one line); over the drop it sits low, on the cage floor
  const cp = D.caps.find(c0 => t >= c0.t0 && t < c0.t1);
  const cap = $('cap');
  cap.className = t < E.story ? 'intro' : '';
  if (cp && !inTitle && !jump && t < E.scare - .2) {
    if (cap.dataset.h !== cp.html) {
      cap.innerHTML = cp.html; cap.dataset.h = cp.html; cap.style.fontSize = '96px';
      const w = cap.scrollWidth; if (w > 1000) cap.style.fontSize = Math.floor(96 * 1000 / w) + 'px';
    }
    const kk = clamp((t - cp.t0) / .09, 0, 1);
    cap.style.transform = `translateY(-50%) scale(${1.12 - .12 * easeOut(kk)})`; cap.style.opacity = .5 + .5 * easeOut(kk);
  } else { cap.innerHTML = ''; cap.dataset.h = ''; }
  // ---- film texture
  const fr = Math.floor(t * 30);
  $('grain').src = `art/grain/g${fr % 6}.png`;
  const dk2 = Math.floor(fr / 2);
  $('dust').src = `art/dust/d${Math.floor(hash(dk2) * 10)}.png`;
  $('dust').style.opacity = hash(dk2 + .5) > .25 ? .8 : 0;
  const scr = $('scratch');
  if (hash(Math.floor(fr / 3) + 3.3) > .74) { scr.style.display = 'block'; scr.style.left = (80 + hash(Math.floor(fr / 3)) * 920) + 'px'; }
  else scr.style.display = 'none';
  $('content').style.filter = `sepia(.22) saturate(.95) contrast(1.06) brightness(${(1.04 + .025 * (hash(fr * .37) - .5)).toFixed(3)})`;
}
window.setTime = setTime;
