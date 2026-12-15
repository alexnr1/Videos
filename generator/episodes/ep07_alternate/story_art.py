#!/usr/bin/env python3
"""ep07 story illustrations (1080x1920 SVG layers -> PNG). Bold ink-outline cartoon, warm vintage palette.
python3 story_art.py [scene ...]   (no args = everything)"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../characters"))
os.chdir(HERE)
from lineup2 import pts
sys.path.insert(0, HERE)
from rim import RIM_DEFS, contact
OUT = "#120c08"
W, H = 1080, 1920

def P(d, fill, sw=6, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{OUT}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def F(d, fill, extra=""):
    return f'<path d="{d}" fill="{fill}" {extra}/>'
def L(d, col, w, extra=""):
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def T(x, y, txt, size, col, fam="Anton", anchor="middle", extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="font-family:{fam};font-size:{size}px" fill="{col}" {extra}>{txt}</text>'

DEFS = """<defs>
<filter id="grit" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/>
 <feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.2 .62"/></filter>
<filter id="stain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".008 .02" numOctaves="4" seed="7"/>
 <feColorMatrix values="0 0 0 0 .08  0 0 0 0 .05  0 0 0 0 .03  0 0 0 1.5 -.7"/></filter>
<filter id="gl" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="12" result="a"/>
 <feMerge><feMergeNode in="a"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="bl8" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter>
<filter id="bl30" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"/></filter>
<filter id="bl60" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="60"/></filter>
<filter id="glow" x="-300%" y="-300%" width="700%" height="700%"><feGaussianBlur stdDeviation="6" result="a"/>
 <feMerge><feMergeNode in="a"/><feMergeNode in="a"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="bl20" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="20"/></filter>
<pattern id="hz" width="40" height="40" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
 <rect width="40" height="40" fill="#e2b21c"/><rect width="20" height="40" fill="#151210"/></pattern>
<radialGradient id="pool" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff0c4" stop-opacity=".6"/>
 <stop offset=".55" stop-color="#ffe2a0" stop-opacity=".16"/><stop offset="1" stop-color="#ffe2a0" stop-opacity="0"/></radialGradient>
<radialGradient id="scr" cx=".5" cy=".5" r=".7"><stop offset="0" stop-color="#2c5a7a"/><stop offset=".8" stop-color="#16324a"/><stop offset="1" stop-color="#0c1a28"/></radialGradient>
<linearGradient id="wallg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1e2530"/><stop offset="1" stop-color="#121820"/></linearGradient>
</defs>"""
DEFS = DEFS.replace("</defs>", RIM_DEFS + "</defs>")

def svg(name, body, w=W, h=H):
    os.makedirs("art", exist_ok=True)
    open(f"art/{name}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{DEFS}{body}</svg>')

# ======================================================================= the dispatch center (behind Leo)
def city_map(x, y, w, h, seed=3, pin=True):
    r = random.Random(seed)
    s = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#0e1c26"/>']
    s.append(F(f"M{x},{y+h*.62} C{x+w*.3},{y+h*.5} {x+w*.55},{y+h*.8} {x+w},{y+h*.66} L{x+w},{y+h*.74} C{x+w*.55},{y+h*.9} {x+w*.3},{y+h*.6} {x},{y+h*.72} Z", "#173a52"))
    for k in range(1, 9):
        xx = x + w * k / 9 + r.uniform(-8, 8)
        s.append(L(f"M{xx:.0f},{y} L{xx + r.uniform(-20,20):.0f},{y+h}", "#2a4a5e", 2 if k % 3 else 5))
    for k in range(1, 7):
        yy = y + h * k / 7 + r.uniform(-6, 6)
        s.append(L(f"M{x},{yy:.0f} L{x+w},{yy + r.uniform(-14,14):.0f}", "#2a4a5e", 2 if k % 2 else 5))
    for _ in range(7):   # units on the map
        s.append(f'<circle cx="{r.uniform(x+20,x+w-20):.0f}" cy="{r.uniform(y+20,y+h-20):.0f}" r="7" fill="#5ad0ff"/>')
    if pin:
        px, py = x + w * .64, y + h * .38
        s.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="26" fill="#ff3020" opacity=".35"/><circle cx="{px:.0f}" cy="{py:.0f}" r="11" fill="#ff3020"/>')
    return "".join(s)

def console(x, y, w, sc=1.0, glow=True, chair=True):
    """A background dispatch workstation: twin monitors on a desk, an empty chair."""
    s = []
    mw, mh = 120 * sc, 86 * sc
    for k in (-1, 1):
        mx = x + k * mw * .55 - mw / 2
        s.append(f'<rect x="{mx:.0f}" y="{y-mh-30*sc:.0f}" width="{mw:.0f}" height="{mh:.0f}" rx="5" fill="#1a1c20" stroke="{OUT}" stroke-width="4"/>')
        s.append(f'<rect x="{mx+7*sc:.0f}" y="{y-mh-23*sc:.0f}" width="{mw-14*sc:.0f}" height="{mh-14*sc:.0f}" fill="{"url(#scr)" if glow else "#111418"}"/>')
        s.append(f'<rect x="{mx+mw/2-6*sc:.0f}" y="{y-30*sc:.0f}" width="{12*sc:.0f}" height="{30*sc:.0f}" fill="#1a1c20"/>')
    s.append(P(f"M{x-w/2:.0f},{y:.0f} L{x+w/2:.0f},{y:.0f} L{x+w/2-10*sc:.0f},{y+26*sc:.0f} L{x-w/2+10*sc:.0f},{y+26*sc:.0f} Z", "#3a3026", 4))
    if chair:
        s.append(P(f"M{x-40*sc:.0f},{y-60*sc:.0f} C{x-40*sc:.0f},{y-110*sc:.0f} {x+40*sc:.0f},{y-110*sc:.0f} {x+40*sc:.0f},{y-60*sc:.0f} L{x+36*sc:.0f},{y+10*sc:.0f} L{x-36*sc:.0f},{y+10*sc:.0f} Z", "#15171b", 4))
    if glow:
        s.append(f'<ellipse cx="{x:.0f}" cy="{y-mh*.7:.0f}" rx="{w*.7:.0f}" ry="{mh*1.2:.0f}" fill="#5ab0e0" opacity=".1" filter="url(#bl30)"/>')
    return "".join(s)

def center_bg(minute=14):
    s = ['<rect width="1080" height="1920" fill="url(#wallg)"/>', '<rect width="1080" height="1920" filter="url(#stain)" opacity=".35"/>']
    # acoustic wall panels
    for x in range(0, 1080, 135):
        s.append(f'<rect x="{x+4}" y="420" width="127" height="760" fill="#1a212b" stroke="#0e1218" stroke-width="4"/>')
    # Studio Quality layout: nothing with numbers or letters may sit behind Leo's head at any zoom.
    # The red LED wall clock lives on the far LEFT wall, clear of his headset; the CAD wall map hangs on the RIGHT
    # with its title bar above head height (the map itself may pass behind him: it carries no text).
    s.append(f'<rect x="610" y="430" width="360" height="360" fill="#0a0e12" stroke="{OUT}" stroke-width="8"/>')
    s.append(city_map(622, 486, 336, 292, 7))
    s.append(f'<rect x="622" y="442" width="336" height="40" fill="#14324a"/>')
    s.append(T(946, 472, "COUNTY 911 · CAD", 26, "#9ad4ff", "Anton", "end", 'letter-spacing="2"'))
    s.append(f'<rect x="84" y="560" width="176" height="118" rx="8" fill="#0c0808" stroke="{OUT}" stroke-width="7"/>')
    s.append(T(172, 648, f"02:{minute:02d}", 66, "#ff3a24", "Anton", "middle", 'letter-spacing="3" filter="url(#gl)"'))
    s.append(T(172, 712, "LOCAL TIME", 22, "#c8b890", "Anton", "middle", 'letter-spacing="4"'))
    # far rows of empty, glowing consoles
    for k, x in enumerate((150, 410, 670, 930)):
        s.append(console(x, 1080, 220, .9, glow=k != 2))
    for k, x in enumerate((70, 360, 720, 1010)):
        s.append(console(x, 1250, 300, 1.2, glow=k in (0, 3)))
    s.append('<rect width="1080" height="1920" filter="url(#grit)" opacity=".35"/>')
    # Leo's own desk edge in front: keyboard, a call phone, the radio mic
    s.append(P("M-20,1560 L1100,1560 L1100,1940 L-20,1940 Z", "#3a2e24", 6))
    s.append(F("M-20,1560 L1100,1560 L1100,1584 L-20,1584 Z", "#5a4836"))
    return "".join(s)

def front_monitors():   # the backs of two monitors in the near foreground corners, lighting his face
    s = []
    for x0, x1, sx in ((-60, 150, 1), (900, 1140, -1)):
        s.append(P(f"M{x0},1330 L{x1},1300 L{x1},1640 L{x0},1660 Z", "#16181c", 7))
        s.append(F(f"M{x0},1330 L{x1},1300 L{x1},1320 L{x0},1350 Z", "#2a2e34"))
    s.append(P("M330,1640 L750,1640 L770,1700 L310,1700 Z", "#202226", 5))            # keyboard
    for k in range(9):
        s.append(L(f"M{350+k*44},1660 L{380+k*44},1660 M{344+k*46},1680 L{374+k*46},1680", "#4a4e56", 6))
    return "".join(s)

def screen_glow():   # the cold blue light of the screens on his face (flickers)
    return ('<ellipse cx="540" cy="900" rx="380" ry="460" fill="#7ac8ff" opacity=".13" filter="url(#bl60)"/>'
            '<rect x="0" y="1200" width="1080" height="500" fill="#7ac8ff" opacity=".06" filter="url(#bl60)"/>')

def lamp_glow():   # the wall clock's red spill on the left wall
    return '<ellipse cx="172" cy="620" rx="230" ry="190" fill="#ff3a24" opacity=".16" filter="url(#bl60)"/>'

# ======================================================================= LEO
SKIN, SKIN_S, SKIN_H = "#d9a67c", "#b07c56", "#ecc09a"
HAIR, HAIR_H = "#3a2618", "#5a3c26"

def leo(expr="calm"):
    """Leo with rim light: cold console blue from behind-right (red all round for the double)."""
    return f'<g filter="url(#{"rimDbl" if expr == "double" else "rimLeo"})">{leo_body(expr)}</g>'

def leo_body(expr="calm"):
    s = []
    PO, PO2, POH = "#1f3e4a", "#152c36", "#2c5664"   # dispatcher polo, dark teal
    s.append(P("M90,1940 C100,1520 200,1350 380,1280 L540,1300 L700,1280 C880,1350 980,1520 990,1940 Z", PO, 7))
    s.append(F("M700,1280 C880,1350 980,1520 990,1940 L860,1940 C860,1650 800,1430 700,1310 Z", PO2))
    s.append(F("M380,1280 C260,1330 180,1430 150,1570 C200,1480 280,1390 400,1320 Z", POH))
    # polo collar + placket
    s.append(P("M430,1236 L540,1330 L650,1236 L690,1290 L600,1360 L540,1340 L480,1360 L390,1290 Z", PO2, 5))
    s.append(P("M520,1330 L560,1330 L560,1500 L520,1500 Z", PO2, 4))
    for y in (1370, 1440):
        s.append(f'<circle cx="540" cy="{y}" r="8" fill="#e6e0d0" stroke="{OUT}" stroke-width="2.5"/>')
    # DISPATCH chest patch + EMS shoulder star + name tag
    s.append(P("M180,1470 C200,1440 310,1440 330,1470 L330,1570 C310,1600 200,1600 180,1570 Z", "#0e1a20", 5))
    s.append(T(255, 1514, "911", 40, "#ff4a2a", "Anton"))
    s.append(T(255, 1556, "DISPATCH", 26, "#e6dcc0", "Anton", "middle", 'letter-spacing="2"'))
    s.append(P("M650,1520 L820,1520 L820,1574 L650,1574 Z", "#e2c464", 5))
    s.append(T(735, 1564, "LEO", 44, "#1a1410", "Anton", "middle", 'letter-spacing="6"'))
    # neck
    s.append(P("M460,1090 L620,1090 L634,1260 L540,1320 L446,1260 Z", SKIN, 6))
    s.append(F("M460,1130 C500,1180 580,1180 620,1130 L626,1200 C580,1240 500,1240 454,1200 Z", SKIN_S))
    # ears (the right one under the headset cup)
    for sx in (-1, 1):
        s.append(P(f"M{540+sx*200},800 C{540+sx*244},780 {540+sx*256},850 {540+sx*234},900 C{540+sx*220},930 {540+sx*202},920 {540+sx*196},900 Z", SKIN, 6))
        s.append(L(f"M{540+sx*216},830 C{540+sx*232},850 {540+sx*226},880 {540+sx*212},890", SKIN_S, 5))
    # head: narrower, softer jaw than Marcus
    head = ("M540,520 C654,520 730,584 738,700 C744,800 738,900 716,976 C690,1056 622,1116 540,1120 "
            "C458,1116 390,1056 364,976 C342,900 336,800 342,700 C350,584 426,520 540,520 Z")
    s.append(P(head, SKIN, 7))
    s.append(F("M694,640 C734,720 738,860 712,966 C688,1046 630,1104 560,1118 C632,1060 680,980 694,860 C704,780 702,700 694,640 Z", SKIN_S))
    s.append(F("M388,640 C368,700 364,760 370,820 C384,760 404,700 436,650 Z", SKIN_H, 'opacity=".7"'))
    # light stubble
    r = random.Random(7)
    for _ in range(90):
        x = r.uniform(410, 670); y = r.uniform(980, 1100)
        if abs(x - 540) / 160 + (1100 - y) / 150 > 1.6: continue
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2" fill="#5a3a24" opacity=".55"/>')
    # messy swept hair
    hair = ("M346,740 C326,620 380,500 520,480 C600,470 690,490 732,560 C760,610 752,690 740,740 "
            "C726,680 700,640 650,620 C640,650 600,660 560,640 C530,668 470,672 440,640 C400,660 366,700 346,740 Z")
    s.append(P(hair, HAIR, 6))
    s.append(F("M420,540 C480,500 580,494 640,520 C580,512 500,520 440,560 Z", HAIR_H))
    for k in range(5):
        x = 400 + k * 70
        s.append(L(f"M{x},{560+k*2} C{x+20},{530} {x+50},{520} {x+80},{540}", "#24160c", 4))
    s.append(P("M560,486 C600,440 660,446 690,470 C660,470 620,480 600,500 Z", HAIR, 5))   # a cowlick
    s.append(face(expr))
    # nose
    s.append(P("M530,820 C522,876 504,912 506,936 C516,954 566,954 576,936 C578,912 558,876 552,820", SKIN, 5))
    s.append(F("M552,840 C562,886 576,914 574,936 C566,948 554,950 546,946 C558,920 556,880 552,840 Z", SKIN_S))
    for sx in (-1, 1):
        s.append(f'<ellipse cx="{540+sx*18}" cy="942" rx="8" ry="5" fill="#4a2414"/>')
    s.append(mouth(expr))
    # headset: band over the head, cup on his right ear (screen left), boom mic to the mouth
    s.append(L("M330,820 C320,560 420,450 540,446 C660,450 760,560 750,820", OUT, 26) + L("M330,820 C320,560 420,450 540,446 C660,450 760,560 750,820", "#2a2c30", 16))
    s.append(P("M290,770 C290,740 360,736 364,770 L366,900 C362,932 292,932 290,900 Z", "#1c1e22", 6))
    s.append(P("M300,790 C300,770 350,768 352,790 L354,884 C350,904 302,904 300,884 Z", "#34373d", 3))
    s.append(P("M726,790 C726,770 770,770 770,790 L770,860 C770,876 726,876 726,860 Z", "#1c1e22", 5))
    boom = "M332,910 C340,980 380,1040 450,1060 L470,1050"
    s.append(L(boom, OUT, 16) + L(boom, "#2a2c30", 9))
    s.append(P("M460,1034 C470,1024 500,1028 504,1044 C506,1060 482,1068 466,1062 Z", "#1c1e22", 4))
    s.append(f'<circle cx="300" cy="830" r="6" fill="#ff3a24"/>')
    return "".join(s)

def face(expr):
    s = []
    by = {"calm": 740, "fear": 700, "talk": 726, "frozen": 690, "double": 712}[expr]
    for sx in (-1, 1):   # brows
        inner = by + (-16 if expr in ("fear", "frozen") else 6 if expr == "talk" else 0)
        s.append(P(f"M{540+sx*40},{inner} C{540+sx*80},{by-18} {540+sx*126},{by-20} {540+sx*152},{by-4} "
                   f"L{540+sx*150},{by+12} C{540+sx*126},{by} {540+sx*84},{by+2} {540+sx*44},{inner+18} Z", "#2a1a10", 4))
    for sx in (-1, 1):
        ex = 540 + sx * 98
        ry = {"calm": 30, "talk": 30, "fear": 42, "frozen": 46, "double": 44}[expr]
        s.append(P(f"M{ex-44},800 C{ex-40},{800-ry*.95:.0f} {ex+40},{800-ry*.95:.0f} {ex+44},800 C{ex+40},{800+ry*.95:.0f} {ex-40},{800+ry*.95:.0f} {ex-44},800 Z", "#f4efe4", 5))
        if expr in ("calm", "talk"):
            s.append(f'<circle cx="{ex+4}" cy="804" r="19" fill="#3a2414"/><circle cx="{ex+4}" cy="804" r="10" fill="#0e0a08"/><circle cx="{ex+10}" cy="796" r="6" fill="#fff"/>')
            s.append(P(f"M{ex-44},800 C{ex-40},{770} {ex+40},{770} {ex+44},800 C{ex+30},{786} {ex-30},{786} {ex-44},800 Z", SKIN, 4))   # heavy, tired lids
        elif expr == "double":
            s.append(f'<circle cx="{ex}" cy="800" r="6" fill="#0e0a08"/>')
        else:
            s.append(f'<circle cx="{ex}" cy="800" r="10" fill="#0e0a08"/><circle cx="{ex+4}" cy="796" r="3.5" fill="#fff"/>')
        s.append(L(f"M{ex-36},846 C{ex-12},862 {ex+12},862 {ex+36},846", SKIN_S, 5))   # bags under the eyes
        s.append(L(f"M{ex-30},858 C{ex-10},870 {ex+10},870 {ex+30},858", "#9a6a4c", 3, 'opacity=".6"'))
    if expr in ("fear", "frozen"):
        for x, y in ((700, 700), (380, 760), (716, 860)):
            s.append(P(f"M{x},{y} C{x+10},{y+18} {x+12},{y+30} {x},{y+34} C{x-12},{y+30} {x-10},{y+18} {x},{y} Z", "#dff0ff", 3))
    return "".join(s)

def mouth(expr):
    if expr == "calm":
        return L("M494,1020 C520,1028 560,1028 586,1016", "#5a2a1a", 7)
    if expr == "talk":
        return P("M500,1010 C520,1004 560,1004 580,1010 C576,1040 504,1040 500,1010 Z", "#3a120c", 5)
    if expr == "fear":
        return P("M508,1010 C518,1000 562,1000 572,1010 C578,1056 558,1074 540,1074 C522,1074 502,1056 508,1010 Z", "#2a0e08", 5)
    if expr == "double":   # ear to ear, too many teeth
        o = [P("M396,980 C460,1040 620,1040 684,980 C664,1066 600,1094 540,1094 C480,1094 416,1066 396,980 Z", "#2a0c0a", 5)]
        for k in range(18):
            x = 410 + k * 14.6; yy = 994 + 34 * math.sin(math.pi * (k + .5) / 18)
            o.append(f'<rect x="{x:.1f}" y="{yy:.1f}" width="12" height="20" fill="#f2ecdc" stroke="{OUT}" stroke-width="1.5"/>')
        return "".join(o)
    return L("M500,1024 L580,1024", "#3a1a10", 7)   # frozen

def leo_blink():
    s = []
    for sx in (-1, 1):
        ex = 540 + sx * 98
        s.append(P(f"M{ex-44},800 C{ex-38},766 {ex+38},766 {ex+44},800 C{ex+30},812 {ex-30},812 {ex-44},800 Z", SKIN, 5))
        s.append(L(f"M{ex-40},806 C{ex-14},816 {ex+14},816 {ex+40},806", "#2a1a10", 5))
    return "".join(s)

SCENES = {
    "leo_bg": lambda: [(f"l_center{m}", center_bg(m)) for m in (16, 17, 19)],
    "leo": lambda: [("l_center", center_bg()), ("l_leo", leo()), ("l_blink", leo_blink()), ("l_front", front_monitors()),
                    ("l_glow", screen_glow()), ("l_lamp", lamp_glow())],
}

if __name__ == "__main__":
    want = sys.argv[1:] or list(SCENES)
    names = []
    for sc in want:
        for name, body in SCENES[sc]():
            svg(name, body); names.append(name)
    print(" ".join(names))
