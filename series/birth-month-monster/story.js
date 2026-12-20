// ---------------------------------------------------------------- Your Birth Month Picks Your Monster: shots
const SHOTS = [];
const SH = (t0, fn) => SHOTS.push([t0, fn]);
const w = (s, k) => B[s].w[k], t0 = s => B[s].t0;
// eliminations / survivals (time, month)
OUTS.push([10.55, 0], [22.3, 2], [33.75, 4], [47.65, 6], [61.35, 8], [68.2, 9], [75.0, 10], [89.3, 1]);
HUD_ON = t0('JAN') - 0.1; HUD_OFF = B.CTA.t0 - 0.1;
REDS.push(0.25, 9.8, 10.15, 21.9, 33.5, 47.4, 60.5, 67.1, 74.7, 79.96, 88.95);
FLASHES.push(0.02, 2.85, 3.85, 4.7, 9.8, 10.15, 22.15, 33.65, 47.55, 61.25, 67.0, 72.9, 74.95, 89.2);
SHAKES.push([0.05, 10], [9.8, 18], [10.15, 26], [22.15, 20], [33.65, 24], [47.55, 24], [61.25, 24], [67.0, 26], [67.3, 10], [67.6, 10], [72.9, 22], [74.95, 26], [89.2, 26]);

// ---------------------------------------------------------------- HOOK: 12 kids at the fire, eyes in the trees
const RING = [[170, 1330, .5, 1], [330, 1300, .48, 6], [480, 1290, .46, 10], [620, 1290, .46, 3], [770, 1300, .48, 8], [920, 1330, .5, 11],
              [110, 1500, .6, 4], [290, 1450, .56, 0], [800, 1450, .56, 2], [975, 1500, .6, 7], [190, 1720, .7, 5], [900, 1720, .7, 9]];
function campKids(t, o = {}) {
  for (const [x, fy, s, i] of RING) {
    const sc = (o.scared || 0) * (0.6 + 0.4 * S(i * 3)), lk = [x < 540 ? 10 : -10, -4];
    kid(i, x, fy, s, t, { tagS: s < 0.55 ? 1.0 : 1.15, m: sc > 0.5 ? 'mO' : (i % 3 ? 'mN' : 'mS'), brow: sc > 0.3 ? 1 : 0, shiver: sc > 0.5, look: o.look || lk, sweat: sc > 0.7, x: isOut(i, t) });
  }
}
const EYES = [[80, 870], [190, 905], [300, 880], [400, 915], [470, 860], [560, 900], [650, 870], [740, 915], [830, 880], [930, 900], [1010, 870], [250, 940]];
SH(0, (lt, t, d) => {
  setBG('camp'); CAPY = 5000;
  campfire(540, 1440, 1, t); campKids(t, { scared: clamp((lt - 1.2) / 0.6) });
  item('IT_eyes', 0, 0, 1); EYES.forEach(([x, y], k) => { const e = $('E' + k); e.setAttribute('transform', `translate(${x} ${y})`); e.setAttribute('opacity', (clamp((lt - 0.3 - k * 0.12) / 0.06) * (0.75 + 0.25 * S(t * 7 + k))).toFixed(2)); });
  const z = lt < 0.55 ? lerp(1.7, 1.0, eo(lt / 0.55)) : 1 + (lt - 0.55) * 0.03;
  cam(540, lerp(1350, 1050, eo(lt / 0.55)), z);
  const k = back(lt / 0.25); op('hdr', clamp(lt / 0.06) * clamp((d - lt) / 0.15)); T('hdr', 0, k, k); RED0 = 0.25 * clamp((lt - 0.3) / 0.4);
});
const GROUPS = [[['SL', 160, .5], ['FR', 400, .55], ['JA', 660, .55], ['PW', 910, .52]], [['GF', 170, .55], ['KO', 400, .6], ['CH', 640, .33], ['SH', 880, .42]], [['BM', 170, .58], ['LF', 420, .5], ['MY', 680, .55], ['SB', 920, .5]]];
function lineup(g, lt, t) {
  setBG('woods'); RED0 = 0.45; dark(0.15);
  GROUPS[g].forEach(([P, x, s], j) => { stand(P, x, 1560, s * (1 + lt * 0.04), j % 2 === 1, 1); mon(P, t + j, { eyes: 1 }); });
  cam(540, 1100, 1.05 + lt * 0.05);
}
SH(2.85, (lt, t, d) => { lineup(0, lt, t); CAPY = 1700; });
SH(3.85, (lt, t, d) => { lineup(1, lt, t); CAPY = 1700; });
SH(4.7, (lt, t, d) => { lineup(2, lt, t); CAPY = 5000; word('ONE RULE.', 540, 1650, t - w('HOOK', 'one'), 1.1, '#ff2a2a', 1.6); });

// ---------------------------------------------------------------- JANUARY: Slender Man (woods). Rule: don't look at him.
SH(t0('JAN'), (lt, t, d) => {
  setBG('woods'); const T0 = t0('JAN'), lr = t - w('JAN', "don't");
  const s = 0.95 + lt * 0.03, shut = clamp((t - (w('JAN', 'look') + 0.2)) / 0.2);
  stand('SL', 840, 1120, 0.26, false, 0.85); mon('SL', t);
  kid(0, 470, 1820, s, t, { run: 0.9, bob: 6, look: lr > 0 ? [-8, 6] : [4, -2], lid: shut * 0.95, noBlink: shut > 0, m: lr > 0 ? 'mF' : 'mN', brow: lr > 0 ? 1 : 0, sweat: lr > 0.5, shiver: shut > 0.5, R: [150, -140, -1], tagS: 1.1 });
  item('IT_beam', 470 + 150 * s, 1820 - 230 * s - 140 * s, s * 0.9, -14 + S(t * 2) * 3, 0.9);
  cam(520, 1250, 1.05 + lt * 0.02);
  card(0, 'SLENDER MAN', t - T0, 4.6); rule("DON'T LOOK AT HIM", lr, 3.2);
});
SH(w('JAN', 'looks'), (lt, t, d) => {   // she opens her eyes and looks
  setBG('woods'); stand('SL', 840, 1120, 0.26, false, 0.85);
  kid(0, 470, 1820, 1.1, t, { look: [16, -4], head: 6, m: 'mO', brow: 1, pup: 0.7, sweat: true, tagS: 1.1 });
  cam(560, 1350, 1.5 + lt * 0.2); rule("DON'T LOOK AT HIM", 1, 1.2);
});
SH(9.8, (lt, t, d) => {   // static flash: closer
  setBG('woods'); glitch(t, 0.8 * (1 - lt / 0.35)); stand('SL', 640, 1650, 0.72, false, 1); mon('SL', t); T('SL_tend', S(t * 9) * 8, 1 + lt * 0.4, 1 + lt * 0.4); cam(560, 1050, 1.1); RED0 = 0.5;
});
SH(10.15, (lt, t, d) => {   // face fills the frame
  setBG('woods'); glitch(t, 0.9 * (1 - lt / 0.3)); face('SL', 540, 820, 2.4 + lt * 0.8); mon('SL', t); T('SL_tend', S(t * 12) * 10, 1.3, 1.3); RED0 = 0.8; dark(clamp((lt - 0.3) / 0.1));
});
SH(10.45, (lt, t, d) => { dark(1); stamp(0, false, t - 10.55, 1.15); });

// ---------------------------------------------------------------- FEBRUARY: Freddy (cabin). Rule: don't fall asleep. Six coffees.
const FEBK = [820, 1372, 0.9];
function febKid(t, o) { kid(1, FEBK[0], FEBK[1], FEBK[2], t, { sit: true, ...o }); }
SH(t0('FEB'), (lt, t, d) => {
  setBG('cabin'); const T0 = t0('FEB'), lr = t - w('FEB', "don't");
  const nod = lr > 0.3 ? Math.max(0, S((lr - 0.3) * 2.2)) : 0;
  item('IT_wglow', 400, 1000, 1, 0, 0.9); $('FR').setAttribute('filter', 'url(#silh)'); stand('FR', 380 + S(t * 0.9) * 20, 1520, 1.05, true, 0.9); mon('FR', t, { armR: -40 + S(t * 3) * 25, lean: 6 + nod * 6 });
  febKid(t, { lid: 0.35 + 0.6 * nod, noBlink: true, head: nod * 14, hy: nod * 10, m: 'mN', L: [-60, 40, 1], R: [60, 40, -1], tagS: 1.1 });
  cam(640, 1150, 1.1 + lt * 0.025);
  card(1, 'FREDDY', t - T0, 3.0); rule("DON'T FALL ASLEEP", lr, 2.2);
  if (lr > 0.6) { item('FX_z', FEBK[0] + 120, 920 - ((lr * 40) % 60), 1, 0, 0.8 * nod); }
});
SH(w('FEB', 'so'), (lt, t, d) => {
  setBG('cabin'); const sip = S(lt * 7) > 0.3;
  const fade = clamp((t - (w('FEB', 'coffees') + 0.2)) / 0.6);
  item('IT_wglow', 400, 1000, 1, 0, 0.9); $('FR').setAttribute('filter', 'url(#silh)'); stand('FR', 380 - fade * 80, 1520, 1.05 * (1 - fade * 0.25), true, 0.8 * (1 - fade)); mon('FR', t, { armR: -10, lean: -6 * fade, head: 10 * fade });
  febKid(t, { lid: 0, pup: 0.45, bu: 14, shiver: true, m: sip ? 'mO' : 'mH', noBlink: true, R: [40, -170, -1], L: [-60, 40, 1], tagS: 1.1 });
  item('IT_mug0', FEBK[0] + 40 * FEBK[2], FEBK[1] - 400 * FEBK[2] + (sip ? -10 : 0), 0.8, sip ? -30 : -10);
  const MUGS = [[660, 1330], [980, 1330], [600, 1560], [740, 1600], [900, 1590], [1020, 1520]];
  MUGS.forEach(([x, y], k) => { const q = t - (w('FEB', 'drinks') + 0.15 + k * 0.22); if (q < 0) return; const s = back(q / 0.2) * 0.8; item('IT_mug' + (k % 5 + 1 === 0 ? 1 : k % 5 + 1), x, y, s, (k % 2 ? 12 : -10)); });
  word('x6', FEBK[0] - 220, 1000, t - w('FEB', 'six'), 1.0, '#ffd84a', 1.6);
  cam(700, 1250, 1.15 + lt * 0.03);
  stamp(1, true, t - 16.5, 1.1, 'SAFE?');
});

// ---------------------------------------------------------------- MARCH: Jason (lake). Rule: stay out of the lake.
SH(t0('MAR'), (lt, t, d) => {
  setBG('lake'); const T0 = t0('MAR'), lr = t - w('MAR', 'stay');
  item('IT_mask', 300, 1060 + S(t * 2) * 6, 0.22, 10 + S(t * 1.5) * 8, 0.85);
  kid(2, 580, 1192, 0.6, t, { L: [-80, -330, 1], R: [80, -330, -1], m: 'mS', head: S(t * 2) * 4, tagS: 1.6 });
  cam(560, 1150, 1.35 + lt * 0.03);
  card(2, 'JASON', t - T0, 3.0); rule('STAY OUT OF THE LAKE', lr, 1.5);
});
SH(w('MAR', 'march2'), (lt, t, d) => {   // cannonball
  setBG('lake'); const tj = lt / 0.62;
  if (tj < 1) {
    const x = lerp(580, 770, tj), fy = 1192 - S(tj * PI) * 220 + tj * 60;
    kid(2, x, fy, 0.6, t, { L: [-40, -60, 1], R: [40, -60, -1], m: 'mH', legL: 50, legR: -50, tagS: 1.6 }, false, 1, tj * 200);
  }
  const ts = lt - 0.62; vSplash(780, 1250, ts, 0.8);
  if (ts > 0.15) {   // head above the water, happy
    const tj2 = t - (w('MAR', 'swim') + 0.45), seen = tj2 > 0, pull = clamp((t - 22.15) / 0.18);
    const jy = lerp(1250 + 400 * 0.55, 1250 - 60, eo((t - 21.4) / 0.8));
    if (t > 21.4) { stand('JA', 930, jy + 400 * 0.55, 0.55, false, 1); mon('JA', t, { armR: -60 - clamp((t - 21.9) / 0.25) * 60 }); clipW('JA'); item('IT_wp', 930, 1262, 1.1); }
    face(K(2), 770, 1218 + pull * 110 + S(t * 3) * 4, 0.6); kd(K(2), t, { m: seen ? 'mO' : 'mH', look: seen ? [12, -4] : [0, 0], brow: seen ? 1 : 0, pup: seen ? 0.7 : 1, tagS: 1.6, tag: 1 - pull }); clipW(K(2));
    item('IT_wp', 770, 1262, 1);
    vBubbles(770, 1240, t - 22.2, 1);
    if (t > 22.15) vSplash(770, 1240, t - 22.15, 0.6);
  }
  cam(640, 1200, 1.45);
  stamp(2, false, t - 22.3, 0.62);
});

// ---------------------------------------------------------------- APRIL: Pennywise (fire). He feeds on fear: she laughs, he shrinks.
SH(t0('APR'), (lt, t, d) => {
  setBG('camp'); const T0 = t0('APR'), lr = t - w('APR', 'he'), laugh = t - w('APR', 'laughs');
  const grow = clamp((t - T0 - 0.3) / 0.6), fear = clamp(lr / 1.2), shrink = eio((t - (w('APR', 'laughs') + 0.25)) / 0.8);
  const ps = (0.3 + 0.5 * eo(grow)) * (1 + 0.22 * fear) * lerp(1, 0.2, shrink);
  if (shrink < 1) { stand('PW', 470, 1480, ps, false, clamp(grow * 3)); mon('PW', t, { armR: -20 - fear * 30, head: S(t * 2) * 5 }); T('PW_mouth', 0, 1, 1 + fear * 0.8 * (1 - shrink)); }
  puff('FX_smoke', 9, 470, 1380, lt, 1.2, 1.0, 220);
  campfire(540, 1440, 1, t);
  const L = laugh > 0;
  kid(3, 830, 1442, 0.9, t, { sit: true, m: L ? (S(t * 18) > 0 ? 'mH' : 'mW') : (fear > 0.2 ? 'mO' : 'mN'), brow: L ? -0.5 : (fear > 0.2 ? 1 : 0), shiver: !L && fear > 0.3, sweat: !L && fear > 0.6, lean: L ? -8 : 0,
    head: L ? -10 + S(t * 16) * 4 : 0, R: L ? [-140, -260, -1] : [-120, -120, -1], L: [-60, 40, 1], tagS: 1.1 });
  if (!L) item('IT_marsh', 722, 1262, 0.9, 0);
  if (L) ['HA0', 'HA1', 'HA2'].forEach((id, k) => { const q = laugh - 0.15 - k * 0.3; if (q < 0) return; item('FX_ha', 0, 0, 1); $(id).setAttribute('transform', `translate(${760 - k * 120} ${1010 - k * 80}) scale(${back(q / 0.2)}) rotate(${-10 + k * 10})`); });
  if (shrink > 0.95) { const q = t - (w('APR', 'laughs') + 1.05); if (q > 0 && q < 0.6) { item('FX_pop', 470, 1420, 1); for (let i = 0; i < 10; i++) $('FX_p' + i).setAttribute('transform', `rotate(${i * 36}) translate(${eo(q / 0.3) * 90} 0)`); } }
  RED0 = 0.35 * fear * (1 - shrink); op('tint', 0.15 * fear * (1 - shrink));
  cam(600, 1200, 1.12 + lt * 0.015);
  card(3, 'PENNYWISE', t - T0, 2.6); rule('HE FEEDS ON FEAR', lr, 2.6);
  stamp(3, true, t - 28.2, 0.85);
});

// ---------------------------------------------------------------- MAY: Ghostface (office). Rule: don't answer the phone.
SH(t0('MAY'), (lt, t, d) => {
  setBG('office'); const T0 = t0('MAY'), lr = t - w('MAY', "don't"), ans = t - w('MAY', 'may2');
  const ringing = ans < 0, rr = (lt % 1.4) < 0.8;
  if (ans > 0.25) { const g = clamp((ans - 0.4) / 0.5); stand('GF', 870, 1420 + g * 40, 0.82 + g * 0.12 + clamp((t - 33.45) / 0.2) * 0.5, false, g); mon('GF', t, { head: -8 }); }
  kid(4, 640, 1760, 1.0, t, { look: ans > 0.9 ? [12, 0] : [-12, 8], m: ans > 0.2 ? (ans > 0.9 ? 'mO' : 'mN') : 'mF', brow: 1, sweat: lr > 0, shiver: ans > 0.9,
    L: ans > 0.1 ? [-60, -300, 1] : undefined, tagS: 1.1, head: ans > 0.9 ? 8 : 0 });
  if (ans < 0.1) { item('IT_hand', 440, 1176 - (ringing && rr ? Math.abs(S(t * 60)) * 10 : 0), 1, ringing && rr ? S(t * 70) * 5 : 0); if (ringing && rr) { rings(440, 1180, t, 140, true, 0.7); word('RING!', 300, 1080, (lt % 1.4), 0.7, '#fff', 0.8); } }
  else item('IT_hand', 515, 1225, 0.9, -70);
  bubble('B1', 'HELLO?', 400, 1080, ans - 0.15, 1.0, false, 340);
  cam(lerp(560, 760, clamp((ans - 0.8) / 0.5)), 1250, 1.05 + clamp((ans - 0.8) / 0.6) * 0.35);
  card(4, 'GHOSTFACE', t - T0, 3.0); rule("DON'T ANSWER THE PHONE", lr, 1.6);
  if (t > 33.65) dark(1); stamp(4, false, t - 33.75, 1.2);
});

// ---------------------------------------------------------------- JUNE: the Slit-Mouthed Woman (road). "Am I pretty?" "You're average."
SH(t0('JUN'), (lt, t, d) => {
  setBG('road'); const T0 = t0('JUN'), q = t - w('JUN', 'am'), ans = t - (w('JUN', 'says') + 0.3), leave = t - w('JUN', 'she');
  const conf = clamp(ans / 0.5), walk = clamp(leave / 1.8);
  const kx = lerp(560, 640, clamp(lt / 2)), fy = 1700;
  const wx = leave > 0 ? lerp(420, 180, walk) : lerp(320, 420, clamp(q / 0.6)), ws = leave > 0 ? lerp(0.9, 0.55, walk) : 0.9, wfy = leave > 0 ? lerp(1620, 1300, walk) : 1620;
  stand('KO', wx, wfy, ws, leave > 0 ? false : true, 1); mon('KO', t, { walk: (leave > 0 || (q > 0 && q < 0.6)) ? 0.8 : 0, head: conf * 22 * (1 - walk * 0.5), armR: leave > 0 ? -150 : 0 });
  kid(5, kx, fy, 0.95, t, { run: q < 0 ? 0.8 : 0, bob: 6, m: ans > 0 ? (leave > 0.4 ? 'mS' : 'mF') : (q > 0 ? 'mO' : 'mN'), brow: q > 0 && leave < 0.4 ? 1 : 0, sweat: q > 0 && leave < 1, look: ans > -0.6 && ans < 0.1 ? [0, -10] : [-12, 0], tagS: 1.1,
    L: ans > -0.6 && ans < 0.2 ? [-50, -300, 1] : undefined });
  bubble('B1', 'AM I PRETTY?', wx + 60, 820, q, 1.2, false, 520);
  bubble('B2', "YOU'RE... AVERAGE.", kx - 20, 1000, ans - 0.1, 1.3, true, 600, 58);
  if (conf > 0 && leave < 1.2) { item('FX_q', wx + 30, 790 - S(t * 4) * 8, 1, 0, clamp(conf * 2)); ['Q0', 'Q1', 'Q2'].forEach((id, k) => $(id).setAttribute('opacity', clamp((ans - k * 0.2) / 0.1))); }
  cam(500, 1250, 1.12 + lt * 0.012);
  card(5, 'THE SLIT-MOUTHED WOMAN', t - T0, 2.1, 52); rule("DON'T SAY YES. DON'T SAY NO.", q - 0.1, 2.0, 52);
  stamp(5, true, t - 41.3, 1.0);
});

// ---------------------------------------------------------------- JULY: Chucky (cabin). Rule: never pick up the doll.
SH(t0('JUL'), (lt, t, d) => {
  setBG('cabin'); const T0 = t0('JUL'), lr = t - w('JUL', 'never'), pick = t - w('JUL', 'picks');
  const kx = lerp(250, 620, eo(clamp(lt / 2.6)));
  if (pick < 0) {
    put('CH', 850, 1292, 0.44, false, 1); T('CH_legL', 0, 1, .45); T('CH_legR', 0, 1, .45); T('CH_head', 12); T('CH_armL', 30); T('CH_armR', -20);
    T('CH_eyes', 0, 1, 1, 0, 0);
    kid(6, kx, 1700, 0.95, t, { run: lt < 2.6 ? 0.8 : 0, bob: 5, look: [12, 4], m: 'mS', tagS: 1.1 });
  } else {
    const slide = clamp((pick - 0.55) / 0.25), knife = clamp((pick - 0.85) / 0.15), seen = pick > 1.0;
    kid(6, 640, 1700, 0.95, t, { m: seen ? 'mO' : 'mS', brow: seen ? 1 : 0, look: seen ? [-10, 8] : [0, -4], L: [-20, -120, 1], R: [40, -120, -1], tagS: 1.1, pup: seen ? 0.7 : 1 });
    face('CH', 610, 1400, 0.4); T('CH_eyes', 0, 1, 1, 12 * slide, 4 * slide); T('CH_head', -8 * slide); T('CH_armL', -120 * knife);
    if (knife > 0) item('IT_knife', 520, 1380 - knife * 90, 0.7, -170, 1);
    if (pick > 0.6) cam(620, 1430, lerp(1.1, 1.8, eo((pick - 0.6) / 0.4))); else cam(620, 1300, 1.1);
  }
  if (pick < 0) cam(560, 1250, 1.05 + lt * 0.02);
  card(6, 'CHUCKY', t - T0, 2.6); rule('NEVER PICK UP THE DOLL', lr, 1.6);
  if (t > 47.55) dark(1); stamp(6, false, t - 47.65, 0.75);
});

// ---------------------------------------------------------------- AUGUST: Siren Head (woods). It calls your name: stay quiet.
SH(t0('AUG'), (lt, t, d) => {
  setBG('woods'); const T0 = t0('AUG'), call = t - w('AUG', 'calls'), quiet = t - w('AUG', 'stays'), leave = clamp((quiet - 0.4) / 1.6);
  const shs = 0.62 * lerp(1, 0.8, leave); stand('SH', lerp(680, 980, leave), 1330, shs, leave > 0, 1); mon('SH', t, { walk: leave > 0 && leave < 1 ? 0.5 : 0, amp: 12, head: call > 0 && quiet < 0.3 ? S(t * 1.5) * 10 : 0 });
  const glow = call > 0 && quiet < 0.4 ? 0.8 + 0.2 * S(t * 12) : 0; op('SH_glow', glow);
  if (glow > 0) {
    const hx = lerp(680, 980, leave), hy = 1330 - 1880 * shs, rs = shs / 0.62;
    rings(hx - 130 * rs, hy, t, 220, true, 0.8 * rs);
    item('FX_call', 540 + noise1(t, 2) * 10, 640 + noise1(t, 5) * 8, 1, noise1(t, 3) * 3, clamp(call / 0.15) * (0.75 + 0.25 * S(t * 20)));
  }
  const hide = call > 0, relax = quiet > 0.6;
  kid(7, 200, 1880, 1.15, t, { look: [14, -10], m: relax ? 'mS' : hide ? 'mF' : 'mO', brow: relax ? 0 : 1, sweat: hide && !relax, shiver: hide && !relax,
    L: hide && !relax ? [-10, -250, 1] : undefined, R: hide && !relax ? [10, -250, -1] : undefined, tagS: 0.9 });
  cam(560, 1050, 1.0 + lt * 0.01);
  card(7, 'SIREN HEAD', t - T0, 2.1); rule("DON'T ANSWER", call + 0.2, 2.2);
  stamp(7, true, t - 54.2, 0.9);
});

// ---------------------------------------------------------------- SEPTEMBER: Bloody Mary (mirror POV). Never say her name 3 times.
SH(t0('SEP'), (lt, t, d) => {
  setBG('wash'); const T0 = t0('SEP'), lr = t - w('SEP', 'never'), say = t - w('SEP', 'september2');
  const n = say < 0 ? 0 : say < 0.38 ? 1 : say < 0.76 ? 2 : 3, out = say > 0.95, appear = clamp((say - 1.05) / 0.25);
  const fl = out ? (say < 1.3 ? (S(t * 50) > 0 ? 0.85 : 0.4) : 0.55) : 0.1 + 0.08 * Math.max(0, noise1(t, 4));
  if (appear > 0) { stand('BM', 740 - appear * 60, 1760, 1.12, false, appear * (S(t * 40) > -0.3 ? 1 : 0.4)); mon('BM', t, { armL: appear * 50, armR: -appear * 40 }); }
  const scared = say > 1.3;
  kid(8, 520, 1980, 1.4, t, { m: n && !out ? (S(say * 16) > 0 ? 'mO' : 'mS') : (scared ? 'mO' : 'mS'), brow: scared ? 1 : -0.3, pup: scared ? 0.6 : 1, look: [0, -2], tagS: 0.75, L: [-80, -60, 1], R: [80, -60, -1], sweat: scared });
  item('fgM', 0, 0, 1);
  item('IT_candle', 300, 1700, 1); op('IT_cfl', out ? 0 : 1); op('IT_cgl', out ? 0 : 0.7);
  dark(fl);
  if (n) { $('cntT').textContent = n; const q = say - (n - 1) * 0.38; op('cnt', clamp(q / 0.05) * (out ? clamp(1 - (say - 0.95) / 0.2) : 1)); const k = back(q / 0.18); T('cnt', 0, k, k); }
  cam(540, 1100, 1.0 + lt * 0.01);
  card(8, 'BLOODY MARY', t - T0, 1.75); rule('NEVER SAY HER NAME 3 TIMES', lr, 2.2, 58);
  if (t > 61.25) dark(1); stamp(8, false, t - 61.35, 1.1);
});

// ---------------------------------------------------------------- OCTOBER: Leatherface (old house). Never go in the house.
SH(t0('OCT'), (lt, t, d) => {
  setBG('house'); const T0 = t0('OCT'), lr = t - w('OCT', 'never');
  kid(9, 540, 1820, 1.0, t, { m: 'mF', brow: 1, look: [0, 4], L: [-40, -80, 1], R: [60, -40, -1], tagS: 1.1, wiggle: true });
  item('IT_snack', 540 - 40, 1820 - 230 - 50, 0.7, -14);
  word('GRRRUMBLE', 540, 820, lt - 0.6, 0.6, '#ffd84a', 1.3);
  cam(540, 1400, 1.12 + lt * 0.02);
  card(9, 'LEATHERFACE', t - T0, 3.6); rule('NEVER GO IN THE HOUSE', lr, 1.8);
});
SH(w('OCT', 'goes') - 0.3, (lt, t, d) => {
  setBG('house'); const k = clamp(lt / 0.75);
  if (k < 1) kid(9, lerp(560, 625, k), lerp(1720, 1330, k), lerp(0.55, 0.26, k), t, { run: 0.9, bob: 5, tagS: 2.6 }, false, 1 - clamp((k - 0.85) / 0.15));
  const slam = clamp((t - 67.0) / 0.08); if (t > 66.9) item('IT_door', 0, 0, 1, 0, 1), T('IT_door', 0, Math.max(0.05, slam), 1);
  if (t > 67.1) { item('IT_hwin', 0, 0, 1, 0, S(t * 30) > 0 ? 1 : 0.35); word('VRRRRM!', 540, 700, t - 67.15, 1.1, '#ff3a2a', 1.0); RED0 = 0.4; }
  const fs = t - (w('OCT', 'snacks') - 0.1); if (fs > 0 && fs < 1.2) item('IT_snack', lerp(840, 1000, fs), 1130 - S(fs * 2.6) * 330 + fs * fs * 300, 0.7, fs * 500, 1);
  cam(600, 1200, 1.0 + lt * 0.02);
  stamp(9, false, t - 68.2, 1.4);
});

// ---------------------------------------------------------------- NOVEMBER: Michael Myers (fire). Never turn your back.
SH(t0('NOV'), (lt, t, d) => {
  setBG('camp'); campfire(540, 1440, 1, t); const T0 = t0('NOV'), lr = t - w('NOV', 'never'), bonk = t - 72.9;
  if (bonk < 0) { stand('MY', lerp(170, 430, clamp(lt / 3.0)), 1640, 0.88, true, 1); mon('MY', t, { walk: 0.55, amp: 14, armR: 10 }); }
  else { const fall = eio(bonk / 0.35); put('MY', 440 - fall * 60, lerp(1640 - 352, 1590, fall), 0.88, true, 1, -fall * 88); mon('MY', t, { armR: 40 * fall, armL: -40 * fall }); }
  const sw = clamp((t - 72.55) / 0.35);
  const prx = lerp(70, -150, sw), pry = lerp(-60, -150, sw);
  kid(10, 800, 1720, 0.98, t, { m: bonk > 0 ? 'mH' : 'mF', brow: bonk > 0 ? -1 : 1, sweat: bonk < 0 && lr > 0, look: [-14, 0], R: [prx, pry, -1], L: [-80, -40, 1], tagS: 1.1 });
  item('IT_paddle', 800 + prx * 0.98, 1720 - 225 + pry * 0.98, 0.85, lerp(-15, 110, sw));
  word('BONK!', 420, 1000, bonk, 1.1, '#ffd84a', 0.9);
  cam(560, 1300, 1.12 + lt * 0.015);
  card(10, 'MICHAEL MYERS', t - T0, 2.0); rule('NEVER TURN YOUR BACK', lr, 1.6);
});
SH(w('NOV', 'turns') - 0.1, (lt, t, d) => {   // walks away from him, smug. Behind: he sits up.
  setBG('camp'); campfire(540, 1440, 1, t);
  const up = eio((t - 74.15) / 0.35), stnd = eio((t - 74.5) / 0.3), near = clamp((t - 74.7) / 0.3);
  if (stnd < 0.01) { put('MY', 380, lerp(1590, 1500, up), 0.88, true, 1, -88 + up * 50); mon('MY', t); }
  else { const sc = 0.88 + near * 0.3; put('MY', lerp(380, 560, near), lerp(1500, 1700 - 400 * sc, stnd), sc, true, 1, -38 * (1 - stnd)); mon('MY', t, { armR: -100 * near }); }
  kid(10, lerp(700, 620, clamp(lt / 1)), 1880, 1.15, t, { run: lt < 0.9 ? 0.7 : 0, bob: 6, m: 'mS', brow: -0.6, L: [-60, -60, 1], R: [60, -60, -1], lid: 0.45, noBlink: true, tagS: 0.95 });
  cam(560, 1350, 1.05);
  if (t > 74.95) dark(1); stamp(10, false, t - 75.0, 0.95);
});

// ---------------------------------------------------------------- DECEMBER: El Silbón (road). Quiet = he's close. December runs.
SH(t0('DEC'), (lt, t, d) => {
  setBG('road'); const T0 = t0('DEC'), qt = t - w('DEC', 'whistle'), close = t - w('DEC', 'close'), run = t - w('DEC', 'runs');
  const loud = qt < 0.4;
  if (loud) { rings(560, 1030, t, 260, true, 0.6); stand('SB', 560, 1080, 0.12, false, 0.9); pSB(t); }
  else if (qt < 1.2) rings(560, 1030, t, 60 * (1.2 - qt), false, 0.4 * (1.2 - qt));
  if (close > -0.15) {
    const k = clamp((close + 0.15) / 0.2); SBP = [790, 1760, 1.0, false]; stand('SB', 790, 1760, 1.0, false, k); pSB(t, { eyes: 1 });
    if (run > 0) reach(run < 0.5 ? 640 : 1000, 1300, eo(clamp(run / 0.4)));
  }
  const rx = run > 0 ? lerp(520, 1350, eio(run / 0.9)) : 520;
  kid(11, rx, 1760, 0.95, t, { run: run > 0 ? 2.2 : (qt < 0 ? 0.8 : 0), bob: run > 0 ? 22 : 5, lean: run > 0 ? 10 : 0, m: close > 0 ? 'mO' : qt > 0.4 ? 'mF' : 'mN', brow: qt > 0.4 ? 1 : 0,
    pup: close > 0 ? 0.6 : 1, sweat: close > 0, look: close > 0 ? [14, -4] : [0, 0], tagS: 1.1 }, false, 1);
  RED0 = close > 0 ? 0.45 : 0;
  cam(560, 1260, 1.05 + lt * 0.012);
  card(11, 'EL SILBÓN', t - T0, 2.0); rule('LOUD = FAR. QUIET = CLOSE.', qt + 0.3, 3.5, 56);
  stamp(11, true, t - 81.9, 0.85);
});

// ---------------------------------------------------------------- ENDING: sunrise. Five made it... February yawns.
const SURV5 = [[1, 540, 1720, .74], [3, 330, 1700, .7], [5, 750, 1700, .7], [7, 130, 1680, .66], [11, 950, 1680, .66]];
SH(t0('END'), (lt, t, d) => {
  setBG('dawn'); const yawn = t - (w('END', 'february') ? 87.9 : 87.9), tired = clamp((t - 85.0) / 0.6);
  for (const [i, x, fy, s] of SURV5) {
    if (i === 1) continue;
    kid(i, x, fy, s, t, { m: 'mH', L: [-90, -330 + S(t * 6 + i) * 20, 1], R: [90, -330 + S(t * 6 + i + 1) * 20, -1], dy: -Math.abs(S(t * 6 + i)) * 14, tagS: 1.0 });
  }
  const yw = clamp((t - 88.1) / 0.3), cl = clamp((t - 88.55) / 0.25);
  if (t > 88.6) { stand('FR', 720, 2060, 1.0, false, clamp((t - 88.6) / 0.25)); mon('FR', t, { armR: -130, lean: -10, eyes: 1 }); }
  kid(1, 540, 1720, 0.74, t, { m: yw > 0 ? 'mO' : (lt < 2.2 ? 'mH' : 'mN'), lid: Math.max(tired * 0.7, cl), noBlink: tired > 0, head: yw * 10 + tired * S(t * 2) * 4, shiver: lt < 2.2 ? false : true,
    L: lt < 2.2 ? [-90, -330, 1] : [-40, -90, 1], R: lt < 2.2 ? [90, -330, -1] : [60, -100, -1], tagS: 1.0, x: t > 89.3 });
  if (lt > 2.2 && t < 88.1) item('IT_mug0', 610, 1450, 0.5, S(t * 30) * 4);
  const z = lt < 2.2 ? 1.18 + lt * 0.02 : lerp(1.22, 1.8, eio((t - 85.1) / 2.6));
  cam(540, lt < 2.2 ? 1380 : lerp(1380, 1450, eio((t - 85.1) / 2.6)), z);
  if (t > 89.2) dark(1);
  stamp(1, false, t - 89.3, 1.25);
});
SH(B.CTA.t0, (lt, t, d) => {   // end card
  setBG('camp'); campfire(540, 1440, 1, t); dark(0.35); CAPY = 5000; cam(540, 1100, 1.05);
  op('endc', clamp(lt / 0.2));
  const OUTI = [0, 1, 2, 4, 6, 8, 9, 10];
  for (let i = 0; i < 12; i++) {
    const q = lt - 0.25 - i * 0.06, k = back(q / 0.2); T('EC' + i, 0, Math.max(0.001, k), Math.max(0.001, k));
    const isO = OUTI.includes(i); op('ECX' + i, isO ? clamp((q - 0.5) / 0.08) : 0); op('ECV' + i, isO ? 0 : clamp((q - 0.5) / 0.08));
  }
  const c = lt - 1.5; op('endCta', clamp(c / 0.1)); T('endCta', 0, 1 + 0.04 * S(lt * 6), 1 + 0.04 * S(lt * 6));
  if (lt > d - 0.5) dark(0.35 + clamp((lt - (d - 0.5)) / 0.5) * 0.65);
});
