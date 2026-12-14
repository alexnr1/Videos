#!/usr/bin/env python3
"""ep07 story scenes after "You're Leo" (1080x1920 SVG layers -> PNG). Same ink-outline vintage look as story_art.py.
python3 story_art2.py [scene ...]   (no args = everything)  -> prints the layer names to render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import story_art as A
from story_art import P, F, L, T, OUT, svg, pts
import elev_art as EA
os.chdir(HERE)

MONO = "Special Elite"
SKIN, SKIN_S = A.SKIN, A.SKIN_S
W_SK, W_SK_S = "#e2b896", "#b88a66"           # the caller (the wife)
ALT_CD = "#a8874e"                            # the Alternate's cardigan

def alt(tx, ty, sc, extra=""):
    """THE ALTERNATE (elevator art, block coords: feet at y 1326, head 360-610) placed with its feet at (tx, ty)."""
    return f'<g transform="translate({tx},{ty}) scale({sc}) translate(-540,-1326)" {extra}>{EA.alternate_fig()}</g>'

def grit(op=.35): return f'<rect width="1080" height="1920" filter="url(#grit)" opacity="{op}"/>'
def vig(op=.7):
    return (f'<radialGradient id="vg" cx=".5" cy=".48" r=".7"><stop offset=".55" stop-color="#000" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="#000" stop-opacity="{op}"/></radialGradient><rect width="1080" height="1920" fill="url(#vg)"/>')

# ------------------------------------------------------------------ monitors (Leo's CAD screens)
def monitor(x, y, w, h, inner):
    s = [P(f"M{x},{y} L{x+w},{y} L{x+w},{y+h} L{x},{y+h} Z", "#1a1c20", 8),
         f'<rect x="{x+26}" y="{y+26}" width="{w-52}" height="{h-52}" fill="#0b1824"/>', inner]
    for yy in range(y + 26, y + h - 26, 6):
        s.append(f'<rect x="{x+26}" y="{yy}" width="{w-52}" height="2" fill="#000" opacity=".22"/>')
    s.append(f'<rect x="{x+26}" y="{y+26}" width="{w-52}" height="{h-52}" fill="#5ab0e0" opacity=".05"/>')
    s.append(P(f"M{x+w/2-70},{y+h} L{x+w/2+70},{y+h} L{x+w/2+110},{y+h+90} L{x+w/2-110},{y+h+90} Z", "#16181c", 6))
    return "".join(s)

def desk_room(dim=1.0):
    s = ['<rect width="1080" height="1920" fill="#0e131a"/>']
    for k, x in enumerate((140, 540, 940)):
        s.append(A.console(x, 1700, 300, 1.4, glow=k != 1, chair=False))
    s.append(P("M-20,1560 L1100,1560 L1100,1940 L-20,1940 Z", "#3a2e24", 6))
    s.append(F("M-20,1560 L1100,1560 L1100,1584 L-20,1584 Z", "#5a4836"))
    return "".join(s)

def call():   # s03: the incoming 911 call on Leo's CAD screen
    x, y = 70, 470
    i = [f'<rect x="{x+26}" y="{y+26}" width="888" height="70" fill="#14324a"/>',
         T(x + 50, y + 76, "COUNTY 911 · CAD", 40, "#9ad4ff", "Anton", "start", 'letter-spacing="3"'),
         T(x + 890, y + 76, "02:14:07", 40, "#ffd06a", "Anton", "end"),
         f'<rect x="{x+50}" y="{y+120}" width="840" height="96" fill="#3a0c0c" stroke="#ff3a24" stroke-width="4"/>',
         T(x + 80, y + 184, "● INCOMING · LINE 1", 52, "#ff5a3a", "Anton", "start", 'letter-spacing="2"'),
         T(x + 60, y + 290, "CALLER:  FEMALE · WHISPERING", 38, "#dfe8ee", MONO, "start"),
         T(x + 60, y + 350, "LOCATION:  BEDROOM CLOSET", 38, "#dfe8ee", MONO, "start"),
         T(x + 60, y + 410, "NATURE:  INTRUDER IN HOME", 38, "#ffd06a", MONO, "start")]
    r = random.Random(3)
    for k in range(40):   # the whisper on the audio meter: tiny, shaky
        hgt = 8 + 30 * r.random() * (1 if k % 7 else 1.6)
        i.append(f'<rect x="{x+60+k*21}" y="{y+520-hgt:.0f}" width="13" height="{hgt*2:.0f}" fill="#5ad0ff" opacity=".8"/>')
    i.append(T(x + 60, y + 600, "AUDIO LEVEL: LOW", 30, "#7a9ab0", MONO, "start"))
    return desk_room() + monitor(x, y, 940, 700, "".join(i)) + grit()

def call_flash():
    return '<rect x="120" y="590" width="840" height="96" fill="#ff3a24" opacity=".35"/>'

# ------------------------------------------------------------------ the caller, hiding in her closet
def closet():
    s = ['<rect width="1080" height="1920" fill="#0b0908"/>']
    # slatted door on the right: light leaking through in stripes
    for k in range(22):
        y = 380 + k * 64
        s.append(f'<polygon points="{pts([(780, y), (1080, y - 30), (1080, y + 14), (780, y + 34)])}" fill="#ffd9a0" opacity=".22"/>')
        s.append(f'<rect x="760" y="{y+18}" width="320" height="28" fill="#2a1c12" stroke="{OUT}" stroke-width="3"/>')
    s.append(f'<rect x="740" y="340" width="34" height="1580" fill="#3a281a" stroke="{OUT}" stroke-width="5"/>')
    # stripes of light falling across her and the floor
    for k in range(6):
        y = 1100 + k * 90
        s.append(f'<polygon points="{pts([(760, y), (760, y + 22), (100, y + 160), (60, y + 120)])}" fill="#ffd9a0" opacity=".1"/>')
    # hanging clothes overhead
    s.append(L("M0,330 L760,330", "#5a4a3a", 10))
    for k, (x, c) in enumerate(((70, "#3a2a3a"), (220, "#2a3440"), (380, "#4a2a22"), (560, "#2e2e26"))):
        s.append(L(f"M{x+60},330 L{x+60},360", "#8a8070", 5))
        s.append(P(f"M{x},380 L{x+120},380 L{x+150},{760+k*30} L{x-30},{760+k*30} Z", c, 6))
        s.append(P(f"M{x+40},360 C{x+40},350 {x+80},350 {x+80},360 L{x+120},382 L{x},382 Z", c, 4))
    # her: crouched, phone to her ear, other hand over her mouth
    s.append(P("M180,1920 C180,1560 260,1400 420,1360 C580,1400 660,1560 660,1920 Z", "#d8ccd8", 7))           # nightgown
    s.append(F("M560,1420 C630,1500 660,1650 660,1920 L590,1920 C590,1700 570,1520 520,1420 Z", "#b0a2b4"))
    s.append(P("M380,1250 L460,1250 L470,1370 L370,1370 Z", W_SK, 5))
    hair = "M250,1020 C250,800 330,700 420,700 C520,700 600,800 600,1010 C610,1200 640,1380 600,1500 L520,1420 L330,1420 L240,1500 C210,1360 250,1200 250,1020 Z"
    s.append(P(hair, "#2a1a14", 6))
    s.append(P("M300,960 C300,840 350,770 420,770 C500,770 550,840 550,960 C550,1100 500,1190 420,1200 C340,1190 300,1100 300,960 Z", W_SK, 6))
    s.append(F("M500,800 C540,860 548,960 530,1060 C510,1140 470,1186 440,1198 C500,1120 520,1040 520,960 C520,880 512,830 500,800 Z", W_SK_S))
    for sx in (-1, 1):   # wide, wet eyes
        ex = 425 + sx * 58
        s.append(P(f"M{ex-30},960 C{ex-26},928 {ex+26},928 {ex+30},960 C{ex+26},990 {ex-26},990 {ex-30},960 Z", "#f6f2ea", 4))
        s.append(f'<circle cx="{ex+4}" cy="960" r="9" fill="#1a1210"/><circle cx="{ex+7}" cy="956" r="3" fill="#fff"/>')
        s.append(L(f"M{ex-30},{918} C{ex-10},{906} {ex+10},{906} {ex+30},{920}", "#2a1a14", 6))
        s.append(L(f"M{ex-4},994 C{ex-6},1020 {ex-2},1040 {ex-6},1060", "#bfe4ff", 4, 'opacity=".8"'))   # tear
    # hand over the mouth
    s.append(P("M340,1060 C360,1030 470,1030 500,1050 C520,1080 500,1120 460,1130 L360,1126 C330,1110 324,1080 340,1060 Z", W_SK, 5))
    for k in range(4):
        s.append(L(f"M{360+k*30},1056 C{366+k*30},1080 {366+k*30},1100 {360+k*30},1118", W_SK_S, 3))
    s.append(P("M330,1080 C300,1140 260,1260 250,1420 L330,1420 C330,1300 350,1180 380,1110 Z", W_SK, 5))   # forearm
    # phone pressed to her ear, screen lighting her face
    s.append(P("M560,870 L620,866 L630,1010 L570,1016 Z", "#1c1e22", 5))
    s.append(f'<rect x="574" y="884" width="44" height="110" fill="#9ad4ff" opacity=".85" filter="url(#glow)" transform="rotate(-3 596 940)"/>')
    s.append(P("M600,1000 C640,1040 660,1180 640,1360 L580,1350 C590,1200 580,1080 560,1010 Z", W_SK, 5))
    s.append('<ellipse cx="560" cy="960" rx="140" ry="160" fill="#9ad4ff" opacity=".12" filter="url(#bl30)"/>')
    return "".join(s) + grit(.3)

def closet_stripes():   # the light through the slats, flickering as someone passes the lamp
    return "".join(f'<polygon points="{pts([(760, 1100 + k*90), (760, 1122 + k*90), (100, 1260 + k*90), (60, 1220 + k*90)])}" fill="#ffd9a0" opacity=".12"/>' for k in range(6))

# ------------------------------------------------------------------ downstairs: something that sounds like her husband
def downstairs():
    s = ['<rect width="1080" height="1920" fill="#0d0b0c"/>']
    # banister + steps going down toward you from the top landing
    for k in range(9):
        y0 = 980 + k * 104
        w0 = 380 + k * 70
        s.append(f'<polygon points="{pts([(540 - w0/2, y0), (540 + w0/2, y0), (540 + w0/2 + 35, y0 + 104), (540 - w0/2 - 35, y0 + 104)])}" fill="{"#2c2420" if k % 2 else "#241d1a"}" stroke="{OUT}" stroke-width="4"/>')
        s.append(f'<rect x="{540 - w0/2 - 35:.0f}" y="{y0+92}" width="{w0+70:.0f}" height="12" fill="#3e332c"/>')
    for k in range(8):
        x = 820 + k * 34
        s.append(f'<rect x="{x}" y="{1000 + k*110}" width="14" height="{260 + k*40}" fill="#3a2a1e" stroke="{OUT}" stroke-width="3"/>')
    s.append(L("M800,960 L1080,1820", "#4a3626", 22) + L("M800,960 L1080,1820", OUT, 4, 'transform="translate(0,12)"'))
    # the living room below: an open front door with moonlight, a knocked-over lamp
    s.append(f'<rect x="260" y="470" width="560" height="520" fill="#141214"/>')
    s.append(f'<rect x="560" y="520" width="180" height="440" fill="#8aa4c8" opacity=".4"/>')
    s.append(P("M560,520 L640,540 L640,980 L560,960 Z", "#2a2420", 4))
    s.append(f'<polygon points="{pts([(560, 960), (740, 960), (900, 1100), (520, 1100)])}" fill="#8aa4c8" opacity=".14"/>')
    s.append(P("M330,930 L420,900 L430,920 L340,950 Z", "#5a4430", 4) + P("M410,880 C440,870 470,890 460,920 L420,930 Z", "#c8b080", 4))
    # him: at the foot of the stairs, backlit, looking up. The silhouette of an ordinary husband.
    s.append(f'<g opacity=".96">{alt(470, 990, .5)}</g>')
    s.append(f'<rect x="260" y="470" width="560" height="520" fill="#0a0809" opacity=".42"/>')
    s.append(vig(.8))
    return "".join(s) + grit(.3)

# ------------------------------------------------------------------ caller ID: her husband's phone
def callerid():
    x, y = 70, 470
    i = [f'<rect x="{x+26}" y="{y+26}" width="888" height="70" fill="#14324a"/>',
         T(x + 50, y + 76, "ANI / ALI · CALLER ID", 40, "#9ad4ff", "Anton", "start", 'letter-spacing="3"'),
         T(x + 60, y + 180, "NAME", 30, "#7a9ab0", "Anton", "start", 'letter-spacing="4"'),
         T(x + 60, y + 260, "MARK BENNETT", 86, "#ffffff", "Anton", "start", 'letter-spacing="2"'),
         T(x + 60, y + 330, "MOBILE · (555) 019-0142", 38, "#dfe8ee", MONO, "start"),
         T(x + 60, y + 390, "ADDR: 41 ELM HOLLOW RD", 38, "#dfe8ee", MONO, "start"),
         T(x + 60, y + 450, "REG. TO: SPOUSE OF CALLER", 38, "#ffd06a", MONO, "start"),
         f'<rect x="{x+60}" y="{y+500}" width="820" height="110" fill="#0e2232" stroke="#2a4a5e" stroke-width="3"/>',
         T(x + 80, y + 570, "CALL ORIGIN: INSIDE THE HOUSE", 44, "#ff5a3a", "Anton", "start", 'letter-spacing="2"')]
    return desk_room() + monitor(x, y, 940, 700, "".join(i)) + grit()

def cid_mark():   # the red marker circle around the name, and the SPOUSE stamp
    return (L("M110,700 C160,630 560,610 720,660 C800,690 790,760 700,790 C520,830 200,820 130,780 C90,750 96,720 140,690", "#ff2a1a", 10)
            + f'<g transform="rotate(-12 800 930)"><rect x="660" y="880" width="290" height="100" fill="none" stroke="#ff2a1a" stroke-width="9"/>'
            + T(805, 954, "HUSBAND?!", 58, "#ff2a1a", "Anton") + '</g>')

# ------------------------------------------------------------------ the second line rings
def lines():
    s = [desk_room()]
    s.append(P("M110,560 L970,560 L1010,1360 L70,1360 Z", "#2a2a2c", 8))   # big multi-line desk phone
    s.append(F("M110,560 L970,560 L976,600 L104,600 Z", "#3e3e42"))
    s.append(f'<rect x="200" y="640" width="680" height="220" rx="10" fill="#9ab88a" stroke="{OUT}" stroke-width="6"/>')
    s.append(T(230, 720, "L1  (555) 019-0142", 54, "#1a2a12", "Anton", "start", 'letter-spacing="2"'))
    s.append(T(230, 800, "L2  (555) 019-0142", 54, "#6a0c0c", "Anton", "start", 'letter-spacing="2"'))
    s.append(T(840, 840, "SAME NUMBER", 30, "#1a2a12", MONO, "end"))
    for k, (lab, col) in enumerate((("LINE 1", "#3aff6a"), ("LINE 2", "#3a1210"))):
        y = 930 + k * 170
        s.append(P(f"M200,{y} L880,{y} L880,{y+130} L200,{y+130} Z", "#1a1a1c", 6))
        s.append(T(380, y + 88, lab, 64, "#e6e0d0", "Anton", "start", 'letter-spacing="6"'))
        s.append(f'<circle cx="290" cy="{y+65}" r="34" fill="{col}" stroke="{OUT}" stroke-width="5"/>')
    s.append(P("M70,1360 L1010,1360 L1010,1400 L70,1400 Z", "#18181a", 5))
    return "".join(s) + grit()

def lines_ring():   # LINE 2's lamp blinking red
    return ('<circle cx="290" cy="1165" r="34" fill="#ff2a1a" filter="url(#glow)"/>'
            '<ellipse cx="290" cy="1165" rx="160" ry="110" fill="#ff2a1a" opacity=".18" filter="url(#bl30)"/>')

# ------------------------------------------------------------------ two identical waveforms
def wave():
    x, y = 70, 470
    r = random.Random(19)
    amps = [abs(math.sin(k * .21) * math.sin(k * .057 + 1)) * (.4 + .6 * r.random()) for k in range(84)]
    i = [f'<rect x="{x+26}" y="{y+26}" width="888" height="70" fill="#14324a"/>',
         T(x + 50, y + 76, "VOICE ANALYSIS · L1 / L2", 40, "#9ad4ff", "Anton", "start", 'letter-spacing="3"')]
    for row, (lab, col, yy) in enumerate((("LINE 1", "#5ad0ff", y + 250), ("LINE 2", "#ff7a5a", y + 470))):
        i.append(T(x + 60, yy - 110, lab, 34, col, "Anton", "start", 'letter-spacing="4"'))
        for k, a in enumerate(amps):
            hgt = 6 + 84 * a
            i.append(f'<rect x="{x+60+k*10}" y="{yy-hgt:.0f}" width="7" height="{hgt*2:.0f}" fill="{col}"/>')
    i.append(T(x + 470, y + 640, "WORD FOR WORD", 40, "#dfe8ee", MONO))
    return desk_room() + monitor(x, y, 940, 700, "".join(i)) + grit()

def wave_match():
    return (f'<g transform="rotate(-6 540 830)"><rect x="300" y="770" width="480" height="120" fill="#3a0c0c" stroke="#ff2a1a" stroke-width="8"/>'
            + T(540, 856, "MATCH 100.0%", 74, "#ff3a24", "Anton", "middle", 'letter-spacing="3"') + '</g>')

# ------------------------------------------------------------------ through the closet slats
def slats():
    s = ['<rect width="1080" height="1920" fill="#1a1c26"/>']
    # the bedroom beyond: moonlit bed, a doorway with hall light, and someone standing in it
    s.append(f'<rect x="0" y="420" width="1080" height="1100" fill="#232838"/>')
    s.append(f'<rect x="620" y="500" width="300" height="980" fill="#e8c890" opacity=".55"/>')
    s.append(P("M80,1180 L560,1180 L580,1500 L60,1500 Z", "#3a3c52", 6))
    s.append(P("M80,1140 C200,1100 440,1100 560,1140 L560,1200 L80,1200 Z", "#d8d4e4", 5))
    s.append(f'<g>{alt(770, 1480, .9)}</g>')
    s.append(f'<rect x="0" y="420" width="1080" height="1100" fill="#0a0c18" opacity=".25"/>')
    # slats: we are inside the closet, they cover everything
    s2 = []
    for k in range(30):
        y = -10 + k * 66
        s2.append(f'<polygon points="{pts([(0, y), (1080, y), (1080, y + 46), (0, y + 50)])}" fill="#2a1c12" stroke="{OUT}" stroke-width="4"/>')
        s2.append(f'<polygon points="{pts([(0, y + 40), (1080, y + 38), (1080, y + 46), (0, y + 50)])}" fill="#140c08"/>')
    s.append("".join(s2))
    s.append(f'<rect x="0" y="0" width="70" height="1920" fill="#3a281a" stroke="{OUT}" stroke-width="5"/>')
    s.append(f'<rect x="1010" y="0" width="70" height="1920" fill="#3a281a" stroke="{OUT}" stroke-width="5"/>')
    s.append(vig(.6))
    return "".join(s) + grit(.3)

# ------------------------------------------------------------------ the case file
def dossier():
    r = random.Random(5)
    s = ['<rect width="1080" height="1920" fill="#3a2a1c"/>', '<rect width="1080" height="1920" filter="url(#stain)" opacity=".6"/>']
    s.append(P("M90,430 L990,450 L980,1660 L80,1640 Z", "#c8a868", 7))          # folder
    s.append(P("M120,470 L960,486 L950,1620 L110,1604 Z", "#efe6cc", 5))         # paper
    s.append(T(530, 560, "CASE FILE 019", 74, "#1a1410", "Anton", "middle", 'letter-spacing="6"'))
    s.append(T(530, 630, "SUBJECT: THE ALTERNATE", 40, "#8a1a10", MONO))
    s.append(L("M160,660 L900,672", "#1a1410", 4))
    # polaroid
    s.append(f'<g transform="rotate(-5 300 860)"><rect x="160" y="700" width="300" height="350" fill="#f4f0e6" stroke="{OUT}" stroke-width="5"/>'
             f'<clipPath id="pol"><rect x="180" y="720" width="260" height="260"/></clipPath><rect x="180" y="720" width="260" height="260" fill="#2a2420"/>'
             f'<g clip-path="url(#pol)">{alt(310, 1610, .9)}</g>' + T(310, 1030, "DO NOT LOOK", 34, "#1a1410", "Caveat") + '</g>')
    notes = ["MIMICS ANY VOICE", "WORD FOR WORD", "NEVER FORCES ENTRY", "WAITS TO BE SEEN", "TAKES YOUR FACE"]
    for k, n in enumerate(notes):
        s.append(T(510, 780 + k * 72, f"• {n}", 38, "#1a1410", MONO, "start"))
    s.append(L("M160,1190 L900,1200", "#1a1410", 3))
    for k in range(6):
        y = 1250 + k * 54
        s.append(f'<rect x="170" y="{y}" width="{r.randint(420, 700)}" height="22" fill="#1a1410" opacity=".85"/>')   # redacted
    return "".join(s) + grit(.3)

def dossier_marks():
    return (f'<g transform="rotate(-14 700 1450)"><rect x="520" y="1380" width="400" height="140" fill="none" stroke="#c4161a" stroke-width="12"/>'
            + T(720, 1480, "CLASSIFIED", 76, "#c4161a", "Anton", "middle", 'letter-spacing="4"') + '</g>'
            + L("M500,980 C560,950 700,950 760,990 C800,1020 760,1040 700,1046 C600,1050 520,1030 500,990 Z", "#c4161a", 7))

# ------------------------------------------------------------------ the face comes off
FACE_TF = 'translate(540,940) scale(2.6) translate(-540,-500)'
def face():
    s = ['<rect width="1080" height="1920" fill="#120c0c"/>', '<ellipse cx="540" cy="920" rx="520" ry="620" fill="#ff3a20" opacity=".1" filter="url(#bl60)"/>']
    s.append(f'<g transform="{FACE_TF}">{EA.alternate_fig()}</g>')
    s.append(vig(.75))
    return "".join(s) + grit(.3)

def face_gap():   # what he does with them: a limp, peeled face hanging from his long fingers
    m = []
    m.append(P("M210,1060 C260,1030 380,1030 420,1070 C450,1180 440,1320 400,1440 C370,1520 300,1540 250,1500 "
               "C200,1440 170,1300 180,1180 C184,1120 190,1080 210,1060 Z", "#d9a67c", 6))   # the skin, sagging
    m.append(F("M380,1080 C420,1180 420,1320 390,1440 C370,1500 320,1520 290,1510 C360,1440 390,1300 380,1080 Z", "#b07c56"))
    for ex, ey in ((262, 1190), (360, 1196)):
        m.append(P(f"M{ex-26},{ey} C{ex-18},{ey-22} {ex+18},{ey-22} {ex+26},{ey} C{ex+20},{ey+40} {ex-20},{ey+40} {ex-26},{ey} Z", "#0a0606", 4))
    m.append(P("M270,1370 C300,1356 340,1356 360,1372 C350,1420 290,1424 270,1370 Z", "#0a0606", 4))
    m.append(L("M300,1250 C296,1290 304,1310 316,1316", "#8a5a3e", 5))
    m.append(L("M220,1090 C250,1070 300,1064 340,1072", "#3a2618", 9))                    # brows still on it
    m.append(P("M-20,700 C80,720 200,780 300,840 L340,900 C260,900 140,860 -20,800 Z", ALT_CD, 6))   # his arm, reaching in from the side
    m.append(P("M250,830 C290,800 400,810 420,850 L420,890 L240,890 Z", EA.SK, 5))
    for k in range(4):   # his fingers pinching the top edge
        x = 236 + k * 46
        d = f"M{x+40},880 C{x+30},960 {x+16},1020 {x+8},1080"
        m.append(L(d, OUT, 22) + L(d, EA.SK, 14))
    m.append(L("M210,1500 C200,1560 214,1600 206,1660 M300,1530 C306,1590 296,1630 304,1700", "#d9a67c", 8))   # drips of skin
    return "".join(m)

# ------------------------------------------------------------------ footsteps on the stairs
def stairs():
    s = ['<rect width="1080" height="1920" fill="#0c0a0b"/>']
    # looking down the staircase from her bedroom door; the phone on speaker glowing on the top step
    for k in range(10):
        y0 = 560 + k * 128
        w0 = 300 + k * 80
        s.append(f'<polygon points="{pts([(540 - w0/2, y0), (540 + w0/2, y0), (540 + w0/2 + 40, y0 + 128), (540 - w0/2 - 40, y0 + 128)])}" fill="{"#2e2622" if k % 2 else "#251e1b"}" stroke="{OUT}" stroke-width="4"/>')
    s.append(P("M180,480 L210,480 L60,1920 L0,1920 L0,1700 Z", "#3a2a1e", 5))
    for k in range(9):
        s.append(f'<rect x="{150 - k*16}" y="{560 + k*140}" width="14" height="{150 + k*14}" fill="#3a2a1e" stroke="{OUT}" stroke-width="3"/>')
    s.append(f'<rect x="300" y="440" width="480" height="130" fill="#141012"/>')
    s.append('<ellipse cx="540" cy="520" rx="200" ry="70" fill="#8aa4c8" opacity=".18" filter="url(#bl30)"/>')
    return "".join(s) + vig(.75) + grit(.3)

def stairs_shadow():   # a long shadow climbing the wall
    return ('<g opacity=".85"><path d="M720,1900 C760,1700 780,1400 800,1100 C808,980 840,900 880,880 C930,870 950,930 940,1010 '
            'C930,1100 900,1200 900,1400 C900,1600 920,1800 940,1920 Z" fill="#000"/>'
            '<ellipse cx="900" cy="820" rx="62" ry="80" fill="#000"/></g>')

def step_feet():   # s14: a slipper settles on the step, slow and heavy
    s = ['<rect width="1080" height="1920" fill="#0c0a0b"/>']
    for k in range(4):
        y0 = 700 + k * 300
        s.append(f'<polygon points="{pts([(0, y0), (1080, y0), (1080, y0 + 300), (0, y0 + 300)])}" fill="{"#2e2622" if k % 2 else "#251e1b"}" stroke="{OUT}" stroke-width="6"/>')
        s.append(f'<rect x="0" y="{y0+270}" width="1080" height="30" fill="#3e332c"/>')
    s.append(f'<g transform="translate(540,1290) scale(2.4) translate(-540,-1326)">'
             + "".join(P(f"M{540+sx*8},1000 L{540+sx*96},1000 L{540+sx*88},1300 L{540+sx*16},1300 Z", "#3c3a3a", 6) for sx in (-1, 1))
             + "".join(P(f"M{540+sx*6},1292 L{540+sx*96},1292 C{540+sx*112},1310 {540+sx*104},1330 {540+sx*80},1330 L{540+sx*10},1330 Z", "#5a3c2a", 5) for sx in (-1, 1))
             + '</g>')
    s.append('<ellipse cx="540" cy="1300" rx="360" ry="60" fill="#000" opacity=".5"/>')
    for k in range(3):   # creak lines
        s.append(L(f"M{150+k*30},{1240+k*24} l-60,10 M{930-k*30},{1240+k*24} l60,10", "#c8b890", 6, 'opacity=".7"'))
    return "".join(s) + vig(.8) + grit(.3)

# ------------------------------------------------------------------ the closet door creaks open (from inside)
def closet_open_bg():
    s = ['<rect width="1080" height="1920" fill="#e0c088"/>', '<rect width="1080" height="1920" fill="#2a2018" opacity=".5"/>']
    s.append(f'<g>{alt(540, 1820, 1.3)}</g>')
    s.append('<rect width="1080" height="1920" fill="#000" opacity=".4"/>')
    s.append('<ellipse cx="540" cy="700" rx="600" ry="420" fill="#ffe0a0" opacity=".25" filter="url(#bl60)"/>')
    return "".join(s)

def closet_door(side):
    x0 = 0 if side == "L" else 540
    s = [f'<rect x="{x0}" y="0" width="540" height="1920" fill="#2a1c12" stroke="{OUT}" stroke-width="8"/>']
    for k in range(28):
        y = 40 + k * 66
        s.append(f'<rect x="{x0+40}" y="{y}" width="460" height="40" fill="#3a281a" stroke="{OUT}" stroke-width="3"/>')
        s.append(f'<rect x="{x0+40}" y="{y+40}" width="460" height="26" fill="#e0c088" opacity=".35"/>')
    s.append(f'<circle cx="{x0 + (510 if side == "L" else 30)}" cy="1000" r="16" fill="#8a7a5a" stroke="{OUT}" stroke-width="4"/>')
    return "".join(s)

# ------------------------------------------------------------------ the voice on the receiver
def receiver():
    s = ['<rect width="1080" height="1920" fill="#120e0c"/>']
    s.append(f'<rect x="120" y="300" width="840" height="1620" fill="#e0c088" opacity=".22"/>')   # closet doorway behind him
    s.append(P("M120,300 L160,300 L160,1920 L120,1920 Z", "#3a281a", 5) + P("M920,300 L960,300 L960,1920 L920,1920 Z", "#3a281a", 5))
    s.append(f'<g>{alt(540, 3260, 3.0)}</g>')
    s.append('<ellipse cx="700" cy="820" rx="160" ry="200" fill="#7aff9a" opacity=".14" filter="url(#bl30)"/>')
    s.append(vig(.7))
    return "".join(s) + grit(.3)

# ------------------------------------------------------------------ the CAD map: he's coming to your building
def map_bg():
    s = ['<rect width="1080" height="1920" fill="#0a0e12"/>']
    s.append(A.city_map(40, 460, 1000, 1100, 11, pin=False))
    s.append(T(540, 1640, "CAD · LIVE UNIT TRACKING", 40, "#8ab4cc", "Anton", "middle", 'letter-spacing="5"'))
    # 41 Elm Hollow Rd (house) and the dispatch center (you)
    s.append(f'<circle cx="230" cy="1350" r="30" fill="#ffd06a" stroke="{OUT}" stroke-width="5"/>')
    s.append(T(230, 1420, "41 ELM HOLLOW", 34, "#ffd06a", "Anton"))
    s.append(P("M760,560 L900,560 L900,700 L760,700 Z", "#3a5a7a", 5))
    s.append(T(830, 650, "YOU", 52, "#ffffff", "Anton"))
    s.append(T(830, 750, "DISPATCH CENTER", 30, "#9ad4ff", "Anton"))
    return "".join(s) + grit(.25)

ROUTE = "M230,1350 L230,1180 L480,1160 L500,920 L700,900 L720,740 L830,700"
def map_route():
    return L(ROUTE, "#ff2a1a", 14, 'stroke-dasharray="26 18"') + f'<circle cx="830" cy="700" r="40" fill="none" stroke="#ff2a1a" stroke-width="8"/>'

# ------------------------------------------------------------------ the line goes dead
def dead(lit):
    x, y = 70, 470
    if lit:
        i = [f'<rect x="{x+50}" y="{y+120}" width="840" height="96" fill="#0e3a1c" stroke="#3aff6a" stroke-width="4"/>',
             T(x + 80, y + 184, "● LINE 1 · CONNECTED", 52, "#3aff6a", "Anton", "start", 'letter-spacing="2"')]
        r = random.Random(4)
        for k in range(40):
            hgt = 10 + 50 * r.random()
            i.append(f'<rect x="{x+60+k*21}" y="{y+420-hgt:.0f}" width="13" height="{hgt*2:.0f}" fill="#5ad0ff"/>')
        return f'<g>{"".join(i)}</g>'
    i = [f'<rect x="{x+26}" y="{y+26}" width="888" height="70" fill="#14324a"/>',
         T(x + 50, y + 76, "COUNTY 911 · CAD", 40, "#9ad4ff", "Anton", "start", 'letter-spacing="3"'),
         T(x + 890, y + 76, "02:21:44", 40, "#ffd06a", "Anton", "end"),
         f'<rect x="{x+50}" y="{y+120}" width="840" height="96" fill="#2a0a0a" stroke="#ff3a24" stroke-width="4"/>',
         T(x + 80, y + 184, "LINE 1 · DISCONNECTED", 52, "#ff5a3a", "Anton", "start", 'letter-spacing="2"'),
         L(f"M{x+60},{y+420} L{x+880},{y+420}", "#5ad0ff", 5),
         T(x + 60, y + 560, "CALL ENDED BY: CALLER", 38, "#dfe8ee", MONO, "start"),
         T(x + 60, y + 620, "CALLBACK: NO ANSWER", 38, "#ffd06a", MONO, "start")]
    return desk_room() + monitor(x, y, 940, 700, "".join(i)) + grit()

# ------------------------------------------------------------------ the hallway motion sensor
def hallway():
    s = ['<rect width="1080" height="1920" fill="#14181c"/>']
    vx, vy = 540, 980
    s.append(f'<polygon points="{pts([(0, 1920), (1080, 1920), (620, vy + 120), (460, vy + 120)])}" fill="#1e2226"/>')
    s.append(f'<polygon points="{pts([(0, 300), (460, vy - 160), (460, vy + 120), (0, 1920)])}" fill="#1a1e22"/>')
    s.append(f'<polygon points="{pts([(1080, 300), (620, vy - 160), (620, vy + 120), (1080, 1920)])}" fill="#171b1f"/>')
    s.append(f'<rect x="460" y="{vy-160}" width="160" height="280" fill="#08090a"/>')
    for k in range(5):   # ceiling lights, all off
        z = 1 + k * .8
        s.append(f'<rect x="{540 - 120/z:.0f}" y="{vy - 160 - 480/z:.0f}" width="{240/z:.0f}" height="{24/z:.0f}" fill="#2a2e32"/>')
    s.append(L(f"M0,1500 L460,{vy+80}", "#2e3236", 8) + L(f"M1080,1500 L620,{vy+80}", "#2e3236", 8))
    # the sensor box on the right wall, big
    s.append(P("M700,600 L920,560 L920,820 L700,840 Z", "#d8d4c8", 7))
    s.append(f'<ellipse cx="810" cy="690" rx="70" ry="64" fill="#2a2a2a" stroke="{OUT}" stroke-width="5"/>')
    s.append(T(810, 806, "HALL B · MOTION", 26, "#2a2420", "Anton", "middle", 'transform="rotate(-6 810 800)"'))
    s.append(vig(.7))
    return "".join(s) + grit(.3)

def hall_red():
    return ('<circle cx="810" cy="690" r="34" fill="#ff2a1a" filter="url(#glow)"/>'
            '<ellipse cx="810" cy="700" rx="420" ry="420" fill="#ff2a1a" opacity=".22" filter="url(#bl60)"/>'
            '<rect width="1080" height="1920" fill="#ff1a0a" opacity=".08"/>')

# ------------------------------------------------------------------ the knock on your glass door
def glassdoor():
    s = ['<rect width="1080" height="1920" fill="#0e131a"/>']
    s.append(P("M180,360 L900,360 L900,1920 L180,1920 Z", "#2a2e34", 8))       # door frame
    s.append(f'<rect x="230" y="420" width="620" height="1100" fill="#8a96a2"/>')   # frosted glass, lit red from the hall
    s.append(f'<rect x="230" y="420" width="620" height="1100" fill="#ff3a20" opacity=".28"/>')
    s.append(f'<rect x="230" y="420" width="620" height="1100" filter="url(#grit)" opacity=".7"/>')
    # a silhouette behind the frosted glass: hair like yours, a headset like yours, knuckles raised
    sil = []
    sil.append("M300,1520 C300,1260 380,1160 540,1140 C700,1160 780,1260 780,1520 Z")
    sil.append("M430,820 C430,700 480,640 540,640 C610,640 660,700 660,820 C660,940 610,1020 540,1024 C470,1020 430,940 430,820 Z")
    s.append('<g filter="url(#bl8)" opacity=".85">' + "".join(F(d, "#1a1010") for d in sil)
             + F("M410,800 C400,660 460,600 540,596 C620,600 690,660 680,800", "none", 'stroke="#1a1010" stroke-width="22"')
             + F("M700,1100 L760,880 L840,880 L840,980 L780,1120 Z", "#1a1010") + '</g>')
    s.append(f'<rect x="300" y="1560" width="480" height="70" fill="#1a1c20" stroke="{OUT}" stroke-width="4"/>')
    s.append(T(540, 1608, "DISPATCH · AUTHORIZED ONLY", 34, "#e6dcc0", "Anton", "middle", 'letter-spacing="2"'))
    s.append(P("M820,1000 L860,1000 L860,1140 L820,1140 Z", "#8a8a8a", 5))      # handle
    s.append(vig(.65))
    return "".join(s) + grit(.3)

def knock():   # knock rings on the glass
    return "".join(f'<ellipse cx="800" cy="930" rx="{60+k*50}" ry="{50+k*40}" fill="none" stroke="#ffe8d0" stroke-width="{6-k}" opacity="{.6-k*.12:.2f}"/>' for k in range(4))

# ------------------------------------------------------------------ you forgot your keys
def keys_bg():
    s = ['<rect width="1080" height="1920" fill="#1a0c0a"/>', '<ellipse cx="540" cy="900" rx="560" ry="700" fill="#ff3a20" opacity=".22" filter="url(#bl60)"/>']
    return "".join(s)

def keys_fig():
    s = [A.leo("double")]
    # dangling your keys, on your DISPATCH lanyard tag
    s.append(f'<g transform="translate(820,1180) scale(1.6) translate(-820,-1180)">')
    s.append(L("M820,1180 L820,1300", "#8c1a14", 8))
    for k in range(3):
        s.append(f'<g transform="rotate({-20 + k*20} 820 1310)"><circle cx="820" cy="1330" r="22" fill="none" stroke="#c8c0a8" stroke-width="7"/>'
                 f'<path d="M820,1352 L820,1440 L834,1440 L834,1420 L826,1420 L826,1404 L838,1404 L838,1390 L826,1390 Z" fill="#c8b070" stroke="{OUT}" stroke-width="3"/></g>')
    s.append(P("M790,1150 C800,1124 846,1124 856,1146 L858,1196 C846,1212 800,1212 790,1196 Z", A.SKIN, 5))
    for k in range(3):
        s.append(L(f"M792,{1156+k*14} C806,{1152+k*14} 834,{1152+k*14} 852,{1158+k*14}", A.SKIN_S, 3))
    s.append('</g>')
    return "".join(s)

def keys_glass():   # the glass between you: reflections, a handprint
    s = [f'<polygon points="{pts([(80, 0), (200, 0), (-200, 1920), (-320, 1920)])}" fill="#ffffff" opacity=".06"/>',
         f'<polygon points="{pts([(700, 0), (760, 0), (360, 1920), (300, 1920)])}" fill="#ffffff" opacity=".05"/>']
    s.append('<g opacity=".25">' + "".join(L(f"M{180+i*24},{1300} L{170+i*28},{1210-i*8}", "#ffffff", 14) for i in range(4))
             + '<ellipse cx="220" cy="1330" rx="56" ry="46" fill="#ffffff"/></g>')
    return "".join(s) + vig(.6) + grit(.25)

SCENES = {
    "call":        lambda: [("cl_screen", call()), ("cl_flash", call_flash())],
    "closet":      lambda: [("cs_closet", closet()), ("cs_stripes", closet_stripes())],
    "downstairs":  lambda: [("ds_stairs", downstairs())],
    "callerid":    lambda: [("ci_screen", callerid()), ("ci_mark", cid_mark())],
    "lines":       lambda: [("ln_phone", lines()), ("ln_ring", lines_ring())],
    "wave":        lambda: [("wv_screen", wave()), ("wv_match", wave_match())],
    "leo_x":       lambda: [("l_fear", A.leo("fear")), ("l_talk", A.leo("talk")), ("l_frozen", A.leo("frozen"))],
    "slats":       lambda: [("sl_slats", slats())],
    "dossier":     lambda: [("dx_file", dossier()), ("dx_marks", dossier_marks())],
    "face":        lambda: [("fc_face", face()), ("fc_gap", face_gap())],
    "stairs":      lambda: [("st_stairs", stairs()), ("st_shadow", stairs_shadow()), ("st_feet", step_feet())],
    "closet_open": lambda: [("co_bg", closet_open_bg()), ("co_L", closet_door("L")), ("co_R", closet_door("R"))],
    "receiver":    lambda: [("rc_alt", receiver())],
    "map":         lambda: [("mp_map", map_bg()), ("mp_route", map_route())],
    "dead":        lambda: [("dd_screen", dead(False)), ("dd_lit", dead(True))],
    "sensor":      lambda: [("hs_hall", hallway()), ("hs_red", hall_red())],
    "glassdoor":   lambda: [("gd_door", glassdoor()), ("gd_knock", knock())],
    "keys":        lambda: [("ky_bg", keys_bg()), ("ky_fig", keys_fig()), ("ky_glass", keys_glass())],
}

if __name__ == "__main__":
    want = sys.argv[1:] or list(SCENES)
    names = []
    for sc in want:
        for name, body in SCENES[sc]():
            svg(name, body); names.append(name)
    print(" ".join(names))
