# CHARACTER: Black Shuck, the demon hound of East Anglia. Shaggy black hound the size of a horse, burning red
# "saucer" eyes; in 1577 he tore through the churches at Bungay and Blythburgh in a storm and left scorch marks
# on the church door. Seeing him is an omen of death. House style = Jack: angular, desaturated, rim-lit.
import math
from lib import f, blade, poly

FUR_DEFS = '''
<linearGradient id="shuckFur" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#262a38"/><stop offset=".45" stop-color="#12131b"/><stop offset="1" stop-color="#050507"/></linearGradient>
<linearGradient id="shuckFurFar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14161e"/><stop offset="1" stop-color="#030304"/></linearGradient>
<radialGradient id="shuckEye" cx=".45" cy=".45" r=".55"><stop offset="0" stop-color="#fff2c0"/><stop offset=".3" stop-color="#ffb030"/><stop offset=".7" stop-color="#ff2010"/><stop offset="1" stop-color="#600000"/></radialGradient>
<radialGradient id="maw" cx=".3" cy=".5" r=".8"><stop offset="0" stop-color="#7a0c14"/><stop offset="1" stop-color="#1a0204"/></radialGradient>
'''
import lib
if 'shuckFur' not in lib.EXTRA: lib.EXTRA += FUR_DEFS

def shaggy(pts, n_per, out, lean, R, closed=True):
    """Jagged fur outline: between consecutive points insert spikes pushed out along the normal, leaning back."""
    o = []
    P = pts + ([pts[0]] if closed else [])
    for i in range(len(P) - 1):
        (x0, y0), (x1, y1) = P[i], P[i + 1]
        dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1; nx, ny = dy / L, -dx / L   # outward normal (clockwise outline)
        o.append((x0, y0))
        for k in range(n_per):
            u = (k + 0.5) / n_per; h = out * (0.6 + 0.8 * R.random())
            bx, by = x0 + dx * u, y0 + dy * u
            o.append((bx + nx * h + lean * h, by + ny * h))
            o.append((x0 + dx * (k + 1) / n_per, y0 + dy * (k + 1) / n_per))
    return o

def _leg(d, pts, ws, fill, R, claws=True):
    a = d.a
    a(f'<path d="{blade(pts, ws)}" fill="{fill}" stroke="#040406" stroke-width="4" stroke-linejoin="miter"/>')
    for i in range(len(pts) - 2):   # fur tufts at the joints
        x, y = pts[i + 1]
        a(f'<path d="{poly([(x - 20, y - 6), (x + 26, y - 4), (x + 4, y + 22)])}" fill="{fill}" stroke="#040406" stroke-width="2.5"/>')
    px, py = pts[-1]
    a(f'<path d="{poly([(px + 26, py - 30), (px - 30, py - 28), (px - 46, py - 6), (px - 40, py + 2), (px + 30, py + 2)])}" fill="#0b0b10" stroke="#040406" stroke-width="3.5"/>')
    if claws:
        for k in range(3):
            cx = px - 40 + k * 16
            a(f'<path d="M{cx},{py - 4} Q{cx - 16},{py - 2} {cx - 18},{py + 12} L{cx + 4},{py + 2} Z" fill="#d8dce4" stroke="#040406" stroke-width="2"/>')

def shuck(d, x, y, s, rim='rimCoolSoft', P=None):
    """Side view, facing left, ground at y=0 (about 950 long x 470 tall at s=1). Parts with prefix P:
    body (breath), tail, legFN/legFF/legBN/legBF, head, jaw, eyes, lid, smoke."""
    a = d.a; R = d.R
    def G(name, px=0, py=0): a(f'<g id="{P}_{name}" data-px="{px}" data-py="{py}">' if P else '<g>')
    a(f'<g transform="translate({f(x)},{f(y)}) scale({s})">')
    a('<ellipse cx="0" cy="4" rx="420" ry="26" fill="#000" opacity=".6" filter="url(#blur8)"/>')
    G('body', 0, -200); a(f'<g filter="url(#{rim})">')
    # far legs (darker, behind)
    G('legFF', -130, -250); _leg(d, [(-130, -250), (-118, -140), (-110, -40), (-130, 0)], [64, 42, 30, 26], 'url(#shuckFurFar)', R); a('</g>')
    G('legBF', 255, -255); _leg(d, [(255, -255), (205, -160), (290, -80), (268, 0)], [84, 52, 34, 28], 'url(#shuckFurFar)', R); a('</g>')
    # tail: thick, shaggy, sweeping down and back
    G('tail', 286, -300)
    tail = [(280, -318), (360, -300), (430, -250), (468, -170), (476, -120), (450, -150), (410, -210), (350, -262), (282, -282)]
    a(f'<path d="{poly(shaggy(tail, 2, 18, 0.5, R))}" fill="url(#shuckFur)" stroke="#040406" stroke-width="4" stroke-linejoin="miter"/>')
    a('</g>')
    # torso: barrel chest, raised hackles, shaggy belly
    top = [(-250, -300), (-200, -350), (-110, -392), (0, -372), (120, -360), (230, -340)]
    back = [(296, -290), (306, -210), (260, -150)]
    belly = [(120, -150), (0, -140), (-120, -150), (-200, -170)]
    front = [(-250, -220)]
    outline = shaggy(top, 3, 34, 0.7, R, closed=False) + shaggy(back + belly, 2, 22, 0.2, R, closed=False) + front
    a(f'<path d="{poly(outline)}" fill="url(#shuckFur)" stroke="#040406" stroke-width="5" stroke-linejoin="miter"/>')
    for k in range(16):   # angular fur tufts and rib shadows
        tx = -200 + k * 30 + R.uniform(-8, 8); ty = -330 + R.uniform(0, 150)
        a(f'<path d="M{f(tx)},{f(ty)} L{f(tx + 26)},{f(ty + 10)}" stroke="#2c3244" stroke-width="3" opacity=".6"/>')
    for k in range(4): a(f'<path d="M{-60 + k*44},{-300 + k*4} L{-40 + k*44},{-190}" stroke="#05060a" stroke-width="7" opacity=".55"/>')
    a('<path d="M-200,-352 L-110,-394 L0,-374 L120,-362 L230,-342" stroke="#8aa0d0" stroke-width="3" fill="none" opacity=".35"/>')
    a('</g>')   # end rim filter for torso; near legs + head get their own
    a(f'<g filter="url(#{rim})">')
    G('legBN', 225, -265); _leg(d, [(225, -265), (172, -158), (252, -78), (226, 0)], [98, 60, 38, 30], 'url(#shuckFur)', R); a('</g>')
    G('legFN', -172, -255); _leg(d, [(-172, -255), (-192, -140), (-200, -42), (-226, 0)], [78, 50, 36, 30], 'url(#shuckFur)', R); a('</g>')
    # neck + mane ruff
    neck = [(-200, -372), (-300, -350), (-330, -262), (-250, -196), (-170, -230)]
    a(f'<path d="{poly(shaggy(neck, 2, 30, -0.3, R))}" fill="url(#shuckFur)" stroke="#040406" stroke-width="4" stroke-linejoin="miter"/>')
    # head
    G('head', -270, -300)
    for sd, (ex, ey) in ((1, (-215, -425)), (0, (-232, -418))):   # ears laid back
        a(f'<path d="{poly([(-268, -360), (ex, ey), (-236, -346)])}" fill="{"#14161e" if sd else "#0b0b10"}" stroke="#040406" stroke-width="3.5"/>')
    a('<path d="M-262,-360 L-224,-410 L-244,-352" fill="#3a1014" opacity=".7"/>')
    G('smoke', -470, -280)
    for k in range(4): a(f'<ellipse cx="{-480 - k*26}" cy="{-286 - k*20}" rx="{18 + k*8}" ry="{10 + k*5}" fill="#8a96b8" opacity="{.22 - k*.04:.2f}" filter="url(#blur8)"/>')
    a('</g>')
    # maw interior (visible when the jaw drops)
    a('<path d="M-452,-252 L-292,-248 L-282,-226 L-300,-196 L-430,-200 Z" fill="url(#maw)" stroke="#040406" stroke-width="3"/>')
    # lower jaw with fangs (pivots at the hinge)
    G('jaw', -286, -246)
    a('<path d="M-286,-246 L-300,-214 L-440,-206 L-462,-222 L-452,-238 L-300,-236 Z" fill="#12131b" stroke="#040406" stroke-width="4" stroke-linejoin="miter"/>')
    for k in range(6):
        tx = -444 + k * 24; L = 22 if k in (0, 5) else 13
        a(f'<path d="M{tx - 5},-232 L{tx + 5},-232 L{tx},{-232 - L} Z" fill="#e6e2d4" stroke="#1a1410" stroke-width="1.5"/>')
    a('<path d="M-430,-214 C-436,-196 -432,-180 -428,-170" stroke="#c9d2e0" stroke-width="2" fill="none" opacity=".5"/>')   # drool
    a('</g>')
    # skull: long angular muzzle, heavy brow
    skull = [(-232, -340), (-262, -372), (-318, -372), (-372, -346), (-440, -316), (-472, -290), (-478, -262), (-452, -252), (-292, -248), (-262, -262), (-236, -296)]
    a(f'<path d="{poly(skull)}" fill="url(#shuckFur)" stroke="#040406" stroke-width="5" stroke-linejoin="miter"/>')
    for k in range(4): a(f'<path d="M{-380 - k*18},{-318 + k*6} l14,-6" stroke="#05060a" stroke-width="4" opacity=".8"/>')   # snarl wrinkles
    a('<path d="M-472,-290 L-486,-280 L-484,-262 L-470,-258 L-462,-276 Z" fill="#050507" stroke="#040406" stroke-width="2.5"/><circle cx="-476" cy="-272" r="3" fill="#2a2e3a"/>')   # nose
    for k in range(7):   # upper fangs
        tx = -456 + k * 24; L = 28 if k in (0, 5) else 14
        a(f'<path d="M{tx - 5},-252 L{tx + 5},-252 L{tx},{-252 + L} Z" fill="#efe9d6" stroke="#1a1410" stroke-width="1.5"/>')
    a('<path d="M-246,-336 L-300,-366 L-372,-340" stroke="#8aa0d0" stroke-width="3" fill="none" opacity=".4"/>')   # rim on the skull
    # the burning eye under a heavy brow (+ the far eye's glow)
    G('eyes', -340, -316)
    a('<g filter="url(#eyeGlow)"><path d="M-370,-318 L-342,-334 L-312,-322 L-336,-304 Z" fill="url(#shuckEye)"/><circle cx="-396" cy="-326" r="6" fill="#ff3020" opacity=".7"/></g>')
    a('<ellipse cx="-340" cy="-319" rx="3.5" ry="11" fill="#1a0000"/>')
    a('</g>')
    a('<path d="M-382,-326 L-338,-346 L-298,-334 L-312,-326 L-342,-336 Z" fill="#050507" stroke="#040406" stroke-width="2"/>')   # brow
    if P: a(f'<g id="{P}_lid" data-px="-340" data-py="-336" transform="translate(0,-336) scale(1,0.001) translate(0,336)"><path d="M-372,-336 L-310,-336 L-310,-304 L-338,-300 L-370,-316 Z" fill="#14161e" stroke="#040406" stroke-width="2.5"/></g>')
    a('</g>')   # head
    a('</g>')   # rim filter
    a('</g></g>')   # body, root

def rig(d, x, y, s, rim='rimCoolSoft', P='shuck'): shuck(d, x, y, s, rim, P)
