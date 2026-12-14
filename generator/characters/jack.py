"""Spring-heeled Jack (poseable) + Victorian people for ep02."""
import math, sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from lineup2 import P, F, L, limb, tlimb, rot, OUT, pts

SKIN, SKS = "#c9c4ba", "#948e84"
OIL, OILS = "#ece7da", "#b9b2a2"          # white oilskin suit
CLK, CLKS, LIN = "#16131a", "#0b090d", "#7a1420"   # cloak, shade, red lining
STEEL, STEELS = "#8d939c", "#5d636c"

# ------------------------------------------------------------------ head (local coords, face centre at 0,0)
def head(mouth="grin", glow=True):
    s = []
    for sx in (-1, 1):
        s.append(P(f"M{sx*50},-8 L{sx*96},-46 L{sx*58},22 Z", SKIN, 4))
        s.append(F(f"M{sx*56},-6 L{sx*84},-34 L{sx*60},12 Z", SKS))
    s.append(P("M0,-62 C42,-62 60,-30 58,10 C56,52 32,88 0,100 C-32,88 -56,52 -58,10 C-60,-30 -42,-62 0,-62 Z", SKIN, 5))
    s.append(F("M22,-58 C50,-46 60,-14 56,20 C52,56 32,86 6,98 C36,60 42,0 22,-58 Z", SKS))
    s.append(L("M-44,40 C-36,58 -26,64 -16,66 M44,40 C36,58 26,64 16,66", SKS, 3))       # cheek hollows
    s.append(L("M-30,-6 C-24,-2 -14,-2 -8,-6 M30,-6 C24,-2 14,-2 8,-6", SKS, 2.5))      # under-eye bags
    # sunken sockets + helmet shadow
    s.append(F("M-60,-12 C-30,8 30,8 60,-12 L58,10 C30,26 -30,26 -58,10 Z", "#000", 'opacity=".4"'))
    for sx in (-1, 1):
        s.append(F(f"M{sx*54},-4 C{sx*42},-16 {sx*10},-8 {sx*4},10 C{sx*8},36 {sx*46},36 {sx*54},-4 Z", "#3a2f2c"))
        s.append(L(f"M{sx*50},40 C{sx*40},30 {sx*24},34 {sx*14},36", "#7a726a", 2))
    s.append(L("M-14,-40 C-8,-30 8,-30 14,-40 M-20,-30 C-10,-24 10,-24 20,-30", "#8a847a", 2))
    # eyes
    for sx in (-1, 1):
        e = f"M{sx*44},4 L{sx*12},12 L{sx*16},24 L{sx*40},20 Z"
        s.append(P(e, "#ff2a14", 3, 'filter="url(#glow)"' if glow else ""))
        s.append(f'<circle cx="{sx*26}" cy="15" r="3.4" fill="#fff6e0"/>')
        s.append(L(f"M{sx*50},-6 L{sx*8},10", OUT, 6))                                   # heavy brow
    s.append(P("M-4,26 L6,44 L-6,48 Z", SKS, 2.5))                                       # hooked nose
    if mouth == "grin":
        s.append(P("M-40,56 Q0,84 40,56 L46,48 Q0,92 -46,48 Z", "#1a0608", 3.5))
        for k in range(9):
            x = -34 + k * 8.5
            y = 58 + 9 * math.sin(math.pi * (k + .5) / 9)
            s.append(F(f"M{x:.1f},{y:.1f} l3.5,8 l3.5,-8 Z", "#efe6d2"))
    else:  # open, breathing fire
        s.append(P("M-30,52 C-30,40 30,40 30,52 L26,86 C14,100 -14,100 -26,86 Z", "#0a0204", 3.5))
        for k in range(6):
            s.append(F(f"M{-24+k*9},50 l3.5,9 l3.5,-9 Z", "#efe6d2"))
        s.append(f'<ellipse cx="0" cy="72" rx="18" ry="14" fill="#6ad2ff" filter="url(#glow)"/>')
    # helmet
    s.append(P("M-70,-18 C-70,-118 70,-118 70,-18 L78,-8 L-78,-8 Z", STEEL, 5))
    s.append(F("M20,-100 C56,-86 70,-56 70,-18 L78,-8 L40,-8 C46,-50 40,-80 20,-100 Z", STEELS))
    s.append(F("M-50,-70 C-40,-96 -10,-108 10,-106 C-20,-96 -40,-80 -46,-56 Z", "#c6ccd4", 'opacity=".8"'))
    s.append(P("M-10,-112 L0,-150 L10,-112 Z", STEELS, 3.5))
    s.append(P("M-80,-16 L80,-16 L80,-2 L-80,-2 Z", "#5d636c", 3.5))
    for k in range(9):
        s.append(f'<circle cx="{-64+k*16}" cy="-9" r="2.6" fill="#c6ccd4" stroke="{OUT}" stroke-width="1"/>')
    return "\n".join(s)

def claw_hand(x, y, ang=0, spread=1.0):
    s = [P(f"M{x-16},{y-14} L{x+16},{y-14} L{x+18},{y+18} L{x-18},{y+18} Z", SKIN, 3.5)]
    for k, a in enumerate((-26, -9, 9, 26)):
        a2 = (a * spread) + ang
        mx, my = rot([(x, y + 46)], a2, x, y + 12)[0]
        ex, ey = rot([(x, y + 92)], a2 * 1.25, x, y + 12)[0]
        d = f"M{x-12+k*8},{y+14} L{mx:.0f},{my:.0f} L{ex:.0f},{ey:.0f}"
        s.append(L(d, OUT, 10) + L(d, STEEL, 5) + L(d, "#d8dde4", 1.5, 'opacity=".8"'))
    return "\n".join(s)

def spring(x, y0, y1, w=16, coils=6):
    d = f"M{x},{y0} " + " ".join(f"L{x + (w if k % 2 else -w)},{y0 + (y1 - y0) * (k + .5) / coils:.1f}" for k in range(coils)) + f" L{x},{y1}"
    return L(d, OUT, 8) + L(d, "#b9bec6", 4)

def boot(x, y, flip=1):
    return P(f"M{x-18},{y-60} L{x+18},{y-60} L{x+22},{y-10} L{x+flip*44},{y-6} L{x+flip*44},{y+8} L{x-22},{y+8} Z", "#1a1416", 4)

# ------------------------------------------------------------------ standing pose (title card)
def jack_stand():
    s = [f'<ellipse cx="540" cy="1504" rx="150" ry="18" fill="#000" opacity=".6" filter="url(#b10)"/>']
    cape = ("M450,880 C400,980 370,1200 350,1440 L390,1420 L410,1460 L450,1430 L480,1470 L540,1440 L600,1470 "
            "L630,1430 L670,1460 L690,1420 L730,1440 C710,1200 680,980 630,880 Z")
    s.append(P(cape, CLK, 6))
    s.append(F("M360,1420 C380,1200 410,1000 450,890 L470,900 C430,1040 400,1240 392,1416 Z", LIN))
    s.append(F("M720,1420 C700,1200 670,1000 630,890 L610,900 C650,1040 680,1240 688,1416 Z", LIN))
    for sx in (-1, 1):
        s.append(tlimb([(540 + sx * 26, 1160, 40), (540 + sx * 32, 1300, 30), (540 + sx * 30, 1400, 26)], OIL, OILS))
        s.append(boot(540 + sx * 30, 1450, sx))
        s.append(spring(540 + sx * 24, 1458, 1500, 12, 5))
    s.append(P("M480,880 C500,866 580,866 600,880 L616,1000 L604,1170 L476,1170 L464,1000 Z", OIL, 5))
    s.append(F("M566,872 C588,874 598,878 600,880 L616,1000 L604,1170 L574,1170 C590,1060 590,960 566,872 Z", OILS))
    for y in (940, 1000, 1060):
        s.append(L(f"M490,{y} Q540,{y+12} 590,{y}", OILS, 2.5))
    s.append(P("M470,1110 L610,1110 L612,1134 L468,1134 Z", "#3a2418", 3.5))
    s.append(P("M528,1108 L552,1108 L552,1136 L528,1136 Z", "#c9a04a", 2.5))
    # arms: left hangs with claws, right raised beside the face
    s.append(tlimb([(470, 900, 34), (430, 1040, 28), (420, 1160, 24)], OIL, OILS))
    s.append(claw_hand(420, 1170, 0, 1.1))
    s.append(tlimb([(610, 900, 34), (676, 1000, 28), (650, 880, 24)], OIL, OILS))
    s.append(claw_hand(648, 860, 180, 1.2))
    s.append(P("M440,860 C470,830 610,830 640,860 L620,900 L460,900 Z", CLK, 4.5))      # cape collar
    s.append(f'<g transform="translate(540,760) scale(1.05)">{head("grin")}</g>')
    return "\n".join(s)

# ------------------------------------------------------------------ fire pose (facing LEFT), local frame like stand
def jack_fire():
    s = [f'<ellipse cx="560" cy="1504" rx="170" ry="18" fill="#000" opacity=".6" filter="url(#b10)"/>']
    # cloak thrown back, flaring to the right
    cape = ("M600,860 C700,840 820,900 900,1000 C960,1080 990,1180 1000,1260 L960,1230 L950,1300 L910,1250 "
            "L880,1330 L850,1260 L800,1320 C760,1200 700,1040 640,960 Z")
    s.append(P(cape, CLK, 6))
    s.append(F("M620,900 C700,880 800,930 880,1020 C930,1080 960,1160 972,1230 L950,1220 C920,1120 860,1020 760,960 C700,930 650,920 620,920 Z", LIN))
    # legs in a lunge
    s.append(tlimb([(560, 1150, 42), (470, 1300, 32), (460, 1400, 26)], OIL, OILS))
    s.append(boot(460, 1450, -1)); s.append(spring(466, 1458, 1500, 12, 5))
    s.append(tlimb([(600, 1150, 42), (660, 1300, 32), (690, 1400, 26)], OIL, OILS))
    s.append(boot(690, 1450, 1)); s.append(spring(684, 1458, 1500, 12, 5))
    # torso leaning left
    s.append(P("M520,880 C540,860 620,860 640,880 L650,1000 L630,1170 L520,1170 L500,1000 Z", OIL, 5, 'transform="rotate(-12 580 1160)"'))
    s.append(F("M600,872 C624,874 636,878 640,880 L650,1000 L630,1170 L604,1170 C620,1060 620,960 600,872 Z", OILS, 'transform="rotate(-12 580 1160)"'))
    for y in (940, 1000, 1060):
        s.append(L(f"M524,{y} Q580,{y+12} 630,{y}", OILS, 2.5, 'transform="rotate(-12 580 1160)"'))
    s.append(P("M506,1110 L640,1110 L642,1134 L504,1134 Z", "#3a2418", 3.5, 'transform="rotate(-12 580 1160)"'))
    # arms: both reaching forward-left, claws spread
    s.append(tlimb([(540, 900, 34), (430, 980, 28), (330, 980, 24)], OIL, OILS))
    s.append(claw_hand(316, 990, 70, 1.3))
    s.append(tlimb([(620, 900, 34), (560, 1040, 28), (470, 1080, 24)], OIL, OILS))
    s.append(claw_hand(456, 1090, 50, 1.2))
    s.append(f'<g transform="translate(500,780) rotate(-14) scale(1.05)">{head("open")}</g>')
    return "\n".join(s)

def blue_flame(x0, y0, x1, y1, w=90):
    """Flame jet from (x0,y0) (mouth) to (x1,y1)."""
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    ln = math.hypot(x1 - x0, y1 - y0)
    def jet(wid, col, op, extra=""):
        d = (f"M0,0 C{ln*.3},{-wid*.4} {ln*.6},{-wid*.9} {ln},{-wid*.6} C{ln*1.06},{-wid*.2} {ln*1.08},{wid*.3} {ln},{wid*.6} "
             f"C{ln*.6},{wid*.9} {ln*.3},{wid*.4} 0,0 Z")
        return f'<path d="{d}" fill="{col}" opacity="{op}" {extra}/>'
    g = [jet(w * 1.8, "#1a5cff", .35, 'filter="url(#b24)"'), jet(w, "#2f7dff", .9, 'filter="url(#b3)"'),
         jet(w * .62, "#6ad2ff", .95), jet(w * .3, "#f2fbff", 1, 'filter="url(#b3)"')]
    for k in range(7):   # licks
        t = .35 + k * .09
        g.append(f'<path d="M{ln*t:.0f},{-w*.5:.0f} q{18},{-40} {40},{-30} q-10,{20} -20,{40} Z" fill="#6ad2ff" opacity=".8"/>')
    return f'<g transform="translate({x0},{y0}) rotate({ang:.1f})">{"".join(g)}</g>'

# ------------------------------------------------------------------ leaping silhouette (for london / liverpool)
def jack_leap():
    s = []
    cape = "M520,900 C420,860 300,900 240,980 L300,990 L270,1040 L340,1030 L320,1090 L400,1050 L420,1110 L480,1040 Z"
    s.append(P(cape, CLK, 5))
    s.append(F("M520,906 C430,880 330,910 270,970 L320,976 C380,930 450,912 520,920 Z", LIN))
    s.append(tlimb([(540, 1060, 40), (640, 1080, 30), (620, 1180, 26)], OIL, OILS))
    s.append(tlimb([(520, 1060, 40), (600, 1140, 30), (520, 1200, 26)], OIL, OILS))
    s.append(f'<g transform="rotate(-70 620 1190)">{boot(620, 1240, 1)}{spring(614, 1248, 1290, 10, 5)}</g>')
    s.append(f'<g transform="rotate(-20 520 1210)">{boot(520, 1260, 1)}{spring(514, 1268, 1310, 10, 5)}</g>')
    s.append(P("M500,900 C520,880 600,880 620,900 L630,1000 L600,1080 L500,1080 L480,1000 Z", OIL, 5, 'transform="rotate(30 560 990)"'))
    s.append(tlimb([(600, 920, 30), (700, 860, 24), (760, 800, 20)], OIL, OILS))
    s.append(claw_hand(770, 790, -120, 1.2))
    s.append(tlimb([(520, 930, 30), (440, 1000, 24), (400, 1080, 20)], OIL, OILS))
    s.append(f'<g transform="translate(640,830) rotate(20) scale(.9)">{head("grin")}</g>')
    return "\n".join(s)

# ------------------------------------------------------------------ JANE ALSOP (recoiling, facing right, candle)
def jane(flinch=True, candle=True, dress=("#3d5a48", "#284032"), mouth="gasp", hair="#5a3a22", reach=False):
    D, DS = dress
    SK, SKS2 = "#e8cdb4", "#c2a084"
    s = [f'<ellipse cx="540" cy="1504" rx="140" ry="16" fill="#000" opacity=".55" filter="url(#b10)"/>']
    skirt = "M470,1080 L610,1080 C650,1200 680,1340 690,1490 C620,1506 460,1506 390,1490 C400,1340 430,1200 470,1080 Z"
    s.append(P(skirt, D, 5))
    s.append(F("M580,1084 L610,1080 C650,1200 680,1340 690,1490 C670,1494 650,1497 630,1498 C624,1300 610,1180 580,1084 Z", DS))
    s.append(P("M500,1090 L580,1090 L600,1440 L480,1440 Z", "#efe9dc", 4))          # apron
    for x in (430, 480, 600, 650):
        s.append(L(f"M{(x+540)/2},1100 Q{x},1300 {x+(10 if x>540 else -10)},1480", DS, 2.5))
    body_rot = -14 if flinch else 0
    g = []
    g.append(P("M490,900 C510,886 570,886 590,900 L600,1000 L590,1090 L490,1090 L480,1000 Z", D, 5))
    g.append(P("M480,900 C520,940 560,940 600,900 L620,980 C560,1010 520,1010 460,980 Z", "#8a3a2e", 4))   # shawl
    g.append(L("M486,930 C520,960 560,960 594,930", "#5e241c", 3))
    # arm shielding face (raised), arm holding candle (extended right)
    if flinch:
        g.append(tlimb([(500, 910, 28), (450, 860, 22), (500, 790, 18)], D, DS))
        g.append(P("M486,770 L520,770 L524,800 L484,804 Z", SK, 3))
    if candle:
        g.append(tlimb([(580, 910, 28), (650, 960, 22), (720, 940, 18)], D, DS))
        g.append(P("M716,924 L744,924 L746,956 L714,956 Z", SK, 3))
        g.append(P("M700,920 L760,920 L756,930 L704,930 Z", "#c9a04a", 3))
        g.append(P("M722,872 L738,872 L738,922 L722,922 Z", "#efe6d0", 3))
        g.append(f'<ellipse class="candle" cx="730" cy="858" rx="8" ry="16" fill="#ffd36a" filter="url(#glow)"/>')
    # head
    g.append(P("M528,860 L554,860 L556,900 L526,900 Z", SK, 3.5))
    g.append(P("M540,760 C574,760 590,786 590,822 C590,860 570,884 540,886 C512,884 492,860 492,822 C492,786 508,760 540,760 Z", SK, 4.5))
    g.append(F("M560,766 C584,780 590,806 588,834 C584,862 566,880 548,884 C570,850 574,800 560,766 Z", SKS2))
    g.append(P("M488,820 C480,760 540,740 576,750 C600,758 604,790 594,810 C580,780 540,770 510,790 C498,800 492,812 488,820 Z", hair, 4))
    g.append(f'<circle cx="514" cy="760" r="24" fill="{hair}" stroke="{OUT}" stroke-width="4"/>')          # bun
    from legends import eye
    g.append(eye(528, 816, 9, 7, "#4a6a8a", 3, (3, 0)))
    g.append(eye(566, 816, 9, 7, "#4a6a8a", 3, (3, 0)))
    g.append(L("M516,798 Q528,790 540,796 M556,796 Q568,790 580,798", OUT, 3))
    if mouth == "gasp":
        g.append(P("M548,852 C548,842 566,842 566,852 C566,866 548,866 548,852 Z", "#5a1a1a", 2.5))
    elif mouth == "smile":
        g.append(L("M540,850 Q556,862 572,848", OUT, 3.5))
        g.append(f'<ellipse cx="582" cy="840" rx="9" ry="5" fill="#e08a7a" opacity=".5"/>')
    else:  # shout
        g.append(P("M544,846 C544,836 570,836 570,846 L566,868 C560,874 550,874 546,868 Z", "#3a0a0a", 2.5))
    if reach:
        g.append(tlimb([(580, 910, 28), (660, 900, 22), (740, 880, 18)], D, DS))
        g.append(P("M736,864 L764,864 L766,894 L734,894 Z", SK, 3))
    g.append(L("M556,826 L560,840 L554,842", SKS2, 2.5))
    s.append(f'<g transform="rotate({body_rot} 540 1090)">{"".join(g)}</g>')
    return "\n".join(s)

# ------------------------------------------------------------------ SILHOUETTE POSES (flat black, rim light, red eyes) - elite cut
SIL = "#060509"

def _sil_head(x, y, s=1.0, rot=0):
    g = (f'<path d="M-30,-8 C-30,-52 30,-52 30,-8 L34,-2 L-34,-2 Z"/><path d="M-5,-48 L0,-70 L5,-48 Z"/>'
         f'<path d="M-26,-2 C-26,30 -12,46 0,48 C12,46 26,30 26,-2 Z"/>'
         f'<path d="M-24,-6 L-46,-26 L-28,8 Z M24,-6 L46,-26 L28,8 Z"/>')
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{g}</g>'

def _eyes(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<path d="M-20,6 L-5,10 L-7,16 L-18,14 Z M20,6 L5,10 L7,16 L18,14 Z" fill="#ff2a14" filter="url(#glow)"/>'
            f'<circle cx="-11" cy="11" r="2" fill="#fff6e0"/><circle cx="11" cy="11" r="2" fill="#fff6e0"/></g>')

def _blk(parts, rim="#9ab8d8", off=(-4, -3)):
    body = "".join(parts)
    return (f'<g fill="{rim}" stroke="{rim}" transform="translate({off[0]},{off[1]})">{body}</g>'
            f'<g fill="{SIL}" stroke="{SIL}">{body}</g>')

def _lim(pl, w):
    return L(" ".join(("M" if i == 0 else "L") + f"{x},{y}" for i, (x, y) in enumerate(pl)), SIL, w).replace(f'stroke="{SIL}"', "")

def _seg(pl, w):
    d = " ".join(("M" if i == 0 else "L") + f"{x},{y}" for i, (x, y) in enumerate(pl))
    return f'<path d="{d}" fill="none" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'

def _coil(x, y0, y1, w=10, n=5, rot=0, cx=None, cy=None):
    d = f"M{x},{y0} " + " ".join(f"L{x + (w if k % 2 else -w)},{y0 + (y1 - y0) * (k + .5) / n:.1f}" for k in range(n)) + f" L{x},{y1}"
    t = f' transform="rotate({rot} {cx} {cy})"' if cx is not None else ""
    return f'<path d="{d}" fill="none" stroke-width="5"{t}/>'

def sil_vault(rim="#9ab8d8"):
    """side view, vaulting a wall one-handed (hand at 0,0), travelling LEFT, cape streaming right."""
    p = []
    p.append('<path d="M60,-70 C140,-150 260,-190 400,-170 C360,-150 380,-120 340,-110 C360,-80 320,-70 300,-60 C260,-70 160,-70 90,-40 Z"/>')   # cape
    p.append(_seg([(70, -60), (170, -110)], 46))                          # torso
    p.append(_seg([(60, -62), (20, -30), (0, 0)], 18))                    # planted arm
    p.append(_seg([(70, -70), (10, -120), (-50, -150)], 16))              # reaching arm
    for k in range(4):
        p.append(_seg([(-50, -150), (-70 - k * 6, -170 + k * 10)], 4))
    p.append(_seg([(170, -110), (240, -170), (300, -150)], 20))           # legs trailing
    p.append(_seg([(165, -105), (230, -120), (290, -90)], 20))
    p.append(_coil(310, -150, -112, 9, 4, -70, 300, -150) + _coil(300, -88, -50, 9, 4, -100, 290, -90))
    p.append(_sil_head(36, -96, 1.0, -30))
    return _blk(p, rim) + _eyes(36, -96, 1.0, -30)

def sil_spread(rim="#f0a050"):
    """seen from below, arms and cape spread like wings (centre 0,0)."""
    p = []
    wing = ("M-40,-70 L-230,-60 L-200,-10 L-180,40 L-150,10 L-130,80 L-100,40 L-80,130 L-50,90 L-30,180 L0,120 "
            "L30,180 L50,90 L80,130 L100,40 L130,80 L150,10 L180,40 L200,-10 L230,-60 L40,-70 Z")
    p.append(f'<path d="{wing}"/>')
    p.append(_seg([(0, -70), (0, 80)], 60))
    for sx in (-1, 1):
        p.append(_seg([(sx * 30, -60), (sx * 130, -80), (sx * 225, -64)], 16))
        for k in range(4):
            p.append(_seg([(sx * 225, -64), (sx * (250 + k * 4), -84 + k * 14)], 4))
        p.append(_seg([(sx * 24, 80), (sx * 70, 170), (sx * 48, 240)], 22))
        p.append(_coil(sx * 48, 248, 300, 10, 5))
    p.append(_sil_head(0, -110, 1.1))
    return _blk(p, rim, (0, -5)) + _eyes(0, -110, 1.1)

def sil_bounce(rim="#d8e4f0", squash=0.0):
    """small distant figure landing on springs, cape up (feet at 0,0)."""
    sq = 1 - .25 * squash
    p = [f'<g transform="scale(1,{sq:.3f})">']
    p.append('<path d="M-20,-150 C-70,-230 -40,-300 10,-320 C0,-280 30,-250 60,-250 C40,-220 50,-190 20,-150 Z"/>')
    p.append(_seg([(0, -150), (0, -80)], 40))
    for sx in (-1, 1):
        p.append(_seg([(sx * 14, -140), (sx * 70, -180), (sx * 100, -230)], 12))
        p.append(_seg([(sx * 14, -80), (sx * 50, -50), (sx * 30, -24)], 16))
        p.append(_coil(sx * 30, -22, 0, 8, 4))
    p.append(_sil_head(0, -182, .9))
    p.append("</g>")
    return _blk(p, rim, (-3, -3)) + f'<g transform="scale(1,{sq:.3f})">{_eyes(0, -182, .9)}</g>'
