#!/usr/bin/env python3
"""ep06 story scenes, part 2 (everything after "You're Marcus"). Same ink-outline cartoon + warm vintage look.
python3 story_art2.py [scene ...]  -> art/*.svg (render with render_art.cjs)"""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); os.chdir(HERE)
import story_art as A
from story_art import P, F, L, T, OUT, snow, tendrils, svg, SKIN, SKIN_S, SKIN_H, SM_HEAD, pts

NV, NV2 = "#24324c", "#18233a"

def static_screen(r, x, y, w, h, cid, n=None, extra=""):
    n = n or int(w * h / 38)
    s = [f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(w,h)*.08:.0f}"/></clipPath>',
         f'<g clip-path="url(#{cid})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#6a6a6c"/>', snow(r, x, y, x + w, y + h, n, 30, 250)]
    for _ in range(max(3, int(h // 60))):
        yy = r.uniform(y, y + h)
        s.append(f'<rect x="{x}" y="{yy:.0f}" width="{w}" height="{r.choice((3,5,9))}" fill="#fff" opacity="{r.uniform(.2,.55):.2f}"/>')
    s.append(extra + '</g>')
    return "".join(s)

def crt(x, y, w, h, label=None, inner="", bezel="#2c2b28", glow=False):
    s = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w*.06:.0f}" fill="{bezel}" stroke="{OUT}" stroke-width="7"/>',
         f'<rect x="{x+w*.07:.0f}" y="{y+h*.07:.0f}" width="{w*.86:.0f}" height="{h*.74:.0f}" rx="{w*.08:.0f}" fill="#0c100e" stroke="{OUT}" stroke-width="5"/>',
         inner]
    s.append(f'<path d="M{x+w*.12:.0f},{y+h*.12:.0f} Q{x+w*.3:.0f},{y+h*.09:.0f} {x+w*.45:.0f},{y+h*.11:.0f}" stroke="#fff" stroke-opacity=".25" stroke-width="{w*.02:.0f}" fill="none" stroke-linecap="round"/>')
    if label:
        s.append(T(x + w * .1, y + h * .93, label, int(min(h * .085, 52)), "#c8c0a8", "Anton", "start"))
        s.append(f'<circle cx="{x+w*.88:.0f}" cy="{y+h*.9:.0f}" r="{h*.025:.0f}" fill="#ff3020"/>')
    return "".join(s)

def screen_box(x, y, w, h): return x + w * .07, y + h * .07, w * .86, h * .74

def feed(x, y, w, h, seed=0):   # a tiny green-grey corridor CCTV picture
    cx, cy = x + w / 2, y + h * .46
    s = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#crt)"/>']
    for sx in (-1, 1):
        s.append(L(f"M{cx+sx*w*.5:.0f},{y:.0f} L{cx+sx*w*.08:.0f},{cy:.0f}", "#2e4a40", 3) + L(f"M{cx+sx*w*.5:.0f},{y+h:.0f} L{cx+sx*w*.08:.0f},{cy+h*.1:.0f}", "#2e4a40", 3))
    s.append(f'<rect x="{cx-w*.08:.0f}" y="{cy:.0f}" width="{w*.16:.0f}" height="{h*.1:.0f}" fill="#1e3a30"/>')
    return "".join(s)

def sm_figure(tx, ty, sc, key, op=1.0):
    """The Static Man (reveal art) scaled into another picture; key keeps clip ids unique."""
    head = A.reveal_head(0).replace('id="hc0"', f'id="hc{key}"').replace("url(#hc0)", f"url(#hc{key})")
    return f'<g transform="translate({tx},{ty}) scale({sc}) translate(-540,-1000)" opacity="{op}">{A.reveal_body()}{head}</g>'

def room_wall(col="url(#wallg)"):
    s = [f'<rect width="1080" height="1920" fill="{col}"/>']
    for y in range(0, 1920, 150):
        off = 0 if (y // 150) % 2 else 90
        for x in range(-off, 1080, 180):
            s.append(f'<rect x="{x}" y="{y}" width="180" height="150" fill="none" stroke="#161c1f" stroke-width="4"/>')
    s.append('<rect width="1080" height="1920" filter="url(#stain)" opacity=".4"/>')
    return "".join(s)

# ------------------------------------------------------------------ s02 desk: the control room, Marcus from behind
def desk():
    r = random.Random(2); s = [room_wall()]
    s.append(P("M60,330 L1020,330 L1020,400 L60,400 Z", "#1a1a18", 5))
    s.append(T(540, 382, "SECTOR 4 &#183; SECURITY CONTROL", 46, "#e0c060", "Anton", "middle", 'letter-spacing="4"'))
    for row in range(2):
        for col in range(3):
            x, y = 70 + col * 320, 450 + row * 260
            sx, sy, sw, sh = screen_box(x, y, 300, 240)
            s.append(crt(x, y, 300, 240, f"CAM {row*3+col+1}", feed(sx, sy, sw, sh)))
    # incident board
    s.append(P("M70,990 L470,990 L470,1130 L70,1130 Z", "#20201c", 5))
    s.append(T(270, 1034, "DAYS WITHOUT INCIDENT", 30, "#e8e0cc", "Anton", "middle", 'letter-spacing="2"'))
    for k, d in enumerate("2190"):
        s.append(f'<rect x="{150+k*62}" y="1050" width="54" height="68" fill="#e8e0cc" stroke="{OUT}" stroke-width="4"/>' + T(177 + k * 62, 1106, d, 52, "#141210"))
    # console
    s.append(P("M-20,1260 L1100,1260 L1100,1920 L-20,1920 Z", "#3c3a36", 7))
    s.append(F("M-20,1260 L1100,1260 L1100,1300 L-20,1300 Z", "#5a564e"))
    for k in range(16):
        x, y = 60 + (k % 8) * 120, 1330 + (k // 8) * 60
        c = r.choice(("#c83a2a", "#e0b020", "#3aa860", "#8a8a8a"))
        s.append(f'<rect x="{x}" y="{y}" width="46" height="30" rx="5" fill="{c}" stroke="{OUT}" stroke-width="3"/>')
    s.append(P("M760,1200 L840,1200 L830,1290 L770,1290 Z", "#e8e2d4", 5))   # mug
    s.append(P("M838,1220 C872,1220 872,1270 834,1270", "none", 6))
    # Marcus from behind in the chair
    s.append(P("M300,1920 L300,1560 C300,1500 340,1470 400,1470 L680,1470 C740,1470 780,1500 780,1560 L780,1920 Z", "#1c1c1e", 7))
    s.append(P("M330,1920 C330,1700 380,1580 540,1570 C700,1580 750,1700 750,1920 Z", NV, 6))
    s.append(P("M470,1560 L610,1560 L620,1600 L460,1600 Z", SKIN, 5))
    head = "M540,1330 C610,1330 650,1380 650,1450 C650,1520 610,1570 540,1572 C470,1570 430,1520 430,1450 C430,1380 470,1330 540,1330 Z"
    s.append(P(head, "#1c1410", 6))
    s.append(F("M440,1470 C450,1530 490,1566 540,1570 C590,1566 630,1530 640,1470 C620,1520 580,1546 540,1548 C500,1546 460,1520 440,1470 Z", SKIN_S))
    for sx in (-1, 1):
        s.append(P(f"M{540+sx*108},1440 C{540+sx*130},1430 {540+sx*134},1480 {540+sx*112},1500 Z", SKIN, 4))
    return "".join(s)

def board():   # ALT s02: six years without an incident
    s = [room_wall()]
    s.append(P("M90,560 L990,560 L990,1180 L90,1180 Z", "#20201c", 8))
    s.append(T(540, 680, "SECTOR 4", 96, "#e0c060", "Anton", "middle", 'letter-spacing="8"'))
    s.append(T(540, 760, "DAYS WITHOUT INCIDENT", 58, "#e8e0cc", "Anton", "middle", 'letter-spacing="3"'))
    for k, d in enumerate("2190"):
        x = 190 + k * 180
        s.append(f'<rect x="{x}" y="820" width="160" height="230" rx="8" fill="#e8e0cc" stroke="{OUT}" stroke-width="7"/>'
                 f'<line x1="{x}" y1="935" x2="{x+160}" y2="935" stroke="{OUT}" stroke-width="4"/>' + T(x + 80, 1010, d, 190, "#141210"))
    s.append(T(540, 1140, "= 6 YEARS &#183; NIGHT SHIFT &#183; M. HAYES", 40, "#a8a090", "Anton", "middle", 'letter-spacing="2"'))
    s.append(f'<circle cx="540" cy="420" r="70" fill="#ffe2a0" opacity=".25" filter="url(#bl30)"/>')
    return "".join(s)

# ------------------------------------------------------------------ s03 / s04 the rule
def note_paper(x, y, w, h, rot, big=False):
    fs = 1.0 if big else .55
    s = [f'<g transform="rotate({rot} {x+w/2} {y+h/2})">',
         f'<rect x="{x+10}" y="{y+14}" width="{w}" height="{h}" fill="#000" opacity=".35" filter="url(#bl8)"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#efe6cc" stroke="{OUT}" stroke-width="6"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" filter="url(#stain)" opacity=".5"/>',
         f'<rect x="{x+w/2-90}" y="{y-24}" width="180" height="52" fill="#d8cfa6" opacity=".9" transform="rotate(-3 {x+w/2} {y})"/>']
    cx = x + w / 2; lines = [("IF THE SECURITY", 74), ("MONITORS EVER TURN", 74), ("TO WHITE SNOW...", 80), ("DO NOT LOOK", 120), ("AT THE GLASS.", 108)]
    yy = y + 150 * fs
    for t, sz in lines:
        s.append(T(cx, yy, t, int(sz * fs), "#c4161a", "Caveat", "middle", 'font-weight="bold"'))
        yy += (sz * 1.05 + 14) * fs
    s.append(L(f"M{x+w*.14:.0f},{yy - 90*fs:.0f} C{x+w*.4:.0f},{yy-70*fs:.0f} {x+w*.6:.0f},{yy-84*fs:.0f} {x+w*.86:.0f},{yy-74*fs:.0f}", "#c4161a", 7 * fs + 2))
    s.append('</g>')
    return "".join(s)

def note_wide():
    s = [room_wall()]
    s.append(note_paper(250, 420, 580, 760, -2))
    s.append('<ellipse cx="540" cy="800" rx="420" ry="460" fill="#ffd690" opacity=".14" filter="url(#bl60)"/>')
    s.append(P("M-20,1420 L1100,1420 L1100,1940 L-20,1940 Z", "#4a3826", 7))
    s.append(F("M-20,1420 L1100,1420 L1100,1450 L-20,1450 Z", "#6a5238"))
    s.append(P("M120,1540 L520,1540 L500,1640 L140,1640 Z", "#2a2a2c", 5))   # keyboard
    for k in range(18):
        s.append(f'<rect x="{150+(k%9)*38}" y="{1556+(k//9)*36}" width="30" height="26" rx="4" fill="#4a4a4e"/>')
    s.append(P("M760,1380 C760,1300 980,1300 980,1380 L960,1600 L780,1600 Z", "#3a3a3c", 6))   # desk lamp base/shade
    return "".join(s)

def note():
    s = ['<rect width="1080" height="1920" fill="#2a3034"/>', note_paper(70, 330, 940, 1300, 1.5, big=True)]
    return "".join(s)

def glass():   # the black glass of a dead monitor, and you in it
    s = ['<rect width="1080" height="1920" fill="#141414"/>']
    s.append(f'<rect x="40" y="300" width="1000" height="1320" rx="90" fill="#2c2b28" stroke="{OUT}" stroke-width="10"/>')
    s.append(f'<rect x="90" y="350" width="900" height="1220" rx="110" fill="#060807" stroke="{OUT}" stroke-width="8"/>')
    s.append('<g transform="translate(540,1100) scale(.8) translate(-540,-1100)" opacity=".16" filter="url(#bl8)">'
             '<path d="M540,520 C660,520 750,600 748,760 C746,940 680,1120 540,1124 C400,1120 334,940 332,760 C330,600 420,520 540,520 Z" fill="#c8d0d0"/>'
             '<path d="M90,1920 C100,1500 200,1340 380,1270 L700,1270 C880,1340 980,1500 990,1920 Z" fill="#8a96a0"/></g>')
    s.append('<path d="M160,420 Q420,370 620,400" stroke="#fff" stroke-opacity=".18" stroke-width="26" fill="none" stroke-linecap="round"/>')
    s.append('<path d="M180,500 Q300,470 400,480" stroke="#fff" stroke-opacity=".1" stroke-width="14" fill="none" stroke-linecap="round"/>')
    s.append(T(540, 1540, "DO NOT LOOK AT THE GLASS", 40, "#c4161a", "Caveat", "middle", 'opacity=".0"'))
    return "".join(s)

# ------------------------------------------------------------------ s05 dossier
def icon_nose(x, y):
    return P(f"M{x},{y-60} C{x-10},{y} {x-50},{y+30} {x-40},{y+50} C{x-20},{y+66} {x+30},{y+62} {x+44},{y+46} C{x+40},{y+20} {x+16},{y-10} {x+14},{y-60} Z", SKIN, 6)
def icon_ear(x, y):
    return (P(f"M{x-30},{y-50} C{x+40},{y-80} {x+60},{y+20} {x+20},{y+50} C{x},{y+66} {x-24},{y+64} {x-26},{y+40} Z", SKIN, 6)
            + L(f"M{x-8},{y-26} C{x+24},{y-30} {x+26},{y+4} {x+6},{y+20}", SKIN_S, 6))
def icon_eye(x, y):
    return (P(f"M{x-70},{y} C{x-40},{y-50} {x+40},{y-50} {x+70},{y} C{x+40},{y+50} {x-40},{y+50} {x-70},{y} Z", "#f4efe4", 6)
            + f'<circle cx="{x}" cy="{y}" r="28" fill="#5a3a1e" stroke="{OUT}" stroke-width="4"/><circle cx="{x}" cy="{y}" r="13" fill="#0a0806"/>'
            + f'<circle cx="{x+8}" cy="{y-8}" r="6" fill="#fff"/>')

def dossier():
    s = ['<rect width="1080" height="1920" fill="#4a3826"/>', '<rect width="1080" height="1920" filter="url(#stain)" opacity=".7"/>']
    s.append('<g transform="rotate(-3 540 960)">')
    s.append(P("M110,330 L420,330 L450,290 L700,290 L720,330 L980,330 L980,1640 L110,1640 Z", "#d6b878", 7))
    s.append(P("M140,380 L950,380 L950,1610 L140,1610 Z", "#efe6cc", 5))
    s.append(T(575, 322, "CASE FILE 011", 30, "#3a2a14", "Anton", "middle", 'letter-spacing="3"'))
    s.append(T(190, 470, "SUBJECT:", 46, "#3a2a14", "Anton", "start"))
    s.append(T(190, 548, "THE STATIC MAN", 80, "#141210", "Anton", "start"))
    s.append(f'<g transform="rotate(8 790 560)"><rect x="700" y="430" width="200" height="240" fill="#f4f0e4" stroke="{OUT}" stroke-width="5"/>'
             + static_screen(random.Random(8), 716, 446, 168, 168, "dph", 900) + '</g>')
    s.append(T(190, 640, "HUNTS BY:", 46, "#3a2a14", "Anton", "start"))
    rows = [(icon_nose, "SMELL", 800), (icon_ear, "SOUND", 1050), (icon_eye, "EYE CONTACT", 1300)]
    for fn, label, y in rows:
        s.append(fn(270, y))
        s.append(T(380, y + 26, label, 76, "#141210", "Anton", "start"))
    s.append(f'<g transform="rotate(-6 540 1520)"><rect x="300" y="1460" width="480" height="110" fill="none" stroke="#b01818" stroke-width="9"/>'
             + T(540, 1546, "SEES YOU THROUGH", 52, "#b01818", "Anton") + '</g>')
    s.append('</g>')
    return "".join(s)

def dossier_marks():   # red X / circle land one by one ('in' mode)
    s = ['<g transform="rotate(-3 540 960)">']
    for y in (800, 1050):
        s.append(L(f"M210,{y-70} L840,{y+40}", "#c4161a", 16) + L(f"M210,{y+40} L840,{y-70}", "#c4161a", 16))
    s.append(f'<ellipse cx="560" cy="1300" rx="400" ry="104" fill="none" stroke="#c4161a" stroke-width="12"/>')
    s.append('</g>')
    return "".join(s)

# ------------------------------------------------------------------ s06 eye / watch
def eye():
    r = random.Random(6)
    s = [f'<rect width="1080" height="1920" fill="{SKIN}"/>', f'<rect width="1080" height="1920" fill="{SKIN_S}" opacity=".25" filter="url(#stain)"/>']
    s.append(P("M-40,560 C120,520 300,470 540,470 C780,470 960,520 1120,560 L1120,380 L-40,380 Z", "#1c1410", 6))   # brow
    s.append(P("M60,1000 C240,700 840,700 1020,1000 C840,1300 240,1300 60,1000 Z", "#f4efe4", 9))
    s.append(f'<circle cx="540" cy="1000" r="250" fill="#5a3a1e" stroke="{OUT}" stroke-width="8"/>')
    for k in range(40):
        a = k * math.pi / 20
        s.append(L(f"M{540+120*math.cos(a):.0f},{1000+120*math.sin(a):.0f} L{540+240*math.cos(a):.0f},{1000+240*math.sin(a):.0f}", "#3a2210", 4))
    s.append('<circle cx="540" cy="1000" r="120" fill="#080605"/>')
    # a tiny CRT of snow reflected in the pupil
    s.append(f'<rect x="470" y="950" width="120" height="96" rx="12" fill="#bcbcbc" opacity=".8"/>' + snow(r, 474, 954, 586, 1042, 300, 60, 250))
    s.append('<circle cx="640" cy="900" r="40" fill="#fff" opacity=".9"/>')
    s.append(L("M60,1000 C240,700 840,700 1020,1000", OUT, 14))
    for k in range(9):
        x = 140 + k * 100
        s.append(L(f"M{x},{760 + abs(k-4)*28} l{(k-4)*8},-70", "#1c1410", 9))   # lashes
    s.append(L("M90,1060 C300,1280 780,1280 990,1060", SKIN_S, 8))
    return "".join(s)

def watch():   # a dead TV in the dark, and the faceless head leaning out of the snow
    r = random.Random(16)
    s = ['<rect width="1080" height="1920" fill="#08080a"/>', '<ellipse cx="540" cy="900" rx="520" ry="560" fill="#b8c8d8" opacity=".12" filter="url(#bl60)"/>']
    x, y, w, h = 90, 430, 900, 860
    sx, sy, sw, sh = screen_box(x, y, w, h)
    inner = static_screen(r, sx, sy, sw, sh, "wt", 4200, A.reveal_head(0).replace('id="hc0"', 'id="hcw"').replace("url(#hc0)", "url(#hcw)")
                          .join(['<g transform="translate(540,760) scale(1.35) translate(-540,-610)">', '</g>']))
    s.append(crt(x, y, w, h, "CAM 4", inner))
    s.append(P(f"M300,1290 L780,1290 L820,1420 L260,1420 Z", "#2c2b28", 6))
    s.append(f'<circle cx="160" cy="520" r="18" fill="#ff3020" filter="url(#gl)"/>' + T(200, 534, "REC", 40, "#ff5040", "Anton", "start"))
    return "".join(s)

# ------------------------------------------------------------------ s07-s10 the monitors
def monitors(dead_layer=False):
    r = random.Random(7); s = [] if dead_layer else [room_wall()]
    for row in range(3):
        for col in range(2):
            x, y = 50 + col * 500, 260 + row * 450
            n = row * 2 + col + 1
            sx, sy, sw, sh = screen_box(x, y, 480, 430)
            if dead_layer:
                if n == 4: s.append(static_screen(r, sx, sy, sw, sh, f"dl{n}", 2600, T(sx + sw / 2, sy + sh / 2 + 20, "NO SIGNAL", 54, "#fff", "Anton", "middle", 'opacity=".85"')))
            else:
                s.append(crt(x, y, 480, 430, f"CAM {n}", feed(sx, sy, sw, sh)))
    if not dead_layer:
        s.append('<rect x="0" y="1620" width="1080" height="300" fill="#3c3a36"/>')
    return "".join(s)

def cam4(shape=0.0, key="c4"):
    r = random.Random(41)
    s = ['<rect width="1080" height="1920" fill="#0e0e10"/>']
    x, y, w, h = 30, 330, 1020, 1240
    sx, sy, sw, sh = screen_box(x, y, w, h)
    s.append(crt(x, y, w, h, "CAM 4  &#183;  HALLWAY B", static_screen(r, sx, sy, sw, sh, key, 7000)))
    return "".join(s)

def cam4_snow_frames(key, k):   # cycling snow over the big CAM 4 screen
    r = random.Random(400 + k)
    sx, sy, sw, sh = screen_box(30, 330, 1020, 1240)
    return static_screen(r, sx, sy, sw, sh, f"{key}{k}", 5200)

def cam4_figure(op, key):
    sx, sy, sw, sh = screen_box(30, 330, 1020, 1240)
    return (f'<clipPath id="cf{key}"><rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="80"/></clipPath>'
            f'<g clip-path="url(#cf{key})">{sm_figure(540, 1060, .62, key, op)}</g>')

def reach():
    r = random.Random(9)
    s = [monitors().replace(room_wall(), '<rect width="1080" height="1920" fill="#20262a"/>')]
    sx, sy, sw, sh = screen_box(550, 710, 480, 430)
    s.append(static_screen(r, sx, sy, sw, sh, "rc4", 2400))
    s.append('<rect x="440" y="600" width="700" height="700" fill="#e8eef0" opacity=".14" filter="url(#bl60)"/>')
    s.append(P("M-20,1420 L1100,1420 L1100,1940 L-20,1940 Z", "#3c3a36", 7))
    s.append(P("M300,1500 L520,1500 L520,1640 L300,1640 Z", "#1c1c1e", 6))                  # reboot switch housing
    s.append(P("M360,1530 L460,1530 L470,1600 L350,1600 Z", "#c41c12", 5))
    s.append(T(410, 1690, "REBOOT", 40, "#e0c060", "Anton"))
    # your arm + hand reaching in from the bottom right
    s.append(P("M1100,1940 L1100,1560 C1000,1540 860,1560 760,1600 L700,1680 L760,1760 C860,1740 960,1760 1000,1940 Z", NV, 7))
    s.append(P("M640,1560 C600,1540 540,1550 520,1580 C510,1600 530,1620 560,1616 L600,1612 C620,1660 660,1700 720,1700 L780,1660 L760,1590 C720,1570 680,1562 640,1560 Z", SKIN, 6))
    for k in range(3):
        s.append(L(f"M{600+k*36},{1590+k*10} C{570+k*36},{1560+k*10} {540+k*34},{1570+k*8} {530+k*30},{1600+k*8}", SKIN_S, 5))
    return "".join(s)

def freeze_bg():
    return A.office_bg(snow_mode=True, seed=3) + '<rect width="1080" height="1920" fill="#aab8c0" opacity=".08"/>'

# ------------------------------------------------------------------ s11 map, s12 door cam
def fac_map():
    s = ['<rect width="1080" height="1920" fill="#14324a"/>']
    for x in range(0, 1080, 54): s.append(f'<line x1="{x}" y1="0" x2="{x}" y2="1920" stroke="#1f4466" stroke-width="2"/>')
    for y in range(0, 1920, 54): s.append(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#1f4466" stroke-width="2"/>')
    W_ = "#d8e6f0"
    s.append(T(540, 480, "SECTOR 4 &#183; FLOOR PLAN", 56, W_, "Anton", "middle", 'letter-spacing="4"'))
    s.append(f'<rect x="90" y="520" width="380" height="560" fill="none" stroke="{W_}" stroke-width="8"/>' + T(280, 800, "CONTAINMENT", 44, W_) + T(280, 852, "WING", 44, W_))
    s.append(f'<rect x="90" y="1080" width="900" height="200" fill="none" stroke="{W_}" stroke-width="8"/>' + T(540, 1196, "HALLWAY B", 44, W_))
    s.append(f'<rect x="610" y="520" width="380" height="560" fill="none" stroke="{W_}" stroke-width="8"/>' + T(800, 760, "CONTROL", 44, W_) + T(800, 812, "ROOM", 44, W_))
    s.append(f'<rect x="740" y="1068" width="120" height="24" fill="#14324a"/><path d="M740,1080 A120,120 0 0 1 860,1080" fill="none" stroke="{W_}" stroke-width="5" stroke-dasharray="10 8"/>')
    s.append(f'<circle cx="800" cy="900" r="22" fill="#3ad870"/>' + T(800, 960, "YOU", 40, "#3ad870"))
    s.append(f'<polygon points="{pts([(330,1270),(620,1110),(940,1110)])}" fill="#ff3a2a" opacity=".35"/>')   # camera cone onto the door
    s.append(P("M300,1250 L360,1250 L360,1290 L300,1290 Z", "#ff3a2a", 4) + T(330, 1350, "CAM 4", 44, "#ff6a5a"))
    s.append(L("M200,700 L380,920", "#ff3a2a", 10) + L("M380,700 L200,920", "#ff3a2a", 10))   # NOT the containment wing
    return "".join(s)

def door_cam():
    r = random.Random(12)
    s = ['<rect width="1080" height="1920" fill="#2a3430"/>']
    # high corner CCTV view down Hallway B: floor, far wall, the control room door on the right
    s.append(f'<polygon points="{pts([(0,1920),(1080,1920),(760,980),(240,980)])}" fill="#3c4a44"/>')
    s.append(f'<polygon points="{pts([(0,300),(240,700),(240,980),(0,1920)])}" fill="#26302c"/>')
    s.append(f'<polygon points="{pts([(1080,300),(760,700),(760,980),(1080,1920)])}" fill="#303c36"/>')
    s.append(f'<rect x="240" y="700" width="520" height="280" fill="#1c2420"/>')
    s.append(f'<polygon points="{pts([(1000,900),(840,1000),(840,1560),(1000,1820)])}" fill="#4a5a52" stroke="{OUT}" stroke-width="6"/>')
    s.append(T(930, 1000, "CONTROL", 30, "#d8e0d8", "Anton", "middle", 'transform="skewY(30)" transform-origin="930 1000"'))
    s.append(sm_figure(700, 1260, .5, "dc", 1))
    s.append('<rect width="1080" height="1920" fill="#7a9a88" opacity=".22" style="mix-blend-mode:screen"/>')
    for y in range(0, 1920, 6): s.append(f'<rect x="0" y="{y}" width="1080" height="2" fill="#000" opacity=".18"/>')
    s.append(snow(r, 0, 0, 1080, 1920, 1400, 60, 200, .35))
    s.append(f'<circle cx="90" cy="480" r="18" fill="#ff3020"/>' + T(126, 494, "REC", 44, "#ff5040", "Anton", "start"))
    s.append(T(990, 494, "CAM 04", 44, "#e8f0e8", "Anton", "end"))
    s.append(T(990, 1720, "HALLWAY B &#183; 23:53:07", 40, "#e8f0e8", "Anton", "end"))
    return "".join(s)

# ------------------------------------------------------------------ s13 alarms + blast door
def alarms(lit):
    s = [] if lit else ['<rect width="1080" height="1920" fill="#1e2224"/>', '<rect width="1080" height="1920" filter="url(#stain)"/>',
                        P("M90,380 L990,380 L990,1520 L90,1520 Z", "#2e302e", 8), T(540, 480, "ALARM STATUS &#183; SECTOR 4", 56, "#e0c060", "Anton", "middle", 'letter-spacing="3"')]
    for k in range(9):
        x, y = 240 + (k % 3) * 300, 680 + (k // 3) * 300
        if lit:
            s.append(f'<circle cx="{x}" cy="{y}" r="140" fill="#ff2a18" opacity=".35" filter="url(#bl30)"/>'
                     f'<circle cx="{x}" cy="{y}" r="84" fill="#ff3a22" stroke="{OUT}" stroke-width="7"/><circle cx="{x-24}" cy="{y-26}" r="22" fill="#ffc8b0" opacity=".8"/>')
        else:
            s.append(f'<circle cx="{x}" cy="{y}" r="96" fill="#1a1a18" stroke="{OUT}" stroke-width="7"/><circle cx="{x}" cy="{y}" r="84" fill="#4a1410" stroke="{OUT}" stroke-width="5"/>'
                     + T(x, y + 150, f"ZONE {k+1}", 32, "#a8a090"))
    return "".join(s)

def blastdoor(part):
    r = random.Random(13)
    if part == "bg":
        s = ['<rect width="1080" height="1920" fill="#161412"/>']
        s.append(f'<rect x="60" y="300" width="960" height="1500" fill="url(#hz)" stroke="{OUT}" stroke-width="8"/>')
        s.append('<rect x="120" y="360" width="840" height="1440" fill="#030303"/>')
        s.append(snow(r, 400, 500, 680, 1700, 500, 80, 240, .7))
        s.append('<ellipse cx="540" cy="1100" rx="160" ry="600" fill="#c8d8ff" opacity=".12" filter="url(#bl30)"/>')
        s.append('<rect x="0" y="1780" width="1080" height="140" fill="#2a2724"/>')
        return "".join(s)
    sx = -1 if part == "L" else 1
    x0 = 120 if part == "L" else 540
    s = [f'<rect x="{x0}" y="360" width="420" height="1440" fill="#5a5650" stroke="{OUT}" stroke-width="8"/>',
         f'<rect x="{x0}" y="360" width="420" height="1440" filter="url(#stain)" opacity=".8"/>']
    for y in range(460, 1800, 160):
        s.append(f'<line x1="{x0}" y1="{y}" x2="{x0+420}" y2="{y}" stroke="#3a3632" stroke-width="6"/>')
        for x in (x0 + 30, x0 + 390): s.append(f'<circle cx="{x}" cy="{y-20}" r="9" fill="#8a847a" stroke="{OUT}" stroke-width="3"/>')
    edge = 540 if part == "L" else 540
    s.append(f'<rect x="{edge-14 if part=="L" else edge}" y="360" width="14" height="1440" fill="url(#hz)"/>')
    s.append(T(x0 + 210, 1100, "B-4" if part == "L" else "SEALED", 70, "#e8e0cc", "Anton", "middle", 'opacity=".75"'))
    return "".join(s)

# ------------------------------------------------------------------ s14 protocol card
def protocol():
    s = [room_wall(), '<g transform="translate(0,110) scale(.96) translate(22,0)">']
    s.append(P("M110,380 L970,380 L970,1560 L110,1560 Z", "#f2ecdc", 8))
    s.append(P("M110,380 L970,380 L970,560 L110,560 Z", "#c41c12", 8))
    s.append(T(540, 500, "STATIC PROTOCOL", 96, "#fff", "Anton", "middle", 'letter-spacing="3"'))
    for k, (a, b) in enumerate((("1", "SCREENS OFF"), ("2", "LIGHTS OFF"), ("3", "EYES ON THE FLOOR"))):
        y = 760 + k * 250
        s.append(f'<circle cx="230" cy="{y-30}" r="64" fill="#141210"/>' + T(230, y, a, 90, "#fff"))
        s.append(T(330, y, b, 84 if k < 2 else 70, "#141210", "Anton", "start"))
    s.append(T(540, 1500, "DO NOT LOOK UP. FOR ANY REASON.", 46, "#c41c12", "Anton", "middle", 'letter-spacing="2"'))
    s.append(f'<rect x="110" y="380" width="860" height="1180" fill="#fff" opacity=".06"/>')
    s.append('</g>')
    return "".join(s)

# ------------------------------------------------------------------ s15-s19 the floor (POV, staring down)
def floor_bg():
    s = ['<rect width="1080" height="1920" fill="#4a4640"/>', '<rect width="1080" height="1920" filter="url(#stain)"/>']
    for y in (380, 900, 1500):
        s.append(f'<line x1="0" y1="{y}" x2="1080" y2="{y+40}" stroke="#2e2b27" stroke-width="5"/>')
    s.append(L("M200,0 L260,700 L240,1300", "#2e2b27", 3) + L("M820,300 L760,900", "#2e2b27", 3))
    # your knees and boots
    for sx in (-1, 1):
        x = 540 + sx * 190
        s.append(P(f"M{x-130},1920 L{x-120},1500 C{x-110},1400 {x+110},1400 {x+120},1500 L{x+130},1920 Z", NV2, 7))
        s.append(P(f"M{x-110},1180 C{x-120},1100 {x+120},1100 {x+110},1180 L{x+100},1420 C{x+60},1470 {x-60},1470 {x-100},1420 Z", "#1a1a1c", 7))
        s.append(F(f"M{x-80},1160 C{x-70},1130 {x+60},1130 {x+70},1160 L{x+60},1200 L{x-70},1200 Z", "#3a3a3e"))
        for k in range(4): s.append(L(f"M{x-50},{1240+k*36} L{x+50},{1240+k*36}", "#4a4a50", 4))
    s.append('<rect width="1080" height="1920" fill="#000" opacity=".45"/>')
    return "".join(s)

def floor_shadow():   # a tall shape's shadow sliding across the floor toward your chair
    return ('<path d="M420,-40 L700,-40 C690,300 660,700 620,1000 C600,1080 480,1080 460,1000 C430,700 420,300 420,-40 Z" fill="#000" opacity=".7" filter="url(#bl8)"/>'
            '<ellipse cx="540" cy="900" rx="160" ry="320" fill="#000" opacity=".5" filter="url(#bl30)"/>')

def floor_tendrils():
    return tendrils(33, [(540, -40, math.pi * .5), (100, 200, math.pi * .3), (980, 260, math.pi * .7), (-20, 900, 0), (1100, 1000, math.pi)], 3, .5, 720, 62)

def chair():   # low angle from behind: your chair, and the legs standing right behind it
    s = ['<rect width="1080" height="1920" fill="#0e0d10"/>', '<ellipse cx="540" cy="1500" rx="600" ry="300" fill="#3a3530" opacity=".5" filter="url(#bl60)"/>']
    s.append(P("M-20,1600 L1100,1600 L1100,1940 L-20,1940 Z", "#2a2724", 5))
    # the suit legs, very tall, and two hanging hands at the top
    for sx in (-1, 1):
        s.append(P(f"M{540+sx*40},-40 L{540+sx*170},-40 L{540+sx*160},1640 L{540+sx*50},1640 Z", "#0a090c", 6))
        s.append(P(f"M{540+sx*40},1630 L{540+sx*190},1630 L{540+sx*200},1680 L{540+sx*30},1680 Z", "#050405", 5))
    for sx in (-1, 1):
        hx = 540 + sx * 290
        s.append(P(f"M{hx-40},-40 L{hx+40},-40 L{hx+34},280 L{hx-34},280 Z", "#0a090c", 6))
        s.append(P(f"M{hx-30},270 L{hx+30},270 L{hx+26},330 L{hx-26},330 Z", "#d8d2c6", 5))
        for k in range(4):
            fx = hx - 24 + k * 16; ln = (240, 300, 310, 250)[k]
            d = f"M{fx},326 C{fx},{326+ln*.5:.0f} {fx-sx*8},{326+ln*.8:.0f} {fx-sx*22},{326+ln}"
            s.append(L(d, OUT, 18) + L(d, "#d8d2c6", 10))
    # your chair back + your head below it
    s.append(P("M250,1920 L270,1180 C280,1080 800,1080 810,1180 L830,1920 Z", "#1c1c1e", 8))
    s.append(F("M300,1200 C320,1120 760,1120 780,1200 L790,1600 L290,1600 Z", "#2a2a2e"))
    s.append(P("M440,1110 C440,1000 640,1000 640,1110 Z", "#1c1410", 6))
    s.append(tendrils(51, [(540, 900, math.pi * .5), (400, 700, math.pi * .7), (680, 700, math.pi * .3)], 2, .4, 420, 40))
    return "".join(s)

def neck():   # over your shoulder from behind: back of the head, the neck, the uniform collar
    s = [f'<rect width="1080" height="1920" fill="#16161a"/>', '<ellipse cx="540" cy="900" rx="600" ry="700" fill="#3a3430" opacity=".5" filter="url(#bl60)"/>']
    s.append(P("M330,1080 C330,1300 300,1500 250,1700 L830,1700 C780,1500 750,1300 750,1080 Z", SKIN, 8))          # neck
    s.append(F("M640,1080 C650,1300 690,1500 740,1700 L830,1700 C780,1500 750,1300 750,1080 Z", SKIN_S))
    for sx in (-1, 1):   # ears
        s.append(P(f"M{540+sx*330},620 C{540+sx*400},600 {540+sx*410},760 {540+sx*350},820 C{540+sx*330},840 {540+sx*310},800 {540+sx*312},780 Z", SKIN, 7))
    s.append(P("M540,180 C800,180 920,400 900,700 C890,900 800,1080 700,1130 C620,1160 460,1160 380,1130 C280,1080 190,900 180,700 C160,400 280,180 540,180 Z", "#1c1410", 8))
    s.append(F("M250,900 C300,1040 420,1110 540,1112 C660,1110 780,1040 830,900 C790,1000 680,1060 540,1062 C400,1060 290,1000 250,900 Z", "#4a3426"))   # fade
    r = random.Random(14)
    for _ in range(60):
        x, y = r.uniform(300, 780), r.uniform(300, 980)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3" fill="#3a2c22"/>')
    for _ in range(120):   # goosebumps
        x, y = r.uniform(360, 720), r.uniform(1180, 1640)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="3.5" fill="{SKIN_H}"/>')
    s.append(P("M-20,1940 L-20,1640 L250,1600 L540,1760 L830,1600 L1100,1640 L1100,1940 Z", NV, 8))                 # collar + shoulders
    s.append(P("M250,1600 L540,1760 L540,1820 L230,1680 Z", NV2, 6) + P("M830,1600 L540,1760 L540,1820 L850,1680 Z", NV2, 6))
    return "".join(s)

def neck_tendrils():
    return tendrils(61, [(1120, 1250, math.pi * 1.0), (1120, 1500, math.pi * 1.06), (1120, 1000, math.pi * .94)], 3, .25, 560, 64)

def hiss_lines(k):
    r = random.Random(700 + k)
    s = []
    for _ in range(26):
        y = r.uniform(0, 1920); h = r.choice((4, 8, 14, 22))
        s.append(f'<rect x="0" y="{y:.0f}" width="1080" height="{h}" fill="#fff" opacity="{r.uniform(.08,.3):.2f}"/>')
    s.append(snow(r, 0, 0, 1080, 1920, 1600, 60, 250, .45))
    return "".join(s)

# ------------------------------------------------------------------ s20 lights back on, s21 relief
def lights_bg():
    return A.office_bg(seed=5) + '<rect width="1080" height="1920" fill="#3a0a08" opacity=".45" style="mix-blend-mode:multiply"/>'

def emergency_glow():
    return ('<circle cx="540" cy="160" r="340" fill="#ff2a14" opacity=".38" filter="url(#bl60)"/>'
            '<rect x="470" y="110" width="140" height="70" rx="20" fill="#ff5a30" stroke="#120c08" stroke-width="6"/>')

# ------------------------------------------------------------------ s22 break room, pour, mug, reflection
def breakroom():
    s = ['<rect width="1080" height="1920" fill="#3c4238"/>', '<rect width="1080" height="1920" filter="url(#stain)"/>']
    for x in range(0, 1080, 90): s.append(f'<line x1="{x}" y1="0" x2="{x}" y2="1180" stroke="#323830" stroke-width="3"/>')
    s.append('<rect x="380" y="40" width="320" height="70" rx="10" fill="#fff2cc" filter="url(#gl)"/>')
    s.append('<ellipse cx="540" cy="200" rx="500" ry="260" fill="#ffe8b0" opacity=".16" filter="url(#bl60)"/>')
    s.append(P("M-20,1180 L1100,1180 L1100,1260 L-20,1260 Z", "#8a7a62", 6))                 # counter
    s.append(P("M-20,1260 L1100,1260 L1100,1940 L-20,1940 Z", "#5a4a36", 6))
    for x in (180, 540, 900): s.append(f'<rect x="{x-150}" y="1320" width="300" height="560" fill="none" stroke="#3a2c1e" stroke-width="5"/>')
    # coffee machine (left)
    s.append(P("M80,640 L440,640 L440,1180 L80,1180 Z", "#2a2a2c", 7))
    s.append(P("M110,680 L410,680 L410,780 L110,780 Z", "#1a1a1c", 5) + f'<circle cx="370" cy="730" r="14" fill="#3ad870"/>')
    s.append(T(220, 745, "BREW", 40, "#c8c0a8", "Anton"))
    # microwave (right) with its black glass door
    s.append(P("M600,760 L1040,760 L1040,1180 L600,1180 Z", "#d8d4c8", 7))
    s.append(P("M630,800 L900,800 L900,1140 L630,1140 Z", "#060606", 6))
    s.append('<path d="M650,830 L760,830" stroke="#fff" stroke-opacity=".2" stroke-width="12"/>')
    for k in range(5): s.append(f'<rect x="930" y="{820+k*60}" width="80" height="36" rx="5" fill="#a8a496" stroke="{OUT}" stroke-width="3"/>')
    s.append(T(540, 560, "BREAK ROOM", 70, "#e8e0cc", "Anton", "middle", 'letter-spacing="6" opacity=".8"'))
    return "".join(s)

def pour_arm():   # your arm with the carafe, pouring into the mug on the counter
    s = [P("M1100,420 C960,440 840,520 760,600 L820,700 C900,640 1000,600 1100,600 Z", NV, 7)]
    s.append(P("M560,640 L760,600 L800,700 L600,760 Z", "#b8d0d8", 6, 'opacity=".9"'))                           # carafe
    s.append(F("M580,700 L780,660 L795,700 L600,756 Z", "#2a1408"))
    s.append(P("M740,560 C780,540 820,560 820,600 L800,700 C780,720 750,700 750,680 Z", SKIN, 6))
    s.append(L("M566,690 C540,800 536,900 540,1020", "#2a1408", 16))                                              # stream
    s.append(P("M440,1000 L640,1000 L620,1180 L460,1180 Z", "#ece6d8", 6) + P("M636,1030 C700,1030 700,1130 626,1130", "none", 9))
    s.append('<ellipse cx="540" cy="1002" rx="98" ry="14" fill="#2a1408"/>')
    s.append(T(540, 1110, "SECTOR 4", 30, "#24324c", "Anton"))
    return "".join(s)

def refl_me(cx, cy):
    s = []
    s.append(f'<g transform="translate({cx-70},{cy+60}) scale(.5) translate(-540,-820)" opacity=".8">'
             '<path d="M540,520 C660,520 750,600 748,760 C746,940 680,1120 540,1124 C400,1120 334,940 332,760 C330,600 420,520 540,520 Z" fill="#5a3e2c"/>'
             '<path d="M336,720 C330,600 400,500 540,496 C680,500 752,600 744,720 C700,620 380,620 336,720 Z" fill="#1a120c"/>'
             '<path d="M90,1920 C100,1500 200,1340 380,1270 L700,1270 C880,1340 980,1500 990,1920 Z" fill="#2a3450"/>'
             '<ellipse cx="440" cy="800" rx="30" ry="22" fill="#d8ccb8"/><ellipse cx="640" cy="800" rx="30" ry="22" fill="#d8ccb8"/>'
             '<circle cx="440" cy="802" r="11" fill="#120a06"/><circle cx="640" cy="802" r="11" fill="#120a06"/></g>')
    return ''.join(s)

def mug(reflect=False, layer=None):
    """Top-down into the mug. layer=None: the whole picture; 'fig': only the reflection behind your shoulder."""
    cx, cy, R = 540, 980, 430
    if layer == "fig":
        clip = f'<clipPath id="mclip"><circle cx="{cx}" cy="{cy}" r="{R-40}"/></clipPath>'
        fig = sm_figure(720, 1160, .55, "mr", .9)
        fig = sm_figure(700, 1330, .62, "mr", .92)
        return (clip + f'<g clip-path="url(#mclip)"><g>{fig}'
                + tendrils(71, [(640, 830, -math.pi * .75), (780, 830, -math.pi * .25), (700, 1000, math.pi * .1)], 3, .4, 300, 30, fizz=True) + refl_me(cx, cy) + '</g></g>')
    s = ['<rect width="1080" height="1920" fill="#5a4a36"/>', '<rect width="1080" height="1920" filter="url(#stain)"/>']
    s.append(f'<circle cx="{cx+30}" cy="{cy+40}" r="{R+30}" fill="#000" opacity=".45" filter="url(#bl30)"/>')
    s.append(P(f"M{cx+R-10},{cy-80} C{cx+R+180},{cy-90} {cx+R+180},{cy+150} {cx+R-10},{cy+150}", "none", 40))
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#ece6d8" stroke="{OUT}" stroke-width="9"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{R-40}" fill="#120a06" stroke="{OUT}" stroke-width="6"/>')
    s.append(f'<clipPath id="mclip0"><circle cx="{cx}" cy="{cy}" r="{R-40}"/></clipPath><g clip-path="url(#mclip0)">')
    s.append(f'<rect x="{cx-120}" y="{cy-330}" width="240" height="60" rx="10" fill="#fff2cc" opacity=".55" filter="url(#bl8)"/>')   # ceiling light
    # your own face, reflected upside down and dark
    s.append(refl_me(cx, cy))
    s.append('</g>')
    s.append(T(cx, cy + R - 12, "SECTOR 4", 34, "#24324c", "Anton"))
    return "".join(s)

def ripple():
    cx, cy = 540, 980
    return "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-opacity="{.12 - r/6000:.3f}" stroke-width="3"/>' for r in (80, 170, 260, 340))

# ------------------------------------------------------------------ registry: scene -> layers
def frames(fn, n=4): return [(f"{fn.__name__}{k}", fn(k)) for k in range(n)]
SCENES = {
 "desk":      lambda: [("d_desk", desk())],
 "board":     lambda: [("d_board", board())],
 "note_wide": lambda: [("n_wide", note_wide())],
 "note":      lambda: [("n_note", note())],
 "glass":     lambda: [("g_glass", glass())],
 "dossier":   lambda: [("x_dossier", dossier()), ("x_marks", dossier_marks())],
 "eye":       lambda: [("e_eye", eye())],
 "watch":     lambda: [("w_watch", watch())] + [(f"w_snow{k}", cam_snow_watch(k)) for k in range(3)],
 "monitors":  lambda: [("mo_bank", monitors()), ("mo_dead", monitors(True))],
 "cam4":      lambda: [("c4_tv", cam4())] + [(f"c4_snow{k}", cam4_snow_frames("c4s", k)) for k in range(4)]
                      + [("c4_ghost", cam4_figure(.28, "g")), ("c4_man", cam4_figure(.92, "m"))],
 "reach":     lambda: [("r_reach", reach())],
 "freeze":    lambda: [("f_bg", freeze_bg()), ("f_marcus", A.marcus("fear"))],
 "map":       lambda: [("p_map", fac_map())],
 "door_cam":  lambda: [("dc_cam", door_cam())],
 "blast":     lambda: [("b_alarm", alarms(False)), ("b_lit", alarms(True))],
 "blastdoor": lambda: [("bd_bg", blastdoor("bg")), ("bd_L", blastdoor("L")), ("bd_R", blastdoor("R"))],
 "protocol":  lambda: [("pr_card", protocol())],
 "floor":     lambda: [("fl_bg", floor_bg()), ("fl_shadow", floor_shadow()), ("fl_tend", floor_tendrils())],
 "chair":     lambda: [("ch_chair", chair())],
 "neck":      lambda: [("nk_neck", neck()), ("nk_tend", neck_tendrils())],
 "hiss":      lambda: [("hs_marcus", A.marcus("hiss"))] + [(f"hs_lines{k}", hiss_lines(k)) for k in range(3)],
 "lightson":  lambda: [("lo_bg", lights_bg()), ("lo_glow", emergency_glow())],
 "relief":    lambda: [("rl_marcus", A.marcus("relief"))],
 "breakroom": lambda: [("bk_room", breakroom())],
 "pour":      lambda: [("bk_pour", pour_arm())],
 "mug":       lambda: [("mg_mug", mug()), ("mg_ripple", ripple())],
 "reflect":   lambda: [("mg_fig", mug(layer="fig"))],
}

def cam_snow_watch(k):
    r = random.Random(900 + k)
    sx, sy, sw, sh = screen_box(90, 430, 900, 860)
    return '<g opacity=".55">' + static_screen(r, sx, sy, sw, sh, f"ws{k}", 2200) + '</g>'

if __name__ == "__main__":
    want = sys.argv[1:] or list(SCENES)
    names = []
    for sc in want:
        for name, body in SCENES[sc]():
            svg(name, body); names.append(name)
    print(" ".join(names))
