#!/usr/bin/env python3
"""ep07 scenes: every picture is built for exactly one narration line (see script.py).
python3 kscenes.py [scene ...] -> art/*.svg, prints the layer names (render with render_art.cjs)."""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); os.chdir(HERE)
from kart import *

ST = Cam()                       # the street, looking toward the lamp
WOMAN_AT = (.45, 4.75)           # where she stands: under the lamp (X, z)

def woman_on_street(X, z, cam=ST, look=0):
    x, y = cam.p(X, 0, z)
    s = 1.72 * cam.f / z / 1000
    return woman_full(x, y, s, look=look)

# ------------------------------------------------------------------ k01 / k10 / k09 / k21: the street
def st_ren():   # over your shoulder, bottom left: this is you
    return f'<g transform="translate(-180,780) scale(.74)">{ren_back_bust()}</g>'

def st_woman(): return woman_on_street(*WOMAN_AT)

def al_ren():   # you, walking into the shortcut (full length, from behind)
    x, y = ST.p(-.15, 0, 1.75)
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({1.68*ST.f/1.75/1000:.3f})">{ren_full("back")}</g>'

def as_woman():   # she has stepped aside, against the left wall, just past the vending machine
    return woman_on_street(-1.35, 4.2, look=12)

# ------------------------------------------------------------------ k02 / k13 / k20: her face
def wc_bg(): return bokeh(5, warm=(800, 230), cold=(120, 900)) + '<ellipse cx="540" cy="700" rx="520" ry="700" fill="#ffd690" opacity=".08" filter="url(#bl60)"/>'
def wc_woman(tilt=0): return woman_head("on", tilt) + vignette(.55)

# ------------------------------------------------------------------ k03 / k19: your face
def rs_bg():   # you're facing the lamp: warm light on your face, the dark street behind you
    return bokeh(8, warm=None, cold=(930, 700), dark="#05070e") + '<ellipse cx="540" cy="760" rx="560" ry="640" fill="#ffcf7a" opacity=".12" filter="url(#bl60)"/>'
def rs_ren(expr): return ren_bust(expr) + '<ellipse cx="560" cy="760" rx="300" ry="380" fill="#ffd690" opacity=".1" filter="url(#bl60)"/>' + vignette(.6)
def rk_coat():   # her red sleeve and the scissors, out of focus in the foreground (right edge)
    return (f'<g filter="url(#bl8)"><path d="M1080,980 C980,1020 900,1200 880,1500 C870,1700 900,1860 920,1940 L1080,1940 Z" fill="{COAT}"/>'
            f'<path d="M1080,1100 C1020,1160 990,1300 990,1500 L1080,1500 Z" fill="{COAT_S}"/></g>'
            + f'<g filter="url(#bl4)">{scissors(900, 1560, 1.5, 18, 4)}</g>')


# ------------------------------------------------------------------ k04: leaving cram school (ten minutes earlier)
def cram_bg():
    r = random.Random(4); o = ['<rect width="1080" height="1920" fill="url(#sky)"/>']
    for _ in range(30):
        o.append(f'<circle cx="{r.uniform(0,1080):.0f}" cy="{r.uniform(0,500):.0f}" r="2" fill="#dfe6ff" opacity="{r.uniform(.2,.6):.2f}"/>')
    o.append(P("M60,520 L1020,520 L1020,1500 L60,1500 Z", "#5a5248", 7))                    # the building
    o.append(F("M60,520 L1020,520 L1020,1500 L60,1500 Z", "#000", 'filter="url(#stain)" opacity=".5"'))
    o.append(P("M120,560 L960,560 L960,720 L120,720 Z", "#f2eee4", 7))                     # the sign
    o.append(T(540, 646, "さくら塾", 70, "#c4161a", "IPAGothic", "middle", 'font-weight="bold"'))
    o.append(T(540, 702, "SAKURA CRAM SCHOOL", 44, "#1a1a1a", "Anton", "middle", 'letter-spacing="6"'))
    o.append('<rect x="120" y="560" width="840" height="160" fill="#fff8e0" opacity=".25" filter="url(#bl18)"/>')
    for row, y in enumerate((780, 1000)):                                                   # classroom windows, lights still on
        for k_ in range(3):
            x = 120 + k_ * 290
            o.append(P(f"M{x},{y} L{x+250},{y} L{x+250},{y+170} L{x},{y+170} Z", "#f6d690", 6))
            o.append(f'<rect x="{x+10}" y="{y+120}" width="230" height="40" fill="#c8a868"/>')
            for d in range(3):
                o.append(f'<rect x="{x+20+d*76}" y="{y+100}" width="56" height="22" fill="#8a6a3a"/>')
            o.append(L(f"M{x+125},{y} L{x+125},{y+170}", OUT, 5))
            if row == 0 and k_ == 1:
                o.append(f'<rect x="{x+20}" y="{y+16}" width="210" height="70" fill="#3a5a48" stroke="#2a2a2a" stroke-width="4"/>')
            o.append(f'<rect x="{x-20}" y="{y-20}" width="290" height="210" fill="#ffd690" opacity=".15" filter="url(#bl18)"/>')
    o.append(P("M380,1220 L700,1220 L700,1500 L380,1500 Z", "#e8d8a8", 7))                 # glass doors (lit)
    o.append(L("M540,1220 L540,1500", OUT, 6))
    o.append(T(460, 1300, "PUSH", 26, "#5a4a2a", "Anton") + T(620, 1300, "PUSH", 26, "#5a4a2a", "Anton"))
    o.append('<ellipse cx="540" cy="1520" rx="360" ry="90" fill="#ffd690" opacity=".25" filter="url(#bl30)"/>')
    o.append(P("M0,1500 L1080,1500 L1080,1920 L0,1920 Z", "#2a2a30", 6))                      # pavement
    for x in range(-40, 1080, 140):
        o.append(L(f"M{x},1500 L{x-80},1920", "#202026", 4))
    for bx in (150, 870):                                                                   # parked bicycles
        for wx in (-70, 70):
            o.append(f'<circle cx="{bx+wx}" cy="1560" r="54" fill="none" stroke="{OUT}" stroke-width="9"/><circle cx="{bx+wx}" cy="1560" r="54" fill="none" stroke="#6a7080" stroke-width="4"/>')
        o.append(L(f"M{bx-70},1560 L{bx-10},1470 L{bx+50},1470 L{bx+70},1560 M{bx-10},1470 L{bx+10},1560 L{bx+50},1470 M{bx+50},1470 L{bx+60},1440", "#8a2a2a", 8))
    o.append(vignette(.7))
    return "".join(o)

def cram_ren():
    return f'<g transform="translate(540,1830) scale(1.02)">{ren_full("front", "calm")}</g>'

def cram_stamp():
    return ('<g transform="rotate(-4 540 540)"><rect x="210" y="470" width="660" height="120" fill="#c41c12" stroke="#000" stroke-width="7"/>'
            + T(540, 556, "10 MINUTES EARLIER", 72, "#fff", "Anton", "middle", 'letter-spacing="4"') + '</g>')

# ------------------------------------------------------------------ k05 / k24: your phone
def chat_screen(bubble=False):
    o = ['<rect x="-262" y="-596" width="524" height="1192" fill="#101318"/>',
         '<rect x="-262" y="-596" width="524" height="180" fill="#1c2028"/>',
         T(-200, -470, "&#8249;", 70, "#5aa0ff", "Inter", "start"),
         '<circle cx="-110" cy="-494" r="40" fill="#e88a6a"/>', T(-110, -478, "M", 40, "#fff", "Inter", "middle", 'font-weight="bold"'),
         T(-50, -484, "Mom", 46, "#fff", "Inter", "start", 'font-weight="bold"'), T(-50, -446, "online", 26, "#8a93a0", "Inter", "start"),
         T(0, -370, "11:20 PM", 24, "#8a93a0", "Inter")]
    o.append('<rect x="-230" y="-330" width="380" height="96" rx="30" fill="#2a2f3a"/>' + T(-205, -270, "Class done?", 34, "#e8ecf2", "Inter", "start"))
    if bubble:
        o.append('<rect x="-230" y="-200" width="470" height="220" rx="34" fill="#2a2f3a"/>'
                 + T(-202, -130, "Take the main road.", 36, "#fff", "Inter", "start", 'font-weight="bold"')
                 + T(-202, -70, "NOT the shortcut.", 42, "#ff5a4a", "Inter", "start", 'font-weight="900"')
                 + T(-202, -20, "Please.", 32, "#e8ecf2", "Inter", "start"))
    o.append('<rect x="-262" y="460" width="524" height="136" fill="#1c2028"/><rect x="-230" y="490" width="380" height="70" rx="35" fill="#2a2f3a"/>')
    return "".join(o)

def phone_bg(): return bokeh(12, warm=(820, 260), cold=(150, 700))
def ph_phone(): return phone_hand(560, 1080, 1.0, -4, chat_screen(False))
def ph_msg():   # the same phone, Mom's message has arrived (fades in on "It's Mom")
    return phone_hand(560, 1080, 1.0, -4, chat_screen(True))

def call_screen():
    return ('<rect x="-262" y="-596" width="524" height="1192" fill="#0e1a14"/>'
            '<rect x="-262" y="-596" width="524" height="1192" fill="#2a6a4a" opacity=".25"/>'
            + T(0, -420, "incoming call", 34, "#b8c8c0", "Inter")
            + '<circle cx="0" cy="-230" r="110" fill="#e88a6a"/>' + T(0, -192, "M", 110, "#fff", "Inter", "middle", 'font-weight="bold"')
            + T(0, -40, "Mom", 84, "#fff", "Inter", "middle", 'font-weight="bold"')
            + T(0, 10, "mobile", 30, "#b8c8c0", "Inter")
            + '<circle cx="-140" cy="380" r="70" fill="#e0392b"/><circle cx="140" cy="380" r="70" fill="#2fbf5a"/>'
            + L("M-170,380 L-110,380", "#fff", 12) + L("M118,360 C130,400 150,410 166,404", "#fff", 12))

def gk_dark(): return '<rect width="1080" height="1920" fill="#120c08"/>' + '<ellipse cx="540" cy="300" rx="600" ry="500" fill="#ffcf8a" opacity=".12" filter="url(#bl60)"/>'
def pc_phone():
    buzz = "".join(L(f"M{x},{y} l{dx},{dy}", "#ffd21c", 10) for x, y, dx, dy in ((200, 420, -60, -40), (190, 560, -70, 0), (890, 420, 60, -40), (900, 560, 70, 0)))
    return phone_hand(540, 1090, .95, 0, call_screen()) + f'<g transform="translate(0,110)">{buzz}</g>'

# ------------------------------------------------------------------ k06: the warning flyer
def notice():
    r = random.Random(6); o = ['<rect width="1080" height="1920" fill="#1e2228"/>']
    for x in range(0, 1080, 36):   # mesh board
        o.append(L(f"M{x},0 L{x},1920", "#2a3038", 3))
    for y in range(0, 1920, 36):
        o.append(L(f"M0,{y} L1080,{y}", "#2a3038", 3))
    o.append('<ellipse cx="560" cy="900" rx="620" ry="760" fill="#ffd690" opacity=".14" filter="url(#bl60)"/>')
    o.append('<g transform="translate(0,150) rotate(-2 540 980)">')
    o.append(P("M130,330 L950,330 L950,1650 L130,1650 Z", "#f1ecdf", 6))
    o.append(F("M130,330 L950,330 L950,1650 L130,1650 Z", "#000", 'filter="url(#paper)" opacity=".35"'))
    o.append(P("M130,330 L950,330 L950,500 L130,500 Z", "#c41c12", 6))
    o.append(T(540, 446, "&#9888; WARNING &#9888;", 96, "#fff", "Anton", "middle", 'letter-spacing="6"'))
    o.append(T(540, 580, "不審者に注意", 54, "#c41c12", "IPAGothic", "middle", 'font-weight="bold"'))
    o.append(T(540, 660, "SUSPICIOUS PERSON", 70, "#1a1a1a", "Anton", "middle", 'letter-spacing="3"'))
    o.append(P("M170,710 L470,710 L470,1210 L170,1210 Z", "#fff", 5))                      # the witness sketch
    o.append(f'<g transform="translate(320,1190) scale(.46)">{woman_full(0, 0, 1.0, sc=False)}</g>')
    o.append(T(320, 1250, "witness sketch", 28, "#5a5a5a", "Special Elite"))
    lines = ["A tall woman in a", "long RED COAT and a", "WHITE MASK has been", "stopping students", "walking home alone", "at night."]
    for i, ln in enumerate(lines):
        o.append(T(500, 770 + i * 64, ln, 38, "#1a1a1a", "Special Elite", "start"))
    o.append(P("M170,1310 L910,1310 L910,1460 L170,1460 Z", "#ffe680", 5))
    o.append(T(540, 1372, "WALK HOME IN GROUPS.", 62, "#1a1a1a", "Anton", "middle", 'letter-spacing="2"'))
    o.append(T(540, 1436, "Avoid dark side streets.", 40, "#1a1a1a", "Special Elite"))
    o.append(T(540, 1560, "&#8212; Board of Education", 34, "#3a3a3a", "Special Elite"))
    for x, y in ((150, 340), (930, 340), (150, 1640), (930, 1640)):   # tape
        o.append(f'<rect x="{x-50}" y="{y-20}" width="100" height="40" fill="#e8e0b8" opacity=".75" transform="rotate(35 {x} {y})"/>')
    o.append('</g>')
    o.append(vignette(.7))
    return "".join(o)

# ------------------------------------------------------------------ the notebook (the rumor, k07 + k14-k18): pencil sketches
PEN = "#3a3b46"; RED = "#c4161a"
def page(seed=1):
    o = ['<rect width="1080" height="1920" fill="#3a2a1c"/>', '<rect width="1080" height="1920" fill="#000" filter="url(#stain)" opacity=".4"/>',
         '<g transform="rotate(-1.5 540 960)">', '<rect x="60" y="150" width="960" height="1640" fill="#efe9da"/>',
         '<rect x="60" y="150" width="960" height="1640" fill="#000" filter="url(#paper)" opacity=".3"/>']
    for y in range(290, 1780, 62):
        o.append(L(f"M60,{y} L1020,{y}", "#9fb4cc", 2.5))
    o.append(L("M190,150 L190,1790", "#e0868a", 3))
    for y in range(200, 1780, 96):   # spiral holes
        o.append(f'<circle cx="100" cy="{y}" r="16" fill="#3a2a1c"/>')
    return "".join(o)
def page_end(): return '</g>' + vignette(.55)
def hand(x, y, txt, size=64, col=PEN, anchor="start", rot=0):
    return f'<g transform="rotate({rot} {x} {y})">' + T(x, y, txt, size, col, "Caveat", anchor, 'font-weight="bold"') + '</g>'
def sketchy(body): return f'<g filter="url(#pencil)">{body}</g>'

def woman_sketch(x, y, s, mask=True, scissors_up=False):
    """The woman as a classmate would draw her: pencil outline, red-pencil coat, hatching."""
    o = []
    sw = 5 / s
    o.append(P("M-70,-1000 C-30,-1012 30,-1012 70,-1000 C96,-960 104,-860 100,-760 L96,-600 C40,-586 -40,-586 -96,-600 L-100,-760 C-104,-860 -96,-960 -70,-1000 Z", "url(#hatchK)", sw, f'stroke="{PEN}"'))
    coat = ("M0,-826 C-50,-826 -96,-818 -112,-796 C-124,-700 -112,-620 -92,-560 C-112,-420 -140,-300 -156,-176 "
            "L156,-176 C140,-300 112,-420 92,-560 C112,-620 124,-700 112,-796 C96,-818 50,-826 0,-826 Z")
    o.append(f'<path d="{coat}" fill="url(#hatchR)" stroke="{PEN}" stroke-width="{sw}"/>')
    for sx in (-1, 1):
        o.append(L(f"M{sx*20},-176 L{sx*24},-10", PEN, sw))
        if not (scissors_up and sx < 0):
            o.append(L(f"M{sx*108},-796 C{sx*136},-700 {sx*138},-560 {sx*128},-460", PEN, sw))
    if scissors_up:   # arm raised high, scissors open
        o.append(L("M-108,-796 C-170,-880 -200,-980 -190,-1080", PEN, sw))
        o.append(f'<g transform="translate(-190,-1090) rotate(200) scale(.9)">' + sketch_scissors(sw) + '</g>')
    else:
        o.append(f'<g transform="translate(-122,-440) rotate(4) scale(.8)">' + sketch_scissors(sw) + '</g>')
    o.append(f'<path d="M0,-966 C34,-966 48,-940 48,-900 C48,-866 30,-842 0,-840 C-30,-842 -48,-866 -48,-900 C-48,-940 -34,-966 0,-966 Z" fill="#efe9da" stroke="{PEN}" stroke-width="{sw}"/>')
    for sx in (-1, 1):
        o.append(f'<circle cx="{sx*20}" cy="-912" r="5" fill="{PEN}"/>')
    if mask:
        o.append(f'<path d="M-44,-900 C-20,-904 20,-904 44,-900 C46,-874 30,-846 0,-842 C-30,-846 -46,-874 -44,-900 Z" fill="#fff" stroke="{PEN}" stroke-width="{sw}"/>')
    o.append(f'<path d="M-50,-904 C-56,-960 -30,-990 0,-992 C30,-990 56,-960 50,-904 L-50,-904 Z" fill="url(#hatchK)" stroke="{PEN}" stroke-width="{sw}"/>')
    return f'<g transform="translate({x},{y}) scale({s})">{"".join(o)}</g>'

def sketch_scissors(sw):
    return (L("M-6,0 L-14,200 M6,0 L14,200", PEN, sw * 1.2) + f'<ellipse cx="-26" cy="-50" rx="20" ry="28" fill="none" stroke="{PEN}" stroke-width="{sw}"/>'
            + f'<ellipse cx="26" cy="-50" rx="20" ry="28" fill="none" stroke="{PEN}" stroke-width="{sw}"/>')

def sketch_head(x, y, s, mask=True, bubble=None):
    """A big pencil head (k14 / k16 / k17): mask on, or pulled down with the stitched slit grin."""
    o = [f'<g transform="translate({x},{y}) scale({s}) translate(-540,-800)">']
    o.append(f'<path d="M540,400 C380,404 290,520 280,700 C270,900 250,1200 230,1400 L850,1400 C830,1200 810,900 800,700 C790,520 700,404 540,400 Z" fill="url(#hatchK)" stroke="{PEN}" stroke-width="7"/>')
    face = "M540,520 C650,520 726,590 730,720 C734,840 712,960 670,1040 C630,1104 588,1130 540,1132 C492,1130 450,1104 410,1040 C368,960 346,840 350,720 C354,590 430,520 540,520 Z"
    o.append(f'<path d="{face}" fill="#efe9da" stroke="{PEN}" stroke-width="7"/>')
    for sx in (-1, 1):
        ex = 540 + sx * 92
        o.append(L(f"M{ex-50},760 C{ex-30},730 {ex+30},730 {ex+50},760 C{ex+30},786 {ex-30},786 {ex-50},760", PEN, 6))
        o.append(f'<circle cx="{ex}" cy="760" r="13" fill="{PEN}"/>')
    if mask:
        o.append(f'<path d="M370,820 C450,806 630,806 710,820 C722,920 690,1040 540,1090 C390,1040 358,920 370,820 Z" fill="#fff" stroke="{PEN}" stroke-width="7"/>')
        o.append(L("M400,880 C480,890 600,890 680,880 M396,950 C480,960 600,960 684,950", PEN, 3))
    else:
        o.append(L("M344,860 C420,960 480,990 540,992 C600,990 660,960 736,860", RED, 9))
        o.append(L("M430,940 C480,972 600,972 650,940", PEN, 7))
        for j in range(6):
            x = 380 + j * 64 if j < 3 else 520 + j * 50
            for sx in (-1, 1):
                t = j / 6
                xx = 540 + sx * (90 + 100 * t); yy = 970 - 90 * t * t
                o.append(L(f"M{xx-12},{yy-14} L{xx+12},{yy+14} M{xx+12},{yy-14} L{xx-12},{yy+14}", PEN, 4))
        o.append(f'<path d="M400,1080 C460,1130 620,1130 680,1080 C690,1130 660,1170 540,1180 C420,1170 390,1130 400,1080 Z" fill="#fff" stroke="{PEN}" stroke-width="6"/>')
    o.append(f'<path d="M352,740 C340,600 420,494 540,490 C660,494 740,600 728,740 L352,740 Z" fill="url(#hatchK)" stroke="{PEN}" stroke-width="7"/>')
    o.append('</g>')
    return "".join(o)

def nb_page():   # k07: KUCHISAKE-ONNA, the Slit-Mouthed Woman
    o = [page(), hand(240, 520, "KUCHISAKE-ONNA", 110, PEN, "start", -2), hand(250, 610, "(the Slit-Mouthed Woman)", 62, RED, "start", -2)]
    o.append(sketchy(woman_sketch(580, 1760, 1.04)))
    o.append(sketchy(L("M420,760 L500,790 M800,880 L650,880 M300,1290 L420,1250 M820,1400 L700,1360 M340,1650 L440,1560", PEN, 5)))
    o.append(hand(210, 750, "long black hair", 50) + hand(810, 880, "MASK", 60, PEN, "start") + hand(200, 1320, "red coat", 52, RED)
             + hand(830, 1420, "tall!!", 52, PEN, "start") + hand(210, 1700, "SCISSORS", 60, RED))
    o.append(page_end())
    return "".join(o)

def rt_page():   # k14: how this goes
    o = [page(2), hand(230, 540, "IF SHE STOPS YOU...", 92, PEN, "start", -1.5)]
    o.append(sketchy(sketch_head(560, 1030, .66)))
    o.append(sketchy(f'<g transform="translate(40,-500)"><path d="M640,1380 C640,1290 980,1290 980,1380 C980,1470 640,1470 640,1380 Z" fill="#efe9da" stroke="{PEN}" stroke-width="6"/>' + L("M700,1450 L640,1530 L760,1460", PEN, 6) + '</g>'))
    o.append(hand(850, 902, "Am I pretty?", 68, PEN, "middle"))
    o.append(hand(240, 1660, "everyone knows the rules", 60, RED, "start", -2))
    o.append(page_end()); return "".join(o)

def rn_page():   # k15: say NO -> the scissors come out
    o = [page(3), hand(220, 560, "Say", 90) + hand(380, 560, "NO", 120, PEN)]
    o.append(sketchy(woman_sketch(660, 1700, .9, scissors_up=True)))
    o.append(sketchy(L("M250,1520 L250,1380 M250,1420 L200,1480 M250,1420 L300,1480 M250,1520 L210,1600 M250,1520 L290,1600", PEN, 6)
                     + f'<circle cx="250" cy="1340" r="40" fill="none" stroke="{PEN}" stroke-width="6"/>'))
    o.append(hand(220, 1720, "= the scissors", 72, RED))
    o.append(page_end()); return "".join(o)
def rn_x():
    return '<g transform="rotate(-1.5 540 960)">' + sketchy(f'<ellipse cx="450" cy="522" rx="120" ry="80" fill="none" stroke="{RED}" stroke-width="9"/>') + '</g>'

def ry_page(mask=True):   # k16: say YES -> she pulls the mask down: slit ear to ear
    o = [page(4), hand(220, 560, "Say", 90) + hand(380, 560, "YES", 120, PEN)]
    o.append(sketchy(sketch_head(540, 1150, .8, mask=mask)))
    if not mask:
        o.append(hand(540, 1700, "slit from EAR to EAR", 76, RED, "middle", -2))
        o.append(sketchy(f'<ellipse cx="470" cy="522" rx="140" ry="80" fill="none" stroke="{RED}" stroke-width="9"/>'))
    o.append(page_end()); return "".join(o)

def ra_page():   # k17: "How about now?"
    o = [page(5)]
    o.append(sketchy(sketch_head(520, 1260, .95, mask=False)))
    o.append(sketchy(f'<path d="M420,640 C420,470 1000,470 1000,640 C1000,810 420,810 420,640 Z" fill="#fff" stroke="{PEN}" stroke-width="7"/>' + L("M560,800 L520,900 L660,810", PEN, 7)))
    o.append(hand(710, 640, "HOW ABOUT", 90, PEN, "middle") + hand(710, 730, "NOW?", 100, RED, "middle"))
    o.append(page_end()); return "".join(o)

def rv_page():   # k18: the only way out
    o = [page(6), hand(220, 520, "THE ONLY WAY OUT:", 96, PEN, "start", -1.5)]
    o.append(hand(260, 700, "1. say yes", 90) + hand(260, 880, "2. say no", 90) + hand(260, 1060, "3. tell her she looks", 82))
    o.append(hand(300, 1215, "\u201cAVERAGE\u201d", 140, RED))
    o.append(sketchy(L("M300,1250 L840,1240 M310,1276 L820,1268", RED, 7)))
    o.append(page_end()); return "".join(o)
def rv_x(y):
    return '<g transform="rotate(-1.5 540 960)">' + sketchy(L(f"M220,{y-90} L720,{y+20} M240,{y+20} L700,{y-100}", RED, 14)) + '</g>'
def rv_ok():
    return '<g transform="rotate(-1.5 540 960)">' + sketchy(L("M870,1000 L920,1070 L1000,940", "#1a8a3a", 16) + f'<ellipse cx="560" cy="1170" rx="350" ry="120" fill="none" stroke="{RED}" stroke-width="8"/>') + '</g>'

# ------------------------------------------------------------------ k08: the fork
def fork_bg():
    r = random.Random(8)
    o = ['<rect width="1080" height="1920" fill="url(#sky)"/>']
    for _ in range(30):
        o.append(f'<circle cx="{r.uniform(0,1080):.0f}" cy="{r.uniform(0,700):.0f}" r="2" fill="#dfe6ff" opacity="{r.uniform(.2,.6):.2f}"/>')
    HZ = 860
    # LEFT: the wide main road, lots of lights, shops
    o.append(Q([(-400, 1920), (640, 1920), (300, HZ), (150, HZ)], "#2e3038"))
    o.append(L("M120,1920 L228,860", "#e8d890", 7, 'stroke-dasharray="40 40"'))
    for k_ in range(6):
        t = k_ / 6; z = 1 + k_ * 1.3
        x = 300 - 260 / z - 120; y = HZ - 520 / z
        o.append(L(f"M{x:.0f},{HZ+40/z:.0f} L{x:.0f},{y:.0f} L{x+60/z:.0f},{y:.0f}", "#6a6860", max(3, 12 / z)))
        o.append(f'<circle cx="{x+60/z:.0f}" cy="{y+8/z:.0f}" r="{max(18, 90/z):.0f}" fill="url(#sod)"/>')
    o.append(Q([(0, 640), (170, 760), (170, 880), (0, 980)], "#3a3226", 4))
    o.append(Q([(10, 700), (150, 790), (150, 870), (10, 930)], "#f6e6b0", 3))                     # a lit shop front
    o.append(T(70, 780, "24H", 34, "#c41c12", "Anton", "middle", 'transform="rotate(14 70 780)"'))
    o.append('<ellipse cx="200" cy="1100" rx="420" ry="260" fill="#ffd690" opacity=".18" filter="url(#bl60)"/>')
    # MIDDLE: the corner block wall between the two
    o.append(Q([(560, 1920), (640, 1920), (640, 760), (600, 770)], "#4a4d54", 4))
    o.append(Q([(300, 860), (600, 1920), (600, 760), (420, 820)], "#3e4148", 4))
    for j in range(1, 10):
        o.append(L(f"M{300+300*j/10:.0f},{860+1060*j/10:.0f} L{300+300*j/10:.0f},{820-50*j/10:.0f}", "#2c2f34", 2))
    # RIGHT: the narrow dark shortcut between block walls
    o.append(Q([(640, 1920), (1080, 1920), (840, HZ), (800, HZ)], "#16171c"))
    o.append(Q([(640, 760), (640, 1920), (800, HZ), (800, 830)], "#2c2f36", 3))
    o.append(Q([(1080, 600), (1080, 1920), (840, HZ), (840, 820)], "#30333a", 3))
    for j in range(1, 12):
        y0 = 760 + (1920 - 760) * j / 12
        o.append(L(f"M640,{y0:.0f} L800,{830+(HZ-830)*j/12:.0f}", "#1e2026", 2))
        o.append(L(f"M1080,{600+(1920-600)*j/12:.0f} L840,{820+(HZ-820)*j/12:.0f}", "#1e2026", 2))
    o.append(f'<circle cx="822" cy="800" r="16" fill="#ffcf7a" opacity=".55"/><circle cx="822" cy="800" r="50" fill="url(#sod)" opacity=".5"/>')
    o.append('<rect x="640" y="600" width="440" height="1320" fill="#000" opacity=".35"/>')
    # you, from behind, standing at the fork
    o.append(f'<g transform="translate(560,1880) scale(1.0)">{ren_full("back")}</g>')
    o.append(vignette(.6))
    return "".join(o)

def tag(x, y, a, b, col):
    return (f'<g><rect x="{x-190}" y="{y-80}" width="380" height="160" rx="24" fill="#0e0c0a" stroke="{col}" stroke-width="7" opacity=".92"/>'
            + T(x, y - 14, a, 50, col, "Anton", "middle", 'letter-spacing="3"') + T(x, y + 58, b, 64, "#fff", "Anton") + '</g>')
def fk_tag1(): return tag(250, 560, "MAIN ROAD", "20 MIN", "#ffd21c") + L("M250,640 L230,760", "#ffd21c", 8)
def fk_tag2(): return tag(850, 560, "SHORTCUT", "5 MIN", "#ff4a3a") + L("M850,640 L822,760", "#ff4a3a", 8)

# ------------------------------------------------------------------ k11: the woman, full length, under the lamp
def wf_bg():
    c = Cam(f=600, hz=700)
    o = [street(c, zmin=1.0, seed=11)]
    o.append(woman_full(540, 1800, 1.32))
    return "".join(o)
def wf_glow():
    return ('<polygon points="380,0 700,0 1020,1900 60,1900" fill="url(#cone)" filter="url(#bl30)" opacity=".75"/>'
            '<ellipse cx="540" cy="1810" rx="420" ry="90" fill="url(#sod)"/>' + vignette(.75))

# ------------------------------------------------------------------ k12: her right hand, the scissors
SC_S = 3.6
def sc_hand():   # the same woman drawing, zoomed onto her right hand (viewer's left) and the scissors
    o = [bokeh(14, warm=(820, 200), cold=None, dark="#06070c")]
    o.append(f'<g transform="translate({540+118*SC_S:.0f},{760+430*SC_S:.0f})">{woman_full(0, 0, SC_S)}</g>')
    o.append('<ellipse cx="420" cy="700" rx="420" ry="520" fill="#ffd690" opacity=".12" filter="url(#bl60)"/>')
    o.append(vignette(.6))
    return "".join(o)
def sc_glint():
    x, y = 540 + (-118 + 118) * SC_S, 760 + (-420 + 430) * SC_S
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate(4) scale({SC_S})"><path d="M4,40 L5,190" stroke="#fff" stroke-width="2" opacity=".9" filter="url(#bl4)"/></g>'
            f'<g transform="translate({x+20:.0f},{y+560:.0f})"><circle r="40" fill="#fff6d8" opacity=".7" filter="url(#bl8)"/>'
            '<path d="M0,-80 L0,80 M-80,0 L80,0" stroke="#fff" stroke-width="4" opacity=".9"/></g>')

# ------------------------------------------------------------------ k22: walking past her (looking back toward the lamp)
def wp_bg():
    c = ST
    return mirror(street(c) + lamp_glow(c) + woman_on_street(-1.35, 4.2, look=-14)) + vignette(.75)
def wp_ren(): return f'<g transform="translate(110,560) scale(.8)">{ren_bust("fear")}</g>'

# ------------------------------------------------------------------ k23 / k25 / k26: home, the entryway (genkan)
def genkan():
    r = random.Random(23); o = ['<rect width="1080" height="1920" fill="#3a2c20"/>']
    o.append(F("M0,0 L1080,0 L1080,1920 L0,1920 Z", "#000", 'filter="url(#stain)" opacity=".5"'))
    # the frosted-glass sliding door behind you (two panels, wooden lattice)
    o.append(P("M150,240 L930,240 L930,1500 L150,1500 Z", "#5a3e24", 9))
    for x0 in (180, 545):
        o.append(P(f"M{x0},270 L{x0+355},270 L{x0+355},1470 L{x0},1470 Z", "#8a98a8", 6))
        o.append(f'<rect x="{x0}" y="270" width="355" height="1200" fill="#c8d8e8" opacity=".35" filter="url(#frost)"/>')
        for y in range(420, 1470, 150):
            o.append(L(f"M{x0},{y} L{x0+355},{y}", "#5a3e24", 10))
        o.append(L(f"M{x0+177},270 L{x0+177},1470", "#5a3e24", 8))
    o.append('<ellipse cx="760" cy="520" rx="160" ry="140" fill="#ffcf7a" opacity=".25" filter="url(#bl30)"/>')   # the street lamp, blurred through the glass
    o.append(P("M520,860 L560,860 L560,940 L520,940 Z", "#c8a050", 4))                       # the twist lock (locked)
    o.append(L("M540,880 L540,920", OUT, 6))
    # step, floor, shoes
    o.append(P("M0,1500 L1080,1500 L1080,1920 L0,1920 Z", "#6a6a66", 6))
    for x in range(0, 1080, 120):
        o.append(L(f"M{x},1500 L{x-40},1920", "#4a4a46", 3))
    o.append(L("M0,1700 L1080,1700", "#4a4a46", 3))
    for x, c_ in ((140, "#ececec"), (260, "#3a2418"), (820, "#c42a2a")):
        o.append(P(f"M{x},1600 C{x},1570 {x+90},1570 {x+100},1600 L{x+100},1640 L{x},1640 Z", c_, 5))
    o.append(P("M0,1000 L140,1000 L140,1500 L0,1500 Z", "#4a3420", 6))                       # shoe cabinet
    o.append('<ellipse cx="540" cy="120" rx="520" ry="380" fill="#ffcf8a" opacity=".22" filter="url(#bl60)"/>')   # ceiling light
    o.append(vignette(.6))
    return "".join(o)

def gk_ren(): return f'<g transform="translate(60,180) scale(.9)">{ren_bust("relief")}</g>'
def phone_ear():   # your right hand holding the phone to your ear (viewer's left)
    return (P("M120,1940 C130,1700 200,1420 300,1200 L400,1240 C330,1440 290,1700 300,1940 Z", GK, 7)
            + P("M300,1220 C270,1140 280,1020 330,960 L420,980 C430,1060 420,1160 400,1240 Z", SK, 6)
            + P("M300,700 L360,690 L410,1040 L350,1050 Z", "#16161a", 6)
            + P("M330,1000 C350,980 380,980 400,1000 L404,1040 C380,1060 350,1060 330,1040 Z", SK, 5))
def rp_ren(expr): return f'<g transform="translate(60,180) scale(.9)">{ren_bust(expr)}{phone_ear()}</g>'

# ------------------------------------------------------------------ k27: the frosted glass door, someone outside
def door():
    o = [genkan()]
    o.append('<rect width="1080" height="1920" fill="#000" opacity=".35"/>')
    return "".join(o)
def dg_sil():   # her silhouette through the frosted glass: long hair, red coat, white mask blur
    return ('<g filter="url(#frost)" opacity=".9">'
            '<ellipse cx="560" cy="560" rx="120" ry="150" fill="#0c0a10"/>'
            '<rect x="430" y="560" width="260" height="380" rx="80" fill="#0c0a10"/>'
            '<ellipse cx="560" cy="600" rx="62" ry="80" fill="#d8d0c8"/>'
            '<ellipse cx="560" cy="650" rx="50" ry="34" fill="#f4f6f4"/>'
            '<path d="M380,780 C400,720 480,700 560,700 C640,700 720,720 740,780 L780,1470 L340,1470 Z" fill="#8a1a1e"/>'
            '</g>'
            '<rect x="180" y="270" width="720" height="1200" fill="#c8d8e8" opacity=".12"/>')

# ------------------------------------------------------------------ k28: the peephole
def peep(mask=True):
    o = ['<rect width="1080" height="1920" fill="#030304"/>']
    o.append('<clipPath id="pp"><circle cx="540" cy="900" r="470"/></clipPath><g clip-path="url(#pp)">')
    o.append('<rect width="1080" height="1920" fill="#1a1410"/>')
    o.append('<circle cx="540" cy="420" r="300" fill="#ffcf7a" opacity=".35" filter="url(#bl60)"/>')
    o.append(f'<g transform="translate(540,900) scale(1.22,1.18) translate(-540,-860)">{woman_head("on" if mask else "down")}</g>')
    if not mask:
        o.append(scissors(800, 1240, 2.4, 190, 12, 3))
    o.append('<radialGradient id="fe" cx=".5" cy=".5" r=".5"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".9"/></radialGradient>'
             '<circle cx="540" cy="900" r="470" fill="url(#fe)"/>')
    o.append('</g>')
    o.append('<circle cx="540" cy="900" r="478" fill="none" stroke="#8a6a2c" stroke-width="18"/><circle cx="540" cy="900" r="492" fill="none" stroke="#2a1e10" stroke-width="10"/>')
    return "".join(o)

SCENES = {
 "street":      lambda: [("st_bg", street()), ("st_glow", lamp_glow()), ("st_woman", st_woman()), ("st_ren", st_ren()),
                         ("st_dark", vignette(.8)), ("al_ren", al_ren()), ("as_woman", as_woman())],
 "woman_close": lambda: [("wc_bg", wc_bg()), ("wc_woman", wc_woman()), ("wt_woman", wc_woman(-17))],
 "ren_face":    lambda: [("rs_bg", rs_bg()), ("rs_ren", rs_ren("fear")), ("rk_ren", rs_ren("speak")), ("rk_coat", rk_coat())],
}
SCENES.update({
 "cram":      lambda: [("cr_bg", cram_bg()), ("cr_ren", cram_ren())],
 "phone":     lambda: [("ph_bg", phone_bg()), ("ph_phone", ph_phone()), ("ph_msg", ph_msg()), ("pc_bg", gk_dark()), ("pc_phone", pc_phone())],
 "notice":    lambda: [("nt_board", notice())],
 "notebook":  lambda: [("nb_page", nb_page()), ("rt_page", rt_page()), ("rn_page", rn_page()), ("rn_x", rn_x()),
                       ("ry_page", ry_page(True)), ("ry_mouth", ry_page(False)), ("ra_page", ra_page()),
                       ("rv_page", rv_page()), ("rv_x1", rv_x(700)), ("rv_x2", rv_x(880)), ("rv_ok", rv_ok())],
 "fork":      lambda: [("fk_bg", fork_bg()), ("fk_tag1", fk_tag1()), ("fk_tag2", fk_tag2())],
 "woman_full": lambda: [("wf_bg", wf_bg()), ("wf_glow", wf_glow())],
 "scissors":  lambda: [("sc_hand", sc_hand()), ("sc_glint", sc_glint())],
 "walk_past": lambda: [("wp_bg", wp_bg()), ("wp_ren", wp_ren())],
 "genkan":    lambda: [("gk_bg", genkan()), ("gk_ren", gk_ren()), ("rp_ren", rp_ren("worry")), ("rl_ren", rp_ren("lie"))],
 "door":      lambda: [("dg_door", door()), ("dg_sil", dg_sil())],
 "peephole":  lambda: [("pp_bg", peep(True)), ("pp_mouth", peep(False))],
})

if __name__ == "__main__":
    want = sys.argv[1:] or list(SCENES)
    names = []
    for sc in want:
        for name, body in SCENES[sc]():
            svg(name, body); names.append(name)
    print(" ".join(names))
