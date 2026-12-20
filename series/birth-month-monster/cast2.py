# New monsters (Siren Head, the Slit-Mouthed Woman, Bloody Mary) + 12 month kids built from the "you" kid rig.
# Same conventions as plains_cast: origin at the hip, rig parts <g id="{P}_{part}" data-px data-py>.
import math
from lib import f, blade, poly
import plains_cast as pc
from plains_cast import _G, leg, arm, torso, folds, begin, end, OL
import kid as kidmod

DEFS = '''
<linearGradient id="shSkin" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8a7a66"/><stop offset=".55" stop-color="#4a4034"/><stop offset="1" stop-color="#16120e"/></linearGradient>
<linearGradient id="shSpk" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a3a3e"/><stop offset=".5" stop-color="#9a9aa0"/><stop offset="1" stop-color="#2a2a2e"/></linearGradient>
<linearGradient id="koCoat" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8a2a2a"/><stop offset=".55" stop-color="#4a1418"/><stop offset="1" stop-color="#16060a"/></linearGradient>
<linearGradient id="koSkin" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f0e4dc"/><stop offset="1" stop-color="#a89890"/></linearGradient>
<linearGradient id="bmGown" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d8dcd8"/><stop offset=".6" stop-color="#8a948e"/><stop offset="1" stop-color="#2a302c"/></linearGradient>
<linearGradient id="bmSkin" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c8d4d0"/><stop offset="1" stop-color="#5a6a68"/></linearGradient>
<linearGradient id="hairBlk" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a2a34"/><stop offset="1" stop-color="#050508"/></linearGradient>
'''

# ---------------------------------------------------------------- Siren Head: very tall, thin, two sirens on a pole
def siren_head(d, x, y, s, P='SH', rim='rimCoolR', flip=False):
    """feet at +760, siren heads around -1180. Very tall: place with a small scale."""
    a = d.a; begin(a, P, x, y, s, rim, flip)
    leg(a, P, 'legR', 44, 'url(#shSkin)', boot='#1a140e', w=(74, 58, 46), knee=(14, 380), foot=(4, 750))
    arm(a, P, 'armR', 110, -560, 'url(#shSkin)', hand='url(#shSkin)', w=(60, 48, 38), el=(50, 330), hd=(70, 640))
    leg(a, P, 'legL', -44, 'url(#shSkin)', boot='#1a140e', w=(74, 58, 46), knee=(-18, 380), foot=(-8, 750))
    # rib-cage torso, narrow hips
    torso(a, [(-130, -610), (130, -610), (100, -300), (56, 20), (-56, 20), (-100, -300)], 'url(#shSkin)')
    for k in range(6): a(f'<path d="M{-104 + k * 6},{-540 + k * 44} C-30,{-515 + k * 44} 30,{-515 + k * 44} {104 - k * 6},{-540 + k * 44}" stroke="#1a140e" stroke-width="9" fill="none" opacity=".75"/>')
    a('<path d="M0,-600 L0,10" stroke="#1a140e" stroke-width="6" opacity=".5"/>')
    _G(a, P, 'head', 0, -620)
    a(f'<path d="M-24,-600 L-16,-1040 L16,-1040 L24,-600 Z" fill="#3a342c" stroke="{OL}" stroke-width="5"/>')   # the pole neck
    a(f'<path d="M-90,-1050 L90,-1050 L80,-1070 L-80,-1070 Z" fill="#2a2a2e" stroke="{OL}" stroke-width="5"/>')
    for sd in (-1, 1):   # two sirens, horns pointing out
        cx = sd * 60
        a(f'<path d="M{cx},{-1160} L{cx + sd * 150},{-1230} L{cx + sd * 150},{-1010} L{cx},{-1080} Z" fill="url(#shSpk)" stroke="{OL}" stroke-width="6"/>')
        a(f'<ellipse cx="{cx + sd * 150}" cy="-1120" rx="26" ry="112" fill="#0a0a0c" stroke="{OL}" stroke-width="6"/>')
        a(f'<ellipse cx="{cx + sd * 150}" cy="-1120" rx="12" ry="70" fill="#3a3a40"/>')
        a(f'<rect x="{cx - 30}" y="-1170" width="60" height="100" fill="#4a4a50" stroke="{OL}" stroke-width="5"/>')
    a(f'<g id="{P}_glow" opacity="0"><ellipse cx="-210" cy="-1120" rx="40" ry="120" fill="#ff3a2a" filter="url(#blur8)"/><ellipse cx="210" cy="-1120" rx="40" ry="120" fill="#ff3a2a" filter="url(#blur8)"/></g>')
    a('</g>')
    arm(a, P, 'armL', -110, -560, 'url(#shSkin)', hand='url(#shSkin)', w=(60, 48, 38), el=(-60, 330), hd=(-80, 640))
    end(a)

# ---------------------------------------------------------------- the Slit-Mouthed Woman: long red coat, black hair, white mask
def slit_woman(d, x, y, s, P='KO', rim='rimCoolR', flip=False):
    a = d.a; begin(a, P, x, y, s, rim, flip)
    leg(a, P, 'legR', 24, '#e8dcd0', boot='#1a0a0a', w=(34, 30, 26))
    arm(a, P, 'armR', 64, -350, 'url(#koCoat)', hand='url(#koSkin)', w=(50, 44, 36))
    leg(a, P, 'legL', -24, '#e8dcd0', boot='#1a0a0a', w=(34, 30, 26))
    a(f'<path d="{poly([(-96, -380), (96, -380), (120, 230), (-120, 230)])}" fill="url(#koCoat)" stroke="{OL}" stroke-width="5"/>')
    folds(a, [(-4, -380, -10, 230), (-60, -300, -90, 220), (60, -300, 90, 220)], '#000', .4, 5)
    a(f'<path d="M-96,-380 L-20,-240 L0,-380 Z M96,-380 L20,-240 L0,-380 Z" fill="#6a1a1e" stroke="{OL}" stroke-width="4"/>')   # lapels
    a('<path d="M-100,-120 L100,-120" stroke="#2a0a0c" stroke-width="14"/>')   # belt
    _G(a, P, 'head', 0, -400)
    a(f'<path d="M-80,-560 C-110,-470 -110,-300 -96,-200 L96,-200 C110,-300 110,-470 80,-560 C40,-600 -40,-600 -80,-560 Z" fill="url(#hairBlk)" stroke="{OL}" stroke-width="5"/>')   # hair behind
    a(f'<path d="M-56,-500 C-62,-580 62,-580 56,-500 L50,-430 C38,-396 -38,-396 -50,-430 Z" fill="url(#koSkin)" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M-62,-560 C-40,-600 40,-600 62,-560 L60,-520 C30,-560 -30,-560 -60,-520 Z" fill="url(#hairBlk)"/>')   # bangs
    a(f'<g id="{P}_eyes"><ellipse cx="-22" cy="-500" rx="12" ry="9" fill="#0a0406"/><ellipse cx="22" cy="-500" rx="12" ry="9" fill="#0a0406"/><circle cx="-19" cy="-502" r="3" fill="#fff"/><circle cx="25" cy="-502" r="3" fill="#fff"/></g>')
    a('<path d="M-40,-520 L-8,-512 M40,-520 L8,-512" stroke="#2a1a1a" stroke-width="4"/>')
    a(f'<g id="{P}_mask"><path d="M-54,-478 C-30,-486 30,-486 54,-478 L46,-424 C30,-400 -30,-400 -46,-424 Z" fill="#f4f4f2" stroke="{OL}" stroke-width="4"/>'
      '<path d="M-46,-462 L46,-462 M-44,-446 L44,-446 M-40,-430 L40,-430" stroke="#b8b8b4" stroke-width="2.5"/><path d="M-54,-478 L-70,-500 M54,-478 L70,-500" stroke="#e8e8e4" stroke-width="3"/></g>')
    a('</g>')
    arm(a, P, 'armL', -64, -350, 'url(#koCoat)', hand='url(#koSkin)', w=(50, 44, 36))
    end(a)

# ---------------------------------------------------------------- Bloody Mary: pale, wet black hair, grey gown, reaching
def bloody_mary(d, x, y, s, P='BM', rim='rimCoolR', flip=False):
    a = d.a; begin(a, P, x, y, s, rim, flip)
    _G(a, P, 'legL', 0, 0); a('</g>'); _G(a, P, 'legR', 0, 0); a('</g>')
    arm(a, P, 'armR', 60, -350, 'url(#bmGown)', hand='url(#bmSkin)', w=(44, 36, 30), el=(20, 170), hd=(40, 300))
    a(f'<path d="{poly([(-90, -380), (90, -380), (150, 400), (60, 380), (0, 410), (-60, 380), (-150, 400)])}" fill="url(#bmGown)" stroke="{OL}" stroke-width="5"/>')
    folds(a, [(-40, -360, -100, 390), (0, -340, 0, 400), (40, -360, 100, 390)], '#2a302c', .5, 4)
    _G(a, P, 'head', 0, -400)
    a(f'<path d="M-90,-570 C-130,-460 -120,-280 -110,-180 L-40,-220 L-30,-420 L30,-420 L40,-220 L110,-180 C120,-280 130,-460 90,-570 C50,-620 -50,-620 -90,-570 Z" fill="url(#hairBlk)" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M-52,-500 C-58,-580 58,-580 52,-500 L46,-430 C34,-396 -34,-396 -46,-430 Z" fill="url(#bmSkin)" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M-60,-570 C-30,-600 30,-600 60,-570 L56,-470 C40,-540 20,-550 0,-552 C-20,-550 -40,-540 -56,-470 Z" fill="url(#hairBlk)"/>')   # hair hanging over the face
    a(f'<g id="{P}_eyes"><ellipse cx="-20" cy="-490" rx="13" ry="15" fill="#050506"/><ellipse cx="20" cy="-490" rx="13" ry="15" fill="#050506"/><circle cx="-20" cy="-488" r="4" fill="#e8fff0"/><circle cx="20" cy="-488" r="4" fill="#e8fff0"/></g>')
    a('<path d="M-16,-430 C-6,-440 6,-440 16,-430 C6,-424 -6,-424 -16,-430 Z" fill="#1a0a0a"/>')
    for k in range(7): a(f'<path d="M{-56 + k * 18},-560 C{-60 + k * 18},-500 {-50 + k * 18},-460 {-58 + k * 18 + (k % 2) * 6},-400" stroke="#000" stroke-width="5" fill="none" opacity=".6"/>')
    a('</g>')
    arm(a, P, 'armL', -60, -350, 'url(#bmGown)', hand='url(#bmSkin)', w=(44, 36, 30), el=(-20, 170), hd=(-40, 300))
    end(a)

# ---------------------------------------------------------------- the 12 month kids
MONTHS = [('JAN', '#7fd4ff', '#3a8fc0'), ('FEB', '#ff6fb1', '#c44683'), ('MAR', '#5fd35a', '#38953a'), ('APR', '#2fd0c2', '#1d8f86'),
          ('MAY', '#d6e94a', '#93a222'), ('JUN', '#ffd23f', '#c09a10'), ('JUL', '#ff4f45', '#b8312b'), ('AUG', '#ff9b2f', '#c26a12'),
          ('SEP', '#4f7dff', '#2e50bf'), ('OCT', '#b673ff', '#7d44c4'), ('NOV', '#d2875a', '#955532'), ('DEC', '#f3f3f6', '#9aa0ae')]
HAIR = [('#5a3a26', '#2e1c12', '#120a06'), ('#2a2220', '#141010', '#050404'), ('#e8c070', '#b08030', '#5a3a10'), ('#c8602a', '#8a3a14', '#3a1606')]
SKIN = [('#ffe0c0', '#f2c9a0', '#b87e58'), ('#f0c89a', '#d8a070', '#8a5a34'), ('#c8946a', '#a06a44', '#5a3418'), ('#8a5a3a', '#6a4028', '#2a160a')]
LOOK = [(0, 0, 0), (1, 1, 1), (2, 2, 0), (1, 3, 1), (3, 1, 0), (2, 0, 1), (1, 2, 0), (0, 3, 1), (3, 0, 1), (1, 1, 0), (0, 2, 1), (2, 0, 0)]   # hair, skin, long hair?

def kid_defs():
    out = []
    for i, (m, c, dk) in enumerate(MONTHS):
        h, sk, _ = LOOK[i]; H, Sk = HAIR[h], SKIN[sk]
        out.append(f'<linearGradient id="K{i}H" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c}"/><stop offset=".6" stop-color="{dk}"/><stop offset="1" stop-color="#1a1420"/></linearGradient>'
                   f'<linearGradient id="K{i}HD" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{dk}"/><stop offset="1" stop-color="#140e18"/></linearGradient>'
                   f'<linearGradient id="K{i}hr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{H[0]}"/><stop offset=".6" stop-color="{H[1]}"/><stop offset="1" stop-color="{H[2]}"/></linearGradient>'
                   f'<radialGradient id="K{i}sk" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="{Sk[0]}"/><stop offset=".6" stop-color="{Sk[1]}"/><stop offset="1" stop-color="{Sk[2]}"/></radialGradient>')
    return ''.join(out)

class _Cap:
    def __init__(s): s.O = []
    def a(s, t): s.O.append(t)

def month_kid(d, i):
    m, c, dk = MONTHS[i]; h, sk, longh = LOOK[i]; P = f'K{i}'
    cap = _Cap(); kidmod.kid(cap, 0, 0, 1, P)
    s = ''.join(cap.O)
    s = s.replace('url(#kdHoodD)', f'url(#{P}HD)').replace('url(#kdHood)', f'url(#{P}H)').replace('url(#kdHair)', f'url(#{P}hr)').replace('url(#kdSkin)', f'url(#{P}sk)')
    s = s.replace('#a8740e', dk).replace('fill="#2e1c12"', f'fill="{HAIR[h][1]}"')
    hd = f'<g id="{P}_head" '
    j = s.index(hd); j = s.index('>', j) + 1
    if longh:   # long hair falling behind the shoulders
        s = s[:j] + (f'<path d="M-132,-330 C-150,-220 -140,-130 -110,-80 L-60,-120 L-60,-300 Z M132,-330 C150,-220 140,-130 110,-80 L60,-120 L60,-300 Z" fill="url(#{P}hr)" stroke="{OL}" stroke-width="6"/>') + s[j:]
    # the month tag above the head (own group so it can be scaled to stay readable)
    tagw = 150 + 34 * len(m)
    tag = (f'<g id="{P}_tag" data-px="0" data-py="-470"><path d="M-16,-490 L16,-490 L0,-462 Z" fill="{c}" stroke="#000" stroke-width="6"/>'
           f'<rect x="{-tagw // 2}" y="-600" width="{tagw}" height="112" rx="26" fill="{c}" stroke="#000" stroke-width="8"/>'
           f'<text x="0" y="-516" text-anchor="middle" font-family="Anton" font-size="84" fill="#fff" stroke="#000" stroke-width="10" paint-order="stroke" letter-spacing="3">{m}</text>'
           f'<g id="{P}_x" opacity="0"><path d="M{-tagw // 2 + 10},-590 L{tagw // 2 - 10},-498 M{tagw // 2 - 10},-590 L{-tagw // 2 + 10},-498" stroke="#d01a1a" stroke-width="16" stroke-linecap="round"/></g></g>')
    k = s.rindex('</g></g></g>')
    s = s[:k] + '</g></g>' + tag + '</g>'
    d.a(s)
