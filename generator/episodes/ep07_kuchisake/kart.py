#!/usr/bin/env python3
"""ep07 shared drawing kit: SVG helpers, the night street (one consistent street for every street shot),
Ren (16, black gakuran, messy black hair) and the woman (long black hair, long red coat, white surgical mask,
rusty scissors). Bold ink-outline cartoon + warm vintage look, same family as ep06."""
import math, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "#120c08"
W, H = 1080, 1920

def pts(p): return " ".join(f"{x:.1f},{y:.1f}" for x, y in p)
def P(d, fill, sw=6, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{OUT}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def F(d, fill, extra=""):
    return f'<path d="{d}" fill="{fill}" {extra}/>'
def L(d, col, w, extra=""):
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def T(x, y, txt, size, col, fam="Anton", anchor="middle", extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="font-family:{fam};font-size:{size}px" fill="{col}" {extra}>{txt}</text>'
def Q(p, fill, sw=0, extra=""):
    st = f' stroke="{OUT}" stroke-width="{sw}" stroke-linejoin="round"' if sw else ""
    return f'<polygon points="{pts(p)}" fill="{fill}"{st} {extra}/>'

DEFS = """<defs>
<filter id="grit" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/>
 <feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.2 .62"/></filter>
<filter id="stain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".008 .02" numOctaves="4" seed="7"/>
 <feColorMatrix values="0 0 0 0 .08  0 0 0 0 .05  0 0 0 0 .03  0 0 0 1.5 -.7"/></filter>
<filter id="paper" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".02 .05" numOctaves="3" seed="11"/>
 <feColorMatrix values="0 0 0 0 .45  0 0 0 0 .38  0 0 0 0 .25  0 0 0 .8 -.35"/></filter>
<filter id="bl4" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="bl8" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter>
<filter id="bl18" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>
<filter id="bl30" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"/></filter>
<filter id="bl60" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="60"/></filter>
<filter id="pencil" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="5"/>
 <feDisplacementMap in="SourceGraphic" scale="7"/></filter>
<filter id="frost" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".06" numOctaves="2" seed="9"/>
 <feDisplacementMap in="SourceGraphic" scale="34"/><feGaussianBlur stdDeviation="9"/></filter>
<radialGradient id="sod" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe2a0" stop-opacity=".75"/>
 <stop offset=".45" stop-color="#ffc870" stop-opacity=".22"/><stop offset="1" stop-color="#ffc870" stop-opacity="0"/></radialGradient>
<radialGradient id="vmg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#cfefff" stop-opacity=".55"/>
 <stop offset=".5" stop-color="#9fd8ff" stop-opacity=".14"/><stop offset="1" stop-color="#9fd8ff" stop-opacity="0"/></radialGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05070f"/><stop offset="1" stop-color="#1a2440"/></linearGradient>
<linearGradient id="road" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#101218"/><stop offset="1" stop-color="#2a2c32"/></linearGradient>
<linearGradient id="cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe0a0" stop-opacity=".42"/><stop offset="1" stop-color="#ffd080" stop-opacity=".05"/></linearGradient>
<pattern id="hatchR" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
 <line x1="0" y1="0" x2="0" y2="14" stroke="#c4262a" stroke-width="5" opacity=".75"/></pattern>
<pattern id="hatchG" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(-40)">
 <line x1="0" y1="0" x2="0" y2="12" stroke="#4a4b55" stroke-width="3.5" opacity=".7"/></pattern>
<pattern id="hatchK" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(30)">
 <line x1="0" y1="0" x2="0" y2="9" stroke="#2a2a32" stroke-width="5" opacity=".9"/></pattern>
</defs>"""

def svg(name, body, w=W, h=H):
    os.makedirs(os.path.join(HERE, "art"), exist_ok=True)
    open(os.path.join(HERE, f"art/{name}.svg"), "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{DEFS}{body}</svg>')

# =============================================================================== THE STREET
# One narrow residential street, drawn in true perspective so every street shot agrees:
# block walls both sides, two-storey houses behind, utility poles + wires, ONE streetlight (right, z=4.6),
# a glowing vending machine (left, z 2.5-3.1), a manhole. Camera eye height 1.6 m.
class Cam:
    def __init__(s, f=600, hz=880, cx=540): s.f, s.hz, s.cx = f, hz, cx
    def p(s, X, Y, z): return (s.cx + X * s.f / z, s.hz - (Y - 1.6) * s.f / z)
    def quad(s, a, b, c, d): return [s.p(*a), s.p(*b), s.p(*c), s.p(*d)]

LAMP = (2.05, 4.6)            # streetlight pole (X, z); the lamp head hangs over X=1.2
WALLX, WALLH = 1.9, 1.9

def street(cam=None, lamp=True, zmin=1.0, seed=3):
    c = cam or Cam(); r = random.Random(seed); s = []
    s.append('<rect width="1080" height="1920" fill="url(#sky)"/>')
    for _ in range(40):
        s.append(f'<circle cx="{r.uniform(0,1080):.0f}" cy="{r.uniform(0,c.hz-200):.0f}" r="{r.choice((1.5,2,2.5))}" fill="#dfe6ff" opacity="{r.uniform(.2,.7):.2f}"/>')
    # far end: a T-junction house across the street
    Z = 17
    s.append(Q(c.quad((-6, 0, Z), (6, 0, Z), (6, 6, Z), (-6, 6, Z)), "#151a28"))
    s.append(Q([c.p(-6, 6, Z), c.p(0, 8, Z), c.p(6, 6, Z)], "#0e121c"))
    s.append(Q(c.quad((.6, 3.2, Z), (1.4, 3.2, Z), (1.4, 4.2, Z), (.6, 4.2, Z)), "#e8b35a", 0, 'opacity=".8"'))
    # houses behind the walls (upper floors visible), dark tiled roofs
    for side in (-1, 1):
        X = side * 3.1
        segs = [(1.0, 3.6), (3.8, 7.0), (7.2, 10.6), (10.8, 17)]
        for k, (za, zb) in enumerate(segs):
            if zb < zmin: continue
            col = ("#1c2232", "#222839")[k % 2]
            s.append(Q(c.quad((X, 0, za), (X, 0, zb), (X, 5.6, zb), (X, 5.6, za)), col))
            s.append(Q(c.quad((X, 5.6, za), (X, 5.6, zb), (X + side * 3, 7.6, zb), (X + side * 3, 7.6, za)), "#0d1018"))
            s.append(L(f"M{pts([c.p(X, 5.6, za), c.p(X, 5.6, zb)])}", "#05070c", 5))
            for j in range(1, 7):   # roof tile ridges
                t = j / 7
                s.append(L(f"M{pts([c.p(X + side * 3 * t, 5.6 + 2 * t, za), c.p(X + side * 3 * t, 5.6 + 2 * t, zb)])}", "#1c2130", 2))
            for wz in (za + (zb - za) * .25, za + (zb - za) * .62):   # upper windows: mostly dark, a few warm
                lit = r.random() < .3
                wq = c.quad((X, 3.2, wz), (X, 3.2, wz + .9), (X, 4.4, wz + .9), (X, 4.4, wz))
                s.append(Q(wq, "#e9b864" if lit else "#0b0e16", 3))
                if lit:
                    cx_, cy_ = sum(p[0] for p in wq) / 4, sum(p[1] for p in wq) / 4
                    s.append(f'<ellipse cx="{cx_:.0f}" cy="{cy_:.0f}" rx="{abs(wq[1][0]-wq[0][0])*1.4+20:.0f}" ry="{abs(wq[3][1]-wq[0][1])*1.2+16:.0f}" fill="#ffcf7a" opacity=".18" filter="url(#bl18)"/>')
    # road
    s.append(Q(c.quad((-WALLX, 0, zmin * .9), (WALLX, 0, zmin * .9), (WALLX, 0, 17), (-WALLX, 0, 17)), "url(#road)"))
    for side in (-1, 1):   # white edge lines
        s.append(Q(c.quad((side * 1.55, 0, zmin * .9), (side * 1.67, 0, zmin * .9), (side * 1.67, 0, 17), (side * 1.55, 0, 17)), "#c8c6c0", 0, 'opacity=".75"'))
    for _ in range(26):   # cracks / patches
        X, z = r.uniform(-1.6, 1.6), r.uniform(zmin, 12)
        a, b = c.p(X, 0, z), c.p(X + r.uniform(-.4, .4), 0, z + r.uniform(.2, .8))
        s.append(L(f"M{a[0]:.0f},{a[1]:.0f} L{b[0]:.0f},{b[1]:.0f}", "#0c0d10", 3, 'opacity=".7"'))
    mx, my = c.p(.45, 0, 2.6); mr = .32 * c.f / 2.6
    s.append(f'<ellipse cx="{mx:.0f}" cy="{my:.0f}" rx="{mr:.0f}" ry="{mr*1.6/2.6:.0f}" fill="#24262a" stroke="#0c0c0e" stroke-width="5"/>')
    s.append(f'<ellipse cx="{mx:.0f}" cy="{my:.0f}" rx="{mr*.7:.0f}" ry="{mr*1.1/2.6:.0f}" fill="none" stroke="#3a3c40" stroke-width="3"/>')
    # concrete block walls
    for side in (-1, 1):
        X = side * WALLX
        s.append(Q(c.quad((X, 0, zmin * .9), (X, 0, 17), (X, WALLH, 17), (X, WALLH, zmin * .9)), "#53565c" if side < 0 else "#4a4d54", 4))
        for j in range(1, 10):   # block courses
            y = WALLH * j / 10
            s.append(L(f"M{pts([c.p(X, y, zmin * .9), c.p(X, y, 17)])}", "#33363c", 2.5))
        z = zmin * .9; k = 0
        while z < 17:
            for j in range(10):
                zz = z + (.2 if j % 2 else 0)
                a, b = c.p(X, WALLH * j / 10, zz), c.p(X, WALLH * (j + 1) / 10, zz)
                s.append(L(f"M{a[0]:.0f},{a[1]:.0f} L{b[0]:.0f},{b[1]:.0f}", "#33363c", 2))
            z += .4; k += 1
        s.append(Q(c.quad((X, WALLH, zmin * .9), (X, WALLH, 17), (X, WALLH + .12, 17), (X, WALLH + .12, zmin * .9)), "#6a6d74", 3))
        s.append(Q(c.quad((X, 0, zmin * .9), (X, 0, 17), (X, WALLH, 17), (X, WALLH, zmin * .9)), "#000", 0, 'filter="url(#stain)" opacity=".5"'))
    # vending machine (left, against the wall)
    vf, za, zb, vh = -1.45, 2.5, 3.1, 1.85
    s.append(Q(c.quad((-WALLX, 0, za), (vf, 0, za), (vf, vh, za), (-WALLX, vh, za)), "#c8ccd2", 5))      # side
    s.append(Q(c.quad((vf, 0, za), (vf, 0, zb), (vf, vh, zb), (vf, vh, za)), "#e8f2f8", 5))               # front
    s.append(Q(c.quad((vf, vh * .42, za + .04), (vf, vh * .42, zb - .04), (vf, vh * .95, zb - .04), (vf, vh * .95, za + .04)), "#f6fcff", 3))
    cols = ["#d8262a", "#2a6ad8", "#f2c42a", "#2aa04a", "#f27a1a", "#1a1a1a", "#e8e8e8"]
    for row in range(3):
        y0 = vh * (.5 + row * .14)
        for k in range(6):
            z0 = za + .06 + k * (zb - za - .12) / 6
            q = c.quad((vf, y0, z0 + .015), (vf, y0, z0 + .07), (vf, y0 + .1, z0 + .07), (vf, y0 + .1, z0 + .015))
            s.append(Q(q, cols[(row * 3 + k) % len(cols)], 2))
    s.append(Q(c.quad((vf, .18, za + .1), (vf, .18, zb - .1), (vf, .36, zb - .1), (vf, .36, za + .1)), "#15181c", 3))
    # utility poles + wires
    poles = [(-2.1, 2.1), (-2.1, 6.2), (-2.1, 11), (LAMP[0], LAMP[1]), (2.05, 9.4), (2.05, 15)]
    tops = []
    for X, z in poles:
        if z < zmin * .8: continue
        w = .16
        q = c.quad((X - w, 0, z), (X + w, 0, z), (X + w * .8, 10, z), (X - w * .8, 10, z))
        s.append(Q(q, "#77746c", 4))
        s.append(Q(c.quad((X + w * .2, 0, z), (X + w, 0, z), (X + w * .8, 10, z), (X + w * .1, 10, z)), "#4e4b46"))
        a, b = c.p(X - .8, 8.4, z), c.p(X + .8, 8.4, z)
        s.append(L(f"M{a[0]:.0f},{a[1]:.0f} L{b[0]:.0f},{b[1]:.0f}", "#3a3834", max(4, 30 / z)))
        tops.append((X, z))
    for side in (-1, 1):
        ps = [t for t in tops if (t[0] < 0) == (side < 0)]
        ps.sort(key=lambda t: t[1])
        for (x1, z1), (x2, z2) in zip(ps, ps[1:]):
            for dx, h in ((-.7, 8.4), (.7, 8.4), (0, 7.6)):
                a, b = c.p(x1 + dx, h, z1), c.p(x2 + dx, h, z2)
                m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 30)
                s.append(L(f"M{a[0]:.0f},{a[1]:.0f} Q{m[0]:.0f},{m[1]:.0f} {b[0]:.0f},{b[1]:.0f}", "#05060a", 3))
    for (x1, z1), (x2, z2) in (((-2.1, 2.1), (2.05, 4.6)), ((-2.1, 6.2), (2.05, 9.4))):   # wires across the street
        a, b = c.p(x1, 8.0, z1), c.p(x2, 8.0, z2)
        s.append(L(f"M{a[0]:.0f},{a[1]:.0f} Q{(a[0]+b[0])/2:.0f},{(a[1]+b[1])/2+50:.0f} {b[0]:.0f},{b[1]:.0f}", "#05060a", 3))
    # the streetlight arm + head
    X, z = LAMP
    a, b = c.p(X, 5.6, z), c.p(1.15, 5.75, z)
    s.append(L(f"M{a[0]:.0f},{a[1]:.0f} Q{(a[0]+b[0])/2:.0f},{b[1]-24:.0f} {b[0]:.0f},{b[1]:.0f}", "#3a3834", 9))
    hx, hy = b
    s.append(P(f"M{hx-34},{hy-6} L{hx+20},{hy-12} L{hx+26},{hy+6} L{hx-30},{hy+12} Z", "#2a2a2a", 4))
    s.append(F(f"M{hx-26},{hy+8} L{hx+20},{hy+3} L{hx+16},{hy+12} L{hx-22},{hy+16} Z", "#fff3c8" if lamp else "#5a5850"))
    # darkness falloff + grime
    s.append('<rect width="1080" height="1920" filter="url(#stain)" opacity=".35"/>')
    return "".join(s)

def lamp_glow(cam=None, strength=1.0, mirror=False):
    """Sodium light from the street's one lamp: halo, cone, ground pool (+ the vending machine's cold spill)."""
    c = cam or Cam(); s = []
    hx, hy = c.p(1.15, 5.75, LAMP[1])
    g0, g1 = c.p(.2, 0, LAMP[1] - .7), c.p(.9, 0, LAMP[1] + .7)
    gx, gy = c.p(.55, 0, LAMP[1])
    gr = 1.5 * c.f / LAMP[1]
    s.append(f'<polygon points="{pts([(hx-14,hy+10),(hx+14,hy+6),(gx+gr,gy),(gx-gr,gy)])}" fill="url(#cone)" filter="url(#bl18)" opacity="{.9*strength:.2f}"/>')
    s.append(f'<ellipse cx="{gx:.0f}" cy="{gy:.0f}" rx="{gr:.0f}" ry="{gr*.32:.0f}" fill="url(#sod)" opacity="{strength:.2f}"/>')
    s.append(f'<circle cx="{hx:.0f}" cy="{hy+8:.0f}" r="90" fill="url(#sod)" opacity="{strength:.2f}"/>')
    s.append(f'<circle cx="{hx:.0f}" cy="{hy+8:.0f}" r="22" fill="#fff6d8" opacity="{.8*strength:.2f}" filter="url(#bl8)"/>')
    vx, vy = c.p(-1.45, .9, 2.8); vg = c.p(-1.0, 0, 2.8)
    s.append(f'<ellipse cx="{vx:.0f}" cy="{vy:.0f}" rx="{.9*c.f/2.8:.0f}" ry="{1.3*c.f/2.8:.0f}" fill="url(#vmg)"/>')
    s.append(f'<ellipse cx="{vg[0]:.0f}" cy="{vg[1]:.0f}" rx="{1.1*c.f/2.8:.0f}" ry="{.3*c.f/2.8:.0f}" fill="url(#vmg)"/>')
    return "".join(s)

def vignette(op=.85):
    return (f'<radialGradient id="vg" cx=".5" cy=".46" r=".75"><stop offset=".45" stop-color="#000" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="#000" stop-opacity="{op}"/></radialGradient><rect width="1080" height="1920" fill="url(#vg)"/>')

def mirror(body): return f'<g transform="translate(1080,0) scale(-1,1)">{body}</g>'

# =============================================================================== THE WOMAN
SK_W, SK_WS = "#efe7de", "#cdbfb2"
HAIR, HAIR_S = "#0c0a10", "#2a2c40"
COAT, COAT_S, COAT_H = "#a8161c", "#6c0a10", "#cc3a2c"
MASK, MASK_S = "#f4f6f4", "#cfd6d4"

def scissors(x, y, s=1.0, rot=0, open_=6, sw=5):
    """Old rusty dressmaker's scissors, pivot at (x,y), blades pointing along +y before rotation."""
    q = []
    for sx in (-1, 1):
        a = sx * open_
        q.append(f'<g transform="rotate({a})">'
                 + P(f"M{-sx*2},-6 C{sx*14},20 {sx*12},120 {sx*3},210 C{-sx*2},214 {-sx*6},212 {-sx*7},200 C{-sx*6},120 {-sx*8},40 {-sx*8},-4 Z", "#b9bdc2", sw)
                 + F(f"M{sx*4},20 C{sx*10},80 {sx*8},150 {sx*3},200 L{sx*1},198 C{sx*4},150 {sx*5},80 {sx*1},20 Z", "#eef2f6", 'opacity=".7"')
                 + "".join(f'<circle cx="{sx*r_:.0f}" cy="{yy}" r="{rr}" fill="#8a4a22" opacity=".8"/>' for r_, yy, rr in ((3, 60, 5), (5, 120, 3.5), (2, 150, 4), (6, 34, 3)))
                 + P(f"M{-sx*4},-4 C{-sx*6},-24 {-sx*16},-36 {-sx*24},-44", "none", sw)
                 + f'<ellipse cx="{-sx*30}" cy="-66" rx="24" ry="30" fill="none" stroke="{OUT}" stroke-width="{16+sw}"/>'
                 + f'<ellipse cx="{-sx*30}" cy="-66" rx="24" ry="30" fill="none" stroke="#3a3836" stroke-width="16"/>'
                 + f'<ellipse cx="{-sx*30}" cy="-66" rx="24" ry="30" fill="none" stroke="#8a4a22" stroke-width="4" stroke-dasharray="10 14" opacity=".8"/>'
                 + '</g>')
    q.append(f'<circle cx="0" cy="0" r="9" fill="#6a6a6e" stroke="{OUT}" stroke-width="{sw*.7:.1f}"/><circle cx="0" cy="0" r="3" fill="#222"/>')
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{"".join(q)}</g>'

def woman_full(x, y, s, sc=True, look=0, mask=True):
    """The woman, full length. Local units: 1000 tall, feet at (0,0). Outline stays ~6 px on screen."""
    sw = 6 / s; o = []
    o.append(f'<ellipse cx="0" cy="0" rx="190" ry="22" fill="#000" opacity=".55"/>')
    o.append(P("M-70,-1000 C-30,-1012 30,-1012 70,-1000 C96,-960 104,-860 100,-760 L96,-600 C40,-586 -40,-586 -96,-600 L-100,-760 C-104,-860 -96,-960 -70,-1000 Z", HAIR, sw))   # hair (back)
    for sx in (-1, 1):   # legs + shoes
        o.append(P(f"M{sx*12},-200 L{sx*46},-200 L{sx*42},-30 L{sx*16},-30 Z", "#1a1418", sw))
        o.append(P(f"M{sx*12},-36 L{sx*48},-36 C{sx*60},-24 {sx*62},-6 {sx*50},0 L{sx*10},0 Z", "#0a0808", sw))
    # coat
    coat = ("M0,-826 C-50,-826 -96,-818 -112,-796 C-124,-700 -112,-620 -92,-560 C-112,-420 -140,-300 -156,-176 "
            "L156,-176 C140,-300 112,-420 92,-560 C112,-620 124,-700 112,-796 C96,-818 50,-826 0,-826 Z")
    o.append(P(coat, COAT, sw))
    o.append(F("M40,-820 C100,-810 118,-700 100,-560 C120,-420 146,-300 156,-176 L70,-176 C80,-320 70,-460 60,-560 C70,-680 64,-780 40,-820 Z", COAT_S, 'opacity=".75"'))
    o.append(F("M-104,-790 C-114,-700 -100,-620 -86,-560 L-74,-560 C-90,-640 -98,-720 -90,-790 Z", COAT_H, 'opacity=".7"'))
    o.append(P("M-90,-575 L90,-575 L92,-540 L-92,-540 Z", COAT_S, sw))                                  # belt
    o.append(P("M-18,-574 L18,-574 L18,-541 L-18,-541 Z", "#c8a050", sw * .8))
    o.append(L("M0,-780 L0,-180", OUT, sw * .7))
    for yy in (-740, -660, -480, -380):
        for sx in (-1, 1):
            o.append(f'<circle cx="{sx*30}" cy="{yy}" r="7" fill="#2a0608" stroke="{OUT}" stroke-width="{sw*.5:.1f}"/>')
    for sx in (-1, 1):   # big lapels
        o.append(P(f"M{sx*10},-826 L{sx*80},-812 L{sx*62},-700 L{sx*4},-610 Z", COAT, sw))
    # arms (sleeves) + hands; her right hand (viewer's left) grips the scissors (rings hidden in her fist)
    if sc:
        o.append(scissors(-118, -378, .92, 4, 3, sw))
    for sx in (-1, 1):
        o.append(P(f"M{sx*108},-796 C{sx*136},-720 {sx*140},-600 {sx*134},-470 L{sx*100},-466 C{sx*100},-580 {sx*96},-690 {sx*88},-770 Z", COAT, sw))
        o.append(P(f"M{sx*134},-476 L{sx*98},-472 L{sx*98},-450 L{sx*136},-454 Z", COAT_S, sw * .8))
        o.append(P(f"M{sx*100},-452 C{sx*96},-420 {sx*104},-396 {sx*118},-394 C{sx*134},-398 {sx*138},-424 {sx*134},-454 Z", SK_W, sw))
        if sc and sx < 0:   # knuckles of the fist
            o.append(L("M-128,-440 C-122,-436 -114,-436 -106,-440 M-130,-424 C-122,-420 -114,-420 -104,-424 M-128,-408 C-122,-404 -114,-404 -106,-408", SK_WS, sw * .6))
    # neck, head, face
    o.append(P("M-16,-850 L16,-850 L18,-818 L-18,-818 Z", SK_W, sw))
    o.append(f'<g transform="rotate({look} 0 -900)">')
    o.append(P("M0,-966 C34,-966 48,-940 48,-900 C48,-866 30,-842 0,-840 C-30,-842 -48,-866 -48,-900 C-48,-940 -34,-966 0,-966 Z", SK_W, sw))
    for sx in (-1, 1):
        o.append(P(f"M{sx*9},-914 C{sx*14},-920 {sx*26},-920 {sx*32},-912 C{sx*26},-906 {sx*14},-906 {sx*9},-914 Z", "#f8f4ee", sw * .6))
        o.append(f'<circle cx="{sx*20}" cy="-913" r="4.5" fill="#120808"/>')
        o.append(L(f"M{sx*8},-922 C{sx*16},-928 {sx*26},-928 {sx*34},-920", OUT, sw * .8))
    if mask:
        o.append(P("M-44,-900 C-20,-904 20,-904 44,-900 C46,-874 30,-846 0,-842 C-30,-846 -46,-874 -44,-900 Z", MASK, sw * .8))
        o.append(L("M-36,-886 L36,-886 M-34,-872 L34,-872", MASK_S, 2.5))
        o.append(L("M-44,-896 L-50,-906 M44,-896 L50,-906", "#e0e4e2", 3))
    o.append(P("M-50,-904 C-56,-960 -30,-990 0,-992 C30,-990 56,-960 50,-904 C42,-930 34,-944 20,-948 L-20,-948 C-34,-944 -42,-930 -50,-904 Z", HAIR, sw))   # bangs
    o.append(F("M-38,-952 C-20,-970 20,-970 38,-952 L38,-946 L-38,-946 Z", HAIR_S, 'opacity=".9"'))
    o.append('</g>')
    for sx in (-1, 1):   # long front locks over the shoulders
        o.append(P(f"M{sx*46},-930 C{sx*58},-860 {sx*64},-760 {sx*60},-660 L{sx*44},-650 C{sx*44},-760 {sx*40},-860 {sx*34},-900 Z", HAIR, sw))
    return f'<g transform="translate({x},{y}) scale({s})">{"".join(o)}</g>'

def woman_head(mask="on", tilt=0, lean=1.0):
    """Close-up, screen coords: face centre (540,780). mask: on | down (the slit smile)."""
    o = []
    # hair mass behind
    o.append(P("M540,400 C380,404 290,520 280,700 C270,900 250,1200 200,1500 L180,1940 L900,1940 L880,1500 C830,1200 810,900 800,700 C790,520 700,404 540,400 Z", HAIR, 7))
    for k in range(14):
        x = 300 + k * 36
        o.append(L(f"M{x},{560+abs(k-7)*14} C{x-10+k},900 {x-30+k*3},1300 {x-60+k*8},1940", HAIR_S, 3, 'opacity=".55"'))
    # coat shoulders + collar (high: she is leaning in)
    o.append(P("M40,1940 C60,1480 190,1330 400,1260 L540,1280 L680,1260 C890,1330 1020,1480 1040,1940 Z", COAT, 7))
    o.append(F("M680,1260 C890,1330 1020,1480 1040,1940 L900,1940 C880,1600 800,1380 680,1290 Z", COAT_S))
    o.append(F("M400,1260 C270,1300 170,1400 120,1560 C200,1440 300,1350 420,1300 Z", COAT_H, 'opacity=".6"'))
    for sx in (-1, 1):
        o.append(P(f"M{540+sx*20},1280 L{540+sx*210},1250 L{540+sx*250},1430 L{540+sx*110},1640 L{540+sx*30},1560 Z", COAT, 6))
        o.append(F(f"M{540+sx*210},1256 L{540+sx*244},1426 L{540+sx*214},1466 L{540+sx*180},1290 Z", COAT_S, 'opacity=".6"'))
    # neck
    o.append(P("M455,1080 L625,1080 L632,1290 L540,1320 L448,1290 Z", SK_W, 6))
    o.append(F("M455,1100 C510,1160 570,1160 625,1100 L628,1190 C570,1230 510,1230 452,1190 Z", SK_WS))
    # front locks of hair framing the face (drawn before face edges so the face sits on top)
    face = ("M540,520 C650,520 726,590 730,720 C734,840 712,960 670,1040 C630,1104 588,1130 540,1132 "
            "C492,1130 450,1104 410,1040 C368,960 346,840 350,720 C354,590 430,520 540,520 Z")
    o.append(f'<g transform="rotate({tilt} 540 1120)">')
    o.append(P(face, SK_W, 7))
    o.append(F("M690,640 C730,740 728,880 700,980 C680,1050 640,1100 580,1126 C650,1060 690,960 700,860 C706,780 702,700 690,640 Z", SK_WS))
    for sx in (-1, 1):   # sunken eyes: dark circles, heavy lids, small black irises, red lower rims
        ex = 540 + sx * 92
        o.append(f'<ellipse cx="{ex}" cy="{766}" rx="84" ry="52" fill="#6a5a66" opacity=".6" filter="url(#bl8)"/>')
        o.append(P(f"M{ex-56},760 C{ex-30},{730} {ex+30},{730} {ex+56},{760} C{ex+30},{786} {ex-30},{786} {ex-56},760 Z", "#ece6d2", 5))
        o.append(L(f"M{ex+sx*40},752 L{ex+sx*24},758 M{ex-sx*44},764 L{ex-sx*30},762", "#c0474a", 2, 'opacity=".7"'))
        o.append(f'<circle cx="{ex+sx*-6}" cy="759" r="14" fill="#1a0a0a"/><circle cx="{ex+sx*-6}" cy="759" r="6" fill="#000"/>'
                 f'<circle cx="{ex+sx*-6+4}" cy="754" r="2.6" fill="#fff" opacity=".85"/>')
        o.append(L(f"M{ex-60},758 C{ex-30},{722} {ex+30},{722} {ex+60},{756}", OUT, 10))                     # heavy upper lid
        o.append(L(f"M{ex-46},778 C{ex-20},{790} {ex+20},{790} {ex+46},{778}", "#b0343a", 4, 'opacity=".8"'))  # red rim
        o.append(L(f"M{ex+sx*-50},700 C{ex},{684} {ex+sx*40},{690} {ex+sx*64},{704}", OUT, 9))              # thin brows (under bangs)
    o.append(L("M540,800 C536,840 530,870 528,890", SK_WS, 5))
    if mask == "on":
        mk = "M370,820 C450,806 630,806 710,820 C722,920 690,1040 540,1090 C390,1040 358,920 370,820 Z"
        o.append(P(mk, MASK, 7))
        o.append(F("M620,814 C680,822 714,830 710,860 C708,960 680,1040 600,1076 C660,1000 676,920 670,850 Z", MASK_S, 'opacity=".8"'))
        for yy, w_ in ((880, 150), (940, 160), (1000, 130)):
            o.append(L(f"M{540-w_},{yy} C{540-w_/2},{yy+10} {540+w_/2},{yy+10} {540+w_},{yy}", MASK_S, 4))
        o.append(L("M500,812 C520,800 560,800 580,812", "#d8dedc", 6))
        for sx in (-1, 1):
            o.append(L(f"M{540+sx*168},830 C{540+sx*200},820 {540+sx*212},790 {540+sx*196},770", "#e6eae8", 6))
    else:
        o.append(slit_mouth())
        o.append(P("M400,1080 C460,1130 620,1130 680,1080 C690,1130 660,1170 540,1180 C420,1170 390,1130 400,1080 Z", MASK, 6))   # mask pulled under the chin
    o.append('<path d="M350,640 C420,700 660,700 730,640 L730,760 C660,800 420,800 350,760 Z" fill="#20141c" opacity=".22" filter="url(#bl18)"/>')
    # blunt bangs over the brow
    o.append(P("M352,740 C340,600 420,494 540,490 C660,494 740,600 728,740 C712,700 700,680 690,676 L650,690 L610,672 L570,690 L530,672 L490,690 L450,672 L410,690 L384,680 C368,690 358,714 352,740 Z", HAIR, 7))
    o.append(F("M420,540 C480,510 600,510 660,540 C620,560 460,560 420,540 Z", HAIR_S, 'opacity=".9"'))
    o.append('</g>')
    for sx in (-1, 1):   # long locks over the cheeks
        o.append(P(f"M{540+sx*190},640 C{540+sx*230},820 {540+sx*240},1100 {540+sx*250},1500 L{540+sx*300},1500 C{540+sx*290},1100 {540+sx*270},760 {540+sx*210},600 Z", HAIR, 6))
    return "".join(o)

def slit_mouth(cx=540, cy=930, k=1.0, red="#8c1018"):
    """The legend's mouth, stylised: a grin cut wide to both ears, closed with black stitches. No gore."""
    o = []
    w = 196 * k
    o.append(P(f"M{cx-w},{cy-70*k} C{cx-120*k},{cy+20*k} {cx-60*k},{cy+52*k} {cx},{cy+54*k} C{cx+60*k},{cy+52*k} {cx+120*k},{cy+20*k} {cx+w},{cy-70*k} "
               f"C{cx+120*k},{cy-2*k} {cx+60*k},{cy+14*k} {cx},{cy+12*k} C{cx-60*k},{cy+14*k} {cx-120*k},{cy-2*k} {cx-w},{cy-70*k} Z", "#2a0408", 6))
    # teeth in the middle
    o.append(F(f"M{cx-80*k},{cy+20*k} C{cx-40*k},{cy+34*k} {cx+40*k},{cy+34*k} {cx+80*k},{cy+20*k} L{cx+74*k},{cy+38*k} C{cx+40*k},{cy+48*k} {cx-40*k},{cy+48*k} {cx-74*k},{cy+38*k} Z", "#efe6d0"))
    for j in range(-3, 4):
        o.append(L(f"M{cx+j*20*k:.0f},{cy+24*k:.0f} L{cx+j*20*k:.0f},{cy+44*k:.0f}", "#a89c84", 2))
    o.append(L(f"M{cx-w},{cy-70*k} C{cx-120*k},{cy+20*k} {cx-60*k},{cy+52*k} {cx},{cy+54*k} C{cx+60*k},{cy+52*k} {cx+120*k},{cy+20*k} {cx+w},{cy-70*k}", red, 8))
    for sx in (-1, 1):   # stitches along the outer slits
        for j in range(5):
            t = .12 + j * .17
            x = cx + sx * (70 + 120 * t) * k; y = cy + (22 - 92 * t * t) * k
            o.append(L(f"M{x-12*k:.0f},{y-14*k:.0f} L{x+12*k:.0f},{y+14*k:.0f} M{x+12*k:.0f},{y-14*k:.0f} L{x-12*k:.0f},{y+14*k:.0f}", "#140808", 4))
    return "".join(o)

# =============================================================================== REN
SK, SK_S, SK_H = "#eec7a0", "#cfa07a", "#f8dcc0"
GK, GK_H, GOLD = "#17181f", "#2c2f3e", "#d8b048"
STRAP = "#2a3550"
FACE = ("M540,540 C652,540 730,610 736,730 C740,834 722,930 684,1000 C646,1066 594,1100 540,1104 "
        "C486,1100 434,1066 396,1000 C358,930 340,834 344,730 C350,610 428,540 540,540 Z")

def ren_hair_back():
    return P("M330,880 C300,760 300,600 360,520 C420,440 500,420 560,424 C660,428 740,480 770,580 C796,680 780,800 752,880 "
             "C730,820 720,760 700,720 L380,720 C360,760 350,820 330,880 Z", "#141218", 7)

def ren_bangs():
    tips = [(732, 760), (706, 690), (676, 748), (640, 672), (604, 742), (566, 668), (528, 744), (490, 666), (452, 738), (414, 668), (382, 750), (352, 690), (336, 790)]
    d = "M330,800 C312,660 360,520 470,480 C520,462 600,462 650,484 C744,526 776,640 752,790 " + " ".join(f"L{x},{y}" for x, y in tips) + " Z"
    o = [P(d, "#141218", 7)]
    o.append(L("M440,520 C470,500 530,494 560,500 M600,504 C640,512 680,530 700,560", "#34323e", 7))
    for x in (420, 480, 540, 610, 670):   # a few strands
        o.append(L(f"M{x},{540} C{x+10},{600} {x+6},{640} {x-4},{680}", "#2c2a36", 3))
    # cowlick
    o.append(P("M520,470 C510,430 530,400 560,396 C548,420 548,444 556,468 Z", "#141218", 6))
    return "".join(o)

def ren_face(expr="calm"):
    o = []
    for sx in (-1, 1):   # ears
        o.append(P(f"M{540+sx*192},800 C{540+sx*232},780 {540+sx*244},850 {540+sx*226},900 C{540+sx*214},928 {540+sx*196},920 {540+sx*190},900 Z", SK, 6))
    o.append(P(FACE, SK, 7))
    o.append(F("M690,660 C730,740 736,850 712,940 C690,1020 640,1080 580,1100 C640,1040 684,960 698,860 C706,790 702,720 690,660 Z", SK_S))
    o.append(F("M380,700 C366,760 364,820 372,880 C384,820 400,760 430,712 Z", SK_H, 'opacity=".7"'))
    for sx in (-1, 1):   # blush
        o.append(f'<ellipse cx="{540+sx*120}" cy="930" rx="42" ry="16" fill="#e08a7a" opacity=".35"/>')
    # brows
    by = {"calm": 770, "fear": 748, "speak": 756, "relief": 774, "worry": 760, "lie": 758}[expr]
    for sx in (-1, 1):
        inner = by + {"calm": 0, "fear": -22, "speak": -16, "relief": 4, "worry": -14, "lie": -12}[expr]
        o.append(P(f"M{540+sx*36},{inner+6} C{540+sx*70},{by-10} {540+sx*120},{by-14} {540+sx*150},{by+2} "
                   f"L{540+sx*148},{by+14} C{540+sx*118},{by+2} {540+sx*74},{by+4} {540+sx*38},{inner+20} Z", "#141218", 4))
    # eyes
    for sx in (-1, 1):
        ex, ey = 540 + sx * 96, 846
        if expr == "relief":
            o.append(L(f"M{ex-44},{ey} C{ex-16},{ey+18} {ex+16},{ey+18} {ex+44},{ey}", "#141218", 8))
            continue
        ry = {"calm": 34, "fear": 44, "speak": 38, "worry": 32, "lie": 30}[expr]
        o.append(P(f"M{ex-48},{ey} C{ex-44},{ey-ry*1.05:.0f} {ex+44},{ey-ry*1.05:.0f} {ex+48},{ey} C{ex+44},{ey+ry*.9:.0f} {ex-44},{ey+ry*.9:.0f} {ex-48},{ey} Z", "#fbf6ee", 5))
        pr = {"calm": 24, "fear": 13, "speak": 19, "worry": 21, "lie": 20}[expr]
        dx, dy = {"worry": (-14, 10), "lie": (22, 2)}.get(expr, (0, 0))
        o.append(f'<circle cx="{ex+dx}" cy="{ey+dy}" r="{pr}" fill="#3a2214"/><circle cx="{ex+dx}" cy="{ey+dy}" r="{pr*.5:.0f}" fill="#0c0604"/>'
                 f'<circle cx="{ex+dx+pr*.35:.0f}" cy="{ey+dy-pr*.4:.0f}" r="{max(3, pr*.28):.0f}" fill="#fff"/>')
        o.append(L(f"M{ex-50},{ey-2} C{ex-40},{ey-ry*1.1:.0f} {ex+40},{ey-ry*1.1:.0f} {ex+50},{ey-4}", "#141218", 8))
        if expr == "lie":   # lids half down, guilty
            o.append(P(f"M{ex-48},{ey-2} C{ex-40},{ey-32} {ex+40},{ey-32} {ex+48},{ey-2} C{ex+30},{ey-10} {ex-30},{ey-10} {ex-48},{ey-2} Z", SK, 4))
    # nose
    o.append(L("M548,880 C556,912 560,930 548,944 C540,948 532,946 528,942", SK_S, 6))
    # mouth
    if expr == "calm":
        o.append(L("M504,1010 C524,1016 556,1016 576,1010", "#5a2a1a", 7))
    elif expr == "fear":
        o.append(P("M518,1000 C526,988 554,988 562,1000 C568,1030 556,1048 540,1048 C524,1048 512,1030 518,1000 Z", "#3a1008", 5))
    elif expr == "speak":
        o.append(P("M500,1000 C520,990 560,990 580,1000 C584,1030 566,1052 540,1052 C514,1052 496,1030 500,1000 Z", "#3a1008", 5))
        o.append(F("M512,1004 C530,998 550,998 568,1004 L566,1012 C548,1008 532,1008 514,1012 Z", "#f2ece0"))
    elif expr == "relief":
        o.append(P("M520,1004 C530,996 550,996 560,1004 C562,1022 552,1030 540,1030 C528,1030 518,1022 520,1004 Z", "#3a1008", 5))
    elif expr == "worry":
        o.append(L("M506,1016 C520,1006 560,1006 574,1016", "#5a2a1a", 7))
    elif expr == "lie":   # crooked forced smile
        o.append(L("M496,1010 C520,1024 560,1022 590,998", "#5a2a1a", 7))
        o.append(L("M590,998 L598,990", "#5a2a1a", 5))
    if expr in ("fear", "speak", "lie", "worry"):   # sweat
        for x, y, k_ in ((712, 760, 1), (374, 820, .8), (700, 880, .7)):
            o.append(P(f"M{x},{y} C{x+10*k_},{y+18*k_} {x+12*k_},{y+30*k_} {x},{y+34*k_} C{x-12*k_},{y+30*k_} {x-10*k_},{y+18*k_} {x},{y} Z", "#dff0ff", 3))
    return "".join(o)

def ren_head(expr="calm"):
    return ren_hair_back() + ren_face(expr) + ren_bangs()

def ren_bust(expr="calm", straps=True):
    o = []
    o.append(P("M80,1940 C96,1520 200,1360 390,1290 L540,1310 L690,1290 C880,1360 984,1520 1000,1940 Z", GK, 7))
    o.append(F("M690,1290 C880,1360 984,1520 1000,1940 L860,1940 C860,1660 800,1440 690,1320 Z", "#0c0d12"))
    o.append(F("M390,1290 C270,1340 190,1440 150,1580 C210,1490 290,1400 410,1330 Z", GK_H))
    o.append(L("M540,1330 L540,1940", "#05060a", 6))
    for y in (1420, 1560, 1700, 1840):
        o.append(f'<circle cx="540" cy="{y}" r="15" fill="{GOLD}" stroke="{OUT}" stroke-width="4"/><circle cx="535" cy="{y-5}" r="5" fill="#fff4c0"/>')
    # neck
    o.append(P("M462,1060 L618,1060 L630,1250 L540,1290 L450,1250 Z", SK, 6))
    o.append(F("M462,1090 C500,1140 580,1140 618,1090 L622,1170 C580,1210 500,1210 458,1170 Z", SK_S))
    # stand collar (gakuran) with white liner + badge
    o.append(P("M420,1200 C470,1232 610,1232 660,1200 L668,1300 C610,1332 470,1332 412,1300 Z", GK, 6))
    o.append(L("M424,1206 C470,1238 610,1238 656,1206", "#f2f0ea", 5))
    o.append(L("M540,1236 L540,1330", OUT, 5))
    o.append(P("M600,1252 L624,1248 L626,1272 L602,1276 Z", GOLD, 3))
    if straps:
        for sx in (-1, 1):
            o.append(P(f"M{540+sx*170},1290 C{540+sx*200},1300 {540+sx*230},1310 {540+sx*250},1330 L{540+sx*230},1940 L{540+sx*150},1940 L{540+sx*140},1330 Z", STRAP, 6))
            o.append(L(f"M{540+sx*200},1360 L{540+sx*190},1940", "#3c4a6a", 4))
            o.append(P(f"M{540+sx*130},1560 L{540+sx*250},1556 L{540+sx*250},1600 L{540+sx*130},1604 Z", "#7a7e88", 4))
    o.append(ren_head(expr))
    return "".join(o)

def ren_back_bust():
    """Over-the-shoulder: Ren from behind (same 1080x1920 frame as ren_bust)."""
    o = []
    o.append(P("M60,1940 C80,1520 200,1360 390,1290 L540,1300 L690,1290 C880,1360 1000,1520 1020,1940 Z", GK, 7))
    o.append(F("M390,1290 C270,1340 190,1440 150,1580 C210,1490 290,1400 410,1330 Z", GK_H))
    # backpack: big block on the back, top handle, zip
    o.append(P("M250,1380 C250,1330 300,1300 360,1300 L720,1300 C780,1300 830,1330 830,1380 L850,1940 L230,1940 Z", "#232c44", 7))
    o.append(F("M720,1300 C780,1300 830,1330 830,1380 L850,1940 L760,1940 L760,1320 Z", "#161d30"))
    o.append(L("M270,1420 C400,1400 680,1400 810,1420", "#8890a0", 6))
    o.append(P("M470,1300 C470,1240 610,1240 610,1300", "none", 8))
    o.append(P("M560,1440 L620,1440 L626,1510 L554,1510 Z", "#d8b048", 4))
    o.append(P("M590,1510 C600,1540 590,1560 580,1570 C600,1580 616,1600 604,1626 C590,1640 566,1630 566,1606 C566,1590 576,1576 584,1568", "#f2a0b0", 4))   # a little charm
    # neck + collar
    o.append(P("M462,1080 L618,1080 L630,1250 L540,1270 L450,1250 Z", SK_S, 6))
    o.append(P("M412,1210 C470,1240 610,1240 668,1210 L672,1300 C610,1330 470,1330 408,1300 Z", GK, 6))
    o.append(L("M416,1214 C470,1246 610,1246 664,1214", "#f2f0ea", 5))
    for sx in (-1, 1):
        o.append(P(f"M{540+sx*192},800 C{540+sx*232},780 {540+sx*244},850 {540+sx*226},900 C{540+sx*214},928 {540+sx*196},920 {540+sx*190},900 Z", SK, 6))
    # back of the head: all hair, spiky nape
    o.append(P("M330,800 C300,640 360,470 520,440 C690,430 790,560 760,800 C754,880 730,960 700,1040 L676,1000 L650,1080 L620,1020 L586,1100 L556,1030 L520,1104 L490,1030 L456,1092 L428,1010 L400,1060 L380,990 C350,930 336,860 330,800 Z", "#141218", 7))
    for x in (420, 470, 530, 590, 650, 700):
        o.append(L(f"M{x},{520} C{x+14},{700} {x+8},{860} {x-6},{1000}", "#2c2a36", 4))
    o.append(P("M520,450 C510,410 530,380 560,376 C548,400 548,424 556,448 Z", "#141218", 6))
    return "".join(o)

def ren_full(view="front", expr="calm"):
    """Ren, full length. Local units 1000 tall, feet at (0,0); head embedded from the bust drawing at 0.215."""
    o = []
    o.append('<ellipse cx="0" cy="0" rx="150" ry="20" fill="#000" opacity=".5"/>')
    for sx in (-1, 1):   # trousers + shoes
        o.append(P(f"M{sx*6},-480 L{sx*78},-480 L{sx*70},-34 L{sx*18},-34 Z", "#14151b", 5))
        o.append(P(f"M{sx*12},-40 L{sx*76},-40 C{sx*90},-26 {sx*90},-6 {sx*78},0 L{sx*8},0 Z", "#3a2418", 5))
    if view == "back":   # backpack drawn over the jacket after
        pass
    o.append(P("M0,-820 C-60,-820 -104,-810 -112,-790 C-118,-700 -110,-560 -100,-466 L100,-466 C110,-560 118,-700 112,-790 C104,-810 60,-820 0,-820 Z", GK, 5))
    o.append(F("M40,-816 C100,-806 112,-720 106,-600 L100,-470 L60,-470 C70,-600 70,-740 40,-816 Z", "#0c0d12"))
    for sx in (-1, 1):   # arms
        o.append(P(f"M{sx*106},-792 C{sx*130},-700 {sx*132},-600 {sx*126},-500 L{sx*94},-498 C{sx*96},-590 {sx*92},-690 {sx*86},-770 Z", GK, 5))
        o.append(P(f"M{sx*94},-500 C{sx*92},-470 {sx*100},-450 {sx*112},-450 C{sx*128},-452 {sx*130},-476 {sx*126},-502 Z", SK, 5))
    if view == "front":
        o.append(L("M0,-800 L0,-470", "#05060a", 4))
        for yy in (-760, -690, -620, -550):
            o.append(f'<circle cx="0" cy="{yy}" r="7" fill="{GOLD}" stroke="{OUT}" stroke-width="2.5"/>')
        for sx in (-1, 1):
            o.append(P(f"M{sx*40},-816 C{sx*60},-812 {sx*76},-808 {sx*84},-796 L{sx*76},-470 L{sx*52},-470 L{sx*44},-800 Z", STRAP, 4))
        o.append(P("M-36,-846 C-20,-836 20,-836 36,-846 L38,-820 C20,-810 -20,-810 -38,-820 Z", GK, 4))
        o.append(f'<g transform="translate(0,-940) scale(.215) translate(-540,-820)">{ren_head(expr)}</g>')
    else:
        o.append(P("M-96,-790 C-96,-810 -80,-822 -60,-822 L60,-822 C80,-822 96,-810 96,-790 L104,-520 L-104,-520 Z", "#232c44", 5))
        o.append(F("M60,-822 C80,-822 96,-810 96,-790 L104,-520 L70,-520 L70,-816 Z", "#161d30"))
        o.append(L("M-92,-760 C-40,-768 40,-768 92,-760", "#8890a0", 3.5))
        o.append(P("M-36,-846 C-20,-836 20,-836 36,-846 L38,-820 C20,-810 -20,-810 -38,-820 Z", GK, 4))
        o.append(f'<g transform="translate(0,-940) scale(.215) translate(-540,-820)">{ren_back_head()}</g>')
    return "".join(o)

def ren_back_head():
    o = []
    for sx in (-1, 1):
        o.append(P(f"M{540+sx*192},800 C{540+sx*232},780 {540+sx*244},850 {540+sx*226},900 C{540+sx*214},928 {540+sx*196},920 {540+sx*190},900 Z", SK, 7))
    o.append(P("M462,1000 L618,1000 L620,1100 L460,1100 Z", SK_S, 7))
    o.append(P("M330,800 C300,640 360,470 520,440 C690,430 790,560 760,800 C754,880 730,960 700,1040 L676,1000 L650,1080 L620,1020 L586,1100 L556,1030 L520,1104 L490,1030 L456,1092 L428,1010 L400,1060 L380,990 C350,930 336,860 330,800 Z", "#141218", 8))
    o.append(P("M520,450 C510,410 530,380 560,376 C548,400 548,424 556,448 Z", "#141218", 7))
    return "".join(o)

def phone_hand(x, y, s=1.0, rot=0, screen=""):
    """POV: your left hand holding a phone. Local: phone 560x1120 centred on (0,0)."""
    o = []
    o.append(P("M-300,700 C-330,500 -320,300 -290,180 L-250,170 C-260,300 -250,480 -230,700 Z", SK, 6))   # wrist / palm edge (left)
    o.append(P("M-286,-560 C-286,-600 -256,-620 -220,-620 L220,-620 C256,-620 286,-600 286,-560 L286,560 C286,600 256,620 220,620 L-220,620 C-256,620 -286,600 -286,560 Z", "#1a1a1e", 7))
    o.append(f'<rect x="-262" y="-596" width="524" height="1192" rx="44" fill="#0b0d12"/>')
    o.append(f'<clipPath id="scr"><rect x="-262" y="-596" width="524" height="1192" rx="44"/></clipPath><g clip-path="url(#scr)">{screen}</g>')
    o.append('<rect x="-60" y="-584" width="120" height="24" rx="12" fill="#000"/>')
    o.append(L("M-240,-560 Q-120,-580 0,-566", "#fff", 6, 'opacity=".12"'))
    # fingers wrapping the right edge, thumb on the left
    for k, yy in enumerate((-180, -40, 100, 240)):
        o.append(P(f"M300,{yy} C330,{yy-10} 346,{yy+20} 340,{yy+60} C334,{yy+96} 300,{yy+104} 262,{yy+96} L262,{yy+8} Z", SK, 6))
        o.append(L(f"M286,{yy+30} C296,{yy+40} 300,{yy+60} 296,{yy+74}", SK_S, 4))
    o.append(P("M300,-200 C420,-160 470,200 420,560 C400,720 340,820 240,900 L-200,900 C-260,820 -300,720 -300,640 L-286,560 L286,560 L300,300 Z", SK, 7))
    o.append(F("M380,-60 C440,140 430,420 380,620 C360,700 320,760 260,820 L300,560 L320,200 Z", SK_S, 'opacity=".7"'))
    o.append(P("M-290,280 C-340,300 -360,380 -350,470 C-340,540 -310,570 -280,560 Z", SK, 6))   # thumb base
    o.append(P("M-286,300 C-250,220 -200,190 -170,210 C-150,230 -170,270 -210,300 C-240,330 -270,380 -286,420 Z", SK, 6))
    o.append(P("M-200,226 C-186,220 -172,224 -170,236 C-176,246 -190,248 -200,240 Z", "#f6dcc6", 3))
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{"".join(o)}</g>'

def bokeh(seed, warm=(760, 300), cold=(160, 820), dark="#070a14"):
    r = random.Random(seed)
    o = [f'<rect width="1080" height="1920" fill="{dark}"/>',
         '<rect width="1080" height="1920" fill="url(#sky)" opacity=".55"/>']
    if warm:
        o.append(f'<circle cx="{warm[0]}" cy="{warm[1]}" r="260" fill="#ffcf7a" opacity=".28" filter="url(#bl60)"/>'
                 f'<circle cx="{warm[0]}" cy="{warm[1]}" r="70" fill="#fff0c8" opacity=".5" filter="url(#bl30)"/>')
    if cold:
        o.append(f'<rect x="{cold[0]-120}" y="{cold[1]-200}" width="240" height="420" rx="40" fill="#bfe8ff" opacity=".28" filter="url(#bl60)"/>')
    for _ in range(14):
        x, y = r.uniform(0, 1080), r.uniform(150, 1300)
        rr = r.uniform(18, 60)
        col = r.choice(("#ffcf7a", "#ffcf7a", "#bfe8ff", "#ff9a7a"))
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.0f}" fill="{col}" opacity="{r.uniform(.06,.2):.2f}"/>')
    o.append('<rect y="1300" width="1080" height="620" fill="#000" opacity=".35"/>')
    return "".join(o)
