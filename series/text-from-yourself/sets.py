# Sets for "The Text From Yourself": a family house at 3 a.m. Flat vector, bold outlines, moonlight blues,
# one cold screen-glow accent. Every set is 1080x1920 and rasterised at 2x so the camera can push in.
import math
from lib import f, poly, blade
OL = '#05060a'

def defs(d):
    d.a('<linearGradient id="wallN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#121a2e"/><stop offset=".7" stop-color="#1c2640"/><stop offset="1" stop-color="#121828"/></linearGradient>'
        '<linearGradient id="floorN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2a3a"/><stop offset="1" stop-color="#0a0a12"/></linearGradient>'
        '<linearGradient id="woodN" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4a3a30"/><stop offset=".5" stop-color="#3a2c24"/><stop offset="1" stop-color="#22180f"/></linearGradient>'
        '<linearGradient id="woodV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a382c"/><stop offset="1" stop-color="#20150e"/></linearGradient>'
        '<linearGradient id="skyN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03050c"/><stop offset=".6" stop-color="#101c38"/><stop offset="1" stop-color="#243a66"/></linearGradient>'
        '<linearGradient id="duvetG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a5a8a"/><stop offset="1" stop-color="#16243e"/></linearGradient>'
        '<linearGradient id="tileG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c3a50"/><stop offset="1" stop-color="#18202e"/></linearGradient>'
        '<linearGradient id="brickG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2a2a"/><stop offset="1" stop-color="#1a1214"/></linearGradient>'
        '<radialGradient id="moonL" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#bcd0ff" stop-opacity=".55"/><stop offset="1" stop-color="#bcd0ff" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="scrG" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#cfe6ff" stop-opacity=".95"/><stop offset=".35" stop-color="#5aa8ff" stop-opacity=".45"/><stop offset="1" stop-color="#2a6aff" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="lampW" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd890" stop-opacity=".6"/><stop offset="1" stop-color="#ff9a40" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="vigN" cx=".5" cy=".45" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></radialGradient>'
        '<linearGradient id="beamG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bcd0ff" stop-opacity=".22"/><stop offset="1" stop-color="#bcd0ff" stop-opacity="0"/></linearGradient>')

def planks(d, y0, y1, n=9, vx=540, col='#000', op=.35):
    """floor planks seen in perspective toward (vx, y0)."""
    a = d.a; out = []
    for i in range(-n, n + 1):
        out.append(f'<path d="M{f(vx + i * 60)},{f(y0)} L{f(vx + i * 260)},{f(y1)}" stroke="{col}" stroke-width="3"/>')
    k = 0; y = y0 + 10
    while y < y1:
        out.append(f'<path d="M0,{f(y)} L1080,{f(y)}" stroke="{col}" stroke-width="2" opacity=".5"/>'); k += 1; y += 14 + k * k * 2.2
    a(f'<g opacity="{op}">' + ''.join(out) + '</g>')

def frame_pic(d, x, y, w, h, inner='#2a3a5a'):
    a = d.a
    a(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="#2a1e16" stroke="{OL}" stroke-width="5"/>')
    a(f'<rect x="{f(x + 14)}" y="{f(y + 14)}" width="{f(w - 28)}" height="{f(h - 28)}" fill="{inner}" stroke="{OL}" stroke-width="3"/>')

def window_night(d, x, y, w, h, moon=True, curtains=True):
    a = d.a; R = d.R
    a(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="url(#skyN)" stroke="{OL}" stroke-width="10"/>')
    for _ in range(26):
        a(f'<circle cx="{f(R.uniform(x + 10, x + w - 10))}" cy="{f(R.uniform(y + 10, y + h * .6))}" r="{f(R.uniform(1, 2.6))}" fill="#dfe8ff" opacity="{f(R.uniform(.3, .9))}"/>')
    if moon:
        mx, my = x + w * .68, y + h * .26
        a(f'<circle cx="{f(mx)}" cy="{f(my)}" r="{f(w * .3)}" fill="url(#moonL)"/><circle cx="{f(mx)}" cy="{f(my)}" r="{f(w * .09)}" fill="#eef2ff" stroke="{OL}" stroke-width="3"/>')
    # rooftops outside
    a(f'<path d="M{f(x)},{f(y + h)} L{f(x)},{f(y + h * .78)} L{f(x + w * .2)},{f(y + h * .7)} L{f(x + w * .42)},{f(y + h * .78)} L{f(x + w * .42)},{f(y + h * .72)} L{f(x + w * .7)},{f(y + h * .64)} L{f(x + w)},{f(y + h * .74)} L{f(x + w)},{f(y + h)} Z" fill="#070a14"/>')
    for k in range(3): a(f'<rect x="{f(x + w * (.1 + k * .3))}" y="{f(y + h * .84)}" width="{f(w * .05)}" height="{f(h * .06)}" fill="#e8c070" opacity=".55"/>')
    a(f'<path d="M{f(x + w / 2)},{f(y)} L{f(x + w / 2)},{f(y + h)} M{f(x)},{f(y + h * .45)} L{f(x + w)},{f(y + h * .45)}" stroke="#1a1410" stroke-width="14"/>')
    a(f'<rect x="{f(x - 16)}" y="{f(y + h)}" width="{f(w + 32)}" height="22" fill="#3a3040" stroke="{OL}" stroke-width="5"/>')
    if curtains:
        for side in (-1, 1):
            cx = x - 30 if side < 0 else x + w + 30
            pts = [(cx, y - 40), (cx + side * -150, y - 40), (cx + side * -110, y + h * .4), (cx + side * -60, y + h + 60), (cx + side * 30, y + h + 60)]
            a(f'<path d="{poly(pts)}" fill="#3a2440" stroke="{OL}" stroke-width="6"/>')
            for k in range(4): a(f'<path d="M{f(cx + side * -(30 + k * 28))},{f(y - 30)} L{f(cx + side * -(10 + k * 22))},{f(y + h + 50)}" stroke="#000" stroke-width="5" opacity=".35"/>')
        a(f'<rect x="{f(x - 200)}" y="{f(y - 56)}" width="{f(w + 400)}" height="18" rx="9" fill="#1a1410" stroke="{OL}" stroke-width="4"/>')

def wardrobe(d, x, y, w, h, gap=12):
    """two doors, the right one ajar by `gap` (dark wedge)."""
    a = d.a
    a(f'<rect x="{f(x - 14)}" y="{f(y - 40)}" width="{f(w + 28)}" height="44" fill="#2a1e16" stroke="{OL}" stroke-width="6"/>')
    a(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="url(#woodN)" stroke="{OL}" stroke-width="7"/>')
    cx = x + w / 2
    a(f'<rect x="{f(cx - gap / 2)}" y="{f(y + 6)}" width="{f(gap)}" height="{f(h - 12)}" fill="#010103"/>')
    for k, (x0, x1) in enumerate(((x + 16, cx - gap / 2 - 6), (cx + gap / 2 + 6, x + w - 16))):
        a(f'<rect x="{f(x0)}" y="{f(y + 20)}" width="{f(x1 - x0)}" height="{f(h * .44)}" fill="none" stroke="#120c08" stroke-width="5" opacity=".7"/>')
        a(f'<rect x="{f(x0)}" y="{f(y + h * .5)}" width="{f(x1 - x0)}" height="{f(h * .46)}" fill="none" stroke="#120c08" stroke-width="5" opacity=".7"/>')
        for j in range(6): a(f'<path d="M{f(x0 + 14 + j * (x1 - x0 - 28) / 5)},{f(y + 30)} q6,{f(h * .3)} -2,{f(h * .9)}" stroke="#000" stroke-width="2" opacity=".18" fill="none"/>')
    for s in (-1, 1): a(f'<rect x="{f(cx + s * (gap / 2 + 18) - 6)}" y="{f(y + h * .45)}" width="12" height="{f(h * .1)}" rx="5" fill="#a8a090" stroke="{OL}" stroke-width="3"/>')
    a(f'<rect x="{f(x)}" y="{f(y + h)}" width="{f(w)}" height="26" fill="#1a120c" stroke="{OL}" stroke-width="5"/>')

# ---------------------------------------------------------------- the bedroom (side-on), 3:07 a.m.
BED = dict(x0=240, x1=900, top=1190)
def bg_bed(d):
    a = d.a; R = d.R; defs(d)
    a('<rect width="1080" height="1920" fill="url(#wallN)"/>')
    for k in range(0, 1080, 90): a(f'<path d="M{k},0 L{k},1340" stroke="#000" stroke-width="2" opacity=".12"/>')   # faint wallpaper stripes
    a('<rect y="1330" width="1080" height="590" fill="url(#floorN)"/>'); planks(d, 1330, 1920, op=.3)
    a('<rect y="1310" width="1080" height="26" fill="#0c0e16" stroke="#000" stroke-width="3"/>')
    window_night(d, 400, 300, 300, 440)
    a('<path d="M400,740 L700,740 L980,1500 L280,1500 Z" fill="url(#beamG)"/>')   # moonbeam
    frame_pic(d, 70, 520, 150, 200, '#3a2a4a'); a('<path d="M110,680 L145,580 L180,680 Z" fill="#6a5a8a" opacity=".6"/><circle cx="160" cy="590" r="14" fill="#dcd8a0" opacity=".6"/>')
    a('<rect x="760" y="380" width="190" height="130" fill="#1a2a48" stroke="#000" stroke-width="4"/><text x="855" y="460" font-family="Anton" font-size="44" text-anchor="middle" fill="#6a8acc" opacity=".8">SPACE</text>')
    wardrobe(d, 730, 560, 330, 760, gap=10)
    # bedside table + lamp (off) + phone spot
    a(f'<rect x="20" y="1130" width="200" height="200" fill="url(#woodV)" stroke="{OL}" stroke-width="6"/><rect x="34" y="1190" width="172" height="56" fill="none" stroke="#120c08" stroke-width="4"/><circle cx="120" cy="1218" r="7" fill="#a8a090"/>')
    a(f'<path d="M80,1130 L160,1130 L150,1108 L90,1108 Z" fill="#2a2a34" stroke="{OL}" stroke-width="4"/><path d="M116,1108 L116,1000 L124,1000 L124,1108 Z" fill="#3a3a44" stroke="{OL}" stroke-width="3"/>')
    a(f'<path d="M60,1000 L180,1000 L156,900 L84,900 Z" fill="#c8b890" stroke="{OL}" stroke-width="5"/><path d="M60,1000 L180,1000 L156,900 L84,900 Z" fill="#000" opacity=".45"/>')
    # bed: headboard left, frame, mattress, pillow (the duvet is a page item over the kid)
    a(f'<path d="M230,1340 L230,1000 Q230,960 270,960 L290,960 Q320,960 320,1000 L320,1340 Z" fill="url(#woodV)" stroke="{OL}" stroke-width="7"/>')
    a(f'<rect x="300" y="1220" width="660" height="80" fill="#2a1e16" stroke="{OL}" stroke-width="6"/>')
    for lx in (330, 930): a(f'<rect x="{lx - 14}" y="1300" width="28" height="40" fill="#1a120c" stroke="{OL}" stroke-width="4"/>')
    a(f'<rect x="300" y="1180" width="660" height="52" rx="16" fill="#cfd4e0" stroke="{OL}" stroke-width="6"/><rect x="300" y="1180" width="660" height="52" rx="16" fill="#203050" opacity=".55"/>')
    a(f'<path d="M318,1182 Q330,1120 420,1116 Q500,1112 510,1150 Q520,1186 480,1190 L330,1192 Z" fill="#e4e8f0" stroke="{OL}" stroke-width="5"/><path d="M318,1182 Q330,1120 420,1116 Q500,1112 510,1150 Q520,1186 480,1190 L330,1192 Z" fill="#1a2a48" opacity=".45"/>')
    a(f'<path d="M560,1196 Q700,1150 960,1170 L960,1240 L560,1240 Z" fill="#2a4068" stroke="{OL}" stroke-width="5" opacity=".9"/>')   # duvet back fold
    # rug + toys on the floor
    a(f'<ellipse cx="560" cy="1640" rx="420" ry="110" fill="#2a1a2e" stroke="{OL}" stroke-width="6"/><ellipse cx="560" cy="1640" rx="340" ry="80" fill="none" stroke="#4a2a4a" stroke-width="8"/>')
    a(f'<path d="M760,1560 l70,-14 l10,40 l-70,14 Z" fill="#a83a3a" stroke="{OL}" stroke-width="4"/><circle cx="300" cy="1700" r="34" fill="#3a6a9a" stroke="{OL}" stroke-width="4"/>')
    a('<rect width="1080" height="1920" fill="url(#vigN)"/>')

def bg_wardC(d):
    """the wardrobe doors filling the frame; the right door ajar one inch (gap at x=540)."""
    a = d.a; defs(d)
    a('<rect width="1080" height="1920" fill="#0c101c"/>')
    a(f'<rect x="60" y="-20" width="960" height="1960" fill="url(#woodN)" stroke="{OL}" stroke-width="10"/>')
    a('<path d="M532,0 L548,0 L552,1920 L528,1920 Z" fill="#010102"/>')
    for x0, x1 in ((90, 510), (570, 990)):
        for y0, y1 in ((80, 860), (960, 1840)):
            a(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="none" stroke="#120c08" stroke-width="10" opacity=".65"/>')
            a(f'<rect x="{x0 + 18}" y="{y0 + 18}" width="{x1 - x0 - 36}" height="{y1 - y0 - 36}" fill="#000" opacity=".12"/>')
        for j in range(9): a(f'<path d="M{x0 + 20 + j * 46},40 q14,700 -6,1860" stroke="#000" stroke-width="3" opacity=".2" fill="none"/>')
    for s in (-1, 1): a(f'<rect x="{540 + s * 56 - 12}" y="880" width="24" height="170" rx="10" fill="#b0a898" stroke="{OL}" stroke-width="5"/>')
    a('<rect width="540" height="1920" fill="#9ab8ff" opacity=".07"/><rect x="540" width="540" height="1920" fill="#000" opacity=".35"/>')
    a('<rect width="1080" height="1920" fill="url(#vigN)"/>')

def bg_desk(d):
    """the desk: an iPad charging stand... empty."""
    a = d.a; R = d.R; defs(d)
    a('<rect width="1080" height="1920" fill="url(#wallN)"/>')
    a(f'<rect x="80" y="260" width="520" height="380" fill="#4a3a2a" stroke="{OL}" stroke-width="8"/>')   # corkboard
    for i in range(7):
        x, y = R.uniform(120, 520), R.uniform(300, 560); c = R.choice(['#e8e0c0', '#c0d8e8', '#e8c0c0', '#d0e8c0'])
        a(f'<rect x="{f(x)}" y="{f(y)}" width="70" height="80" fill="{c}" stroke="#000" stroke-width="3" opacity=".75" transform="rotate({f(R.uniform(-8, 8))} {f(x)} {f(y)})"/><circle cx="{f(x + 35)}" cy="{f(y + 8)}" r="6" fill="#c03030"/>')
    window_night(d, 700, 200, 300, 420, moon=False, curtains=False)
    a(f'<path d="M0,1080 L1080,1080 L1080,1920 L0,1920 Z" fill="url(#woodV)" stroke="{OL}" stroke-width="8"/>')
    a('<path d="M0,1080 L1080,1080 L1080,1100 L0,1100 Z" fill="#000" opacity=".4"/>')
    a('<path d="M700,620 L1000,620 L1080,1400 L520,1400 Z" fill="url(#beamG)"/>')
    # books + mug + pencil cup
    for k, c in enumerate(['#8a2a2a', '#2a5a8a', '#3a7a4a']): a(f'<rect x="{90 + k * 62}" y="{820 + k * 6}" width="54" height="{260 - k * 6}" fill="{c}" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M820,940 L940,940 L930,1080 L830,1080 Z" fill="#c8c0b0" stroke="{OL}" stroke-width="5"/><path d="M940,970 q40,10 30,50 q-10,30 -34,30" fill="none" stroke="{OL}" stroke-width="10"/>')
    for k in range(4): a(f'<path d="M{850 + k * 18},940 L{846 + k * 22},860" stroke="{["#e8c040", "#c03030", "#3a6ac0", "#3a3a3a"][k]}" stroke-width="10" stroke-linecap="round"/>')
    # the charging stand (empty) + limp cable
    a(f'<path d="M380,1300 L700,1300 L690,1270 L560,1270 L600,960 L566,950 L520,1270 L390,1270 Z" fill="#9aa0ac" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    a(f'<rect x="460" y="1240" width="160" height="30" rx="8" fill="#5a606a" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M540,1300 C540,1420 300,1380 260,1500 C230,1600 420,1640 470,1580" fill="none" stroke="#e8eaf0" stroke-width="14" stroke-linecap="round"/><path d="M540,1300 C540,1420 300,1380 260,1500 C230,1600 420,1640 470,1580" fill="none" stroke="{OL}" stroke-width="20" stroke-linecap="round" opacity=".35"/>')
    a(f'<rect x="452" y="1560" width="44" height="26" rx="5" fill="#c8ccd4" stroke="{OL}" stroke-width="4" transform="rotate(-38 474 1573)"/>')
    a('<rect x="470" y="980" width="180" height="290" fill="none" stroke="#9ab8ff" stroke-width="4" stroke-dasharray="14 12" opacity=".35"/>')   # where it should be
    a('<rect width="1080" height="1920" fill="url(#vigN)"/>')

def bg_landing(d):
    """upstairs landing toward the bathroom door at the end (11 boards to go)."""
    a = d.a; R = d.R; defs(d)
    vx, vy = 540, 820
    a('<rect width="1080" height="1920" fill="#0e1424"/>')
    a(f'<path d="M0,0 L380,560 L380,1080 L0,1920 Z" fill="#141c30" stroke="{OL}" stroke-width="6"/>')   # left wall
    a(f'<path d="M1080,0 L700,560 L700,1080 L1080,1920 Z" fill="#101626" stroke="{OL}" stroke-width="6"/>')   # right wall
    a(f'<path d="M0,0 L1080,0 L700,560 L380,560 Z" fill="#0a0e18" stroke="{OL}" stroke-width="6"/>')   # ceiling
    a(f'<rect x="380" y="560" width="320" height="520" fill="#1a2238" stroke="{OL}" stroke-width="6"/>')   # end wall
    # the bathroom door at the end, ajar, dark inside
    a(f'<rect x="450" y="680" width="180" height="400" fill="#04050a" stroke="{OL}" stroke-width="6"/><path d="M450,680 L560,700 L560,1074 L450,1080 Z" fill="#d8d4c8" stroke="{OL}" stroke-width="5"/><path d="M450,680 L560,700 L560,1074 L450,1080 Z" fill="#1a2440" opacity=".55"/>')
    a('<circle cx="545" cy="890" r="6" fill="#b0a890"/>')
    a(f'<path d="M380,1080 L700,1080 L1080,1920 L0,1920 Z" fill="url(#floorN)" stroke="{OL}" stroke-width="6"/>')
    # floor boards (long, toward the door) + cross joints
    for i in range(-7, 8): a(f'<path d="M{f(540 + i * 22)},1080 L{f(540 + i * 150)},1920" stroke="#000" stroke-width="3" opacity=".45"/>')
    for k in range(12):
        y = 1080 + (1920 - 1080) * (k / 11) ** 1.8
        a(f'<path d="M{f(380 - (y - 1080) * .45)},{f(y)} L{f(700 + (y - 1080) * .45)},{f(y)}" stroke="#000" stroke-width="2" opacity=".35"/>')
    # banister on the left, picture + skirting on the right
    for k in range(14):
        t = k / 13; x = 40 + (380 - 40) * t ** 1.3; y0 = 980 + (880 - 980) * t; y1 = 1880 + (1086 - 1880) * t ** 1.1
        a(f'<path d="M{f(x)},{f(y0)} L{f(x)},{f(y1)}" stroke="#2a1e16" stroke-width="{f(18 - 12 * t)}"/>')
    a(f'<path d="M20,980 L380,880" stroke="#3a2a1e" stroke-width="26"/><path d="M20,980 L380,880" stroke="{OL}" stroke-width="30" opacity=".3"/>')
    frame_pic(d, 760, 640, 130, 170, '#2a3a2a')
    a('<circle cx="900" cy="1560" r="16" fill="#ffd890" opacity=".9"/><circle cx="900" cy="1560" r="90" fill="url(#lampW)"/>')   # night light
    a('<rect width="1080" height="1920" fill="url(#vigN)"/>')

def tiles(d, x0, y0, x1, y1, s=90, col='#000', op=.35):
    out = []
    for x in range(int(x0), int(x1) + 1, s): out.append(f'<path d="M{x},{y0} L{x},{y1}" stroke="{col}" stroke-width="3"/>')
    for y in range(int(y0), int(y1) + 1, s): out.append(f'<path d="M{x0},{y} L{x1},{y}" stroke="{col}" stroke-width="3"/>')
    d.a(f'<g opacity="{op}">' + ''.join(out) + '</g>')

def bg_bath(d):
    """the bathroom: bath along the back, small high window above it, sink + mirror left."""
    a = d.a; defs(d)
    a('<rect width="1080" height="1920" fill="url(#tileG)"/>'); tiles(d, 0, 0, 1080, 1500, 90)
    a(f'<rect y="1500" width="1080" height="420" fill="#141a26"/>'); tiles(d, 0, 1500, 1080, 1920, 120, op=.45)
    # window (frosted, latch) above the bath
    a(f'<rect x="560" y="420" width="380" height="330" fill="#3a5a8a" stroke="{OL}" stroke-width="12"/><rect x="560" y="420" width="380" height="330" fill="#cfe0ff" opacity=".3"/>')
    for k in range(9): a(f'<circle cx="{600 + k * 40}" cy="{460 + (k * 37) % 250}" r="18" fill="#fff" opacity=".08"/>')
    a(f'<path d="M750,420 L750,750" stroke="#e8e8f0" stroke-width="14"/><rect x="738" y="560" width="24" height="60" rx="6" fill="#b0b4c0" stroke="{OL}" stroke-width="4"/>')
    a(f'<rect x="540" y="750" width="420" height="22" fill="#d8dce4" stroke="{OL}" stroke-width="5"/>')
    a('<path d="M560,770 L940,770 L1080,1300 L420,1300 Z" fill="url(#beamG)"/>')
    # bath
    a(f'<path d="M380,1180 L1080,1180 L1080,1520 L400,1520 Q380,1520 380,1500 Z" fill="#e4e8f0" stroke="{OL}" stroke-width="8"/><path d="M380,1180 L1080,1180 L1080,1520 L400,1520 Q380,1520 380,1500 Z" fill="#1a2440" opacity=".5"/>')
    a(f'<rect x="370" y="1160" width="720" height="34" rx="14" fill="#f0f2f8" stroke="{OL}" stroke-width="6"/><rect x="370" y="1160" width="720" height="34" rx="14" fill="#1a2440" opacity=".35"/>')
    a(f'<path d="M880,1160 L880,1080 Q880,1050 920,1050 L960,1050" fill="none" stroke="#b0b4c0" stroke-width="14"/>')
    # sink + mirror + towel
    a(f'<rect x="60" y="420" width="260" height="360" rx="20" fill="#5a6a8a" stroke="{OL}" stroke-width="10"/><rect x="60" y="420" width="260" height="360" rx="20" fill="#cfe0ff" opacity=".18"/>')
    a('<path d="M90,460 L150,460 L90,560 Z" fill="#fff" opacity=".18"/>')
    a(f'<path d="M40,900 L340,900 L320,980 Q190,1040 60,980 Z" fill="#e4e8f0" stroke="{OL}" stroke-width="7"/><path d="M40,900 L340,900 L320,980 Q190,1040 60,980 Z" fill="#1a2440" opacity=".45"/>')
    a(f'<rect x="170" y="1000" width="40" height="500" fill="#d8dce4" stroke="{OL}" stroke-width="6"/><rect x="170" y="1000" width="40" height="500" fill="#1a2440" opacity=".45"/>')
    a(f'<rect x="400" y="840" width="120" height="16" rx="8" fill="#b0b4c0" stroke="{OL}" stroke-width="4"/><path d="M410,856 L510,856 L500,1060 L420,1060 Z" fill="#7a3a4a" stroke="{OL}" stroke-width="5"/>')
    a('<rect width="1080" height="1920" fill="url(#vigN)"/>')

def bg_bathDoor(d):
    """the bathroom door from inside: thumb-turn lock (page item) at (760, 900); a gap under it at y 1700."""
    a = d.a; defs(d)
    a('<rect width="1080" height="1920" fill="url(#tileG)"/>'); tiles(d, 0, 0, 1080, 1720, 90)
    a(f'<rect x="140" y="-30" width="800" height="1730" fill="#d8d4c8" stroke="{OL}" stroke-width="12"/><rect x="140" y="-30" width="800" height="1730" fill="#0c1428" opacity=".72"/>')
    for y0, y1 in ((60, 760), (860, 1620)): a(f'<rect x="220" y="{y0}" width="640" height="{y1 - y0}" fill="none" stroke="#000" stroke-width="8" opacity=".3"/>')
    a(f'<rect x="110" y="-30" width="30" height="1740" fill="#c8c4b8" stroke="{OL}" stroke-width="6"/><rect x="940" y="-30" width="30" height="1740" fill="#c8c4b8" stroke="{OL}" stroke-width="6"/>')
    a(f'<rect x="700" y="760" width="120" height="260" rx="14" fill="#a8acb4" stroke="{OL}" stroke-width="6"/>')   # lock plate
    a(f'<rect x="690" y="1060" width="150" height="40" rx="20" fill="#b8bcc4" stroke="{OL}" stroke-width="6"/>')   # handle
    a(f'<rect y="1700" width="1080" height="16" fill="#000"/>')
    a(f'<path d="M0,1716 L1080,1716 L1080,1920 L0,1920 Z" fill="#141a26"/>'); tiles(d, 0, 1716, 1080, 1920, 100, op=.45)
    a('<rect width="1080" height="1920" fill="url(#vigN)"/>')

def bg_bathWin(d):
    """through the open window from the roof: bath in front, the bathroom door at the back (leaf = page item)."""
    a = d.a; defs(d)
    a('<rect width="1080" height="1920" fill="url(#tileG)"/>'); tiles(d, 0, 0, 1080, 1500, 70)
    a(f'<rect x="400" y="520" width="300" height="760" fill="#020306" stroke="{OL}" stroke-width="10"/>')   # doorway (dark landing)
    a(f'<rect x="384" y="504" width="332" height="20" fill="#c8c4b8" stroke="{OL}" stroke-width="5"/>')
    a(f'<rect y="1280" width="1080" height="640" fill="#141a26"/>'); tiles(d, 0, 1280, 1080, 1920, 110, op=.4)
    a(f'<path d="M0,1440 L1080,1440 L1080,1920 L0,1920 Z" fill="#e4e8f0" stroke="{OL}" stroke-width="8"/><path d="M0,1440 L1080,1440 L1080,1920 L0,1920 Z" fill="#1a2440" opacity=".55"/>')
    a(f'<rect x="-20" y="1410" width="1120" height="44" rx="16" fill="#f0f2f8" stroke="{OL}" stroke-width="6"/><rect x="-20" y="1410" width="1120" height="44" rx="16" fill="#1a2440" opacity=".4"/>')
    # window frame round the edges + wet glass pane swung out on the left
    a(f'<path d="M0,0 L1080,0 L1080,1920 L0,1920 Z M90,120 L990,120 L990,1800 L90,1800 Z" fill="#e8e8f0" fill-rule="evenodd" stroke="{OL}" stroke-width="10"/><path d="M0,0 L1080,0 L1080,1920 L0,1920 Z M90,120 L990,120 L990,1800 L90,1800 Z" fill="#1a2440" fill-rule="evenodd" opacity=".55"/>')
    a('<rect width="1080" height="1920" fill="url(#vigN)"/>')

def bricks(d, x0, y0, x1, y1, bw=80, bh=34, op=.4):
    out = []
    for j, y in enumerate(range(int(y0), int(y1), bh)):
        out.append(f'<path d="M{x0},{y} L{x1},{y}" stroke="#000" stroke-width="3"/>')
        x = x0 - (j % 2) * bw / 2
        while x < x1:
            if x > x0: out.append(f'<path d="M{f(x)},{y} L{f(x)},{y + bh}" stroke="#000" stroke-width="3"/>')
            x += bw
    d.a(f'<g opacity="{op}">' + ''.join(out) + '</g>')

def bg_roof(d):
    """outside, the back of the house in the rain: the bathroom window above the flat kitchen roof, garden + gate below."""
    a = d.a; R = d.R; defs(d)
    a('<rect width="1080" height="1920" fill="url(#skyN)"/>')
    for k in range(5): a(f'<ellipse cx="{f(R.uniform(0, 1080))}" cy="{f(R.uniform(40, 260))}" rx="{f(R.uniform(200, 380))}" ry="50" fill="#1a2440" opacity=".6"/>')
    a('<path d="M0,420 L180,300 L360,420 L360,380 L620,250 L900,380 L1080,330 L1080,600 L0,600 Z" fill="#05070e"/>')   # neighbours
    a(f'<rect x="80" y="360" width="920" height="900" fill="url(#brickG)" stroke="{OL}" stroke-width="8"/>'); bricks(d, 80, 360, 1000, 1260)
    a(f'<path d="M40,360 L540,120 L1040,360 Z" fill="#14161e" stroke="{OL}" stroke-width="8"/>')
    a(f'<rect x="370" y="520" width="340" height="300" fill="#1a2844" stroke="{OL}" stroke-width="12"/><rect x="370" y="520" width="340" height="300" fill="#cfe0ff" opacity=".22"/>')   # bathroom window
    a(f'<rect x="350" y="820" width="380" height="22" fill="#c8c8d0" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M200,1000 L330,1000 L330,1180 L200,1180 Z" fill="#1a1a24" stroke="{OL}" stroke-width="7"/><path d="M780,980 L900,980 L900,1180 L780,1180 Z" fill="#1a1a24" stroke="{OL}" stroke-width="7"/>')
    # flat kitchen roof (seen from above) with a gutter
    a(f'<path d="M0,1180 L1080,1180 L1080,1360 L0,1360 Z" fill="#20222c" stroke="{OL}" stroke-width="8"/>')
    for k in range(10): a(f'<path d="M{k * 120},1190 L{k * 120 - 40},1350" stroke="#000" stroke-width="3" opacity=".3"/>')
    a('<path d="M0,1200 L1080,1200 L1080,1240 L0,1240 Z" fill="#9ab8ff" opacity=".1"/>')
    a(f'<rect x="-10" y="1350" width="1100" height="30" fill="#3a3a44" stroke="{OL}" stroke-width="5"/>')
    # garden: lawn, fence, the gate (bottom left)
    a(f'<rect y="1380" width="1080" height="540" fill="#0c1410"/>')
    for k in range(24): a(f'<rect x="{k * 46}" y="1480" width="38" height="260" fill="#2a2018" stroke="{OL}" stroke-width="4"/>')
    a(f'<rect x="120" y="1470" width="200" height="290" fill="#04060a"/>')   # gate gap (gate leaf = page item)
    a('<path d="M0,1760 L1080,1760 L1080,1920 L0,1920 Z" fill="#081008"/>')
    a('<rect width="1080" height="1920" fill="url(#vigN)"/>')

def bg_street(d):
    """the street out front: two rows of terraced houses converge to the far end where the police lights appear (540, 1040)."""
    a = d.a; R = d.R; defs(d)
    a('<rect width="1080" height="1920" fill="url(#skyN)"/>')
    VX, VY = 540, 1040
    def P(side, u, h):   # u: 0 near .. 1 far along the street, h: height above the pavement (near px)
        k = 1 - u * .93; x = VX + side * (40 + 560 * k); y = VY + 760 * k; return x, y - h * k
    for side in (-1, 1):
        # facade band
        pts = [P(side, 0, 0), P(side, 1, 0), P(side, 1, 1300), P(side, 0, 1300)]
        a(f'<path d="{poly(pts)}" fill="#1a1620" stroke="{OL}" stroke-width="5"/>')
        a(f'<path d="{poly([P(side, 0, 1300), P(side, 1, 1300), P(side, 1, 1480), P(side, 0, 1480)])}" fill="#0c0c14" stroke="{OL}" stroke-width="5"/>')   # roofs
        for n in range(12):
            u0, u1 = n / 12, (n + 1) / 12
            a(f'<path d="M{f(P(side, u0, 0)[0])},{f(P(side, u0, 0)[1])} L{f(P(side, u0, 1480)[0])},{f(P(side, u0, 1480)[1])}" stroke="#000" stroke-width="4" opacity=".6"/>')
            for fl, (h0, h1) in enumerate(((150, 520), (760, 1100))):
                ua, ub = u0 + (u1 - u0) * .2, u0 + (u1 - u0) * .55
                lit = R.random() < .22
                q = [P(side, ua, h0), P(side, ub, h0), P(side, ub, h1), P(side, ua, h1)]
                a(f'<path d="{poly(q)}" fill="{"#e8c070" if lit else "#0a1020"}" opacity="{".6" if lit else ".9"}" stroke="{OL}" stroke-width="3"/>')
            ud0, ud1 = u0 + (u1 - u0) * .65, u0 + (u1 - u0) * .88
            a(f'<path d="{poly([P(side, ud0, 0), P(side, ud1, 0), P(side, ud1, 600), P(side, ud0, 600)])}" fill="#2a1a1a" stroke="{OL}" stroke-width="3"/>')
    # pavements + road
    a(f'<path d="M0,1920 L{VX - 40 - 40},{VY + 53} L{VX + 80},{VY + 53} L1080,1920 Z" fill="#16161e" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M140,1920 L{VX - 30},{VY + 53} L{VX + 30},{VY + 53} L940,1920 Z" fill="#101016"/>')
    a(f'<path d="M{VX},{VY + 53} L{VX},1920" stroke="#d8d8c0" stroke-width="10" stroke-dasharray="70 80" opacity=".45"/>')
    a('<path d="M300,1920 L530,1100 L550,1100 L780,1920 Z" fill="#9ab8ff" opacity=".05"/>')
    for side in (-1, 1):
        for u in (.05, .35, .65):
            x, y = P(side, u, 0); x2, y2 = P(side, u, 1150); k = 1 - u * .93; xi = x - side * 120 * k
            a(f'<path d="M{f(xi)},{f(y + 40 * k)} L{f(xi)},{f(y2)} L{f(xi - side * 60 * k)},{f(y2)}" stroke="#202028" stroke-width="{f(16 * k + 3)}" fill="none"/>')
            a(f'<circle cx="{f(xi - side * 60 * k)}" cy="{f(y2 + 14 * k)}" r="{f(170 * k + 20)}" fill="url(#moonL)"/>')
    # a parked car, near left
    a(f'<path d="M150,1700 L190,1600 Q210,1570 260,1570 L430,1570 Q470,1570 490,1600 L540,1700 L540,1780 L150,1780 Z" fill="#2a3040" stroke="{OL}" stroke-width="6"/><path d="M210,1600 L470,1600 L500,1680 L190,1680 Z" fill="#0a1020" stroke="{OL}" stroke-width="4"/>')
    for wx in (220, 470): a(f'<circle cx="{wx}" cy="1780" r="40" fill="#0a0a0e" stroke="{OL}" stroke-width="5"/>')
    a('<rect width="1080" height="1920" fill="url(#vigN)"/>')

def bg_wardIn(d):
    """inside the wardrobe: hanging clothes, a sleeping bag, wrappers, tally marks. A torch mask lights it."""
    a = d.a; R = d.R; defs(d)
    a('<rect width="1080" height="1920" fill="#2a1e16"/>')
    for j in range(14): a(f'<path d="M{j * 80},0 L{j * 80},1920" stroke="#000" stroke-width="4" opacity=".3"/>')
    a(f'<rect x="0" y="160" width="1080" height="24" fill="#8a8a90" stroke="{OL}" stroke-width="5"/>')
    for k in range(7):
        x = 90 + k * 140; c = R.choice(['#3a4a6a', '#6a2a2a', '#2a5a3a', '#5a5a5a', '#3a3a3a'])
        a(f'<path d="M{x},184 L{x},210 M{x - 50},250 L{x},210 L{x + 50},250" stroke="#b0b0b8" stroke-width="5" fill="none"/>')
        a(f'<path d="M{x - 70},250 L{x + 70},250 L{x + 80},{620 + (k % 3) * 60} L{x - 80},{620 + (k % 3) * 60} Z" fill="{c}" stroke="{OL}" stroke-width="6"/>')
    # tally marks scratched into the side wall: weeks
    for g in range(6):
        gx, gy = 120 + (g % 3) * 300, 820 + (g // 3) * 170
        for i in range(4): a(f'<path d="M{gx + i * 34},{gy} L{gx + i * 34 + 6},{gy + 110}" stroke="#d8c8a8" stroke-width="9" stroke-linecap="round"/>')
        a(f'<path d="M{gx - 14},{gy + 80} L{gx + 120},{gy + 26}" stroke="#d8c8a8" stroke-width="9" stroke-linecap="round"/>')
    # floor: sleeping bag + wrappers + a can
    a(f'<path d="M40,1500 Q300,1380 700,1440 Q1000,1480 1060,1640 L1060,1920 L20,1920 Z" fill="#2a4a2a" stroke="{OL}" stroke-width="8"/>')
    for k in range(6): a(f'<path d="M{80 + k * 160},1470 q40,200 -20,440" stroke="#000" stroke-width="6" opacity=".35" fill="none"/>')
    a(f'<path d="M120,1460 Q240,1400 380,1450 Q300,1530 140,1520 Z" fill="#c8c0a8" stroke="{OL}" stroke-width="6"/>')   # pillow
    for x, y, c, r in ((600, 1580, '#c03a2a', -14), (820, 1700, '#e8c040', 22), (420, 1760, '#3a7ac0', 8)):
        a(f'<path d="M{x - 60},{y - 34} L{x + 60},{y - 40} L{x + 56},{y + 36} L{x - 58},{y + 30} Z" fill="{c}" stroke="{OL}" stroke-width="5" transform="rotate({r} {x} {y})"/>')
    a(f'<rect x="900" y="1500" width="70" height="120" rx="10" fill="#b0b8c0" stroke="{OL}" stroke-width="5" transform="rotate(70 935 1560)"/>')
