# Midnight Breach: shared SVG library (master look from gen.py). Everything is drawn in code.
import random, math, base64, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
def f(x): return f'{x:.1f}'
GEN = open(os.path.join(HERE, 'gen.py')).read()
FONT = base64.b64encode(open('/home/user/Videos/work/legend/font/package/files/anton-latin-400-normal.woff2', 'rb').read()).decode()

# the approved defs from gen.py, plus extras for streets, doors and the wheel
BASE_DEFS = re.search(r"a\(f'''<defs>(.*?)</defs>'''\)", GEN, re.S).group(1).replace('{{', '{').replace('}}', '}').replace('{FONT}', FONT)
EXTRA = '''
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05070f"/><stop offset=".55" stop-color="#121a33"/><stop offset="1" stop-color="#26304f"/></linearGradient>
<radialGradient id="moon" cx=".42" cy=".4" r=".6"><stop offset="0" stop-color="#fbf6e4"/><stop offset=".7" stop-color="#d9d4c0"/><stop offset="1" stop-color="#a9a594"/></radialGradient>
<radialGradient id="moonHalo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#cfe0ff" stop-opacity=".45"/><stop offset="1" stop-color="#cfe0ff" stop-opacity="0"/></radialGradient>
<radialGradient id="warm" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd27a" stop-opacity=".85"/><stop offset=".4" stop-color="#ff9a3a" stop-opacity=".3"/><stop offset="1" stop-color="#ff9a3a" stop-opacity="0"/></radialGradient>
<radialGradient id="blueFire" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#e8fbff" stop-opacity=".95"/><stop offset=".35" stop-color="#6fd0ff" stop-opacity=".7"/><stop offset="1" stop-color="#1a5cff" stop-opacity="0"/></radialGradient>
<linearGradient id="interior" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe2a0"/><stop offset=".6" stop-color="#f0a452"/><stop offset="1" stop-color="#8a4a1c"/></linearGradient>
<linearGradient id="spill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffcf7a" stop-opacity=".75"/><stop offset="1" stop-color="#ffcf7a" stop-opacity="0"/></linearGradient>
<linearGradient id="steel" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1a1d24"/><stop offset=".3" stop-color="#3a404d"/><stop offset=".55" stop-color="#2a2f3a"/><stop offset="1" stop-color="#121419"/></linearGradient>
<linearGradient id="steelV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a5262"/><stop offset=".5" stop-color="#262a34"/><stop offset="1" stop-color="#101217"/></linearGradient>
<linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c3cad6"/><stop offset=".35" stop-color="#5b6272"/><stop offset=".6" stop-color="#9aa3b5"/><stop offset="1" stop-color="#20242c"/></linearGradient>
<radialGradient id="segHot" cx=".5" cy="0" r="1"><stop offset="0" stop-color="#ff6a50"/><stop offset=".5" stop-color="#d0101a"/><stop offset="1" stop-color="#4a0208"/></radialGradient>
<radialGradient id="glass" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#ffffff" stop-opacity=".28"/><stop offset=".4" stop-color="#ffffff" stop-opacity=".04"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></radialGradient>
<radialGradient id="redVig" cx=".5" cy=".5" r=".72"><stop offset=".6" stop-color="#ff0010" stop-opacity="0"/><stop offset="1" stop-color="#ff0010" stop-opacity=".42"/></radialGradient>
<linearGradient id="beacon" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff2a20" stop-opacity=".55"/><stop offset="1" stop-color="#ff2a20" stop-opacity="0"/></linearGradient>
<filter id="glowR" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3"/></filter>
<filter id="drop" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="8" flood-color="#000" flood-opacity=".8"/></filter>
'''

class Doc:
    def __init__(s, seed=7):
        s.O = []; s.R = random.Random(seed); s.n = 0
    def a(s, t): s.O.append(t)
    def uid(s, p='id'):
        s.n += 1; return f'{p}{s.n}'
    def save(s, name):
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{BASE_DEFS}{EXTRA}</defs>' + ''.join(s.O) + '</svg>'
        open(os.path.join(HERE, name + '.html'), 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8"></head><body style="margin:0;background:#000">' + svg + '</body></html>')
        return len(svg)

def hairStrand(x0, y0, ang, L, w, col, curl):
    x1, y1 = x0 + math.cos(ang) * L * 0.5 + curl * 20, y0 + math.sin(ang) * L * 0.5
    x2, y2 = x0 + math.cos(ang + curl * 0.35) * L, y0 + math.sin(ang + curl * 0.35) * L
    nx, ny = -math.sin(ang) * w, math.cos(ang) * w
    return f'<path d="M{f(x0-nx)},{f(y0-ny)} Q{f(x1-nx*0.6)},{f(y1-ny*0.6)} {f(x2)},{f(y2)} Q{f(x1+nx*0.6)},{f(y1+ny*0.6)} {f(x0+nx)},{f(y0+ny)} Z" fill="{col}"/>'

_HEAD = GEN[GEN.index('# hair mass behind the head'):GEN.index('# sleeves rising to the bars')]

def jack_head(d, cx, cy, s, flames=True):
    """The approved Spring-heeled Jack head (gen.py), re-centred: (540,650) -> (cx,cy), scale s."""
    code = _HEAD.replace('faceClip', d.uid('fc'))
    if not flames: code = code.replace('for i in range(5):\n    x = 500', 'for i in range(0):\n    x = 500')
    d.a(f'<g transform="translate({f(cx)},{f(cy)}) scale({s}) translate(-540,-650)">')
    exec(code, {'a': d.a, 'R': d.R, 'math': math, 'f': f, 'hairStrand': hairStrand})
    d.a('</g>')

def stroke_path(pts, smooth=True):
    """Smooth path through points (Catmull-Rom -> cubic Bezier)."""
    if len(pts) < 3 or not smooth: return 'M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in pts)
    d = f'M{f(pts[0][0])},{f(pts[0][1])}'
    P = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6); c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f' C{f(c1[0])},{f(c1[1])} {f(c2[0])},{f(c2[1])} {f(p2[0])},{f(p2[1])}'
    return d

def limb(pts, w, col):
    return f'<path d="{stroke_path(pts)}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'

def _runner_shape(col, pose):
    """A person seen from behind, running (local: feet at 0,0, ~340 tall). pose: 'run' or 'reach'."""
    o = []
    if pose == 'run':
        o.append(limb([(-14, -150), (-30, -88), (-34, -120), (-50, -128)], 30, col))   # kicked-up back leg
        o.append(f'<path d="M-62,-140 C-58,-118 -40,-112 -28,-118 L-36,-136 Z" fill="{col}"/>')
        o.append(limb([(16, -150), (24, -78), (22, -10)], 32, col))
        o.append(f'<path d="M6,-14 C10,4 40,6 44,-4 L38,-18 Z" fill="{col}"/>')
        arms = [[(-44, -280), (-80, -226), (-70, -178)], [(44, -280), (76, -238), (96, -280)]]
    else:  # reaching / banging on a door
        o.append(limb([(-16, -150), (-22, -78), (-26, -8)], 32, col)); o.append(limb([(16, -150), (30, -80), (44, -14)], 32, col))
        o.append(f'<path d="M-40,-14 C-42,4 -10,6 -8,-4 L-14,-18 Z" fill="{col}"/><path d="M30,-20 C30,0 64,2 64,-8 L56,-24 Z" fill="{col}"/>')
        arms = [[(-44, -280), (-86, -320), (-96, -380)], [(44, -280), (88, -330), (104, -392)]]
    for arm in arms:
        o.append(limb(arm, 24, col)); hx, hy = arm[-1]; o.append(f'<ellipse cx="{hx}" cy="{hy}" rx="15" ry="13" fill="{col}"/>')
    # coat with a flared hem and folds
    o.append(f'<path d="M-50,-292 C-58,-240 -60,-190 -64,-136 C-40,-124 -10,-132 0,-126 C14,-132 44,-122 66,-136 C60,-190 58,-240 50,-292 C24,-304 -24,-304 -50,-292 Z" fill="{col}"/>')
    o.append(f'<path d="M-16,-300 C-10,-310 10,-310 16,-300 L14,-286 L-14,-286 Z" fill="{col}"/>')   # neck
    o.append(f'<ellipse cx="0" cy="-330" rx="29" ry="33" fill="{col}"/>')
    o.append(f'<path d="M-32,-332 C-36,-372 30,-380 34,-336 C40,-346 30,-312 26,-324 C18,-306 -18,-306 -26,-324 C-30,-312 -40,-346 -32,-332 Z" fill="{col}"/>')   # messy hair
    return ''.join(o)

def runner(d, x, y, s, pose='run', rim='#ffd9a0', rim2=None, flip=False):
    sx = -s if flip else s
    d.a(f'<g transform="translate({f(x)},{f(y)}) scale({sx},{s})">')
    d.a(f'<g transform="translate(-5,-4)" filter="url(#soft)" opacity=".95">{_runner_shape(rim, pose)}</g>')
    if rim2: d.a(f'<g transform="translate(5,-2)" filter="url(#soft)" opacity=".8">{_runner_shape(rim2, pose)}</g>')
    d.a(f'<g>{_runner_shape("#07080c", pose)}</g>')
    # coat folds on top of the silhouette
    for k in range(4): d.a(f'<path d="M{-30 + k*20},-270 C{-34 + k*22},-210 {-40 + k*26},-170 {-44 + k*30},-134" stroke="#1c1f2a" stroke-width="3" fill="none"/>')
    d.a('</g>')

def jack_leap(d, x, y, s, flip=False, rim='#9fc4ff'):
    """Spring-heeled Jack mid-leap: bat-wing cloak, tucked legs on coiled spring boots, claws out."""
    sx = -s if flip else s
    d.a(f'<g transform="translate({f(x)},{f(y)}) scale({sx},{s})">')
    for sd in (-1, 1):   # cloak wings, lining first
        o = f'M{sd*40},-128 C{sd*150},-214 {sd*300},-196 {sd*360},-70 Q{sd*322},-36 {sd*296},-60 Q{sd*264},-8 {sd*222},-40 Q{sd*186},22 {sd*144},-12 Q{sd*104},48 {sd*40},36 Z'
        d.a(f'<path d="{o}" fill="#05050a" stroke="{rim}" stroke-opacity=".55" stroke-width="5"/>')
        li = f'M{sd*46},-112 C{sd*150},-186 {sd*284},-170 {sd*334},-74 Q{sd*306},-48 {sd*288},-66 Q{sd*258},-20 {sd*220},-50 Q{sd*186},8 {sd*146},-24 Q{sd*108},30 {sd*48},20 Z'
        d.a(f'<path d="{li}" fill="url(#lining)" opacity=".92"/>')
        for tip in ((334, -74), (288, -66), (220, -50), (146, -24)):
            d.a(f'<path d="M{sd*44},-110 Q{sd*(tip[0]*0.5)},{tip[1] - 70} {sd*tip[0]},{tip[1]}" stroke="#2a040a" stroke-width="4" fill="none" opacity=".8"/>')
    # legs: tucked, with coiled spring boots
    for (hip, knee, foot) in (((-22, 40), (-104, 100), (-62, 178)), ((22, 40), (96, 128), (164, 176))):
        d.a(limb([hip, knee, foot], 40, '#040406')); d.a(limb([hip, knee, foot], 30, '#16161f'))
        d.a(f'<path d="{stroke_path([hip, knee, foot])}" transform="translate(-6,-6)" stroke="{rim}" stroke-opacity=".35" stroke-width="5" fill="none"/>')
        fx, fy = foot
        d.a(f'<path d="M{fx-30},{fy-8} C{fx-24},{fy-30} {fx+30},{fy-30} {fx+40},{fy-6} L{fx+40},{fy+6} L{fx-30},{fy+6} Z" fill="#0b0b10" stroke="#040406" stroke-width="3"/>')
        for k in range(5):   # the spring coil under the heel
            cy = fy + 14 + k * 11
            d.a(f'<ellipse cx="{fx+2}" cy="{cy}" rx="20" ry="5" fill="none" stroke="#040406" stroke-width="7"/><ellipse cx="{fx+2}" cy="{cy}" rx="20" ry="5" fill="none" stroke="#c8963c" stroke-width="3"/>')
        d.a(f'<rect x="{fx-20}" y="{fy+68}" width="44" height="9" rx="3" fill="#2a2e38" stroke="#040406" stroke-width="3"/>')
    # torso: tight tunic with brass buttons
    d.a('<path d="M-46,-128 C-58,-60 -40,10 -26,48 L26,48 C40,10 58,-60 46,-128 C20,-140 -20,-140 -46,-128 Z" fill="url(#tunic)" stroke="#040406" stroke-width="4"/>')
    for k in range(4): d.a(f'<circle cx="-12" cy="{-100 + k*36}" r="5" fill="#c8963c" stroke="#3a2608" stroke-width="2"/><circle cx="12" cy="{-100 + k*36}" r="5" fill="#c8963c" stroke="#3a2608" stroke-width="2"/>')
    # arms with long hooked claws
    for sd in (-1, 1):
        sh, el, hd = (sd*44, -116), (sd*130, -56), (sd*170, 20)
        d.a(limb([sh, el, hd], 34, '#040406')); d.a(limb([sh, el, hd], 25, '#12121a'))
        for k in range(4):
            ang = math.radians(60 + k * 22) if sd > 0 else math.radians(120 - k * 22)
            bx, by = hd[0] + math.cos(ang) * 10, hd[1] + math.sin(ang) * 10
            tx, ty = hd[0] + math.cos(ang) * 58, hd[1] + math.sin(ang) * 58
            d.a(f'<path d="M{f(bx-5)},{f(by)} Q{f((bx+tx)/2 + sd*14)},{f((by+ty)/2 - 6)} {f(tx)},{f(ty)} L{f(bx+5)},{f(by+4)} Z" fill="#d8dde6" stroke="#040406" stroke-width="2.5"/>')
        d.a(f'<ellipse cx="{hd[0]}" cy="{hd[1]}" rx="17" ry="15" fill="url(#hand)" stroke="#040406" stroke-width="3"/>')
    # collar + head (the approved head, small)
    d.a('<path d="M-64,-120 C-74,-170 -64,-220 -40,-252 C-30,-210 -10,-180 0,-170 C10,-180 30,-210 40,-252 C64,-220 74,-170 64,-120 Z" fill="#0c0c12" stroke="#040406" stroke-width="3"/>')
    d.a('</g>')
    jack_head(d, x + (0 if not flip else 0), y - 196 * s, 0.36 * s)

def caption(d, text, y, size=150, col='#ffffff', words_red=()):
    """Impact caption (uppercase, thick black outline, drop shadow)."""
    parts = ''.join(f'<tspan fill="{"#ff3b30" if w in words_red else col}">{w} </tspan>' for w in text.split())
    d.a(f'<text x="540" y="{y+10}" text-anchor="middle" font-family="Anton" font-size="{size}" fill="#000" opacity=".6" filter="url(#blur8)">{text}</text>')
    d.a(f'<text x="540" y="{y}" text-anchor="middle" font-family="Anton" font-size="{size}" stroke="#000" stroke-width="{size*0.13:.0f}" stroke-linejoin="round" paint-order="stroke" letter-spacing="2">{parts}</text>')

def stamp(d, x, y, word='ESCAPED', size=138, rot=-11, col='#ff2a2a', w=600, h=184):
    d.a(f'<g transform="translate({x},{y}) rotate({rot})" filter="url(#stampDistress)" font-family="Anton"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="18" fill="none" stroke="{col}" stroke-width="14"/><rect x="{-w/2+22}" y="{-h/2+22}" width="{w-44}" height="{h-44}" rx="10" fill="none" stroke="{col}" stroke-width="5"/><text x="0" y="{size*0.35:.0f}" text-anchor="middle" font-size="{size}" fill="{col}" letter-spacing="10">{word}</text></g>')

def grade(d, red=False):
    d.a('<rect width="1080" height="1920" fill="url(#vig)"/>')
    if red: d.a('<rect width="1080" height="1920" fill="url(#redVig)"/>')
    d.a('<rect width="1080" height="1920" filter="url(#grain)"/>')

# ------------------------------------------------------------------ detailed human rig (front view)
HUMAN_DEFS = '''
<radialGradient id="skinH" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#f6d6b8"/><stop offset=".55" stop-color="#d59d76"/><stop offset="1" stop-color="#7e5038"/></radialGradient>
<linearGradient id="hoodie" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5cb3a3"/><stop offset=".45" stop-color="#2d7266"/><stop offset="1" stop-color="#0f2e2a"/></linearGradient>
<linearGradient id="hoodieIn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d2420"/><stop offset="1" stop-color="#1f5a50"/></linearGradient>
<radialGradient id="mouthIn" cx=".5" cy=".6" r=".6"><stop offset="0" stop-color="#5a0c10"/><stop offset="1" stop-color="#1a0204"/></radialGradient>
<filter id="rimL" x="-15%" y="-10%" width="130%" height="120%"><feOffset in="SourceAlpha" dx="7" dy="5" result="o"/><feComposite in="SourceAlpha" in2="o" operator="out" result="e"/><feGaussianBlur in="e" stdDeviation="1.6" result="eb"/><feFlood flood-color="#ffd08a"/><feComposite in2="eb" operator="in" result="r"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="r"/><feMergeNode in="r"/></feMerge></filter>
<filter id="rimR" x="-15%" y="-10%" width="130%" height="120%"><feOffset in="SourceAlpha" dx="-6" dy="4" result="o"/><feComposite in="SourceAlpha" in2="o" operator="out" result="e"/><feGaussianBlur in="e" stdDeviation="1.6" result="eb"/><feFlood flood-color="#9cc4ff"/><feComposite in2="eb" operator="in" result="r"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="r"/></feMerge></filter>
'''
EXTRA += HUMAN_DEFS

def plimb(d, pts, w, base, dark, light=None, sd=1):
    p = stroke_path(pts)
    d.a(f'<path d="{p}" stroke="#040406" stroke-width="{w+7}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    d.a(f'<path d="{p}" stroke="{base}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    d.a(f'<path d="{p}" transform="translate({f(sd*w*0.22)},0)" stroke="{dark}" stroke-width="{f(w*0.48)}" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".55"/>')
    if light: d.a(f'<path d="{p}" transform="translate({f(-sd*w*0.26)},0)" stroke="{light}" stroke-width="{f(w*0.14)}" fill="none" stroke-linecap="round" opacity=".55"/>')

def shoe(d, x, y, sc=1.0):
    d.a(f'<g transform="translate({f(x)},{f(y)}) scale({sc})"><path d="M-34,0 C-36,-26 -20,-40 0,-40 C20,-40 36,-26 34,0 Z" fill="#e9e6df" stroke="#040406" stroke-width="4"/>'
        '<path d="M-38,-2 L38,-2 L36,12 C20,18 -20,18 -36,12 Z" fill="#2a2c33" stroke="#040406" stroke-width="4"/>'
        '<path d="M-12,-34 L12,-34 M-14,-26 L14,-26 M-15,-18 L15,-18" stroke="#8a8f99" stroke-width="3"/><path d="M14,-36 C26,-30 30,-18 30,-6" stroke="#b9b5ab" stroke-width="5" fill="none"/></g>')

def hand(d, x, y, kind='fist', ang=0, sc=1.0):
    d.a(f'<g transform="translate({f(x)},{f(y)}) rotate({ang}) scale({sc})">')
    if kind == 'fist':
        d.a('<path d="M-18,-16 C-20,-26 18,-28 20,-14 C24,0 20,18 4,20 C-14,22 -22,8 -18,-16 Z" fill="url(#skinH)" stroke="#040406" stroke-width="4"/>')
        for k in range(3): d.a(f'<path d="M{-12 + k*10},-14 L{-12 + k*10},-4" stroke="#7e5038" stroke-width="2.5"/>')
    else:   # open, splayed fingers (panic)
        for k, fa in enumerate((-50, -20, 5, 30)):
            r = math.radians(fa - 90); L = 30 if k in (1, 2) else 26
            d.a(f'<path d="M0,-6 L{f(math.cos(r)*L)},{f(math.sin(r)*L - 6)}" stroke="#040406" stroke-width="13" stroke-linecap="round"/><path d="M0,-6 L{f(math.cos(r)*L)},{f(math.sin(r)*L - 6)}" stroke="#e8b892" stroke-width="7" stroke-linecap="round"/>')
        d.a('<path d="M30,4 L44,-10" stroke="#040406" stroke-width="13" stroke-linecap="round"/><path d="M30,4 L44,-10" stroke="#e8b892" stroke-width="7" stroke-linecap="round"/>')
        d.a('<ellipse cx="2" cy="6" rx="22" ry="20" fill="url(#skinH)" stroke="#040406" stroke-width="4"/>')
    d.a('</g>')

def human_head(d, look=1, scream=True, tilt=0):
    a = d.a
    a(f'<g transform="rotate({tilt} 0 -600)">')
    # hair at the back
    a('<path d="M-56,-640 C-64,-700 -30,-728 4,-726 C44,-726 66,-694 58,-636 C52,-660 -48,-664 -56,-640 Z" fill="#24160f" stroke="#040406" stroke-width="4"/>')
    for sx in (-1, 1):   # ears
        a(f'<path d="M{sx*46},-646 C{sx*62},-652 {sx*64},-620 {sx*48},-608 Z" fill="#d59d76" stroke="#040406" stroke-width="4"/><path d="M{sx*50},-638 C{sx*56},-636 {sx*56},-624 {sx*50},-618" stroke="#8a5a40" stroke-width="2.5" fill="none"/>')
    face = 'M0,-560 C-28,-560 -46,-586 -49,-624 C-52,-672 -30,-700 0,-700 C30,-700 52,-672 49,-624 C46,-586 28,-560 0,-560 Z'
    fid = d.uid('hf')
    a(f'<path d="{face}" fill="url(#skinH)" stroke="#040406" stroke-width="4.5"/><clipPath id="{fid}"><path d="{face}"/></clipPath><g clip-path="url(#{fid})">')
    a('<path d="M20,-700 C56,-660 50,-590 10,-556 L60,-556 L60,-700 Z" fill="#5a3020" opacity=".35" filter="url(#soft)"/>')   # core shadow
    a('<ellipse cx="-24" cy="-604" rx="12" ry="7" fill="#ff8a7a" opacity=".3" filter="url(#soft)"/><ellipse cx="26" cy="-604" rx="12" ry="7" fill="#ff8a7a" opacity=".25" filter="url(#soft)"/>')
    a('<rect x="-60" y="-710" width="120" height="160" filter="url(#grain)" opacity=".6"/></g>')
    # eyes: wide, tiny pupils, looking back at the threat
    for sx in (-1, 1):
        ex = sx * 20
        a(f'<path d="M{ex-14},-634 C{ex-10},-648 {ex+10},-648 {ex+14},-634 C{ex+10},-622 {ex-10},-622 {ex-14},-634 Z" fill="#fbf8f2" stroke="#040406" stroke-width="3"/>')
        a(f'<circle cx="{ex + look*6}" cy="-635" r="5.5" fill="#3a2a1a"/><circle cx="{ex + look*6}" cy="-635" r="2.6" fill="#000"/><circle cx="{ex + look*6 - 2}" cy="-637" r="1.5" fill="#fff"/>')
        a(f'<path d="M{ex-12},-620 C{ex-6},-616 {ex+6},-616 {ex+12},-620" stroke="#8a5a40" stroke-width="2" fill="none" opacity=".8"/>')   # eye bags
        # worried brows: inner ends shoot up
        a(f'<path d="M{sx*36},-650 C{sx*28},-656 {sx*16},-660 {sx*6},-668" stroke="#24160f" stroke-width="6" fill="none" stroke-linecap="round"/>')
    a('<path d="M-6,-678 C-4,-670 4,-670 6,-678 M-10,-686 C-4,-680 4,-680 10,-686" stroke="#8a5a40" stroke-width="2" fill="none" opacity=".7"/>')   # forehead creases
    a('<path d="M2,-630 C6,-614 8,-604 4,-598 C0,-596 -4,-598 -6,-600" stroke="#8a5a40" stroke-width="3" fill="none" stroke-linecap="round"/>')   # nose
    if scream:
        a('<path d="M-18,-584 C-16,-596 16,-596 18,-584 C20,-566 10,-552 0,-552 C-10,-552 -20,-566 -18,-584 Z" fill="url(#mouthIn)" stroke="#040406" stroke-width="3.5"/>')
        a('<path d="M-14,-588 C-8,-592 8,-592 14,-588 L13,-583 L-13,-583 Z" fill="#f4efe4"/><path d="M-10,-560 C-4,-566 4,-566 10,-560 C6,-555 -6,-555 -10,-560 Z" fill="#d0606a"/>')
    else:
        a('<ellipse cx="0" cy="-582" rx="11" ry="9" fill="url(#mouthIn)" stroke="#040406" stroke-width="3.5"/><path d="M-7,-588 L7,-588" stroke="#f4efe4" stroke-width="3"/>')
    # sweat drops
    a('<path d="M-46,-664 C-50,-654 -52,-648 -46,-644 C-40,-648 -42,-654 -46,-664 Z" fill="#cfe8ff" stroke="#2a3a52" stroke-width="2"/><path d="M50,-650 C46,-640 44,-634 50,-630 C56,-634 54,-640 50,-650 Z" fill="#cfe8ff" stroke="#2a3a52" stroke-width="2"/>')
    # messy fringe with strand highlights
    a('<path d="M-52,-650 C-56,-700 -20,-724 6,-722 C40,-720 60,-696 54,-650 C46,-664 40,-672 32,-676 C30,-662 22,-656 14,-654 C16,-666 12,-676 8,-680 C0,-664 -12,-660 -22,-660 C-18,-670 -18,-678 -22,-684 C-30,-670 -40,-662 -52,-650 Z" fill="#2e1d13" stroke="#040406" stroke-width="4"/>')
    for k in range(7): a(f'<path d="M{-40 + k*13},-714 C{-36 + k*13},-700 {-34 + k*12},-688 {-38 + k*12},-672" stroke="#7a5236" stroke-width="2.5" fill="none" stroke-linecap="round" opacity=".8"/>')
    a('</g>')

def human(d, x, y, s, pose='run', rimA='rimL', rimB='rimR', look=1):
    """Detailed, shaded person (teal hoodie, jeans, trainers), front view. Feet at (x,y), about 720*s tall."""
    a = d.a
    a(f'<g transform="translate({f(x)},{f(y)}) scale({s})"><g filter="url(#{rimB})"><g filter="url(#{rimA})">')
    if pose == 'run':
        legs = [([(32, -330), (42, -178), (46, -40)], (46, -14), 1.0), ([(-32, -330), (-64, -246), (-50, -150)], (-50, -124), 1.15)]
        arms = [([(-84, -520), (-122, -436), (-70, -392)], 'fist', (-66, -390), -20), ([(84, -520), (138, -462), (166, -398)], 'open', (170, -380), 150)]
    else:
        legs = [([(-30, -330), (-46, -172), (-54, -40)], (-54, -14), 1.0), ([(30, -330), (44, -172), (58, -40)], (58, -14), 1.0)]
        arms = [([(-84, -520), (-128, -446), (-160, -372)], 'open', (-164, -352), 200), ([(84, -520), (150, -600), (176, -704)], 'fist', (176, -712), 0)]
    for pts, sh, sc in legs:   # jeans + trainers
        plimb(d, pts, 62, '#2b3a58', '#121a2e', '#6a80a8')
        a(f'<path d="M{pts[1][0]-14},{pts[1][1]+6} l20,-8 M{pts[1][0]-10},{pts[1][1]+20} l16,-6" stroke="#121a2e" stroke-width="3" opacity=".8"/>')
        shoe(d, sh[0], sh[1], sc * 1.05)
    a('<path d="M-60,-560 C-70,-590 70,-590 60,-560 C50,-548 -50,-548 -60,-560 Z" fill="url(#hoodieIn)" stroke="#040406" stroke-width="4"/>')   # hood behind the neck
    for pts, kind, hp, ang in arms:   # sleeves behind/in front of torso handled by order
        continue
        plimb(d, pts, 46, '#2d7266', '#0f2e2a', '#7fd0c0'); hand(d, hp[0], hp[1], kind, ang, 1.05)
    # torso: hoodie with folds, pocket, drawstrings, ribbed hem
    a('<path d="M-88,-532 C-96,-470 -90,-390 -80,-322 C-30,-312 30,-312 80,-322 C90,-390 96,-470 88,-532 C50,-552 -50,-552 -88,-532 Z" fill="url(#hoodie)" stroke="#040406" stroke-width="5"/>')
    a('<path d="M-80,-344 C-30,-336 30,-336 80,-344 L80,-322 C30,-312 -30,-312 -80,-322 Z" fill="#1f5a50" stroke="#040406" stroke-width="3"/>')
    for k in range(9): a(f'<path d="M{-72 + k*18},-340 L{-72 + k*18},-320" stroke="#0f2e2a" stroke-width="2"/>')
    a('<path d="M-58,-424 C-30,-430 30,-430 58,-424 L68,-352 C30,-346 -30,-346 -68,-352 Z" fill="#256258" stroke="#040406" stroke-width="3.5"/><path d="M-58,-424 L-68,-352 M58,-424 L68,-352" stroke="#7fd0c0" stroke-width="2" opacity=".5"/>')
    for k, (x0, y0, x1, y1) in enumerate(((-70, -500, -40, -440), (70, -500, 44, -444), (-30, -470, -14, -436), (40, -390, 20, -360))):
        a(f'<path d="M{x0},{y0} C{(x0+x1)/2 + 8},{(y0+y1)/2} {x1},{y1 - 10} {x1},{y1}" stroke="#0b2622" stroke-width="4" fill="none" stroke-linecap="round" opacity=".8"/>')
    a('<path d="M-14,-548 C-16,-520 -18,-490 -20,-462 M14,-548 C16,-520 18,-490 20,-462" stroke="#e9e6df" stroke-width="4" fill="none"/><rect x="-24" y="-466" width="8" height="14" rx="2" fill="#c8c4ba" stroke="#040406" stroke-width="2"/><rect x="16" y="-466" width="8" height="14" rx="2" fill="#c8c4ba" stroke="#040406" stroke-width="2"/>')
    a('<path d="M-20,-578 L-18,-546 C-6,-538 6,-538 18,-546 L20,-578 Z" fill="#c48a64" stroke="#040406" stroke-width="4"/>')   # neck
    a('<path d="M-50,-556 C-30,-534 30,-534 50,-556 C40,-540 20,-530 0,-530 C-20,-530 -40,-540 -50,-556 Z" fill="#1f5a50" stroke="#040406" stroke-width="3"/>')   # hood rim at the collar
    for pts, kind, hp, ang in arms:
        plimb(d, pts, 46, '#2d7266', '#0f2e2a', '#7fd0c0'); hand(d, hp[0], hp[1], kind, ang, 1.05)
    human_head(d, look, scream=True, tilt=(-6 if pose == 'run' else 5))
    a('</g></g></g>')
