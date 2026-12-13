# stickchoice main YouTube banner, 2560x1440. Mobile safe area: x 507-2053, y 508-931 (desktop shows the full width of that band).
import math, random, base64
R = random.Random(4)
FONT = base64.b64encode(open('/home/user/Videos/work/legend/font/package/files/anton-latin-400-normal.woff2', 'rb').read()).decode()
O = []; a = O.append
OUT = '#0b0d18'

def seg(pts, col, w):   # a stickman limb: dark outline under a coloured stroke
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return (f'<path d="{d}" stroke="{OUT}" stroke-width="{w + 12}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')

def stick(x, y, s, col, P, face='grin', look=0, crown=False, flip=False):
    """P: dict of joints relative to the hip (0,0), y up negative. Head centre P['head']."""
    g = [f'<g transform="translate({x},{y}) scale({-s if flip else s},{s})">']
    w = 26
    for k in ('legB', 'armB'): g.append(seg(P[k], col, w))
    g.append(seg([(0, 0), P['neck']], col, w + 4))
    for k in ('legF', 'armF'): g.append(seg(P[k], col, w))
    hx, hy = P['head']; r = 50
    g.append(f'<circle cx="{hx}" cy="{hy}" r="{r}" fill="#fffdf6" stroke="{OUT}" stroke-width="7"/>')
    ex = hx + look * 10
    for sd in (-1, 1):
        g.append(f'<ellipse cx="{ex + sd * 17}" cy="{hy - 6}" rx="9" ry="12" fill="{OUT}"/><circle cx="{ex + sd * 17 + 3}" cy="{hy - 10}" r="3.5" fill="#fff"/>')
    if face == 'grin':
        g.append(f'<path d="M{ex - 22},{hy - 28} L{ex - 6},{hy - 22} M{ex + 6},{hy - 22} L{ex + 22},{hy - 28}" stroke="{OUT}" stroke-width="6" stroke-linecap="round"/>')
        g.append(f'<path d="M{ex - 20},{hy + 14} Q{ex},{hy + 34} {ex + 22},{hy + 12}" stroke="{OUT}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    elif face == 'shock':
        g.append(f'<ellipse cx="{ex}" cy="{hy + 22}" rx="10" ry="13" fill="{OUT}"/>')
    elif face == 'scared':
        g.append(f'<path d="M{ex - 16},{hy + 22} q6,-7 11,0 t11,0 t11,0" stroke="{OUT}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    if crown:
        cy = hy - r + 6
        g.append(f'<path d="M{hx - 38},{cy} L{hx - 44},{cy - 52} L{hx - 18},{cy - 26} L{hx},{cy - 62} L{hx + 18},{cy - 26} L{hx + 44},{cy - 52} L{hx + 38},{cy} Z" fill="#ffc83a" stroke="{OUT}" stroke-width="7" stroke-linejoin="round"/>')
        for cx_ in (-44, 0, 44): g.append(f'<circle cx="{hx + cx_}" cy="{cy - (52 if cx_ else 62)}" r="8" fill="#ff4a4a" stroke="{OUT}" stroke-width="4"/>')
    g.append('</g>'); return ''.join(g)

HERO = dict(neck=(4, -120), head=(8, -178), legF=[(0, 0), (30, 70), (52, 140)], legB=[(0, 0), (-34, 66), (-56, 140)],
            armF=[(2, -108), (58, -150), (84, -214)], armB=[(2, -108), (-48, -72), (-20, -44)])
def run(ph):
    c, s_ = math.cos(ph), math.sin(ph)
    return dict(neck=(26, -116), head=(42, -170),
                legF=[(0, 0), (40 + 30 * c, 52), (20 + 70 * c, 120 - 20 * max(0, s_))], legB=[(0, 0), (-10 - 30 * c, 64), (-60 - 50 * c, 104)],
                armF=[(22, -104), (60 - 20 * c, -66), (96 - 10 * c, -90)], armB=[(22, -104), (-20 + 20 * c, -70), (-50 + 10 * c, -40)])
FALL = dict(neck=(0, -116), head=(0, -172), legF=[(0, 0), (54, 40), (70, 110)], legB=[(0, 0), (-50, 44), (-60, 110)],
            armF=[(0, -104), (70, -140), (120, -150)], armB=[(0, -104), (-70, -140), (-120, -160)])

# ---- background: dusk-to-night sky, warm centre glow, stars
a(f'''<defs><style>@font-face{{font-family:Anton;src:url(data:font/woff2;base64,{FONT})}}</style>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0e22"/><stop offset=".55" stop-color="#1c2552"/><stop offset="1" stop-color="#2c2350"/></linearGradient>
<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffb24a" stop-opacity=".55"/><stop offset=".55" stop-color="#ff7a3a" stop-opacity=".12"/><stop offset="1" stop-color="#ff7a3a" stop-opacity="0"/></radialGradient>
<radialGradient id="moon" cx=".4" cy=".4" r=".6"><stop offset="0" stop-color="#fff8e0"/><stop offset="1" stop-color="#cfc6a8"/></radialGradient>
<radialGradient id="hole" cx=".5" cy=".5" r=".5"><stop offset=".28" stop-color="#000"/><stop offset=".36" stop-color="#ffd27a"/><stop offset=".5" stop-color="#ff6a2a" stop-opacity=".8"/><stop offset="1" stop-color="#6a2aff" stop-opacity="0"/></radialGradient>
<radialGradient id="lava" cx=".5" cy="0" r="1"><stop offset="0" stop-color="#ffd23a"/><stop offset=".5" stop-color="#ff5a1a"/><stop offset="1" stop-color="#a0140a"/></radialGradient>
<filter id="b30" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"/></filter>
<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="12" stdDeviation="10" flood-color="#000" flood-opacity=".7"/></filter></defs>''')
a('<rect width="2560" height="1440" fill="url(#sky)"/>')
for i in range(220):
    a(f'<circle cx="{R.uniform(0,2560):.0f}" cy="{R.uniform(0,1100):.0f}" r="{R.uniform(1.5,4):.1f}" fill="#fff" opacity="{R.uniform(.2,.8):.2f}"/>')
a('<ellipse cx="1280" cy="720" rx="900" ry="420" fill="url(#glow)"/>')

# ---- left side: haunted mansion under the moon, a ghost
a('<circle cx="250" cy="600" r="120" fill="url(#moon)"/><circle cx="250" cy="600" r="200" fill="#fff4c8" opacity=".12" filter="url(#b30)"/>')
a(f'<path d="M40,1440 L40,760 L120,700 L120,640 L150,640 L150,700 L230,760 L230,720 L330,640 L430,720 L430,1440 Z" fill="#141633" stroke="{OUT}" stroke-width="6"/>')
for wx, wy in ((80, 820), (170, 820), (300, 760), (360, 760), (300, 880), (360, 880), (80, 940)):
    a(f'<rect x="{wx}" y="{wy}" width="40" height="60" rx="18" fill="#ffc94a" opacity=".85" stroke="{OUT}" stroke-width="5"/>')
a(f'<path d="M420,560 C420,500 520,500 520,560 L520,650 L500,630 L482,652 L464,630 L446,652 L428,630 L420,650 Z" fill="#f4f7ff" stroke="{OUT}" stroke-width="6"/><ellipse cx="455" cy="566" rx="9" ry="13" fill="{OUT}"/><ellipse cx="487" cy="566" rx="9" ry="13" fill="{OUT}"/><ellipse cx="471" cy="598" rx="8" ry="10" fill="{OUT}"/>')

# ---- right side: a black hole swallowing a stickman (the what-if videos)
a('<circle cx="2330" cy="640" r="260" fill="url(#hole)"/><ellipse cx="2330" cy="640" rx="300" ry="46" fill="none" stroke="#ffcf7a" stroke-width="10" opacity=".7" transform="rotate(-14 2330 640)"/>')
a(stick(2330, 560, 0.5, '#e8e8f0', FALL, face='shock', look=1))

# ---- bottom band (TV view): volcano + pirate ship silhouettes and a running pack
a(f'<path d="M0,1440 L0,1150 L300,1150 L470,960 L540,960 L720,1150 L2560,1150 L2560,1440 Z" fill="#100f24"/>')
a(f'<path d="M1880,1050 L2300,1050 C2290,1110 2250,1140 2200,1150 L1960,1150 C1920,1130 1890,1100 1880,1050 Z" fill="#2a1d18" stroke="{OUT}" stroke-width="6"/><path d="M1900,1078 L2286,1078" stroke="#4a3426" stroke-width="6"/>')
for k in range(4): a(f'<circle cx="{1980 + k*70}" cy="1104" r="11" fill="#ffc94a" opacity=".8" stroke="{OUT}" stroke-width="4"/>')
a(f'<path d="M470,960 L540,960 L560,1020 L520,1000 L490,1030 Z" fill="url(#lava)"/><ellipse cx="505" cy="950" rx="90" ry="40" fill="#ff6a2a" opacity=".35" filter="url(#b30)"/>')
a(f'<path d="M2040,1050 L2040,880 M2160,1050 L2160,860" stroke="#2a1d18" stroke-width="10"/><path d="M2000,900 C2040,920 2080,920 2100,900 L2096,1010 C2070,1024 2030,1024 2004,1010 Z M2120,880 C2160,900 2200,900 2220,880 L2216,1010 C2190,1024 2150,1024 2124,1010 Z" fill="#d8ccb0" opacity=".75" stroke="#0b0d18" stroke-width="5"/>')
a(f'<rect x="0" y="1150" width="2560" height="290" fill="#191433"/><path d="M0,1150 L2560,1150" stroke="#3a2f6a" stroke-width="6"/>')
COLS = ['#4fa3ff', '#ff5aa8', '#3ec46d', '#2ec7b8', '#e8e85a', '#ffcf33', '#ff6a3a', '#ff9a2a', '#5a6aff', '#b07aff', '#c98a4b', '#f0f0f0']
for i, c in enumerate(COLS):
    a(stick(720 + i * 100 + R.uniform(-10, 10), 1330 + (i % 2) * 24, 0.48, c, run(i * 1.3), face='scared' if i % 3 else 'grin', look=1))

# ---- centre (safe area): the two mascots + the name
a(stick(660, 796, 0.92, '#ff3b3b', HERO, face='grin', look=0.6, crown=True))
a(stick(1900, 796, 0.92, '#3b7bff', HERO, face='grin', look=0.6, flip=True))
# pencil between them, like the profile picture
a(f'<g transform="translate(1280 530) rotate(-90)"><path d="M0,-26 L190,-26 L190,26 L0,26 Z" fill="#ffc83a" stroke="{OUT}" stroke-width="7"/><path d="M190,-26 L240,0 L190,26 Z" fill="#f4d7a8" stroke="{OUT}" stroke-width="7" stroke-linejoin="round"/><path d="M226,-8 L240,0 L226,8 Z" fill="{OUT}"/><path d="M-40,-26 L0,-26 L0,26 L-40,26 Z" fill="#ff8aa0" stroke="{OUT}" stroke-width="7"/><path d="M0,-8 L190,-8" stroke="#e0a020" stroke-width="5"/></g>') if False else None
a('<g font-family="Anton" text-anchor="middle" filter="url(#sh)">')
a(f'<text x="1280" y="712" font-size="186" fill="#fff" stroke="{OUT}" stroke-width="22" paint-order="stroke" letter-spacing="6">STICK<tspan fill="#ffc83a">CHOICE</tspan></text>')
a(f'<text x="1280" y="798" font-size="58" fill="#ffffff" stroke="{OUT}" stroke-width="14" paint-order="stroke" letter-spacing="5">BATTLES <tspan fill="#ff4a4a">·</tspan> STORIES <tspan fill="#ff4a4a">·</tspan> WHAT IFS</text>')
a(f'<rect x="1030" y="828" width="500" height="56" rx="28" fill="#ff3b3b" stroke="{OUT}" stroke-width="6"/><text x="1280" y="869" font-size="38" fill="#fff" letter-spacing="4">NEW SHORTS EVERY DAY</text>')
a('</g>')
svg = '<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 2560 1440">' + ''.join(x for x in O if x) + '</svg>'
open('/home/user/Videos/work/brand/yt_banner.html', 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8"></head><body style="margin:0">' + svg + '</body></html>')
