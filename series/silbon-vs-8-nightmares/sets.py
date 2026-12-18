# Sets for "El Silbón vs 8 Nightmares" (kid episode): sugarcane corridor, mill clearing, dawn overlay, foreground cane.
import math
from lib import f, poly, blade

VX, VY = 540, 1060   # vanishing point of the cane corridor

def _stars(d, h, n=110):
    a = d.a; R = d.R
    for _ in range(n):
        a(f'<circle cx="{f(R.uniform(0, 1080))}" cy="{f(R.uniform(0, h))}" r="{R.choice([1, 1.3, 1.8, 2.2])}" fill="#fff" opacity="{f(R.uniform(.3, .95))}"/>')

def _stalk(d, x, yb, h, w, col, node, leaf, lean=0.0):
    """one sugarcane stalk: segmented cane with arching leaves."""
    a = d.a; R = d.R
    xt = x + lean * h
    a(f'<path d="{blade([(x, yb), (xt, yb - h)], [w, w * .75])}" fill="{col}" stroke="#03050a" stroke-width="{f(max(1.5, w * .14))}"/>')
    seg = max(18, w * 3.2); y = yb - seg
    while y > yb - h + seg * .5:
        k = (yb - y) / h; xx = x + lean * (yb - y)
        a(f'<path d="M{f(xx - w * .55)},{f(y)} L{f(xx + w * .55)},{f(y)}" stroke="{node}" stroke-width="{f(max(1.5, w * .22))}"/>')
        if R.random() < .45:   # leaf
            s = R.choice((-1, 1)); L = R.uniform(4, 9) * w
            ex, ey = xx + s * L, y + R.uniform(-.2, .5) * L
            cx, cy = xx + s * L * .4, y - L * .55
            a(f'<path d="M{f(xx)},{f(y)} Q{f(cx)},{f(cy)} {f(ex)},{f(ey)} Q{f(cx + s * w * .3)},{f(cy + w * 1.2)} {f(xx)},{f(y + w * .8)} Z" fill="{leaf}" stroke="#03050a" stroke-width="{f(max(1, w * .1))}"/>')
        y -= seg

def bg_cane(d):
    a = d.a; R = d.R
    a('<linearGradient id="cnSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03051a"/><stop offset=".55" stop-color="#121c4e"/><stop offset="1" stop-color="#3a3a7a"/></linearGradient>')
    a('<rect width="1080" height="1920" fill="url(#cnSky)"/>')
    _stars(d, 800)
    a('<circle cx="560" cy="430" r="520" fill="url(#moonHalo)"/><circle cx="560" cy="430" r="96" fill="url(#moon)"/>')
    for (cx, cy, r) in [(534, 404, 18), (590, 456, 13), (570, 392, 8)]: a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#b8b29c" opacity=".45"/>')
    # far mist at the vanishing point
    a(f'<ellipse cx="{VX}" cy="{VY}" rx="380" ry="120" fill="#8a96d8" opacity=".35" filter="url(#blur40)"/>')
    # dirt path converging to VP
    a('<linearGradient id="cnPath" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a5a7a"/><stop offset=".3" stop-color="#3a3446"/><stop offset="1" stop-color="#1a1418"/></linearGradient>')
    a(f'<path d="M{VX - 30},{VY} L{VX + 30},{VY} L1000,1920 L80,1920 Z" fill="url(#cnPath)"/>')
    for _ in range(160):   # ruts, stones
        k = R.uniform(0, 1) ** 1.6; y = VY + k * (1920 - VY); half = 30 + k * 430
        x = VX + R.uniform(-1, 1) * half * .9
        a(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(1.5 + k * 14)}" ry="{f(1 + k * 5)}" fill="#08060a" opacity="{f(R.uniform(.3, .7))}"/>')
    for s in (-1, 1):   # wheel ruts
        a(f'<path d="M{VX + s * 8},{VY} L{VX + s * 250},1920" stroke="#0a080c" stroke-width="14" opacity=".35"/>')
    # cane walls: rows from far (near VP, small, misty) to near (edges, big, dark)
    rows = 26
    for i in range(rows):
        k = (i + 1) / rows; k2 = k ** 1.7
        for s in (-1, 1):
            xb = VX + s * (34 + k2 * 600); yb = VY + k2 * (1920 - VY) * .92 + 10
            h = 60 + k2 * 1900; w = 3 + k2 * 34
            fogk = 1 - k
            col = f'rgb({int(40 + 50 * fogk)},{int(62 + 60 * fogk)},{int(52 + 90 * fogk)})'
            leaf = f'rgb({int(28 + 60 * fogk)},{int(56 + 70 * fogk)},{int(44 + 100 * fogk)})'
            node = f'rgb({int(18 + 40 * fogk)},{int(30 + 50 * fogk)},{int(26 + 70 * fogk)})'
            for j in range(3):
                _stalk(d, xb + s * j * w * 2.4 + R.uniform(-6, 6) * k, yb + R.uniform(-8, 8) * k, h * R.uniform(.85, 1.1), w, col, node, leaf, lean=s * R.uniform(.02, .08))
        if i % 5 == 4:
            a(f'<rect width="1080" height="1920" fill="#5a66a8" opacity=".05"/>')
    # moon rim on the right wall tops
    a(f'<path d="M{VX + 40},{VY - 60} L1080,300 L1080,360 L{VX + 40},{VY - 40} Z" fill="#c8d4ff" opacity=".05"/>')
    # ground mist along the path
    for _ in range(14):
        y = R.uniform(VY + 40, 1700); a(f'<ellipse cx="{f(R.uniform(200, 880))}" cy="{f(y)}" rx="{f(R.uniform(150, 360))}" ry="{f(R.uniform(16, 40))}" fill="#a8b4e8" opacity=".1" filter="url(#blur8)"/>')
    # a carved post on the left of the path (the rule post)
    a('<path d="M300,1560 L346,1560 L340,1240 L306,1236 Z" fill="#3a2c22" stroke="#03050a" stroke-width="5"/>')
    a('<path d="M306,1236 L340,1240 L338,1226 Z" fill="#2a2018" stroke="#03050a" stroke-width="4"/>')
    for y in (1280, 1310, 1340, 1370): a(f'<path d="M312,{y} L334,{y + 2}" stroke="#d8c8a8" stroke-width="3" opacity=".7"/>')

def fg_cane(d):
    """big blurred cane leaves at the frame edges for depth."""
    a = d.a; R = d.R
    for s, x0 in ((-1, -40), (1, 1120)):
        for j in range(7):
            yb = 1960; L = R.uniform(700, 1200); ex = x0 - s * R.uniform(260, 520); ey = yb - L
            cx = x0 - s * R.uniform(40, 200); cy = yb - L * .55; w = R.uniform(26, 50)
            a(f'<path d="M{f(x0)},{yb} Q{f(cx)},{f(cy)} {f(ex)},{f(ey)} Q{f(cx - s * w)},{f(cy + 40)} {f(x0 - s * w * 2)},{yb} Z" fill="#050c0a" stroke="#0e2a24" stroke-width="3" opacity=".96"/>')

def bg_clear(d):
    """a clearing by an old sugar mill: windmill, rusted cart, cane all round. The fight arena."""
    a = d.a; R = d.R
    HZ = 1240
    a('<linearGradient id="clSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03051a"/><stop offset=".5" stop-color="#151f56"/><stop offset=".85" stop-color="#3c3684"/><stop offset="1" stop-color="#6a4a8e"/></linearGradient>')
    a(f'<rect width="1080" height="{HZ + 20}" fill="url(#clSky)"/>')
    _stars(d, 900, 150)
    a('<circle cx="300" cy="380" r="560" fill="url(#moonHalo)"/><circle cx="300" cy="380" r="150" fill="url(#moon)"/>')
    for (cx, cy, r) in [(260, 340, 28), (340, 420, 20), (320, 320, 12), (268, 432, 14)]: a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#b8b29c" opacity=".45"/>')
    for (cx, cy, rx, o) in [(700, 600, 420, .6), (200, 760, 380, .5), (860, 860, 300, .5)]:
        a(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="40" fill="#3a3f80" opacity="{o}" filter="url(#blur8)"/>')
    # distant cane wall around the clearing
    for i in range(160):
        x = R.uniform(-20, 1100); h = R.uniform(90, 200)
        _stalk(d, x, HZ + 8, h, 4, '#1c2846', '#121a34', '#22304e', lean=R.uniform(-.06, .06))
    # windmill (water pump) on the right, half broken
    a('<path d="M820,1250 L880,700 L900,700 L960,1250 Z" fill="none" stroke="#0a0c18" stroke-width="10"/>')
    for y in (820, 940, 1060, 1180): a(f'<path d="M{f(820 + (1250 - y) * .0)},{y} L{f(960)},{y}" stroke="#0a0c18" stroke-width="6"/>')
    a('<path d="M840,1250 L878,760 M940,1250 L902,760 M846,1180 L936,1060 M934,1180 L850,1060" stroke="#0a0c18" stroke-width="6"/>')
    a('<circle cx="890" cy="690" r="18" fill="#0a0c18"/>')
    for k in range(12):
        ang = k * math.pi / 6 + .2
        if k in (3, 4, 9): continue   # broken blades
        ex, ey = 890 + math.cos(ang) * 150, 690 + math.sin(ang) * 150
        a(f'<path d="{blade([(890, 690), (ex, ey)], [8, 30])}" fill="#14162a" stroke="#05060c" stroke-width="3"/>')
    a('<path d="M890,690 L1010,670 L1030,700 L900,700 Z" fill="#14162a" stroke="#05060c" stroke-width="3"/>')   # tail vane
    # ground
    a('<linearGradient id="clGr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a4a6a"/><stop offset=".15" stop-color="#26303e"/><stop offset=".6" stop-color="#16181e"/><stop offset="1" stop-color="#08080a"/></linearGradient>')
    a(f'<rect x="0" y="{HZ}" width="1080" height="{1920 - HZ}" fill="url(#clGr)"/>')
    a(f'<ellipse cx="300" cy="{HZ + 60}" rx="460" ry="50" fill="#b0c0f0" opacity=".14" filter="url(#blur8)"/>')
    for _ in range(260):
        y = R.uniform(HZ + 10, 1920); k = (y - HZ) / (1920 - HZ)
        a(f'<ellipse cx="{f(R.uniform(0, 1080))}" cy="{f(y)}" rx="{f(2 + k * 16)}" ry="{f(1 + k * 5)}" fill="#050508" opacity="{f(R.uniform(.25, .6))}"/>')
    for _ in range(90):   # cut cane on the ground
        y = R.uniform(HZ + 30, 1900); k = (y - HZ) / (1920 - HZ); x = R.uniform(0, 1080); L = 20 + k * 120; ang = R.uniform(-.4, .4)
        a(f'<path d="M{f(x)},{f(y)} l{f(math.cos(ang) * L)},{f(math.sin(ang) * L * .3)}" stroke="#4a4a2a" stroke-width="{f(2 + k * 8)}" opacity=".55" stroke-linecap="round"/>')
    # rusted ox cart (left)
    a('<path d="M60,1270 L320,1270 L330,1320 L50,1320 Z" fill="#2a1c14" stroke="#05040a" stroke-width="5"/>')
    for x in range(70, 320, 36): a(f'<path d="M{x},1270 L{x},1210" stroke="#2a1c14" stroke-width="10"/><path d="M{x},1270 L{x},1210" stroke="#05040a" stroke-width="2"/>')
    a('<circle cx="120" cy="1330" r="52" fill="none" stroke="#1a120c" stroke-width="14"/><circle cx="120" cy="1330" r="52" fill="none" stroke="#05040a" stroke-width="3"/>')
    for k in range(8): a(f'<path d="M120,1330 l{f(math.cos(k * math.pi / 4) * 50)},{f(math.sin(k * math.pi / 4) * 50)}" stroke="#1a120c" stroke-width="6"/>')
    a('<path d="M330,1300 L470,1340" stroke="#2a1c14" stroke-width="10"/>')
    # stone mill trough (centre back)
    a('<path d="M450,1250 L640,1250 L630,1290 L460,1290 Z" fill="#3a3c4a" stroke="#05040a" stroke-width="5"/>')
    for _ in range(12): a(f'<ellipse cx="{f(R.uniform(0, 1080))}" cy="{f(R.uniform(HZ - 10, HZ + 120))}" rx="{f(R.uniform(160, 340))}" ry="{f(R.uniform(14, 28))}" fill="#b0a8e0" opacity=".12" filter="url(#blur8)"/>')

def dawn(d):
    """sunrise overlay for the clearing: warm sky, sun on the horizon, gold rim on the ground."""
    a = d.a
    a('<linearGradient id="dwSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a3a7a" stop-opacity=".0"/><stop offset=".35" stop-color="#7a5aa0" stop-opacity=".55"/><stop offset=".55" stop-color="#ff8a5a" stop-opacity=".75"/><stop offset=".66" stop-color="#ffc070" stop-opacity=".85"/><stop offset=".68" stop-color="#ffc070" stop-opacity="0"/></linearGradient>')
    a('<rect width="1080" height="1920" fill="url(#dwSky)"/>')
    a('<circle cx="620" cy="1250" r="420" fill="url(#warm)" opacity=".9"/><circle cx="620" cy="1250" r="110" fill="#ffe2a0"/><rect x="0" y="1246" width="1080" height="674" fill="#1a1010" opacity=".0"/>')
    a('<rect x="0" y="1244" width="1080" height="80" fill="#ffb060" opacity=".18" filter="url(#blur8)"/>')
