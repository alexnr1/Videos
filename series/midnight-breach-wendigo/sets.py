# Sets for "The Wendigo" (Midnight Breach): Grandma's log cabin in a blizzard. Exterior, interior (fireplace, table,
# window, ceiling beam), the carved door, the treeline, the view through the window, and a close log wall.
# Flat vector, bold outlines, moonlight blue outside, firelight orange inside, fog and snow everywhere.
import math
from lib import f, poly
OL = '#040406'

def defs(d):
    d.a('<linearGradient id="nSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03050c"/><stop offset=".5" stop-color="#0c1630"/><stop offset="1" stop-color="#22325a"/></linearGradient>'
        '<linearGradient id="snowG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a90bc"/><stop offset=".5" stop-color="#46588a"/><stop offset="1" stop-color="#1e2848"/></linearGradient>'
        '<linearGradient id="logG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a4a2a"/><stop offset=".35" stop-color="#5a341c"/><stop offset="1" stop-color="#22120a"/></linearGradient>'
        '<linearGradient id="logC" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3a4a"/><stop offset=".4" stop-color="#2a2a3a"/><stop offset="1" stop-color="#0e0e18"/></linearGradient>'
        '<linearGradient id="plankG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4a2c18"/><stop offset=".5" stop-color="#6a4224"/><stop offset="1" stop-color="#3a2212"/></linearGradient>'
        '<linearGradient id="flrG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2212"/><stop offset="1" stop-color="#120804"/></linearGradient>'
        '<linearGradient id="stoneG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6a6670"/><stop offset="1" stop-color="#2a2830"/></linearGradient>'
        '<linearGradient id="pineG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14223a"/><stop offset="1" stop-color="#060a14"/></linearGradient>'
        '<linearGradient id="fogN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8aa0c8" stop-opacity="0"/><stop offset=".5" stop-color="#8aa0c8" stop-opacity=".35"/><stop offset="1" stop-color="#8aa0c8" stop-opacity="0"/></linearGradient>'
        '<radialGradient id="fireL" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffb04a" stop-opacity=".55"/><stop offset=".5" stop-color="#ff7a1a" stop-opacity=".16"/><stop offset="1" stop-color="#ff7a1a" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="winL" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffcf7a" stop-opacity=".9"/><stop offset=".5" stop-color="#ff9a3a" stop-opacity=".25"/><stop offset="1" stop-color="#ff9a3a" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="frost" cx=".5" cy=".5" r=".72"><stop offset=".45" stop-color="#e8f4ff" stop-opacity="0"/><stop offset=".85" stop-color="#e8f4ff" stop-opacity=".55"/><stop offset="1" stop-color="#ffffff" stop-opacity=".85"/></radialGradient>'
        '<radialGradient id="coldL" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#bcd4ff" stop-opacity=".35"/><stop offset="1" stop-color="#bcd4ff" stop-opacity="0"/></radialGradient>'
        '<pattern id="checks" width="40" height="40" patternUnits="userSpaceOnUse"><rect width="40" height="40" fill="#7a1a1a"/><rect width="20" height="20" fill="#a82a22"/><rect x="20" y="20" width="20" height="20" fill="#a82a22"/><rect x="20" width="20" height="20" fill="#5a1010"/></pattern>'
        '<pattern id="cloth" width="60" height="60" patternUnits="userSpaceOnUse"><rect width="60" height="60" fill="#d8ccb0"/><rect width="60" height="12" fill="#a83a2a" opacity=".55"/><rect width="12" height="60" fill="#a83a2a" opacity=".55"/></pattern>')

# ---------------------------------------------------------------- building blocks
def logs(d, x0, x1, y0, y1, h=74, grad='logG', knots=True):
    a = d.a; R = d.R; y = y0
    while y < y1:
        a(f'<rect x="{x0}" y="{f(y)}" width="{x1 - x0}" height="{h}" rx="{h / 2}" fill="url(#{grad})" stroke="{OL}" stroke-width="4"/>')
        a(f'<path d="M{x0 + 20},{f(y + h * .25)} L{x1 - 20},{f(y + h * .25)}" stroke="#a8743e" stroke-width="3" opacity=".35"/>')
        for _ in range(int((x1 - x0) / 160)):   # grain + knots + cracks
            gx = R.uniform(x0 + 30, x1 - 120); gy = y + R.uniform(h * .35, h * .75)
            a(f'<path d="M{f(gx)},{f(gy)} q40,-6 {R.uniform(70, 140):.0f},{R.uniform(-4, 4):.0f}" stroke="#2a160a" stroke-width="2.5" fill="none" opacity=".7"/>')
            if knots and R.random() < .3: a(f'<ellipse cx="{f(gx)}" cy="{f(gy)}" rx="9" ry="6" fill="#2a160a" stroke="#120804" stroke-width="2"/>')
        a(f'<rect x="{x0}" y="{f(y + h - 8)}" width="{x1 - x0}" height="10" fill="#c8b8a0" opacity=".25"/>')   # chinking
        y += h - 4

def pine(d, x, base, h, w, col='url(#pineG)', snow=True, st=4):
    a = d.a; R = d.R; tiers = 6; pts = []
    a(f'<rect x="{f(x - w * .05)}" y="{f(base - h * .12)}" width="{f(w * .1)}" height="{f(h * .14)}" fill="#0a0604"/>')
    for k in range(tiers):
        ty = base - h * .1 - k * h * .15; tw = w * (1 - k / tiers) * .5
        a(f'<path d="M{f(x - tw)},{f(ty)} L{f(x)},{f(ty - h * .26)} L{f(x + tw)},{f(ty)} Q{f(x)},{f(ty - h * .05)} {f(x - tw)},{f(ty)} Z" fill="{col}" stroke="{OL}" stroke-width="{st}"/>')
        if snow: a(f'<path d="M{f(x - tw * .95)},{f(ty - 2)} Q{f(x - tw * .4)},{f(ty - h * .05)} {f(x - tw * .1)},{f(ty - h * .07)} Q{f(x - tw * .45)},{f(ty - h * .015)} {f(x - tw * .95)},{f(ty - 2)} Z" fill="#c8d8f4" opacity=".75"/>')

def flakes(d, n, x0, x1, y0, y1, rmax=4, op=.8):
    for _ in range(n):
        d.a(f'<circle cx="{f(d.R.uniform(x0, x1))}" cy="{f(d.R.uniform(y0, y1))}" r="{f(d.R.uniform(1, rmax))}" fill="#fff" opacity="{f(d.R.uniform(op * .4, op))}"/>')

def drift(d, y, amp, col='url(#snowG)', seed=0):
    p = f'M-20,1940 L-20,{y} '
    for k in range(13): p += f'Q{f(k * 90 + 45)},{f(y - amp * math.sin(k * 1.7 + seed))} {f(k * 90 + 90)},{f(y + amp * .3 * math.cos(k + seed))} '
    d.a(f'<path d="{p} L1100,1940 Z" fill="{col}" stroke="{OL}" stroke-width="4"/>')

def wood_floor(d, y0, y1=1920, vx=540):
    a = d.a
    a(f'<rect y="{y0}" width="1080" height="{y1 - y0}" fill="url(#flrG)"/>')
    for k in range(17):
        x = -800 + k * 170; a(f'<path d="M{f(vx + (x - vx) * .3)},{y0} L{f(x)},{y1}" stroke="#120804" stroke-width="4" opacity=".8"/>')
    y = y0 + 30
    while y < y1: a(f'<path d="M0,{f(y)} L1080,{f(y)}" stroke="#120804" stroke-width="2" opacity=".35"/>'); y += 40 + (y - y0) * .4

def rug(d, cx, cy, rx, ry):
    a = d.a
    for k, c in enumerate(['#5a1a1a', '#a8742a', '#2a3a5a', '#7a2a1a', '#c89a4a', '#3a2a4a']):
        a(f'<ellipse cx="{cx}" cy="{cy}" rx="{f(rx * (1 - k * .14))}" ry="{f(ry * (1 - k * .14))}" fill="{c}" stroke="{OL}" stroke-width="{4 if k == 0 else 2}"/>')

def frost_glass(d, x0, y0, x1, y1, outside=True):
    """frosted corners, ice ferns, a sheen. Drawn OVER whatever is behind the glass."""
    a = d.a; R = d.R; w, h = x1 - x0, y1 - y0
    a(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="url(#frost)"/>')
    for (cx, cy, dx, dy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        for k in range(7):
            ang = R.uniform(0, math.pi / 2); L = R.uniform(60, 170); ex, ey = cx + dx * math.cos(ang) * L, cy + dy * math.sin(ang) * L
            a(f'<path d="M{cx},{cy} L{f(ex)},{f(ey)}" stroke="#f4faff" stroke-width="2.5" opacity=".55"/>')
            for j in range(4):
                t = (j + 1) / 5; px, py = cx + (ex - cx) * t, cy + (ey - cy) * t
                a(f'<path d="M{f(px)},{f(py)} l{f(dx * 18)},{f(-dy * 10)} M{f(px)},{f(py)} l{f(-dx * 8)},{f(dy * 18)}" stroke="#f4faff" stroke-width="2" opacity=".45"/>')
    a(f'<path d="M{x0 + 30},{y0 + h * .55} L{x0 + w * .45},{y0 + 30} L{x0 + w * .6},{y0 + 30} L{x0 + 30},{y0 + h * .75} Z" fill="#fff" opacity=".07"/>')
    if outside: a(f'<path d="M{x0},{y1} L{x0},{y1 - 34} Q{x0 + w * .3},{y1 - 54} {x0 + w * .5},{y1 - 40} Q{x0 + w * .8},{y1 - 60} {x1},{y1 - 30} L{x1},{y1} Z" fill="#dde8ff" opacity=".9"/>')

# ---------------------------------------------------------------- exterior: the cabin in the blizzard
def bg_ext(d):
    a = d.a; R = d.R; defs(d)
    a('<rect width="1080" height="1920" fill="url(#nSky)"/>')
    a('<circle cx="820" cy="300" r="70" fill="url(#moon)"/><circle cx="820" cy="300" r="300" fill="url(#moonHalo)"/>')
    for (x, y, w) in ((640, 330, 380), (900, 420, 300), (200, 260, 340)):
        a(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w * .12}" fill="#1a2440" opacity=".8"/><ellipse cx="{x + 30}" cy="{y - 8}" rx="{w * .7}" ry="{w * .06}" fill="#3a4a70" opacity=".5"/>')
    a('<path d="M-20,900 L160,640 L300,800 L460,560 L640,820 L820,600 L1100,880 L1100,1000 L-20,1000 Z" fill="#1a2644" stroke="#040406" stroke-width="4"/>')
    a('<path d="M160,640 L200,700 L130,690 Z M460,560 L510,640 L420,630 Z M820,600 L870,670 L780,660 Z" fill="#bccce8" opacity=".7"/>')
    for k in range(16): pine(d, k * 72 + R.uniform(-10, 10), 1060, R.uniform(300, 420), R.uniform(110, 150), '#0c1426', True, 3)
    a('<rect y="900" width="1080" height="220" fill="url(#fogN)"/>')
    drift(d, 1180, 30, seed=1)
    for k in range(9): pine(d, [-60, 60, 140, 920, 1010, 1100, 220, 860, 300][k], 1260 + R.uniform(-20, 20), R.uniform(560, 700), R.uniform(200, 260))
    # the cabin
    cx, gy = 540, 1420
    a(f'<path d="M{cx - 330},{gy} L{cx - 330},{gy - 330} L{cx + 330},{gy - 330} L{cx + 330},{gy} Z" fill="#3a2414" stroke="{OL}" stroke-width="6"/>')
    y = gy - 330
    while y < gy: a(f'<rect x="{cx - 350}" y="{y}" width="700" height="44" rx="22" fill="url(#logG)" stroke="{OL}" stroke-width="3"/>'); y += 40
    for sx in (-1, 1):
        for k in range(8): a(f'<circle cx="{cx + sx * 352}" cy="{gy - 310 + k * 40}" r="20" fill="#a87a4a" stroke="{OL}" stroke-width="3"/><circle cx="{cx + sx * 352}" cy="{gy - 310 + k * 40}" r="9" fill="none" stroke="#5a3a1a" stroke-width="2"/>')
    a(f'<path d="M{cx + 150},{gy - 520} L{cx + 150},{gy - 700} L{cx + 240},{gy - 700} L{cx + 240},{gy - 470} Z" fill="url(#stoneG)" stroke="{OL}" stroke-width="5"/>')   # chimney
    for k in range(6): a(f'<path d="M{cx + 150},{gy - 700 + k * 36} L{cx + 240},{gy - 700 + k * 36}" stroke="#1a1820" stroke-width="3"/>')
    a(f'<path d="M{cx - 420},{gy - 300} L{cx},{gy - 620} L{cx + 420},{gy - 300} Z" fill="#2a1a10" stroke="{OL}" stroke-width="6"/>')
    a(f'<path d="M{cx - 440},{gy - 290} C{cx - 400},{gy - 340} {cx - 200},{gy - 470} {cx},{gy - 650} C{cx + 200},{gy - 470} {cx + 400},{gy - 340} {cx + 440},{gy - 290} C{cx + 300},{gy - 300} {cx + 200},{gy - 330} {cx + 120},{gy - 320} C{cx},{gy - 340} {cx - 200},{gy - 300} {cx - 440},{gy - 290} Z" fill="#e8f0ff" stroke="{OL}" stroke-width="6"/>')
    a(f'<path d="M{cx + 140},{gy - 700} C{cx + 170},{gy - 724} {cx + 230},{gy - 724} {cx + 250},{gy - 700} Z" fill="#e8f0ff" stroke="{OL}" stroke-width="4"/>')
    for k in range(10): a(f'<path d="M{cx - 380 + k * 80},{gy - 300 - R.uniform(0, 6):.0f} l{R.uniform(-3, 3):.0f},{R.uniform(30, 60):.0f}" stroke="#cfe6ff" stroke-width="7" stroke-linecap="round"/>')   # icicles
    for wx in (cx - 210, cx + 210):   # warm windows
        a(f'<circle cx="{wx}" cy="{gy - 170}" r="200" fill="url(#winL)" opacity=".7"/>')
        a(f'<rect x="{wx - 70}" y="{gy - 250}" width="140" height="150" fill="#ffc36a" stroke="#1a0e06" stroke-width="10"/><path d="M{wx},{gy - 250} L{wx},{gy - 100} M{wx - 70},{gy - 175} L{wx + 70},{gy - 175}" stroke="#1a0e06" stroke-width="8"/>')
        a(f'<path d="M{wx - 80},{gy - 96} Q{wx},{gy - 120} {wx + 80},{gy - 96} L{wx + 80},{gy - 86} L{wx - 80},{gy - 86} Z" fill="#e8f0ff" stroke="{OL}" stroke-width="3"/>')
        a(f'<path d="M{wx - 60},{gy - 100} L{wx - 120},{gy + 120} L{wx + 120},{gy + 120} L{wx + 60},{gy - 100} Z" fill="#ffc36a" opacity=".12"/>')
    a(f'<rect x="{cx - 60}" y="{gy - 230}" width="120" height="230" fill="#24140a" stroke="{OL}" stroke-width="6"/><circle cx="{cx + 36}" cy="{gy - 110}" r="7" fill="#b08a3a"/>')
    a(f'<circle cx="{cx + 100}" cy="{gy - 210}" r="110" fill="url(#lanternGlow)" opacity=".6"/><rect x="{cx + 90}" y="{gy - 230}" width="22" height="34" rx="4" fill="#ffe6a0" stroke="{OL}" stroke-width="3"/>')
    drift(d, 1440, 40, seed=3)
    for k in range(14):   # footprints from the door, off into the trees
        t = k / 13; x = cx + 10 - t * 520 + (k % 2) * 26; y = 1500 + t * 120 - t * t * 180
        a(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(14 - t * 6)}" ry="{f(7 - t * 3)}" fill="#1e2a4a" opacity=".8"/>')
    a(f'<rect x="{cx + 380}" y="1330" width="150" height="100" fill="#5a3a1e" stroke="{OL}" stroke-width="4"/>' + ''.join(f'<circle cx="{cx + 400 + (k % 4) * 36}" cy="{1350 + (k // 4) * 32}" r="15" fill="#a87a4a" stroke="{OL}" stroke-width="2"/>' for k in range(12)) +
      f'<path d="M{cx + 370},1330 Q{cx + 455},1300 {cx + 540},1330 Z" fill="#e8f0ff" stroke="{OL}" stroke-width="3"/>')
    for k in range(7): a(f'<rect x="{60 + k * 60}" y="1580" width="16" height="140" fill="#2a1a10" stroke="{OL}" stroke-width="3"/><path d="M{56 + k * 60},1582 Q{68 + k * 60},1570 {80 + k * 60},1582" fill="#e8f0ff" stroke="{OL}" stroke-width="2"/>')
    a('<path d="M40,1620 L480,1620 M40,1680 L480,1680" stroke="#2a1a10" stroke-width="10"/>')
    drift(d, 1760, 50, seed=5)
    flakes(d, 220, 0, 1080, 0, 1920, 4, .7)
    for (x, s) in ((-40, 1), (1120, -1)):   # foreground boughs
        a(f'<path d="M{x},1300 C{x + s * 180},1340 {x + s * 280},1460 {x + s * 340},1620 L{x + s * 220},1560 L{x + s * 260},1700 L{x + s * 120},1620 L{x + s * 140},1800 L{x},1700 Z" fill="#050810" stroke="{OL}" stroke-width="4"/>')
    a('<rect width="1080" height="1920" fill="url(#vig)"/>')

# ---------------------------------------------------------------- interior: fireplace, window, beam, shelves
FIRE = (270, 1395)          # flames' base centre
CEIL = 380                  # underside of the big beam

def bg_int(d):
    a = d.a; R = d.R; defs(d)
    a('<rect width="1080" height="1920" fill="#120a06"/>')
    for k in range(9): a(f'<rect x="{k * 125 - 10}" y="0" width="128" height="310" fill="url(#plankG)" stroke="{OL}" stroke-width="4"/>')
    for x in (60, 460, 860): a(f'<path d="M{x},0 L{x + 40},0 L{x + 40},300 L{x},300 Z" fill="#2a160a" stroke="{OL}" stroke-width="4"/>')
    logs(d, 0, 1080, 380, 1440)
    a(f'<rect x="-10" y="300" width="1100" height="84" fill="url(#logG)" stroke="{OL}" stroke-width="7"/><path d="M0,322 L1080,322" stroke="#a8743e" stroke-width="4" opacity=".4"/>')   # the beam
    for k in range(8): a(f'<path d="M{80 + k * 130},384 l{R.uniform(-4, 4):.0f},{R.uniform(10, 22):.0f}" stroke="#5a341c" stroke-width="5"/>')
    for (hx, n) in ((600, 4), (980, 3)):   # dried herbs hanging from the beam
        for k in range(n):
            x = hx + k * 34; L = R.uniform(90, 150)
            a(f'<path d="M{x},384 L{x},{f(384 + L * .4)}" stroke="#8a7a5a" stroke-width="2"/><path d="M{x - 14},{f(384 + L * .4)} Q{x},{f(384 + L * 1.1)} {x + 14},{f(384 + L * .4)} Z" fill="#4a5a2a" stroke="{OL}" stroke-width="3"/>')
    # stone chimney + fireplace
    a(f'<path d="M110,384 L430,384 L450,1000 L90,1000 Z" fill="url(#stoneG)" stroke="{OL}" stroke-width="6"/>')
    a(f'<path d="M40,1060 L500,1060 L500,1440 L40,1440 Z" fill="url(#stoneG)" stroke="{OL}" stroke-width="6"/>')
    for y in range(400, 1440, 54):
        off = 30 if (y // 54) % 2 else 0
        x0, x1 = (100, 440) if y < 1000 else (40, 500)
        for x in range(x0 + off, x1, 84):
            a(f'<rect x="{x}" y="{y}" width="{min(76, x1 - x)}" height="46" rx="12" fill="#{R.choice(["5a5660", "4a4650", "6a6670", "3e3a44"])}" stroke="#16141a" stroke-width="3"/>')
    a('<path d="M150,1440 L150,1180 Q270,1060 390,1180 L390,1440 Z" fill="#050302" stroke="#16141a" stroke-width="8"/>')   # firebox
    a('<path d="M170,1440 L170,1200 Q270,1110 370,1200 L370,1440 Z" fill="#1a0a04"/>')
    a(f'<rect x="10" y="990" width="520" height="70" fill="url(#logG)" stroke="{OL}" stroke-width="6"/>')   # mantel
    # on the mantel: a deer skull (foreshadowing), candles, a little clock, a tin
    a(f'<path d="M230,990 C226,950 314,950 310,990 Z" fill="#e8e0cc" stroke="{OL}" stroke-width="4"/><path d="M252,970 l8,6 M288,970 l-8,6" stroke="#1a1410" stroke-width="5"/>')
    for s in (-1, 1): a(f'<path d="M{270 + s * 30},960 C{270 + s * 60},920 {270 + s * 70},890 {270 + s * 100},870 M{270 + s * 56},924 L{270 + s * 80},920" stroke="#c8b89a" stroke-width="7" stroke-linecap="round" fill="none"/>')
    for x in (70, 110, 450): a(f'<rect x="{x}" y="930" width="18" height="60" fill="#e8dcc0" stroke="{OL}" stroke-width="3"/><path d="M{x + 9},930 q-6,-14 0,-24 q6,10 0,24" fill="#ffcf6a"/><circle cx="{x + 9}" cy="916" r="26" fill="url(#warm)" opacity=".6"/>')
    a(f'<rect x="370" y="930" width="60" height="60" rx="8" fill="#6a4a2a" stroke="{OL}" stroke-width="4"/><circle cx="400" cy="955" r="18" fill="#e8e2d0" stroke="{OL}" stroke-width="3"/><path d="M400,955 L400,943 M400,955 L409,958" stroke="#111" stroke-width="3"/>')
    # firewood + poker
    a(f'<rect x="510" y="1300" width="130" height="140" fill="#2a160a" stroke="{OL}" stroke-width="4"/>' + ''.join(f'<circle cx="{530 + (k % 3) * 44}" cy="{1322 + (k // 3) * 40}" r="19" fill="#a87a4a" stroke="{OL}" stroke-width="3"/><circle cx="{530 + (k % 3) * 44}" cy="{1322 + (k // 3) * 40}" r="8" fill="none" stroke="#5a3a1a" stroke-width="2"/>' for k in range(9)))
    a('<path d="M500,1440 L470,1110" stroke="#1a1a1e" stroke-width="9"/><path d="M466,1110 l-16,-16" stroke="#1a1a1e" stroke-width="7"/>')
    # window (right): snowy night, frost, checked curtains
    a('<rect x="700" y="540" width="300" height="400" fill="url(#nSky)" stroke="#1a0e06" stroke-width="22"/>')
    for k in range(5): pine(d, 720 + k * 64, 940, 260, 90, '#0a1222', True, 2)
    a('<rect x="700" y="860" width="300" height="80" fill="#5a6e9a"/>')
    flakes(d, 40, 710, 990, 550, 930, 3, .8)
    frost_glass(d, 700, 540, 1000, 940)
    a('<path d="M700,540 L1000,540 L1000,940 L700,940 Z M850,540 L850,940 M700,740 L1000,740" stroke="#1a0e06" stroke-width="12" fill="none"/>')
    a('<rect x="680" y="940" width="340" height="26" fill="url(#logG)" stroke="#040406" stroke-width="4"/>')
    a('<path d="M650,500 C680,700 660,860 690,980 L740,980 C720,840 730,700 720,500 Z M1050,500 C1020,700 1040,860 1010,980 L960,980 C980,840 970,700 980,500 Z" fill="url(#checks)" stroke="#040406" stroke-width="5"/>')
    a('<rect x="640" y="488" width="420" height="16" rx="8" fill="#2a1a10" stroke="#040406" stroke-width="3"/>')
    # shelf with jars, a cross-stitch frame
    a(f'<rect x="640" y="1110" width="400" height="18" fill="#5a341c" stroke="{OL}" stroke-width="4"/>')
    for k, c in enumerate(['#a83a2a', '#c89a3a', '#4a6a3a', '#7a4a8a', '#c86a2a']):
        x = 660 + k * 74; h = 60 + (k % 2) * 24
        a(f'<rect x="{x}" y="{1110 - h}" width="54" height="{h}" rx="8" fill="{c}" opacity=".85" stroke="{OL}" stroke-width="3"/><rect x="{x - 2}" y="{1110 - h - 10}" width="58" height="12" fill="#c8b48a" stroke="{OL}" stroke-width="2"/><rect x="{x + 8}" y="{1110 - h + 10}" width="10" height="{h - 22}" fill="#fff" opacity=".25"/>')
    a(f'<rect x="560" y="560" width="110" height="130" fill="#3a2416" stroke="{OL}" stroke-width="5"/><rect x="572" y="572" width="86" height="106" fill="#e8dcc0"/><path d="M590,630 q25,-30 50,0 q-25,26 -50,0 Z" fill="#e8742a" stroke="#7a3a1a" stroke-width="2"/><path d="M615,604 l0,-12" stroke="#4a6a2a" stroke-width="4"/>')
    wood_floor(d, 1440)
    rug(d, 560, 1720, 470, 130)
    a('<rect y="1440" width="1080" height="14" fill="#000" opacity=".5"/>')
    a('<rect width="1080" height="1920" fill="url(#vig)"/>')

# ---------------------------------------------------------------- the carved door (inside), lit by a lantern from the left
def bg_door(d):
    a = d.a; R = d.R; defs(d)
    a('<rect width="1080" height="1920" fill="#0a0604"/>')
    logs(d, -40, 160, 0, 1920, 96); logs(d, 920, 1120, 0, 1920, 96)
    a(f'<rect x="140" y="-20" width="800" height="1980" fill="#1a0e06" stroke="{OL}" stroke-width="8"/>')
    for k in range(5):
        x = 160 + k * 154
        a(f'<rect x="{x}" y="-10" width="150" height="1960" fill="url(#plankG)" stroke="{OL}" stroke-width="5"/>')
        for j in range(14):
            y = R.uniform(0, 1900); a(f'<path d="M{f(x + R.uniform(14, 130))},{f(y)} q{R.uniform(-6, 6):.0f},70 {R.uniform(-4, 4):.0f},{R.uniform(120, 220):.0f}" stroke="#2a160a" stroke-width="2.5" fill="none" opacity=".7"/>')
        for j in range(3):
            if R.random() < .5: a(f'<ellipse cx="{f(x + R.uniform(30, 120))}" cy="{f(R.uniform(100, 1800))}" rx="8" ry="13" fill="#2a160a" stroke="#120804" stroke-width="2"/>')
    for y in (200, 1700):   # iron straps + nails
        a(f'<rect x="140" y="{y}" width="800" height="54" fill="#1e1e22" stroke="{OL}" stroke-width="5"/>' + ''.join(f'<circle cx="{180 + k * 90}" cy="{y + 27}" r="9" fill="#4a4a52" stroke="{OL}" stroke-width="2"/>' for k in range(9)))
        a(f'<path d="M140,{y + 8} L940,{y + 8}" stroke="#6a6a72" stroke-width="3" opacity=".5"/>')
    a(f'<rect x="760" y="900" width="200" height="40" fill="#1e1e22" stroke="{OL}" stroke-width="5"/><rect x="840" y="860" width="40" height="120" fill="#1e1e22" stroke="{OL}" stroke-width="5"/>')   # latch
    a('<rect x="140" y="1900" width="800" height="20" fill="#cfe0ff" opacity=".55"/><path d="M140,1890 L940,1890" stroke="#cfe0ff" stroke-width="4" opacity=".4"/>')   # cold light under the door
    a('<path d="M140,0 L360,0 L140,1920 Z" fill="#ffb04a" opacity=".1"/>')
    a('<rect width="1080" height="1920" fill="url(#vig)"/>')

# ---------------------------------------------------------------- the treeline (from the porch)
def bg_trees(d):
    a = d.a; R = d.R; defs(d)
    a('<rect width="1080" height="1920" fill="url(#nSky)"/>')
    a('<circle cx="300" cy="260" r="54" fill="url(#moon)" opacity=".8"/><circle cx="300" cy="260" r="260" fill="url(#moonHalo)"/>')
    for k in range(22): pine(d, k * 52 + R.uniform(-8, 8), 1120, R.uniform(380, 520), R.uniform(110, 140), '#0a1222', True, 3)
    a('<rect y="900" width="1080" height="300" fill="url(#fogN)"/>')
    for k in range(10): pine(d, k * 120 + R.uniform(-20, 20), 1240, R.uniform(700, 900), R.uniform(220, 280), '#060a14', True, 4)
    for k in range(6): a(f'<rect x="{k * 190 + R.uniform(0, 80):.0f}" y="900" width="{R.uniform(14, 26):.0f}" height="340" fill="#04060c"/>')
    drift(d, 1240, 26, seed=7)
    a('<rect y="1150" width="1080" height="200" fill="url(#fogN)" opacity=".8"/>')
    drift(d, 1500, 40, seed=9)
    for k in range(10):   # Grandma's footprints, going out
        t = k / 9; a(f'<ellipse cx="{f(540 + (k % 2) * 30 - t * 60)}" cy="{f(1880 - t * 560)}" rx="{f(22 - t * 12)}" ry="{f(10 - t * 5)}" fill="#1e2a4a" opacity=".8"/>')
    a(f'<rect x="-10" y="1700" width="1100" height="40" fill="#2a1a10" stroke="{OL}" stroke-width="5"/><path d="M-10,1696 Q540,1670 1100,1696 L1100,1706 L-10,1706 Z" fill="#e8f0ff" stroke="{OL}" stroke-width="3"/>')
    for x in (60, 1020): a(f'<rect x="{x - 20}" y="1700" width="40" height="230" fill="#2a1a10" stroke="{OL}" stroke-width="5"/>')
    flakes(d, 160, 0, 1080, 0, 1920, 4, .7)
    a('<rect width="1080" height="1920" fill="url(#vig)"/>')

# ---------------------------------------------------------------- through the window: the porch outside (frame is a separate item)
def bg_win(d):
    a = d.a; R = d.R; defs(d)
    a('<rect width="1080" height="1920" fill="url(#nSky)"/>')
    for k in range(9): pine(d, k * 130 + R.uniform(-20, 20), 1100, R.uniform(600, 760), R.uniform(200, 240), '#08101e', True, 4)
    a('<rect y="800" width="1080" height="400" fill="url(#fogN)"/>')
    drift(d, 1150, 30, seed=2)
    a(f'<rect x="-10" y="1260" width="1100" height="34" fill="#2a1a10" stroke="{OL}" stroke-width="4"/>')
    for x in range(40, 1080, 110): a(f'<rect x="{x}" y="1260" width="22" height="300" fill="#2a1a10" stroke="{OL}" stroke-width="3"/>')
    a('<path d="M-10,1256 Q540,1236 1100,1256 L1100,1266 L-10,1266 Z" fill="#e8f0ff"/>')
    flakes(d, 120, 0, 1080, 0, 1920, 4, .6)

def win_frame(d, x0=240, y0=380, x1=840, y1=1240, warm=1.0):
    """the cabin's inside wall with a window hole: logs, frame, transom bar, frost, curtains, sill with a candle."""
    a = d.a; R = d.R
    a(f'<clipPath id="wHole"><path d="M-400,-400 L1480,-400 L1480,2320 L-400,2320 Z M{x0},{y0} L{x0},{y1} L{x1},{y1} L{x1},{y0} Z" clip-rule="evenodd"/></clipPath>')
    a('<g clip-path="url(#wHole)">'); dd_logs = d.O.__len__(); logs(d, -400, 1480, -400, 2320, 110); a('</g>')
    frost_glass(d, x0, y0, x1, y1)
    a(f'<path d="M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z M{x0},{y0 + 230} L{x1},{y0 + 230}" stroke="#1a0e06" stroke-width="26" fill="none"/>')
    a(f'<path d="M{x0 - 14},{y0 - 14} L{x1 + 14},{y0 - 14} L{x1 + 14},{y1 + 14} L{x0 - 14},{y1 + 14} Z" stroke="#5a341c" stroke-width="6" fill="none"/>')
    a(f'<rect x="{x0 - 60}" y="{y1 + 10}" width="{x1 - x0 + 120}" height="54" fill="url(#logG)" stroke="{OL}" stroke-width="6"/>')
    a(f'<path d="M{x0 - 120},{y0 - 80} C{x0 - 70},{y0 + 300} {x0 - 110},{y1 - 200} {x0 - 40},{y1 + 80} L{x0 + 50},{y1 + 80} C{x0 + 10},{y1 - 200} {x0 + 30},{y0 + 300} {x0 + 10},{y0 - 80} Z" fill="url(#checks)" stroke="{OL}" stroke-width="6"/>')
    a(f'<path d="M{x1 + 120},{y0 - 80} C{x1 + 70},{y0 + 300} {x1 + 110},{y1 - 200} {x1 + 40},{y1 + 80} L{x1 - 50},{y1 + 80} C{x1 - 10},{y1 - 200} {x1 - 30},{y0 + 300} {x1 - 10},{y0 - 80} Z" fill="url(#checks)" stroke="{OL}" stroke-width="6"/>')
    a(f'<rect x="{x0 - 160}" y="{y0 - 100}" width="{x1 - x0 + 320}" height="24" rx="12" fill="#2a1a10" stroke="{OL}" stroke-width="4"/>')
    cx = x1 - 40   # candle on the sill
    a(f'<rect x="{cx - 14}" y="{y1 - 50}" width="28" height="62" fill="#e8dcc0" stroke="{OL}" stroke-width="3"/><path d="M{cx},{y1 - 52} q-8,-18 0,-32 q8,14 0,32" fill="#ffcf6a" stroke="#a85a1a" stroke-width="2"/>')
    a(f'<circle cx="{cx}" cy="{y1 - 70}" r="140" fill="url(#warm)" opacity=".5"/>')

# ---------------------------------------------------------------- close log wall (portraits, close-ups)
def bg_logs(d):
    a = d.a; defs(d)
    a('<rect width="1080" height="1920" fill="#120a06"/>'); logs(d, -40, 1120, -40, 1960, 170)
    a('<circle cx="140" cy="1500" r="900" fill="url(#fireL)"/>')
    a(f'<rect x="740" y="420" width="220" height="260" fill="#3a2416" stroke="{OL}" stroke-width="6"/><rect x="758" y="438" width="184" height="224" fill="#a88a6a"/><circle cx="850" cy="530" r="44" fill="#e8c4a0" stroke="{OL}" stroke-width="3"/><path d="M806,530 Q850,470 894,530 Q850,500 806,530 Z" fill="#c8c8cc"/><path d="M790,662 Q850,580 910,662 Z" fill="#6a4a6e"/>')
    a('<rect width="1080" height="1920" fill="url(#vig)"/>')

BGS = ['bg_ext', 'bg_int', 'bg_door', 'bg_trees', 'bg_win', 'bg_logs']
