# CHARACTER: the Constable. A London "Peeler" of 1837: tall top hat, high collar, caped greatcoat,
# white gloves, truncheon and a brass bull's-eye lantern. Gaunt, hard, angular. House style = Jack.
import math
from lib import f, blade, poly

def lantern(d, x, y, s=1.0, glow=True):
    """Brass bull's-eye lantern hanging from its ring at (x,y); lens faces left."""
    a = d.a
    a(f'<g transform="translate({f(x)},{f(y)}) scale({s})">')
    if glow: a('<circle cx="-30" cy="96" r="420" fill="url(#lanternGlow)"/>')
    a('<path d="M-14,0 C-14,-26 14,-26 14,0" stroke="#040406" stroke-width="9" fill="none"/><path d="M-14,0 C-14,-26 14,-26 14,0" stroke="#c8963c" stroke-width="4" fill="none"/>')
    a(f'<path d="{poly([(-12, 4), (12, 4), (16, 22), (-16, 22)])}" fill="url(#brass)" stroke="#040406" stroke-width="3"/>')
    a(f'<path d="{poly([(-22, 22), (22, 22), (44, 62), (-44, 62)])}" fill="url(#brass)" stroke="#040406" stroke-width="4"/>')   # vented cone
    for k in range(4): a(f'<path d="M{-26 + k*17},{34} l-3,18" stroke="#2a1a06" stroke-width="4"/>')
    a('<rect x="-46" y="60" width="92" height="110" rx="6" fill="url(#brass)" stroke="#040406" stroke-width="4"/>')
    for yy in (78, 152): a(f'<rect x="-48" y="{yy}" width="96" height="9" fill="#6a4612" stroke="#040406" stroke-width="2"/>')
    a('<rect x="-50" y="166" width="100" height="14" rx="3" fill="#4a3008" stroke="#040406" stroke-width="3"/>')
    # the bull's-eye lens (facing out to the left)
    a('<ellipse cx="-40" cy="116" rx="22" ry="36" fill="#fff6d8" stroke="#040406" stroke-width="4"/><ellipse cx="-44" cy="112" rx="10" ry="18" fill="#ffffff"/>')
    a('<path d="M-30,80 L-30,152" stroke="#7a5216" stroke-width="5"/>')
    a('</g>')

def constable(d, x, y, s, rim='rimCoolR', P=None):
    """Knees-up, three-quarter view facing left, lantern raised up-left, truncheon ready. Origin = waist."""
    a = d.a
    def G(name, px=0, py=0): a(f'<g id="{P}_{name}" data-px="{px}" data-py="{py}">' if P else '<g>')
    a(f'<g transform="translate({f(x)},{f(y)}) scale({s})">'); G('body', 0, 0); a(f'<g filter="url(#{rim})">')
    G('skirt', 0, -40)
    # greatcoat skirts
    a(f'<path d="{poly([(-112, -40), (112, -40), (150, 420), (40, 440), (-10, 420), (-160, 440)])}" fill="url(#navy)" stroke="#040406" stroke-width="5" stroke-linejoin="miter"/>')
    for x0, x1 in ((-70, -120), (-20, -40), (40, 60), (90, 128)):
        a(f'<path d="M{x0},-10 L{x1},430" stroke="#05070c" stroke-width="6" opacity=".75"/><path d="M{x0+8},0 L{x1+10},420" stroke="#4a5670" stroke-width="2.5" opacity=".45"/>')
    a('<path d="M-6,-40 L-26,430" stroke="#040406" stroke-width="4"/>')   # coat opening
    a('</g>')
    G('armT', 70, -400)
    # truncheon arm (far side, behind the torso)
    sh, el, hd = (70, -400), (120, -250), (40, -170)
    a(f'<path d="{blade([sh, el, hd], [74, 58, 46])}" fill="#121828" stroke="#040406" stroke-width="5" stroke-linejoin="miter"/>')
    a('</g>')
    # torso: double-breasted tunic under the cape
    a(f'<path d="{poly([(-96, -430), (96, -430), (112, -40), (-112, -40)])}" fill="url(#navy)" stroke="#040406" stroke-width="5"/>')
    for k in range(5):
        for sx in (-44, 6): a(f'<circle cx="{sx}" cy="{-360 + k*64}" r="9" fill="#c8963c" stroke="#3a2608" stroke-width="3"/><circle cx="{sx-3}" cy="{-363 + k*64}" r="3" fill="#ffe6a8"/>')
    a(f'<path d="{poly([(-114, -70), (114, -70), (113, -30), (-113, -30)])}" fill="#0a0b10" stroke="#040406" stroke-width="4"/><rect x="-36" y="-74" width="44" height="48" rx="4" fill="none" stroke="#c8963c" stroke-width="6"/>')
    G('armT2', 70, -400)
    # truncheon in the gloved fist, angled up-left across the body
    a(f'<path d="{blade([(90, -110), (-60, -330)], [26, 30])}" fill="#2a1a10" stroke="#040406" stroke-width="4"/><path d="M84,-116 L-52,-318" stroke="#6a4a30" stroke-width="4" opacity=".7"/>')
    a(f'<path d="{poly([(18, -214), (64, -232), (82, -190), (60, -150), (20, -160)])}" fill="url(#glove)" stroke="#040406" stroke-width="4"/>')
    for k in range(3): a(f'<path d="M{30 + k*14},{-218 + k*4} L{36 + k*14},{-170 + k*2}" stroke="#7a746a" stroke-width="2.5"/>')
    a('</g>')
    G('armL', -70, -410)
    # lantern arm (near side), raised up-left
    sh, el, wr = (-70, -410), (-210, -520), (-300, -640)
    a(f'<path d="{blade([sh, el, wr], [84, 62, 48])}" fill="url(#navy)" stroke="#040406" stroke-width="5" stroke-linejoin="miter"/>')
    a(f'<path d="M{sh[0]},{sh[1]+30} L{el[0]},{el[1]+26} L{wr[0]+6},{wr[1]+22}" stroke="#ffc070" stroke-width="4" fill="none" opacity=".55"/>')   # lantern-lit underside
    a(f'<path d="{poly([(wr[0]-30, wr[1]+20), (wr[0]+24, wr[1]+30), (wr[0]+30, wr[1]-6), (wr[0]-20, wr[1]-20)])}" fill="#0a0d16" stroke="#040406" stroke-width="3"/>')   # cuff
    a(f'<path d="{poly([(wr[0]-34, wr[1]-12), (wr[0]+10, wr[1]-30), (wr[0]+6, wr[1]-70), (wr[0]-26, wr[1]-84), (wr[0]-48, wr[1]-50)])}" fill="url(#glove)" stroke="#040406" stroke-width="4"/>')
    G('lantern', wr[0] - 20, wr[1] - 62)
    if P: a(f'<circle id="{P}_lglow" cx="{wr[0]-60}" cy="{wr[1]+54}" r="330" fill="url(#lanternGlow)" opacity=".6"/>')
    lantern(d, wr[0] - 20, wr[1] - 62, 1.0, glow=False)
    a('</g></g>')
    # shoulder cape (capelet), jagged angular hem
    cape = [(-60, -500), (60, -500), (150, -440), (176, -300), (132, -318), (110, -270), (70, -300), (30, -262), (-10, -296), (-56, -262), (-96, -300), (-150, -330), (-170, -390)]
    a(f'<path d="{poly(cape)}" fill="url(#navy)" stroke="#040406" stroke-width="5" stroke-linejoin="miter"/>')
    for x0, x1 in ((-40, -96), (0, -10), (40, 70), (90, 132)): a(f'<path d="M{x0 * 0.5},-490 L{x1},-292" stroke="#05070c" stroke-width="5" opacity=".7"/>')
    a('<path d="M-60,-498 L60,-498 L150,-440" stroke="#5a6888" stroke-width="3" fill="none" opacity=".6"/>')
    # high stiff collar with brass number
    a(f'<path d="{poly([(-56, -500), (-50, -566), (48, -566), (58, -500)])}" fill="#0a0d16" stroke="#040406" stroke-width="4"/>')
    a('<text x="-14" y="-516" text-anchor="middle" font-family="Anton" font-size="30" fill="#c8963c" stroke="#3a2608" stroke-width="1">D·13</text>')
    G('head', 0, -520)
    # head: gaunt, angular, three-quarter left, lit from below by the lantern
    face = [(50, -676), (56, -600), (42, -548), (0, -522), (-30, -520), (-48, -540), (-52, -556), (-62, -568), (-60, -580), (-82, -598), (-62, -626), (-66, -642), (-58, -676)]
    a(f'<path d="{poly(face)}" fill="url(#skinLantern)" stroke="#040406" stroke-width="4.5" stroke-linejoin="miter"/>')
    fid = d.uid('cf'); a(f'<clipPath id="{fid}"><path d="{poly(face)}"/></clipPath><g clip-path="url(#{fid})">')
    a(f'<path d="{poly([(-8, -596), (36, -560), (40, -620)])}" fill="#1a1216" opacity=".55"/>')   # hollow cheek
    a('<path d="M-14,-598 L34,-568" stroke="#ffc58a" stroke-width="4" opacity=".55"/>')   # cheekbone catching the light
    a(f'<path d="{poly([(-70, -676), (60, -676), (60, -636), (-70, -630)])}" fill="#000" opacity=".45"/>')   # hat-brim shadow
    a('<rect x="-90" y="-690" width="160" height="180" filter="url(#grain)" opacity=".8"/></g>')
    # deep-set narrowed eye + heavy angular brow
    a(f'<path d="{poly([(-44, -624), (-20, -634), (-4, -626), (-22, -618)])}" fill="#e8dcc8" stroke="#040406" stroke-width="2.5"/><circle cx="-24" cy="-626" r="4.5" fill="#1a1410"/><circle cx="-26" cy="-628" r="1.6" fill="#ffd9a0"/>')
    a(f'<path d="{poly([(-62, -634), (-46, -646), (4, -648), (8, -638), (-44, -632)])}" fill="#2a2024" stroke="#040406" stroke-width="2.5"/>')
    a(f'<path d="{poly([(-70, -630), (-62, -636), (-58, -622)])}" fill="#2a2024"/>')   # far brow
    a('<path d="M-66,-598 L-58,-592 L-50,-596" stroke="#3a2420" stroke-width="3" fill="none"/>')   # nostril
    a('<path d="M-44,-584 L-14,-566 L4,-548" stroke="#3a2420" stroke-width="3" fill="none" opacity=".8"/>')   # nasolabial fold
    # moustache + grim mouth
    a(f'<path d="{poly([(-62, -572), (-36, -580), (-10, -574), (-18, -566), (-40, -568), (-58, -562)])}" fill="#3a3438" stroke="#040406" stroke-width="2.5"/>')
    a('<path d="M-54,-556 L-24,-552" stroke="#1a0e0e" stroke-width="4"/>')
    if P: a(f'<g id="{P}_mouth" data-px="-40" data-py="-556" transform="translate(0,-556) scale(1,0.001) translate(0,556)"><path d="M-58,-558 L-22,-554 L-28,-536 L-50,-538 Z" fill="#2a0808" stroke="#040406" stroke-width="2.5"/><path d="M-54,-556 L-26,-553" stroke="#e8dcc8" stroke-width="3"/></g>')
    # mutton-chop sideburn + ear
    a(f'<path d="{poly([(22, -650), (46, -662), (54, -600), (40, -550), (16, -562), (22, -600)])}" fill="#3a3438" stroke="#040406" stroke-width="3"/>')
    for k in range(5): a(f'<path d="M{26 + k*5},-646 L{22 + k*6},-566" stroke="#6a6266" stroke-width="1.8" opacity=".7"/>')
    a(f'<path d="{poly([(30, -640), (46, -646), (50, -616), (36, -604)])}" fill="#7a5448" stroke="#040406" stroke-width="3"/>')
    # top hat (tall, slightly tapered), brim with a hard curl
    a(f'<path d="{poly([(-64, -684), (-58, -876), (62, -884), (64, -684)])}" fill="#0b0c12" stroke="#040406" stroke-width="5"/>')
    a('<ellipse cx="2" cy="-880" rx="60" ry="10" fill="#1a1c26" stroke="#040406" stroke-width="4"/>')
    a(f'<path d="{poly([(-62, -720), (64, -722), (64, -694), (-63, -692)])}" fill="#1a1c26" stroke="#040406" stroke-width="3"/>')   # hat band
    a('<path d="M46,-870 L50,-700" stroke="#9cc4ff" stroke-width="5" opacity=".45"/><path d="M-50,-866 L-52,-700" stroke="#ffc070" stroke-width="3" opacity=".25"/>')
    a(f'<path d="{poly([(-110, -672), (-96, -690), (96, -692), (112, -676), (100, -666), (-96, -664)])}" fill="#0b0c12" stroke="#040406" stroke-width="4" stroke-linejoin="miter"/>')
    a('<path d="M-104,-670 L100,-668" stroke="#ffc070" stroke-width="3" opacity=".5"/>')   # brim underside lit by the lantern
    if P:   # eyelid over the near eye + an open-mouth shout shape
        a(f'<g id="{P}_lid" data-px="-24" data-py="-636" transform="translate(0,-636) scale(1,0.001) translate(0,636)"><path d="M-48,-636 L0,-640 L2,-622 L-46,-618 Z" fill="#8a6050" stroke="#040406" stroke-width="2.5"/></g>')
    a('</g>')
    a('</g></g></g>')


def rig(d, x, y, s, rim='rimCoolR', P='cst'):
    """Animatable Constable. Parts: body, skirt, armT/armT2 (truncheon), armL (lantern arm), lantern (swing), lglow, head, lid, mouth."""
    constable(d, x, y, s, rim, P)
