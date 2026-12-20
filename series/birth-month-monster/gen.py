# El Silbón vs 9 Saviours: backgrounds (rasterised once to PNG) + one live SVG page with every rig.
import sys, os, json, math, re
sys.path[:0] = ['/home/user/Videos/series/midnight-breach', '/home/user/Videos/series/midnight-breach/characters']
from lib import *
import lib
import plains_cast as pc
import bgs
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
DEFS = BASE_DEFS + lib.EXTRA + pc.DEFS + '<radialGradient id="cardLightB" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#e86a6a"/><stop offset="1" stop-color="#3a0a10"/></radialGradient>'

def save_svg(d, name, w=1080, h=1920, extra_defs=''):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{DEFS}{extra_defs}</defs>' + ''.join(d.O) + '</svg>'
    open(f'layers/{name}.html', 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8"></head><body style="margin:0;background:transparent">' + svg + '</body></html>')

HZ = 1180   # horizon

def grass_row(d, y, n, h0, h1, col, tip, w0=7, xr=(-20, 1100), lean=0.0, op=1.0):
    a = d.a; R = d.R; out = []
    for _ in range(n):
        x = R.uniform(*xr); h = R.uniform(h0, h1); w = R.uniform(w0 * 0.6, w0 * 1.3); lx = lean * h + R.uniform(-0.25, 0.25) * h
        out.append(f'<path d="M{f(x - w)},{f(y)} Q{f(x + lx * 0.3)},{f(y - h * 0.6)} {f(x + lx)},{f(y - h)} Q{f(x + lx * 0.3 + w * 0.4)},{f(y - h * 0.55)} {f(x + w)},{f(y)} Z" fill="{col}"/>')
        if tip and R.random() < 0.55: out.append(f'<path d="M{f(x + lx * 0.55)},{f(y - h * 0.72)} Q{f(x + lx * 0.8)},{f(y - h * 0.9)} {f(x + lx)},{f(y - h)}" stroke="{tip}" stroke-width="{f(max(1.5, w * 0.35))}" fill="none"/>')
    a(f'<g opacity="{op}">' + ''.join(out) + '</g>')

def palm(d, x, y, h, col, s=1.0):
    a = d.a; R = d.R
    tx = x + R.uniform(-30, 30) * s
    a(f'<path d="M{f(x - 7 * s)},{f(y)} Q{f(x + (tx - x) * 0.3)},{f(y - h * 0.5)} {f(tx - 4 * s)},{f(y - h)} L{f(tx + 4 * s)},{f(y - h)} Q{f(x + (tx - x) * 0.3 + 6 * s)},{f(y - h * 0.5)} {f(x + 7 * s)},{f(y)} Z" fill="{col}"/>')
    for k in range(13):
        ang = -math.pi * (0.05 + 0.9 * k / 12) + R.uniform(-0.08, 0.08); L = R.uniform(70, 110) * s
        ex, ey = tx + math.cos(ang) * L, y - h + math.sin(ang) * L * 0.75 + (abs(math.cos(ang)) * 30 * s)
        a(f'<path d="M{f(tx)},{f(y - h)} L{f(ex)},{f(ey)} L{f(ex + 8 * s)},{f(ey + 10 * s)} Z" fill="{col}" stroke="{col}" stroke-width="{f(3 * s)}"/>')

def bg_plains(d):
    a = d.a; R = d.R
    a('<linearGradient id="skyP" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050820"/><stop offset=".42" stop-color="#16205a"/><stop offset=".7" stop-color="#36307a"/><stop offset=".88" stop-color="#6a4592"/><stop offset="1" stop-color="#c0708c"/></linearGradient>')
    a('<linearGradient id="groundP" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a4a6a"/><stop offset=".12" stop-color="#1a3848"/><stop offset=".5" stop-color="#0f2630"/><stop offset="1" stop-color="#060f14"/></linearGradient>')
    a('<linearGradient id="pathP" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a6a9a"/><stop offset=".4" stop-color="#3a3a58"/><stop offset="1" stop-color="#1c1a26"/></linearGradient>')
    a('<linearGradient id="cloudP" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a96d8"/><stop offset=".35" stop-color="#3a3f80"/><stop offset="1" stop-color="#1a1d48" stop-opacity="0"/></linearGradient>')
    a(f'<rect width="1080" height="{HZ + 10}" fill="url(#skyP)"/>')
    for _ in range(190):
        x, y = R.uniform(0, 1080), R.uniform(0, 900) ** 1.0; r = R.choice([1, 1, 1.4, 1.8, 2.4])
        a(f'<circle cx="{f(x)}" cy="{f(y * 0.95)}" r="{r}" fill="#fff" opacity="{f(R.uniform(.3, .95) * (1 - y / 1300))}"/>')
    a('<circle cx="770" cy="420" r="560" fill="url(#moonHalo)"/><circle cx="770" cy="420" r="260" fill="url(#moonHalo)"/>')
    a('<circle cx="770" cy="420" r="138" fill="url(#moon)"/>')
    for (cx, cy, r) in [(730, 380, 26), (812, 452, 18), (790, 360, 12), (742, 470, 14), (835, 400, 9)]:
        a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#b8b29c" opacity=".45"/>')
    # cloud bands (lit tops)
    for (cx, cy, rx, ry, o) in [(260, 560, 420, 60, .85), (900, 640, 360, 46, .8), (600, 760, 520, 54, .7), (120, 860, 300, 40, .6), (980, 900, 280, 36, .55), (240, 260, 260, 30, .5)]:
        pts = []
        for k in range(18):
            ang = math.pi * k / 17; pts.append((cx - rx * math.cos(ang), cy - ry * math.sin(ang) * R.uniform(.6, 1.25)))
        pts += [(cx + rx, cy + ry * 0.35), (cx - rx, cy + ry * 0.35)]
        a(f'<path d="{stroke_path(pts[:18])} L{f(cx + rx)},{f(cy + ry * .35)} L{f(cx - rx)},{f(cy + ry * .35)} Z" fill="url(#cloudP)" opacity="{o}"/>')
    a('<ellipse cx="540" cy="1150" rx="800" ry="120" fill="#e08aa0" opacity=".28" filter="url(#blur40)"/>')
    # distant tree line + palms
    pts = [(0, HZ)]
    for x in range(0, 1100, 30): pts.append((x, HZ - 18 - 14 * abs(math.sin(x * 0.013)) - R.uniform(0, 10)))
    pts.append((1080, HZ))
    a(f'<path d="{poly(pts)}" fill="#1a1a46"/>')
    for (x, h, s) in [(70, 190, .9), (130, 150, .7), (420, 120, .6), (600, 140, .65), (650, 175, .8), (980, 210, 1.0), (1040, 160, .75)]:
        palm(d, x, HZ - 10, h, '#12123a', s)
    # farmhouse with warm windows (left)
    a('<circle cx="250" cy="1140" r="150" fill="url(#warm)" opacity=".55"/>')
    a(f'<path d="{poly([(180, HZ), (180, 1112), (250, 1072), (320, 1112), (320, HZ)])}" fill="#10102a" stroke="#05050c" stroke-width="3"/><path d="M170,1116 L250,1066 L330,1116" stroke="#05050c" stroke-width="8" fill="none"/>')
    a('<rect x="204" y="1128" width="26" height="22" fill="#ffc260"/><rect x="268" y="1128" width="26" height="22" fill="#ffb040"/><rect x="246" y="1140" width="14" height="40" fill="#2a1a10"/>')
    a('<rect x="330" y="1130" width="80" height="50" fill="#0c0c22"/>')
    # ground
    a(f'<rect x="0" y="{HZ}" width="1080" height="{1920 - HZ}" fill="url(#groundP)"/>')
    a(f'<ellipse cx="770" cy="{HZ + 40}" rx="420" ry="40" fill="#9ab0e0" opacity=".18" filter="url(#blur8)"/>')   # moonlit sheen
    # dirt road winding to the horizon
    a(f'<path d="M470,{HZ} C500,1300 380,1420 420,1560 C460,1720 300,1840 240,1920 L760,1920 C760,1800 640,1700 610,1560 C580,1420 560,1300 500,{HZ} Z" fill="url(#pathP)" opacity=".85"/>')
    for _ in range(70):
        y = R.uniform(HZ + 30, 1910); x = 490 + (y - HZ) * R.uniform(-.25, .25)
        a(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(2 + (y - HZ) / 90)}" ry="{f(1 + (y - HZ) / 200)}" fill="#0a0a14" opacity=".55"/>')
    # grass bands, far to near
    for j, y in enumerate(range(HZ + 8, 1920, 28)):
        k = (y - HZ) / (1920 - HZ)
        col = ['#173838', '#163434', '#122c2c', '#0e2424', '#0b1c1e'][min(4, int(k * 5))]
        tip = ['#5a9a98', '#4a8a8a', '#3e7a7c', '#2e6062', '#244a4c'][min(4, int(k * 5))]
        n = int(80 - 40 * k); hh = 8 + 70 * k * k + 6
        for side in ((-20, 400 + 40 * k * 0), (600 - 0, 1100)):
            grass_row(d, y, n // 2, hh * 0.5, hh, col, tip, 3 + 6 * k, xr=side, lean=0.12)
    # fence posts along the road (left)
    for i, (x, y, h) in enumerate([(380, 1215, 34), (330, 1260, 50), (260, 1330, 74), (160, 1440, 110), (20, 1600, 160)]):
        a(f'<path d="{poly([(x - h * .09, y), (x + h * .09, y), (x + h * .07, y - h), (x - h * .08, y - h * 1.04)])}" fill="#1a1612" stroke="#05050a" stroke-width="{f(2 + h / 40)}"/>')
    wires = [(380, 1215), (330, 1260), (260, 1330), (160, 1440), (20, 1600)]
    for dy in (0.55, 0.85):
        a(f'<path d="' + 'M' + ' Q'.join(f'{f(x)},{f(y - [34, 50, 74, 110, 160][i] * dy)}' if i == 0 else f'{f((x + wires[i - 1][0]) / 2)},{f((y - [34, 50, 74, 110, 160][i] * dy + wires[i - 1][1] - [34, 50, 74, 110, 160][i - 1] * dy) / 2 + 6)} {f(x)},{f(y - [34, 50, 74, 110, 160][i] * dy)}' for i, (x, y) in enumerate(wires)) + '" stroke="#5a6a8a" stroke-width="2" fill="none" opacity=".7"/>')
    # lone dead tree (right)
    def branch(x, y, ang, L, w, depth):
        if depth == 0 or L < 12: return
        x2, y2 = x + math.cos(ang) * L, y + math.sin(ang) * L
        a(f'<path d="{blade([(x, y), (x2, y2)], [w, w * 0.6])}" fill="#0a0a1c" stroke="#04040a" stroke-width="2"/>')
        for da in (-0.45, 0.38):
            branch(x2, y2, ang + da + R.uniform(-.2, .2), L * R.uniform(.62, .78), w * 0.62, depth - 1)
    branch(930, 1330, -math.pi / 2 - 0.08, 190, 36, 7)
    a('<path d="M880,1336 C910,1300 950,1300 990,1338 Z" fill="#0a0a1c"/>')
    # horizon mist
    for _ in range(10): a(f'<ellipse cx="{f(R.uniform(0, 1080))}" cy="{f(R.uniform(HZ - 20, HZ + 80))}" rx="{f(R.uniform(160, 340))}" ry="{f(R.uniform(16, 30))}" fill="#b0a8e0" opacity=".14" filter="url(#blur8)"/>')

def fg_grass(d):
    a = d.a
    grass_row(d, 1935, 120, 120, 300, '#03080a', '#1e4446', 14, lean=0.1)
    grass_row(d, 1935, 60, 200, 380, '#020506', '#163436', 18, xr=(-40, 220), lean=0.15)
    grass_row(d, 1935, 60, 200, 380, '#020506', '#163436', 18, xr=(860, 1120), lean=-0.1)

def fog(d):
    a = d.a; R = d.R
    for _ in range(22):
        x, y = R.uniform(0, 1080), R.uniform(1120, 1750); rx, ry = R.uniform(200, 420), R.uniform(30, 70)
        for ox in (-1080, 0, 1080):
            a(f'<ellipse cx="{f(x + ox)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="#a8b4e8" opacity="{f(R.uniform(.06, .14))}" filter="url(#blur40)"/>')

def grade_layer(d):
    d.a('<rect width="1080" height="1920" fill="url(#vig)"/><rect width="1080" height="1920" filter="url(#grain)"/>')

# ---------------------------------------------------------------- items (drawn at the origin)
def items(d):
    a = d.a
    a('<g id="IT_mask" display="none">'); pc.hockey_mask(a, 0, 0, 1.0, 0); a('</g>')
    a('<g id="IT_hat" display="none">'); pc.fedora(a, None, 0, 0, 1.0, 0); a('</g>')
    a('<g id="IT_knife" display="none"><g filter="url(#rimCoolR)">'); pc.knife(a, 0, 0); a('</g><circle id="IT_glint" cx="6" cy="120" r="30" fill="#fff" opacity=".0" filter="url(#blur8)"/></g>')
    a('<g id="IT_phone" display="none">'); pc.phone(a, 0, 0, 'IT'); a('</g>')
    a(f'<g id="IT_string" display="none"><path d="M0,0 C-30,-60 30,-120 -10,-200" stroke="#d8d8d8" stroke-width="3" fill="none"/><path d="M-22,-200 L2,-200 L-10,-214 Z" fill="#8a0a10" stroke="#040406" stroke-width="3"/>'
      '<path d="M-10,-214 l-40,-30 l14,-6 Z M-10,-214 l30,-40 l6,12 Z M-10,-214 l-6,-46 l12,2 Z" fill="#c8101a" stroke="#040406" stroke-width="3"/></g>')
    a('<g id="IT_bal" display="none" data-px="0" data-py="-100"><path d="M0,0 C-20,60 20,120 -6,190" stroke="#d8d8d8" stroke-width="3" fill="none"/><ellipse cx="0" cy="-100" rx="84" ry="100" fill="#c8101a" stroke="#040406" stroke-width="5"/>'
      '<ellipse cx="-28" cy="-142" rx="20" ry="32" fill="#ff8a8a" opacity=".75"/><path d="M-12,0 L12,0 L0,-18 Z" fill="#8a0a10" stroke="#040406" stroke-width="3"/></g>')
    a('<g id="IT_saw" display="none"><g filter="url(#rimCoolR)">'); pc.chainsaw(a, 0, 0, None); a('</g></g>')
    a('<g id="IT_sack" display="none" data-px="0" data-py="0"><g filter="url(#rimCoolR)">'
      '<path d="M-20,-300 C-160,-300 -230,-160 -200,-40 C-180,40 180,40 200,-40 C230,-160 160,-300 20,-300 Z" fill="url(#pcSack)" stroke="#040406" stroke-width="7"/>'
      '<path d="M-40,-300 C-40,-340 40,-340 40,-300 Z" fill="#3a2a16" stroke="#040406" stroke-width="5"/><path d="M-60,-290 C-20,-270 20,-270 60,-290" stroke="#2a1a0c" stroke-width="12" fill="none"/>'
      '<path d="M-120,-200 C-100,-120 -120,-60 -140,-20 M60,-240 C90,-150 80,-80 110,-20 M-20,-260 C0,-180 -10,-100 10,-10" stroke="#000" stroke-width="7" opacity=".35" fill="none"/>'
      '<path d="M80,-330 l40,-70 l14,6 l-40,70" fill="#e0d8c0" stroke="#040406" stroke-width="3"/></g></g>')
    # effects
    a('<g id="FX_rings" display="none">' + ''.join(f'<circle id="FX_r{i}" cx="0" cy="0" r="100" fill="none" stroke="#e8f4ff" stroke-width="10"/>' for i in range(4)) + '</g>')
    a('<g id="FX_pop" display="none">' + ''.join(f'<path id="FX_p{i}" d="M0,0 l30,-10 l-6,30 Z" fill="#c8101a" stroke="#040406" stroke-width="3"/>' for i in range(10)) + '</g>')
    a('<g id="FX_bark" display="none">' + ''.join(f'<path d="M{f(math.cos(an) * 60)},{f(math.sin(an) * 60)} L{f(math.cos(an) * 150)},{f(math.sin(an) * 150)}" stroke="#fff4d0" stroke-width="12" stroke-linecap="round"/>' for an in [math.pi + k * 0.35 - 0.7 for k in range(5)]) + '</g>')
    a('<g id="FX_sawl" display="none">' + ''.join(f'<path d="M{80 + k * 40},{-60 + k * 30} l70,-20 M{80 + k * 40},{60 - k * 30} l70,20" stroke="#fff" stroke-width="8" stroke-linecap="round"/>' for k in range(3)) + '</g>')
    a('<g id="FX_z" display="none" font-family="Anton" fill="#cfe0ff" stroke="#000" stroke-width="6" paint-order="stroke"><text id="FX_z0" font-size="70">Z</text><text id="FX_z1" font-size="54">Z</text><text id="FX_z2" font-size="40">Z</text></g>')
    a('<g id="FX_ring" display="none" font-family="Anton" font-size="80" fill="#9ad4ff" stroke="#000" stroke-width="8" paint-order="stroke"><text x="0" y="0">)))</text></g>')

PORT = [('JA', 1.0, 'JASON'), ('FR', .85, 'FREDDY'), ('MY', 1.0, 'MICHAEL'), ('GF', .8, 'GHOSTFACE'), ('PW', .8, 'PENNYWISE'), ('SL', 1.05, 'SLENDER'), ('CH', .55, 'CHUCKY'), ('LF', .9, 'LEATHERFACE'), ('DG', .85, 'FARM DOG')]
HEADC = {'JA': 470, 'FR': 500, 'MY': 480, 'GF': 470, 'PW': 515, 'SL': 545, 'CH': 510, 'LF': 500}
def portraits():
    FN = {'JA': pc.jason, 'FR': pc.freddy, 'MY': pc.myers, 'GF': pc.ghostface, 'PW': pc.pennywise, 'SL': pc.slender, 'CH': pc.chucky, 'LF': pc.leatherface, 'DG': pc.farmdog}
    for P, s, _ in PORT:
        d = Doc(1); k = s * 3
        if P == 'DG': FN[P](d, 540 + 225 * k, 960 + 75 * k, k, P, 'rimCoolR')
        else: FN[P](d, 540, 960 + HEADC[P] * k, k, P)
        save_svg(d, 'p_' + P)

def wheel(d):
    a = d.a; R = 380
    a('<clipPath id="pclip"><circle r="92"/></clipPath>')
    a('<g id="wheelG" opacity="0" transform="translate(540 1250)">')
    a('<circle r="440" fill="#000" opacity=".7" filter="url(#blur40)"/><circle id="wGlow" r="410" fill="none" stroke="#ff2a2a" stroke-width="34" opacity=".5" filter="url(#blur20)"/>')
    a('<g id="wheel">')
    cols = ['#8a0e18', '#17171f', '#2a1c4a']
    for i, (P, s, name) in enumerate(PORT):
        a0, a1 = math.radians(-110 + i * 40), math.radians(-70 + i * 40); am = -90 + i * 40
        a(f'<path d="M0,0 L{f(R * math.cos(a0))},{f(R * math.sin(a0))} A{R},{R} 0 0 1 {f(R * math.cos(a1))},{f(R * math.sin(a1))} Z" fill="{cols[i % 3]}" stroke="#040406" stroke-width="6"/>')
        a(f'<path d="M0,0 L{f(R * math.cos(a0))},{f(R * math.sin(a0))}" stroke="#d8b060" stroke-width="3" opacity=".7"/>')
        rx, ry = 238 * math.cos(math.radians(am)), 238 * math.sin(math.radians(am))
        a(f'<g transform="translate({f(rx)} {f(ry)}) rotate({am + 90})"><circle r="98" fill="#0a0a12"/><image href="layers/p_{P}.png" x="-96" y="-96" width="192" height="192" clip-path="url(#pclip)"/>'
          f'<circle r="96" fill="none" stroke="#d8b060" stroke-width="7"/><circle r="96" fill="none" stroke="#040406" stroke-width="2"/>'
          f'<text y="-112" text-anchor="middle" font-family="Anton" font-size="{30 if len(name) < 9 else 25}" fill="#fff" stroke="#000" stroke-width="6" paint-order="stroke" letter-spacing="2">{name}</text></g>')
    a(f'<circle r="{R + 12}" fill="none" stroke="url(#brass)" stroke-width="28"/><circle r="{R + 26}" fill="none" stroke="#040406" stroke-width="4"/><circle r="{R - 2}" fill="none" stroke="#040406" stroke-width="4"/>')
    for k in range(18):
        an = math.radians(k * 20); a(f'<circle class="b{k % 2}" cx="{f((R + 12) * math.cos(an))}" cy="{f((R + 12) * math.sin(an))}" r="8" fill="#fff4c0" stroke="#040406" stroke-width="2"/>')
    a('<circle r="74" fill="url(#brass)" stroke="#040406" stroke-width="6"/><circle r="50" fill="#120406" stroke="#040406" stroke-width="4"/>'
      '<circle cx="-16" cy="-4" r="9" fill="url(#pcEye)"/><circle cx="16" cy="-4" r="9" fill="url(#pcEye)"/>')
    a('</g>')
    a(f'<path id="wHi" opacity="0" d="M0,0 L{f(R * math.cos(math.radians(-110)))},{f(R * math.sin(math.radians(-110)))} A{R},{R} 0 0 1 {f(R * math.cos(math.radians(-70)))},{f(R * math.sin(math.radians(-70)))} Z" fill="#fff" stroke="#ffe080" stroke-width="12"/>')
    a(f'<g id="wPtr" data-px="0" data-py="{-R - 70}"><path d="M-44,{-R - 70} L44,{-R - 70} L0,{-R + 26} Z" fill="#ff2a2a" stroke="#040406" stroke-width="7"/><circle cy="{-R - 70}" r="20" fill="url(#brass)" stroke="#040406" stroke-width="5"/></g>')
    a('</g>')

def spider(d):
    a = d.a; OL = '#040406'
    a('<g id="SP" display="none"><g id="SP_body" data-px="0" data-py="0"><g filter="url(#rimCoolR)">')
    n = 0
    for side in (-1, 1):
        for k in range(4):
            ax, ay = side * 60, -30 + k * 28; kx, ky = side * (230 + k * 18), -230 + k * 60; fx, fy = side * (360 + k * 10), 170 + k * 30
            a(f'<g id="SP_leg{n}" data-px="{ax}" data-py="{ay}"><path d="{blade([(ax, ay), (kx, ky), (fx, fy)], [30, 22, 8])}" fill="#1c1018" stroke="{OL}" stroke-width="6"/>'
              f'<path d="M{kx},{ky} l{side * 8},-10" stroke="#5a3a50" stroke-width="4"/></g>'); n += 1
    a(f'<ellipse cx="0" cy="-60" rx="180" ry="150" fill="url(#pcBlack)" stroke="{OL}" stroke-width="7"/>')
    for (x, y, r) in [(0, -120, 34), (-90, -40, 24), (90, -40, 24), (0, 10, 20)]: a(f'<path d="M{x},{y - r} L{x + r * .8},{y} L{x},{y + r} L{x - r * .8},{y} Z" fill="#c0101a" stroke="{OL}" stroke-width="4"/>')
    a('<path d="M-150,-120 C-60,-170 60,-170 150,-120" stroke="#8a8a94" stroke-width="8" fill="none" opacity=".6"/>')
    for k in range(9):
        ang = math.pi * (k / 8); rx = -120 * math.cos(ang)
        a(f'<path d="M{f(rx * .7)},40 L{f(rx - 26)},14 L{f(rx + 26)},10 Z" fill="#e8e4dc" stroke="{OL}" stroke-width="3"/>')
    a(f'<path d="M-130,110 C-160,60 -120,40 -90,60 Z M130,110 C160,60 120,40 90,60 Z" fill="#c8401a" stroke="{OL}" stroke-width="4"/>')
    a(f'<ellipse cx="0" cy="110" rx="100" ry="90" fill="#ece8e0" stroke="{OL}" stroke-width="6"/>')
    a('<path d="M-34,92 L-40,40 M34,92 L40,40" stroke="#c0101a" stroke-width="6"/>')
    a('<g id="SP_eyes"><circle cx="-34" cy="96" r="16" fill="#ffcc30"/><circle cx="34" cy="96" r="16" fill="#ffcc30"/><circle cx="-32" cy="96" r="6" fill="#000"/><circle cx="36" cy="96" r="6" fill="#000"/></g>')
    a(f'<path d="M-50,140 C-24,176 24,176 50,140 L56,124 C24,152 -24,152 -56,124 Z" fill="#c0101a" stroke="{OL}" stroke-width="4"/>')
    for k in range(5): a(f'<path d="M{-36 + k * 18},146 l6,14 l6,-14" fill="#fff" stroke="{OL}" stroke-width="1.5"/>')
    a('</g></g></g>')

def fears(d):
    a = d.a; OL = '#040406'
    icons = {
      0: ('WHIP', '<path d="M-60,60 L-20,20" stroke="#5a3a1c" stroke-width="22" stroke-linecap="round"/><path d="M-20,20 C40,-40 80,-60 60,-100 C40,-130 -20,-110 -40,-70" stroke="#2a1a0c" stroke-width="9" fill="none" stroke-linecap="round"/>'),
      1: ('CHILI', '<path d="M-50,-50 C-80,0 -40,80 50,90 C20,40 10,-10 -10,-50 Z" fill="#d0201a" stroke="#040406" stroke-width="6"/><path d="M-40,-40 C-30,-20 -30,20 -10,50" stroke="#ff8a6a" stroke-width="6" fill="none" opacity=".7"/><path d="M-50,-50 C-40,-80 -20,-90 0,-96 M-56,-46 C-30,-60 -10,-58 -6,-52" stroke="#3a8a2a" stroke-width="10" fill="none" stroke-linecap="round"/>'),
      2: ('DOGS', '<image href="layers/p_DG.png" x="-100" y="-110" width="200" height="200"/>')}
    for i, (name, art) in icons.items():
        x = 210 + i * 330
        a(f'<g id="FC{i}" opacity="0" data-px="{x}" data-py="820"><g transform="translate({x} 820)">')
        a(f'<path d="{poly([(-120, -160), (100, -160), (130, -130), (130, 160), (110, 180), (-130, 180), (-130, -140)])}" fill="#14141c" stroke="#ff3a3a" stroke-width="8"/>')
        a(f'<rect x="-110" y="-140" width="220" height="230" rx="8" fill="url(#cardLightB)"/>{art}')
        a(f'<text y="150" text-anchor="middle" font-family="Anton" font-size="56" fill="#fff" stroke="#000" stroke-width="8" paint-order="stroke">{name}</text></g></g>')

def build_page():
    d = Doc(77); a = d.a
    a('<g id="cam">')
    a('<image id="bg" href="layers/bg_plains.png" x="0" y="0" width="1080" height="1920" preserveAspectRatio="none"/>')
    for n, i in (('drain', 'bgD'), ('barn', 'bgB'), ('porch', 'bgH')): a(f'<image id="{i}" display="none" href="layers/bg_{n}.png" x="0" y="0" width="1080" height="1920" preserveAspectRatio="none"/>')
    a('<g id="warmL" opacity="0"><circle cx="250" cy="1150" r="700" fill="url(#warm)" opacity=".75"/></g>')
    a('<g id="fogB"><image href="layers/fog.png" x="-1080" width="3240" height="1920" preserveAspectRatio="none"/></g>')
    a('<g id="stage">')
    pc.silbon(d, 0, 0, 1, 'SB'); pc.jason(d, 0, 0, 1, 'JA'); pc.freddy(d, 0, 0, 1, 'FR'); pc.myers(d, 0, 0, 1, 'MY')
    pc.ghostface(d, 0, 0, 1, 'GF'); pc.pennywise(d, 0, 0, 1, 'PW'); pc.slender(d, 0, 0, 1, 'SL'); pc.chucky(d, 0, 0, 1, 'CH')
    pc.leatherface(d, 0, 0, 1, 'LF'); pc.farmdog(d, 0, 0, 1, 'DG', 'rimCoolR')
    items(d); spider(d)
    a('</g>')
    a('<g id="fogF" opacity=".7"><image href="layers/fog.png" x="-1080" y="250" width="3240" height="1920" preserveAspectRatio="none"/></g>')
    a('<image id="fg" href="layers/fg_grass.png" x="0" y="0" width="1080" height="1920"/>')
    a('</g>')
    # darkness layer with eyes (above the world)
    a('<rect id="blk" width="1080" height="1920" fill="#000" opacity="0"/>')
    a('<g id="dEyes" opacity="0" filter="url(#eyeGlow)"><circle id="dE0" cx="470" cy="900" r="30" fill="url(#pcEye)"/><circle id="dE1" cx="610" cy="900" r="30" fill="url(#pcEye)"/></g>')
    a('<image href="layers/grade.png" x="0" y="0" width="1080" height="1920"/>')
    a('<rect id="redv" width="1080" height="1920" fill="url(#redVig)" opacity="0"/>')
    a('<rect id="flash" width="1080" height="1920" fill="#fff" opacity="0"/>')
    # static bars (Slender glitch)
    a('<g id="glitch" opacity="0">' + ''.join(f'<rect id="gl{i}" x="0" y="{i * 160}" width="1080" height="30" fill="#fff" opacity=".25"/>' for i in range(12)) + '</g>')
    # board X marks (screen space)
    a('<g id="xs">' + ''.join(f'<g id="X{i}" opacity="0" data-px="0" data-py="0"><path d="M-70,-70 L70,70 M70,-70 L-70,70" stroke="#000" stroke-width="40" stroke-linecap="round"/><path d="M-70,-70 L70,70 M70,-70 L-70,70" stroke="#ff2a2a" stroke-width="24" stroke-linecap="round"/></g>' for i in range(8)) + '</g>')
    a('<g id="nums" font-family="Anton" font-size="64" text-anchor="middle" fill="#fff" stroke="#000" stroke-width="10" paint-order="stroke" opacity="0">' + ''.join(f'<text id="N{i}">{i + 1}</text>' for i in range(9)) + '</g>')
    a('<g id="qm" opacity="0" font-family="Anton" text-anchor="middle"><text x="540" y="1150" font-size="560" fill="#ff2a2a" stroke="#000" stroke-width="24" paint-order="stroke">?</text></g>')
    # plates
    a('<g id="rule" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="820"><rect x="190" y="660" width="700" height="300" rx="20" fill="#0a0a14" stroke="#ff2a2a" stroke-width="10" opacity=".9"/>'
      '<text id="ruleH" x="540" y="745" font-size="54" fill="#c9cfdc" letter-spacing="12">THE RULE</text><text id="ruleT" x="540" y="900" font-size="120" fill="#fff" letter-spacing="2">LOUD = FAR</text></g>')
    a('<g id="tag" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="560"><rect id="tagR" x="80" y="490" width="920" height="120" rx="16" fill="#2aa860" stroke="#000" stroke-width="8"/><text id="tagT" x="540" y="580" font-size="66" fill="#fff" stroke="#000" stroke-width="8" paint-order="stroke">LOUD = FAR</text></g>')
    fears(d)
    a('<g id="locG" opacity="0" font-family="Anton"><rect x="40" y="56" width="640" height="118" rx="14" fill="#000" opacity=".62"/><rect x="40" y="56" width="12" height="118" fill="#ff2a2a"/>'
      '<text id="locA" x="76" y="104" font-size="38" fill="#ff5a5a" letter-spacing="4">11:47 PM</text><text id="locB" x="76" y="158" font-size="50" fill="#fff" letter-spacing="3">THE STORM DRAIN</text></g>')
    a('<g id="stampE" opacity="0" data-px="540" data-py="420">'); stamp(d, 540, 420, 'ESCAPED', 120, -9, '#ff2a2a', 540, 170); a('</g>')
    # HUD
    a('<g id="hud" opacity="0" font-family="Anton"><rect x="40" y="70" width="300" height="118" rx="14" fill="#000" opacity=".55"/><text x="66" y="112" font-size="30" fill="#c9cfdc" letter-spacing="4">SAVIOURS LEFT</text>'
      '<g id="hudN" data-px="190" data-py="160"><text id="hudT" x="66" y="176" font-size="64" fill="#fff">9</text></g>'
      + ''.join(f'<circle id="pip{i}" cx="{140 + i * 22}" cy="156" r="8" fill="#6ae08a" stroke="#000" stroke-width="3"/>' for i in range(9)) + '</g>')
    a('<g id="chip" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="300"><rect id="chipR" x="200" y="250" width="680" height="96" rx="14" fill="#d01a1a" stroke="#000" stroke-width="8"/>'
      '<text id="chipT" x="540" y="320" font-size="58" fill="#fff" letter-spacing="3" stroke="#000" stroke-width="6" paint-order="stroke">SAVIOUR 1 · JASON</text><g id="chipX" opacity="0"><text x="540" y="324" font-size="90" fill="#fff" stroke="#000" stroke-width="10" paint-order="stroke" letter-spacing="8">LOST</text></g></g>')
    a('<g id="hdr" opacity="0" font-family="Anton" text-anchor="middle" data-px="540" data-py="220"><rect x="60" y="96" width="960" height="250" rx="22" fill="#000" opacity=".55"/>'
      '<text x="540" y="200" font-size="104" fill="#fff" stroke="#000" stroke-width="14" paint-order="stroke" letter-spacing="3">EL SILBÓN</text>'
      '<text x="540" y="318" font-size="104" fill="#ff2a2a" stroke="#000" stroke-width="14" paint-order="stroke" letter-spacing="3">VS 9 SAVIOURS</text></g>')
    a('<g id="endq" opacity="0" font-family="Anton" text-anchor="middle"><rect x="40" y="100" width="1000" height="250" rx="22" fill="#000" opacity=".6"/><text x="540" y="210" font-size="96" fill="#fff" stroke="#000" stroke-width="12" paint-order="stroke">WHO FACES</text>'
      '<text x="540" y="320" font-size="96" fill="#ff2a2a" stroke="#000" stroke-width="12" paint-order="stroke">EL SILBÓN NEXT?</text></g>')
    a('<g id="cap" data-px="540" data-py="1400"></g>')
    svg = f'<svg id="S" xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>{DEFS}</defs>' + ''.join(d.O) + '</svg>'
    caps = json.load(open('caps.json'))
    W = '/home/user/Videos/work'
    fs = open(f'{W}/fullnight/fsched.js').read(); fs = fs[:fs.index('function scheduleSound')]
    js = 'window.CAPS=' + json.dumps(caps) + ';\n' + open('ep.js').read() + '\n' + open(f'{W}/months/sound.js').read() + '\n' + fs + '\n' + open('sched.js').read()
    open('ep.html', 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8"></head><body style="margin:0;background:#000">' + svg + '<script>' + js + '</script></body></html>')
    print('page', len(svg) // 1000, 'KB')

if __name__ == '__main__':
    if 'port' in sys.argv: portraits(); print('portraits html'); sys.exit()
    if 'bg2' in sys.argv:
        for n, fn in (('bg_drain', bgs.bg_drain), ('bg_barn', bgs.bg_barn), ('bg_porch', bgs.bg_porch)):
            d = Doc(sum(map(ord, n))); fn(d); save_svg(d, n)
        print('new layers html written'); sys.exit()
    if 'bg' in sys.argv:
        for n, fn in (('bg_plains', bg_plains), ('fg_grass', fg_grass), ('fog', fog), ('grade', grade_layer)):
            d = Doc(sum(map(ord, n))); fn(d); save_svg(d, n)
        print('layers html written'); sys.exit()
    build_page()
