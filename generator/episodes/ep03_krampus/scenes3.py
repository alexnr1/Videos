#!/usr/bin/env python3
"""ep02 story scenes (one custom illustration per line) -> art/*.svg"""
import math, random, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import scenes2 as S
from scenes2 import svg, inked, paper, vig, text, W, H, cottage_night
from lineup2 import P, F, L, tlimb, rot, chain, OUT, pts
from legends import eye, floating
import jack as J

rng = random.Random(77)
NOTE = "#f3e3b8"

def note(x, y, s, size=54, col=NOTE, r=-5):
    """hand-written aside (Caveat), inked outline."""
    return (f'<g transform="rotate({r} {x} {y})"><text x="{x}" y="{y}" text-anchor="middle" style="font-family:Caveat;font-weight:700;font-size:{size}px" '
            f'fill="{col}" stroke="#120c08" stroke-width="8" stroke-linejoin="round" paint-order="stroke">{s}</text></g>')

def arrow(d, tip, ang, col=NOTE):
    x, y = tip
    hd = rot([(x - 26, y - 14), (x, y), (x - 26, y + 14)], ang, x, y)
    hp = f"M{hd[0][0]:.0f},{hd[0][1]:.0f} L{x},{y} L{hd[2][0]:.0f},{hd[2][1]:.0f}"
    return L(d, "#120c08", 12) + L(hp, "#120c08", 12) + L(d, col, 5) + L(hp, col, 5)

def T(x, y, s, size, fill, font="Special Elite", anchor="middle", extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="font-family:\'{font}\';font-size:{size}px" fill="{fill}" {extra}>{s}</text>'

def place(art, x, y, s=1.0, ox=0, oy=0, r=0):
    return f'<g transform="translate({x},{y}) rotate({r}) scale({s}) translate({-ox},{-oy})">{art}</g>'

def layer(body):
    return svg(W, H, body, bg="none")

# =================================================================== people
SKIN, SKIN_S = "#e2c4a6", "#b8967a"

def man(coat="#22222c", coat_s="#15151c", trousers="#2a2630", skin=SKIN, hat="top", face="shock", la=None, ra=None,
        w=1.0, vest="#7a1a1a", side=False, hair="#3a2618", belts=False, fur=False, held=""):
    """Victorian man, feet at (0,0), ~600 tall, facing viewer."""
    s = []
    for sx in (-1, 1):
        s.append(tlimb([(sx * 26, -262, 42), (sx * 30, -130, 33), (sx * 32, -26, 28)], trousers, "#151318"))
        s.append(P(f"M{sx*32-20},-34 L{sx*32+20},-34 L{sx*32+sx*46},-6 L{sx*32+sx*44},4 L{sx*32-sx*22},4 Z", "#141014", 3.5))
    Wd = 62 * w
    hem = -150 if fur else -226
    body = (f"M{-Wd},-448 C{-Wd-6},-380 {-Wd-10},-300 {-Wd-16},{hem} L{Wd+16},{hem} C{Wd+10},-300 {Wd+6},-380 {Wd},-448 "
            f"C{Wd*.5},-472 {-Wd*.5},-472 {-Wd},-448 Z")
    s.append(P(body, coat, 5))
    s.append(F(f"M{Wd*.35},-462 C{Wd*.7},-458 {Wd},-452 {Wd},-448 C{Wd+6},-380 {Wd+10},-300 {Wd+16},{hem} L{Wd*.45},{hem} "
               f"C{Wd*.55},-300 {Wd*.5},-400 {Wd*.35},-462 Z", coat_s))
    if fur:
        for sx in (-1, 1):
            s.append(P(f"M{sx*Wd*.18},-470 C{sx*Wd*.3},-380 {sx*Wd*.3},-260 {sx*Wd*.26},{hem} L{sx*Wd*.52},{hem} "
                       f"C{sx*Wd*.6},-260 {sx*Wd*.55},-390 {sx*Wd*.48},-466 Z", "#efe6d6", 3.5))
            for k in range(7):
                s.append(f'<circle cx="{sx*Wd*.38 + rng.uniform(-8, 8):.0f}" cy="{-440 + k*44}" r="3" fill="#2a2420"/>')
    else:
        s.append(P("M-24,-460 L24,-460 L32,-330 L0,-300 L-32,-330 Z", "#efe9dc", 3))
        if vest:
            s.append(P("M-30,-404 L30,-404 L36,-256 L0,-240 L-36,-256 Z", vest, 3))
            for k in range(4):
                s.append(f'<circle cx="0" cy="{-390 + k*36}" r="3.5" fill="#d8b860" stroke="{OUT}" stroke-width="1.2"/>')
        s.append(P("M-18,-462 L0,-450 L18,-462 L18,-440 L0,-448 L-18,-440 Z", "#141014", 2.5))
        s.append(L(f"M-24,-458 L-40,-380 L-30,-300 M24,-458 L40,-380 L30,-300", OUT, 3))
    if belts:
        s.append(L(f"M{-Wd+6},-446 L{Wd-6},-252 M{Wd-6},-446 L{-Wd+6},-252", "#f0ece0", 14) +
                 L(f"M{-Wd+6},-446 L{Wd-6},-252 M{Wd-6},-446 L{-Wd+6},-252", OUT, 2))
        s.append(f'<circle cx="0" cy="-350" r="12" fill="#d8b860" stroke="{OUT}" stroke-width="3"/>')
        s.append(P(f"M{-Wd-10},-250 L{Wd+10},-250 L{Wd+12},-228 L{-Wd-12},-228 Z", "#f0ece0", 3))
    la = la or [(-Wd + 6, -440, 32), (-Wd - 16, -340, 27), (-Wd - 12, -240, 22)]
    ra = ra or [(Wd - 6, -440, 32), (Wd + 16, -340, 27), (Wd + 12, -240, 22)]
    s.append(held)
    for arm in (la, ra):
        s.append(tlimb(arm, coat, coat_s))
        x, y, _ = arm[-1]
        s.append(f'<circle cx="{x}" cy="{y + 6}" r="15" fill="{skin}" stroke="{OUT}" stroke-width="3.5"/>')
    # head
    s.append(P("M-16,-484 L16,-484 L16,-452 L-16,-452 Z", skin, 3))
    for sx in (-1, 1):
        s.append(P(f"M{sx*44},-540 C{sx*58},-548 {sx*60},-520 {sx*44},-512 Z", skin, 3))
    s.append(P("M0,-592 C34,-592 48,-564 48,-532 C48,-494 30,-470 0,-468 C-30,-470 -48,-494 -48,-532 C-48,-564 -34,-592 0,-592 Z", skin, 4.5))
    s.append(F("M18,-588 C40,-578 48,-556 48,-532 C48,-494 32,-472 8,-468 C34,-500 36,-556 18,-588 Z", SKIN_S if skin == SKIN else skin, 'opacity=".55"'))
    s.append(P("M-48,-546 C-50,-590 50,-596 48,-546 C40,-572 -40,-572 -48,-546 Z", hair, 3.5))
    if side:
        for sx in (-1, 1):
            s.append(P(f"M{sx*46},-546 L{sx*50},-494 C{sx*42},-480 {sx*36},-490 {sx*36},-500 L{sx*40},-546 Z", hair, 3))
    ey = -534
    if face == "shock":
        s.append(eye(-17, ey, 10, 11, "#4a3a2a", 3, (0, -2), False) + eye(17, ey, 10, 11, "#4a3a2a", 3, (0, -2), False))
        s.append(L("M-30,-558 Q-18,-566 -6,-558 M6,-558 Q18,-566 30,-558", OUT, 3.5))
        s.append(P("M-8,-494 C-8,-506 8,-506 8,-494 C8,-482 -8,-482 -8,-494 Z", "#3a0e0e", 2.5))
    elif face == "smug":
        for sx in (-1, 1):
            s.append(eye(sx * 17, ey, 10, 7, "#3a4a5a", 3, (3, 1), False))
            s.append(F(f"M{sx*17-12},{ey-2} Q{sx*17},{ey-14} {sx*17+12},{ey-2} L{sx*17+12},{ey+1} L{sx*17-12},{ey+1} Z", skin))
            s.append(L(f"M{sx*17-12},{ey+1} L{sx*17+12},{ey+1}", OUT, 3))
        s.append(L("M-30,-552 L-6,-548 M6,-552 Q18,-562 30,-556", OUT, 3.5))
        s.append(L("M-14,-494 Q4,-488 18,-500", OUT, 3.5))
        s.append(P("M-22,-484 C-10,-492 10,-492 22,-484 C12,-480 -12,-480 -22,-484 Z", hair, 2))       # moustache
    elif face == "worried":
        s.append(eye(-17, ey, 10, 9, "#4a3a2a", 3, (-2, 1), False) + eye(17, ey, 10, 9, "#4a3a2a", 3, (-2, 1), False))
        s.append(L("M-30,-550 L-8,-560 M8,-560 L30,-550", OUT, 3.5))
        s.append(L("M-14,-494 Q-7,-500 0,-494 Q7,-488 14,-494", OUT, 3.2))
        s.append(P("M36,-560 C42,-548 44,-540 38,-536 C32,-536 30,-546 36,-560 Z", "#bfe6ff", 2))
    elif face == "angry":
        s.append(eye(-17, ey, 9, 7, "#4a3a2a", 3, (4, 0), False) + eye(17, ey, 9, 7, "#4a3a2a", 3, (4, 0), False))
        s.append(L("M-30,-556 L-6,-546 M6,-546 L30,-556", OUT, 4.5))
        s.append(P("M-12,-500 L12,-500 L8,-486 L-8,-486 Z", "#3a0e0e", 2.5))
        s.append(P("M-22,-504 C-10,-512 10,-512 22,-504 C12,-500 -12,-500 -22,-504 Z", hair, 2))
    s.append(L("M2,-530 L8,-512 L0,-510", SKIN_S, 2.5))
    if hat == "top":
        s.append(P("M-36,-660 L36,-660 L34,-578 L-34,-578 Z", "#141218", 4))
        s.append(F("M14,-660 L36,-660 L34,-578 L18,-578 Z", "#000", 'opacity=".4"'))
        s.append(P("M-34,-596 L34,-596 L34,-580 L-34,-580 Z", "#3a2418", 2.5))
        s.append(P("M-58,-580 C-58,-568 58,-568 58,-580 C58,-590 -58,-590 -58,-580 Z", "#141218", 4))
    elif hat == "shako":
        s.append(P("M-32,-664 L32,-664 L36,-582 L-36,-582 Z", "#121216", 4))
        s.append(P("M-36,-590 L36,-590 L44,-574 L-10,-570 Z", "#0a0a0c", 3))
        s.append(P("M-12,-640 L12,-640 L14,-612 L0,-602 L-14,-612 Z", "#d8b860", 2.5))
        s.append(f'<circle cx="0" cy="-676" r="13" fill="#efe9dc" stroke="{OUT}" stroke-width="3"/>')
    return "\n".join(s)

def rifle(x0, y0, x1, y1):
    d = f"M{x0},{y0} L{x1},{y1}"
    return L(d, OUT, 22) + L(d, "#5a3a22", 14) + L(f"M{(x0+x1)/2},{(y0+y1)/2} L{x1},{y1}", "#3a3e46", 8)

def crowd(x0, x1, y, n, seed=1, col="#0f0d10", point=.3, scale=1.0):
    r = random.Random(seed)
    s = []
    for k in range(n):
        x = x0 + (x1 - x0) * (k + r.uniform(-.3, .3)) / max(1, n - 1)
        yy = y + r.uniform(-20, 30)
        sc = scale * r.uniform(.85, 1.15)
        g = [f'<path d="M-70,200 C-70,60 -56,20 0,20 C56,20 70,60 70,200 Z" fill="{col}"/>',
             f'<ellipse cx="0" cy="-20" rx="38" ry="44" fill="{col}"/>']
        h = r.random()
        if h < .45:
            g.append(f'<rect x="-30" y="-110" width="60" height="70" fill="{col}"/><rect x="-50" y="-46" width="100" height="12" fill="{col}"/>')
        elif h < .7:
            g.append(f'<path d="M-46,-40 C-46,-80 46,-80 46,-40 L56,-34 L-56,-34 Z" fill="{col}"/>')
        if r.random() < point:
            a = r.choice((-1, 1))
            g.append(L(f"M{a*40},40 L{a*90},-60 L{a*120},-150", col, 26))
        s.append(f'<g transform="translate({x:.0f},{yy:.0f}) scale({sc:.2f})">{"".join(g)}</g>')
    return "\n".join(s)

def night_sky(moon=(820, 360), r=74):
    b = ['<rect width="1080" height="1920" fill="url(#nightWarm)"/>']
    b.append(f'<circle cx="{moon[0]}" cy="{moon[1]}" r="{r*2.4}" fill="#efe6c8" opacity=".1" filter="url(#b24)"/>')
    b.append(f'<circle cx="{moon[0]}" cy="{moon[1]}" r="{r}" fill="#efe6c8" filter="url(#glow)" opacity=".9"/>')
    b.append(f'<circle cx="{moon[0]-20}" cy="{moon[1]-14}" r="{r*.22}" fill="#d8ccaa" opacity=".6"/><circle cx="{moon[0]+24}" cy="{moon[1]+20}" r="{r*.14}" fill="#d8ccaa" opacity=".6"/>')
    for k in range(6):
        b.append(f'<ellipse cx="{rng.uniform(0,1080):.0f}" cy="{rng.uniform(240,620):.0f}" rx="{rng.uniform(140,260):.0f}" ry="{rng.uniform(22,40):.0f}" fill="#2a3040" opacity=".65" filter="url(#b10)"/>')
    for k in range(40):
        b.append(f'<circle cx="{rng.uniform(0,1080):.0f}" cy="{rng.uniform(80,700):.0f}" r="{rng.uniform(1,2.4):.1f}" fill="#efe6c8" opacity="{rng.uniform(.3,.8):.2f}"/>')
    return "\n".join(b)

def skyline(y, col="#121520", seed=3, h=(120, 300)):
    r = random.Random(seed)
    p = [(-40, 1920), (-40, y)]
    x = -40
    while x < 1120:
        w = r.uniform(90, 200); hh = r.uniform(*h)
        p += [(x, y - hh), (x + w * .5, y - hh - r.uniform(30, 90)), (x + w, y - hh)]
        if r.random() < .6:
            cx = x + r.uniform(10, w - 40)
            p += []
        x += w
    p += [(1120, y), (1120, 1920)]
    s = [f'<polygon points="{pts(p)}" fill="{col}"/>']
    r2 = random.Random(seed + 9)
    for k in range(10):
        cx = r2.uniform(0, 1080)
        s.append(f'<rect x="{cx:.0f}" y="{y - r2.uniform(200, 360):.0f}" width="26" height="90" fill="{col}"/>')
    for k in range(16):
        s.append(f'<rect x="{r2.uniform(0,1060):.0f}" y="{y - r2.uniform(20,150):.0f}" width="12" height="18" fill="#e7a24a" opacity="{r2.uniform(.3,.8):.2f}"/>')
    return "\n".join(s)

def bricks(x0, y0, x1, y1, base="#5a4234", line="#3a2a20", bw=84, bh=44):
    s = [f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{base}"/>']
    r = random.Random(int(x0 + y0))
    y, row = y0, 0
    while y < y1:
        x = x0 - (bw / 2 if row % 2 else 0)
        while x < x1:
            s.append(f'<rect x="{max(x, x0):.0f}" y="{y:.0f}" width="{min(bw, x1 - max(x, x0)):.0f}" height="{min(bh, y1-y):.0f}" fill="#000" opacity="{r.uniform(0,.18):.2f}" stroke="{line}" stroke-width="3"/>')
            x += bw
        y += bh; row += 1
    return "\n".join(s)

def gas_lamp(x, top, bottom, glow=True):
    s = [P(f"M{x-8},{top+60} L{x+8},{top+60} L{x+12},{bottom} L{x-12},{bottom} Z", "#1a1c1e", 4)]
    s.append(P(f"M{x-26},{bottom-40} L{x+26},{bottom-40} L{x+30},{bottom} L{x-30},{bottom} Z", "#1a1c1e", 4))
    if glow:
        s.append(f'<circle cx="{x}" cy="{top+30}" r="260" fill="url(#lampWarm)" style="mix-blend-mode:screen"/>')
    s.append(P(f"M{x-30},{top} L{x+30},{top} L{x+22},{top+60} L{x-22},{top+60} Z", "#f3c470" if glow else "#2a2a2a", 4))
    s.append(P(f"M{x-40},{top} L{x},{top-30} L{x+40},{top} Z", "#1a1c1e", 4))
    s.append(L(f"M{x},{top} L{x},{top+60}", OUT, 3))
    return "\n".join(s)

def cobbles(y0, col="#2a2622"):
    s = [f'<rect x="-20" y="{y0}" width="1120" height="{1940-y0}" fill="{col}"/>']
    r = random.Random(y0)
    y = y0 + 10
    while y < 1940:
        sz = 22 + (y - y0) * .05
        x = r.uniform(-30, 0)
        while x < 1100:
            s.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{sz*1.3:.0f}" ry="{sz*.55:.0f}" fill="#3a352e" stroke="#1a1714" stroke-width="3" opacity=".8"/>')
            x += sz * 2.8
        y += sz * 1.2
    return "\n".join(s)

def fog(y=1400, h=420, op=.35):
    return f'<rect x="0" y="{y}" width="1080" height="{h}" filter="url(#fog)" opacity="{op}"/>'

def finish(b, p_op=.55):
    b.append(paper(op=p_op)); b.append(vig())
    return svg(W, H, "\n".join(b))

# =================================================================== l03 LONDON 1837: clearing walls like speed bumps
def london_bg():
    b = [night_sky((830, 330), 70), skyline(900, "#141722", 4)]
    b.append(bricks(-20, 990, 1100, 1570))
    b.append(P("M-20,960 L1100,960 L1100,1000 L-20,1000 Z", "#6e6256", 5))
    for k in range(12):
        b.append(L(f"M{k*96},962 L{k*96},998", "#3a3028", 3))
    # chalk measuring line: 10 FT
    b.append(L("M330,1010 L330,1550", "#efe9dc", 5, 'opacity=".85"') + L("M306,1010 L354,1010 M306,1550 L354,1550", "#efe9dc", 5))
    b.append(f'<g transform="rotate(-90 296 1110)">{T(296, 1110, "10 FT", 62, "#efe9dc", "Caveat", extra="font-weight=\'700\' opacity=\'.9\'")}</g>')
    b.append(note(560, 1070, "(chalk, for scale)", 40, "#efe9dc", -4))
    b.append(gas_lamp(930, 1060, 1720))
    b.append(cobbles(1570))
    b.append('<ellipse cx="930" cy="1640" rx="260" ry="60" fill="#f0b45a" opacity=".16" filter="url(#b24)"/>')
    # stunned gentleman, hat flying off
    b.append(place(inked(man(face="shock", hat="none", vest="#5a4a2a", ra=[(56, -440, 32), (110, -520, 26), (140, -610, 22)])), 150, 1800, .9))
    b.append(place(inked(P("M-36,-80 L36,-80 L34,0 L-34,0 Z", "#141218", 4) + P("M-58,0 C-58,12 58,12 58,0 C58,-10 -58,-10 -58,0 Z", "#141218", 4)), 110, 1150, 1.0, r=28))
    b.append(L("M150,1200 Q130,1180 110,1196 M160,1230 Q138,1206 114,1226", NOTE, 4))
    b.append(fog(1450, 400, .3))
    return finish(b)

def london_jack():
    return layer(place(inked(J.jack_leap()), 470, 720, 1.05, 520, 1050, -6))

# =================================================================== l04 portrait: wanted poster
def portrait():
    b = ['<rect width="1080" height="1920" fill="#2e2016"/>']
    for k in range(9):
        x = k * 124
        b.append(f'<rect x="{x}" y="0" width="122" height="1920" fill="#000" opacity="{rng.uniform(.0,.25):.2f}"/>')
        b.append(L(f"M{x},0 L{x},1920", "#160e08", 5))
        for j in range(4):
            yy = rng.uniform(0, 1900)
            b.append(L(f"M{x+20},{yy:.0f} C{x+40},{yy+80:.0f} {x+70},{yy+60:.0f} {x+100},{yy+160:.0f}", "#24180e", 3))
    i0 = len(b)
    pr = random.Random(2)
    edge = [(130, 250)]
    for k in range(1, 20): edge.append((130 + 820 * k / 20, 250 + pr.uniform(-10, 10)))
    for k in range(0, 30): edge.append((950 + pr.uniform(-10, 8), 250 + 1240 * k / 30))
    for k in range(0, 20): edge.append((950 - 820 * k / 20, 1490 + pr.uniform(-12, 10)))
    for k in range(0, 30): edge.append((130 + pr.uniform(-8, 10), 1490 - 1240 * k / 30))
    b.append(f'<polygon points="{pts([(x+14, y+18) for x, y in edge])}" fill="#000" opacity=".5" filter="url(#b10)"/>')
    b.append(f'<polygon points="{pts(edge)}" fill="#e3d2a8" stroke="{OUT}" stroke-width="5"/>')
    for k in range(7):
        b.append(f'<ellipse cx="{pr.uniform(180,900):.0f}" cy="{pr.uniform(300,1450):.0f}" rx="{pr.uniform(40,120):.0f}" ry="{pr.uniform(30,90):.0f}" fill="#8a6a3a" opacity=".18" filter="url(#b10)"/>')
    b.append(T(540, 350, "HAVE YOU SEEN THIS", 50, "#2a1a10"))
    b.append(text(540, 470, "GENTLEMAN?", 118, "#8e1616"))
    b.append(L("M190,500 L890,500", "#2a1a10", 4))
    # bust
    bust = []
    bust.append(P("M300,1250 C300,1120 380,1060 540,1060 C700,1060 780,1120 780,1250 Z", J.CLK, 6))
    bust.append(F("M380,1080 C430,1062 470,1060 500,1062 L470,1250 L420,1250 Z", J.LIN))
    bust.append(P("M470,1066 C500,1040 580,1040 610,1066 L600,1110 L480,1110 Z", J.OIL, 4))
    bust.append(place(J.head("grin"), 540, 860, 2.2))
    b.append(inked("".join(bust)))
    b.append(f'<rect x="190" y="520" width="700" height="740" fill="#5a3a1a" opacity=".15" style="mix-blend-mode:multiply"/>')
    ink = "#7e1810"
    b.append(T(250, 700, "metal", 54, ink, "Caveat", "middle", "font-weight='700'") + T(250, 752, "helmet", 54, ink, "Caveat", "middle", "font-weight='700'"))
    b.append(L("M300,690 C360,640 400,640 440,660", ink, 5) + L("M424,644 L442,660 L420,670", ink, 5))
    b.append(T(860, 920, "eyes like", 50, ink, "Caveat", "middle", "font-weight='700'") + T(860, 968, "coals", 58, ink, "Caveat", "middle", "font-weight='700'"))
    b.append(L("M820,880 C760,860 700,870 640,880", ink, 5) + L("M656,866 L638,880 L658,892", ink, 5))
    b.append(T(870, 1200, "black", 54, ink, "Caveat", "middle", "font-weight='700'") + T(870, 1250, "cloak", 54, ink, "Caveat", "middle", "font-weight='700'"))
    b.append(L("M820,1180 C790,1160 760,1160 740,1170", ink, 5))
    b.append(T(540, 1440, "REWARD: ONE (1) CANDLE", 42, "#2a1a10"))
    for x, y in ((170, 290), (910, 290), (170, 1450), (910, 1450)):
        b.append(f'<circle cx="{x}" cy="{y}" r="11" fill="#6a6660" stroke="{OUT}" stroke-width="3"/>')
    b[i0:] = ['<g transform="translate(151,30) scale(.72)">' + "".join(b[i0:]) + "</g>"]
    b.append(f'<circle cx="540" cy="760" r="700" fill="url(#lampWarm)" style="mix-blend-mode:screen" opacity=".5"/>')
    return finish(b, .6)

# =================================================================== l05 blue fire
def bluefire():
    b = [night_sky((180, 300), 60)]
    b.append(bricks(-20, 640, 1100, 1560, "#3e3230", "#241c1a", 90, 46))
    for x in (90, 420, 760):
        b.append(P(f"M{x},760 L{x+200},760 L{x+200},1040 L{x},1040 Z", "#141012", 6))
        b.append(f'<rect x="{x+8}" y="768" width="184" height="264" fill="#e7a24a" opacity="{.15 if x != 420 else .7}"/>')
        b.append(L(f"M{x+100},760 L{x+100},1040 M{x},900 L{x+200},900", "#141012", 7))
    # head poking out of window, horrified
    b.append('<clipPath id="win"><rect x="98" y="768" width="184" height="264"/></clipPath>')
    b.append('<g clip-path="url(#win)"><rect x="98" y="768" width="184" height="264" fill="#e7a24a" opacity=".7"/>' +
             place(inked(man(face="shock", hat="none", hair="#c8c0b0", vest=None, la=[(-56, -440, 32), (-90, -520, 26), (-70, -590, 22)],
                             ra=[(56, -440, 32), (90, -520, 26), (70, -590, 22)])), 190, 1240, .62) + '</g>')
    b.append(P("M90,1032 L290,1032 L296,1052 L84,1052 Z", "#3a2a1e", 4))
    b.append(cobbles(1560))
    X, Y, sc = 820, 1640, 1.2
    b.append(place(inked(J.jack_fire()), X, Y, sc, 560, 1500))
    mx, my = X + sc * (513 - 560), Y + sc * (853 - 1500)
    b.append(J.blue_flame(mx, my, 140, 520, 120))
    b.append(f'<circle cx="420" cy="700" r="640" fill="url(#blueCast)" style="mix-blend-mode:screen"/>')
    b.append(note(300, 720, "why is it BLUE??", 60, "#dff4ff", -8))
    b.append(fog(1450, 420, .3))
    return finish(b)

# =================================================================== l06 Lord Mayor
def mayor():
    b = ['<rect width="1080" height="1920" fill="#2e1c12"/>']
    for k in range(7):
        x = 20 + k * 150
        b.append(P(f"M{x},180 L{x+130},180 L{x+130},1500 L{x},1500 Z", "#3a2416", 4))
        b.append(F(f"M{x+10},190 L{x+120},190 L{x+120},300 L{x+10},300 Z", "#000", 'opacity=".2"'))
    b.append(P("M300,160 L780,160 L780,560 L300,560 Z", "#8e1c1e", 5))
    b.append(F("M300,160 L780,160 L780,200 L300,200 Z", "#000", 'opacity=".25"'))
    b.append(text(540, 300, "PUBLIC MEETING", 66, "#e8c46a"))
    b.append(T(540, 380, "MANSION HOUSE", 40, "#e8c46a"))
    b.append(T(540, 440, "~ 1838 ~", 36, "#e8c46a"))
    for k in range(6):
        b.append(f'<path d="M{300+k*80},560 l40,40 l40,-40 Z" fill="#8e1c1e" stroke="{OUT}" stroke-width="3"/>')
    chainpts = "".join(f'<circle cx="{-46 + 92*k/9:.0f}" cy="{-430 + 60*math.sin(math.pi*k/9):.0f}" r="9" fill="#e8c46a" stroke="{OUT}" stroke-width="2.5"/>' for k in range(10))
    paper_ = (P("M-80,-430 L80,-430 L86,-300 L-86,-300 Z", "#efe6d0", 3.5) +
              T(0, -396, "RE: GHOST", 22, "#2a1a10") + T(0, -370, "ON SPRINGS", 22, "#2a1a10") + L("M-60,-344 L60,-344 M-60,-326 L40,-326", "#8a7a60", 3))
    m = man(coat="#8e1c1e", coat_s="#6a1214", hat="none", face="worried", w=1.35, fur=True, hair="#d8d0c0", side=True,
            la=[(-80, -440, 34), (-96, -380, 28), (-70, -320, 24)], ra=[(80, -440, 34), (96, -380, 28), (70, -320, 24)])
    b.append(place(inked(m + chainpts + f'<circle cx="0" cy="-366" r="20" fill="#e8c46a" stroke="{OUT}" stroke-width="3"/>' + paper_), 540, 1820, 1.75))
    b.append(inked(P("M330,1340 L750,1340 L720,1860 L360,1860 Z", "#4a2c1a", 6) + P("M310,1310 L770,1310 L770,1360 L310,1360 Z", "#5e3a22", 5)
                   + f'<circle cx="540" cy="1650" r="70" fill="#e8c46a" stroke="{OUT}" stroke-width="5"/>' + text(540, 1676, "LM", 64, "#5e3a22")))
    b.append(crowd(-40, 1120, 1760, 9, 4, "#0c0a0c", .25, 1.25))
    sign = P("M780,1600 L1000,1600 L1000,1720 L780,1720 Z", "#efe6d0", 5) + T(890, 1650, "IS HE", 34, "#2a1a10") + T(890, 1696, "SINGLE?", 34, "#8e1616") + L("M890,1720 L890,1900", "#3a2416", 14)
    b.append(inked(sign))
    b.append(f'<circle cx="540" cy="700" r="560" fill="url(#lampWarm)" style="mix-blend-mode:screen" opacity=".7"/>')
    return finish(b)

# =================================================================== l07 the gate: "totally a policeman"
def cloaked(lantern=True):
    s = [f'<ellipse cx="0" cy="0" rx="150" ry="18" fill="#000" opacity=".6" filter="url(#b10)"/>']
    s.append(P("M-60,-560 C-120,-420 -150,-200 -170,0 L170,0 C150,-200 120,-420 60,-560 Z", J.CLK, 6))
    s.append(F("M20,-560 C80,-420 110,-200 130,0 L170,0 C150,-200 120,-420 60,-560 Z", "#000", 'opacity=".5"'))
    s.append(L("M-40,-500 C-70,-360 -80,-200 -90,-10 M10,-480 C10,-300 20,-160 30,-10", "#2a2430", 4))
    s.append(P("M-70,-560 C-60,-600 60,-600 70,-560 L50,-520 L-50,-520 Z", J.CLK, 5))
    s.append(P("M-44,-640 C-44,-690 44,-690 44,-640 L40,-560 L-40,-560 Z", "#0a080c", 4))
    s.append(f'<path d="M-30,-614 L-8,-608 L-10,-600 Z M30,-614 L8,-608 L10,-600 Z" fill="#ff2a14" filter="url(#glow)"/>')
    s.append(P("M-36,-720 L36,-720 L34,-650 L-34,-650 Z", "#141218", 4) + P("M-58,-650 C-58,-638 58,-638 58,-650 C58,-660 -58,-660 -58,-650 Z", "#141218", 4))
    for k, sx in enumerate((-1, 1)):
        s.append(f'<path d="M{sx*20},-6 l{sx*30},-30 l{sx*10},34 Z" fill="#b9bec6" stroke="{OUT}" stroke-width="3"/>')
    if lantern:
        s.append(L("M-120,-380 L-200,-300", OUT, 26) + L("M-120,-380 L-200,-300", J.CLK, 16))
        s.append(P("M-226,-300 L-176,-300 L-180,-220 L-222,-220 Z", "#2a2420", 4) + f'<rect x="-214" y="-290" width="26" height="60" fill="#ffcf70"/>')
        s.append(f'<circle cx="-200" cy="-260" r="140" fill="url(#lampWarm)" style="mix-blend-mode:screen"/>')
    return "\n".join(s)

def gate():
    b = [cottage_night(True)]
    i0 = 0
    b.append(place(inked(J.jane(False, True, mouth="smile")), 335, 1500, .42, 540, 1500))
    b.append(place(inked(cloaked()), 760, 1560, 1.15))
    b.append(inked(P("M676,1240 L704,1240 L708,1520 L672,1520 Z", "#6a604e", 4) +
                   P("M676,1250 C676,1210 704,1210 704,1250 L712,1272 L668,1272 Z", "#c9a04a", 3.5)))
    b.append(L("M640,1200 Q656,1186 666,1204 M720,1200 Q730,1182 746,1196", NOTE, 4))
    b.append(note(690, 1150, "ding ding", 46, NOTE, -8))
    b.append(note(320, 880, "totally a policeman", 56, NOTE, -6))
    b.append(arrow("M470,900 C560,900 620,860 680,830", (680, 830), -28))
    b.append(fog(1450, 420, .35))
    b[:] = ['<rect width="1080" height="1920" fill="#24221f"/><g transform="translate(0,-220)">' + "".join(b) + '</g>']
    return finish(b)

# =================================================================== l08 close up at the gate (Jack speaks)
def gate_close():
    b = ['<rect width="1080" height="1920" fill="#0b0d14"/>']
    b.append('<circle cx="540" cy="900" r="700" fill="#1c2232" opacity=".8" filter="url(#b24)"/>')
    face = []
    face.append(P("M120,1920 C140,1500 260,1240 400,1170 L680,1170 C820,1240 940,1500 960,1920 Z", J.CLK, 7))
    face.append(F("M120,1920 C140,1500 260,1240 400,1170 L470,1180 C330,1300 260,1600 250,1920 Z", J.LIN))
    face.append(P("M290,1180 C300,1080 360,1050 400,1060 L400,1260 Z M790,1180 C780,1080 720,1050 680,1060 L680,1260 Z", J.CLK, 6))
    face.append(place(J.head("grin"), 540, 920, 3.0))
    face.append(place(P("M-36,-80 L36,-80 L34,0 L-34,0 Z", "#141218", 4) + P("M-34,-18 L34,-18 L34,-4 L-34,-4 Z", "#3a2418", 2.5)
                      + P("M-58,0 C-58,12 58,12 58,0 C58,-10 -58,-10 -58,0 Z", "#141218", 4), 556, 580, 2.2, r=14))
    b.append(f'<g transform="translate(0,-150)">{inked("".join(face))}</g>')
    b.append('<circle cx="330" cy="1160" r="520" fill="url(#lampWarm)" style="mix-blend-mode:screen"/>')
    for k in range(8):
        x = -40 + k * 150
        b.append(inked(P(f"M{x},1480 L{x+46},1440 L{x+92},1480 L{x+92},1960 L{x},1960 Z", "#7e7260", 5)))
    b.append(inked(P("M-40,1560 L1120,1560 L1120,1610 L-40,1610 Z", "#6a604e", 4) + P("M-40,1780 L1120,1780 L1120,1830 L-40,1830 Z", "#6a604e", 4)))
    b.append(note(800, 290, "(the hat is a disguise)", 44, NOTE, 6))
    return finish(b)

# =================================================================== l09 Jane brings a candle
def interior_hall(door_open=True):
    b = ['<rect width="1080" height="1920" fill="#3a2a1c"/>']
    for k in range(14):
        b.append(f'<rect x="{k*80}" y="0" width="40" height="1300" fill="#4a3624" opacity=".6"/>')
    b.append(P("M-20,1300 L1100,1300 L1100,1340 L-20,1340 Z", "#2a1c12", 4))
    b.append('<rect x="-20" y="1340" width="1120" height="600" fill="#24180e"/>')
    for k in range(10):
        b.append(L(f"M{-20 + k*120},1340 L{-200 + k*160},1940", "#170e08", 4))
    b.append(P("M600,500 L760,500 L760,700 L600,700 Z", "#c9a04a", 5) + P("M618,518 L742,518 L742,682 L618,682 Z", "#5a4a3a", 3))
    b.append(L("M640,650 Q680,560 720,650", "#3a2a1a", 6))
    return b

def candle():
    b = ['<rect width="1080" height="1920" fill="#0c0d12"/>']
    b.append(bricks(-20, 200, 1100, 1640, "#3a2e28", "#221a16", 90, 46))
    b.append(P("M220,300 L860,300 L860,1680 L220,1680 Z", "#1a120c", 8))
    inner = ['<rect x="240" y="320" width="600" height="1360" fill="#4a3624"/>']
    for k in range(8):
        inner.append(f'<rect x="{240 + k*80}" y="320" width="40" height="1000" fill="#5a4230" opacity=".7"/>')
    inner.append('<rect x="240" y="1320" width="600" height="360" fill="#2a1c12"/>')
    inner.append(P("M560,560 L720,560 L720,760 L560,760 Z", "#c9a04a", 5) + P("M578,578 L702,578 L702,742 L578,742 Z", "#6a5a48", 3))
    b.append("".join(inner))
    b.append(place(inked(J.jane(False, True, mouth="smile")), 500, 1700, 1.45, 540, 1500))
    cx, cy = 500 + 1.45 * 190, 1700 - 1.45 * 642
    b.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="520" fill="url(#lampWarm)" style="mix-blend-mode:screen"/>')
    b.append(f'<circle class="cglow" cx="{cx:.0f}" cy="{cy:.0f}" r="90" fill="#ffe6a8" opacity=".35" filter="url(#b24)"/>')
    # something waiting just outside the frame
    b.append('<rect x="860" y="0" width="240" height="1920" fill="#000" opacity=".55"/>')
    b.append(place(inked(J.claw_hand(0, 0, 90, 1.1)), 940, 880, 1.5))
    b.append(f'<path d="M965,600 L990,594 L986,606 Z M1025,600 L1000,594 L1004,606 Z" fill="#ff2a14" filter="url(#glow)"/>')
    b.append(note(560, 270, "the politest mistake in history", 46, NOTE, -3))
    return finish(b)

# =================================================================== l11 sister drags her inside
def sister():
    b = interior_hall()
    b.append('<rect x="830" y="140" width="260" height="1200" fill="#06080e"/>')
    b.append('<circle cx="990" cy="760" r="420" fill="url(#blueCast)" style="mix-blend-mode:screen"/>')
    b.append(P("M800,120 L860,120 L860,1340 L800,1340 Z", "#2a1a10", 6))
    b.append(place(inked(J.jane(True, False)), 640, 1700, 1.2, 540, 1500))
    b.append(place(inked(J.jane(False, False, dress=("#2c3a5e", "#1c2640"), mouth="shout", hair="#2a1a10", reach=True)), 230, 1700, 1.2, 540, 1500, r=-8))
    # torn shawl scrap in the claws at the door
    b.append(place(inked(J.claw_hand(0, 0, 70, 1.3)), 900, 840, 1.3))
    b.append(inked(P("M850,950 L930,930 L920,1010 L880,990 L860,1040 Z", "#8a3a2e", 4)))
    b.append(L("M760,900 L700,880 M760,960 L690,960 M760,1020 L700,1040", NOTE, 5))
    b.append(note(300, 520, "sisters > monsters", 58, NOTE, -6))
    b.append('<circle cx="400" cy="800" r="600" fill="url(#lampWarm)" style="mix-blend-mode:screen" opacity=".6"/>')
    return finish(b)

# =================================================================== l12 the Marquis of Waterford
def marquis():
    b = ['<rect width="1080" height="1920" fill="#1e2a22"/>']
    for r in range(12):
        for c in range(6):
            x, y = c * 200 + (100 if r % 2 else 0), r * 130
            b.append(f'<path d="M{x},{y-40} C{x+30},{y-10} {x+30},{y+10} {x},{y+40} C{x-30},{y+10} {x-30},{y-10} {x},{y-40} Z" fill="#2a3a30"/>')
    b.append(P("M140,180 L520,180 L520,560 L140,560 Z", "#c9a04a", 8) + P("M164,204 L496,204 L496,536 L164,536 Z", "#4a3a24", 4))
    b.append(P("M220,480 L260,360 L330,320 L420,330 L440,400 L400,480 Z", "#2a1a10", 3) + L("M260,480 L250,520 M400,480 L410,520", "#2a1a10", 8))
    b.append(T(330, 590, "LUCKY", 26, "#c9a04a"))
    b.append(P("M640,900 L1000,900 L1000,1500 L640,1500 Z", "#2a1a12", 6) + '<rect x="680" y="1180" width="280" height="300" fill="#e78a2a" opacity=".85"/>')
    b.append('<circle cx="820" cy="1380" r="380" fill="url(#lampWarm)" style="mix-blend-mode:screen"/>')
    b.append('<rect x="-20" y="1500" width="1120" height="440" fill="#3a1e14"/>')
    b.append(P("M-20,1500 L1100,1500 L1100,1520 L-20,1520 Z", "#24120a", 3))
    glass = (L("M150,-560 L150,-500", "#d8e4ea", 5) + P("M120,-600 C120,-560 180,-560 180,-600 Z", "#f0d070", 3) +
             f'<ellipse cx="150" cy="-498" rx="22" ry="6" fill="#d8e4ea" stroke="{OUT}" stroke-width="2.5"/>')
    brush = L("M-170,-200 L-210,-60", "#6a4a2a", 12) + P("M-222,-60 L-196,-60 L-200,-20 L-218,-20 Z", "#b01818", 3)
    m = man(coat="#1c2430", coat_s="#11161e", vest="#9e161c", face="smug", side=True, hair="#7a4a22",
            ra=[(56, -440, 32), (120, -500, 26), (150, -560, 22)], la=[(-56, -440, 32), (-130, -320, 26), (-170, -210, 22)], held=glass + brush)
    b.append(place(inked(m), 500, 1640, 1.55))
    b.append(inked(P("M760,1760 L860,1710 L900,1800 L800,1850 Z", "#8a8a8a", 4) + F("M780,1810 C700,1870 560,1890 440,1870 C520,1840 640,1810 780,1800 Z", "#b01818")))
    b.append(note(540, 300, "", 40))
    b.append(note(790, 580, "fun fact: he literally", 46, NOTE, 4) + note(790, 632, "painted a town red", 46, "#ff8a6a", 4))
    return finish(b)

# =================================================================== l13 newspaper: case closed
def newspaper():
    b = ['<rect width="1080" height="1920" fill="#3a2414"/>']
    for k in range(12):
        b.append(L(f"M-20,{k*170+rng.uniform(-20,20):.0f} C300,{k*170+40:.0f} 700,{k*170-30:.0f} 1100,{k*170+20:.0f}", "#2a180c", 4))
    g = []
    g.append(P("M80,200 L1000,200 L1000,1640 L80,1640 Z", "#e6dcc4", 6))
    g.append(text(540, 330, "", 10, "#000"))
    g.append(T(540, 330, "The Penny Dreadful", 92, "#1a120c", "Fraktur"))
    g.append(L("M120,360 L960,360 M120,372 L960,372", "#1a120c", 4))
    g.append(T(540, 406, "LONDON · 1838 · ONE PENNY · MOSTLY TRUE", 26, "#1a120c"))
    g.append(L("M120,428 L960,428", "#1a120c", 4))
    g.append(text(540, 560, "JACK UNMASKED?", 120, "#1a120c"))
    g.append(T(540, 630, "Rich toff suspected. Everyone relieved.", 34, "#3a2a1a"))
    g.append(P("M140,680 L560,680 L560,1110 L140,1110 Z", "#d8ccb0", 4))
    g.append('<clipPath id="eng"><rect x="142" y="682" width="416" height="426"/></clipPath>')
    g.append(f'<g clip-path="url(#eng)" filter="grayscale(1)"><rect x="140" y="680" width="420" height="430" fill="#cfc2a4"/>'
             f'{place(man(face="smug", side=True, hair="#4a3a2a", vest="#6a5a4a"), 350, 1720, 1.65)}</g>')
    g.append(T(350, 1150, "The Marquis, looking guilty", 22, "#3a2a1a"))
    for col in (600, 790):
        for k in range(22):
            ww = 160 if k % 7 != 6 else 90
            g.append(L(f"M{col},{700 + k*36} L{col+ww},{700 + k*36}", "#8a7e68", 7))
    for col in (140, 420, 700):
        for k in range(10):
            g.append(L(f"M{col},{1200 + k*36} L{col+240 - (60 if k % 5 == 4 else 0)},{1200 + k*36}", "#8a7e68", 7))
    b.append(f'<g transform="translate(540,170) scale(.74) translate(-540,-200) rotate(-3 540 920)">{"".join(g)}</g>')
    b.append('<circle cx="860" cy="1620" r="130" fill="none" stroke="#6a4a22" stroke-width="12" opacity=".35" filter="url(#b3)"/>')
    stamp = (f'<rect x="-330" y="-90" width="660" height="180" rx="16" fill="none" stroke="#b01818" stroke-width="16"/>'
             f'<rect x="-306" y="-66" width="612" height="132" rx="8" fill="none" stroke="#b01818" stroke-width="5"/>'
             + text(0, 48, "CASE CLOSED", 128, "#b01818"))
    b.append(f'<g transform="translate(600,900) rotate(-14) scale(.8)" opacity=".9" filter="url(#ink)">{stamp}</g>')
    b.append(f'<circle cx="540" cy="900" r="700" fill="url(#lampWarm)" style="mix-blend-mode:screen" opacity=".45"/>')
    return finish(b, .6)

# =================================================================== l14 the Marquis died in 1859
def grave():
    b = [night_sky((780, 330), 80), '<rect x="-20" y="1000" width="1120" height="940" fill="#1e221e"/>']
    i0 = len(b)
    tree = "M120,1500 L130,900 C140,800 100,740 140,660 M130,980 C200,920 240,900 280,840 M132,1060 C80,1000 40,960 20,900 M140,760 C190,700 210,680 240,640"
    b.append(L(tree, OUT, 30) + L(tree, "#1e1a18", 18))
    for x, h in ((820, 150), (930, 110), (700, 90), (1010, 170)):
        b.append(P(f"M{x-8},{1280-h} L{x+8},{1280-h} L{x+8},1280 L{x-8},1280 Z M{x-34},{1280-h+36} L{x+34},{1280-h+36} L{x+34},{1280-h+52} L{x-34},{1280-h+52} Z", "#141620", 3))
    b.append('<path d="M-20,1300 C300,1240 700,1260 1100,1290 L1100,1940 L-20,1940 Z" fill="#1e221e"/>')
    b.append('<ellipse cx="540" cy="1520" rx="420" ry="70" fill="#2a2a22" stroke="#141410" stroke-width="5"/>')
    stone = []
    stone.append(P("M300,1500 L300,820 C300,660 780,660 780,820 L780,1500 Z", "#7a7a74", 7))
    stone.append(F("M640,700 C730,730 780,780 780,820 L780,1500 L700,1500 C720,1200 720,900 640,700 Z", "#000", 'opacity=".25"'))
    for k in range(10):
        stone.append(f'<ellipse cx="{rng.uniform(320,760):.0f}" cy="{rng.uniform(1300,1490):.0f}" rx="{rng.uniform(14,40):.0f}" ry="{rng.uniform(8,18):.0f}" fill="#4a5a34" opacity=".7"/>')
    stone.append(L("M340,1000 L380,1040 L360,1090", "#4a4a46", 3))
    for i, (s_, sz) in enumerate([("HERE LIES", 30), ("HENRY", 52), ("3RD MARQUESS", 34), ("OF WATERFORD", 34), ("1811 — 1859", 40)]):
        stone.append(T(540, 860 + i * 62 + (14 if i else 0), s_, sz, "#2e2e2a"))
    stone.append(T(540, 1220, "R.I.P.", 36, "#2e2e2a"))
    b.append(inked("".join(stone)))
    b.append(place(inked(P("M-36,-80 L36,-80 L34,0 L-34,0 Z", "#141218", 4) + P("M-34,-18 L34,-18 L34,-4 L-34,-4 Z", "#3a2418", 2.5)
                         + P("M-58,0 C-58,12 58,12 58,0 C58,-10 -58,-10 -58,0 Z", "#141218", 4)), 440, 742, 1.3, r=-14))
    crow = (P("M0,0 C20,-30 60,-34 80,-20 L110,-26 L84,-8 C80,20 50,40 10,40 L-40,60 L-10,30 Z", "#121214", 4)
            + f'<circle cx="74" cy="-18" r="4" fill="#ffcf70"/>')
    b.append(place(inked(crow), 640, 680, 1.2))
    b[i0:] = ['<g transform="translate(0,-230)">' + "".join(b[i0:]) + '</g>']
    b.append(note(540, 1640, "cause of death: horse.", 54, NOTE, -4))
    b.append(fog(1060, 500, .45))
    return finish(b)

# =================================================================== l15 1877: soldiers shoot at him
def soldiers_bg():
    b = [night_sky((240, 300), 60)]
    for k in range(6):
        x = 60 + k * 190
        b.append(f'<polygon points="{x},1260 {x+80},1140 {x+160},1260" fill="#1c1e22" stroke="#0a0a0c" stroke-width="4"/>')
    b.append('<rect x="-20" y="1260" width="1120" height="680" fill="#26241e"/>')
    b.append(P("M840,900 L1000,900 L1000,1400 L840,1400 Z", "#2a2a2e", 6) + P("M820,880 L920,820 L1020,880 Z", "#1a1a1e", 5))
    for k in range(6):
        b.append(L(f"M{846},{920+k*80} L{994},{920+k*80}", "#e8e4dc", 10, 'opacity=".25"'))
    b.append(T(920, 1440, "ALDERSHOT · 1877", 30, NOTE))
    s1 = man(coat="#a3242a", coat_s="#7a161c", trousers="#1a1a24", hat="shako", face="angry", belts=True, vest=None,
             la=[(-56, -440, 32), (40, -500, 26), (150, -580, 22)], ra=[(56, -440, 32), (110, -520, 26), (210, -620, 22)],
             held=rifle(-20, -400, 320, -720))
    b.append(place(inked(s1), 250, 1760, 1.05))
    s2 = man(coat="#a3242a", coat_s="#7a161c", trousers="#1a1a24", hat="shako", face="shock", belts=True, vest=None,
             la=[(-56, -440, 32), (20, -520, 26), (100, -600, 22)], ra=[(56, -440, 32), (100, -560, 26), (160, -650, 22)],
             held=rifle(-30, -420, 240, -800))
    b.append(place(inked(s2), 640, 1820, .95))
    def star(cx, cy, r):
        p = [(cx + (r if k % 2 == 0 else r * .38) * math.cos(math.pi * k / 7), cy + (r if k % 2 == 0 else r * .38) * math.sin(math.pi * k / 7)) for k in range(14)]
        return (f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r*1.6:.0f}" fill="#ffb040" opacity=".35" filter="url(#b24)"/>'
                f'<polygon points="{pts(p)}" fill="#ffe08a" stroke="#ff8a2a" stroke-width="5" filter="url(#glow)"/>')
    b.append(star(250 + 1.05*330, 1760 - 1.05*730, 80) + star(640 + .95*250, 1820 - .95*812, 70))
    b.append(fog(1350, 500, .3))
    return finish(b)

def soldiers_jack():
    j = place(inked(J.jack_leap()), 720, 560, .95, 520, 1050, -10)
    return layer(j + floating(860, 420, "PING!", 60, "#ffe7a0", 12) + floating(560, 380, "PING!", 46, "#ffe7a0", -10))

# =================================================================== l16 1904: Liverpool rooftops
def liverpool_bg():
    b = [night_sky((900, 280), 58)]
    b.append(skyline(1000, "#161a26", 11, (80, 220)))
    # terraced row
    b.append(bricks(-20, 1000, 1100, 1700, "#4a3228", "#2a1c16", 80, 40))
    b.append(P("M-20,900 L1100,900 L1100,1000 L-20,1000 Z", "#2a2c34", 5))
    for k in range(8):
        b.append(L(f"M{k*150},900 L{k*150 - 20},1000", "#1a1c22", 3))
    for x in (120, 520, 900):
        b.append(P(f"M{x-40},760 L{x+40},760 L{x+40},900 L{x-40},900 Z", "#5a3a2a", 5))
        for k in range(3):
            b.append(P(f"M{x-34+k*24},730 L{x-18+k*24},730 L{x-18+k*24},762 L{x-34+k*24},762 Z", "#8a4a2a", 3))
    for r in range(2):
        for c in range(5):
            x, y = 40 + c * 210, 1080 + r * 260
            b.append(P(f"M{x},{y} L{x+120},{y} L{x+120},{y+170} L{x},{y+170} Z", "#141012", 5))
            b.append(f'<rect x="{x+6}" y="{y+6}" width="108" height="158" fill="#e7a24a" opacity="{rng.choice((.2,.7,.75))}"/>')
            b.append(L(f"M{x+60},{y} L{x+60},{y+170} M{x},{y+85} L{x+120},{y+85}", "#141012", 6))
    b.append(P("M330,1440 L750,1440 L750,1510 L330,1510 Z", "#1c2e44", 4) + T(540, 1488, "WILLIAM HENRY ST.", 34, "#efe9dc"))
    b.append(cobbles(1700, "#221e1a"))
    b.append(crowd(-40, 1120, 1780, 10, 8, "#0c0a0c", .6, 1.0))
    b.append(T(540, 650, "", 10, "#000"))
    b.append(note(790, 690, "LIVERPOOL, 1904", 56, NOTE, -4))
    return finish(b)

def liverpool_jack():
    return layer(place(inked(J.jack_leap()), 540, 640, .8, 520, 1050, -4))

# =================================================================== l17 who's wearing the suit?
def suit_bg():
    b = ['<rect width="1080" height="1920" fill="#1a1410"/>']
    b.append('<rect x="-20" y="1500" width="1120" height="440" fill="#120e0a"/>')
    for k in range(9):
        b.append(L(f"M{-20+k*140},1500 L{-160+k*170},1940", "#0a0806", 4))
    b.append(L("M540,0 L540,220", "#111", 4))
    b.append(P("M510,220 L570,220 L580,270 L500,270 Z", "#2a2a2a", 3) + '<ellipse cx="540" cy="290" rx="22" ry="28" fill="#ffe2a8" filter="url(#glow)"/>')
    b.append('<circle cx="540" cy="300" r="700" fill="url(#lampWarm)" style="mix-blend-mode:screen"/>')
    b.append(f'<polygon points="{pts([(500, 290), (580, 290), (900, 1600), (180, 1600)])}" fill="url(#warmCone)" filter="url(#b24)" style="mix-blend-mode:screen"/>')
    return b

def suit():
    b = suit_bg()
    m = []
    m.append(P("M530,1200 L550,1200 L556,1480 L524,1480 Z", "#3a2a1c", 4) + P("M440,1500 L640,1500 L620,1470 L460,1470 Z", "#3a2a1c", 4))
    m.append(P("M480,1060 C470,1180 610,1180 600,1060 L620,980 C600,950 480,950 460,980 Z", J.OIL, 5))
    m.append(P("M470,700 C440,820 450,960 480,1060 L600,1060 C630,960 640,820 610,700 C580,680 500,680 470,700 Z", J.OIL, 5))
    m.append(F("M570,690 C600,700 612,704 610,700 C640,820 630,960 600,1060 L570,1060 C590,960 600,820 570,690 Z", J.OILS))
    for y in (780, 860, 940):
        m.append(L(f"M480,{y} Q540,{y+12} 600,{y}", J.OILS, 2.5))
    m.append(P("M430,700 C380,800 360,1000 350,1240 L400,1220 L420,1260 L460,1220 L470,1000 C470,880 480,780 490,700 Z", J.CLK, 5))
    m.append(P("M650,700 C700,800 720,1000 730,1240 L680,1220 L660,1260 L620,1220 L610,1000 C610,880 600,780 590,700 Z", J.CLK, 5))
    m.append(P("M520,640 L560,640 L560,700 L520,700 Z", "#3a2a1c", 4))
    m.append(place(P("M-70,-18 C-70,-118 70,-118 70,-18 L78,-8 L-78,-8 Z", J.STEEL, 5) + P("M-10,-112 L0,-150 L10,-112 Z", J.STEELS, 3.5)
                   + P("M-80,-16 L80,-16 L80,-2 L-80,-2 Z", "#5d636c", 3.5), 540, 650, 1.0))
    for x in (400, 700):
        m.append(J.boot(x, 1500, 1 if x > 540 else -1) + J.spring(x - 6, 1508, 1540, 12, 4))
    m.append(L("M600,760 L680,820", "#c9a04a", 3) + P("M650,816 L830,816 L830,890 L650,890 Z", "#efe6d0", 3))
    m.append(T(740, 864, "OWNER: ???", 28, "#2a1a10"))
    b.append(f'<g transform="translate(0,-280)">{inked("".join(m))}</g>')
    b.append(note(540, 1600, "it's not empty, is it", 54, NOTE, -3))
    return finish(b)

def suit_shadow():
    sh = (f'<g opacity=".75"><path d="M770,520 C700,560 690,700 700,900 C640,980 620,1100 600,1300 L980,1300 C960,1100 930,980 880,900 '
          f'C890,700 860,560 790,520 Z" fill="#050302" filter="url(#b3)"/>'
          f'<path d="M780,420 L790,380 L800,420 C850,430 860,500 850,540 L740,540 C730,500 740,430 780,420 Z" fill="#050302" filter="url(#b3)"/>'
          f'<path d="M700,900 C640,860 600,800 560,720 L540,690 M880,900 C940,860 980,800 1010,720" stroke="#050302" stroke-width="40" fill="none" filter="url(#b3)"/></g>'
          f'<path d="M760,490 L782,496 L778,504 Z M820,490 L798,496 L802,504 Z" fill="#ff2a14" filter="url(#glow)"/>')
    return layer(f'<g transform="translate(0,-280)">{sh}</g>')

# =================================================================== l18 knock knock
def door():
    b = ['<rect width="1080" height="1920" fill="#1e140c"/>']
    i0 = len(b)
    b.append('<polygon points="0,0 360,560 360,1440 0,1920" fill="#2e2016"/>')
    b.append('<polygon points="1080,0 720,560 720,1440 1080,1920" fill="#261a12"/>')
    b.append('<polygon points="0,0 1080,0 720,560 360,560" fill="#1a120c"/>')
    b.append('<polygon points="0,1920 1080,1920 720,1440 360,1440" fill="#1e140c"/>')
    for k in range(1, 9):
        b.append(L(f"M{360 + k*40},1440 L{k*135},1920", "#120c08", 4))
    for k in range(1, 7):
        y = 560 - 560 * (k / 7) ** 1.4
        b.append(L(f"M0,{1920 - (1920-1440)*0} L0,0", "#000", 1))
    for x0, side in ((0, 1), (1080, -1)):
        for k in range(5):
            u = k / 5
            x = x0 + side * 360 * u
            b.append(L(f"M{x:.0f},{560*u:.0f} L{x:.0f},{1920 - 480*u:.0f}", "#3a2a1c", 3, 'opacity=".6"'))
    b.append(P("M400,620 L680,620 L680,1440 L400,1440 Z", "#3a2416", 7))
    for y0 in (660, 1060):
        b.append(P(f"M430,{y0} L650,{y0} L650,{y0+340} L430,{y0+340} Z", "#2e1c10", 4))
    b.append(f'<circle cx="640" cy="1040" r="14" fill="#c9a04a" stroke="{OUT}" stroke-width="4"/>')
    b.append('<rect x="404" y="1428" width="272" height="10" fill="#9ad8ff" opacity=".9" filter="url(#glow)"/>')
    b.append('<rect x="470" y="1428" width="40" height="10" fill="#000"/><rect x="570" y="1428" width="40" height="10" fill="#000"/>')
    b.append('<polygon points="404,1438 676,1438 820,1700 260,1700" fill="#9ad8ff" opacity=".12" filter="url(#b10)"/>')
    # table + oil lamp
    b.append(P("M80,1240 L320,1240 L320,1270 L80,1270 Z", "#3a2416", 5) + L("M100,1270 L100,1600 M300,1270 L300,1600", "#3a2416", 14))
    b.append(P("M170,1240 L230,1240 L220,1180 L180,1180 Z", "#c9a04a", 4) + P("M180,1180 C160,1100 240,1100 220,1180 Z", "#ffe6a8", 3, 'opacity=".8"'))
    b.append('<circle cx="200" cy="1140" r="380" fill="url(#lampWarm)" style="mix-blend-mode:screen"/>')
    b.append('<g class="knocks">' + floating(250, 820, "KNOCK.", 84, "#efe6d0", -10) + floating(830, 900, "KNOCK.", 84, "#efe6d0", 8)
             + floating(540, 560, "KNOCK.", 96, "#ff7a4a", -3) + '</g>')
    b[i0:] = ['<g transform="translate(0,-220)">' + "".join(b[i0:]) + '</g>']
    for k in range(1, 9):
        b.append(L(f"M{k*135},1700 L{k*135 + (k-4.5)*30:.0f},1920", "#120c08", 4))
    return finish(b)

# =================================================================== l19 keyhole
def keyhole_bg():
    b = ['<rect width="1080" height="1920" fill="#2a1a10"/>']
    for k in range(7):
        x = k * 160
        b.append(f'<rect x="{x}" y="0" width="158" height="1920" fill="#000" opacity="{rng.uniform(0,.25):.2f}"/>')
        b.append(L(f"M{x},0 L{x},1920", "#140c06", 6))
        for j in range(5):
            yy = rng.uniform(0, 1900)
            b.append(L(f"M{x+20},{yy:.0f} C{x+50},{yy+100:.0f} {x+90},{yy+60:.0f} {x+140},{yy+200:.0f}", "#1e1208", 3))
    esc = (P("M540,520 C680,520 720,620 720,760 L720,1160 C720,1300 640,1360 540,1360 C440,1360 360,1300 360,1160 L360,760 C360,620 400,520 540,520 Z", "#b88a3a", 7)
           + F("M620,540 C690,570 720,650 720,760 L720,1160 C720,1280 660,1340 600,1356 C660,1260 670,700 620,540 Z", "#7a5a22")
           + F("M410,620 C430,580 470,560 500,556 C460,600 440,700 436,800 Z", "#f0d08a", 'opacity=".6"'))
    for y in (590, 1290):
        esc += f'<circle cx="540" cy="{y}" r="14" fill="#7a5a22" stroke="{OUT}" stroke-width="3"/>'
    esc += P("M540,780 C600,780 620,820 620,860 C620,900 596,930 572,944 L600,1140 L480,1140 L508,944 C484,930 460,900 460,860 C460,820 480,780 540,780 Z", "#030202", 5)
    b.append(f'<g transform="translate(0,-250)">{inked(esc)}</g>')
    b.append('<circle cx="540" cy="690" r="560" fill="url(#lampWarm)" style="mix-blend-mode:screen" opacity=".5"/>')
    return finish(b)

def keyhole_eye():
    s = ('<defs><clipPath id="kh"><path d="M540,780 C600,780 620,820 620,860 C620,900 596,930 572,944 L600,1140 L480,1140 L508,944 C484,930 460,900 460,860 C460,820 480,780 540,780 Z"/></clipPath></defs>'
         '<g clip-path="url(#kh)"><rect x="440" y="760" width="200" height="400" fill="#1a0604"/>'
         '<ellipse cx="540" cy="866" rx="70" ry="40" fill="#e8dcc8"/>'
         '<circle cx="540" cy="866" r="34" fill="#ff2a14" filter="url(#glow)"/><circle cx="540" cy="866" r="14" fill="#100404"/>'
         '<circle cx="530" cy="856" r="5" fill="#fff"/>'
         f'<path d="M460,836 Q540,800 620,836" stroke="{OUT}" stroke-width="10" fill="none"/></g>'
         '<circle cx="540" cy="866" r="120" fill="#ff2a14" opacity=".35" filter="url(#b24)"/>')
    return layer(f'<g transform="translate(0,-250)">{s}</g>')

if __name__ == "__main__":
    names = ["london_bg", "london_jack", "portrait", "bluefire", "mayor", "gate", "gate_close", "candle", "sister", "marquis",
             "newspaper", "grave", "soldiers_bg", "soldiers_jack", "liverpool_bg", "liverpool_jack", "suit", "suit_shadow",
             "door", "keyhole_bg", "keyhole_eye"]
    which = sys.argv[1:] or names
    for k in which:
        open(f"art/{k}.svg", "w").write(globals()[k]())
        print("wrote", k)
