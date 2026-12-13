# CHARACTER: Spring-heeled Jack (Cell 13). The Leaping Terror, London 1837.
# House style reference: the approved preview.png (gen.py). Head is the exact approved art.
import math
from lib import GEN, f, hairStrand, blade, poly

_HEAD = GEN[GEN.index('# hair mass behind the head'):GEN.index('# sleeves rising to the bars')]

def head(d, cx, cy, s, flames=True, P=None):
    """Approved head; native centre (540,650) -> (cx,cy), scale s. With prefix P: animatable parts
    P_jaw (pivot 540,744), P_eyes (glow), P_fire (breath wisps), P_lid (eyelids, closed when scaleY=1)."""
    code = _HEAD.replace('faceClip', d.uid('fc'))
    if not flames: code = code.replace('for i in range(5):\n    x = 500', 'for i in range(0):\n    x = 500')
    if P:
        code = code.replace("# the grin: wide, sharp, ear to ear", f"a('<g id=\"{P}_jaw\" data-px=\"540\" data-py=\"744\">')\n# the grin")
        code = code.replace("# wisps of blue flame from the grin", f"a('</g><g id=\"{P}_fire\" data-px=\"540\" data-py=\"790\">')\n# wisps")
        code = code.replace("# hairline: dark cap", "a('</g>')\n# hairline: dark cap")
        code = code.replace('<g filter="url(#eyeGlow)"><path d="M472,632', f'<g id="{P}_eyes" filter="url(#eyeGlow)"><path d="M472,632')
    d.a(f'<g transform="translate({f(cx)},{f(cy)}) scale({s}) translate(-540,-650)">')
    exec(code, {'a': d.a, 'R': d.R, 'math': math, 'f': f, 'hairStrand': hairStrand})
    if P:   # eyelids: grey lids with a dark lash line, scaled shut from the brow
        d.a(f'<g id="{P}_lid" data-px="540" data-py="618" transform="translate(0,618) scale(1,0.001) translate(0,-618)">')
        for sd in (-1, 1):
            x0, x1 = (468, 528) if sd < 0 else (552, 612)
            d.a(f'<path d="M{x0},618 L{x1},618 L{x1-2},648 C{(x0+x1)/2+8},652 {(x0+x1)/2-8},652 {x0+2},648 Z" fill="#6a7486" stroke="#040406" stroke-width="3"/><path d="M{x0+4},646 C{(x0+x1)/2},652 {(x0+x1)/2},652 {x1-4},646" stroke="#040406" stroke-width="5" fill="none"/>')
        d.a('</g>')
    d.a('</g>')

def _claws(d, hx, hy, ang0, sd):
    for k in range(4):   # long jointed fingers ending in hooked claws
        a = math.radians(ang0 + (k - 1.5) * 17 * sd)
        k1 = (hx + math.cos(a) * 34, hy + math.sin(a) * 34); k2 = (hx + math.cos(a + 0.35*sd) * 62, hy + math.sin(a + 0.35*sd) * 62)
        d.a(f'<path d="{blade([(hx, hy), k1, k2], [13, 10, 7])}" fill="#7d8798" stroke="#040406" stroke-width="3" stroke-linejoin="miter"/>')
        tx, ty = k2[0] + math.cos(a + 0.9*sd) * 34, k2[1] + math.sin(a + 0.9*sd) * 34
        d.a(f'<path d="M{f(k2[0]-4)},{f(k2[1]-3)} Q{f((k2[0]+tx)/2 + math.cos(a)*10)},{f((k2[1]+ty)/2 + math.sin(a)*10)} {f(tx)},{f(ty)} L{f(k2[0]+4)},{f(k2[1]+4)} Z" fill="#e6e8ee" stroke="#040406" stroke-width="2.5"/>')
    d.a(f'<path d="{poly([(hx-18, hy-14), (hx+16, hy-18), (hx+22, hy+10), (hx-6, hy+22), (hx-22, hy+6)])}" fill="#8a94a6" stroke="#040406" stroke-width="3.5"/>')

def dive(d, x, y, s, rot=0, rim='rimWarmSoft'): rig(d, x, y, s, rot, rim, None)

def rig(d, x, y, s, rot=0, rim='rimWarmSoft', P='jack'):
    """Spring-heeled Jack, full figure. Parts (P_*): root, body (bob), wingL/wingR (shoulders), legL/legR (hips),
    armL/armR (shoulders), clawL/clawR (wrists), head (neck) + head parts (jaw, eyes, fire, lid)."""
    a = d.a
    def G(name, px=0, py=0): a(f'<g id="{P}_{name}" data-px="{px}" data-py="{py}">' if P else '<g>')
    a(f'<g transform="translate({f(x)},{f(y)}) rotate({rot}) scale({s})">'); G('body', 0, 40); a(f'<g filter="url(#{rim})">')
    for sd in (-1, 1):   # cloak: sharp jagged wings, crimson lining
        G('wingL' if sd < 0 else 'wingR', sd*44, -130)
        tips = [(sd*370, -96), (sd*318, -40), (sd*300, -64), (sd*250, -2), (sd*232, -34), (sd*176, 30), (sd*160, -6), (sd*96, 60), (sd*40, 50)]
        valley = [(sd*330, -70), (sd*276, -30), (sd*214, 6), (sd*134, 40)]
        outer = [(sd*44, -136), (sd*170, -236), (sd*300, -222)] + [tips[0], tips[1], (valley[0][0], valley[0][1]), tips[2], tips[3], valley[1], tips[4], tips[5], valley[2], tips[6], tips[7], valley[3], tips[8]]
        a(f'<path d="{poly(outer)}" fill="#07070c" stroke="#040406" stroke-width="5" stroke-linejoin="miter"/>')
        inner = [(sd*52, -120), (sd*170, -212), (sd*292, -200), (sd*350, -96), (sd*312, -56), (sd*290, -74), (sd*246, -16), (sd*226, -44), (sd*172, 14), (sd*156, -18), (sd*94, 40), (sd*48, 34)]
        a(f'<path d="{poly(inner)}" fill="url(#lining)" opacity=".9"/>')
        for tp in ((350, -96), (290, -74), (226, -44), (156, -18)):
            a(f'<path d="M{sd*50},-118 L{sd*tp[0]*0.55},{tp[1]*0.5 - 120} L{sd*tp[0]},{tp[1]}" stroke="#1e0306" stroke-width="5" fill="none" stroke-linejoin="miter" opacity=".85"/>')
        a(f'<path d="M{sd*52},-124 L{sd*170},-218 L{sd*294},-206" stroke="#c03040" stroke-width="3" fill="none" opacity=".55"/>')
        a('</g>')
    # legs: angular, knees tucked, spring heels
    for hip, knee, ank in (((-26, 36), (-118, 96), (-82, 190)), ((26, 36), (108, 120), (176, 176))):
        G('legL' if hip[0] < 0 else 'legR', hip[0], hip[1])
        a(f'<path d="{blade([hip, knee, ank], [46, 34, 22])}" fill="#14141c" stroke="#040406" stroke-width="4" stroke-linejoin="miter"/>')
        a(f'<path d="M{hip[0]},{hip[1]} L{knee[0]},{knee[1]} L{ank[0]},{ank[1]}" stroke="#3a3e52" stroke-width="3" fill="none" opacity=".7"/>')
        bx, by = ank
        a(f'<path d="{poly([(bx-26, by-16), (bx+30, by-22), (bx+58, by+2), (bx+46, by+14), (bx-24, by+14)])}" fill="#0b0b10" stroke="#040406" stroke-width="3.5"/>')
        for k in range(5):
            cy = by + 24 + k * 11
            a(f'<path d="M{bx-16},{cy} L{bx+18},{cy+6}" stroke="#040406" stroke-width="8" stroke-linecap="round"/><path d="M{bx-16},{cy} L{bx+18},{cy+6}" stroke="#c8963c" stroke-width="3.5" stroke-linecap="round"/>')
        a(f'<path d="{poly([(bx-22, by+80), (bx+24, by+86), (bx+22, by+96), (bx-24, by+90)])}" fill="#2a2e38" stroke="#040406" stroke-width="3"/>')
        a('</g>')
    # torso: sharp V, double-breasted tunic, belt
    a(f'<path d="{poly([(-64, -134), (64, -134), (40, -40), (28, 44), (-28, 44), (-40, -40)])}" fill="url(#tunic)" stroke="#040406" stroke-width="4.5" stroke-linejoin="miter"/>')
    a('<path d="M0,-130 L0,40" stroke="#040406" stroke-width="3"/>')
    for k in range(4):
        for sx in (-1, 1): a(f'<circle cx="{sx*15 - (k*2*sx)}" cy="{-104 + k*34}" r="5.5" fill="#c8963c" stroke="#3a2608" stroke-width="2"/>')
    a(f'<path d="{poly([(-30, 10), (30, 10), (29, 26), (-29, 26)])}" fill="#1a1012" stroke="#040406" stroke-width="3"/><rect x="-8" y="8" width="16" height="20" fill="none" stroke="#c8963c" stroke-width="3"/>')
    # arms flung out, claws splayed at the light
    for sd in (-1, 1):
        sh, el, wr = (sd*58, -122), (sd*158, -62), (sd*214, 18)
        G('armL' if sd < 0 else 'armR', sh[0], sh[1])
        a(f'<path d="{blade([sh, el, wr], [40, 30, 22])}" fill="#101018" stroke="#040406" stroke-width="4" stroke-linejoin="miter"/>')
        a(f'<path d="M{sh[0]},{sh[1]-10} L{el[0]},{el[1]-12} L{wr[0]},{wr[1]-8}" stroke="#3a3e52" stroke-width="3" fill="none" opacity=".7"/>')
        a(f'<path d="{poly([(wr[0]-sd*16, wr[1]-18), (wr[0]+sd*8, wr[1]-22), (wr[0]+sd*20, wr[1]+4), (wr[0]-sd*4, wr[1]+12)])}" fill="#ece7da" stroke="#040406" stroke-width="3"/>')   # lace cuff
        G('clawL' if sd < 0 else 'clawR', wr[0], wr[1]); _claws(d, wr[0] + sd*14, wr[1] + 16, 60 if sd > 0 else 120, sd); a('</g></g>')
    # high collar behind the head
    a(f'<path d="{poly([(-74, -126), (-84, -190), (-58, -262), (-36, -200), (0, -170), (36, -200), (58, -262), (84, -190), (74, -126)])}" fill="#0c0c12" stroke="#040406" stroke-width="4" stroke-linejoin="miter"/>')
    a(f'<path d="{poly([(-66, -132), (-72, -186), (-56, -236), (-38, -190), (0, -164), (38, -190), (56, -236), (72, -186), (66, -132)])}" fill="url(#lining)" opacity=".85"/>')
    a('</g>')
    G('head', 0, -150); head(d, 0, -196, 0.42, P=P); a('</g>')
    a('</g></g>')

def eyes(d, cx, cy, s, open_=1.0):
    """Just the eyes in the dark: the approved eye shape, huge, with slit pupils and red bloom."""
    a = d.a
    a(f'<g transform="translate({cx},{cy}) scale({s})">')
    a('<ellipse cx="0" cy="0" rx="420" ry="160" fill="#ff1010" opacity=".16" filter="url(#blur40)"/>')
    for sd in (-1, 1): a(f'<ellipse cx="{sd*120}" cy="-6" rx="130" ry="50" fill="#ff2a14" opacity=".45" filter="url(#blur20)"/>')
    a('<g filter="url(#eyeGlow)">')
    for sd in (-1, 1):
        # almond eye, sharp outer corner tilted up (angry)
        P = f'M{sd*30},10 C{sd*60},-30 {sd*150},-44 {sd*210},-30 C{sd*170},20 {sd*90},40 {sd*30},10 Z'
        a(f'<path d="{P}" fill="url(#eyeBig)"/>')
    a('</g>')
    for sd in (-1, 1):
        a(f'<ellipse cx="{sd*120}" cy="-6" rx="9" ry="34" fill="#1a0000"/><ellipse cx="{sd*112}" cy="-20" rx="5" ry="3" fill="#fff" opacity=".7"/>')
        a(f'<path d="M{sd*20},-30 C{sd*80},-78 {sd*160},-86 {sd*236},-64" stroke="#2a0a0a" stroke-width="16" fill="none" stroke-linecap="round" opacity=".55"/>')   # brow edge caught by the glow
    a('</g>')
