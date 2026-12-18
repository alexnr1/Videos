# "YOU": our recurring kid for every story (front-facing, big expressive face).
# Mustard hoodie with a moon patch, blue plaid pyjama bottoms, odd socks, messy dark hair.
# Local coords: hip at (0,0), feet at y=+230, head centre (0,-310). Nested limbs:
#   KD_armL > KD_foreL (elbow), KD_legL > KD_shinL (knee). Face parts: KD_pup (look), KD_lids (blink),
#   KD_bL / KD_bR (brows), mouths KD_mN / KD_mO / KD_mF / KD_mS / KD_mH / KD_mW, KD_sweat, KD_tear, KD_blush.
import math
from lib import f, blade, poly

OL = '#05040a'
SKIN, SKIN_D = '#f2c9a0', '#c8946c'
DEFS = '''
<linearGradient id="kdHood" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f2c048"/><stop offset=".55" stop-color="#c8901c"/><stop offset="1" stop-color="#6a4410"/></linearGradient>
<linearGradient id="kdHoodD" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c8901c"/><stop offset="1" stop-color="#4a2e08"/></linearGradient>
<radialGradient id="kdSkin" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="#ffe0c0"/><stop offset=".6" stop-color="#f2c9a0"/><stop offset="1" stop-color="#b87e58"/></radialGradient>
<linearGradient id="kdHair" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5a3a26"/><stop offset=".6" stop-color="#2e1c12"/><stop offset="1" stop-color="#120a06"/></linearGradient>
<pattern id="kdPlaid" width="44" height="44" patternUnits="userSpaceOnUse"><rect width="44" height="44" fill="#2c4a86"/><rect x="0" y="16" width="44" height="12" fill="#1c3266"/><rect x="16" y="0" width="12" height="44" fill="#1c3266"/><rect x="0" y="20" width="44" height="3" fill="#9ab4e8" opacity=".55"/><rect x="20" y="0" width="3" height="44" fill="#9ab4e8" opacity=".55"/></pattern>
'''

def _G(a, P, name, px, py): a(f'<g id="{P}_{name}" data-px="{f(px)}" data-py="{f(py)}">')

def _leg(a, P, side, hx):
    n = 'L' if side < 0 else 'R'
    _G(a, P, 'leg' + n, hx, -6)
    kx, ky = hx + side * 4, 112
    a(f'<path d="{blade([(hx, -14), (kx, ky)], [62, 52])}" fill="url(#kdPlaid)" stroke="{OL}" stroke-width="5"/>')
    _G(a, P, 'shin' + n, kx, ky)
    fx, fy = hx + side * 8, 214
    a(f'<path d="{blade([(kx, ky - 8), (fx, fy - 20)], [52, 44])}" fill="url(#kdPlaid)" stroke="{OL}" stroke-width="5"/>')
    sock = '#e8e4f0' if side < 0 else '#e86a5a'   # odd socks
    a(f'<path d="M{f(fx - 22)},{f(fy - 30)} L{f(fx + 22)},{f(fy - 30)} L{f(fx + 26)},{f(fy + 6)} C{f(fx + 26)},{f(fy + 20)} {f(fx + side * 40 - 30)},{f(fy + 22)} {f(fx + side * 44 - 4)},{f(fy + 16)} L{f(fx - 24)},{f(fy + 8)} Z" fill="{sock}" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M{f(fx - 22)},{f(fy - 18)} L{f(fx + 23)},{f(fy - 18)}" stroke="#2c4a86" stroke-width="5" opacity=".7"/>')
    a('</g></g>')

def _arm(a, P, side, sx, sy):
    n = 'L' if side < 0 else 'R'
    _G(a, P, 'arm' + n, sx, sy)
    ex, ey = sx + side * 14, sy + 92
    a(f'<path d="{blade([(sx, sy), (ex, ey)], [50, 46])}" fill="url(#kdHood)" stroke="{OL}" stroke-width="5"/>')
    _G(a, P, 'fore' + n, ex, ey)
    hx, hy = ex + side * 4, ey + 86
    a(f'<path d="{blade([(ex, ey - 6), (hx, hy)], [46, 48])}" fill="url(#kdHood)" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M{f(hx - 25)},{f(hy - 10)} L{f(hx + 25)},{f(hy - 10)} L{f(hx + 23)},{f(hy + 6)} L{f(hx - 23)},{f(hy + 6)} Z" fill="#a8740e" stroke="{OL}" stroke-width="4"/>')   # cuff
    a(f'<circle cx="{f(hx)}" cy="{f(hy + 24)}" r="22" fill="url(#kdSkin)" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M{f(hx - side * 16)},{f(hy + 14)} q{f(-side * 14)},4 {f(-side * 12)},18" stroke="{OL}" stroke-width="4" fill="none"/>')   # thumb
    a('</g></g>')

def face_parts(a, P):
    # eyes
    for ex in (-40, 40):
        a(f'<ellipse cx="{ex}" cy="-300" rx="27" ry="34" fill="#fff" stroke="{OL}" stroke-width="5"/>')
    a(f'<g id="{P}_pup" data-px="0" data-py="-300">')
    for ex in (-40, 40):
        a(f'<g id="{P}_pupS{0 if ex < 0 else 1}" data-px="{ex + 4}" data-py="-296"><circle cx="{ex + 4}" cy="-296" r="16" fill="#3a2414"/><circle cx="{ex + 4}" cy="-296" r="9" fill="#05030a"/>'
          f'<circle cx="{ex + 10}" cy="-303" r="5.5" fill="#fff"/><circle cx="{ex}" cy="-289" r="2.5" fill="#fff" opacity=".8"/></g>')
    a('</g>')
    # eyelids: skin panels clipped to each eye; KD_lidL / KD_lidR scale down from the top (KD_lids toggles them)
    a(f'<g id="{P}_lids" opacity="0">')
    for n, ex in (('L', -40), ('R', 40)):
        a(f'<clipPath id="{P}clip{n}"><ellipse cx="{ex}" cy="-300" rx="27" ry="34"/></clipPath>')
        a(f'<g clip-path="url(#{P}clip{n})"><g id="{P}_lid{n}" data-px="{ex}" data-py="-336"><rect x="{ex - 32}" y="-336" width="64" height="72" fill="#f2c9a0"/>'
          f'<path d="M{ex - 30},-266 Q{ex},-258 {ex + 30},-266" stroke="{OL}" stroke-width="6" fill="none"/></g></g>')
        a(f'<ellipse cx="{ex}" cy="-300" rx="27" ry="34" fill="none" stroke="{OL}" stroke-width="5"/>')
    a('</g>')
    # brows (pivot at their centres: rotate for worried / angry)
    a(f'<g id="{P}_bL" data-px="-40" data-py="-352"><path d="M-62,-350 Q-40,-364 -18,-354" stroke="#2a1a10" stroke-width="10" stroke-linecap="round" fill="none"/></g>')
    a(f'<g id="{P}_bR" data-px="40" data-py="-352"><path d="M18,-354 Q40,-364 62,-350" stroke="#2a1a10" stroke-width="10" stroke-linecap="round" fill="none"/></g>')
    # nose, freckles, blush
    a(f'<path d="M-4,-276 Q-12,-258 2,-256" stroke="{SKIN_D}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    for (x, y) in [(-74, -266), (-64, -258), (-80, -254), (64, -258), (74, -266), (80, -254)]:
        a(f'<circle cx="{x}" cy="{y}" r="3" fill="#b0704a" opacity=".8"/>')
    a(f'<g id="{P}_blush" opacity=".35"><ellipse cx="-72" cy="-252" rx="18" ry="9" fill="#e86a6a"/><ellipse cx="72" cy="-252" rx="18" ry="9" fill="#e86a6a"/></g>')
    # mouths (one shown at a time)
    M = {
        'mN': '<path d="M-16,-232 Q0,-222 16,-232" stroke="#4a1a14" stroke-width="6" fill="none" stroke-linecap="round"/>',
        'mO': f'<ellipse cx="0" cy="-226" rx="14" ry="19" fill="#4a1012" stroke="{OL}" stroke-width="5"/><ellipse cx="0" cy="-216" rx="8" ry="5" fill="#d0606a"/>',
        'mF': '<path d="M-20,-222 Q0,-238 20,-222" stroke="#4a1a14" stroke-width="6" fill="none" stroke-linecap="round"/>',
        'mS': f'<path d="M-26,-228 Q0,-252 26,-228 Q32,-196 0,-180 Q-32,-196 -26,-228 Z" fill="#4a1012" stroke="{OL}" stroke-width="5"/><path d="M-20,-232 Q0,-247 20,-232 L18,-226 Q0,-238 -18,-226 Z" fill="#fff"/><ellipse cx="0" cy="-192" rx="12" ry="7" fill="#d0606a"/>',
        'mH': f'<path d="M-30,-240 Q0,-238 30,-240 Q24,-206 0,-204 Q-24,-206 -30,-240 Z" fill="#4a1012" stroke="{OL}" stroke-width="5"/><path d="M-26,-238 Q0,-236 26,-238 L24,-230 Q0,-228 -24,-230 Z" fill="#fff"/>',
        'mW': f'<path d="M-24,-228 q6,-8 12,0 q6,8 12,0 q6,-8 12,0 q6,8 12,0" stroke="#4a1a14" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',   # wobbly
    }
    for k, v in M.items(): a(f'<g id="{P}_{k}" opacity="{1 if k == "mN" else 0}">{v}</g>')
    a(f'<g id="{P}_sweat" opacity="0"><path d="M100,-372 C112,-350 116,-336 104,-330 C92,-334 94,-350 100,-372 Z" fill="#bfe4ff" stroke="{OL}" stroke-width="4"/></g>')
    a(f'<g id="{P}_tear" opacity="0"><path d="M-52,-266 C-44,-250 -44,-238 -54,-236 C-64,-238 -62,-250 -52,-266 Z" fill="#bfe4ff" stroke="{OL}" stroke-width="3"/></g>')

def kid(d, x, y, s, P='KD', rim='rimCoolR', flip=False):
    a = d.a; sx = -s if flip else s
    a(f'<g id="{P}" transform="translate({f(x)},{f(y)}) scale({f(sx)},{f(s)})"><g id="{P}_body" data-px="0" data-py="0"><g filter="url(#{rim})">')
    a('<ellipse cx="0" cy="236" rx="110" ry="16" fill="#000" opacity=".35"/>')
    _leg(a, P, -1, -30); _leg(a, P, 1, 30)
    _arm(a, P, 1, 74, -160)
    # hoodie body
    a(f'<path d="{poly([(-80, -178), (80, -178), (96, -40), (92, 20), (-92, 20), (-96, -40)])}" fill="url(#kdHood)" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M-92,4 L92,4 L92,20 L-92,20 Z" fill="#a8740e" stroke="{OL}" stroke-width="4"/>')   # waistband
    a(f'<path d="M-50,-70 L50,-70 L62,-6 L-62,-6 Z" fill="url(#kdHoodD)" stroke="{OL}" stroke-width="4"/>')   # pocket
    a(f'<path d="M-40,-150 C-48,-112 -36,-108 -40,-80 M40,-150 C48,-112 36,-108 40,-80" stroke="#f4ead0" stroke-width="6" fill="none" stroke-linecap="round"/>')   # drawstrings
    a('<path d="M30,-130 a20,20 0 1 0 22,26 a15,15 0 1 1 -22,-26 Z" fill="#f4ead0" stroke="#05040a" stroke-width="3"/>')   # moon patch
    a(f'<path d="M-60,-150 L-70,-40 M60,-150 L70,-40" stroke="#000" stroke-width="5" opacity=".25"/>')
    # hood bunched round the neck
    a(f'<path d="M-90,-176 C-80,-214 80,-214 90,-176 C60,-158 -60,-158 -90,-176 Z" fill="url(#kdHoodD)" stroke="{OL}" stroke-width="5"/>')
    # head
    _G(a, P, 'head', 0, -196)
    a(f'<circle cx="-118" cy="-296" r="22" fill="url(#kdSkin)" stroke="{OL}" stroke-width="5"/><circle cx="118" cy="-296" r="22" fill="url(#kdSkin)" stroke="{OL}" stroke-width="5"/>')
    a(f'<circle cx="0" cy="-310" r="120" fill="url(#kdSkin)" stroke="{OL}" stroke-width="6"/>')
    # messy hair cap + tufts + cowlick
    a(f'<path d="M-122,-318 C-136,-420 -40,-452 10,-440 C80,-440 140,-400 122,-312 C110,-350 92,-360 70,-366 C64,-344 44,-344 30,-370 C10,-350 -20,-348 -30,-372 C-50,-350 -80,-350 -92,-364 C-104,-350 -112,-340 -122,-318 Z" fill="url(#kdHair)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    a('<path d="M-6,-440 C-20,-480 10,-494 24,-474 C10,-480 2,-466 6,-440 Z" fill="#2e1c12" stroke="#05040a" stroke-width="5"/>')
    a('<path d="M-60,-420 C-30,-436 10,-436 40,-424" stroke="#7a5236" stroke-width="5" fill="none" opacity=".6"/>')
    face_parts(a, P)
    a('</g>')
    _arm(a, P, -1, -74, -160)
    a('</g></g></g>')
