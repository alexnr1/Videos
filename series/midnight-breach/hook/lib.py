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


# rim-light filters: an inner edge of light on the side facing the light (dx,dy point AWAY from the light)
def _rim(name, dx, dy, col, k=1.6):
    return f'<filter id="{name}" x="-15%" y="-15%" width="130%" height="130%"><feOffset in="SourceAlpha" dx="{dx}" dy="{dy}" result="o"/><feComposite in="SourceAlpha" in2="o" operator="out" result="e"/><feGaussianBlur in="e" stdDeviation="{k}" result="eb"/><feFlood flood-color="{col}"/><feComposite in2="eb" operator="in" result="r"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="r"/><feMergeNode in="r"/></feMerge></filter>'
EXTRA += _rim('rimWarmBR', -8, -7, '#ffc070') + _rim('rimWarmL', 8, 4, '#ffc070') + _rim('rimCoolT', 4, 8, '#9cc4ff') + _rim('rimCoolR', -7, 3, '#9cc4ff') + _rim('rimWarmSoft', -3, -3, '#ffc070', 0.9) + _rim('rimCoolSoft', 1, 4, '#5f74a4', 1.2)
EXTRA += '''
<linearGradient id="navy" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2c3650"/><stop offset=".5" stop-color="#161c2b"/><stop offset="1" stop-color="#07090f"/></linearGradient>
<linearGradient id="skinLantern" x1="0" y1="1" x2=".9" y2="0"><stop offset="0" stop-color="#e8a874"/><stop offset=".45" stop-color="#9a6a56"/><stop offset="1" stop-color="#2a1e22"/></linearGradient>
<linearGradient id="brass" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5a3a12"/><stop offset=".3" stop-color="#e0b25a"/><stop offset=".55" stop-color="#9a6a24"/><stop offset="1" stop-color="#3a2408"/></linearGradient>
<linearGradient id="glove" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#e8dcc6"/><stop offset="1" stop-color="#6a645c"/></linearGradient>
<linearGradient id="ray" x1="1" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ffe2a0" stop-opacity=".75"/><stop offset=".6" stop-color="#ffb860" stop-opacity=".18"/><stop offset="1" stop-color="#ffb860" stop-opacity="0"/></linearGradient>
<radialGradient id="lanternGlow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff4d0" stop-opacity="1"/><stop offset=".12" stop-color="#ffd27a" stop-opacity=".8"/><stop offset=".45" stop-color="#ff9a3a" stop-opacity=".22"/><stop offset="1" stop-color="#ff7a20" stop-opacity="0"/></radialGradient>
<radialGradient id="eyeBig" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff2c0"/><stop offset=".25" stop-color="#ffb14a"/><stop offset=".6" stop-color="#ff2a14"/><stop offset="1" stop-color="#5a0000"/></radialGradient>
'''

def blade(pts, ws):
    """Angular tapered limb: straight-edged polygon around a joint chain (crisp gothic silhouettes)."""
    Ls, Rs = [], []
    for i, (x, y) in enumerate(pts):
        if i == 0: dx, dy = pts[1][0] - x, pts[1][1] - y
        elif i == len(pts) - 1: dx, dy = x - pts[i-1][0], y - pts[i-1][1]
        else: dx, dy = pts[i+1][0] - pts[i-1][0], pts[i+1][1] - pts[i-1][1]
        n = math.hypot(dx, dy) or 1; nx, ny = -dy / n, dx / n; w = ws[i] / 2
        Ls.append((x + nx*w, y + ny*w)); Rs.append((x - nx*w, y - ny*w))
    P = Ls + Rs[::-1]
    return 'M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in P) + ' Z'

def poly(pts): return 'M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in pts) + ' Z'
