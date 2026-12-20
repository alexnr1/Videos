# SAMARA (the girl from the well) and GRANDMA, in the Midnight Breach house style: flat shapes, near-black outlines,
# cold rim light. Rigs follow plains_cast: origin at the hip, feet at y=+400, head centre about y=-470, facing LEFT.
#   stand(): SM_body, SM_legL/legR, SM_armL/armR, SM_head > SM_hair, SM_eye (one eye through the hair, opacity 0 by default)
#   crawl(): origin on the floor under her chest. SC_body, SC_armN/armF (near/far, pivot at the shoulder),
#            SC_legN/legF (pivot at the hip), SC_head > SC_hair, SC_eye
#   grandma(): GM_body, GM_armL (holds the tape box GM_tape) / GM_armR, GM_head > GM_glint
import math
from lib import f, blade, poly

OL = '#040406'
DEFS = '''
<linearGradient id="smDress" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e8ecef"/><stop offset=".55" stop-color="#a9b2b8"/><stop offset="1" stop-color="#4a5258"/></linearGradient>
<linearGradient id="smDirt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3a2a" stop-opacity="0"/><stop offset="1" stop-color="#3a3a2a" stop-opacity=".7"/></linearGradient>
<linearGradient id="smSkin" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#dfe6ea"/><stop offset=".6" stop-color="#9aa6ae"/><stop offset="1" stop-color="#4a545c"/></linearGradient>
<linearGradient id="smHair" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16181e"/><stop offset=".7" stop-color="#08090c"/><stop offset="1" stop-color="#020203"/></linearGradient>
<linearGradient id="gmCard" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8a6a8e"/><stop offset=".55" stop-color="#5a3e5e"/><stop offset="1" stop-color="#22142a"/></linearGradient>
<linearGradient id="gmGown" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d8cbb4"/><stop offset=".55" stop-color="#9a8c76"/><stop offset="1" stop-color="#3a3228"/></linearGradient>
<radialGradient id="gmSkin" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="#f6d8bc"/><stop offset=".6" stop-color="#dcb08c"/><stop offset="1" stop-color="#9a6e50"/></radialGradient>
'''

def _G(a, P, name, px, py): a(f'<g id="{P}_{name}" data-px="{f(px)}" data-py="{f(py)}">')

def _hand(a, x, y, ang, s=1.0, col='url(#smSkin)'):
    """long thin fingers spread toward angle ang (degrees, 90 = down)."""
    r = math.radians(ang)
    a(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(20 * s)}" ry="{f(16 * s)}" fill="{col}" stroke="{OL}" stroke-width="4" transform="rotate({f(ang - 90)} {f(x)} {f(y)})"/>')
    for k in (-2, -1, 0, 1, 2):
        aa = r + k * 0.22; L = (52 - abs(k) * 7) * s
        ex, ey = x + math.cos(aa) * L, y + math.sin(aa) * L
        a(f'<path d="M{f(x + math.cos(aa) * 12 * s)},{f(y + math.sin(aa) * 12 * s)} Q{f((x + ex) / 2 + math.cos(aa + 1.2) * 5)},{f((y + ey) / 2 + math.sin(aa + 1.2) * 5)} {f(ex)},{f(ey)}" stroke="{OL}" stroke-width="{f(11 * s)}" stroke-linecap="round" fill="none"/>'
          f'<path d="M{f(x + math.cos(aa) * 12 * s)},{f(y + math.sin(aa) * 12 * s)} Q{f((x + ex) / 2 + math.cos(aa + 1.2) * 5)},{f((y + ey) / 2 + math.sin(aa + 1.2) * 5)} {f(ex)},{f(ey)}" stroke="#b8c2c8" stroke-width="{f(5.5 * s)}" stroke-linecap="round" fill="none"/>')

def _hair_head(a, P, cx, cy, R, drop, wet=True, eye_dx=-20):
    """a face hidden behind long black hair that falls `drop` px below the crown; one eye can peek through."""
    rnd = [0.9, 1.1, 0.95, 1.05, 1.0, 0.92, 1.08, 0.97, 1.03, 0.94, 1.06]
    a(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(R * 0.86)}" ry="{R}" fill="url(#smSkin)" stroke="{OL}" stroke-width="5"/>')
    a(f'<g id="{P}_eye" opacity="0"><ellipse cx="{f(cx + eye_dx)}" cy="{f(cy + 6)}" rx="17" ry="11" fill="#eef2f0" stroke="{OL}" stroke-width="3"/>'
      f'<circle cx="{f(cx + eye_dx - 2)}" cy="{f(cy + 6)}" r="6" fill="#0a0a0a"/><path d="M{f(cx + eye_dx - 22)},{f(cy - 6)} Q{f(cx + eye_dx)},{f(cy - 14)} {f(cx + eye_dx + 22)},{f(cy - 4)}" stroke="#2a3238" stroke-width="5" fill="none"/></g>')
    _G(a, P, 'hair', cx, cy - R)
    # back mass: round crown, then a long ragged curtain (the gap at eye_dx shows the eye)
    zz = ' '.join(f'L{f(cx + R * 1.12 - k * (2.24 * R / 9))},{f(cy + drop * (0.92 + 0.08 * ((k * 7) % 3) / 2))}' for k in range(10))
    a(f'<path d="M{f(cx - R * 0.98)},{f(cy - R * 0.1)} C{f(cx - R * 1.08)},{f(cy - R * 1.32)} {f(cx + R * 1.08)},{f(cy - R * 1.32)} {f(cx + R * 0.98)},{f(cy - R * 0.1)} '
      f'C{f(cx + R * 1.06)},{f(cy + drop * 0.4)} {f(cx + R * 1.14)},{f(cy + drop * 0.7)} {f(cx + R * 1.12)},{f(cy + drop * 0.9)} {zz} '
      f'C{f(cx - R * 1.14)},{f(cy + drop * 0.7)} {f(cx - R * 1.06)},{f(cy + drop * 0.4)} {f(cx - R * 0.98)},{f(cy - R * 0.1)} Z" fill="url(#smHair)" stroke="{OL}" stroke-width="5"/>')
    n = 11
    for i in range(n):
        x0 = cx - R * 0.95 + i * (1.9 * R / (n - 1))
        if abs(x0 - (cx + eye_dx)) < R * 0.16: continue
        L = drop * rnd[i]; w = R * 0.26; ty = cy - R * 1.02 * math.sqrt(max(0.05, 1 - ((x0 - cx) / (1.08 * R)) ** 2)) + 8
        a(f'<path d="M{f(x0 - w / 2)},{f(ty)} C{f(x0 - w)},{f(cy + L * 0.3)} {f(x0 + w * 0.4)},{f(cy + L * 0.6)} {f(x0 - w * 0.1)},{f(cy + L)} '
          f'L{f(x0 + w * 0.5)},{f(cy + L * 0.92)} C{f(x0 + w)},{f(cy + L * 0.5)} {f(x0 + w * 0.2)},{f(cy + L * 0.2)} {f(x0 + w / 2)},{f(ty)} Z" fill="#0b0c10" stroke="{OL}" stroke-width="3"/>')
        if wet and i % 3 == 1: a(f'<path d="M{f(x0)},{f(cy - R * 0.4)} L{f(x0 - 2)},{f(cy + L * 0.5)}" stroke="#5a6a7a" stroke-width="3" opacity=".55"/>')
    a(f'<path d="M{f(cx - R * 0.7)},{f(cy - R * 0.95)} C{f(cx - R * 0.2)},{f(cy - R * 1.15)} {f(cx + R * 0.3)},{f(cy - R * 1.15)} {f(cx + R * 0.7)},{f(cy - R * 0.95)}" stroke="#4a5868" stroke-width="5" fill="none" opacity=".6"/>')
    a('</g>')

def stand(d, x, y, s, P='SM', rim='rimCoolR', flip=False):
    a = d.a; sx = -s if flip else s
    a(f'<g id="{P}" transform="translate({f(x)},{f(y)}) scale({f(sx)},{f(s)})"><g id="{P}_body" data-px="0" data-py="0"><g filter="url(#{rim})">')
    a('<ellipse cx="0" cy="404" rx="120" ry="18" fill="#000" opacity=".35"/>')
    for nm, hx in (('legR', 24), ('legL', -24)):   # bare feet under the hem
        _G(a, P, nm, hx, 300)
        a(f'<path d="{blade([(hx, 300), (hx - 4, 392)], [34, 28])}" fill="url(#smSkin)" stroke="{OL}" stroke-width="4"/>')
        a(f'<path d="M{hx + 14},{386} L{hx - 30},{384} L{hx - 40},{398} L{hx + 16},{402} Z" fill="url(#smSkin)" stroke="{OL}" stroke-width="4"/>')
        a('</g>')
    _arm(a, P, 'armR', 56, -330)
    # nightgown: narrow shoulders, long straight fall, torn dirty hem
    hem = [(-96, 330), (-70, 346), (-48, 326), (-20, 352), (8, 330), (36, 350), (62, 328), (96, 342)]
    a(f'<path d="{poly([(-64, -350), (64, -350), (80, -100), (96, 342)] + hem[::-1][1:])}" fill="url(#smDress)" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="{poly([(-80, 100), (86, 100), (96, 342)] + hem[::-1][1:])}" fill="url(#smDirt)"/>')
    for (x0, y0, x1, y1) in ((-30, -330, -50, 330), (20, -320, 30, 340), (60, -200, 80, 320), (-60, -150, -84, 300)):
        a(f'<path d="M{x0},{y0} L{x1},{y1}" stroke="#3a4248" stroke-width="4" opacity=".45"/>')
    for dx in (-40, 10, 54): a(f'<path d="M{dx},350 l0,{18 + dx % 7}" stroke="#7a8a96" stroke-width="5" stroke-linecap="round" opacity=".7"/>')   # drips
    _arm(a, P, 'armL', -56, -330)
    _G(a, P, 'head', 0, -380)
    a('<path d="M-22,-380 L22,-380 L18,-350 L-18,-350 Z" fill="url(#smSkin)" stroke="#040406" stroke-width="4"/>')
    _hair_head(a, P, -6, -462, 70, 250)
    a('</g>')
    a('</g></g></g>')

def _arm(a, P, name, sx, sy, el=(-6, 190), hd=(-10, 380), ang=95):
    _G(a, P, name, sx, sy)
    e = (sx + el[0], sy + el[1]); h = (sx + hd[0], sy + hd[1])
    a(f'<path d="{blade([(sx, sy), e, h], [40, 24, 20])}" fill="url(#smSkin)" stroke="{OL}" stroke-width="4"/>')
    a(f'<path d="{blade([(sx, sy), (sx + el[0] * 0.3, sy + el[1] * 0.3)], [48, 40])}" fill="url(#smDress)" stroke="{OL}" stroke-width="4"/>')   # sleeve
    _hand(a, h[0], h[1], ang)
    a('</g>')

def crawl(d, x, y, s, P='SC', rim='rimCoolR', flip=False):
    """on hands and knees, head hanging low, hair dragging on the floor. Faces LEFT; origin on the floor under the chest."""
    a = d.a; sx = -s if flip else s
    a(f'<g id="{P}" transform="translate({f(x)},{f(y)}) scale({f(sx)},{f(s)})"><g id="{P}_body" data-px="0" data-py="0"><g filter="url(#{rim})">')
    a('<ellipse cx="60" cy="4" rx="320" ry="20" fill="#000" opacity=".4"/>')
    SH, HP = (-110, -200), (190, -215)
    def leg(nm, dx, col):
        _G(a, P, nm, HP[0] + dx, HP[1])
        k, ft = (HP[0] + 20 + dx, -14), (HP[0] + 200 + dx, -12)
        a(f'<path d="{blade([(HP[0] + dx, HP[1]), k, ft], [74, 46, 30])}" fill="{col}" stroke="{OL}" stroke-width="4"/>')
        a(f'<path d="M{f(ft[0] - 8)},{f(ft[1] - 16)} L{f(ft[0] + 46)},{f(ft[1] - 30)} L{f(ft[0] + 50)},{f(ft[1] - 8)} L{f(ft[0] - 4)},{f(ft[1] + 6)} Z" fill="{col}" stroke="{OL}" stroke-width="4"/>')
        a('</g>')
    def arm(nm, dx, col):
        _G(a, P, nm, SH[0] + dx, SH[1])
        e, h = (SH[0] - 20 + dx, -96), (SH[0] - 110 + dx, -22)
        a(f'<path d="{blade([(SH[0] + dx, SH[1]), e, h], [40, 26, 22])}" fill="{col}" stroke="{OL}" stroke-width="4"/>')
        _hand(a, h[0], h[1], 175, 1.0, col)
        a('</g>')
    arm('armF', 40, '#7a868e'); leg('legF', 26, '#7a868e')
    # gown: a tapered back from shoulders to hips, the skirt pooled behind the knees
    a(f'<path d="M{SH[0] - 40},{SH[1] + 40} C{SH[0] - 20},{SH[1] - 50} {HP[0] - 60},{HP[1] - 70} {HP[0] + 40},{HP[1] - 40} '
      f'C{HP[0] + 110},{HP[1] - 10} {HP[0] + 150},{HP[1] + 110} {HP[0] + 170},{-24} L{HP[0] + 120},{-12} L{HP[0] + 70},{-30} L{HP[0] + 20},{-10} L{HP[0] - 30},{-40} '
      f'C{HP[0] - 80},{HP[1] + 110} {SH[0] + 60},{SH[1] + 90} {SH[0] - 40},{SH[1] + 40} Z" fill="url(#smDress)" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M{HP[0] - 30},{HP[1] + 30} C{HP[0] + 20},{HP[1] + 80} {HP[0] + 80},{HP[1] + 140} {HP[0] + 120},{-20}" stroke="#3a4248" stroke-width="5" fill="none" opacity=".5"/>')
    a(f'<path d="M{SH[0] + 20},{SH[1] + 10} C{SH[0] + 100},{SH[1] - 40} {HP[0] - 80},{HP[1] - 40} {HP[0]},{HP[1] - 20}" stroke="#ffffff" stroke-width="4" fill="none" opacity=".35"/>')
    leg('legN', 0, 'url(#smDress)')
    _G(a, P, 'head', SH[0], SH[1])
    a(f'<path d="{blade([(SH[0], SH[1]), (SH[0] - 50, SH[1] + 30)], [40, 34])}" fill="url(#smSkin)" stroke="{OL}" stroke-width="4"/>')
    _hair_head(a, P, SH[0] - 90, SH[1] + 34, 58, 150, eye_dx=-22)
    a('</g>')
    arm('armN', 0, 'url(#smSkin)')
    a('</g></g></g>')

def grandma(d, x, y, s, P='GM', rim='rimWarmSoft', flip=False):
    """Grandma: grey bun, round glasses, lilac cardigan over a long nightgown. Holds the tape box in GM_armL."""
    a = d.a; sx = -s if flip else s
    a(f'<g id="{P}" transform="translate({f(x)},{f(y)}) scale({f(sx)},{f(s)})"><g id="{P}_body" data-px="0" data-py="0"><g filter="url(#{rim})">')
    a('<ellipse cx="0" cy="404" rx="130" ry="18" fill="#000" opacity=".35"/>')
    _G(a, P, 'legL', -30, 300); a('<path d="M-60,384 L0,384 L4,402 L-70,402 Z" fill="#5a3a4a" stroke="#040406" stroke-width="4"/>'); a('</g>')
    _G(a, P, 'legR', 30, 300); a('<path d="M10,384 L70,384 L74,402 L0,402 Z" fill="#5a3a4a" stroke="#040406" stroke-width="4"/>'); a('</g>')
    _G(a, P, 'armR', 78, -330)
    a(f'<path d="{blade([(78, -330), (90, -160), (70, -10)], [56, 46, 40])}" fill="url(#gmCard)" stroke="{OL}" stroke-width="5"/>')
    a(f'<circle cx="70" cy="10" r="24" fill="url(#gmSkin)" stroke="{OL}" stroke-width="4"/>')
    a('</g>')
    a(f'<path d="{poly([(-70, -100), (70, -100), (110, 390), (-110, 390)])}" fill="url(#gmGown)" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="{poly([(-92, -360), (92, -360), (110, -100), (104, 120), (-104, 120), (-110, -100)])}" fill="url(#gmCard)" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M-10,-350 L-26,120 M10,-350 L26,120" stroke="#2a1630" stroke-width="5"/>')
    for k in range(5): a(f'<circle cx="-34" cy="{-300 + k * 80}" r="7" fill="#e8dcc8" stroke="#040406" stroke-width="2"/>')
    for x0 in (-80, 60): a(f'<path d="M{x0},40 L{x0 + 30},40 L{x0 + 30},100 L{x0},100 Z" fill="#4a2e4e" stroke="#040406" stroke-width="3" opacity=".8"/>')
    _G(a, P, 'head', 0, -380)
    a('<path d="M-26,-382 L26,-382 L22,-350 L-22,-350 Z" fill="url(#gmSkin)" stroke="#040406" stroke-width="4"/>')
    a(f'<circle cx="0" cy="-470" r="96" fill="url(#gmSkin)" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M-100,-470 C-110,-560 -40,-590 0,-588 C50,-590 112,-560 100,-470 C88,-520 40,-540 0,-536 C-40,-540 -86,-520 -100,-470 Z" fill="#c8c8cc" stroke="{OL}" stroke-width="5"/>')
    a(f'<circle cx="10" cy="-596" r="40" fill="#c8c8cc" stroke="{OL}" stroke-width="5"/><path d="M-14,-610 C0,-624 24,-620 36,-600" stroke="#8a8a92" stroke-width="4" fill="none"/>')
    for ex in (-44, 30):   # glasses + calm, half-closed eyes
        a(f'<circle cx="{ex}" cy="-470" r="30" fill="#cfe0ff" fill-opacity=".18" stroke="#2a2a30" stroke-width="5"/>')
        a(f'<path d="M{ex - 14},-470 Q{ex},-462 {ex + 14},-470" stroke="#1a1010" stroke-width="5" fill="none" stroke-linecap="round"/>')
        a(f'<path d="M{ex - 16},-500 L{ex + 14},-504" stroke="#8a8a92" stroke-width="5" stroke-linecap="round"/>')
    a(f'<g id="{P}_glint" opacity="0"><path d="M-60,-486 L-40,-498 M16,-486 L36,-498" stroke="#fff" stroke-width="6" stroke-linecap="round"/></g>')
    a('<path d="M-14,-470 L-8,-430 L-20,-428" stroke="#9a6e50" stroke-width="4" fill="none"/>')
    a(f'<path id="{P}_smile" d="M-30,-410 Q-8,-396 16,-412" stroke="#5a2a2a" stroke-width="5" fill="none" stroke-linecap="round"/>')
    a('<path d="M-60,-420 l-10,8 M50,-420 l10,8 M-64,-446 l-12,-2 M56,-446 l12,-2" stroke="#9a6e50" stroke-width="3" opacity=".7"/>')
    a('</g>')
    _G(a, P, 'armL', -78, -330)
    a(f'<path d="{blade([(-78, -330), (-110, -170), (-40, -110)], [56, 46, 40])}" fill="url(#gmCard)" stroke="{OL}" stroke-width="5"/>')
    a(f'<g id="{P}_tape">{vhs(-40, -150, 1.0, box=True)}</g>')
    a(f'<circle cx="-40" cy="-108" r="24" fill="url(#gmSkin)" stroke="{OL}" stroke-width="4"/>')
    a('</g>')
    a('</g></g></g>')

def vhs(cx, cy, s=1.0, box=False, label=None, broken=False):
    """a VHS tape (or its sleeve) centred at (cx, cy), 190 x 110 at s=1."""
    w, h = 190 * s, 110 * s; x0, y0 = cx - w / 2, cy - h / 2
    if box:
        return (f'<rect x="{f(x0 - 6 * s)}" y="{f(y0 - 8 * s)}" width="{f(w + 12 * s)}" height="{f(h + 16 * s)}" rx="{f(6 * s)}" fill="#e8e2d0" stroke="{OL}" stroke-width="5"/>'
                f'<rect x="{f(x0 + 10 * s)}" y="{f(y0 + 8 * s)}" width="{f(w - 20 * s)}" height="{f(h - 16 * s)}" fill="#1a1a1e" stroke="{OL}" stroke-width="3"/>'
                f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(26 * s)}" fill="none" stroke="#e8e8f0" stroke-width="{f(7 * s)}"/>')
    o = (f'<rect x="{f(x0)}" y="{f(y0)}" width="{f(w)}" height="{f(h)}" rx="{f(6 * s)}" fill="#141418" stroke="{OL}" stroke-width="5"/>'
         f'<rect x="{f(x0 + 30 * s)}" y="{f(y0 + 10 * s)}" width="{f(w - 60 * s)}" height="{f(36 * s)}" fill="#e8e2d0" stroke="{OL}" stroke-width="3"/>'
         f'<rect x="{f(cx - 52 * s)}" y="{f(cy + 6 * s)}" width="{f(104 * s)}" height="{f(30 * s)}" rx="{f(4 * s)}" fill="#2a2a30" stroke="{OL}" stroke-width="3"/>'
         f'<circle cx="{f(cx - 30 * s)}" cy="{f(cy + 21 * s)}" r="{f(11 * s)}" fill="#0a0a0c"/><circle cx="{f(cx + 30 * s)}" cy="{f(cy + 21 * s)}" r="{f(11 * s)}" fill="#0a0a0c"/>')
    if label: o += f'<text x="{f(cx)}" y="{f(y0 + 36 * s)}" text-anchor="middle" font-family="Anton" font-size="{f(24 * s)}" fill="#1a1a1a">{label}</text>'
    if broken: o += (f'<path d="M{f(cx - 8 * s)},{f(y0 - 4)} L{f(cx + 6 * s)},{f(cy)} L{f(cx - 6 * s)},{f(y0 + h + 4)}" stroke="#000" stroke-width="{f(10 * s)}" fill="none"/>'
                     f'<path d="M{f(cx)},{f(y0 + h)} C{f(cx - 40 * s)},{f(y0 + h + 60 * s)} {f(cx + 50 * s)},{f(y0 + h + 40 * s)} {f(cx + 20 * s)},{f(y0 + h + 90 * s)}" stroke="#3a2a1a" stroke-width="{f(5 * s)}" fill="none"/>')
    return o
