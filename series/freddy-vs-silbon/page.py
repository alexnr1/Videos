# Freddy vs El Silbón ("you" story). One live SVG page: four sets, rigs, kid, items, FX, HUD, overlays.
import sys, os, json, math
sys.path[:0] = ['/home/user/Videos/series/midnight-breach', '/home/user/Videos/series/midnight-breach/characters']
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
import importlib.util as _u
_s = _u.spec_from_file_location('epgen', os.path.join(HERE, 'gen.py')); gen = _u.module_from_spec(_s); _s.loader.exec_module(gen); os.chdir(HERE)
from lib import *
import plains_cast as pc, kid

DEFS = gen.DEFS + kid.DEFS + '<filter id="ghost"><feColorMatrix type="matrix" values=".3 .3 .3 0 .1  .4 .4 .4 0 .3  .6 .6 .6 0 .6  0 0 0 .9 0"/></filter>'
OL = '#040406'

def fr_items(a):
    # hammock (chinchorro) in porch coordinates: back cloth, front cloth
    a('<pattern id="hamP2" width="70" height="70" patternUnits="userSpaceOnUse"><rect width="70" height="70" fill="#6a1e16"/><rect width="70" height="16" fill="#d0961e"/><rect y="34" width="70" height="12" fill="#1e4478"/><path d="M0,0 L70,70 M70,0 L0,70" stroke="#000" stroke-width="2" opacity=".3"/></pattern>')
    a(f'<g id="IT_hamB" display="none"><path d="M130,880 L250,1070 M130,880 L235,1100 M960,880 L840,1070 M960,880 L855,1100" stroke="#c8b890" stroke-width="5"/>'
      f'<path d="M240,1070 C380,1250 700,1250 850,1070 L860,1110 C720,1330 360,1330 230,1110 Z" fill="url(#hamP2)" stroke="{OL}" stroke-width="7"/>'
      f'<path d="M240,1070 C380,1250 700,1250 850,1070 L852,1086 C700,1270 380,1270 238,1086 Z" fill="#000" opacity=".35"/></g>')
    a(f'<g id="IT_hamF" display="none"><path d="M228,1100 C330,1215 520,1236 640,1222 C760,1208 830,1150 862,1100 L866,1120 C760,1340 350,1350 226,1124 Z" fill="url(#hamP2)" stroke="{OL}" stroke-width="7"/>'
      '<path d="M228,1100 C330,1215 520,1236 640,1222 C760,1208 830,1150 862,1100" stroke="#e8c070" stroke-width="5" fill="none" opacity=".7"/>'
      + ''.join(f'<path d="M{300 + k * 50},{1220 + abs(k - 5) * 4} l{-4 + k},{60 + (k % 3) * 18}" stroke="#d0961e" stroke-width="4"/>' for k in range(11)) + '</g>')
    # lantern hanging from a rafter
    a(f'<g id="IT_lant" display="none"><circle id="IT_lglow" cx="250" cy="660" r="560" fill="url(#lanternGlow)" opacity=".55"/>'
      + ''.join(f'<ellipse cx="250" cy="{300 + k * 20}" rx="{5 if k % 2 else 3}" ry="10" fill="none" stroke="#3a3a40" stroke-width="4"/>' for k in range(15)) +
      f'<path d="M222,600 L278,600 L270,580 L230,580 Z" fill="#2a2a30" stroke="{OL}" stroke-width="4"/><rect x="216" y="600" width="68" height="96" rx="8" fill="#ffd27a" stroke="{OL}" stroke-width="5"/>'
      f'<path id="IT_flame" d="M250,680 C236,664 240,640 250,624 C260,640 264,664 250,680 Z" fill="#fff4d0"/><path d="M220,604 L220,692 M280,604 L280,692 M250,600 L250,696" stroke="{OL}" stroke-width="4"/>'
      f'<path d="M210,696 L290,696 L282,712 L218,712 Z" fill="#2a2a30" stroke="{OL}" stroke-width="4"/></g>')
    # the glove, on its own (close-ups)
    a(f'<g id="IT_glove" display="none"><path d="M-40,-20 L40,-20 L46,50 L-46,50 Z" fill="#5a3a22" stroke="{OL}" stroke-width="5"/>')
    pc.claws(a, 0, 40); a('</g>')
    # bones + skull (spill out of the sack)
    for i in range(6):
        L = 60 + (i % 3) * 18
        a(f'<g id="IT_b{i}" display="none" data-px="0" data-py="0"><path d="M{-L},-5 L{L},-5 L{L},5 L{-L},5 Z" fill="#e0d6be" stroke="{OL}" stroke-width="3"/>'
          + ''.join(f'<circle cx="{sx * L}" cy="{sy * 8}" r="11" fill="#e8dec6" stroke="{OL}" stroke-width="3"/>' for sx in (-1, 1) for sy in (-1, 1)) + '</g>')
    a(f'<g id="IT_skull" display="none" data-px="0" data-py="0"><path d="M-46,10 C-56,-60 56,-60 46,10 L34,30 L30,52 L-30,52 L-34,30 Z" fill="#e8dec6" stroke="{OL}" stroke-width="5"/>'
      '<ellipse cx="-18" cy="0" rx="14" ry="16" fill="#120a06"/><ellipse cx="18" cy="0" rx="14" ry="16" fill="#120a06"/><path d="M-6,22 L0,12 L6,22 Z" fill="#120a06"/>'
      '<path d="M-22,40 L22,40 M-12,34 L-12,50 M0,34 L0,50 M12,34 L12,50" stroke="#120a06" stroke-width="3"/>'
      '<circle id="IT_sk0" cx="-18" cy="2" r="5" fill="#ffd84a" opacity="0"/><circle id="IT_sk1" cx="18" cy="2" r="5" fill="#ffd84a" opacity="0"/></g>')
    # claw tips poking through the sack
    a('<g id="IT_poke" display="none">' + ''.join(f'<path d="M{-30 + k * 20},0 L{-24 + k * 20},-46 L{-18 + k * 20},0 Z" fill="url(#pcSteelB)" stroke="#040406" stroke-width="3"/>' for k in range(4)) + '</g>')
    # FX: claw slash (4 arcs), spark burst, dust, smoke
    a('<g id="FX_slash" display="none">' + ''.join(
        f'<path class="sl" pathLength="1" d="M-230,{-90 + k * 46} C-80,{-150 + k * 46} 80,{-10 + k * 46} 230,{-40 + k * 46}" stroke="#fff6d8" stroke-width="{16 - k * 2}" stroke-linecap="round" fill="none" filter="url(#glowR)"/>' for k in range(4)) + '</g>')
    a('<g id="FX_spark" display="none">' + ''.join(
        f'<path id="FX_s{i}" d="M0,0 L{f(math.cos(i * 2.4) * 120)},{f(math.sin(i * 2.4) * 120)}" stroke="{"#fff4b0" if i % 2 else "#ffb030"}" stroke-width="{5 + i % 3 * 2}" stroke-linecap="round"/>' for i in range(14)) + '</g>')
    a('<g id="FX_dust" display="none">' + ''.join(f'<ellipse id="FX_d{i}" cx="0" cy="0" rx="90" ry="40" fill="#8a7a6a" opacity=".5" filter="url(#blur8)"/>' for i in range(7)) + '</g>')
    a('<g id="FX_smoke" display="none">' + ''.join(f'<circle id="FX_m{i}" cx="0" cy="0" r="120" fill="#3a2a3a" opacity=".7" filter="url(#blur8)"/>' for i in range(9)) + '</g>')

def hud(a):
    a('<g id="hud" opacity="0" font-family="Anton">')
    a('<rect x="30" y="60" width="430" height="150" rx="16" fill="#05060c" opacity=".72" stroke="#2a3a6a" stroke-width="3"/>')
    a('<text x="56" y="104" font-size="30" fill="#9ab0d8" letter-spacing="5">SURVIVAL CHANCE</text>')
    a('<g id="hudP" data-px="120" data-py="170"><text id="hudPT" x="56" y="186" font-size="76" fill="#ff3a3a" stroke="#000" stroke-width="6" paint-order="stroke">50%</text></g>')
    a('<rect x="250" y="148" width="186" height="26" rx="8" fill="#1a1a24" stroke="#000" stroke-width="3"/><rect id="hudBar" x="252" y="150" width="4" height="22" rx="6" fill="#ff3a3a"/>')
    a('<rect x="620" y="60" width="430" height="150" rx="16" fill="#05060c" opacity=".72" stroke="#6a5a2a" stroke-width="3"/>')
    a('<text x="646" y="104" font-size="30" fill="#e8d8a0" letter-spacing="5">THE WHISTLE</text>')
    a('<g id="hudW" data-px="700" data-py="170"><text id="hudWT" x="646" y="186" font-size="64" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke">LOUD</text></g>')
    for i in range(5):
        a(f'<rect id="wb{i}" x="{880 + i * 30}" y="{186 - 18 - i * 16}" width="20" height="{18 + i * 16}" rx="4" fill="#e8d8a0" stroke="#000" stroke-width="3"/>')
    a('</g>')

def overlays(a):
    a('<g id="stamp" opacity="0" font-family="Anton"><rect x="30" y="236" width="12" height="96" fill="#d01a1a"/><rect x="42" y="236" width="620" height="96" fill="#000" opacity=".55"/>'
      '<text id="stT" x="62" y="276" font-size="34" fill="#ff5a4a" letter-spacing="3"></text><text id="stP" x="62" y="318" font-size="38" fill="#fff" letter-spacing="2"></text></g>')
    a('<g id="tag" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="560"><rect id="tagR" x="80" y="490" width="920" height="120" rx="16" fill="#2aa860" stroke="#000" stroke-width="6"/>'
      '<text id="tagT" x="540" y="575" font-size="66" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" letter-spacing="2"></text></g>')
    a('<g id="chip" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="400"><rect id="chipR" x="340" y="360" width="400" height="86" rx="14" fill="#d01a1a" stroke="#000" stroke-width="6"/>'
      '<text id="chipT" x="540" y="425" font-size="56" fill="#fff" letter-spacing="4" stroke="#000" stroke-width="6" paint-order="stroke"></text><g id="chipX" opacity="0"></g></g>')
    a('<g id="title" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="900"><text x="540" y="860" font-size="150" fill="#fff" stroke="#000" stroke-width="18" paint-order="stroke">THREE</text>'
      '<text x="540" y="1020" font-size="190" fill="#ff2a2a" stroke="#000" stroke-width="20" paint-order="stroke">RULES</text></g>')
    a('<g id="you" opacity="0" font-family="Anton" text-anchor="middle" data-px="0" data-py="0"><path d="M-14,-30 L14,-30 L0,0 Z" fill="#ffd84a" stroke="#000" stroke-width="4"/>'
      '<rect x="-80" y="-110" width="160" height="80" rx="14" fill="#ffd84a" stroke="#000" stroke-width="6"/><text x="0" y="-48" font-size="58" fill="#000">YOU</text></g>')
    a('<g id="endq" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="300"><rect x="40" y="190" width="1000" height="250" rx="22" fill="#000" opacity=".6"/>'
      '<text x="540" y="300" font-size="90" fill="#fff" stroke="#000" stroke-width="12" paint-order="stroke">WHO SHOULD THE</text>'
      '<text x="540" y="405" font-size="90" fill="#ff2a2a" stroke="#000" stroke-width="12" paint-order="stroke">REELS PICK NEXT?</text></g>')

def build_page():
    d = Doc(91); a = d.a
    a('<g id="cam">')
    for n in ('porch', 'yard', 'boiler', 'sky'):
        a(f'<image id="bg_{n}" display="none" href="layers/bg_{n}.png" width="1080" height="1920" preserveAspectRatio="none"/>')
    a('<g id="fogB" opacity=".5"><image href="layers/fog.png" x="-1080" width="3240" height="1920" preserveAspectRatio="none"/></g>')
    a('<g id="stage">')
    pc.silbon(d, 0, 0, 1, 'SB'); pc.freddy(d, 0, 0, 1, 'FR'); kid.kid(d, 0, 0, 1, 'KD')
    gen.items(d); fr_items(a)
    a('</g>')
    a('<g id="fogF" opacity=".45"><image href="layers/fog.png" x="-1080" y="250" width="3240" height="1920" preserveAspectRatio="none"/></g>')
    a('<image id="fgH" display="none" href="layers/fg_hammock.png" width="1080" height="1920"/>')
    a('</g>')
    a('<rect id="blk" width="1080" height="1920" fill="#000" opacity="0"/>')
    a('<g id="dEyes" opacity="0" filter="url(#glowR)" data-px="540" data-py="900"><circle cx="470" cy="900" r="30" fill="url(#pcEye)"/><circle cx="610" cy="900" r="30" fill="url(#pcEye)"/>'
      '<circle cx="470" cy="900" r="8" fill="#fffbe8"/><circle cx="610" cy="900" r="8" fill="#fffbe8"/></g>')
    a('<image href="layers/grade.png" width="1080" height="1920"/>')
    a('<rect id="dreamT" width="1080" height="1920" fill="#ff3a10" opacity="0" style="mix-blend-mode:overlay"/>')
    a('<rect id="redv" width="1080" height="1920" fill="url(#redVig)" opacity="0"/>')
    a('<rect id="flash" width="1080" height="1920" fill="#fff" opacity="0"/>')
    a('<g id="glitch" opacity="0">' + ''.join(f'<rect id="gl{i}" x="0" y="{i * 160}" width="1080" height="30" fill="#fff" opacity=".25"/>' for i in range(12)) + '</g>')
    hud(a); overlays(a)
    a('<g id="cap" data-px="540" data-py="1400"></g>')
    svg = f'<svg id="S" xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>{DEFS}</defs>' + ''.join(d.O) + '</svg>'
    caps = json.load(open('caps.json'))
    W = '/home/user/Videos/work'
    fs = open(f'{W}/fullnight/fsched.js').read(); fs = fs[:fs.index('function scheduleSound')]
    js = 'window.CAPS=' + json.dumps(caps) + ';\n' + open('ep.js').read() + '\n' + open(f'{W}/months/sound.js').read() + '\n' + fs + '\n' + open('sched.js').read()
    open('ep.html', 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8"></head><body style="margin:0;background:#000">' + svg + '<script>' + js + '</script></body></html>')
    print('page', len(svg) // 1000, 'KB')

build_page()
