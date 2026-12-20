# "Samara" (Midnight Breach, one monster). One live SVG page: the cell-wall reel, three sets, rigs (you, Samara standing
# and crawling, Grandma), the CRT TV with its tape footage, props, overlays and captions.
import sys, os, json, math, random
sys.path[:0] = ['/home/user/Videos/series/midnight-breach', '/home/user/Videos/series/midnight-breach/characters']
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
from lib import *
import lib, plains_cast as pc, kid, samara as sm, wendigo as wg, sets, busts

_dd = Doc(1); sets.defs(_dd)
DEFS = (BASE_DEFS + lib.EXTRA + pc.DEFS + kid.DEFS + sm.DEFS + wg.DEFS + ''.join(_dd.O) +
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
rr = random.Random(20261220); keys = [k for k in ROST if k != 'WEN']; rr.shuffle(keys)
STRIP = []
for i, k in enumerate(keys):
    STRIP.append(k)
    if i % 7 == 5: STRIP.append('EMPTY')
STRIP = STRIP[:56] + ['EMPTY', 'WEN', 'EMPTY', keys[0], keys[1]]
WIN = STRIP.index('WEN')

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
    # the reveal: the Wendigo alone in her cell, height marks, title
    a('<g id="reveal" display="none"><rect y="-1100" width="1080" height="3020" fill="url(#cellBack)"/>')
    for y in range(-1100, 1920, 150): a(f'<path d="M0,{y} L1080,{y}" stroke="#0a0c10" stroke-width="4" opacity=".6"/>')
    a('<path d="M400,-1100 L680,-1100 L1000,1920 L80,1920 Z" fill="url(#coneC)" opacity=".8"/><ellipse cx="540" cy="1700" rx="380" ry="60" fill="#fff6d8" opacity=".12"/>')
    for k in range(5):
        y = 1690 - k * 640
        a(f'<path d="M900,{y} L1040,{y}" stroke="#ff8a1e" stroke-width="6"/><text x="1040" y="{y - 14}" text-anchor="end" font-family="Anton" font-size="44" fill="#ff8a1e">{k}M</text>')
        for j in range(1, 5): a(f'<path d="M990,{y - j * 128} L1040,{y - j * 128}" stroke="#ff8a1e" stroke-width="3" opacity=".7"/>')
    a('<rect x="0" y="-1100" width="60" height="3020" fill="url(#hazard)"/>')
    a('</g>')

# ---------------------------------------------------------------- live items: fire, table, rocking chair, window, carving, props, FX
def items(d):
    a = d.a; R = random.Random(77)
    # fire (origin = base of the flames)
    a('<g id="IT_fire" display="none"><circle id="FIREglow" r="1000" fill="url(#fireL)"/>')
    a('<ellipse cx="0" cy="30" rx="160" ry="26" fill="#ff7a1a" opacity=".35"/>')
    for (r, c) in ((-14, '#4a2a14'), (12, '#5a341c')): a(f'<rect x="-130" y="-10" width="260" height="40" rx="20" fill="{c}" stroke="{OL}" stroke-width="5" transform="rotate({r})"/>')
    for k, (col, sc) in enumerate((('#e8461a', 1.0), ('#ff9a2a', .72), ('#ffe6a0', .42))):
        a(f'<g id="FL{k}" data-px="0" data-py="0">')
        for j, dx in enumerate((-60, 0, 55)):
            h = (210 if j == 1 else 150) * sc; w = 70 * sc
            a(f'<path d="M{f(dx * sc - w)},0 C{f(dx * sc - w)},{f(-h * .4)} {f(dx * sc - w * .3)},{f(-h * .6)} {f(dx * sc + 6)},{f(-h)} C{f(dx * sc + w * .2)},{f(-h * .6)} {f(dx * sc + w)},{f(-h * .4)} {f(dx * sc + w)},0 Z" fill="{col}"' + (f' stroke="{OL}" stroke-width="5"' if k == 0 else '') + '/>')
        a('</g>')
    for k in range(10): a(f'<circle id="EM{k}" r="{R.choice([3, 4, 5])}" fill="#ffcf6a"/>')
    a('</g>')
    # dinner table (origin = front edge centre of the top)
    a('<g id="IT_table" display="none">')
    a(f'<path d="M-430,-70 L430,-70 L470,0 L-470,0 Z" fill="url(#cloth)" stroke="{OL}" stroke-width="6"/><path d="M-470,0 L470,0 L470,90 C300,120 -300,120 -470,90 Z" fill="url(#cloth)" stroke="{OL}" stroke-width="6"/>')
    a('<path d="M-470,90 C-300,120 300,120 470,90 L470,100 C300,130 -300,130 -470,100 Z" fill="#000" opacity=".3"/>')
    for x in (-400, 400): a(f'<rect x="{x - 22}" y="100" width="44" height="400" fill="#3a2212" stroke="{OL}" stroke-width="5"/>')
    for k, bx in enumerate((-230, 230)):
        a(f'<ellipse cx="{bx}" cy="-40" rx="96" ry="22" fill="#e8742a" stroke="{OL}" stroke-width="4"/><ellipse cx="{bx - 20}" cy="-44" rx="40" ry="8" fill="#ffb05a" opacity=".6"/>'
          f'<path d="M{bx - 100},-40 C{bx - 90},20 {bx + 90},20 {bx + 100},-40" fill="#c8bca4" stroke="{OL}" stroke-width="5"/><path d="M{bx - 70},-6 C{bx - 30},12 {bx + 30},12 {bx + 70},-6" stroke="#4a6a9a" stroke-width="5" fill="none"/>')
        a(f'<g id="ST{k}">' + ''.join(f'<path id="ST{k}_{j}" d="M{bx - 30 + j * 30},-60 c-20,-40 20,-70 0,-110" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" opacity=".4" filter="url(#blur8)"/>' for j in range(3)) + '</g>')
    a(f'<path d="M-370,-30 L-300,-10" stroke="#c8ccd4" stroke-width="7" stroke-linecap="round"/><ellipse cx="-292" cy="-8" rx="14" ry="8" fill="#c8ccd4" stroke="{OL}" stroke-width="2"/>')   # her spoon: never touched
    a(f'<path d="M-90,-30 C-100,-80 90,-80 80,-30 Z" fill="#b8742a" stroke="{OL}" stroke-width="4"/><path d="M-50,-60 l10,10 M0,-66 l10,10 M40,-60 l10,10" stroke="#7a4a1a" stroke-width="4"/>')   # bread
    a('<circle id="LMPglow" cx="0" cy="-200" r="420" fill="url(#warm)" opacity=".55"/>')
    a(f'<g transform="translate(330 -30)"><path d="M-40,0 L40,0 L30,-40 L-30,-40 Z" fill="#8a6a2a" stroke="{OL}" stroke-width="4"/><path d="M-24,-40 C-44,-80 -30,-130 -16,-150 L16,-150 C30,-130 44,-80 24,-40 Z" fill="#fff4d0" opacity=".55" stroke="{OL}" stroke-width="4"/>'
      f'<path d="M0,-60 q-10,-24 0,-44 q10,20 0,44" fill="#ffcf6a"/><rect x="-20" y="-162" width="40" height="14" fill="#3a3a40" stroke="{OL}" stroke-width="3"/></g>')
    a('</g>')
    # rocking chair from behind, Grandma in it (origin = floor under the chair)
    a('<g id="IT_rock" display="none"><ellipse cx="0" cy="0" rx="300" ry="30" fill="#000" opacity=".45"/>')
    a('<g id="RKfig" data-px="0" data-py="-380">')
    a(f'<path d="M-170,-380 C-180,-470 -150,-560 -60,-580 L60,-580 C150,-560 180,-470 170,-380 Z" fill="url(#gmCard)" stroke="{OL}" stroke-width="6"/>')
    a(f'<path d="M-180,-470 C-120,-540 120,-540 180,-470 L160,-420 C100,-470 -100,-470 -160,-420 Z" fill="#7a6a8a" stroke="{OL}" stroke-width="5"/>' + ''.join(f'<path d="M{-150 + k * 30},{-440 - abs(k - 5) * 6} l-4,40" stroke="#7a6a8a" stroke-width="5"/>' for k in range(11)))
    a(f'<path d="M-28,-590 L28,-590 L24,-560 L-24,-560 Z" fill="url(#gmSkin)" stroke="{OL}" stroke-width="4"/><circle cx="0" cy="-660" r="88" fill="#c8c8cc" stroke="{OL}" stroke-width="6"/>')
    a(f'<path d="M-80,-640 C-60,-700 60,-700 80,-640" stroke="#9a9aa2" stroke-width="4" fill="none"/><path d="M-60,-690 C-30,-720 30,-720 60,-690" stroke="#9a9aa2" stroke-width="4" fill="none"/>')
    a(f'<circle cx="0" cy="-748" r="42" fill="#c8c8cc" stroke="{OL}" stroke-width="5"/><path d="M-26,-760 C-10,-780 20,-776 30,-750" stroke="#8a8a92" stroke-width="4" fill="none"/><path d="M-30,-740 L30,-770" stroke="#3a2a1a" stroke-width="5"/>')
    for s in (-1, 1): a(f'<ellipse cx="{s * 86}" cy="-650" rx="14" ry="22" fill="url(#gmSkin)" stroke="{OL}" stroke-width="4"/><path d="M{s * 88},-662 L{s * 30},-668" stroke="#2a2a30" stroke-width="4"/>')
    a('</g>')
    a(f'<path d="M-260,-10 C-120,30 120,30 260,-10" stroke="#3a2212" stroke-width="22" fill="none"/><path d="M-260,-10 C-120,30 120,30 260,-10" stroke="{OL}" stroke-width="5" fill="none" transform="translate(0 -11)"/>')
    for x in (-170, 170): a(f'<rect x="{x - 16}" y="-520" width="32" height="520" rx="10" fill="#4a2a14" stroke="{OL}" stroke-width="5"/><circle cx="{x}" cy="-530" r="22" fill="#5a341c" stroke="{OL}" stroke-width="5"/>')
    for k in range(5): a(f'<rect x="{-130 + k * 56}" y="-460" width="36" height="300" rx="8" fill="#5a341c" stroke="{OL}" stroke-width="4"/>')
    a(f'<rect x="-170" y="-490" width="340" height="40" rx="10" fill="#4a2a14" stroke="{OL}" stroke-width="5"/><rect x="-190" y="-180" width="380" height="40" rx="10" fill="#4a2a14" stroke="{OL}" stroke-width="5"/>')
    a('<path d="M-150,-470 L150,-470" stroke="#ffb04a" stroke-width="5" opacity=".5"/>')
    a('</g>')
    # window frame (foreground, full frame) + a frosted handprint + the real Grandma's knock
    dd = Doc(8); sets.win_frame(dd); a('<g id="IT_winF" display="none">' + ''.join(dd.O) + '</g>')
    a('<g id="IT_hprint" display="none"><g fill="#0a1430" opacity=".55"><ellipse cx="0" cy="0" rx="62" ry="74"/>' + ''.join(f'<ellipse cx="{dx}" cy="{dy}" rx="17" ry="{L}" transform="rotate({r} {dx} {dy})"/>' for dx, dy, L, r in ((-58, -40, 36, -40), (-30, -110, 46, -8), (2, -124, 50, 0), (32, -112, 46, 8), (56, -80, 38, 18))) + '</g>'
      + ''.join(f'<path d="M{x},60 q4,40 0,{L}" stroke="#cfe6ff" stroke-width="5" opacity=".6"/>' for x, L in ((-30, 90), (10, 130), (40, 70))) + '</g>')
    # the carving on the door (door coordinates)
    a('<g id="IT_carve" display="none">')
    for k, (txt, y, sz, rot) in enumerate((('WHEN IT CALLS', 640, 118, -2), ('YOUR NAME', 800, 138, 1.5), ("DON'T", 1000, 190, -1))):
        a(f'<g id="CV{k}" font-family="Anton" text-anchor="middle" transform="rotate({rot} 540 {y})" letter-spacing="10">'
          f'<text x="544" y="{y + 5}" font-size="{sz}" fill="#c89a5a" opacity=".6">{txt}</text><text x="540" y="{y}" font-size="{sz}" fill="#140804">{txt}</text>'
          f'<text id="CVg{k}" x="540" y="{y}" font-size="{sz}" fill="#ff8a1e" opacity="0" filter="url(#glowR)">{txt}</text></g>')
    a('<g font-family="Anton" font-size="150" fill="#140804" opacity=".8" letter-spacing="10"><text x="230" y="1250" transform="rotate(2 540 1250)">ANS</text><text x="250" y="1430" opacity=".6">TH</text></g>')
    for k in range(4):   # gouged out: four claw marks
        x0 = 230 + k * 70
        a(f'<path d="M{x0},1120 C{x0 + 120},1260 {x0 + 260},1420 {x0 + 420},1560 L{x0 + 446},1530 C{x0 + 290},1400 {x0 + 150},1240 {x0 + 30},1110 Z" fill="#0a0402" stroke="#c89a5a" stroke-width="4"/>')
        a(f'<path d="M{x0 + 20},1140 C{x0 + 140},1270 {x0 + 270},1420 {x0 + 420},1545" stroke="#3a1e0c" stroke-width="5" fill="none"/>')
    for k in range(16): a(f'<path d="M{R.uniform(220, 860):.0f},{R.uniform(1110, 1560):.0f} l{R.uniform(6, 22):.0f},{R.uniform(-8, 8):.0f}" stroke="#c89a5a" stroke-width="3" opacity=".7"/>')
    a('</g>')
    # cross-stitch sampler
    a(f'<g id="IT_stitch" display="none"><rect x="-230" y="-190" width="460" height="380" fill="#3a2416" stroke="{OL}" stroke-width="8"/><rect x="-200" y="-160" width="400" height="320" fill="#eee2c8"/>'
      '<g opacity=".18">' + ''.join(f'<path d="M-200,{y} L200,{y}" stroke="#8a7a5a" stroke-width="1"/>' for y in range(-160, 160, 8)) + '</g>'
      '<g font-family="Anton" text-anchor="middle" letter-spacing="6"><text x="0" y="-74" font-size="54" fill="#3a6a3a">MY LITTLE</text><text x="0" y="20" font-size="86" fill="#d8641a" stroke="#7a3a10" stroke-width="2" stroke-dasharray="6 3">PUMPKIN</text></g>'
      '<path d="M-40,110 q40,-56 80,0 q-40,44 -80,0 Z" fill="#e8742a" stroke="#7a3a10" stroke-width="3" stroke-dasharray="5 3"/><path d="M0,74 l0,-16" stroke="#3a6a3a" stroke-width="6"/>'
      + ''.join(f'<path d="M{x},116 c-8,-10 -22,-2 -12,10 l12,12 l12,-12 c10,-12 -4,-20 -12,-10 Z" fill="#c83a3a"/>' for x in (-130, 130)) +
      '<path d="M-190,-150 L190,-150 L190,150 L-190,150 Z" stroke="#a83a2a" stroke-width="3" fill="none" stroke-dasharray="8 4"/></g>')
    # the fallen lantern in the snow
    a(f'<g id="IT_lantern" display="none"><circle id="LTglow" r="260" fill="url(#lanternGlow)" opacity=".8"/><ellipse cx="40" cy="40" rx="220" ry="40" fill="#ffd27a" opacity=".2"/>'
      f'<g transform="rotate(72)"><rect x="-36" y="-60" width="72" height="100" rx="10" fill="#fff4d0" opacity=".85" stroke="{OL}" stroke-width="6"/><path d="M-36,-20 L36,-20 M0,-60 L0,40" stroke="{OL}" stroke-width="5"/>'
      f'<rect x="-44" y="40" width="88" height="20" fill="#3a3a40" stroke="{OL}" stroke-width="4"/><path d="M-30,-60 L-20,-80 L20,-80 L30,-60" fill="#3a3a40" stroke="{OL}" stroke-width="4"/><path d="M-24,-84 C-30,-130 30,-130 24,-84" stroke="{OL}" stroke-width="5" fill="none"/></g>'
      f'<path d="M-120,40 Q0,10 140,46 L140,70 L-120,70 Z" fill="#c8d8f4" stroke="{OL}" stroke-width="3"/></g>')
    a('<g id="IT_smoke" display="none">' + ''.join(f'<circle id="SMK{k}" r="40" fill="#8a96b0" filter="url(#blur8)"/>' for k in range(7)) + '</g>')
    a('<g id="FX_snow" display="none">' + ''.join(f'<circle id="SN{k}" r="{[2.5, 3.5, 5, 7][k % 4]}" fill="#fff"/>' for k in range(90)) + '</g>')
    a('<g id="FX_dust" display="none">' + ''.join(f'<rect id="DU{k}" width="{R.choice([6, 9, 12])}" height="{R.choice([4, 6, 8])}" fill="#c8b48a"/>' for k in range(24)) + '</g>')
    a('<g id="IT_eyes" display="none">' + ''.join(f'<circle cx="{x}" cy="0" r="60" fill="url(#wgEye)"/><circle cx="{x}" cy="0" r="9" fill="#fff8e0"/>' for x in (-48, 48)) + '</g>')
    wg.shadow(a)
    # extra faces for Grandma's head (moved into GM_head at load): the stare, the frown, snow in her hair
    a('<g id="GM_stare" opacity="0">' + ''.join(f'<circle cx="{ex}" cy="-470" r="24" fill="#f4eee0" stroke="{OL}" stroke-width="4"/><circle cx="{ex + 3}" cy="-468" r="7" fill="#0a0604"/><circle cx="{ex + 5}" cy="-471" r="2.5" fill="#ff8a2a"/>' for ex in (-44, 30)) + '</g>')
    a(f'<g id="GM_frown" opacity="0"><path d="M-30,-404 Q-8,-422 16,-404" stroke="#5a2a2a" stroke-width="6" fill="none" stroke-linecap="round"/>'
      + ''.join(f'<path d="M{ex - 16},-506 L{ex + 14},{-500 + (8 if ex < 0 else -8)}" stroke="#8a8a92" stroke-width="5" stroke-linecap="round"/>' for ex in (-44, 30)) + '</g>')
    a('<g id="GM_open" opacity="0">' + ''.join(f'<circle cx="{ex}" cy="-470" r="21" fill="#f4eee0" stroke="{OL}" stroke-width="4"/><circle cx="{ex + 2}" cy="-476" r="8" fill="#2a1a10"/><circle cx="{ex + 5}" cy="-479" r="3" fill="#fff"/><path d="M{ex - 22},-500 Q{ex},-506 {ex + 22},-496" stroke="#8a8a92" stroke-width="5" fill="none"/>' for ex in (-44, 30)) + '<path d="M-60,-430 q4,30 -2,44" stroke="#9ad0ff" stroke-width="5" fill="none"/></g>')
    a('<g id="GM_snow" opacity="0">' + ''.join(f'<circle cx="{R.uniform(-100, 100):.0f}" cy="{R.uniform(-640, -500):.0f}" r="{R.uniform(4, 9):.0f}" fill="#fff"/>' for _ in range(22)) + '</g>')

def overlays(a):
    a('<g id="title" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="1560"><text x="540" y="1580" font-size="186" fill="#ff8a1e" stroke="#000" stroke-width="20" paint-order="stroke" letter-spacing="6">WENDIGO</text>'
      '<text x="540" y="1670" font-size="56" fill="#fff" stroke="#000" stroke-width="10" paint-order="stroke" letter-spacing="10">THE ONE THAT COPIES</text></g>')
    a('<g id="endq" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="420"><rect x="40" y="250" width="1000" height="330" rx="24" fill="#000" opacity=".65"/>'
      '<text x="540" y="380" font-size="92" fill="#fff" stroke="#000" stroke-width="12" paint-order="stroke">WHICH ONE WOULD</text>'
      '<text x="540" y="500" font-size="84" fill="#ff8a1e" stroke="#000" stroke-width="12" paint-order="stroke">YOU OPEN THE DOOR FOR?</text></g>')
    a('<g id="endc" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="1700"><text x="540" y="1730" font-size="72" fill="#fff" stroke="#000" stroke-width="10" paint-order="stroke">COMMENT 👇</text></g>')

def build_page():
    d = Doc(91); a = d.a
    a('<g id="cam">')
    for n in ('ext', 'int', 'door', 'trees', 'win', 'logs'):
        a(f'<image id="bg_{n}" display="none" href="layers/bg_{n}.png" width="1080" height="1920" preserveAspectRatio="none"/>')
    a('<g id="stage">')
    kid.kid(d, 0, 0, 1, 'KD'); sm.grandma(d, 0, 0, 1, 'GM'); wg.wendigo(d, 0, 0, 1, 'WG')
    items(d)
    a('</g>')
    a('<rect id="cold" width="1080" height="1920" fill="url(#coldV)" opacity="0"/>')
    a('</g>')
    reel(a)
    a('<rect id="sep" width="1080" height="1920" fill="#7a5a2a" opacity="0" style="mix-blend-mode:color"/>')
    a('<rect id="warmv" width="1080" height="1920" fill="#ff8a2a" opacity="0" style="mix-blend-mode:soft-light"/>')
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
