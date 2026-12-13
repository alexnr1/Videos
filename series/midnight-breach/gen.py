# Procedural SVG: a folklore monster in an iron cell (1080x1920). Everything is drawn in code.
import random, math, base64
R = random.Random(7)
W, H = 1080, 1920
O = []                      # svg body
def a(s): O.append(s)
def f(x): return f'{x:.1f}'

FONT = base64.b64encode(open('/home/user/Videos/work/legend/font/package/files/anton-latin-400-normal.woff2', 'rb').read()).decode()

# ------------------------------------------------------------------ defs
a(f'''<defs>
<style>@font-face{{font-family:Anton;src:url(data:font/woff2;base64,{FONT}) format('woff2');}}</style>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 0.10"/></feComponentTransfer></filter>
<filter id="grime" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.012 0.03" numOctaves="4" seed="11"/><feColorMatrix values="0 0 0 0 0.02  0 0 0 0 0.03  0 0 0 0 0.02  0 0 0 -2.2 1.25"/></filter>
<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="3" seed="5" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5"/></filter>
<filter id="stampDistress" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.35" numOctaves="2" seed="9" result="n"/><feColorMatrix in="n" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -2.4 2.05" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in" result="d"/><feGaussianBlur in="d" stdDeviation="9" result="g"/><feMerge><feMergeNode in="g"/><feMergeNode in="d"/></feMerge></filter>
<filter id="blur8"><feGaussianBlur stdDeviation="8"/></filter>
<filter id="blur20" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="20"/></filter>
<filter id="blur40" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter>
<filter id="eyeGlow" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="14" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="wallShade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".75"/><stop offset=".45" stop-color="#000" stop-opacity=".15"/><stop offset="1" stop-color="#000" stop-opacity=".6"/></linearGradient>
<linearGradient id="floorIn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1d24"/><stop offset="1" stop-color="#2c2e36"/></linearGradient>
<linearGradient id="floorOut" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#23252d"/><stop offset=".5" stop-color="#15161b"/><stop offset="1" stop-color="#08080b"/></linearGradient>
<linearGradient id="cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff1cf" stop-opacity=".7"/><stop offset=".55" stop-color="#ffe3b0" stop-opacity=".22"/><stop offset="1" stop-color="#ffd9a0" stop-opacity="0"/></linearGradient>
<linearGradient id="bar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#07080b"/><stop offset=".22" stop-color="#2b2f39"/><stop offset=".42" stop-color="#9aa3b5"/><stop offset=".5" stop-color="#5a6070"/><stop offset=".8" stop-color="#1e2129"/><stop offset="1" stop-color="#050608"/></linearGradient>
<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a505e"/><stop offset=".25" stop-color="#262a33"/><stop offset=".8" stop-color="#14161c"/><stop offset="1" stop-color="#07080a"/></linearGradient>
<radialGradient id="skin" cx=".5" cy=".28" r=".75"><stop offset="0" stop-color="#dfe4ea"/><stop offset=".38" stop-color="#a9b3c1"/><stop offset=".75" stop-color="#5f6a7d"/><stop offset="1" stop-color="#2e3442"/></radialGradient>
<radialGradient id="ear" cx=".7" cy=".7" r=".9"><stop offset="0" stop-color="#9aa4b3"/><stop offset="1" stop-color="#3a4252"/></radialGradient>
<radialGradient id="eye" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6c8"/><stop offset=".3" stop-color="#ffb14a"/><stop offset=".65" stop-color="#ff2a14"/><stop offset="1" stop-color="#7a0000"/></radialGradient>
<linearGradient id="cloak" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2b38"/><stop offset=".35" stop-color="#15151d"/><stop offset="1" stop-color="#060609"/></linearGradient>
<linearGradient id="lining" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9a1a24"/><stop offset=".5" stop-color="#5a0c14"/><stop offset="1" stop-color="#22040a"/></linearGradient>
<linearGradient id="tunic" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2e3e"/><stop offset="1" stop-color="#120d16"/></linearGradient>
<radialGradient id="vig" cx=".5" cy=".45" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".88"/></radialGradient>
<radialGradient id="alarm" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ff3b30" stop-opacity=".75"/><stop offset="1" stop-color="#ff3b30" stop-opacity="0"/></radialGradient>
<radialGradient id="shadow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#000" stop-opacity=".85"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<radialGradient id="pool" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe2b0" stop-opacity=".35"/><stop offset="1" stop-color="#ffe2b0" stop-opacity="0"/></radialGradient>
<linearGradient id="hand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c4ccd7"/><stop offset="1" stop-color="#5d687a"/></linearGradient>
</defs>''')

# ------------------------------------------------------------------ the cell interior: stone wall
a('<rect width="1080" height="1920" fill="#0b0c11"/>')
a('<g id="wall">')
y = 230; row = 0
while y < 1360:
    bh = R.randint(78, 96); x = -R.randint(0, 120)
    while x < W:
        bw = R.randint(150, 240); l = R.randint(34, 50); c = f'hsl({R.randint(215, 235)},{R.randint(6, 12)}%,{l * 0.42:.0f}%)'
        a(f'<rect x="{x+3}" y="{y+3}" width="{bw-6}" height="{bh-6}" rx="9" fill="{c}" stroke="#07080b" stroke-width="3"/>')
        a(f'<path d="M{x+8},{y+bh-8} L{x+8},{y+10} Q{x+10},{y+7} {x+bw-12},{y+7}" stroke="#ffffff" stroke-opacity=".07" stroke-width="4" fill="none"/>')
        a(f'<path d="M{x+12},{y+bh-6} L{x+bw-7},{y+bh-6} L{x+bw-7},{y+12}" stroke="#000" stroke-opacity=".35" stroke-width="5" fill="none"/>')
        for _ in range(R.randint(0, 2)):
            cx, cy = x + R.uniform(20, bw - 20), y + R.uniform(15, bh - 15)
            a(f'<path d="M{f(cx)},{f(cy)} l{f(R.uniform(-18,18))},{f(R.uniform(8,22))} l{f(R.uniform(-10,10))},{f(R.uniform(6,16))}" stroke="#000" stroke-opacity=".45" stroke-width="2" fill="none"/>')
        x += bw
    y += bh; row += 1
a('<rect x="0" y="230" width="1080" height="1130" filter="url(#grime)" opacity=".9"/>')
for i in range(9):    # water stains
    sx = R.uniform(40, 1040); a(f'<rect x="{f(sx)}" y="230" width="{f(R.uniform(14,40))}" height="{f(R.uniform(250,700))}" fill="#000" opacity=".22" filter="url(#blur8)"/>')
# claw scratches and tally marks on the wall
def scratch(x, y, L, ang, n=4):
    for k in range(n):
        ox = k * 16; pts = [(x + ox, y)]
        for j in range(1, 6): pts.append((x + ox + math.sin(ang) * L * j / 5 + R.uniform(-3, 3), y + math.cos(ang) * L * j / 5))
        d = 'M' + ' L'.join(f'{f(p[0])},{f(p[1])}' for p in pts)
        a(f'<path d="{d}" stroke="#05060a" stroke-width="7" stroke-linecap="round" fill="none"/><path d="{d}" transform="translate(2,-2)" stroke="#8b93a6" stroke-opacity=".35" stroke-width="2" fill="none"/>')
scratch(150, 430, 170, 0.35); scratch(820, 520, 150, -0.3); scratch(880, 980, 120, 0.2, 3)
for k in range(7):
    a(f'<path d="M{150 + k * 16},{1040} l{R.uniform(-3,3):.1f},{70}" stroke="#c9cfdb" stroke-opacity=".28" stroke-width="4" stroke-linecap="round"/>')
a('<path d="M140,1075 L270,1045" stroke="#c9cfdb" stroke-opacity=".28" stroke-width="4" stroke-linecap="round"/>')
# broken chains on the wall
def chain(x0, y0, n, dx, dy):
    for i in range(n):
        x, y = x0 + dx * i, y0 + dy * i; rot = 90 if i % 2 else 0
        a(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{14 if rot else 9}" ry="{9 if rot else 14}" fill="none" stroke="#07080b" stroke-width="9"/><ellipse cx="{f(x)}" cy="{f(y)}" rx="{14 if rot else 9}" ry="{9 if rot else 14}" fill="none" stroke="#6a7080" stroke-width="4"/>')
a('<rect x="92" y="610" width="34" height="24" rx="5" fill="#2a2e38" stroke="#07080b" stroke-width="3"/>'); chain(109, 650, 11, 1.5, 22)
a('<path d="M118,890 q20,24 0,48 q-20,-24 0,-48" fill="none" stroke="#07080b" stroke-width="10"/><path d="M118,890 q20,24 0,48 q-20,-24 0,-48" fill="none" stroke="#7a8090" stroke-width="4"/>')
a('<rect x="954" y="610" width="34" height="24" rx="5" fill="#2a2e38" stroke="#07080b" stroke-width="3"/>'); chain(971, 650, 6, -1, 22)
a('<rect x="0" y="230" width="1080" height="1130" fill="url(#wallShade)"/>')
a('</g>')

# cell floor
a('<path d="M0,1340 L1080,1340 L1080,1470 L0,1470 Z" fill="url(#floorIn)"/>')
a('<path d="M0,1340 L1080,1340" stroke="#07080b" stroke-width="6"/>')
for i in range(14): a(f'<path d="M{i*90},{1342} L{i*90-40},{1470}" stroke="#000" stroke-opacity=".3" stroke-width="2"/>')
a('<ellipse cx="540" cy="1455" rx="430" ry="60" fill="url(#pool)"/>')
a('<ellipse cx="540" cy="1462" rx="330" ry="34" fill="url(#shadow)"/>')

# hanging cage lamp + volumetric cone (inside the cell)
a('<path d="M540,230 L540,300" stroke="#07080b" stroke-width="6"/>')
a('<path d="M420,1460 L470,330 L610,330 L660,1460 Z" fill="url(#cone)" filter="url(#blur20)"/>')
a('<path d="M300,1460 L490,330 L590,330 L780,1460 Z" fill="url(#cone)" opacity=".55" filter="url(#blur40)"/>')
a('<ellipse cx="540" cy="332" rx="120" ry="60" fill="#fff0c8" opacity=".35" filter="url(#blur20)"/>')
a('<path d="M494,300 L586,300 L606,334 L474,334 Z" fill="#2a2e38" stroke="#07080b" stroke-width="4"/><ellipse cx="540" cy="336" rx="34" ry="12" fill="#fff6d8"/>')
for k in range(-2, 3): a(f'<path d="M{540 + k*18},302 L{540 + k*24},336" stroke="#07080b" stroke-width="3"/>')
for i in range(70):    # dust motes in the beam
    t = R.random(); yy = 340 + t * 1100; half = 70 + 250 * t; xx = 540 + R.uniform(-half, half) * 0.8
    a(f'<circle cx="{f(xx)}" cy="{f(yy)}" r="{f(R.uniform(1.2,3.2))}" fill="#fff3d6" opacity="{f(R.uniform(.25,.7))}"/>')

# ------------------------------------------------------------------ the monster
def hairStrand(x0, y0, ang, L, w, col, curl):
    x1, y1 = x0 + math.cos(ang) * L * 0.5 + curl * 20, y0 + math.sin(ang) * L * 0.5
    x2, y2 = x0 + math.cos(ang + curl * 0.35) * L, y0 + math.sin(ang + curl * 0.35) * L
    nx, ny = -math.sin(ang) * w, math.cos(ang) * w
    return f'<path d="M{f(x0-nx)},{f(y0-ny)} Q{f(x1-nx*0.6)},{f(y1-ny*0.6)} {f(x2)},{f(y2)} Q{f(x1+nx*0.6)},{f(y1+ny*0.6)} {f(x0+nx)},{f(y0+ny)} Z" fill="{col}"/>'

SCL = 1.32
TX = lambda x: 540 + (x - 540) * SCL
TY = lambda y: 860 + (y - 860) * SCL
a(f'<g id="monster" transform="translate(540,860) scale({SCL}) translate(-540,-860)">')
a('<ellipse cx="540" cy="1470" rx="300" ry="26" fill="#000" opacity=".7" filter="url(#blur8)"/>')
# cloak: back panel with folds
cloak = 'M300,860 C250,960 210,1120 170,1300 C150,1390 150,1440 160,1468 C260,1450 330,1475 400,1458 C470,1478 540,1462 610,1476 C690,1460 760,1478 830,1456 C880,1466 920,1452 940,1466 C930,1360 880,1150 820,980 C800,920 790,885 780,860 Z'
a(f'<path d="{cloak}" fill="url(#cloak)" stroke="#040406" stroke-width="4"/>')
for i in range(16):   # cloth folds: dark troughs and soft highlights
    x0 = 300 + i * 32 + R.uniform(-6, 6); x1 = 175 + i * 52 + R.uniform(-10, 10); bend = R.uniform(-40, 40)
    a(f'<path d="M{f(x0)},{f(880 + R.uniform(0,40))} C{f(x0 + bend)},{1050} {f(x1 - bend)},{1250} {f(x1)},{f(1460 + R.uniform(-6,10))}" stroke="#000" stroke-opacity=".55" stroke-width="{f(R.uniform(5,10))}" fill="none" stroke-linecap="round"/>')
    a(f'<path d="M{f(x0 + 9)},{f(900)} C{f(x0 + bend + 9)},{1060} {f(x1 - bend + 12)},{1260} {f(x1 + 14)},{1452}" stroke="#5a5c74" stroke-opacity=".22" stroke-width="{f(R.uniform(3,6))}" fill="none" stroke-linecap="round"/>')
# red lining at the front opening + tunic with brass buttons
a('<path d="M430,880 C400,1040 380,1250 360,1462 C420,1470 470,1470 500,1462 C500,1250 505,1050 520,900 Z" fill="url(#lining)" stroke="#040406" stroke-width="3"/>')
a('<path d="M650,880 C680,1040 700,1250 720,1462 C660,1470 610,1470 580,1462 C580,1250 575,1050 560,900 Z" fill="url(#lining)" stroke="#040406" stroke-width="3"/>')
a('<path d="M468,860 C470,1000 482,1200 490,1420 L590,1420 C598,1200 610,1000 612,860 Z" fill="url(#tunic)" stroke="#040406" stroke-width="4"/>')
for i in range(7):
    by = 900 + i * 62
    for sx in (-1, 1): a(f'<circle cx="{540 + sx*26}" cy="{by}" r="9" fill="#c8963c" stroke="#3a2608" stroke-width="3"/><circle cx="{540 + sx*26 - 3}" cy="{by-3}" r="3" fill="#ffe6a8"/>')
    a(f'<path d="M{514},{by} L{566},{by}" stroke="#b08030" stroke-width="3" opacity=".7"/>')
a('<rect x="480" y="1180" width="120" height="30" rx="4" fill="#1a1012" stroke="#040406" stroke-width="3"/><rect x="524" y="1180" width="32" height="30" rx="4" fill="none" stroke="#c8963c" stroke-width="5"/>')
# high stiff collar behind the head (outer black, inner crimson)
a('<path d="M300,880 C280,760 300,600 360,480 C380,560 420,640 470,700 L470,880 Z" fill="#0c0c12" stroke="#040406" stroke-width="4"/>')
a('<path d="M330,860 C320,760 340,640 368,540 C392,610 430,670 468,712 L468,860 Z" fill="url(#lining)"/>')
a('<path d="M780,880 C800,760 780,600 720,480 C700,560 660,640 610,700 L610,880 Z" fill="#0c0c12" stroke="#040406" stroke-width="4"/>')
a('<path d="M750,860 C760,760 740,640 712,540 C688,610 650,670 612,712 L612,860 Z" fill="url(#lining)"/>')
for i in range(5):
    a(f'<path d="M{350 + i*18},{860} C{345 + i*16},{760} {360 + i*14},{640} {372 + i*9},{560}" stroke="#000" stroke-opacity=".35" stroke-width="3" fill="none"/>')
    a(f'<path d="M{730 - i*18},{860} C{735 - i*16},{760} {720 - i*14},{640} {708 - i*9},{560}" stroke="#000" stroke-opacity=".35" stroke-width="3" fill="none"/>')
# neck
a('<path d="M505,770 C508,820 500,860 490,880 L590,880 C580,860 572,820 575,770 Z" fill="#525c6e" stroke="#040406" stroke-width="3"/>')
a('<path d="M520,800 C522,830 518,855 512,872" stroke="#000" stroke-opacity=".35" stroke-width="4" fill="none"/><path d="M560,800 C558,830 562,855 568,872" stroke="#000" stroke-opacity=".35" stroke-width="4" fill="none"/>')
for tier in range(3):
    y0 = 800 + tier * 34; w = 46 + tier * 16
    for sd in (-1, 1):
        d = f'M540,{y0} C{540 + sd*w*0.5},{y0 - 4} {540 + sd*w},{y0 + 10} {540 + sd*(w + 6)},{y0 + 30}'
        for k in range(4): d += f' Q{f(540 + sd*(w + 6 - (k + 0.5)*(w + 6)/4))},{f(y0 + 46)} {f(540 + sd*(w + 6 - (k + 1)*(w + 6)/4))},{f(y0 + 34)}'
        a(f'<path d="{d} Z" fill="#ece7da" stroke="#040406" stroke-width="3"/>')
        for k in range(3): a(f'<path d="M{540 + sd*(8 + k*14)},{y0 + 6} C{540 + sd*(12 + k*16)},{y0 + 18} {540 + sd*(10 + k*17)},{y0 + 28} {540 + sd*(6 + k*18)},{y0 + 36}" stroke="#a49c86" stroke-width="2" fill="none"/>')
# hair mass behind the head
for i in range(70):
    ang = -math.pi / 2 + R.uniform(-1.25, 1.25); x0 = 540 + math.cos(ang) * 60; y0 = 560 + math.sin(ang) * 50
    a(hairStrand(x0, y0, ang + R.uniform(-0.15, 0.15), R.uniform(110, 230), R.uniform(7, 14), '#0b0b10', R.uniform(-1, 1)))
for i in range(26):
    ang = -math.pi / 2 + R.uniform(-1.1, 1.1); x0 = 540 + math.cos(ang) * 60; y0 = 560 + math.sin(ang) * 50
    a(hairStrand(x0, y0, ang, R.uniform(80, 180), R.uniform(2, 4), '#3b3e52', R.uniform(-1, 1)))
# ears (long and pointed)
a('<path d="M458,612 C420,600 372,560 334,486 C330,478 338,474 346,480 C392,520 432,548 462,566 Z" fill="url(#ear)" stroke="#040406" stroke-width="4"/>')
a('<path d="M446,594 C420,580 392,556 360,512" stroke="#2a3040" stroke-width="5" fill="none" stroke-linecap="round"/>')
a('<path d="M622,612 C660,600 708,560 746,486 C750,478 742,474 734,480 C688,520 648,548 618,566 Z" fill="url(#ear)" stroke="#040406" stroke-width="4"/>')
a('<path d="M634,594 C660,580 688,556 720,512" stroke="#2a3040" stroke-width="5" fill="none" stroke-linecap="round"/>')
# face
face = 'M540,826 C504,824 470,776 455,724 C440,672 440,612 452,572 C465,522 500,494 540,492 C580,494 615,522 628,572 C640,612 640,672 625,724 C610,776 576,824 540,826 Z'
a(f'<path d="{face}" fill="url(#skin)" stroke="#040406" stroke-width="5"/>')
a('<clipPath id="faceClip"><path d="' + face + '"/></clipPath><g clip-path="url(#faceClip)">')
a('<path d="M440,690 C470,700 488,740 498,790 L440,830 Z" fill="#1a1f2a" opacity=".45" filter="url(#blur8)"/><path d="M640,690 C610,700 592,740 582,790 L640,830 Z" fill="#1a1f2a" opacity=".45" filter="url(#blur8)"/>')   # hollow cheeks
a('<path d="M452,690 C478,676 500,690 510,712" stroke="#2a3140" stroke-width="5" fill="none" opacity=".7"/><path d="M628,690 C602,676 580,690 570,712" stroke="#2a3140" stroke-width="5" fill="none" opacity=".7"/>')   # cheekbones
for i in range(4): a(f'<path d="M{492 + i*3},{548 + i*15} Q540,{540 + i*15} {588 - i*3},{548 + i*15}" stroke="#4a5466" stroke-width="2.5" fill="none" opacity=".55"/>')   # forehead wrinkles
a('<path d="M540,830 L540,780" stroke="#3a4252" stroke-width="3" opacity=".6"/>')
a('<path d="M600,520 C650,600 650,720 600,820 L660,840 L660,500 Z" fill="#0e1220" opacity=".55" filter="url(#blur8)"/>')   # core shadow (key light top-left)
a('<ellipse cx="510" cy="560" rx="40" ry="22" fill="#ffffff" opacity=".16" filter="url(#blur8)"/><path d="M536,650 C538,670 542,690 546,704" stroke="#eef2f6" stroke-opacity=".45" stroke-width="4" fill="none"/><ellipse cx="530" cy="806" rx="16" ry="7" fill="#ffffff" opacity=".18"/>')
a('<rect x="440" y="490" width="200" height="340" filter="url(#grain)" opacity=".9"/>')
a('</g>')
# brow + eye sockets
a('<path d="M462,620 C482,600 516,604 532,626 C514,642 482,648 466,640 Z" fill="#141822"/>')
a('<path d="M618,620 C598,600 564,604 548,626 C566,642 598,648 614,640 Z" fill="#141822"/>')
a('<g filter="url(#eyeGlow)"><path d="M472,632 C486,618 512,618 524,632 C510,644 486,646 472,632 Z" fill="url(#eye)"/><path d="M608,632 C594,618 568,618 556,632 C570,644 594,646 608,632 Z" fill="url(#eye)"/></g>')
a('<ellipse cx="498" cy="632" rx="3.2" ry="10" fill="#1a0000"/><ellipse cx="582" cy="632" rx="3.2" ry="10" fill="#1a0000"/>')
a('<path d="M454,604 C480,588 512,594 534,618" stroke="#040406" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M626,604 C600,588 568,594 546,618" stroke="#040406" stroke-width="9" fill="none" stroke-linecap="round"/>')   # angry brows
a('<path d="M466,650 C474,662 486,666 500,664" stroke="#2a3140" stroke-width="3" fill="none"/><path d="M614,650 C606,662 594,666 580,664" stroke="#2a3140" stroke-width="3" fill="none"/>')
# long thin nose
a('<path d="M540,636 C544,660 552,690 556,712 C550,720 540,722 530,716" stroke="#2a3140" stroke-width="4" fill="none" stroke-linecap="round"/>')
a('<path d="M528,716 C532,710 538,712 540,716" stroke="#0a0c12" stroke-width="5" fill="none"/><path d="M552,716 C548,710 542,712 540,716" stroke="#0a0c12" stroke-width="5" fill="none"/>')
# the grin: wide, sharp, ear to ear
mouth = 'M468,734 C500,756 580,756 612,734 C604,768 576,792 540,794 C504,792 476,768 468,734 Z'
a(f'<path d="{mouth}" fill="#2a0408" stroke="#040406" stroke-width="4"/>')
a('<path d="M490,770 C515,784 565,784 590,770 C575,786 505,786 490,770 Z" fill="#5a0a12"/>')
for i in range(13):   # upper teeth
    u = i / 12; x = 474 + u * 132; yb = 734 + 18 * math.sin(math.pi * u) ** 0.8; L = 14 + 10 * math.sin(math.pi * u)
    a(f'<path d="M{f(x-5)},{f(yb-2)} L{f(x+5)},{f(yb-2)} L{f(x+0.5)},{f(yb+L)} Z" fill="#efe9d6" stroke="#1a1410" stroke-width="1.5"/>')
for i in range(11):   # lower teeth
    u = (i + 0.5) / 11; x = 482 + u * 116; yb = 784 - 26 * math.sin(math.pi * u) ** 1.2 + 10; L = 10 + 8 * math.sin(math.pi * u)
    a(f'<path d="M{f(x-4.5)},{f(yb+2)} L{f(x+4.5)},{f(yb+2)} L{f(x)},{f(yb-L)} Z" fill="#ddd6c0" stroke="#1a1410" stroke-width="1.5"/>')
a('<path d="M462,728 C470,736 470,742 466,748" stroke="#2a3140" stroke-width="3" fill="none"/><path d="M618,728 C610,736 610,742 614,748" stroke="#2a3140" stroke-width="3" fill="none"/>')
# wisps of blue flame from the grin
for i in range(5):
    x = 500 + i * 20; a(f'<path d="M{x},{790} C{x - 14},{830} {x + 18},{850} {x + 4 + R.uniform(-8,8):.0f},{900 + R.uniform(0,40):.0f}" stroke="#6fd0ff" stroke-opacity=".35" stroke-width="{f(R.uniform(4,9))}" fill="none" stroke-linecap="round" filter="url(#blur8)"/>')
# hairline: dark cap with a sharp widow's peak, strands swept back
a('<path d="M452,580 C452,520 492,488 540,486 C588,488 628,520 628,580 C614,556 594,540 572,536 C560,548 548,566 540,590 C532,566 520,548 508,536 C486,540 466,556 452,580 Z" fill="#0d0d13" stroke="#040406" stroke-width="3"/>')
for i in range(16):
    u = i / 15; x0 = 470 + u * 140
    a(f'<path d="M{f(x0)},{f(548 - 40*math.sin(math.pi*u))} C{f(x0 + (u-0.5)*40)},{f(500 - 30*math.sin(math.pi*u))} {f(540 + (u-0.5)*260)},{f(470 - 20*math.sin(math.pi*u))} {f(540 + (u-0.5)*330)},{f(430 + R.uniform(-20,20))}" stroke="{"#2e3142" if i % 3 else "#4a4e66"}" stroke-width="{f(R.uniform(2,4))}" fill="none" stroke-linecap="round"/>')
# rim light from the lamp on the crown
a('<path d="M470,540 C495,505 585,505 610,540" stroke="#fff3d0" stroke-opacity=".35" stroke-width="5" fill="none" filter="url(#blur8)"/>')
# sleeves rising to the bars
for sd, hx in ((-1, 392), (1, 688)):
    sx = 540 + sd * 220
    a(f'<path d="M{sx},{900} C{sx + sd*40},{1020} {hx + sd*70},{1020} {hx + sd*30},{884} L{hx - sd*14},{874} C{hx - sd*10},{960} {sx - sd*50},{980} {sx - sd*70},{930} Z" fill="#101018" stroke="#040406" stroke-width="4"/>')
    for k in range(4): a(f'<path d="M{sx - sd*40 + sd*k*14},{930 + k*8} C{sx + sd*10},{990} {hx + sd*50},{990} {hx + sd*20},{900 + k*6}" stroke="#000" stroke-opacity=".4" stroke-width="3" fill="none"/>')
a('</g>')

# ------------------------------------------------------------------ the bars (in front of the monster)
def palm(cx, cy, sd):   # behind the bar (drawn in monster space)
    a(f'<g transform="translate(540,860) scale({SCL}) translate(-540,-860)">')
    a(f'<path d="M{cx - sd*58},{cy - 34} C{cx - sd*24},{cy - 52} {cx + sd*12},{cy - 40} {cx + sd*16},{cy - 12} C{cx + sd*14},{cy + 30} {cx - sd*20},{cy + 50} {cx - sd*62},{cy + 40} Z" fill="url(#hand)" stroke="#040406" stroke-width="4"/>')
    for k in range(3): a(f'<path d="M{cx - sd*(50 - k*4)},{cy - 20 + k*18} C{cx - sd*30},{cy - 24 + k*18} {cx - sd*14},{cy - 18 + k*18} {cx - sd*2},{cy - 14 + k*18}" stroke="#3a4252" stroke-width="3" fill="none" opacity=".7"/>')
    a('</g>')
def fingers(cx, cy, sd):   # wrapped round the front of the bar: two joints, long hooked claws
    a(f'<g transform="translate(540,860) scale({SCL}) translate(-540,-860)">')
    for k in range(4):
        y = cy - 34 + k * 22; L = 50 - abs(k - 1.4) * 6
        kx, ky = cx + sd * (L * 0.55), y - 10          # knuckle
        ex, ey = cx + sd * L, y + 14                     # fingertip
        d = f'M{cx - sd*16},{y} C{cx},{y - 12} {kx - sd*8},{ky} {kx},{ky} C{kx + sd*10},{ky} {ex + sd*2},{ey - 10} {ex},{ey}'
        a(f'<path d="{d}" stroke="#040406" stroke-width="22" fill="none" stroke-linecap="round"/><path d="{d}" stroke="url(#hand)" stroke-width="15" fill="none" stroke-linecap="round"/>')
        a(f'<circle cx="{f(kx)}" cy="{f(ky - 1)}" r="5" fill="#dfe4ea" opacity=".55"/>')
        a(f'<path d="M{f(kx - sd*16)},{f(ky + 2)} l{f(sd*6)},-4" stroke="#2a3040" stroke-width="2" opacity=".7"/>')
        a(f'<path d="M{f(ex - sd*6)},{f(ey - 4)} C{f(ex + sd*16)},{f(ey - 2)} {f(ex + sd*18)},{f(ey + 26)} {f(ex + sd*4)},{f(ey + 40)} C{f(ex + sd*8)},{f(ey + 24)} {f(ex - sd*2)},{f(ey + 12)} {f(ex - sd*10)},{f(ey + 8)} Z" fill="#0c0c10" stroke="#040406" stroke-width="2"/>')
        a(f'<path d="M{f(ex + sd*4)},{f(ey)} C{f(ex + sd*12)},{f(ey + 4)} {f(ex + sd*13)},{f(ey + 16)} {f(ex + sd*8)},{f(ey + 24)}" stroke="#ffffff" stroke-opacity=".3" stroke-width="2" fill="none"/>')
    a('</g>')
palm(392, 872, -1); palm(688, 872, 1)
a('<rect x="0" y="0" width="1080" height="240" fill="#08090d"/>')
for px, w in ((-20, 38), (220, 26), (720, 30)):   # pipes in the ceiling
    a(f'<rect x="{px}" y="{40 + w}" width="1200" height="{w}" fill="#1c1f27" stroke="#040406" stroke-width="3"/><rect x="{px}" y="{40 + w + 4}" width="1200" height="5" fill="#ffffff" opacity=".07"/>')
a('<circle cx="90" cy="150" r="190" fill="url(#alarm)"/><path d="M62,150 a28,28 0 0 1 56,0 Z" fill="#ff3b30" stroke="#040406" stroke-width="4"/><rect x="56" y="150" width="68" height="14" rx="3" fill="#2a2e38" stroke="#040406" stroke-width="3"/>')
a('<circle cx="990" cy="150" r="190" fill="url(#alarm)" opacity=".7"/><path d="M962,150 a28,28 0 0 1 56,0 Z" fill="#ff3b30" stroke="#040406" stroke-width="4"/><rect x="956" y="150" width="68" height="14" rx="3" fill="#2a2e38" stroke="#040406" stroke-width="3"/>')
# frame beams
a('<rect x="-10" y="226" width="1100" height="70" fill="url(#beam)" stroke="#040406" stroke-width="5"/>')
a('<rect x="-10" y="1440" width="1100" height="64" fill="url(#beam)" stroke="#040406" stroke-width="5"/>')
for x in range(30, 1080, 90): a(f'<circle cx="{x}" cy="246" r="7" fill="#5a6070" stroke="#040406" stroke-width="3"/><circle cx="{x}" cy="1460" r="7" fill="#5a6070" stroke="#040406" stroke-width="3"/>')
def straightBar(x):
    a(f'<rect x="{x-22}" y="290" width="44" height="1155" fill="url(#bar)" stroke="#040406" stroke-width="4"/>')
    for _ in range(4):   # rust
        a(f'<ellipse cx="{f(x + R.uniform(-10,10))}" cy="{f(R.uniform(340,1400))}" rx="{f(R.uniform(4,10))}" ry="{f(R.uniform(10,40))}" fill="#7a3a18" opacity="{f(R.uniform(.25,.5))}"/>')
    for yy in (300, 1432): a(f'<rect x="{x-28}" y="{yy-10}" width="56" height="20" rx="4" fill="#2a2e38" stroke="#040406" stroke-width="3"/>')
def bentBar(x, sd, bx, by):
    d = f'M{x},292 C{x},{by - 330} {bx},{by - 190} {bx},{by} C{bx},{by + 190} {x},{by + 330} {x},1442'
    a(f'<path d="{d}" stroke="#040406" stroke-width="52" fill="none"/><path d="{d}" stroke="#1e2129" stroke-width="44" fill="none"/>')
    a(f'<path d="{d}" transform="translate({-8},0)" stroke="#9aa3b5" stroke-width="9" fill="none" opacity=".8"/><path d="{d}" transform="translate(12,0)" stroke="#000" stroke-width="10" fill="none" opacity=".5"/>')
    a(f'<path d="M{bx - 22 * sd},{by - 40} l{-14 * sd},6 M{bx - 22 * sd},{by + 30} l{-12 * sd},-4" stroke="#ff7a2a" stroke-width="3" opacity=".7"/>')   # stressed metal glints
    for yy in (300, 1432): a(f'<rect x="{x-28}" y="{yy-10}" width="56" height="20" rx="4" fill="#2a2e38" stroke="#040406" stroke-width="3"/>')
for x in (60, 190, 320, 760, 890, 1020): straightBar(x)
bentBar(450, -1, TX(392), TY(872)); bentBar(630, 1, TX(688), TY(872))
fingers(392, 872, 1); fingers(688, 872, -1)
# bar shadows on the corridor floor + the corridor floor itself
a('<rect x="0" y="1504" width="1080" height="416" fill="url(#floorOut)"/>')
for x in (60, 190, 320, 450, 630, 760, 890, 1020):
    a(f'<path d="M{x-14},1504 L{x+14},1504 L{x + (x-540)*1.1 + 40},1920 L{x + (x-540)*1.1 - 40},1920 Z" fill="#000" opacity=".45" filter="url(#blur8)"/>')
a('<ellipse cx="540" cy="1560" rx="380" ry="50" fill="url(#pool)" opacity=".8"/>')
a('<ellipse cx="760" cy="1640" rx="170" ry="26" fill="#1a2030" opacity=".8"/><ellipse cx="740" cy="1640" rx="40" ry="6" fill="#ff3020" opacity=".4" filter="url(#blur8)"/><ellipse cx="770" cy="1642" rx="34" ry="5" fill="#ff3020" opacity=".35" filter="url(#blur8)"/>')   # puddle with red eye reflections
for i in range(10): a(f'<ellipse cx="{f(R.uniform(0,1080))}" cy="{f(R.uniform(1500,1560))}" rx="{f(R.uniform(80,220))}" ry="{f(R.uniform(10,22))}" fill="#9aa8c8" opacity=".07" filter="url(#blur8)"/>')   # floor fog

# ------------------------------------------------------------------ labels, stamp, HUD
a('<g font-family="Anton">')
a('<rect x="430" y="238" width="220" height="46" rx="6" fill="#c9b47a" stroke="#040406" stroke-width="4"/><text x="540" y="274" text-anchor="middle" font-size="34" fill="#1a1408" letter-spacing="4">CELL 13</text>')
a('<g transform="translate(560,1225) rotate(-11)" filter="url(#stampDistress)"><rect x="-300" y="-92" width="600" height="184" rx="18" fill="none" stroke="#ff2a2a" stroke-width="14"/><rect x="-278" y="-70" width="556" height="140" rx="10" fill="none" stroke="#ff2a2a" stroke-width="5"/><text x="0" y="48" text-anchor="middle" font-size="138" fill="#ff2a2a" letter-spacing="10">ESCAPED</text></g>')
a('<rect x="0" y="1640" width="1080" height="280" fill="#000" opacity=".35"/>')
a('<text x="540" y="1752" text-anchor="middle" font-size="112" fill="#fff" stroke="#000" stroke-width="14" paint-order="stroke" letter-spacing="2">SPRING-HEELED JACK</text>')
a('<text x="540" y="1812" text-anchor="middle" font-size="38" fill="#ff3b30" stroke="#000" stroke-width="8" paint-order="stroke" letter-spacing="6">THE LEAPING TERROR · LONDON 1837</text>')
a('<text x="300" y="1876" text-anchor="end" font-size="30" fill="#c9cfdb" letter-spacing="4">THREAT</text>')
for i in range(5): a(f'<rect x="{320 + i*92}" y="1850" width="82" height="30" rx="5" fill="{"#ff2a2a" if i < 5 else "#333"}" stroke="#040406" stroke-width="3"/>')
a('</g>')
# grade: vignette + grain
a('<rect width="1080" height="1920" fill="url(#vig)"/>')
a('<rect width="1080" height="1920" filter="url(#grain)"/>')

svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + ''.join(O) + '</svg>'
open('preview.svg', 'w').write(svg)
open('preview.html', 'w').write('<!DOCTYPE html><html><body style="margin:0;background:#000">' + svg + '</body></html>')
print(len(svg))
