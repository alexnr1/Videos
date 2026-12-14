#!/usr/bin/env python3
"""ep05 BLACK SHUCK (survival format) scenes -> art/*.svg.
First-person 3 AM POV on a foggy English country road. Each scene is a still background plus small moving
layers (eyes, fog, breath, rain, bolt, pendulum...) that the page animates: the 'living illustration' rule.
Caption band: art y ~1330-1470 kept clear of eyes and faces; top band y 200-470 holds the hook / rule banners."""
import math, random, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.chdir(HERE)
from scenes3 import svg, inked, paper, vig, W, H, note, T, place, layer, finish
from lineup2 import P, F, L, tlimb, OUT, pts
from swscenes import silh, stars, moon, motes, fogfx

RED, RED2, HOT = "#ff3a10", "#ff5a1a", "#ffe2a8"
NIGHT = "#0a0d14"
K, KS = "#141117", "#07060a"          # Black Shuck fur
VP = (540, 900)                      # road vanishing point

# =================================================================== shared pieces
def coal_eye(x, y, r, flame=True):
    """a burning-coal eye: wide halo, ember ring, white-hot core."""
    o = [f'<circle cx="{x}" cy="{y}" r="{r*3.4:.0f}" fill="#ff2a08" opacity=".22" filter="url(#b24)"/>',
         f'<circle cx="{x}" cy="{y}" r="{r*1.7:.0f}" fill="{RED}" opacity=".55" filter="url(#b10)"/>',
         f'<circle cx="{x}" cy="{y}" r="{r:.0f}" fill="{RED2}" filter="url(#glow)"/>',
         f'<circle cx="{x}" cy="{y}" r="{r*.62:.0f}" fill="#ff9a3a"/>',
         f'<circle cx="{x}" cy="{y}" r="{r*.3:.0f}" fill="{HOT}"/>']
    if flame:
        o.append(f'<path d="M{x-r*.7:.0f},{y-r*.6:.0f} C{x-r*.5:.0f},{y-r*1.6:.0f} {x+r*.1:.0f},{y-r*1.3:.0f} {x:.0f},{y-r*2.2:.0f} '
                 f'C{x+r*.4:.0f},{y-r*1.4:.0f} {x+r*.8:.0f},{y-r*1.5:.0f} {x+r*.7:.0f},{y-r*.6:.0f} Z" fill="{RED}" opacity=".45" filter="url(#b3)"/>')
    return "".join(o)

def eye_pair(x, y, gap, r, flame=True):
    return coal_eye(x - gap / 2, y, r, flame) + coal_eye(x + gap / 2, y, r, flame)

def sky(top="#06080e", bot="#1a2232", y1=920, gid="sk"):
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bot}"/></linearGradient></defs><rect width="1080" height="{y1}" fill="url(#{gid})"/>')

def clouds(seed=3, y0=80, y1=700, n=14, col="#1c2230", op=.8):
    r = random.Random(seed)
    o = []
    for _ in range(n):
        x, y = r.uniform(-100, 1180), r.uniform(y0, y1)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(160,340):.0f}" ry="{r.uniform(30,70):.0f}" fill="{col}" opacity="{op}" filter="url(#b10)"/>')
    return "".join(o)

def mist(y, h, op=.5, col="#9aa6b8", seed=1, n=9, blur="b24"):
    r = random.Random(seed)
    o = []
    for k in range(n):
        x = -100 + k * 1300 / n + r.uniform(-60, 60)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y + r.uniform(-h*.3, h*.3):.0f}" rx="{r.uniform(180,320):.0f}" ry="{h*r.uniform(.35,.6):.0f}" '
                 f'fill="{col}" opacity="{op*r.uniform(.5,1):.2f}" filter="url(#{blur})"/>')
    return "".join(o)

def hw(y):
    """road half-width at screen height y (perspective to VP)."""
    return 30 + (y - VP[1]) / (1920 - VP[1]) * 640

def road(col="#1c1c20", line="#d8d4c8", wet=True):
    o = [f'<polygon points="{pts([(VP[0]-30, VP[1]), (VP[0]+30, VP[1]), (VP[0]+hw(1960), 1960), (VP[0]-hw(1960), 1960)])}" fill="{col}"/>']
    # tarmac speckle + the centre line dashes, shrinking into the fog
    r = random.Random(5)
    for _ in range(260):
        y = r.uniform(VP[1] + 20, 1920); x = VP[0] + r.uniform(-1, 1) * hw(y) * .95
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{1 + (y-900)/500:.1f}" fill="#2c2c32" opacity=".7"/>')
    z = 0.0
    while z < 1:
        ya, yb = VP[1] + 1020 * z ** 2, VP[1] + 1020 * (z + .07) ** 2
        wa, wb = 2 + 16 * z, 2 + 16 * (z + .07)
        o.append(f'<polygon points="{pts([(540-wa, ya), (540+wa, ya), (540+wb, yb), (540-wb, yb)])}" fill="{line}" opacity=".75"/>')
        z += .14
    if wet:
        o.append(f'<polygon points="{pts([(540, 930), (560, 930), (640, 1920), (440, 1920)])}" fill="#8aa0c0" opacity=".06" filter="url(#b10)"/>')
    return "".join(o)

def hedge_side(side, col="#0c100c", hi="#16201a", seed=1, y0=None, top=None):
    """a hedgerow along one side of the road, made of overlapping leafy blobs in perspective."""
    r = random.Random(seed)
    o = []
    y = VP[1] + 6
    while y < 2000:
        h = 40 + (y - VP[1]) / 1020 * 1100 if top is None else top(y)
        x = VP[0] + side * (hw(y) + h * .32)
        rr = h * .42
        for k in range(3):
            o.append(f'<circle cx="{x + r.uniform(-rr*.3, rr*.3):.0f}" cy="{y - h*.5 + r.uniform(-rr*.4, rr*.4):.0f}" r="{rr*r.uniform(.7,1.1):.0f}" fill="{col}"/>')
        for k in range(int(4 + h / 60)):   # leaf glints
            a = r.uniform(0, 6.28)
            o.append(f'<circle cx="{x + math.cos(a)*rr*.9:.0f}" cy="{y - h*.5 + math.sin(a)*rr*.9:.0f}" r="{max(2, rr*.07):.0f}" fill="{hi}" opacity=".7"/>')
        y += max(8, h * .2)
    return "".join(o)

def fingerpost(x, y, s=1.0):
    o = [L(f"M{x},{y} L{x+4*s:.0f},{y-420*s:.0f}", OUT, 22 * s) + L(f"M{x},{y} L{x+4*s:.0f},{y-420*s:.0f}", "#5a4a3a", 14 * s)]
    for (dy, txt, d) in ((-400, "BUNGAY 2", -1), (-330, "BLYTHBURGH 9", 1)):
        x0 = x + 4 * s
        xa = x0 + d * 230 * s
        o.append(P(f"M{x0:.0f},{y+dy*s-22*s:.0f} L{xa:.0f},{y+dy*s-22*s:.0f} L{xa+d*24*s:.0f},{y+dy*s:.0f} L{xa:.0f},{y+dy*s+22*s:.0f} L{x0:.0f},{y+dy*s+22*s:.0f} Z", "#d8d0bc", 4 * s))
        o.append(T(x0 + d * 118 * s, y + dy * s + 9 * s, txt, 30 * s, "#2a2018", "Special Elite"))
    return "".join(o)

def shuck_front(mouth="closed", eyes=False, body=True):
    """Black Shuck facing you: centred x 540, paws on y 1490 (vault proportions, shaggier)."""
    r = random.Random(7)
    s = []
    def fur(cx, cy, rx, ry, n, amp, a0=0, a1=360):
        p = []
        for k in range(n + 1):
            a = math.radians(a0 + (a1 - a0) * k / n)
            rr = 1 + (amp if k % 2 else -amp * .3) * r.uniform(.6, 1.2)
            p.append((cx + math.cos(a) * rx * rr, cy + math.sin(a) * ry * rr))
        return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in p) + " Z"
    if body:
        s.append(P(fur(540, 1395, 170, 120, 36, .14), K, 5))                      # haunches
        s.append(P(fur(540, 1210, 126, 160, 36, .16), K, 5))                      # chest
        for sx in (-1, 1):
            s.append(tlimb([(540 + sx * 60, 1260, 46), (540 + sx * 56, 1420, 34), (540 + sx * 58, 1488, 32)], K, KS))
            for k in range(3):
                s.append(L(f"M{540+sx*58-13+k*13},1494 l{sx*2},16", "#cfc8bc", 4))
    s.append(P(fur(540, 1135, 120, 70, 30, .22, 180, 360), K, 4))                 # shaggy ruff
    for sx in (-1, 1):   # ears
        s.append(P(f"M{540+sx*60},950 L{540+sx*104},836 L{540+sx*112},968 Z", K, 4.5))
        s.append(F(f"M{540+sx*72},940 L{540+sx*102},862 L{540+sx*104},950 Z", "#2a1a1e"))
    s.append(P(fur(540, 1000, 112, 92, 30, .12), K, 5))                            # head
    s.append(P("M488,1020 C494,988 586,988 592,1020 C598,1074 572,1100 540,1102 C508,1100 482,1074 488,1020 Z", "#0e0c10", 4))   # muzzle
    s.append(f'<ellipse cx="540" cy="1032" rx="21" ry="14" fill="#2a2630" stroke="{OUT}" stroke-width="3"/>')
    for sx in (-1, 1):   # brow ridges
        s.append(L(f"M{540+sx*20},948 Q{540+sx*50},934 {540+sx*80},956", "#2c2630", 7))
    if mouth == "snarl":
        s.append(P("M500,1058 C520,1090 560,1090 580,1058 L572,1108 C552,1122 528,1122 508,1108 Z", "#3a0806", 3))
        for k in range(6):
            s.append(F(f"M{504+k*12},1060 l5,17 l5,-17 Z", "#efe6d4"))
    else:
        s.append(P("M506,1062 C520,1080 560,1080 574,1062 L566,1090 C550,1100 530,1100 514,1090 Z", "#3a0a08", 3))
        for k in range(5):
            s.append(F(f"M{510+k*13},1064 l5,14 l5,-14 Z", "#efe6d4"))
    s.append(L("M528,1096 C528,1120 532,1140 530,1166", "#cfd8e0", 3, 'opacity=".6"'))   # drool
    if eyes:
        s.append(eye_pair(540, 970, 100, 19))
    return "\n".join(s)

SHUCK_EYES = (540, 970, 100)        # centre / gap of the eyes in shuck_front() coordinates

def shuck_side(col=K):
    """Black Shuck walking, side view facing right; paws on y=0, ~620 long, ~400 tall."""
    o = []
    o.append(P("M-250,-250 C-310,-280 -360,-330 -380,-300 C-350,-290 -320,-240 -260,-210 Z", col, 4))               # tail
    o.append(P("M-270,-300 C-240,-360 120,-370 190,-310 C230,-270 220,-200 160,-180 L-230,-180 C-280,-190 -300,-250 -270,-300 Z", col, 5))   # body
    r = random.Random(4)
    for k in range(16):   # shaggy belly + back fur
        x = -240 + k * 26
        o.append(F(f"M{x},-186 l{r.uniform(6,12):.0f},{r.uniform(18,30):.0f} l{r.uniform(6,12):.0f},-26 Z", col))
        o.append(F(f"M{x},-{350 - abs(k-8)*3} l{r.uniform(6,12):.0f},-{r.uniform(14,24):.0f} l{r.uniform(6,12):.0f},18 Z", col))
    for (x0, x1, back) in ((-220, -250, True), (-170, -150, False), (110, 90, True), (160, 190, False)):
        o.append(L(f"M{x0},-210 L{(x0+x1)/2:.0f},-110 L{x1},0", KS if back else col, 30 if back else 34))
        o.append(f'<ellipse cx="{x1+10}" cy="-4" rx="26" ry="10" fill="{KS if back else col}"/>')
    o.append(P("M150,-300 C190,-380 260,-400 300,-380 C340,-370 380,-340 400,-320 C410,-300 390,-280 350,-276 C320,-274 300,-270 280,-250 C250,-220 190,-230 160,-250 Z", col, 5))   # head + neck
    o.append(P("M252,-372 L262,-440 L298,-384 Z", col, 4))                                                                # ear
    o.append(f'<circle cx="410" cy="-322" r="9" fill="#2a2630"/>')
    o.append(coal_eye(318, -350, 9, False))
    o.append(P("M330,-290 C350,-282 380,-284 396,-296 L392,-280 C376,-268 346,-268 330,-280 Z", "#3a0806", 2))
    for k in range(3):
        o.append(F(f"M{340+k*14},-288 l4,10 l4,-10 Z", "#efe6d4"))
    return "".join(o)

def traveller(lantern=True):
    """a lone walker, side view facing right, feet on y=0, ~430 tall (dark coat, hat)."""
    C = "#1c1a22"
    o = [L("M-18,-200 L-36,-100 L-50,0", C, 26), L("M14,-200 L30,-100 L50,0", C, 26),
         P("M-46,-330 C-40,-380 40,-380 46,-330 L52,-190 L-52,-190 Z", C, 4),
         f'<circle cx="4" cy="-386" r="34" fill="#d8bfa0" stroke="{OUT}" stroke-width="4"/>',
         P("M-46,-404 L56,-404 L48,-426 C40,-450 -30,-450 -38,-426 Z", "#121016", 3),
         P("M-64,-404 L74,-404 L74,-392 L-64,-392 Z", "#121016", 3)]
    if lantern:
        o.append(L("M30,-300 L86,-230 L104,-190", C, 18))
        o.append(L("M104,-190 L104,-160", OUT, 4))
        o.append(f'<circle cx="104" cy="-134" r="90" fill="#ffc870" opacity=".3" filter="url(#b24)"/>')
        o.append(P("M88,-160 L120,-160 L124,-108 L84,-108 Z", "#ffd890", 4))
    return "".join(o)

def phone_hand(x, y, rot=-9, s=1.0, time="3:00"):
    """your hand holding a phone (lock screen), seen from your eyes; anchor = phone centre."""
    SK, SKS = "#d8b896", "#b0906e"
    o = [f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">',
         f'<circle cx="0" cy="0" r="300" fill="#a8c4ff" opacity=".12" filter="url(#b24)"/>',
         P("M-150,-250 C-150,-276 -126,-300 -100,-300 L100,-300 C126,-300 150,-276 150,-250 L150,300 L-150,300 Z", "#101014", 6),
         '<rect x="-132" y="-282" width="264" height="600" rx="22" fill="#1a2a48"/>',
         '<rect x="-132" y="-282" width="264" height="600" rx="22" fill="#6a8acc" opacity=".25"/>',
         T(0, -140, time, 110, "#f4f6ff", "Anton"), T(0, -78, "THURSDAY", 26, "#c8d4f4", "Special Elite"),
         f'<rect x="70" y="-270" width="44" height="18" rx="4" fill="none" stroke="#dfe6ff" stroke-width="3"/><rect x="74" y="-266" width="8" height="10" fill="#ff4a3a"/>',
         T(0, 40, "No Service", 28, "#dfe6ff", "Special Elite"),
         P("M-176,40 C-200,120 -190,260 -150,340 L80,360 L150,200 C120,170 110,120 150,90 L150,40 C110,20 -120,10 -176,40 Z", SK, 6),
         F("M-176,40 C-196,110 -190,200 -170,260 C-150,180 -150,100 -176,40 Z", SKS),
         P("M150,-40 C190,-50 214,-20 206,10 C200,34 170,40 150,34 Z", SK, 5),      # thumb
         P("M150,60 C196,54 214,86 204,112 C196,130 170,132 150,124 Z", SK, 5),
         '</g>']
    return "".join(o)

def leafy(x0, x1, y0, y1, seed, n=60):
    """a close hedge mass: dark leafy blobs with lit leaf edges."""
    r = random.Random(seed)
    o = []
    for _ in range(n):
        o.append(f'<circle cx="{r.uniform(x0, x1):.0f}" cy="{r.uniform(y0, y1):.0f}" r="{r.uniform(80, 150):.0f}" fill="{r.choice(["#0b0f0b", "#0d120e", "#091009"])}"/>')
    for _ in range(n * 3):
        x, y = r.uniform(x0 - 40, x1 + 40), r.uniform(y0 - 40, y1)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(8,16):.0f}" ry="{r.uniform(4,8):.0f}" fill="{r.choice(["#131e14", "#172216", "#101a12"])}" transform="rotate({r.uniform(0,180):.0f} {x:.0f} {y:.0f})"/>')
    return "".join(o)

def vapor(x, y, s=1.0, op=.35):
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{op}">'
            f'<ellipse cx="0" cy="0" rx="90" ry="40" fill="#dfe6f0" filter="url(#b24)"/>'
            f'<ellipse cx="70" cy="-30" rx="70" ry="30" fill="#dfe6f0" filter="url(#b24)"/></g>')

# =================================================================== HOOK 0-5 s: the road, eyes in the hedge
def hook():
    b = [sky(), clouds(3, 60, 760, 16, "#151a26", .9)]
    b.append(moon(780, 330, 46, "#c8d0dc") + clouds(9, 300, 380, 4, "#141824", .85))
    b.append(mist(VP[1] - 40, 140, .32, "#4a5466", 2))                  # fog bank on the horizon
    b.append(f'<rect x="0" y="{VP[1]-6}" width="1080" height="1100" fill="#0d1012"/>')     # fields
    b.append(road())
    b.append(hedge_side(-1, seed=2))
    b.append(hedge_side(1, "#0a0d0a", "#131a14", seed=3))
    b.append(f'<g opacity=".88">{fingerpost(880, 1240, .78)}</g>')
    b.append(mist(VP[1] + 30, 160, .28, "#6a7688", 4))
    b.append(mist(1250, 260, .08, "#8a96a8", 5, 7))
    b.append(phone_hand(800, 1760, -10, .92))
    return finish(b, .45)

def hook_eyes():   # watching from the left hedge, near the vanishing point (mode: eyes)
    return layer(f'<ellipse cx="372" cy="1010" rx="64" ry="34" fill="#020302" opacity=".85" filter="url(#b10)"/>' + eye_pair(372, 1008, 46, 11, False))

def fogroll():     # a band of fog rolling across (mode: fogd)
    return layer(mist(960, 200, .2, "#8a94a6", 11, 10) + mist(1500, 300, .08, "#8a94a6", 12, 8))

def hook2():
    b = [sky("#05070c", "#151b26", 1100), mist(800, 600, .4, "#3a4454", 6, 10)]
    b.append(f'<rect x="0" y="1100" width="1080" height="820" fill="#0b0d10"/>')
    b.append(f'<polygon points="{pts([(470, 1100), (610, 1100), (1100, 1960), (-20, 1960)])}" fill="#18181c"/>')
    b.append(f'<g opacity=".55" filter="url(#b3)">{place(shuck_front(), 540, 1180, .9, 540, 1490)}</g>')    # a shape in the fog
    b.append(mist(1000, 420, .35, "#5a6476", 7, 10))
    b.append(leafy(-60, 260, 300, 1960, 101) + leafy(860, 1180, 320, 1960, 102))     # the hedges right beside you
    return finish(b, .45)

def hook2_eyes():  # (mode: eyes)
    x, y, g = SHUCK_EYES
    # shuck_front() placed at (540,1180) scale .9 about (540,1490)
    return layer(eye_pair(540, 1180 + (y - 1490) * .9, g * .9, 19, True))

# =================================================================== l02 THAT is Black Shuck
def reveal():
    b = [sky("#05070c", "#18202c", 1000), clouds(5, 60, 600, 10, "#121622", .9), mist(960, 220, .32, "#3a4454", 13)]
    b.append(f'<rect x="0" y="{VP[1]+40}" width="1080" height="1000" fill="#0b0e10"/>')
    b.append(road())
    b.append(hedge_side(-1, seed=6)); b.append(hedge_side(1, "#0a0d0a", "#131a14", seed=7))
    b.append(f'<ellipse cx="540" cy="1590" rx="330" ry="50" fill="#000" opacity=".5" filter="url(#b10)"/>')
    b.append(place(inked(shuck_front("snarl")), 540, 1580, 1.5, 540, 1490))
    return finish(b, .45)

def reveal_eyes():
    x, y, g = SHUCK_EYES
    return layer(eye_pair(540, 1580 + (y - 1490) * 1.5, g * 1.5, 26, True))

def reveal_breath():   # (mode: breathe) vapour from the jaws
    return layer(vapor(500, 1580 + (1100 - 1490) * 1.5, 1.4, .3))

def fog_low():         # ground fog over the paws (mode: fogd)
    return layer(mist(1540, 200, .5, "#8a96a8", 21, 9) + mist(1700, 240, .35, "#8a96a8", 22, 8))

# =================================================================== title card (text is HTML)
def title():
    b = ['<rect width="1080" height="1920" fill="#07070a"/>', mist(900, 700, .35, "#3a4252", 31, 10)]
    b.append(f'<g opacity=".95">{place(shuck_front(), 540, 1180, 1.25, 540, 1000)}</g>')
    b.append(eye_pair(540, 1180 + (970 - 1000) * 1.25, 125, 22))
    b.append(f'<rect x="0" y="1300" width="1080" height="620" fill="#07070a" opacity=".85" filter="url(#b24)"/>')
    return finish(b, .4)

# =================================================================== l03 East Anglia: the lonely road, a dog as big as a calf
def lore():
    b = [sky("#070a12", "#26303e", 1100, "skl"), stars(70, 700, 6), clouds(14, 100, 640, 9, "#161c28", .8), moon(250, 360, 60, "#dcd6c4")]
    # Blythburgh church on the marsh horizon: long nave, clerestory, west tower
    ch = (P("M600,1010 L600,880 L980,880 L980,1010 Z", "#0d1016", 4) + P("M560,1010 L560,760 L640,760 L640,1010 Z", "#0d1016", 4)
          + "".join(f'<rect x="{650+k*34}" y="900" width="16" height="30" fill="#2a3040"/>' for k in range(10)))
    b.append(ch)
    b.append(f'<rect x="0" y="1006" width="1080" height="920" fill="#10141a"/>')
    r = random.Random(3)
    b.append("".join(L(f"M{x:.0f},{1040+r.uniform(0,60):.0f} l{r.uniform(-6,6):.0f},-{r.uniform(30,70):.0f}", "#1c242a", 3) for x in [r.uniform(0, 1080) for _ in range(120)]))
    b.append(f'<path d="M0,1010 Q540,990 1080,1010 L1080,1040 Q540,1020 0,1040 Z" fill="#3a4a5c" opacity=".6"/>')   # marsh water
    b.append(P("M-40,1340 L1120,1300 L1120,1460 L-40,1500 Z", "#1e1c1c", 5))     # the causeway road
    b.append(mist(1080, 160, .35, "#8a96a8", 15, 9))
    b.append(note(800, 700, "East Anglia", 52, "#f3e3b8", -5))
    return finish(b, .45)

def lore_walk():   # traveller + Black Shuck walking together (mode: march)
    return layer(place(silh(traveller(), "rimA", 4, -4), 520, 1420, .95)
                 + place(silh(shuck_side(), "rimB", -4, -4), 300, 1440, .78)
                 + note(170, 1040, "as big as a calf", 46, "#f3e3b8", -6))

# =================================================================== l04 1577: the storm, the church, the scorch marks
def church():
    b = [sky("#0a0812", "#2a2436", 1150, "skc"), clouds(21, 40, 900, 18, "#1a1626", .95)]
    b.append(f'<rect x="0" y="1150" width="1080" height="800" fill="#0e0c10"/>')
    b.append(P("M80,1180 L80,640 L260,640 L260,1180 Z", "#141218", 5))                            # tower
    b.append("".join(P(f"M{80+k*45},640 L{80+k*45},610 L{102+k*45},610 L{102+k*45},640 Z", "#141218", 3) for k in range(4)))
    b.append(P("M260,1180 L260,820 L1000,820 L1000,1180 Z", "#17141c", 5))                          # nave
    for k in range(6):
        x = 300 + k * 116
        b.append(P(f"M{x},1000 L{x},900 Q{x+28},860 {x+56},900 L{x+56},1000 Z", "#ffcf80", 3))      # lit windows
        b.append(f'<rect x="{x}" y="880" width="56" height="120" fill="#ffcf80" opacity=".3" filter="url(#b10)"/>')
    b.append(P("M560,1180 L560,1060 Q620,990 680,1060 L680,1180 Z", "#ffd890", 5))                 # the open door
    b.append(f'<ellipse cx="620" cy="1130" rx="160" ry="90" fill="#ffc870" opacity=".35" filter="url(#b24)"/>')
    b.append(place(silh(shuck_front(), "rimA", 0, 0), 620, 1180, .22, 540, 1490))                  # in the doorway
    b.append(eye_pair(620, 1180 + (970 - 1490) * .22, 22, 5, False))
    r = random.Random(9)
    b.append("".join(f'<path d="M{x:.0f},{1180+r.uniform(10,700):.0f} l{r.uniform(-30,30):.0f},{r.uniform(10,30):.0f}" stroke="#2a2430" stroke-width="3"/>' for x in [r.uniform(0, 1080) for _ in range(40)]))   # gravestones? grass
    for x, y in ((180, 1400), (420, 1460), (860, 1420)):
        b.append(P(f"M{x-40},{y} L{x-40},{y-90} Q{x},{y-130} {x+40},{y-90} L{x+40},{y} Z", "#2a2630", 4))
    b.append(note(800, 560, "Sunday, 4 August 1577", 46, "#f3e3b8", -4))
    return finish(b, .45)

def rain():        # (mode: rain)
    r = random.Random(4)
    o = "".join(f'<path d="M{x:.0f},{y:.0f} l-14,70" stroke="#aab4c8" stroke-width="3" opacity="{r.uniform(.2,.5):.2f}"/>'
                for x, y in [(r.uniform(-60, 1240), r.uniform(-640, 1920)) for _ in range(340)])
    return layer(o)

def lightning():   # (mode: strike)
    d = "M720,-20 L680,180 L740,190 L640,430 L700,440 L600,700"
    return layer(f'<rect width="1080" height="1920" fill="#d8dcff" opacity=".18"/>'
                 + L(d, "#e8ecff", 18, 'filter="url(#glow)" opacity=".7"') + L(d, "#ffffff", 6))

def scorch():
    b = ['<rect width="1080" height="1920" fill="#2a1c12"/>']
    r = random.Random(12)
    for k in range(7):   # oak planks
        x = k * 156
        b.append(f'<rect x="{x}" y="0" width="154" height="1920" fill="#3e2a1a" opacity="{r.uniform(.3,.9):.2f}"/>' + L(f"M{x},0 L{x},1920", "#140c06", 6))
        for g in range(6):
            y = r.uniform(0, 1900)
            b.append(L(f"M{x+r.uniform(10,140):.0f},{y:.0f} q{r.uniform(-10,10):.0f},120 {r.uniform(-6,6):.0f},{r.uniform(200,400):.0f}", "#24160c", 3, 'opacity=".6"'))
    for y in (360, 1560):   # iron straps + studs
        b.append(P(f"M-20,{y-30} L1100,{y-30} L1100,{y+30} L-20,{y+30} Z", "#1a1614", 5))
        b.append("".join(f'<circle cx="{40+k*100}" cy="{y}" r="13" fill="#3a3430" stroke="{OUT}" stroke-width="3"/>' for k in range(11)))
    b.append(f'<circle cx="880" cy="980" r="80" fill="none" stroke="#141010" stroke-width="22"/><circle cx="880" cy="900" r="26" fill="#2a2420" stroke="{OUT}" stroke-width="4"/>')
    for k in range(4):   # the scorch marks: four burned claw rakes
        x = 290 + k * 92
        d = f"M{x},560 C{x+30},760 {x+10},960 {x+60},1190"
        b.append(L(d, "#0a0604", 54, 'opacity=".9" filter="url(#b3)"'))
        b.append(L(d, "#1a0c06", 30))
        b.append(L(d, "#000", 10))
    b.append(note(330, 1720, "Blythburgh church, north door", 48, "#f3e3b8", -3))
    b.append(note(800, 470, "still there.", 50, "#f3e3b8", 6))
    return finish(b, .5)

def scorch_glow():   # embers along the claw marks (mode: candle)
    o = []
    for k in range(4):
        x = 290 + k * 92
        d = f"M{x},560 C{x+30},760 {x+10},960 {x+60},1190"
        o.append(L(d, "#ff5a1a", 8, 'opacity=".55" filter="url(#glow)"'))
    return layer("".join(o))

def smoke():         # (mode: drift)
    r = random.Random(6)
    return layer("".join(f'<ellipse cx="{r.uniform(280,600):.0f}" cy="{r.uniform(450,1150):.0f}" rx="{r.uniform(40,90):.0f}" ry="{r.uniform(60,140):.0f}" fill="#9a9088" opacity=".12" filter="url(#b24)"/>' for _ in range(14)))

# =================================================================== RULE 1: never look into its eyes
def rule1():
    b = ['<rect width="1080" height="1920" fill="#060507"/>', mist(980, 800, .3, "#3a2a2a", 41, 10)]
    b.append(f'<g opacity=".7">{place(shuck_front(), 540, 1000, 2.4, 540, 1000)}</g>')
    b.append(f'<rect x="0" y="1250" width="1080" height="700" fill="#060507" opacity=".8" filter="url(#b24)"/>')
    b.append(note(540, 1660, "don't.", 64, "#f3e3b8", -4))
    return finish(b, .4)

def rule1_eyes():   # (mode: eyes)
    return layer(eye_pair(540, 1000 + (970 - 1000) * 2.4, 240, 44, True))

# =================================================================== l06 look down at your shoes
def shoes():
    b = ['<rect width="1080" height="1920" fill="#16161a"/>']
    r = random.Random(14)
    for _ in range(900):
        b.append(f'<circle cx="{r.uniform(0,1080):.0f}" cy="{r.uniform(0,1920):.0f}" r="{r.uniform(1.5,4):.1f}" fill="{r.choice(["#24242a", "#0e0e12", "#2e2e34"])}"/>')
    b.append(f'<polygon points="{pts([(860, -20), (930, -20), (1100, 1940), (1010, 1940)])}" fill="#d8d4c8" opacity=".55"/>')   # road edge line
    # the puddle ahead of your feet: night sky, and something standing over it
    b.append('<defs><clipPath id="pud"><path d="M180,700 C120,560 360,470 560,500 C800,520 930,620 880,780 C840,920 600,1000 420,960 C250,930 220,820 180,700 Z"/></clipPath></defs>')
    b.append('<path d="M180,700 C120,560 360,470 560,500 C800,520 930,620 880,780 C840,920 600,1000 420,960 C250,930 220,820 180,700 Z" fill="#1a2232" stroke="#0a0a0c" stroke-width="8"/>')
    b.append(f'<g clip-path="url(#pud)"><rect x="100" y="440" width="900" height="600" fill="#22304a"/>'
             f'<g transform="translate(540,520) scale(1,-1)"><g opacity=".9">{place(shuck_front(), 0, 0, .62, 540, 1490)}</g></g>'
             f'{stars(30, 1000, 9)}</g>')
    # your legs + shoes, seen from above
    for sx in (-1, 1):
        x = 540 + sx * 120
        b.append(P(f"M{x-90},1960 L{x-80},1500 C{x-60},1460 {x+60},1460 {x+80},1500 L{x+90},1960 Z", "#2a3448", 6))      # jeans
        b.append(F(f"M{x+20},1500 L{x+40},1960 L{x+80},1960 L{x+76},1500 Z", "#1e2636"))
        b.append(P(f"M{x-86},1500 C{x-100},1300 {x-70},1160 {x},1150 C{x+70},1160 {x+100},1300 {x+86},1500 Z", "#e8e4dc", 6))   # trainer
        b.append(F(f"M{x-60},1260 C{x-40},1200 {x+40},1200 {x+60},1260 L{x+66},1420 L{x-66},1420 Z", "#c8c2b6"))
        for k in range(4):
            b.append(L(f"M{x-40},{1270+k*34} L{x+40},{1270+k*34}", "#5a5650", 5))
        b.append(P(f"M{x-96},1480 C{x-60},1470 {x+60},1470 {x+96},1480 L{x+96},1520 L{x-96},1520 Z", "#b8b2a6", 4))
    return finish(b, .45)

def shoes_eyes():   # the eyes in the puddle reflection (mode: eyes)
    x, y, g = SHUCK_EYES
    o = eye_pair(540, 520 + (1490 - y) * .62, g * .62, 12, False)      # mirrored about the far edge (y 520)
    return layer('<defs><clipPath id="pud2"><path d="M180,700 C120,560 360,470 560,500 C800,520 930,620 880,780 C840,920 600,1000 420,960 C250,930 220,820 180,700 Z"/></clipPath></defs>'
                 f'<g clip-path="url(#pud2)">{o}</g>')

def breath_me():    # your own breath, at the top of frame (mode: breathe)
    return layer(vapor(500, 260, 2.2, .28))

# =================================================================== RULE 2: never run
def rule2():
    b = [sky("#05070c", "#1a202a", 1100, "sk2"), mist(1000, 260, .3, "#3a4454", 51)]
    b.append(f'<rect x="0" y="1060" width="1080" height="900" fill="#0b0d10"/>')
    b.append(f'<polygon points="{pts([(470, 1060), (610, 1060), (1100, 1960), (-20, 1960)])}" fill="#1a1a1e"/>')
    # the hunter's crouch: shoulder blades up, head low between them, forelegs splayed
    c = []
    c.append(P("M320,1150 C320,1010 360,930 420,930 C470,930 500,970 540,990 C580,970 610,930 660,930 C720,930 760,1010 760,1150 Z", K, 6))
    rr = random.Random(2)
    for k in range(22):   # hackles along both blades
        x = 330 + k * 19
        y = 960 - 40 * abs(math.sin((k + .5) / 22 * 2 * math.pi)) + (30 if 9 <= k <= 12 else 0)
        c.append(F(f"M{x},{y:.0f} l{rr.uniform(6,12):.0f},-{rr.uniform(18,34):.0f} l{rr.uniform(6,12):.0f},22 Z", K))
    for sx in (-1, 1):
        c.append(tlimb([(540 + sx * 160, 1080, 54), (540 + sx * 270, 1230, 40), (540 + sx * 310, 1330, 36)], K, KS))
        for k in range(3):
            c.append(L(f"M{540+sx*310-14+k*14},1336 l{sx*3},18", "#cfc8bc", 4))
    c.append(place(shuck_front("snarl", body=False), 540, 1120, 1.2, 540, 1000))
    b.append(inked("".join(c)))
    b.append(mist(1340, 160, .22, "#6a7688", 52, 8))
    return finish(b, .45)

def rule2_eyes():
    return layer(eye_pair(540, 1120 + (970 - 1000) * 1.2, 100 * 1.2, 20, True))

def hedge():
    """walking on, the hedge on your left keeps pace with you."""
    b = [sky("#06080e", "#1a2230", 980, "skh"), clouds(61, 60, 700, 12, "#141a26", .9), moon(860, 300, 40, "#c8d0dc")]
    b.append(mist(VP[1] - 20, 160, .45, "#5a6678", 62))
    b.append(f'<rect x="0" y="{VP[1]-6}" width="1080" height="1100" fill="#0d1012"/>')
    b.append(road())
    b.append(hedge_side(1, "#0a0d0a", "#131a14", seed=63))
    b.append(mist(VP[1] + 40, 200, .5, "#7a8698", 64))
    return finish(b, .45)

def hedge_front():   # the near hedge, huge on your left; dark gaps you can see into (mode: breatheH)
    r = random.Random(65)
    o = []
    for k in range(70):
        y = r.uniform(380, 1700); x = r.uniform(-120, 330 - (1700 - y) * .12)
        rr = r.uniform(90, 170)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.0f}" fill="{r.choice(["#0b0f0b", "#0d120e", "#091009"])}"/>')
    for k in range(260):
        y = r.uniform(300, 1760); x = r.uniform(-40, 420 - (1700 - y) * .14)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(8,16):.0f}" ry="{r.uniform(4,8):.0f}" fill="{r.choice(["#1a2a1c", "#22321e", "#14201a"])}" transform="rotate({r.uniform(0,180):.0f} {x:.0f} {y:.0f})"/>')
    o.append(f'<ellipse cx="300" cy="1010" rx="110" ry="62" fill="#020302" opacity=".9" filter="url(#b10)"/>')          # a gap in the hedge...
    o.append(f'<ellipse cx="190" cy="660" rx="72" ry="44" fill="#020302" opacity=".9" filter="url(#b10)"/>')
    return layer("".join(o))

def hedge_eyes():    # ...with something in it (mode: eyes)
    return layer(eye_pair(300, 1006, 64, 12, False) + f'<g opacity=".5">{coal_eye(170, 650, 5, False)}{coal_eye(204, 652, 5, False)}</g>')

def hedge_breath():  # vapour puffing out of the hedge (mode: breathe)
    return layer(vapor(420, 1020, 1.2, .35))

# =================================================================== RULE 3: never turn around (your shadow, and its shadow)
def shadow():
    b = [sky("#06080e", "#161c28", 960, "sks"), mist(VP[1] - 10, 140, .45, "#4a5464", 71)]
    b.append(f'<rect x="0" y="{VP[1]-6}" width="1080" height="1100" fill="#0d0e10"/>')
    b.append(road("#1e1a1c"))
    b.append(hedge_side(-1, seed=72)); b.append(hedge_side(1, "#0a0d0a", "#131a14", seed=73))
    # red light from behind you, pooling on the road
    b.append('<defs><radialGradient id="redlight" cx=".5" cy="1.05" r=".75"><stop offset="0" stop-color="#ff3a10" stop-opacity=".55"/>'
             '<stop offset=".55" stop-color="#ff3a10" stop-opacity=".14"/><stop offset="1" stop-color="#ff3a10" stop-opacity="0"/></radialGradient></defs>'
             '<rect width="1080" height="1920" fill="url(#redlight)"/>')
    b.append(mist(VP[1] + 40, 180, .45, "#6a6070", 74))
    b.append(note(800, 760, "don't look back.", 50, "#f3e3b8", -5))
    return finish(b, .45)

def shadow_me():   # your long shadow up the road (mode: bob)
    return layer(f'<g opacity=".85"><path d="M500,1960 C500,1700 510,1420 522,1230 L512,1190 C514,1170 530,1160 540,1160 C550,1160 566,1170 568,1190 L558,1230 '
                 f'C570,1420 580,1700 580,1960 Z" fill="#050304"/>'
                 f'<path d="M520,1260 L470,1460 L480,1466 L530,1290 Z M560,1260 L610,1460 L600,1466 L550,1290 Z" fill="#050304"/></g>')

def shadow_dog():  # ITS shadow, rising over yours (mode: loom)
    return layer('<g opacity=".8"><path d="M250,1960 C300,1700 380,1400 420,1180 C430,1120 440,1060 450,1020 L410,880 L470,980 C500,960 580,960 610,980 '
                 'L670,880 L630,1020 C640,1060 650,1120 660,1180 C700,1400 780,1700 830,1960 Z" fill="#020102"/></g>')

def paws():
    """low on the tarmac behind you: your heels walking away, and the paws that follow."""
    b = [sky("#06080e", "#1a1e2a", 1000, "skp"), mist(980, 200, .5, "#4a5464", 81)]
    b.append(f'<polygon points="{pts([(-200, 1000), (1280, 1000), (1280, 1960), (-200, 1960)])}" fill="#1a181c"/>')
    r = random.Random(82)
    for _ in range(600):
        y = r.uniform(1000, 1920)
        b.append(f'<ellipse cx="{r.uniform(0,1080):.0f}" cy="{y:.0f}" rx="{1+(y-1000)/140:.1f}" ry="{.6+(y-1000)/400:.1f}" fill="#2a282e" opacity=".8"/>')
    b.append(f'<polygon points="{pts([(520, 1000), (560, 1000), (700, 1960), (380, 1960)])}" fill="#d8d4c8" opacity=".12"/>')
    # you, small, walking away into the fog
    b.append(place(silh(traveller(False), "rimB", 3, -3), 600, 1130, .42))
    # burnt paw prints smouldering on the road
    for k, (x, y, s) in enumerate(((560, 1110, .25), (500, 1190, .35), (590, 1300, .5), (480, 1460, .7))):
        b.append(f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="60" ry="30" fill="#0a0404"/>'
                 + "".join(f'<ellipse cx="{dx}" cy="-40" rx="16" ry="11" fill="#0a0404"/>' for dx in (-44, -15, 15, 44))
                 + f'<ellipse cx="0" cy="0" rx="64" ry="34" fill="none" stroke="#ff5a1a" stroke-width="5" opacity=".55" filter="url(#glow)"/></g>')
    b.append(mist(1060, 160, .45, "#7a8698", 83))
    b.append(note(300, 760, "thud... thud...", 50, "#f3e3b8", -6))
    return finish(b, .45)

def paw_big():     # huge shaggy forepaws, right in front of the lens (mode: stomp)
    o = []
    for sx, y0 in ((-1, 1640), (1, 1760)):
        x = 540 + sx * 260
        o.append(P(f"M{x-110},-60 C{x-150},{y0-500} {x-150},{y0-160} {x-170},{y0} L{x+170},{y0} C{x+150},{y0-160} {x+140},{y0-500} {x+110},-60 Z", K, 7))
        rr = random.Random(sx + 9)
        for k in range(14):
            yy = y0 - 740 + k * 50
            o.append(F(f"M{x-130 - 6*math.sin(k):.0f},{yy} l-{rr.uniform(14,26):.0f},{rr.uniform(10,20):.0f} l{rr.uniform(18,28):.0f},12 Z", K))
            o.append(F(f"M{x+125},{yy} l{rr.uniform(14,26):.0f},{rr.uniform(10,20):.0f} l-{rr.uniform(18,28):.0f},12 Z", K))
        for k in range(4):
            cx = x - 120 + k * 80
            o.append(P(f"M{cx-12},{y0-10} C{cx-14},{y0+30} {cx},{y0+56} {cx+8},{y0+60} C{cx+12},{y0+40} {cx+14},{y0+10} {cx+12},{y0-10} Z", "#d8d0c0", 3))
    o.insert(0, '<ellipse cx="540" cy="-60" rx="700" ry="260" fill="#0a080c"/>')     # its belly, right over you
    return layer(inked("".join(o)))

# =================================================================== l11 home: you lock the door
def home():
    b = ['<rect width="1080" height="1920" fill="#0e0b0a"/>']
    b.append(P("M150,120 L930,120 L930,1960 L150,1960 Z", "#3a2416", 8))                   # the door
    for (x0, y0, x1, y1) in ((210, 620, 510, 1120), (570, 620, 870, 1120), (210, 1200, 510, 1820), (570, 1200, 870, 1820)):
        b.append(P(f"M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z", "#30200f", 5))
        b.append(L(f"M{x0+14},{y0+14} L{x1-14},{y0+14}", "#4a321e", 4))
    # frosted glass at the top: the porch light outside
    b.append(P("M260,190 L820,190 L820,520 L260,520 Z", "#14161c", 6))
    b.append('<rect x="272" y="202" width="536" height="306" fill="#4a5a72"/><rect x="272" y="202" width="536" height="306" fill="#ffd890" opacity=".22"/>')
    r = random.Random(91)
    b.append("".join(f'<circle cx="{r.uniform(276,804):.0f}" cy="{r.uniform(206,504):.0f}" r="{r.uniform(2,6):.0f}" fill="#c8d4e4" opacity=".25"/>' for _ in range(160)))
    b.append(L("M540,190 L540,520 M260,355 L820,355", "#14161c", 10))
    b.append(f'<circle cx="760" cy="1050" r="26" fill="#c9a04a" stroke="{OUT}" stroke-width="4"/>')     # knob
    b.append(P("M720,1120 L800,1120 L800,1180 L720,1180 Z", "#c9a04a", 4))                            # lock plate
    b.append(f'<rect x="752" y="1136" width="16" height="30" rx="6" fill="#2a1a0a"/>')
    b.append(P("M640,880 L720,880 L720,940 L640,940 Z", "#8a8a90", 4))                               # bolt keeper (on the frame side)
    b.append(P("M-40,1700 L1120,1700 L1120,1960 L-40,1960 Z", "#1a1210", 5))
    b.append(P("M300,1760 L780,1760 L800,1880 L280,1880 Z", "#5a3a22", 4) + T(540, 1846, "HOME", 60, "#2a1a10", "Anton"))
    return finish(b, .5)

def home_bolt():   # your hand slides the bolt (mode: slide)
    return layer(P("M760,872 L960,872 L960,948 L760,948 Z", "#a8a8ae", 5) + L("M820,872 L820,820", "#a8a8ae", 18)
                 + f'<circle cx="820" cy="812" r="18" fill="#c8c8ce" stroke="{OUT}" stroke-width="4"/>'
                 + P("M840,760 C900,700 1000,720 1040,800 L1100,980 L980,1040 C950,960 900,900 860,860 C820,830 820,790 840,760 Z", "#d8b896", 6))

# =================================================================== l12 the hallway, the mirror at the end
def hall2():
    b = ['<rect width="1080" height="1920" fill="#08080a"/>']
    b.append('<polygon points="0,0 360,520 360,1300 0,1920" fill="#1a1416"/>')
    b.append('<polygon points="1080,0 720,520 720,1300 1080,1920" fill="#161214"/>')
    b.append('<polygon points="0,1920 1080,1920 720,1300 360,1300" fill="#201812"/>')
    r = random.Random(93)
    for k in range(18):   # wallpaper sprigs
        x, y = r.uniform(20, 320), r.uniform(200, 1500)
        b.append(f'<path d="M{x:.0f},{y:.0f} q8,-20 0,-40 M{x:.0f},{y-20:.0f} q12,-6 18,-18" stroke="#2c2226" stroke-width="4" fill="none"/>')
    for k in range(1, 7):
        b.append(L(f"M{360 + k*52},1300 L{k*155},1920", "#140e0a", 4))
    # the mirror at the end of the hall: you, and the door behind you
    b.append(P("M420,560 L660,560 L660,1240 L420,1240 Z", "#8a6a2a", 8))
    b.append('<rect x="436" y="576" width="208" height="648" fill="#1a1c24"/>')
    b.append('<rect x="470" y="640" width="140" height="420" fill="#2a1c12"/>')                                          # the front door, reflected
    for k in range(4):   # ...with fresh scorch marks on the inside of it
        x = 500 + k * 22
        b.append(L(f"M{x},700 C{x+6},780 {x+2},860 {x+12},940", "#000", 8) + L(f"M{x},700 C{x+6},780 {x+2},860 {x+12},940", "#ff5a1a", 2, 'opacity=".6"'))
    b.append(place(silh(traveller(False), "rimB", 2, -2), 540, 1220, .7))
    b.append(f'<ellipse cx="540" cy="900" rx="90" ry="60" fill="#a8c4ff" opacity=".18" filter="url(#b24)"/>')            # your phone light
    # grandfather clock on the left wall
    b.append(P("M120,520 L280,560 L280,1500 L120,1560 Z", "#2a1a10", 6))
    b.append(f'<circle cx="200" cy="680" r="62" fill="#e8dcc0" stroke="{OUT}" stroke-width="5"/>' + L("M200,680 L200,636", OUT, 5) + L("M200,680 L210,700", OUT, 5))
    b.append(T(200, 740, "3:07", 22, "#3a2a1a", "Special Elite"))
    b.append(P("M150,800 L250,820 L250,1300 L150,1320 Z", "#140c06", 4))
    # stairs + banister on the right
    for k in range(9):
        y = 1300 - k * 70
        b.append(P(f"M{760+k*30},{y} L1120,{y-20} L1120,{y+40} L{760+k*30},{y+60} Z", "#241a14", 3))
    b.append(L("M760,1100 L1100,520", "#4a3020", 16))
    b.append(note(800, 1580, "all three rules.", 50, "#f3e3b8", -5))
    return finish(b, .5)

def pendulum():   # (mode: pend) swings about (200, 820)
    return layer(L("M200,820 L200,1180", "#b08a3a", 6) + f'<circle cx="200" cy="1190" r="30" fill="#c9a04a" stroke="{OUT}" stroke-width="4"/>')

# =================================================================== l13 CLIMAX: the mirror
def mirror():
    b = ['<rect width="1080" height="1920" fill="#120c08"/>']
    b.append(P("M90,180 L990,180 L990,1700 L90,1700 Z", "#9a7a32", 10))     # gilt frame
    b.append(P("M130,220 L950,220 L950,1660 L130,1660 Z", "#5a4218", 6))
    for k in range(14):
        b.append(f'<circle cx="{130 + k*63}" cy="200" r="9" fill="#c8a24a"/><circle cx="{130 + k*63}" cy="1680" r="9" fill="#c8a24a"/>')
    g = ['<rect x="150" y="240" width="780" height="1400" fill="#14161c"/>',
         '<rect x="560" y="420" width="330" height="1220" fill="#2a1c12"/>']                # the door behind you
    for k in range(4):
        x = 640 + k * 50
        g.append(L(f"M{x},520 C{x+14},700 {x+6},880 {x+28},1060", "#000", 16) + L(f"M{x},520 C{x+14},700 {x+6},880 {x+28},1060", "#ff5a1a", 4, 'opacity=".6"'))
    g.append(place(shuck_front("snarl"), 700, 900, 1.6, 540, 1000))                              # IT, right behind you
    g.append(f'<rect x="150" y="240" width="780" height="1400" fill="#000" opacity=".25"/>')
    # you: head and shoulders, lit from below by the phone
    g.append(P("M150,1660 C160,1420 250,1320 380,1300 C510,1320 600,1420 610,1660 Z", "#1c1a22", 6))
    g.append(P("M300,1080 C300,960 460,960 460,1080 C460,1220 420,1290 380,1290 C340,1290 300,1220 300,1080 Z", "#d8bfa0", 6))
    g.append(P("M292,1060 C290,960 470,950 468,1060 C440,1010 330,1000 292,1060 Z", "#2a1a12", 4))
    g.append(F("M300,1150 C320,1240 360,1290 380,1290 C400,1290 440,1240 460,1150 C430,1210 330,1210 300,1150 Z", "#e8d8c0", 'opacity=".5"'))
    for sx in (-1, 1):
        g.append(f'<ellipse cx="{380+sx*38}" cy="1100" rx="20" ry="24" fill="#fff" stroke="{OUT}" stroke-width="4"/><circle cx="{380+sx*38+6}" cy="1104" r="7" fill="{OUT}"/>')
    g.append(f'<ellipse cx="380" cy="1220" rx="18" ry="24" fill="#3a1a14" stroke="{OUT}" stroke-width="4"/>')
    g.append(f'<rect x="150" y="240" width="780" height="1400" fill="url(#mg)"/>')
    b.append('<defs><linearGradient id="mg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".08"/>'
             '<stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".05"/></linearGradient></defs>')
    b.append('<defs><clipPath id="glass"><rect x="150" y="240" width="780" height="1400"/></clipPath></defs>')
    b.append(f'<g clip-path="url(#glass)">{"".join(g)}</g>')
    return finish(b, .45)

def mirror_eyes():   # (mode: eyes)
    return layer(eye_pair(700, 900 + (970 - 1000) * 1.6, 160, 30, True))

def mirror_crack():  # the glass cracks on the boom (mode: crack)
    r = random.Random(5)
    o = []
    cx, cy = 720, 760
    for k in range(11):
        a = k / 11 * 6.283 + r.uniform(-.2, .2)
        x, y, d = cx, cy, f"M{cx},{cy}"
        for s in range(4):
            a += r.uniform(-.35, .35); ln = r.uniform(80, 170)
            x += math.cos(a) * ln; y += math.sin(a) * ln
            d += f" L{x:.0f},{y:.0f}"
        o.append(L(d, "#0a0a0c", 7) + L(d, "#e8ecf4", 2.5, 'opacity=".8"'))
    o.append(f'<circle cx="{cx}" cy="{cy}" r="26" fill="#e8ecf4" opacity=".5"/>')
    return layer(f'<g clip-path="url(#mc)"><defs><clipPath id="mc"><rect x="150" y="240" width="780" height="1400"/></clipPath></defs>{"".join(o)}</g>')

NAMES = ["hook", "hook_eyes", "fogroll", "hook2", "hook2_eyes", "reveal", "reveal_eyes", "reveal_breath", "fog_low", "title",
         "lore", "lore_walk", "church", "rain", "lightning", "scorch", "scorch_glow", "smoke", "rule1", "rule1_eyes",
         "shoes", "shoes_eyes", "breath_me", "rule2", "rule2_eyes", "hedge", "hedge_front", "hedge_eyes", "hedge_breath",
         "shadow", "shadow_me", "shadow_dog", "paws", "paw_big", "home", "home_bolt", "hall2", "pendulum",
         "mirror", "mirror_eyes", "mirror_crack", "motes"]
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for k in sys.argv[1:] or NAMES:
        open(f"art/{k}.svg", "w").write(globals()[k]())
        print("wrote", k)
