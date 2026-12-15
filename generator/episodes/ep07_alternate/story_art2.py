#!/usr/bin/env python3
"""ep07 story scenes after "You're Leo" (1080x1920 SVG layers -> PNG). Same ink-outline vintage look as story_art.py.
python3 story_art2.py [scene ...]   (no args = everything)  -> prints the layer names to render"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import story_art as A
from story_art import P, F, L, T, OUT, svg, pts, contact
import elev_art as EA
os.chdir(HERE)

MONO = "Special Elite"
SKIN, SKIN_S = A.SKIN, A.SKIN_S
W_SK, W_SK_S = "#e2b896", "#b88a66"           # the caller (the wife)
ALT_CD = "#a8874e"                            # the Alternate's cardigan

def alt(tx, ty, sc, extra="", rim="rimAlt", dim=False, shadow=True):
    """THE ALTERNATE (elevator art, block coords: feet at y 1326, head 360-610) placed with its feet at (tx, ty)."""
    return f'<g transform="translate({tx},{ty}) scale({sc}) translate(-540,-1326)" {extra}>{EA.alternate_fig(rim, shadow, dim)}</g>'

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

def desk_room():   # BACKGROUND (0.3x): the dispatch floor behind your desk
    s = ['<rect width="1080" height="1920" fill="url(#wallg)"/>', '<rect width="1080" height="1920" filter="url(#stain)" opacity=".3"/>']
    for x in range(0, 1080, 135):
        s.append(f'<rect x="{x+4}" y="240" width="127" height="900" fill="#1a212b" stroke="#0e1218" stroke-width="4"/>')
    for k in range(4):   # dim ceiling strip lights
        s.append(f'<rect x="{90 + k*250}" y="150" width="150" height="22" rx="6" fill="#c8d8e8" opacity=".35"/>'
                 f'<ellipse cx="{165 + k*250}" cy="190" rx="160" ry="60" fill="#c8d8e8" opacity=".06" filter="url(#bl30)"/>')
    for k, x in enumerate((150, 410, 670, 930)):
        s.append(A.console(x, 1160, 220, .95, glow=k % 2 == 0))
    for k, x in enumerate((70, 360, 720, 1010)):
        s.append(A.console(x, 1330, 300, 1.25, glow=k in (0, 3)))
    s.append(vig(.55))
    return "".join(s) + grit(.3)

def desk_top():   # the near desk surface everything stands on (mid layer, runs under the foreground lip)
    return (F("M-60,1240 L1140,1240 L1140,1980 L-60,1980 Z", "#3a2e24")
            + F("M-60,1240 L1140,1240 L1140,1262 L-60,1262 Z", "#4e3e2e")
            + '<ellipse cx="540" cy="1320" rx="520" ry="90" fill="#7ac8ff" opacity=".1" filter="url(#bl30)"/>')

def on_desk(x, y, w, h, inner):   # a CAD monitor standing on the desk, with its spill and contact shadow
    return (f'<ellipse cx="{x+w/2}" cy="{y+h/2}" rx="{w*.62:.0f}" ry="{h*.62:.0f}" fill="#5ab0e0" opacity=".12" filter="url(#bl60)"/>'
            + desk_top() + contact(x + w / 2, y + h + 94, 190, 26, .85) + monitor(x, y, w, h, inner))

def desk_front():   # FOREGROUND (1.4x): the desk lip right in front of the lens, a mug, a pen
    s = [P("M-80,1640 L1160,1640 L1160,2000 L-80,2000 Z", "#2c231b", 7), F("M-80,1640 L1160,1640 L1160,1668 L-80,1668 Z", "#5a4836")]
    s.append(contact(150, 1636, 90, 16, .8))
    s.append(P("M90,1500 L210,1500 L200,1630 C196,1644 104,1644 100,1630 Z", "#7a2a1e", 6))   # mug
    s.append(F("M180,1510 L208,1510 L198,1628 L170,1632 Z", "#5a1c14"))
    s.append(L("M208,1530 C250,1530 252,1592 204,1596", OUT, 16) + L("M208,1530 C250,1530 252,1592 204,1596", "#7a2a1e", 9))
    s.append(F("M96,1500 C120,1514 180,1514 204,1500 C180,1492 120,1492 96,1500 Z", "#1a0e08"))
    s.append(L("M860,1600 L1060,1560", OUT, 16) + L("M860,1600 L1060,1560", "#c8a040", 9))   # pen
    s.append('<ellipse cx="540" cy="1650" rx="560" ry="40" fill="#7ac8ff" opacity=".08" filter="url(#bl30)"/>')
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
    return on_desk(x, y, 940, 700, "".join(i))

def call_flash():
    return '<rect x="120" y="590" width="840" height="96" fill="#ff3a24" opacity=".35"/>'

# ------------------------------------------------------------------ the caller, hiding in her closet
def closet_bg():   # BACKGROUND: the back of the closet, clothes hanging overhead
    s = ['<rect width="1080" height="1920" fill="#0b0908"/>', '<rect width="1080" height="1920" filter="url(#stain)" opacity=".35"/>',
         '<ellipse cx="820" cy="1000" rx="380" ry="700" fill="#ffd9a0" opacity=".07" filter="url(#bl60)"/>']
    for k in range(9):   # plank wall
        s.append(L(f"M{k*120+40},300 L{k*120+40},1920", "#050403", 4))
    s.append(F("M0,1640 L1080,1580 L1080,1920 L0,1920 Z", "#14100c"))   # closet floor
    # hanging clothes overhead
    s.append(L("M0,330 L760,330", "#5a4a3a", 10))
    for k, (x, c) in enumerate(((70, "#3a2a3a"), (220, "#2a3440"), (380, "#4a2a22"), (560, "#2e2e26"))):
        s.append(L(f"M{x+60},330 L{x+60},360", "#8a8070", 5))
        s.append(P(f"M{x},380 L{x+120},380 L{x+150},{760+k*30} L{x-30},{760+k*30} Z", c, 6))
        s.append(P(f"M{x+40},360 C{x+40},350 {x+80},350 {x+80},360 L{x+120},382 L{x},382 Z", c, 4))
    return "".join(s) + vig(.5) + grit(.3)

def closet_slats_door():   # FOREGROUND: the slatted door on the right, light leaking through
    s = []
    for k in range(24):
        y = 316 + k * 64
        s.append(f'<polygon points="{pts([(800, y), (1120, y - 30), (1120, y + 14), (800, y + 34)])}" fill="#ffd9a0" opacity=".22"/>')
        s.append(f'<rect x="780" y="{y+18}" width="360" height="28" fill="#2a1c12" stroke="{OUT}" stroke-width="3"/>')
    s.append(f'<rect x="760" y="-40" width="40" height="2000" fill="#3a281a" stroke="{OUT}" stroke-width="5"/>')
    s.append(F("M770,-40 L782,-40 L782,1960 L770,1960 Z", "#ffd9a0", 'opacity=".35"'))   # its lit edge
    return "".join(s)

def closet_woman():   # MID: her, crouched, phone to her ear, lit by its screen
    s = ['<ellipse cx="330" cy="1380" rx="300" ry="560" fill="#000" opacity=".45" filter="url(#bl60)"/>']   # her shadow on the wall
    s.append('<g filter="url(#rimWife)">')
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
    s.append('</g>')
    s.append('<ellipse cx="560" cy="960" rx="140" ry="160" fill="#9ad4ff" opacity=".12" filter="url(#bl30)"/>')
    return "".join(s)

def closet_stripes():   # the light through the slats, flickering as someone passes the lamp
    return "".join(f'<polygon points="{pts([(760, 1100 + k*90), (760, 1122 + k*90), (100, 1260 + k*90), (60, 1220 + k*90)])}" fill="#ffd9a0" opacity=".12"/>' for k in range(6))

# ------------------------------------------------------------------ downstairs: something that sounds like her husband
def downstairs_bg():   # BACKGROUND: the living room at the foot of the stairs, front door open on the moon
    s = ['<rect width="1080" height="1920" fill="#141214"/>', '<rect width="1080" height="1920" filter="url(#stain)" opacity=".3"/>']
    s.append(f'<rect x="560" y="520" width="180" height="440" fill="#8aa4c8" opacity=".4"/>')
    s.append('<circle cx="690" cy="600" r="26" fill="#e8eef8" opacity=".55" filter="url(#glow)"/>')
    s.append(P("M560,520 L640,540 L640,980 L560,960 Z", "#2a2420", 4))
    s.append(f'<polygon points="{pts([(560, 960), (740, 960), (900, 1100), (520, 1100)])}" fill="#8aa4c8" opacity=".14"/>')
    s.append(P("M330,930 L420,900 L430,920 L340,950 Z", "#5a4430", 4) + P("M410,880 C440,870 470,890 460,920 L420,930 Z", "#c8b080", 4))
    s.append(F("M0,960 L1080,960 L1080,1920 L0,1920 Z", "#1c1618"))
    return "".join(s) + vig(.6)

def downstairs():   # MID: the stairwell you look down, and him at the bottom, looking up
    s = [F("M0,0 L1080,0 L1080,1920 L0,1920 Z M270,480 L270,990 L810,990 L810,480 Z", "#0d0b0c", 'fill-rule="evenodd"'),
         L("M270,480 L270,990 M810,480 L810,990 M270,480 L810,480", "#2a2224", 10)]
    # steps going down toward you from the top landing
    for k in range(9):
        y0 = 980 + k * 104
        w0 = 380 + k * 70
        s.append(f'<polygon points="{pts([(540 - w0/2, y0), (540 + w0/2, y0), (540 + w0/2 + 35, y0 + 104), (540 - w0/2 - 35, y0 + 104)])}" fill="{"#2c2420" if k % 2 else "#241d1a"}" stroke="{OUT}" stroke-width="4"/>')
        s.append(f'<rect x="{540 - w0/2 - 35:.0f}" y="{y0+92}" width="{w0+70:.0f}" height="12" fill="#3e332c"/>')
    s.append('<polygon points="540,1000 900,1920 180,1920" fill="#8aa4c8" opacity=".05" filter="url(#bl30)"/>')   # moonlight up the steps
    s.append(f'<g>{alt(470, 990, .5, rim="rimMoon", dim=True)}</g>')   # backlit by the moon, looking up at you
    return "".join(s) + grit(.3)

def downstairs_rail():   # FOREGROUND: the banister rail and spindles, right beside you
    s = []
    for k in range(9):
        x = 820 + k * 34
        s.append(f'<rect x="{x}" y="{960 + k*110}" width="16" height="{300 + k*60}" fill="#3a2a1e" stroke="{OUT}" stroke-width="3"/>')
    s.append(L("M790,930 L1120,1900", "#4a3626", 26) + L("M790,930 L1120,1900", OUT, 4, 'transform="translate(0,14)"'))
    s.append(L("M790,930 L1120,1900", "#a8c4ff", 3, 'opacity=".5" transform="translate(-6,-8)"'))   # moonlight on the rail
    s.append(F("M-40,-40 L1120,-40 L1120,420 L-40,470 Z", "#080607"))   # the ceiling edge over the stairwell
    return "".join(s) + vig(.7)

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
    return on_desk(x, y, 940, 700, "".join(i))

def cid_mark():   # the red marker circle around the name, and the SPOUSE stamp
    return (L("M110,700 C160,630 560,610 720,660 C800,690 790,760 700,790 C520,830 200,820 130,780 C90,750 96,720 140,690", "#ff2a1a", 10)
            + f'<g transform="rotate(-12 800 930)"><rect x="660" y="880" width="290" height="100" fill="none" stroke="#ff2a1a" stroke-width="9"/>'
            + T(805, 954, "HUSBAND?!", 58, "#ff2a1a", "Anton") + '</g>')

# ------------------------------------------------------------------ the second line rings
def lines():
    s = [desk_top(), contact(540, 1396, 520, 40, .9)]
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
    return "".join(s)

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
    return on_desk(x, y, 940, 700, "".join(i))

def wave_match():
    return (f'<g transform="rotate(-6 540 830)"><rect x="300" y="770" width="480" height="120" fill="#3a0c0c" stroke="#ff2a1a" stroke-width="8"/>'
            + T(540, 856, "MATCH 100.0%", 74, "#ff3a24", "Anton", "middle", 'letter-spacing="3"') + '</g>')

# ------------------------------------------------------------------ through the closet slats
def slats_bg():   # BACKGROUND: her bedroom beyond the slats, moonlit bed, the hall light in the doorway
    s = ['<rect width="1080" height="1920" fill="#232838"/>', '<rect width="1080" height="1920" filter="url(#stain)" opacity=".3"/>']
    s.append(F("M0,1480 L1080,1480 L1080,1920 L0,1920 Z", "#1a1c28"))
    s.append(f'<rect x="620" y="500" width="300" height="980" fill="#e8c890" opacity=".55"/>')
    s.append(P("M600,480 L940,480 L940,1490 L920,1490 L920,500 L620,500 L620,1490 L600,1490 Z", "#2a2c3a", 5))   # door frame
    s.append(f'<polygon points="{pts([(620, 1480), (920, 1480), (1080, 1920), (440, 1920)])}" fill="#e8c890" opacity=".16"/>')
    s.append(P("M80,1180 L560,1180 L580,1500 L60,1500 Z", "#3a3c52", 6))
    s.append(P("M80,1140 C200,1100 440,1100 560,1140 L560,1200 L80,1200 Z", "#d8d4e4", 5))
    s.append(contact(320, 1500, 300, 30, .7))
    s.append('<rect width="1080" height="1920" fill="#0a0c18" opacity=".22"/>')
    return "".join(s)

def slats_alt():   # MID: him, standing in the lit doorway, his long shadow reaching for the closet
    s = [f'<polygon points="{pts([(700, 1480), (840, 1480), (700, 1920), (380, 1920)])}" fill="#000" opacity=".5" filter="url(#bl20)"/>']
    s.append(f'<g>{alt(770, 1480, .9, rim="rimBack")}</g>')
    return "".join(s)

def slats():   # FOREGROUND: the slats. We are inside the closet; they cover everything
    s = []
    s2 = []
    for k in range(30):
        y = -10 + k * 66
        s2.append(f'<polygon points="{pts([(0, y), (1080, y), (1080, y + 46), (0, y + 50)])}" fill="#2a1c12" stroke="{OUT}" stroke-width="4"/>')
        s2.append(f'<polygon points="{pts([(0, y + 40), (1080, y + 38), (1080, y + 46), (0, y + 50)])}" fill="#140c08"/>')
        s2.append(f'<polygon points="{pts([(0, y), (1080, y), (1080, y + 5), (0, y + 5)])}" fill="#e8c890" opacity=".18"/>')   # lit top edges
    s.append("".join(s2))
    s.append(f'<rect x="0" y="0" width="70" height="1920" fill="#3a281a" stroke="{OUT}" stroke-width="5"/>')
    s.append(f'<rect x="1010" y="0" width="70" height="1920" fill="#3a281a" stroke="{OUT}" stroke-width="5"/>')
    s.append(vig(.6))
    return "".join(s) + grit(.3)

# ------------------------------------------------------------------ the case file
def dossier_bg():   # BACKGROUND: the old desk, a lamp pooling light on it
    s = ['<rect width="1080" height="1920" fill="#3a2a1c"/>', '<rect width="1080" height="1920" filter="url(#stain)" opacity=".6"/>']
    for k in range(7):
        s.append(L(f"M-20,{300+k*240} C300,{280+k*240} 700,{330+k*240} 1100,{300+k*240}", "#2a1c10", 5, 'opacity=".6"'))
    s.append('<ellipse cx="420" cy="760" rx="700" ry="760" fill="#ffd890" opacity=".14" filter="url(#bl60)"/>')
    return "".join(s) + vig(.75)

def dossier():   # MID: the folder and the case file
    r = random.Random(5)
    s = [F("M110,470 L1010,490 L1000,1700 L100,1680 Z", "#000", 'opacity=".55" filter="url(#bl20)"')]   # its shadow on the desk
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

def dossier_fg():   # FOREGROUND: a pen and the lamp's brass foot, right at the lens
    s = [contact(880, 1790, 220, 22, .7)]
    s.append(L("M700,1800 L1080,1700", OUT, 26) + L("M700,1800 L1080,1700", "#1e1e22", 18) + L("M706,1792 L1080,1694", "#8a8a90", 4))
    s.append(P("M-60,1720 C80,1700 220,1720 300,1780 L300,1980 L-60,1980 Z", "#7a5a2a", 7))
    s.append(F("M-60,1730 C80,1712 200,1728 280,1780 L270,1800 C200,1754 80,1736 -60,1752 Z", "#e8c070", 'opacity=".7"'))
    return "".join(s)

def dossier_marks():
    return (f'<g transform="rotate(-14 700 1450)"><rect x="520" y="1380" width="400" height="140" fill="none" stroke="#c4161a" stroke-width="12"/>'
            + T(720, 1480, "CLASSIFIED", 76, "#c4161a", "Anton", "middle", 'letter-spacing="4"') + '</g>'
            + L("M500,980 C560,950 700,950 760,990 C800,1020 760,1040 700,1046 C600,1050 520,1030 500,990 Z", "#c4161a", 7))

# ------------------------------------------------------------------ the face comes off
FACE_TF = 'translate(540,940) scale(2.6) translate(-540,-500)'
def face_bg():   # BACKGROUND: the dark hall behind him, red light
    s = ['<rect width="1080" height="1920" fill="#120c0c"/>', '<rect width="1080" height="1920" filter="url(#stain)" opacity=".4"/>',
         '<ellipse cx="300" cy="820" rx="520" ry="680" fill="#ff3a20" opacity=".16" filter="url(#bl60)"/>']
    for k in range(5):
        s.append(L(f"M{-40 + k*260},0 L{-40 + k*260},1920", "#1e1212", 18))
    return "".join(s) + vig(.7)

def face():   # MID: his face, far too close
    s = [f'<g transform="{FACE_TF}">{EA.alternate_fig("rimAltS", shadow=False)}</g>']
    s.append(vig(.55))
    return "".join(s) + grit(.25)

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
def stairs_bg():   # BACKGROUND: the dark hall at the foot of the stairs
    s = ['<rect width="1080" height="1920" fill="#0c0a0b"/>', '<rect width="1080" height="1920" filter="url(#stain)" opacity=".3"/>']
    s.append(f'<rect x="280" y="380" width="520" height="220" fill="#141012"/>')
    s.append('<ellipse cx="540" cy="500" rx="240" ry="90" fill="#8aa4c8" opacity=".2" filter="url(#bl30)"/>')
    s.append(F("M0,0 L300,380 L300,1920 L0,1920 Z", "#100d0e") + F("M1080,0 L780,380 L780,1920 L1080,1920 Z", "#0e0b0c"))
    return "".join(s) + vig(.6)

def stairs():   # MID: the staircase, looking down from her bedroom door; the phone on speaker glowing on the top step
    s = []
    for k in range(10):
        y0 = 560 + k * 128
        w0 = 300 + k * 80
        s.append(f'<polygon points="{pts([(540 - w0/2, y0), (540 + w0/2, y0), (540 + w0/2 + 40, y0 + 128), (540 - w0/2 - 40, y0 + 128)])}" fill="{"#2e2622" if k % 2 else "#251e1b"}" stroke="{OUT}" stroke-width="4"/>')
    s.append(P("M480,1800 L600,1800 L604,1860 L476,1860 Z", "#1c1e22", 5))   # her phone on the top step, on speaker
    s.append('<rect x="490" y="1806" width="100" height="44" fill="#9ad4ff" opacity=".85" filter="url(#glow)"/>')
    s.append('<ellipse cx="540" cy="1820" rx="260" ry="120" fill="#9ad4ff" opacity=".14" filter="url(#bl30)"/>')
    return "".join(s) + grit(.3)

def stairs_rail():   # FOREGROUND: banister spindles at the left edge, the door jamb on the right
    s = [P("M180,420 L220,420 L60,1960 L-40,1960 L-40,1700 Z", "#3a2a1e", 5)]
    for k in range(9):
        s.append(f'<rect x="{150 - k*18}" y="{500 + k*150}" width="18" height="{170 + k*16}" fill="#3a2a1e" stroke="{OUT}" stroke-width="3"/>')
    s.append(P("M1000,-40 L1120,-40 L1120,1960 L1000,1960 Z", "#2a1e16", 6) + F("M1000,-40 L1012,-40 L1012,1960 L1000,1960 Z", "#9ad4ff", 'opacity=".25"'))
    return "".join(s) + vig(.6)

def stairs_shadow():   # a long shadow climbing the wall
    return ('<g opacity=".85"><path d="M720,1900 C760,1700 780,1400 800,1100 C808,980 840,900 880,880 C930,870 950,930 940,1010 '
            'C930,1100 900,1200 900,1400 C900,1600 920,1800 940,1920 Z" fill="#000"/>'
            '<ellipse cx="900" cy="820" rx="62" ry="80" fill="#000"/></g>')

def step_band(y0, k, h=300, x0=-60, x1=1140):
    return (f'<polygon points="{pts([(x0, y0), (x1, y0), (x1, y0 + h), (x0, y0 + h)])}" fill="{"#2e2622" if k % 2 else "#251e1b"}" stroke="{OUT}" stroke-width="6"/>'
            f'<rect x="{x0}" y="{y0+270}" width="{x1-x0}" height="30" fill="#3e332c"/>')

def feet_bg():   # BACKGROUND: the wall and the steps above him
    s = ['<rect width="1080" height="1920" fill="#0c0a0b"/>', '<rect width="1080" height="1920" filter="url(#stain)" opacity=".3"/>']
    for k in range(4):
        s.append(step_band(700 + k * 300, k))
    s.append(step_band(1900, 0, 120))
    s.append('<ellipse cx="540" cy="400" rx="500" ry="300" fill="#8aa4c8" opacity=".08" filter="url(#bl60)"/>')
    return "".join(s) + vig(.7)

def feet_front():   # FOREGROUND: the nearest step, right under the lens
    return step_band(1600, 1, 400) + '<rect x="-60" y="1600" width="1200" height="8" fill="#8aa4c8" opacity=".25"/>' + vig(.5)

def step_feet():   # MID, s14: a slipper settles on the step, slow and heavy
    s = [step_band(1000, 1, 300), step_band(1300, 0, 700)]
    s.append(f'<g transform="translate(540,1290) scale(2.4) translate(-540,-1326)" filter="url(#rimMoonS)">'
             + "".join(P(f"M{540+sx*8},1000 L{540+sx*96},1000 L{540+sx*88},1300 L{540+sx*16},1300 Z", "#3c3a3a", 6) for sx in (-1, 1))
             + "".join(P(f"M{540+sx*6},1292 L{540+sx*96},1292 C{540+sx*112},1310 {540+sx*104},1330 {540+sx*80},1330 L{540+sx*10},1330 Z", "#5a3c2a", 5) for sx in (-1, 1))
             + '</g>')
    s.insert(2, contact(540, 1296, 380, 50, .95))
    for k in range(3):   # creak lines
        s.append(L(f"M{150+k*30},{1240+k*24} l-60,10 M{930-k*30},{1240+k*24} l60,10", "#c8b890", 6, 'opacity=".7"'))
    return "".join(s) + grit(.3)

# ------------------------------------------------------------------ the closet door creaks open (from inside)
def closet_open_bg():   # BACKGROUND: her lamp-lit bedroom
    s = ['<rect width="1080" height="1920" fill="#b8955e"/>', '<rect width="1080" height="1920" filter="url(#stain)" opacity=".5"/>']
    s.append(P("M80,300 L320,300 L320,620 L80,620 Z", "#3a2a1c", 8) + '<rect x="100" y="320" width="200" height="280" fill="#6a5a48"/>')   # a picture frame
    s.append(F("M0,1500 L1080,1500 L1080,1920 L0,1920 Z", "#5a4026"))
    s.append(P("M760,1100 L1120,1100 L1120,1560 L760,1560 Z", "#d8ccb8", 6))   # the bed
    s.append('<ellipse cx="900" cy="500" rx="420" ry="360" fill="#ffe0a0" opacity=".35" filter="url(#bl60)"/>')
    s.append('<rect width="1080" height="1920" fill="#2a1a0c" opacity=".45"/>')
    return "".join(s) + vig(.6)

def closet_open_alt():   # MID: him, right outside the closet, backlit by her lamp
    return f'<g>{alt(540, 1820, 1.3, rim="rimBack", dim=True)}</g>' + '<ellipse cx="540" cy="700" rx="600" ry="420" fill="#ffe0a0" opacity=".12" filter="url(#bl60)"/>'


def closet_door(side):   # FOREGROUND: the two slatted doors, sliding apart
    x0 = -60 if side == "L" else 540
    s = [f'<rect x="{x0}" y="-60" width="600" height="2040" fill="#2a1c12" stroke="{OUT}" stroke-width="8"/>']
    for k in range(29):
        y = 40 + k * 66
        s.append(f'<rect x="{x0+40}" y="{y}" width="460" height="40" fill="#3a281a" stroke="{OUT}" stroke-width="3"/>')
        s.append(f'<rect x="{x0+40}" y="{y+40}" width="460" height="26" fill="#e0c088" opacity=".35"/>')
    s.append(f'<circle cx="{x0 + (510 if side == "L" else 30)}" cy="1000" r="16" fill="#8a7a5a" stroke="{OUT}" stroke-width="4"/>')
    return "".join(s)

# ------------------------------------------------------------------ the voice on the receiver
def receiver_bg():   # BACKGROUND: the lamp-lit bedroom behind him
    s = ['<rect width="1080" height="1920" fill="#120e0c"/>', f'<rect x="80" y="240" width="920" height="1700" fill="#e0c088" opacity=".24"/>',
         '<ellipse cx="540" cy="500" rx="460" ry="320" fill="#ffe0a0" opacity=".16" filter="url(#bl60)"/>']
    return "".join(s) + vig(.5)

def receiver():   # MID: him, leaning into the closet, her phone to his ear
    s = [f'<g>{alt(540, 3260, 3.0, rim="rimAltS", shadow=False)}</g>']
    s.append('<ellipse cx="700" cy="820" rx="160" ry="200" fill="#7aff9a" opacity=".14" filter="url(#bl30)"/>')
    return "".join(s) + grit(.25)

def receiver_jambs():   # FOREGROUND: the closet door jambs
    return (P("M40,-40 L150,-40 L150,1960 L40,1960 Z", "#3a281a", 6) + P("M930,-40 L1040,-40 L1040,1960 L930,1960 Z", "#3a281a", 6)
            + F("M140,-40 L150,-40 L150,1960 L140,1960 Z", "#ffe0a0", 'opacity=".4"') + F("M930,-40 L940,-40 L940,1960 L930,1960 Z", "#ffe0a0", 'opacity=".4"')
            + F("M-60,-60 L1140,-60 L1140,1980 L-60,1980 Z M40,-40 L40,1960 L1040,1960 L1040,-40 Z", "#0a0807", 'fill-rule="evenodd"') + vig(.7))

# ------------------------------------------------------------------ the CAD map: he's coming to your building
def map_bg():   # MID: the big CAD screen (the dispatch floor behind it is the shared desk_room background)
    s = ['<ellipse cx="540" cy="1000" rx="640" ry="720" fill="#5ab0e0" opacity=".12" filter="url(#bl60)"/>',
         F("M10,1600 L1070,1600 L1070,1636 L10,1636 Z", "#000", 'opacity=".6" filter="url(#bl20)"'),
         P("M14,400 L1066,400 L1066,1600 L14,1600 Z", "#16181c", 8)]
    s.append(A.city_map(40, 460, 1000, 1010, 11, pin=False))
    s.append(T(540, 1550, "CAD · LIVE UNIT TRACKING", 40, "#8ab4cc", "Anton", "middle", 'letter-spacing="5"'))
    # 41 Elm Hollow Rd (house) and the dispatch center (you)
    s.append(f'<circle cx="230" cy="1350" r="30" fill="#ffd06a" stroke="{OUT}" stroke-width="5"/>')
    s.append(T(230, 1420, "41 ELM HOLLOW", 34, "#ffd06a", "Anton"))
    s.append(P("M760,560 L900,560 L900,700 L760,700 Z", "#3a5a7a", 5))
    s.append(T(830, 650, "YOU", 52, "#ffffff", "Anton"))
    s.append(T(830, 750, "DISPATCH CENTER", 30, "#9ad4ff", "Anton"))
    for yy in range(460, 1470, 6):
        s.append(f'<rect x="40" y="{yy}" width="1000" height="2" fill="#000" opacity=".16"/>')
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
    return on_desk(x, y, 940, 700, "".join(i))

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
    s.append(f'<ellipse cx="540" cy="{vy-20}" rx="140" ry="200" fill="#9ab0c8" opacity=".08" filter="url(#bl30)"/>')
    return "".join(s) + vig(.6) + grit(.3)

def hall_sensor():   # MID: the motion sensor on the right wall, big, casting a shadow
    s = [F("M724,630 L950,590 L950,860 L724,880 Z", "#000", 'opacity=".55" filter="url(#bl20)"')]
    s.append(P("M700,600 L920,560 L920,820 L700,840 Z", "#d8d4c8", 7))
    s.append(F("M700,600 L920,560 L920,576 L700,616 Z", "#f4f0e6", 'opacity=".7"'))
    s.append(f'<ellipse cx="810" cy="690" rx="70" ry="64" fill="#2a2a2a" stroke="{OUT}" stroke-width="5"/>')
    s.append(T(810, 806, "HALL B · MOTION", 26, "#2a2420", "Anton", "middle", 'transform="rotate(-6 810 800)"'))
    return "".join(s)

def hall_fg():   # FOREGROUND: the office door frame you are looking out of, a conduit pipe overhead
    s = [P("M-60,-60 L110,-60 L110,1980 L-60,1980 Z", "#1c2024", 7), F("M98,-60 L110,-60 L110,1980 L98,1980 Z", "#9ab0c8", 'opacity=".25"')]
    s.append(P("M70,1000 L140,1000 L140,1040 L70,1040 Z", "#6a6a6a", 4))
    s.append(L("M-60,120 L1140,60", OUT, 34) + L("M-60,120 L1140,60", "#3a3e44", 24) + L("M-60,112 L1140,52", "#7a8088", 4))
    return "".join(s) + vig(.5)

def hall_red():
    return ('<circle cx="810" cy="690" r="34" fill="#ff2a1a" filter="url(#glow)"/>'
            '<ellipse cx="810" cy="700" rx="420" ry="420" fill="#ff2a1a" opacity=".22" filter="url(#bl60)"/>'
            '<rect width="1080" height="1920" fill="#ff1a0a" opacity=".08"/>')

# ------------------------------------------------------------------ the knock on your glass door
def glassdoor_bg():   # BACKGROUND: the office wall around the door
    s = ['<rect width="1080" height="1920" fill="url(#wallg)"/>', '<rect width="1080" height="1920" filter="url(#stain)" opacity=".3"/>']
    for x in range(0, 1080, 135):
        s.append(f'<rect x="{x+4}" y="200" width="127" height="1300" fill="#1a212b" stroke="#0e1218" stroke-width="4"/>')
    s.append(F("M0,1700 L1080,1700 L1080,1920 L0,1920 Z", "#101418"))
    s.append('<ellipse cx="540" cy="1000" rx="560" ry="760" fill="#ff3a20" opacity=".1" filter="url(#bl60)"/>')
    return "".join(s) + vig(.6)

def glassdoor():   # MID: your glass office door, lit red from the hall, and the shape behind it
    s = ['<ellipse cx="540" cy="1000" rx="500" ry="720" fill="#ff3a20" opacity=".14" filter="url(#bl60)"/>']
    s.append(P("M180,360 L900,360 L900,1960 L180,1960 Z", "#2a2e34", 8))       # door frame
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
    s.append(F("M186,366 L196,366 L196,1960 L186,1960 Z", "#ff8a6a", 'opacity=".35"'))   # red rim along the frame
    return "".join(s) + grit(.3)

def glassdoor_fg():   # FOREGROUND: the back of your empty chair, bottom right
    s = [P("M860,1640 C880,1600 1100,1600 1120,1640 L1120,1980 L860,1980 Z", "#15171b", 7)]
    s.append(F("M872,1646 C890,1616 1090,1616 1110,1646 L1110,1660 C1090,1630 890,1630 872,1660 Z", "#ff8a6a", 'opacity=".35"'))
    return "".join(s) + vig(.4)

def knock():   # knock rings on the glass
    return "".join(f'<ellipse cx="800" cy="930" rx="{60+k*50}" ry="{50+k*40}" fill="none" stroke="#ffe8d0" stroke-width="{6-k}" opacity="{.6-k*.12:.2f}"/>' for k in range(4))

# ------------------------------------------------------------------ you forgot your keys
def keys_bg():
    s = ['<rect width="1080" height="1920" fill="#1a0c0a"/>', '<ellipse cx="540" cy="900" rx="560" ry="700" fill="#ff3a20" opacity=".22" filter="url(#bl60)"/>']
    return "".join(s)

def keys_fig():
    s = [A.leo("double")]
    # his arm comes up from the bottom right (clear of the LEO name tag) dangling your keys beside his face
    s.append('<g filter="url(#rimDbl)">' + P("M1140,1700 C1060,1520 990,1300 965,1100 L870,1100 C890,1300 960,1520 1010,1720 Z", "#1f3e4a", 7)
             + F("M950,1130 C990,1300 1060,1520 1140,1700 L1100,1720 C1040,1520 980,1320 940,1160 Z", "#152c36") + '</g>')
    s.append(f'<g transform="translate(905,1060) scale(1.6) translate(-820,-1180)">')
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

def fx_haze():   # shared HAZE layer (0.6x): soft fog banks between background and characters
    r = random.Random(11)
    s = []
    for k in range(9):
        y = 300 + k * 190 + r.uniform(-40, 40)
        s.append(f'<ellipse cx="{r.uniform(100, 980):.0f}" cy="{y:.0f}" rx="{r.uniform(380, 620):.0f}" ry="{r.uniform(70, 140):.0f}" fill="#b8c4cc" opacity="{r.uniform(.05, .1):.3f}" filter="url(#bl60)"/>')
    s.append('<rect x="-60" y="1300" width="1200" height="700" fill="#9aa8b4" opacity=".07" filter="url(#bl60)"/>')
    return "".join(s)

def fx_dust():   # shared FOREGROUND dust motes (1.4x), drifting in the light
    r = random.Random(23)
    s = []
    for k in range(70):
        x, y, rr = r.uniform(-40, 1120), r.uniform(-40, 1960), r.choice((2, 2, 3, 3, 4, 6, 9))
        op = r.uniform(.12, .4) * (1 if rr < 6 else .5)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr}" fill="#f4ead4" opacity="{op:.2f}"{" filter=" + chr(34) + "url(#bl8)" + chr(34) if rr > 5 else ""}/>')
    return "".join(s)

# scene -> [(layer name, svg body)]   BACKGROUND (0.3x) / MID (1.0x) / FOREGROUND (1.4x) per build.py
SCENES = {
    "fx":          lambda: [("fx_haze", fx_haze()), ("fx_dust", fx_dust())],
    "desk":        lambda: [("dk_room", desk_room()), ("dk_front", desk_front())],
    "call":        lambda: [("cl_screen", call()), ("cl_flash", call_flash())],
    "closet":      lambda: [("cs_bg", closet_bg()), ("cs_woman", closet_woman()), ("cs_stripes", closet_stripes()), ("cs_door", closet_slats_door())],
    "downstairs":  lambda: [("ds_room", downstairs_bg()), ("ds_stairs", downstairs()), ("ds_rail", downstairs_rail())],
    "callerid":    lambda: [("ci_screen", callerid()), ("ci_mark", cid_mark())],
    "lines":       lambda: [("ln_phone", lines()), ("ln_ring", lines_ring())],
    "wave":        lambda: [("wv_screen", wave()), ("wv_match", wave_match())],
    "leo_x":       lambda: [("l_fear", A.leo("fear")), ("l_talk", A.leo("talk")), ("l_frozen", A.leo("frozen"))],
    "slats":       lambda: [("sl_room", slats_bg()), ("sl_alt", slats_alt()), ("sl_slats", slats())],
    "dossier":     lambda: [("dx_desk", dossier_bg()), ("dx_file", dossier()), ("dx_marks", dossier_marks()), ("dx_fg", dossier_fg())],
    "face":        lambda: [("fc_bg", face_bg()), ("fc_face", face()), ("fc_gap", face_gap())],
    "stairs":      lambda: [("st_bg", stairs_bg()), ("st_stairs", stairs()), ("st_shadow", stairs_shadow()), ("st_rail", stairs_rail()),
                            ("sf_bg", feet_bg()), ("st_feet", step_feet()), ("sf_front", feet_front())],
    "closet_open": lambda: [("co_bg", closet_open_bg()), ("co_alt", closet_open_alt()), ("co_L", closet_door("L")), ("co_R", closet_door("R"))],
    "receiver":    lambda: [("rc_bg", receiver_bg()), ("rc_alt", receiver()), ("rc_jambs", receiver_jambs())],
    "map":         lambda: [("mp_map", map_bg()), ("mp_route", map_route())],
    "dead":        lambda: [("dd_screen", dead(False)), ("dd_lit", dead(True))],
    "sensor":      lambda: [("hs_hall", hallway()), ("hs_sensor", hall_sensor()), ("hs_red", hall_red()), ("hs_fg", hall_fg())],
    "glassdoor":   lambda: [("gd_bg", glassdoor_bg()), ("gd_door", glassdoor()), ("gd_knock", knock()), ("gd_fg", glassdoor_fg())],
    "keys":        lambda: [("ky_bg", keys_bg()), ("ky_fig", keys_fig()), ("ky_glass", keys_glass())],
}

if __name__ == "__main__":
    want = sys.argv[1:] or list(SCENES)
    names = []
    for sc in want:
        for name, body in SCENES[sc]():
            svg(name, body); names.append(name)
    print(" ".join(names))
