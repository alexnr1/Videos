"""New hallway monsters, drawn centred on cx=540 with feet on y=1500 (same frame as ward9/lineup2.py)."""
import math, random, sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from lineup2 import P, F, L, limb, tlimb, rot, chain, OUT, pts

FLOOR = 1500
rng = random.Random(21)

def shadow(rx=110):
    return f'<ellipse cx="540" cy="{FLOOR+6}" rx="{rx}" ry="13" fill="#000" opacity=".6"/>'

def glow_eye(x, y, r=4, col="#ff2a1a", halo=14):
    return (f'<circle class="eye" cx="{x:.1f}" cy="{y:.1f}" r="{halo}" fill="{col}" opacity=".55" filter="url(#b10)"/>'
            f'<circle class="eye" cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff4ec" filter="url(#glow)"/>')

# ------------------------------------------------------------------ THE HAT MAN
def hat_man():
    C, CS, CH = "#1c1e28", "#111219", "#373b4d"
    s = [shadow(120)]
    for sx in (-1, 1):
        s.append(limb(f"M{540+sx*22},1400 L{540+sx*24},1478", 18, "#15161d"))
        s.append(P(f"M{540+sx*14},1474 L{540+sx*40},1474 L{540+sx*48},1496 L{540+sx*8},1498 Z", "#0d0d12", 3.5))
    coat = ("M470,820 C500,806 580,806 610,820 L640,900 L652,1120 L676,1420 L640,1432 L600,1418 L560,1436 "
            "L520,1418 L480,1436 L440,1420 L404,1430 L428,1120 L440,900 Z")
    s.append(P(coat, C, 5))
    s.append(F("M580,812 L610,820 L640,900 L652,1120 L676,1420 L640,1432 L620,1424 L618,1120 L600,900 Z", CS))
    s.append(P("M500,816 L540,900 L580,816 L566,812 L540,860 L514,812 Z", "#2a2d3b", 3.5))     # lapels
    s.append(L("M540,900 L540,1420", CS, 4))
    for y in (960, 1040, 1120):
        s.append(f'<circle cx="552" cy="{y}" r="5" fill="#3d4152" stroke="{OUT}" stroke-width="2"/>')
    s.append(L("M436,1110 L644,1110", "#0c0c11", 12) + L("M436,1110 L644,1110", "#262938", 6))
    # sleeves + long grey fingers
    for sx in (-1, 1):
        sl = [(540+sx*72, 834, 44), (540+sx*98, 1000, 40), (540+sx*104, 1180, 36)]
        s.append(tlimb(sl, C, CS))
        hx = 540 + sx*104
        for k, dx in enumerate((-12, -4, 4, 12)):
            d = f"M{hx+dx},1196 Q{hx+dx*1.3},1260 {hx+dx*1.6+sx*4},{1300+(8 if k in (1, 2) else 0)}"
            s.append(L(d, OUT, 9) + L(d, "#8c8c9c", 4.5))
    # neck + head + hat
    s.append(P("M524,760 L556,760 L558,812 L522,812 Z", "#0a0a0f", 3))
    s.append(P("M540,676 C572,676 590,700 590,734 C590,770 568,792 540,792 C512,792 490,770 490,734 C490,700 508,676 540,676 Z", "#07070b", 4))
    s.append(P("M500,640 C500,596 580,596 580,640 L584,690 L496,690 Z", "#15161d", 4.5))
    s.append(F("M556,604 C572,610 580,624 580,640 L584,690 L566,690 Z", "#0b0b10"))
    s.append(P("M496,676 L584,676 L584,690 L496,690 Z", "#4a1418", 3))
    s.append(P("M420,700 C440,682 640,682 660,700 C640,716 440,716 420,700 Z", "#1a1b23", 4.5))
    s.append(L("M436,698 C470,690 610,690 644,698", CH, 2.4, 'opacity=".7"'))
    for ex in (522, 558):
        s.append(F(f"M{ex-12},738 L{ex+12},734 L{ex+8},744 L{ex-10},746 Z", "#ff2a1a", 'class="eye" filter="url(#glow)"'))
    # smoke curling off the hem
    for k in range(6):
        x = 420 + k * 46
        s.append(f'<ellipse cx="{x}" cy="{1440+rng.uniform(-10,10):.0f}" rx="40" ry="16" fill="#3a3f55" opacity=".35" filter="url(#b10)"/>')
    return "\n".join(s)

# ------------------------------------------------------------------ THE BANSHEE
def banshee():
    H, HS = "#b8c6d8", "#7b8ca4"
    D, DS = "#d7dfe8", "#97a6ba"
    SK = "#dde2e8"
    s = [f'<ellipse cx="540" cy="{FLOOR+6}" rx="120" ry="16" fill="#9fd0ff" opacity=".25" filter="url(#b10)"/>']
    s.append(f'<ellipse cx="540" cy="1100" rx="200" ry="380" fill="#9fd0ff" opacity=".12" filter="url(#b24)"/>')
    # wild hair mass behind
    hair = ("M540,640 C610,630 680,680 690,760 C700,840 740,880 720,960 L700,920 C700,1000 690,1060 660,1120 L650,1040 "
            "L620,1100 L600,1000 L480,1000 L460,1100 L430,1040 L420,1120 C390,1060 380,1000 380,920 L360,960 "
            "C340,880 380,840 390,760 C400,680 470,650 540,640 Z")
    s.append(P(hair, H, 5))
    s.append(F("M600,660 C660,690 690,740 690,800 C700,860 730,900 716,950 L700,920 C700,1000 690,1060 660,1120 L640,1000 C660,900 650,760 600,660 Z", HS))
    for k in range(7):
        x = 410 + k * 40
        s.append(L(f"M{x},{760+abs(k-3)*10} C{x-10},{860} {x+12},{940} {x-4},{1040}", HS, 2.5, 'opacity=".8"'))
    # flowing gown ending in wisps
    gown = ("M486,860 L594,860 C610,940 630,1040 650,1140 C664,1220 690,1300 700,1380 L670,1350 L660,1420 L630,1370 "
            "L610,1450 L580,1380 L560,1470 L536,1390 L512,1460 L494,1380 L470,1440 L456,1370 L430,1420 L420,1350 "
            "L388,1380 C400,1300 418,1220 432,1140 C452,1040 470,940 486,860 Z")
    s.append(P(gown, D, 5))
    s.append(F("M560,870 L594,860 C610,940 630,1040 650,1140 C664,1220 690,1300 700,1380 L670,1350 L660,1420 L630,1370 C620,1200 590,1000 560,870 Z", DS))
    for x in (500, 540, 580):
        s.append(L(f"M{x},900 Q{x+10},1150 {x-6},1400", DS, 3))
    # arms reaching forward
    for sx in (-1, 1):
        s.append(tlimb([(540+sx*48, 880, 26), (540+sx*110, 1000, 20), (540+sx*150, 1100, 15)], SK, "#a9b3c0"))
        hx, hy = 540+sx*152, 1104
        for k, a in enumerate((-30, -10, 10, 30)):
            ex, ey = rot([(hx, hy+70)], a*sx*-1 + (0 if sx < 0 else 0), hx, hy)[0]
            d = f"M{hx},{hy} L{ex:.1f},{ey:.1f}"
            s.append(L(d, OUT, 9) + L(d, SK, 4.5))
    # head, screaming
    s.append(P("M530,820 L550,820 L554,866 L526,866 Z", SK, 3.5))
    s.append(P("M540,690 C578,690 594,722 592,764 C590,808 568,836 540,838 C512,836 490,808 488,764 C486,722 502,690 540,690 Z", SK, 4.5))
    s.append(F("M560,694 C586,708 594,740 590,776 C586,808 568,830 548,836 C572,800 576,740 560,694 Z", "#aeb6c2"))
    for ex in (520, 560):
        s.append(F(f"M{ex-14},748 C{ex-6},738 {ex+6},738 {ex+14},750 C{ex+6},764 {ex-6},764 {ex-14},748 Z", "#0b0f18"))
        s.append(glow_eye(ex, 751, 3.5, "#8fd6ff", 12))
    s.append(P("M524,784 C524,772 556,772 556,784 L560,830 C552,846 528,846 520,830 Z", "#0a0508", 3.5))
    s.append(F("M528,790 C534,786 546,786 552,790 L548,800 L532,800 Z", "#3a0b12"))
    s.append(P("M500,700 C520,660 560,660 580,700 C560,690 520,690 500,700 Z", H, 3))
    return "\n".join(s)

# ------------------------------------------------------------------ W9-017 THE GRINNING SET (weird TV)
def grin_tv():
    s = [shadow(130)]
    for sx in (-1, 1):  # spindly legs
        s.append(limb(f"M{540+sx*60},1250 L{540+sx*90},1380 L{540+sx*70},1480", 12, "#2b2a2e", None, "#55545c"))
        s.append(P(f"M{540+sx*58},1474 L{540+sx*94},1474 L{540+sx*100},1494 L{540+sx*52},1496 Z", "#1a1a1e", 3))
    s.append(P("M420,1060 L660,1060 L670,1260 L410,1260 Z", "#6a4a2e", 5))           # wooden cabinet
    s.append(F("M620,1064 L660,1060 L670,1260 L630,1260 Z", "#4a321e"))
    for y in (1090, 1130, 1170, 1210):
        s.append(L(f"M432,{y} L652,{y}", "#563b23", 2))
    s.append(P("M400,820 L680,820 L690,1070 L390,1070 Z", "#8a6a44", 6))               # TV box
    s.append(F("M640,824 L680,820 L690,1070 L650,1070 Z", "#5e472c"))
    s.append(P("M424,846 C480,836 560,836 616,846 C628,900 628,990 616,1044 C560,1054 480,1054 424,1044 C412,990 412,900 424,846 Z", "#0d1512", 5))
    s.append(F("M434,856 C486,848 556,848 606,856 C616,902 616,986 606,1034 C556,1042 486,1042 434,1034 C426,986 426,902 434,856 Z", "#18322a", 'class="flicker"'))
    s.append(f'<g class="flicker" opacity=".9">'
             + F("M470,920 L500,906 L512,932 Z", "#c8ffe8", 'filter="url(#glow)"') + F("M560,932 L572,906 L602,920 Z", "#c8ffe8", 'filter="url(#glow)"')
             + L("M460,970 Q520,1030 580,970", "#c8ffe8", 6, 'filter="url(#glow)"')
             + "".join(L(f"M{470+k*14},{978+ (k%2)*0} l4,14", "#c8ffe8", 3) for k in range(8)) + "</g>")
    for y in range(860, 1040, 8):
        s.append(f'<line x1="430" y1="{y}" x2="610" y2="{y}" stroke="#000" stroke-width="2" opacity=".25"/>')
    s.append(P("M640,830 L652,830 L652,850 L640,850 Z", "#c33", 2))
    for k in range(2):
        s.append(f'<circle cx="{646}" cy="{880+k*34}" r="9" fill="#3a2a1a" stroke="{OUT}" stroke-width="3"/>')
    s.append(L("M500,820 L460,720 M580,820 L640,700", OUT, 9) + L("M500,820 L460,720 M580,820 L640,700", "#9aa0a8", 4))  # antennae
    return "\n".join(s)

# ------------------------------------------------------------------ THE WENDIGO
def wendigo():
    FU, FS = "#4a4038", "#2e2722"
    BN, BS = "#ddd3bf", "#a89d88"
    s = [shadow(120)]
    for sx in (-1, 1):
        s.append(tlimb([(540+sx*36, 1160, 40), (540+sx*48, 1300, 26), (540+sx*40, 1420, 18), (540+sx*44, 1470, 16)], FU, FS))
        s.append(P(f"M{540+sx*30},1462 L{540+sx*62},1462 L{540+sx*70},1498 L{540+sx*24},1500 Z", "#191413", 3.5))
    torso = ("M470,860 L610,860 L630,960 L616,1080 L600,1180 L480,1180 L464,1080 L450,960 Z")
    s.append(P(torso, FU, 5))
    s.append(F("M560,866 L610,860 L630,960 L616,1080 L600,1180 L570,1180 Z", FS))
    s.append(P("M500,900 L580,900 L586,1040 L494,1040 Z", "#7a6d60", 3.5))   # exposed ribcage
    for i in range(5):
        y = 920 + i*24
        s.append(L(f"M504,{y} Q540,{y-10} 576,{y}", "#3b322b", 4))
    s.append(L("M540,904 L540,1036", "#3b322b", 4))
    # jagged fur edge
    fur = " ".join(f"L{460+k*20},{1180+(16 if k%2 else 0)}" for k in range(8))
    s.append(P(f"M460,1170 {fur} L600,1170 Z", FU, 3))
    for sx in (-1, 1):
        s.append(tlimb([(540+sx*76, 880, 36), (540+sx*104, 1050, 24), (540+sx*112, 1240, 18), (540+sx*116, 1300, 16)], FU, FS))
        hx = 540+sx*116
        for k, dx in enumerate((-12, -4, 4, 12)):
            d = f"M{hx+dx},1300 Q{hx+dx*1.5},1360 {hx+dx*2+sx*6},1410"
            s.append(L(d, OUT, 10) + L(d, "#151112", 5))
    # neck + skull head
    s.append(P("M522,800 L558,800 L566,866 L514,866 Z", FU, 3.5))
    # antlers
    for sx in (-1, 1):
        base = (540+sx*30, 700)
        d = f"M{base[0]},{base[1]} C{540+sx*60},640 {540+sx*110},620 {540+sx*130},540"
        s.append(L(d, OUT, 17) + L(d, BN, 9))
        for (bx, by, ex, ey) in [(540+sx*70, 650, 540+sx*60, 590), (540+sx*104, 618, 540+sx*150, 590), (540+sx*120, 578, 540+sx*104, 520)]:
            d2 = f"M{bx},{by} L{ex},{ey}"
            s.append(L(d2, OUT, 13) + L(d2, BN, 6))
    skull = "M540,690 C580,690 596,716 592,752 C588,780 572,800 562,830 L556,880 L524,880 L518,830 C508,800 492,780 488,752 C484,716 500,690 540,690 Z"
    s.append(P(skull, BN, 5))
    s.append(F("M560,694 C590,710 596,740 590,770 C584,792 570,810 562,840 L556,880 L544,880 C560,820 574,760 560,694 Z", BS))
    for ex in (516, 564):
        s.append(F(f"M{ex-16},740 C{ex-8},726 {ex+8},726 {ex+16},742 C{ex+8},760 {ex-8},760 {ex-16},740 Z", "#060405"))
        s.append(glow_eye(ex, 744, 3.2, "#ff2a1a", 12))
    s.append(F("M532,806 L540,792 L548,806 L544,830 L536,830 Z", "#060405"))
    for k in range(5):
        s.append(F(f"M{526+k*7},866 l3,10 l3,-10 Z", "#f1ead8"))
    return "\n".join(s)

# ------------------------------------------------------------------ MR. WHISKERS (wildcard: an ordinary cat, THREAT: EXTREME)
def cat():
    O, OS, W = "#e08a3a", "#b0632a", "#f4ead8"
    s = [shadow(90)]
    s.append(P("M470,1380 C460,1300 480,1230 540,1220 C600,1230 620,1300 610,1380 L606,1470 L474,1470 Z", O, 5))
    s.append(F("M560,1226 C604,1238 618,1300 610,1380 L606,1470 L570,1470 C590,1380 590,1280 560,1226 Z", OS))
    s.append(P("M510,1300 C520,1280 560,1280 570,1300 L566,1440 L514,1440 Z", W, 3))
    s.append(P("M480,1440 L520,1440 L522,1480 L478,1480 Z M560,1440 L600,1440 L602,1480 L558,1480 Z", W, 3.5))
    tail = "M610,1450 C680,1440 690,1360 650,1300 C640,1286 662,1270 672,1290 C716,1360 700,1470 612,1476"
    s.append(P(tail, O, 4))
    s.append(P("M480,1150 C480,1100 600,1100 600,1150 C604,1210 576,1240 540,1240 C504,1240 476,1210 480,1150 Z", O, 5))
    s.append(P("M484,1130 L490,1070 L524,1110 Z", O, 4) + P("M596,1130 L590,1070 L556,1110 Z", O, 4))
    s.append(F("M494,1118 L496,1088 L514,1110 Z M586,1118 L584,1088 L566,1110 Z", "#f0a7a0"))
    for ex in (516, 564):
        s.append(f'<ellipse cx="{ex}" cy="1162" rx="11" ry="13" fill="#c9e06a" stroke="{OUT}" stroke-width="3"/>')
        s.append(f'<ellipse cx="{ex}" cy="1162" rx="3" ry="11" fill="#111"/>')
    s.append(F("M534,1186 L546,1186 L540,1194 Z", "#e07a8a"))
    s.append(L("M540,1194 Q530,1206 522,1200 M540,1194 Q550,1206 558,1200", OUT, 3))
    for sy in (-1, 1):
        s.append(L(f"M500,{1192+sy*4} L462,{1186+sy*10} M580,{1192+sy*4} L618,{1186+sy*10}", "#3a2a1a", 2))
    s.append(P("M500,1232 L580,1232 L582,1246 L498,1246 Z", "#c22", 3))
    s.append(f'<circle cx="540" cy="1254" r="8" fill="#e6c04a" stroke="{OUT}" stroke-width="2.5"/>')
    return "\n".join(s)

# ------------------------------------------------------------------ THE DOLL
def doll():
    PO, POS = "#efe6dc", "#c9bcae"
    DR, DRS = "#6d2430", "#4a1520"
    s = [shadow(100)]
    for sx in (-1, 1):
        s.append(limb(f"M{540+sx*22},1380 L{540+sx*24},1470", 16, "#e9e3da", "#c4bcb0"))
        s.append(P(f"M{540+sx*12},1466 L{540+sx*38},1466 L{540+sx*42},1494 L{540+sx*6},1496 Z", "#121014", 3.5))
    skirt = "M480,1100 L600,1100 C640,1200 668,1300 676,1390 C620,1410 460,1410 404,1390 C412,1300 440,1200 480,1100 Z"
    s.append(P(skirt, DR, 5))
    s.append(F("M560,1104 L600,1100 C640,1200 668,1300 676,1390 C650,1398 630,1402 610,1404 C606,1300 590,1200 560,1104 Z", DRS))
    s.append(P("M404,1380 C460,1400 620,1400 676,1380 L680,1404 C620,1426 460,1426 400,1404 Z", "#efe9df", 3.5))
    for k in range(9):
        s.append(f'<circle cx="{410+k*33}" cy="{1412}" r="8" fill="#efe9df" stroke="{OUT}" stroke-width="2.5"/>')
    s.append(P("M490,960 L590,960 L600,1104 L480,1104 Z", DR, 4.5))
    s.append(P("M490,960 L590,960 L572,1010 L540,1030 L508,1010 Z", "#efe9df", 3.5))
    s.append(P("M480,1096 L600,1096 L600,1112 L480,1112 Z", "#2a0c12", 3))
    for sx in (-1, 1):
        s.append(tlimb([(540+sx*56, 970, 26), (540+sx*68, 1080, 20), (540+sx*70, 1160, 16)], DR, DRS))
        s.append(P(f"M{540+sx*62},1158 L{540+sx*80},1158 L{540+sx*82},1196 L{540+sx*60},1196 Z", PO, 3))
    # head
    hd = "M540,770 C600,770 626,810 626,862 C626,920 590,960 540,962 C490,960 454,920 454,862 C454,810 480,770 540,770 Z"
    s.append(P(hd, PO, 5))
    s.append(F("M574,776 C606,794 626,826 626,862 C626,916 596,952 560,960 C598,910 600,830 574,776 Z", POS))
    for k in range(6):  # ringlets
        for sx in (-1, 1):
            cx_, cy_ = 540+sx*(86 + (k % 2)*8), 800 + k*30
            s.append(f'<ellipse cx="{cx_}" cy="{cy_}" rx="16" ry="20" fill="#6b3a22" stroke="{OUT}" stroke-width="3"/>')
    s.append(P("M456,850 C460,780 520,760 540,770 C560,760 620,780 624,850 C600,810 570,800 540,806 C510,800 480,810 456,850 Z", "#6b3a22", 4))
    s.append(P("M468,800 C500,740 580,740 612,800 C580,780 500,780 468,800 Z", "#e7d9c4", 3.5))   # bonnet rim
    s.append(f'<circle cx="514" cy="870" r="17" fill="#fff" stroke="{OUT}" stroke-width="3"/><circle cx="514" cy="870" r="9" fill="#3a6aa8"/><circle cx="514" cy="870" r="4" fill="#000"/>')
    s.append(f'<circle cx="568" cy="870" r="17" fill="#050304" stroke="{OUT}" stroke-width="3"/>')
    s.append(glow_eye(568, 870, 3, "#ff2a1a", 10))
    s.append(f'<ellipse cx="496" cy="904" rx="13" ry="8" fill="#e59a9a" opacity=".6"/><ellipse cx="586" cy="904" rx="13" ry="8" fill="#e59a9a" opacity=".6"/>')
    s.append(P("M530,918 Q540,926 550,918 Q540,932 530,918 Z", "#a01828", 2))
    s.append(L("M560,800 L548,836 L566,860 L556,900 M548,836 L530,842", "#3a2a2a", 2.5))     # crack
    return "\n".join(s)

# ------------------------------------------------------------------ THE MOTHMAN
def mothman():
    B, BS = "#25212c", "#16131b"
    WG, WGS = "#3a3344", "#28222f"
    s = [shadow(150)]
    # wings (behind), animated wings get class "wing"
    for sx in (-1, 1):
        w = (f"M{540+sx*40},860 C{540+sx*120},740 {540+sx*200},640 {540+sx*170},600 "
             f"C{540+sx*230},700 {540+sx*240},900 {540+sx*200},1140 L{540+sx*180},1100 L{540+sx*170},1200 "
             f"L{540+sx*140},1140 L{540+sx*120},1260 L{540+sx*90},1150 L{540+sx*60},1200 Z")
        s.append(P(w, WG, 5))
        s.append(F(f"M{540+sx*60},880 C{540+sx*130},780 {540+sx*190},700 {540+sx*170},620 C{540+sx*210},760 {540+sx*200},940 {540+sx*170},1120 Z", WGS))
        for k in range(4):
            s.append(L(f"M{540+sx*50},880 Q{540+sx*(100+k*30)},{900+k*30} {540+sx*(110+k*24)},{1120+k*30}", "#4f465c", 2.5))
    for sx in (-1, 1):
        s.append(limb(f"M{540+sx*26},1240 L{540+sx*34},1360 L{540+sx*26},1468", 14, "#2a2530", None, "#4a4255"))
        for a in (-30, 0, 30):
            ex, ey = rot([(540+sx*26, 1500)], a, 540+sx*26, 1468)[0]
            d = f"M{540+sx*26},1468 L{ex:.1f},{ey:.1f}"
            s.append(L(d, OUT, 9) + L(d, "#3a3440", 4))
    body = "M480,830 C500,780 580,780 600,830 C620,900 626,1000 612,1100 C600,1180 580,1250 540,1260 C500,1250 480,1180 468,1100 C454,1000 460,900 480,830 Z"
    s.append(P(body, B, 5))
    s.append(F("M560,790 C590,800 604,840 612,900 C624,1000 612,1100 590,1200 C578,1240 560,1256 540,1260 C580,1150 600,960 560,790 Z", BS))
    for k in range(9):  # fur ruff
        x = 478 + k*15
        s.append(F(f"M{x},900 L{x+8},940 L{x+15},900 Z", "#463d52"))
    for ex in (512, 568):
        s.append(f'<ellipse class="eye" cx="{ex}" cy="842" rx="34" ry="40" fill="#ff1a12" opacity=".45" filter="url(#b10)"/>')
        s.append(f'<ellipse class="eye" cx="{ex}" cy="842" rx="20" ry="26" fill="#e8141a" stroke="{OUT}" stroke-width="3"/>')
        s.append(f'<ellipse class="eye" cx="{ex-5}" cy="834" rx="6" ry="8" fill="#ffb0a0"/>')
    return "\n".join(s)

# ------------------------------------------------------------------ W9-001 THE DUCK (wildcard)
def duck():
    Y, YS = "#f2c831", "#c99a17"
    s = [shadow(100)]
    s.append(P("M440,1400 C430,1320 480,1290 560,1300 C640,1300 670,1350 650,1420 C640,1470 460,1480 440,1400 Z", Y, 5))
    s.append(F("M600,1302 C650,1316 670,1360 650,1420 C644,1450 600,1468 560,1472 C620,1430 630,1350 600,1302 Z", YS))
    s.append(P("M470,1350 C500,1330 540,1340 560,1370 C530,1380 490,1380 470,1350 Z", YS, 3))
    s.append(P("M500,1240 C500,1190 580,1190 580,1240 C584,1290 560,1310 540,1310 C514,1310 496,1290 500,1240 Z", Y, 5))
    s.append(P("M574,1250 C610,1240 628,1254 620,1264 C610,1276 590,1272 572,1270 Z", "#f07a1a", 3.5))
    s.append(f'<circle cx="548" cy="1236" r="7" fill="#111"/><circle cx="550" cy="1233" r="2.4" fill="#fff"/>')
    s.append(L("M440,1320 L420,1300 M430,1290 L410,1270", "#c99a17", 3))
    return "\n".join(s)
