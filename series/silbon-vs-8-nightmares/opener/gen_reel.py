# Two-reel opener (our version): SAVIOUR reel on top, MONSTER reel below, the winners clash. Template + portraits.
import sys, os, json, math, shutil
sys.path[:0] = ['/home/user/Videos/series/midnight-breach', '/home/user/Videos/series/midnight-breach/characters', '/home/user/Videos/series/midnight-breach/hook']
from lib import *
import lib
import plains_cast as pc
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); os.makedirs('layers', exist_ok=True)
DEFS = BASE_DEFS + lib.EXTRA + pc.DEFS
SRC = '/home/user/Videos/work/silbon2d/layers'

# name, portrait file, threat (1-5)
CARDS = {'JA': ('JASON', 4), 'FR': ('FREDDY', 4), 'MY': ('MICHAEL MYERS', 5), 'GF': ('GHOSTFACE', 3), 'PW': ('PENNYWISE', 5), 'SL': ('SLENDER MAN', 4),
         'CH': ('CHUCKY', 3), 'LF': ('LEATHERFACE', 4), 'DG': ('FARM DOG', 1), 'CS': ('THE CONSTABLE', 2), 'SB': ('EL SILBÓN', 5), 'JK': ('SPRING-HEELED JACK', 5), 'SH': ('BLACK SHUCK', 4)}

def save_svg(d, name):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>{DEFS}</defs>' + ''.join(d.O) + '</svg>'
    open(f'layers/{name}.html', 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8"></head><body style="margin:0;background:transparent">' + svg + '</body></html>')

def portraits():
    from characters import jack, constable as cst, black_shuck as bs
    for P in ('JA', 'FR', 'MY', 'GF', 'PW', 'SL', 'CH', 'LF', 'DG'): shutil.copy(f'{SRC}/p_{P}.png', f'layers/p_{P}.png')
    d = Doc(1); pc.silbon(d, 540, 960 + 575 * 2.2, 2.2, 'SB'); save_svg(d, 'p_SB')
    d = Doc(2); jack.head(d, 540, 960, 2.1, True, None); save_svg(d, 'p_JK')
    d = Doc(3); cst.rig(d, 540, 1900, 1.0, 'rimCoolR', 'C'); save_svg(d, 'p_CS')
    d = Doc(4); bs.rig(d, 540, 1300, 1.0, P='S'); save_svg(d, 'p_SH')

def card(a, P, rim, i):
    name, thr = CARDS[P]; w, h = 230, 330
    cut = [(-w/2 + 22, -h/2), (w/2 - 22, -h/2), (w/2, -h/2 + 22), (w/2, h/2 - 22), (w/2 - 22, h/2), (-w/2 + 22, h/2), (-w/2, h/2 - 22), (-w/2, -h/2 + 22)]
    a(f'<g id="{i}" data-px="0" data-py="0"><path d="{poly(cut)}" fill="url(#cardBg)" stroke="#040406" stroke-width="10"/>')
    a(f'<path d="{poly(cut)}" fill="none" stroke="{rim}" stroke-width="5"/>')
    a(f'<rect x="-100" y="-150" width="200" height="200" fill="url(#{"cardLightT" if rim == "#ffd870" else "cardLightB"})" clip-path="url(#cardClip)"/>')
    a(f'<image href="layers/p_{P}.png" x="-100" y="-150" width="200" height="200" clip-path="url(#cardClip)"/>')
    a(f'<rect x="-100" y="-150" width="200" height="200" fill="url(#cardShade)"/>')
    a(f'<rect x="-104" y="60" width="208" height="50" rx="6" fill="#0a0a10" stroke="{rim}" stroke-width="3"/>')
    fs = 32 if len(name) <= 9 else (24 if len(name) <= 13 else 19)
    a(f'<text y="{94 if fs > 20 else 92}" text-anchor="middle" font-family="Anton" font-size="{fs}" fill="#fff" letter-spacing="1">{name}</text>')
    for k in range(5):
        a(f'<path d="M{-52 + k * 26},134 l9,-14 l9,14 l-9,8 Z" fill="{rim if k < thr else "#2a2a34"}" stroke="#040406" stroke-width="2"/>')
    a('</g>')

def grid8(a):
    a('<path d="M-130,-170 L130,-170 L130,170 L-130,170 Z" fill="#1a0408" stroke="#ff3a3a" stroke-width="8"/>')
    for i, P in enumerate(['JA', 'FR', 'MY', 'GF', 'PW', 'SL', 'CH', 'LF']):
        x = -122 + (i % 2) * 124; y = -162 + (i // 2) * 82
        a(f'<image href="layers/p_{P}.png" x="{x + 22}" y="{y}" width="78" height="78"/>')


def build(top, bot, wt, wb, title):
    d = Doc(5); a = d.a
    a('<linearGradient id="cardBg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2a3a"/><stop offset="1" stop-color="#0c0c14"/></linearGradient>'
      '<linearGradient id="cardShade" x1="0" y1="0" x2="0" y2="1"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".7"/></linearGradient>'
      '<radialGradient id="cardLightT" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#8aa8e8"/><stop offset="1" stop-color="#1a2450"/></radialGradient>'
      '<radialGradient id="cardLightB" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#e86a6a"/><stop offset="1" stop-color="#3a0a10"/></radialGradient>'
      '<clipPath id="cardClip"><path d="M-78,-150 L78,-150 L100,-128 L100,50 L-100,50 L-100,-128 Z"/></clipPath>'
      '<linearGradient id="topBg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#040820"/><stop offset=".6" stop-color="#12205a"/><stop offset="1" stop-color="#26358a"/></linearGradient>'
      '<linearGradient id="botBg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a0a16"/><stop offset=".45" stop-color="#3a0610"/><stop offset="1" stop-color="#120206"/></linearGradient>'
      '<filter id="mblur" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur id="mbs" stdDeviation="0 0"/></filter><filter id="mblur2" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur id="mbs2" stdDeviation="0 0"/></filter>')
    a('<g id="cam">')
    a('<rect width="1080" height="960" fill="url(#topBg)"/><rect y="960" width="1080" height="960" fill="url(#botBg)"/>')
    for k in range(16):   # light rays from each reel's centre
        an = k / 16 * 2 * math.pi
        for cy, col in ((600, '#9ab8ff'), (1480, '#ff5a5a')):
            a(f'<path d="M540,{cy} L{f(540 + math.cos(an) * 1300)},{f(cy + math.sin(an) * 1300)} L{f(540 + math.cos(an + .1) * 1300)},{f(cy + math.sin(an + .1) * 1300)} Z" fill="{col}" opacity=".05" class="ray{0 if cy == 600 else 1}"/>')
    a('<rect width="1080" height="1920" filter="url(#grain)" opacity=".8"/>')
    # titles
    a('<g font-family="Anton" text-anchor="middle"><text x="540" y="150" font-size="40" fill="#9ab8ff" letter-spacing="14">CHOOSE YOUR</text>'
      '<text x="540" y="262" font-size="120" fill="#ffd870" stroke="#000" stroke-width="14" paint-order="stroke" letter-spacing="6" filter="url(#glowR)">SAVIOUR</text>'
      '<text x="540" y="1090" font-size="40" fill="#ffb0b0" letter-spacing="14">TONIGHT\'S</text>'
      '<text x="540" y="1202" font-size="120" fill="#ff3a3a" stroke="#000" stroke-width="14" paint-order="stroke" letter-spacing="6" filter="url(#glowR)">NIGHTMARE</text></g>')
    for nm, cy, cards, rim, mb in (('rt', 600, top, '#ffd870', 'mblur'), ('rb', 1480, bot, '#ff3a3a', 'mblur2')):
        a(f'<rect x="0" y="{cy - 250}" width="1080" height="500" fill="#000" opacity=".35"/>')
        a(f'<g id="{nm}" filter="url(#{mb})" transform="translate(540 {cy}) scale(1.3)">')
        for i, P in enumerate(cards): a(f'<g id="{nm}w{i}">'); card(a, P, rim, f'{nm}c{i}'); a('</g>')
        a('</g>')
        a(f'<g id="{nm}br" fill="none" stroke="{rim}" stroke-width="9" stroke-linecap="square">' + ''.join(
            f'<path d="M{540 + sx * 182},{cy + sy * 160} l0,{sy * 70} l{-sx * 60},0" transform="translate(0 {sy * 0})"/>' for sx in (-1, 1) for sy in (-1, 1)).replace('l0,', 'l0,') + '</g>')
        a(f'<path d="M518,{cy - 262} L562,{cy - 262} L540,{cy - 232} Z" fill="{rim}" stroke="#000" stroke-width="4"/><path d="M518,{cy + 262} L562,{cy + 262} L540,{cy + 232} Z" fill="{rim}" stroke="#000" stroke-width="4"/>')
        a(f'<g id="{nm}win" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="{cy + 300}"><text id="{nm}wt" x="540" y="{cy + 322}" font-size="60" fill="{rim}" stroke="#000" stroke-width="10" paint-order="stroke" letter-spacing="3"></text></g>')
    # ALL 8 stamp over the bottom reel
    a('<g id="all8" opacity="0" data-px="540" data-py="1480"><rect x="20" y="1250" width="1040" height="470" rx="20" fill="#120206" opacity=".92" stroke="#ff3a3a" stroke-width="8"/>')
    for i, P in enumerate(['JA', 'FR', 'MY', 'GF', 'PW', 'SL', 'CH', 'LF']):
        x = 85 + (i % 4) * 250 + (i // 4) * 0; y = 1280 + (i // 4) * 200
        a(f'<g class="m8" id="m8_{i}"><rect x="{x}" y="{y}" width="160" height="160" rx="10" fill="url(#cardLightB)" stroke="#000" stroke-width="5"/><image href="layers/p_{P}.png" x="{x}" y="{y}" width="160" height="160"/></g>')
    a('<text x="540" y="1700" text-anchor="middle" font-family="Anton" font-size="0" fill="#fff">.</text></g>')
    a('<g id="all8t" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="1480"><text x="540" y="1530" font-size="150" fill="#ff2a2a" stroke="#000" stroke-width="18" paint-order="stroke" transform="rotate(-6 540 1480)">ALL 8 OF THEM</text></g>')
    a('<g id="vs" data-px="110" data-py="960"><circle cx="110" cy="960" r="70" fill="#0a0a10" stroke="#fff" stroke-width="8"/><text x="110" y="985" text-anchor="middle" font-family="Anton" font-size="70" fill="#fff">VS</text></g>')
    # clash layer
    a('<g id="clash" opacity="0"><rect width="1080" height="1920" fill="#000" opacity=".6"/>')
    a(f'<g id="ct" data-px="0" data-py="0">'); card(a, top[wt], '#ffd870', 'ctc'); a('</g>')
    a(f'<g id="cb" data-px="0" data-py="0">'); grid8(a); a('</g>')
    a('<path id="bolt" d="M560,640 L500,860 L580,900 L470,1120 L610,860 L530,830 Z" fill="#fff8d0" stroke="#ff3a3a" stroke-width="8" opacity="0" filter="url(#glowR)"/>')
    a(f'<g id="ctitle" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="1600"><text x="540" y="1560" font-size="84" fill="#fff" stroke="#000" stroke-width="12" paint-order="stroke">{title[0]}</text>'
      f'<text x="540" y="1680" font-size="100" fill="#ff2a2a" stroke="#000" stroke-width="14" paint-order="stroke">{title[1]}</text></g>')
    a('</g>')
    a('</g>')
    a('<rect width="1080" height="1920" fill="url(#vig)"/><rect id="flash" width="1080" height="1920" fill="#fff" opacity="0"/>')
    svg = f'<svg id="S" xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>{DEFS}</defs>' + ''.join(d.O) + '</svg>'
    cfg = {'nt': len(top), 'nb': len(bot), 'wt': wt, 'wb': wb, 'names': [CARDS[top[wt]][0], CARDS[bot[wb]][0]]}
    W = '/home/user/Videos/work'; fs = open(f'{W}/fullnight/fsched.js').read(); fs = fs[:fs.index('function scheduleSound')]
    js = 'window.CFG=' + json.dumps(cfg) + ';\n' + open('reel.js').read() + '\n' + open(f'{W}/months/sound.js').read() + '\n' + fs
    open('reel.html', 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8"></head><body style="margin:0;background:#000">' + svg + '<script>' + js + '</script></body></html>')

if __name__ == '__main__':
    if 'port' in sys.argv: portraits(); sys.exit()
    TOP = ['JA', 'FR', 'SB', 'MY', 'DG', 'GF', 'PW', 'SL', 'CH', 'LF'] * 4
    BOT = ['JA', 'FR', 'MY', 'GF', 'PW', 'SL', 'CH', 'LF'] * 4
    assert TOP[32] == 'SB'
    build(TOP, BOT, 32, 21, ('EL SILBÓN VS 8 NIGHTMARES', 'CAN YOU SURVIVE?'))
