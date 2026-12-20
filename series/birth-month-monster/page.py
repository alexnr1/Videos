# "Your Birth Month Picks Your Monster": one live SVG page: camp sets, 12 monsters, 12 month kids, items, FX, HUD, overlays.
import sys, os, json, math
sys.path[:0] = ['/home/user/Videos/series/midnight-breach', '/home/user/Videos/series/midnight-breach/characters']
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
import importlib.util as _u
_s = _u.spec_from_file_location('epgen', os.path.join(HERE, 'gen.py')); gen = _u.module_from_spec(_s); _s.loader.exec_module(gen); os.chdir(HERE)
from lib import *
import plains_cast as pc, kid, cast2

DEFS = (gen.DEFS + kid.DEFS + cast2.DEFS + cast2.kid_defs() +
        '<filter id="silh" x="-20%" y="-20%" width="140%" height="140%"><feColorMatrix type="matrix" values="0 0 0 0 0.02  0 0 0 0 0.01  0 0 0 0 0.03  0 0 0 1 0"/><feGaussianBlur stdDeviation="3"/></filter>'
        '<filter id="ghost"><feColorMatrix type="matrix" values=".3 .3 .3 0 .1  .4 .4 .4 0 .3  .6 .6 .6 0 .6  0 0 0 .9 0"/></filter>'
        '<radialGradient id="fireG"><stop offset="0" stop-color="#fff0a0" stop-opacity=".9"/><stop offset=".3" stop-color="#ff9a2a" stop-opacity=".5"/><stop offset="1" stop-color="#ff5a1a" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="beamG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff8d8" stop-opacity=".75"/><stop offset="1" stop-color="#fff8d8" stop-opacity="0"/></linearGradient>'
        '<linearGradient id="waterG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c2856"/><stop offset="1" stop-color="#070b1c"/></linearGradient>')
OL = '#040406'
MONTHS = cast2.MONTHS

def items2(a):
    # campfire (animated flames)
    a('<g id="IT_fire" display="none"><circle cx="0" cy="-60" r="260" fill="url(#fireG)"/>'
      + ''.join(f'<path id="FI{k}" data-px="{(k - 2) * 26}" data-py="0" d="M{(k - 2) * 26 - 30},0 C{(k - 2) * 26 - 40},-60 {(k - 2) * 26 - 6},-{110 + (2 - abs(k - 2)) * 40} {(k - 2) * 26},-{150 + (2 - abs(k - 2)) * 50} C{(k - 2) * 26 + 10},-{100 + (2 - abs(k - 2)) * 30} {(k - 2) * 26 + 40},-60 {(k - 2) * 26 + 30},0 Z" fill="{["#ff6a1a", "#ffa52a", "#ffe07a", "#ffa52a", "#ff6a1a"][k]}" stroke="#2a0a00" stroke-width="4"/>' for k in range(5))
      + '<path d="M-70,6 L70,-14 M-60,-14 L66,10" stroke="#3a2010" stroke-width="22" stroke-linecap="round"/></g>')
    # flashlight beam (origin at the lens, pointing +x)
    a('<g id="IT_beam" display="none"><path d="M0,-14 L900,-260 L900,260 L0,14 Z" fill="url(#beamG)"/><rect x="-60" y="-16" width="70" height="32" rx="8" fill="#2a2a30" stroke="#000" stroke-width="4"/><ellipse cx="8" cy="0" rx="6" ry="16" fill="#fff8d8"/></g>')
    # six coffee mugs
    for k in range(6):
        c = ['#c8301a', '#2a6ab0', '#e8e0d0', '#2a9a5a', '#e0b030', '#8a3ab0'][k]
        a(f'<g id="IT_mug{k}" display="none" data-px="0" data-py="0"><path d="M-36,-40 L36,-40 L30,40 L-30,40 Z" fill="{c}" stroke="{OL}" stroke-width="5"/><path d="M34,-22 C70,-22 70,22 32,22" stroke="{OL}" stroke-width="14" fill="none"/><path d="M34,-22 C62,-22 62,22 32,22" stroke="{c}" stroke-width="6" fill="none"/>'
          '<ellipse cx="0" cy="-40" rx="36" ry="9" fill="#3a1a08" stroke="#000" stroke-width="3"/><path d="M-10,-58 C-20,-80 0,-90 -8,-110 M10,-58 C0,-80 20,-90 12,-112" stroke="#e8e8f0" stroke-width="5" fill="none" opacity=".5"/></g>')
    # rotary phone handset (centre origin)
    a(f'<g id="IT_hand" display="none" data-px="0" data-py="0"><path d="M-80,-20 C-90,-50 -60,-60 -40,-40 L40,-40 C60,-60 90,-50 80,-20 L60,10 L40,-10 L-40,-10 L-60,10 Z" fill="#1a1a1e" stroke="{OL}" stroke-width="5"/>'
      '<path d="M-40,-30 L40,-30" stroke="#5a5a64" stroke-width="4"/></g>')
    # water patch hiding Jason's lower half + splash + bubbles
    a('<g id="IT_wp" display="none"><ellipse cx="0" cy="0" rx="130" ry="20" fill="#0c1430" stroke="#b8c8ff" stroke-width="5" opacity=".85"/><ellipse cx="0" cy="6" rx="190" ry="30" fill="none" stroke="#8a9ae0" stroke-width="3" opacity=".45"/></g>')
    a('<radialGradient id="wallG"><stop offset="0" stop-color="#ffb060" stop-opacity=".55"/><stop offset=".6" stop-color="#c86a2a" stop-opacity=".25"/><stop offset="1" stop-color="#c86a2a" stop-opacity="0"/></radialGradient>')
    a('<g id="IT_wglow" display="none"><ellipse cx="0" cy="0" rx="560" ry="700" fill="url(#wallG)"/></g>')
    a('<g id="FX_spl" display="none">' + ''.join(f'<path id="SP{k}" d="M0,0 C-10,-30 10,-60 0,-90 C14,-60 20,-30 0,0 Z" fill="#cfe0ff" stroke="#1a2450" stroke-width="3" transform="rotate({-70 + k * 14})"/>' for k in range(11)) + '<ellipse cx="0" cy="0" rx="140" ry="30" fill="#e8f0ff" opacity=".7"/></g>')
    a('<g id="FX_bub" display="none">' + ''.join(f'<circle id="BU{k}" cx="{(k % 3 - 1) * 30}" cy="0" r="{8 + (k % 3) * 5}" fill="none" stroke="#cfe0ff" stroke-width="4"/>' for k in range(6)) + '</g>')
    # canoe paddle (grip at origin)
    a(f'<g id="IT_paddle" display="none"><rect x="-8" y="-20" width="16" height="300" fill="#a06a3a" stroke="{OL}" stroke-width="4"/><path d="M-36,270 L36,270 L30,420 C20,450 -20,450 -30,420 Z" fill="#c88a4a" stroke="{OL}" stroke-width="5"/><rect x="-22" y="-30" width="44" height="22" rx="6" fill="#7a4a24" stroke="{OL}" stroke-width="4"/></g>')
    # candle (base at origin)
    a(f'<g id="IT_candle" display="none"><circle id="IT_cgl" cx="0" cy="-150" r="260" fill="url(#lanternGlow)" opacity=".7"/><rect x="-24" y="-110" width="48" height="110" fill="#f0e8d0" stroke="{OL}" stroke-width="5"/><path d="M-24,-110 C-10,-100 10,-100 24,-110" stroke="#d8c8a0" stroke-width="6" fill="none"/>'
      '<path d="M0,-110 L0,-124" stroke="#000" stroke-width="4"/><path id="IT_cfl" d="M0,-120 C-14,-140 -6,-160 0,-184 C6,-160 14,-140 0,-120 Z" fill="#ffe08a" stroke="#c86a1a" stroke-width="3"/><path d="M-40,0 L40,0" stroke="#5a5a5a" stroke-width="10"/></g>')
    # the old house: red window glow, the door that slams, a snack bag
    a('<g id="IT_hwin" display="none">' + ''.join(f'<rect x="{wx}" y="{wy}" width="110" height="140" fill="#ff2a10" opacity=".85"/><circle cx="{wx + 55}" cy="{wy + 70}" r="130" fill="#ff2a10" opacity=".35" filter="url(#blur8)"/>' for (wx, wy) in [(380, 820), (780, 820), (780, 1060)]) + '</g>')
    a(f'<g id="IT_door" display="none" data-px="560" data-py="1195"><rect x="560" y="1070" width="130" height="250" fill="#3a2418" stroke="{OL}" stroke-width="6"/><rect x="576" y="1090" width="98" height="90" fill="none" stroke="#000" stroke-width="4" opacity=".5"/><circle cx="672" cy="1200" r="8" fill="#c8a050"/></g>')
    a(f'<g id="IT_snack" display="none" data-px="0" data-py="0"><path d="M-50,-70 L50,-70 L60,70 L-60,70 Z" fill="#e8c020" stroke="{OL}" stroke-width="5"/><path d="M-50,-70 l10,-14 l10,14 l10,-14 l10,14 l10,-14 l10,14 l10,-14 l10,14 l10,-14 l10,14" fill="#c89a10" stroke="{OL}" stroke-width="3"/>'
      '<text x="0" y="16" text-anchor="middle" font-family="Anton" font-size="38" fill="#c8101a" stroke="#000" stroke-width="3" paint-order="stroke">CHIPS</text></g>')
    # marshmallow on a stick (hand at origin)
    a('<g id="IT_marsh" display="none"><path d="M0,0 L-260,-120" stroke="#7a5a3a" stroke-width="8"/><rect x="-300" y="-150" width="50" height="40" rx="12" fill="#f8f0e0" stroke="#000" stroke-width="4" transform="rotate(-25 -275 -130)"/></g>')
    # speech bubbles (two), "?" marks, HA HA, the "AUGUST..." call
    for b in ('B1', 'B2'):
        a(f'<g id="{b}" display="none" data-px="0" data-py="0" font-family="Anton" text-anchor="middle"><rect id="{b}R" x="-230" y="-110" width="460" height="130" rx="40" fill="#fff" stroke="#000" stroke-width="7"/>'
          f'<path id="{b}P" d="M-30,16 L-60,70 L20,16 Z" fill="#fff" stroke="#000" stroke-width="7"/><rect x="-36" y="8" width="64" height="16" fill="#fff"/>'
          f'<text id="{b}T" x="0" y="-22" font-size="64" fill="#111"></text></g>')
    a('<g id="FX_q" display="none" font-family="Anton" font-size="110" fill="#ffd84a" stroke="#000" stroke-width="9" paint-order="stroke" text-anchor="middle">'
      '<text id="Q0" x="-70" y="0">?</text><text id="Q1" x="10" y="-40">?</text><text id="Q2" x="80" y="10">?</text></g>')
    a('<g id="FX_ha" display="none" font-family="Anton" font-size="96" fill="#ffd84a" stroke="#000" stroke-width="9" paint-order="stroke" text-anchor="middle">'
      '<text id="HA0" x="0" y="0">HA</text><text id="HA1" x="0" y="0">HA</text><text id="HA2" x="0" y="0">HA!</text></g>')
    a('<g id="FX_call" display="none" font-family="Anton" text-anchor="middle" filter="url(#glowR)"><text id="CA0" x="0" y="0" font-size="90" fill="#ff5a4a" stroke="#000" stroke-width="8" paint-order="stroke" letter-spacing="10">AUGUST...</text></g>')
    a('<g id="FX_smoke" display="none">' + ''.join(f'<circle id="FX_m{i}" cx="0" cy="0" r="120" fill="#3a2a3a" opacity=".7" filter="url(#blur8)"/>' for i in range(9)) + '</g>')
    a('<g id="FX_word" display="none" font-family="Anton" text-anchor="middle" data-px="0" data-py="-40"><text id="WDT" x="0" y="0" font-size="150" fill="#fff" stroke="#000" stroke-width="14" paint-order="stroke"></text></g>')
    # glowing eyes in the treeline (hook)
    a('<g id="IT_eyes" display="none" filter="url(#glowR)">' + ''.join(f'<g id="E{k}" opacity="0"><circle cx="-16" cy="0" r="9" fill="{"#ff3a2a" if k % 3 else "#ffd84a"}"/><circle cx="16" cy="0" r="9" fill="{"#ff3a2a" if k % 3 else "#ffd84a"}"/></g>' for k in range(12)) + '</g>')
    # a slash of static for the Slender Man flashes is the shared #glitch overlay

def hud(a):
    a('<g id="hud" opacity="0" font-family="Anton">')
    a('<g id="hudN" data-px="110" data-py="160"><text id="hudT" x="44" y="218" font-size="170" fill="#fff" stroke="#000" stroke-width="16" paint-order="stroke">12</text>'
      '<text id="hudL" x="250" y="210" font-size="82" fill="#ff3a3a" stroke="#000" stroke-width="12" paint-order="stroke">LEFT</text></g>')
    a('<g id="pill" opacity="0" data-px="50" data-py="270"><rect id="pillR" x="40" y="238" width="420" height="70" rx="35" fill="#111" stroke="#fff" stroke-width="5"/>'
      '<circle cx="80" cy="273" r="22" fill="#fff"/><circle cx="72" cy="270" r="6" fill="#111"/><circle cx="88" cy="270" r="6" fill="#111"/><rect x="74" y="282" width="12" height="8" fill="#111"/>'
      '<text id="pillT" x="114" y="292" font-size="46" fill="#fff" letter-spacing="2"></text></g>')
    a('</g>')

def overlays(a):
    # hook header
    a('<g id="hdr" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="300"><rect x="30" y="150" width="1020" height="300" rx="26" fill="#000" opacity=".55"/>'
      '<text x="540" y="270" font-size="104" fill="#fff" stroke="#000" stroke-width="14" paint-order="stroke">YOUR BIRTH MONTH</text>'
      '<text x="540" y="400" font-size="104" fill="#ff2a2a" stroke="#000" stroke-width="14" paint-order="stroke">PICKS YOUR MONSTER</text></g>')
    # monster card (month + monster), big first, then compact top right
    a('<g id="card" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="430"><rect x="60" y="300" width="960" height="270" rx="28" fill="#05060c" opacity=".72" stroke="#fff" stroke-width="4"/>'
      '<text id="cardM" x="540" y="420" font-size="118" fill="#7fd4ff" stroke="#000" stroke-width="14" paint-order="stroke" letter-spacing="4">JANUARY</text>'
      '<rect id="cardR" x="160" y="450" width="760" height="96" rx="16" fill="#d01a1a" stroke="#000" stroke-width="6"/>'
      '<text id="cardN" x="540" y="522" font-size="70" fill="#fff" stroke="#000" stroke-width="8" paint-order="stroke" letter-spacing="2">SLENDER MAN</text></g>')
    # the rule
    a('<g id="rule" opacity="0" font-family="Anton" data-px="540" data-py="400"><rect x="40" y="330" width="1000" height="130" rx="20" fill="#05060c" opacity=".78" stroke="#ff3a3a" stroke-width="5"/>'
      '<rect x="40" y="330" width="190" height="130" rx="20" fill="#d01a1a" stroke="#000" stroke-width="5"/><text x="135" y="420" text-anchor="middle" font-size="64" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke">RULE</text>'
      '<text id="ruleT" x="635" y="422" text-anchor="middle" font-size="66" fill="#fff" stroke="#000" stroke-width="8" paint-order="stroke"></text></g>')
    # outcome stamp
    a('<g id="stamp" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="900"><rect id="stR" x="140" y="760" width="800" height="270" rx="30" fill="none" stroke="#ff2a2a" stroke-width="18"/>'
      '<text id="stT" x="540" y="960" font-size="210" fill="#ff2a2a" stroke="#000" stroke-width="16" paint-order="stroke" letter-spacing="10">OUT</text>'
      '<text id="stM" x="540" y="740" font-size="84" fill="#fff" stroke="#000" stroke-width="12" paint-order="stroke" letter-spacing="4"></text></g>')
    # counter (Bloody Mary)
    a('<g id="cnt" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="560"><text id="cntT" x="540" y="620" font-size="230" fill="#ff2a2a" stroke="#000" stroke-width="18" paint-order="stroke">1</text></g>')
    # end card
    a('<g id="endc" opacity="0" font-family="Anton" text-anchor="middle"><rect width="1080" height="1920" fill="#05060c" opacity=".55"/>'
      '<text x="540" y="300" font-size="112" fill="#fff" stroke="#000" stroke-width="14" paint-order="stroke">DID YOUR MONTH</text>'
      '<text x="540" y="430" font-size="140" fill="#ff2a2a" stroke="#000" stroke-width="16" paint-order="stroke">SURVIVE?</text>')
    for i, (m, c, dk) in enumerate(MONTHS):
        x = 200 + (i % 3) * 340; y = 600 + (i // 3) * 220
        a(f'<g id="EC{i}" data-px="{x}" data-py="{y}"><rect x="{x - 140}" y="{y - 80}" width="280" height="160" rx="30" fill="{c}" stroke="#000" stroke-width="8"/>'
          f'<text x="{x}" y="{y + 36}" font-size="100" fill="#fff" stroke="#000" stroke-width="10" paint-order="stroke">{m}</text>'
          f'<g id="ECX{i}" opacity="0"><rect x="{x - 140}" y="{y - 80}" width="280" height="160" rx="30" fill="#000" opacity=".55"/><path d="M{x - 100},{y - 50} L{x + 100},{y + 50} M{x + 100},{y - 50} L{x - 100},{y + 50}" stroke="#ff2a2a" stroke-width="22" stroke-linecap="round"/></g>'
          f'<g id="ECV{i}" opacity="0"><circle cx="{x + 120}" cy="{y - 70}" r="40" fill="#2ad06a" stroke="#000" stroke-width="6"/><path d="M{x + 100},{y - 70} l14,16 l26,-32" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/></g></g>')
    a('<g id="endCta" opacity="0"><rect x="190" y="1480" width="700" height="140" rx="30" fill="#ffd84a" stroke="#000" stroke-width="8"/><text x="540" y="1580" font-size="96" fill="#000">COMMENT IT ↓</text></g>')
    a('</g>')

RIGS = [('SL', pc.slender), ('FR', pc.freddy), ('JA', pc.jason), ('PW', pc.pennywise), ('GF', pc.ghostface), ('KO', cast2.slit_woman),
        ('CH', pc.chucky), ('SH', cast2.siren_head), ('BM', cast2.bloody_mary), ('LF', pc.leatherface), ('MY', pc.myers), ('SB', pc.silbon)]
BGS = ['camp', 'dawn', 'woods', 'cabin', 'lake', 'office', 'road', 'wash', 'house']

def build_page():
    d = Doc(91); a = d.a
    a('<g id="cam">')
    for n in BGS:
        a(f'<image id="bg_{n}" display="none" href="layers/bg_{n}.png" width="1080" height="1920" preserveAspectRatio="none"/>')
    a('<g id="fogB" opacity=".45"><image href="layers/fog.png" x="-1080" width="3240" height="1920" preserveAspectRatio="none"/></g>')
    a('<clipPath id="wcl"><rect x="-200" y="-200" width="1480" height="1462"/></clipPath>')
    a('<g id="stage">')
    for P, fn in RIGS: fn(d, 0, 0, 1, P)
    for i in range(12): cast2.month_kid(d, i)
    gen.items(d); items2(a)
    a('<g id="wclip" clip-path="url(#wcl)"></g>')
    a('<image id="fgM" display="none" href="layers/fg_mirror.png" width="1080" height="1920"/>')
    a('</g>')
    a('<g id="fogF" opacity=".35"><image href="layers/fog.png" x="-1080" y="250" width="3240" height="1920" preserveAspectRatio="none"/></g>')
    a('</g>')
    a('<rect id="blk" width="1080" height="1920" fill="#000" opacity="0"/>')
    a('<image href="layers/grade.png" width="1080" height="1920"/>')
    a('<rect id="tint" width="1080" height="1920" fill="#ff3a10" opacity="0" style="mix-blend-mode:overlay"/>')
    a('<rect id="redv" width="1080" height="1920" fill="url(#redVig)" opacity="0"/>')
    a('<rect id="flash" width="1080" height="1920" fill="#fff" opacity="0"/>')
    a('<g id="glitch" opacity="0">' + ''.join(f'<rect id="gl{i}" x="0" y="{i * 160}" width="1080" height="30" fill="#fff" opacity=".3"/>' for i in range(12)) + '</g>')
    hud(a); overlays(a)
    a('<g id="cap" data-px="540" data-py="1640"></g>')
    svg = f'<svg id="S" xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>{DEFS}</defs>' + ''.join(d.O) + '</svg>'
    caps = json.load(open('caps.json')) if os.path.exists('caps.json') else []
    W = '/home/user/Videos/work'
    fs = open(f'{W}/fullnight/fsched.js').read(); fs = fs[:fs.index('function scheduleSound')]
    js = 'window.CAPS=' + json.dumps(caps) + ';\n' + open('ep.js').read() + '\n' + open(f'{W}/months/sound.js').read() + '\n' + fs + '\n' + (open('sched.js').read() if os.path.exists('sched.js') else 'function scheduleSound(){}')
    open('ep.html', 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8"></head><body style="margin:0;background:#000">' + svg + '<script>' + js + '</script></body></html>')
    print('page', len(svg) // 1000, 'KB')

build_page()
