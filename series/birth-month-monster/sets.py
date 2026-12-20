# Sets for "Your Birth Month Picks Your Monster": one summer camp at night (Camp Hollow Pines).
# camp (fire circle), woods, cabin, lake dock, office, road, washroom (mirror POV), old house, camp at dawn.
import math
from lib import f, poly, blade

OL = '#05040a'

def stars(d, h, n=120, x0=0, x1=1080, o=1.0):
    a = d.a; R = d.R
    for _ in range(n):
        a(f'<circle cx="{f(R.uniform(x0, x1))}" cy="{f(R.uniform(0, h))}" r="{R.choice([1, 1.3, 1.8, 2.4])}" fill="#fff" opacity="{f(R.uniform(.25, .95) * o)}"/>')

def sky(d, hz, moon=(760, 430), mr=92, top='#02040f', mid='#111a44', low='#33305e', star=1.0, clouds='#2a3266'):
    a = d.a; g = d.uid('sky')
    a(f'<linearGradient id="{g}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset=".6" stop-color="{mid}"/><stop offset="1" stop-color="{low}"/></linearGradient>')
    a(f'<rect width="1080" height="{hz + 40}" fill="url(#{g})"/>')
    if star: stars(d, hz - 80, o=star)
    if moon:
        mx, my = moon
        a(f'<circle cx="{mx}" cy="{my}" r="{mr * 5.5}" fill="url(#moonHalo)"/><circle cx="{mx}" cy="{my}" r="{mr}" fill="url(#moon)"/>')
        for (dx, dy, r) in [(-24, -20, .2), (30, 26, .15), (8, -36, .09), (-30, 30, .1)]:
            a(f'<circle cx="{f(mx + dx)}" cy="{f(my + dy)}" r="{f(mr * r)}" fill="#b0aa94" opacity=".45"/>')
    for (cx, cy, rx) in [(300, hz - 560, 420), (820, hz - 360, 360), (160, hz - 240, 300)]:
        a(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="26" fill="{clouds}" opacity=".55" filter="url(#blur8)"/>')

def pine(d, x, y, h, col, w=None, rough=1.0):
    """layered pine silhouette with a jagged outline."""
    a = d.a; R = d.R; w = w or h * .34
    pts = [(x, y - h)]
    tiers = 7
    for k in range(1, tiers + 1):
        yy = y - h + h * k / tiers * .92; ww = w * (k / tiers) ** .85
        pts.append((x + ww * (1 + R.uniform(-.12, .12) * rough), yy)); pts.append((x + ww * .55, yy - h * .03))
    pts.append((x + w * .12, y - h * .06)); pts.append((x + w * .1, y)); pts.append((x - w * .1, y)); pts.append((x - w * .12, y - h * .06))
    for k in range(tiers, 0, -1):
        yy = y - h + h * k / tiers * .92; ww = w * (k / tiers) ** .85
        pts.append((x - ww * .55, yy - h * .03)); pts.append((x - ww * (1 + R.uniform(-.12, .12) * rough), yy))
    a(f'<path d="{poly(pts)}" fill="{col}"/>')

def treeline(d, y, n, h0, h1, col, x0=-60, x1=1140, w=1.0):
    R = d.R
    for _ in range(n):
        pine(d, R.uniform(x0, x1), y + R.uniform(-6, 10), R.uniform(h0, h1), col, None if w == 1 else R.uniform(h0, h1) * .34 * w)

def grass(d, y, n, h0, h1, col, tip=None, xr=(-20, 1100), w0=6, lean=0.0):
    a = d.a; R = d.R; out = []
    for _ in range(n):
        x = R.uniform(*xr); h = R.uniform(h0, h1); w = R.uniform(w0 * .6, w0 * 1.3); lx = lean * h + R.uniform(-.3, .3) * h
        out.append(f'<path d="M{f(x - w)},{f(y)} Q{f(x + lx * .3)},{f(y - h * .6)} {f(x + lx)},{f(y - h)} Q{f(x + lx * .3 + w * .4)},{f(y - h * .55)} {f(x + w)},{f(y)} Z" fill="{col}"/>')
        if tip and R.random() < .5: out.append(f'<path d="M{f(x + lx * .55)},{f(y - h * .72)} Q{f(x + lx * .8)},{f(y - h * .9)} {f(x + lx)},{f(y - h)}" stroke="{tip}" stroke-width="{f(max(1.2, w * .35))}" fill="none"/>')
    a(''.join(out))

def planks(d, x0, y0, x1, y1, col0, col1, n, vertical=True, seam='#000', so=.45):
    a = d.a; R = d.R; g = d.uid('pl')
    a(f'<linearGradient id="{g}" x1="0" y1="0" x2="{0 if vertical else 1}" y2="{1 if vertical else 0}"><stop offset="0" stop-color="{col0}"/><stop offset="1" stop-color="{col1}"/></linearGradient>')
    a(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="url(#{g})"/>')
    for k in range(n + 1):
        if vertical:
            x = x0 + (x1 - x0) * k / n; a(f'<path d="M{f(x)},{y0} L{f(x)},{y1}" stroke="{seam}" stroke-width="4" opacity="{so}"/>')
            for _ in range(3):
                yy = R.uniform(y0, y1); a(f'<path d="M{f(x + 8)},{f(yy)} q{f((x1 - x0) / n * .4)},{f(R.uniform(-30, 30))} {f((x1 - x0) / n * .8)},0" stroke="#000" stroke-width="2" opacity=".18" fill="none"/>')
        else:
            y = y0 + (y1 - y0) * k / n; a(f'<path d="M{x0},{f(y)} L{x1},{f(y)}" stroke="{seam}" stroke-width="4" opacity="{so}"/>')

def light_pool(d, cx, cy, rx, ry, col, o):
    g = d.uid('lp')
    d.a(f'<radialGradient id="{g}"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>')
    d.a(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#{g})"/>')

def cabin_ext(d, x, y, w, h, lit=True, s=1.0, wall='#2a2230', roof='#120e16'):
    """small log cabin seen from the front, ground at y."""
    a = d.a
    a(f'<path d="{poly([(x - w * .58, y - h * .62), (x, y - h * 1.08), (x + w * .58, y - h * .62)])}" fill="{roof}" stroke="{OL}" stroke-width="{f(5 * s)}"/>')
    a(f'<rect x="{f(x - w / 2)}" y="{f(y - h * .64)}" width="{f(w)}" height="{f(h * .64)}" fill="{wall}" stroke="{OL}" stroke-width="{f(5 * s)}"/>')
    for k in range(1, 6): a(f'<path d="M{f(x - w / 2)},{f(y - h * .64 + h * .64 * k / 6)} L{f(x + w / 2)},{f(y - h * .64 + h * .64 * k / 6)}" stroke="#000" stroke-width="{f(3 * s)}" opacity=".45"/>')
    wc = '#ffcf6a' if lit else '#1a2236'
    for dx in (-.26, .26):
        a(f'<rect x="{f(x + w * dx - w * .1)}" y="{f(y - h * .5)}" width="{f(w * .2)}" height="{f(h * .2)}" fill="{wc}" stroke="{OL}" stroke-width="{f(4 * s)}"/>')
        a(f'<path d="M{f(x + w * dx)},{f(y - h * .5)} L{f(x + w * dx)},{f(y - h * .3)} M{f(x + w * dx - w * .1)},{f(y - h * .4)} L{f(x + w * dx + w * .1)},{f(y - h * .4)}" stroke="{OL}" stroke-width="{f(3 * s)}"/>')
        if lit: light_pool(d, f(x + w * dx), f(y - h * .4), f(w * .4), f(h * .3), '#ffb84a', .35)
    a(f'<rect x="{f(x - w * .09)}" y="{f(y - h * .4)}" width="{f(w * .18)}" height="{f(h * .4)}" fill="#120c0a" stroke="{OL}" stroke-width="{f(4 * s)}"/>')
    a(f'<path d="M{f(x - w * .6)},{f(y - h * .62)} L{f(x)},{f(y - h * 1.08)} L{f(x + w * .6)},{f(y - h * .62)}" stroke="#8a9ad8" stroke-width="{f(3 * s)}" opacity=".35" fill="none"/>')

def ground(d, y0, top='#141a2a', bot='#06080c'):
    g = d.uid('gr')
    d.a(f'<linearGradient id="{g}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient>')
    d.a(f'<rect y="{y0}" width="1080" height="{1920 - y0}" fill="url(#{g})"/>')

def log_seat(d, x, y, w, rot=0):
    a = d.a
    a(f'<g transform="translate({f(x)},{f(y)}) rotate({rot})"><rect x="{f(-w / 2)}" y="-30" width="{f(w)}" height="60" rx="28" fill="#3a2618" stroke="{OL}" stroke-width="5"/>'
      f'<path d="M{f(-w / 2 + 20)},-12 L{f(w / 2 - 30)},-14 M{f(-w / 2 + 40)},10 L{f(w / 2 - 20)},8" stroke="#000" stroke-width="3" opacity=".4"/>'
      f'<path d="M{f(-w / 2 + 16)},-26 L{f(w / 2 - 16)},-26" stroke="#c87a3a" stroke-width="4" opacity=".55"/>'
      f'<ellipse cx="{f(w / 2 - 6)}" cy="0" rx="22" ry="28" fill="#8a6440" stroke="{OL}" stroke-width="4"/><ellipse cx="{f(w / 2 - 6)}" cy="0" rx="10" ry="14" fill="none" stroke="#5a3a20" stroke-width="3"/></g>')

# ---------------------------------------------------------------- 1. the camp fire circle (night), 9. the same at dawn
def _camp(d, dawn=False):
    a = d.a; R = d.R; HZ = 900
    if dawn:
        sky(d, HZ, moon=None, top='#1a2450', mid='#a8506a', low='#ffb070', star=.15, clouds='#d87a7a')
        light_pool(d, 760, HZ, 520, 260, '#ffd890', .8)
        a(f'<circle cx="760" cy="{HZ - 10}" r="70" fill="#ffe8b0"/>')
    else:
        sky(d, HZ, moon=(790, 360), mr=84)
    tl = ('#3a2a48', '#24203a', '#120e1c') if dawn else ('#16204a', '#0c1230', '#05070f')
    a(f'<rect x="560" y="{HZ - 30}" width="520" height="60" fill="{"#e8a080" if dawn else "#5a6aa8"}" opacity=".5"/>')   # lake glint behind the trees
    treeline(d, HZ, 40, 120, 220, tl[0])
    treeline(d, HZ + 30, 28, 170, 300, tl[1])
    ground(d, HZ + 20, '#3a3040' if dawn else '#121828', '#1a1410' if dawn else '#05070a')
    # cabins left, the office right
    cabin_ext(d, 170, HZ + 140, 260, 300, lit=not dawn, wall='#4a3a3a' if dawn else '#2a2230')
    cabin_ext(d, 420, HZ + 90, 170, 200, lit=not dawn, wall='#4a3a3a' if dawn else '#262030')
    cabin_ext(d, 920, HZ + 120, 220, 250, lit=False, wall='#4a3a3a' if dawn else '#242030')
    treeline(d, HZ + 160, 6, 260, 380, tl[2], x0=-80, x1=60); treeline(d, HZ + 160, 6, 260, 380, tl[2], x0=1020, x1=1160)
    # camp sign on two posts
    a(f'<g transform="translate(700,{HZ + 210})"><rect x="-150" y="-10" width="16" height="190" fill="#2a1a10" stroke="{OL}" stroke-width="4"/><rect x="134" y="-10" width="16" height="190" fill="#2a1a10" stroke="{OL}" stroke-width="4"/>'
      f'<rect x="-170" y="-70" width="340" height="80" rx="8" fill="#5a3a22" stroke="{OL}" stroke-width="5"/>'
      f'<text x="0" y="-18" text-anchor="middle" font-family="Anton" font-size="40" fill="#e8d0a0" letter-spacing="3">CAMP HOLLOW PINES</text></g>')
    # dirt clearing + stones ring + logs
    a(f'<ellipse cx="540" cy="1470" rx="620" ry="260" fill="{"#5a4436" if dawn else "#241c18"}"/>')
    if not dawn: light_pool(d, 540, 1430, 620, 380, '#ff9a3a', .55)
    for k in range(14):
        an = k / 14 * 2 * math.pi; x, y = 540 + math.cos(an) * 120, 1440 + math.sin(an) * 44
        a(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="26" ry="16" fill="#5a5660" stroke="{OL}" stroke-width="4"/>')
    a('<ellipse cx="540" cy="1440" rx="100" ry="30" fill="#0a0604"/>')
    if dawn:   # dead embers, thin smoke
        for k in range(5): a(f'<path d="M{500 + k * 20},1436 l{40 - k * 14},-14" stroke="#2a1a10" stroke-width="12" stroke-linecap="round"/>')
        a('<path d="M540,1420 C520,1340 570,1290 540,1200 C520,1140 560,1100 540,1040" stroke="#c8b8c8" stroke-width="16" fill="none" opacity=".35" filter="url(#blur8)"/>')
    log_seat(d, 230, 1380, 260, -8); log_seat(d, 850, 1380, 260, 8)
    grass(d, 1210, 90, 10, 34, '#0a0c12' if not dawn else '#3a3428', xr=(-20, 300)); grass(d, 1210, 90, 10, 34, '#0a0c12' if not dawn else '#3a3428', xr=(780, 1100))
    grass(d, 1920, 60, 40, 110, '#030406' if not dawn else '#2a2018', w0=8)

def bg_camp(d): _camp(d, False)
def bg_dawn(d): _camp(d, True)

# ---------------------------------------------------------------- 2. the woods: a path between trunks
def bg_woods(d):
    a = d.a; R = d.R; VY = 1000
    sky(d, 1000, moon=(600, 300), mr=70, star=.6)
    for (n, h0, h1, col, o) in [(40, 300, 500, '#141c3a', .9), (30, 500, 800, '#0c1228', 1)]:
        for _ in range(n): pine(d, R.uniform(-60, 1140), VY + R.uniform(0, 30), R.uniform(h0, h1), col)
    a(f'<rect y="{VY - 120}" width="1080" height="220" fill="#7a8ac8" opacity=".18" filter="url(#blur40)"/>')
    ground(d, VY + 20, '#141a2c', '#040508')
    a(f'<path d="M520,{VY + 20} L560,{VY + 20} L820,1920 L260,1920 Z" fill="#2a2a38" opacity=".8"/>')   # path
    for _ in range(140):
        k = R.random() ** 1.4; y = VY + 30 + k * 890; x = 540 + R.uniform(-1, 1) * (20 + k * 280)
        a(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(2 + k * 12)}" ry="{f(1 + k * 4)}" fill="#05060a" opacity=".5"/>')
    # trunks: far (pale, foggy) to near (black, huge)
    for (n, wmin, wmax, col, ybase, o) in [(10, 14, 26, '#2a3256', 1100, .9), (8, 30, 50, '#161a30', 1250, 1), (5, 70, 110, '#0a0c16', 1500, 1)]:
        for _ in range(n):
            x = R.choice([R.uniform(-40, 380), R.uniform(700, 1120)]); w = R.uniform(wmin, wmax)
            a(f'<path d="M{f(x - w / 2)},{ybase} L{f(x - w * .4)},-20 L{f(x + w * .4)},-20 L{f(x + w / 2)},{ybase} Z" fill="{col}" opacity="{o}"/>')
            a(f'<path d="M{f(x + w * .25)},{ybase} L{f(x + w * .2)},-20" stroke="#6a7ab8" stroke-width="{f(w * .12)}" opacity=".22"/>')
            for b in range(3):
                by = R.uniform(100, ybase - 300); bd = R.choice([-1, 1])
                a(f'<path d="M{f(x)},{f(by)} L{f(x + bd * w * 3)},{f(by - w * 1.4)}" stroke="{col}" stroke-width="{f(w * .18)}"/>')
    # moon shafts
    for (x, w) in [(470, 90), (610, 60), (380, 40)]:
        a(f'<path d="M{x},-20 L{x + w},-20 L{x + w * 3},{VY + 200} L{x + w},{VY + 200} Z" fill="#b0c0ff" opacity=".08"/>')
    a('<rect y="1100" width="1080" height="300" fill="#8a96c8" opacity=".14" filter="url(#blur40)"/>')
    # near trunks framing the shot
    for (x, w) in [(-30, 190), (1000, 220)]:
        a(f'<path d="M{x - w / 2},1940 L{x - w * .42},-20 L{x + w * .42},-20 L{x + w / 2},1940 Z" fill="#05060c" stroke="{OL}" stroke-width="5"/>')
        a(f'<path d="M{x + (w * .3 if x < 500 else -w * .3)},1940 L{x + (w * .25 if x < 500 else -w * .25)},-20" stroke="#4a5a98" stroke-width="10" opacity=".3"/>')
    grass(d, 1920, 70, 50, 140, '#020305', w0=9)

# ---------------------------------------------------------------- 3. cabin interior: bunk bed right, window left, plank walls
def bg_cabin(d):
    a = d.a; R = d.R
    planks(d, 0, 0, 1080, 1480, '#3a2a24', '#1c1412', 9)
    # window (moon + pines outside)
    a('<clipPath id="cabWin"><rect x="90" y="430" width="360" height="420"/></clipPath><g clip-path="url(#cabWin)">')
    a('<rect x="90" y="430" width="360" height="420" fill="#16204a"/>'); a('<circle cx="330" cy="530" r="160" fill="url(#moonHalo)"/><circle cx="330" cy="530" r="44" fill="url(#moon)"/>')
    for _ in range(9): pine(d, R.uniform(80, 460), 860, R.uniform(140, 260), '#070a18')
    a('</g>')
    a(f'<rect x="90" y="430" width="360" height="420" fill="none" stroke="#2a1a12" stroke-width="22"/><path d="M270,430 L270,850 M90,640 L450,640" stroke="#2a1a12" stroke-width="14"/>')
    a(f'<rect x="78" y="850" width="384" height="26" fill="#3a2618" stroke="{OL}" stroke-width="4"/>')
    a('<path d="M90,430 L450,430 L700,1480 L90,1480 Z" fill="#9ab0ff" opacity=".07"/>')   # moonlight spill
    # shelf + camp pennant + lantern hook
    a(f'<rect x="520" y="360" width="300" height="20" fill="#3a2618" stroke="{OL}" stroke-width="4"/>')
    for k, c in enumerate(['#6a2a2a', '#2a4a6a', '#5a5a2a']): a(f'<rect x="{540 + k * 50}" y="{300 - k * 6}" width="40" height="{60 + k * 6}" fill="{c}" stroke="{OL}" stroke-width="3"/>')
    a(f'<path d="M560,200 L800,230 L560,290 Z" fill="#8a2a22" stroke="{OL}" stroke-width="4"/><text x="600" y="258" font-family="Anton" font-size="30" fill="#e8d0a0">HOLLOW PINES</text>')
    # floor
    a('<linearGradient id="cabFl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1c14"/><stop offset="1" stop-color="#0c0806"/></linearGradient>')
    a('<rect y="1480" width="1080" height="440" fill="url(#cabFl)"/>')
    for k in range(-6, 16): a(f'<path d="M{540 + k * 70},1480 L{540 + k * 190},1920" stroke="#000" stroke-width="4" opacity=".4"/>')
    a('<ellipse cx="420" cy="1690" rx="330" ry="110" fill="#5a2a2a" stroke="#000" stroke-width="5" opacity=".85"/><ellipse cx="420" cy="1690" rx="270" ry="80" fill="none" stroke="#c8a060" stroke-width="6" opacity=".5"/>')
    # bunk bed (right): posts, two mattresses, ladder
    for x in (600, 1050):
        a(f'<rect x="{x - 18}" y="560" width="36" height="1000" fill="#4a3020" stroke="{OL}" stroke-width="5"/>')
    for (y, blank) in [(880, '#3a4a6a'), (1340, '#4a3a5a')]:
        a(f'<rect x="590" y="{y}" width="470" height="40" fill="#5a3a22" stroke="{OL}" stroke-width="5"/>')
        a(f'<path d="M600,{y} C600,{y - 70} 1050,{y - 70} 1050,{y} Z" fill="{blank}" stroke="{OL}" stroke-width="5"/>')
        a(f'<path d="M620,{y - 30} C760,{y - 50} 900,{y - 20} 1040,{y - 40}" stroke="#000" stroke-width="4" opacity=".35" fill="none"/>')
        a(f'<path d="M930,{y - 54} C960,{y - 90} 1040,{y - 80} 1040,{y - 46} Z" fill="#d8d0c0" stroke="{OL}" stroke-width="4"/>')   # pillow
    for k in range(5): a(f'<rect x="560" y="{620 + k * 160}" width="60" height="14" fill="#5a3a22" stroke="{OL}" stroke-width="3"/>')
    a(f'<rect x="548" y="600" width="14" height="760" fill="#4a3020" stroke="{OL}" stroke-width="3"/>')
    a('<rect width="1080" height="1920" fill="url(#redVig)" opacity=".0"/>')

# ---------------------------------------------------------------- 4. the lake dock
LZ = 820
def bg_lake(d):
    a = d.a; R = d.R
    sky(d, LZ, moon=(560, 380), mr=96)
    treeline(d, LZ, 36, 90, 180, '#0e1430'); treeline(d, LZ + 10, 20, 60, 120, '#080c1e')
    a('<linearGradient id="lkG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2450"/><stop offset=".4" stop-color="#0c1430"/><stop offset="1" stop-color="#03050c"/></linearGradient>')
    a(f'<rect y="{LZ}" width="1080" height="{1920 - LZ}" fill="url(#lkG)"/>')
    for k in range(60):   # moon path
        y = LZ + 10 + (k / 60) ** 1.6 * 1080; w = 20 + (y - LZ) * .35 * R.uniform(.4, 1)
        a(f'<path d="M{f(560 - w / 2 + R.uniform(-20, 20))},{f(y)} l{f(w)},0" stroke="#e8ecff" stroke-width="{f(2 + (y - LZ) / 200)}" opacity="{f(R.uniform(.25, .7))}"/>')
    for k in range(40):
        y = LZ + 20 + R.random() ** 1.5 * 1000; x = R.uniform(0, 1080)
        a(f'<path d="M{f(x)},{f(y)} q30,-6 60,0" stroke="#6a7ab8" stroke-width="2" opacity=".35" fill="none"/>')
    a(f'<rect y="{LZ - 30}" width="1080" height="80" fill="#9aa8e0" opacity=".18" filter="url(#blur40)"/>')
    # dock from bottom-left receding to the end at (600, 1180)
    near = [(160, 1920), (900, 1920)]; far = [(470, 1180), (690, 1180)]
    a(f'<path d="{poly([near[0], far[0], far[1], near[1]])}" fill="#4a3a2c" stroke="{OL}" stroke-width="6"/>')
    for k in range(26):
        q = (k / 26) ** 1.8; y = 1180 + q * 740; xl = 470 + (160 - 470) * q; xr = 690 + (900 - 690) * q
        a(f'<path d="M{f(xl)},{f(y)} L{f(xr)},{f(y)}" stroke="#1a120c" stroke-width="{f(2 + q * 6)}"/>')
    a(f'<path d="{poly([far[0], far[1], (690, 1210), (470, 1210)])}" fill="#2a1e16" stroke="{OL}" stroke-width="4"/>')
    for (x, y, h, w) in [(470, 1180, 120, 14), (690, 1180, 120, 14), (330, 1520, 260, 30), (790, 1520, 260, 30)]:
        a(f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="{h}" fill="#2a1e16" stroke="{OL}" stroke-width="4"/>')
    a('<path d="M470,1180 L160,1920 M690,1180 L900,1920" stroke="#c8a070" stroke-width="4" opacity=".35"/>')
    # canoe tied up + reeds
    a(f'<path d="M760,1700 C860,1760 1020,1760 1080,1720 L1080,1780 C1000,1820 860,1810 780,1760 Z" fill="#8a2a22" stroke="{OL}" stroke-width="5"/>')
    grass(d, 1920, 40, 80, 220, '#020306', xr=(-20, 180), w0=6); grass(d, 1920, 30, 80, 200, '#020306', xr=(950, 1100), w0=6)
    a('<rect width="1080" height="1920" fill="url(#redVig)" opacity="0"/>')

# ---------------------------------------------------------------- 5. the camp office: desk, phone, door ajar
def bg_office(d):
    a = d.a; R = d.R
    planks(d, 0, 0, 1080, 1380, '#3a3226', '#141210', 8)
    a('<rect y="1050" width="1080" height="20" fill="#2a1a10"/>')   # chair rail
    # window with blinds (left)
    a('<rect x="70" y="380" width="330" height="460" fill="#1a2450" stroke="#2a1a10" stroke-width="18"/><circle cx="250" cy="520" r="120" fill="url(#moonHalo)"/>')
    for k in range(14): a(f'<rect x="80" y="{390 + k * 32}" width="310" height="16" fill="#8a8878" opacity=".75"/>')
    a('<path d="M80,390 L400,390 L620,1380 L120,1380 Z" fill="#a0b4ff" opacity=".06"/>')
    # notice board
    a(f'<rect x="440" y="300" width="300" height="230" fill="#6a4a2c" stroke="{OL}" stroke-width="6"/>')
    for (x, y, w, h, c) in [(460, 320, 110, 80, '#e8e0c8'), (590, 330, 120, 90, '#e8d070'), (470, 420, 90, 90, '#c8e0f0'), (580, 440, 130, 70, '#e8e0c8')]:
        a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="#2a2a2a" stroke-width="2" transform="rotate({R.uniform(-4, 4):.1f} {x + w / 2} {y + h / 2})"/><circle cx="{x + w / 2}" cy="{y + 8}" r="6" fill="#c81a1a"/>')
    a('<text x="470" y="368" font-family="Anton" font-size="26" fill="#2a2a2a">RULES</text>')
    # door (right) ajar with black gap
    a(f'<rect x="760" y="560" width="270" height="830" fill="#1a1210" stroke="{OL}" stroke-width="8"/>')
    a(f'<rect x="770" y="570" width="80" height="810" fill="#020203"/>')
    a(f'<path d="M850,570 L1022,560 L1022,1390 L850,1380 Z" fill="#4a3222" stroke="{OL}" stroke-width="6"/>')
    for (y0, y1) in [(620, 900), (960, 1330)]: a(f'<rect x="880" y="{y0}" width="110" height="{y1 - y0}" fill="none" stroke="#000" stroke-width="5" opacity=".4"/>')
    a('<circle cx="868" cy="1000" r="12" fill="#c8a050" stroke="#000" stroke-width="3"/>')
    # floor
    a('<rect y="1380" width="1080" height="540" fill="#120c08"/>')
    for k in range(-6, 16): a(f'<path d="M{540 + k * 70},1380 L{540 + k * 200},1920" stroke="#000" stroke-width="4" opacity=".45"/>')
    # desk (front), lamp
    light_pool(d, 300, 1180, 380, 260, '#ffc46a', .45)
    a(f'<path d="M20,1270 L700,1270 L740,1330 L-20,1330 Z" fill="#6a4426" stroke="{OL}" stroke-width="6"/>')
    a(f'<rect x="0" y="1330" width="740" height="420" fill="#3a2416" stroke="{OL}" stroke-width="6"/>')
    for (y0, y1) in [(1360, 1520), (1540, 1720)]: a(f'<rect x="440" y="{y0}" width="260" height="{y1 - y0}" fill="#4a2e1a" stroke="{OL}" stroke-width="4"/><rect x="545" y="{(y0 + y1) // 2 - 6}" width="50" height="12" rx="6" fill="#c8a050"/>')
    a(f'<path d="M130,1270 L150,1080 L120,1060" stroke="#1a1a1a" stroke-width="12" fill="none"/><path d="M60,1080 L200,1080 L170,1010 L90,1010 Z" fill="#2a5a3a" stroke="{OL}" stroke-width="5"/><rect x="90" y="1262" width="90" height="14" fill="#1a1a1a"/>')
    a('<path d="M60,1080 L200,1080 L320,1270 L-40,1270 Z" fill="#ffd890" opacity=".22"/>')
    # rotary phone base (handset is an item)
    a(f'<path d="M330,1270 L360,1190 L520,1190 L550,1270 Z" fill="#1a1a1e" stroke="{OL}" stroke-width="5"/><circle cx="440" cy="1232" r="34" fill="#e8e0d0" stroke="{OL}" stroke-width="4"/><circle cx="440" cy="1232" r="12" fill="#1a1a1e"/>')
    a(f'<path d="M360,1190 L380,1170 L500,1170 L520,1190" fill="none" stroke="{OL}" stroke-width="5"/>')
    for k in range(3): a(f'<rect x="{40 + k * 14}" y="{1230 - k * 18}" width="200" height="16" fill="{["#c8c0a0", "#a8b8c8", "#d8c8a0"][k]}" stroke="#000" stroke-width="2"/>')

# ---------------------------------------------------------------- 6. the camp road: street lamp, fence
RZ = 1060
def bg_road(d):
    a = d.a; R = d.R
    sky(d, RZ, moon=(820, 320), mr=70)
    treeline(d, RZ, 38, 140, 260, '#10183a'); treeline(d, RZ + 20, 18, 220, 360, '#080c20', x0=-80, x1=320); treeline(d, RZ + 20, 18, 220, 360, '#080c20', x0=760, x1=1160)
    a(f'<rect y="{RZ - 80}" width="1080" height="200" fill="#8a96d0" opacity=".2" filter="url(#blur40)"/>')
    ground(d, RZ, '#161c2c', '#05060a')
    a(f'<path d="M520,{RZ} L560,{RZ} L1000,1920 L80,1920 Z" fill="#2c2a32"/>')
    for k in range(10):
        q = (k / 10) ** 1.7; y = RZ + 20 + q * 860; a(f'<path d="M{f(540 - 2 - q * 4)},{f(y)} l0,{f(10 + q * 50)}" stroke="#8a8a70" stroke-width="{f(3 + q * 10)}" opacity=".4"/>')
    for _ in range(120):
        k = R.random() ** 1.4; y = RZ + 10 + k * 900; x = 540 + R.uniform(-1, 1) * (20 + k * 460)
        a(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(2 + k * 10)}" ry="{f(1 + k * 3)}" fill="#06060a" opacity=".5"/>')
    # rail fence on the right, receding
    for i in range(12):
        q = (i / 11) ** 1.6; x = 1060 - q * 480; y = 1700 - q * 620; h = 200 - q * 170
        a(f'<rect x="{f(x - 8 + q * 5)}" y="{f(y - h)}" width="{f(16 - q * 10)}" height="{f(h)}" fill="#2a1e16" stroke="{OL}" stroke-width="{f(4 - q * 2)}"/>')
    a('<path d="M1060,1550 L580,1020 M1060,1620 L580,1050" stroke="#3a2a1c" stroke-width="10"/>')
    # street lamp left
    light_pool(d, 300, 1520, 360, 120, '#ffd88a', .5)
    a('<path d="M300,560 L300,1530" stroke="#141418" stroke-width="22"/><path d="M300,560 C300,500 380,480 420,520" stroke="#141418" stroke-width="16" fill="none"/>')
    a(f'<path d="M390,515 L450,515 L470,560 L370,560 Z" fill="#2a2a30" stroke="{OL}" stroke-width="4"/><ellipse cx="420" cy="565" rx="40" ry="10" fill="#fff4c8"/>')
    a('<path d="M380,566 L460,566 L620,1530 L180,1530 Z" fill="#ffe6a0" opacity=".12"/>')
    light_pool(d, 420, 570, 160, 120, '#ffe6a0', .6)
    a('<rect x="276" y="1500" width="48" height="40" fill="#141418"/>')
    grass(d, 1920, 60, 40, 120, '#030406', w0=8)

# ---------------------------------------------------------------- 7. the washroom seen FROM the mirror (the kid faces us)
def bg_wash(d):
    a = d.a; R = d.R
    a('<rect width="1080" height="1920" fill="#1a2224"/>')
    for r in range(30):
        for c in range(12):
            x, y = c * 92, r * 64
            a(f'<rect x="{x + 2}" y="{y + 2}" width="88" height="60" fill="{"#2a3634" if (r + c) % 2 else "#24302e"}" stroke="#0c1212" stroke-width="4"/>')
    # back wall stalls (behind the kid)
    for k, x in enumerate([60, 330, 600]):
        a(f'<rect x="{x}" y="700" width="250" height="900" fill="#3a4a46" stroke="{OL}" stroke-width="6"/><rect x="{x + 200}" y="1120" width="16" height="50" fill="#1a1a1a"/>')
        a(f'<rect x="{x - 10}" y="680" width="20" height="940" fill="#2a3432" stroke="{OL}" stroke-width="4"/>')
    a(f'<rect x="860" y="680" width="20" height="940" fill="#2a3432" stroke="{OL}" stroke-width="4"/>')
    a('<rect x="330" y="700" width="250" height="900" fill="#000" opacity=".25"/>')
    # flickery ceiling light
    a('<rect x="380" y="120" width="320" height="40" rx="10" fill="#e8f0e0" stroke="#000" stroke-width="5"/>')
    light_pool(d, 540, 160, 520, 240, '#e0ffe8', .25)
    a('<rect y="1600" width="1080" height="320" fill="#141a1a"/>')
    for k in range(14): a(f'<path d="M{k * 90},1600 L{k * 90 - 120},1920" stroke="#000" stroke-width="4" opacity=".4"/>')
    a('<rect width="1080" height="1920" fill="#0a1410" opacity=".35"/>')

def fg_mirror(d):
    """the mirror frame + sink counter we look out through."""
    a = d.a; R = d.R
    a('<defs><mask id="mirM"><rect width="1080" height="1920" fill="#fff"/><rect x="70" y="140" width="940" height="1460" rx="30" fill="#000"/></mask></defs>')
    a('<rect width="1080" height="1920" fill="#0c0e10" mask="url(#mirM)"/>')
    a(f'<rect x="70" y="140" width="940" height="1460" rx="30" fill="none" stroke="#8a8a80" stroke-width="26"/><rect x="58" y="128" width="964" height="1484" rx="40" fill="none" stroke="{OL}" stroke-width="8"/>')
    for k in range(5): a(f'<path d="M{R.uniform(120, 960):.0f},{R.uniform(200, 1500):.0f} l{R.uniform(-60, 60):.0f},{R.uniform(-60, 60):.0f}" stroke="#fff" stroke-width="3" opacity=".08"/>')
    a('<path d="M120,200 L420,200 L120,700 Z" fill="#fff" opacity=".05"/>')
    # sink counter
    a(f'<rect x="0" y="1640" width="1080" height="280" fill="#d8d4c8" stroke="{OL}" stroke-width="6"/><rect x="0" y="1640" width="1080" height="24" fill="#f0ece0"/>')
    a(f'<ellipse cx="540" cy="1760" rx="250" ry="60" fill="#a8a498" stroke="{OL}" stroke-width="5"/><ellipse cx="540" cy="1770" rx="200" ry="40" fill="#787468"/><rect x="525" y="1660" width="30" height="80" fill="#c8c8d0" stroke="{OL}" stroke-width="4"/>')

# ---------------------------------------------------------------- 8. the old house past the camp: open lit door
HZH = 1240
def bg_house(d):
    a = d.a; R = d.R
    sky(d, HZH, moon=(860, 300), mr=78, low='#3a2a4a')
    treeline(d, HZH, 30, 160, 300, '#120e24')
    ground(d, HZH, '#1a1620', '#050406')
    # dead tree left
    a('<path d="M150,1340 C140,1100 170,900 120,700 M140,1000 C80,900 40,880 0,860 M150,880 C220,800 260,780 300,700 M130,760 C110,680 120,620 80,560" stroke="#06050a" stroke-width="26" fill="none" stroke-linecap="round"/>')
    # the house
    x0, x1, yb = 300, 940, 1320
    a(f'<path d="{poly([(x0 - 40, 760), (620, 470), (x1 + 40, 760)])}" fill="#141018" stroke="{OL}" stroke-width="8"/>')
    a(f'<rect x="{x0}" y="760" width="{x1 - x0}" height="{yb - 760}" fill="#3a3038" stroke="{OL}" stroke-width="8"/>')
    for k in range(1, 14): a(f'<path d="M{x0},{760 + k * 40} L{x1},{760 + k * 40}" stroke="#000" stroke-width="3" opacity=".45"/>')
    a(f'<rect x="{x0}" y="760" width="{x1 - x0}" height="{yb - 760}" fill="#000" opacity=".25"/>')
    for (wx, wy) in [(380, 820), (780, 820), (780, 1060)]:   # dark windows (red flicker is an item)
        a(f'<rect x="{wx}" y="{wy}" width="110" height="140" fill="#0a0608" stroke="{OL}" stroke-width="6"/><path d="M{wx + 55},{wy} L{wx + 55},{wy + 140} M{wx},{wy + 70} L{wx + 110},{wy + 70}" stroke="#2a2028" stroke-width="6"/>')
    a(f'<path d="M{x0 + 20},{yb - 260} L{x1 - 20},{yb - 260} L{x1 + 30},{yb - 200} L{x0 - 30},{yb - 200} Z" fill="#241c20" stroke="{OL}" stroke-width="6"/>')   # porch roof
    for px in (x0, 470, 770, x1 - 20): a(f'<rect x="{px}" y="{yb - 200}" width="18" height="200" fill="#2a2228" stroke="{OL}" stroke-width="4"/>')
    # the open door with warm light
    a(f'<rect x="560" y="1070" width="130" height="250" fill="#ffc870" stroke="{OL}" stroke-width="6"/><path d="M560,1070 L520,1090 L520,1330 L560,1320 Z" fill="#2a1a12" stroke="{OL}" stroke-width="5"/>')
    a('<path d="M600,1110 l20,0 l0,60 l-20,0 Z" fill="#c88a40" opacity=".6"/>')   # hanging thing inside
    light_pool(d, 625, 1360, 240, 80, '#ffb050', .6)
    a('<path d="M560,1320 L690,1320 L820,1600 L400,1600 Z" fill="#ffb050" opacity=".14"/>')
    a(f'<path d="M{x0 - 40},{yb} L{x1 + 40},{yb} L{x1 + 60},{yb + 30} L{x0 - 60},{yb + 30} Z" fill="#241c20" stroke="{OL}" stroke-width="5"/>')
    for k in range(3): a(f'<rect x="{540 - k * 20}" y="{yb + 30 + k * 26}" width="{170 + k * 40}" height="26" fill="#2a2228" stroke="{OL}" stroke-width="4"/>')
    # path + broken fence in the foreground
    a('<path d="M560,1408 L690,1408 L900,1920 L320,1920 Z" fill="#2a2228" opacity=".8"/>')
    for i, x in enumerate([40, 150, 260, 820, 930, 1040]):
        a(f'<path d="M{x - 14},1700 L{x - 10},{1500 + (i % 3) * 20} L{x + 2},{1480 + (i % 2) * 30} L{x + 14},1500 L{x + 14},1700 Z" fill="#2a2420" stroke="{OL}" stroke-width="4"/>')
    a('<path d="M20,1560 L290,1580 M20,1640 L290,1650 M800,1580 L1080,1560 M800,1650 L1080,1640" stroke="#2a2420" stroke-width="14"/>')
    a('<path d="M20,1560 L290,1580 M800,1580 L1080,1560" stroke="#000" stroke-width="3" opacity=".5"/>')
    grass(d, 1920, 70, 40, 140, '#030305', w0=8)
