# Midnight Breach: 60-second format, 0-10 s hook. Backgrounds + lineup template + the live-rig SVG scenes.
import math, json, sys, base64, os
from lib import *
import lib
from characters import jack, constable as cst, black_shuck as bs

# ---------------------------------------------------------------- backgrounds (rendered once to PNG)
def storm_sky(d, h=1300):
    a = d.a; R = d.R
    a(f'<rect width="1080" height="1920" fill="url(#sky)"/>')
    a('<ellipse cx="540" cy="380" rx="520" ry="260" fill="#6a7cb8" opacity=".22" filter="url(#blur40)"/>')   # lightning-lit cloud core
    for i, (bf, seed, op, col) in enumerate((('0.0025 0.008', 3, .9, '0.03 0.035 0.06'), ('0.006 0.016', 8, .35, '0.30 0.36 0.55'))):
        a(f'<filter id="cl{i}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="{bf}" numOctaves="5" seed="{seed}"/>'
          f'<feColorMatrix type="matrix" values="0 0 0 0 {col.split()[0]}  0 0 0 0 {col.split()[1]}  0 0 0 0 {col.split()[2]}  0 0 0 -2.6 1.75"/></filter>')
        a(f'<rect width="1080" height="{h}" filter="url(#cl{i})" opacity="{op}"/>')
    a(f'<rect width="1080" height="{h}" fill="url(#skyFade)"/>')
    a('<linearGradient id="skyFade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03040a" stop-opacity=".8"/><stop offset=".5" stop-color="#03040a" stop-opacity="0"/></linearGradient>')

def ground(d, y0):
    a = d.a; R = d.R
    a(f'<rect x="0" y="{y0}" width="1080" height="{1920 - y0}" fill="#101219"/>')
    for j in range(12):
        y = y0 + 10 + j * j * 3.2 + j * 10; h = 8 + j * 2.6
        for i in range(10 + j % 2):
            x = (i + (0.5 if j % 2 else 0)) * 1080 / 10 + R.uniform(-8, 8)
            a(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(38 + j*3)}" ry="{f(h*0.55)}" fill="#1c1f29" stroke="#08090d" stroke-width="3"/>')
    for _ in range(5): a(f'<ellipse cx="{f(R.uniform(100,980))}" cy="{f(R.uniform(y0+120, 1880))}" rx="{f(R.uniform(80,200))}" ry="{f(R.uniform(10,22))}" fill="#4a5a88" opacity=".25"/>')   # puddles
    for _ in range(16): a(f'<ellipse cx="{f(R.uniform(0,1080))}" cy="{f(R.uniform(y0-120, y0+260))}" rx="{f(R.uniform(140,320))}" ry="{f(R.uniform(18,40))}" fill="#9aa8c8" opacity=".09" filter="url(#blur8)"/>')

def bg_lineup(d):
    a = d.a; R = d.R
    storm_sky(d)
    # London skyline, 1837: St Paul's dome, spires, chimney pots
    sk = 'M0,1330 L0,1180 L60,1180 L60,1130 L90,1130 L90,1180 L170,1160 L230,1190 L230,1100 L250,1060 L270,1100 L270,1190 L350,1170 L380,1120 L400,1120 L400,1060'
    sk += ' C400,990 460,950 540,945 C620,950 680,990 680,1060 L680,1120 L700,1120 L730,1170 L820,1160 L820,1080 L838,1030 L856,1080 L856,1170 L930,1180 L960,1140 L990,1140 L990,1180 L1080,1170 L1080,1330 Z'
    a(f'<path d="{sk}" fill="#0b0d16" stroke="#040406" stroke-width="4"/>')
    a('<path d="M532,945 L532,905 L548,905 L548,945 Z M540,905 L540,872" fill="#0b0d16" stroke="#0b0d16" stroke-width="6"/><circle cx="540" cy="868" r="8" fill="#0b0d16"/>')
    a('<path d="M402,1060 C410,1000 470,958 540,952 C610,958 670,1000 678,1060" stroke="#6a7cb8" stroke-width="3" fill="none" opacity=".35"/>')   # rim on the dome
    for k in range(18): a(f'<rect x="{30 + k*58}" y="{1200 + (k%4)*22}" width="10" height="16" fill="#ffc86a" opacity="{.2 + (k%5)*.12:.2f}"/>')
    a('<rect x="0" y="1150" width="1080" height="240" fill="#9aa8c8" opacity=".14" filter="url(#blur40)"/>')
    ground(d, 1330)

def bg_church(d):
    a = d.a; R = d.R
    storm_sky(d)
    # church: knapped-flint wall, a tall gothic arch, the scorched door of Blythburgh (1577)
    a('<path d="M-20,520 L620,520 L620,1460 L-20,1460 Z" fill="#1d1f26" stroke="#040406" stroke-width="5"/>')
    a('<path d="M620,560 L760,600 L760,1460 L620,1460 Z" fill="#121318" stroke="#040406" stroke-width="5"/>')
    a('<path d="M-20,520 L300,380 L620,520 Z" fill="#14151b" stroke="#040406" stroke-width="5"/>')   # roof gable
    for _ in range(260):   # flints
        x, y = R.uniform(0, 610), R.uniform(530, 1450); r = R.uniform(6, 14)
        a(f'<path d="{poly([(x - r, y), (x - r*0.3, y - r*0.8), (x + r*0.8, y - r*0.4), (x + r*0.6, y + r*0.7), (x - r*0.5, y + r*0.8)])}" fill="hsl(222,{R.randint(5,12)}%,{R.randint(12,20)}%)" stroke="#0a0b0e" stroke-width="2"/>')
    a('<rect x="-20" y="520" width="640" height="940" filter="url(#grime)" opacity=".35"/>')
    # stained-glass window glowing ember red
    a('<path d="M380,620 L380,780 L520,780 L520,620 C520,560 450,520 450,520 C450,520 380,560 380,620 Z" fill="#3a0a10" stroke="#0a0b0e" stroke-width="10"/>')
    a('<path d="M450,530 L450,780 M380,690 L520,690 M410,620 L490,620" stroke="#0a0b0e" stroke-width="6"/><circle cx="450" cy="660" r="140" fill="#ff3020" opacity=".18" filter="url(#blur40)"/>')
    # the arched doorway + door with iron straps and burn/claw scorch marks
    a('<path d="M90,1460 L90,1080 C90,960 170,890 240,880 C310,890 390,960 390,1080 L390,1460 Z" fill="#0a0b0e" stroke="#040406" stroke-width="6"/>')
    a('<path d="M110,1460 L110,1085 C110,980 180,915 240,906 C300,915 370,980 370,1085 L370,1460 Z" fill="#2a1a12" stroke="#040406" stroke-width="4"/>')
    for k in range(5): a(f'<path d="M{130 + k*48},{1460} L{130 + k*48},{960 + abs(2-k)*24}" stroke="#1a0f0a" stroke-width="5"/>')
    for y in (1040, 1200, 1360): a(f'<rect x="110" y="{y}" width="260" height="16" fill="#1a1c22" stroke="#040406" stroke-width="3"/>')
    for k in range(4):   # the scorch marks, still glowing at the edges
        x0 = 150 + k * 46; a(f'<path d="M{x0},1110 L{x0 + 30},1190 L{x0 + 18},1260 L{x0 + 44},1330" stroke="#050302" stroke-width="16" fill="none" stroke-linejoin="miter"/><path d="M{x0},1110 L{x0 + 30},1190 L{x0 + 18},1260 L{x0 + 44},1330" stroke="#ff5a1a" stroke-width="3" fill="none" opacity=".55"/>')
    a('<circle cx="240" cy="1220" r="170" fill="#ff5a1a" opacity=".08" filter="url(#blur40)"/>')
    a('<path d="M600,1470 L600,1330 C700,1300 760,1340 820,1320 L840,1250 L850,1320 C920,1300 1000,1330 1100,1310 L1100,1470 Z" fill="#090a10" stroke="#040406" stroke-width="4"/>')   # yew + hill silhouette
    # gravestones, leaning
    for gx, gy, w, h, rot in ((800, 1470, 110, 200, -6), (980, 1480, 90, 160, 8), (700, 1500, 70, 120, 4), (40, 1520, 90, 150, -10)):
        a(f'<g transform="translate({gx},{gy}) rotate({rot})"><path d="M{-w/2},0 L{-w/2},{-h + w/2} C{-w/2},{-h} {w/2},{-h} {w/2},{-h + w/2} L{w/2},0 Z" fill="#2a2d36" stroke="#040406" stroke-width="5"/><path d="M{-w/2 + 8},{-h + w/2} C{-w/2 + 8},{-h + 8} {w/2 - 8},{-h + 8} {w/2 - 8},{-h + w/2}" stroke="#6a7cb8" stroke-width="3" fill="none" opacity=".35"/><path d="M-12,{-h*0.6} L12,{-h*0.6} M0,{-h*0.75} L0,{-h*0.4}" stroke="#14161c" stroke-width="7"/></g>')
    a('<rect x="0" y="1460" width="1080" height="460" fill="#0e1012"/>')
    for _ in range(140):
        x, y = R.uniform(-20, 1100), R.uniform(1450, 1900); h = R.uniform(14, 40)
        a(f'<path d="M{f(x-10)},{f(y)} L{f(x-4)},{f(y-h)} L{f(x)},{f(y-4)} L{f(x+5)},{f(y-h*0.8)} L{f(x+10)},{f(y)} Z" fill="#161a1c" stroke="#07080a" stroke-width="2"/>')
    for _ in range(14): a(f'<ellipse cx="{f(R.uniform(0,1080))}" cy="{f(R.uniform(1380, 1700))}" rx="{f(R.uniform(160,340))}" ry="{f(R.uniform(20,44))}" fill="#9aa8c8" opacity=".10" filter="url(#blur8)"/>')

# ---------------------------------------------------------------- lineup template (3 or 4 characters)
SLOTS = {   # (x, y, scale, tag_x, tag_y) per character, in draw order (back to front)
    3: [(540, 620, 0.88, 540, 905), (820, 1580, 0.7, 800, 1700), (250, 1580, 0.74, 260, 1700)],
    4: [(300, 520, 0.45, 300, 780), (780, 560, 0.45, 780, 800), (810, 1450, 0.5, 800, 1560), (300, 1260, 0.46, 290, 1560)],
}
ROLE_COL = {'HUNTER': '#ff2a2a', 'OMEN': '#ff2a2a', 'PROTECTOR': '#2ee06a'}
def lineup(d, cast, prefix='L'):
    """cast: list of dicts {rig, name, sub, role}. rig(d, x, y, s, P) draws an animatable character."""
    a = d.a; slots = SLOTS[len(cast)]
    for i, (c, (x, y, s, tx, ty)) in enumerate(zip(cast, slots)):   # spotlight cones, tinted by role
        col = '#ff4a3a' if c['role'] != 'PROTECTOR' else '#ffe2a0'
        a(f'<g id="{prefix}_spot{i}" data-px="{x}" data-py="0"><path d="M{x-40},0 L{x+40},0 L{x+260},{y+120} L{x-260},{y+120} Z" fill="{col}" opacity=".16" filter="url(#blur20)"/><ellipse cx="{x}" cy="{y+60}" rx="240" ry="40" fill="{col}" opacity=".18" filter="url(#blur20)"/></g>')
    for i, (c, (x, y, s, tx, ty)) in enumerate(zip(cast, slots)):
        c['rig'](d, x, y, s, f'{prefix}{i}')
    for i, (c, (x, y, s, tx, ty)) in enumerate(zip(cast, slots)):   # name tags (lineup only)
        col = ROLE_COL[c['role']]; w = max(300, 30 * len(c['name']) + 60)
        a(f'<g id="{prefix}_tag{i}" data-px="{tx}" data-py="{ty}" font-family="Anton" filter="url(#drop)"><rect x="{tx - w/2}" y="{ty - 50}" width="{w}" height="108" rx="12" fill="#0b0c12" stroke="{col}" stroke-width="5"/>'
          f'<text x="{tx}" y="{ty + 8}" text-anchor="middle" font-size="54" fill="#fff" letter-spacing="2">{c["name"]}</text><text x="{tx}" y="{ty + 44}" text-anchor="middle" font-size="26" fill="{col}" letter-spacing="5">{c["role"]} · {c["sub"]}</text></g>')

CAST = [
    {'rig': lambda d, x, y, s, P: jack.rig(d, x, y, s, 0, 'rimCoolSoft', P), 'name': 'SPRING-HEELED JACK', 'sub': 'LONDON 1837', 'role': 'HUNTER', 'kind': 'jack'},
    {'rig': lambda d, x, y, s, P: bs.rig(d, x, y, s, P=P), 'name': 'BLACK SHUCK', 'sub': 'THE DEATH OMEN', 'role': 'HUNTER', 'kind': 'shuck'},
    {'rig': lambda d, x, y, s, P: cst.rig(d, x, y, s, 'rimWarmSoft', P), 'name': 'THE CONSTABLE', 'sub': 'YOUR ONLY SHIELD', 'role': 'PROTECTOR', 'kind': 'cst'},
]

def bolt(d, x0, y0, n, R):
    pts = [(x0, y0)]; x, y = x0, y0
    for _ in range(n): x += R.uniform(-60, 60); y += R.uniform(50, 90); pts.append((x, y))
    p = 'M' + ' L'.join(f'{f(px)},{f(py)}' for px, py in pts)
    return f'<path d="{p}" stroke="#cfe0ff" stroke-width="14" fill="none" opacity=".5" filter="url(#blur8)"/><path d="{p}" stroke="#ffffff" stroke-width="4" fill="none"/>'

def img(name, path):
    return f'<image id="{name}" href="data:image/png;base64,{base64.b64encode(open(path, "rb").read()).decode()}" x="0" y="0" width="1080" height="1920"/>'

if __name__ == '__main__':
    os.makedirs('layers', exist_ok=True)
    if 'bg' in sys.argv:
        for n, fn in (('lineup_bg', bg_lineup), ('church_bg', bg_church)):
            d = Doc(sum(map(ord, n))); fn(d); d.save('layers/' + n)
        print('bg html written'); sys.exit()
    # ---- the hook page: one SVG, every scene live (rigs animate in hook.js)
    d = Doc(99); a = d.a; R = d.R
    a('<g id="cam">')
    a('<g id="sc_lineup">' + img('i_lineup', 'layers/lineup_bg.png'))
    a(f'<g id="boltA" opacity="0">{bolt(d, 260, 0, 9, R)}</g><g id="boltB" opacity="0">{bolt(d, 820, 0, 8, R)}</g>')
    lineup(d, CAST)
    a('</g>')
    a('<g id="sc_jack" display="none">' + img('i_sky', 'layers/sky.png')); jack.rig(d, 540, 900, 1.05, 0, 'rimCoolSoft', 'J'); a('</g>')
    a('<g id="sc_shuck" display="none">' + img('i_church', 'layers/church_bg.png')); a(f'<g id="boltC" opacity="0">{bolt(d, 700, 0, 7, R)}</g>'); bs.rig(d, 640, 1470, 0.95, P='S'); a('</g>')
    a('<g id="sc_cst" display="none">' + img('i_street', 'layers/street.png') + '<g id="C_light" opacity=".5">' + img('i_light', 'layers/light.png') + '</g>'); cst.rig(d, 800, 1450, 0.98, 'rimCoolR', 'C'); a('</g>')
    a('<g id="sc_dark" display="none"><rect width="1080" height="1920" fill="#000"/>')
    a('<g id="D_j" data-px="540" data-py="640">'); jack.eyes(d, 540, 640, 0.9); a('</g>')
    a('<g id="D_s" data-px="560" data-py="1495"><g filter="url(#eyeGlow)">' + ''.join(f'<path d="M{x-70},1500 L{x-10},1468 L{x+70},1486 L{x},1518 Z" fill="url(#shuckEye)"/><path d="M{x-4},1476 L{x+4},1476 L{x+2},1512 L{x-2},1512 Z" fill="#200"/>' for x in (430, 690)) + '</g><ellipse cx="560" cy="1495" rx="340" ry="100" fill="#ff1010" opacity=".2" filter="url(#blur40)"/></g>')
    a('</g>')
    a('</g>')   # cam
    a(img('i_grade', 'layers/grade.png').replace('<image', '<image opacity="1"'))
    a('<g id="redv" opacity="0">' + img('i_redvig', 'layers/redvig.png') + '</g>')
    a('<g id="hdr" font-family="Anton" text-anchor="middle" filter="url(#drop)"><text x="540" y="150" font-size="44" fill="#c9cfdc" letter-spacing="14">LONDON · 1837</text>'
      '<text x="540" y="262" font-size="112" fill="#fff" stroke="#000" stroke-width="16" paint-order="stroke" letter-spacing="2">WHO HUNTS <tspan fill="#ff2a2a">YOU?</tspan></text></g>')
    a('<rect id="flash" width="1080" height="1920" fill="#fff" opacity="0"/>')
    a('<g id="cap"></g>')
    svg = f'<svg id="S" xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>{BASE_DEFS}{lib.EXTRA}</defs>' + ''.join(d.O) + '</svg>'
    caps = json.load(open('/home/user/Videos/work/hook/caps.json'))
    ST = '/home/user/Videos/work/story/sched5.js'; s5 = open(ST).read(); s5 = s5[:s5.index('function scheduleSound')]
    js = 'window.CAPS=' + json.dumps(caps) + ';\n' + open('hook.js').read() + '\n' + open('/home/user/Videos/series/midnight-breach/audio/sound.js').read() + '\n' + s5 + '\n' + open('hook_sched.js').read()
    open('hook.html', 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8"></head><body style="margin:0;background:#000">' + svg + '<script>' + js + '</script></body></html>')
    print(len(svg) // 1000, 'KB')
