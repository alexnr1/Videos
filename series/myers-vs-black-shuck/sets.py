# Sets for "Michael Myers vs Black Shuck": inside a medieval stone church in a storm (nave toward the doors, the altar end),
# Bungay 1577 from outside, and the scorched church door. Flat vector, bold outlines, cold storm light + warm candles.
import math
from lib import f, poly, blade
OL = '#040406'

def candle(d, x, y, s=1.0, glow=True):
    a = d.a
    if glow: a(f'<circle cx="{f(x)}" cy="{f(y - 60 * s)}" r="{f(260 * s)}" fill="url(#warm)" opacity=".8"/>')
    a(f'<rect x="{f(x - 9 * s)}" y="{f(y - 52 * s)}" width="{f(18 * s)}" height="{f(52 * s)}" rx="{f(3 * s)}" fill="#efe2c0" stroke="{OL}" stroke-width="{f(3 * s)}"/>')
    a(f'<path d="M{f(x)},{f(y - 52 * s)} C{f(x - 9 * s)},{f(y - 64 * s)} {f(x - 4 * s)},{f(y - 80 * s)} {f(x)},{f(y - 90 * s)} C{f(x + 4 * s)},{f(y - 80 * s)} {f(x + 9 * s)},{f(y - 64 * s)} {f(x)},{f(y - 52 * s)} Z" fill="#fff4c0"/>')

def stand_candles(d, x, y, s):
    a = d.a
    a(f'<path d="M{f(x - 6 * s)},{f(y)} L{f(x - 3 * s)},{f(y - 300 * s)} L{f(x + 3 * s)},{f(y - 300 * s)} L{f(x + 6 * s)},{f(y)} Z" fill="#2a2018" stroke="{OL}" stroke-width="{f(3 * s)}"/>')
    a(f'<path d="M{f(x - 60 * s)},{f(y)} L{f(x + 60 * s)},{f(y)} L{f(x + 30 * s)},{f(y - 20 * s)} L{f(x - 30 * s)},{f(y - 20 * s)} Z" fill="#2a2018" stroke="{OL}" stroke-width="{f(3 * s)}"/>')
    a(f'<path d="M{f(x - 70 * s)},{f(y - 300 * s)} Q{f(x)},{f(y - 340 * s)} {f(x + 70 * s)},{f(y - 300 * s)}" stroke="#3a2a1a" stroke-width="{f(8 * s)}" fill="none"/>')
    for dx in (-70, 0, 70): candle(d, x + dx * s, y - (300 if dx else 320) * s, 0.9 * s, glow=(dx == 0))

def lancet(d, x, y, w, h, lit=1.0, glass=True):
    """pointed gothic window: storm-blue glass with lead lines."""
    a = d.a; R = d.R
    pts = f'M{f(x - w / 2)},{f(y)} L{f(x - w / 2)},{f(y - h + w * 0.6)} Q{f(x - w / 2)},{f(y - h + w * 0.1)} {f(x)},{f(y - h)} Q{f(x + w / 2)},{f(y - h + w * 0.1)} {f(x + w / 2)},{f(y - h + w * 0.6)} L{f(x + w / 2)},{f(y)} Z'
    a(f'<path d="{pts}" fill="#0a0c14" stroke="{OL}" stroke-width="10"/>')
    if glass:
        a(f'<path d="{pts}" fill="url(#glassG)" opacity="{f(lit)}"/>')
        for k in range(1, 6): a(f'<path d="M{f(x - w / 2)},{f(y - h * k / 6)} L{f(x + w / 2)},{f(y - h * k / 6)}" stroke="#0a0c14" stroke-width="3" opacity=".8"/>')
        a(f'<path d="M{f(x)},{f(y)} L{f(x)},{f(y - h)}" stroke="#0a0c14" stroke-width="4"/>')
        for _ in range(int(w * h / 1400)):
            px, py = R.uniform(x - w / 2 + 6, x + w / 2 - 6), R.uniform(y - h + w * 0.5, y - 6)
            c = R.choice(['#3a6ab0', '#2a4a8a', '#7a2a4a', '#2a6a6a', '#b08a3a', '#4a3a8a'])
            a(f'<rect x="{f(px)}" y="{f(py)}" width="{f(R.uniform(8, 20))}" height="{f(R.uniform(10, 24))}" fill="{c}" opacity=".55"/>')
    a(f'<path d="{pts}" fill="none" stroke="#6a7088" stroke-width="3" opacity=".5"/>')

def defs(d):
    d.a('<linearGradient id="glassG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9ab8ff"/><stop offset=".5" stop-color="#4a6ab8"/><stop offset="1" stop-color="#1a2a5a"/></linearGradient>'
        '<linearGradient id="stoneG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1e2c"/><stop offset=".6" stop-color="#2a2e3e"/><stop offset="1" stop-color="#181a24"/></linearGradient>'
        '<linearGradient id="floorG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22242e"/><stop offset="1" stop-color="#0c0c12"/></linearGradient>'
        '<linearGradient id="woodG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a2e1a"/><stop offset="1" stop-color="#22140a"/></linearGradient>'
        '<linearGradient id="stormG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05070e"/><stop offset=".5" stop-color="#141c34"/><stop offset="1" stop-color="#2a3450"/></linearGradient>'
        '<radialGradient id="coldL" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#9ab8ff" stop-opacity=".5"/><stop offset="1" stop-color="#9ab8ff" stop-opacity="0"/></radialGradient>')

def blocks(d, x0, y0, x1, y1, bw, bh, col='#000', op=.25):
    a = d.a; R = d.R; out = []
    for j, y in enumerate(range(int(y0), int(y1), bh)):
        off = (j % 2) * bw / 2
        out.append(f'<path d="M{f(x0)},{y} L{f(x1)},{y}" stroke="{col}" stroke-width="3"/>')
        x = x0 - off
        while x < x1:
            if x > x0: out.append(f'<path d="M{f(x)},{y} L{f(x)},{y + bh}" stroke="{col}" stroke-width="3"/>')
            x += bw * R.uniform(.8, 1.2)
    a(f'<g opacity="{op}">' + ''.join(out) + '</g>')

VX, VY = 540, 1000   # nave vanishing point (the doors)

def bg_nave(d):
    """looking down the nave from the altar to the big west doors. Doors are items (they slam open)."""
    a = d.a; R = d.R; defs(d)
    a('<rect width="1080" height="1920" fill="url(#stoneG)"/>')
    # vaulted ceiling ribs converging
    for k in range(-6, 7):
        a(f'<path d="M{f(540 + k * 220)},0 Q{f(540 + k * 120)},420 {VX},{VY - 260}" stroke="#0c0e16" stroke-width="{f(14 - abs(k))}" fill="none"/>')
    # end wall with the great door arch
    a(f'<rect x="330" y="560" width="420" height="560" fill="#1c1f2c" stroke="{OL}" stroke-width="6"/>')
    blocks(d, 330, 560, 750, 1120, 54, 30, '#000', .35)
    a(f'<path d="M420,1120 L420,880 Q420,760 540,720 Q660,760 660,880 L660,1120 Z" fill="#05060a" stroke="{OL}" stroke-width="8"/>')
    a('<path d="M406,1120 L406,876 Q406,746 540,702 Q674,746 674,876 L674,1120" stroke="#3a3e50" stroke-width="8" fill="none"/>')
    lancet(d, 540, 680, 90, 110, .7)
    # side walls (perspective) with arcade + lancets
    for side in (-1, 1):
        xo = 540 + side * 540
        a(f'<path d="M{xo},0 L{540 + side * 210},560 L{540 + side * 210},1120 L{xo},1600 Z" fill="#202434" stroke="{OL}" stroke-width="6"/>')
        for i, k in enumerate([0.12, 0.3, 0.5, 0.72]):
            # window positions along the wall (bigger when nearer)
            t = 1 - k; xw = 540 + side * (210 + 330 * t ** 1.4); s = 0.35 + 0.9 * t ** 1.4
            lancet(d, xw, 760 - 330 * t ** 1.3 + 140 * s, 70 * s, 300 * s, .9)
            a(f'<path d="M{f(xw)},{f(760 - 330 * t ** 1.3 + 150 * s)} L{f(540 + side * 120)},{f(1700)} L{f(540 + side * 200)},{f(1700)} Z" fill="url(#coldL)" opacity=".35"/>')
        # columns
        for k in [0.05, 0.22, 0.42, 0.65, 0.9]:
            t = 1 - k; xc = 540 + side * (195 + 360 * t ** 1.5); w = 18 + 70 * t ** 1.5; top = 560 - 560 * t ** 1.2; bot = 1120 + 520 * t ** 1.3
            a(f'<rect x="{f(xc - w / 2)}" y="{f(top)}" width="{f(w)}" height="{f(bot - top)}" fill="#2a2e40" stroke="{OL}" stroke-width="{f(3 + 4 * t)}"/>')
            a(f'<rect x="{f(xc - w / 2 + (w * .6 if side < 0 else 0))}" y="{f(top)}" width="{f(w * .4)}" height="{f(bot - top)}" fill="#000" opacity=".35"/>')
    # floor: flagstones in perspective
    a(f'<path d="M0,1600 L330,1120 L750,1120 L1080,1600 L1080,1920 L0,1920 Z" fill="url(#floorG)"/>')
    for k in range(-8, 9): a(f'<path d="M{540 + k * 26},1120 L{540 + k * 170},1920" stroke="#000" stroke-width="3" opacity=".35"/>')
    y = 1120.0; st = 14
    while y < 1920: a(f'<path d="M0,{f(y)} L1080,{f(y)}" stroke="#000" stroke-width="3" opacity=".3"/>'); y += st; st *= 1.28
    a('<path d="M470,1120 L280,1920 L800,1920 L610,1120 Z" fill="#4a1414" opacity=".55"/>')   # red aisle runner
    a('<path d="M470,1120 L280,1920 M610,1120 L800,1920" stroke="#c09a3a" stroke-width="4" opacity=".4"/>')
    # pews both sides
    for side in (-1, 1):
        for j in range(9):
            t = j / 8; yb = 1140 + (1900 - 1140) * t ** 1.6; s = 0.18 + 1.1 * t ** 1.6
            xin = 540 + side * (60 + 230 * t ** 1.6 + 20); xout = 540 + side * (230 + 900 * t ** 1.6)
            x0, x1 = min(xin, xout), max(xin, xout)
            a(f'<rect x="{f(x0)}" y="{f(yb - 120 * s)}" width="{f(x1 - x0)}" height="{f(70 * s)}" fill="url(#woodG)" stroke="{OL}" stroke-width="{f(2 + 4 * s)}"/>')
            a(f'<rect x="{f(x0)}" y="{f(yb - 50 * s)}" width="{f(x1 - x0)}" height="{f(26 * s)}" fill="#3a2414" stroke="{OL}" stroke-width="{f(2 + 4 * s)}"/>')
            ex = xin; a(f'<path d="M{f(ex)},{f(yb)} L{f(ex)},{f(yb - 150 * s)} Q{f(ex + side * 30 * s)},{f(yb - 180 * s)} {f(ex + side * 60 * s)},{f(yb - 150 * s)} L{f(ex + side * 60 * s)},{f(yb)} Z" fill="#2a180c" stroke="{OL}" stroke-width="{f(2 + 4 * s)}"/>')
            a(f'<path d="M{f(ex + side * 4)},{f(yb - 145 * s)} L{f(ex + side * 4)},{f(yb - 10)}" stroke="#8a5a32" stroke-width="{f(1 + 3 * s)}" opacity=".6"/>')
    # candle stands near camera
    stand_candles(d, 110, 1760, 1.3); stand_candles(d, 970, 1760, 1.3)
    a('<rect width="1080" height="1920" fill="#0a1430" opacity=".18"/>')

def bg_altar(d):
    """the altar end: big stained-glass window, altar table with candles, stone steps (kid close-ups, Myers/Shuck face-off)."""
    a = d.a; R = d.R; defs(d)
    a('<rect width="1080" height="1920" fill="url(#stoneG)"/>')
    blocks(d, 0, 0, 1080, 1300, 120, 64, '#000', .3)
    for x in (150, 930):
        a(f'<rect x="{x - 70}" y="0" width="140" height="1300" fill="#262a3a" stroke="{OL}" stroke-width="8"/><rect x="{x + 20}" y="0" width="50" height="1300" fill="#000" opacity=".3"/>')
    a('<path d="M150,0 Q540,-120 930,0 L930,120 Q540,0 150,120 Z" fill="#141620" stroke="#040406" stroke-width="6"/>')
    lancet(d, 540, 1000, 440, 840, 1.0)
    for x in (430, 650): a(f'<path d="M{x},1000 L{x},300" stroke="#0a0c14" stroke-width="10"/>')
    a('<circle cx="540" cy="330" r="80" fill="none" stroke="#0a0c14" stroke-width="10"/>')
    a('<path d="M540,1000 L140,1900 L940,1900 Z" fill="url(#coldL)" opacity=".5"/>')
    # steps
    for k, (y, w) in enumerate([(1300, 1080), (1360, 1080), (1420, 1080)]):
        a(f'<rect x="0" y="{y}" width="{w}" height="60" fill="#2a2c38" stroke="{OL}" stroke-width="5"/><rect x="0" y="{y}" width="{w}" height="10" fill="#4a4e62" opacity=".7"/>')
    a(f'<rect x="0" y="1480" width="1080" height="440" fill="url(#floorG)"/>')
    for k in range(7): a(f'<path d="M0,{1520 + k * k * 12} L1080,{1520 + k * k * 12}" stroke="#000" stroke-width="3" opacity=".35"/>')
    # altar table
    a(f'<rect x="300" y="1130" width="480" height="170" fill="#3a3040" stroke="{OL}" stroke-width="7"/><rect x="280" y="1110" width="520" height="30" fill="#4a4050" stroke="{OL}" stroke-width="6"/>')
    a('<rect x="330" y="1140" width="420" height="150" fill="#5a1a1a" stroke="#c09a3a" stroke-width="4"/><path d="M540,1160 L540,1270 M500,1200 L580,1200" stroke="#c09a3a" stroke-width="10"/>')
    for x in (320, 380, 700, 760): candle(d, x, 1110, 1.2)
    stand_candles(d, 120, 1700, 1.4); stand_candles(d, 960, 1700, 1.4)
    a('<rect width="1080" height="1920" fill="#0a1430" opacity=".15"/>')

def bg_town(d):
    """Bungay, 1577: the church tower against a storm sky, cottages, rain."""
    a = d.a; R = d.R; defs(d)
    a('<rect width="1080" height="1920" fill="url(#stormG)"/>')
    for (cx, cy, rx, ry, c) in [(300, 260, 520, 140, '#1a2238'), (820, 420, 480, 120, '#202a44'), (200, 620, 420, 90, '#26304c'), (900, 760, 380, 80, '#2a3454'), (500, 120, 600, 120, '#0e1424')]:
        for k in range(6): a(f'<ellipse cx="{f(cx + R.uniform(-rx * .5, rx * .5))}" cy="{f(cy + R.uniform(-ry * .3, ry * .3))}" rx="{f(rx * R.uniform(.4, .7))}" ry="{f(ry * R.uniform(.5, .9))}" fill="{c}" opacity=".85"/>')
    a('<ellipse cx="640" cy="520" rx="300" ry="90" fill="#8aa8ff" opacity=".18" filter="url(#blur40)"/>')
    # church: nave + tall square tower with pinnacles
    a(f'<rect x="120" y="1000" width="560" height="360" fill="#141826" stroke="{OL}" stroke-width="8"/><path d="M100,1010 L400,860 L700,1010 Z" fill="#0e1018" stroke="{OL}" stroke-width="8"/>')
    for x in (200, 300, 420, 540): lancet(d, x, 1270, 50, 170, .9)
    a(f'<rect x="640" y="560" width="230" height="800" fill="#181c2c" stroke="{OL}" stroke-width="8"/>')
    blocks(d, 640, 560, 870, 1360, 46, 32, '#000', .4)
    a(f'<rect x="630" y="540" width="250" height="40" fill="#20243a" stroke="{OL}" stroke-width="6"/>')
    for x in (632, 700, 768, 836): a(f'<rect x="{x}" y="500" width="32" height="44" fill="#20243a" stroke="{OL}" stroke-width="5"/>')
    for x in (636, 846): a(f'<path d="M{x},500 L{x + 14},420 L{x + 28},500 Z" fill="#20243a" stroke="{OL}" stroke-width="5"/>')
    lancet(d, 755, 820, 70, 160, .5, False); lancet(d, 755, 1100, 60, 140, 1.0)
    a('<circle cx="755" cy="1050" r="200" fill="url(#warm)" opacity=".55"/>')
    a(f'<path d="M720,1360 L720,1260 Q755,1220 790,1260 L790,1360 Z" fill="#ffb040" stroke="{OL}" stroke-width="6"/>')
    # cottages (timber frame) and street
    for (x, w, h) in [(-20, 160, 200), (900, 200, 240)]:
        a(f'<rect x="{x}" y="{1360 - h}" width="{w}" height="{h}" fill="#2a2420" stroke="{OL}" stroke-width="7"/><path d="M{x - 20},{1360 - h} L{x + w / 2},{1360 - h - 120} L{x + w + 20},{1360 - h} Z" fill="#3a2a18" stroke="{OL}" stroke-width="7"/>')
        for k in range(3): a(f'<path d="M{x + w * k / 3 + 20},{1360 - h} L{x + w * k / 3 + 20},1360" stroke="#120c08" stroke-width="8"/>')
        a(f'<rect x="{x + w / 2 - 22}" y="{1360 - h + 50}" width="44" height="40" fill="#ffc060" stroke="{OL}" stroke-width="5"/>')
    a(f'<rect x="0" y="1360" width="1080" height="560" fill="#0c0e16"/>')
    for k in range(10): a(f'<ellipse cx="{f(R.uniform(0, 1080))}" cy="{f(R.uniform(1420, 1900))}" rx="{f(R.uniform(60, 200))}" ry="{f(R.uniform(6, 14))}" fill="#5a6a9a" opacity=".25"/>')
    a('<path d="M720,1360 L600,1920 L960,1920 L790,1360 Z" fill="#ffb040" opacity=".12"/>')
    # gravestones
    for (x, y, s) in [(120, 1520, 1.0), (300, 1600, 1.3), (880, 1580, 1.2), (500, 1500, .8)]:
        a(f'<path d="M{f(x - 40 * s)},{f(y)} L{f(x - 40 * s)},{f(y - 90 * s)} Q{f(x)},{f(y - 140 * s)} {f(x + 40 * s)},{f(y - 90 * s)} L{f(x + 40 * s)},{f(y)} Z" fill="#22263a" stroke="{OL}" stroke-width="6"/>')

def bg_door(d):
    """close-up: the old church door, iron hinges, black scorch marks burnt into the wood."""
    a = d.a; R = d.R; defs(d)
    a('<rect width="1080" height="1920" fill="#1a1e2c"/>')
    blocks(d, 0, 0, 1080, 1920, 140, 74, '#000', .35)
    a(f'<path d="M140,1920 L140,620 Q140,260 540,180 Q940,260 940,620 L940,1920 Z" fill="#2a2e40" stroke="{OL}" stroke-width="10"/>')
    a(f'<path d="M190,1920 L190,640 Q190,330 540,250 Q890,330 890,640 L890,1920 Z" fill="url(#woodG)" stroke="{OL}" stroke-width="8"/>')
    for x in range(230, 890, 66): a(f'<path d="M{x},{f(300 + abs(x - 540) ** 1.5 / 40)} L{x},1920" stroke="#140a04" stroke-width="5"/>')
    for k in range(40): x = R.uniform(200, 880); y = R.uniform(400, 1900); a(f'<path d="M{f(x)},{f(y)} l{f(R.uniform(-3, 3))},{f(R.uniform(30, 90))}" stroke="#6a4424" stroke-width="2" opacity=".5"/>')
    for y in (600, 1000, 1500):
        a(f'<path d="M200,{y} L620,{y} Q650,{y + 20} 620,{y + 40} L200,{y + 40}" fill="#1a1a1e" stroke="{OL}" stroke-width="6"/>')
        for x in range(240, 600, 70): a(f'<circle cx="{x}" cy="{y + 20}" r="8" fill="#4a4a54" stroke="{OL}" stroke-width="3"/>')
    a('<circle cx="780" cy="1150" r="44" fill="none" stroke="#2a2a30" stroke-width="16"/><circle cx="780" cy="1100" r="14" fill="#2a2a30" stroke="#040406" stroke-width="4"/>')
    a('<circle cx="540" cy="900" r="700" fill="url(#warm)" opacity=".18"/>')

def bg_doorScorch(d):
    bg_door(d); a = d.a; R = d.R
    # scorch marks: claw rakes burnt black with an ember edge
    for (x0, y0) in [(330, 820), (520, 760), (620, 1260)]:
        for k in range(4):
            x = x0 + k * 34; pts = [(x, y0), (x + 18, y0 + 120), (x + 10, y0 + 260), (x + 30, y0 + 380)]
            a(f'<path d="{blade(pts, [8, 22, 18, 4])}" fill="#050302" opacity=".92"/>')
            a(f'<path d="{blade(pts, [12, 30, 24, 6])}" fill="none" stroke="#6a2a0c" stroke-width="3" opacity=".3"/>')
    for k in range(18): a(f'<circle cx="{f(R.uniform(300, 760))}" cy="{f(R.uniform(760, 1700))}" r="{f(R.uniform(10, 40))}" fill="#000" opacity="{f(R.uniform(.2, .45))}" filter="url(#blur8)"/>')

def fg_rain(d):
    a = d.a; R = d.R; out = []
    for _ in range(420):
        x, y = R.uniform(-200, 1200), R.uniform(-100, 1920); L = R.uniform(30, 90)
        out.append(f'<path d="M{f(x)},{f(y)} l{f(-L * .25)},{f(L)}" stroke="#b8c8ff" stroke-width="{f(R.uniform(1.5, 3.5))}" opacity="{f(R.uniform(.2, .55))}"/>')
    a(''.join(out))
