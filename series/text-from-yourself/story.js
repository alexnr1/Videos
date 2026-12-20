// ---------------------------------------------------------------- The Text From Yourself: helpers
function setBG(n) { $('bg_' + n).removeAttribute('display'); }
function stampT(tm, place, lt, d = 3) { $('stT').textContent = tm; $('stP').textContent = place; op('stamp', clamp(lt / 0.15) * clamp((d - lt) / 0.2)); T('stamp', 0, 1, 1, -40 * (1 - eo(lt / 0.25)), 0); }
function tagS(text, lt, col, size = 66) { if (lt < 0) return; $('tagT').setAttribute('font-size', size); tag(text, lt, col); }
function rule(n, text, lt, col, size, tt = 1.3) { chip('RULE ' + n, lt, '#d01a1a'); if (lt > tt) tagS(text, lt - tt, col, size); }
function rain(v, t, sp = 1500) { op('rain', v); const y = (t * sp) % 1920; $('rain0').setAttribute('y', y.toFixed(0)); $('rain1').setAttribute('y', (y - 1920).toFixed(0)); }
function header(text, lt, d, size = 92) { $('hdrT').textContent = text; $('hdrT').setAttribute('font-size', size); const k = back(lt / 0.25); op('hdr', clamp(lt / 0.06) * clamp((d - lt) / 0.15)); T('hdr', 0, k, k); }
function ono(text, x, y, lt, size = 150, col = '#fff', d = 0.55, id = 'ono') {
  if (lt < 0 || lt > d) return; $(id + 'T').textContent = text; $(id + 'T').setAttribute('font-size', size); $(id + 'T').setAttribute('fill', col);
  const k = back(lt / 0.15); op(id, clamp((d - lt) / 0.15)); $(id).setAttribute('transform', `translate(${x} ${y}) rotate(${-6 + 3 * S(lt * 9)}) scale(${0.5 + 0.5 * k})`);
}
function big(head, val, sub, lt, d, col = '#ff3a3a') {
  $('bigH').textContent = head; $('bigT').textContent = val; $('bigS').textContent = sub; $('bigT').setAttribute('fill', col);
  const k = back(lt / 0.3); op('big', clamp(lt / 0.06) * clamp((d - lt) / 0.15)); T('big', 0, k, k);
}
function mark(id, x, y, lt) { if (lt < 0) return; const e = $(id); e.setAttribute('display', 'inline'); const k = back(lt / 0.25); e.setAttribute('transform', `translate(${x} ${y}) scale(${k}) rotate(${(1 - k) * -30})`); }
function choice(n, lt, t, d, tPick, pick) {   // two stacked image cards with an OR timer; tick/cross at tPick
  op('card' + n, clamp(lt / 0.1) * clamp((d - lt) / 0.12)); CAPY = 1760;
  T('c' + n + '0', 0, 1, 1, -1100 * (1 - eo(lt / 0.3)), 0); T('c' + n + '1', 0, 1, 1, 1100 * (1 - eo((lt - 0.12) / 0.3)), 0);
  $('orRing').setAttribute('stroke-dashoffset', (465 * clamp((t - (tPick - (tPick - (t - lt)))) / (tPick - (t - lt)))).toFixed(1));
  if (t >= tPick) { const lp = t - tPick, other = 1 - pick; op('c' + n + other + 'D', 0.6 * clamp(lp / 0.2));
    mark('mkY', 540, [600, 1260][pick], lp); mark('mkN', 540, [600, 1260][other], lp - 0.1);
    const p = pulse(t, tPick + 0.05, 0.03, 0.3); T('c' + n + pick, 0, 1 + 0.05 * p, 1 + 0.05 * p); }
}
// kid: lying (rot -90), sitting up (hips on the mattress), standing; kw() maps kid-local to world
let KDP = [0, 0, 1, false, 0];
function kidAt(x, hy, s, o = {}, t = 0, rot = 0, flip = false) { KDP = [x, hy, s, flip, rot]; put('KD', x, hy, s, flip, 1, rot); kd(t, o); }
function kidStand(x, fy, s, o = {}, t = 0) { kidAt(x, fy - 230 * s, s, o, t); }
function kw(lx, ly) { const [x, hy, s, flip, rot] = KDP, r = rot * PI / 180, X = lx * s * (flip ? -1 : 1), Y = ly * s; return [x + X * Math.cos(r) - Y * Math.sin(r), hy + X * Math.sin(r) + Y * Math.cos(r)]; }
function kphone(lt, glow = 1, lx = 8, ly = -60) {   // phone in both hands, screen toward the face; face lit blue
  const [x, y] = kw(lx, ly), s = KDP[2]; item('IT_kph', x, y, s * 0.9, KDP[4] + 8, 1); const [fx, fy] = kw(0, -300); item('IT_fglow', fx, fy, s, 0, 0.32 * glow * (0.85 + 0.15 * S(lt * 7)));
}
const HOLD = { L: [-14, -70, 1], R: [30, -64, -1] };
// him
function hm(x, fy, s, o = {}, t = 0, opac = 1) {
  stand('HM', x, fy, s, false, opac); pose('HM', t, { brf: 0.28, bob: 5, ...o });
  op('HM_mS', o.smile || 0); op('HM_mN', 1 - (o.smile || 0)); T('HM_pup', 0, 1, 1, ...(o.look || [0, 0]));
  op('HM_padG', 0.75 + 0.25 * noise1(t, 5)); op('HM_glow', 0.18 + 0.12 * noise1(t * 0.7, 6) + (o.glow || 0));
  if (o.typing) { T('HM_armL', S(t * 30) * 2); T('HM_armR', S(t * 27 + 1) * 2); }
}
// ---------------------------------------------------------------- phone and iPad UI
const ME = [
  { t: 6.69, s: 'in', x: "Don't turn on the light.", g: 1 },
  { t: 13.85, s: 'in', x: "He's in your wardrobe.", g: 1 }, { t: 15.35, s: 'in', x: "He doesn't know you're awake.", g: 1 },
  { t: 23.45, s: 'out', x: 'who is this?' },
  { t: 24.24, s: 'in', x: 'You. From tomorrow.', g: 1 }, { t: 26.2, s: 'in', x: 'Stop typing. He can read this.', g: 1, hi: 26.3 },
  { t: 34.73, s: 'in', x: "Breathe slow. Like you're still asleep.", g: 1 },
  { t: 45.16, s: 'in', x: 'Get to the bathroom. 11 steps.', g: 1 }, { t: 47.55, s: 'in', x: "Go now. While he's reading this.", g: 1 },
  { t: 53.46, s: 'in', x: 'Skip the sixth board.', g: 1 },
  { t: 75.1, s: 'typ', u: 75.95, g: 2 },
  { t: 75.95, s: 'in', x: "Don't listen to the other one. I'm the real you.", g: 2 }, { t: 78.5, s: 'in', x: 'That lock is broken. Front door. RUN.', g: 2, hi: 78.6 },
  { t: 81.1, s: 'typ', u: 81.72, g: 1 }, { t: 81.72, s: 'in', x: 'Stay. Wait for my word.', g: 1 },
  { t: 88.38, s: 'in', x: 'When he types... listen.', g: 1 },
  { t: 89.9, s: 'typ', u: 90.7, g: 2 }, { t: 90.7, s: 'in', x: 'Run. Now.', g: 2 },
  { t: 96.0, s: 'typ', u: 98.3, g: 2 },
  { t: 106.3, s: 'typ', u: 106.9, g: 1 }, { t: 106.9, s: 'in', x: 'Now. Window. Kitchen roof.', g: 1 },
  { t: 108.0, s: 'typ', u: 108.62, g: 2 }, { t: 108.62, s: 'in', x: "Stay. Don't move.", g: 2 },
  { t: 136.16, s: 'in', x: 'Found you.', g: 2, hi: 136.2 },
  { t: 154.9, s: 'typ', u: 155.5, g: 1 }, { t: 155.5, s: 'in', x: "Good. Now it's your turn.", g: 1 },
];
const MUM = [{ t: 65.95, s: 'out', x: "Someone's in the house." }, { t: 67.17, s: 'in', x: 'Calling the police now.' }, { t: 68.86, s: 'in', x: '9 minutes.' }, { t: 69.86, s: 'in', x: "Don't you open that door.", hi: 69.9 }];
const NEW = [{ t: 166.66, s: 'out', x: "Don't turn on the light." }, { t: 167.5, s: 'note', x: 'Delivered' }, { t: 169.0, s: 'note', x: 'Delivered · Yesterday 3:07 AM', hi: 169.0 }];
const TAGON = 75.9, REVEAL = 131.7;
function wrapT(s, n) { const L = []; let c = ''; for (const w of s.split(' ')) { if ((c + ' ' + w).trim().length > n && c) { L.push(c.trim()); c = w; } else c = (c + ' ' + w).trim(); } if (c) L.push(c); return L; }
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
function chatB(gid, msgs, t, B, mine = false) {
  let h = '', y = B.yb; const fs = B.fs, lh = fs * 1.28, tagOn = t >= TAGON;
  const vis = msgs.filter(m => t >= m.t && (m.s !== 'typ' || t < m.u) && !(m.s === 'note' && msgs.some(n => n.s === 'note' && n.t > m.t && t >= n.t)));
  for (let i = vis.length - 1; i >= 0 && y > B.yt; i--) {
    const m = vis[i], age = t - m.t, k = back(age / 0.22), sc = 0.55 + 0.45 * k, ind = (m.g && tagOn) ? 64 : 0;
    let side = m.s; if (mine && m.g === 2) side = 'out'; if (mine && m.s === 'out') side = 'in';
    if (m.s === 'note') { y -= fs * 0.9; const hi = m.hi && t >= m.hi; h += `<text x="${B.x1}" y="${y + fs * 0.6}" text-anchor="end" font-family="${FONTJ}" font-size="${fs * 0.72}" fill="${hi ? '#ff5a5a' : '#8a90a8'}" font-weight="${hi ? 700 : 400}">${esc(m.x)}</text>`; y -= 10; continue; }
    if (m.s === 'typ') {
      const w = 150, hh = 78; y -= hh; const bx = B.x0 + ind;
      h += `<g opacity="${clamp(age / 0.1)}"><rect x="${bx}" y="${y}" width="${w}" height="${hh}" rx="39" fill="#2c303c"/>` +
        [0, 1, 2].map(j => `<circle cx="${bx + 42 + j * 33}" cy="${y + hh / 2 - 6 * Math.max(0, S(t * 9 - j * 0.9))}" r="10" fill="#c8ccd8" opacity="${0.5 + 0.5 * Math.max(0, S(t * 9 - j * 0.9))}"/>`).join('') + '</g>';
      if (ind) h += badge(B.x0 + 26, y + hh - 28, m.g, t, mine);
      y -= 18; continue;
    }
    const L = wrapT(m.x, B.n), tw = Math.min(B.x1 - B.x0 - ind, Math.max(...L.map(l => l.length)) * fs * 0.54 + 52), hh = L.length * lh + 36; if (y - hh < B.yt) break; y -= hh;
    const out = side === 'out', bx = out ? B.x1 - tw : B.x0 + ind, ax = out ? bx + tw : bx;
    const hi = m.hi && t >= m.hi ? clamp((t - m.hi) / 0.1) : 0;
    let fill = out ? '#2a7aff' : '#2c303c'; if (mine && m.g === 2 && t >= REVEAL) fill = '#c81a1a';
    h += `<g transform="translate(${ax} ${y + hh}) scale(${sc.toFixed(3)}) translate(${-ax} ${-(y + hh)})" opacity="${clamp(age / 0.08)}">` +
      `<rect x="${bx}" y="${y}" width="${tw}" height="${hh}" rx="34" fill="${fill}"/>` +
      (hi ? `<rect x="${bx - 8}" y="${y - 8}" width="${tw + 16}" height="${hh + 16}" rx="40" fill="none" stroke="#ff2a2a" stroke-width="7" opacity="${hi * (0.7 + 0.3 * S(t * 12))}"/>` : '') +
      L.map((l, j) => `<text x="${bx + 26}" y="${y + 18 + lh * (j + 0.78)}" font-family="${FONTJ}" font-size="${fs}" fill="#fff">${esc(l)}</text>`).join('') + '</g>';
    if (ind && !out) h += badge(B.x0 + 26, y + hh - 28, m.g, t, mine);
    if (ind && out) h += badge(B.x1 + 34, y + hh - 28, m.g, t, mine);
    y -= 18;
  }
  $(gid).innerHTML = h;
}
const FONTJ = "Inter, 'DejaVu Sans', sans-serif";
function badge(x, y, g, t, mine) {
  const red = g === 2 && t >= REVEAL, col = g === 1 ? '#ffd84a' : red ? '#ff2a2a' : '#3ad0ff', k = back((t - TAGON) / 0.3);
  return `<g transform="translate(${x} ${y}) scale(${k.toFixed(3)})"><circle r="26" fill="${col}" stroke="#000" stroke-width="4"/><text y="13" text-anchor="middle" font-family="Anton" font-size="38" fill="#000">${g}</text></g>`;
}
function typed(id, t, a, b, text, ph = 'Text message') {   // compose field typing text between a and b (cleared after send)
  const e = $(id); if (!text || t < a) { e.textContent = ph; e.setAttribute('fill', '#8a90a8'); return; }
  const n = Math.round(text.length * clamp((t - a) / (b - a))); e.textContent = text.slice(0, n) + ((t * 2.2) % 1 < 0.6 ? '|' : ''); e.setAttribute('fill', '#fff');
}
function clockAt(t) { return t >= 171 ? '3:07' : t >= 157.9 ? '3:06' : t < 40 ? '3:07' : t < 60 ? '3:08' : t < 72 ? '3:10' : t < 100 ? '3:13' : t < 120 ? '3:16' : '3:19'; }
function phoneUI(lt, t, o = {}) {
  const mt = t > 83.9 && t < 137.9, k = o.pop === false ? 1 : eo(lt / 0.28);
  let sc = (o.sc || 1) * (mt ? 0.9 : 1), dy = (o.dy || 0) + (mt ? 110 : 0) + 90 * (1 - k);
  op('ph', o.pop === false ? 1 : clamp(lt / 0.12)); T('ph', o.rot || 0, sc, sc, o.dx || 0, dy);
  op('phLock', o.lock ? 1 : 0); op('phThread', o.lock ? 0 : 1); CAPY = mt ? 1620 : 1580;
  const b = batAt(t); $('phBatT').textContent = b + '%'; $('phBatF').setAttribute('width', Math.max(3, b * 2.2)); $('phTime').textContent = clockAt(t); $('phClock').textContent = clockAt(t);
  if (o.lock) { const hk = o.hiOn ? 0.6 + 0.4 * S(t * 10) : 0; op('phHi', hk); const nk = back((t - (o.noteAt ?? -9)) / 0.3); T('phNote', 0, nk, nk); op('phNote', clamp((t - (o.noteAt ?? -9)) / 0.08)); return; }
  const th = o.th || 'me';
  $('phName').textContent = th === 'mum' ? 'Mum' : th === 'new' ? 'New Message' : 'Me'; $('phAv').textContent = th === 'mum' ? 'M' : th === 'new' ? '+' : 'ME';
  $('phSub').textContent = th === 'mum' ? 'mobile' : th === 'new' ? 'To: Me (your own number)' : 'your own number';
  $('phSub').setAttribute('fill', o.subHi ? '#ff5a5a' : '#8a90a8');
  chatB('phMsgs', th === 'mum' ? MUM : th === 'new' ? NEW : ME, t, { x0: 224, x1: 856, yb: 1196, yt: 600, fs: 46, n: 19 });
  if (o.inp) typed('phIn', t, o.inp[0], o.inp[1], t < o.inp[2] ? o.inp[3] : ''); else typed('phIn', t, 0, 0, '');
  op('phDim', o.dim || 0);
}
function padUI(lt, t, o = {}) {
  const k = eo(lt / 0.3), sc = 0.9 + 0.1 * k; op('pad', clamp(lt / 0.12)); T('pad', 0, sc, sc, 0, (o.dy || 0) + 60 * (1 - k));
  chatB('padMsgs', ME.filter(m => m.t < 136), t + (o.tOff || 0), { x0: 130, x1: 950, yb: 1016, yt: 600, fs: 36, n: 30 }, true);
  if (o.inp) typed('padIn', t, o.inp[0], o.inp[1], o.inp[3]); CAPY = 1560;
}
// ---------------------------------------------------------------- HUD: battery, police, the "which one" meter
const BAT = [[0, 9], [72, 8], [90, 7], [98, 6], [101, 5], [103.8, 4], [120, 3], [140, 2], [151.3, 1]];
function batAt(t) { let v = 9; for (const [a, b] of BAT) if (t >= a) v = b; return v; }
const MET = [[83.9, 0], [86.0, 0.15], [90.75, -0.25], [92.3, 0.3], [96.1, 0.5], [101.7, 0.65], [108.6, 0.75], [131.7, 1]];
let HUDOFF = false;
function hudState(t) {
  const on = !HUDOFF;
  const bOn = on && t > 44.6 && t < 157.9; op('hB', bOn ? clamp((t - 44.6) / 0.3) : 0);
  if (bOn) { const b = batAt(t); $('hBT').textContent = b + '%'; $('hBF').setAttribute('width', Math.max(4, b * 7)); let p = 0; for (const [a] of BAT) p = Math.max(p, pulse(t, a, 0.03, 0.3)); T('hB', 0, 1 + 0.2 * p, 1 + 0.2 * p); }
  const pOn = on && t > 68.86 && t < 143.9; op('hP', pOn ? clamp((t - 68.86) / 0.3) * clamp((143.9 - t) / 0.3) : 0);
  if (pOn) {
    let sec = t < 105.6 ? lerp(540, 180, (t - 68.86) / (105.6 - 68.86)) : lerp(180, 0, (t - 105.6) / (137.9 - 105.6)); sec = Math.max(0, Math.ceil(sec));
    $('hPT').textContent = t >= 137.9 ? 'HERE' : Math.floor(sec / 60) + ':' + String(sec % 60).padStart(2, '0'); $('hPT').setAttribute('fill', t >= 137.9 ? '#4a8aff' : sec < 200 ? '#ff5a5a' : '#fff');
    $('hPL').setAttribute('fill', (t * 3) % 1 < 0.5 ? '#4a8aff' : '#ff3a3a'); const p = pulse(t, 68.86, 0.03, 0.35) + pulse(t, 105.6, 0.03, 0.35) + pulse(t, 137.9, 0.03, 0.35); T('hP', 0, 1 + 0.25 * p, 1 + 0.25 * p);
  }
  const mOn = on && t > 83.9 && t < 137.9; op('mt', mOn ? clamp((t - 83.9) / 0.3) * clamp((137.9 - t) / 0.3) : 0);
  if (mOn) {
    let v = MET[0][1], p = v, kt = MET[0][0]; for (const [a, b] of MET) if (t >= a) { p = v; v = b; kt = a; }
    let x = lerp(p, v, back((t - kt) / 0.5)); if (t < REVEAL) x += 0.1 * noise1(t * 0.5, 3); x = clamp(x, -1.05, 1.05);
    T('mtN', 0, 1, 1, x * 330, 0); const r = t >= REVEAL; op('mtL1', r ? clamp((t - REVEAL) / 0.2) : 0); op('mtL2', r ? clamp((t - REVEAL) / 0.2) : 0); $('mt2C').setAttribute('fill', r ? '#ff2a2a' : '#3ad0ff');
    const pu = pulse(t, REVEAL, 0.03, 0.4); T('mt', 0, 1 + 0.12 * pu, 1 + 0.12 * pu);
  }
}
// ---------------------------------------------------------------- shots
const SHOTS = [];
const SH = (t0, fn) => SHOTS.push([t0, fn]);
REDS.push(0.3, 26.3, 32.3, 57.6, 72.2, 78.6, 101.7, 131.7, 136.2, 150.0, 169.0);
FLASHES.push(13.85, 52.25, 120.7, 131.7, 136.16, 166.66);
SHAKES.push([2.4, 5], [13.85, 8], [26.3, 8], [72.2, 10], [78.6, 10], [92.3, 6], [93.18, 6], [93.74, 7], [98.66, 8], [100.76, 10], [101.7, 14], [120.4, 12], [131.7, 16], [136.16, 22], [141.4, 10], [169.0, 10]);
const LOOP_SC = 1.32;
// 0: hook. The lock screen at 3:07, a text from "Me". Fast zoom, red danger box, bold header.
SH(0, (lt, t, d) => {
  setBG('bed'); cam(860, 980, 1.7); dark(0.55);
  phoneUI(lt, t, { lock: 1, pop: false, sc: lerp(LOOP_SC, 1, eio(lt / 1.6)), hiOn: 1, noteAt: -1 });
  header('A TEXT FROM YOURSELF', lt, 2.25);
});
SH(2.3, (lt, t, d) => {   // dark bedroom; the phone on the bedside table lights up; you wake
  setBG('bed'); cam(lerp(420, 380, lt / d), 1060, lerp(1.55, 1.75, eio(lt / d))); CAPY = 1560;
  kidAt(600, 1150, 0.6, { lid: lt < 0.7 ? 1 : 0, noBlink: lt < 0.9, look: [-8, -4], brow: 0.3 }, t, -90); item('IT_duvetL', 0, 0);
  item('IT_bph', 170, 1128); op('IT_bphG', 0.9 + 0.1 * S(t * 40) * (lt < 1 ? 1 : 0)); op('IT_bphS', 1);
  T('IT_bph', 0, 1, 1, (lt < 1.2 ? S(t * 70) * 3 : 0), 0);
});
SH(3.9, (lt, t, d) => {   // close: sitting up, the phone lights your face
  setBG('bed'); cam(450, 1010, lerp(2.5, 2.7, lt / d)); CAPY = 1600;
  kidAt(430, 1190, 0.62, { ...HOLD, look: [6, 8], brow: 0.5, m: 'mN', head: 4 }, t); kphone(lt); item('IT_duvet', 0, 0);
});
SH(5.0, (lt, t, d) => { setBG('bed'); cam(860, 980, 1.7); dark(0.6); phoneUI(lt, t, { th: 'me', subHi: t > 5.2 }); });
SH(8.45, (lt, t, d) => {   // Mum's on night shift
  setBG('landing'); cam(540, lerp(1060, 1000, lt / d), lerp(1.1, 1.25, eio(lt / d))); dark(0.15); CAPY = 1500;
  stampT("MUM'S AT WORK", 'NIGHT SHIFT · BACK AT 7AM', lt - 0.1, d);
});
SH(10.1, (lt, t, d) => {   // you're home alone: pull out wide
  setBG('bed'); cam(lerp(480, 540, eio(lt / d)), lerp(1050, 1000, eio(lt / d)), lerp(1.9, 1.05, eio(lt / d))); CAPY = 1520;
  kidAt(430, 1190, 0.6, { ...HOLD, look: [0, 6], brow: 0.4 }, t); kphone(lt, 0.8); item('IT_duvet', 0, 0);
  tagS('HOME ALONE', lt - 0.3, '#3a3a4a', 60);
});
SH(11.5, (lt, t, d) => {   // you reach for the lamp anyway... ping. freeze.
  setBG('bed'); cam(lerp(330, 280, lt / d), 1040, lerp(1.7, 1.95, eio(lt / d))); CAPY = 1560;
  const k = eio(clamp((t - 11.7) / 1.6)), fr = t > 13.85;
  kidAt(430, 1190, 0.6, { lean: -14 * k, L: [lerp(-60, -290, k), lerp(-40, -170, k), 1], R: [30, -64, -1], look: [-12, -2], brow: 0.3 + 0.5 * fr, m: fr ? 'mO' : 'mN', pup: fr ? 0.7 : 1 }, t);
  kphone(lt, 0.7, 30, -60); item('IT_duvet', 0, 0);
});
SH(13.85, (lt, t, d) => { setBG('bed'); cam(860, 980, 1.7); dark(0.6); phoneUI(lt, t, { th: 'me' }); });
SH(15.85, (lt, t, d) => {   // he doesn't know you're awake: push on the wardrobe; you in the foreground
  setBG('bed'); cam(lerp(800, 860, eio(lt / d)), lerp(980, 950, lt / d), lerp(1.5, 1.85, eio(lt / d))); CAPY = 1540;
  kidAt(430, 1190, 0.6, { ...HOLD, look: [14, -2], brow: 0.8, sweat: 1 }, t); kphone(lt, 0.7); item('IT_duvet', 0, 0);
});
SH(17.2, (lt, t, d) => {   // the wardrobe door is open... just an inch
  setBG('wardC'); dark(0.2); CAPY = 1560;
  const z = t < 19.1 ? lerp(1.0, 1.25, eio(lt / 1.9)) : lerp(1.25, 3.0, eo((t - 19.1) / 0.35));
  cam(lerp(540, 542, clamp((t - 19.1) / 0.3)), lerp(960, 900, clamp((t - 19.1) / 0.3)), z);
  tagS('1 INCH', t - 19.35, '#d01a1a', 70);
});
SH(20.3, (lt, t, d) => {   // flashback: you closed it before bed
  setBG('bed'); item('IT_lampOn', 0, 0); cam(lerp(760, 740, lt / d), 1000, lerp(1.45, 1.55, lt / d)); CAPY = 1560;
  const k = eio(clamp(lt / 1.2));
  kidStand(690, 1330, 0.8, { R: [lerp(60, 150, k), lerp(-150, -190, k), -1], look: [10, 0], m: 'mN', brow: -0.1 }, t);
  item('IT_sepia', 0, 0, 1, 0, 0.3); stampT('EARLIER', 'BEFORE BED', lt - 0.1, d);
});
SH(22.1, (lt, t, d) => { setBG('bed'); cam(860, 980, 1.7); dark(0.6); phoneUI(lt, t, { th: 'me', inp: [22.2, 23.3, 23.45, 'who is this?'] }); });
SH(27.7, (lt, t, d) => {   // he can read this?  eyes to the wardrobe
  setBG('bed'); cam(lerp(470, 500, lt / d), 1000, lerp(2.6, 2.9, eio(lt / d))); CAPY = 1600;
  const dart = t > 28.6;
  kidAt(430, 1190, 0.62, { ...HOLD, look: dart ? [16, -2] : [6, 8], head: dart ? 8 : 3, brow: 1, bu: 4, m: 'mO', pup: 0.75, sweat: 1, shiver: 1 }, t); kphone(lt); item('IT_duvet', 0, 0);
});
SH(29.9, (lt, t, d) => {   // on your desk: the iPad charger is empty
  setBG('desk'); cam(lerp(540, 540, lt / d), lerp(1000, 1080, eio(lt / d)), lerp(1.05, 1.6, eio(lt / d))); CAPY = 1580;
  if (t > 31.2) { item('IT_ring', 540, 1110, 1, 0, 1); $('IT_ringE').setAttribute('stroke-dashoffset', (1300 * (1 - eo((t - 31.2) / 0.5))).toFixed(0)); }
  tagS("WHERE'S YOUR iPAD?", t - 32.3, '#d01a1a', 62);
});
SH(33.15, (lt, t, d) => {   // RULE 1: breathe slow, like you're still asleep
  setBG('bed'); cam(lerp(560, 540, lt / d), 1120, lerp(1.9, 2.05, lt / d)); CAPY = 1600;
  const br = S(t * 2 * PI * 0.22);
  kidAt(600, 1150, 0.6, { lid: 0.72, noBlink: true, look: [-4, -6], brow: 0.6, dy: br * 6 }, t, -90); item('IT_duvetL', 0, 0); T('IT_duvetL', 0, 1, 1 + 0.01 * br, 0, -br * 3);
  item('IT_bph', 170, 1128); op('IT_bphG', 0.4);
  rule(1, 'BREATHE SLOW', lt, '#2a4ad0', 70, 1.35);
});
SH(37.55, (lt, t, d) => {   // through the gap, something blinks
  setBG('wardC'); dark(0.25); CAPY = 1560;
  cam(542, lerp(860, 830, lt / d), lerp(1.6, 3.2, eio(lt / d)));
  if (t > 38.5) { item('IT_eye', 0, 0, 1, 0, clamp((t - 38.5) / 0.3)); const b = Math.max(pulse(t, 39.1, 0.05, 0.1), pulse(t, 40.0, 0.05, 0.08)); T('IT_eyeB', 0, 1, Math.max(0.05, 1 - b)); $('IT_eyeP').setAttribute('cx', 546 - 6 * clamp((t - 39.5) / 0.3)); }
});
SH(40.2, (lt, t, d) => {   // and a faint glow... like a screen
  setBG('wardC'); dark(0.25); CAPY = 1560; cam(542, 900, lerp(2.2, 1.5, eio(lt / d)));
  item('IT_gapC', 0, 0, 1, 0, clamp((t - 40.4) / 0.8) * (0.8 + 0.2 * noise1(t, 2)));
});
SH(42.7, (lt, t, d) => {   // battery 9%
  setBG('bed'); cam(450, 1010, 2.6); dark(0.55); kidAt(430, 1190, 0.62, { ...HOLD, look: [6, 8], brow: 0.6 }, t); kphone(lt); item('IT_duvet', 0, 0);
  big('BATTERY', '9%', 'IT WON\'T LAST', lt, d); CAPY = 1500; HUDOFF = true;
});
SH(44.6, (lt, t, d) => { setBG('bed'); cam(860, 980, 1.7); dark(0.6); phoneUI(lt, t, { th: 'me' }); });
SH(47.6, (lt, t, d) => {   // ...while he's reading this: the glow flickers
  setBG('wardC'); dark(0.25); CAPY = 1560; cam(542, lerp(920, 880, lt / d), lerp(1.4, 1.8, eio(lt / d)));
  item('IT_gapC', 0, 0, 1, 0, 0.75 + 0.25 * noise1(t * 2, 4));
});
SH(49.7, (lt, t, d) => { HUDOFF = true; choice(1, lt, t, d, 52.25, 1); });
SH(53.4, (lt, t, d) => { setBG('bed'); cam(860, 980, 1.7); dark(0.6); phoneUI(lt, t, { th: 'me' }); });
const STEPS = [[55.3, 4], [56.3, 5], [57.6, 6], [59.4, 7], [60.1, 8], [60.45, 9], [60.75, 10], [61.06, 11]];
SH(55.2, (lt, t, d) => {   // POV: eleven steps down the landing, skip the sixth
  setBG('landing'); CAPY = 1680; dark(0.1);
  let n = 3; for (const [a, b] of STEPS) if (t >= a) n = b;
  const prog = clamp((n - 3 + clamp((t - (STEPS.find(s => s[1] === n)?.[0] ?? 55.2)) / 0.4)) / 8);
  let bob = 0; for (const [a] of STEPS) bob += pulse(t, a, 0.05, 0.2);
  cam(540, lerp(1350, 900, eio(prog)) + bob * 14, lerp(1.05, 2.3, eio(prog)));
  for (let i = 1; i <= 11; i++) { const at = i <= 3 ? 55.2 : STEPS.find(s => s[1] === i)[0]; if (t < at) continue;
    const k = back((t - at) / 0.25); item('IT_bd' + i, 0, 0, 1, 0, i < n ? 0.55 : 1); T('IT_bd' + i, 0, k, k); }
  tagS('SKIP IT', t - 57.6, '#d01a1a', 70);
});
SH(62.2, (lt, t, d) => {   // lock the bathroom door
  setBG('bathDoor'); CAPY = 1560; cam(lerp(640, 700, eio(lt / d)), lerp(1000, 900, eio(lt / d)), lerp(1.2, 1.6, eio(lt / d)));
  item('IT_lock', 0, 0); T('IT_lock', 90 * eo((t - 62.85) / 0.18));
  tagS('LOCKED', t - 63.0, '#2aa860', 70);
});
SH(63.95, (lt, t, d) => { setBG('bath'); cam(300, 1300, 1.8); dark(0.6); phoneUI(lt, t, { th: 'mum', inp: [64.1, 65.6, 65.95, "Someone's in the house."] }); });
SH(70.95, (lt, t, d) => {   // hiding by the bath, phone glow
  setBG('bath'); cam(lerp(320, 360, lt / d), 1430, lerp(1.6, 1.75, lt / d)); CAPY = 1640;
  kidAt(300, 1560, 0.75, { crouch: 1, ...HOLD, look: [6, 8], brow: 0.8, sweat: 1, shiver: 1 }, t); kphone(lt);
});
SH(72.05, (lt, t, d) => { setBG('bath'); cam(300, 1300, 1.8); dark(0.6); phoneUI(lt, t, { th: 'me', rot: lt < 0.5 ? S(t * 60) * 1.5 : 0 }); if (lt < 0.5) glitch(t, 0.6 * (1 - lt / 0.5)); });
SH(78.5, (lt, t, d) => {   // "that lock is broken": the lock
  setBG('bathDoor'); CAPY = 1600; cam(760, 880, lerp(2.4, 2.8, lt / d));
  item('IT_lock', 0, 0); T('IT_lock', 90 + S(t * 50) * 3 * clamp((t - 79.0) / 0.2) * clamp((80.4 - t) / 0.2));
  tagS('BROKEN?', lt - 0.3, '#d01a1a', 70);
});
SH(81.1, (lt, t, d) => { setBG('bath'); cam(300, 1300, 1.8); dark(0.6); phoneUI(lt, t, { th: 'me' }); });
SH(83.9, (lt, t, d) => {   // now there are two of you: which one is real?
  setBG('bath'); cam(lerp(330, 300, lt / d), 1400, lerp(1.7, 1.9, eio(lt / d))); CAPY = 1700;
  kidAt(300, 1560, 0.75, { crouch: 1, ...HOLD, look: [lt < 1.6 ? -10 : 10, 4], brow: 1, bu: 6, m: 'mO', sweat: 1 }, t); kphone(lt);
  ono('1', 130, 1140, lt - 0.5, 200, '#ffd84a', 9); ono('2', 480, 1140, lt - 0.9, 200, '#3ad0ff', 9, 'ono2');
});
SH(87.0, (lt, t, d) => {   // RULE 2: when he types, listen
  setBG('bathDoor'); cam(540, lerp(1150, 1250, lt / d), lerp(1.05, 1.2, eio(lt / d))); CAPY = 1720;
  item('IT_under', 0, 0, 1, 0, 0.9); item('IT_lock', 0, 0); T('IT_lock', 90);
  kidAt(860, 1630, 1.3, { crouch: 0.6, L: [-150, -300, 1], R: [80, 10, -1], look: [-14, -2], brow: 0.8, m: 'mN', head: -6 }, t);
  rule(2, 'LISTEN WHEN HE TYPES', lt, '#2a4ad0', 58, 1.38);
});
SH(89.85, (lt, t, d) => { setBG('bath'); cam(300, 1300, 1.8); dark(0.6); phoneUI(lt, t, { th: 'me' }); });
SH(92.2, (lt, t, d) => {   // tap. tap. tap. right outside the door
  setBG('bathDoor'); CAPY = 1500; dark(0.1);
  const wide = t > 94.4; cam(540, wide ? lerp(1300, 1250, (t - 94.4) / 1.7) : 1640, wide ? 1.15 : 2.2);
  item('IT_under', 0, 0); T('IT_feet', 0, 1, 1, S(t * 0.7) * 12, 0);
  if (wide) kidAt(860, 1630, 1.3, { crouch: 0.6, R: [60, -60, -1], L: [-40, -80, 1], look: [-14, 4], brow: 1, bu: 6, m: 'mO', pup: 0.7, shiver: 1, sweat: 1 }, t);
  for (const [a, x] of [[92.3, 330], [93.18, 540], [93.74, 760]]) ono('TAP', x, wide ? 1150 : 1300, t - a, 150, '#fff', 0.7);
});
SH(96.05, (lt, t, d) => {   // every time the second one types... tap tap
  setBG('bath'); cam(300, 1300, 1.8); dark(0.6); phoneUI(lt, t, { th: 'me', dy: 60 });
  for (const a of [96.3, 96.85, 97.4, 97.9]) ono('TAP', 540 + (a * 977 % 300) - 150, 1080, t - a, 120, '#ff5a5a', 0.45);
});
SH(98.35, (lt, t, d) => {   // a scrape. a coin in the lock. it's turning.
  setBG('bathDoor'); CAPY = 1600; dark(0.1); cam(760, 870, lerp(2.2, 3.2, eio(lt / d)));
  item('IT_lock', 0, 0); T('IT_lock', 90 - 90 * eio(clamp((t - 100.8) / 1.6)) + S(t * 40) * 2 * clamp((t - 98.6) / 0.2));
  ono('SCRAPE', 760, 700, t - 98.66, 110, '#ff5a5a', 0.8); RED0 = 0.25 * clamp((t - 101.6) / 0.4);
});
SH(103.0, (lt, t, d) => {   // battery 4%, police 3 minutes
  setBG('bath'); cam(300, 1430, 1.7); dark(0.5); kidAt(300, 1560, 0.75, { crouch: 1, ...HOLD, look: [6, 8], brow: 1, sweat: 1, shiver: 1 }, t); kphone(lt);
  HUDOFF = true; CAPY = 1500;
  if (t < 104.8) big('BATTERY', '4%', '', lt, 104.8 - 103.0); else big('POLICE', '3:00', 'MINUTES AWAY', t - 104.8, d - 1.8, '#ffffff');
});
SH(106.3, (lt, t, d) => {   // now. window. kitchen roof. / stay. don't move.
  setBG('bath'); cam(300, 1300, 1.8); dark(0.6); phoneUI(lt, t, { th: 'me' });
  for (const a of [108.1, 108.35]) ono('TAP', 820, 300 + 0, t - a, 100, '#ff5a5a', 0.4);
});
SH(111.25, (lt, t, d) => { HUDOFF = true; choice(2, lt, t, d, 114.3, 1); });
SH(115.15, (lt, t, d) => {   // you climb out
  setBG('bath'); item('IT_winO', 0, 0); CAPY = 1680; cam(lerp(740, 760, lt / d), lerp(900, 760, eio(lt / d)), 1.35);
  const k = eio(clamp(lt / 1.0));
  kidStand(760, lerp(1260, 1060, k), 0.8, { L: [-60, -330, 1], R: [70, -330, -1], look: [0, -14], head: -6, brow: 0.9, m: 'mN' }, t);
});
SH(116.45, (lt, t, d) => {   // the roof is cold and wet
  setBG('roof'); rain(0.9, t); CAPY = 1640; cam(lerp(700, 720, lt / d), 1150, lerp(1.6, 1.75, lt / d));
  kidStand(720, 1300, 0.5, { crouch: 1, L: [-110, -40, 1], R: [110, -40, -1], look: [-6, 4], brow: 1, shiver: 1 }, t);
});
SH(118.7, (lt, t, d) => {   // behind you, the door swings open
  setBG('bathWin'); CAPY = 1640; rain(0.5, t); cam(550, lerp(940, 900, lt / d), lerp(1.2, 1.35, eio(lt / d)));
  const o = eio(clamp((t - 120.0) / 0.7));
  if (t > 120.5) { item('IT_doorLight', 0, 0, 1, 0, 0.12); hm(550, 1275, 0.66, { head: -4 }, t, clamp((t - 120.6) / 0.6)); }
  item('IT_leaf', 0, 0); T('IT_leaf', 0, lerp(1, 0.08, o), 1);
});
SH(121.7, (lt, t, d) => {   // he's tall. grey hoodie. (tilt up)
  setBG('bathWin'); CAPY = 1680; rain(0.4, t); item('IT_doorLight', 0, 0, 1, 0, 0.12); hm(550, 1275, 0.66, { head: -2 }, t);
  item('IT_leaf', 0, 0); T('IT_leaf', 0, 0.08, 1); cam(550, lerp(1150, 720, eio(lt / d)), 2.0);
  tagS('GREY HOODIE', t - 123.0, '#3a3a4a', 64);
});
SH(124.0, (lt, t, d) => {   // in his hand: your iPad
  setBG('bathWin'); CAPY = 1680; item('IT_doorLight', 0, 0, 1, 0, 0.12); hm(550, 1275, 0.66, { head: 8, glow: 0.1 }, t); item('IT_leaf', 0, 0); T('IT_leaf', 0, 0.08, 1);
  cam(550, lerp(860, 840, lt / d), lerp(2.6, 3.0, eio(lt / d))); tagS('YOUR iPAD', t - 125.2, '#d01a1a', 70);
});
SH(125.65, (lt, t, d) => { setBG('bathWin'); cam(550, 840, 3.0); dark(0.65); padUI(lt, t); });
SH(132.55, (lt, t, d) => {   // he looks up. he smiles.
  setBG('bathWin'); CAPY = 1680; item('IT_doorLight', 0, 0, 1, 0, 0.12); item('IT_leaf', 0, 0); T('IT_leaf', 0, 0.08, 1);
  const up = eio(clamp((t - 132.85) / 0.5));
  hm(550, 1275, 0.66, { head: lerp(10, -4, up), hy: lerp(10, 0, up), look: [0, lerp(5, -2, up)], smile: clamp((t - 134.1) / 0.3), glow: 0.15 }, t);
  cam(550, lerp(640, 620, lt / d), lerp(3.4, 3.8, eio(lt / d)));
});
SH(135.3, (lt, t, d) => { setBG('bathWin'); cam(550, 840, 3.0); dark(0.65); padUI(lt, t, { inp: [135.36, 136.05, 999, 'Found you.'] }); });
SH(136.1, (lt, t, d) => { setBG('roof'); rain(0.6, t); cam(720, 1200, 1.8); dark(0.6); phoneUI(lt, t, { th: 'me', rot: lt < 0.6 ? S(t * 70) * 2 : 0 }); if (lt < 0.7) glitch(t, 0.8 * (1 - lt / 0.7)); });
SH(137.85, (lt, t, d) => {   // blue lights at the end of the street
  setBG('street'); CAPY = 1600; cam(540, lerp(1060, 1040, lt / d), lerp(1.3, 1.9, eio(lt / d)));
  item('IT_police', 540, 1060, lerp(0.5, 0.7, lt / d)); const ph = (t * 2.4) % 1 < 0.5; op('IT_pB', ph ? 1 : 0.15); op('IT_pR', ph ? 0.15 : 1);
  item('IT_wash', 0, 0, 1, 0, 1); $('IT_wash').setAttribute('fill', ph ? '#2a50ff' : '#ff2a2a'); op('IT_wash', 0.12);
});
SH(140.8, (lt, t, d) => {   // the garden gate swings. he's gone.
  setBG('roof'); rain(0.8, t); CAPY = 1640; cam(lerp(300, 420, eio(lt / d)), lerp(1560, 1400, eio(lt / d)), lerp(1.7, 1.25, eio(lt / d)));
  const g = clamp((t - 141.2) / 0.35); T('IT_gate', 0, 1, 1); item('IT_gate', 0, 0); T('IT_gate', 0, lerp(1, 0.15, eo(g)) + 0.08 * S((t - 141.5) * 3) * Math.exp(-(t - 141.5)) * (g >= 1), 1);
  if (t > 142.7) kidStand(720, 1300, 0.5, { crouch: 1, L: [-110, -40, 1], R: [110, -40, -1], look: [-12, 8], brow: 1 }, t);
  const ph = (t * 2.4) % 1 < 0.5; item('IT_wash', 0, 0, 1, 0, 1); $('IT_wash').setAttribute('fill', ph ? '#2a50ff' : '#ff2a2a'); op('IT_wash', 0.1);
  tagS("HE'S GONE", t - 142.8, '#3a3a4a', 66);
});
const TORCH = [[143.9, 540, 420, 1.0], [145.9, 540, 1560, 1.0], [147.2, 760, 1520, 1.2], [148.5, 470, 960, 1.3], [151.3, 470, 960, 1.6]];
SH(143.9, (lt, t, d) => {   // the police open your wardrobe: torch reveals
  setBG('wardIn'); CAPY = 1680;
  let i = 0; for (let k = 0; k < TORCH.length; k++) if (t >= TORCH[k][0]) i = k; const A = TORCH[i], B = TORCH[Math.min(i + 1, TORCH.length - 1)], k = eio(clamp((t - A[0]) / 0.7));
  const x = lerp(A[1], B[1], k), y = lerp(A[2], B[2], k), z = lerp(A[3], B[3], k);
  item('IT_torch', 0, 0, 1, 0, 0.95); $('torchC').setAttribute('cx', (x + 20 * S(t * 2)).toFixed(0)); $('torchC').setAttribute('cy', (y + 14 * S(t * 2.6)).toFixed(0));
  cam(x, y, z); const ph = (t * 2.4) % 1 < 0.5; item('IT_wash', 0, 0, 1, 0, 1); $('IT_wash').setAttribute('fill', ph ? '#2a50ff' : '#ff2a2a'); op('IT_wash', 0.06);
  tagS('SLEEPING BAG', t - 146.0, '#2a6a3a', 62); if (t > 147.3) tagS('FOOD WRAPPERS', t - 147.3, '#6a4a1a', 62); if (t > 148.6) tagS('FOR WEEKS', t - 150.0, '#d01a1a', 72);
  if (t > 148.6 && t < 150.0) op('tag', 0);
});
SH(151.3, (lt, t, d) => {   // one percent
  setBG('roof'); rain(0.6, t); cam(720, 1200, 1.8); dark(0.6); HUDOFF = true; CAPY = 1500; big('BATTERY', '1%', '', lt, d);
});
SH(152.7, (lt, t, d) => { setBG('roof'); rain(0.6, t); cam(720, 1200, 1.8); dark(0.6); phoneUI(lt, t, { th: 'me', subHi: t > 154.1 }); if (lt < 0.5) glitch(t, 0.5 * (1 - lt / 0.5)); });
SH(157.95, (lt, t, d) => {   // the next night. 3:06 AM.
  setBG('bed'); cam(lerp(500, 460, lt / d), lerp(1040, 1010, lt / d), lerp(1.4, 2.2, eio(lt / d))); CAPY = 1580;
  kidAt(430, 1190, 0.6, { ...HOLD, look: [6, 8], brow: -0.4, m: 'mN', head: 4 }, t); kphone(lt); item('IT_duvet', 0, 0);
  stampT('THE NEXT NIGHT', '3:06 AM', lt - 0.1, d);
});
SH(161.0, (lt, t, d) => {   // a new message to: me
  setBG('bed'); cam(860, 980, 1.7); dark(0.6);
  const lock = t > 171.0; const lk = clamp((t - 171.0) / 0.3);
  phoneUI(lt, t, { th: 'new', lock, inp: [164.1, 165.9, 166.66, "Don't turn on the light."], sc: lock ? lerp(1, LOOP_SC, eio((t - 171.0) / 1.79)) : lerp(1, 1.08, eio(clamp((t - 167.5) / 3.5))), noteAt: 171.15, hiOn: t > 171.4 });
  if (t > 170.85 && t < 171.25) { op('flash', 0.6 * win(t, 170.85, 171.25, 0.1)); glitch(t, 0.6); }
  if (lk > 0) dark(0.55);
});
