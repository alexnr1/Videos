# Sets for "SCP-096: The Shy Guy" (Midnight Breach): a containment facility in emergency lockdown.
# A long corridor in one-point perspective (ten numbered red emergency lights, pipes, cell doors, debris, the EXIT at the end),
# the open cell, a concrete wall for close-ups and the warning sign, the exit door, the yard outside at dawn, and the view
# back into the corridor through the open door. Dark navy concrete, red emergency light, green EXIT glow, fog everywhere.
import math, json, os
from lib import f, poly, _rim
OL = '#040406'
VP = (540, 840); HW = 560; FLY = 980; CLY = -860   # vanishing point, corridor half width, floor / ceiling at z = 1
ZL = [1.6 + k for k in range(10)]; ZDOOR = 11.6; ZMIR = 8.4    # light k+1 at depth ZL[k]; exit door; security mirror
VER = {'A': 0.0, 'B': 3.0, 'C': 6.0, 'D': 8.7}                  # camera depth of each corridor plate
GEO = {}

def defs(d):
    d.a(_rim('rimRedR', -7, 3, '#ff6a52') + _rim('rimRedL', 7, 3, '#ff6a52') + _rim('rimDay', 6, 6, '#fff4dc', 1.2))
    d.a('<linearGradient id="concG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a3040"/><stop offset=".6" stop-color="#1a1f2b"/><stop offset="1" stop-color="#0c0f16"/></linearGradient>'
        '<linearGradient id="concL" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#262c3a"/><stop offset="1" stop-color="#121620"/></linearGradient>'
        '<linearGradient id="steelG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5a6070"/><stop offset=".5" stop-color="#3a404c"/><stop offset="1" stop-color="#1a1e26"/></linearGradient>'
        '<linearGradient id="steelD" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2a2e38"/><stop offset=".5" stop-color="#4a505c"/><stop offset="1" stop-color="#22262e"/></linearGradient>'
        '<radialGradient id="redL" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ff3a22" stop-opacity=".75"/><stop offset=".4" stop-color="#ff2a1a" stop-opacity=".25"/><stop offset="1" stop-color="#ff2a1a" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="redB" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff0e0"/><stop offset=".25" stop-color="#ff5a3a"/><stop offset=".6" stop-color="#ff1a0a" stop-opacity=".5"/><stop offset="1" stop-color="#ff0a00" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="grnL" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#5aff8a" stop-opacity=".7"/><stop offset=".5" stop-color="#2aff6a" stop-opacity=".15"/><stop offset="1" stop-color="#2aff6a" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="dayL" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fffaf0" stop-opacity="1"/><stop offset=".5" stop-color="#fff2d8" stop-opacity=".45"/><stop offset="1" stop-color="#fff2d8" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="fogR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a2a3a" stop-opacity="0"/><stop offset=".5" stop-color="#6a3040" stop-opacity=".35"/><stop offset="1" stop-color="#2a1018" stop-opacity="0"/></linearGradient>'
        '<linearGradient id="skyDawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a9ab4"/><stop offset=".55" stop-color="#c8c4c0"/><stop offset="1" stop-color="#f2dcc0"/></linearGradient>'
        '<linearGradient id="concDay" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9a9ea6"/><stop offset="1" stop-color="#5a5e66"/></linearGradient>'
        '<linearGradient id="yardG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a6e70"/><stop offset="1" stop-color="#2e3236"/></linearGradient>'
        '<linearGradient id="burnG" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#0a0604"/><stop offset=".3" stop-color="#3a1e0c" stop-opacity=".9"/><stop offset="1" stop-color="#3a1e0c" stop-opacity="0"/></linearGradient>')

# ---------------------------------------------------------------- the corridor in perspective
def P(X, Y, zz): return (VP[0] + X / zz, VP[1] + Y / zz)
def quad(a, pts, fill, st=0, extra=''):
    a(f'<path d="{poly(pts)}" fill="{fill}"' + (f' stroke="{OL}" stroke-width="{st}" stroke-linejoin="round"' if st else '') + f' {extra}/>')

def corr(d, dz, rev=False, door=True):
    """the corridor seen from depth dz (rev: from the exit end looking back, lights numbered 10 -> 1)."""
    a = d.a; R = d.R; zmin = 0.62
    zs = lambda z: z - dz
    a(f'<rect width="1080" height="1920" fill="#06070b"/>')
    zfar = ZDOOR + 0.6
    # far end: the exit door (or, reversed, the dark cell block)
    zz = zs(ZDOOR)
    if zz > 0.3:
        x0, y0 = P(-HW, CLY, zz); x1, y1 = P(HW, FLY, zz)
        a(f'<rect x="{f(x0)}" y="{f(y0)}" width="{f(x1 - x0)}" height="{f(y1 - y0)}" fill="#0c0e14"/>')
        if not rev and door:
            dx0, dy0 = P(-230, -420, zz); dx1, dy1 = P(230, FLY, zz)
            a(f'<rect x="{f(dx0 - 30 / zz)}" y="{f(dy0 - 30 / zz)}" width="{f(dx1 - dx0 + 60 / zz)}" height="{f(dy1 - dy0 + 30 / zz)}" fill="#2a2e38" stroke="{OL}" stroke-width="{f(max(1, 6 / zz))}"/>')
            a(f'<rect x="{f(dx0)}" y="{f(dy0)}" width="{f(dx1 - dx0)}" height="{f(dy1 - dy0)}" fill="url(#steelG)" stroke="{OL}" stroke-width="{f(max(1, 5 / zz))}"/>')
            a(f'<path d="M{f(VP[0])},{f(dy0)} L{f(VP[0])},{f(dy1)}" stroke="{OL}" stroke-width="{f(max(1, 5 / zz))}"/>')
            bx0, by0 = P(-200, 300, zz); bx1, by1 = P(200, 340, zz)
            a(f'<rect x="{f(bx0)}" y="{f(by0)}" width="{f(bx1 - bx0)}" height="{f(by1 - by0)}" fill="#8a909c" stroke="{OL}" stroke-width="{f(max(1, 4 / zz))}"/>')
            # daylight leaking under and around the door
            a(f'<rect x="{f(dx0)}" y="{f(dy1 - 14 / zz)}" width="{f(dx1 - dx0)}" height="{f(14 / zz)}" fill="#fff8e8"/>')
            a(f'<ellipse cx="{f(VP[0])}" cy="{f(dy1)}" rx="{f(520 / zz)}" ry="{f(70 / zz)}" fill="url(#dayL)" opacity=".8"/>')
            a(f'<path d="M{f(VP[0])},{f(dy0 + 4)} L{f(VP[0])},{f(dy1)}" stroke="#fff8e8" stroke-width="{f(max(1, 3 / zz))}" opacity=".8"/>')
            ex, ey = P(0, -560, zz); w = 300 / zz; h = 110 / zz
            a(f'<ellipse cx="{f(ex)}" cy="{f(ey)}" rx="{f(w * 1.6)}" ry="{f(h * 2.6)}" fill="url(#grnL)"/>')
            a(f'<rect x="{f(ex - w / 2)}" y="{f(ey - h / 2)}" width="{f(w)}" height="{f(h)}" rx="{f(8 / zz)}" fill="#0a2a14" stroke="#7affa0" stroke-width="{f(max(1, 4 / zz))}"/>')
            a(f'<text x="{f(ex)}" y="{f(ey + h * .32)}" text-anchor="middle" font-family="Anton" font-size="{f(h * .86)}" fill="#9affb8" letter-spacing="{f(6 / zz)}">EXIT</text>')
            GEO.setdefault('door', {})[str(dz)] = [round(VP[0], 1), round((dy0 + dy1) / 2, 1), round(dx1 - dx0, 1)]
        else:
            a(f'<ellipse cx="{f(VP[0])}" cy="{f(VP[1] + 100 / zz)}" rx="{f(400 / zz)}" ry="{f(500 / zz)}" fill="#000" opacity=".8"/>')
    # depth slices from far to near
    slices = [z for z in [ZDOOR - k * 0.5 for k in range(40)] if zs(z) > zmin * 0.6]
    for i in range(len(slices) - 1):
        z1, z0 = slices[i], slices[i + 1]   # z1 far, z0 near
        za, zb = max(zs(z1), 0.05), max(zs(z0), zmin * 0.6)
        if zs(z1) <= zmin * 0.6: continue
        k = i % 2
        # walls (concrete panels), floor, ceiling
        quad(a, [P(-HW, CLY, za), P(-HW, FLY, za), P(-HW, FLY, zb), P(-HW, CLY, zb)], '#1e2330' if k else '#1a1f2b')
        quad(a, [P(HW, CLY, za), P(HW, FLY, za), P(HW, FLY, zb), P(HW, CLY, zb)], '#191d28' if k else '#161a24')
        quad(a, [P(-HW, FLY, za), P(HW, FLY, za), P(HW, FLY, zb), P(-HW, FLY, zb)], '#14171f' if k else '#111419')
        quad(a, [P(-HW, CLY, za), P(HW, CLY, za), P(HW, CLY, zb), P(-HW, CLY, zb)], '#0a0c12')
        for X in (-HW, HW):   # panel seams
            p0, p1 = P(X, CLY, zb), P(X, FLY, zb); a(f'<path d="M{f(p0[0])},{f(p0[1])} L{f(p1[0])},{f(p1[1])}" stroke="#07080c" stroke-width="{f(max(1, 4 / zb))}"/>')
        p0, p1 = P(-HW, FLY, zb), P(HW, FLY, zb); a(f'<path d="M{f(p0[0])},{f(p0[1])} L{f(p1[0])},{f(p1[1])}" stroke="#07080c" stroke-width="{f(max(1, 3 / zb))}"/>')
        # wall grime streaks
        if R.random() < .7:
            X = -HW if R.random() < .5 else HW; y0 = R.uniform(-300, 200); pa, pb = P(X, y0, (za + zb) / 2), P(X, y0 + R.uniform(200, 500), (za + zb) / 2)
            a(f'<path d="M{f(pa[0])},{f(pa[1])} L{f(pb[0])},{f(pb[1])}" stroke="#0a0c10" stroke-width="{f(max(1, R.uniform(6, 14) / zb))}" opacity=".5"/>')
        # hazard stripes along the floor edges (yellow/black blocks)
        for sd in (-1, 1):
            for j in range(2):
                zA, zB = za - (za - zb) * j / 2, za - (za - zb) * (j + 1) / 2
                quad(a, [P(sd * HW, FLY, zA), P(sd * (HW - 70), FLY, zA), P(sd * (HW - 70), FLY, zB), P(sd * HW, FLY, zB)], '#c8a018' if (i * 2 + j) % 2 else '#141414')
        # wainscot band + pipes
        for X, Y0, Y1, col in ((-HW, 260, 300, '#2a3040'), (HW, 260, 300, '#262c3a')):
            quad(a, [P(X, Y0, za), P(X, Y1, za), P(X, Y1, zb), P(X, Y0, zb)], col)
    # pipes and the cable tray as long lines (drawn over the slices)
    zn = max(zmin * 0.6, 0.6); zf = max(zs(ZDOOR), 0.3)
    for X, Y, wdt, col in ((-HW + 10, -720, 34, '#3a404c'), (-HW + 10, -650, 22, '#5a3a2a'), (HW - 10, -700, 28, '#3a404c'), (HW - 10, -600, 40, '#22262e')):
        pa, pb = P(X, Y, zf), P(X, Y, zn)
        a(f'<path d="M{f(pa[0])},{f(pa[1])} L{f(pb[0])},{f(pb[1])}" stroke="{OL}" stroke-width="{f(wdt / zn + 6)}" stroke-linecap="round"/>'
          f'<path d="M{f(pa[0])},{f(pa[1])} L{f(pb[0])},{f(pb[1])}" stroke="{col}" stroke-width="{f(wdt / zn)}" stroke-linecap="round"/>'
          f'<path d="M{f(pa[0])},{f(pa[1] - 2)} L{f(pb[0])},{f(pb[1] - wdt / zn * .3)}" stroke="#8a909c" stroke-width="{f(wdt / zn * .15)}" opacity=".35"/>')
        for zc in [z for z in slices if zs(z) > zmin][::3]:   # pipe brackets
            q = P(X, Y, zs(zc)); a(f'<rect x="{f(q[0] - 6 / zs(zc))}" y="{f(q[1] - wdt / zs(zc))}" width="{f(12 / zs(zc))}" height="{f(wdt * 2 / zs(zc))}" fill="#14161c"/>')
    # cell doors on the right wall
    for zc, num in ((3.1, '096'), (5.2, '094'), (7.3, '092'), (9.4, '090')):
        zz = zs(zc); zz2 = zs(zc + 0.7)
        if zz < zmin: continue
        quad(a, [P(HW, -420, zz2), P(HW, FLY, zz2), P(HW, FLY, zz), P(HW, -420, zz)], 'url(#steelD)', max(1, 5 / zz))
        c = P(HW, -480, (zz + zz2) / 2); a(f'<rect x="{f(c[0] - 70 / zz)}" y="{f(c[1] - 22 / zz)}" width="{f(110 / zz)}" height="{f(40 / zz)}" fill="#c8c4b8" stroke="{OL}" stroke-width="{f(max(1, 3 / zz))}"/>'
                                           f'<text x="{f(c[0] - 15 / zz)}" y="{f(c[1] + 10 / zz)}" text-anchor="middle" font-family="Anton" font-size="{f(30 / zz)}" fill="#1a1a1a">{num}</text>')
        if num == '096':   # its cell: the door hangs open, black inside
            quad(a, [P(HW, -420, zz2), P(HW, FLY, zz2), P(HW - 330, FLY, zz2 - 0.35), P(HW - 330, -420, zz2 - 0.35)], 'url(#steelG)', max(1, 5 / zz))
            quad(a, [P(HW, -410, zz2 - 0.02), P(HW, FLY - 10, zz2 - 0.02), P(HW, FLY - 10, zz + 0.04), P(HW, -410, zz + 0.04)], '#000')
    # debris: papers, a fallen chair, a cart, hanging cables, a puddle
    for _ in range(26):
        zc = R.uniform(1.0, ZDOOR - 0.5); zz = zs(zc)
        if zz < zmin: continue
        X = R.uniform(-HW + 80, HW - 80); w = R.uniform(40, 70); q = [P(X, FLY, zz), P(X + w, FLY, zz - 0.02), P(X + w * .9, FLY, zz - 0.12), P(X - 6, FLY, zz - 0.1)]
        quad(a, q, R.choice(['#8a8a80', '#6a6c70', '#9a8a6a']), 0, 'opacity=".55"')
    for zc, X in ((4.3, -330), (6.6, 300)):
        zz = zs(zc)
        if zz < zmin: continue
        s = 1 / zz; c = P(X, FLY, zz)
        if X < 0:   # chair on its side
            a(f'<g transform="translate({f(c[0])},{f(c[1])}) scale({f(s)})"><path d="M-90,-10 L60,-10 L60,-40 L-90,-40 Z M60,-40 L120,-180 L100,-188 L40,-50" fill="#2a2e36" stroke="{OL}" stroke-width="6"/>'
              f'<path d="M-80,-40 L-110,-120 M50,-40 L20,-120" stroke="#3a3e48" stroke-width="10"/><ellipse cx="0" cy="0" rx="130" ry="14" fill="#000" opacity=".4"/></g>')
        else:       # a medical cart, a tray of instruments, a clipboard
            a(f'<g transform="translate({f(c[0])},{f(c[1])}) scale({f(s)})"><ellipse cx="0" cy="0" rx="150" ry="16" fill="#000" opacity=".45"/><rect x="-110" y="-230" width="220" height="20" fill="#5a606c" stroke="{OL}" stroke-width="5"/>'
              f'<rect x="-110" y="-110" width="220" height="16" fill="#4a505c" stroke="{OL}" stroke-width="5"/><path d="M-100,-210 L-100,-20 M100,-210 L100,-20" stroke="#3a3e48" stroke-width="10"/>'
              f'<circle cx="-100" cy="-12" r="12" fill="#14161c"/><circle cx="100" cy="-12" r="12" fill="#14161c"/><rect x="-60" y="-262" width="90" height="32" fill="#c8ccd4" stroke="{OL}" stroke-width="4"/><path d="M40,-232 L90,-270" stroke="#9aa0aa" stroke-width="5"/></g>')
    for zc, X in ((5.6, -120), (8.9, 160)):   # cables hanging from a broken ceiling panel
        zz = zs(zc)
        if zz < zmin: continue
        p0 = P(X, CLY, zz); p1 = P(X + 30, -380, zz); p2 = P(X - 40, -300, zz)
        a(f'<path d="M{f(p0[0])},{f(p0[1])} Q{f(p0[0] + 30 / zz)},{f((p0[1] + p1[1]) / 2)} {f(p1[0])},{f(p1[1])} M{f(p0[0] + 10 / zz)},{f(p0[1])} Q{f(p0[0] - 30 / zz)},{f((p0[1] + p2[1]) / 2)} {f(p2[0])},{f(p2[1])}" stroke="#0a0a0c" stroke-width="{f(max(1, 9 / zz))}" fill="none"/>')
        sp = P(X + 30, -380, zz); a(f'<circle cx="{f(sp[0])}" cy="{f(sp[1])}" r="{f(6 / zz)}" fill="#ffd27a"/>')
    zz = zs(2.6)
    if zz > zmin:   # a puddle reflecting the lights
        c = P(120, FLY, zz); a(f'<ellipse cx="{f(c[0])}" cy="{f(c[1])}" rx="{f(260 / zz)}" ry="{f(40 / zz)}" fill="#1a1e28" stroke="#2a3040" stroke-width="2"/><ellipse cx="{f(c[0] - 30 / zz)}" cy="{f(c[1])}" rx="{f(60 / zz)}" ry="{f(8 / zz)}" fill="#ff3a22" opacity=".5"/>')
    # the security mirror's bracket (the mirror itself is a live item)
    zz = zs(ZMIR)
    if zz > zmin:
        c = P(HW - 150, CLY + 200, zz); r = 120 / zz; GEO.setdefault('mirror', {})[str(dz)] = [round(c[0], 1), round(c[1], 1), round(r, 1)]
        b0 = P(HW, CLY + 120, zz); a(f'<path d="M{f(b0[0])},{f(b0[1])} L{f(c[0] + r * .6)},{f(c[1] - r * .6)}" stroke="#2a2e36" stroke-width="{f(14 / zz)}"/>')
        a(f'<circle cx="{f(c[0])}" cy="{f(c[1])}" r="{f(r + 10 / zz)}" fill="#14161c" stroke="{OL}" stroke-width="{f(5 / zz)}"/>')
    # the ten emergency lights: caged red bulbs on the ceiling, red pools, stencilled numbers on the left wall
    for k, zc in enumerate(ZL):
        zz = zs(zc); n = (10 - k) if rev else (k + 1)
        if zz < zmin: continue
        s = 1 / zz; c = P(0, CLY + 40, zz)
        a(f'<ellipse cx="{f(c[0])}" cy="{f(P(0, FLY, zz)[1])}" rx="{f(520 * s)}" ry="{f(110 * s)}" fill="url(#redL)" opacity=".75"/>')
        for X in (-HW, HW):
            w0 = P(X, -300, zz); a(f'<ellipse cx="{f(w0[0])}" cy="{f(w0[1])}" rx="{f(160 * s)}" ry="{f(620 * s)}" fill="url(#redL)" opacity=".45"/>')
        a(f'<circle cx="{f(c[0])}" cy="{f(c[1] + 30 * s)}" r="{f(230 * s)}" fill="url(#redL)" opacity=".8"/>')
        a(f'<g transform="translate({f(c[0])},{f(c[1])}) scale({f(s)})"><rect x="-60" y="-50" width="120" height="30" fill="#2a2e36" stroke="{OL}" stroke-width="5"/>'
          f'<path d="M-44,-20 C-50,40 50,40 44,-20 Z" fill="url(#redB)" stroke="{OL}" stroke-width="5"/><path d="M-30,-20 L-30,26 M0,-20 L0,34 M30,-20 L30,26 M-48,6 L48,6" stroke="{OL}" stroke-width="5"/></g>')
        GEO.setdefault('light', {}).setdefault(str(dz) + ('r' if rev else ''), {})[n] = [round(c[0], 1), round(c[1] + 30 * s, 1), round(s, 4)]
        pl = P(-HW, -120, zz); a(f'<g transform="translate({f(pl[0])},{f(pl[1])}) scale({f(s)})"><rect x="0" y="-90" width="150" height="180" fill="#d8d0b8" opacity=".85" stroke="{OL}" stroke-width="5" transform="skewY(-20)"/>'
                                f'<text x="75" y="58" text-anchor="middle" font-family="Anton" font-size="150" fill="#14141a" transform="skewY(-20)">{n}</text></g>')
    # fog in the distance + near darkness
    a(f'<rect x="0" y="{VP[1] - 500}" width="1080" height="1000" fill="url(#fogR)"/>')
    a('<rect width="1080" height="1920" fill="url(#vig)"/>')

def bg_corrA(d): corr(d, VER['A'])
def bg_corrB(d): corr(d, VER['B'])
def bg_corrC(d): corr(d, VER['C'])
def bg_corrD(d): corr(d, VER['D'])

# ---------------------------------------------------------------- a concrete wall (close-ups, the sign) and the floor
def wall(d, y_floor=1500, red=1.0):
    a = d.a; R = d.R
    a(f'<rect width="1080" height="{y_floor}" fill="url(#concG)"/>')
    for y in range(0, y_floor, 160):   # concrete blocks
        off = 0 if (y // 160) % 2 else 160
        a(f'<path d="M0,{y} L1080,{y}" stroke="#0a0c12" stroke-width="5"/>')
        for x in range(-off, 1080, 320): a(f'<path d="M{x},{y} L{x},{y + 160}" stroke="#0a0c12" stroke-width="5"/>')
        for _ in range(4):
            x = R.uniform(0, 1080); yy = y + R.uniform(20, 140); a(f'<circle cx="{f(x)}" cy="{f(yy)}" r="{f(R.uniform(2, 6))}" fill="#0e1118" opacity=".8"/>')
    for _ in range(9):   # cracks + water stains
        x = R.uniform(40, 1040); y = R.uniform(100, y_floor - 200); p = f'M{f(x)},{f(y)}'
        for _ in range(5): x += R.uniform(-30, 30); y += R.uniform(20, 60); p += f' L{f(x)},{f(y)}'
        a(f'<path d="{p}" stroke="#07080c" stroke-width="3" fill="none"/>')
    for _ in range(5):
        x = R.uniform(0, 1000); a(f'<path d="M{f(x)},0 L{f(x + 40)},0 L{f(x + 50)},{f(R.uniform(400, 900))} L{f(x - 6)},{f(R.uniform(300, 700))} Z" fill="#05060a" opacity=".35"/>')
    # pipes high on the wall, a conduit with a junction box
    a(f'<path d="M-20,180 L1100,180" stroke="{OL}" stroke-width="54"/><path d="M-20,180 L1100,180" stroke="#3a404c" stroke-width="44"/><path d="M-20,166 L1100,166" stroke="#8a909c" stroke-width="5" opacity=".4"/>')
    a(f'<path d="M-20,260 L1100,260" stroke="{OL}" stroke-width="30"/><path d="M-20,260 L1100,260" stroke="#5a3a2a" stroke-width="22"/>')
    for x in range(60, 1080, 240): a(f'<rect x="{x}" y="140" width="22" height="140" fill="#14161c" stroke="{OL}" stroke-width="3"/>')
    a(f'<path d="M900,260 L900,1500" stroke="{OL}" stroke-width="22"/><path d="M900,260 L900,1500" stroke="#4a505c" stroke-width="14"/><rect x="860" y="720" width="80" height="110" fill="#3a3e48" stroke="{OL}" stroke-width="5"/>')
    # wainscot + floor + hazard edge
    a(f'<rect y="{y_floor - 140}" width="1080" height="140" fill="#262c3a" stroke="{OL}" stroke-width="5"/>')
    a(f'<rect y="{y_floor}" width="1080" height="{1920 - y_floor}" fill="#111419"/>')
    for k in range(-6, 22): a(f'<path d="M{540 + k * 60},{y_floor} L{540 + (k - 9) * 200},1920" stroke="#0a0c10" stroke-width="4" opacity=".8"/>')
    for k in range(28): a(f'<path d="M{k * 40},{y_floor} L{k * 40 + 20},{y_floor} L{k * 40 + 6},{y_floor + 40} L{k * 40 - 14},{y_floor + 40} Z" fill="{"#c8a018" if k % 2 else "#141414"}"/>')
    for _ in range(14):
        x = R.uniform(0, 1080); y = R.uniform(y_floor + 60, 1900); a(f'<path d="M{f(x)},{f(y)} l{f(R.uniform(40, 90))},{f(R.uniform(-10, 10))} l{f(R.uniform(-10, 10))},{f(R.uniform(20, 40))} l{f(-R.uniform(40, 90))},6 Z" fill="#8a8a80" opacity=".35"/>')
    # red emergency light washing down from above
    a(f'<ellipse cx="300" cy="80" rx="700" ry="900" fill="url(#redL)" opacity="{f(.7 * red)}"/><ellipse cx="540" cy="{y_floor + 120}" rx="700" ry="200" fill="url(#redL)" opacity="{f(.35 * red)}"/>')
    a('<rect width="1080" height="1920" fill="url(#vig)"/>')

def bg_wall(d): wall(d)
def bg_sign(d): wall(d, 1700, 0.8)

def bg_cell(d):
    """the open cell door: SCP-096 on the plate, black inside, a red beacon above."""
    a = d.a; R = d.R; wall(d, 1600, 0.9)
    a(f'<rect x="260" y="520" width="560" height="1090" fill="#2a2e38" stroke="{OL}" stroke-width="8"/>')                 # frame
    a(f'<rect x="290" y="550" width="500" height="1060" fill="#000"/><ellipse cx="540" cy="1500" rx="220" ry="40" fill="#14080a"/>')
    a(f'<path d="M640,600 C620,800 660,1100 600,1500" stroke="#07070a" stroke-width="40" opacity=".6"/>')                   # deeper dark
    a(f'<path d="M790,550 L1010,470 L1010,1690 L790,1610 Z" fill="url(#steelG)" stroke="{OL}" stroke-width="8"/>')          # the heavy door, swung open
    a(f'<path d="M800,600 L1000,530 M800,1560 L1000,1630 M840,700 L840,1480" stroke="#1a1e26" stroke-width="6"/>')
    for y in (640, 1060, 1480): a(f'<rect x="790" y="{y}" width="26" height="70" fill="#5a606c" stroke="{OL}" stroke-width="4"/>')
    a(f'<rect x="870" y="760" width="80" height="120" fill="#0a0c10" stroke="{OL}" stroke-width="5" transform="skewY(-20 910 820)"/>')   # door window
    for k in range(5): a(f'<path d="M{880 + k * 14},{770 - k * 4} l0,110" stroke="#3a3e48" stroke-width="4" transform="skewY(-20 910 820)"/>')
    for k in range(4): a(f'<path d="M{860 + k * 30},{1100 - k * 10} l{40 + k * 6},{150 + k * 10}" stroke="#0a0c10" stroke-width="7"/>')   # scratches on the door
    # plates: number and class
    a(f'<rect x="380" y="400" width="320" height="96" rx="6" fill="#d8d4c8" stroke="{OL}" stroke-width="6"/><text x="540" y="476" text-anchor="middle" font-family="Anton" font-size="72" fill="#14141a" letter-spacing="4">SCP-096</text>')
    a(f'<rect x="300" y="1240" width="150" height="56" fill="#0a0a0e" stroke="#ff3a2a" stroke-width="4"/><text x="375" y="1282" text-anchor="middle" font-family="Anton" font-size="34" fill="#ff3a2a" letter-spacing="3">KETER</text>')
    a(f'<rect x="230" y="500" width="40" height="1110" fill="url(#hazard)" stroke="{OL}" stroke-width="5"/><rect x="810" y="500" width="40" height="1110" fill="url(#hazard)" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M360,1610 L330,1640 M720,1610 L760,1650" stroke="#2a2e38" stroke-width="8"/>')
    a(f'<rect x="80" y="1660" width="160" height="110" fill="#c8c4b8" opacity=".55" transform="rotate(-12 160 1710)"/>')    # a fallen clipboard page
    for y in range(1680, 1760, 16): a(f'<path d="M100,{y} l110,-20" stroke="#5a5a52" stroke-width="3" opacity=".6"/>')
    a('<rect width="1080" height="1920" fill="url(#vig)"/>')

def bg_exit(d):
    """the exit door up close: push bar, EXIT sign, daylight at the edges."""
    a = d.a; wall(d, 1650, 0.6)
    a(f'<rect x="170" y="420" width="740" height="1240" fill="#2a2e38" stroke="{OL}" stroke-width="10"/>')
    a(f'<rect x="210" y="460" width="660" height="1200" fill="#fff8e8"/>')   # daylight in the gaps
    for x0 in (214, 542):
        a(f'<rect x="{x0}" y="464" width="324" height="1192" fill="url(#steelG)" stroke="{OL}" stroke-width="7"/>')
        a(f'<rect x="{x0 + 40}" y="540" width="244" height="300" fill="#1a1e26" stroke="{OL}" stroke-width="5"/><rect x="{x0 + 56}" y="556" width="212" height="268" fill="#9aa4b4" opacity=".25"/>')
    a(f'<rect x="240" y="1080" width="600" height="56" rx="10" fill="#9aa0aa" stroke="{OL}" stroke-width="7"/><rect x="250" y="1088" width="580" height="12" fill="#fff" opacity=".35"/>')
    a(f'<text x="540" y="1290" text-anchor="middle" font-family="Anton" font-size="62" fill="#c8a018" stroke="{OL}" stroke-width="4" paint-order="stroke" letter-spacing="6">EMERGENCY EXIT</text>')
    a(f'<text x="540" y="1350" text-anchor="middle" font-family="Anton" font-size="36" fill="#c8a018" letter-spacing="4">PUSH BAR. ALARM WILL SOUND.</text>')
    a('<ellipse cx="540" cy="1660" rx="560" ry="90" fill="url(#dayL)" opacity=".9"/>')
    a(f'<ellipse cx="540" cy="300" rx="420" ry="200" fill="url(#grnL)"/><rect x="380" y="240" width="320" height="120" rx="10" fill="#0a2a14" stroke="#7affa0" stroke-width="6"/>'
      f'<text x="540" y="338" text-anchor="middle" font-family="Anton" font-size="96" fill="#9affb8" letter-spacing="8">EXIT</text>')
    a('<rect width="1080" height="1920" fill="url(#vig)" opacity=".7"/>')

def bg_day(d):
    """outside at dawn: an overcast sky, pines, a chain-link fence with razor wire, the grey facility wall and its open door."""
    a = d.a; R = d.R
    a('<rect width="1080" height="1920" fill="url(#skyDawn)"/>')
    a('<ellipse cx="760" cy="900" rx="520" ry="260" fill="#fff6e4" opacity=".55"/>')
    for k in range(5):   # cloud bands
        y = 200 + k * 140; a(f'<path d="M-50,{y} C200,{y - 50} 500,{y + 30} 800,{y - 20} S1100,{y + 20} 1150,{y} L1150,{y + 60} L-50,{y + 60} Z" fill="#7a8aa4" opacity="{f(.25 - k * .03)}"/>')
    for k in range(26):   # far pines
        x = -40 + k * 46 + R.uniform(-10, 10); h = R.uniform(260, 420)
        a(f'<path d="M{f(x)},1180 L{f(x + 28)},{f(1180 - h)} L{f(x + 56)},1180 Z" fill="#3a4a4e" opacity=".8"/>')
    a('<rect y="1150" width="1080" height="770" fill="url(#yardG)"/>')
    for k in range(10): a(f'<path d="M{k * 120 - 60},1920 L{540 + (k - 4.5) * 30},1150" stroke="#4a4e52" stroke-width="3" opacity=".6"/>')
    # chain-link fence + razor wire
    a('<rect y="880" width="1080" height="300" fill="#2a2e32" opacity=".0"/>')
    for x in range(0, 1100, 150): a(f'<rect x="{x - 7}" y="860" width="14" height="320" fill="#3a3e44" stroke="{OL}" stroke-width="4"/>')
    for k in range(-10, 40): a(f'<path d="M{k * 30},880 l300,300 M{k * 30 + 300},880 l-300,300" stroke="#5a5e64" stroke-width="2" opacity=".55"/>')
    a(f'<path d="M0,880 L1080,880" stroke="#3a3e44" stroke-width="8"/>')
    for k in range(40): a(f'<ellipse cx="{k * 28}" cy="850" rx="16" ry="22" fill="none" stroke="#4a4e54" stroke-width="3"/>')
    # the facility wall on the left, the door you came out of, open and black inside
    a(f'<path d="M-20,200 L380,320 L380,1320 L-20,1500 Z" fill="url(#concDay)" stroke="{OL}" stroke-width="8"/>')
    for y in range(320, 1400, 120): a(f'<path d="M-20,{y - 100} L380,{y + 20 - (y - 320) * 0}" stroke="#6a6e76" stroke-width="3" opacity=".5"/>')
    a(f'<path d="M120,620 L320,660 L320,1340 L120,1400 Z" fill="#000" stroke="{OL}" stroke-width="6"/>')
    a(f'<path d="M320,660 L440,600 L440,1380 L320,1340 Z" fill="url(#steelG)" stroke="{OL}" stroke-width="6"/>')
    a(f'<rect x="150" y="540" width="140" height="56" rx="6" fill="#0a2a14" stroke="#7affa0" stroke-width="4"/><text x="220" y="584" text-anchor="middle" font-family="Anton" font-size="42" fill="#9affb8">EXIT</text>')
    a(f'<path d="M-20,1500 L380,1320 L1100,1320" stroke="#2a2e32" stroke-width="6" fill="none" opacity=".6"/>')
    for _ in range(40): a(f'<circle cx="{f(R.uniform(0, 1080))}" cy="{f(R.uniform(1200, 1900))}" r="{f(R.uniform(2, 5))}" fill="#2a2e32" opacity=".6"/>')   # gravel
    a('<rect width="1080" height="1920" fill="url(#vig)" opacity=".45"/>')

def bg_back(d):
    """from the yard, looking back through the open door into the dark corridor (lights 10 -> 1 recede)."""
    a = d.a; dd = type(d)(5); corr(dd, -0.4, rev=True)
    a(f'<g transform="translate(540 1000) scale(.62) translate(-540 -840)">' + ''.join(dd.O) + '</g>')
    # rescale the light positions recorded for the reversed corridor
    L = GEO['light'].pop('-0.4r'); GEO['light']['back'] = {n: [round(540 + (x - 540) * .62, 1), round(1000 + (y - 840) * .62, 1), round(s * .62, 4)] for n, (x, y, s) in L.items()}
    # the wall around the door opening, in daylight
    a(f'<path d="M0,0 L1080,0 L1080,1920 L0,1920 Z M250,460 L250,1600 L830,1600 L830,460 Z" fill="url(#concDay)" fill-rule="evenodd" stroke="{OL}" stroke-width="8"/>')
    a(f'<rect x="230" y="440" width="620" height="1180" fill="none" stroke="#3a3e44" stroke-width="40"/><rect x="210" y="420" width="660" height="1220" fill="none" stroke="{OL}" stroke-width="6"/>')
    for y in range(120, 1920, 200): a(f'<path d="M0,{y} L230,{y} M850,{y} L1080,{y}" stroke="#6a6e76" stroke-width="4" opacity=".5"/>')
    a(f'<path d="M830,460 L1040,380 L1040,1700 L830,1600 Z" fill="url(#steelG)" stroke="{OL}" stroke-width="8"/>')
    a(f'<rect x="400" y="280" width="280" height="100" rx="8" fill="#0a2a14" stroke="#7affa0" stroke-width="5"/><text x="540" y="360" text-anchor="middle" font-family="Anton" font-size="80" fill="#9affb8" letter-spacing="6">EXIT</text>')
    a('<path d="M0,1600 L1080,1600 L1080,1920 L0,1920 Z" fill="url(#yardG)"/><path d="M0,1600 L1080,1600" stroke="#2a2e32" stroke-width="6"/>')
    a('<ellipse cx="540" cy="1640" rx="360" ry="40" fill="#000" opacity=".35"/>')
    a('<rect width="1080" height="1920" fill="url(#vig)" opacity=".5"/>')

def save_geo():
    json.dump(GEO, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'layers', 'geo.json'), 'w'))
