#!/usr/bin/env python3
"""ep06 story illustrations (1080x1920 SVG layers -> PNG). Bold ink-outline cartoon, warm vintage palette.
python3 story_art.py [scene ...]   (no args = everything)"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../characters"))
os.chdir(HERE)
from lineup2 import pts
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
<filter id="wob" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="2" seed="3"/>
 <feDisplacementMap in="SourceGraphic" scale="26"/></filter>
<radialGradient id="pool" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff0c4" stop-opacity=".6"/>
 <stop offset=".55" stop-color="#ffe2a0" stop-opacity=".16"/><stop offset="1" stop-color="#ffe2a0" stop-opacity="0"/></radialGradient>
<radialGradient id="crt" cx=".5" cy=".5" r=".7"><stop offset="0" stop-color="#b8d8c0"/><stop offset=".7" stop-color="#56766a"/><stop offset="1" stop-color="#1e2c28"/></radialGradient>
<linearGradient id="wallg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c3438"/><stop offset="1" stop-color="#1a2024"/></linearGradient>
<pattern id="hz" width="40" height="40" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
 <rect width="40" height="40" fill="#e2b21c"/><rect width="20" height="40" fill="#151210"/></pattern>
</defs>"""

def svg(name, body, w=W, h=H):
    os.makedirs("art", exist_ok=True)
    open(f"art/{name}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{DEFS}{body}</svg>')

def snow(r, x0, y0, x1, y1, n, lo=20, hi=245, op=1.0, sizes=(3, 4, 6, 9)):
    s = []
    for _ in range(n):
        g = r.randint(lo, hi)
        s.append(f'<rect x="{r.uniform(x0,x1):.0f}" y="{r.uniform(y0,y1):.0f}" width="{r.choice(sizes)}" height="{r.choice((2,3,3,4))}" fill="rgb({g},{g},{g})" opacity="{op}"/>')
    return "".join(s)

def tendril(r, x0, y0, ang, length, w0, segs=14, curl=.22):
    """A tapered black static tendril: returns (polygon svg, centreline points)."""
    pl, x, y, a = [], x0, y0, ang
    for k in range(segs + 1):
        pl.append((x, y, w0 * (1 - k / (segs + 1)) + 2))
        a += r.uniform(-curl, curl)
        x += math.cos(a) * length / segs; y += math.sin(a) * length / segs
    Lp, Rp = [], []
    for i, (x, y, w) in enumerate(pl):
        ax, ay, _ = pl[max(i - 1, 0)]; bx, by, _ = pl[min(i + 1, len(pl) - 1)]
        dx, dy = bx - ax, by - ay; n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n, dx / n
        j = r.uniform(.92, 1.08)
        Lp.append((x + nx * w / 2 * j, y + ny * w / 2 * j)); Rp.append((x - nx * w / 2 * j, y - ny * w / 2 * j))
    return f'<polygon points="{pts(Lp + Rp[::-1])}" fill="#050405"/>', pl

def tendrils(seed, origins, n_each, spread, length, w0, fizz=True):
    r = random.Random(seed); s, fz = [], []
    for (x, y, ang) in origins:
        for k in range(n_each):
            a = ang + r.uniform(-spread, spread)
            poly, pl = tendril(r, x, y, a, length * r.uniform(.6, 1.15), w0 * r.uniform(.6, 1.1))
            s.append(poly)
            if fizz:
                for (px, py, w) in pl[1:]:
                    for _ in range(4):
                        g = r.randint(90, 240)
                        fz.append(f'<rect x="{px + r.uniform(-w, w):.0f}" y="{py + r.uniform(-w, w):.0f}" width="{r.choice((4,6,9))}" height="3" fill="rgb({g},{g},{g})"/>')
    return "".join(s) + "".join(fz)

# ======================================================================= THE STATIC MAN reveal
SM_HEAD = "M540,410 C614,410 664,470 664,580 C664,690 626,800 540,812 C454,800 416,690 416,580 C416,470 466,410 540,410 Z"

def reveal_bg():
    s = ['<rect width="1080" height="1920" fill="#07060a"/>']
    # the dark corridor behind him: receding bars on both walls, a faint far door glow
    vx, vy = 540, 900
    for side in (-1, 1):
        for k in range(14):
            z = 1 + k * .55
            x = vx + side * 760 / z
            s.append(f'<line x1="{x:.0f}" y1="{vy - 900 / z:.0f}" x2="{x:.0f}" y2="{vy + 820 / z:.0f}" stroke="#1c1a1c" stroke-width="{max(2, 16 / z):.1f}"/>')
    s.append(f'<polygon points="{pts([(0,1920),(1080,1920),(640,960),(440,960)])}" fill="#141114"/>')
    s.append('<rect x="528" y="960" width="24" height="960" fill="#3a3010" opacity=".5"/>')
    s.append('<ellipse cx="540" cy="1760" rx="520" ry="200" fill="url(#pool)" opacity=".7"/>')
    s.append('<ellipse cx="540" cy="640" rx="420" ry="520" fill="#d8e4f0" opacity=".08" filter="url(#bl60)"/>')
    s.append('<rect width="1080" height="1920" filter="url(#stain)" opacity=".3"/>')
    return "".join(s)

def reveal_tendrils():   # spreading behind him, over the walls and floor
    return (tendrils(21, [(440, 900, math.pi * 1.1), (640, 900, -math.pi * .1), (430, 1050, math.pi * .9), (650, 1050, math.pi * .1),
                          (330, 760, math.pi * 1.25), (750, 760, -math.pi * .25)], 3, .45, 640, 70)
            + tendrils(29, [(470, 1870, math.pi * .75), (610, 1870, math.pi * .25), (540, 1880, math.pi * .5)], 3, .5, 420, 56))

def reveal_body():
    s = []
    BK, BK2, RIM = "#0b0a0e", "#1d1c24", "#d9c9a0"
    # legs + floor shadow
    s.append('<ellipse cx="540" cy="1880" rx="300" ry="40" fill="#000" opacity=".7"/>')
    for sx in (-1, 1):
        s.append(P(f"M{540+sx*20},1440 L{540+sx*120},1440 L{540+sx*112},1880 L{540+sx*30},1880 Z", BK, 6))
    # long arms hanging past the hips, fingers like wires
    for sx in (-1, 1):
        sh = 540 + sx * 220
        arm = f"M{sh},880 C{sh+sx*40},1060 {sh+sx*44},1260 {sh+sx*30},1480 L{sh-sx*30},1480 C{sh-sx*30},1260 {sh-sx*44},1060 {sh-sx*70},900 Z"
        s.append(P(arm, BK, 6))
        hx = sh
        s.append(P(f"M{hx-34},1470 L{hx+34},1470 L{hx+30},1530 L{hx-30},1530 Z", "#d8d2c6", 5))
        for k in range(4):   # four long thin fingers, tapering and hooked at the tips
            fx = hx - 26 + k * 17
            ln = (130, 170, 180, 140)[k]
            bend = -sx * (8 + k * 5)
            d = f"M{fx},1524 C{fx},{1524+ln*.5:.0f} {fx+bend*.6:.0f},{1524+ln*.8:.0f} {fx+bend*1.8:.0f},{1524+ln:.0f}"
            s.append(L(d, OUT, 18) + L(d, "#d8d2c6", 10) + L(d, "#a8a296", 3, 'transform="translate(2,0)"'))
    # suit jacket: tall, narrow waist, sharp shoulders
    jacket = ("M540,830 C470,830 360,846 310,880 C292,960 300,1100 330,1240 C350,1340 360,1420 366,1480 "
              "L714,1480 C720,1420 730,1340 750,1240 C780,1100 788,960 770,880 C720,846 610,830 540,830 Z")
    s.append(P(jacket, BK, 7))
    s.append(F("M310,880 C292,960 300,1100 330,1240 L346,1240 C324,1100 318,960 330,886 Z", RIM, 'opacity=".55"'))   # torch rim light
    s.append(F("M770,880 C788,960 780,1100 750,1240 L738,1240 C764,1100 770,960 758,886 Z", "#7a8aa0", 'opacity=".35"'))
    # shirt V, red tie, lapels
    s.append(P("M490,830 L590,830 L560,1010 L540,1030 L520,1010 Z", "#ece6d8", 5))
    s.append(P("M528,846 L552,846 L560,870 L548,1000 L540,1014 L532,1000 L520,870 Z", "#9c1414", 4))
    s.append(F("M536,870 L546,870 L542,990 Z", "#c83a2a"))
    for sx in (-1, 1):
        s.append(P(f"M{540+sx*50},830 L{540+sx*120},846 L{540+sx*70},1060 L{540+sx*14},1130 L{540+sx*20},1030 Z", BK2, 5))
    for y in (1180, 1290):
        s.append(f'<circle cx="540" cy="{y}" r="9" fill="#26252c" stroke="{OUT}" stroke-width="3"/>')
    s.append(P("M610,930 L680,926 L684,944 L612,948 Z", "#26252c", 3))   # breast pocket
    # neck + collar
    s.append(P("M506,780 L574,780 L580,842 L500,842 Z", "#ded8cc", 5))
    return "".join(s)

def reveal_head(k):   # the static face: a fresh field of TV snow per frame
    r = random.Random(100 + k)
    s = [f'<clipPath id="hc{k}"><path d="{SM_HEAD}"/></clipPath>',
         f'<g clip-path="url(#hc{k})"><rect x="400" y="400" width="280" height="420" fill="#6c6c70"/>',
         snow(r, 400, 400, 680, 820, 2600)]
    for _ in range(7):
        y = r.uniform(410, 810)
        s.append(f'<rect x="400" y="{y:.0f}" width="280" height="{r.choice((3,5,8))}" fill="#fff" opacity="{r.uniform(.25,.6):.2f}"/>')
    s.append('<rect x="400" y="400" width="280" height="420" fill="url(#crt)" opacity=".18"/></g>')
    s.append(P(SM_HEAD, "none", 7))
    for _ in range(46):   # fizz escaping the head
        a = r.uniform(0, 2 * math.pi); rr = r.uniform(1.0, 1.35)
        x, y = 540 + 124 * rr * math.cos(a), 610 + 200 * rr * math.sin(a)
        g = r.randint(110, 250)
        s.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{r.choice((4,6,10))}" height="3" fill="rgb({g},{g},{g})"/>')
    return "".join(s)

def reveal_glow():
    return ('<ellipse cx="540" cy="610" rx="230" ry="300" fill="#c8d8ff" opacity=".22" filter="url(#bl30)"/>'
            '<ellipse cx="540" cy="1100" rx="380" ry="560" fill="#fff0c8" opacity=".07" filter="url(#bl60)"/>')

# ======================================================================= MARCUS
SKIN, SKIN_S, SKIN_H = "#a46e46", "#7e5032", "#c08a5c"

def office_bg(snow_mode=False, seed=1):
    r = random.Random(seed)
    s = ['<rect width="1080" height="1920" fill="url(#wallg)"/>']
    for y in range(140, 1500, 150):   # cinder-block wall
        off = 0 if (y // 150) % 2 else 90
        for x in range(-off, 1080, 180):
            s.append(f'<rect x="{x}" y="{y}" width="180" height="150" fill="none" stroke="#161c1f" stroke-width="4"/>')
    s.append('<rect width="1080" height="1920" filter="url(#stain)" opacity=".4"/>')
    # monitor bank, top left: 2 x 3 CRTs with corridor feeds
    for i in range(2):
        for j in range(3):
            x, y = 40 + j * 0, 0
    feeds = []
    for row in range(3):
        for col in range(2):
            x, y = 34 + col * 214, 330 + row * 196
            feeds.append((x, y))
    for n, (x, y) in enumerate(feeds):
        s.append(f'<rect x="{x}" y="{y}" width="200" height="182" rx="10" fill="#2a2a28" stroke="{OUT}" stroke-width="6"/>')
        s.append(f'<rect x="{x+16}" y="{y+16}" width="168" height="130" rx="16" fill="url(#crt)" stroke="{OUT}" stroke-width="4"/>')
        if snow_mode:
            s.append(snow(r, x + 18, y + 18, x + 182, y + 144, 260, 60, 250))
        else:   # tiny corridor: vanishing lines + a lamp
            cx, cy = x + 100, y + 76
            for sx in (-1, 1):
                s.append(L(f"M{cx+sx*82},{y+18} L{cx+sx*14},{cy}", "#2e4a40", 3) + L(f"M{cx+sx*82},{y+144} L{cx+sx*14},{cy+14}", "#2e4a40", 3))
            s.append(f'<rect x="{cx-14}" y="{cy}" width="28" height="14" fill="#1e3a30"/>')
        s.append(T(x + 30, y + 168, f"CAM {n+1}", 18, "#c8c0a8", "Anton", "start"))
        s.append(f'<circle cx="{x+176}" cy="{y+164}" r="6" fill="#ff3020"/>')
    # wall clock, top right
    s.append(f'<circle cx="890" cy="470" r="80" fill="#e8e0cc" stroke="{OUT}" stroke-width="8"/>')
    for k in range(12):
        a = k * math.pi / 6
        s.append(L(f"M{890+64*math.sin(a):.0f},{470-64*math.cos(a):.0f} L{890+54*math.sin(a):.0f},{470-54*math.cos(a):.0f}", OUT, 5))
    s.append(L("M890,470 L872,422", OUT, 9) + L("M890,470 L842,490", OUT, 6))   # 11:48
    s.append(f'<circle cx="890" cy="470" r="8" fill="{OUT}"/>')
    # the red-marker rule, taped above the desk (right), clear of Marcus's head
    s.append(f'<g transform="rotate(3 915 740)"><rect x="790" y="610" width="270" height="270" fill="#efe6cc" stroke="{OUT}" stroke-width="5"/>'
             f'<rect x="880" y="596" width="90" height="30" fill="#d8cfa6" opacity=".85"/>'
             + T(925, 668, "IF MONITORS", 38, "#c4161a", "Caveat", "middle", 'font-weight="bold"')
             + T(925, 712, "TURN TO SNOW", 38, "#c4161a", "Caveat")
             + T(925, 770, "DON&#8217;T LOOK", 50, "#c4161a", "Caveat")
             + T(925, 826, "AT THE GLASS!!", 42, "#c4161a", "Caveat")
             + L("M820,784 L1030,782", "#c4161a", 4) + '</g>')
    # desk edge
    s.append(P("M-20,1500 L1100,1500 L1100,1940 L-20,1940 Z", "#4a3826", 6))
    s.append(F("M-20,1500 L1100,1500 L1100,1524 L-20,1524 Z", "#6a5238"))
    return "".join(s)

def marcus(expr="calm"):
    s = []
    # shoulders + uniform (navy), radio, name tag, SECURITY patch
    NV, NV2, NVH = "#24324c", "#18233a", "#33456a"
    s.append(P("M90,1940 C100,1500 200,1340 380,1270 L540,1300 L700,1270 C880,1340 980,1500 990,1940 Z", NV, 7))
    s.append(F("M700,1270 C880,1340 980,1500 990,1940 L860,1940 C860,1640 800,1420 700,1300 Z", NV2))
    s.append(F("M380,1270 C260,1320 180,1420 150,1560 C200,1470 280,1380 400,1310 Z", NVH))
    # collar + undershirt
    s.append(P("M440,1220 L540,1330 L640,1220 L660,1260 L540,1420 L420,1260 Z", "#e6dfd0", 5))
    s.append(P("M400,1250 L440,1212 L540,1330 L470,1390 Z", NV, 6))
    s.append(P("M680,1250 L640,1212 L540,1330 L610,1390 Z", NV, 6))
    s.append(L("M540,1420 L540,1940", OUT, 5))
    for y in (1500, 1640, 1780):
        s.append(f'<circle cx="560" cy="{y}" r="10" fill="#c8b070" stroke="{OUT}" stroke-width="3"/>')
    # epaulettes
    for sx in (-1, 1):
        s.append(P(f"M{540+sx*170},1290 L{540+sx*330},1350 L{540+sx*322},1384 L{540+sx*160},1326 Z", NV2, 5))
    # name tag + patch
    s.append(P("M640,1520 L820,1520 L820,1572 L640,1572 Z", "#d8b458", 5))
    s.append(T(730, 1562, "MARCUS", 42, "#1a1410", "Anton", "middle", 'letter-spacing="3"'))
    s.append(P("M180,1450 C200,1420 300,1420 320,1450 L320,1560 C300,1590 200,1590 180,1560 Z", "#1a1a1a", 5))
    s.append(T(250, 1500, "SECURITY", 30, "#e0c060", "Anton"))
    s.append(T(250, 1542, "SECTOR 4", 24, "#c8c0a8", "Anton"))
    # shoulder radio + coiled cord
    s.append(P("M330,1330 L400,1320 L410,1430 L340,1440 Z", "#1c1c1e", 5))
    s.append(L("M352,1322 L346,1260", OUT, 7))
    s.append(f'<circle cx="372" cy="1350" r="7" fill="#ff3020"/>')
    for k in range(6):
        s.append(L(f"M{380+k*10},{1440+k*12} c12,-4 12,10 0,12", "#1c1c1e", 5))
    # neck
    s.append(P("M455,1080 L625,1080 L640,1260 L540,1320 L440,1260 Z", SKIN, 6))
    s.append(F("M455,1120 C500,1170 580,1170 625,1120 L630,1190 C580,1230 500,1230 450,1190 Z", SKIN_S))
    # ears
    for sx in (-1, 1):
        s.append(P(f"M{540+sx*205},800 C{540+sx*250},780 {540+sx*262},850 {540+sx*240},900 C{540+sx*226},930 {540+sx*206},920 {540+sx*200},900 Z", SKIN, 6))
        s.append(L(f"M{540+sx*222},830 C{540+sx*238},850 {540+sx*232},880 {540+sx*218},890", SKIN_S, 5))
    # head: squared jaw, a little stubble
    head = ("M540,520 C660,520 740,580 748,700 C754,800 750,900 728,980 C704,1060 630,1120 540,1124 "
            "C450,1120 376,1060 352,980 C330,900 326,800 332,700 C340,580 420,520 540,520 Z")
    s.append(P(head, SKIN, 7))
    s.append(F("M700,640 C744,720 748,860 724,970 C700,1050 640,1110 560,1122 C640,1060 690,980 704,860 C714,780 712,700 700,640 Z", SKIN_S))
    s.append(F("M380,640 C360,700 356,760 362,820 C376,760 396,700 430,650 Z", SKIN_H, 'opacity=".7"'))
    # stubble jaw + short beard
    r = random.Random(4)
    beard = "M372,930 C400,1050 470,1112 540,1116 C610,1112 680,1050 708,930 C680,1010 620,1060 540,1062 C460,1060 400,1010 372,930 Z"
    s.append(F(beard, "#3a2418", 'opacity=".55"'))
    for _ in range(160):
        x = r.uniform(400, 680); y = r.uniform(960, 1100)
        if abs(x - 540) / 170 + (1100 - y) / 160 > 1.6: continue
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.2" fill="#2a1a10" opacity=".7"/>')
    # hair: tight fade with a grey temple
    hair = ("M336,720 C330,600 400,500 540,496 C680,500 752,600 744,720 C730,660 700,620 650,606 "
            "C600,596 480,596 430,606 C380,620 350,660 336,720 Z")
    s.append(P(hair, "#1c1410", 6))
    s.append(F("M346,690 C350,640 372,610 404,600 C380,640 366,680 362,720 Z", "#8c8478"))
    s.append(F("M734,690 C730,640 708,610 676,600 C700,640 714,680 718,720 Z", "#8c8478"))
    for _ in range(40):
        x = r.uniform(400, 680); y = r.uniform(520, 600)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2" fill="#3c3028"/>')
    s.append(face(expr))
    # nose
    s.append(P("M528,820 C520,880 498,920 500,944 C510,964 570,964 580,944 C582,920 560,880 552,820", SKIN, 5))
    s.append(F("M552,840 C562,890 580,920 578,944 C570,958 556,960 546,956 C560,930 556,880 552,840 Z", SKIN_S))
    for sx in (-1, 1):
        s.append(f'<ellipse cx="{540+sx*20}" cy="950" rx="9" ry="5" fill="#3a2014"/>')
    s.append(mouth(expr))
    # lanyard
    s.append(L("M430,1270 L470,1470 M650,1270 L610,1470", "#8c1a14", 9))
    s.append(P("M480,1460 L600,1460 L600,1610 L480,1610 Z", "#e8e2d4", 5))
    s.append(f'<rect x="496" y="1478" width="44" height="52" fill="{SKIN}" stroke="{OUT}" stroke-width="3"/>')
    s.append(L("M552,1488 L588,1488 M552,1506 L584,1506 M496,1560 L584,1560 M496,1580 L560,1580", "#6a6050", 4))
    return "".join(s)

def face(expr):
    s = []
    by = {"calm": 742, "fear": 700, "hiss": 760, "relief": 736}[expr]
    for sx in (-1, 1):   # brows
        inner = by + (18 if expr == "hiss" else -14 if expr == "fear" else 0)
        s.append(P(f"M{540+sx*40},{inner} C{540+sx*80},{by-20} {540+sx*130},{by-22} {540+sx*160},{by-4} "
                   f"L{540+sx*158},{by+14} C{540+sx*130},{by} {540+sx*84},{by+2} {540+sx*44},{inner+20} Z", "#1c1410", 4))
    for sx in (-1, 1):
        ex = 540 + sx * 100
        if expr in ("calm", "fear"):
            ry = 34 if expr == "calm" else 42
            s.append(P(f"M{ex-46},800 C{ex-42},{800-ry*.95:.0f} {ex+42},{800-ry*.95:.0f} {ex+46},800 C{ex+42},{800+ry*.95:.0f} {ex-42},{800+ry*.95:.0f} {ex-46},800 Z", "#f4efe4", 5))
            if expr == "calm":
                s.append(f'<circle cx="{ex+4}" cy="802" r="21" fill="#1a1210"/><circle cx="{ex+10}" cy="794" r="7" fill="#fff"/>')
            else:
                s.append(f'<circle cx="{ex}" cy="800" r="11" fill="#1a1210"/><circle cx="{ex+4}" cy="796" r="3.5" fill="#fff"/>')
        elif expr == "hiss":   # squeezed shut
            s.append(L(f"M{ex-42},{790} L{ex+sx*0},{806} L{ex+42},{790}", "#1c1410", 7))
            s.append(L(f"M{ex-36},{822} C{ex-10},{830} {ex+10},{830} {ex+36},{822}", SKIN_S, 4))
        else:                  # relief: soft closed lids
            s.append(L(f"M{ex-40},806 C{ex-14},822 {ex+14},822 {ex+40},806", "#1c1410", 7))
        s.append(L(f"M{ex-38},852 C{ex-14},868 {ex+14},868 {ex+38},852", SKIN_S, 5))
    if expr in ("fear", "hiss", "relief"):   # sweat
        for x, y in ((700, 700), (372, 760), (720, 860)):
            s.append(P(f"M{x},{y} C{x+10},{y+18} {x+12},{y+30} {x},{y+34} C{x-12},{y+30} {x-10},{y+18} {x},{y} Z", "#dff0ff", 3))
    return "".join(s)

def mouth(expr):
    s = [P("M470,996 C500,980 530,984 540,990 C550,984 580,980 610,996 C596,1010 566,1010 540,1004 C514,1010 484,1010 470,996 Z", "#1c1410", 4)]
    if expr == "calm":
        s.append(L("M492,1034 C520,1028 560,1028 588,1034", "#3a1a10", 7))
    elif expr == "fear":
        s.append(P("M506,1020 C516,1012 564,1012 574,1020 C580,1060 560,1080 540,1080 C520,1080 500,1060 506,1020 Z", "#2a0e08", 5))
    elif expr == "hiss":
        s.append(P("M486,1018 L594,1018 L588,1052 L492,1052 Z", "#f2ece0", 5))
        for x in (510, 530, 550, 570):
            s.append(L(f"M{x},1020 L{x},1050", "#8a7a68", 3))
        s.append(L("M488,1035 L592,1035", "#8a7a68", 3))
    else:
        s.append(L("M494,1028 C520,1042 560,1042 586,1028", "#3a1a10", 7))
    return "".join(s)

def marcus_blink():   # eyelids for blinks
    s = []
    for sx in (-1, 1):
        ex = 540 + sx * 100
        s.append(P(f"M{ex-46},800 C{ex-40},766 {ex+40},766 {ex+46},800 C{ex+30},812 {ex-30},812 {ex-46},800 Z", SKIN, 5))
        s.append(L(f"M{ex-42},806 C{ex-14},816 {ex+14},816 {ex+42},806", "#1c1410", 5))
    return "".join(s)

def monitor_glow():
    return ('<rect x="0" y="300" width="500" height="640" fill="#9ad0b0" opacity=".16" filter="url(#bl30)"/>'
            '<ellipse cx="300" cy="900" rx="300" ry="200" fill="#9ad0b0" opacity=".1" filter="url(#bl60)"/>')

def desk_lamp_glow():
    return '<ellipse cx="880" cy="1180" rx="320" ry="280" fill="#ffd690" opacity=".16" filter="url(#bl60)"/>'

SCENES = {
    "reveal": lambda: [("sm_bg", reveal_bg()), ("sm_tendrils", reveal_tendrils()), ("sm_body", reveal_body()),
                       ("sm_glow", reveal_glow())] + [(f"sm_head{k}", reveal_head(k)) for k in range(4)],
    "marcus": lambda: [("m_office", office_bg()), ("m_marcus", marcus()), ("m_blink", marcus_blink()),
                       ("m_monglow", monitor_glow()), ("m_lamp", desk_lamp_glow())],
}

if __name__ == "__main__":
    want = sys.argv[1:] or list(SCENES)
    names = []
    for sc in want:
        for name, body in SCENES[sc]():
            svg(name, body); names.append(name)
    print(" ".join(names))
