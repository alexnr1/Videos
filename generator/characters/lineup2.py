#!/usr/bin/env python3
"""WARD 9 — 0.0s lineup card (v2: CursedCells / SpinTillDawn / sana-style cells).
Pure code: hand-built SVG, rendered by local Chromium. No image APIs.
Usage: python3 lineup2.py out.svg
"""
import math, random, sys

W, H = 1080, 1920
OUT = "#0b0a10"
rng = random.Random(9)

def pts(p): return " ".join(f"{x:.1f},{y:.1f}" for x, y in p)
def P(d, fill, sw=4, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{OUT}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def F(d, fill, extra=""):  # fill only (shade/highlight layers)
    return f'<path d="{d}" fill="{fill}" {extra}/>'
def L(d, col, w, extra=""):
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def limb(d, w, col, shade=None, hi=None):
    s = L(d, OUT, w + 8) + L(d, col, w)
    if shade: s += L(d, shade, w * .45, f'transform="translate({w*.25:.1f},0)"')
    if hi: s += L(d, hi, 2.2, f'transform="translate({-w*.28:.1f},0)" opacity=".7"')
    return s
def tlimb(pl, col, shade=None, sw=4):
    """Tapered limb: pl = [(x, y, width), ...] -> outlined polygon with a shade strip."""
    L_, R_ = [], []
    for i, (x, y, w) in enumerate(pl):
        a = pl[max(i-1, 0)]; b = pl[min(i+1, len(pl)-1)]
        dx, dy = b[0]-a[0], b[1]-a[1]; n = math.hypot(dx, dy) or 1
        nx, ny = -dy/n, dx/n
        L_.append((x+nx*w/2, y+ny*w/2)); R_.append((x-nx*w/2, y-ny*w/2))
    poly_ = L_ + R_[::-1]
    out = f'<polygon points="{pts(poly_)}" fill="{col}" stroke="{OUT}" stroke-width="{sw}" stroke-linejoin="round"/>'
    if shade:
        sh = [((l[0]+r[0])/2, (l[1]+r[1])/2) for l, r in zip(L_, R_)]
        out += f'<polygon points="{pts(sh + (L_ if L_[0][0] > R_[0][0] else R_)[::-1])}" fill="{shade}"/>'
    return out
def rot(p, deg, cx, cy):
    a = math.radians(deg)
    return [(cx + (x-cx)*math.cos(a) - (y-cy)*math.sin(a), cy + (x-cx)*math.sin(a) + (y-cy)*math.cos(a)) for x, y in p]

DEFS = """
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0a0d16"/><stop offset=".3" stop-color="#121a2a"/><stop offset="1" stop-color="#0a0d14"/>
  </linearGradient>
  <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#1d2638"/><stop offset=".6" stop-color="#162030"/><stop offset="1" stop-color="#0e141f"/>
  </linearGradient>
  <linearGradient id="pillar" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#11161f"/><stop offset=".35" stop-color="#3a4458"/><stop offset=".6" stop-color="#262e3e"/><stop offset="1" stop-color="#0d1118"/>
  </linearGradient>
  <linearGradient id="floor" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#1c2232"/><stop offset=".4" stop-color="#10141d"/><stop offset="1" stop-color="#05070a"/>
  </linearGradient>
  <linearGradient id="cone" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fff1cf" stop-opacity=".55"/><stop offset=".55" stop-color="#ffe7b0" stop-opacity=".16"/>
    <stop offset="1" stop-color="#ffe7b0" stop-opacity=".05"/>
  </linearGradient>
  <radialGradient id="pool" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="#fff0c8" stop-opacity=".35"/><stop offset="1" stop-color="#fff0c8" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="alarm" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="#ff2b22" stop-opacity=".75"/><stop offset=".35" stop-color="#d0101a" stop-opacity=".3"/>
    <stop offset="1" stop-color="#600010" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="amber" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="#ffd27a" stop-opacity=".9"/><stop offset=".15" stop-color="#ffa53a" stop-opacity=".5"/>
    <stop offset=".5" stop-color="#b8560d" stop-opacity=".14"/><stop offset="1" stop-color="#5a1a05" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="vig" cx=".5" cy=".48" r=".72">
    <stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset=".86" stop-color="#000" stop-opacity=".55"/>
    <stop offset="1" stop-color="#000" stop-opacity=".9"/>
  </radialGradient>
  <linearGradient id="floorFade" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0b0e15" stop-opacity="0"/><stop offset=".55" stop-color="#07090d" stop-opacity=".9"/><stop offset="1" stop-color="#05060a"/>
  </linearGradient>
  <pattern id="haz" width="44" height="44" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
    <rect width="44" height="44" fill="#e0a800"/><rect width="22" height="44" fill="#111"/>
  </pattern>
  <filter id="b3" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>
  <filter id="b10" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>
  <filter id="b24" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="24"/></filter>
  <filter id="glow" x="-300%" y="-300%" width="700%" height="700%">
    <feGaussianBlur stdDeviation="5" result="b"/><feGaussianBlur in="SourceGraphic" stdDeviation="14" result="c"/>
    <feMerge><feMergeNode in="c"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="fog" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency=".005 .016" numOctaves="4" seed="11"/>
    <feColorMatrix values="0 0 0 0 .45  0 0 0 0 .5  0 0 0 0 .62  0 0 0 1.5 -.72"/>
  </filter>
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="3" stitchTiles="stitch"/>
    <feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .5 -.16"/>
  </filter>
  <filter id="grunge" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency=".02 .06" numOctaves="3" seed="5"/>
    <feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1.4 -.55"/>
  </filter>
</defs>
"""

CELLS = [(22, 350, 186), (376, 704, 540), (730, 1058, 894)]   # x0, x1, centre
TOP, FLOOR = 520, 1500

# ------------------------------------------------------------ environment
def environment():
    s = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>']
    # ceiling pipes
    for y, w, c in [(120, 26, "#1c2333"), (168, 14, "#232b3d"), (236, 34, "#161c29")]:
        s.append(f'<rect x="0" y="{y}" width="{W}" height="{w}" fill="{c}" stroke="{OUT}" stroke-width="3"/>')
        for x in range(60, W, 240):
            s.append(f'<rect x="{x}" y="{y-5}" width="18" height="{w+10}" fill="#2c3549" stroke="{OUT}" stroke-width="2"/>')
    for x0, x1, cx in CELLS:
        s.append(f'<rect x="{x0}" y="{TOP}" width="{x1-x0}" height="{FLOOR-TOP}" fill="url(#wall)"/>')
        # concrete panels + grime
        for yy in range(TOP + 120, FLOOR, 140):
            s.append(f'<line x1="{x0}" y1="{yy}" x2="{x1}" y2="{yy}" stroke="#0e131c" stroke-width="3" opacity=".8"/>')
        s.append(f'<line x1="{cx}" y1="{TOP}" x2="{cx}" y2="{FLOOR}" stroke="#0e131c" stroke-width="3" opacity=".6"/>')
        # tally scratches on the wall
        tx = x0 + 26
        for k in range(9):
            if k % 5 == 4:
                s.append(L(f"M{tx-4},{700+k*0} L{tx-4-34},{742}", "#55607a", 2.2, 'opacity=".6"'))
            else:
                s.append(L(f"M{tx-k*8},{690} L{tx-k*8+2},{744}", "#55607a", 2.2, 'opacity=".6"'))
    s.append(f'<rect x="0" y="{TOP}" width="{W}" height="{FLOOR-TOP}" filter="url(#grunge)" opacity=".7"/>')
    # lamps + cones
    for x0, x1, cx in CELLS:
        s.append(f'<polygon points="{pts([(cx-26, 590), (cx+26, 590), (cx+170, FLOOR+10), (cx-170, FLOOR+10)])}" '
                 'fill="url(#cone)" filter="url(#b24)" style="mix-blend-mode:screen"/>')
        s.append(f'<ellipse cx="{cx}" cy="{FLOOR+4}" rx="190" ry="34" fill="url(#pool)"/>')
    return "\n".join(s)

def bars(cx, x0, x1):
    s = []
    xs = [x0 + 22 + k * 36 for k in range(int((x1 - x0 - 30) / 36) + 1)]
    for x in xs:
        dx = x - cx
        bend = 0
        if abs(dx) < 110:
            bend = (1 if dx >= 0 else -1) * (120 - abs(dx)) * 0.85
        d = (f"M{x},{TOP+70} L{x},{760} C{x},{900} {x+bend},{940} {x+bend},{1040} "
             f"C{x+bend},{1140} {x},{1200} {x},{1320} L{x},{FLOOR}")
        s.append(L(d, OUT, 15) + L(d, "#465066", 9) + L(d, "#7d88a0", 2.4, 'transform="translate(-2,0)" opacity=".8"'))
    # cross rails
    for y in (TOP + 90, FLOOR - 40):
        s.append(f'<rect x="{x0+8}" y="{y-8}" width="{x1-x0-16}" height="16" fill="#3a4357" stroke="{OUT}" stroke-width="3"/>')
    return "\n".join(s)

def frame():
    s = []
    # pillars
    for x in (0, 350, 704, 1058):
        w = 26 if x in (350, 704) else 22
        s.append(f'<rect x="{x}" y="{TOP-10}" width="{w}" height="{FLOOR-TOP+10}" fill="url(#pillar)" stroke="{OUT}" stroke-width="3"/>')
    # header beam with alarm strip + plates
    s.append(f'<rect x="0" y="{TOP-58}" width="{W}" height="60" fill="#222a3a" stroke="{OUT}" stroke-width="4"/>')
    s.append(f'<rect x="0" y="{TOP-6}" width="{W}" height="16" fill="url(#haz)" stroke="{OUT}" stroke-width="3"/>')
    for x0, x1, cx in CELLS:
        # lamp housing
        s.append(P(f"M{cx-40},{TOP+12} L{cx+40},{TOP+12} L{cx+30},{TOP+52} L{cx-30},{TOP+52} Z", "#2c3446", 3))
        s.append(f'<rect x="{cx-26}" y="{TOP+50}" width="52" height="12" rx="4" fill="#fff4d6" filter="url(#glow)"/>')
    # red alarm beacons on the header
    for x in (363, 717):
        s.append(f'<circle cx="{x}" cy="{TOP-28}" r="150" fill="url(#alarm)" style="mix-blend-mode:screen"/>')
        s.append(P(f"M{x-14},{TOP-12} L{x-12},{TOP-40} Q{x},{TOP-52} {x+12},{TOP-40} L{x+14},{TOP-12} Z", "#ff3b2f", 3, 'filter="url(#glow)"'))
    # floor
    s.append(f'<rect x="0" y="{FLOOR}" width="{W}" height="{H-FLOOR}" fill="url(#floor)"/>')
    s.append(f'<rect x="0" y="{FLOOR}" width="{W}" height="26" fill="url(#haz)" stroke="{OUT}" stroke-width="3"/>')
    for k in range(1, 9):
        y = FLOOR + 26 + k * k * 6
        s.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#1f2636" stroke-width="2" opacity=".6"/>')
    return "\n".join(s)

def plate(cx, name, tag):
    return (f'<rect x="{cx-130}" y="{TOP-56}" width="260" height="50" rx="4" fill="#0d1019" stroke="#5a1018" stroke-width="3"/>'
            f'<text x="{cx}" y="{TOP-25}" text-anchor="middle" style="font-family:Anton;font-size:29px;letter-spacing:3px" fill="#ff3434">{name}</text>'
            f'<text x="{cx}" y="{TOP-6}" text-anchor="middle" style="font-family:Anton;font-size:14px;letter-spacing:5px" fill="#c9d0de">{tag}</text>')

# ------------------------------------------------------------ THE HOLLOW (hunter)
def hollow():
    SK, SH, HI = "#a59f91", "#6d675d", "#cdc7b8"
    s = [f'<ellipse cx="540" cy="{FLOOR+6}" rx="120" ry="14" fill="#000" opacity=".6"/>']
    # legs
    for sx in (-1, 1):
        s.append(tlimb([(540+sx*26, 1180, 26), (540+sx*36, 1300, 22), (540+sx*33, 1310, 16), (540+sx*30, 1466, 13)], SK, SH))
        s.append(P(f"M{540+sx*30},1296 L{540+sx*48},1290 L{540+sx*38},1314 Z", SK, 3))
        s.append(P(f"M{540+sx*22},1458 L{540+sx*40},1458 L{540+sx*50},1480 L{540+sx*82},1500 L{540+sx*20},1502 Z", SK, 3.5))
        for t in range(3):
            s.append(L(f"M{540+sx*(58+t*9)},{1494} l{sx*10},6", "#1b1418", 3))
    # trousers, tattered
    s.append(P("M484,1040 L596,1040 L612,1120 L600,1262 L586,1240 L576,1270 L564,1244 L556,1140 L524,1140 "
               "L516,1244 L504,1270 L494,1240 L480,1262 L468,1120 Z", "#2c2e3a", 4))
    s.append(F("M556,1060 L596,1060 L610,1124 L600,1250 L586,1236 L576,1262 L564,1240 L556,1140 Z", "#1d1f29"))
    s.append(L("M484,1052 L596,1052", "#6d5236", 7) + L("M484,1052 L596,1052", OUT, 1.5, 'transform="translate(0,4)"'))
    # torso
    torso = ("M452,846 C488,834 520,838 540,842 C560,838 592,834 628,846 C644,852 650,868 642,886 L616,902 "
             "C610,962 600,1006 590,1046 L490,1046 C480,1006 470,962 464,902 L438,886 C430,868 436,852 452,846 Z")
    s.append(P(torso, SK, 4.5))
    s.append(F("M566,850 C600,842 636,850 640,880 L614,900 C608,960 598,1004 590,1044 L560,1044 C574,980 580,920 566,850 Z", SH))
    for i in range(5):
        y = 900 + i * 24; w = 58 - i * 5
        s.append(L(f"M{540-w},{y+12} Q{540-w*.5},{y-6} 534,{y+3}", "#4a4f5c", 4))
        s.append(L(f"M{540+w},{y+12} Q{540+w*.5},{y-6} 546,{y+3}", "#3e424e", 4))
    s.append(L("M540,860 L540,1010", "#4a4f5c", 3))
    s.append(L("M452,846 C480,842 510,846 532,850", HI, 3, 'opacity=".7"'))
    # arms: left hangs, right reaches out
    s.append(tlimb([(452, 860, 30), (436, 980, 20), (424, 1080, 16), (428, 1180, 14), (430, 1290, 11)], SK, SH))
    s.append(P("M418,1070 L404,1090 L428,1096 Z", SK, 3))
    s.append(tlimb([(626, 860, 30), (654, 970, 20), (676, 1060, 16), (700, 1150, 14), (724, 1236, 11)], SK, SH))
    s.append(P("M680,1052 L700,1066 L676,1078 Z", SK, 3))
    s.append(L("M444,900 Q440,960 436,990 M634,900 Q646,950 652,980", SH, 3))
    for hx, hy, ang in [(430, 1292, 0), (726, 1240, -18)]:
        s.append(P(f"M{hx-14},{hy-8} L{hx+14},{hy-8} L{hx+16},{hy+26} L{hx-16},{hy+26} Z", SK, 3.5))
        for k, (dx, ln, bend) in enumerate([(-12, 108, -10), (-4, 128, -4), (5, 124, 5), (13, 100, 12)]):
            x0, y0 = hx + dx, hy + 22
            x1, y1 = rot([(x0 + bend * 1.6, y0 + ln)], ang, x0, y0)[0]
            mx, my = rot([(x0 + bend, y0 + ln * .5)], ang, x0, y0)[0]
            d = f"M{x0},{y0} Q{mx:.1f},{my:.1f} {x1:.1f},{y1:.1f}"
            s.append(L(d, OUT, 10) + L(d, SK, 5.5))
            s.append(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="3.6" fill="#1b1418"/>')
    # neck + head (tilted)
    s.append(P("M526,786 L554,786 L562,846 L518,846 Z", SK, 3.5))
    s.append(L("M532,800 L528,840 M548,800 L552,840", SH, 3))
    s.append('<g transform="rotate(-9 540 800)">')
    head = ("M540,604 C584,604 606,636 608,688 C610,730 596,762 576,782 C564,794 552,802 540,802 "
            "C528,802 516,794 504,782 C484,762 470,730 472,688 C474,636 496,604 540,604 Z")
    s.append(P(head, SK, 5))
    s.append(F("M562,608 C598,622 610,666 606,712 C602,748 588,774 562,796 C580,762 588,724 584,684 C580,652 572,628 562,608 Z", SH))
    s.append(F("M520,612 C500,620 486,644 484,672 C496,640 512,624 530,618 Z", HI, 'opacity=".7"'))
    s.append(F("M490,684 C504,680 530,690 536,704 C538,722 528,738 510,736 C494,732 486,706 490,684 Z", "#050304"))
    s.append(F("M590,684 C576,680 550,690 544,704 C542,722 552,738 570,736 C586,732 594,706 590,684 Z", "#050304"))
    s.append(L("M494,740 C506,748 522,746 532,738 M586,740 C574,748 558,746 548,738", SH, 3))
    s.append(L("M488,678 C504,670 528,680 538,694 M592,678 C576,670 552,680 542,694", OUT, 4))
    s.append(L("M534,736 L538,750 M546,736 L542,750", OUT, 3))
    s.append(L("M498,736 L512,760 M582,736 L568,760", SH, 3))
    s.append(L("M510,770 Q540,782 570,770", OUT, 4))
    for k in range(7):
        x = 514 + k * 8.5
        s.append(L(f"M{x},{768+abs(k-3)*-1.2+4} l2,14", "#d8cdbf", 2))
    s.append('</g>')
    for ex, ey in rot([(514, 714), (566, 714)], -9, 540, 800):
        s.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="16" fill="#ff1a12" opacity=".55" filter="url(#b10)"/>')
        s.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="3.6" fill="#fff0e6" filter="url(#glow)"/>')
    # rags hanging from the belt
    for x0, ln in [(492, 150), (512, 120), (566, 160), (590, 130)]:
        s.append(P(f"M{x0-8},1050 L{x0+10},1050 L{x0+6},{1050+ln} L{x0},{1050+ln-14} L{x0-6},{1050+ln+6} Z", "#3a3530", 3))
    # red rim from the alarm (right side)
    return "\n".join(s)

# ------------------------------------------------------------ THE WARDEN (protector)
def warden():
    CL, CS, CH = "#3e4759", "#283041", "#5d6a82"
    s = [f'<ellipse cx="190" cy="{FLOOR+6}" rx="160" ry="16" fill="#000" opacity=".6"/>']
    # crook staff
    s.append(limb("M66,1498 L74,900", 13, "#5c3e26", "#3e2817", "#8a6440"))
    crook = "M74,904 C68,820 104,768 146,784 C178,798 172,846 140,852"
    s.append(L(crook, OUT, 21) + L(crook, "#5c3e26", 13) + L(crook, "#8a6440", 2.4, 'opacity=".7"'))
    s.append(L("M140,852 L136,872", OUT, 6))
    # cloak
    hem = [(358, 1490), (330, 1476), (306, 1498), (278, 1480), (250, 1500), (222, 1482), (194, 1502),
           (166, 1482), (138, 1500), (110, 1480), (84, 1498), (56, 1478), (34, 1490)]
    cloak = ("M190,796 C238,796 266,828 274,876 L280,916 C318,928 340,960 344,1008 L352,1260 "
             + " ".join(f"L{x},{y}" for x, y in hem) +
             " L40,1260 L46,1008 C50,960 70,928 104,916 L110,876 C116,828 144,796 190,796 Z")
    s.append(P(cloak, CL, 5))
    s.append(F("M104,916 C70,928 50,960 46,1008 L40,1260 L34,1490 L56,1478 L84,1498 L110,1480 L120,1300 L110,1010 Z", CS))
    for x0, x1 in [(150, 136), (200, 204), (250, 276), (300, 322)]:
        s.append(L(f"M{x0},990 Q{(x0+x1)/2+8},1250 {x1},1480", CS, 7) + L(f"M{x0+7},1000 Q{(x0+x1)/2+15},1250 {x1+7},1476", CH, 2, 'opacity=".55"'))
    # mantle
    s.append(P("M104,916 C140,962 240,962 280,916 L302,986 C246,1020 136,1020 82,986 Z", "#343c4d", 4))
    s.append(L("M110,930 C146,966 238,966 276,930", CH, 2.5, 'opacity=".7"'))
    # hood opening + eyes
    s.append(P("M190,826 C222,826 244,852 246,892 C246,922 222,944 190,946 C158,944 134,922 134,892 C136,852 158,826 190,826 Z", "#05060a", 4))
    s.append(L("M152,846 C168,830 210,828 230,846", CH, 3, 'opacity=".8"'))
    for ex in (172, 208):
        sgn = -1 if ex < 190 else 1
        s.append(F(f"M{ex-11},{884+sgn*-2} L{ex+11},{884+sgn*2} L{ex+7},{893} L{ex-8},{893} Z", "#ffcc66", 'filter="url(#glow)"'))
    # leather strap + buckle, chains
    s.append(L("M70,1010 L330,1160", OUT, 20) + L("M70,1010 L330,1160", "#6a4528", 14))
    s.append(f'<rect x="186" y="1062" width="26" height="22" fill="none" stroke="#c9a04a" stroke-width="4" transform="rotate(30 199 1073)"/>')
    s.append(chain([(80, 1180), (200, 1260), (350, 1200)], 30))
    # lantern arm
    s.append(P("M286,958 L342,982 L356,1062 L308,1074 Z", CL, 4))
    s.append(F("M318,968 L342,982 L356,1062 L330,1068 Z", CS))
    s.append(P("M306,1060 L354,1056 L358,1090 L310,1094 Z", "#5a3b24", 3.5))
    s.append(L("M334,1092 L334,1118", OUT, 4))
    s.append(f'<circle cx="334" cy="1160" r="250" fill="url(#amber)" style="mix-blend-mode:screen"/>')
    lan = [(312, 1124), (356, 1124), (366, 1140), (366, 1192), (356, 1206), (312, 1206), (302, 1192), (302, 1140)]
    s.append(f'<polygon points="{pts(lan)}" fill="#ffc35c" stroke="{OUT}" stroke-width="4"/>')
    s.append(f'<ellipse cx="334" cy="1166" rx="13" ry="22" fill="#fff6d0" filter="url(#glow)"/>')
    s.append(L("M334,1126 L334,1204 M318,1126 L318,1204 M350,1126 L350,1204", "#3a2410", 4))
    s.append(P("M300,1126 L368,1126 L334,1104 Z", "#8b6328", 3.5))
    s.append(P("M302,1206 L366,1206 L360,1218 L308,1218 Z", "#8b6328", 3.5))
    # staff hand
    s.append(P("M52,1012 L92,1004 L96,1046 L56,1052 Z", "#5a3b24", 3.5))
    # warm rim on right
    s.append(L("M282,920 C318,932 340,962 344,1008 L352,1260 L358,1486", "#ffb050", 3, 'opacity=".9"'))
    return "\n".join(s)

def chain(cps, n):
    (x0, y0), (x1, y1), (x2, y2) = cps
    out = []
    for i in range(n):
        t = i / (n - 1)
        x = (1-t)**2*x0 + 2*(1-t)*t*x1 + t*t*x2
        y = (1-t)**2*y0 + 2*(1-t)*t*y1 + t*t*y2
        dx = 2*(1-t)*(x1-x0) + 2*t*(x2-x1); dy = 2*(1-t)*(y1-y0) + 2*t*(y2-y1)
        a = math.degrees(math.atan2(dy, dx))
        ry = 4.5 if i % 2 == 0 else 2
        out.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="8" ry="{ry}" transform="rotate({a:.1f} {x:.1f} {y:.1f})" '
                   f'fill="none" stroke="{OUT}" stroke-width="5"/>'
                   f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="8" ry="{ry}" transform="rotate({a:.1f} {x:.1f} {y:.1f})" '
                   f'fill="none" stroke="#9aa1ad" stroke-width="2.5"/>')
    return "".join(out)

# ------------------------------------------------------------ THE MOTHER (mimic)
def mother():
    SK, SKS = "#cfc7bf", "#988f89"
    GN, GNS = "#8b86a6", "#625d7c"
    CD, CDS = "#8e4f55", "#663339"
    s = [f'<ellipse cx="890" cy="{FLOOR+6}" rx="110" ry="13" fill="#000" opacity=".6"/>']
    # bare feet / shins
    for x in (872, 906):
        s.append(limb(f"M{x},1400 L{x},1470", 15, SK, SKS))
        s.append(P(f"M{x-12},1466 L{x+10},1466 L{x+30},1496 L{x-12},1498 Z", SK, 3.5))
    # nightgown
    hem = [(960, 1430), (944, 1444), (926, 1432), (908, 1446), (890, 1432), (872, 1446), (854, 1432), (836, 1444), (820, 1430)]
    gown = "M838,950 L942,950 L956,1200 L972,1420 " + " ".join(f"L{x},{y}" for x, y in hem) + " L808,1420 L824,1200 Z"
    s.append(P(gown, GN, 4.5))
    s.append(F("M920,960 L942,960 L956,1200 L972,1420 L960,1430 L944,1444 L930,1436 L934,1200 Z", GNS))
    for x in (860, 890, 916):
        s.append(L(f"M{x},1060 Q{x+4},1250 {x-2},1430", GNS, 3))
    # tiny flower print
    for _ in range(26):
        fx, fy = rng.uniform(830, 950), rng.uniform(1000, 1420)
        s.append(f'<circle cx="{fx:.0f}" cy="{fy:.0f}" r="2.6" fill="#c9b6c8" opacity=".75"/>')
    s.append(F("M820,1380 Q890,1410 966,1384 L972,1420 L960,1430 L944,1444 L926,1432 L908,1446 L890,1432 L872,1446 "
               "L854,1432 L836,1444 L820,1430 L808,1420 Z", "#5e0f17", 'opacity=".55"'))   # stained hem
    # cardigan (open)
    s.append(P("M832,946 L868,940 L872,1010 L862,1240 L818,1250 L822,1100 Z", CD, 4))
    s.append(P("M948,946 L912,940 L908,1010 L922,1240 L962,1250 L958,1100 Z", CD, 4))
    s.append(F("M940,950 L958,1100 L962,1250 L944,1246 L936,1100 Z", CDS))
    for y in range(1000, 1240, 26):
        s.append(L(f"M826,{y} L862,{y-4}", CDS, 2, 'opacity=".7"'))
    # arms: left hangs long, right hidden behind leg holding a knife
    s.append(limb("M836,958 L812,1110 L818,1232", 20, CD, CDS))
    s.append(limb("M818,1232 L820,1260", 14, SK))
    s.append(P("M806,1256 L832,1256 L834,1288 L804,1288 Z", SK, 3))
    for dx, ln in [(-10, 96), (-3, 116), (5, 118), (12, 92)]:
        d = f"M{819+dx},1284 Q{819+dx*1.4},{1284+ln*.5} {819+dx*1.8},{1284+ln}"
        s.append(L(d, OUT, 9) + L(d, SK, 4.5))
    s.append(limb("M944,958 L968,1100 L954,1214", 20, CD, CDS))
    s.append(P("M944,1206 L968,1206 L968,1236 L942,1236 Z", SK, 3))
    s.append(P("M956,1236 L962,1236 L966,1352 L958,1370 L952,1352 Z", "#c8ced8", 3))    # knife blade
    s.append(L("M960,1244 L962,1346", "#ffffff", 1.6, 'opacity=".9"'))
    # neck + head (tilted hard)
    s.append(P("M876,900 L904,900 L908,952 L872,952 Z", SK, 3.5))
    s.append(F("M892,904 L904,904 L908,950 L894,950 Z", SKS))
    s.append('<g transform="rotate(24 890 860)">')
    s.append(P("M890,800 C922,800 936,830 936,862 C936,900 916,926 890,928 C864,926 844,900 844,862 C844,830 858,800 890,800 Z", SK, 4.5))
    s.append(F("M906,806 C930,820 938,856 932,890 C924,912 908,924 892,928 C914,900 920,860 906,806 Z", SKS))
    # eyes: one wide open, one hidden
    s.append(P("M858,852 Q872,838 886,852 Q872,864 858,852 Z", "#efe8e0", 2.5))
    s.append(f'<circle cx="872" cy="852" r="4" fill="#d01010"/>')
    s.append(L("M856,866 Q872,872 886,864", SKS, 2))
    s.append(L("M854,842 Q870,830 888,840", OUT, 3))
    # too-wide grin
    s.append(P("M846,886 Q890,926 936,880 Q890,908 846,886 Z", "#1a0507", 3))
    for k in range(10):
        x = 852 + k * 8.4
        y = 889 + 9 * math.sin(math.pi * (k + .5) / 10)
        s.append(F(f"M{x:.1f},{y:.1f} l3,7 l3,-7 Z", "#e6dccd"))
    s.append(L("M842,880 Q846,890 852,890 M940,874 Q936,884 930,886", SKS, 2))
    s.append('</g>')
    ex, ey = rot([(872, 852)], 24, 890, 860)[0]
    s.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="12" fill="#ff1a12" opacity=".5" filter="url(#b10)"/>')
    # hair
    hair = ("M868,784 C910,770 950,796 954,840 C960,900 948,980 966,1080 L948,1064 L952,1130 L930,1060 L926,1140 "
            "L912,1040 C908,980 918,920 904,880 C896,852 884,834 866,828 C846,830 836,852 834,884 L826,960 L814,880 "
            "C812,830 836,794 868,784 Z")
    s.append(P(hair, "#131118", 4))
    for k in range(5):
        s.append(L(f"M{904+k*9},{832+k*4} C{926+k*6},{920} {918+k*6},{1000} {930+k*6},{1070+k*8}", "#2e3446", 2))
    s.append(L("M878,790 C900,786 926,794 940,812", "#3a4258", 3, 'opacity=".9"'))
    # cool rim (left) + red rim (right)
    return "\n".join(s)

# ------------------------------------------------------------ HUD + text
def reticle(cx, cy, r):
    s = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#ff2b2b" stroke-width="3" opacity=".85"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{r*.32:.1f}" fill="none" stroke="#ff2b2b" stroke-width="2" opacity=".7"/>']
    for a in range(4):
        dx, dy = [(1, 0), (0, 1), (-1, 0), (0, -1)][a]
        s.append(L(f"M{cx+dx*r*.55:.1f},{cy+dy*r*.55:.1f} L{cx+dx*r*1.25:.1f},{cy+dy*r*1.25:.1f}", "#ff2b2b", 3, 'opacity=".85"'))
    return "".join(s)

def atmosphere():
    s = [f'<rect x="0" y="1220" width="{W}" height="420" filter="url(#fog)" opacity=".5"/>']
    for _ in range(70):
        x, y = rng.uniform(0, W), rng.uniform(540, 1700)
        r = rng.choice([1.2, 1.6, 2.2])
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{rng.choice(["#ffe7c0", "#ff6a4a", "#cfd8ff"])}" opacity="{rng.uniform(.3,.8):.2f}"/>')
    s.append(f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')
    s.append(f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity=".18" style="mix-blend-mode:overlay"/>')
    return "\n".join(s)

def big_text(x, y, words, size, stroke=16):
    tsp = " ".join(f'<tspan fill="{c}">{t}</tspan>' for c, t in words)
    return (f'<text x="{x}" y="{y}" text-anchor="middle" style="font-family:Anton;font-size:{size}px;letter-spacing:1px" '
            f'stroke="#000" stroke-width="{stroke}" stroke-linejoin="round" paint-order="stroke" '
            f'filter="drop-shadow(0 7px 0 rgba(0,0,0,.9))">{tsp}</text>')

def build(caption=(("#ffffff", "THREE"), ("#ff2b2b", "ESCAPED"))):
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', DEFS,
             environment()]
    for x0, x1, cx in CELLS:
        parts.append(bars(cx, x0, x1))
    parts += [frame(), plate(186, "THE WARDEN", "PROTECTS YOU"), plate(540, "THE HOLLOW", "HUNTS YOU"),
              plate(894, "THE MOTHER", "MIMICS YOU"),
              hollow(), warden(), mother(),
              f'<g transform="translate(0,{2*FLOOR+20}) scale(1,-1)" opacity=".16" filter="url(#b3)">{hollow()}{warden()}{mother()}</g>',
              f'<rect x="0" y="{FLOOR+26}" width="{W}" height="{H-FLOOR}" fill="url(#floorFade)"/>', reticle(540, 712, 50), atmosphere(),
              big_text(540, 318, [("#ffffff", "WHICH ONE")], 108),
              big_text(540, 424, [("#ff2b2b", "SAVES YOU?")], 108),
              big_text(540, 1300 + 50, caption, 140, 20),   # baseline so the glyph centre sits on y=1300
              "</svg>"]
    return "\n".join(parts)

if __name__ == "__main__":
    open(sys.argv[1], "w").write(build())
