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
