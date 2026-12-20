# Freddy vs El Silbón ("you" story). One live SVG page: four sets, rigs, kid, items, FX, HUD, overlays.
import sys, os, json, math
sys.path[:0] = ['/home/user/Videos/series/midnight-breach', '/home/user/Videos/series/midnight-breach/characters']
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
import importlib.util as _u
_s = _u.spec_from_file_location('epgen', os.path.join(HERE, 'gen.py')); gen = _u.module_from_spec(_s); _s.loader.exec_module(gen); os.chdir(HERE)
from lib import *
import plains_cast as pc, kid, black_shuck as bs, sets

_dd = Doc(1); sets.defs(_dd)
DEFS = gen.DEFS + kid.DEFS + ''.join(_dd.O) + bs.FUR_DEFS + '<filter id="ghost"><feColorMatrix type="matrix" values=".3 .3 .3 0 .1  .4 .4 .4 0 .3  .6 .6 .6 0 .6  0 0 0 .9 0"/></filter>'
OL = '#040406'

def my_items(a):
    a('<g id="IT_eyes" display="none"><g filter="url(#blur8)" opacity=".9"><ellipse cx="-34" cy="0" rx="30" ry="18" fill="#ff2a10"/><ellipse cx="34" cy="0" rx="30" ry="18" fill="#ff2a10"/></g>'
      '<path d="M-52,-4 Q-34,-16 -16,-2 Q-34,10 -52,-4 Z M16,-2 Q34,-16 52,-4 Q34,10 16,-2 Z" fill="#ffd2a0" stroke="#3a0400" stroke-width="2"/>'
      '<circle cx="-34" cy="-4" r="3.5" fill="#200"/><circle cx="34" cy="-4" r="3.5" fill="#200"/></g>')
    # the great doors (nave coords): two leaves hinged at the arch sides; the storm outside behind them
    a('<clipPath id="archC"><path d="M420,1120 L420,880 Q420,760 540,720 Q660,760 660,880 L660,1120 Z"/></clipPath>')
    a('<g id="IT_out" display="none" clip-path="url(#archC)"><rect x="400" y="700" width="280" height="440" fill="#1a2440"/><rect id="IT_outL" x="400" y="700" width="280" height="440" fill="#c8d8ff" opacity="0"/>'
      '<path d="M400,1060 L680,1040 L680,1140 L400,1140 Z" fill="#0a0c14"/>'
      + ''.join(f'<path d="M{430 + k * 22},{700 + (k * 53) % 300} l-8,40" stroke="#b8c8ff" stroke-width="2" opacity=".5"/>' for k in range(12)) + '</g>')
    for nm, x0, px in (('L', 420, 420), ('R', 540, 660)):
        sh = 'M420,1120 L420,880 Q420,760 540,720 L540,1120 Z' if nm == 'L' else 'M540,1120 L540,720 Q660,760 660,880 L660,1120 Z'
        a(f'<g id="IT_door{nm}" display="none" data-px="{px}" data-py="920"><path d="{sh}" fill="url(#woodG)" stroke="{OL}" stroke-width="6"/>'
          + ''.join(f'<path d="M{x},{730 if abs(x - 540) < 40 else 790} L{x},1120" stroke="#140a04" stroke-width="3"/>' for x in range(x0 + 20, x0 + 120, 20)) +
          f'<path d="M{x0},860 L{x0 + 120},860 M{x0},1040 L{x0 + 120},1040" stroke="#1a1a1e" stroke-width="10"/></g>')
    # lightning bolt (drawn at the origin, pointing down)
    a('<g id="FX_bolt" display="none"><path d="M0,0 L-40,220 L20,230 L-60,480 L-10,490 L-80,760 L70,420 L10,410 L80,200 L20,190 Z" fill="#f4f8ff" stroke="#9ab8ff" stroke-width="10" filter="url(#glowR)"/></g>')
    # impact burst
    a('<g id="FX_spark" display="none">' + ''.join(
        f'<path id="FX_s{i}" d="M0,0 L{f(math.cos(i * 2.4) * 120)},{f(math.sin(i * 2.4) * 120)}" stroke="{"#fff4b0" if i % 2 else "#ff6a30"}" stroke-width="{5 + i % 3 * 2}" stroke-linecap="round"/>' for i in range(14)) + '</g>')
    a('<g id="FX_smoke" display="none">' + ''.join(f'<circle id="FX_m{i}" cx="0" cy="0" r="120" fill="#1a1420" opacity=".75" filter="url(#blur8)"/>' for i in range(9)) + '</g>')
    a('<g id="FX_dust" display="none">' + ''.join(f'<ellipse id="FX_d{i}" cx="0" cy="0" rx="90" ry="40" fill="#5a5a6a" opacity=".5" filter="url(#blur8)"/>' for i in range(7)) + '</g>')

def hud(a):
    a('<g id="hud" opacity="0" font-family="Anton">')
    a('<rect x="30" y="60" width="430" height="150" rx="16" fill="#05060c" opacity=".72" stroke="#2a3a6a" stroke-width="3"/>')
    a('<text x="56" y="104" font-size="30" fill="#9ab0d8" letter-spacing="5">SURVIVAL CHANCE</text>')
    a('<g id="hudP" data-px="120" data-py="170"><text id="hudPT" x="56" y="186" font-size="76" fill="#ff3a3a" stroke="#000" stroke-width="6" paint-order="stroke">50%</text></g>')
    a('<rect x="250" y="148" width="186" height="26" rx="8" fill="#1a1a24" stroke="#000" stroke-width="3"/><rect id="hudBar" x="252" y="150" width="4" height="22" rx="6" fill="#ff3a3a"/>')
    a('<rect x="620" y="60" width="430" height="150" rx="16" fill="#05060c" opacity=".72" stroke="#6a5a2a" stroke-width="3"/>')
    a('<text x="646" y="104" font-size="30" fill="#e8d8a0" letter-spacing="5">THE STORM</text>')
    a('<g id="hudW" data-px="700" data-py="170"><text id="hudWT" x="646" y="186" font-size="64" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke">CALM</text></g>')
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
    for n in ('nave', 'altar', 'town', 'doorScorch'):
        a(f'<image id="bg_{n}" display="none" href="layers/bg_{n}.png" width="1080" height="1920" preserveAspectRatio="none"/>')
    a('<rect id="winL" width="1080" height="1920" fill="#9ab8ff" opacity="0" style="mix-blend-mode:screen"/>')
    a('<g id="fogB" opacity=".35"><image href="layers/fog.png" x="-1080" width="3240" height="1920" preserveAspectRatio="none"/></g>')
    a('<g id="stage">')
    pc.myers(d, 0, 0, 1, 'MY'); kid.kid(d, 0, 0, 1, 'KD'); d.a('<g id="SH">'); bs.rig(d, 0, 0, 1, P='SH'); d.a('</g>')
    my_items(a)
    a('</g>')
    a('<g id="fogF" opacity=".35"><image href="layers/fog.png" x="-1080" y="250" width="3240" height="1920" preserveAspectRatio="none"/></g>')
    a('<g id="rain" opacity="0"><image id="rain0" href="layers/fg_rain.png" width="1080" height="1920"/><image id="rain1" href="layers/fg_rain.png" y="-1920" width="1080" height="1920"/></g>')
    a('</g>')
    a('<rect id="blk" width="1080" height="1920" fill="#000" opacity="0"/>')
    a('<g id="dEyes" opacity="0" filter="url(#glowR)" data-px="540" data-py="900"><circle cx="470" cy="900" r="30" fill="url(#pcEye)"/><circle cx="610" cy="900" r="30" fill="url(#pcEye)"/>'
      '<circle cx="470" cy="900" r="8" fill="#fffbe8"/><circle cx="610" cy="900" r="8" fill="#fffbe8"/></g>')
    a('<image href="layers/grade.png" width="1080" height="1920"/>')
    a('<rect id="lflash" width="1080" height="1920" fill="#cfe0ff" opacity="0"/>')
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
