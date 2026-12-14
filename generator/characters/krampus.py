"""KRAMPUS (ep03) characters: poseable Krampus, St. Nicholas, helpers. Local coords: feet at (0,0)."""
import math, random, sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from lineup2 import P, F, L, limb, tlimb, rot, chain, OUT, pts

FUR, FURS, FURH = "#2e231c", "#17110d", "#5a4636"
SKIN, SKS = "#4e3b31", "#2e221c"
HORN, HORNS, HORNR = "#dccfb2", "#9a8b70", "#6e624e"
TONGUE, TONGS = "#c4283a", "#7e1424"
EYE = "#ffcf3a"
BRASS, BRASSS = "#c9a04a", "#8a6a2a"
BIRCH = "#ddd3be"

def shaggy(poly, amp=18, seed=1, step=24, down=.6):
    """jagged fur outline around a polygon: tufts point outward + a bit downward (gravity)."""
    r = random.Random(seed)
    cx = sum(p[0] for p in poly) / len(poly); cy = sum(p[1] for p in poly) / len(poly)
    out = []
    for i in range(len(poly)):
        (x0, y0), (x1, y1) = poly[i], poly[(i + 1) % len(poly)]
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
        for k in range(n):
            u = k / n
            x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
            dx, dy = x - cx, y - cy
            m = math.hypot(dx, dy) or 1
            dx, dy = dx / m, dy / m + down
            m = math.hypot(dx, dy) or 1
            d = amp * (r.uniform(.7, 1.25) if k % 2 else -r.uniform(0, .3))
            out.append((x + dx / m * d, y + dy / m * d))
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in out) + " Z"

def strands(x0, y0, x1, y1, n, seed, col=FURH, w=3, ln=34):
    r = random.Random(seed)
    s = []
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        s.append(L(f"M{x:.0f},{y:.0f} q{r.uniform(-6,6):.0f},{ln*.5:.0f} {r.uniform(-10,10):.0f},{ln*r.uniform(.6,1.1):.0f}", col, w, 'opacity=".7"'))
    return "".join(s)

def horn(side, x=0, y=0, s=1.0, curl=1.0):
    """ridged ibex-style horn rooted at (x,y), sweeping up and out, tip curling back."""
    sx = side
    base = [(52, -100, 62), (70, -190, 54), (110, -280, 46), (170, -345, 36), (230, -370, 26), (268, -350, 17), (276, -310 * curl if curl else -310, 7)]
    pl = [(x + sx * bx * s, y + by * s, w * s) for bx, by, w in base]
    o = tlimb(pl, HORN, HORNS, 5 * s)
    for i in range(len(pl) - 2):       # growth ridges
        (ax, ay, aw), (bx, by, bw) = pl[i], pl[i + 1]
        for k in range(3):
            u = k / 3
            cx, cy, w = ax + (bx - ax) * u, ay + (by - ay) * u, aw + (bw - aw) * u
            dx, dy = bx - ax, by - ay; m = math.hypot(dx, dy) or 1
            nx, ny = -dy / m, dx / m
            o += L(f"M{cx - nx*w*.48:.1f},{cy - ny*w*.48:.1f} L{cx + nx*w*.48:.1f},{cy + ny*w*.48:.1f}", HORNR, 2.4 * s)
    return o

def claw_hand(x, y, ang=0, s=1.0, spread=1.0, col=SKIN):
    """long grey-brown hand, palm at (x,y), fingers point along ang (deg, 90 = down)."""
    o = []
    for k, (da, ln) in enumerate([(-34, 70), (-12, 92), (10, 96), (32, 80)]):
        a = math.radians(ang + da * spread)
        x1, y1 = x + math.cos(a) * ln * .55 * s, y + math.sin(a) * ln * .55 * s
        a2 = a + math.radians(14)
        x2, y2 = x1 + math.cos(a2) * ln * .5 * s, y1 + math.sin(a2) * ln * .5 * s
        o.append(L(f"M{x:.1f},{y:.1f} L{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}", OUT, 22 * s) + L(f"M{x:.1f},{y:.1f} L{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}", col, 13 * s))
        a3 = a2 + math.radians(22)
        tx, ty = x2 + math.cos(a3) * 34 * s, y2 + math.sin(a3) * 34 * s
        nx, ny = -math.sin(a3) * 7 * s, math.cos(a3) * 7 * s
        o.append(P(f"M{x2-nx:.1f},{y2-ny:.1f} L{tx:.1f},{ty:.1f} L{x2+nx:.1f},{y2+ny:.1f} Z", "#e8dcc2", 3 * s))
    o.append(f'<ellipse cx="{x}" cy="{y}" rx="{34*s:.1f}" ry="{30*s:.1f}" fill="{col}" stroke="{OUT}" stroke-width="{4*s:.1f}"/>')
    return "".join(o)

def birch(x, y, ang=-90, ln=320, s=1.0, n=9, seed=3):
    """bundle of birch switches held at (x,y), pointing along ang."""
    r = random.Random(seed)
    o = []
    for k in range(n):
        a = math.radians(ang + (k - n / 2) * 3.2 + r.uniform(-1, 1))
        l2 = ln * r.uniform(.85, 1.08) * s
        x1, y1 = x + math.cos(a) * l2, y + math.sin(a) * l2
        mx, my = x + math.cos(a) * l2 * .5 + r.uniform(-8, 8), y + math.sin(a) * l2 * .5
        d = f"M{x:.0f},{y:.0f} Q{mx:.0f},{my:.0f} {x1:.0f},{y1:.0f}"
        o.append(L(d, OUT, 8 * s) + L(d, BIRCH, 4 * s))
        for j in range(3):   # twiglets
            u = r.uniform(.45, .9)
            px, py = x + math.cos(a) * l2 * u, y + math.sin(a) * l2 * u
            b = a + math.radians(r.choice((-28, 28)))
            o.append(L(f"M{px:.0f},{py:.0f} l{math.cos(b)*26*s:.0f},{math.sin(b)*26*s:.0f}", BIRCH, 2.5 * s))
    a = math.radians(ang)
    bx, by = x + math.cos(a) * 46 * s, y + math.sin(a) * 46 * s
    o.append(L(f"M{x:.0f},{y:.0f} L{bx:.0f},{by:.0f}", OUT, 30 * s) + L(f"M{x:.0f},{y:.0f} L{bx:.0f},{by:.0f}", "#a8202a", 22 * s))
    return "".join(o)

def cowbell(x, y, s=1.0, rot_=0):
    b = (P(f"M{-16*s},0 L{16*s},0 L{26*s},{46*s} L{-26*s},{46*s} Z", BRASS, 3.5 * s)
         + F(f"M{6*s},0 L{16*s},0 L{26*s},{46*s} L{12*s},{46*s} Z", BRASSS)
         + f'<circle cx="0" cy="{50*s}" r="{7*s}" fill="{BRASSS}" stroke="{OUT}" stroke-width="{2.5*s}"/>'
         + L(f"M{-12*s},{8*s} L{-16*s},{38*s}", "#f0d890", 2.5 * s))
    return f'<g transform="translate({x},{y}) rotate({rot_})">{b}</g>'

# ------------------------------------------------------------------ head (face centre 0,0; ~240 wide, horns to +-280)
def head(mouth="grin", glow=True, tongue=1.0, seed=4):
    s = []
    s.append(P(shaggy([(-170, -120), (0, -170), (170, -120), (200, 40), (150, 210), (0, 260), (-150, 210), (-200, 40)], 26, seed), FUR, 5))   # mane
    for sx in (-1, 1):
        s.append(horn(sx, 0, 0))
        ear = f"M{sx*92},-46 C{sx*150},-80 {sx*210},-70 {sx*236},-52 C{sx*200},-20 {sx*140},-4 {sx*96},-4 Z"
        s.append(P(ear, SKIN, 5) + F(f"M{sx*104},-34 C{sx*150},-56 {sx*196},-54 {sx*216},-48 C{sx*186},-26 {sx*140},-16 {sx*106},-16 Z", "#7a4a3a"))
    face = "M0,-128 C70,-128 104,-90 108,-30 C112,20 92,70 66,120 C50,152 28,176 0,180 C-28,176 -50,152 -66,120 C-92,70 -112,20 -108,-30 C-104,-90 -70,-128 0,-128 Z"
    s.append(P(face, SKIN, 6))
    s.append(F("M30,-124 C80,-110 106,-70 108,-30 C112,20 92,70 66,120 C50,152 28,176 6,180 C50,120 70,20 30,-124 Z", SKS))
    s.append(P(shaggy([(-90, -150), (0, -190), (90, -150), (60, -96), (0, -110), (-60, -96)], 14, seed + 3, 16), FUR, 4))   # forelock
    for k in range(-2, 3):        # wrinkles down the snout
        s.append(L(f"M{k*9},-60 C{k*10},-20 {k*11},20 {k*9},50", SKS, 2.4, 'opacity=".8"'))
    # brows + eyes
    for sx in (-1, 1):
        s.append(P(f"M{sx*12},-40 C{sx*40},-70 {sx*80},-64 {sx*102},-44 L{sx*96},-28 C{sx*70},-44 {sx*40},-40 {sx*16},-22 Z", FURS, 4))
        ey = f"M{sx*20},-18 C{sx*40},-34 {sx*72},-30 {sx*88},-18 C{sx*70},-2 {sx*40},0 {sx*20},-18 Z"
        s.append(P(ey, EYE, 3.5, 'filter="url(#glow)"' if glow else ""))
        s.append(f'<rect x="{sx*54-12:.0f}" y="-21" width="24" height="7" rx="3" fill="#120804"/>')      # goat pupil
        s.append(f'<circle cx="{sx*46:.0f}" cy="-22" r="3" fill="#fff"/>')
    # nose
    s.append(P("M-26,84 C-26,70 26,70 26,84 C26,100 12,106 0,106 C-12,106 -26,100 -26,84 Z", "#2a1c16", 4))
    for sx in (-1, 1):
        s.append(f'<ellipse cx="{sx*12}" cy="92" rx="7" ry="5" fill="#0a0604"/>')
    # mouth
    if mouth == "open":
        m = "M-78,116 C-50,108 50,108 78,116 C74,170 40,214 0,218 C-40,214 -74,170 -78,116 Z"
        s.append(P(m, "#1a0606", 5))
        s.append(F("M-60,150 C-30,200 30,200 60,150 C40,206 -40,206 -60,150 Z", TONGS))
        for k in range(7):
            x = -60 + k * 20
            s.append(P(f"M{x-7},{116 + abs(k-3)*1.5:.0f} L{x+7},{116 + abs(k-3)*1.5:.0f} L{x},{148 - abs(k-3)*3:.0f} Z", "#efe6d0", 2.5))
        for k in range(5):
            x = -40 + k * 20
            s.append(P(f"M{x-6},{204 - abs(k-2)*4:.0f} L{x+6},{204 - abs(k-2)*4:.0f} L{x},{180 - abs(k-2)*2:.0f} Z", "#efe6d0", 2.5))
    else:
        s.append(P("M-84,112 C-50,138 50,138 84,112 C64,150 30,164 0,164 C-30,164 -64,150 -84,112 Z", "#1a0606", 5))
        for k in range(9):
            x = -64 + k * 16
            y0 = 118 + abs(k - 4) * -1.2 + 12
            s.append(P(f"M{x-6},{y0:.0f} L{x+6},{y0:.0f} L{x},{y0 + 18:.0f} Z", "#efe6d0", 2))
            s.append(P(f"M{x-5},{y0 + 30:.0f} L{x+5},{y0 + 30:.0f} L{x},{y0 + 16:.0f} Z", "#efe6d0", 2))
        for sx in (-1, 1):
            s.append(P(f"M{sx*58},118 L{sx*70},118 L{sx*62},158 Z", "#f6eedc", 2.5))     # tusks
    if tongue:
        tl = 300 * tongue
        tg = (f"M-22,150 C-30,{150 + tl*.3:.0f} 22,{150 + tl*.5:.0f} -6,{150 + tl*.8:.0f} C-18,{150 + tl*.92:.0f} -4,{150 + tl:.0f} 8,{150 + tl*.96:.0f} "
              f"C14,{150 + tl:.0f} 30,{150 + tl*.86:.0f} 18,{150 + tl*.78:.0f} C40,{150 + tl*.5:.0f} 6,{150 + tl*.3:.0f} 22,150 Z")
        s.append(P(tg, TONGUE, 5))
        s.append(L(f"M0,160 C-4,{150 + tl*.4:.0f} 10,{150 + tl*.6:.0f} 2,{150 + tl*.85:.0f}", TONGS, 3))
    s.append(P(shaggy([(-50, 176), (50, 176), (30, 250), (0, 290), (-30, 250)], 12, seed + 7, 14, 1.0), FURS, 4))   # goatee
    return "".join(s)

# ------------------------------------------------------------------ full figure (feet at 0,0) ~1180 tall incl. horns
def krampus(arm="birch", basket=True, mouth="grin", seed=11, glow=True):
    s = []
    if basket:   # wicker basket strapped on the back, peeks above the shoulders
        bk = P("M-150,-1010 L150,-1010 L130,-760 L-130,-760 Z", "#7a5a30", 5)
        for k in range(8):
            bk += L(f"M-150,{-1000 + k*30} L150,{-1000 + k*30}", "#4a3418", 4)
        for k in range(9):
            bk += L(f"M{-140 + k*35},-1010 L{-124 + k*31},-760", "#5a4020", 3)
        bk += P("M-160,-1024 L160,-1024 L156,-1004 L-156,-1004 Z", "#8a6a3a", 4)
        s.append(f'<g transform="rotate(-6 0 -880)">{bk}</g>')
    # legs: shaggy goat thighs, bony shins, hooves
    for sx in (-1, 1):
        s.append(tlimb([(sx * 84, -190, 40), (sx * 92, -90, 30), (sx * 96, -40, 28)], SKIN, SKS))
        s.append(P(f"M{sx*96-36},0 L{sx*96-26},-46 L{sx*96+26},-46 L{sx*96+36},0 Z", "#120c0a", 4) + L(f"M{sx*96},-44 L{sx*96},0", "#3a3030", 3))
        th = [(sx * 30, -480), (sx * 168, -490), (sx * 186, -340), (sx * 146, -210), (sx * 130, -150), (sx * 40, -160), (sx * 30, -320)]
        s.append(P(shaggy(th, 22, seed + (3 if sx > 0 else 0)), FUR, 5))
        s.append(strands(min(sx*40, sx*160), -470, max(sx*40, sx*160), -200, 9, seed + sx, FURH))
    # torso
    tor = [(-170, -850), (0, -880), (170, -850), (200, -700), (176, -560), (156, -440), (-156, -440), (-176, -560), (-200, -700)]
    s.append(P(shaggy(tor, 24, seed + 5), FUR, 5))
    s.append(F("M60,-860 C150,-840 196,-760 196,-690 C190,-600 170,-520 150,-450 L90,-450 C140,-600 130,-760 60,-860 Z", FURS, 'opacity=".75"'))
    s.append(strands(-160, -830, 150, -470, 26, seed + 9))
    # belt of cowbells + crossing chains
    s.append(L("M-170,-500 C-60,-470 60,-470 170,-500", OUT, 30) + L("M-170,-500 C-60,-470 60,-470 170,-500", "#3a2414", 22))
    for x, r_ in ((-110, 8), (-40, -4), (40, 5), (110, -7)):
        s.append(cowbell(x, -486 + abs(x) * .12, 1.0, r_))
    s.append(chain([(-180, -800), (-10, -640), (190, -560)], 26))
    s.append(chain([(170, -820), (40, -700), (-150, -640)], 18))
    # arms
    if arm == "birch":          # viewer-left arm raises the switches over the shoulder
        s.append(tlimb([(-160, -800, 92), (-280, -670, 72), (-262, -880, 58)], FUR, FURS))
        s.append(P(shaggy([(-300, -720), (-240, -700), (-230, -630), (-300, -620)], 14, seed + 2, 14), FUR, 4))
        s.append(birch(-262, -900, -100, 360, 1.0))
        s.append(claw_hand(-262, -900, -150, .9, .8))
    elif arm == "reach":        # both arms forward, claws open
        s.append(tlimb([(-160, -800, 92), (-260, -640, 70), (-300, -480, 52)], FUR, FURS))
        s.append(claw_hand(-300, -470, 110, 1.0, 1.1))
    else:                       # hanging
        s.append(tlimb([(-160, -800, 92), (-236, -620, 70), (-250, -450, 52)], FUR, FURS))
        s.append(claw_hand(-250, -440, 96, 1.0))
    s.append(tlimb([(160, -800, 92), (244, -620, 70), (256, -450, 52)], FUR, FURS))
    s.append(P(shaggy([(214, -660), (276, -650), (280, -580), (222, -580)], 14, seed + 6, 14), FUR, 4))
    s.append(claw_hand(258, -440, 84, 1.0))
    s.append(chain([(258, -430), (300, -300), (270, -150)], 14))
    # head
    s.append(f'<g transform="translate(0,-930) scale(.8)">{head(mouth, glow, 1.0, seed)}</g>')
    return "".join(s)

# ------------------------------------------------------------------ St. Nicholas (feet at 0,0), ~1100 tall with mitre
def nicholas():
    s = []
    RED, REDS, GOLD, GOLDS = "#9a1e22", "#6a1216", "#d8b04a", "#9a7a2a"
    # crozier (staff) behind his right hand (viewer left)
    s.append(L("M-210,0 L-210,-1040", OUT, 22) + L("M-210,0 L-210,-1040", GOLD, 12))
    crook = "M-210,-1040 C-210,-1130 -110,-1150 -100,-1070 C-94,-1020 -150,-1010 -160,-1050"
    s.append(L(crook, OUT, 24) + L(crook, GOLD, 14))
    # robe + cope
    s.append(P("M-110,-760 L110,-760 L200,0 L-200,0 Z", "#efe9dc", 5))
    s.append(P("M-120,-770 C-60,-800 60,-800 120,-770 L250,-40 C120,-10 -120,-10 -250,-40 Z", RED, 6))
    s.append(F("M40,-790 C90,-786 116,-776 120,-770 L250,-40 C200,-30 150,-24 110,-20 C150,-300 120,-600 40,-790 Z", REDS))
    for sx in (-1, 1):
        s.append(L(f"M{sx*40},-790 L{sx*100},-14", OUT, 34) + L(f"M{sx*40},-790 L{sx*100},-14", GOLD, 24))
        for k in range(6):
            y = -700 + k * 120
            x = sx * (40 + (100 - 40) * (y + 790) / 776)
            s.append(f'<circle cx="{x:.0f}" cy="{y}" r="8" fill="{GOLDS}"/>')
    s.append(L("M-250,-40 C-120,-10 120,-10 250,-40", OUT, 30) + L("M-250,-40 C-120,-10 120,-10 250,-40", GOLD, 20))
    # arms: left holds staff, right raised in blessing
    s.append(tlimb([(-110, -740, 66), (-190, -600, 56), (-206, -620, 44)], RED, REDS))
    s.append(f'<circle cx="-208" cy="-626" r="32" fill="#f4efe4" stroke="{OUT}" stroke-width="4"/>')
    s.append(tlimb([(110, -740, 66), (190, -640, 56), (220, -800, 44)], RED, REDS))
    s.append(P("M200,-800 L240,-800 L242,-880 L226,-880 L224,-840 L214,-840 L212,-880 L198,-880 Z", "#f4efe4", 4))
    # head: face, beard, mitre
    s.append(P("M-62,-860 C-62,-930 62,-930 62,-860 C62,-800 40,-772 0,-772 C-40,-772 -62,-800 -62,-860 Z", "#e8c4a4", 5))
    s.append(P("M-70,-850 C-84,-760 -60,-640 0,-600 C60,-640 84,-760 70,-850 C50,-800 20,-790 0,-790 C-20,-790 -50,-800 -70,-850 Z", "#f6f2ea", 5))
    for k in range(5):
        s.append(L(f"M{-40 + k*20},-780 C{-44 + k*22},-720 {-30 + k*16},-680 {-20 + k*10},-640", "#c8c0b0", 2.5))
    s.append(P("M-44,-814 C-20,-830 -6,-820 0,-812 C6,-820 20,-830 44,-814 C30,-796 10,-800 0,-806 C-10,-800 -30,-796 -44,-814 Z", "#f6f2ea", 3.5))
    for sx in (-1, 1):
        s.append(L(f"M{sx*34},-858 C{sx*28},-850 {sx*16},-850 {sx*12},-858", "#3a2418", 4))     # closed, kindly eyes
        s.append(f'<circle cx="{sx*40}" cy="-836" r="10" fill="#e88a7a" opacity=".5"/>')
    s.append(P("M-74,-900 C-74,-1000 -40,-1080 0,-1120 C40,-1080 74,-1000 74,-900 Z", GOLD, 6))
    s.append(F("M0,-1120 C40,-1080 74,-1000 74,-900 L40,-900 C44,-990 30,-1060 0,-1120 Z", GOLDS))
    s.append(P("M-50,-910 C-50,-990 -24,-1050 0,-1080 C24,-1050 50,-990 50,-910 Z", RED, 4))
    s.append(L("M0,-1040 L0,-940 M-28,-1004 L28,-1004", GOLD, 9))
    s.append(P("M-78,-912 L78,-912 L78,-886 L-78,-886 Z", GOLD, 4))
    return "".join(s)

# ------------------------------------------------------------------ Krampus from behind, walking away with a full basket
def krampus_back(seed=21):
    s = []
    for sx, lift in ((-1, 0), (1, -30)):
        s.append(tlimb([(sx * 70, -190 + lift, 40), (sx * 80, -90 + lift, 30), (sx * 84, -40 + lift, 28)], SKIN, SKS))
        s.append(P(f"M{sx*84-34},{lift} L{sx*84-24},{-44+lift} L{sx*84+24},{-44+lift} L{sx*84+34},{lift} Z", "#120c0a", 4))
        s.append(P(shaggy([(sx * 20, -480), (sx * 160, -490), (sx * 176, -340), (sx * 136, -200 + lift), (sx * 120, -150 + lift), (sx * 30, -160 + lift)], 22, seed + sx), FUR, 5))
    s.append(P(shaggy([(-170, -850), (0, -880), (170, -850), (196, -700), (170, -560), (150, -440), (-150, -440), (-170, -560), (-196, -700)], 24, seed + 4), FUR, 5))
    s.append(strands(-150, -830, 150, -480, 24, seed + 2))
    s.append(L("M-160,-500 C-60,-480 60,-480 160,-500", OUT, 30) + L("M-160,-500 C-60,-480 60,-480 160,-500", "#3a2414", 22))
    s.append(chain([(150, -490), (190, -360), (120, -200)], 16))
    s.append(cowbell(-140, -486, 1.0, 12) + cowbell(140, -486, 1.0, -10))
    for sx in (-1, 1):
        s.append(tlimb([(sx * 160, -820, 90), (sx * 220, -650, 70), (sx * 236, -480, 52)], FUR, FURS))
        s.append(claw_hand(sx * 236, -470, 90 - sx * 8, .95))
    # head from behind: mane + horns
    s.append(f'<g transform="translate(0,-930) scale(.8)">'
             + horn(-1) + horn(1)
             + P(shaggy([(-150, -120), (0, -160), (150, -120), (180, 40), (130, 200), (0, 230), (-130, 200), (-180, 40)], 26, seed), FUR, 5)
             + "</g>")
    # basket (on top of the back), with straps
    bk = P("M-170,-1150 L170,-1150 L150,-800 L-150,-800 Z", "#7a5a30", 6)
    for k in range(11):
        bk += L(f"M-168,{-1130 + k*31} L168,{-1130 + k*31}", "#4a3418", 4)
    for k in range(10):
        bk += L(f"M{-160 + k*35},-1150 L{-142 + k*31},-800", "#5a4020", 3)
    bk += P("M-182,-1166 L182,-1166 L178,-1140 L-178,-1140 Z", "#8a6a3a", 5)
    s.append(f'<g transform="rotate(4 0 -980)">{bk}</g>')
    for sx in (-1, 1):
        s.append(L(f"M{sx*120},-1140 C{sx*130},-1000 {sx*150},-880 {sx*130},-800", "#3a2414", 16))
    return "".join(s)

def kid_legs():
    """two little striped-stocking legs + boots kicking out of a basket (local origin = basket rim centre)."""
    s = []
    for x0, a in ((-50, -24), (40, 18)):
        x1, y1 = x0 + math.sin(math.radians(a)) * 150, -150
        d = f"M{x0},20 L{x1:.0f},{y1}"
        s.append(L(d, OUT, 44) + L(d, "#e8e0d0", 34))
        for k in range(4):
            u = .2 + k * .2
            cx, cy = x0 + (x1 - x0) * u, 20 + (y1 - 20) * u
            s.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="15" fill="#b02a2a"/>')
        s.append(f'<g transform="translate({x1:.0f},{y1}) rotate({a})">' + P("M-24,-10 L24,-10 L28,-58 L-20,-58 Z", "#3a2418", 4)
                 + P("M-26,-58 L40,-58 C52,-58 54,-80 40,-82 L-26,-82 Z", "#3a2418", 4) + "</g>")
    s.append(f'<g transform="translate(110,-40) rotate(30)">' + P("M-20,0 C-24,-50 24,-50 20,0 Z", "#2a6a4a", 4) + P("M14,-30 C30,-40 34,-20 18,-14 Z", "#2a6a4a", 3) + "</g>")   # mitten
    return "".join(s)
