# Sets for "Freddy vs El Silbón": ranch porch (looking out over the plains), the yard (fight), Freddy's boiler room (dream),
# a low-angle sky for the hammock POV, plus foreground layers.
import math
from lib import f, poly, blade

def stars(d, h, n=120, x0=0, x1=1080):
    a = d.a; R = d.R
    for _ in range(n):
        a(f'<circle cx="{f(R.uniform(x0, x1))}" cy="{f(R.uniform(0, h))}" r="{R.choice([1, 1.3, 1.8, 2.4])}" fill="#fff" opacity="{f(R.uniform(.25, .95))}"/>')

def sky(d, hz, moon=(760, 430), mr=92, top='#02040f', mid='#111a44', low='#33305e'):
    a = d.a
    a(f'<linearGradient id="skyG{hz}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset=".6" stop-color="{mid}"/><stop offset="1" stop-color="{low}"/></linearGradient>')
    a(f'<rect width="1080" height="{hz + 40}" fill="url(#skyG{hz})"/>')
    stars(d, hz - 80)
    mx, my = moon
    a(f'<circle cx="{mx}" cy="{my}" r="{mr * 5.5}" fill="url(#moonHalo)"/><circle cx="{mx}" cy="{my}" r="{mr}" fill="url(#moon)"/>')
    for (dx, dy, r) in [(-24, -20, .2), (30, 26, .15), (8, -36, .09), (-30, 30, .1)]:
        a(f'<circle cx="{f(mx + dx)}" cy="{f(my + dy)}" r="{f(mr * r)}" fill="#b0aa94" opacity=".45"/>')
    for (cx, cy, rx) in [(300, hz - 520, 420), (820, hz - 330, 360), (160, hz - 220, 300)]:   # long thin clouds
        a(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="26" fill="#2a3266" opacity=".55" filter="url(#blur8)"/>')
        a(f'<path d="M{cx - rx},{cy + 6} Q{cx},{cy - 30} {cx + rx},{cy + 6}" stroke="#8a9ad8" stroke-width="3" opacity=".25" fill="none"/>')

def moriche(d, x, y, h, col, s=1.0):
    """moriche palm: tall straight trunk, round fan crown."""
    a = d.a; R = d.R
    a(f'<path d="M{f(x - 6 * s)},{f(y)} L{f(x - 3 * s)},{f(y - h)} L{f(x + 3 * s)},{f(y - h)} L{f(x + 6 * s)},{f(y)} Z" fill="{col}"/>')
    cy = y - h
    for k in range(16):
        ang = -math.pi * (k / 15) + R.uniform(-.06, .06); L = R.uniform(46, 64) * s
        ex, ey = x + math.cos(ang) * L, cy + math.sin(ang) * L * .9 + abs(math.cos(ang)) * 16 * s
        a(f'<path d="M{f(x)},{f(cy)} L{f(ex - 5 * s)},{f(ey)} L{f(ex + 5 * s)},{f(ey + 4 * s)} Z" fill="{col}"/>')
    for k in range(4):   # dead hanging fronds
        a(f'<path d="M{f(x - 10 * s + k * 7 * s)},{f(cy + 4 * s)} l{f(-4 * s + k * 3 * s)},{f(26 * s)} l{f(6 * s)},0 Z" fill="{col}"/>')

def horizon(d, hz, col='#070b1c', mist='#7a86c8'):
    a = d.a; R = d.R
    a(f'<path d="M0,{hz} C200,{hz - 26} 360,{hz - 10} 540,{hz - 22} C720,{hz - 34} 900,{hz - 12} 1080,{hz - 20} L1080,{hz + 20} L0,{hz + 20} Z" fill="#0c1230"/>')
    x = -20
    while x < 1100:
        if R.random() < .55: moriche(d, x, hz + 4, R.uniform(60, 130), col, R.uniform(.55, .9))
        else: a(f'<ellipse cx="{f(x)}" cy="{f(hz + 2)}" rx="{f(R.uniform(30, 70))}" ry="{f(R.uniform(12, 26))}" fill="{col}"/>')
        x += R.uniform(30, 90)
    a(f'<rect x="0" y="{hz - 40}" width="1080" height="90" fill="{mist}" opacity=".16" filter="url(#blur40)"/>')

def grass(d, y, n, h0, h1, col, tip=None, xr=(-20, 1100), w0=6, lean=0.0):
    a = d.a; R = d.R; out = []
    for _ in range(n):
        x = R.uniform(*xr); h = R.uniform(h0, h1); w = R.uniform(w0 * .6, w0 * 1.3); lx = lean * h + R.uniform(-.3, .3) * h
        out.append(f'<path d="M{f(x - w)},{f(y)} Q{f(x + lx * .3)},{f(y - h * .6)} {f(x + lx)},{f(y - h)} Q{f(x + lx * .3 + w * .4)},{f(y - h * .55)} {f(x + w)},{f(y)} Z" fill="{col}"/>')
        if tip and R.random() < .5: out.append(f'<path d="M{f(x + lx * .55)},{f(y - h * .72)} Q{f(x + lx * .8)},{f(y - h * .9)} {f(x + lx)},{f(y - h)}" stroke="{tip}" stroke-width="{f(max(1.2, w * .35))}" fill="none"/>')
    a(''.join(out))

def wood_post(d, x0, x1, y0, y1, lit=0.0):
    a = d.a; R = d.R
    gid = d.uid('post')
    a(f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#120c08"/><stop offset=".35" stop-color="{"#6a4a2c" if lit else "#3a2a1c"}"/><stop offset=".7" stop-color="#2a1c12"/><stop offset="1" stop-color="#0a0604"/></linearGradient>')
    a(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="url(#{gid})" stroke="#040302" stroke-width="5"/>')
    for k in range(int((x1 - x0) / 14)):
        xx = x0 + 8 + k * 14 + R.uniform(-3, 3)
        a(f'<path d="M{f(xx)},{y0 + 10} C{f(xx + 4)},{f(y0 + (y1 - y0) * .4)} {f(xx - 4)},{f(y0 + (y1 - y0) * .7)} {f(xx + 2)},{y1 - 10}" stroke="#000" stroke-width="2" opacity=".3" fill="none"/>')

# ---------------------------------------------------------------- 1. the porch, looking out over the plains
PZ = 1080   # horizon on the porch set
def bg_porch(d):
    a = d.a; R = d.R
    sky(d, PZ, moon=(780, 470), mr=88)
    horizon(d, PZ)
    a('<linearGradient id="plG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2440"/><stop offset=".4" stop-color="#0f1a22"/><stop offset="1" stop-color="#070b0e"/></linearGradient>')
    a(f'<rect y="{PZ + 10}" width="1080" height="700" fill="url(#plG)"/>')
    for k in range(9): grass(d, PZ + 30 + k * 48, 70, 8 + k * 4, 20 + k * 9, '#050a0e', '#2a4650' if k > 3 else None, w0=2 + k)
    # dirt track to the horizon
    a(f'<path d="M600,{PZ + 6} L620,{PZ + 6} L760,1560 L420,1560 Z" fill="#2a2630" opacity=".85"/>')
    for _ in range(70):
        k = R.random() ** 1.5; y = PZ + 10 + k * 470; x = 610 + R.uniform(-1, 1) * (10 + k * 160)
        a(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(1 + k * 9)}" ry="{f(.6 + k * 3)}" fill="#08060a" opacity=".5"/>')
    # fence line across the field (receding to the right)
    pts = [(80 + i * 70, 1300 - i * 16) for i in range(14)]
    for (x, y) in pts:
        h = 110 - (1300 - y) * .9
        a(f'<path d="M{f(x - 5)},{f(y)} L{f(x - 4)},{f(y - h)} L{f(x + 4)},{f(y - h)} L{f(x + 5)},{f(y)} Z" fill="#0a0806" stroke="#000" stroke-width="2"/>')
    for k, dy in enumerate((.35, .7)):
        a('<path d="' + 'M' + ' L'.join(f'{f(x)},{f(y - (110 - (1300 - y) * .9) * dy)}' for x, y in pts) + '" stroke="#4a4a56" stroke-width="2" fill="none" opacity=".6"/>')
    # a cow skull on the nearest post (the Llanos)
    a('<g transform="translate(82,1188) scale(.9)"><path d="M-22,-10 C-24,-30 24,-30 22,-10 L12,30 L-12,30 Z" fill="#d8d0bc" stroke="#000" stroke-width="3"/><path d="M-20,-18 C-50,-26 -60,-46 -54,-60 C-44,-40 -30,-34 -16,-30 Z M20,-18 C50,-26 60,-46 54,-60 C44,-40 30,-34 16,-30 Z" fill="#c8c0aa" stroke="#000" stroke-width="3"/><circle cx="-9" cy="-6" r="6" fill="#000"/><circle cx="9" cy="-6" r="6" fill="#000"/></g>')
    # ---- the porch frame
    # floor (planks in perspective)
    a('<linearGradient id="flG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1e16"/><stop offset="1" stop-color="#0c0806"/></linearGradient>')
    a('<path d="M0,1540 L1080,1540 L1080,1920 L0,1920 Z" fill="url(#flG)"/>')
    for k in range(-14, 15):
        a(f'<path d="M{540 + k * 26},1540 L{540 + k * 110},1920" stroke="#050302" stroke-width="3" opacity=".7"/>')
    a('<path d="M0,1540 L1080,1540" stroke="#4a3424" stroke-width="10"/><path d="M0,1552 L1080,1552" stroke="#000" stroke-width="6" opacity=".6"/>')
    # steps down in the middle
    for k in range(3):
        a(f'<rect x="{390 - k * 6}" y="{1440 + k * 34}" width="{300 + k * 12}" height="30" fill="#24180f" stroke="#050302" stroke-width="3" opacity=".9"/>')
    # railings left and right (open in the middle)
    for (x0, x1) in ((60, 360), (720, 1020)):
        a(f'<rect x="{x0}" y="1380" width="{x1 - x0}" height="20" fill="#3a2818" stroke="#050302" stroke-width="4"/>')
        a(f'<rect x="{x0}" y="1500" width="{x1 - x0}" height="16" fill="#2a1c12" stroke="#050302" stroke-width="4"/>')
        for x in range(x0 + 20, x1, 34): a(f'<rect x="{x}" y="1400" width="12" height="100" fill="#22170e" stroke="#050302" stroke-width="2"/>')
    # roof underside with rafters
    a('<path d="M0,0 L1080,0 L1080,250 L0,300 Z" fill="#0c0806"/>')
    for k in range(9):
        x = -40 + k * 145
        a(f'<path d="M{x},0 L{x + 60},0 L{x + 40},{290 - k * 5} L{x + 4},{292 - k * 5} Z" fill="#1e140c" stroke="#030201" stroke-width="3"/>')
    a('<path d="M0,280 L1080,232 L1080,280 L0,330 Z" fill="#3a2818" stroke="#040302" stroke-width="5"/>')   # fascia
    for k in range(40): a(f'<path d="M{k * 28},{302 - k * 1.2} l0,26" stroke="#000" stroke-width="3" opacity=".35"/>')
    # posts
    wood_post(d, 40, 130, 300, 1560, lit=1); wood_post(d, 960, 1040, 250, 1560)
    # hooks for the hammock + the lantern beam glow (warm side left)
    for (x, y) in ((130, 880), (960, 880)): a(f'<circle cx="{x}" cy="{y}" r="9" fill="#6a6a70" stroke="#000" stroke-width="3"/>')
    a('<rect width="1080" height="1920" fill="url(#warm)" opacity=".0"/>')
    a('<ellipse cx="220" cy="900" rx="520" ry="760" fill="#ff9a3a" opacity=".07" filter="url(#blur40)"/>')

# ---------------------------------------------------------------- 2. the yard (fight)
YZ = 1150
def bg_yard(d):
    a = d.a; R = d.R
    sky(d, YZ, moon=(820, 360), mr=70, low='#2e2a58')
    horizon(d, YZ, col='#060a18')
    a('<linearGradient id="ydG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2a3a"/><stop offset=".35" stop-color="#1e1a1e"/><stop offset="1" stop-color="#0c0a0a"/></linearGradient>')
    a(f'<rect y="{YZ + 10}" width="1080" height="800" fill="url(#ydG)"/>')
    for _ in range(260):   # stones, ruts, dry tufts
        k = R.random() ** 1.3; y = YZ + 20 + k * 760; x = R.uniform(-20, 1100)
        a(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(1.5 + k * 14)}" ry="{f(1 + k * 4)}" fill="#050405" opacity="{f(R.uniform(.25, .6))}"/>')
    for s in (-1, 1): a(f'<path d="M{540 + s * 20},{YZ + 20} C{540 + s * 120},1500 {540 + s * 260},1700 {540 + s * 380},1920" stroke="#000" stroke-width="16" opacity=".25" fill="none"/>')
    grass(d, YZ + 40, 90, 10, 26, '#0a0e12', None, w0=3)
    # corral on the right: rails receding to the horizon
    posts = [(1110 - i * 66, 1830 - i * 64) for i in range(11)]
    for (x, y) in posts:
        h = 430 * (y - YZ) / (1830 - YZ) + 24
        a(f'<path d="M{f(x - h * .05)},{f(y)} L{f(x - h * .04)},{f(y - h)} L{f(x + h * .04)},{f(y - h)} L{f(x + h * .05)},{f(y)} Z" fill="#1a120c" stroke="#030201" stroke-width="3"/>')
    for dy in (.4, .75):
        a('<path d="M' + ' L'.join(f'{f(x)},{f(y - (430 * (y - YZ) / (1830 - YZ) + 24) * dy)}' for x, y in posts) + '" stroke="#2a1c12" stroke-width="14" fill="none"/>')
        a('<path d="M' + ' L'.join(f'{f(x)},{f(y - (430 * (y - YZ) / (1830 - YZ) + 24) * dy - 5)}' for x, y in posts) + '" stroke="#5a4028" stroke-width="3" fill="none" opacity=".7"/>')
    # the house corner on the left, lantern light from the porch
    a('<path d="M0,620 L250,680 L250,1500 L0,1560 Z" fill="#1a1410" stroke="#030201" stroke-width="5"/>')
    for k in range(18): a(f'<path d="M0,{660 + k * 50} L250,{712 + k * 44}" stroke="#000" stroke-width="3" opacity=".45"/>')
    a('<path d="M-20,600 L300,660 L300,690 L-20,640 Z" fill="#2a1c12" stroke="#030201" stroke-width="5"/>')
    a('<path d="M60,880 L190,904 L190,1080 L60,1070 Z" fill="#ffb84a" stroke="#120a04" stroke-width="8"/><path d="M125,892 L125,1076 M60,976 L190,994" stroke="#120a04" stroke-width="7"/>')
    a('<ellipse cx="160" cy="1000" rx="380" ry="460" fill="#ff9a3a" opacity=".12" filter="url(#blur40)"/>')
    a('<path d="M190,1500 L520,1560 L380,1920 L0,1920 L0,1560 Z" fill="#ffae4a" opacity=".07" filter="url(#blur40)"/>')
    grass(d, 1925, 60, 80, 220, '#030506', '#1a2a2e', xr=(-40, 200), w0=12, lean=.1)
    grass(d, 1925, 60, 80, 220, '#030506', '#1a2a2e', xr=(880, 1120), w0=12, lean=-.1)

# ---------------------------------------------------------------- 3. the boiler room (dream)
BX, BY = 540, 980
def bg_boiler(d):
    a = d.a; R = d.R
    a('<rect width="1080" height="1920" fill="#070304"/>')
    a('<radialGradient id="furn" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff0b0"/><stop offset=".2" stop-color="#ff9a2a"/><stop offset=".55" stop-color="#c0300a" stop-opacity=".55"/><stop offset="1" stop-color="#500000" stop-opacity="0"/></radialGradient>')
    a(f'<ellipse cx="{BX}" cy="{BY}" rx="700" ry="900" fill="url(#furn)" opacity=".55"/>')
    # brick walls converging
    for s in (-1, 1):
        a(f'<path d="M{BX + s * 120},{BY - 260} L{540 + s * 640},-200 L{540 + s * 640},2200 L{BX + s * 120},{BY + 220} Z" fill="#1a0806"/>')
        for k in range(30):   # brick courses
            u = k / 29; ya = BY - 260 + (BY + 220 - (BY - 260)) * u; yb = -200 + 2400 * u
            a(f'<path d="M{BX + s * 120},{f(ya)} L{540 + s * 640},{f(yb)}" stroke="#000" stroke-width="{f(1 + u * 2)}" opacity=".55"/>')
        for k in range(12):
            u = (k / 11) ** 1.6; x = BX + s * (120 + u * 520)
            a(f'<path d="M{f(x)},{f(BY - 260 - u * 1000)} L{f(x)},{f(BY + 220 + u * 1100)}" stroke="#000" stroke-width="{f(1 + u * 3)}" opacity=".35"/>')
    # back wall + furnace mouth
    a(f'<rect x="{BX - 120}" y="{BY - 260}" width="240" height="480" fill="#140605"/>')
    a(f'<path d="M{BX - 80},{BY + 220} L{BX - 80},{BY - 20} C{BX - 80},{BY - 110} {BX + 80},{BY - 110} {BX + 80},{BY - 20} L{BX + 80},{BY + 220} Z" fill="#ff7a1a" stroke="#000" stroke-width="8"/>')
    a(f'<path d="M{BX - 56},{BY + 220} L{BX - 56},{BY} C{BX - 56},{BY - 70} {BX + 56},{BY - 70} {BX + 56},{BY} L{BX + 56},{BY + 220} Z" fill="#ffe08a"/>')
    for k in range(5): a(f'<path d="M{BX - 70 + k * 35},{BY + 220} L{BX - 70 + k * 35},{BY - 40}" stroke="#1a0804" stroke-width="9"/>')
    # pipes along both walls (perspective), rusted
    a('<linearGradient id="pipeG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1410"/><stop offset=".3" stop-color="#9a4a26"/><stop offset=".5" stop-color="#5a2a18"/><stop offset="1" stop-color="#140806"/></linearGradient>')
    for s in (-1, 1):
        for (u0, w) in ((.18, 46), (.3, 30), (.62, 56), (.8, 26)):
            ya, yb = BY - 260 + 480 * u0, -200 + 2400 * u0
            a(f'<path d="M{BX + s * 120},{f(ya - w * .08)} L{540 + s * 660},{f(yb - w)} L{540 + s * 660},{f(yb + w)} L{BX + s * 120},{f(ya + w * .08)} Z" fill="url(#pipeG)" stroke="#000" stroke-width="4"/>')
            for k in range(1, 6):   # flanges
                u = (k / 6) ** 1.4; x = BX + s * (120 + u * 540); yc = ya + (yb - ya) * u; ww = w * .08 + (w - w * .08) * u
                a(f'<rect x="{f(x - 4 - u * 8)}" y="{f(yc - ww * 1.25)}" width="{f(8 + u * 16)}" height="{f(ww * 2.5)}" fill="#3a1a10" stroke="#000" stroke-width="3"/>')
    # vertical pipes + valve wheels near camera
    for (x, w) in ((70, 70), (200, 34), (900, 44), (1010, 80)):
        a(f'<rect x="{x - w / 2}" y="-20" width="{w}" height="1960" fill="url(#steel)" stroke="#000" stroke-width="5"/>')
        a(f'<rect x="{x - w / 2}" y="-20" width="{w * .3}" height="1960" fill="#ff7a3a" opacity=".12"/>')
    for (x, y, r) in ((200, 760, 70), (900, 1160, 84)):
        a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#1a0a06" stroke-width="22"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#8a3a1a" stroke-width="9"/>')
        for k in range(4): a(f'<path d="M{x},{y} l{f(math.cos(k * math.pi / 2 + .4) * r)},{f(math.sin(k * math.pi / 2 + .4) * r)}" stroke="#5a2410" stroke-width="10"/>')
    # chains from the ceiling
    for (x, L) in ((330, 620), (420, 380), (700, 520), (760, 300)):
        for k in range(int(L / 22)):
            a(f'<ellipse cx="{x}" cy="{k * 22}" rx="{6 if k % 2 else 3}" ry="12" fill="none" stroke="#2a1a16" stroke-width="4"/>')
        a(f'<path d="M{x - 14},{L} C{x - 14},{L + 30} {x + 16},{L + 30} {x + 10},{L + 50}" stroke="#2a1a16" stroke-width="7" fill="none"/>')
    # grated catwalk floor
    a(f'<path d="M{BX - 90},{BY + 220} L{BX + 90},{BY + 220} L1180,1920 L-100,1920 Z" fill="#100605"/>')
    for k in range(-10, 11): a(f'<path d="M{BX + k * 9},{BY + 220} L{540 + k * 120},1920" stroke="#3a1a10" stroke-width="3" opacity=".9"/>')
    for k in range(24):
        u = (k / 23) ** 1.7; y = BY + 220 + (1920 - BY - 220) * u; hw = 90 + (640 - 90) * u
        a(f'<path d="M{f(BX - hw)},{f(y)} L{f(BX + hw)},{f(y)}" stroke="#3a1a10" stroke-width="{f(1 + u * 4)}" opacity=".9"/>')
    a(f'<path d="M{BX - 90},{BY + 220} L{BX + 90},{BY + 220} L1180,1920 L-100,1920 Z" fill="#ff4a10" opacity=".08"/>')
    # glow from below the grate + puddles
    for _ in range(14):
        x, y = R.uniform(150, 930), R.uniform(1400, 1880)
        a(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(R.uniform(40, 120))}" ry="{f(R.uniform(8, 20))}" fill="#ff5a1a" opacity="{f(R.uniform(.06, .16))}" filter="url(#blur8)"/>')
    # steam
    for _ in range(16):
        x, y = R.uniform(0, 1080), R.uniform(500, 1500)
        a(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(R.uniform(120, 300))}" ry="{f(R.uniform(40, 90))}" fill="#d8a090" opacity="{f(R.uniform(.04, .1))}" filter="url(#blur40)"/>')

def lerp(a, b, k): return a + (b - a) * k

# ---------------------------------------------------------------- 4. low angle: the sky from the hammock
def bg_sky(d):
    a = d.a
    sky(d, 1920, moon=(820, 300), mr=110, top='#02030c', mid='#0e1638', low='#262a58')
    # porch roof edge across the top-left, seen from below
    a('<path d="M-40,-40 L760,-40 L520,300 L-40,560 Z" fill="#0a0604" stroke="#000" stroke-width="6"/>')
    for k in range(7): a(f'<path d="M{-40 + k * 120},-40 L{-40 + k * 60},{560 - k * 40}" stroke="#2a1a10" stroke-width="18"/>')
    a('<path d="M760,-40 L520,300 L-40,560" stroke="#4a3220" stroke-width="16" fill="none"/>')
    a('<ellipse cx="160" cy="380" rx="300" ry="260" fill="#ff9a3a" opacity=".12" filter="url(#blur40)"/>')

def fg_hammock(d):
    """hammock edges from inside it: woven fabric curving up at both sides of the frame."""
    a = d.a
    a('<pattern id="hamP" width="60" height="60" patternUnits="userSpaceOnUse" patternTransform="rotate(20)"><rect width="60" height="60" fill="#5a1a14"/><rect y="0" width="60" height="14" fill="#c8901a"/><rect y="30" width="60" height="10" fill="#1a3a6a"/><path d="M0,0 L60,60 M60,0 L0,60" stroke="#000" stroke-width="2" opacity=".35"/></pattern>')
    a('<path d="M-60,1920 L-60,1100 C80,1250 160,1500 240,1920 Z" fill="url(#hamP)" stroke="#000" stroke-width="8"/>')
    a('<path d="M1140,1920 L1140,1000 C980,1200 880,1500 820,1920 Z" fill="url(#hamP)" stroke="#000" stroke-width="8"/>')
    a('<path d="M-60,1100 C80,1250 160,1500 240,1920 L180,1920 C110,1520 40,1300 -60,1180 Z" fill="#000" opacity=".45"/>')
    a('<path d="M1140,1000 C980,1200 880,1500 820,1920 L880,1920 C940,1520 1040,1260 1140,1080 Z" fill="#000" opacity=".45"/>')
    a('<rect width="1080" height="1920" fill="url(#vig)" opacity=".6"/>')
