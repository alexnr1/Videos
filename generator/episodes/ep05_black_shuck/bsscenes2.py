#!/usr/bin/env python3
"""ep05 BLACK SHUCK v2 art -> art/*.svg: sharp, angular gothic-ink style (jagged fur, cold rim light, ink strands,
hatched shadows), a narrow English country lane with gnarled trees, iron streetlamps (the ticking clock) and layered
ground mist. Caption band y ~1330-1470 kept clear of eyes; the top band y 220-560 carries the hook / rule banners."""
import math, random, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.chdir(HERE)
from scenes3 import svg, inked, W, H, note, T, place, layer, finish
from lineup2 import P, F, L, OUT, pts
from swscenes import silh, stars, motes
from bsscenes import coal_eye, eye_pair, sky, clouds, mist, vapor, traveller, leafy, RED, RED2, HOT

K, KS, KH, KR = "#121016", "#060508", "#2e2a38", "#4a4660"      # fur: base, deep shadow, strand, rim strand
VP = (540, 980)
INK = "#08070a"

RIMDEFS = ('<defs><filter id="rimC" color-interpolation-filters="sRGB"><feFlood flood-color="#5a6684"/><feComposite in2="SourceAlpha" operator="in"/></filter>'
           '<filter id="rimW" color-interpolation-filters="sRGB"><feFlood flood-color="#9a6a3a"/><feComposite in2="SourceAlpha" operator="in"/></filter>'
           '<filter id="dim" color-interpolation-filters="sRGB"><feColorMatrix values=".5 0 0 0 0  0 .5 0 0 0  0 0 .56 0 0  0 0 0 1 0"/></filter></defs>')

def rimmed(art, rim="rimC", dx=-4, dy=-3, dim=False, op=.85):
    """the drawing itself (details kept) with a thin coloured rim peeking out on one side."""
    return RIMDEFS + f'<g filter="url(#{rim})" transform="translate({dx},{dy})" opacity="{op}">{art}</g>' + (f'<g filter="url(#dim)">{art}</g>' if dim else art)

def SP(d, fill, sw=5, extra=""):
    """sharp ink path: mitred corners (no soft cartoon joins)."""
    return f'<path d="{d}" fill="{fill}" stroke="{OUT}" stroke-width="{sw}" stroke-linejoin="miter" stroke-miterlimit="8" {extra}/>'

def HATCH():
    return ('<defs><pattern id="hx" width="15" height="15" patternUnits="userSpaceOnUse" patternTransform="rotate(38)">'
            '<line x1="0" y1="0" x2="0" y2="15" stroke="#000" stroke-width="4"/></pattern>'
            '<pattern id="hx2" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(-42)">'
            '<line x1="0" y1="0" x2="0" y2="12" stroke="#000" stroke-width="3"/></pattern></defs>')

def spiky(cx, cy, rx, ry, n, amp, seed, a0=0, a1=360):
    """jagged fur outline: sharp alternating spikes."""
    r = random.Random(seed)
    p = []
    for k in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * k / n)
        rr = 1 + amp * r.uniform(.3, 1.4) if k % 2 else 1 - amp * r.uniform(.1, .4)
        p.append((cx + math.cos(a) * rx * rr, cy + math.sin(a) * ry * rr))
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in p) + " Z"

def strands(cx, cy, rx, ry, n, seed, col=KH, ang=(60, 120), ln=(16, 34), w=3):
    r = random.Random(seed)
    o = []
    for _ in range(n):
        a = r.uniform(0, 6.283); q = math.sqrt(r.uniform(0, 1))
        x, y = cx + math.cos(a) * rx * q, cy + math.sin(a) * ry * q
        d = math.radians(r.uniform(*ang)); l_ = r.uniform(*ln)
        o.append(f"M{x:.0f},{y:.0f} l{math.cos(d)*l_:.0f},{math.sin(d)*l_:.0f}")
    return f'<path d="{" ".join(o)}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'

# =================================================================== Black Shuck, angular gothic (faces you; paws on y 1490)
SHUCK_EYES = (540, 970, 100)
HEAD = [(540, 902), (576, 908), (612, 930), (642, 958), (630, 972), (654, 992), (628, 1004), (644, 1030), (614, 1042), (598, 1076),
        (572, 1100), (540, 1114), (508, 1100), (482, 1076), (466, 1042), (436, 1030), (452, 1004), (426, 992), (450, 972), (438, 958),
        (468, 930), (504, 908)]

def shuck_head(mouth="snarl"):
    s = []
    s.append(SP(spiky(540, 1118, 150, 84, 58, .24, 31, 170, 370), K, 5))                 # ruff behind the jaw
    for sx in (-1, 1):   # tall blade ears
        s.append(SP(f"M{540+sx*58},944 L{540+sx*112},790 L{540+sx*96},880 L{540+sx*118},862 L{540+sx*100},960 Z", K, 5))
        s.append(F(f"M{540+sx*70},934 L{540+sx*104},832 L{540+sx*92},940 Z", "#3a1418"))
    s.append(SP("M" + " L".join(f"{x},{y}" for x, y in HEAD) + " Z", K, 6))
    s.append(strands(540, 1000, 90, 80, 70, 33, KH, (70, 110), (12, 26)))
    s.append(F("M540,904 L556,1040 L540,1092 L524,1040 Z", "#1e1b24"))                  # muzzle ridge
    s.append(L("M540,914 L548,1040", KR, 3, 'opacity=".7"'))
    for sx in (-1, 1):   # angular brow: a hard V over each eye (menace, not cartoon)
        s.append(SP(f"M{540+sx*12},962 L{540+sx*52},944 L{540+sx*96},950 L{540+sx*56},958 Z", "#26222e", 3))
        s.append(F(f"M{540+sx*20},990 L{540+sx*80},984 L{540+sx*90},1010 L{540+sx*30},1004 Z", KS))   # sunken sockets
        s.append(L(f"M{540+sx*96},1030 L{540+sx*120},1046 M{540+sx*92},1044 L{540+sx*112},1064", KR, 3))
    s.append(SP("M520,1046 L560,1046 L552,1066 L528,1066 Z", "#1a1820", 3))                 # nose
    if mouth == "snarl":
        s.append(SP("M494,1066 L520,1078 L540,1074 L560,1078 L586,1066 L578,1112 L540,1128 L502,1112 Z", "#2a0606", 4))
        teeth = []
        for k, x in enumerate(range(498, 584, 11)):   # jagged upper teeth, fangs at the corners
            h = 30 if k in (0, 7) else 14 + (k % 2) * 5
            teeth.append(f"M{x},{1070 + abs(x-540)//12} l5,{h} l5,-{h} Z")
        for k, x in enumerate(range(504, 578, 12)):   # lower teeth
            h = 22 if k in (0, 6) else 11
            teeth.append(f"M{x},{1114 - abs(x-540)//14} l5,-{h} l5,{h} Z")
        s.append(f'<path d="{" ".join(teeth)}" fill="#e8e0cc" stroke="{OUT}" stroke-width="2" stroke-linejoin="miter"/>')
        s.append(L("M520,1118 C518,1140 524,1160 520,1190", "#cfd8e0", 3, 'opacity=".55"'))
    else:
        s.append(SP("M506,1074 L540,1082 L574,1074 L566,1096 L540,1104 L514,1096 Z", "#2a0606", 3))
    return "".join(s)

def shuck2(mouth="snarl", body=True):
    s = []
    if body:
        s.append(SP(spiky(540, 1392, 178, 116, 70, .13, 11), K, 5))                     # haunches
        for sx in (-1, 1):   # gaunt angular forelegs
            x = 540 + sx * 64
            s.append(SP(f"M{x-30},1230 L{x+30},1230 L{x+24},1360 L{x+18},1440 L{x+30},1490 L{x-30},1490 L{x-22},1440 L{x-28},1360 Z", K, 5))
            s.append(L(f"M{x+sx*18},1250 L{x+sx*12},1430", KH, 4))
            for k in range(4):   # long hooked claws
                cx = x - 26 + k * 17
                s.append(SP(f"M{cx},1488 L{cx+4},1488 L{cx+sx*3+2},1516 Z", "#d6cdb8", 2))
        s.append(SP(spiky(540, 1210, 128, 168, 72, .15, 12), K, 5))                      # chest
        s.append(strands(540, 1230, 110, 150, 120, 13, KH, (70, 110), (16, 34)))
        for k in range(3):   # ribs under the fur
            y = 1230 + k * 36
            for sx in (-1, 1):
                s.append(L(f"M{540+sx*40},{y} Q{540+sx*90},{y-6} {540+sx*108},{y+22}", "#24202c", 5))
    s.append(shuck_head(mouth))
    return "".join(s)

def shuck_sil(mouth="snarl", rim="rimB"):
    """dark silhouette with a thin cold rim (for distant / emerging shots)."""
    return rimmed(shuck2(mouth), "rimC", -5, -4, dim=True)

# =================================================================== the lane, trees, lamps, mist
def hw(y):
    return 12 + (y - VP[1]) / (1920 - VP[1]) * 430

def lane(puddles=((470, 1500, 1.0), (640, 1240, .6)), glow=None):
    r = random.Random(5)
    L_, R_ = [], []
    y = VP[1]
    while y <= 1960:
        j = (y - VP[1]) / 940
        L_.append((VP[0] - hw(y) + r.uniform(-14, 14) * j, y)); R_.append((VP[0] + hw(y) + r.uniform(-14, 14) * j, y))
        y += 24
    o = [f'<polygon points="{pts(L_ + R_[::-1])}" fill="#1c1b20"/>']
    for _ in range(420):   # gravel + tar
        y = VP[1] + 940 * r.uniform(0, 1) ** 1.6
        x = VP[0] + r.uniform(-1, 1) * hw(y) * .95
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{.8 + (y-VP[1])/330:.1f}" fill="{r.choice(["#2c2b32", "#111014", "#34323a"])}"/>')
    for sx in (-.45, .45):  # worn wheel ruts
        o.append(f'<polygon points="{pts([(VP[0]+sx*8, VP[1]), (VP[0]+sx*14, VP[1]), (VP[0]+sx*hw(1960)*2*.42+60*sx, 1960), (VP[0]+sx*hw(1960)*2*.3, 1960)])}" fill="#26252c" opacity=".7"/>')
    for k in range(70):     # grass strip up the middle
        z = (k / 70) ** 1.7
        y = VP[1] + 940 * z
        x = VP[0] + r.uniform(-.06, .06) * hw(y)
        h = 4 + 40 * z
        o.append(f'<path d="M{x:.0f},{y:.0f} l{-h*.3:.0f},{-h:.0f} M{x:.0f},{y:.0f} l{h*.1:.0f},{-h*1.1:.0f} M{x:.0f},{y:.0f} l{h*.35:.0f},{-h*.8:.0f}" stroke="#1e2a20" stroke-width="{1+3*z:.1f}" fill="none"/>')
    for k in range(14):     # cracks
        y = VP[1] + 940 * r.uniform(.2, 1) ** 1.3
        x = VP[0] + r.uniform(-.8, .8) * hw(y)
        d = f"M{x:.0f},{y:.0f}"
        for s in range(4):
            x += r.uniform(-40, 40) * (y - VP[1]) / 900; y += r.uniform(-6, 12)
            d += f" L{x:.0f},{y:.0f}"
        o.append(L(d, "#0a090c", 3))
    for (px, py, s) in puddles:   # puddles catching the lamp light
        o.append(f'<ellipse cx="{px}" cy="{py}" rx="{120*s:.0f}" ry="{26*s:.0f}" fill="#2a3448" stroke="#0a0a0c" stroke-width="3"/>')
        if glow:
            o.append(f'<ellipse cx="{px + 30*s:.0f}" cy="{py}" rx="{20*s:.0f}" ry="{18*s:.0f}" fill="{glow}" opacity=".55" filter="url(#b10)"/>')
    for side, E in ((-1, L_), (1, R_)):   # crumbling edges + verge grass
        for (x, y) in E[::2]:
            j = (y - VP[1]) / 940
            h = 6 + 70 * j
            o.append(f'<path d="M{x:.0f},{y:.0f} l{side*h*.2:.0f},{-h:.0f} M{x+side*6:.0f},{y:.0f} l{side*h*.5:.0f},{-h*.9:.0f} M{x-side*4:.0f},{y:.0f} l{-side*h*.15:.0f},{-h*.7:.0f}" '
                     f'stroke="#141c16" stroke-width="{1+3*j:.1f}" fill="none"/>')
    return "".join(o)

def hedge2(side, seed, col="#0a0e0b", hi="#16201a", top=None):
    r = random.Random(seed)
    o = []
    y = VP[1] + 4
    while y < 2000:
        j = (y - VP[1]) / 940
        h = 30 + j * 1000
        x = VP[0] + side * (hw(y) + 20 + h * .3)
        rr = h * .42
        for k in range(3):
            o.append(f'<circle cx="{x + r.uniform(-rr*.3, rr*.3):.0f}" cy="{y - h*.5 + r.uniform(-rr*.4, rr*.4):.0f}" r="{rr*r.uniform(.7,1.1):.0f}" fill="{col}"/>')
        for k in range(int(5 + h / 40)):
            a = r.uniform(0, 6.28); q = r.uniform(.4, 1)
            lx, ly = x + math.cos(a) * rr * q, y - h * .5 + math.sin(a) * rr * q
            o.append(f'<path d="M{lx:.0f},{ly:.0f} l{max(3, rr*.09):.0f},{-max(2, rr*.05):.0f} l{-max(1, rr*.03):.0f},{max(3, rr*.08):.0f} Z" fill="{hi}" opacity=".8"/>')
        y += max(8, h * .2)
    return "".join(o)

def gnarl(x, y, ang, ln, w, depth, r, out, col):
    pts_ = [(x, y)]; a = ang; cx, cy = x, y
    for _ in range(3):
        a += r.uniform(-.38, .38); cx += math.cos(a) * ln / 3; cy += math.sin(a) * ln / 3; pts_.append((cx, cy))
    left, right = [], []
    for i, (px, py) in enumerate(pts_):
        if i < len(pts_) - 1: dx, dy = pts_[i + 1][0] - px, pts_[i + 1][1] - py
        n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n, dx / n
        ww = w * (1 - .4 * i / 3) / 2 * r.uniform(.85, 1.15)
        left.append((px + nx * ww, py + ny * ww)); right.append((px - nx * ww, py - ny * ww))
    out.append(f'<polygon points="{pts(left + right[::-1])}" fill="{col}"/>')
    if depth > 0 and w > 2:
        for _ in range(r.choice((2, 2, 3))):
            gnarl(cx, cy, a + r.uniform(-.9, .9), ln * r.uniform(.52, .72), w * .6, depth - 1, r, out, col)

def tree(x, y, h, lean=0, seed=1, col=INK, w=None, rim="rimB"):
    r = random.Random(seed)
    o = []
    for k in range(5):   # twisted roots
        a = math.pi + k * math.pi / 4 + r.uniform(-.2, .2)
        gnarl(x, y - 10, a if a < 2 * math.pi else a, h * .14, (w or h * .1) * .5, 1, r, o, col)
    gnarl(x, y, -math.pi / 2 + lean, h * .42, w or h * .11, 5, r, o, col)
    return rimmed("".join(o), "rimC", -3, -2, op=.45)

def lamppost(x, y, h, lit=True):
    s = h / 900
    glass = "#ffe0a0" if lit else "#22242a"
    o = [f'<g transform="translate({x},{y}) scale({s:.3f})">',
         SP("M-46,0 L46,0 L36,-70 L-36,-70 Z", "#141318", 4),
         SP("M-18,-70 L18,-70 L11,-770 L-11,-770 Z", "#17161c", 4),
         L("M-4,-80 L-2,-760", "#3a3846", 3),
         SP("M-26,-210 L26,-210 L22,-232 L-22,-232 Z", "#141318", 3), SP("M-20,-700 L20,-700 L18,-716 L-18,-716 Z", "#141318", 3),
         SP("M-70,-770 L70,-770 L70,-758 L-70,-758 Z", "#141318", 3),
         f'<circle cx="-72" cy="-764" r="8" fill="#141318" stroke="{OUT}" stroke-width="3"/><circle cx="72" cy="-764" r="8" fill="#141318" stroke="{OUT}" stroke-width="3"/>',
         SP("M-26,-776 L26,-776 L46,-880 L-46,-880 Z", glass, 5),
         L("M0,-776 L0,-880 M-13,-776 L-23,-880 M13,-776 L23,-880", "#141318", 3),
         SP("M-56,-880 L56,-880 L0,-940 Z", "#141318", 4), SP("M-8,-940 L8,-940 L0,-972 Z", "#141318", 3),
         '</g>']
    return "".join(o)

def lamp_glow(x, y, h, warm="#ffcf80"):
    s = h / 900
    cx, cy = x, y - 828 * s
    return (f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{300*s:.0f}" fill="{warm}" opacity=".26" filter="url(#b24)"/>'
            f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{90*s:.0f}" fill="#ffe8b8" opacity=".55" filter="url(#b10)"/>'
            f'<polygon points="{pts([(cx-40*s, cy+40*s), (cx+40*s, cy+40*s), (cx+380*s, y+20), (cx-380*s, y+20)])}" fill="{warm}" opacity=".07" filter="url(#b10)"/>'
            f'<ellipse cx="{x:.0f}" cy="{y+10:.0f}" rx="{330*s:.0f}" ry="{60*s:.0f}" fill="{warm}" opacity=".2" filter="url(#b24)"/>')

def signpost(x, y, s=1.0):
    """a broken, leaning wooden fingerpost: one arm BUNGAY, the other snapped off."""
    o = [f'<g transform="translate({x},{y}) rotate(-7) scale({s})">',
         SP("M-14,0 L14,0 L10,-560 L-10,-560 Z", "#3a2e22", 4), L("M-4,-20 L-2,-540", "#5a4a38", 3),
         SP("M-10,-560 L10,-560 L0,-586 Z", "#3a2e22", 3),
         SP("M8,-520 L250,-532 L276,-500 L252,-470 L8,-466 Z", "#5a4a36", 4),
         T(130, -486, "BUNGAY", 40, "#1a120a", "Special Elite"),
         L("M30,-518 L240,-528", "#7a6448", 2), L("M40,-476 L230,-480", "#2a2016", 2),
         SP("M-8,-430 L-80,-436 L-96,-418 L-84,-404 L-104,-396 L-8,-392 Z", "#5a4a36", 4),   # snapped arm, splintered
         L("M-60,-430 L-58,-400", "#2a2016", 3), '</g>']
    return "".join(o)

def ground_mist(y, h, op, seed, col="#6a7486", n=10):
    """thick, layered mist hugging the ground: stacked thin bands."""
    o = []
    for k in range(4):
        o.append(mist(y + k * h * .22, h * (.35 + .1 * k), op * (.5 + .15 * k), col, seed + k, n, "b24"))
    return "".join(o)

def night(gid="sk", y1=1000):
    return sky("#040509", "#141a26", y1, gid) + clouds(3, 40, y1 - 260, 14, "#10141e", .9)

# =================================================================== HOOK (0-5 s): the towering silhouette on the lane
LAMPS_HOOK = [(905, 1600, 980, True), (690, 1170, 330, True), (612, 1048, 130, False), (585, 1010, 70, False)]

def hook():
    b = [HATCH(), night(), f'<circle cx="300" cy="300" r="40" fill="#c8d0dc" opacity=".7" filter="url(#glow)"/>' + clouds(9, 280, 330, 4, "#0e121c", .9)]
    b.append(f'<rect x="0" y="{VP[1]-10}" width="1080" height="960" fill="#0b0d0f"/>')
    b.append(mist(VP[1] - 30, 120, .3, "#3a4454", 2))
    b.append(tree(1000, 1060, 760, .12, 4, "#07080b"))                                   # far right oak
    b.append(lane(glow="#ffcf80"))
    b.append(hedge2(1, 3, "#090c0a", "#131a15"))
    # the thing in the left hedge: head and shoulders tower over it, the rest is hedge and mist
    b.append(place(shuck_sil("snarl"), 320, 1270, 1.0, 540, 1490))
    b.append(mist(1050, 140, .35, "#4a5466", 41, 6))
    b.append(hedge2(-1, 2))
    for (x, y, h, lit) in LAMPS_HOOK:
        b.append(lamppost(x, y, h, lit))
    b.append(signpost(780, 1330, .62))
    b.append(tree(-30, 1960, 1300, -.12, 7, "#050608", 120))                             # the near gnarled oak, framing left
    b.append(ground_mist(1120, 240, .3, 51, "#56606f"))
    return finish(b, .42)

def hook_glow():   # lamp light (mode: flick)
    return layer("".join(lamp_glow(x, y, h) for (x, y, h, lit) in LAMPS_HOOK if lit))

def hook_eyes():   # crimson eyes of the silhouette (mode: eyes)
    x, y, g = SHUCK_EYES
    return layer(eye_pair(320, 1270 + (y - 1490) * 1.0, g * 1.0, 19, True))

def hook_phone():  # your hand + phone, bottom left (static)
    return layer(phone2(230, 1770, 12, .62, lit=True) + f'<g transform="translate(230,1770) rotate(12) scale(.62)">{lockscreen()}</g>')

def mistroll():    # (mode: fogd)
    return layer(ground_mist(1200, 260, .2, 61, "#5a6474") + mist(1600, 300, .08, "#6a7484", 66, 8))

# =================================================================== b02: the next streetlamp
def lamp():
    b = [HATCH(), night("skl", 1300)]
    b.append(f'<rect x="0" y="1300" width="1080" height="700" fill="#0a0c0e"/>')
    b.append(tree(140, 1500, 1300, .25, 21, "#06070a", 110))
    b.append(lamppost(700, 1900, 1650, False))
    b.append(hedge2(-1, 22))
    b.append(f'<g opacity=".95">{place(shuck_sil("closed"), 250, 1780, .55, 540, 1490)}</g>')   # low in the verge, under the lamp
    b.append(ground_mist(1520, 260, .3, 23, "#4a5464"))
    return finish(b, .42)

def lamp_glow1():  # (mode: dies) flickers, then goes out on "out."
    return layer(lamppost(700, 1900, 1650, True) + lamp_glow(700, 1900, 1650) + "".join(
        f'<circle cx="{700 + 160*math.cos(a):.0f}" cy="{530 + 120*math.sin(a):.0f}" r="4" fill="#ffe8c0" opacity=".7"/>' for a in (0.4, 1.9, 3.3, 5.1)))   # moths

def lamp_eyes():
    x, y, g = SHUCK_EYES
    return layer(eye_pair(250, 1780 + (y - 1490) * .55, g * .55, 12, True))

# =================================================================== the phone (b03 the planted detail, b15-16 the snap)
def phone2(x, y, rot=-6, s=1.0, lit=True):
    """your hand holding the phone; angular ink hand, knuckles and nails, no cartoon blob."""
    SK, SKS, SKH = "#c8a688", "#8a6a52", "#e0c2a4"
    o = [f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">',
         f'<circle cx="0" cy="-80" r="420" fill="#a8c4ff" opacity="{.16 if lit else 0}" filter="url(#b24)"/>',
         SP("M-240,-560 L240,-560 L250,520 L-250,520 Z", "#0c0c10", 7),                  # body
         '<rect x="-222" y="-536" width="444" height="1034" rx="10" fill="#050608"/>']
    # thumb (left edge) and fingers (right edge), angular
    o.append(SP("M-300,620 L-330,300 L-300,120 L-250,40 L-200,60 L-215,180 L-230,360 L-180,640 Z", SK, 6))
    o.append(F("M-300,600 L-322,310 L-296,150 L-270,320 L-250,600 Z", SKS))
    o.append(SP("M-262,48 L-214,36 L-200,64 L-246,80 Z", "#d8b8a0", 3))                    # thumbnail
    for k, y0 in enumerate((-180, -40, 100, 240)):
        o.append(SP(f"M236,{y0} L300,{y0-10} L322,{y0+40} L310,{y0+100} L236,{y0+110} Z", SK, 6))
        o.append(L(f"M286,{y0+6} L300,{y0+96}", SKS, 4))
        o.append(F(f"M236,{y0+70} L312,{y0+82} L310,{y0+100} L236,{y0+110} Z", SKS))
    o.append(SP("M-260,520 L260,520 L320,380 L330,700 L-330,700 L-300,520 Z", SK, 6))       # palm under the phone
    o.append(f'<path d="M-260,560 L260,560 L300,700 L-300,700 Z" fill="url(#hx)" opacity=".35"/>')
    o.append('</g>')
    return "".join(o)

def phone_bg():
    """close-up on the phone; the lane blurs behind it. The black glass reflects the night (and, later, more)."""
    b = [HATCH(), night("skp", 1100), f'<rect x="0" y="1060" width="1080" height="900" fill="#0d0e12"/>']
    for (x, y, r_) in ((880, 700, 60), (760, 860, 34), (180, 760, 46)):   # lamp bokeh
        b.append(f'<circle cx="{x}" cy="{y}" r="{r_*2.2:.0f}" fill="#ffcf80" opacity=".16" filter="url(#b24)"/><circle cx="{x}" cy="{y}" r="{r_}" fill="#ffd890" opacity=".22" filter="url(#b10)"/>')
    b.append(mist(1100, 300, .25, "#4a5464", 71))
    b.append(phone2(540, 960, -6, 1.0, lit=False))
    # the black glass: a faint reflection of you, the branches and the sky
    b.append('<defs><clipPath id="gl"><rect x="-222" y="-536" width="444" height="1034" rx="10"/></clipPath></defs>'
             '<g transform="translate(540,960) rotate(-6)"><g clip-path="url(#gl)">'
             '<rect x="-222" y="-536" width="444" height="1034" fill="#10141c"/>'
             '<path d="M-260,-560 C-120,-420 -60,-380 40,-500 M-260,-300 C-140,-360 -100,-420 -80,-560" stroke="#06070a" stroke-width="14" fill="none"/>'
             '<path d="M-90,500 C-90,300 -40,200 30,180 C100,200 150,300 150,500 Z" fill="#06070a"/><circle cx="30" cy="110" r="80" fill="#06070a"/>'
             '<path d="M-222,-536 L60,-536 L-222,-100 Z" fill="#fff" opacity=".05"/></g></g>')
    return finish(b, .42)

def lockscreen():
    o = [
         '<rect x="-222" y="-536" width="444" height="1034" rx="10" fill="#1a2a4a"/>',
         '<rect x="-222" y="-536" width="444" height="1034" rx="10" fill="#6a8acc" opacity=".22"/>',
         T(0, -300, "3:00", 190, "#f4f6ff", "Anton"), T(0, -200, "THURSDAY  14 DECEMBER", 30, "#c8d4f4", "Special Elite"),
         '<rect x="120" y="-516" width="70" height="28" rx="6" fill="none" stroke="#dfe6ff" stroke-width="4"/><rect x="126" y="-510" width="12" height="16" fill="#ff4a3a"/>',
         T(0, 380, "No Service", 34, "#dfe6ff", "Special Elite"),
         '<circle cx="168" cy="-420" r="5" fill="#ff3a10" opacity=".35"/><circle cx="190" cy="-420" r="5" fill="#ff3a10" opacity=".35"/>']   # the detail, hiding in plain sight
    return "".join(o)

def phone_lit():   # lock screen 3:00 (mode: lit) -- goes black for one second in the snap
    return layer(f'<g transform="translate(540,960) rotate(-6)">{lockscreen()}</g>')

def phone_eyes():  # in the black glass, right over your reflected shoulder (mode: appear)
    return layer('<g transform="translate(540,960) rotate(-6)"><defs><clipPath id="gl2"><rect x="-222" y="-536" width="444" height="1034" rx="10"/></clipPath></defs>'
                 f'<g clip-path="url(#gl2)"><g opacity=".8">{place(shuck_sil("snarl"), 120, 80, .5, 540, 1000)}</g>'
                 f'{eye_pair(120, 80 + (970 - 1000) * .5, 50, 11, True)}</g></g>')

# =================================================================== b04 reveal
def reveal():
    b = [HATCH(), night("skr", 1000), mist(VP[1] - 30, 140, .3, "#3a4454", 13)]
    b.append(f'<rect x="0" y="{VP[1]-10}" width="1080" height="960" fill="#0b0d0f"/>')
    b.append(lane(puddles=((300, 1700, 1.1),), glow="#ffcf80"))
    b.append(hedge2(-1, 6)); b.append(hedge2(1, 7, "#090c0a", "#131a15"))
    b.append(lamppost(930, 1500, 820, True))
    b.append(f'<ellipse cx="540" cy="1600" rx="330" ry="50" fill="#000" opacity=".6" filter="url(#b10)"/>')
    b.append(place(rimmed(shuck2("snarl"), "rimW", -5, -4), 540, 1590, 1.5, 540, 1490))
    b.append(tree(1120, 1960, 1300, .15, 9, "#050608", 100))
    return finish(b, .42)

def reveal_glow():  # (mode: flick)
    return layer(lamp_glow(930, 1500, 820))

def reveal_eyes():
    x, y, g = SHUCK_EYES
    return layer(eye_pair(540, 1590 + (y - 1490) * 1.5, g * 1.5, 26, True))

def reveal_breath():
    return layer(vapor(520, 1590 + (1110 - 1490) * 1.5, 1.4, .3))

# =================================================================== title (text is HTML)
def title():
    b = [HATCH(), '<rect width="1080" height="1920" fill="#060508"/>', mist(900, 700, .3, "#2a3040", 31, 10)]
    b.append(place(rimmed(shuck_head("snarl"), "rimC", -4, -3), 540, 1080, 2.2, 540, 1000))
    b.append(eye_pair(540, 1080 + (970 - 1000) * 2.2, 220, 34))
    b.append(f'<rect x="0" y="1300" width="1080" height="620" fill="#060508" opacity=".85" filter="url(#b24)"/>')
    return finish(b, .4)

# =================================================================== RULE 1: never look at its eyes
def rule1():
    b = [HATCH(), '<rect width="1080" height="1920" fill="#050406"/>', mist(980, 800, .25, "#3a2626", 41, 10)]
    b.append(place(rimmed(shuck_head("snarl"), "rimW", -4, -3), 540, 1000, 2.7, 540, 1000))
    b.append(f'<rect x="0" y="1260" width="1080" height="700" fill="#050406" opacity=".8" filter="url(#b24)"/>')
    return finish(b, .4)

def rule1_eyes():
    return layer(eye_pair(540, 1000 + (970 - 1000) * 2.7, 270, 46, True))

# =================================================================== b06 eyes on your shoes (its paws come into view)
def shoes():
    b = [HATCH(), '<rect width="1080" height="1920" fill="#17161a"/>']
    r = random.Random(14)
    for _ in range(1300):
        b.append(f'<circle cx="{r.uniform(0,1080):.0f}" cy="{r.uniform(0,1920):.0f}" r="{r.uniform(1.5,5):.1f}" fill="{r.choice(["#24232a", "#0d0c10", "#302e36"])}"/>')
    for _ in range(40):
        x = r.uniform(380, 700); y = r.uniform(0, 1920)
        b.append(f'<path d="M{x:.0f},{y:.0f} l-6,-26 M{x:.0f},{y:.0f} l4,-30 M{x:.0f},{y:.0f} l12,-22" stroke="#1c2a1e" stroke-width="4"/>')   # grass strip
    b.append(f'<rect width="1080" height="1920" fill="url(#hx)" opacity=".18"/>')
    # your boots, from above: scuffed leather, laces, jeans
    for sx in (-1, 1):
        x = 540 + sx * 150
        b.append(SP(f"M{x-96},1960 L{x-88},1560 L{x+88},1560 L{x+96},1960 Z", "#232b3c", 6))
        b.append(f'<path d="M{x+10},1560 L{x+88},1560 L{x+96},1960 L{x+30},1960 Z" fill="url(#hx)" opacity=".5"/>')
        b.append(SP(f"M{x-92},1560 L{x-104},1360 L{x-70},1210 L{x-20},1170 L{x+20},1170 L{x+70},1210 L{x+104},1360 L{x+92},1560 Z", "#3a2a1e", 6))
        b.append(F(f"M{x-60},1240 L{x+60},1240 L{x+70},1520 L{x-70},1520 Z", "#2a1e14"))
        for k in range(5):
            y = 1270 + k * 46
            b.append(L(f"M{x-44},{y} L{x+44},{y+18} M{x+44},{y} L{x-44},{y+18}", "#8a7a64", 4))
        b.append(L(f"M{x-70},1230 L{x-30},1190", "#6a5440", 4))
    # ...and right in front of them, at the top edge of your view: its forepaws
    for sx in (-1, 1):
        x = 540 + sx * 170
        b.append(SP(f"M{x-110},-40 L{x+110},-40 L{x+120},400 L{x+140},560 L{x-140},560 L{x-120},400 Z", K, 6))
        b.append(strands(x, 250, 100, 260, 60, 70 + sx, KH, (80, 100), (20, 40)))
        for k in range(4):
            cx = x - 110 + k * 72
            b.append(SP(f"M{cx},556 L{cx+24},556 L{cx+14},640 Z", "#d6cdb8", 3))
    b.append(note(540, 820, "don't look up.", 56, "#f3e3b8", -4))
    return finish(b, .42)

def shoes_breath():   # its breath, rolling down over the top of the frame (mode: breathe)
    return layer(vapor(470, 140, 3.0, .32))

# =================================================================== RULE 2: never run
def rule2():
    b = [HATCH(), night("sk2", 1080), mist(1040, 220, .28, "#3a4454", 51)]
    b.append(f'<rect x="0" y="1040" width="1080" height="900" fill="#0b0d10"/>')
    b.append(f'<g transform="translate(0,120)">{lane(puddles=((760, 1700, .9),), glow="#ffcf80")}</g>')
    b.append(lamppost(860, 1180, 420, False)); b.append(lamppost(250, 1120, 300, False))
    c = []
    c.append(SP(spiky(420, 1070, 120, 100, 46, .14, 61, 180, 360), K, 5))   # shoulder blades
    c.append(SP(spiky(660, 1070, 120, 100, 46, .14, 62, 180, 360), K, 5))
    c.append(strands(540, 1040, 230, 60, 60, 63, KH, (240, 300), (14, 26)))
    for sx in (-1, 1):
        x0, y0 = 540 + sx * 150, 1080
        c.append(SP(f"M{x0-34},{y0} L{x0+34},{y0} L{x0+sx*130+30},{y0+190} L{x0+sx*150+26},{y0+260} L{x0+sx*150-34},{y0+260} L{x0+sx*120-30},{y0+200} Z", K, 5))
        for k in range(4):
            cx = x0 + sx * 150 - 30 + k * 18
            c.append(SP(f"M{cx},{y0+258} L{cx+5},{y0+258} L{cx+sx*3+2},{y0+290} Z", "#d6cdb8", 2))
    c.append(place(shuck_head("snarl"), 540, 1150, 1.25, 540, 1000))
    b.append(rimmed("".join(c), "rimC", -4, -3))
    b.append(ground_mist(1360, 200, .22, 52, "#56606f"))
    return finish(b, .42)

def rule2_eyes():
    return layer(eye_pair(540, 1150 + (970 - 1000) * 1.25, 125, 21, True))

# =================================================================== b09 the hedge keeps pace
def hedge():
    b = [HATCH(), night("skh", 980), f'<circle cx="860" cy="300" r="34" fill="#c8d0dc" opacity=".7" filter="url(#glow)"/>']
    b.append(mist(VP[1] - 20, 120, .3, "#3a4454", 62))
    b.append(f'<rect x="0" y="{VP[1]-6}" width="1080" height="960" fill="#0b0d0f"/>')
    b.append(lane(puddles=((620, 1500, .9),), glow="#ffcf80"))
    b.append(hedge2(1, 63, "#090c0a", "#131a15"))
    for (x, y, h, lit) in ((820, 1350, 560, True), (640, 1070, 170, False)):
        b.append(lamppost(x, y, h, lit))
    b.append(tree(1060, 1960, 1300, -.25, 64, "#050608", 100))
    b.append(ground_mist(1100, 200, .25, 65, "#56606f"))
    return finish(b, .42)

def hedge_glow():
    return layer(lamp_glow(820, 1350, 560))

def hedge_front():   # the near hedge on your left, with dark gaps you can see into (mode: breatheH)
    o = [leafy(-160, 300, 300, 1760, 65, 80)]
    o.append(f'<ellipse cx="300" cy="1010" rx="110" ry="62" fill="#020302" opacity=".9" filter="url(#b10)"/>')
    o.append(f'<ellipse cx="170" cy="660" rx="72" ry="44" fill="#020302" opacity=".9" filter="url(#b10)"/>')
    o.append(f'<rect x="-40" y="300" width="460" height="1500" fill="url(#hx)" opacity=".25"/>')
    return layer(HATCH() + "".join(o))

def hedge_eyes():
    return layer(eye_pair(300, 1006, 64, 12, False) + f'<g opacity=".5">{coal_eye(156, 650, 5, False)}{coal_eye(188, 652, 5, False)}</g>')

def hedge_breath():
    return layer(vapor(430, 1020, 1.2, .35))

# =================================================================== RULE 3: never turn around
LAMPS_BEHIND = [(880, 1500, 700), (700, 1150, 300)]
def shadow():
    b = [HATCH(), night("sks", 980), mist(VP[1] - 10, 120, .3, "#3a4454", 71)]
    b.append(f'<rect x="0" y="{VP[1]-6}" width="1080" height="960" fill="#0b0c0e"/>')
    b.append(lane(puddles=((360, 1620, 1.0),), glow="#ff5a2a"))
    b.append(hedge2(-1, 72)); b.append(hedge2(1, 73, "#090c0a", "#131a15"))
    for (x, y, h) in LAMPS_BEHIND:
        b.append(lamppost(x, y, h, False))
    b.append('<defs><radialGradient id="redlight" cx=".5" cy="1.05" r=".75"><stop offset="0" stop-color="#ff3a10" stop-opacity=".5"/>'
             '<stop offset=".55" stop-color="#ff3a10" stop-opacity=".12"/><stop offset="1" stop-color="#ff3a10" stop-opacity="0"/></radialGradient></defs>'
             '<rect width="1080" height="1920" fill="url(#redlight)"/>')
    b.append(ground_mist(1080, 200, .25, 74, "#5a5060"))
    return finish(b, .42)

def shadow_me():
    return layer('<g opacity=".88"><path d="M500,1960 L506,1700 L520,1420 L526,1236 L512,1196 L518,1168 L540,1158 L562,1168 L568,1196 L554,1236 '
                 'L560,1420 L574,1700 L580,1960 Z" fill="#050304"/>'
                 '<path d="M520,1262 L470,1462 L482,1468 L532,1292 Z M560,1262 L610,1462 L598,1468 L548,1292 Z" fill="#050304"/></g>')

def shadow_dog():  # (mode: loom) jagged, angular: ears like blades
    return layer('<g opacity=".82"><path d="M240,1960 L300,1720 L360,1500 L410,1280 L430,1150 L446,1050 L404,880 L452,960 L470,930 L496,990 '
                 'L540,972 L584,990 L610,930 L628,960 L676,880 L634,1050 L650,1150 L670,1280 L720,1500 L780,1720 L840,1960 Z" fill="#020102"/></g>')

def paws():
    b = [HATCH(), night("skw", 1000), mist(980, 160, .3, "#3a4454", 81)]
    b.append(f'<polygon points="{pts([(-200, 1000), (1280, 1000), (1280, 1960), (-200, 1960)])}" fill="#1a191d"/>')
    r = random.Random(82)
    for _ in range(700):
        y = r.uniform(1000, 1920)
        b.append(f'<ellipse cx="{r.uniform(0,1080):.0f}" cy="{y:.0f}" rx="{1+(y-1000)/130:.1f}" ry="{.6+(y-1000)/380:.1f}" fill="{r.choice(["#2a2830", "#0e0d10"])}"/>')
    b.append(f'<rect x="0" y="1000" width="1080" height="960" fill="url(#hx2)" opacity=".18"/>')
    b.append(place(silh(traveller(False), "rimB", 3, -3), 600, 1130, .42))
    for (x, y, h, lit) in ((360, 1040, 120, True), (760, 1060, 150, False), (900, 1110, 240, False)):
        b.append(lamppost(x, y, h, lit))
    b.append(f'<circle cx="360" cy="930" r="60" fill="#ffcf80" opacity=".35" filter="url(#b24)"/>')
    for k, (x, y, s) in enumerate(((560, 1110, .25), (500, 1190, .35), (590, 1300, .5), (480, 1460, .7))):
        b.append(f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="60" ry="30" fill="#0a0404"/>'
                 + "".join(f'<ellipse cx="{dx}" cy="-40" rx="16" ry="11" fill="#0a0404"/>' for dx in (-44, -15, 15, 44))
                 + f'<ellipse cx="0" cy="0" rx="64" ry="34" fill="none" stroke="#ff5a1a" stroke-width="5" opacity=".55" filter="url(#glow)"/></g>')
    b.append(ground_mist(1040, 140, .25, 83, "#4a5464"))
    return finish(b, .42)

def paw_big():
    o = ['<ellipse cx="540" cy="-60" rx="700" ry="260" fill="#0a080c"/>']
    for sx, y0 in ((-1, 1640), (1, 1760)):
        x = 540 + sx * 260
        o.append(SP(f"M{x-110},-60 L{x-130},{y0-500} L{x-150},{y0-160} L{x-170},{y0} L{x+170},{y0} L{x+150},{y0-160} L{x+140},{y0-500} L{x+110},-60 Z", K, 7))
        o.append(strands(x, y0 - 700, 120, 700, 160, 90 + sx, KH, (80, 100), (24, 50), 4))
        rr = random.Random(sx + 9)
        for k in range(16):
            yy = y0 - 900 + k * 56
            o.append(F(f"M{x-140},{yy} l-{rr.uniform(18,30):.0f},{rr.uniform(10,20):.0f} l{rr.uniform(20,30):.0f},12 Z", K))
            o.append(F(f"M{x+135},{yy} l{rr.uniform(18,30):.0f},{rr.uniform(10,20):.0f} l-{rr.uniform(20,30):.0f},12 Z", K))
        for k in range(4):
            cx = x - 120 + k * 80
            o.append(SP(f"M{cx-12},{y0-10} L{cx+14},{y0-10} L{cx+6},{y0+64} Z", "#d8d0c0", 3))
    return layer("".join(o))

def lamps_die():   # (mode: dieseq) the lamps behind you going out one by one
    return layer(lamp_glow(360, 1040, 120) + lamp_glow(760, 1060, 150) + lamp_glow(900, 1110, 240))

# =================================================================== b13 the cottage at the end of the lane
def cottage():
    b = [HATCH(), night("skc", 1050), f'<circle cx="250" cy="330" r="38" fill="#c8d0dc" opacity=".7" filter="url(#glow)"/>']
    b.append(f'<rect x="0" y="1040" width="1080" height="900" fill="#0b0c0e"/>')
    # flint cottage, thatch, a lit window, a chimney
    b.append(SP("M560,1060 L560,860 L860,860 L860,1060 Z", "#2a2a30", 5))
    b.append(f'<rect x="560" y="860" width="300" height="200" fill="url(#hx2)" opacity=".35"/>')
    b.append(SP("M520,880 L620,740 L800,740 L900,880 Z", "#2a2216", 5))
    b.append(f'<path d="M540,876 L630,752 M600,876 L660,752 M680,876 L720,752 M760,876 L780,752 M840,876 L840,752" stroke="#1a140c" stroke-width="4"/>')
    b.append(SP("M800,760 L800,680 L840,680 L840,780 Z", "#26262c", 4))
    b.append(SP("M600,920 L680,920 L680,990 L600,990 Z", "#ffcf80", 4) + L("M640,920 L640,990 M600,955 L680,955", "#2a2016", 4))
    b.append(f'<circle cx="640" cy="955" r="120" fill="#ffcf80" opacity=".25" filter="url(#b24)"/>')
    b.append(SP("M740,950 L800,950 L800,1060 L740,1060 Z", "#3a2416", 4))
    b.append(f'<g transform="translate(0,80)">{lane(puddles=((430, 1640, 1.0),), glow="#ff5a2a")}</g>')
    b.append(tree(240, 1100, 900, -.1, 91, "#06070a", 80))
    b.append(lamppost(880, 1300, 420, True))
    b.append(place(silh(traveller(False), "rimA", 3, -3), 520, 1390, .55))
    b.append('<defs><radialGradient id="red2" cx=".5" cy="1.08" r=".7"><stop offset="0" stop-color="#ff3a10" stop-opacity=".45"/>'
             '<stop offset="1" stop-color="#ff3a10" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#red2)"/>')
    b.append(ground_mist(1150, 220, .25, 92, "#56606f"))
    return finish(b, .42)

def cottage_glow():
    return layer(lamp_glow(880, 1300, 420))

# =================================================================== b14 home: the bolt (relief -- warm light)
def home():
    b = [HATCH(), '<rect width="1080" height="1920" fill="#120d0a"/>']
    b.append(SP("M150,120 L930,120 L930,1960 L150,1960 Z", "#3a2416", 8))
    for (x0, y0, x1, y1) in ((210, 620, 510, 1120), (570, 620, 870, 1120), (210, 1200, 510, 1820), (570, 1200, 870, 1820)):
        b.append(SP(f"M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z", "#30200f", 5))
        b.append(L(f"M{x0+14},{y0+14} L{x1-14},{y0+14}", "#4a321e", 4))
        b.append(f'<path d="M{x1-40},{y0} L{x1},{y0} L{x1},{y1} L{x1-40},{y1} Z" fill="url(#hx)" opacity=".35"/>')
    b.append(SP("M260,190 L820,190 L820,520 L260,520 Z", "#14161c", 6))
    b.append('<rect x="272" y="202" width="536" height="306" fill="#2a3448"/>')
    r = random.Random(91)
    b.append("".join(f'<circle cx="{r.uniform(276,804):.0f}" cy="{r.uniform(206,504):.0f}" r="{r.uniform(2,6):.0f}" fill="#c8d4e4" opacity=".2"/>' for _ in range(160)))
    b.append(L("M540,190 L540,520 M260,355 L820,355", "#14161c", 10))
    b.append(f'<circle cx="760" cy="1050" r="26" fill="#c9a04a" stroke="{OUT}" stroke-width="4"/>')
    b.append(SP("M720,1120 L800,1120 L800,1180 L720,1180 Z", "#c9a04a", 4) + f'<rect x="752" y="1136" width="16" height="30" rx="6" fill="#2a1a0a"/>')
    b.append(SP("M640,880 L720,880 L720,940 L640,940 Z", "#8a8a90", 4))
    b.append('<defs><radialGradient id="warm" cx=".15" cy=".2" r=".9"><stop offset="0" stop-color="#ffcf80" stop-opacity=".35"/>'
             '<stop offset="1" stop-color="#ffcf80" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#warm)"/>')
    return finish(b, .5)

def home_bolt():
    return layer(SP("M760,872 L960,872 L960,948 L760,948 Z", "#a8a8ae", 5) + L("M820,872 L820,820", "#a8a8ae", 18)
                 + f'<circle cx="820" cy="812" r="18" fill="#c8c8ce" stroke="{OUT}" stroke-width="4"/>'
                 + SP("M840,760 L900,712 L990,722 L1040,800 L1100,980 L980,1040 L940,950 L880,890 L846,856 L832,800 Z", "#c8a688", 6)
                 + L("M900,730 L960,820 M940,724 L1000,830", "#8a6a52", 4))

# =================================================================== b17 CLIMAX: the bathroom mirror, over your shoulder
def mirror():
    b = [HATCH(), '<rect width="1080" height="1920" fill="#0c0b0a"/>']
    r = random.Random(17)
    for row in range(26):    # grimy Victorian tiles
        for col in range(10):
            x, y = col * 110 - (55 if row % 2 else 0), row * 74
            b.append(f'<rect x="{x}" y="{y}" width="108" height="72" fill="#3a3632" opacity="{r.uniform(.35,.6):.2f}"/>')
    b.append(f'<rect width="1080" height="1920" fill="url(#hx2)" opacity=".22"/>')
    b.append(f'<circle cx="560" cy="40" r="260" fill="#e8d0a0" opacity=".14" filter="url(#b24)"/><circle cx="560" cy="30" r="22" fill="#f4e2b8" filter="url(#glow)"/>')   # bare bulb
    # the antique mirror: arched, tarnished gilt, dusty
    frame = "M260,1270 L260,520 C260,300 400,190 600,190 C800,190 940,300 940,520 L940,1270 Z"
    glass = "M300,1240 L300,530 C300,330 430,230 600,230 C770,230 900,330 900,530 L900,1240 Z"
    b.append(SP(frame, "#6a5226", 9))
    b.append(L(frame.replace(" Z", ""), "#9a7a3a", 4, 'opacity=".7"'))
    g = [f'<path d="{glass}" fill="#0c0c10"/>',
         '<rect x="300" y="900" width="600" height="400" fill="#2a2622" opacity=".5"/>']                   # reflected tiles, lower
    # Black Shuck, right behind your reflected shoulder
    g.append(place(rimmed(shuck_head("snarl"), "rimW", -4, -3), 745, 770, 1.15, 540, 1000))
    g.append(SP("M600,1260 L640,1110 L700,1040 L780,1010 L860,1060 L900,1180 L900,1260 Z", K, 5))       # its shoulder
    g.append(strands(760, 1140, 120, 90, 50, 171, KH))
    # your reflection: head and shoulders, lit only at the edges (no cartoon face)
    g.append(SP("M330,1260 L360,1100 L420,1040 L480,1020 L520,1020 L590,1040 L640,1100 L670,1260 Z", "#0a090c", 5))
    g.append(SP("M432,860 L452,790 L500,760 L548,770 L582,812 L588,880 L574,950 L548,1000 L500,1016 L462,990 L440,940 Z", "#0e0c10", 5))
    g.append(L("M452,790 L500,760 L548,770 L582,812 L588,880 L574,950 L548,1000", "#c8a07a", 5, 'opacity=".7"'))   # rim light: crown, cheek, jaw
    g.append(L("M360,1100 L420,1040 L480,1020", "#c8a07a", 4, 'opacity=".5"'))
    g.append(L("M548,880 L560,910 L548,918", "#a8845e", 3, 'opacity=".55"'))                              # nose edge
    g.append(f'<circle cx="534" cy="862" r="4" fill="#e8e0d0" opacity=".7"/><circle cx="478" cy="866" r="3" fill="#e8e0d0" opacity=".5"/>')   # glints of your eyes
    # dust, foxing, a smear
    for _ in range(260):
        g.append(f'<circle cx="{r.uniform(300,900):.0f}" cy="{r.uniform(230,1240):.0f}" r="{r.uniform(1,3):.1f}" fill="#c8c0b0" opacity="{r.uniform(.08,.25):.2f}"/>')
    for _ in range(14):
        g.append(f'<circle cx="{r.uniform(300,900):.0f}" cy="{r.uniform(230,1240):.0f}" r="{r.uniform(10,34):.0f}" fill="#6a5a3a" opacity=".12" filter="url(#b10)"/>')
    g.append('<path d="M330,600 C420,520 520,560 560,500" stroke="#c8c0b0" stroke-width="40" opacity=".05" fill="none"/>')
    b.append(f'<defs><clipPath id="glass"><path d="{glass}"/></clipPath></defs><g clip-path="url(#glass)">{"".join(g)}</g>')
    # the basin
    b.append(SP("M220,1330 L980,1330 L940,1430 C900,1500 320,1500 260,1430 Z", "#c8c2b4", 6))
    b.append(f'<path d="M260,1430 C320,1500 900,1500 940,1430 L940,1460 C900,1530 320,1530 260,1460 Z" fill="url(#hx)" opacity=".35"/>')
    b.append(SP("M580,1290 L620,1290 L624,1330 L576,1330 Z", "#8a8a90", 4) + SP("M560,1260 L640,1260 L640,1290 L560,1290 Z", "#9a9aa0", 4))
    # YOU, over the shoulder: dark head and shoulder, bottom left, rim-lit by the bulb
    me = ("M-60,1960 L-40,1640 L40,1520 L150,1470 L190,1400 L170,1300 L190,1200 L250,1140 L330,1130 L400,1160 L440,1230 "
          "L446,1320 L420,1400 L440,1480 L560,1560 L640,1700 L680,1960 Z")
    b.append(SP(me, "#050406", 6))
    b.append(L("M190,1200 L250,1140 L330,1130 L400,1160 L440,1230", "#c8a07a", 5, 'opacity=".55"'))
    b.append(f'<path d="{me}" fill="url(#hx)" opacity=".2"/>')
    hair = random.Random(4)
    b.append("".join(L(f"M{x:.0f},{1150 + (x-250)**2/900:.0f} l{hair.uniform(-14,14):.0f},-{hair.uniform(14,30):.0f}", "#0a0808", 5) for x in [hair.uniform(200, 430) for _ in range(40)]))
    return finish(b, .42)

def mirror_eyes():
    x, y, g = SHUCK_EYES
    return layer(f'<defs><clipPath id="glass2"><path d="M300,1240 L300,530 C300,330 430,230 600,230 C770,230 900,330 900,530 L900,1240 Z"/></clipPath></defs>'
                 f'<g clip-path="url(#glass2)">{eye_pair(745, 770 + (y - 1000) * 1.15, g * 1.15, 21, True)}</g>')

def mirror_crack():   # (mode: crack) the glass shatters on the boom
    r = random.Random(5)
    o = []
    cx, cy = 690, 800
    for k in range(13):
        a = k / 13 * 6.283 + r.uniform(-.2, .2)
        x, y, d = cx, cy, f"M{cx},{cy}"
        for s in range(5):
            a += r.uniform(-.35, .35); ln = r.uniform(70, 150)
            x += math.cos(a) * ln; y += math.sin(a) * ln
            d += f" L{x:.0f},{y:.0f}"
        o.append(L(d, "#050506", 8) + L(d, "#e8ecf4", 2.5, 'opacity=".85"'))
    for k in range(3):
        rr = 90 + k * 110
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="none" stroke="#e8ecf4" stroke-width="2" stroke-dasharray="{r.randint(30,70)} {r.randint(40,90)}" opacity=".6"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="30" fill="#e8ecf4" opacity=".55"/>')
    return layer('<defs><clipPath id="glass3"><path d="M300,1240 L300,530 C300,330 430,230 600,230 C770,230 900,330 900,530 L900,1240 Z"/></clipPath></defs>'
                 f'<g clip-path="url(#glass3)">{"".join(o)}</g>')

NAMES = ["hook", "hook_glow", "hook_eyes", "hook_phone", "mistroll", "lamp", "lamp_glow1", "lamp_eyes", "phone_bg", "phone_lit", "phone_eyes",
         "reveal", "reveal_glow", "reveal_eyes", "reveal_breath", "title", "rule1", "rule1_eyes", "shoes", "shoes_breath",
         "rule2", "rule2_eyes", "hedge", "hedge_glow", "hedge_front", "hedge_eyes", "hedge_breath",
         "shadow", "shadow_me", "shadow_dog", "paws", "paw_big", "lamps_die", "cottage", "cottage_glow", "home", "home_bolt",
         "mirror", "mirror_eyes", "mirror_crack", "motes"]
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for k in sys.argv[1:] or NAMES:
        open(f"art/{k}.svg", "w").write(globals()[k]())
        print("wrote", k)
