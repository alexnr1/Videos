// ep07 engine (cold-open story): D (shots, caps, hud, ev, end) is defined by build.py.  window.setTime(t) draws one frame.
const $ = id => document.getElementById(id);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const ease = u => -(Math.cos(Math.PI * clamp(u, 0, 1)) - 1) / 2;
const hash = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const E = D.ev;

const SHAKES = [[0, 10], [E.scare, 40], [E.boom, 60]];
D.shots.forEach(s => { if (s.t0 > 0) SHAKES.push([s.t0, 7]); });
const PUNCH = [[0, .05], [E.boom, .14]];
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
function drawScene(sh, t, forceAll) {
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
    if (has('tall')) tf += ` translate(540px,1880px) scale(${1 + .005 * Math.sin(t * 1.2)},${1 + .01 * Math.sin(t * 1.2)}) translate(-540px,-1880px)`;
    if (has('walk')) tf += ` translate(${3 * Math.sin(t * Math.PI * 1.9)}px,${-9 * Math.abs(Math.sin(t * Math.PI * 1.9))}px)`;
    if (has('shake')) tf += ` translate(${4 * (hash(fr * 3.1) - .5)}px,${4 * (hash(fr * 7.7) - .5)}px)`;
    const bz = (has('buzz') && lt < .7) || (has('buzz2') && (lt % 1.3) < .55);
    if (bz) tf += ` translate(${10 * (hash(Math.floor(t * 40)) - .5)}px,${6 * (hash(Math.floor(t * 40) + .3) - .5)}px) rotate(${1.4 * (hash(Math.floor(t * 40) + .7) - .5)}deg)`;
    L.style.transform = tf;
    const LUv = forceAll ? 1 : sh.L0 !== undefined ? clamp((t - sh.L0) / (sh.L1 - sh.L0), 0, 1) : u;   // progress over the whole line
    let op = 1;
    if (L.dataset.in) { const [a, b] = L.dataset.in.split(',').map(Number); op *= ease((LUv - a) / Math.max(.01, b - a)); }
    if (L.dataset.out) { const [a, b] = L.dataset.out.split(',').map(Number); op *= 1 - ease((LUv - a) / Math.max(.01, b - a)); }
    if (has('flick')) op *= (.88 + .12 * Math.sin(t * 13) * Math.sin(t * 5.3)) * (hash(Math.floor(t * 18)) > .1 ? 1 : .45);
    if (has('strobe')) {   // the lamp sputters, nearly dies, then comes back on (when she appears)
      const x = LUv;
      op *= x < .12 ? 1 : x < .5 ? (hash(Math.floor(t * 16)) > .55 ? .9 : .05) : x < .56 ? .05 : .95 + .05 * Math.sin(t * 9);
    }
    if (has('glint')) { const p = (lt + .2) % 1.7; op *= p < .25 ? Math.sin(p / .25 * Math.PI) : 0; }
    L.style.opacity = op;
  });
}

function setTime(t) {
  let sh = D.shots.find(s => t >= s.t0 && t < s.t1) || D.shots[D.shots.length - 1];
  const jump = t >= E.boom && t < E.boom + .48;   // the final burst: her slit smile, right in the peephole
  if (jump) sh = { scene: 'peephole', t0: E.boom, t1: E.boom + .48, cam: [1.85, 560, 990, 2.15, 560, 990] };
  document.querySelectorAll('.scene').forEach(e => e.style.display = 'none');
  drawScene(sh, t, jump);
  // ---- live HUD (hidden in the final cut)
  const hudOn = !jump && t < E.scare - .2;
  $('hud').style.display = hudOn ? 'block' : 'none';
  if (hudOn) {
    let h = D.hud[0]; for (const x of D.hud) if (t >= x.t) h = x;
    const ck = `${E.date} · 11:${String(h.m).padStart(2, '0')} PM`;
    const cl = $('clock'); if (cl.textContent !== ck) cl.textContent = ck;
    const fl = t - h.t; cl.style.color = fl < .45 && h !== D.hud[0] ? '#ffd21c' : '#fff';
    $('loc').textContent = h.loc; $('loc').style.display = h.loc ? 'inline-block' : 'none';
    $('hud').querySelector('.p2 i').style.opacity = .55 + .45 * Math.sin(t * 6);
    $('hud').style.transform = `scale(${t < .15 ? 1.08 - .53 * t : 1})`;
  }
  // ---- rewind glitch into "ten minutes earlier"
  const rw = t - E.rewind + .3, rew = $('rew');
  if (rw >= 0 && rw < .5) {
    const f = Math.floor(t * 30);
    let g = ''; for (let i = 0; i < 7; i++) { const y = hash(f * 7 + i) * 100; g += `rgba(255,255,255,${(.25 + .5 * hash(f + i)).toFixed(2)}) ${y.toFixed(1)}%, transparent ${(y + 1.2 + 3 * hash(i + f * 3)).toFixed(1)}%,`; }
    rew.style.background = `linear-gradient(180deg, ${g} transparent 100%)`;
    rew.style.opacity = 1 - Math.abs(rw - .25) / .25 * .6;
    $('content').style.transform = `translateY(${(hash(f) - .5) * 80}px) skewX(${(hash(f + 1) - .5) * 10}deg)`;
  } else { rew.style.opacity = 0; $('content').style.transform = 'none'; }
  // ---- black / flash / transitions
  let blk = 0;
  for (const c0 of E.cuts) if (!E.sweep.includes(c0) && Math.abs(c0 - E.rewind) > .05) { const dd = Math.abs(t - c0); if (dd < .13) blk = Math.max(blk, 1 - dd / .13); }
  if (t < .18) blk = Math.max(blk, 1 - t / .18);                                   // first frame snaps in from black
  if (t >= E.scare - .2 && t < E.boom) blk = Math.max(blk, clamp((t - E.scare + .2) / .06, 0, 1));    // 0.5 s pitch-black cut
  if (t > E.boom + .48) blk = 1;
  $('black').style.opacity = blk;
  const tr = $('torch'); let tw_ = -1;
  for (const c0 of E.sweep) if (t >= c0 - .04 && t < c0 + .62) tw_ = t - c0;
  if (tw_ >= 0) {
    const q = ease(clamp(tw_ / .5, 0, 1)), x = -10 + 70 * q, y = 34 + 16 * Math.sin(q * 3.1), r = 160 + 900 * Math.pow(q, 2.2);
    tr.style.background = `radial-gradient(circle at ${x}% ${y}%, rgba(255,236,200,.10) 0px, rgba(0,0,0,0) ${r}px, rgba(0,0,0,.96) ${r + 140}px)`;
    tr.style.opacity = 1 - clamp((tw_ - .45) / .17, 0, 1);
  } else tr.style.opacity = 0;
  let fl = 0, fc = '#fff2dc';
  if (t >= E.boom && t < E.boom + .18) { fl = .8 * (1 - (t - E.boom) / .18); fc = '#ffffff'; }
  $('flash').style.opacity = fl; $('flash').style.background = fc;
  // ---- caption (scaled down to fit one line)
  const cp = D.caps.find(c0 => t >= c0.t0 && t < c0.t1);
  const cap = $('cap');
  if (cp && !jump && t < E.scare - .2) {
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
  $('content').style.filter = jump ? 'contrast(1.2) saturate(1.2)' : `sepia(.18) saturate(.98) contrast(1.06) brightness(${(1.04 + .025 * (hash(fr * .37) - .5)).toFixed(3)})`;
}
window.setTime = setTime;
