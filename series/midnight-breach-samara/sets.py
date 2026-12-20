# Sets for "Samara" (Midnight Breach, one monster): grandma's attic, your living room at night, a dark wall behind the TV
# close-up, and the tape's well clearing (grainy black and white). Flat vector, bold outlines, moonlight + TV glow.
import math
from lib import f, poly
OL = '#040406'

def defs(d):
    d.a('<linearGradient id="atWood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2618"/><stop offset="1" stop-color="#160c06"/></linearGradient>'
        '<linearGradient id="atRoof" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#120c10"/><stop offset=".5" stop-color="#2a1e22"/><stop offset="1" stop-color="#0c080a"/></linearGradient>'
        '<linearGradient id="lrWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e1424"/><stop offset=".7" stop-color="#1c2440"/><stop offset="1" stop-color="#121830"/></linearGradient>'
        '<linearGradient id="lrFloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1c16"/><stop offset="1" stop-color="#0c0806"/></linearGradient>'
        '<linearGradient id="beamL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe0ff" stop-opacity=".32"/><stop offset="1" stop-color="#cfe0ff" stop-opacity="0"/></linearGradient>'
        '<linearGradient id="torchB" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffe6a8" stop-opacity=".55"/><stop offset="1" stop-color="#ffe6a8" stop-opacity="0"/></linearGradient>'
        '<linearGradient id="sofaG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a2a32"/><stop offset="1" stop-color="#22080e"/></linearGradient>'
        '<linearGradient id="cabG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a3222"/><stop offset="1" stop-color="#1a0e08"/></linearGradient>'
        '<radialGradient id="tvGlow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#bcd8ff" stop-opacity=".55"/><stop offset=".5" stop-color="#6a9aff" stop-opacity=".18"/><stop offset="1" stop-color="#6a9aff" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="hallG" cx=".5" cy=".3" r=".8"><stop offset="0" stop-color="#ffcf88"/><stop offset=".6" stop-color="#a0602a"/><stop offset="1" stop-color="#3a1a08"/></radialGradient>'
        '<linearGradient id="wellSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8e8e8"/><stop offset="1" stop-color="#8a8a8a"/></linearGradient>'
        '<pattern id="wallpaper" width="90" height="120" patternUnits="userSpaceOnUse"><rect width="90" height="120" fill="none"/><path d="M45,10 C30,30 30,50 45,60 C60,50 60,30 45,10 Z M45,70 L45,110" stroke="#2a3456" stroke-width="3" fill="none" opacity=".5"/><path d="M0,0 L0,120" stroke="#0a0e1c" stroke-width="4" opacity=".5"/></pattern>')

def planks(d, y0, y1, vx=540, n=14, col='#1a0e0a'):
    a = d.a
    for k in range(n + 1):
        x = -600 + k * (2280 / n)
        a(f'<path d="M{f(vx + (x - vx) * 0.35)},{y0} L{f(x)},{y1}" stroke="{col}" stroke-width="4" opacity=".7"/>')
    y = y0
    while y < y1:
        a(f'<path d="M0,{f(y)} L1080,{f(y)}" stroke="{col}" stroke-width="2" opacity=".4"/>'); y += 30 + (y - y0) * 0.35

def box(d, x, y, w, h, col='#6a4a2a', tape=True, label=None):
    a = d.a
    a(f'<path d="M{f(x)},{f(y)} L{f(x + w)},{f(y)} L{f(x + w)},{f(y + h)} L{f(x)},{f(y + h)} Z" fill="{col}" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M{f(x)},{f(y)} L{f(x + w * .1)},{f(y - h * .14)} L{f(x + w * 1.0)},{f(y - h * .14)} L{f(x + w)},{f(y)} Z" fill="#8a6a42" stroke="{OL}" stroke-width="4"/>')
    if tape: a(f'<rect x="{f(x + w / 2 - 12)}" y="{f(y - h * .14)}" width="24" height="{f(h * .5)}" fill="#c8b48a" opacity=".8"/>')
    a(f'<path d="M{f(x + w)},{f(y)} L{f(x + w)},{f(y + h)}" stroke="#000" stroke-width="18" opacity=".25"/>')
    if label: a(f'<text x="{f(x + w / 2)}" y="{f(y + h * .62)}" text-anchor="middle" font-family="Anton" font-size="{f(h * .2)}" fill="#1a0e06" opacity=".75">{label}</text>')

def frame(d, x, y, w, h, inner):
    a = d.a
    a(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="#3a2416" stroke="{OL}" stroke-width="5"/><rect x="{f(x + 10)}" y="{f(y + 10)}" width="{f(w - 20)}" height="{f(h - 20)}" fill="#c8bca4" stroke="{OL}" stroke-width="3"/>')
    a(inner)

def portrait(x, y, w, h, who='kid'):
    """tiny painted photo inside a frame: 'kid' (you) or 'gran' (grandma)."""
    cx, cy = x + w / 2, y + h * .48; r = w * .2
    bg = '#7a9ab8' if who == 'kid' else '#a88a6a'
    o = f'<rect x="{f(x + 10)}" y="{f(y + 10)}" width="{f(w - 20)}" height="{f(h - 20)}" fill="{bg}"/>'
    if who == 'kid':
        o += (f'<path d="M{f(cx - r * 1.6)},{f(y + h - 10)} Q{f(cx)},{f(cy + r * .6)} {f(cx + r * 1.6)},{f(y + h - 10)} Z" fill="#d8a028" stroke="#040406" stroke-width="2"/>'
              f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="#f2c9a0" stroke="#040406" stroke-width="2"/><path d="M{f(cx - r)},{f(cy - r * .2)} Q{f(cx)},{f(cy - r * 1.6)} {f(cx + r)},{f(cy - r * .2)} Z" fill="#3a2416"/>')
    else:
        o += (f'<path d="M{f(cx - r * 1.6)},{f(y + h - 10)} Q{f(cx)},{f(cy + r * .6)} {f(cx + r * 1.6)},{f(y + h - 10)} Z" fill="#6a4a6e" stroke="#040406" stroke-width="2"/>'
              f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="#e8c4a0" stroke="#040406" stroke-width="2"/><path d="M{f(cx - r)},{f(cy - r * .1)} Q{f(cx)},{f(cy - r * 1.7)} {f(cx + r)},{f(cy - r * .1)} Z" fill="#c8c8cc"/>'
              f'<circle cx="{f(cx)}" cy="{f(cy - r * 1.2)}" r="{f(r * .4)}" fill="#c8c8cc"/>'
              f'<circle cx="{f(cx - r * .4)}" cy="{f(cy)}" r="{f(r * .25)}" fill="none" stroke="#2a2a30" stroke-width="2"/><circle cx="{f(cx + r * .4)}" cy="{f(cy)}" r="{f(r * .25)}" fill="none" stroke="#2a2a30" stroke-width="2"/>')
    return o

# ---------------------------------------------------------------- grandma's attic
def bg_attic(d):
    a = d.a; R = d.R; defs(d)
    a('<rect width="1080" height="1920" fill="#0a0608"/>')
    a(f'<path d="M-200,1250 L540,180 L1280,1250 Z" fill="url(#atRoof)" stroke="{OL}" stroke-width="10"/>')
    for k in range(-7, 8):   # rafters
        a(f'<path d="M540,180 L{f(540 + k * 150)},1250" stroke="#2a1a10" stroke-width="{24 - abs(k)}" opacity=".9"/>')
        a(f'<path d="M548,190 L{f(548 + k * 150)},1250" stroke="#5a3a22" stroke-width="3" opacity=".35"/>')
    for y in (420, 640, 880):   # purlins
        w = (y - 180) / 1070 * 740
        a(f'<path d="M{f(540 - w)},{y} L{f(540 + w)},{y}" stroke="#1a100a" stroke-width="16"/><path d="M{f(540 - w)},{y - 6} L{f(540 + w)},{y - 6}" stroke="#6a4a2a" stroke-width="3" opacity=".4"/>')
    # round window + moon
    a('<circle cx="540" cy="560" r="130" fill="#0e1a36" stroke="#2a1a10" stroke-width="22"/><circle cx="600" cy="520" r="46" fill="url(#moon)"/><circle cx="600" cy="520" r="160" fill="url(#moonHalo)"/>')
    a('<path d="M410,560 L670,560 M540,430 L540,690" stroke="#2a1a10" stroke-width="14"/><circle cx="540" cy="560" r="130" fill="url(#glass)"/>')
    a('<path d="M470,600 L240,1700 L980,1700 L610,600 Z" fill="url(#beamL)"/>')   # moonbeam
    # floor boards
    a('<path d="M0,1250 L1080,1250 L1080,1920 L0,1920 Z" fill="url(#atWood)"/>'); planks(d, 1250, 1920, col='#0a0604')
    # clutter: boxes, a sheet-covered chair, a trunk, a dress form, grandma's portrait
    box(d, 30, 1080, 260, 200, '#5a3e22', label='XMAS'); box(d, 60, 900, 200, 170, '#6a4a2a', label='GRAN'); box(d, 820, 1120, 240, 180, '#5a3e22', label='1979')
    a(f'<path d="M700,1300 C690,1140 760,1060 830,1070 C900,1060 960,1140 950,1300 Z" fill="#c8ccd0" stroke="{OL}" stroke-width="5" opacity=".9"/><path d="M730,1290 C740,1200 760,1140 790,1110 M880,1290 C880,1200 900,1150 920,1130" stroke="#7a8088" stroke-width="4" fill="none"/>')
    a(f'<rect x="60" y="1300" width="300" height="150" rx="10" fill="#3a2414" stroke="{OL}" stroke-width="6"/><path d="M60,1340 L360,1340" stroke="#1a0e06" stroke-width="6"/><rect x="190" y="1330" width="40" height="40" fill="#b08a3a" stroke="{OL}" stroke-width="4"/>')
    frame(d, 880, 860, 150, 190, portrait(880, 860, 150, 190, 'gran'))
    for _ in range(70):   # dust in the moonbeam
        x, y = R.uniform(300, 900), R.uniform(650, 1650)
        a(f'<circle cx="{f(x)}" cy="{f(y)}" r="{R.choice([1.5, 2, 3])}" fill="#fff" opacity="{f(R.uniform(.15, .5))}"/>')
    for (x, y, l) in ((120, 180, 140), (900, 260, 120), (300, 120, 90)):   # cobwebs
        a(f'<path d="M{x},{y} l{l},{l * .3} M{x},{y} l{l * .6},{l * .8} M{x},{y} l{l * .2},{l}" stroke="#8a8a9a" stroke-width="2" opacity=".35"/>')
    a('<rect width="1080" height="1920" fill="url(#vig)"/>')

# ---------------------------------------------------------------- your living room (TV, photos, clock are live items)
TVX, TVY = 400, 1040          # TV cabinet top-centre
DOOR = (70, 540, 270, 1250)   # doorway x0, y0, x1, y1

def bg_living(d):
    a = d.a; R = d.R; defs(d)
    a('<rect width="1080" height="1280" fill="url(#lrWall)"/><rect width="1080" height="1280" fill="url(#wallpaper)"/>')
    a('<rect y="1236" width="1080" height="44" fill="#0a0c16" stroke="#040406" stroke-width="4"/>')   # skirting
    # doorway to the hall (grandma stands here later): a dark hall, a faint far lamp
    x0, y0, x1, y1 = DOOR
    a(f'<rect x="{x0 - 18}" y="{y0 - 18}" width="{x1 - x0 + 36}" height="{y1 - y0 + 18}" fill="#2a1a12" stroke="{OL}" stroke-width="6"/>')
    a(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#05060a"/>')
    a(f'<path d="M{x0},{y1} L{x1},{y1} L{x1 - 50},{y1 - 120} L{x0 + 50},{y1 - 120} Z" fill="#0c0a0c"/>')
    # window with blinds + moonlight
    a('<rect x="640" y="300" width="340" height="560" fill="#0a1430" stroke="#1a120c" stroke-width="20"/><circle cx="880" cy="420" r="50" fill="url(#moon)"/><circle cx="880" cy="420" r="200" fill="url(#moonHalo)"/>')
    for y in range(320, 850, 34): a(f'<rect x="650" y="{y}" width="320" height="14" fill="#9aa8c8" opacity=".55"/>')
    a('<path d="M600,280 C620,500 610,700 630,880 L660,880 L660,280 Z M1020,280 C1000,500 1010,700 990,880 L960,880 L960,280 Z" fill="#3a1a2a" stroke="#040406" stroke-width="5"/>')
    a('<path d="M650,860 L560,1920 L1080,1920 L1080,1500 L970,860 Z" fill="url(#beamL)" opacity=".7"/>')
    # floor + rug
    a('<path d="M0,1280 L1080,1280 L1080,1920 L0,1920 Z" fill="url(#lrFloor)"/>'); planks(d, 1280, 1920, col='#080404')
    a(f'<ellipse cx="560" cy="1560" rx="520" ry="150" fill="#3a2a4a" stroke="{OL}" stroke-width="5"/><ellipse cx="560" cy="1560" rx="440" ry="118" fill="none" stroke="#6a4a2a" stroke-width="8" stroke-dasharray="26 14"/>')
    # TV cabinet (the TV itself is an item)
    a(f'<rect x="{TVX - 230}" y="{TVY}" width="460" height="210" fill="url(#cabG)" stroke="{OL}" stroke-width="6"/><path d="M{TVX},{TVY + 20} L{TVX},{TVY + 200}" stroke="{OL}" stroke-width="5"/>'
      f'<circle cx="{TVX - 30}" cy="{TVY + 110}" r="9" fill="#b08a3a" stroke="{OL}" stroke-width="3"/><circle cx="{TVX + 30}" cy="{TVY + 110}" r="9" fill="#b08a3a" stroke="{OL}" stroke-width="3"/>')
    a(f'<rect x="{TVX - 150}" y="{TVY + 30}" width="140" height="40" rx="4" fill="#1a1a1e" stroke="{OL}" stroke-width="3"/><rect x="{TVX - 130}" y="{TVY + 44}" width="80" height="10" fill="#050505"/><circle cx="{TVX - 26}" cy="{TVY + 50}" r="4" fill="#3aff6a"/>')   # VCR
    # floor lamp (off) + side table with an old phone
    a(f'<path d="M1030,1300 L1030,760" stroke="#1a1a1e" stroke-width="10"/><path d="M970,760 L1090,760 L1060,660 L1000,660 Z" fill="#4a3a2a" stroke="{OL}" stroke-width="5"/><ellipse cx="1030" cy="1300" rx="50" ry="12" fill="#1a1a1e"/>')
    a('<rect width="1080" height="1920" fill="url(#vig)"/>')

def bg_dark(d):
    """behind the TV close-up: a dark wall, faint wallpaper, the cabinet edge."""
    a = d.a; defs(d)
    a('<rect width="1080" height="1920" fill="#070a14"/><rect width="1080" height="1920" fill="url(#wallpaper)" opacity=".5"/>')
    a(f'<rect x="-20" y="1480" width="1120" height="460" fill="url(#cabG)" stroke="{OL}" stroke-width="8"/>')
    a('<rect width="1080" height="1920" fill="url(#vig)"/>')

# ---------------------------------------------------------------- the tape: a well in a clearing (drawn at the TV-screen size 820 x 620, origin top-left)
def well_scene(d, w=820, h=620):
    a = d.a; R = d.R
    a(f'<rect width="{w}" height="{h}" fill="url(#wellSky)"/>')
    for k in range(14):   # tree line
        x = k * w / 13 + R.uniform(-20, 20); th = R.uniform(260, 380)
        a(f'<path d="M{f(x - 8)},{h * .62} L{f(x)},{f(h * .62 - th)} L{f(x + 8)},{h * .62} Z" fill="#2a2a2a"/><path d="M{f(x - 40)},{f(h * .62 - th * .5)} L{f(x)},{f(h * .62 - th)} L{f(x + 40)},{f(h * .62 - th * .5)} Z" fill="#3a3a3a"/>')
    a(f'<rect y="{h * .6}" width="{w}" height="{h * .4}" fill="#6a6a6a"/>')
    for _ in range(80): a(f'<path d="M{f(R.uniform(0, w))},{f(R.uniform(h * .62, h))} l{f(R.uniform(-4, 4))},-14" stroke="#4a4a4a" stroke-width="3"/>')
    cx, cy = w / 2, h * .72
    a(f'<ellipse cx="{cx}" cy="{f(cy - 70)}" rx="150" ry="36" fill="#1a1a1a" stroke="#111" stroke-width="6"/>')
    a(f'<path d="M{cx - 150},{f(cy - 70)} L{cx - 150},{f(cy + 30)} Q{cx},{f(cy + 80)} {cx + 150},{f(cy + 30)} L{cx + 150},{f(cy - 70)} Q{cx},{f(cy - 30)} {cx - 150},{f(cy - 70)} Z" fill="#8a8a8a" stroke="#111" stroke-width="6"/>')
    for k in range(6):
        for j in range(3):
            bx = cx - 140 + k * 50 + (j % 2) * 25; by = cy - 50 + j * 30
            a(f'<path d="M{f(bx)},{f(by)} l46,0" stroke="#4a4a4a" stroke-width="3"/>')
    a(f'<ellipse cx="{cx}" cy="{f(cy - 72)}" rx="120" ry="24" fill="#000"/>')
