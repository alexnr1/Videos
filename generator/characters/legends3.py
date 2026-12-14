"""Vault expansion: 14 new cell monsters, drawn centred on cx=540 with feet on y=1500 (lineup frame).
Same conventions as legends.py / legends2.py: thick ink outlines, flat fill + shade strip, glowing eyes
(class "eye" so the page can pulse them), and an optional joke tag floating above."""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lineup2 import P, F, L, limb, tlimb, rot, chain, OUT, pts
from monsters import glow_eye
from legends import eye, floating

FLOOR = 1500

def shadow(rx=120, op=.6):
    return f'<ellipse cx="540" cy="{FLOOR+6}" rx="{rx}" ry="14" fill="#000" opacity="{op}" filter="url(#b10)"/>'

def claws(x, y, n=4, ln=34, spread=9, ang=90, col="#efe9dc", w=3.5):
    o = []
    for k in range(n):
        a = math.radians(ang + (k - (n - 1) / 2) * spread)
        x1, y1 = x + (k - (n - 1) / 2) * 6, y
        x2, y2 = x1 + math.cos(a) * ln, y1 + math.sin(a) * ln
        d = f"M{x1:.1f},{y1:.1f} Q{(x1+x2)/2 + 6:.1f},{(y1+y2)/2:.1f} {x2:.1f},{y2:.1f}"
        o.append(L(d, OUT, w + 3.5) + L(d, col, w))
    return "".join(o)

def mirror(fn):
    """draw fn(sx) for both sides"""
    return "".join(fn(sx) for sx in (-1, 1))

# ------------------------------------------------------------------ THE RAKE (crouched pale thing)
def rake():
    SK, SS = "#d9d3c8", "#a59c8e"
    s = [shadow(150)]
    for sx in (-1, 1):   # folded legs, knees up by the shoulders
        s.append(tlimb([(540 + sx * 62, 1490, 20), (540 + sx * 112, 1250, 30), (540 + sx * 40, 1330, 34)], SK, SS))
        s.append(claws(540 + sx * 66, 1488, 3, 18, 22, 90 - sx * 30))
    s.append(P("M478,1150 C466,1240 486,1336 540,1346 C594,1336 614,1240 602,1150 C590,1104 490,1104 478,1150 Z", SK, 5))
    s.append(F("M560,1114 C596,1124 606,1150 604,1180 C610,1250 596,1330 548,1344 C586,1290 590,1180 560,1114 Z", SS))
    for k in range(5):
        y = 1170 + k * 26
        s.append(L(f"M{500+k*2},{y} Q540,{y+12} {580-k*2},{y}", SS, 3))
    for sx in (-1, 1):   # arms planted far forward, too long
        s.append(tlimb([(540 + sx * 58, 1150, 22), (540 + sx * 150, 1300, 16), (540 + sx * 128, 1478, 12)], SK, SS))
        s.append(claws(540 + sx * 128, 1478, 4, 40, 14, 90 + sx * 20))
    head = "M540,1000 C584,1000 600,1040 598,1080 C596,1124 572,1150 540,1152 C508,1150 484,1124 482,1080 C480,1040 496,1000 540,1000 Z"
    s.append(P(head, SK, 5))
    s.append(F("M560,1004 C590,1016 600,1048 598,1080 C596,1120 576,1146 548,1150 C580,1100 582,1040 560,1004 Z", SS))
    for sx in (-1, 1):   # deep sunken sockets, tiny pin-prick pupils
        ex = 540 + sx * 26
        s.append(P(f"M{ex-sx*20},1052 Q{ex},1036 {ex+sx*18},1060 Q{ex+sx*10},1096 {ex-sx*6},1094 Q{ex-sx*22},1080 {ex-sx*20},1052 Z", "#050405", 3))
        s.append(f'<circle class="eye" cx="{ex}" cy="1070" r="3.2" fill="#f4f0e8"/>')
        s.append(L(f"M{ex-sx*24},1044 L{ex+sx*20},1056", SS, 4))
    s.append(P("M506,1108 C516,1140 564,1140 574,1108 C560,1118 520,1118 506,1108 Z", "#1a0606", 3))   # gaping mouth
    for k in range(7):
        s.append(F(f"M{510+k*9},1111 l3,9 l3,-9 Z", "#efe9dc"))
    s.append(L("M540,1076 l-4,16 l8,0", SS, 3))
    s.append(floating(540, 930, "4:00 AM.", 40, "#e8e2d4", -4))
    return "\n".join(s)

# ------------------------------------------------------------------ CHUPACABRA (spiny goat-sucker)
def chupacabra():
    G, GS, SP = "#7b8463", "#525a40", "#3a2a30"
    s = [shadow(120)]
    s.append(P("M610,1300 C680,1320 700,1400 660,1460 C690,1400 660,1340 606,1330 Z", G, 4))      # tail
    for sx in (-1, 1):   # digitigrade legs
        s.append(tlimb([(540 + sx * 40, 1240, 46), (540 + sx * 74, 1370, 30), (540 + sx * 46, 1440, 16), (540 + sx * 54, 1488, 12)], G, GS))
        s.append(claws(540 + sx * 54, 1486, 3, 16, 30, 90 + sx * 10))
    body = "M470,1060 C470,1000 610,990 620,1070 C630,1150 620,1250 590,1290 C560,1320 520,1320 490,1290 C460,1250 462,1150 470,1060 Z"
    s.append(P(body, G, 5))
    s.append(F("M585,1010 C612,1030 624,1060 622,1100 C626,1180 616,1250 590,1290 C602,1200 604,1080 585,1010 Z", GS))
    for k in range(7):   # quills down the spine
        y = 960 + k * 46; x = 560 + k * 9
        s.append(P(f"M{x-10},{y+30} L{x+34},{y-6} L{x+12},{y+38} Z", SP, 3))
    for k in range(4):
        s.append(L(f"M{500+k*4},{1130+k*30} Q540,{1140+k*30} {580-k*4},{1130+k*30}", GS, 3))
    for sx in (-1, 1):   # small raised claws
        s.append(tlimb([(540 + sx * 66, 1080, 18), (540 + sx * 96, 1160, 14), (540 + sx * 76, 1110, 11)], G, GS))
        s.append(claws(540 + sx * 76, 1108, 3, 22, 20, -90 + sx * 30))
    hd = "M540,860 C600,860 626,900 620,950 C614,1000 580,1040 540,1044 C500,1040 466,1000 460,950 C454,900 480,860 540,860 Z"
    s.append(P(hd, G, 5))
    s.append(F("M572,866 C606,880 624,912 620,950 C616,996 588,1032 552,1042 C594,990 598,910 572,866 Z", GS))
    for sx in (-1, 1):   # almond red eyes, slanted
        ex = 540 + sx * 34
        s.append(P(f"M{ex-sx*22},{938} Q{ex},{902} {ex+sx*24},{918} Q{ex+sx*6},{956} {ex-sx*22},{938} Z", "#2a0606", 3))
        s.append(glow_eye(ex + sx * 2, 928, 5, "#ff2416", 18))
    s.append(P("M512,1000 C526,1014 554,1014 568,1000 L562,1024 C548,1034 532,1034 518,1024 Z", "#2a0a0a", 3))
    for k in range(5):
        s.append(F(f"M{516+k*10},1004 l4,13 l4,-13 Z", "#f4f0e6"))
    s.append(floating(540, 800, "GOAT SUCKER", 36, "#ffb0a0", -5))
    return "\n".join(s)

# ------------------------------------------------------------------ BLACK SHUCK (giant hellhound)
def black_shuck():
    r = random.Random(7)
    K, KS, RIM = "#16131a", "#08070a", "#4a4352"
    s = [shadow(170, .8)]
    def fur(cx, cy, rx, ry, n, amp, a0=0, a1=360):
        p = []
        for k in range(n + 1):
            a = math.radians(a0 + (a1 - a0) * k / n)
            rr = 1 + (amp if k % 2 else -amp * .3) * r.uniform(.6, 1.2)
            p.append((cx + math.cos(a) * rx * rr, cy + math.sin(a) * ry * rr))
        return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in p) + " Z"
    s.append(P(fur(540, 1400, 150, 110, 30, .12), K, 5))                          # haunches
    s.append(P(fur(540, 1210, 112, 150, 30, .13), K, 5))                          # chest
    for sx in (-1, 1):
        s.append(tlimb([(540 + sx * 56, 1260, 42), (540 + sx * 52, 1420, 32), (540 + sx * 54, 1488, 30)], K, KS))
        for k in range(3):
            s.append(L(f"M{540+sx*54-12+k*12},1492 l{sx*2},14", "#cfc8bc", 4))
    for sx in (-1, 1):   # ears
        s.append(P(f"M{540+sx*58},950 L{540+sx*96},852 L{540+sx*104},968 Z", K, 4.5))
    s.append(P(fur(540, 1000, 104, 86, 26, .1), K, 5))                             # head
    s.append(P("M490,1020 C496,990 584,990 590,1020 C596,1070 570,1096 540,1098 C510,1096 484,1070 490,1020 Z", "#0e0c10", 4))   # muzzle
    s.append(f'<ellipse cx="540" cy="1030" rx="20" ry="13" fill="#2a2630" stroke="{OUT}" stroke-width="3"/>')
    for sx in (-1, 1):   # saucer eyes
        ex = 540 + sx * 50
        s.append(f'<circle class="eye" cx="{ex}" cy="970" r="34" fill="#ff3a10" opacity=".45" filter="url(#b10)"/>')
        s.append(f'<circle class="eye" cx="{ex}" cy="970" r="19" fill="#ff5a1a" stroke="{OUT}" stroke-width="3" filter="url(#glow)"/>')
        s.append(f'<circle cx="{ex}" cy="970" r="7" fill="#fff1c8"/>')
    s.append(P("M506,1062 C520,1080 560,1080 574,1062 L566,1090 C550,1100 530,1100 514,1090 Z", "#3a0a08", 3))
    for k in range(5):
        s.append(F(f"M{510+k*13},1064 l5,14 l5,-14 Z", "#efe6d4"))
    s.append(L("M528,1096 C528,1120 532,1140 530,1160", "#cfd8e0", 3, 'opacity=".7"'))   # drool
    s.append(floating(540, 820, "DON'T LOOK BACK.", 34, "#ffb080", -4))
    return "\n".join(s)

# ------------------------------------------------------------------ BABA YAGA (in her mortar, on chicken feet)
def baba_yaga():
    WD, WS, SK, SKS, KER = "#7a5232", "#55381f", "#c9b9a0", "#9c8a70", "#a3201e"
    s = [shadow(120)]
    for sx in (-1, 1):   # chicken feet under the mortar
        x = 540 + sx * 50
        s.append(limb(f"M{x},1430 L{x+sx*6},1478", 10, "#d9a23a"))
        for a in (-40, 0, 40):
            d = f"M{x+sx*6},1478 l{math.sin(math.radians(a))*28:.0f},{18}"
            s.append(L(d, OUT, 11) + L(d, "#d9a23a", 6))
    for sx in (-1, 1):   # bony arms holding the pestle
        s.append(tlimb([(540 + sx * 52, 1130, 22), (540 + sx * 90, 1210, 16), (600, 1250 - (sx + 1) * 40, 14)], "#3a3040", "#2a2230"))
    s.append(P("M470,1110 C480,1060 600,1060 610,1110 L620,1300 L460,1300 Z", "#3a3040", 5))   # shawl
    s.append(L("M612,780 L588,1460", OUT, 22) + L("M612,780 L588,1460", "#9a7650", 14))       # pestle
    s.append(f'<ellipse cx="611" cy="790" rx="22" ry="34" fill="#9a7650" stroke="{OUT}" stroke-width="4"/>')
    s.append(P("M420,1260 L660,1260 L640,1440 C600,1460 480,1460 440,1440 Z", WD, 5))               # mortar
    s.append(F("M600,1262 L660,1260 L640,1440 C624,1448 606,1452 590,1454 C620,1380 616,1300 600,1262 Z", WS))
    s.append(f'<ellipse cx="540" cy="1262" rx="122" ry="20" fill="{WS}" stroke="{OUT}" stroke-width="4"/>')
    for k in range(4):
        s.append(L(f"M{450+k*40},1300 Q{460+k*40},1370 {455+k*40},1430", WS, 3))
    for sx in (-1, 1):   # hands gripping pestle
        s.append(f'<ellipse cx="{600}" cy="{1250 - (sx + 1) * 40}" rx="16" ry="12" fill="{SK}" stroke="{OUT}" stroke-width="3"/>')
        s.append(claws(600, 1250 - (sx + 1) * 40 + 6, 3, 12, 20, 70))
    # head: kerchief, wild hair, huge hooked nose, iron teeth
    for k in range(14):
        a = math.radians(150 + k * 17)
        x1, y1 = 540 + math.cos(a) * 70, 1000 + math.sin(a) * 60
        s.append(L(f"M540,990 Q{(540+x1)/2+8:.0f},{(990+y1)/2:.0f} {x1+math.cos(a)*30:.0f},{y1+math.sin(a)*24+20:.0f}", "#bdb7ad", 5))
    s.append(P("M474,1000 C474,940 606,940 606,1000 C606,1060 580,1090 540,1092 C500,1090 474,1060 474,1000 Z", SK, 5))
    s.append(F("M572,950 C600,962 608,990 606,1010 C604,1056 584,1084 556,1090 C586,1040 590,980 572,950 Z", SKS))
    s.append(P("M460,990 C460,900 620,900 620,990 C600,960 480,960 460,990 Z", KER, 4.5))
    for k in range(6):
        s.append(f'<circle cx="{482+k*23}" cy="{956 - 10*math.sin(k/5*math.pi):.0f}" r="4" fill="#f0d070"/>')
    s.append(P("M620,990 L652,1040 L626,1050 L606,1006 Z", KER, 4))
    s.append(eye(514, 1004, 10, 7, "#2a3a1a", 3))
    s.append(eye(566, 1004, 10, 7, "#2a3a1a", 3))
    s.append(P("M540,1004 C556,1020 578,1050 570,1066 C560,1070 546,1060 534,1050 Z", SK, 4))    # nose
    s.append(f'<circle cx="566" cy="1050" r="4" fill="{SKS}"/>')
    s.append(P("M506,1066 C520,1080 552,1080 566,1066 L562,1078 C548,1090 522,1090 510,1078 Z", "#1a0a08", 3))
    for k in range(5):
        s.append(F(f"M{512+k*10},1068 l1,10 l7,0 l1,-10 Z", "#9aa0a8"))
    s.append(floating(540, 860, "IRON TEETH.", 38, "#e0e6ee", -5))
    return "\n".join(s)

# ------------------------------------------------------------------ FLATWOODS MONSTER (spade hood, glowing face)
def flatwoods():
    HD, HDS, SKT, SKS = "#5a1018", "#3a0a10", "#25402e", "#18291e"
    s = [f'<ellipse cx="540" cy="1000" rx="190" ry="260" fill="#9cff8a" opacity=".1" filter="url(#b24)"/>', shadow(130)]
    s.append(P("M470,1100 L610,1100 L680,1480 C620,1500 460,1500 400,1480 Z", SKT, 5))          # pleated skirt-body
    s.append(F("M580,1100 L610,1100 L680,1480 C660,1488 640,1492 618,1494 Z", SKS))
    for k in range(6):
        s.append(L(f"M{490+k*20},1110 L{430+k*44},1486", SKS, 3.5))
    for sx in (-1, 1):   # small claw hands out front
        s.append(tlimb([(540 + sx * 60, 1140, 12), (540 + sx * 80, 1220, 9), (540 + sx * 66, 1260, 8)], "#2a2a30"))
        s.append(claws(540 + sx * 66, 1260, 3, 26, 20, 90 - sx * 20, "#c8c0b0", 3))
    # ace-of-spades hood
    s.append(P("M540,760 C600,840 660,890 660,960 C660,1020 610,1044 576,1020 C590,1060 610,1090 620,1110 L460,1110 "
               "C470,1090 490,1060 504,1020 C470,1044 420,1020 420,960 C420,890 480,840 540,760 Z", HD, 5))
    s.append(F("M560,790 C610,850 656,900 658,960 C658,1010 624,1036 590,1026 C630,990 620,890 560,790 Z", HDS))
    s.append(P("M540,900 C584,900 600,930 598,966 C596,1006 574,1030 540,1032 C506,1030 484,1006 482,966 C480,930 496,900 540,900 Z", "#e8ffd8", 4))
    for ex in (516, 564):
        s.append(f'<circle class="eye" cx="{ex}" cy="960" r="20" fill="#7aff5a" opacity=".5" filter="url(#b10)"/>')
        s.append(f'<circle class="eye" cx="{ex}" cy="960" r="12" fill="#b8ff9a" stroke="{OUT}" stroke-width="3" filter="url(#glow)"/>')
        s.append(f'<circle cx="{ex}" cy="960" r="4" fill="#0a1a08"/>')
    s.append(L("M530,1006 L550,1006", OUT, 3))
    s.append(floating(560, 720, "hssssss...", 34, "#b8ff9a", 4))
    return "\n".join(s)

# ------------------------------------------------------------------ HOPKINSVILLE GOBLIN (little silver man)
def hopkinsville():
    SV, SVS = "#b9bec8", "#878c98"
    s = [f'<ellipse cx="540" cy="1150" rx="160" ry="200" fill="#e6f0ff" opacity=".1" filter="url(#b24)"/>', shadow(80)]
    for sx in (-1, 1):
        s.append(tlimb([(540 + sx * 18, 1330, 16), (540 + sx * 26, 1420, 12), (540 + sx * 24, 1488, 10)], SV, SVS))
        s.append(P(f"M{540+sx*12},1484 L{540+sx*46},1486 L{540+sx*44},1500 L{540+sx*10},1500 Z", SVS, 3))
    s.append(P("M500,1190 C500,1150 580,1150 580,1190 L586,1330 C560,1350 520,1350 494,1330 Z", SV, 4.5))
    s.append(F("M560,1158 C576,1168 580,1180 580,1190 L586,1330 C578,1336 570,1340 562,1342 C574,1280 574,1210 560,1158 Z", SVS))
    for sx in (-1, 1):   # long arms raised, hands up
        s.append(tlimb([(540 + sx * 40, 1180, 14), (540 + sx * 110, 1140, 11), (540 + sx * 130, 1040, 10)], SV, SVS))
        for k in range(3):
            d = f"M{540+sx*130},1040 l{sx*(-8+k*8)},-34"
            s.append(L(d, OUT, 9) + L(d, SV, 5))
    for sx in (-1, 1):   # huge pointed ears
        s.append(P(f"M{540+sx*46},1060 L{540+sx*150},990 L{540+sx*58},1110 Z", SV, 4.5))
        s.append(F(f"M{540+sx*60},1064 L{540+sx*128},1006 L{540+sx*64},1094 Z", "#c99a9a"))
    s.append(P("M540,1010 C590,1010 606,1050 604,1090 C602,1140 574,1166 540,1168 C506,1166 478,1140 476,1090 C474,1050 490,1010 540,1010 Z", SV, 5))
    s.append(F("M566,1014 C596,1028 606,1060 604,1094 C602,1136 580,1160 552,1166 C590,1120 590,1050 566,1014 Z", SVS))
    for ex in (512, 568):
        s.append(f'<circle class="eye" cx="{ex}" cy="1088" r="30" fill="#ffd23a" opacity=".45" filter="url(#b10)"/>')
        s.append(f'<ellipse class="eye" cx="{ex}" cy="1088" rx="22" ry="19" fill="#ffe27a" stroke="{OUT}" stroke-width="3.5" filter="url(#glow)"/>')
        s.append(f'<ellipse cx="{ex}" cy="1088" rx="6" ry="12" fill="#1a1006"/>')
    s.append(L("M520,1138 Q540,1146 560,1138", OUT, 3.5))
    s.append(floating(540, 900, "KENTUCKY, 1955", 32, "#e6f0ff", -4))
    return "\n".join(s)

# ------------------------------------------------------------------ THE BELL WITCH (empty bonnet & dress, floating)
def bell_witch():
    DR, DRS = "#cfd8e6", "#98a4b8"
    s = [f'<ellipse cx="540" cy="1150" rx="170" ry="320" fill="#bcd4ff" opacity=".13" filter="url(#b24)"/>',
         shadow(90, .35)]
    g = []
    g.append(P("M480,1000 C470,1120 430,1300 410,1420 C450,1400 470,1440 500,1420 C520,1450 560,1450 580,1420 "
               "C610,1440 630,1400 670,1420 C650,1300 610,1120 600,1000 Z", DR, 5))
    g.append(F("M570,1000 L600,1000 C610,1120 650,1300 670,1420 C650,1412 636,1420 624,1428 C620,1300 590,1120 570,1000 Z", DRS))
    for k in range(4):
        g.append(L(f"M{500+k*26},1010 C{490+k*30},1200 {470+k*40},1330 {460+k*48},1420", DRS, 3))
    for sx in (-1, 1):   # empty sleeves, no hands
        g.append(P(f"M{540+sx*58},1010 C{540+sx*110},1060 {540+sx*130},1140 {540+sx*120},1200 L{540+sx*90},1210 "
                   f"C{540+sx*96},1150 {540+sx*80},1090 {540+sx*48},1060 Z", DR, 4))
        g.append(f'<ellipse cx="{540+sx*105}" cy="1206" rx="16" ry="7" fill="#050608" stroke="{OUT}" stroke-width="3"/>')
    g.append(P("M490,960 C500,940 580,940 590,960 L600,1010 L480,1010 Z", DR, 4))                    # collar
    g.append(P("M470,900 C470,820 610,820 610,900 C620,940 610,970 590,980 L490,980 C470,970 460,940 470,900 Z", "#e8e0d0", 5))   # bonnet
    g.append(P("M494,914 C494,872 586,872 586,914 C590,950 580,972 566,976 L514,976 C500,972 490,950 494,914 Z", "#020203", 4))  # no face
    g.append(L("M500,972 C520,1000 560,1000 580,972", "#8a2030", 5))
    g.append(f'<g transform="translate(650,1230) rotate(-18)">' + P("M-18,0 C-18,-34 18,-34 18,0 L24,14 L-24,14 Z", "#c9a24a", 3.5)
             + f'<circle cx="0" cy="18" r="6" fill="#6a4a1a" stroke="{OUT}" stroke-width="2"/></g>')
    s.append(f'<g class="float">{"".join(g)}</g>')
    s.append(floating(650, 1150, "ring.", 30, "#ffe8a0", 10))
    s.append(floating(540, 790, "NO ONE IS THERE.", 32, "#dde8ff", -4))
    return "\n".join(s)

# ------------------------------------------------------------------ THE HEADLESS HORSEMAN (on foot, lantern raised)
def headless_horseman():
    CT, CTS, CP = "#1e1a26", "#0f0d14", "#3a0e14"
    s = [shadow(130)]
    s.append(P("M470,900 C420,1000 400,1200 390,1440 L440,1420 L470,1450 L520,1420 L560,1450 L610,1420 L650,1450 L690,1440 "
               "C680,1200 660,1000 610,900 Z", CP, 5))                                                  # cape
    for sx in (-1, 1):   # riding boots
        s.append(tlimb([(540 + sx * 26, 1180, 34), (540 + sx * 30, 1330, 28), (540 + sx * 30, 1470, 28)], "#2a2420", "#171310"))
        s.append(P(f"M{540+sx*12},1460 L{540+sx*62},1464 L{540+sx*64},1498 L{540+sx*10},1498 Z", "#151210", 3.5))
        s.append(P(f"M{540+sx*8},1300 L{540+sx*52},1300 L{540+sx*50},1326 L{540+sx*10},1326 Z", "#3a3028", 3))
    s.append(P("M480,920 C490,900 590,900 600,920 L612,1200 L468,1200 Z", CT, 5))                    # coat
    s.append(F("M572,906 L600,920 L612,1200 L584,1200 C590,1100 586,990 572,906 Z", CTS))
    for k in range(4):
        s.append(f'<circle cx="540" cy="{960+k*56}" r="5" fill="#b08a40" stroke="{OUT}" stroke-width="2"/>')
    s.append(P("M500,1150 L580,1150 L580,1174 L500,1174 Z", "#4a3020", 3))
    s.append(P("M486,900 L520,860 L560,860 L594,900 L560,912 L520,912 Z", CT, 4.5))                   # high collar
    s.append(f'<ellipse cx="540" cy="884" rx="22" ry="9" fill="#7a1418" stroke="{OUT}" stroke-width="3"/>')  # neck stump
    s.append(f'<ellipse cx="540" cy="882" rx="9" ry="4" fill="#c8b8a0"/>')
    s.append(tlimb([(484, 930, 30), (440, 1060, 24), (430, 1200, 20)], CT, CTS))                      # sword arm
    s.append(L("M430,1206 L420,1460", OUT, 13) + L("M430,1206 L420,1460", "#b8c0c8", 7))
    s.append(P("M404,1200 L456,1204 L454,1216 L402,1212 Z", "#8a6a30", 3))
    s.append(tlimb([(596, 930, 30), (660, 860, 24), (676, 760, 20)], CT, CTS))                         # lantern arm
    s.append(f'<circle class="eye" cx="680" cy="720" r="70" fill="#ff8a1a" opacity=".35" filter="url(#b24)"/>')
    s.append(P("M630,720 C630,676 730,676 730,720 C730,770 700,780 680,780 C660,780 630,770 630,720 Z", "#e8781a", 5))
    s.append(F("M690,684 C716,692 730,704 730,720 C730,764 706,778 690,780 C708,750 706,710 690,684 Z", "#b8520e"))
    s.append(L("M680,682 C680,668 688,660 696,656", "#3a5a20", 6))
    for ex in (660, 700):
        s.append(f'<polygon class="eye" points="{ex-10},716 {ex+10},716 {ex},700" fill="#ffe27a" filter="url(#glow)"/>')
    s.append(P("M650,742 L666,750 L676,742 L686,752 L698,742 L710,748 C700,766 662,766 650,742 Z", "#ffe27a", 2.5))
    s.append(floating(520, 800, "LOOKING FOR A HEAD.", 30, "#ffc070", -5))
    return "\n".join(s)

# ------------------------------------------------------------------ THE DULLAHAN (holds its own head, spine whip)
def dullahan():
    CL, CLS, HD = "#22302a", "#14201a", "#d8d0a8"
    s = [shadow(140)]
    s.append(P("M470,900 C420,1020 400,1240 380,1480 L700,1480 C680,1240 660,1020 610,900 Z", CL, 5))   # cloak
    s.append(F("M580,904 L610,900 C660,1020 680,1240 700,1480 L640,1480 C650,1240 630,1040 580,904 Z", CLS))
    for k in range(5):
        s.append(L(f"M{470+k*30},960 C{460+k*32},1150 {440+k*40},1330 {420+k*55},1476", CLS, 3))
    s.append(P("M480,830 C480,790 600,790 600,830 L612,912 L468,912 Z", CL, 5))                    # empty hood
    s.append(P("M500,840 C500,816 580,816 580,840 L586,904 L494,904 Z", "#030404", 3))
    # spine whip, from the right hand, arcing over
    sp = [(640, 1100), (700, 1020), (730, 920), (712, 820), (660, 760)]
    d = "M" + " L".join(f"{x},{y}" for x, y in sp)
    s.append(L(d, OUT, 14) + L(d, "#d8d0bc", 8))
    for k in range(14):
        t = k / 13; i = min(int(t * (len(sp) - 1)), len(sp) - 2); f = t * (len(sp) - 1) - i
        x = sp[i][0] + (sp[i+1][0] - sp[i][0]) * f; y = sp[i][1] + (sp[i+1][1] - sp[i][1]) * f
        s.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="9" ry="6" fill="#efe8d4" stroke="{OUT}" stroke-width="2.5"/>')
    s.append(tlimb([(600, 940, 28), (650, 1030, 22), (640, 1100, 18)], CL, CLS))
    s.append(f'<ellipse cx="640" cy="1104" rx="16" ry="13" fill="#8a9a80" stroke="{OUT}" stroke-width="3"/>')
    s.append(tlimb([(480, 940, 28), (440, 1060, 22), (470, 1150, 18)], CL, CLS))                     # arm cradling head
    # the head, under the arm: rotten-cheese skin, ear-to-ear grin, glowing eyes
    s.append(f'<circle class="eye" cx="480" cy="1150" r="80" fill="#c8ff8a" opacity=".12" filter="url(#b24)"/>')
    s.append(P("M480,1080 C528,1080 546,1110 544,1150 C542,1194 514,1216 480,1218 C446,1216 418,1194 416,1150 C414,1110 432,1080 480,1080 Z", HD, 5))
    s.append(F("M506,1086 C534,1100 546,1126 544,1154 C542,1190 520,1212 494,1216 C526,1180 528,1120 506,1086 Z", "#a8a078"))
    for ex in (460, 500):
        s.append(glow_eye(ex, 1136, 5, "#9aff5a", 14))
    s.append(P("M430,1170 C450,1196 510,1196 532,1170 C520,1186 444,1186 430,1170 Z", "#1a0806", 3))
    s.append(L("M430,1170 C450,1196 510,1196 532,1170", OUT, 3))
    for k in range(8):
        s.append(F(f"M{436+k*12},1174 l5,9 l5,-9 Z", "#f4efd8"))
    s.append(f'<ellipse cx="470" cy="1172" rx="12" ry="7" fill="{CL}" stroke="{OUT}" stroke-width="3"/>')   # hand on head
    s.append(floating(540, 730, "HEAD'S UNDER THE ARM.", 26, "#d8ffb8", -4))
    return "\n".join(s)

# ------------------------------------------------------------------ THE KELPIE (water horse rising from a pool)
def kelpie():
    HR, HRS, MN = "#1d3436", "#112224", "#2e5a3a"
    s = [f'<ellipse cx="540" cy="1470" rx="190" ry="36" fill="#0a1a22" stroke="{OUT}" stroke-width="4"/>']
    s.append(f'<ellipse cx="540" cy="1466" rx="150" ry="22" fill="#163040" opacity=".8"/>')
    neck = "M600,1470 C640,1300 640,1150 590,1020 C570,960 540,930 520,920 L470,960 C520,1010 560,1120 556,1240 C552,1340 520,1420 480,1470 Z"
    s.append(P(neck, HR, 5))
    s.append(F("M600,1470 C640,1300 640,1150 590,1020 C600,1120 604,1300 570,1470 Z", HRS))
    hd = "M520,880 C560,890 580,930 560,960 L470,1100 C456,1124 420,1126 410,1100 C400,1080 404,1060 416,1040 L470,920 C484,890 500,876 520,880 Z"
    s.append(P(hd, HR, 5))
    s.append(F("M548,890 C572,910 578,940 560,960 L470,1100 C462,1112 450,1118 438,1118 C480,1060 540,960 548,890 Z", HRS))
    s.append(f'<ellipse cx="424" cy="1092" rx="7" ry="5" fill="#050808"/>')
    s.append(P("M500,884 L520,840 L530,890 Z", HR, 4))
    s.append(glow_eye(500, 940, 5, "#7affd8", 16))
    r = random.Random(4)
    for k in range(11):   # seaweed mane, dripping
        y = 900 + k * 40; x = 560 + (k / 10) * 60 + 20
        d = f"M{x-30},{y} C{x+20},{y+10} {x+40+r.uniform(0,20):.0f},{y+40} {x+30+r.uniform(0,30):.0f},{y+80+r.uniform(0,30):.0f}"
        s.append(L(d, OUT, 12) + L(d, MN, 7))
    for k in range(6):
        x, y = r.uniform(430, 650), r.uniform(1100, 1440)
        s.append(f'<path d="M{x:.0f},{y:.0f} c-5,8 -5,14 0,14 c5,0 5,-6 0,-14 Z" fill="#8ad8e8" opacity=".8"/>')
    for k in range(3):
        s.append(f'<ellipse cx="540" cy="1468" rx="{80+k*40}" ry="{10+k*6}" fill="none" stroke="#5a9ab0" stroke-width="2" opacity="{.5-k*.12:.2f}"/>')
    s.append(floating(540, 790, "DON'T TOUCH THE HORSE.", 28, "#b8f0ff", -4))
    return "\n".join(s)

# ------------------------------------------------------------------ THE BUNYIP (billabong beast)
def bunyip():
    BR, BRS = "#4f3c28", "#33261a"
    r = random.Random(12)
    s = [f'<ellipse cx="540" cy="1480" rx="200" ry="30" fill="#1a2418" stroke="{OUT}" stroke-width="4"/>']
    for k in range(9):   # reeds behind
        x = 380 + k * 40 + r.uniform(-10, 10)
        d = f"M{x:.0f},1480 Q{x+r.uniform(-30,30):.0f},1300 {x+r.uniform(-40,40):.0f},{1150+r.uniform(-60,60):.0f}"
        s.append(L(d, OUT, 8) + L(d, "#5a6a2a", 4))
    s.append(P("M420,1480 C400,1340 430,1180 540,1170 C650,1180 680,1340 660,1480 Z", BR, 5))
    s.append(F("M600,1186 C650,1220 670,1340 660,1480 L620,1480 C640,1380 636,1260 600,1186 Z", BRS))
    for k in range(18):   # matted fur tufts
        x, y = r.uniform(440, 640), r.uniform(1220, 1460)
        s.append(L(f"M{x:.0f},{y:.0f} l{r.uniform(-6,6):.0f},14", BRS, 3))
    for sx in (-1, 1):   # flippers
        s.append(P(f"M{540+sx*110},1330 C{540+sx*170},1380 {540+sx*180},1450 {540+sx*150},1480 L{540+sx*100},1480 C{540+sx*110},1430 {540+sx*100},1380 {540+sx*90},1350 Z", BR, 4.5))
    s.append(P("M460,1150 C460,1060 620,1060 620,1150 C620,1210 590,1240 540,1240 C490,1240 460,1210 460,1150 Z", BR, 5))   # head
    s.append(P("M490,1170 C490,1140 590,1140 590,1170 C590,1220 570,1250 540,1250 C510,1250 490,1220 490,1170 Z", "#6a523a", 4))  # snout
    s.append(f'<ellipse cx="540" cy="1170" rx="18" ry="11" fill="#1a120a" stroke="{OUT}" stroke-width="3"/>')
    for sx in (-1, 1):   # tusks + ears
        s.append(P(f"M{540+sx*30},1220 C{540+sx*36},1260 {540+sx*30},1290 {540+sx*18},1300 C{540+sx*22},1270 {540+sx*20},1250 {540+sx*18},1226 Z", "#ece2c8", 3))
        s.append(P(f"M{540+sx*62},1080 L{540+sx*96},1050 L{540+sx*80},1110 Z", BR, 4))
        s.append(glow_eye(540 + sx * 38, 1118, 4, "#ffb020", 12))
    s.append(floating(540, 1000, "BLUB.", 40, "#d8e8c0", -4))
    s.append(floating(540, 1040, "(it ate the swimmers)", 22, "#ffd9a0", -3))
    return "\n".join(s)

# ------------------------------------------------------------------ THE NUCKELAVEE (skinless horse-demon & rider)
def nuckelavee():
    MS, MSS, VN, VY = "#a8352c", "#74201a", "#1a0a10", "#e8c04a"
    r = random.Random(9)
    s = [shadow(150)]
    for sx in (-1, 1):   # horse forelegs
        s.append(tlimb([(540 + sx * 50, 1230, 44), (540 + sx * 56, 1380, 30), (540 + sx * 54, 1480, 24)], MS, MSS))
        s.append(P(f"M{540+sx*36},1474 L{540+sx*74},1474 L{540+sx*76},1500 L{540+sx*34},1500 Z", "#2a1410", 3))
    s.append(P("M430,1120 C430,1080 650,1080 650,1120 L640,1280 C600,1310 480,1310 440,1280 Z", MS, 5))   # horse chest
    s.append(F("M600,1090 C630,1096 650,1106 650,1120 L640,1280 C630,1288 616,1294 602,1298 C620,1230 620,1150 600,1090 Z", MSS))
    # rider torso fused to the horse's back, rising behind
    s.append(P("M480,880 C480,850 600,850 600,880 L610,1100 L470,1100 Z", MS, 5))
    s.append(F("M572,860 L600,880 L610,1100 L584,1100 C590,1020 586,930 572,860 Z", MSS))
    for k in range(5):
        s.append(L(f"M{490+k*4},{900+k*36} Q540,{912+k*36} {590-k*4},{900+k*36}", MSS, 3))
    for sx in (-1, 1):   # rider's too-long arms nearly to the floor
        s.append(tlimb([(540 + sx * 62, 890, 26), (540 + sx * 150, 1100, 20), (540 + sx * 160, 1380, 16)], MS, MSS))
        s.append(claws(540 + sx * 160, 1384, 4, 34, 14, 90 + sx * 15, "#e8dcc0"))
    # rider's huge wobbling head
    s.append(f'<g transform="rotate(-14 540 860)">')   # head lolls to one side, too heavy for the neck
    s.append(P("M540,706 C612,706 640,746 636,796 C632,846 600,880 540,884 C480,880 448,846 444,796 C440,746 468,706 540,706 Z", MS, 5))
    s.append(F("M584,712 C624,728 638,762 636,800 C632,846 604,874 566,880 C614,830 614,756 584,712 Z", MSS))
    for k in range(4):   # bare muscle fibres
        s.append(L(f"M{474+k*26},{730+k*4} Q{486+k*26},790 {478+k*26},{850-k*4}", MSS, 3))
    for sx in (-1, 1):
        ex = 540 + sx * 32
        s.append(f'<ellipse cx="{ex}" cy="784" rx="20" ry="15" fill="#160606" stroke="{OUT}" stroke-width="3"/>')
        s.append(glow_eye(ex, 786, 3.5, "#ffcf3a", 10))
        s.append(L(f"M{ex-sx*24},762 L{ex+sx*18},772", OUT, 5))
    s.append(P("M500,826 C512,872 568,872 580,826 C566,838 514,838 500,826 Z", "#120404", 3))
    for k in range(8):
        s.append(F(f"M{504+k*9.5:.1f},830 l3.5,11 l3.5,-11 Z", "#e8dcc0"))
    s.append("</g>")
    # horse head, low in front: ONE huge red eye, gaping mouth
    s.append(P("M470,1110 C470,1060 610,1060 610,1110 C610,1170 590,1230 540,1236 C490,1230 470,1170 470,1110 Z", MS, 5))
    s.append(f'<circle class="eye" cx="540" cy="1110" r="40" fill="#ff2a14" opacity=".5" filter="url(#b10)"/>')
    s.append(f'<circle class="eye" cx="540" cy="1110" r="24" fill="#ff3a1a" stroke="{OUT}" stroke-width="3.5" filter="url(#glow)"/>')
    s.append(f'<circle cx="540" cy="1110" r="8" fill="#1a0404"/>')
    s.append(P("M500,1180 C520,1210 560,1210 580,1180 L572,1226 C552,1240 528,1240 508,1226 Z", "#1a0606", 3))
    for k in range(12):   # yellow veins
        x, y = r.uniform(450, 630), r.uniform(880, 1300)
        d = f"M{x:.0f},{y:.0f} q{r.uniform(-20,20):.0f},{r.uniform(10,30):.0f} {r.uniform(-30,30):.0f},{r.uniform(30,60):.0f}"
        s.append(L(d, VY, 2, 'opacity=".75"'))
    s.append(floating(540, 640, "NO SKIN. NO MERCY.", 30, "#ffb8a0", -4))
    return "\n".join(s)

# ------------------------------------------------------------------ SUSPICIOUS TOAST (meme wildcard)
def toast():
    CR, CRS, IN = "#a8642a", "#7a441a", "#e8c07a"
    s = [shadow(90)]
    for sx in (-1, 1):
        s.append(limb(f"M{540+sx*36},1400 L{540+sx*42},1484", 7, "#2a2018"))
        s.append(P(f"M{540+sx*30},1480 C{540+sx*30},1468 {540+sx*74},1468 {540+sx*74},1484 L{540+sx*74},1496 L{540+sx*30},1496 Z", "#e8e4dc", 3.5))
    s.append(limb("M460,1260 C430,1300 440,1340 470,1350", 7, "#2a2018"))                       # arm behind back
    s.append(limb("M620,1260 C660,1300 680,1260 690,1230", 7, "#2a2018"))
    s.append(f'<circle cx="692" cy="1226" r="16" fill="#e8e4dc" stroke="{OUT}" stroke-width="3.5"/>')    # waving glove
    s.append(L("M500,1356 L440,1390", OUT, 9) + L("M500,1356 L440,1390", "#c8ccd4", 5))                 # hidden butter knife
    loaf = "M450,1170 C420,1100 450,1040 540,1040 C630,1040 660,1100 630,1170 L630,1400 C630,1414 620,1420 606,1420 L474,1420 C460,1420 450,1414 450,1400 Z"
    s.append(P(loaf, CR, 6))
    s.append(P("M470,1170 C448,1112 476,1066 540,1066 C604,1066 632,1112 610,1170 L610,1390 L470,1390 Z", IN, 0))
    s.append(F("M580,1072 C616,1090 624,1130 610,1170 L610,1390 L586,1390 C596,1290 600,1150 580,1072 Z", "#d4a85e"))
    for k in range(10):
        x, y = 486 + (k * 37) % 110, 1110 + (k * 53) % 260
        s.append(f'<ellipse cx="{x}" cy="{y}" rx="3" ry="2" fill="#c08a40"/>')
    s.append(P("M506,1160 L560,1150 L566,1190 L512,1198 Z", "#fff2b0", 3))                          # butter pat
    for ex in (512, 568):   # shifty side-eye
        s.append(P(f"M{ex-18},1250 Q{ex},1226 {ex+18},1250 Q{ex},1266 {ex-18},1250 Z", "#fff", 3))
        s.append(f'<circle cx="{ex+9}" cy="1250" r="6" fill="#120c08"/>')
        s.append(L(f"M{ex-18},1236 L{ex+16},{1242}", OUT, 4))
    s.append(L("M520,1300 Q540,1294 560,1302", OUT, 4))
    s.append(f'<path d="M612,1200 c-6,10 -6,18 0,18 c6,0 6,-8 0,-18 Z" fill="#9ad8ff" stroke="{OUT}" stroke-width="2"/>')
    s.append(floating(540, 960, "nothing to see here.", 32, "#fff3c4", -4))
    return "\n".join(s)

# ------------------------------------------------------------------ HAUNTED FURBY (it never turns off)
def furby():
    FU, FUS, OR = "#7a6a8a", "#54485f", "#e8902a"
    r = random.Random(3)
    s = [shadow(100)]
    for sx in (-1, 1):
        s.append(P(f"M{540+sx*30},1470 C{540+sx*30},1450 {540+sx*90},1450 {540+sx*96},1478 L{540+sx*96},1498 L{540+sx*24},1498 Z", OR, 4))
    body = "M540,1060 C640,1060 670,1160 666,1260 C662,1380 620,1470 540,1472 C460,1470 418,1380 414,1260 C410,1160 440,1060 540,1060 Z"
    s.append(P(body, FU, 6))
    s.append(F("M600,1072 C650,1100 668,1180 666,1260 C664,1370 630,1450 570,1468 C640,1380 650,1180 600,1072 Z", FUS))
    for k in range(40):   # fur tufts
        a = r.uniform(0, 2 * math.pi); rr = r.uniform(.3, 1)
        x, y = 540 + math.cos(a) * 110 * rr, 1270 + math.sin(a) * 180 * rr
        s.append(L(f"M{x:.0f},{y:.0f} l{r.uniform(-8,8):.0f},{r.uniform(8,16):.0f}", FUS, 3))
    for sx in (-1, 1):   # tall ears with tufts
        s.append(P(f"M{540+sx*50},1090 C{540+sx*80},1000 {540+sx*120},920 {540+sx*126},880 C{540+sx*120},940 {540+sx*100},1030 {540+sx*84},1100 Z", FU, 4.5))
        s.append(L(f"M{540+sx*126},880 l{sx*10},-26 M{540+sx*126},880 l{sx*-4},-30", FUS, 5))
    s.append(P("M470,1170 C470,1130 610,1130 610,1170 C610,1240 470,1240 470,1170 Z", "#c8b8d0", 4))   # face plate
    for ex in (502, 578):
        s.append(f'<ellipse cx="{ex}" cy="1178" rx="34" ry="38" fill="#f4f0e8" stroke="{OUT}" stroke-width="4"/>')
        s.append(f'<circle class="eye" cx="{ex}" cy="1182" r="20" fill="#ff1a1a" opacity=".55" filter="url(#b10)"/>')
        s.append(f'<circle class="eye" cx="{ex}" cy="1182" r="12" fill="#ff2a1a" filter="url(#glow)"/>')
        s.append(f'<circle cx="{ex}" cy="1182" r="4" fill="#1a0404"/>')
        s.append(L(f"M{ex-34},1150 Q{ex},1132 {ex+34},1150", OUT, 5))
    s.append(P("M516,1224 L564,1224 L540,1262 Z", OR, 4))
    s.append(P("M524,1250 L556,1250 L540,1292 Z", "#1a0a08", 3))
    s.append(P("M500,1350 C500,1330 580,1330 580,1350 L580,1380 L500,1380 Z", "#3a3044", 3))    # speaker grille
    for k in range(5):
        s.append(L(f"M{510+k*15},1344 L{510+k*15},1372", "#1a1420", 3))
    s.append(floating(540, 1000, "ME LOVE YOU.", 38, "#ffb0c8", -4))
    s.append(floating(540, 1040, "(no batteries)", 22, "#ffd9a0", -3))
    return "\n".join(s)
