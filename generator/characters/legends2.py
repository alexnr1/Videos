"""Elite lineup additions, drawn centred on cx=540 with feet on y=1500 (lineup frame)."""
import math, random, sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from lineup2 import P, F, L, limb, tlimb, rot, chain, OUT, pts
import monsters as M
import legends as G
from legends import eye, floating

def tiny(x, y, txt, size=30, col="#fff3c4", r=-4, font="Anton"):
    return (f'<g transform="rotate({r} {x} {y})"><text x="{x}" y="{y}" text-anchor="middle" '
            f'style="font-family:{font};font-size:{size}px;font-weight:700" fill="{col}" stroke="#120c08" stroke-width="7" '
            f'stroke-linejoin="round" paint-order="stroke">{txt}</text></g>')

# ------------------------------------------------------------------ THE STATIC MAN (faceless, TV-static head)
def static_man():
    r = random.Random(3)
    S, SS = "#15151a", "#0a0a0e"
    s = []
    for sx in (-1, 1):
        s.append(tlimb([(540 + sx * 18, 1170, 28), (540 + sx * 22, 1340, 22), (540 + sx * 22, 1478, 18)], S, SS))
        s.append(P(f"M{540+sx*10},1470 L{540+sx*40},1470 L{540+sx*48},1496 L{540+sx*6},1498 Z", "#08080a", 3))
    s.append(P("M490,880 C510,866 570,866 590,880 L600,1000 L590,1190 L490,1190 L480,1000 Z", S, 5))
    s.append(F("M560,872 L590,880 L600,1000 L590,1190 L566,1190 C580,1080 580,960 560,872 Z", SS))
    s.append(P("M524,872 L556,872 L548,960 L540,970 L532,960 Z", "#efe9dc", 3))
    s.append(P("M536,880 L544,880 L548,950 L540,964 L532,950 Z", "#8e1616", 2))
    for sx in (-1, 1):
        s.append(tlimb([(540 + sx * 50, 890, 24), (540 + sx * 66, 1060, 19), (540 + sx * 70, 1250, 15)], S, SS))
        for k in range(4):
            d = f"M{540+sx*70},{1256} L{540+sx*(62+k*6)},{1300+k*4}"
            s.append(L(d, OUT, 7) + L(d, "#e6e1da", 3.5))
    s.append(P("M528,836 L552,836 L554,876 L526,876 Z", "#e6e1da", 3))
    head = "M540,726 C574,726 590,756 588,794 C586,836 566,852 540,852 C514,852 494,836 492,794 C490,756 506,726 540,726 Z"
    s.append(f'<clipPath id="stc"><path d="{head}"/></clipPath>')
    st = ['<rect x="480" y="720" width="120" height="140" fill="#8a8a8a"/>']
    for k in range(420):
        g = r.randint(10, 250)
        st.append(f'<rect x="{r.uniform(486,592):.0f}" y="{r.uniform(724,852):.0f}" width="{r.choice((3,4,6,8))}" height="3" fill="rgb({g},{g},{g})"/>')
    for k in range(5):
        y = r.uniform(730, 850)
        st.append(f'<rect x="480" y="{y:.0f}" width="120" height="4" fill="#fff" opacity=".5"/>')
    s.append(f'<g clip-path="url(#stc)">{"".join(st)}</g>')
    s.append(P(head, "none", 4.5))
    for k in range(14):   # static fizz escaping the head
        x, y = r.uniform(470, 610), r.uniform(700, 860)
        if 492 < x < 588 and 726 < y < 852: continue
        g = r.randint(120, 240)
        s.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{r.choice((4,6))}" height="3" fill="rgb({g},{g},{g})"/>')
    s.append(tiny(540, 700, "NO FACE.", 36, "#e8e8e8", 0))
    return "\n".join(s)

# ------------------------------------------------------------------ THE SIREN (rusted skeletal giant, gramophone-horn head)
def siren():
    B, BS, RU = "#9a8466", "#6e5c44", "#7a3a1a"
    s = []
    for sx in (-1, 1):
        s.append(tlimb([(540 + sx * 26, 1140, 16), (540 + sx * 40, 1320, 12), (540 + sx * 34, 1480, 10)], B, BS))
        s.append(f'<circle cx="{540+sx*40}" cy="1320" r="11" fill="{B}" stroke="{OUT}" stroke-width="3"/>')
        s.append(P(f"M{540+sx*20},1474 L{540+sx*58},1478 L{540+sx*60},1498 L{540+sx*18},1498 Z", BS, 3))
    s.append(P("M500,1110 C510,1090 570,1090 580,1110 L588,1150 L492,1150 Z", B, 4))          # pelvis
    s.append(L("M540,1110 C548,1040 556,960 570,900 C576,870 574,850 566,830", OUT, 22) + L("M540,1110 C548,1040 556,960 570,900 C576,870 574,850 566,830", B, 13))
    for k in range(6):   # ribs
        y = 930 + k * 28
        w = 70 - abs(k - 2) * 8
        s.append(L(f"M{560-w},{y+12} C{560-w},{y-14} {560+w},{y-14} {560+w},{y+12}", OUT, 10) + L(f"M{560-w},{y+12} C{560-w},{y-14} {560+w},{y-14} {560+w},{y+12}", B, 5))
    s.append(L("M500,900 L630,890", OUT, 14) + L("M500,900 L630,890", B, 8))
    for sx, x0 in ((-1, 500), (1, 630)):   # long bony arms
        pl = [(x0, 900, 14), (x0 + sx * 40, 1080, 11), (x0 + sx * 30, 1290, 9)]
        s.append(tlimb(pl, B, BS))
        for k in range(4):
            d = f"M{x0+sx*30},1296 L{x0+sx*(22+k*7)},{1350+k*6} L{x0+sx*(18+k*7)},{1380+k*6}"
            s.append(L(d, OUT, 7) + L(d, B, 3.5))
    for k in range(18):   # rust blotches
        x, y = random.Random(k).uniform(500, 620), random.Random(k + 40).uniform(900, 1400)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{4+k%4}" fill="{RU}" opacity=".7"/>')
    # gramophone horn head on a crooked neck
    s.append(L("M566,830 C560,800 540,790 520,780", OUT, 22) + L("M566,830 C560,800 540,790 520,780", "#8a6a2a", 12))
    s.append(P("M528,790 C480,770 452,730 440,690 C470,660 540,650 590,664 C590,710 560,760 528,790 Z", "#9a6a2a", 5))
    s.append(F("M528,790 C500,760 488,730 486,700 C520,690 560,690 590,664 C590,710 560,760 528,790 Z", "#6a4418"))
    s.append(P("M440,690 C430,640 520,610 600,640 C640,656 610,700 590,712 C540,724 470,724 440,690 Z", "#b88a3a", 5))
    s.append(P("M460,684 C456,654 520,636 584,652 C608,662 596,690 580,698 C540,708 484,708 460,684 Z", "#140804", 3))
    s.append(f'<ellipse cx="524" cy="676" rx="22" ry="12" fill="#ff3a14" opacity=".8" filter="url(#glow)"/>')
    for k in range(5):
        s.append(f'<circle cx="{456+k*34}" cy="{700 - abs(k-2)*6}" r="3" fill="{RU}"/>')
    s.append(L("M600,630 Q630,600 650,620 M612,610 Q650,570 674,600", "#f3e3b8", 4))     # it's calling
    s.append(tiny(540, 590, "DON'T ANSWER.", 32, "#ffd0b0", 0))
    return "\n".join(s)

# ------------------------------------------------------------------ BLOODY MARY (pale Victorian ghost, ornate mirror)
def bloody_mary():
    s = []
    s.append(P("M460,1480 L620,1480 L600,1440 L480,1440 Z", "#4a2e1a", 4))
    s.append(L("M540,1440 L540,1380", OUT, 18) + L("M540,1440 L540,1380", "#6a4426", 10))
    for k in range(10):   # ornate scrollwork round the frame
        a = math.pi * 2 * k / 10
        x, y = 540 + 128 * math.cos(a), 1080 + 300 * math.sin(a)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="16" fill="#c9a04a" stroke="{OUT}" stroke-width="3.5"/>')
    s.append(P("M540,760 C590,760 600,790 600,790 C640,800 666,880 666,1080 C666,1280 630,1384 540,1384 C450,1384 414,1280 414,1080 "
               "C414,880 440,800 480,790 C480,790 490,760 540,760 Z", "#c9a04a", 6))
    s.append(P("M540,804 C612,804 636,890 636,1080 C636,1262 612,1356 540,1356 C468,1356 444,1262 444,1080 C444,890 468,804 540,804 Z", "#1a2230", 4))
    s.append(P("M500,1200 C490,1120 500,1100 540,1096 C580,1100 590,1120 580,1200 L600,1356 L480,1356 Z", "#e8e4dc", 3.5))   # white gown
    s.append(P("M510,1104 L570,1104 L566,1130 L514,1130 Z", "#f6f2ea", 2.5))                                                  # lace collar
    s.append(P("M496,1000 C496,944 584,944 584,1000 C584,1064 566,1100 540,1102 C514,1100 496,1064 496,1000 Z", "#e6e8ec", 4))
    s.append(P("M490,1004 C480,930 600,930 590,1004 C584,970 560,956 540,958 C520,956 496,970 490,1004 Z", "#1a1416", 3.5))
    s.append(f'<circle cx="540" cy="930" r="22" fill="#1a1416" stroke="{OUT}" stroke-width="3"/>')
    for ex in (522, 558):
        s.append(F(f"M{ex-11},1018 C{ex-5},1008 {ex+5},1008 {ex+11},1020 C{ex+5},1030 {ex-5},1030 {ex-11},1018 Z", "#050304"))
        s.append(f'<circle cx="{ex}" cy="1019" r="2.5" fill="#cfe4ff"/>')
        s.append(L(f"M{ex},1030 L{ex+1},1076", "#a01020", 3.5))
    s.append(P("M530,1068 Q540,1062 550,1068 Q540,1080 530,1068 Z", "#5a0a12", 2.5))
    s.append(f'<rect x="450" y="810" width="180" height="540" fill="#bcd8ff" opacity=".08"/>')
    s.append(F("M470,860 C500,830 520,826 540,824 C500,860 480,900 470,960 Z", "#9fb4c8", 'opacity=".3"'))
    s.append(P("M650,1420 L670,1420 L668,1480 L652,1480 Z", "#efe6d0", 3))
    s.append(F("M660,1396 C668,1408 666,1420 660,1422 C654,1420 652,1408 660,1396 Z", "#ffcf5a", 'filter="url(#glow)"'))
    s.append(tiny(540, 724, "SAY IT 3X.", 36, "#ffb0a0", 0))
    return "\n".join(s)

def scp096():
    return G.scp096().replace("DON'T LOOK AT ITS FACE", "DON'T LOOK.").replace('font-size:24px', 'font-size:36px')

# ------------------------------------------------------------------ THE SKINWALKER (upright deer-skull creature)
def skinwalker():
    FU, FS, BO = "#4e4236", "#342a20", "#e8e0cc"
    s = []
    for sx in (-1, 1):   # digitigrade legs
        s.append(tlimb([(540 + sx * 26, 1150, 40), (540 + sx * 54, 1290, 30), (540 + sx * 30, 1400, 18), (540 + sx * 34, 1484, 14)], FU, FS))
        s.append(P(f"M{540+sx*24},1478 L{540+sx*46},1478 L{540+sx*42},1498 L{540+sx*28},1498 Z", "#141010", 3))
    s.append(P("M484,880 C500,860 580,860 596,880 L604,1000 L586,1170 L494,1170 L476,1000 Z", FU, 5))
    s.append(F("M560,866 L596,880 L604,1000 L586,1170 L568,1170 C580,1060 580,950 560,866 Z", FS))
    for k in range(5):
        s.append(L(f"M{504},{930+k*24} Q540,{920+k*24} {576},{930+k*24}", "#2a2018", 3))
    for k in range(20):
        x, y = random.Random(k).uniform(490, 590), random.Random(k + 7).uniform(890, 1160)
        s.append(L(f"M{x:.0f},{y:.0f} l{random.Random(k+3).uniform(-5,5):.0f},14", "#6a5a48", 2))
    for sx in (-1, 1):   # far too long arms
        s.append(tlimb([(540 + sx * 54, 890, 26), (540 + sx * 92, 1080, 20), (540 + sx * 84, 1330, 15)], FU, FS))
        for k in range(4):
            d = f"M{540+sx*84},1336 L{540+sx*(74+k*8)},{1392+k*6}"
            s.append(L(d, OUT, 8) + L(d, "#2a2420", 4))
    s.append(P("M524,826 L556,826 L560,880 L520,880 Z", FU, 3.5))
    # deer skull, tilted
    sk = []
    for sx in (-1, 1):   # broken antlers
        a = f"M{540+sx*30},716 C{540+sx*50},670 {540+sx*80},660 {540+sx*96},620 M{540+sx*70},668 L{540+sx*62},630 M{540+sx*88},644 L{540+sx*110},638"
        sk.append(L(a, OUT, 14) + L(a, "#cfc2a6", 7))
    sk.append(P("M540,700 C590,700 600,740 590,780 C584,808 566,830 560,860 C556,884 548,900 540,902 C532,900 524,884 520,860 "
                "C514,830 496,808 490,780 C480,740 490,700 540,700 Z", BO, 5))
    sk.append(F("M560,706 C596,720 598,760 590,780 C580,810 566,834 560,860 C556,884 548,900 540,902 C560,840 572,760 560,706 Z", "#b9ae96"))
    for sx in (-1, 1):
        sk.append(P(f"M{540+sx*12},746 C{540+sx*12},730 {540+sx*42},728 {540+sx*42},752 C{540+sx*42},772 {540+sx*16},772 {540+sx*12},746 Z", "#050303", 3))
        sk.append(f'<circle cx="{540+sx*27}" cy="752" r="2.6" fill="#f6f2e0"/>')
    sk.append(P("M532,870 L548,870 L546,892 L534,892 Z", "#3a2a1a", 2))
    sk.append(L("M520,800 L530,830 M560,800 L550,830", "#8a7e66", 2.5))
    s.append(f'<g transform="rotate(-9 540 860)">{"".join(sk)}</g>')
    s.append(tiny(560, 600, "NOT YOUR DOG.", 32, "#e8dcc0", 0))
    return "\n".join(s)

# ------------------------------------------------------------------ CHEEMS (wildcard)
def cheems():
    T, TS, W = "#d99a52", "#b47838", "#f4ead8"
    s = []
    s.append(P("M470,1470 C440,1380 450,1240 540,1220 C630,1240 640,1380 610,1470 Z", T, 5))       # sitting body
    s.append(P("M504,1250 C520,1240 560,1240 576,1250 C592,1330 584,1420 560,1470 L520,1470 C496,1420 488,1330 504,1250 Z", W, 3.5))
    s.append(P("M610,1440 C690,1430 700,1360 660,1340 C640,1334 630,1360 650,1376 C660,1392 640,1410 600,1410 Z", T, 4))   # tail
    for sx in (-1, 1):
        s.append(P(f"M{540+sx*30},1430 L{540+sx*30},1490 C{540+sx*30},1500 {540+sx*58},1500 {540+sx*58},1490 L{540+sx*56},1430 Z", W, 3.5))
    for sx in (-1, 1):   # ears
        s.append(P(f"M{540+sx*40},1100 L{540+sx*70},1024 L{540+sx*82},1110 Z", T, 4))
        s.append(F(f"M{540+sx*48},1096 L{540+sx*68},1046 L{540+sx*74},1100 Z", "#efc8a0"))
    s.append(P("M540,1084 C610,1084 636,1130 632,1180 C628,1240 590,1262 540,1262 C490,1262 452,1240 448,1180 C444,1130 470,1084 540,1084 Z", T, 5))
    s.append(P("M478,1180 C490,1146 520,1150 540,1166 C560,1150 590,1146 602,1180 C604,1230 576,1256 540,1256 C504,1256 476,1230 478,1180 Z", W, 3))
    for sx in (-1, 1):
        s.append(f'<ellipse cx="{540+sx*30}" cy="1150" rx="9" ry="7" fill="#1a120c"/>')
        s.append(f'<circle cx="{540+sx*30-2}" cy="1147" r="2.2" fill="#fff"/>')
        s.append(f'<ellipse cx="{540+sx*26}" cy="1124" rx="6" ry="4" fill="{W}" stroke="{OUT}" stroke-width="1.5"/>')   # brow dots
    s.append(P("M528,1182 C528,1172 552,1172 552,1182 C552,1192 528,1192 528,1182 Z", "#1a120c", 2))
    s.append(L("M540,1190 L540,1204 M522,1206 Q531,1214 540,1204 Q549,1214 558,1206", OUT, 3))
    s.append(f'<ellipse cx="540" cy="1218" rx="8" ry="6" fill="#e07a7a" stroke="{OUT}" stroke-width="2"/>')
    s.append(tiny(540, 1020, "much containment.", 40, "#fff3c4", -6, "Caveat"))
    s.append(tiny(600, 1290, "bonk", 22, "#ffd9a0", 10, "Caveat"))
    return "\n".join(s)

# ------------------------------------------------------------------ THE SMILE ENTITY
def smile():
    s = []
    s.append('<ellipse cx="540" cy="1060" rx="140" ry="420" fill="#000" opacity=".45" filter="url(#b24)"/>')
    body = ("M540,720 C590,720 606,770 600,820 C640,850 650,900 646,960 C650,1080 640,1220 620,1300 C630,1380 640,1440 626,1494 "
            "L596,1470 L580,1494 L560,1460 L540,1494 L520,1460 L500,1494 L484,1470 L454,1494 C440,1440 450,1380 460,1300 C440,1220 430,1080 434,960 "
            "C430,900 440,850 480,820 C474,770 490,720 540,720 Z")
    s.append(P(body, "#060507", 4))
    for sx in (-1, 1):
        a = f"M{540+sx*96},900 C{540+sx*140},1000 {540+sx*150},1140 {540+sx*130},1260"
        s.append(L(a, "#060507", 30))
        for k in range(4):
            s.append(L(f"M{540+sx*130},1260 L{540+sx*(118+k*10)},{1310+k*4}", "#060507", 6))
    s.append('<path d="M470,800 C500,850 580,850 612,800 C596,872 486,872 470,800 Z" fill="#fff6d6" filter="url(#glow)"/>')
    for k in range(9):
        x = 482 + k * 14
        y0 = 806 + 34 * math.sin(math.pi * (k + .5) / 9)
        s.append(L(f"M{x},{y0-18:.0f} L{x},{y0+4:.0f}", "#060507", 2.5))
    s.append(L("M474,816 C500,846 582,846 608,816", "#060507", 3))
    for sx in (-1, 1):
        s.append(f'<ellipse cx="{540+sx*28}" cy="772" rx="9" ry="4" fill="#fff6d6" filter="url(#glow)" transform="rotate({sx*12} {540+sx*28} 772)"/>')
    s.append(tiny(540, 680, "SMILE BACK.", 34, "#fff6d6", 0))
    return "\n".join(s)

# ------------------------------------------------------------------ THE BACTERIA (tangled black wire humanoid)
def bacteria():
    r = random.Random(11)
    s = ['<ellipse cx="540" cy="1080" rx="110" ry="380" fill="#000" opacity=".3" filter="url(#b24)"/>']
    parts = [((540, 770), 34, 40, 18), ((540, 960), 44, 120, 60), ((540, 1120), 40, 60, 26)]
    for sx in (-1, 1):
        parts.append(((540 + sx * 30, 1310), 14, 170, 34))
        parts.append(((540 + sx * 74, 1080), 12, 200, 30))
    for (cx, cy), rx, ry, n in parts:
        for k in range(n):
            x0, y0 = cx + r.uniform(-rx, rx), cy + r.uniform(-ry, ry)
            x1, y1 = cx + r.uniform(-rx, rx), cy + r.uniform(-ry, ry)
            c1 = (x0 + r.uniform(-50, 50), y0 + r.uniform(-50, 50)); c2 = (x1 + r.uniform(-50, 50), y1 + r.uniform(-50, 50))
            d = f"M{x0:.0f},{y0:.0f} C{c1[0]:.0f},{c1[1]:.0f} {c2[0]:.0f},{c2[1]:.0f} {x1:.0f},{y1:.0f}"
            s.append(L(d, "#050505", r.choice((2.5, 3.5, 5))))
    for sx in (-1, 1):   # wire fingers trailing to the floor
        for k in range(5):
            d = f"M{540+sx*74},1270 C{540+sx*(80+k*6)},1320 {540+sx*(60+k*10)},1360 {540+sx*(70+k*12)},{1420+k*10}"
            s.append(L(d, "#050505", 2.5))
    s.append(f'<circle cx="528" cy="764" r="4" fill="#f6f2d0"/><circle cx="552" cy="768" r="3" fill="#f6f2d0"/>')
    s.append(tiny(540, 680, "LEVEL 0.", 38, "#e6d36a", 0))
    return "\n".join(s)

# ------------------------------------------------------------------ THE WENDIGO, frost-covered
def wendigo():
    r = random.Random(21)
    s = [M.wendigo()]
    for k in range(70):
        x, y = r.uniform(430, 650), r.uniform(640, 1480)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(1.5,4):.1f}" fill="#eaf6ff" opacity="{r.uniform(.5,.95):.2f}"/>')
    for k in range(10):
        x, y = r.uniform(460, 620), r.uniform(900, 1300)
        s.append(f'<path d="M{x:.0f},{y:.0f} l5,0 l-2.5,{r.uniform(14,30):.0f} Z" fill="#dff2ff" stroke="{OUT}" stroke-width="1.2"/>')
    return "\n".join(s)

# ------------------------------------------------------------------ THE PLAGUE DOCTOR
def plague():
    C, CS = "#141216", "#0a090c"
    s = []
    s.append(P("M470,880 C440,1000 420,1240 410,1490 L670,1490 C660,1240 640,1000 610,880 C580,860 500,860 470,880 Z", C, 5))
    s.append(F("M580,870 C610,880 640,1000 660,1240 L670,1490 L610,1490 C620,1240 610,1000 580,870 Z", CS))
    for k in range(5):
        s.append(L(f"M{480+k*28},{960+k*6} C{470+k*28},1150 {460+k*30},1300 {450+k*34},1480", "#26222a", 3))
    s.append(L("M440,1100 L420,1496", OUT, 16) + L("M440,1100 L420,1496", "#5a3a22", 9))      # cane
    s.append(f'<circle cx="440" cy="1096" r="14" fill="#c9a04a" stroke="{OUT}" stroke-width="3"/>')
    s.append(tlimb([(492, 900, 30), (460, 1000, 24), (446, 1090, 20)], C, CS))
    s.append(P("M430,1080 L462,1080 L464,1112 L428,1112 Z", "#2a2420", 3))
    s.append(tlimb([(590, 900, 30), (640, 980, 24), (650, 1060, 20)], C, CS))
    s.append(P("M636,1050 L666,1050 L668,1082 L634,1082 Z", "#2a2420", 3))
    s.append(P("M640,990 L662,990 L664,1010 C680,1020 682,1060 652,1064 C624,1062 624,1020 640,1010 Z", "#3aff7a", 3.5, 'opacity=".9"'))
    s.append('<circle cx="652" cy="1036" r="40" fill="#3aff7a" opacity=".35" filter="url(#b10)"/>')
    s.append(f'<circle cx="652" cy="1036" r="12" fill="#cfffe0" filter="url(#glow)"/>')
    # bird mask
    s.append(P("M500,760 C500,716 580,716 580,760 L584,840 C560,866 520,866 496,840 Z", "#e6dcc4", 4.5))
    s.append(P("M500,800 C470,820 430,860 396,920 C440,900 488,872 520,846 Z", "#d8ccb0", 4.5))
    s.append(L("M500,820 C470,846 440,880 410,910", "#a89a7e", 2.5))
    for k in range(3):
        s.append(L(f"M{470-k*20},{826+k*22} L{478-k*20},{840+k*22}", "#8a7e66", 2.5))
    for sx, ex in ((-1, 520), (1, 562)):
        s.append(f'<circle cx="{ex}" cy="780" r="15" fill="#0a1a10" stroke="#8a7a50" stroke-width="5"/>')
        s.append(f'<circle cx="{ex}" cy="780" r="9" fill="#3aff7a" opacity=".7" filter="url(#glow)"/>')
    s.append(L("M535,780 L547,780", "#8a7a50", 4))
    s.append(P("M480,740 L600,740 L604,756 L476,756 Z", C, 3))
    s.append(P("M488,740 C488,690 592,690 592,740 Z", C, 4.5))
    s.append(P("M430,744 C430,724 650,724 650,744 C650,760 430,760 430,744 Z", C, 4.5))
    s.append(tiny(540, 660, "I AM THE CURE.", 32, "#9affb8", 0))
    return "\n".join(s)

# ------------------------------------------------------------------ THE ALTERNATE (uncanny face in an old CRT)
def alternate():
    s = []
    for x in (450, 630):
        s.append(L(f"M{x},1340 L{x + (-20 if x < 540 else 20)},1494", OUT, 14) + L(f"M{x},1340 L{x + (-20 if x < 540 else 20)},1494", "#4a3020", 8))
    s.append(P("M420,1330 L660,1330 L660,1360 L420,1360 Z", "#5a3a22", 4))
    s.append(L("M520,1010 L470,900 M560,1010 L620,890", OUT, 6) + L("M520,1010 L470,900 M560,1010 L620,890", "#9a9a9a", 3))
    s.append(f'<circle cx="470" cy="898" r="7" fill="#9a9a9a" stroke="{OUT}" stroke-width="2.5"/><circle cx="620" cy="888" r="7" fill="#9a9a9a" stroke="{OUT}" stroke-width="2.5"/>')
    s.append(P("M390,1010 L690,1010 L690,1330 L390,1330 Z", "#c9bc9e", 6))
    s.append(F("M650,1010 L690,1010 L690,1330 L650,1330 Z", "#000", 'opacity=".18"'))
    s.append(P("M412,1034 C470,1024 560,1024 616,1034 C626,1100 626,1240 616,1306 C560,1316 470,1316 412,1306 C402,1240 402,1100 412,1034 Z", "#0e1418", 5))
    s.append('<clipPath id="crt"><path d="M412,1034 C470,1024 560,1024 616,1034 C626,1100 626,1240 616,1306 C560,1316 470,1316 412,1306 C402,1240 402,1100 412,1034 Z"/></clipPath>')
    f = []
    f.append('<rect x="400" y="1020" width="230" height="300" fill="#3a4a50"/>')
    f.append(P("M514,1040 C580,1040 596,1100 594,1180 C592,1280 560,1330 514,1330 C468,1330 436,1280 434,1180 C432,1100 448,1040 514,1040 Z", "#c8cfcc", 3))
    for ex in (466, 562):
        f.append(f'<ellipse cx="{ex}" cy="1150" rx="22" ry="26" fill="#f6f6f0" stroke="{OUT}" stroke-width="3"/>')
        f.append(f'<circle cx="{ex}" cy="1150" r="6" fill="#0a0a0a"/>')
    f.append(P("M444,1236 C480,1270 548,1270 590,1236 C580,1290 452,1290 444,1236 Z", "#1a0a0a", 3))
    for k in range(12):
        x = 452 + k * 11
        f.append(f'<rect x="{x}" y="{1244 + 8*math.sin(math.pi*(k+.5)/12):.0f}" width="8" height="12" fill="#f0ece0"/>')
    for y in range(1030, 1320, 6):
        f.append(f'<rect x="400" y="{y}" width="230" height="2" fill="#000" opacity=".28"/>')
    f.append('<rect x="400" y="1020" width="230" height="300" fill="#9fe0ff" opacity=".12"/>')
    for k, (x, y) in enumerate([(430, 1080), (590, 1060)]):   # hand pressed against the glass
        f.append(f'<g opacity=".55">' + "".join(L(f"M{x+i*9},{y+10} L{x+i*11-6},{y-30}", "#e8ece8", 7) for i in range(4)) + f'<ellipse cx="{x+14}" cy="{y+22}" rx="20" ry="16" fill="#e8ece8"/></g>')
    s.append(f'<g clip-path="url(#crt)">{"".join(f)}</g>')
    s.append(f'<circle cx="660" cy="1080" r="9" fill="#4a4030" stroke="{OUT}" stroke-width="2.5"/><circle cx="660" cy="1114" r="9" fill="#4a4030" stroke="{OUT}" stroke-width="2.5"/>')
    s.append(P("M630,1270 L680,1270 L680,1300 L630,1300 Z", "#9a8e74", 2.5))
    s.append(tiny(540, 860, "LET ME IN.", 38, "#cfe8ff", 0))
    return "\n".join(s)

def printer():
    return G.printer()

# ------------------------------------------------------------------ THE CRAWLER (pale subterranean thing)
def crawler():
    SK, SS = "#d8d2c6", "#a8a094"
    s = []
    for x0, x1 in ((640, 690), (600, 640)):   # folded back legs
        s.append(tlimb([(x0, 1260, 34), (x1 + 40, 1340, 26), (x1, 1440, 18), (x1 - 30, 1488, 14)], SK, SS))
    s.append(P("M420,1200 C470,1140 600,1150 660,1210 C690,1250 670,1300 630,1300 C560,1300 480,1290 440,1280 C410,1260 404,1226 420,1200 Z", SK, 5))
    s.append(F("M440,1270 C500,1290 580,1296 630,1298 C660,1296 676,1270 666,1240 C640,1280 540,1284 440,1270 Z", SS))
    for k in range(7):   # spine
        x = 450 + k * 30
        s.append(f'<ellipse cx="{x}" cy="{1170 + (k-3)**2 * 2}" rx="9" ry="7" fill="{SK}" stroke="{OUT}" stroke-width="2.5"/>')
    for k in range(4):
        s.append(L(f"M{480+k*30},1214 Q{495+k*30},1250 {480+k*30},1280", SS, 3))
    for x0, x1 in ((440, 380), (470, 470)):   # arms reaching, claws hooked over the pedestal
        s.append(tlimb([(x0, 1230, 26), (x1 - 20, 1340, 20), (x1, 1470, 16)], SK, SS))
        for k in range(4):
            d = f"M{x1-12+k*8},1476 L{x1-18+k*10},1500 L{x1-26+k*10},1514"
            s.append(L(d, OUT, 6) + L(d, "#efece6", 3))
    s.append(P("M360,1160 C360,1110 440,1100 460,1150 C470,1190 450,1230 410,1236 C380,1236 360,1200 360,1160 Z", SK, 5))
    for ex, ey in ((388, 1160), (430, 1156)):
        s.append(f'<ellipse cx="{ex}" cy="{ey}" rx="12" ry="9" fill="#ffffff" filter="url(#glow)"/>')
        s.append(f'<circle cx="{ex}" cy="{ey}" r="3" fill="#cfe8ff"/>')
    s.append(P("M378,1196 C400,1214 430,1214 446,1194 L440,1218 C420,1232 398,1230 384,1216 Z", "#2a0a0a", 3))
    for k in range(6):
        s.append(F(f"M{386+k*10},1200 l3,8 l3,-8 Z", "#f4f0e6"))
    return '<g transform="translate(34,0)">' + "\n".join(s) + "</g>"

def mothman():
    return M.mothman()

def krampus():
    return G.krampus()
