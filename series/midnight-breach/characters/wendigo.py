# The Wendigo (Midnight Breach): a gaunt, impossibly tall winter thing with a deer-skull head and antlers.
# Rig origin = between the feet (y=0); skull top ~ -1520, antler tips ~ -1850. Parts: WG_body, WG_legL/R, WG_armL/R
# (+ WG_foreL/R), WG_head (+ WG_jaw, WG_eyes, WG_ant). Also the stretched "grandma" shadow with antlers.
import math
from lib import f, blade, poly
OL = '#040406'

DEFS = ('<linearGradient id="wgSkin" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3c4046"/><stop offset=".45" stop-color="#8a9094"/><stop offset="1" stop-color="#2a2c30"/></linearGradient>'
        '<linearGradient id="wgLimb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2a2a2e"/><stop offset=".5" stop-color="#5e6064"/><stop offset="1" stop-color="#1c1c20"/></linearGradient>'
        '<linearGradient id="wgFur" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2a1e"/><stop offset="1" stop-color="#120a06"/></linearGradient>'
        '<linearGradient id="wgBone" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f2ead8"/><stop offset=".6" stop-color="#c8bca0"/><stop offset="1" stop-color="#7a6e58"/></linearGradient>'
        '<linearGradient id="wgAnt" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#5a4a38"/><stop offset="1" stop-color="#c8b89a"/></linearGradient>'
        '<radialGradient id="wgEye" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff8e0"/><stop offset=".25" stop-color="#ffd27a"/><stop offset=".6" stop-color="#ff6a1a" stop-opacity=".6"/><stop offset="1" stop-color="#ff3a0a" stop-opacity="0"/></radialGradient>')

def _G(a, P, name, px, py): a(f'<g id="{P}_{name}" data-px="{f(px)}" data-py="{f(py)}">')

def _antler(a, s):
    """one antler, s = -1 left / +1 right, base at (s*46, -1490)."""
    pts = [(s * 46, -1490), (s * 120, -1580), (s * 170, -1660), (s * 250, -1740), (s * 330, -1840)]
    a(f'<path d="{blade(pts, [26, 22, 18, 13, 6])}" fill="url(#wgAnt)" stroke="{OL}" stroke-width="5"/>')
    for (bx, by, ex, ey, w) in [(120, -1580, 90, -1700, 12), (170, -1660, 150, -1800, 11), (250, -1740, 250, -1860, 9),
                                (250, -1740, 360, -1730, 8), (170, -1660, 280, -1640, 9), (120, -1580, 210, -1540, 8)]:
        mx, my = (bx + ex) / 2 + 10, (by + ey) / 2
        a(f'<path d="M{f(s * bx)},{by} Q{f(s * mx)},{f(my)} {f(s * ex)},{ey}" stroke="{OL}" stroke-width="{w + 9}" stroke-linecap="round" fill="none"/>'
          f'<path d="M{f(s * bx)},{by} Q{f(s * mx)},{f(my)} {f(s * ex)},{ey}" stroke="#b8a888" stroke-width="{w}" stroke-linecap="round" fill="none"/>')
    for k in range(5):   # bark ridges + a few tatters of hanging velvet
        y = -1520 - k * 60; a(f'<path d="M{f(s * (70 + k * 50))},{y} l{f(s * 14)},-8" stroke="#3a2e22" stroke-width="3"/>')
    a(f'<path d="M{f(s * 160)},-1650 C{f(s * 170)},-1600 {f(s * 150)},-1570 {f(s * 166)},-1530" stroke="#3a1e14" stroke-width="5" fill="none" opacity=".8"/>')

def wendigo(d, x, y, s, P='WG', rim='rimCoolR'):
    a = d.a
    a(f'<g id="{P}" transform="translate({f(x)},{f(y)}) scale({f(s)})"><g id="{P}_body" data-px="0" data-py="-760"><g filter="url(#{rim})">')
    a('<ellipse cx="0" cy="6" rx="240" ry="26" fill="#000" opacity=".4"/>')
    # legs: long, backward-bending (digitigrade), split hooves
    for n, sd in (('legL', -1), ('legR', 1)):
        _G(a, P, n, sd * 60, -770)
        a(f'<path d="{blade([(sd * 60, -770), (sd * 96, -560), (sd * 70, -390), (sd * 30, -200), (sd * 56, -40)], [64, 50, 34, 24, 22])}" fill="url(#wgLimb)" stroke="{OL}" stroke-width="6"/>')
        a(f'<path d="M{sd * 90},-600 C{sd * 104},-520 {sd * 96},-450 {sd * 76},-400" stroke="#9a9ea2" stroke-width="4" fill="none" opacity=".5"/>')
        a(f'<path d="M{sd * 26},-40 L{sd * 90},-40 L{sd * 104},0 L{sd * 60},2 L{sd * 56},-18 L{sd * 50},2 L{sd * 12},0 Z" fill="#141210" stroke="{OL}" stroke-width="5"/>')
        a('</g>')
    # torso: pelvis, starved waist, ribcage, fur mantle
    a(f'<path d="M-104,-790 C-116,-836 -64,-850 -40,-812 L40,-812 C64,-850 116,-836 104,-790 C84,-742 40,-722 0,-718 C-40,-722 -84,-742 -104,-790 Z" fill="url(#wgSkin)" stroke="{OL}" stroke-width="6"/>')
    a('<path d="M-60,-800 C-40,-780 -20,-770 0,-768 C20,-770 40,-780 60,-800" stroke="#23252a" stroke-width="5" fill="none"/>')
    a(f'<path d="M-90,-760 L-70,-650 L-50,-720 L-30,-630 L-10,-710 L12,-620 L30,-706 L52,-640 L70,-724 L92,-670 L96,-770 Z" fill="url(#wgFur)" stroke="{OL}" stroke-width="5"/>')
    a(f'<path d="M-70,-800 C-52,-900 -60,-960 -110,-1040 C-150,-1130 -160,-1220 -150,-1260 L150,-1260 C160,-1220 150,-1130 110,-1040 C60,-960 52,-900 70,-800 Z" fill="url(#wgSkin)" stroke="{OL}" stroke-width="6"/>')
    for k in range(6):   # ribs
        yy = -1210 + k * 34; wv = 128 - k * 8
        for sd in (-1, 1): a(f'<path d="M{sd * 12},{yy} C{sd * wv * .5},{yy - 10} {sd * wv},{yy + 6} {sd * (wv + 6)},{yy + 30}" stroke="#23252a" stroke-width="7" fill="none" stroke-linecap="round"/>'
                             f'<path d="M{sd * 14},{yy - 7} C{sd * wv * .5},{yy - 17} {sd * wv},{yy - 1} {sd * (wv + 2)},{yy + 20}" stroke="#b4b8ba" stroke-width="3" fill="none" opacity=".55"/>')
    a('<path d="M0,-1240 L0,-990" stroke="#23252a" stroke-width="6"/><path d="M-40,-960 C-30,-900 -34,-860 -40,-820 M40,-960 C30,-900 34,-860 40,-820" stroke="#23252a" stroke-width="4" fill="none"/>')
    a('<path d="M-30,-880 L-20,-900 M24,-870 L34,-892 M-60,-1040 l-10,26" stroke="#6a1a14" stroke-width="4" opacity=".7"/>')   # old scars
    R = d.R
    fur = 'M-210,-1220 '
    for k in range(17):
        xx = -210 + k * 26; fur += f'L{f(xx + 6)},{f(-1150 - R.uniform(0, 60))} L{f(xx + 13)},{f(-1200 - R.uniform(0, 20))} '
    fur += 'L230,-1220 C200,-1300 120,-1330 0,-1334 C-120,-1330 -200,-1300 -210,-1220 Z'
    a(f'<path d="{fur}" fill="url(#wgFur)" stroke="{OL}" stroke-width="6"/>')
    for k in range(10): a(f'<path d="M{-170 + k * 36},-1300 l{R.uniform(-8, 8):.0f},{R.uniform(40, 90):.0f}" stroke="#5a4430" stroke-width="3" opacity=".7"/>')
    # arms: shoulder -> elbow -> wrist, hands with long claws reaching past the knees
    for n, sd in (('L', -1), ('R', 1)):
        _G(a, P, 'arm' + n, sd * 160, -1250)
        a(f'<path d="{blade([(sd * 160, -1250), (sd * 200, -1080), (sd * 214, -900)], [58, 40, 34])}" fill="url(#wgLimb)" stroke="{OL}" stroke-width="6"/>')
        a(f'<circle cx="{sd * 214}" cy="-900" r="24" fill="#4a4c50" stroke="{OL}" stroke-width="5"/>')
        _G(a, P, 'fore' + n, sd * 214, -900)
        a(f'<path d="{blade([(sd * 214, -900), (sd * 222, -720), (sd * 212, -560)], [34, 28, 26])}" fill="url(#wgLimb)" stroke="{OL}" stroke-width="6"/>')
        a(f'<path d="M{sd * 190},-570 C{sd * 180},-530 {sd * 236},-520 {sd * 240},-560 Z" fill="#3a3c40" stroke="{OL}" stroke-width="5"/>')
        for j, (dx, L, ang) in enumerate([(-26, 150, 100), (-8, 190, 92), (10, 200, 84), (26, 170, 76), (34, 90, 40)]):
            r = math.radians(ang if sd > 0 else 180 - ang); bx, by = sd * 212 + sd * dx, -548
            ex, ey = bx + math.cos(r) * L, by + math.sin(r) * L; mx, my = (bx + ex) / 2 + sd * 10, (by + ey) / 2
            a(f'<path d="M{f(bx)},{by} Q{f(mx)},{f(my)} {f(ex)},{f(ey)}" stroke="{OL}" stroke-width="20" stroke-linecap="round" fill="none"/>'
              f'<path d="M{f(bx)},{by} Q{f(mx)},{f(my)} {f(ex)},{f(ey)}" stroke="#4e5054" stroke-width="11" stroke-linecap="round" fill="none"/>')
            a(f'<path d="M{f(ex - 6)},{f(ey - 8)} L{f(ex + sd * 4)},{f(ey + 34)} L{f(ex + 8)},{f(ey - 4)} Z" fill="#e8e0cc" stroke="{OL}" stroke-width="3"/>')
        a('</g></g>')
    # neck + head: a deer skull, sockets, glowing eyes, hinged jaw, antlers
    a('<path d="M-30,-1320 C-34,-1290 -30,-1270 -44,-1250 L44,-1250 C30,-1270 34,-1290 30,-1320 Z" fill="#3a3c40" stroke="#040406" stroke-width="5"/>')
    _G(a, P, 'head', 0, -1330)
    a(f'<g id="{P}_ant">'); _antler(a, -1); _antler(a, 1); a('</g>')
    _G(a, P, 'jaw', 0, -1370)
    a(f'<path d="M-50,-1380 C-56,-1320 -40,-1240 -20,-1200 L20,-1200 C40,-1240 56,-1320 50,-1380 Z" fill="url(#wgBone)" stroke="{OL}" stroke-width="6"/>')
    for k in range(5): a(f'<path d="M{-22 + k * 11},-1232 l4,-22 l4,22" fill="#e8e0cc" stroke="{OL}" stroke-width="2"/>')
    a('</g>')
    a(f'<path d="M-96,-1440 C-104,-1520 -50,-1540 0,-1540 C50,-1540 104,-1520 96,-1440 C92,-1400 70,-1380 56,-1340 C46,-1300 34,-1250 24,-1222 L-24,-1222 C-34,-1250 -46,-1300 -56,-1340 C-70,-1380 -92,-1400 -96,-1440 Z" fill="url(#wgBone)" stroke="{OL}" stroke-width="7"/>')
    a('<path d="M-60,-1500 C-30,-1520 30,-1520 60,-1500 M-80,-1460 C-70,-1480 -60,-1490 -50,-1494" stroke="#9a8e74" stroke-width="4" fill="none" opacity=".7"/>')
    a('<path d="M-6,-1530 L4,-1490 L-4,-1460 M30,-1520 L40,-1500" stroke="#5a4e3a" stroke-width="3" fill="none"/>')   # cracks
    for sd in (-1, 1):   # deep sockets
        a(f'<path d="M{sd * 20},-1462 C{sd * 30},-1490 {sd * 78},-1490 {sd * 82},-1452 C{sd * 82},-1420 {sd * 42},-1408 {sd * 24},-1430 Z" fill="#050406" stroke="{OL}" stroke-width="5"/>')
    a(f'<g id="{P}_eyes">')
    for sd in (-1, 1): a(f'<circle cx="{sd * 52}" cy="-1448" r="54" fill="url(#wgEye)" opacity=".75"/><circle cx="{sd * 52}" cy="-1448" r="10" fill="#fff8e0"/>')
    a('</g>')
    a('<path d="M-14,-1300 C-18,-1330 -8,-1350 0,-1352 C8,-1350 18,-1330 14,-1300 Z" fill="#141010" stroke="#040406" stroke-width="3"/>')   # nasal cavity
    for k in range(6): a(f'<path d="M{-24 + k * 10},-1236 l4,18 l4,-18" fill="#e8e0cc" stroke="{OL}" stroke-width="2"/>')
    a('</g>')
    a('</g></g></g>')

def shadow(a, P='IT_shadow'):
    """the fire throws Grandma's shadow on the logs... and the shadow has antlers. Origin = shoulders' base."""
    a(f'<g id="{P}" display="none" opacity=".85" filter="url(#blur8)">')
    a('<path d="M-260,400 C-250,200 -200,60 -110,20 C-90,-40 -86,-110 -96,-160 C-110,-300 110,-300 96,-160 C86,-110 90,-40 110,20 C200,60 250,200 260,400 Z" fill="#050304"/>')
    a('<circle cx="10" cy="-300" r="46" fill="#050304"/>')
    for s in (-1, 1):
        a(f'<path d="M{s * 40},-250 C{s * 90},-330 {s * 120},-400 {s * 200},-470 M{s * 80},-330 C{s * 60},-390 {s * 70},-430 {s * 50},-480 M{s * 140},-410 C{s * 190},-420 {s * 220},-410 {s * 260},-400 '
          f'M{s * 170},-440 C{s * 170},-500 {s * 160},-530 {s * 170},-570" stroke="#050304" stroke-width="22" stroke-linecap="round" fill="none"/>')
    a('</g>')
