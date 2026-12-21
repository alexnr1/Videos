# "SCP-096: The Shy Guy" (Midnight Breach, one monster). One live SVG page: the cell-wall reel (+ the next-episode reel),
# the reveal, the facility sets, the kid ("you"), SCP-096, the burnt warning sign, the bodycam and its night-vision screen,
# the security mirror, the corridor lights going out, overlays and captions (1-3 words + a small sentence line).
import sys, os, json, math, random
sys.path[:0] = ['/home/user/Videos/series/midnight-breach', '/home/user/Videos/series/midnight-breach/characters']
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
from lib import *
import lib, kid, scp096 as s9, sets, busts

_dd = Doc(1); sets.defs(_dd)
DEFS = (BASE_DEFS + lib.EXTRA + kid.DEFS + s9.DEFS + ''.join(_dd.O) +
        '<filter id="silh"><feColorMatrix type="matrix" values="0 0 0 0 .02  0 0 0 0 .02  0 0 0 0 .04  0 0 0 1 0"/></filter>'
        '<filter id="nvF" x="-10%" y="-10%" width="120%" height="120%"><feColorMatrix type="matrix" values=".14 .24 .06 0 0  .34 .62 .14 0 .02  .14 .26 .06 0 0  0 0 0 1 0"/><feGaussianBlur stdDeviation="1.6"/></filter>'
        '<filter id="blur8" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter>'
        '<filter id="blur3" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3"/></filter>'
        '<linearGradient id="fogC" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9ab0c8" stop-opacity="0"/><stop offset=".45" stop-color="#9ab0c8" stop-opacity=".85"/><stop offset="1" stop-color="#4a5a6e" stop-opacity="1"/></linearGradient>'
        '<linearGradient id="coneC" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6d8" stop-opacity=".55"/><stop offset="1" stop-color="#fff6d8" stop-opacity="0"/></linearGradient>'
        '<linearGradient id="beamR" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff3a22" stop-opacity=".7"/><stop offset="1" stop-color="#ff3a22" stop-opacity="0"/></linearGradient>'
        '<linearGradient id="cellBack" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a4252"/><stop offset=".5" stop-color="#232833"/><stop offset="1" stop-color="#14171e"/></linearGradient>'
        '<pattern id="hazard" width="40" height="40" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="40" height="40" fill="#141414"/><rect width="20" height="40" fill="#f2c21a"/></pattern>'
        '<pattern id="scan" width="8" height="6" patternUnits="userSpaceOnUse"><rect width="8" height="2" fill="#000" opacity=".45"/></pattern>'
        '<radialGradient id="scrV" cx=".5" cy=".5" r=".72"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".85"/></radialGradient>'
        '<radialGradient id="dayV" cx=".5" cy=".5" r=".75"><stop offset="0" stop-color="#fff8ea" stop-opacity=".0"/><stop offset="1" stop-color="#fff8ea" stop-opacity=".5"/></radialGradient>'
        '<clipPath id="cellClip"><rect x="-188" y="440" width="376" height="1000"/></clipPath><clipPath id="mirClip"><circle r="100"/></clipPath>'
        '<clipPath id="camClip"><rect x="-66" y="10" width="132" height="96" rx="6"/></clipPath>')
OL = '#040406'
GEO = json.load(open('layers/geo.json'))

# ---------------------------------------------------------------- the reel: a wall of containment cells
OLD = {'JA': ('JASON', 4), 'FR': ('FREDDY', 4), 'MY': ('MICHAEL MYERS', 5), 'GF': ('GHOSTFACE', 3), 'PW': ('PENNYWISE', 5), 'SL': ('SLENDER MAN', 4),
       'CH': ('CHUCKY', 3), 'LF': ('LEATHERFACE', 4), 'SB': ('EL SILBÓN', 5), 'JK': ('SPRING-HEELED JACK', 5), 'SH': ('BLACK SHUCK', 4)}
ROST = {**OLD, **{k: (v[0], v[1]) for k, v in busts.ROSTER.items()}}
rr = random.Random(20261222); keys = [k for k in ROST if k not in ('S96', '173')]; rr.shuffle(keys)
k2 = keys[:]; rr.shuffle(k2); POOL = keys + k2
STRIP = []
for i, k in enumerate(POOL[:48]):
    STRIP.append(k)
    if i % 7 == 5: STRIP.append('EMPTY')
STRIP = STRIP + ['EMPTY', 'S96', 'EMPTY'] + POOL[48:62] + ['EMPTY', '173', 'EMPTY', POOL[62], POOL[63]]
WIN, WIN2 = STRIP.index('S96'), STRIP.index('173')

def cell(a, i, k):
    a(f'<g id="cell{i}" display="none">')
    a('<rect x="-235" y="380" width="470" height="1180" fill="#0c0e14"/>')
    a('<rect x="-190" y="440" width="380" height="1000" fill="url(#cellBack)" stroke="#040406" stroke-width="6"/>')
    for y in range(520, 1440, 120): a(f'<path d="M-188,{y} L188,{y}" stroke="#0a0c10" stroke-width="3" opacity=".6"/>')
    a('<path d="M-60,450 L60,450 L180,1440 L-180,1440 Z" fill="url(#coneC)"/>')
    a('<g clip-path="url(#cellClip)">')
    if k == 'EMPTY':   # an empty cell: open shackles, a snapped chain, scratches, fog on the floor
        a('<path d="M-60,450 L-60,700 M60,450 L60,640" stroke="#3a3e48" stroke-width="10"/><circle cx="-60" cy="720" r="22" fill="none" stroke="#5a606c" stroke-width="9"/>'
          '<path d="M60,640 l-10,18 l14,14 l-12,20" stroke="#5a606c" stroke-width="9" fill="none"/>'
          '<path d="M-150,900 l60,120 M-130,890 l60,120 M-110,884 l60,120" stroke="#0a0c10" stroke-width="7" opacity=".8"/>'
          '<path d="M90,1200 l40,-80 M110,1210 l40,-80" stroke="#0a0c10" stroke-width="6" opacity=".7"/>')
    else:
        a(f'<image href="layers/p_{k}.png" x="-210" y="660" width="420" height="420"/>')
    a('<rect x="-190" y="1010" width="380" height="440" fill="url(#fogC)"/>')
    a('</g>')
    a('<rect x="-188" y="442" width="376" height="996" fill="url(#glass)" opacity=".7"/><path d="M-150,470 L-60,470 L-170,1000 Z" fill="#fff" opacity=".05"/>')
    for sx in (-1, 1): a(f'<rect x="{-226 if sx < 0 else 190}" y="420" width="36" height="1060" fill="url(#hazard)" stroke="#040406" stroke-width="5"/>')
    a('<rect x="-226" y="404" width="452" height="44" fill="#2a2e38" stroke="#040406" stroke-width="5"/><rect x="-40" y="404" width="80" height="24" fill="#fff6d8"/><circle cx="0" cy="452" r="70" fill="url(#warm)" opacity=".5"/>')
    a('<rect x="-226" y="1440" width="452" height="70" fill="#2a2e38" stroke="#040406" stroke-width="5"/>')
    if k == 'EMPTY': plate, col, name = 'NO THREAT', '#6ae08a', 'EMPTY'
    else:
        name, thr = ROST[k]; plate, col = ('THREAT: EXTREME', '#ff3a2a') if thr >= 5 else (('THREAT: HIGH', '#ff8a1e') if thr == 4 else ('THREAT: MODERATE', '#c8b03a'))
    a(f'<rect x="-170" y="1456" width="340" height="40" rx="6" fill="#0a0a0e" stroke="{col}" stroke-width="3"/><text x="0" y="1486" text-anchor="middle" font-family="Anton" font-size="26" fill="{col}" letter-spacing="2">{plate}</text>')
    fs = 34 if len(name) <= 11 else (26 if len(name) <= 15 else 21)
    a(f'<rect x="-150" y="486" width="300" height="52" rx="6" fill="#0a0a0e" stroke="#6a7488" stroke-width="3"/><text x="0" y="{524 if fs > 30 else 520}" text-anchor="middle" font-family="Anton" font-size="{fs}" fill="#e8ecf4" letter-spacing="2">{name}</text>')
    a('</g>')

def reel(a):
    a('<g id="reel" display="none"><rect width="1080" height="1920" fill="#06070b"/>')
    a('<rect y="1560" width="1080" height="360" fill="#101218"/><path d="M0,1560 L1080,1560" stroke="#2a2e38" stroke-width="6"/>')
    a('<g id="strip">')
    for i, k in enumerate(STRIP): cell(a, i, k)
    a('</g>')
    a('<rect y="1560" width="1080" height="360" fill="#000" opacity=".55"/>')
    a('<path d="M490,1600 L590,1600 L540,1660 Z" fill="#ff8a1e" stroke="#000" stroke-width="5"/>')
    a('<rect width="1080" height="330" fill="#000" opacity=".55"/>')
    a('<g font-family="Anton" text-anchor="middle"><text x="540" y="170" font-size="104" fill="#fff" stroke="#000" stroke-width="12" paint-order="stroke" letter-spacing="4">MIDNIGHT <tspan fill="#ff8a1e">BREACH</tspan></text>'
      '<text id="reelSub" x="540" y="250" font-size="44" fill="#cfd6e6" letter-spacing="10">WHO IS IT TONIGHT?</text></g>')
    a('<rect width="1080" height="1920" fill="url(#vig)"/>')
    a('</g>')
    # the reveal: SCP-096 alone in its cell, hands over its face, height marks (640 px a metre)
    a('<g id="reveal" display="none"><rect y="-200" width="1080" height="2200" fill="url(#cellBack)"/>')
    for y in range(-200, 1920, 150): a(f'<path d="M0,{y} L1080,{y}" stroke="#0a0c10" stroke-width="4" opacity=".6"/>')
    a('<path d="M400,-200 L680,-200 L1000,1920 L80,1920 Z" fill="url(#coneC)" opacity=".8"/><ellipse cx="540" cy="1700" rx="380" ry="60" fill="#fff6d8" opacity=".12"/>')
    for k in range(3):
        y = 1690 - k * 640
        a(f'<path d="M900,{y} L1040,{y}" stroke="#cfd6e6" stroke-width="5"/><text x="1040" y="{y - 14}" text-anchor="end" font-family="Anton" font-size="40" fill="#cfd6e6">{k}M</text>')
        for j in range(1, 5): a(f'<path d="M990,{y - j * 128} L1040,{y - j * 128}" stroke="#cfd6e6" stroke-width="3" opacity=".6"/>')
    y = 1690 - 2.38 * 640
    a(f'<g id="hmark"><path d="M760,{y:.0f} L1040,{y:.0f}" stroke="#ff8a1e" stroke-width="7" stroke-dasharray="18 10"/><text x="1040" y="{y - 18:.0f}" text-anchor="end" font-family="Anton" font-size="62" fill="#ff8a1e" stroke="#000" stroke-width="8" paint-order="stroke">2.38M</text></g>')
    a('<rect x="0" y="-200" width="60" height="2200" fill="url(#hazard)"/>')
    a('</g>')

# ---------------------------------------------------------------- live items
def items(d):
    a = d.a; R = random.Random(96)
    # red rotating beacon on the wall (origin = mount centre)
    a(f'<g id="IT_beacon" display="none"><circle r="420" fill="url(#redL)" id="BC_glow"/><g id="BC_beam" data-px="0" data-py="0">'
      f'<path d="M0,0 L900,-170 L900,170 Z" fill="url(#beamR)"/><path d="M0,0 L900,-170 L900,170 Z" fill="url(#beamR)" transform="rotate(180)"/></g>'
      f'<rect x="-70" y="40" width="140" height="40" rx="6" fill="#2a2e36" stroke="{OL}" stroke-width="6"/><path d="M-56,40 C-60,-60 60,-60 56,40 Z" fill="url(#redB)" stroke="{OL}" stroke-width="6"/>'
      f'<path d="M-40,40 L-40,-20 M0,40 L0,-34 M40,40 L40,-20" stroke="{OL}" stroke-width="5" opacity=".7"/></g>')
    # the burnt warning sign (origin = sign centre); SG0/SG1 glow behind the two readable lines
    a('<g id="IT_sign" display="none">')
    a(f'<rect x="-330" y="-430" width="660" height="780" fill="#000" opacity=".35" transform="translate(14 16)"/>')
    sign = 'M-320,-420 L320,-420 L320,250 L290,268 L262,240 L230,300 L196,262 L150,330 L118,282 L70,346 L40,300 L-6,360 L-40,296 L-86,338 L-120,282 L-160,320 L-196,262 L-240,300 L-280,246 L-320,270 Z'
    a(f'<path d="{sign}" fill="#e8e0c8" stroke="{OL}" stroke-width="8"/>')
    a(f'<rect x="-300" y="-400" width="600" height="150" fill="#f2c21a" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M-240,-270 L-190,-370 L-140,-270 Z" fill="#141414"/><path d="M-190,-345 L-190,-305 M-190,-292 L-190,-288" stroke="#f2c21a" stroke-width="10" stroke-linecap="round"/>')
    a(f'<text x="50" y="-282" text-anchor="middle" font-family="Anton" font-size="104" fill="#141414" letter-spacing="8">WARNING</text>')
    a(f'<text x="0" y="-180" text-anchor="middle" font-family="Anton" font-size="48" fill="#8a1a10" letter-spacing="6">SCP-096 CONTAINMENT</text>')
    a(f'<rect id="SG0" x="-300" y="-150" width="600" height="200" rx="10" fill="#ff8a1e" opacity="0" filter="url(#blur8)"/>')
    a(f'<text x="0" y="-80" text-anchor="middle" font-family="Anton" font-size="84" fill="#141414" letter-spacing="2">DO NOT LOOK</text><text x="0" y="20" text-anchor="middle" font-family="Anton" font-size="84" fill="#c81a10" letter-spacing="2">AT ITS FACE.</text>')
    a(f'<rect id="SG1" x="-300" y="60" width="600" height="110" rx="10" fill="#ff8a1e" opacity="0" filter="url(#blur8)"/>')
    a(f'<text x="-292" y="140" font-family="Anton" font-size="62" fill="#141414" letter-spacing="2">NOT EVEN IN A PHO</text>')
    # scorch: the bottom right is burnt away
    a(f'<path d="M120,60 C170,40 260,70 320,60 L320,270 L290,268 L262,240 L230,300 L196,262 L150,330 L118,282 L70,346 L40,300 L-6,360 L-40,296 C-20,220 40,150 120,60 Z" fill="url(#burnG)"/>')
    a(f'<path d="M60,120 C120,90 220,110 320,96 L320,270 L290,268 L262,240 L230,300 L196,262 L150,330 L118,282 L70,346 L40,300 L-6,360 L-40,296 L-86,338 L-120,282 L-160,320 L-196,262 L-240,300 L-280,246 L-320,270 L-320,220 C-200,250 -80,200 60,120 Z" fill="#140a06" opacity=".85"/>')
    for k in range(14):
        x = R.uniform(-300, 300); y = R.uniform(180, 300); a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{R.uniform(3, 8):.0f}" fill="#ff6a1a" opacity="{R.uniform(.3, .8):.2f}"/>')
    for x in (-290, 290): a(f'<circle cx="{x}" cy="-390" r="10" fill="#8a8a8a" stroke="{OL}" stroke-width="4"/>')
    a(f'<path d="M-320,-420 L320,-420" stroke="#3a1a0a" stroke-width="6" opacity=".5"/><ellipse cx="240" cy="-300" rx="80" ry="50" fill="#3a1e0c" opacity=".35"/>')
    a('</g>')
    a('<g id="FX_ash" display="none">' + ''.join(f'<rect id="ASH{k}" width="{R.choice([5, 7, 10])}" height="{R.choice([3, 5, 6])}" fill="{R.choice(["#5a5a5a", "#3a3a3a", "#ff7a2a"])}"/>' for k in range(22)) + '</g>')
    # the guard's dropped gear (origin = floor point): helmet, flashlight, keycard, baton
    a(f'<g id="IT_gear" display="none"><ellipse cx="0" cy="10" rx="460" ry="40" fill="#000" opacity=".45"/>')
    a(f'<path d="M-380,0 C-390,-150 -160,-170 -150,-10 Z" fill="#1e2636" stroke="{OL}" stroke-width="7"/><path d="M-360,-20 C-350,-100 -200,-110 -180,-30 Z" fill="#2e3a50"/><rect x="-396" y="-14" width="262" height="24" rx="10" fill="#141820" stroke="{OL}" stroke-width="6"/>'
      f'<text x="-266" y="-60" text-anchor="middle" font-family="Anton" font-size="34" fill="#c8ccd4" opacity=".75">SECURITY</text>')
    a(f'<g transform="translate(250 -20) rotate(-8)"><path d="M0,-20 L900,-260 L900,240 L0,20 Z" fill="#fff6d8" opacity=".07"/><rect x="-190" y="-22" width="190" height="44" rx="10" fill="#2a2e36" stroke="{OL}" stroke-width="6"/>'
      f'<rect x="-10" y="-30" width="40" height="60" rx="8" fill="#3a3e48" stroke="{OL}" stroke-width="6"/><ellipse cx="30" cy="0" rx="8" ry="26" fill="#fff6d8" opacity=".8"/></g>')
    a(f'<g transform="translate(-60 0) rotate(10)"><rect x="0" y="-12" width="110" height="70" rx="8" fill="#e8e4dc" stroke="{OL}" stroke-width="5"/><rect x="10" y="0" width="34" height="40" fill="#8a9ab4"/><path d="M54,10 L96,10 M54,24 L90,24 M54,38 L80,38" stroke="#5a5a5a" stroke-width="4"/>'
      f'<path d="M55,-12 C40,-70 -40,-90 -90,-60" stroke="#c81a10" stroke-width="6" fill="none"/></g>')
    a(f'<rect x="80" y="40" width="320" height="26" rx="12" fill="#14161c" stroke="{OL}" stroke-width="5" transform="rotate(4 240 53)"/>')
    a('</g>')
    # the bodycam (origin = centre): rugged black body, lens, red REC light, a little night-vision screen
    a(f'<g id="IT_cam" display="none"><rect x="-96" y="-136" width="192" height="270" rx="26" fill="#14161c" stroke="{OL}" stroke-width="8"/>'
      f'<rect x="-86" y="-126" width="172" height="250" rx="20" fill="none" stroke="#3a3e48" stroke-width="3"/>'
      f'<circle cx="0" cy="-70" r="46" fill="#0a0a0e" stroke="#3a3e48" stroke-width="8"/><circle cx="0" cy="-70" r="26" fill="#1a2a3a"/><circle cx="-10" cy="-80" r="8" fill="#9ab4d4" opacity=".7"/>'
      f'<circle id="CAM_led" cx="64" cy="-108" r="11" fill="#ff2a1a"/><circle id="CAM_ledG" cx="64" cy="-108" r="40" fill="url(#redL)"/>'
      f'<rect x="-70" y="6" width="140" height="104" rx="8" fill="#050605" stroke="#3a3e48" stroke-width="4"/>'
      f'<g clip-path="url(#camClip)"><image href="layers/bg_corrA_nv.png" x="-70" y="-40" width="140" height="249" preserveAspectRatio="none"/><rect x="-66" y="10" width="132" height="96" fill="url(#scan)"/></g>'
      f'<circle cx="-52" cy="22" r="5" fill="#ff2a1a" id="CAM_rec"/><text x="-42" y="27" font-family="Anton" font-size="14" fill="#fff">REC</text>'
      f'<rect x="-30" y="-150" width="60" height="18" rx="4" fill="#2a2e36" stroke="{OL}" stroke-width="4"/><text x="0" y="-16" text-anchor="middle" font-family="Anton" font-size="16" fill="#5a606c" letter-spacing="3">SEC-07</text></g>')
    a('<g id="IT_gglow" display="none"><circle r="520" fill="url(#grnL)" style="mix-blend-mode:screen"/></g>')
    # the convex security mirror (origin = centre, radius 100); MIR_in holds the reflected corridor + whatever crosses it
    a(f'<g id="IT_mirror" display="none"><circle r="112" fill="#14161c" stroke="{OL}" stroke-width="8"/><g clip-path="url(#mirClip)"><rect x="-100" y="-100" width="200" height="200" fill="#0a140c"/>'
      f'<image href="layers/bg_corrA_nv.png" x="-150" y="-200" width="300" height="533" transform="scale(-1 1)" preserveAspectRatio="none" opacity=".9"/>'
      f'<g id="MIR_in"></g><circle r="100" fill="url(#scrV)" opacity=".7"/></g>'
      f'<circle r="100" fill="url(#glass)" opacity=".8"/><path d="M-70,-50 C-50,-80 -10,-92 20,-90" stroke="#dfffe8" stroke-width="6" fill="none" opacity=".35"/><circle r="100" fill="none" stroke="#3a3e48" stroke-width="6"/></g>')
    # the corridor lights seen from outside (bg_back), each can go out
    L = GEO['light']['back']
    a('<g id="IT_lightsB" display="none">' + ''.join(f'<circle id="LB{n}" cx="{x}" cy="{y}" r="{max(8, 260 * s):.1f}" fill="url(#redB)"/>' for n, (x, y, s) in L.items()) + '</g>')
    # dark "lights out" discs for bg_back (LD), drifting dust motes (MO), the top-down concrete floor you wake up on
    a('<g id="IT_lightsD" display="none">' + ''.join(f'<circle id="LD{n}" cx="{x}" cy="{y}" r="{max(14, 300 * s):.1f}" fill="#000" opacity="0" filter="url(#blur8)"/>' for n, (x, y, s) in L.items()) + '</g>')
    a('<g id="FX_mote" display="none">' + ''.join(f'<circle id="MO{k}" r="{R.choice([2, 3, 3, 4, 5])}" fill="#d8d0c8"/>' for k in range(36)) + '</g>')
    a('<g id="IT_floor" display="none"><rect x="-200" y="-200" width="1480" height="2320" fill="#1b1e25"/>')
    for k in range(0, 1920 + 400, 380): a(f'<path d="M-200,{k - 200} L1280,{k - 200}" stroke="#0b0c10" stroke-width="7"/>')
    for k in range(-200, 1280, 420): a(f'<path d="M{k},-200 L{k},2120" stroke="#0b0c10" stroke-width="7"/>')
    for k in range(60):
        x, y, r = R.uniform(-200, 1280), R.uniform(-200, 2120), R.uniform(20, 140)
        a(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r:.0f}" ry="{r * R.uniform(.4, 1):.0f}" fill="{R.choice(["#0a0b0e", "#2a2e36", "#141216"])}" opacity="{R.uniform(.15, .45):.2f}"/>')
    for k in range(14):
        x, y = R.uniform(-100, 1180), R.uniform(-100, 2020); pts = [(x, y)]
        for j in range(6): x += R.uniform(-60, 60); y += R.uniform(-90, 90); pts.append((x, y))
        a('<path d="M' + ' L'.join(f'{p[0]:.0f},{p[1]:.0f}' for p in pts) + '" stroke="#06070a" stroke-width="4" fill="none" opacity=".8"/>')
    a('<path d="M-200,1780 L1280,1500 L1280,1600 L-200,1880 Z" fill="url(#hazard)" opacity=".85"/>')
    a('<ellipse cx="860" cy="560" rx="200" ry="90" fill="#0a1a2a" opacity=".55"/><ellipse cx="830" cy="540" rx="120" ry="40" fill="#4a6a8a" opacity=".18"/>')
    for k in range(18):
        x, y = R.uniform(0, 1080), R.uniform(0, 1920)
        a(f'<path d="M{x:.0f},{y:.0f} l{R.uniform(10, 40):.0f},{R.uniform(-10, 10):.0f} l{R.uniform(-10, 10):.0f},{R.uniform(10, 30):.0f} Z" fill="#3a3e48" stroke="#05060a" stroke-width="3"/>')
    a('<g transform="translate(170 1500) rotate(-20)"><rect x="-90" y="-60" width="180" height="120" fill="#d8d0b8" stroke="#05060a" stroke-width="4"/><path d="M-70,-30 L60,-30 M-70,0 L40,0 M-70,30 L50,30" stroke="#6a6458" stroke-width="6"/></g>')
    a('<ellipse id="FL_red" cx="540" cy="900" rx="700" ry="520" fill="url(#redL)" opacity="0"/></g>')
    a('<g id="IT_dark" display="none"><rect x="250" y="460" width="580" height="1140" fill="#000"/></g>')   # the doorway going black

def screen(a):
    """the bodycam's night-vision screen, full frame (drawn over the stage)."""
    a('<g id="screen" display="none">')
    a('<rect width="1080" height="1920" fill="url(#scan)"/>')
    a('<g id="SCR_noise" opacity=".16"><image href="layers/noise.png" x="-1620" y="-2880" width="3240" height="5760" preserveAspectRatio="none"/></g>')
    a('<rect width="1080" height="1920" fill="url(#scrV)"/>')
    a('<path d="M0,0 L1080,0 L1080,1920 L0,1920 Z M60,90 L60,1830 Q60,1860 90,1860 L990,1860 Q1020,1860 1020,1830 L1020,90 Q1020,60 990,60 L90,60 Q60,60 60,90 Z" fill="#050606" fill-rule="evenodd"/>')
    a('<rect x="60" y="60" width="960" height="1800" rx="30" fill="none" stroke="#1a2a1e" stroke-width="6"/>')
    for (x, y, sx, sy) in ((140, 300, 1, 1), (940, 300, -1, 1), (140, 1620, 1, -1), (940, 1620, -1, -1)):
        a(f'<path d="M{x},{y + sy * 70} L{x},{y} L{x + sx * 70},{y}" stroke="#bfffd0" stroke-width="5" fill="none" opacity=".7"/>')
    a('<g font-family="Anton" fill="#d8ffe0" letter-spacing="3"><circle id="SCR_rec" cx="130" cy="164" r="17" fill="#ff2a1a"/><text x="160" y="180" font-size="48">REC</text>'
      '<text id="SCR_ts" x="120" y="1790" font-size="44">2026-12-22  03:14:07</text><text x="960" y="1790" text-anchor="end" font-size="40" opacity=".8">SEC-07  IR</text>'
      '<rect x="840" y="138" width="100" height="44" rx="6" fill="none" stroke="#d8ffe0" stroke-width="5"/><rect x="940" y="150" width="10" height="20" fill="#d8ffe0"/><rect x="850" y="148" width="30" height="24" fill="#ff5a3a"/>'
      '<g id="SCR_pause" opacity="0"><rect x="440" y="130" width="16" height="56" fill="#d8ffe0"/><rect x="470" y="130" width="16" height="56" fill="#d8ffe0"/><text x="510" y="180" font-size="48">LAST FRAME</text></g></g>')
    a('</g>')

def overlays(a):
    a('<g id="title" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="1560"><text x="540" y="1580" font-size="176" fill="#ff8a1e" stroke="#000" stroke-width="20" paint-order="stroke" letter-spacing="6">SCP-096</text>'
      '<text x="540" y="1670" font-size="60" fill="#fff" stroke="#000" stroke-width="10" paint-order="stroke" letter-spacing="10">THE SHY GUY</text></g>')
    a('<g id="endq" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="420"><rect x="40" y="250" width="1000" height="330" rx="24" fill="#000" opacity=".65"/>'
      '<text x="540" y="380" font-size="96" fill="#fff" stroke="#000" stroke-width="12" paint-order="stroke">WOULD YOU HAVE</text>'
      '<text x="540" y="500" font-size="96" fill="#ff8a1e" stroke="#000" stroke-width="12" paint-order="stroke">USED THE CAMERA?</text></g>')
    a('<g id="endc" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="1700"><text x="540" y="1730" font-size="72" fill="#fff" stroke="#000" stroke-width="10" paint-order="stroke">COMMENT 👇</text></g>')

def build_page():
    d = Doc(91); a = d.a
    a('<g id="cam">')
    for n in ('corrA', 'corrB', 'corrC', 'corrD', 'corrA_nv', 'corrB_nv', 'corrC_nv', 'corrD_nv', 'wall', 'sign', 'cell', 'exit', 'day', 'back'):
        a(f'<image id="bg_{n}" display="none" href="layers/bg_{n}.png" width="1080" height="1920" preserveAspectRatio="none"/>')
    a('<g id="stage">')
    kid.kid(d, 0, 0, 1, 'KD', rim='rimRedR'); s9.scp096(d, 0, 0, 1, 'S9', rim='rimCoolR')
    items(d)
    a('</g>')
    a('</g>')
    a('<rect id="redwash" width="1080" height="1920" fill="#ff2a1a" opacity="0" style="mix-blend-mode:soft-light"/>')
    a('<rect id="dayv" width="1080" height="1920" fill="url(#dayV)" opacity="0"/>')
    screen(a)
    reel(a)
    a('<rect id="blk" width="1080" height="1920" fill="#000" opacity="0"/>')
    a('<rect id="redv" width="1080" height="1920" fill="url(#redVig)" opacity="0"/>')
    a('<rect id="flash" width="1080" height="1920" fill="#fff" opacity="0"/>')
    a('<rect width="1080" height="1920" filter="url(#grain)" opacity=".5"/>')
    overlays(a)
    a('<g id="cap" data-px="540" data-py="1400"></g><g id="sub"></g>')
    svg = f'<svg id="S" xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>{DEFS}</defs>' + ''.join(d.O) + '</svg>'
    W = '/home/user/Videos/work'
    A = '/home/user/Videos/series/midnight-breach/audio'
    fs = open(f'{A}/fsched.js').read(); fs = fs[:fs.index('function scheduleSound')]
    js = ('window.CAPS=' + json.dumps(json.load(open('caps.json'))) + ';\nwindow.SUBS=' + json.dumps(json.load(open('subs.json'))) + ';\nwindow.WT=' + json.dumps(json.load(open('wt.json'))) +
          ';\nwindow.GEO=' + json.dumps(GEO) + ';\nwindow.NCELL=' + str(len(STRIP)) + ';window.WIN=' + str(WIN) + ';window.WIN2=' + str(WIN2) + ';\n'
          + open('ep.js').read() + '\n' + open(f'{A}/sound.js').read() + '\n' + fs + '\n' + open('sched.js').read())
    open('ep.html', 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8"></head><body style="margin:0;background:#000">' + svg + '<script>' + js + '</script></body></html>')
    print('page', len(svg) // 1000, 'KB', 'cells', len(STRIP), 'win', WIN, WIN2)

if __name__ == '__main__': build_page()
