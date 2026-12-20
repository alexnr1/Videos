# "Samara" (Midnight Breach, one monster). One live SVG page: the cell-wall reel, three sets, rigs (you, Samara standing
# and crawling, Grandma), the CRT TV with its tape footage, props, overlays and captions.
import sys, os, json, math, random
sys.path[:0] = ['/home/user/Videos/series/midnight-breach', '/home/user/Videos/series/midnight-breach/characters']
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
from lib import *
import lib, plains_cast as pc, kid, samara as sm, sets, busts

_dd = Doc(1); sets.defs(_dd)
DEFS = (BASE_DEFS + lib.EXTRA + pc.DEFS + kid.DEFS + sm.DEFS + ''.join(_dd.O) +
        '<filter id="silh"><feColorMatrix type="matrix" values="0 0 0 0 .02  0 0 0 0 .02  0 0 0 0 .04  0 0 0 1 0"/></filter><filter id="grey"><feColorMatrix type="matrix" values=".33 .33 .33 0 0  .33 .33 .33 0 0  .33 .33 .33 0 0  0 0 0 1 0"/></filter>'
        '<filter id="sepia"><feColorMatrix type="matrix" values=".39 .77 .19 0 0  .35 .69 .17 0 0  .27 .53 .13 0 0  0 0 0 1 0"/></filter>'
        '<filter id="blurP" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="9"/></filter>'
        '<filter id="blur8" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter>'
        '<linearGradient id="fogC" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9ab0c8" stop-opacity="0"/><stop offset=".45" stop-color="#9ab0c8" stop-opacity=".85"/><stop offset="1" stop-color="#4a5a6e" stop-opacity="1"/></linearGradient>'
        '<linearGradient id="coneC" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6d8" stop-opacity=".55"/><stop offset="1" stop-color="#fff6d8" stop-opacity="0"/></linearGradient>'
        '<linearGradient id="cellBack" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a4252"/><stop offset=".5" stop-color="#232833"/><stop offset="1" stop-color="#14171e"/></linearGradient>'
        '<pattern id="hazard" width="40" height="40" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="40" height="40" fill="#141414"/><rect width="20" height="40" fill="#f2c21a"/></pattern>'
        '<linearGradient id="scrGlass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".16"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient>'
        '<radialGradient id="coldV" cx=".5" cy=".5" r=".75"><stop offset=".5" stop-color="#9ad0ff" stop-opacity="0"/><stop offset="1" stop-color="#9ad0ff" stop-opacity=".55"/></radialGradient>'
        '<clipPath id="rimClip"><rect x="-200" y="-165" width="400" height="183"/></clipPath><clipPath id="tvClip"><rect x="-200" y="-165" width="400" height="300" rx="34"/></clipPath>'
        '<clipPath id="cellClip"><rect x="-188" y="440" width="376" height="1000"/></clipPath>')
OL = '#040406'

# ---------------------------------------------------------------- the reel: a wall of containment cells
OLD = {'JA': ('JASON', 4), 'FR': ('FREDDY', 4), 'MY': ('MICHAEL MYERS', 5), 'GF': ('GHOSTFACE', 3), 'PW': ('PENNYWISE', 5), 'SL': ('SLENDER MAN', 4),
       'CH': ('CHUCKY', 3), 'LF': ('LEATHERFACE', 4), 'SB': ('EL SILBÓN', 5), 'JK': ('SPRING-HEELED JACK', 5), 'SH': ('BLACK SHUCK', 4)}
ROST = {**OLD, **{k: (v[0], v[1]) for k, v in busts.ROSTER.items()}}
rr = random.Random(20261220); keys = [k for k in ROST if k != 'SAM']; rr.shuffle(keys)
STRIP = []
for i, k in enumerate(keys):
    STRIP.append(k)
    if i % 7 == 5: STRIP.append('EMPTY')
STRIP = STRIP[:56] + ['EMPTY', 'SAM', 'EMPTY', keys[0], keys[1]]
WIN = STRIP.index('SAM')

def cell(a, i, k):
    a(f'<g id="cell{i}" display="none">')
    a('<rect x="-235" y="380" width="470" height="1180" fill="#0c0e14"/>')
    a('<rect x="-190" y="440" width="380" height="1000" fill="url(#cellBack)" stroke="#040406" stroke-width="6"/>')
    for y in range(520, 1440, 120): a(f'<path d="M-188,{y} L188,{y}" stroke="#0a0c10" stroke-width="3" opacity=".6"/>')
    a('<path d="M-60,450 L60,450 L180,1440 L-180,1440 Z" fill="url(#coneC)"/>')
    a('<g clip-path="url(#cellClip)">')
    if k == 'EMPTY':
        a('<g transform="translate(0 1180)"><path d="M-110,40 C-150,40 -150,-20 -110,-24 C-110,-80 -30,-90 -10,-50 C10,-100 100,-90 100,-30 C150,-30 150,40 110,40 Z" fill="#f2f4fa" stroke="#040406" stroke-width="6"/>'
          '<path d="M-50,0 Q-36,10 -22,0 M22,0 Q36,10 50,0" stroke="#040406" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M-10,22 Q0,28 10,22" stroke="#040406" stroke-width="4" fill="none"/>'
          '<text x="90" y="-80" font-family="Anton" font-size="44" fill="#cfe0ff">Z</text><text x="124" y="-118" font-family="Anton" font-size="30" fill="#cfe0ff">z</text>'
          '<path d="M130,-170 a26,26 0 1 0 30,34 a20,20 0 1 1 -30,-34 Z" fill="#ffe07a" stroke="#040406" stroke-width="4"/></g>')
    else:
        a(f'<image id="cellImg{i}" href="layers/p_{k}.png" x="-210" y="660" width="420" height="420"/>')
        a('<rect x="-190" y="1010" width="380" height="440" fill="url(#fogC)"/>')
    a('</g>')
    a('<rect x="-188" y="442" width="376" height="996" fill="url(#glass)" opacity=".7"/><path d="M-150,470 L-60,470 L-170,1000 Z" fill="#fff" opacity=".05"/>')
    for sx in (-1, 1): a(f'<rect x="{-226 if sx < 0 else 190}" y="420" width="36" height="1060" fill="url(#hazard)" stroke="#040406" stroke-width="5"/>')
    a('<rect x="-226" y="404" width="452" height="44" fill="#2a2e38" stroke="#040406" stroke-width="5"/><rect x="-40" y="404" width="80" height="24" fill="#fff6d8"/><circle cx="0" cy="452" r="70" fill="url(#warm)" opacity=".5"/>')
    a('<rect x="-226" y="1440" width="452" height="70" fill="#2a2e38" stroke="#040406" stroke-width="5"/>')
    if k == 'EMPTY': plate, col, name = 'JUST A DREAM', '#ffd84a', 'EMPTY'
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
      '<text x="540" y="250" font-size="44" fill="#cfd6e6" letter-spacing="10">WHO IS IT TONIGHT?</text></g>')
    a('<rect width="1080" height="1920" fill="url(#vig)"/>')
    a('</g>')
    # the reveal: Samara alone in her cell, height marks, title
    a('<g id="reveal" display="none"><rect y="-1100" width="1080" height="3020" fill="url(#cellBack)"/>')
    for y in range(-1100, 1920, 150): a(f'<path d="M0,{y} L1080,{y}" stroke="#0a0c10" stroke-width="4" opacity=".6"/>')
    a('<path d="M400,-1100 L680,-1100 L1000,1920 L80,1920 Z" fill="url(#coneC)" opacity=".8"/><ellipse cx="540" cy="1700" rx="380" ry="60" fill="#fff6d8" opacity=".12"/>')
    for k in range(4):
        y = 1690 - k * 885
        a(f'<path d="M900,{y} L1040,{y}" stroke="#ff8a1e" stroke-width="6"/><text x="1040" y="{y - 14}" text-anchor="end" font-family="Anton" font-size="44" fill="#ff8a1e">{k * 0.5:.1f}M</text>')
        for j in range(1, 5): a(f'<path d="M990,{y - j * 177} L1040,{y - j * 177}" stroke="#ff8a1e" stroke-width="3" opacity=".7"/>')
    a('<rect x="0" y="-1100" width="60" height="3020" fill="url(#hazard)"/>')
    a('</g>')

# ---------------------------------------------------------------- the CRT TV (origin = screen centre; 400 x 300 screen)
def tv(a):
    a('<g id="IT_tv" display="none">')
    a('<circle cx="0" cy="0" r="520" fill="url(#tvGlow)" id="TVglow" opacity="0"/>')
    a(f'<rect x="-262" y="-222" width="524" height="420" rx="40" fill="#2a2620" stroke="{OL}" stroke-width="8"/><rect x="-250" y="-210" width="500" height="396" rx="34" fill="#3e3a32"/>')
    a(f'<path d="M-180,198 L-200,232 L-150,232 M180,198 L200,232 L150,232" stroke="{OL}" stroke-width="10" fill="none"/>')
    a('<path d="M-60,-222 L-140,-330 M60,-222 L150,-320" stroke="#1a1a1a" stroke-width="6"/><circle cx="-140" cy="-330" r="7" fill="#1a1a1a"/><circle cx="150" cy="-320" r="7" fill="#1a1a1a"/>')
    a('<g clip-path="url(#tvClip)"><rect x="-200" y="-165" width="400" height="300" fill="#0a0c10"/>')
    a('<g id="TVimg" filter="url(#grey)">')
    a('<g id="TVring" display="none"><rect x="-200" y="-165" width="400" height="300" fill="#000"/><circle cx="0" cy="-15" r="90" fill="none" stroke="#fff" stroke-width="18" filter="url(#glowR)"/><circle cx="0" cy="-15" r="90" fill="none" stroke="#fff" stroke-width="10"/></g>')
    a('<g id="TVladder" display="none"><rect x="-200" y="-165" width="400" height="300" fill="#4a4a4a"/><path d="M-200,80 L200,80" stroke="#2a2a2a" stroke-width="6"/>'
      '<path d="M-60,135 L-10,-165 M40,135 L90,-165" stroke="#d8d8d8" stroke-width="12"/>' + ''.join(f'<path d="M{-56 + k * 8},{120 - k * 50} L{44 + k * 8},{120 - k * 50}" stroke="#d8d8d8" stroke-width="9"/>' for k in range(6)) + '</g>')
    d2 = Doc(4); sets.well_scene(d2)
    a('<g id="TVwell" display="none"><g transform="translate(-200 -165) scale(.4878 .4839)">' + ''.join(d2.O) + '</g><g id="TVin"></g><g id="TVup" clip-path="url(#rimClip)"></g></g>')
    a('</g>')
    a('<g id="TVstatic" display="none"><image id="TVnoise" href="layers/noise.png" x="-400" y="-300" width="800" height="600" preserveAspectRatio="none"/></g>')
    a('<rect id="TVblack" x="-200" y="-165" width="400" height="300" fill="#000" opacity="0"/>')
    a('<rect x="-200" y="-165" width="400" height="300" fill="url(#scrGlass)"/>')
    a('<g opacity=".25">' + ''.join(f'<path d="M-200,{y} L200,{y}" stroke="#000" stroke-width="2"/>' for y in range(-165, 135, 6)) + '</g>')
    a('</g>')
    a('<rect x="-200" y="-165" width="400" height="300" rx="34" fill="none" stroke="#141210" stroke-width="10"/>')
    a('<circle cx="212" cy="-60" r="16" fill="#1a1814" stroke="#000" stroke-width="3"/><circle cx="212" cy="0" r="16" fill="#1a1814" stroke="#000" stroke-width="3"/><circle id="TVled" cx="212" cy="150" r="7" fill="#ff2a2a" opacity=".3"/>')
    a('</g>')

def items(a):
    a(f'<g id="IT_tape" display="none">{sm.vhs(0, 0, 1.0)}<path d="M-60,-30 L60,-30" stroke="#c8b48a" stroke-width="3" opacity=".5"/></g>')
    a(f'<g id="IT_copy" display="none">{sm.vhs(0, 0, 1.0)}<text x="0" y="-22" text-anchor="middle" font-family="Anton" font-size="26" fill="#a01a1a" transform="rotate(-4)">COPY</text></g>')
    a(f'<g id="IT_broken" display="none">{sm.vhs(0, 0, 1.0, broken=True)}</g>')
    a('<g id="IT_box" display="none">'); dd = Doc(5); sets.box(dd, -130, -90, 260, 180, '#6a4a2a', label='OLD'); a(''.join(dd.O) + '</g>')
    a('<g id="IT_torch" display="none"><path d="M0,0 L900,-260 L900,260 Z" fill="url(#torchB)"/><rect x="-60" y="-16" width="70" height="32" rx="6" fill="#2a2a30" stroke="#000" stroke-width="4"/><circle cx="12" cy="0" r="14" fill="#fff6d8"/></g>')
    # phone: id IT_phone; screen modes: call (UNKNOWN) or text from grandma
    a(f'<g id="IT_phone" display="none"><rect x="-70" y="-130" width="140" height="260" rx="20" fill="#111" stroke="{OL}" stroke-width="6"/><rect x="-60" y="-114" width="120" height="228" rx="10" fill="#0e1830"/>'
      '<g id="PHcall"><circle cx="0" cy="-50" r="26" fill="#3a4a6a"/><text x="0" y="0" text-anchor="middle" font-family="Anton" font-size="22" fill="#fff">UNKNOWN</text><text x="0" y="24" text-anchor="middle" font-family="Anton" font-size="14" fill="#9ab">CALLING...</text>'
      '<circle cx="-30" cy="80" r="15" fill="#e02a2a"/><circle cx="30" cy="80" r="15" fill="#2ac05a"/></g>'
      '<g id="PHtext" display="none"><text x="0" y="-86" text-anchor="middle" font-family="Anton" font-size="18" fill="#fff">GRANDMA</text><rect x="-54" y="-60" width="104" height="70" rx="12" fill="#2a3a5a"/>'
      '<text x="-46" y="-36" font-family="Anton" font-size="14" fill="#fff">can you clear</text><text x="-46" y="-16" font-family="Anton" font-size="14" fill="#fff">out my attic?</text><text x="-46" y="4" font-family="Anton" font-size="14" fill="#fff">love you x</text>'
      '<text x="56" y="30" text-anchor="end" font-family="Anton" font-size="12" fill="#8a9ab8">7 DAYS AGO</text></g></g>')
    a('<g id="IT_prints" display="none">' + ''.join(
        f'<g id="FP{i}" opacity="0" transform="translate({(i % 2) * 80 - 40} {120 + i * 95}) rotate({8 if i % 2 else -8})"><ellipse cx="0" cy="0" rx="26" ry="40" fill="#8ab4dc" opacity=".8" stroke="#cfe6ff" stroke-width="3"/>'
        + ''.join(f'<circle cx="{-14 + j * 8}" cy="-44" r="7" fill="#8ab4dc" opacity=".8"/>' for j in range(4)) + '</g>' for i in range(8)) + '</g>')
    a('<g id="IT_puddle" display="none"><ellipse cx="0" cy="0" rx="300" ry="70" fill="#2a4a6a" opacity=".7" stroke="#6a9ac8" stroke-width="4"/><ellipse cx="-60" cy="-10" rx="120" ry="20" fill="#9ac8ff" opacity=".25"/>'
      '<ellipse id="ripple" cx="0" cy="0" rx="80" ry="18" fill="none" stroke="#cfe6ff" stroke-width="4" opacity=".5"/></g>')
    # photo wall: 5 frames; the kid ones have a sharp and a blurred version
    a('<g id="IT_photos" display="none">')
    PH = [(-330, -160, 200, 250, 'kid'), (-90, -200, 170, 210, 'gran'), (110, -170, 220, 270, 'kid'), (-250, 130, 180, 220, 'kid'), (0, 90, 200, 240, 'gran')]
    for j, (x, y, w, h, who) in enumerate(PH):
        a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#3a2416" stroke="{OL}" stroke-width="6"/>')
        inner = sets.portrait(x, y, w, h, who)
        if who == 'kid': a(f'<g class="phS">{inner}</g><g class="phB" opacity="0" filter="url(#blurP)">{inner}</g>')
        else: a(inner)
        a(f'<rect x="{x + 10}" y="{y + 10}" width="{w - 20}" height="{h - 20}" fill="url(#glass)" opacity=".6"/>')
    a('</g>')
    a(f'<g id="IT_clock" display="none"><circle r="90" fill="#e8e2d0" stroke="{OL}" stroke-width="8"/>' + ''.join(f'<path d="M{f(math.cos(k * math.pi / 6) * 70)},{f(math.sin(k * math.pi / 6) * 70)} L{f(math.cos(k * math.pi / 6) * 80)},{f(math.sin(k * math.pi / 6) * 80)}" stroke="#1a1a1a" stroke-width="5"/>' for k in range(12)) +
      '<path id="CKh" d="M0,6 L0,-44" stroke="#111" stroke-width="9" stroke-linecap="round"/><path id="CKm" d="M0,8 L0,-66" stroke="#111" stroke-width="5" stroke-linecap="round"/><circle r="7" fill="#111"/></g>')
    a('<g id="FX_breath" display="none">' + ''.join(f'<circle id="BR{i}" cx="0" cy="0" r="30" fill="#e8f4ff" opacity=".5" filter="url(#blur8)"/>' for i in range(5)) + '</g>')
    a(f'<g id="IT_sofa" display="none"><path d="M600,1440 C600,1400 640,1390 680,1390 L1040,1390 C1080,1390 1100,1420 1100,1450 L1100,1600 L600,1600 Z" fill="url(#sofaG)" stroke="{OL}" stroke-width="6"/>'
      f'<path d="M560,1540 L1110,1540 L1110,1720 L560,1720 Z" fill="url(#sofaG)" stroke="{OL}" stroke-width="6"/><path d="M560,1540 C540,1480 600,1460 640,1480 L640,1720 L560,1720 Z" fill="#4a1a24" stroke="{OL}" stroke-width="6"/>'
      f'<path d="M640,1560 L1100,1560" stroke="#000" stroke-width="6" opacity=".4"/><path d="M850,1400 L850,1540" stroke="#000" stroke-width="5" opacity=".35"/><rect x="600" y="1720" width="20" height="30" fill="#1a0a08"/><rect x="1060" y="1720" width="20" height="30" fill="#1a0a08"/></g>')
    x0, y0, x1, y1 = sets.DOOR
    a(f'<g id="IT_hall" display="none"><rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="url(#hallG)"/><path d="M{x0},{y1} L{x1},{y1} L{x1 + 260},1500 L{x0 - 60},1500 Z" fill="#ffcf88" opacity=".18"/>'
      f'<circle cx="{(x0 + x1) / 2}" cy="{y0 + 160}" r="300" fill="url(#warm)" opacity=".5"/></g>')
    # Samara's arm reaching up from below: pale wet forearm, bony knuckles, long cracked fingers, hair strands
    H = ['<g id="IT_hand" display="none">',
         f'<path d="M-70,1000 C-75,600 -62,300 -48,60 L52,60 C62,300 80,600 90,1000 Z" fill="url(#smSkin)" stroke="{OL}" stroke-width="7"/>',
         f'<path d="M-30,900 C-28,600 -22,350 -14,120" stroke="#8d9aa3" stroke-width="5" fill="none" opacity=".7"/><path d="M40,700 C42,500 30,320 26,150" stroke="#8d9aa3" stroke-width="4" fill="none" opacity=".5"/>',
         f'<path d="M-95,1000 L-90,760 C-70,720 80,720 115,760 L120,1000 Z" fill="url(#smDress)" stroke="{OL}" stroke-width="7"/>',
         f'<path d="M-62,40 C-70,-30 -60,-80 -40,-95 L48,-95 C70,-80 76,-20 60,40 Z" fill="url(#smSkin)" stroke="{OL}" stroke-width="7"/>']
    for k, (dx, L, ang) in enumerate([(-50, 150, -112), (-22, 205, -97), (8, 220, -86), (36, 190, -74), (62, 120, -40)]):
        r = math.radians(ang); bx, by = dx, -85; mx, my = bx + math.cos(r) * L * .5 + 6, by + math.sin(r) * L * .5; ex, ey = bx + math.cos(r) * L, by + math.sin(r) * L
        pts = f'M{bx:.0f},{by:.0f} Q{mx + 10:.0f},{my:.0f} {ex:.0f},{ey:.0f}'
        H.append(f'<path d="{pts}" stroke="{OL}" stroke-width="30" stroke-linecap="round" fill="none"/><path d="{pts}" stroke="#c4ccd2" stroke-width="20" stroke-linecap="round" fill="none"/>')
        H.append(f'<circle cx="{mx + 5:.0f}" cy="{my:.0f}" r="9" fill="#9aa6ae" stroke="{OL}" stroke-width="3"/><path d="M{ex - 6:.0f},{ey + 4:.0f} L{ex + 6:.0f},{ey - 2:.0f}" stroke="#3a3f44" stroke-width="6" stroke-linecap="round"/>')
    for k in range(6):
        x = -80 + k * 30; H.append(f'<path d="M{x},{200 + k * 30} C{x - 20},{450} {x + 25},{650} {x - 10},{1000}" stroke="#08080c" stroke-width="{14 - k}" fill="none" stroke-linecap="round" opacity=".9"/>')
    for (x, y) in [(-20, 300), (30, 520), (-40, 640)]:
        H.append(f'<path d="M{x},{y} q6,14 0,26 q-6,-12 0,-26" fill="#cfe6f2" stroke="{OL}" stroke-width="2.5"/>')
    a(''.join(H) + '</g>')

def overlays(a):
    a('<g id="day" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="560"><text id="dayT" x="540" y="610" font-size="200" fill="#fff" stroke="#000" stroke-width="20" paint-order="stroke" letter-spacing="8">DAY 1</text>'
      '<rect id="dayU" x="300" y="640" width="480" height="16" fill="#ff8a1e" stroke="#000" stroke-width="4"/></g>')
    a('<g id="title" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="1560"><text x="540" y="1580" font-size="190" fill="#ff8a1e" stroke="#000" stroke-width="20" paint-order="stroke" letter-spacing="6">SAMARA</text>'
      '<text x="540" y="1670" font-size="56" fill="#fff" stroke="#000" stroke-width="10" paint-order="stroke" letter-spacing="10">THE GIRL IN THE WELL</text></g>')
    a('<g id="endq" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="420"><rect x="40" y="250" width="1000" height="330" rx="24" fill="#000" opacity=".65"/>'
      '<text x="540" y="380" font-size="88" fill="#fff" stroke="#000" stroke-width="12" paint-order="stroke">WOULD YOU SHOW IT</text>'
      '<text x="540" y="500" font-size="96" fill="#ff8a1e" stroke="#000" stroke-width="12" paint-order="stroke">TO SOMEONE?</text></g>')
    a('<g id="endc" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="1700"><text x="540" y="1730" font-size="72" fill="#fff" stroke="#000" stroke-width="10" paint-order="stroke">COMMENT WHO 👇</text></g>')

def build_page():
    d = Doc(91); a = d.a
    a('<g id="cam">')
    for n in ('attic', 'living', 'dark'):
        a(f'<image id="bg_{n}" display="none" href="layers/bg_{n}.png" width="1080" height="1920" preserveAspectRatio="none"/>')
    a('<g id="stage">')
    kid.kid(d, 0, 0, 1, 'KD'); sm.stand(d, 0, 0, 1, 'SM'); sm.crawl(d, 0, 0, 1, 'SC'); sm.grandma(d, 0, 0, 1, 'GM')
    tv(a); items(a)
    a('</g>')
    a('<rect id="cold" width="1080" height="1920" fill="url(#coldV)" opacity="0"/>')
    a('</g>')
    reel(a)
    a('<rect id="sep" width="1080" height="1920" fill="#7a5a2a" opacity="0" style="mix-blend-mode:color"/>')
    a('<rect id="blk" width="1080" height="1920" fill="#000" opacity="0"/>')
    a('<g id="static" opacity="0"><image id="stN" href="layers/noise.png" x="-1080" y="-1920" width="2160" height="3840" preserveAspectRatio="none"/></g>')
    a('<rect id="redv" width="1080" height="1920" fill="url(#redVig)" opacity="0"/>')
    a('<rect id="flash" width="1080" height="1920" fill="#fff" opacity="0"/>')
    a('<rect width="1080" height="1920" filter="url(#grain)" opacity=".5"/>')
    overlays(a)
    a('<g id="cap" data-px="540" data-py="1400"></g>')
    svg = f'<svg id="S" xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>{DEFS}</defs>' + ''.join(d.O) + '</svg>'
    W = '/home/user/Videos/work'
    fs = open(f'{W}/fullnight/fsched.js').read(); fs = fs[:fs.index('function scheduleSound')]
    js = ('window.CAPS=' + json.dumps(json.load(open('caps.json'))) + ';\nwindow.WT=' + json.dumps(json.load(open('wt.json'))) + ';\nwindow.NCELL=' + str(len(STRIP)) + ';window.WIN=' + str(WIN) + ';\n'
          + open('ep.js').read() + '\n' + open(f'{W}/months/sound.js').read() + '\n' + fs + '\n' + open('sched.js').read())
    open('ep.html', 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8"></head><body style="margin:0;background:#000">' + svg + '<script>' + js + '</script></body></html>')
    print('page', len(svg) // 1000, 'KB', 'cells', len(STRIP), 'win', WIN)

if __name__ == '__main__': build_page()
