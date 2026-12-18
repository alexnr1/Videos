# CAST for "El Silbón vs 9 Saviours" (Midnight Breach). House style = Jack: angular blades, near-black outlines,
# moonlit rim light, desaturated colours. Every figure is a rig: <g id="{P}_{part}" data-px data-py> per part.
# Local coordinates: origin at the hip, feet at y=+400, shoulders about y=-360, head centre about y=-470.
# Figures face LEFT (toes point to -x). Draw at (x, y) = hip position, scale s.
import math
from lib import f, blade, poly

OL = '#040406'
DEFS = '''
<linearGradient id="pcMask" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4efe2"/><stop offset=".6" stop-color="#c9c2b0"/><stop offset="1" stop-color="#6a6558"/></linearGradient>
<linearGradient id="pcStraw" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c49a58"/><stop offset=".5" stop-color="#7a5a2c"/><stop offset="1" stop-color="#2a1c0c"/></linearGradient>
<linearGradient id="pcRag" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a3a2c"/><stop offset=".55" stop-color="#2a2018"/><stop offset="1" stop-color="#0c0906"/></linearGradient>
<linearGradient id="pcSack" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9a8660"/><stop offset=".5" stop-color="#5a4a30"/><stop offset="1" stop-color="#1a140a"/></linearGradient>
<linearGradient id="pcBlack" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a2c34"/><stop offset=".5" stop-color="#101116"/><stop offset="1" stop-color="#030304"/></linearGradient>
<linearGradient id="pcOlive" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4c5438"/><stop offset=".55" stop-color="#2a3020"/><stop offset="1" stop-color="#0e100a"/></linearGradient>
<linearGradient id="pcNavy" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a4460"/><stop offset=".55" stop-color="#1a2034"/><stop offset="1" stop-color="#080a12"/></linearGradient>
<linearGradient id="pcBrown" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6a4a30"/><stop offset=".55" stop-color="#3a2818"/><stop offset="1" stop-color="#120c06"/></linearGradient>
<linearGradient id="pcSilver" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d8d8dc"/><stop offset=".5" stop-color="#8a8a94"/><stop offset="1" stop-color="#2a2a32"/></linearGradient>
<linearGradient id="pcDenim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5a7aa8"/><stop offset=".55" stop-color="#2c4068"/><stop offset="1" stop-color="#0c1424"/></linearGradient>
<linearGradient id="pcLeather" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d8bc94"/><stop offset=".55" stop-color="#9a7a54"/><stop offset="1" stop-color="#3a2a18"/></linearGradient>
<linearGradient id="pcShirt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d0ccbc"/><stop offset=".55" stop-color="#8a8676"/><stop offset="1" stop-color="#2e2c26"/></linearGradient>
<linearGradient id="pcBurn" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c07058"/><stop offset=".55" stop-color="#7a3a2a"/><stop offset="1" stop-color="#2a100a"/></linearGradient>
<linearGradient id="pcFur" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b08050"/><stop offset=".55" stop-color="#6a4626"/><stop offset="1" stop-color="#1e1208"/></linearGradient>
<linearGradient id="pcSteelB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e4e8ee"/><stop offset=".5" stop-color="#8a92a0"/><stop offset="1" stop-color="#3a404a"/></linearGradient>
<radialGradient id="pcEye" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fffbe0"/><stop offset=".3" stop-color="#ffd84a"/><stop offset="1" stop-color="#ffb000" stop-opacity="0"/></radialGradient>
<radialGradient id="pcScreen" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#d8f0ff" stop-opacity=".9"/><stop offset=".4" stop-color="#6ab8ff" stop-opacity=".35"/><stop offset="1" stop-color="#2a6aff" stop-opacity="0"/></radialGradient>
<pattern id="pcStripes" width="80" height="56" patternUnits="userSpaceOnUse"><rect width="80" height="56" fill="#7a1a18"/><rect y="28" width="80" height="28" fill="#1c3a22"/><rect width="80" height="5" fill="#000" opacity=".25"/></pattern>
<pattern id="pcStripes2" width="80" height="48" patternUnits="userSpaceOnUse"><rect width="80" height="48" fill="#b82a2a"/><rect y="12" width="80" height="12" fill="#e8e0d0"/><rect y="24" width="80" height="12" fill="#2a58b0"/><rect y="36" width="80" height="12" fill="#e8e0d0"/></pattern>
'''

def _G(a, P, name, px, py): a(f'<g id="{P}_{name}" data-px="{f(px)}" data-py="{f(py)}">')

def leg(a, P, name, hx, col, boot='#0c0b0a', w=(64, 54, 44), knee=(-6, 210), foot=(-4, 392), shin=None):
    _G(a, P, name, hx, 0)
    k = (hx + knee[0], knee[1]); ft = (hx + foot[0], foot[1])
    a(f'<path d="{blade([(hx, -10), k, ft], list(w))}" fill="{col}" stroke="{OL}" stroke-width="5" stroke-linejoin="miter"/>')
    if shin: a(f'<path d="{blade([k, ft], [w[1] + 2, w[2] + 4])}" fill="{shin}" stroke="{OL}" stroke-width="4"/>')
    fx, fy = ft
    a(f'<path d="{poly([(fx + 26, fy - 22), (fx - 24, fy - 26), (fx - 70, fy - 4), (fx - 74, fy + 12), (fx + 30, fy + 12)])}" fill="{boot}" stroke="{OL}" stroke-width="5"/>')
    a('</g>')

def arm(a, P, name, sx, sy, col, hand='url(#hand)', w=(56, 46, 38), el=(-10, 170), hd=(-14, 318), prop=None, cuff=None):
    _G(a, P, name, sx, sy)
    e = (sx + el[0], sy + el[1]); h = (sx + hd[0], sy + hd[1])
    a(f'<path d="{blade([(sx, sy), e, h], list(w))}" fill="{col}" stroke="{OL}" stroke-width="5" stroke-linejoin="miter"/>')
    if cuff: a(f'<path d="{blade([(h[0] - (h[0] - e[0]) * 0.12, h[1] - (h[1] - e[1]) * 0.12), h], [w[2] + 8, w[2] + 8])}" fill="{cuff}" stroke="{OL}" stroke-width="4"/>')
    if prop: prop(a, h[0], h[1] + 26)
    if hand:
        hx, hy = h
        a(f'<path d="{poly([(hx - 22, hy - 4), (hx + 22, hy - 4), (hx + 26, hy + 34), (hx + 6, hy + 58), (hx - 20, hy + 52), (hx - 28, hy + 22)])}" fill="{hand}" stroke="{OL}" stroke-width="4"/>')
        for k in range(3): a(f'<path d="M{f(hx - 14 + k * 12)},{f(hy + 30)} l{-2 + k},{18}" stroke="#1a1410" stroke-width="2.5" opacity=".6"/>')
    a('</g>')

def torso(a, pts, col, sw=5):
    a(f'<path d="{poly(pts)}" fill="{col}" stroke="{OL}" stroke-width="{sw}" stroke-linejoin="miter"/>')

def folds(a, lines, col='#000', o=.45, w=5):
    for (x0, y0, x1, y1) in lines: a(f'<path d="M{x0},{y0} L{x1},{y1}" stroke="{col}" stroke-width="{w}" opacity="{o}"/>')

def begin(a, P, x, y, s, rim, flip=False):
    sx = -s if flip else s
    a(f'<g id="{P}" transform="translate({f(x)},{f(y)}) scale({f(sx)},{f(s)})"><g id="{P}_body" data-px="0" data-py="0"><g filter="url(#{rim})">')

def end(a): a('</g></g></g>')

# ---------------------------------------------------------------- props
def machete(a, x, y):
    a(f'<g transform="translate({f(x)},{f(y)}) rotate(-8)"><path d="M-10,-6 L10,-6 L10,52 L-10,52 Z" fill="#2a1a10" stroke="{OL}" stroke-width="4"/>'
      f'<path d="M-14,50 L16,50 L22,300 C10,330 -16,334 -22,300 Z" fill="url(#pcSteelB)" stroke="{OL}" stroke-width="4"/><path d="M8,60 L14,296" stroke="#fff" stroke-width="3" opacity=".6"/></g>')

def knife(a, x, y):
    a(f'<g transform="translate({f(x)},{f(y)}) rotate(4)"><rect x="-9" y="-10" width="18" height="56" rx="4" fill="#1a1410" stroke="{OL}" stroke-width="4"/>'
      f'<path d="M-12,44 L12,44 L4,190 L-12,150 Z" fill="url(#pcSteelB)" stroke="{OL}" stroke-width="4"/></g>')

def phone(a, x, y, P=None):
    a(f'<g transform="translate({f(x)},{f(y)}) rotate(-12)">')
    if P: a(f'<circle id="{P}_screen" cx="0" cy="20" r="120" fill="url(#pcScreen)" opacity=".8"/>')
    a(f'<rect x="-22" y="-20" width="44" height="84" rx="8" fill="#0c0c10" stroke="{OL}" stroke-width="4"/><rect x="-16" y="-12" width="32" height="62" rx="3" fill="#9ad4ff"/></g>')

def claws(a, x, y):
    a(f'<g transform="translate({f(x)},{f(y)})">')
    for k in range(4):
        a(f'<path d="M{-18 + k * 12},10 L{-30 + k * 16},{150 - abs(k - 1.5) * 14} L{-22 + k * 14},{146 - abs(k - 1.5) * 14} Z" fill="url(#pcSteelB)" stroke="{OL}" stroke-width="3"/>')
    a('</g>')

def chainsaw(a, x, y, P=None):
    a(f'<g transform="translate({f(x)},{f(y)}) rotate(-78)">')
    a(f'<path d="{poly([(-70, -46), (60, -54), (74, 40), (-64, 46)])}" fill="#8a2a18" stroke="{OL}" stroke-width="5"/><path d="M-60,-30 L50,-36" stroke="#d05a30" stroke-width="6" opacity=".7"/>')
    a(f'<path d="M-40,-46 C-40,-110 40,-110 40,-50" stroke="{OL}" stroke-width="16" fill="none"/><path d="M-40,-46 C-40,-110 40,-110 40,-50" stroke="#3a3a40" stroke-width="8" fill="none"/>')
    if P: a(f'<g id="{P}_chain" data-px="70" data-py="0">')
    a(f'<path d="M70,-30 L360,-22 C384,-20 384,22 360,24 L70,30 Z" fill="url(#pcSteelB)" stroke="{OL}" stroke-width="5"/>')
    for k in range(13): a(f'<path d="M{86 + k * 22},-28 l10,-12 l8,12 M{86 + k * 22},28 l10,12 l8,-12" stroke="{OL}" stroke-width="3" fill="#6a6e78"/>')
    if P: a('</g>')
    a('</g>')

def balloon(a, x, y, P):
    _G(a, P, 'balloon', x, y)
    a(f'<path d="M{f(x)},{f(y)} C{f(x - 40)},{f(y - 160)} {f(x + 40)},{f(y - 260)} {f(x - 10)},{f(y - 420)}" stroke="#d8d8d8" stroke-width="3" fill="none"/>')
    a(f'<g id="{P}_bal"><ellipse cx="{f(x - 10)}" cy="{f(y - 520)}" rx="84" ry="100" fill="#c8101a" stroke="{OL}" stroke-width="5"/><ellipse cx="{f(x - 38)}" cy="{f(y - 562)}" rx="20" ry="32" fill="#ff8a8a" opacity=".75"/>'
      f'<path d="M{f(x - 22)},{f(y - 420)} L{f(x + 2)},{f(y - 420)} L{f(x - 10)},{f(y - 438)} Z" fill="#8a0a10" stroke="{OL}" stroke-width="3"/></g>')
    a('</g>')

# ---------------------------------------------------------------- heads (centre ~ (0,-470))
def hockey_mask(a, cx=0, cy=-470, s=1.0, rot=0):
    a(f'<g transform="translate({f(cx)},{f(cy)}) rotate({rot}) scale({s})">')
    a(f'<path d="M-66,-60 C-70,-110 70,-110 66,-60 L60,40 C50,96 -50,96 -60,40 Z" fill="url(#pcMask)" stroke="{OL}" stroke-width="5"/>')
    for ex in (-30, 30): a(f'<path d="M{ex - 20},-24 L{ex + 18},-26 L{ex + 14},2 L{ex - 18},0 Z" fill="#050505"/>')
    for (hx, hy) in [(-40, 34), (-24, 46), (-8, 54), (8, 54), (24, 46), (40, 34), (-14, 20), (14, 20), (0, 70), (-48, 10), (48, 10), (0, -50), (-20, -64), (20, -64)]:
        a(f'<circle cx="{hx}" cy="{hy}" r="5" fill="#141210"/>')
    for (px, py, d) in [(-22, -84, 1), (22, -84, -1)]:
        a(f'<path d="M{px},{py} l{12 * d},18 l{-24 * d},0 Z" fill="#b01818" stroke="#3a0606" stroke-width="2"/>')
    a(f'<path d="M-52,-40 l10,16 l-20,0 Z M52,-40 l-10,16 l20,0 Z" fill="#b01818"/>')
    a('<path d="M-56,-70 C-30,-96 30,-96 56,-70" stroke="#fff" stroke-width="4" fill="none" opacity=".7"/>')
    a('</g>')

def myers_mask(a, cx=0, cy=-470, s=1.0, rot=0):
    a(f'<g transform="translate({f(cx)},{f(cy)}) rotate({rot}) scale({s})">')
    a(f'<path d="M-62,-40 C-66,-112 64,-112 62,-40 L58,40 C52,92 -52,92 -58,40 Z" fill="url(#pcMask)" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M-70,-60 C-80,-130 60,-150 76,-70 C60,-96 40,-84 30,-104 C10,-80 -20,-108 -30,-86 C-46,-104 -60,-76 -70,-60 Z" fill="#3a2614" stroke="{OL}" stroke-width="4"/>')
    for ex in (-26, 26): a(f'<ellipse cx="{ex}" cy="-14" rx="16" ry="10" fill="#050505"/>')
    a('<path d="M-6,0 L-10,30 L6,32" stroke="#8a8478" stroke-width="3" fill="none"/><path d="M-22,54 L20,52" stroke="#6a655a" stroke-width="4"/>')
    a('</g>')

def ghost_mask(a, cx=0, cy=-470, s=1.0, rot=0):
    a(f'<g transform="translate({f(cx)},{f(cy)}) rotate({rot}) scale({s})">')
    a(f'<path d="M-90,-30 C-96,-150 0,-190 6,-190 C14,-190 100,-150 92,-30 L70,120 L-70,120 Z" fill="url(#pcBlack)" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M-50,-60 C-56,-130 52,-130 50,-60 L44,40 C40,104 -40,104 -44,40 Z" fill="#ecebe6" stroke="{OL}" stroke-width="5"/>')
    a('<path d="M-38,-58 C-30,-80 -8,-64 -12,-30 C-18,-10 -40,-20 -38,-58 Z M38,-58 C30,-80 8,-64 12,-30 C18,-10 40,-20 38,-58 Z" fill="#050505"/>')
    a('<path d="M-12,18 C-14,40 -10,80 0,86 C10,80 14,40 12,18 C6,8 -6,8 -12,18 Z" fill="#050505"/>')
    a('</g>')

def straw_hat(a, P=None, cx=0, cy=-540, s=1.0, rot=0, wide=1.0):
    if P: _G(a, P, 'hat', cx, cy)
    a(f'<g transform="translate({f(cx)},{f(cy)}) rotate({rot}) scale({s})">')
    a(f'<path d="M{-190 * wide},26 C{-120 * wide},-6 {120 * wide},-8 {200 * wide},20 C{120 * wide},46 {-110 * wide},50 {-190 * wide},26 Z" fill="url(#pcStraw)" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M-74,12 C-80,-60 -40,-92 4,-92 C50,-92 82,-58 76,12 Z" fill="url(#pcStraw)" stroke="{OL}" stroke-width="5"/>')
    a('<path d="M-76,0 C-30,10 30,10 78,0" stroke="#2a1608" stroke-width="12" fill="none"/>')
    for k in range(7): a(f'<path d="M{(-160 + k * 52) * wide},{22 + (k % 2) * 6} l{14 * wide},{-6}" stroke="#2a1a0a" stroke-width="3" opacity=".6"/>')
    a(f'<path d="M{-150 * wide},34 l-18,30 M{120 * wide},34 l10,26" stroke="#5a3e1c" stroke-width="4"/>')
    a('</g>')
    if P: a('</g>')

def fedora(a, P=None, cx=0, cy=-548, s=1.0, rot=0):
    if P: _G(a, P, 'hat', cx, cy)
    a(f'<g transform="translate({f(cx)},{f(cy)}) rotate({rot}) scale({s})">')
    a(f'<path d="M-120,30 C-80,10 80,10 124,26 C80,46 -80,50 -120,30 Z" fill="#4a3220" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M-70,22 L-62,-54 C-30,-70 -8,-50 0,-64 C10,-50 34,-70 64,-54 L72,22 Z" fill="url(#pcBrown)" stroke="{OL}" stroke-width="5"/><path d="M-68,6 L70,6" stroke="#1a0e06" stroke-width="12"/>')
    a('</g>')
    if P: a('</g>')

# ---------------------------------------------------------------- the cast
def silbon(d, x, y, s, P='SB', rim='rimCoolR', flip=False):
    """El Silbón: a gaunt giant of the Llanos, ragged clothes, wide straw hat, sack of bones on his shoulder."""
    a = d.a; begin(a, P, x, y, s, rim, flip)
    leg(a, P, 'legR', 26, '#1a140e', '#0a0806', w=(46, 38, 30), knee=(10, 250), foot=(14, 470))
    arm(a, P, 'armR', 54, -420, 'url(#pcRag)', hand='#8a7a6a', w=(40, 32, 26), el=(14, 230), hd=(6, 450))
    _G(a, P, 'sack', 60, -420)
    a(f'<path d="M50,-450 C150,-500 270,-440 280,-300 C292,-160 170,-110 100,-160 C50,-200 30,-360 50,-450 Z" fill="url(#pcSack)" stroke="{OL}" stroke-width="6"/>')
    a(f'<path d="M60,-450 C90,-480 120,-470 128,-440 C110,-430 80,-430 60,-450 Z" fill="#3a2a16" stroke="{OL}" stroke-width="4"/>')
    a('<path d="M200,-450 l24,-62 l13,5 l-24,62 M160,-470 l-4,-66 l14,-1 l4,66" stroke="#e0d8c0" stroke-width="10" stroke-linecap="round"/>')
    folds(a, [(130, -440, 210, -240), (80, -380, 150, -190), (240, -400, 190, -230)], '#000', .4, 6)
    a('</g>')
    leg(a, P, 'legL', -26, '#241a12', '#0a0806', w=(48, 40, 32), knee=(-16, 250), foot=(-10, 470))
    torso(a, [(-80, -440), (74, -440), (64, -200), (86, 40), (40, 10), (10, 60), (-24, 14), (-60, 62), (-86, 20), (-64, -200)], 'url(#pcRag)')
    folds(a, [(-40, -420, -50, 30), (20, -430, 30, 20), (50, -300, 70, 30), (-70, -300, -76, 10)], '#000', .5, 6)
    a('<path d="M-30,-436 L0,-330 L26,-436" stroke="#5a4a36" stroke-width="5" fill="none"/>')
    _G(a, P, 'head', 0, -450)
    a(f'<path d="M-24,-470 L22,-470 L20,-430 L-22,-430 Z" fill="#6a5a4a" stroke="{OL}" stroke-width="4"/>')
    a(f'<path d="M-50,-560 C-56,-610 50,-610 50,-560 L44,-490 C30,-456 -30,-456 -44,-490 Z" fill="#3a3028" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M-50,-560 C-20,-520 20,-520 50,-560 L50,-600 L-50,-600 Z" fill="#050404" opacity=".85"/>')
    a(f'<g id="{P}_eyes"><circle cx="-20" cy="-548" r="26" fill="url(#pcEye)"/><circle cx="20" cy="-548" r="26" fill="url(#pcEye)"/><circle cx="-20" cy="-548" r="6" fill="#fffbe8"/><circle cx="20" cy="-548" r="6" fill="#fffbe8"/></g>')
    a('<path d="M-22,-490 C-8,-482 8,-482 22,-490" stroke="#120c08" stroke-width="4" fill="none"/>')
    straw_hat(a, P, 0, -590, 1.0, -4, 1.05)
    a('</g>')
    a(f'<path d="M-70,-430 C-10,-470 60,-470 110,-440" stroke="#2a1c0c" stroke-width="12" fill="none"/>')
    arm(a, P, 'armL', -60, -420, 'url(#pcRag)', hand='#8a7a6a', w=(42, 34, 26), el=(-16, 230), hd=(-8, 450))
    end(a)

def jason(d, x, y, s, P='JA', rim='rimCoolR', flip=False):
    a = d.a; begin(a, P, x, y, s, rim, flip)
    leg(a, P, 'legR', 30, '#1c1e16')
    arm(a, P, 'armR', 70, -350, 'url(#pcOlive)', hand='url(#hand)', w=(62, 52, 42), prop=machete)
    leg(a, P, 'legL', -30, '#24261c')
    torso(a, [(-100, -380), (100, -380), (96, -150), (86, 20), (-86, 20), (-96, -150)], 'url(#pcOlive)')
    folds(a, [(-60, -360, -70, 10), (40, -360, 50, 10), (-90, -120, 80, -110)], '#000', .45, 6)
    a('<path d="M-30,-380 L0,-300 L30,-380" stroke="#141810" stroke-width="6" fill="#141810"/>')
    _G(a, P, 'head', 0, -400)
    a(f'<path d="M-74,-470 C-80,-580 80,-580 74,-470 L70,-410 L-70,-410 Z" fill="#1a1c14" stroke="{OL}" stroke-width="5"/>')
    a(f'<g id="{P}_mask">'); hockey_mask(a); a('</g>')
    a('</g>')
    arm(a, P, 'armL', -70, -350, 'url(#pcOlive)', w=(64, 52, 42))
    end(a)

def freddy(d, x, y, s, P='FR', rim='rimCoolR', flip=False):
    a = d.a; begin(a, P, x, y, s, rim, flip)
    leg(a, P, 'legR', 28, '#3a2a1c')
    arm(a, P, 'armR', 66, -350, 'url(#pcStripes)', hand='url(#pcBurn)', prop=claws)
    leg(a, P, 'legL', -28, '#4a3424')
    torso(a, [(-92, -380), (92, -380), (90, -100), (84, 20), (-84, 20), (-90, -100)], 'url(#pcStripes)')
    a('<rect x="-92" y="-380" width="184" height="400" fill="url(#shadow)" opacity=".35"/>')
    folds(a, [(-50, -370, -60, 10), (50, -370, 40, 10)], '#000', .35, 6)
    _G(a, P, 'head', 0, -400)
    a(f'<path d="M-60,-500 C-66,-560 60,-560 60,-500 L54,-440 C40,-400 -40,-400 -54,-440 Z" fill="url(#pcBurn)" stroke="{OL}" stroke-width="5"/>')
    for (x0, y0, x1, y1) in [(-44, -520, -20, -470), (30, -530, 46, -470), (-30, -440, 10, -450), (10, -500, 34, -488)]:
        a(f'<path d="M{x0},{y0} L{x1},{y1}" stroke="#3a1208" stroke-width="5" opacity=".8"/>')
    a(f'<g id="{P}_eyes"><path d="M-36,-492 L-10,-488 L-14,-478 L-34,-480 Z M36,-494 L12,-488 L14,-478 L34,-482 Z" fill="#ffd040"/></g>')
    a('<path d="M-26,-446 C-10,-432 12,-432 28,-450 L22,-440 C8,-430 -10,-432 -22,-438 Z" fill="#1a0806"/><path d="M-20,-444 l40,-4" stroke="#e8d8b0" stroke-width="3" stroke-dasharray="5 4"/>')
    fedora(a, P, 0, -540, 1.0, -6)
    a('</g>')
    arm(a, P, 'armL', -66, -350, 'url(#pcStripes)', hand='url(#pcBurn)')
    end(a)

def myers(d, x, y, s, P='MY', rim='rimCoolR', flip=False):
    a = d.a; begin(a, P, x, y, s, rim, flip)
    leg(a, P, 'legR', 30, '#141a2a')
    arm(a, P, 'armR', 70, -360, 'url(#pcNavy)', prop=knife)
    leg(a, P, 'legL', -30, '#1a2034')
    torso(a, [(-98, -390), (98, -390), (92, -100), (84, 20), (-84, 20), (-92, -100)], 'url(#pcNavy)')
    folds(a, [(-4, -390, -4, 20), (-60, -380, -70, 10), (50, -380, 60, 10), (-90, -200, -20, -190)], '#000', .45, 6)
    a('<rect x="-60" y="-300" width="40" height="36" fill="none" stroke="#000" stroke-width="4" opacity=".5"/>')
    _G(a, P, 'head', 0, -410)
    a(f'<g id="{P}_mask">'); myers_mask(a, 0, -480); a('</g>')
    a('</g>')
    arm(a, P, 'armL', -70, -360, 'url(#pcNavy)')
    end(a)

def ghostface(d, x, y, s, P='GF', rim='rimCoolR', flip=False):
    a = d.a; begin(a, P, x, y, s, rim, flip)
    arm(a, P, 'armR', 74, -350, 'url(#pcBlack)', hand='#0c0c0e', w=(70, 60, 50))
    a(f'<path d="{poly([(-110, -380), (110, -380), (150, 400), (60, 380), (0, 410), (-70, 380), (-150, 400)])}" fill="url(#pcBlack)" stroke="{OL}" stroke-width="5"/>')
    folds(a, [(-60, -360, -110, 390), (0, -360, 0, 400), (60, -360, 110, 390), (-30, -200, -60, 380)], '#3a3c48', .5, 4)
    _G(a, P, 'legL', 0, 0); a('</g>'); _G(a, P, 'legR', 0, 0); a('</g>')
    _G(a, P, 'head', 0, -400); a(f'<g id="{P}_mask">'); ghost_mask(a, 0, -480); a('</g>'); a('</g>')
    arm(a, P, 'armL', -74, -350, 'url(#pcBlack)', hand='#0c0c0e', w=(70, 60, 50), el=(-60, 120), hd=(-60, -20), prop=lambda a, x, y: phone(a, x, y - 50, P))
    end(a)

def pennywise(d, x, y, s, P='PW', rim='rimCoolR', flip=False):
    a = d.a; begin(a, P, x, y, s, rim, flip)
    leg(a, P, 'legR', 30, 'url(#pcSilver)', boot='#8a1a14', w=(80, 66, 50))
    arm(a, P, 'armR', 72, -350, 'url(#pcSilver)', hand='#e8e4dc', w=(70, 58, 44), el=(10, 150), hd=(40, 280))
    leg(a, P, 'legL', -30, 'url(#pcSilver)', boot='#8a1a14', w=(80, 66, 50))
    torso(a, [(-104, -380), (104, -380), (120, -150), (96, 20), (-96, 20), (-120, -150)], 'url(#pcSilver)')
    for (cx, cy) in [(0, -300), (0, -200), (0, -100)]: a(f'<circle cx="{cx}" cy="{cy}" r="20" fill="#d0401a" stroke="{OL}" stroke-width="4"/>')
    folds(a, [(-60, -360, -80, 10), (60, -360, 80, 10)], '#2a2a32', .5, 5)
    for k in range(9):   # ruffle collar
        ang = math.pi * (k / 8); rx, ry = -130 * math.cos(ang), -400 + 40 * math.sin(ang) * 0.4
        a(f'<path d="M{f(rx * 0.7)},{f(ry)} L{f(rx - 30)},{f(ry - 30)} L{f(rx + 30)},{f(ry - 34)} Z" fill="#e8e4dc" stroke="{OL}" stroke-width="3"/>')
    _G(a, P, 'head', 0, -420)
    a(f'<path d="M-90,-520 C-120,-470 -104,-430 -72,-440 Z M90,-520 C120,-470 104,-430 72,-440 Z" fill="#c8401a" stroke="{OL}" stroke-width="4"/>')
    a(f'<path d="M-66,-500 C-74,-640 74,-640 66,-500 L56,-450 C40,-410 -40,-410 -56,-450 Z" fill="#ece8e0" stroke="{OL}" stroke-width="5"/>')
    a('<path d="M-30,-506 L-36,-570 M30,-506 L36,-570" stroke="#c0101a" stroke-width="6"/>')
    a(f'<g id="{P}_eyes"><circle cx="-26" cy="-500" r="12" fill="#ffcc30"/><circle cx="26" cy="-500" r="12" fill="#ffcc30"/><circle cx="-24" cy="-500" r="4" fill="#000"/><circle cx="28" cy="-500" r="4" fill="#000"/></g>')
    a(f'<g id="{P}_mouth"><path d="M-36,-452 C-20,-430 20,-430 36,-452 L40,-470 C20,-450 -20,-450 -40,-470 Z" fill="#c0101a" stroke="{OL}" stroke-width="3"/></g>')
    a('<ellipse cx="0" cy="-470" rx="8" ry="6" fill="#c0101a"/>')
    a('</g>')
    arm(a, P, 'armL', -72, -350, 'url(#pcSilver)', hand='#e8e4dc', w=(70, 58, 44), el=(-50, 120), hd=(-70, 0))
    balloon(a, -70 - 14, -350 + 30, P)
    end(a)

def slender(d, x, y, s, P='SL', rim='rimCoolR', flip=False):
    a = d.a; begin(a, P, x, y, s, rim, flip)
    _G(a, P, 'tend', 0, -330)
    for k, (dx, dy) in enumerate([(-260, -200), (-200, -420), (220, -380), (280, -160)]):
        a(f'<path d="M0,-330 C{dx * 0.3},{-330 + dy * 0.2} {dx * 0.7},{-330 + dy * 0.9} {dx},{-330 + dy}" stroke="#050507" stroke-width="{18 - k * 2}" fill="none" stroke-linecap="round"/>')
    a('</g>')
    leg(a, P, 'legR', 24, '#0c0d12', w=(40, 34, 28), knee=(0, 300), foot=(2, 560))
    arm(a, P, 'armR', 56, -420, 'url(#pcBlack)', hand='#e8e6e0', w=(38, 32, 26), el=(4, 270), hd=(0, 520))
    leg(a, P, 'legL', -24, '#101118', w=(40, 34, 28), knee=(-4, 300), foot=(-2, 560))
    torso(a, [(-70, -440), (70, -440), (62, 20), (-62, 20)], 'url(#pcBlack)')
    a(f'<path d="M-30,-440 L0,-300 L30,-440 Z" fill="#e8e6e0" stroke="{OL}" stroke-width="3"/><path d="M-8,-420 L8,-420 L12,-300 L0,-270 L-12,-300 Z" fill="#b01818" stroke="{OL}" stroke-width="3"/>')
    folds(a, [(-40, -440, -30, 20), (40, -440, 30, 20)], '#2a2c34', .6, 4)
    _G(a, P, 'head', 0, -450)
    a(f'<path d="M-50,-540 C-56,-640 56,-640 50,-540 L44,-490 C30,-456 -30,-456 -44,-490 Z" fill="#ecebe8" stroke="{OL}" stroke-width="5"/>')
    a('<path d="M-30,-600 C-10,-614 10,-614 30,-600" stroke="#fff" stroke-width="4" fill="none" opacity=".8"/><ellipse cx="0" cy="-540" rx="34" ry="44" fill="#000" opacity=".06"/>')
    a('</g>')
    arm(a, P, 'armL', -56, -420, 'url(#pcBlack)', hand='#e8e6e0', w=(38, 32, 26), el=(-6, 270), hd=(-4, 520))
    end(a)

def chucky(d, x, y, s, P='CH', rim='rimCoolR', flip=False):
    """A killer doll: drawn at full size with a big head; place him with a small scale."""
    a = d.a; begin(a, P, x, y, s, rim, flip)
    leg(a, P, 'legR', 30, 'url(#pcDenim)', boot='#e8e0d0', w=(78, 70, 62), knee=(0, 200), foot=(0, 380))
    arm(a, P, 'armR', 80, -330, 'url(#pcStripes2)', hand='#f0c8a0', w=(66, 58, 50), el=(10, 130), hd=(10, 250))
    leg(a, P, 'legL', -30, 'url(#pcDenim)', boot='#e8e0d0', w=(78, 70, 62), knee=(0, 200), foot=(0, 380))
    torso(a, [(-110, -360), (110, -360), (112, 30), (-112, 30)], 'url(#pcStripes2)')
    torso(a, [(-100, -240), (100, -240), (110, 30), (-110, 30)], 'url(#pcDenim)')
    a(f'<path d="M-70,-240 L-60,-370 M70,-240 L60,-370" stroke="#2c4068" stroke-width="26"/><circle cx="-62" cy="-250" r="9" fill="#e0c060"/><circle cx="62" cy="-250" r="9" fill="#e0c060"/>')
    _G(a, P, 'head', 0, -380)
    a(f'<path d="M-130,-560 L-150,-600 L-100,-610 L-110,-660 L-50,-640 L-40,-700 L10,-650 L40,-700 L60,-640 L120,-660 L110,-600 L150,-590 L120,-540 Z" fill="#c8401a" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M-110,-520 C-120,-650 120,-650 110,-520 L100,-440 C80,-380 -80,-380 -100,-440 Z" fill="#f0c8a0" stroke="{OL}" stroke-width="5"/>')
    a(f'<g id="{P}_eyes"><ellipse cx="-44" cy="-500" rx="22" ry="18" fill="#fff"/><ellipse cx="44" cy="-500" rx="22" ry="18" fill="#fff"/><circle cx="-40" cy="-500" r="11" fill="#2a6ad0"/><circle cx="48" cy="-500" r="11" fill="#2a6ad0"/><circle cx="-40" cy="-500" r="5" fill="#000"/><circle cx="48" cy="-500" r="5" fill="#000"/></g>')
    a('<path d="M-70,-530 L-20,-516 M70,-530 L20,-516" stroke="#5a2a10" stroke-width="7"/>')
    for (sx, sy) in [(-70, -470), (-60, -460), (-76, -456), (64, -464), (74, -456)]: a(f'<circle cx="{sx}" cy="{sy}" r="3.5" fill="#b06a40"/>')
    a('<path d="M60,-560 L90,-470 M66,-540 l14,-4 M72,-516 l14,-4 M78,-494 l14,-4" stroke="#6a2a1a" stroke-width="4"/>')
    a('<path d="M-36,-436 C-14,-420 14,-420 40,-440 L36,-430 C10,-412 -16,-414 -32,-428 Z" fill="#5a0a0a"/>')
    a('</g>')
    arm(a, P, 'armL', -80, -330, 'url(#pcStripes2)', hand='#f0c8a0', w=(66, 58, 50), el=(-20, 130), hd=(-30, 250), prop=knife)
    end(a)

def leatherface(d, x, y, s, P='LF', rim='rimCoolR', flip=False):
    a = d.a; begin(a, P, x, y, s, rim, flip)
    leg(a, P, 'legR', 40, '#2a2620', w=(84, 72, 60))
    arm(a, P, 'armR', 110, -360, 'url(#pcShirt)', w=(80, 68, 56), el=(-40, 150), hd=(-120, 230))
    leg(a, P, 'legL', -40, '#322c24', w=(84, 72, 60))
    torso(a, [(-140, -390), (140, -390), (150, -160), (128, 30), (-128, 30), (-150, -160)], 'url(#pcShirt)')
    torso(a, [(-110, -300), (110, -300), (124, 60), (-124, 60)], 'url(#pcBrown)')
    a('<path d="M-110,-300 L-60,-390 M110,-300 L60,-390" stroke="#2a1a0c" stroke-width="10"/><path d="M-12,-390 L12,-390 L16,-260 L0,-236 L-16,-260 Z" fill="#3a2a1a" stroke="#000" stroke-width="3"/>')
    for (sx, sy) in [(-60, -180), (40, -120), (-20, -40), (70, -220)]: a(f'<ellipse cx="{sx}" cy="{sy}" rx="18" ry="10" fill="#3a0a06" opacity=".55"/>')
    _G(a, P, 'head', 0, -410)
    a(f'<path d="M-80,-500 C-96,-620 96,-620 80,-500 L74,-430 C56,-390 -56,-390 -74,-430 Z" fill="url(#pcLeather)" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M-86,-520 C-90,-600 -40,-640 0,-630 C40,-640 96,-600 86,-520 C70,-560 40,-570 20,-590 C0,-560 -40,-580 -86,-520 Z" fill="#2a1a10" stroke="{OL}" stroke-width="4"/>')
    a('<path d="M-60,-470 C-30,-480 30,-480 60,-470 M-10,-560 L-14,-420 M40,-540 L54,-440" stroke="#5a3a1c" stroke-width="4" stroke-dasharray="7 5" fill="none"/>')
    for ex in (-30, 30): a(f'<ellipse cx="{ex}" cy="-500" rx="14" ry="10" fill="#050505"/>')
    a('<path d="M-30,-440 C-10,-430 10,-430 30,-440" stroke="#1a0806" stroke-width="6" fill="none"/>')
    a('</g>')
    arm(a, P, 'armL', -110, -360, 'url(#pcShirt)', w=(80, 68, 56), el=(-60, 160), hd=(-170, 220), prop=lambda a, x, y: chainsaw(a, x - 40, y - 20, P))
    end(a)

def farmdog(d, x, y, s, P='DG', rim='rimWarmSoft', flip=False):
    """A scruffy llanero farm dog, side view facing left. Origin = middle of the back, paws at y=+250."""
    a = d.a; sx = -s if flip else s
    a(f'<g id="{P}" transform="translate({f(x)},{f(y)}) scale({f(sx)},{f(s)})"><g id="{P}_body" data-px="0" data-py="0"><g filter="url(#{rim})">')
    _G(a, P, 'tail', 150, -10)
    a(f'<path d="M150,-10 C210,-60 240,-120 220,-170 C250,-120 240,-40 166,20 Z" fill="url(#pcFur)" stroke="{OL}" stroke-width="5"/>'); a('</g>')
    for nm, lx in (('legBF', 110), ('legFF', -90)):
        _G(a, P, nm, lx, 40); a(f'<path d="{blade([(lx, 30), (lx + 6, 150), (lx - 2, 246)], [40, 30, 26])}" fill="#4a3018" stroke="{OL}" stroke-width="5"/><path d="M{lx - 26},240 L{lx + 18},240 L{lx + 20},256 L{lx - 30},256 Z" fill="#1a1008" stroke="{OL}" stroke-width="4"/>'); a('</g>')
    a(f'<path d="M-140,-40 C-120,-90 120,-100 170,-40 C190,0 170,60 120,70 L-120,70 C-160,50 -170,0 -140,-40 Z" fill="url(#pcFur)" stroke="{OL}" stroke-width="5"/>')
    a('<path d="M-150,-30 C-150,20 -120,62 -80,68 C-110,30 -112,-10 -100,-40 Z" fill="#e8dcc4" opacity=".9"/><path d="M-120,60 C-60,40 40,40 110,66" stroke="#2a1a0a" stroke-width="5" fill="none" opacity=".6"/>')
    for k in range(9): a(f'<path d="M{-120 + k * 30},{-70 + (k % 3) * 6} l10,-16" stroke="#2a1a0a" stroke-width="4" opacity=".5"/>')
    for nm, lx in (('legBN', 130), ('legFN', -110)):
        _G(a, P, nm, lx, 40); a(f'<path d="{blade([(lx, 30), (lx - 4, 150), (lx + 2, 246)], [46, 34, 28])}" fill="url(#pcFur)" stroke="{OL}" stroke-width="5"/><path d="M{lx - 30},240 L{lx + 16},240 L{lx + 18},256 L{lx - 34},256 Z" fill="#2a1a0a" stroke="{OL}" stroke-width="4"/>'); a('</g>')
    _G(a, P, 'head', -140, -40)
    a(f'<path d="M-130,-40 L-150,-110 L-170,-170 L-130,-140 L-110,-110 Z" fill="#3a2410" stroke="{OL}" stroke-width="4"/>')
    a(f'<path d="M-120,-20 C-120,-110 -200,-130 -240,-100 L-310,-80 C-330,-70 -326,-44 -306,-38 L-230,-24 C-200,10 -140,20 -120,-20 Z" fill="url(#pcFur)" stroke="{OL}" stroke-width="5"/>')
    a('<path d="M-306,-82 C-320,-78 -322,-66 -312,-62 C-300,-64 -298,-78 -306,-82 Z" fill="#050505"/><circle cx="-214" cy="-88" r="9" fill="#ffe8a0"/><circle cx="-216" cy="-88" r="4" fill="#000"/>')
    a(f'<g id="{P}_peye" opacity="0"><circle cx="-214" cy="-88" r="26" fill="url(#pcEye)"/><circle cx="-214" cy="-88" r="9" fill="#ffd030"/><circle cx="-213" cy="-88" r="3.5" fill="#000"/></g>')
    a(f'<path d="M-180,-110 L-170,-180 L-140,-120 Z" fill="#3a2410" stroke="{OL}" stroke-width="4"/>')
    a(f'<path d="M-128,-70 C-140,-30 -146,0 -150,10 L-128,16 C-120,-10 -112,-40 -104,-66 Z" fill="#c81a1a" stroke="{OL}" stroke-width="4"/><circle cx="-140" cy="18" r="9" fill="#e8c040" stroke="{OL}" stroke-width="3"/>')
    _G(a, P, 'jaw', -220, -40)
    a(f'<path d="M-220,-40 L-300,-40 C-310,-30 -300,-16 -290,-16 L-220,-14 Z" fill="#5a3818" stroke="{OL}" stroke-width="4"/><path d="M-292,-40 l6,10 l6,-10 M-270,-40 l6,10 l6,-10" stroke="#fff" stroke-width="3" fill="#fff"/>')
    a('</g></g>')
    a('</g></g></g>')
