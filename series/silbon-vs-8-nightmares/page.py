# El Silbón vs 8 Nightmares ("you" story with our kid). One live SVG page: sets, rigs, kid, HUD, overlays.
import sys, os, json
sys.path[:0] = ['/home/user/Videos/series/midnight-breach', '/home/user/Videos/series/midnight-breach/characters']
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
import importlib.util as _u
_s = _u.spec_from_file_location('epgen', os.path.join(HERE, 'gen.py')); gen = _u.module_from_spec(_s); _s.loader.exec_module(gen)   # items(), spider(), DEFS
from lib import *
import plains_cast as pc, kid

DEFS = gen.DEFS + kid.DEFS

def post_close(a):
    """the carved rule post, full screen."""
    a('<g id="postC" opacity="0"><rect width="1080" height="1920" fill="#05060c" opacity=".55"/>')
    a('<linearGradient id="wood" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2a1c12"/><stop offset=".3" stop-color="#5a4028"/><stop offset=".7" stop-color="#4a3420"/><stop offset="1" stop-color="#1e140c"/></linearGradient>')
    a('<path d="M150,300 L930,330 L950,1720 L130,1700 Z" fill="url(#wood)" stroke="#05040a" stroke-width="10"/>')
    for k in range(26):
        x = 170 + k * 30
        a(f'<path d="M{x},320 C{x + 20},700 {x - 16},1100 {x + 8},1700" stroke="#000" stroke-width="2" opacity=".25" fill="none"/>')
    a('<ellipse cx="300" cy="1500" rx="26" ry="44" fill="#000" opacity=".3"/><ellipse cx="780" cy="560" rx="20" ry="34" fill="#000" opacity=".3"/>')
    a('<path d="M150,300 L930,330 L930,360 L150,330 Z" fill="#7a5a3a" opacity=".5"/>')
    lines = [('A FAR WHISTLE', 560, '#e8d8b8'), ('= HE\'S CLOSE', 760, '#ff4a3a'), ('DON\'T RUN', 1120, '#e8d8b8'), ('FROM HIM', 1320, '#e8d8b8')]
    for i, (t, y, col) in enumerate(lines):
        a(f'<g id="pl{i}" opacity="0" font-family="Anton" text-anchor="middle">'
          f'<text x="544" y="{y + 5}" font-size="150" fill="#000" opacity=".7">{t}</text>'
          f'<text x="540" y="{y}" font-size="150" fill="#1a0e06" stroke="{col}" stroke-width="3" opacity=".95">{t}</text></g>')
    a('<path d="M200,940 L880,960" stroke="#1a0e06" stroke-width="10" stroke-linecap="round" opacity=".7"/>')
    a('</g>')

def hud(a):
    a('<g id="hud" opacity="0" font-family="Anton">')
    a('<rect x="30" y="60" width="430" height="150" rx="16" fill="#05060c" opacity=".7" stroke="#2a3a6a" stroke-width="3"/>')
    a('<text x="56" y="104" font-size="30" fill="#9ab0d8" letter-spacing="5">SURVIVAL CHANCE</text>')
    a('<g id="hudP" data-px="120" data-py="170"><text id="hudPT" x="56" y="186" font-size="76" fill="#ff3a3a" stroke="#000" stroke-width="6" paint-order="stroke">2%</text></g>')
    a('<rect x="250" y="148" width="186" height="26" rx="8" fill="#1a1a24" stroke="#000" stroke-width="3"/><rect id="hudBar" x="252" y="150" width="4" height="22" rx="6" fill="#ff3a3a"/>')
    a('<rect x="620" y="60" width="430" height="150" rx="16" fill="#05060c" opacity=".7" stroke="#6a2a2a" stroke-width="3"/>')
    a('<text x="646" y="104" font-size="30" fill="#e8a0a0" letter-spacing="5">NIGHTMARES LEFT</text>')
    a('<g id="hudN" data-px="690" data-py="170"><text id="hudNT" x="646" y="186" font-size="76" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke">8</text></g>')
    for i in range(8):
        a(f'<g id="pip{i}"><circle cx="{746 + (i % 4) * 72}" cy="{140 + (i // 4) * 40}" r="15" fill="#e8e4dc" stroke="#000" stroke-width="3"/>'
          f'<circle cx="{741 + (i % 4) * 72}" cy="{138 + (i // 4) * 40}" r="4" fill="#000"/><circle cx="{751 + (i % 4) * 72}" cy="{138 + (i // 4) * 40}" r="4" fill="#000"/>'
          f'<path id="pipX{i}" d="M{732 + (i % 4) * 72},{126 + (i // 4) * 40} l28,28 M{760 + (i % 4) * 72},{126 + (i // 4) * 40} l-28,28" stroke="#ff2a2a" stroke-width="6" opacity="0"/></g>')
    a('</g>')

def build_page():
    d = Doc(77); a = d.a
    a('<g id="cam">')
    a('<image id="bgC" href="layers/bg_cane.png" width="1080" height="1920" preserveAspectRatio="none"/>')
    a('<image id="bgK" display="none" href="layers/bg_clear.png" width="1080" height="1920" preserveAspectRatio="none"/>')
    a('<image id="dawn" opacity="0" href="layers/dawn.png" width="1080" height="1920" preserveAspectRatio="none"/>')
    a('<g id="fogB"><image href="layers/fog.png" x="-1080" width="3240" height="1920" preserveAspectRatio="none"/></g>')
    a('<g id="stage">')
    pc.silbon(d, 0, 0, 1, 'SB'); pc.jason(d, 0, 0, 1, 'JA'); pc.freddy(d, 0, 0, 1, 'FR'); pc.myers(d, 0, 0, 1, 'MY')
    pc.ghostface(d, 0, 0, 1, 'GF'); pc.pennywise(d, 0, 0, 1, 'PW'); pc.slender(d, 0, 0, 1, 'SL'); pc.chucky(d, 0, 0, 1, 'CH')
    pc.leatherface(d, 0, 0, 1, 'LF'); kid.kid(d, 0, 0, 1, 'KD')
    gen.items(d); gen.spider(d)
    a('</g>')
    a('<g id="fogF" opacity=".6"><image href="layers/fog.png" x="-1080" y="250" width="3240" height="1920" preserveAspectRatio="none"/></g>')
    a('<g id="fgC" data-px="540" data-py="1920"><image href="layers/fg_cane.png" width="1080" height="1920"/></g>')
    a('</g>')
    a('<rect id="blk" width="1080" height="1920" fill="#000" opacity="0"/>')
    a('<g id="dEyes" opacity="0" filter="url(#eyeGlow)"><circle id="dE0" cx="470" cy="900" r="30" fill="url(#pcEye)"/><circle id="dE1" cx="610" cy="900" r="30" fill="url(#pcEye)"/></g>')
    post_close(a)
    a('<image href="layers/grade.png" width="1080" height="1920"/>')
    a('<rect id="redv" width="1080" height="1920" fill="url(#redVig)" opacity="0"/>')
    a('<rect id="flash" width="1080" height="1920" fill="#fff" opacity="0"/>')
    a('<g id="glitch" opacity="0">' + ''.join(f'<rect id="gl{i}" x="0" y="{i * 160}" width="1080" height="30" fill="#fff" opacity=".25"/>' for i in range(12)) + '</g>')
    hud(a)
    a('<g id="tag" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="560"><rect id="tagR" x="80" y="490" width="920" height="120" rx="16" fill="#2aa860" stroke="#000" stroke-width="6"/>'
      '<text id="tagT" x="540" y="575" font-size="66" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" letter-spacing="2"></text></g>')
    a('<g id="chip" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="300"><rect id="chipR" x="200" y="250" width="680" height="96" rx="14" fill="#d01a1a" stroke="#000" stroke-width="6"/>'
      '<text id="chipT" x="540" y="320" font-size="58" fill="#fff" letter-spacing="3" stroke="#000" stroke-width="6" paint-order="stroke"></text><g id="chipX" opacity="0"></g></g>')
    a('<g id="endq" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="300"><rect x="40" y="190" width="1000" height="250" rx="22" fill="#000" opacity=".6"/>'
      '<text x="540" y="300" font-size="90" fill="#fff" stroke="#000" stroke-width="12" paint-order="stroke">WHO SHOULD THE</text>'
      '<text x="540" y="405" font-size="90" fill="#ff2a2a" stroke="#000" stroke-width="12" paint-order="stroke">REELS PICK NEXT?</text></g>')
    a('<g id="cap" data-px="540" data-py="1400"></g>')
    svg = f'<svg id="S" xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>{DEFS}</defs>' + ''.join(d.O) + '</svg>'
    caps = json.load(open('caps.json'))
    W = '/home/user/Videos/work'
    fs = open(f'{W}/fullnight/fsched.js').read(); fs = fs[:fs.index('function scheduleSound')]
    js = 'window.CAPS=' + json.dumps(caps) + ';\n' + open('ep.js').read() + '\n' + open(f'{W}/months/sound.js').read() + '\n' + fs + '\n' + open('sched.js').read()
    open('ep.html', 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8"></head><body style="margin:0;background:#000">' + svg + '<script>' + js + '</script></body></html>')
    print('page', len(svg) // 1000, 'KB')

build_page()
