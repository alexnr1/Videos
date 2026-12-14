"""Lineup legends for ep02, drawn centred on cx=540 with feet on y=1500 (lineup2 frame)."""
import math, random, sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from lineup2 import P, F, L, limb, tlimb, rot, chain, OUT, pts
import monsters as M

rng = random.Random(42)

def eye(x, y, rx=9, ry=7, iris="#3a2a1a", pupil=3.5, look=(0, 0), lid=True):
    s = P(f"M{x-rx},{y} Q{x},{y-ry*1.6} {x+rx},{y} Q{x},{y+ry*1.4} {x-rx},{y} Z", "#f3ece0", 2.5)
    s += f'<circle cx="{x+look[0]}" cy="{y+look[1]}" r="{ry*.75:.1f}" fill="{iris}"/><circle cx="{x+look[0]}" cy="{y+look[1]}" r="{pupil}" fill="#0b0806"/>'
    s += f'<circle cx="{x+look[0]-2}" cy="{y+look[1]-2}" r="1.6" fill="#fff"/>'
    if lid:
        s += L(f"M{x-rx-2},{y-1} Q{x},{y-ry*1.9} {x+rx+2},{y-1}", OUT, 3.2)
    return s

def floating(x, y, txt, size=34, col="#fff3c4", rotdeg=-6):
    return (f'<g transform="rotate({rotdeg} {x} {y})"><text x="{x}" y="{y}" text-anchor="middle" '
            f'style="font-family:Anton;font-size:{size}px" fill="{col}" stroke="#120c08" stroke-width="7" '
            f'stroke-linejoin="round" paint-order="stroke">{txt}</text></g>')

# ------------------------------------------------------------------ SCP-173 (concrete sculpture)
def scp173():
    C, CS, CH = "#a39d90", "#716b60", "#c6c0b2"
    s = []
    for sx in (-1, 1):
        s.append(P(f"M{540+sx*20},1360 L{540+sx*62},1360 L{540+sx*66},1500 L{540+sx*16},1500 Z", C, 5))
    s.append(P("M470,1060 C480,1030 600,1030 612,1060 L626,1250 C628,1330 600,1370 540,1372 C480,1370 452,1330 454,1250 Z", C, 5))
    s.append(F("M580,1040 C600,1046 612,1056 612,1060 L626,1250 C628,1330 600,1370 556,1372 C596,1300 600,1140 580,1040 Z", CS))
    for sx in (-1, 1):
        s.append(P(f"M{540+sx*70},1080 L{540+sx*96},1090 L{540+sx*100},1260 L{540+sx*74},1268 Z", C, 4.5))
    s.append(P("M488,880 C488,840 592,840 594,880 L600,990 C600,1030 580,1048 540,1050 C500,1048 480,1030 480,990 Z", C, 5))
    s.append(F("M570,850 C590,858 594,870 594,880 L600,990 C600,1030 584,1046 560,1050 C584,990 586,920 570,850 Z", CS))
    # spray-paint face
    s.append(f'<g opacity=".92">'
             + L("M508,920 C500,900 528,890 532,912 C534,930 512,938 508,922 C506,912 520,906 524,918", "#1f8a3a", 5)
             + L("M556,918 C548,898 578,890 580,910 C582,930 560,938 556,922 C554,912 566,906 572,916", "#1f8a3a", 5)
             + L("M504,978 C520,1000 560,1000 578,976 M512,986 L516,972 M530,992 L532,976 M548,992 L548,976 M564,988 L566,972", "#b4171c", 5)
             + L("M500,890 C520,880 540,884 560,880", "#b4171c", 3) + "</g>")
    for k in range(40):  # concrete pocks
        x, y = rng.uniform(470, 610), rng.uniform(860, 1360)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rng.uniform(1,2.8):.1f}" fill="#5e594f" opacity=".7"/>')
    s.append(L("M600,1200 L640,1180 M486,1300 L446,1320", "#6a4a3a", 6) + L("M600,1200 L640,1180 M486,1300 L446,1320", OUT, 2))   # rebar
    s.append(f'<ellipse cx="560" cy="1496" rx="40" ry="8" fill="#5a1a14" opacity=".55"/>')  # ...the stain
    return "\n".join(s)

# ------------------------------------------------------------------ KUCHISAKE-ONNA
def kuchisake():
    CO, COS = "#b49a72", "#85704f"
    SK = "#ecdccb"
    s = []
    for sx in (-1, 1):
        s.append(limb(f"M{540+sx*22},1410 L{540+sx*24},1470", 15, SK, "#c9b6a2"))
        s.append(P(f"M{540+sx*12},1466 L{540+sx*40},1466 L{540+sx*44},1496 L{540+sx*8},1498 Z", "#5a1414", 3.5))
    coat = "M478,900 L602,900 L630,1100 L650,1420 L430,1420 L450,1100 Z"
    s.append(P(coat, CO, 5))
    s.append(F("M572,904 L602,900 L630,1100 L650,1420 L606,1420 Z", COS))
    s.append(L("M540,920 L536,1416", COS, 4) + L("M450,1130 L630,1130", "#6e5a3e", 10))
    s.append(P("M500,900 L540,980 L580,900 L566,896 L540,946 L514,896 Z", "#9d8460", 3.5))
    for sx in (-1, 1):
        s.append(tlimb([(540+sx*66, 916, 34), (540+sx*84, 1060, 28), (540+sx*80, 1200, 24)], CO, COS))
    s.append(P("M518,1196 L546,1196 L550,1226 L514,1226 Z", SK, 3))      # right hand w/ scissors
    sc = "M612,1180 L640,1400 M632,1180 L604,1400"
    s.append(L(sc, OUT, 12) + L(sc, "#c8ccd4", 6))
    s.append(f'<circle cx="610" cy="1178" r="14" fill="none" stroke="{OUT}" stroke-width="9"/><circle cx="638" cy="1178" r="14" fill="none" stroke="{OUT}" stroke-width="9"/>')
    s.append(f'<circle cx="610" cy="1178" r="14" fill="none" stroke="#9a2a2a" stroke-width="4"/><circle cx="638" cy="1178" r="14" fill="none" stroke="#9a2a2a" stroke-width="4"/>')
    s.append(P("M604,1196 L640,1196 L642,1226 L606,1226 Z", SK, 3))
    # head
    s.append(P("M526,850 L554,850 L556,904 L524,904 Z", SK, 3.5))
    s.append(P("M488,700 C520,660 590,670 600,740 L608,880 L594,960 L580,880 C574,830 560,800 540,798 C520,800 506,830 500,880 L486,960 L474,880 Z", "#0f0c10", 4))
    s.append(P("M540,720 C576,720 594,750 592,792 C590,840 570,866 540,868 C510,866 490,840 488,792 C486,750 504,720 540,720 Z", SK, 4.5))
    s.append(F("M560,724 C586,736 594,766 590,800 C586,838 568,862 548,866 C572,830 576,770 560,724 Z", "#cdb9a5"))
    s.append(P("M482,736 C500,700 580,700 598,736 C580,724 500,724 482,736 Z", "#0f0c10", 3))   # fringe
    s.append(eye(520, 782, 10, 6, "#2a0a0a", 3, (1, 1)))
    s.append(eye(560, 782, 10, 6, "#2a0a0a", 3, (1, 1)))
    s.append(L("M506,766 L530,772 M574,766 L550,772", OUT, 3.5))
    s.append(P("M500,806 C520,800 560,800 580,806 L584,846 C566,866 514,866 496,846 Z", "#f6f3ee", 3.5))     # surgical mask
    s.append(L("M500,806 L488,790 M580,806 L594,790", "#f6f3ee", 2.5))
    s.append(L("M520,820 L560,820 M518,834 L562,834", "#d8d4cc", 2))
    s.append(L("M496,840 C488,836 482,826 480,814 M584,840 C592,836 598,826 600,814", "#a01818", 3))    # the slit, peeking out
    return "\n".join(s)

# ------------------------------------------------------------------ THE GOOSE (meme)
def goose():
    W, WS = "#f4f1ea", "#c9c3b6"
    s = []
    for sx in (-1, 1):
        s.append(limb(f"M{540+sx*18},1400 L{540+sx*20},1480", 9, "#f08a24"))
        s.append(P(f"M{540+sx*20-18},1482 L{540+sx*20+22},1482 L{540+sx*20},1498 Z", "#f08a24", 3))
    s.append(P("M450,1340 C440,1270 500,1240 560,1250 C620,1256 650,1300 640,1360 C630,1410 580,1420 520,1416 C480,1412 456,1390 450,1340 Z", W, 5))
    s.append(F("M560,1254 C618,1262 646,1300 638,1360 C630,1404 590,1416 560,1418 C600,1370 600,1290 560,1254 Z", WS))
    s.append(P("M470,1320 C500,1300 560,1310 590,1340 C560,1360 500,1360 470,1320 Z", "#ddd6c8", 3))
    s.append(P("M546,1256 C540,1180 536,1120 552,1090 L574,1090 C566,1130 568,1190 582,1262 Z", W, 4.5))     # neck
    s.append(P("M540,1060 C540,1030 590,1030 592,1066 C594,1096 570,1104 552,1100 C544,1094 540,1080 540,1060 Z", W, 4.5))
    s.append(P("M588,1058 L638,1068 L588,1084 Z", "#f08a24", 3.5))
    s.append(P("M600,1072 L676,1064 L680,1076 L602,1082 Z", "#c8ccd4", 3))       # the knife
    s.append(P("M590,1068 L606,1066 L606,1082 L590,1084 Z", "#4a2a18", 2.5))
    s.append(f'<circle cx="568" cy="1060" r="5" fill="#111"/>')
    s.append(L("M556,1048 L578,1054", OUT, 3.5))      # angry brow
    s.append(floating(540, 960, "HONK.", 46))
    s.append(floating(540, 1004, "(it has a knife)", 22, "#ffd9a0", -3))
    return "\n".join(s)

# ------------------------------------------------------------------ KRAMPUS
def krampus():
    FU, FS = "#3a2c22", "#251b14"
    s = []
    s.append(P("M600,780 L720,770 L716,980 L604,990 Z", "#8a6a3c", 4))     # basket on back
    for k in range(6):
        s.append(L(f"M604,{800+k*30} L716,{796+k*30}", "#5a4424", 3))
    s.append(P(f"M480,1420 L520,1420 L524,1470 L540,1494 L470,1496 L478,1470 Z", "#1a120c", 3.5))    # hoof
    s.append(limb("M572,1380 L574,1470", 18, "#d7b8a0"))                                              # the one human foot
    s.append(P("M556,1464 L600,1464 L604,1496 L552,1498 Z", "#d7b8a0", 3))
    fur = " ".join(f"L{430+k*18},{1420+(18 if k%2 else 0)}" for k in range(12))
    body = f"M460,860 L620,860 L650,980 L660,1200 L650,1420 {fur} L428,1420 L420,1200 L430,980 Z"
    s.append(P(body, FU, 5))
    s.append(F("M580,866 L620,860 L650,980 L660,1200 L650,1420 L610,1420 C620,1200 610,1000 580,866 Z", FS))
    for k in range(26):
        x, y = rng.uniform(440, 640), rng.uniform(880, 1400)
        s.append(L(f"M{x:.0f},{y:.0f} l{rng.uniform(-6,6):.0f},18", "#5a4636", 2.5))
    s.append(chain([(440, 980), (540, 1060), (650, 980)], 22))
    s.append(chain([(430, 1140), (540, 1220), (660, 1150)], 24))
    for k, (x, y) in enumerate([(474, 1090), (604, 1086)]):
        s.append(P(f"M{x-14},{y} L{x+14},{y} L{x+20},{y+40} L{x-20},{y+40} Z", "#c9a04a", 3.5))   # bells
    for sx in (-1, 1):
        s.append(tlimb([(540+sx*86, 880, 46), (540+sx*110, 1050, 38), (540+sx*112, 1190, 30)], FU, FS))
    s.append(P("M412,1180 L448,1180 L450,1224 L410,1224 Z", "#1a120c", 3))
    for k in range(7):    # birch switch
        a = -18 + k * 6
        x2, y2 = rot([(430, 1440)], a, 430, 1200)[0]
        s.append(L(f"M430,1200 L{x2:.0f},{y2:.0f}", "#e6dccb", 3) + L(f"M430,1200 L{x2:.0f},{y2:.0f}", OUT, 1, 'opacity=".6"'))
    # head
    for sx in (-1, 1):
        horn = f"M{540+sx*28},740 C{540+sx*60},670 {540+sx*120},650 {540+sx*110},590 C{540+sx*104},560 {540+sx*80},570 {540+sx*86},600"
        s.append(L(horn, OUT, 26) + L(horn, "#cfc2a6", 17) + L(horn, "#a89a7e", 5, 'transform="translate(3,3)"'))
    s.append(P("M500,760 C500,720 580,720 580,760 L586,820 C586,870 566,904 540,908 C514,904 494,870 494,820 Z", "#2a1f18", 5))
    s.append(P("M510,840 C520,880 560,880 570,840 L570,880 C560,912 520,912 510,880 Z", "#1a120c", 3))
    for sx in (-1, 1):
        s.append(P(f"M{540+sx*40},760 L{540+sx*84},740 L{540+sx*60},782 Z", "#2a1f18", 3.5))
        s.append(F(f"M{540+sx*22-10},790 L{540+sx*22+10},794 L{540+sx*22+6},802 L{540+sx*22-8},800 Z", "#ffcf3a", 'filter="url(#glow)"'))
        s.append(f'<rect x="{540+sx*22-1.5:.1f}" y="790" width="3" height="12" fill="#111"/>')
    s.append(P("M528,880 C530,940 520,990 540,1010 C556,990 552,940 552,880 Z", "#c8283a", 3.5))      # the tongue
    s.append(F("M524,876 l4,12 l4,-12 Z M548,876 l4,12 l4,-12 Z", "#f1ead8"))
    return "\n".join(s)

# ------------------------------------------------------------------ BLOODY MARY (in her mirror)
def bloody_mary():
    s = []
    s.append(P("M460,1480 L620,1480 L600,1440 L480,1440 Z", "#4a2e1a", 4))
    s.append(L("M540,1440 L540,1380", OUT, 18) + L("M540,1440 L540,1380", "#6a4426", 10))
    s.append(P("M540,780 C630,780 660,880 660,1080 C660,1280 630,1380 540,1380 C450,1380 420,1280 420,1080 C420,880 450,780 540,780 Z", "#c9a04a", 6))
    s.append(P("M540,804 C612,804 636,890 636,1080 C636,1262 612,1356 540,1356 C468,1356 444,1262 444,1080 C444,890 468,804 540,804 Z", "#141922", 4))
    s.append(F("M470,860 C500,830 520,826 540,824 C500,860 480,900 470,960 Z", "#9fb4c8", 'opacity=".25"'))
    # her face inside
    s.append(P("M490,1000 C490,940 590,940 590,1000 C590,1070 570,1110 540,1112 C510,1110 490,1070 490,1000 Z", "#d9d6d2", 4))
    s.append(P("M480,1000 C470,920 610,920 600,1000 L612,1260 L580,1150 L576,1040 C560,980 520,980 504,1040 L500,1150 L468,1260 Z", "#0d0b0e", 4))
    for ex in (520, 560):
        s.append(F(f"M{ex-12},1030 C{ex-6},1020 {ex+6},1020 {ex+12},1032 C{ex+6},1044 {ex-6},1044 {ex-12},1030 Z", "#050304"))
        s.append(L(f"M{ex},1044 L{ex+1},1090", "#a01020", 3.5))     # blood tears
    s.append(P("M526,1078 Q540,1070 554,1078 Q540,1096 526,1078 Z", "#5a0a12", 2.5))
    for k in range(4):   # drips down the glass
        x = 470 + k * 50
        s.append(L(f"M{x},1240 L{x},{1290+k*12}", "#8a0a14", 5))
    s.append(P("M650,1420 L670,1420 L668,1480 L652,1480 Z", "#efe6d0", 3))   # candle
    s.append(F("M660,1396 C668,1408 666,1420 660,1422 C654,1420 652,1408 660,1396 Z", "#ffcf5a", 'filter="url(#glow)"'))
    s.append(floating(540, 740, "SAY IT 3X. I DARE YOU.", 26, "#ffb0a0", 0))
    return "\n".join(s)

# ------------------------------------------------------------------ SCP-096
def scp096():
    SK, SH = "#e6e1da", "#b5aea4"
    s = []
    for sx in (-1, 1):
        s.append(tlimb([(540+sx*20, 1150, 22), (540+sx*26, 1320, 16), (540+sx*24, 1470, 13)], SK, SH))
        s.append(P(f"M{540+sx*14},1462 L{540+sx*44},1462 L{540+sx*50},1496 L{540+sx*10},1498 Z", SK, 3.5))
    s.append(P("M500,900 C520,890 560,890 580,900 L590,1000 L574,1160 L506,1160 L490,1000 Z", SK, 4.5))
    s.append(F("M556,894 L580,900 L590,1000 L574,1160 L556,1160 C570,1080 572,980 556,894 Z", SH))
    for i in range(4):
        s.append(L(f"M512,{930+i*22} Q540,{920+i*22} 568,{930+i*22}", SH, 3))
    s.append(P("M524,1060 C530,1080 550,1080 556,1060", "none", 3))
    # very long arms up to the face
    for sx in (-1, 1):
        s.append(tlimb([(540+sx*48, 910, 18), (540+sx*110, 1080, 14), (540+sx*60, 860, 12), (540+sx*30, 780, 10)], SK, SH))
    s.append(P("M540,700 C576,700 588,736 586,780 C584,820 566,846 540,848 C514,846 496,820 494,780 C492,736 504,700 540,700 Z", SK, 4.5))
    s.append(P("M528,846 L552,846 L556,900 L524,900 Z", SK, 3.5))
    for sx in (-1, 1):   # hands over face, long fingers
        for k in range(4):
            d = f"M{540+sx*30},{790+k*10} L{540+sx*(4-k*2)},{740+k*12}"
            s.append(L(d, OUT, 10) + L(d, SK, 5.5))
    s.append(P("M520,830 C530,860 550,860 560,830 L556,880 C548,896 532,896 524,880 Z", "#1a0a0a", 3))   # jaw open beneath
    s.append(floating(540, 640, "DON'T LOOK AT ITS FACE", 24, "#ffd0c0", 0))
    return "\n".join(s)

# ------------------------------------------------------------------ ROBERT THE DOLL
def robert():
    S, SS = "#f1ede4", "#c9c2b2"
    s = []
    for sx in (-1, 1):
        s.append(limb(f"M{540+sx*22},1380 L{540+sx*24},1470", 18, S, SS))
        s.append(P(f"M{540+sx*10},1466 L{540+sx*40},1466 L{540+sx*44},1496 L{540+sx*6},1498 Z", "#2a1a12", 3.5))
    s.append(P("M478,1000 L602,1000 L616,1260 L604,1390 L476,1390 L464,1260 Z", S, 5))
    s.append(F("M572,1004 L602,1000 L616,1260 L604,1390 L578,1390 Z", SS))
    s.append(P("M478,1000 L602,1000 L590,1060 L540,1110 L490,1060 Z", "#2f4b7a", 4))     # sailor collar
    s.append(L("M488,1050 L540,1100 L592,1050", "#f1ede4", 3))
    s.append(P("M528,1104 L552,1104 L560,1150 L540,1140 L520,1150 Z", "#b01e28", 3))
    s.append(L("M470,1260 L610,1260", SS, 3))
    for sx in (-1, 1):
        s.append(tlimb([(540+sx*68, 1010, 30), (540+sx*80, 1130, 24), (540+sx*82, 1230, 20)], S, SS))
        s.append(P(f"M{540+sx*70},1226 L{540+sx*94},1226 L{540+sx*96},1258 L{540+sx*68},1258 Z", "#c9a98a", 3))
    # stuffed lion toy
    s.append(P("M640,1240 C640,1210 690,1210 690,1240 C690,1280 640,1280 640,1240 Z", "#c9963a", 3.5))
    s.append(f'<circle cx="665" cy="1222" r="22" fill="#9a6a24" stroke="{OUT}" stroke-width="3"/><circle cx="665" cy="1222" r="13" fill="#d9aa4a" stroke="{OUT}" stroke-width="2.5"/>')
    s.append(f'<circle cx="660" cy="1220" r="2" fill="#111"/><circle cx="670" cy="1220" r="2" fill="#111"/>')
    # head
    s.append(P("M540,820 C590,820 612,856 612,906 C612,956 582,992 540,994 C498,992 468,956 468,906 C468,856 490,820 540,820 Z", "#c9a98a", 5))
    s.append(F("M566,826 C596,844 612,876 610,912 C606,956 582,986 556,992 C590,950 592,870 566,826 Z", "#a6876a"))
    s.append(P("M470,880 C468,820 520,800 560,808 C600,816 616,850 610,880 C590,850 560,846 540,850 C510,846 486,856 470,880 Z", "#6a5434", 4))
    s.append(P("M476,830 C500,790 590,786 610,830 L626,836 L460,838 Z", "#f1ede4", 4))          # sailor cap
    s.append(f'<circle cx="514" cy="904" r="10" fill="#111" stroke="{OUT}" stroke-width="3"/><circle cx="566" cy="904" r="10" fill="#111" stroke="{OUT}" stroke-width="3"/>')
    s.append(f'<circle cx="511" cy="901" r="3" fill="#fff"/><circle cx="563" cy="901" r="3" fill="#fff"/>')
    s.append(L("M500,882 L528,890 M580,882 L552,890", OUT, 3))
    s.append(P("M524,948 Q540,958 556,948 Q540,964 524,948 Z", "#6a2a2a", 2.5))
    s.append(L("M486,924 C490,940 500,944 508,940 M594,924 C590,940 580,944 572,940", "#8a6a5a", 2))
    s.append(floating(540, 760, "ASK PERMISSION FIRST", 22, "#fff3c4", 0))
    return "\n".join(s)

# ------------------------------------------------------------------ LA LLORONA
def llorona():
    D, DS = "#e9e4dc", "#b8b0a4"
    s = []
    s.append(f'<ellipse cx="540" cy="1494" rx="140" ry="18" fill="#3a5a7a" opacity=".55"/>')   # puddle
    gown = "M486,900 L594,900 C620,1000 640,1160 664,1300 L690,1480 L650,1462 L620,1486 L590,1462 L560,1488 L530,1462 L500,1486 L470,1462 L440,1484 L392,1480 L416,1300 C440,1160 460,1000 486,900 Z"
    s.append(P(gown, D, 5))
    s.append(F("M560,904 L594,900 C620,1000 640,1160 664,1300 L690,1480 L650,1462 L630,1476 C620,1200 600,1000 560,904 Z", DS))
    for x in (480, 520, 560, 600):
        s.append(L(f"M{x+10},960 Q{x+14},1200 {x},1470", DS, 2.5))
    s.append(P("M480,760 C470,700 610,700 600,760 L640,1100 L590,1000 L560,1080 L540,980 L520,1080 L490,1000 L440,1100 Z", "#f4f1ec", 3.5, 'opacity=".75"'))  # veil
    s.append(P("M500,770 C500,720 580,720 580,770 C582,820 564,850 540,852 C516,850 498,820 500,770 Z", "#cfd4d8", 4))
    s.append(P("M496,760 C490,720 590,720 584,760 L600,900 L572,840 L508,840 L480,900 Z", "#141218", 3.5))
    for sx in (-1, 1):  # hands over face
        s.append(tlimb([(540+sx*50, 910, 24), (540+sx*62, 980, 18), (540+sx*20, 820, 14)], "#d9dde0", "#a8adb2"))
        s.append(P(f"M{540+sx*30},780 L{540+sx*4},782 L{540+sx*2},826 L{540+sx*30},830 Z", "#d9dde0", 3))
    s.append(L("M520,826 L518,860 M562,826 L566,862", "#7aa0c8", 3))
    s.append(floating(540, 650, "¡AY, MIS HIJOS!", 30, "#cfe4ff", 0))
    return "\n".join(s)

# ------------------------------------------------------------------ JERSEY DEVIL
def jersey_devil():
    B, BS = "#4a3a30", "#2e231c"
    s = []
    for sx in (-1, 1):   # wings
        w = f"M{540+sx*40},940 C{540+sx*110},820 {540+sx*190},760 {540+sx*170},700 L{540+sx*190},900 L{540+sx*160},860 L{540+sx*150},990 L{540+sx*120},930 L{540+sx*90},1040 Z"
        s.append(P(w, "#5a2a2a", 5))
        s.append(L(f"M{540+sx*40},940 L{540+sx*170},700 M{540+sx*60},960 L{540+sx*160},860 M{540+sx*70},990 L{540+sx*120},930", "#3a1414", 3))
    tail = "M600,1300 C700,1330 720,1400 680,1460 L700,1470 L670,1490 L668,1460"
    s.append(L(tail, OUT, 14) + L(tail, B, 7))
    for sx in (-1, 1):
        s.append(tlimb([(540+sx*36, 1230, 52), (540+sx*60, 1330, 36), (540+sx*36, 1420, 22), (540+sx*44, 1470, 18)], B, BS))
        s.append(P(f"M{540+sx*28},1466 L{540+sx*64},1466 L{540+sx*68},1498 L{540+sx*24},1498 Z", "#1a120c", 3.5))
    s.append(P("M480,920 C500,880 580,880 600,920 L620,1100 C620,1220 590,1280 540,1282 C490,1280 460,1220 460,1100 Z", B, 5))
    s.append(F("M576,900 C590,906 598,914 600,920 L620,1100 C620,1220 594,1276 556,1282 C600,1180 596,1000 576,900 Z", BS))
    for sx in (-1, 1):
        s.append(tlimb([(540+sx*60, 940, 22), (540+sx*80, 1040, 16), (540+sx*60, 1110, 13)], B, BS))
    # horse/goat head
    s.append(P("M510,880 L570,880 L566,940 L514,940 Z", B, 4))
    s.append(P("M500,800 C500,770 580,770 586,800 L600,860 C604,890 584,904 560,906 L526,906 C500,904 490,880 496,860 Z", B, 5))
    s.append(P("M520,860 C520,840 572,840 574,862 C576,900 520,904 520,860 Z", "#6a5446", 3.5))   # muzzle
    s.append(f'<circle cx="534" cy="876" r="4" fill="#111"/><circle cx="560" cy="876" r="4" fill="#111"/>')
    for sx in (-1, 1):
        h = f"M{540+sx*24},784 C{540+sx*40},740 {540+sx*30},720 {540+sx*50},700"
        s.append(L(h, OUT, 14) + L(h, "#cfc2a6", 7))
        s.append(F(f"M{540+sx*22-10},816 L{540+sx*22+10},820 L{540+sx*22+6},828 L{540+sx*22-8},826 Z", "#ff2a1a", 'filter="url(#glow)"'))
    return "\n".join(s)

# ------------------------------------------------------------------ BLACK-EYED KIDS
def bek():
    s = []
    for cx, hood, h in [(490, "#3a4a5e", 0), (594, "#5e3a3a", 40)]:
        dx = cx - 540
        g = []
        for sx in (-1, 1):
            g.append(limb(f"M{540+sx*16},1380 L{540+sx*18},1470", 15, "#2a2a32"))
            g.append(P(f"M{540+sx*6},1466 L{540+sx*34},1466 L{540+sx*38},1496 L{540+sx*4},1498 Z", "#e8e8ec", 3))
        g.append(P(f"M490,{1100+h} L590,{1100+h} L600,1390 L480,1390 Z", hood, 5))
        g.append(P(f"M510,{1190+h} L570,{1190+h} L576,{1250+h} L504,{1250+h} Z", "#000", 2.5, 'opacity=".25"'))
        for sx in (-1, 1):
            g.append(tlimb([(540+sx*50, 1110+h, 24), (540+sx*56, 1220+h, 20), (540+sx*54, 1300, 16)], hood))
        g.append(P(f"M540,{960+h} C590,{960+h} 600,{1000+h} 600,{1040+h} L604,{1110+h} L476,{1110+h} L480,{1040+h} C480,{1000+h} 490,{960+h} 540,{960+h} Z", hood, 5))
        g.append(P(f"M540,{984+h} C574,{984+h} 584,{1012+h} 584,{1044+h} C584,{1080+h} 564,{1100+h} 540,{1100+h} C516,{1100+h} 496,{1080+h} 496,{1044+h} C496,{1012+h} 506,{984+h} 540,{984+h} Z", "#e6dfd6", 4))
        for ex in (522, 558):
            g.append(f'<ellipse cx="{ex}" cy="{1036+h}" rx="11" ry="12" fill="#030203" stroke="{OUT}" stroke-width="2"/>')
            g.append(f'<circle cx="{ex-3}" cy="{1032+h}" r="2" fill="#fff" opacity=".6"/>')
        g.append(L(f"M528,{1076+h} L552,{1076+h}", "#6a4a4a", 3))
        s.append(f'<g transform="translate({dx},0)">{"".join(g)}</g>')
    s.append(floating(540, 880, "can we come in?", 30, "#e6e0ff", -2))
    return "\n".join(s)

# ------------------------------------------------------------------ GERALD THE PRINTER (meme)
def printer():
    s = []
    for sx in (-1, 1):
        s.append(limb(f"M{540+sx*50},1380 L{540+sx*60},1476", 10, "#2a2a30"))
        s.append(P(f"M{540+sx*60-14},1472 L{540+sx*60+18},1472 L{540+sx*60+22},1496 L{540+sx*60-18},1496 Z", "#1a1a1e", 3))
    s.append(P("M420,1160 L660,1160 L670,1390 L410,1390 Z", "#d9d6cf", 6))
    s.append(F("M610,1164 L660,1160 L670,1390 L620,1390 Z", "#a8a49a"))
    s.append(P("M440,1110 L640,1110 L660,1170 L420,1170 Z", "#c4c0b6", 5))
    s.append(P("M470,1250 L610,1250 L610,1300 L470,1300 Z", "#2a2a30", 4))
    s.append(P("M480,1280 L600,1280 L620,1400 C580,1420 500,1420 460,1400 Z", "#fbfaf6", 3.5))   # paper tongue
    s.append(L("M500,1320 L580,1320 M496,1350 L586,1350", "#bbb", 2))
    s.append(P("M470,1196 L500,1186 L506,1210 L474,1214 Z", "#111", 2.5) + P("M610,1196 L580,1186 L574,1210 L606,1214 Z", "#111", 2.5))
    s.append(L("M462,1180 L510,1196 M618,1180 L570,1196", OUT, 5))
    s.append(f'<circle cx="636" cy="1134" r="7" fill="#ff3a2a" filter="url(#glow)"/>')
    for k in range(4):
        s.append(f'<circle cx="{560+k*16}" cy="{1060-k*36}" r="{18+k*8}" fill="#6a6a6a" opacity="{.5-k*.1:.2f}" filter="url(#b10)"/>')
    s.append(floating(540, 960, "PAPER JAM", 44, "#ffd0b0"))
    s.append(floating(540, 1000, "(again.)", 24, "#ffe9c4", -2))
    return "\n".join(s)

# ------------------------------------------------------------------ re-use from ep01
hat_man, mothman, wendigo, banshee = M.hat_man, M.mothman, M.wendigo, M.banshee
