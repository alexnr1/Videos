#!/usr/bin/env python3
"""ep03 KRAMPUS story scenes -> art/*.svg  (caption band: art y ~1200-1450 kept clear of faces/text)"""
import math, random, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.chdir(HERE)
import scenes3 as S3
from scenes3 import svg, inked, paper, vig, W, H, note, T, place, layer, finish, NOTE, arrow
from lineup2 import P, F, L, tlimb, rot, chain, OUT, pts
from legends import floating
import krampus as K

rng = random.Random(1205)
SNOW, SNOWS = "#e9edf2", "#aab4c2"

# ------------------------------------------------------------------ shared pieces
def stars(n=70, y1=900, seed=2):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(0,1080):.0f}" cy="{r.uniform(0,y1):.0f}" r="{r.uniform(1,2.6):.1f}" fill="#f4ecd4" opacity="{r.uniform(.3,.9):.2f}"/>' for _ in range(n))

def mountains(base, col, seed, hmin=300, hmax=700, cap=True, step=(140, 260)):
    r = random.Random(seed)
    x, ptsl = -100, [(-100, base)]
    peaks = []
    while x < 1180:
        x += r.uniform(*step) / 2
        y = base - r.uniform(hmin, hmax)
        ptsl.append((x, y)); peaks.append((x, y))
        x += r.uniform(*step) / 2
        ptsl.append((x, base - r.uniform(hmin * .3, hmin * .8)))
    ptsl.append((1180, base))
    o = f'<polygon points="{pts(ptsl)}" fill="{col}" stroke="{OUT}" stroke-width="4"/>'
    if cap:
        for (px, py) in peaks:
            d = r.uniform(70, 120)
            o += (f'<polygon points="{px:.0f},{py:.0f} {px + d*.7:.0f},{py + d:.0f} {px + d*.35:.0f},{py + d*.8:.0f} {px + d*.05:.0f},{py + d*1.05:.0f} '
                  f'{px - d*.3:.0f},{py + d*.75:.0f} {px - d*.6:.0f},{py + d*.95:.0f}" fill="{SNOW}" opacity=".85"/>')
    return o

def chalet(x, y, w, h, wall="#5a4030", lit=True, seed=1):
    """alpine house, ground at y, centred x."""
    r = random.Random(seed)
    o = P(f"M{x-w/2},{y} L{x-w/2},{y-h} L{x+w/2},{y-h} L{x+w/2},{y} Z", wall, 5)
    for k in range(int(h / 26)):
        o += L(f"M{x-w/2+4},{y-h+20+k*26} L{x+w/2-4},{y-h+20+k*26}", "#2a1c12", 2.5, 'opacity=".6"')
    o += P(f"M{x-w/2-50},{y-h+10} L{x},{y-h-w*.42} L{x+w/2+50},{y-h+10} Z", "#2a1e18", 5)
    o += P(f"M{x-w/2-56},{y-h+6} L{x},{y-h-w*.42-10} L{x+w/2+56},{y-h+6} L{x+w/2+40},{y-h-6} L{x},{y-h-w*.42+12} L{x-w/2-40},{y-h-6} Z", SNOW, 4)
    for k in range(2 if w > 200 else 1):
        wx = x - w * .25 + k * w * .5 if w > 200 else x
        wy = y - h * .62
        o += P(f"M{wx-28},{wy-34} L{wx+28},{wy-34} L{wx+28},{wy+34} L{wx-28},{wy+34} Z", "#f2b25a" if (lit and r.random() > .2) else "#141014", 4)
        o += L(f"M{wx},{wy-34} L{wx},{wy+34} M{wx-28},{wy} L{wx+28},{wy}", "#3a2418", 4)
        o += P(f"M{wx-36},{wy+34} L{wx+36},{wy+34} L{wx+36},{wy+44} L{wx-36},{wy+44} Z", SNOW, 3)
    return o

def church(x, y, h=420):
    o = P(f"M{x-50},{y} L{x-50},{y-h} L{x+50},{y-h} L{x+50},{y} Z", "#d8ccb4", 5)
    o += P(f"M{x-24},{y-h*.72} C{x-24},{y-h*.8} {x+24},{y-h*.8} {x+24},{y-h*.72} L{x+24},{y-h*.56} L{x-24},{y-h*.56} Z", "#1a1410", 3)
    o += P(f"M{x-58},{y-h} C{x-70},{y-h-60} {x-30},{y-h-90} {x},{y-h-150} C{x+30},{y-h-90} {x+70},{y-h-60} {x+58},{y-h} Z", "#3a4a3a", 5)
    o += L(f"M{x},{y-h-150} L{x},{y-h-200} M{x-14},{y-h-182} L{x+14},{y-h-182}", OUT, 6)
    o += f'<circle cx="{x}" cy="{y-h*.86}" r="16" fill="#efe6c8" stroke="{OUT}" stroke-width="3"/>'
    return o

def snow_ground(y, col=SNOW, seed=3):
    r = random.Random(seed)
    d = f"M-20,{y} " + " ".join(f"Q{x+60},{y + r.uniform(-30, 10):.0f} {x+120},{y + r.uniform(-14, 14):.0f}" for x in range(-20, 1100, 120)) + " L1100,1960 L-20,1960 Z"
    o = P(d, col, 5)
    for k in range(18):
        x, yy = r.uniform(0, 1080), r.uniform(y + 40, 1900)
        o += f'<ellipse cx="{x:.0f}" cy="{yy:.0f}" rx="{r.uniform(40, 140):.0f}" ry="{r.uniform(6, 14):.0f}" fill="{SNOWS}" opacity=".5"/>'
    return o

def snowfx(seed=9, n=150):
    r = random.Random(seed)
    o = []
    for _ in range(n):
        x, y, s = r.uniform(0, 1080), r.uniform(0, 1920), r.uniform(2, 7)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s:.1f}" fill="#f4f6fa" opacity="{r.uniform(.45, .95):.2f}"/>')
    for _ in range(14):   # a few big out-of-focus flakes near the lens
        x, y, s = r.uniform(0, 1080), r.uniform(0, 1920), r.uniform(12, 22)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s:.1f}" fill="#f4f6fa" opacity=".35" filter="url(#b3)"/>')
    return layer("".join(o))

def lantern(x, y):
    o = L(f"M{x},{y-80} L{x},{y-40}", OUT, 5)
    o += P(f"M{x-26},{y-40} L{x+26},{y-40} L{x+20},{y+40} L{x-20},{y+40} Z", "#2a2420", 4)
    o += f'<rect x="{x-14}" y="{y-30}" width="28" height="60" fill="#ffd27a" filter="url(#glow)"/>'
    o += f'<circle cx="{x}" cy="{y}" r="260" fill="url(#lampWarm)" style="mix-blend-mode:screen"/>'
    return o

def torch(x, top, bottom):
    o = L(f"M{x},{bottom} L{x},{top}", OUT, 18) + L(f"M{x},{bottom} L{x},{top}", "#4a3020", 10)
    o += P(f"M{x-20},{top} L{x+20},{top} L{x+14},{top+30} L{x-14},{top+30} Z", "#2a2420", 3)
    o += P(f"M{x-26},{top} C{x-34},{top-60} {x-6},{top-80} {x},{top-130} C{x+10},{top-80} {x+34},{top-60} {x+26},{top} Z", "#ff9a2a", 3, 'filter="url(#glow)"')
    o += F(f"M{x-12},{top} C{x-14},{top-40} {x},{top-50} {x},{top-80} C{x+6},{top-50} {x+14},{top-40} {x+12},{top} Z", "#ffe6a0")
    o += f'<circle cx="{x}" cy="{top-50}" r="300" fill="url(#lampWarm)" style="mix-blend-mode:screen"/>'
    return o

def wood_wall(col="#3a2618", seed=4):
    r = random.Random(seed)
    o = f'<rect width="1080" height="1920" fill="{col}"/>'
    for k in range(9):
        x = k * 130
        o += f'<rect x="{x}" y="0" width="128" height="1920" fill="#000" opacity="{r.uniform(0, .25):.2f}"/>'
        o += L(f"M{x},0 L{x},1920", "#180e06", 6)
        for j in range(4):
            yy = r.uniform(0, 1900)
            o += L(f"M{x+16},{yy:.0f} C{x+40},{yy+90:.0f} {x+80},{yy+50:.0f} {x+116},{yy+190:.0f}", "#24160a", 3)
    return o

def card(x0, y0, x1, y1, col="#efe2c4", r_=-2, body=""):
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    o = f'<rect x="{x0+16}" y="{y0+22}" width="{x1-x0}" height="{y1-y0}" fill="#000" opacity=".5" filter="url(#b10)"/>'
    o += P(f"M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z", col, 5)
    o += f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" filter="url(#paper)" opacity=".5"/>'
    return f'<g transform="rotate({r_} {cx} {cy})">{o}{body}</g>'

def silh(art):
    """flat dark silhouette of any drawing, with a warm rim light offset."""
    return (f'<g filter="url(#rimW)" transform="translate(-6,-4)">{art}</g>'
            f'<g filter="url(#silF)">{art}</g>')

SILDEFS = ('<defs><filter id="silF" color-interpolation-filters="sRGB"><feColorMatrix values="0 0 0 0 .05  0 0 0 0 .035  0 0 0 0 .03  0 0 0 1 0"/></filter>'
           '<filter id="rimW" color-interpolation-filters="sRGB"><feColorMatrix values="0 0 0 0 1  0 0 0 0 .6  0 0 0 0 .22  0 0 0 1 0"/></filter></defs>')

# =================================================================== title: Krampus in the spotlight
def title():
    b = ['<rect width="1080" height="1920" fill="#0d0c10"/>']
    b.append(f'<polygon points="{pts([(490, -20), (590, -20), (900, 1580), (180, 1580)])}" fill="url(#warmCone)" filter="url(#b24)"/>')
    b.append('<ellipse cx="540" cy="1520" rx="340" ry="56" fill="url(#pool)"/>')
    b.append(place(inked(K.krampus("birch", True)), 560, 1510, .9))
    b.append('<rect x="0" y="1300" width="1080" height="420" filter="url(#fog)" opacity=".35"/>')
    return finish(b)

# =================================================================== l03 the Alps, St. Nicholas
def alps():
    b = ['<rect width="1080" height="1920" fill="url(#nightWarm)"/>', stars()]
    b.append('<circle cx="800" cy="300" r="70" fill="#efe6c8" filter="url(#glow)" opacity=".9"/>')
    b.append('<circle cx="800" cy="300" r="240" fill="#efe6c8" opacity=".08" filter="url(#b24)"/>')
    b.append(mountains(1000, "#2a3244", 5, 380, 640))
    b.append(mountains(1100, "#1e2432", 8, 200, 380, step=(200, 320)))
    b.append(snow_ground(1100, "#c8d0dc", 4))
    b.append(church(820, 1110, 380))
    for x, w, h, s in ((200, 220, 200, 2), (470, 180, 160, 3), (1010, 220, 190, 5)):
        b.append(chalet(x, 1120, w, h, seed=s))
    # something horned between the houses, watching
    b.append('<rect x="580" y="960" width="160" height="170" fill="#0a0b10"/>')
    for sx in (-1, 1):
        b.append(L(f"M{660+sx*14},1010 C{660+sx*30},970 {660+sx*44},950 {660+sx*40},920", "#0a0b10", 12))
        b.append(f'<ellipse cx="{660+sx*12}" cy="1040" rx="7" ry="4" fill="{K.EYE}" filter="url(#glow)"/>')
    b.append(snow_ground(1240, SNOW, 7))
    b.append(place(inked(K.nicholas()), 330, 1790, 1.0))
    b.append(note(300, 330, "St. Nicholas", 64, NOTE, -6) + note(300, 400, "(the nice one)", 46, NOTE, -6))
    b.append(arrow("M330,430 C360,560 350,640 330,700", (330, 700), 95))
    b.append('<rect x="0" y="1500" width="1080" height="420" filter="url(#fog)" opacity=".3"/>')
    return finish(b)

# =================================================================== l04 the partner
def partner():
    b = ['<rect width="1080" height="1920" fill="url(#nightWarm)"/>', stars(40, 700, 4)]
    b.append(mountains(1050, "#252c3c", 12, 300, 560))
    b.append(snow_ground(1150, "#b8c0cc", 2))
    b.append(chalet(140, 1170, 240, 210, seed=3) + chalet(980, 1160, 200, 190, seed=7))
    b.append(snow_ground(1500, SNOW, 9))
    b.append(place(inked(K.nicholas()), 230, 1820, .78))
    b.append('<circle cx="640" cy="1000" r="520" fill="#ff8a3a" opacity=".1" filter="url(#b24)"/>')
    b.append(place(inked(K.krampus("birch", False)), 690, 1840, .86))
    b.append(note(850, 300, "HALF DEMON", 66, "#ff9a7a", 6))
    b.append(arrow("M850,330 C860,420 820,470 770,500", (770, 500), 150, "#ff9a7a"))
    b.append(note(380, 1700, "half goat", 60, NOTE, -4))
    b.append(arrow("M470,1690 C520,1680 560,1660 590,1630", (590, 1630), -40))
    return finish(b)

# =================================================================== l05 Krampen = claw
def claw():
    b = ['<rect width="1080" height="1920" fill="#120d0c"/>']
    b.append('<circle cx="560" cy="980" r="620" fill="#3a2418" opacity=".7" filter="url(#b24)"/>')
    b.append(card(130, 190, 950, 600, "#efe2c4", -3,
                  T(540, 300, "Kram·pen", 96, "#1e140c", "Fraktur")
                  + T(540, 370, "(Old High German, n.)", 34, "#5a4028")
                  + L("M200,400 L880,400", "#5a4028", 3)
                  + T(540, 470, "1. a claw.", 50, "#1e140c")
                  + T(540, 535, "2. a hook. (see: Krampus)", 38, "#5a4028")))
    b.append(inked(P(K.shaggy([(1200, 1700), (1200, 2100), (860, 2100), (600, 1300), (640, 1140), (820, 1140)], 30, 5, 30, .2), K.FUR, 6)
                   + K.strands(700, 1200, 1080, 1900, 30, 3)))
    b.append(inked(K.claw_hand(690, 1080, -112, 3.6, 1.15)))
    b.append('<circle cx="560" cy="880" r="200" fill="#ffcf8a" opacity=".1" filter="url(#b24)"/>')
    return finish(b)

# =================================================================== l06 calendar: Krampusnacht
def calendar():
    b = [wood_wall("#3a2618", 6)]
    # window with a horned silhouette in the snow outside
    b.append(P("M640,200 L1020,200 L1020,760 L640,760 Z", "#0c1018", 10))
    b.append('<rect x="650" y="210" width="360" height="540" fill="url(#nightWarm)"/>')
    b.append('<circle cx="930" cy="300" r="40" fill="#efe6c8" filter="url(#glow)"/>')
    b.append(f'<g clip-path="url(#winclip)">' + mountains(640, "#2a3244", 31, 120, 260, step=(120, 200)) + '</g>'
             '<defs><clipPath id="winclip"><rect x="650" y="210" width="360" height="540"/></clipPath></defs>')
    b.append('<rect x="650" y="640" width="360" height="110" fill="#c8d0dc"/>')
    b.append(SILDEFS + place(silh(K.krampus("hang", False, glow=False)), 800, 700, .26))
    for sx in (-1, 1):
        b.append(f'<ellipse cx="{800+sx*7}" cy="{700-930*.26+ -6:.0f}" rx="4" ry="2.5" fill="{K.EYE}" filter="url(#glow)"/>')
    b.append(L("M830,200 L830,760 M640,480 L1020,480", "#2a1c12", 12))
    for k in range(40):
        b.append(f'<circle cx="{rng.uniform(655,1005):.0f}" cy="{rng.uniform(215,745):.0f}" r="{rng.uniform(1.5,3.5):.1f}" fill="#fff" opacity=".7"/>')
    # wall calendar
    cal = ('<rect x="80" y="230" width="560" height="860" fill="#000" opacity=".5" filter="url(#b10)" transform="translate(14,20)"/>'
           + P("M80,230 L620,230 L620,1100 L80,1100 Z", "#efe6d2", 6)
           + '<rect x="80" y="230" width="540" height="870" filter="url(#paper)" opacity=".5"/>'
           + P("M80,230 L620,230 L620,380 L80,380 Z", "#9a1e22", 5)
           + T(350, 335, "DEZEMBER", 82, "#f6eedc", "Anton", extra='letter-spacing="6"')
           + f'<circle cx="350" cy="180" r="14" fill="#2a2420" stroke="{OUT}" stroke-width="3"/>' + L("M350,180 L300,232 M350,180 L400,232", "#2a2420", 4))
    for i, dname in enumerate("MDMDFSS"):
        cal += T(130 + i * 74, 440, dname, 34, "#5a4028", "Anton")
    for d in range(1, 32):
        col, row = (d + 3) % 7, (d + 3) // 7
        x, y = 130 + col * 74, 520 + row * 100
        if y > 1060: continue
        cal += T(x, y, str(d), 46 if d != 5 else 64, "#1e140c" if d != 5 else "#b01818", "Anton")
    cal += L("M190,560 C250,540 270,590 256,622 C240,660 160,660 150,622 C140,584 170,556 214,560", "#c01818", 8)
    b.append(f'<g transform="rotate(-2 350 660)">{cal}</g>')
    b.append(note(470, 1170, "KRAMPUSNACHT", 64, "#ff8a6a", -4))
    b.append(arrow("M420,1120 C330,1000 260,800 236,680", (236, 680), -110, "#ff8a6a"))
    # fresh claw marks in the wood
    for k in range(4):
        d = f"M{700+k*44},{900} C{720+k*44},{1000} {740+k*44},{1080} {770+k*44},{1160}"
        b.append(L(d, "#0c0604", 16) + L(d, "#7a5232", 5, 'transform="translate(-4,0)"'))
    return finish(b)

# =================================================================== l07 bells... then chains (shadow on a wall)
def chains():
    b = ['<rect width="1080" height="1920" fill="#14161c"/>']
    b.append(P("M-20,100 L1100,100 L1100,1280 L-20,1280 Z", "#b8b0a0", 0))
    b.append('<rect x="-20" y="100" width="1120" height="1180" filter="url(#paper)" opacity=".6"/>')
    for k in range(12):
        b.append(f'<ellipse cx="{rng.uniform(0,1080):.0f}" cy="{rng.uniform(150,1250):.0f}" rx="{rng.uniform(40,120):.0f}" ry="{rng.uniform(20,60):.0f}" fill="#6a6050" opacity=".25" filter="url(#b10)"/>')
    b.append(P("M-20,60 L1100,60 L1100,120 L-20,120 Z", "#3a2a20", 5))
    b.append(lantern(160, 360))
    b.append(snow_ground(1280, SNOW, 11))
    b.append(P("M140,1280 L1080,1280 L1080,1300 L140,1300 Z", "#8a8478", 0, 'opacity=".5"'))
    b.append(floating(300, 620, "jingle...", 64, "#efe6d0", -8))
    b.append(floating(500, 720, "jingle...", 52, "#efe6d0", 6))
    return finish(b)

def chains_shadow():
    """long horned shadow + real chain dragging through the snow (slides in from the left)."""
    sh = place(K.krampus("hang", False, glow=False), 520, 1290, .95)
    b = [f'<g filter="url(#silF)" opacity=".62" transform="skewX(-18) translate(420,0)">{sh}</g>', SILDEFS]
    b.append(chain([(-60, 1500), (380, 1620), (900, 1560)], 34))
    b.append(floating(760, 1060, "CLANK.", 110, "#ff7a4a", -6))
    return layer("".join(b))

# =================================================================== l08 boots on the windowsill
def boot(x, y, col="#5a3420", s=1.0):
    o = P(f"M{x-60*s},{y-260*s} L{x+50*s},{y-260*s} L{x+56*s},{y-60*s} C{x+140*s},{y-56*s} {x+170*s},{y-20*s} {x+170*s},{y} L{x-64*s},{y} Z", col, 6)
    o += F(f"M{x+20*s},{y-260*s} L{x+50*s},{y-260*s} L{x+56*s},{y-60*s} C{x+140*s},{y-56*s} {x+170*s},{y-20*s} {x+170*s},{y} L{x+110*s},{y} C{x+90*s},{y-40*s} {x+40*s},{y-60*s} {x+20*s},{y-260*s} Z", "#000", 'opacity=".25"')
    o += P(f"M{x-66*s},{y-272*s} L{x+56*s},{y-272*s} L{x+56*s},{y-236*s} L{x-66*s},{y-236*s} Z", "#efe6d6", 4)
    for k in range(4):
        o += f'<circle cx="{x-4*s}" cy="{y-210*s + k*38*s:.0f}" r="{6*s:.0f}" fill="#1a120c"/>'
    return o

def boots():
    b = ['<rect width="1080" height="1920" fill="#20140c"/>']
    b.append(P("M120,140 L960,140 L960,900 L120,900 Z", "#0e1018", 12))
    b.append('<rect x="130" y="150" width="820" height="740" fill="url(#nightWarm)"/>')
    b.append(stars(30, 880, 7).replace('cy="', 'cy="').replace("<circle", '<circle clip-path="url(#wc2)"'))
    b.append('<defs><clipPath id="wc2"><rect x="130" y="150" width="820" height="740"/></clipPath></defs>')
    b.append(f'<g clip-path="url(#wc2)">' + mountains(860, "#2a3244", 44, 200, 420) + snow_ground(860, "#c8d0dc", 5) + '</g>')
    b.append(L("M540,140 L540,900 M120,520 L960,520", "#2a1c12", 16))
    for k in range(5):   # frost in the corners
        b.append(f'<circle cx="{150 + k*14}" cy="{880 - k*30}" r="{60 - k*8}" fill="#e8f0ff" opacity=".18" filter="url(#b10)"/>')
        b.append(f'<circle cx="{930 - k*14}" cy="{880 - k*30}" r="{60 - k*8}" fill="#e8f0ff" opacity=".18" filter="url(#b10)"/>')
    b.append(P("M60,900 L1020,900 L1060,980 L20,980 Z", "#6a4a30", 6))
    b.append(P("M20,980 L1060,980 L1060,1020 L20,1020 Z", "#4a3020", 5))
    b.append('<rect x="0" y="1020" width="1080" height="900" fill="#2a1a10"/>')
    for x in range(40, 1080, 260):
        b.append(P(f"M{x},1080 L{x+200},1080 L{x+200},1560 L{x},1560 Z", "#24160c", 5))
        b.append(L(f"M{x+12},1092 L{x+188},1092 L{x+188},1548", "#3a2618", 3))
    b.append('<rect x="0" y="1600" width="1080" height="320" fill="#1e120a"/>')
    for k in range(6):
        b.append(L(f"M0,{1630+k*50} L1080,{1630+k*50}", "#120a04", 4))
    # GOOD boot: oranges, nuts, a gingerbread heart, candy cane
    b.append(boot(280, 920, "#6a3a22"))
    for (x, y, r_, c) in ((240, 650, 46, "#f08a2a"), (310, 630, 44, "#f0962a"), (280, 690, 30, "#7a4a2a"), (210, 700, 26, "#8a5a32")):
        b.append(f'<circle cx="{x}" cy="{y}" r="{r_}" fill="{c}" stroke="{OUT}" stroke-width="4"/>')
    b.append(P("M330,600 C330,540 400,540 392,600 L370,700 L350,700 Z", "#b0562a", 4))
    cane = "M200,720 L200,560 C200,510 260,510 260,560"
    b.append(L(cane, OUT, 26) + L(cane, "#f4efe6", 16) + L(cane, "#c01818", 16, 'stroke-dasharray="14 14"'))
    # BAD boot: birch switches
    b.append(boot(720, 920, "#4a3020"))
    b.append(K.birch(700, 660, -95, 330, 1.1, 11, 8))
    b.append(note(270, 470 - 40, "good kid", 58, "#cfe8b0", -6) + note(740, 290, "bad kid", 58, "#ff9a7a", 5))
    b.append('<circle cx="540" cy="700" r="520" fill="url(#lampWarm)" style="mix-blend-mode:screen" opacity=".4"/>')
    return finish(b)

# =================================================================== l09 into the basket
def basket_bg():
    b = ['<rect width="1080" height="1920" fill="url(#nightWarm)"/>', stars(80, 900, 9)]
    b.append('<circle cx="700" cy="420" r="190" fill="#efe6c8" filter="url(#glow)" opacity=".95"/>')
    b.append('<circle cx="700" cy="420" r="420" fill="#efe6c8" opacity=".07" filter="url(#b24)"/>')
    b.append(mountains(1100, "#252c3c", 15, 280, 520))
    b.append(snow_ground(1150, "#c8d0dc", 13))
    for k in range(9):   # pine trees
        x = rng.uniform(0, 1080); y = rng.uniform(1120, 1240); s = rng.uniform(.6, 1.2)
        b.append(f'<polygon points="{x:.0f},{y-260*s:.0f} {x+70*s:.0f},{y:.0f} {x-70*s:.0f},{y:.0f}" fill="#101820" stroke="{OUT}" stroke-width="3"/>')
    path = "M120,1920 C300,1700 700,1600 640,1250 C620,1180 600,1160 590,1150"
    b.append(L(path, "#9aa6b6", 120, 'opacity=".5"'))
    for k in range(8):   # hoof prints up the path
        u = k / 8
        y = 1880 - u * 640; x = 220 + u * 420 + 40 * math.sin(u * 6)
        b.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{18 - u*10:.0f}" ry="{9 - u*5:.0f}" fill="#4a5262" opacity=".8"/>')
    b.append(note(280, 330, "no refunds.", 70, NOTE, -8))
    return finish(b)

def basket_kr():
    return layer(place(inked(K.krampus_back()), 600, 1540, .62))

def basket_legs():
    return layer(place(place(inked(K.kid_legs()), 0, -1150, 1), 600, 1540, .62))

# =================================================================== l09b the cave
def cave():
    b = ['<rect width="1080" height="1920" fill="#10131a"/>', stars(30, 500, 3)]
    b.append(mountains(1100, "#3a3f4c", 21, 500, 800, step=(400, 600)))
    mouth = "M300,1180 C280,1000 360,760 540,740 C720,760 800,1000 780,1180 Z"
    b.append(P(mouth, "#030304", 8))
    b.append(F("M330,1180 C320,1020 380,820 540,800 C420,860 380,1020 390,1180 Z", "#1a1c22"))
    for x in (380, 460, 560, 650, 720):   # icicles
        b.append(P(f"M{x-14},{790 + abs(x-540)*.5:.0f} L{x+14},{790 + abs(x-540)*.5:.0f} L{x},{870 + (x % 3)*30 + abs(x-540)*.4:.0f} Z", "#cfe0ee", 3))
    b.append(snow_ground(1180, "#8e9aac", 17))
    # frozen river on the left
    b.append(P("M-20,1300 C200,1320 260,1500 200,1920 L-20,1920 Z", "#5a7a94", 5))
    for k in range(6):
        b.append(L(f"M{rng.uniform(0,150):.0f},{rng.uniform(1360,1880):.0f} l{rng.uniform(30,80):.0f},{rng.uniform(-20,20):.0f}", "#cfe6f4", 3))
    # what's left in the snow: one small boot, a mitten, a dropped switch
    b.append(f'<g transform="translate(700,1640) rotate(-70) scale(.45)">{boot(0, 0, "#5a3420")}</g>')
    b.append(f'<g transform="translate(420,1720) rotate(20)">' + P("M-30,0 C-36,-70 36,-70 30,0 Z", "#2a6a4a", 4) + P("M22,-44 C46,-56 50,-26 26,-18 Z", "#2a6a4a", 3) + "</g>")
    b.append(K.birch(860, 1800, -150, 200, .8, 5, 2))
    return finish(b)

def cave_eyes():
    o = []
    for (x, y, s) in ((520, 980, 1.0), (600, 1050, .6)):
        for sx in (-1, 1):
            o.append(f'<ellipse cx="{x+sx*22*s:.0f}" cy="{y}" rx="{12*s:.0f}" ry="{6*s:.0f}" fill="{K.EYE}" filter="url(#glow)"/>')
            o.append(f'<rect x="{x+sx*22*s-6*s:.0f}" y="{y-1.5*s:.1f}" width="{12*s:.0f}" height="{3*s:.1f}" fill="#120804"/>')
    o.append('<circle cx="540" cy="1000" r="120" fill="#ffcf3a" opacity=".12" filter="url(#b24)"/>')
    return layer("".join(o))

# =================================================================== l10 the postcard (front)
def postcard():
    b = [wood_wall("#2e1e12", 12)]
    pc = ""
    pc += P("M140,250 L940,250 L940,1150 L140,1150 Z", "#e9dcc0", 0)
    pc += f'<rect x="170" y="280" width="740" height="840" fill="none" stroke="#9a1e22" stroke-width="8"/>'
    pc += f'<rect x="186" y="296" width="708" height="808" fill="none" stroke="#c9a04a" stroke-width="3"/>'
    for (x, y) in ((186, 296), (894, 296), (186, 1104), (894, 1104)):
        pc += f'<circle cx="{x}" cy="{y}" r="16" fill="#c9a04a" stroke="{OUT}" stroke-width="3"/>'
    pc += '<rect x="200" y="420" width="680" height="560" fill="#2a4a5a"/>'
    pc += '<rect x="200" y="840" width="680" height="140" fill="#e8ecf0"/>'
    pc += f'<g clip-path="url(#pcc)">' + mountains(860, "#4a6a7a", 51, 120, 300) + '</g><defs><clipPath id="pcc"><rect x="200" y="420" width="680" height="560"/></clipPath></defs>'
    pc += place(K.krampus("birch", True, glow=True), 420, 980, .45)
    # a child dangling from his free claw
    kid = (P("M-40,0 L40,0 L50,120 L-50,120 Z", "#2a5a8a", 4) + f'<circle cx="0" cy="-40" r="42" fill="#f0d0b0" stroke="{OUT}" stroke-width="4"/>'
           + P("M-44,-56 C-40,-100 40,-100 44,-56 Z", "#b02a2a", 4) + L("M-14,-40 l6,0 M10,-40 l6,0", OUT, 4)
           + '<ellipse cx="0" cy="-16" rx="10" ry="12" fill="#1a0606"/>' + L("M-30,120 L-36,190 M30,120 L36,190", OUT, 14))
    pc += f'<g transform="translate(700,700) rotate(14)">{kid}</g>'
    pc += L("M640,640 C660,600 690,600 700,640", OUT, 8)
    pc += T(540, 400, "Gruß vom Krampus!", 70, "#9a1e22", "Fraktur", extra=f'stroke="#e9dcc0" stroke-width="2"')
    pc += T(540, 1060, "~ 1900 ~", 36, "#5a4028")
    b.append(card(130, 240, 950, 1160, "#e9dcc0", 3, pc))
    b.append(note(540, 1640, "“Greetings from Krampus!”", 64, NOTE, -3))
    b.append(arrow("M540,1590 C560,1500 560,1260 540,1180", (540, 1180), -90))
    return finish(b)

# =================================================================== l11 the postcard (back)
def postback():
    b = [wood_wall("#2e1e12", 12)]
    pc = T(540, 340, "POSTKARTE", 70, "#5a4028", "Special Elite", extra='letter-spacing="10"')
    pc += L("M560,400 L560,1100", "#8a6a48", 4)
    pc += P("M760,430 L900,430 L900,600 L760,600 Z", "#9a1e22", 4) + T(830, 530, "5", 70, "#efe2c4", "Anton")
    pc += f'<circle cx="760" cy="560" r="80" fill="none" stroke="#2a2420" stroke-width="5" opacity=".7"/>' + T(760, 568, "5.XII.1903", 22, "#2a2420", extra='opacity=".8"')
    for k in range(4):
        pc += L(f"M600,{720 + k*90} L910,{720 + k*90}", "#8a6a48", 3)
    pc += note(750, 700, "Klein Hans", 46, "#2a2a6a", -2).replace('stroke="#120c08" stroke-width="8"', 'stroke="none" stroke-width="0"')
    msg = ["Dear Hans,", "Merry Christmas!", "A demon is", "coming for", "your kids.", "", "Love, Aunt Greta"]
    for k, line in enumerate(msg):
        pc += f'<text x="190" y="{480 + k*82}" style="font-family:Caveat;font-weight:700;font-size:{60 if k != 4 else 70}px" fill="{"#2a2a6a" if k != 4 else "#9a1e22"}">{line}</text>'
    pc += L("M190,920 C260,940 360,930 420,915", "#9a1e22", 5)
    b.append(card(130, 240, 950, 1160, "#e9dcc0", -2, pc))
    b.append(note(800, 1700, "so festive.", 62, NOTE, -5))
    return finish(b)

# =================================================================== l12 the 1930s ban
def decree():
    d = T(540, 380, "AMTLICHE", 54, "#1e140c", "Fraktur") + T(540, 470, "Verordnung", 88, "#1e140c", "Fraktur")
    d += f'<g transform="translate(540,580)">' + P("M-50,-50 L50,-50 L50,10 C50,50 20,70 0,80 C-20,70 -50,50 -50,10 Z", "#b01818", 4) + P("M-50,-14 L50,-14 L50,14 L-50,14 Z", "#efe6d2", 0) + "</g>"
    for k in range(6):
        w = 600 if k % 3 != 2 else 440
        d += L(f"M{540 - w/2},{720 + k*54} L{540 + w/2},{720 + k*54}", "#6a5a48", 6)
    d += T(540, 1080, "Krampus-Bräuche sind verboten.", 40, "#1e140c")
    return d

def ban():
    b = [wood_wall("#2a1a10", 21)]
    b.append(card(150, 240, 930, 1160, "#ece2cc", -1, decree()))
    b.append(note(300, 1640, "Austria, 1930s", 60, NOTE, -4))
    b.append(P("M760,1500 L1000,1300 L1030,1330 L790,1530 Z", "#2a2420", 4) + P("M760,1500 L790,1530 L740,1560 Z", "#c9a04a", 3))
    return finish(b)

def ban_stamp():
    s = (f'<g transform="rotate(-14 540 820)">'
         f'<rect x="210" y="730" width="660" height="180" rx="16" fill="none" stroke="#c01818" stroke-width="16"/>'
         + T(540, 868, "VERBOTEN", 140, "#c01818", "Anton", extra='letter-spacing="8"') + '</g>')
    return layer(f'<g opacity=".9" filter="url(#ink)">{s}</g>')

def ban2():
    b = [wood_wall("#2a1a10", 21)]
    b.append('<circle cx="540" cy="760" r="520" fill="#ff3a14" opacity=".18" filter="url(#b24)"/>')
    b.append(card(150, 240, 930, 1160, "#ece2cc", -1, decree()))
    b.append(f'<g transform="rotate(-14 540 820)" opacity=".9"><rect x="210" y="730" width="660" height="180" rx="16" fill="none" stroke="#c01818" stroke-width="16"/>'
             + T(540, 868, "VERBOTEN", 140, "#c01818", "Anton", extra='letter-spacing="8"') + '</g>')
    return finish(b)

def ban_slash():
    o = []
    for k in range(3):
        x0, y0, x1, y1 = 300 + k * 160, 260, 160 + k * 170, 1140
        mx, my = (x0 + x1) / 2 + 40, (y0 + y1) / 2
        r_ = random.Random(k)
        left, right = [], []
        for j in range(25):
            u = j / 24
            px = (1 - u) ** 2 * x0 + 2 * (1 - u) * u * mx + u * u * x1
            py = (1 - u) ** 2 * y0 + 2 * (1 - u) * u * my + u * u * y1
            w = 34 * math.sin(math.pi * min(1, u * 1.2)) + 4
            left.append((px - w + r_.uniform(-6, 6), py)); right.append((px + w + r_.uniform(-6, 6), py))
        gap = "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in left + right[::-1]) + " Z"
        o.append(F(gap, "#000", 'opacity=".5" filter="url(#b10)" transform="translate(10,12)"'))
        o.append(P(gap, "#0a0302", 5))
        o.append(F(gap, "#ff3a14", 'opacity=".2" filter="url(#b10)"'))
        for j in range(5):   # torn fibres
            u = .15 + j * .17
            px = (1 - u) ** 2 * x0 + 2 * (1 - u) * u * mx + u * u * x1
            py = (1 - u) ** 2 * y0 + 2 * (1 - u) * u * my + u * u * y1
            o.append(L(f"M{px:.0f},{py:.0f} l-18,8 M{px+40:.0f},{py:.0f} l18,-6", "#ece2cc", 4))
    return layer("".join(o))

# =================================================================== l14 Krampuslauf parade
def parade():
    b = ['<rect width="1080" height="1920" fill="#0e0a0a"/>']
    for x in range(-20, 1100, 220):   # old town facades
        h = rng.uniform(700, 900)
        b.append(P(f"M{x},{1180} L{x},{1180-h:.0f} L{x+110},{1100-h-80:.0f} L{x+220},{1180-h:.0f} L{x+220},1180 Z", "#2a1e18", 5))
        for j in range(3):
            for i in range(2):
                wx, wy = x + 50 + i * 100, 1180 - h + 120 + j * 150
                if wy > 1060: continue
                b.append(P(f"M{wx-20},{wy-30} L{wx+20},{wy-30} L{wx+20},{wy+30} L{wx-20},{wy+30} Z", "#f2a24a" if rng.random() > .4 else "#140e0c", 3))
    b.append('<rect x="0" y="1180" width="1080" height="740" fill="#2a2420"/>')
    b.append(S3.cobbles(1190, "#3a322a"))
    b.append('<circle cx="540" cy="1000" r="560" fill="#ff6a1a" opacity=".2" filter="url(#b24)"/>')
    for x in (90, 990):
        b.append(torch(x, 760, 1300))
    for k in range(30):   # smoke
        b.append(f'<ellipse cx="{rng.uniform(0,1080):.0f}" cy="{rng.uniform(300,900):.0f}" rx="{rng.uniform(80,200):.0f}" ry="{rng.uniform(30,70):.0f}" fill="#6a5a50" opacity=".12" filter="url(#b24)"/>')
    return finish(b)

def parade_runners():
    """a row of masked runners (silhouettes, torch rim-light), marches sideways."""
    o = [SILDEFS]
    for k, (x, s, arm) in enumerate(((60, .58, "birch"), (330, .66, "hang"), (600, .6, "birch"), (880, .7, "reach"), (1150, .62, "birch"))):
        o.append(place(silh(K.krampus(arm, False, glow=False, seed=30 + k)), x, 1520 + (k % 2) * 40, s))
    for k in range(5):
        x = 60 + k * 270
        o.append(f'<ellipse cx="{x-6}" cy="{1520 + (k%2)*40 - 930*.62:.0f}" rx="5" ry="3" fill="#ffcf3a" opacity=".0"/>')
    return layer("".join(o))

def parade_crowd():
    o = [S3.crowd(-40, 1120, 1920, 16, 5, "#0a0808", .4, 1.6)]
    o.append(P("M-20,1660 L1100,1660 L1100,1690 L-20,1690 Z", "#4a3a2a", 4))
    for x in range(0, 1100, 120):
        o.append(L(f"M{x},1660 L{x},1920", "#4a3a2a", 12))
    o.append(floating(250, 1560, "WHAP!", 80, "#ff9a5a", -10))
    return layer("".join(o))

# =================================================================== l15 one too many
def mask_face(seed):
    """carved wooden Krampus mask (visible straps, flat painted eyes, no glow)."""
    r = random.Random(seed)
    o = K.head("grin", glow=False, tongue=.7, seed=seed)
    o = o.replace(K.SKIN, "#8a5a3a").replace(K.SKS, "#5a3a22")
    o += L("M-108,-30 L-200,-10 M108,-30 L200,-10", "#3a2414", 10)          # leather straps
    o += f'<circle cx="-100" cy="-28" r="8" fill="#c9a04a" stroke="{OUT}" stroke-width="3"/><circle cx="100" cy="-28" r="8" fill="#c9a04a" stroke="{OUT}" stroke-width="3"/>'
    for sx in (-1, 1):   # painted, empty eye-holes
        o += f'<ellipse cx="{sx*54}" cy="-18" rx="26" ry="11" fill="#0a0604"/>'
    o += f'<text x="0" y="-80" text-anchor="middle" style="font-family:Caveat;font-size:30px" fill="#3a2414">no.{seed%9+1}</text>'
    return o

def runners():
    b = ['<rect width="1080" height="1920" fill="#120c0a"/>']
    b.append('<circle cx="540" cy="900" r="700" fill="#ff7a2a" opacity=".16" filter="url(#b24)"/>')
    for x in (60, 1020):
        b.append(torch(x, 520, 1400))
    b.append('<rect x="0" y="1280" width="1080" height="640" fill="#2a2420"/>')
    b.append(S3.cobbles(1290, "#3a322a"))
    xs = [110, 280, 450, 620, 790]
    for i, x in enumerate(xs):
        body = (K.shaggy([(-120, 0), (120, 0), (150, 420), (-150, 420)], 18, i + 3))
        b.append(f'<g transform="translate({x},{860})">' + P(body, K.FUR, 5) + K.strands(-110, 30, 110, 380, 10, i) + "</g>")
        b.append(place(inked(mask_face(i + 1)), x, 760, .52))
        b.append(note(x, 380, str(i + 1), 64, NOTE, -4))
    b.append(note(960, 370, "6?", 72, "#ff7a5a", 8))
    # the sixth: no straps, real horns, real eyes (eyes on their own layer)
    x = 960
    body = K.shaggy([(-130, 0), (130, 0), (160, 440), (-160, 440)], 20, 77)
    b.append(f'<g transform="translate({x},{800})">' + P(body, K.FURS, 5) + "</g>")
    b.append(place(inked(K.head("grin", glow=False, tongue=1.0, seed=77)), x, 680, .64))
    b.append('<rect x="0" y="1500" width="1080" height="420" filter="url(#fog)" opacity=".35"/>')
    return finish(b)

def runners_eyes():
    o = []
    for sx in (-1, 1):
        cx, cy = 960 + sx * 54 * .64, 680 - 18 * .64
        o.append(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="22" ry="10" fill="{K.EYE}" filter="url(#glow)"/>')
        o.append(f'<rect x="{cx-8:.0f}" y="{cy-2:.0f}" width="16" height="4" fill="#120804"/>')
    o.append('<circle cx="960" cy="670" r="110" fill="#ffcf3a" opacity=".16" filter="url(#b24)"/>')
    return layer("".join(o))

# =================================================================== l16 the list
def the_list():
    b = [wood_wall("#24160c", 30)]
    b.append('<circle cx="540" cy="760" r="560" fill="url(#lampWarm)" style="mix-blend-mode:screen" opacity=".5"/>')
    sc = P("M170,200 L910,200 L910,1150 L170,1150 Z", "#e6d4ae", 5)
    sc += '<rect x="170" y="200" width="740" height="950" filter="url(#paper)" opacity=".6"/>'
    for y in (200, 1150):
        sc += P(f"M140,{y-30} L940,{y-30} C960,{y-30} 960,{y+30} 940,{y+30} L140,{y+30} C120,{y+30} 120,{y-30} 140,{y-30} Z", "#d4c098", 5)
    sc += T(540, 330, "Die Liste", 92, "#9a1e22", "Fraktur")
    sc += T(540, 390, "— NAUGHTY —", 40, "#5a4028", extra='letter-spacing="6"')
    names = ["Hans", "Greta", "Lukas", "Anna", "Felix", "Marie", "Jonas"]
    for k, nm in enumerate(names):
        y = 470 + k * 74
        sc += f'<text x="280" y="{y}" style="font-family:Caveat;font-weight:700;font-size:56px" fill="#2a1c12">{nm}</text>'
        sc += L(f"M720,{y-20} l18,20 l34,-44", "#9a1e22", 7)
        sc += L(f"M460,{y-14} L680,{y-14}", "#8a6a48", 2, 'stroke-dasharray="4 10"')
    sc += f'<text x="280" y="{1020}" style="font-family:Caveat;font-weight:700;font-size:84px" fill="#9a1e22">YOU</text>'
    sc += L("M260,990 C300,940 460,950 470,1000 C478,1050 320,1060 270,1030 C240,1010 250,980 290,972", "#c01818", 7)
    b.append(f'<g transform="rotate(-2 540 680)">{sc}</g>')
    b.append(inked(K.claw_hand(860, 1260, -100, 1.6, .9)))
    b.append(inked(tlimb([(1120, 1700, 140), (980, 1460, 110), (870, 1290, 80)], K.FUR, K.FURS)))
    return finish(b)

# =================================================================== l17 "I checked it twice."
def grin():
    b = ['<rect width="1080" height="1920" fill="#0c0808"/>']
    b.append('<circle cx="540" cy="1100" r="640" fill="#ff8a2a" opacity=".22" filter="url(#b24)"/>')
    b.append(inked(P(K.shaggy([(60, 1920), (120, 1500), (300, 1280), (780, 1280), (960, 1500), (1020, 1920)], 34, 8, 34, .3), K.FUR, 6)
                   + K.strands(120, 1320, 960, 1900, 40, 8) + chain([(150, 1500), (540, 1720), (940, 1520)], 30)))
    b.append(place(inked(K.head("grin", True, 1.0, 41)), 540, 800, 1.75))
    b.append('<defs><linearGradient id="under" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".7"/>'
             '<stop offset=".45" stop-color="#000" stop-opacity="0"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#under)"/>')
    # rolled list held up in one claw
    b.append(P("M720,1340 L1000,1100 L1040,1150 L760,1390 Z", "#e6d4ae", 5) + f'<ellipse cx="1020" cy="1124" rx="26" ry="36" transform="rotate(50 1020 1124)" fill="#d4c098" stroke="{OUT}" stroke-width="4"/>')
    b.append(inked(K.claw_hand(820, 1300, -60, 1.5, .7)))
    b.append(lantern(150, 1500).replace('r="260"', 'r="360"'))
    return finish(b)

# =================================================================== l18 bells on the roof
def roof():
    b = ['<rect width="1080" height="1920" fill="url(#nightWarm)"/>', stars(60, 800, 12)]
    b.append('<circle cx="250" cy="300" r="80" fill="#efe6c8" filter="url(#glow)"/>')
    b.append(mountains(1000, "#252c3c", 61, 200, 420))
    # cottage, roof steep, chimney with smoke
    b.append(P("M140,1700 L140,1050 L940,1050 L940,1700 Z", "#5a4030", 6))
    for k in range(24):
        b.append(L(f"M146,{1080+k*26} L934,{1080+k*26}", "#2a1c12", 2.5, 'opacity=".6"'))
    b.append(P("M60,1070 L540,640 L1020,1070 Z", "#2a1e18", 6))
    b.append(P("M50,1070 L540,630 L1030,1070 L1000,1060 L540,670 L80,1060 Z", SNOW, 5))
    b.append(P("M720,760 L800,760 L800,600 L720,600 Z", "#6a4a3a", 5) + P("M706,590 L814,590 L814,620 L706,620 Z", SNOW, 4))
    for k in range(5):
        b.append(f'<circle cx="{760 + k*20}" cy="{560 - k*60}" r="{30 + k*10}" fill="#8a8a96" opacity=".25" filter="url(#b10)"/>')
    for x in (300, 780):
        b.append(P(f"M{x-60},1200 L{x+60},1200 L{x+60},1360 L{x-60},1360 Z", "#f2b25a", 5) + L(f"M{x},1200 L{x},1360 M{x-60},1280 L{x+60},1280", "#3a2418", 6))
    b.append(P("M470,1440 L610,1440 L610,1700 L470,1700 Z", "#3a2416", 6))
    b.append(snow_ground(1700, SNOW, 21))
    # crouched on the ridge by the chimney: him
    b.append(place(silh(K.krampus("hang", False, glow=False)), 620, 830, .3).replace('url(#rimW)', 'url(#rimB)'))
    b.append('<defs><filter id="rimB" color-interpolation-filters="sRGB"><feColorMatrix values="0 0 0 0 .7  0 0 0 0 .8  0 0 0 0 1  0 0 0 1 0"/></filter></defs>' + SILDEFS)
    for sx in (-1, 1):
        b.append(f'<ellipse cx="{620+sx*10}" cy="{830-930*.3-6:.0f}" rx="5" ry="3" fill="{K.EYE}" filter="url(#glow)"/>')
    b.append(floating(860, 470, "jingle.", 60, "#efe6d0", 8))
    return finish(b)

# =================================================================== l19 keyhole: goat eye
def keyhole_eye():
    s = ('<defs><clipPath id="kh"><path d="M540,780 C600,780 620,820 620,860 C620,900 596,930 572,944 L600,1140 L480,1140 L508,944 C484,930 460,900 460,860 C460,820 480,780 540,780 Z"/></clipPath></defs>'
         '<g clip-path="url(#kh)"><rect x="440" y="760" width="200" height="400" fill="#1a1006"/>'
         f'<ellipse cx="540" cy="866" rx="70" ry="44" fill="{K.EYE}" filter="url(#glow)"/>'
         '<rect x="490" y="858" width="100" height="18" rx="8" fill="#100404"/>'
         '<circle cx="522" cy="852" r="5" fill="#fff"/>'
         f'<path d="M460,836 Q540,800 620,836" stroke="{OUT}" stroke-width="10" fill="none"/></g>'
         '<circle cx="540" cy="866" r="120" fill="#ffcf3a" opacity=".3" filter="url(#b24)"/>')
    return layer(f'<g transform="translate(0,-250)">{s}</g>')

# =================================================================== l20 climax: he's at the door
def climax():
    b = ['<rect width="1080" height="1920" fill="#030304"/>']
    b.append('<rect x="300" y="0" width="780" height="1920" fill="#0b0d12"/>')
    b.append('<circle cx="620" cy="1100" r="600" fill="#ff8a2a" opacity=".16" filter="url(#b24)"/>')
    b.append(inked(P(K.shaggy([(300, 1920), (330, 1500), (440, 1300), (900, 1300), (1080, 1460), (1100, 1920)], 34, 9, 34, .3), K.FUR, 6)))
    b.append(f'<g transform="translate(640,700) scale(2.3)">{inked(K.head("open", False, 1.0, 55))}</g>')
    b.append('<defs><linearGradient id="topShade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".85"/>'
             '<stop offset=".5" stop-color="#000" stop-opacity=".45"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient></defs>')
    b.append('<rect x="0" y="0" width="1080" height="1000" fill="url(#topShade)"/>')
    # door slab, open a crack; claws hooked round its edge
    b.append(P("M-40,-40 L330,-40 L310,1960 L-40,1960 Z", "#2a1c14", 8))
    for x in (60, 200):
        b.append(P(f"M{x},140 L{x+90},140 L{x+86},880 L{x-2},880 Z", "#22160f", 5))
        b.append(P(f"M{x},1000 L{x+86},1000 L{x+84},1760 L{x-4},1760 Z", "#22160f", 5))
    b.append(f'<circle cx="300" cy="980" r="16" fill="#c9a04a" stroke="{OUT}" stroke-width="4"/>')
    b.append(chain([(310, 1600), (440, 1680), (600, 1640)], 18))
    for k in range(4):
        y = 520 + k * 70
        f = f"M440,{y+14} C400,{y+4} 360,{y-6} 318,{y}"
        b.append(L(f, OUT, 40) + L(f, K.SKIN, 28) + L(f"M430,{y+8} C400,{y} 370,{y-8} 330,{y-6}", "#6a5444", 6))
        d = f"M320,{y} C290,{y-26} 262,{y-8} 250,{y+40}"
        b.append(L(d, OUT, 26) + L(d, "#e8dcc2", 15))
        b.append(f'<path d="M250,{y+40} l-14,30 l26,-16 Z" fill="#e8dcc2" stroke="{OUT}" stroke-width="4"/>')
    b.append(K.cowbell(520, 1520, 2.0, 16))
    return finish(b)

def climax_eyes():
    o = []
    for sx in (-1, 1):
        cx, cy = 640 + sx * 54 * 2.3, 700 - 18 * 2.3
        o.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="110" fill="#ffb01a" opacity=".4" filter="url(#b24)"/>')
        o.append(f'<path transform="translate(640,700) scale(2.3)" d="M{sx*20},-18 C{sx*40},-34 {sx*72},-30 {sx*88},-18 C{sx*70},-2 {sx*40},0 {sx*20},-18 Z" fill="{K.EYE}" filter="url(#glow)"/>')
        o.append(f'<rect x="{cx-28:.0f}" y="{cy-8:.0f}" width="56" height="16" rx="7" fill="#120804"/>')
    return layer("".join(o))

NAMES = ["title", "alps", "partner", "claw", "calendar", "chains", "chains_shadow", "boots", "basket_bg", "basket_kr", "basket_legs", "cave", "cave_eyes",
         "postcard", "postback", "ban", "ban_stamp", "ban2", "ban_slash", "parade", "parade_runners", "parade_crowd", "runners", "runners_eyes",
         "the_list", "grin", "roof", "keyhole_eye", "climax", "climax_eyes", "snowfx"]
if __name__ == "__main__":
    for k in sys.argv[1:] or NAMES:
        open(f"art/{k}.svg", "w").write(globals()[k]())
        print("wrote", k)
