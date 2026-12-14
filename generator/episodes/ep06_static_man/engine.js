// ep06 engine: D (shots, caps, hud, ev, end, cells) is defined by build.py.  window.setTime(t) draws one frame.
const $ = id => document.getElementById(id);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const ease = u => -(Math.cos(Math.PI * clamp(u, 0, 1)) - 1) / 2;
const hash = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const E = D.ev, END_T = D.end, PLATE = D.plates;

// ================================================================ 3D corridor world
const CELL = 460, Z0 = -200, NC = D.cells.left.length, ZEND = Z0 - CELL * NC;
const FLOOR_Y = 400, CEIL_Y = -560, HALF = 300, BAY = 600;
const world = $('world'), PL = [];   // every plane: {el, z (centre), fog element}
function plane(w, h, tf, bg, zc, cls) {
  const d = document.createElement('div'); d.className = 'pl ' + (cls || '');
  d.style.width = w + 'px'; d.style.height = h + 'px'; d.style.transform = tf;
  if (bg) d.style.backgroundImage = `url(art/${bg}.png)`;
  const f = document.createElement('div'); f.className = 'fg'; d.appendChild(f);
  world.appendChild(d); PL.push({ el: d, z: zc, fg: f }); return d;
}
const CEILS = [];
for (let k = -1; k < NC + 2; k++) {
  const z = Z0 + 200 - CELL * k;   // tiles run from the camera start to the end wall
  plane(1200, CELL, `translate3d(-600px,${FLOOR_Y}px,${z}px) rotateX(-90deg)`, 'c_floor', z - CELL / 2);
  CEILS.push(plane(1200, CELL, `translate3d(-600px,${CEIL_Y}px,${z}px) rotateX(-90deg)`, 'c_ceil', z - CELL / 2));
}
const BB = [];
['left', 'right'].forEach((side, si) => {
  const sx = si ? 1 : -1;
  D.cells[side].forEach((cid, k) => {
    const zn = Z0 - CELL * k, zf = zn - CELL, zc = zn - CELL / 2, br = cid === D.cells.breach;
    const rot = sx < 0 ? `translate3d(${sx * HALF}px,${CEIL_Y}px,${zn}px) rotateY(90deg)` : `translate3d(${HALF}px,${CEIL_Y}px,${zf}px) rotateY(-90deg)`;
    const rotB = sx < 0 ? `translate3d(${sx * BAY}px,${CEIL_Y}px,${zn}px) rotateY(90deg)` : `translate3d(${BAY}px,${CEIL_Y}px,${zf}px) rotateY(-90deg)`;
    plane(CELL, 960, rotB, br ? 'c_back_static' : 'c_back', zc);
    if (!br) {   // the vault creature: a camera-facing billboard inside the bay
      const im = document.createElement('img'); im.className = 'bb'; im.src = `art/cell_${cid}.png`;
      const bw = 288, bh = 576, bx = sx * 450 - bw / 2, by = FLOOR_Y + 12 - bh;
      im.style.width = bw + 'px'; im.style.height = bh + 'px';
      im.dataset.tf = `translate3d(${bx}px,${by}px,${zc}px)`; im.style.transform = im.dataset.tf;
      world.appendChild(im); BB.push({ el: im, z: zc, ph: hash(k * 7 + si) * 6, bh });
    }
    plane(CELL, 960, rot, br ? 'c_front_open' : 'c_front', zc);
    const p = document.createElement('div'); p.className = 'plate' + (br ? ' br' : '');
    p.textContent = br ? '█▓█ ▓██▓▓█ ▓█▓' : (PLATE[cid] || cid.toUpperCase());   // the empty cell's plate is burned out: guess
    p.style.transform = `translate3d(${sx * 172 - 125}px,${CEIL_Y + 66}px,${zc + 40}px)`;
    const f = document.createElement('div'); f.className = 'fg'; p.appendChild(f);
    world.appendChild(p); PL.push({ el: p, z: zc + 40, fg: f, plate: br });
  });
});
plane(1200, 960, `translate3d(-600px,${CEIL_Y}px,${ZEND}px)`, 'c_end', ZEND);
// static tendrils on the floor, spreading from the breached cell's open door toward you
const TZ = -2080, brk = D.cells.right.indexOf(D.cells.breach), DOORW = TZ - (Z0 - CELL * brk - CELL / 2);
const tw = document.createElement('div'); tw.className = 'pl'; tw.style.width = '900px'; tw.style.height = '1100px';
tw.style.transform = `translate3d(-300px,${FLOOR_Y - 2}px,${TZ}px) rotateX(-90deg)`;
let tsvg = '<svg width="900" height="1100" viewBox="0 0 900 1100" style="overflow:visible"><g id="tdr">';
const TP = [];
(function () {   // tendril centrelines in floor-local coords: u = x+300, w = TZ - z (door at u=600, w=DOORW)
  let sd = 0.5;
  const rnd = () => { sd = (sd * 9301 + 49297) % 233280; return sd / 233280; };
  for (let k = 0; k < 18; k++) {
    let u = 590, w = DOORW + 60 * (rnd() - .5), a = Math.PI * (1.0 + 0.5 * rnd());   // out of the door: across and toward you
    let d = `M${u.toFixed(0)},${w.toFixed(0)}`, len = 0;
    for (let j = 0; j < 12; j++) {
      a += (rnd() - .5) * .6; a = clamp(a, Math.PI * .95, Math.PI * 1.55);
      const st = 40 + 30 * rnd();
      const du = Math.cos(a) * st, dw = Math.sin(a) * st * 1.4;
      u += du; w += dw; if (w < 20) break;
      d += ` L${u.toFixed(0)},${w.toFixed(0)}`; len += Math.hypot(du, dw);
    }
    TP.push({ d, len, w: 30 + 36 * rnd(), delay: rnd() * .6 });
  }
})();
TP.forEach((p, i) => {
  tsvg += `<path id="tp${i}" d="${p.d}" fill="none" stroke="#050405" stroke-width="${p.w.toFixed(0)}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="${p.len} ${p.len}" stroke-dashoffset="${p.len}"/>`;
  tsvg += `<path id="tq${i}" d="${p.d}" fill="none" stroke="#e4e4e4" stroke-width="5" stroke-dasharray="8 16" opacity="0"/>`;
});
tw.innerHTML = tsvg + '</g></svg>'; world.appendChild(tw);

// ---- camera path
const WALK_END = E.blackout - .15, Z1 = -2050, Z2 = -2210;
const TICKS = []; { let t = 5.45, dt = .17; while (t < WALK_END) { TICKS.push(t); t += dt; dt = Math.max(.07, dt * .9); } }
const walkZ = t => Z1 * (1 - Math.pow(1 - clamp(t / WALK_END, 0, 1), 1.7));
function camZ(t) {
  if (t >= WALK_END) return Z1 + (Z2 - Z1) * ease((t - WALK_END) / 3.2);
  if (t < TICKS[0]) return walkZ(t);
  let k = 0; while (k + 1 < TICKS.length && TICKS[k + 1] <= t) k++;   // ratchet: the walk advances in clicks
  const a = TICKS[k], b = TICKS[k + 1] || WALK_END;
  return walkZ(a) + (walkZ(b) - walkZ(a)) * ease((t - a) / .06);
}
function camera(t) {
  const sp = clamp(1 - t / WALK_END, 0, 1) * (t < WALK_END ? 1 : 0) + .15;
  const ph = Math.PI * t / .46;
  let yaw = 1.6 * Math.sin(t * .8), pitch = 0;
  if (t > WALK_END) { const q = ease((t - WALK_END) / 1.2); yaw = yaw * (1 - q) + 15 * q; }
  if (t > E.tendril - .5) pitch = -9 * ease((t - E.tendril + .5) / 1.3);
  let tick = 0; for (const a of TICKS) { const d = t - a; if (d >= 0 && d < .12) tick += 5 * Math.exp(-d / .04); }
  return { z: camZ(t), y: -11 * sp * Math.abs(Math.sin(ph)) + tick, x: 6 * sp * Math.sin(ph / 2), yaw, pitch, roll: .5 * sp * Math.sin(ph / 2) };
}
function drawWorld(t) {
  const c = camera(t);
  world.style.transform = `translateZ(700px) rotateX(${c.pitch}deg) rotateY(${c.yaw}deg) rotateZ(${c.roll}deg) translate3d(${-c.x}px,${-c.y}px,${-c.z}px)`;
  for (const p of PL) {
    const d = c.z - p.z;
    p.el.style.display = d < -400 ? 'none' : 'block';
    p.fg.style.opacity = clamp((d - 700) / 3000, 0, .8).toFixed(3);
  }
  for (const b of BB) {   // creatures breathe; far ones sink into the dark
    const d = c.z - b.z;
    b.el.style.display = d < 60 ? 'none' : 'block';
    const br = 1.08 - clamp((d - 700) / 3000, 0, .8);
    b.el.style.filter = `brightness(${br.toFixed(3)})`;
    const s = 1 + .018 * Math.sin(t * 2.2 + b.ph);
    b.el.style.transform = b.el.dataset.tf + ` translateY(${b.bh * (1 - s)}px) scaleY(${s})`;
  }
  const lit = t < E.blackout - .25 || (t < E.blackout && hash(Math.floor(t * 24)) > .5);
  if (CEILS[0].dataset.lit !== String(lit)) CEILS.forEach(e => { e.style.backgroundImage = `url(art/${lit ? 'c_ceil' : 'c_ceil_off'}.png)`; e.dataset.lit = String(lit); });
  // tendrils grow from the door
  const g = clamp((t - E.tendril + .7) / 2.2, 0, 1);
  TP.forEach((p, i) => {
    const q = clamp((g - p.delay * .3) / (1 - p.delay * .3), 0, 1);
    $('tp' + i).setAttribute('stroke-dashoffset', (p.len * (1 - Math.pow(q, .8))).toFixed(1));
    $('tp' + i).setAttribute('opacity', q > 0 ? 1 : 0);
    $('tq' + i).setAttribute('opacity', q > 0 ? (hash(Math.floor(t * 30) + i) > .4 ? .7 : .15) : 0);
    $('tq' + i).setAttribute('stroke-dashoffset', (hash(Math.floor(t * 30) * 3 + i) * 28).toFixed(0));
  });
  return c;
}

// ---- gloved flashlight hand
const HS = .78, PIV = [700 * HS, 330 * HS], LENS = [(104 - 700) * HS, (240 - 330) * HS], PV = [1010, 1730];
function target(t) {   // where the beam lands (screen px)
  const lit = [540 + 300 * Math.sin(t * 2.3) + 60 * Math.sin(t * 5.3 + 1), 930 + 60 * Math.sin(t * 1.7)];
  if (t < E.blackout) return lit;
  const a = ease((t - E.blackout) / .9), b = ease((t - E.tendril + .4) / 1.4);
  const l0 = target(E.blackout - .001), cell = [790, 900], flo = [560, 1150];
  let x = l0[0] + (cell[0] - l0[0]) * a, y = l0[1] + (cell[1] - l0[1]) * a;   // swing to the empty cell
  x += (flo[0] - cell[0]) * b; y += (flo[1] - cell[1]) * b;                    // then down onto the creeping static
  return [x + 8 * Math.sin(t * 9) * Math.sin(t * 3.1), y + 6 * Math.sin(t * 7.3)];   // your hand is shaking
}
const BASE = Math.atan2(LENS[1], LENS[0]);
function drawHand(t, c) {
  const bob = t < E.blackout ? 10 * Math.abs(Math.sin(Math.PI * t / .46)) * clamp(1 - t / WALK_END, .2, 1) : 0;
  const px = PV[0], py = PV[1] + bob, tg = target(t);
  const r = Math.atan2(tg[1] - py, tg[0] - px) - BASE, a = r * 180 / Math.PI;
  const h = $('hand');
  h.style.transform = `translate(${px}px,${py}px) rotate(${a}deg) translate(${-PIV[0]}px,${-PIV[1]}px)`;
  const lx = px + LENS[0] * Math.cos(r) - LENS[1] * Math.sin(r), ly = py + LENS[0] * Math.sin(r) + LENS[1] * Math.cos(r);
  const n = Math.hypot(LENS[0], LENS[1]), dx = (LENS[0] * Math.cos(r) - LENS[1] * Math.sin(r)) / n, dy = (LENS[0] * Math.sin(r) + LENS[1] * Math.cos(r)) / n;
  const BL = 1150, sp = .27, ex = lx + dx * BL, ey = ly + dy * BL;
  const nx = -dy, ny = dx, w0 = 30, w1 = BL * sp;
  $('cone').setAttribute('points', `${lx + nx * w0},${ly + ny * w0} ${ex + nx * w1},${ey + ny * w1} ${ex - nx * w1},${ey - ny * w1} ${lx - nx * w0},${ly - ny * w0}`);
  const gr = $('bg1'); gr.setAttribute('x1', lx); gr.setAttribute('y1', ly); gr.setAttribute('x2', ex); gr.setAttribute('y2', ey);
  const sx = tg[0], sy = tg[1];
  const se = $('spotE'); se.setAttribute('cx', sx); se.setAttribute('cy', sy);
  return [sx, sy];
}

// ================================================================ 2D scenes
const SHAKES = [[E.reveal, 34], [E.blackout, 16], [E.tendril, 10], [E.story, 12], [E.scare, 40], [E.boom, 56]];
D.shots.forEach(s => { if (s.t0 > E.story) SHAKES.push([s.t0, 7]); });
const PUNCH = [[E.reveal, .08], [E.scare, .07], [E.boom, .12]];
function punch(t) { let p = 0; for (const [t0, a] of PUNCH) { const d = t - t0; if (d >= 0 && d < .7) p += a * Math.exp(-d / .13); } return p; }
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
  const sway = [5 * Math.sin(t * 1.1) + 3 * Math.sin(t * 2.3), 4 * Math.sin(t * .9 + 1), .25 * Math.sin(t * .7)];
  const c = sh.cam, k = ease(u);
  const s = Math.max(1.0, c[0] + (c[3] - c[0]) * k) * (1 + punch(t));
  const fx = c[1] + (c[4] - c[1]) * k, fy = c[2] + (c[5] - c[2]) * k;
  const fr = Math.floor(t * 12);
  el.querySelectorAll('.L').forEach(L => {
    const d = +L.dataset.depth || 1, ls = 1 + (s - 1) * d;
    let lfx = 540 + (fx - 540) * d, lfy = 960 + (fy - 960) * d;
    lfx = clamp(lfx, 540 / ls + 14, 1080 - 540 / ls - 14); lfy = clamp(lfy, 960 / ls + 14, 1920 - 960 / ls - 14);
    let tf = `translate(${540 - lfx * ls + sx + sway[0] * d}px,${960 - lfy * ls + sy + sway[1] * d}px) rotate(${sway[2] + sr}deg) scale(${ls})`;
    const has = c => L.classList.contains(c);
    if (has('brth')) tf += ` translate(540px,1920px) scale(${1 + .008 * Math.sin(t * 1.6)},${1 + .014 * Math.sin(t * 1.6)}) translate(-540px,-1920px)`;
    if (has('tall')) tf += ` translate(540px,1880px) scale(${1 + .006 * Math.sin(t * 1.2)},${1 + .012 * Math.sin(t * 1.2)}) translate(-540px,-1880px)`;
    if (has('sway')) tf += ` translate(540px,960px) rotate(${1.2 * Math.sin(t * 1.3)}deg) scale(${1 + .02 * Math.sin(t * 2.1)}) translate(-540px,-960px)`;
    if (has('shake')) tf += ` translate(${4 * (hash(fr * 3.1) - .5)}px,${4 * (hash(fr * 7.7) - .5)}px)`;
    if (has('slideL')) tf += ` translate(${-430 * ease(clamp(u / .8, 0, 1))}px,0px)`;
    if (has('slideR')) tf += ` translate(${430 * ease(clamp(u / .8, 0, 1))}px,0px)`;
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
    if (has('emerg')) { const x = LUv; op *= x < .35 ? (hash(Math.floor(t * 14)) > .5 ? 1 : .15) : .9 + .1 * Math.sin(t * 6); }
    L.style.opacity = op;
    });
}

// ================================================================ frame
function setTime(t) {
  let sh = D.shots.find(s => t >= s.t0 && t < s.t1) || D.shots[D.shots.length - 1];
  const jump = t >= E.boom && t < E.boom + .42;   // the final burst: his static face, right in yours
  if (jump) sh = { scene: 'reveal', t0: E.boom, t1: E.boom + .42, cam: [1.75, 540, 640, 2.05, 540, 620] };
  document.querySelectorAll('.scene').forEach(e => e.style.display = 'none');
  const corr = sh.scene === 'corridor';
  $('c3d').style.display = corr ? 'block' : 'none'; $('vpfog').style.display = corr ? 'block' : 'none';
  $('hand').style.display = corr ? 'block' : 'none'; $('beam').style.display = corr ? 'block' : 'none';
  let spot = null;
  if (corr) { const c = drawWorld(t); spot = drawHand(t, c); }
  else drawScene(sh, t);
  // ---- lights out: pitch black except the flashlight
  const dk = $('dark');
  if (corr) {
    let o = t >= E.blackout ? 1 : 0;
    if (t > E.blackout - .32 && t < E.blackout) o = hash(Math.floor(t * 26)) > .5 ? .85 : 0;   // the lights stutter first
    const [sx_, sy_] = spot;
    dk.style.background = `radial-gradient(circle at ${sx_}px ${sy_}px, rgba(0,0,0,0) 0px, rgba(0,0,0,.2) 220px, rgba(1,1,1,.985) 520px)`;
    dk.style.opacity = o;
    $('beam').style.opacity = t < E.blackout ? .75 : 1;
  } else dk.style.opacity = 0;
  // ---- channel plaque over the corridor + reveal; live HUD for the story
  $('header').style.display = t < E.story ? 'block' : 'none';
  const hudOn = t >= E.story && !jump && t < E.scare - .2;
  $('hud').style.display = hudOn ? 'block' : 'none';
  if (hudOn) {
    let h = D.hud[0]; for (const x of D.hud) if (t >= x.t) h = x;
    const ck = `DEC 14 · 11:${String(h.m).padStart(2, '0')} PM`;
    const cl = $('clock'); if (cl.textContent !== ck) cl.textContent = ck;
    const fl = t - h.t; cl.style.color = fl < .35 && h !== D.hud[0] ? '#ffd21c' : '#fff';
    $('loc').textContent = h.loc; $('loc').style.display = h.loc ? 'inline-block' : 'none';
    $('hud').querySelector('.p2 i').style.opacity = .55 + .45 * Math.sin(t * 6);
    $('hud').style.transform = `scale(${t - E.story < .15 ? 1.08 - .53 * (t - E.story) : 1})`;
  }
  // ---- title card
  const inTitle = sh.scene === 'reveal' && !jump;
  $('title').style.display = inTitle ? 'block' : 'none';
  if (inTitle) {
    const lt = t - sh.t0, kk = clamp(lt / .16, 0, 1);
    const n = $('title').querySelector('.n');
    n.style.transform = `scale(${1.7 - .7 * (1 - Math.pow(1 - kk, 3))})`;
    const gl = hash(Math.floor(t * 20)) > .7 ? (hash(t) - .5) * 18 : 0;   // the word STATIC glitches
    n.querySelector('.g2').style.textShadow = `${gl}px 0 0 #ff2a1a, ${-gl}px 0 0 #2ad8ff, 0 10px 0 #000`;
    const n2 = Math.floor(clamp((lt - .18) / .4, 0, 1) * D.ev.sub.length);
    $('tc').textContent = D.ev.sub.slice(0, n2) || ' ';
    $('tc').style.visibility = lt > .18 ? 'visible' : 'hidden';
  }
  // ---- black / flash / transitions
  let blk = 0;
  for (const c0 of E.cuts) if (c0 > E.story && !E.sweep.includes(c0)) { const dd = Math.abs(t - c0); if (dd < .13) blk = Math.max(blk, 1 - dd / .13); }
  if (jump) $('content').style.filter = 'none';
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
  if (t >= E.reveal && t < E.reveal + .14) { fl = .7 * (1 - (t - E.reveal) / .14); fc = '#e8f0ff'; }
  if (t >= E.boom && t < E.boom + .18) { fl = .75 * (1 - (t - E.boom) / .18); fc = '#ffffff'; }
  $('flash').style.opacity = fl; $('flash').style.background = fc;
  // ---- caption (scaled down to fit one line)
  const cp = D.caps.find(c0 => t >= c0.t0 && t < c0.t1);
  const cap = $('cap');
  if (cp && !inTitle && !jump && t < E.scare - .2) {
    if (cap.dataset.h !== cp.html) {
      cap.innerHTML = cp.html; cap.dataset.h = cp.html; cap.style.fontSize = '96px';
      const w = cap.scrollWidth; if (w > 1000) cap.style.fontSize = Math.floor(96 * 1000 / w) + 'px';
    }
    const kk = clamp((t - cp.t0) / .09, 0, 1);
    cap.style.transform = `translateY(-50%) scale(${1.12 - .12 * kk})`; cap.style.opacity = .5 + .5 * kk;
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
