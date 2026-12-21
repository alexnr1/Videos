# SCP-096 "The Shy Guy" (Midnight Breach): our own drawing of the SCP Wiki creature (SCP-096 by Dr Dan, CC BY-SA 3.0).
# Tall (about 2.38 m), pale, emaciated, very long arms, small hairless head, a jaw that opens too far.
# Rig origin = between the feet (y=0); head top ~ -1500. Parts: S9_body, S9_legL/R (+ S9_shinL/R), S9_armL/R (+ S9_foreL/R),
# S9_head (+ S9_jaw, S9_eyes), S9_cover (both hands over the face: the reveal pose), S9_back (+ S9_headB: seen from behind).
from lib import f, blade
OL = '#040406'

DEFS = ('<linearGradient id="s9Skin" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8e8a82"/><stop offset=".35" stop-color="#e6e2da"/><stop offset=".6" stop-color="#f4f1ea"/><stop offset="1" stop-color="#9a958c"/></linearGradient>'
        '<linearGradient id="s9Limb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9a958c"/><stop offset=".5" stop-color="#ece8e0"/><stop offset="1" stop-color="#a8a298"/></linearGradient>'
        '<radialGradient id="s9Head" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="#fbf9f4"/><stop offset=".6" stop-color="#ddd8ce"/><stop offset="1" stop-color="#8e897f"/></radialGradient>'
        '<linearGradient id="s9Cloth" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a5e64"/><stop offset="1" stop-color="#2a2c30"/></linearGradient>')

def _G(a, P, name, px, py): a(f'<g id="{P}_{name}" data-px="{f(px)}" data-py="{f(py)}">')

def _hand(a, sd, wx, wy, down=True):
    """a long bony hand at the wrist (wx, wy); fingers hang down (down) or point up."""
    k = 1 if down else -1
    a(f'<path d="M{f(wx - 24)},{f(wy)} C{f(wx - 30)},{f(wy + k * 50)} {f(wx + 30)},{f(wy + k * 54)} {f(wx + 24)},{f(wy)} Z" fill="url(#s9Limb)" stroke="{OL}" stroke-width="5"/>')
    for j, (dx, L, bend) in enumerate([(-20, 120, -8), (-7, 150, -3), (7, 156, 3), (20, 128, 8)]):
        bx, by = wx + dx * sd, wy + k * 40; ex, ey = bx + bend * sd * 2, by + k * L; mx, my = bx + bend * sd * 3.2, by + k * L * .5
        a(f'<path d="M{f(bx)},{f(by)} Q{f(mx)},{f(my)} {f(ex)},{f(ey)}" stroke="{OL}" stroke-width="17" stroke-linecap="round" fill="none"/>'
          f'<path d="M{f(bx)},{f(by)} Q{f(mx)},{f(my)} {f(ex)},{f(ey)}" stroke="#e4e0d8" stroke-width="9" stroke-linecap="round" fill="none"/>')
        for q in (.38, .7): a(f'<path d="M{f(bx + (ex - bx) * q - 5)},{f(by + (ey - by) * q)} l10,0" stroke="#8a857c" stroke-width="2"/>')   # knuckles
    tx = wx - sd * 30; a(f'<path d="M{f(wx - sd * 18)},{f(wy + k * 30)} Q{f(tx - sd * 20)},{f(wy + k * 70)} {f(tx - sd * 10)},{f(wy + k * 100)}" stroke="{OL}" stroke-width="16" stroke-linecap="round" fill="none"/>'
                          f'<path d="M{f(wx - sd * 18)},{f(wy + k * 30)} Q{f(tx - sd * 20)},{f(wy + k * 70)} {f(tx - sd * 10)},{f(wy + k * 100)}" stroke="#e4e0d8" stroke-width="8" stroke-linecap="round" fill="none"/>')

def scp096(d, x, y, s, P='S9', rim='rimCoolR'):
    a = d.a; R = d.R
    a(f'<g id="{P}" transform="translate({f(x)},{f(y)}) scale({f(s)})"><g id="{P}_body" data-px="0" data-py="-780"><g filter="url(#{rim})">')
    a('<ellipse cx="0" cy="6" rx="200" ry="22" fill="#000" opacity=".45"/>')
    # legs: long and thin, knobbly knees, long bare feet
    for n, sd in (('legL', -1), ('legR', 1)):
        _G(a, P, n, sd * 46, -770)
        a(f'<ellipse cx="{sd * 60}" cy="-402" rx="23" ry="27" fill="#dcd7ce" stroke="{OL}" stroke-width="5"/>')
        a(f'<path d="{blade([(sd * 46, -770), (sd * 60, -580), (sd * 58, -400)], [44, 34, 30])}" fill="url(#s9Limb)" stroke="{OL}" stroke-width="6"/>')
        _G(a, P, 'shin' + n[-1], sd * 58, -400)
        a(f'<path d="{blade([(sd * 58, -400), (sd * 52, -200), (sd * 46, -36)], [30, 24, 20])}" fill="url(#s9Limb)" stroke="{OL}" stroke-width="6"/>')
        a(f'<path d="M{sd * 52},-418 q8,10 0,24" stroke="#8a857c" stroke-width="3" fill="none"/>')
        a(f'<path d="M{sd * 30},-40 C{sd * 28},-10 {sd * 40},0 {sd * 70},2 L{sd * 120},4 C{sd * 132},-6 {sd * 120},-20 {sd * 96},-24 L{sd * 64},-44 Z" fill="url(#s9Limb)" stroke="{OL}" stroke-width="5"/>')
        for j in range(4): a(f'<path d="M{sd * (96 + j * 7)},-12 l{sd * 4},14" stroke="#8a857c" stroke-width="2.5"/>')
        a('</g></g>')
    # pelvis + a torn grey rag
    a(f'<path d="M-80,-800 C-84,-760 -60,-726 0,-720 C60,-726 84,-760 80,-800 Z" fill="url(#s9Skin)" stroke="{OL}" stroke-width="6"/>')
    a(f'<path d="M-84,-812 L84,-812 L80,-740 L56,-690 L44,-726 L22,-680 L6,-722 L-16,-676 L-30,-724 L-52,-686 L-66,-736 L-82,-744 Z" fill="url(#s9Cloth)" stroke="{OL}" stroke-width="5"/>')
    a('<path d="M-60,-800 L-50,-740 M10,-800 L16,-736 M50,-796 L44,-746" stroke="#1a1c20" stroke-width="3" opacity=".8"/>')
    # torso: starved waist, ribcage, collarbones (front details live in a group so the back view can hide them)
    a(f'<path d="M-62,-812 C-54,-880 -70,-950 -96,-1030 C-120,-1110 -128,-1200 -118,-1262 L118,-1262 C128,-1200 120,-1110 96,-1030 C70,-950 54,-880 62,-812 Z" fill="url(#s9Skin)" stroke="{OL}" stroke-width="6"/>')
    a(f'<g id="{P}_front">')
    for k in range(7):
        yy = -1214 + k * 30; wv = 96 - k * 5
        for sd in (-1, 1): a(f'<path d="M{sd * 10},{yy} C{sd * wv * .5},{yy - 8} {sd * wv},{yy + 6} {sd * (wv + 4)},{yy + 26}" stroke="#a8a298" stroke-width="6" fill="none" stroke-linecap="round"/>'
                             f'<path d="M{sd * 12},{yy - 6} C{sd * wv * .5},{yy - 14} {sd * wv},{yy} {sd * (wv + 2)},{yy + 16}" stroke="#fff" stroke-width="2.5" fill="none" opacity=".6"/>')
    a('<path d="M0,-1240 L0,-1010" stroke="#a8a298" stroke-width="5"/><path d="M-30,-960 C-24,-900 -26,-860 -34,-820 M30,-960 C24,-900 26,-860 34,-820" stroke="#b0aaa0" stroke-width="4" fill="none"/>')
    a('<path d="M-100,-1250 C-60,-1236 -30,-1240 -8,-1252 M100,-1250 C60,-1236 30,-1240 8,-1252" stroke="#8a857c" stroke-width="5" fill="none" stroke-linecap="round"/>')
    a('<ellipse cx="0" cy="-880" rx="7" ry="10" fill="#8a857c"/>')
    a('</g>')
    a(f'<g id="{P}_back" opacity="0"><path d="M0,-1250 L0,-840" stroke="#8a857c" stroke-width="6"/>' + ''.join(f'<circle cx="0" cy="{-1240 + k * 34}" r="7" fill="#d8d3ca" stroke="#8a857c" stroke-width="3"/>' for k in range(12)) +
      '<path d="M-90,-1200 C-60,-1150 -40,-1120 -30,-1080 M90,-1200 C60,-1150 40,-1120 30,-1080" stroke="#8a857c" stroke-width="5" fill="none"/></g>')
    # arms: shoulder -> elbow -> wrist, hands hang below the knees
    for n, sd in (('L', -1), ('R', 1)):
        _G(a, P, 'arm' + n, sd * 118, -1248)
        a(f'<circle cx="{sd * 112}" cy="-1240" r="32" fill="url(#s9Skin)" stroke="{OL}" stroke-width="5"/><circle cx="{sd * 168}" cy="-900" r="21" fill="#dcd7ce" stroke="{OL}" stroke-width="5"/>')
        a(f'<path d="{blade([(sd * 118, -1248), (sd * 150, -1080), (sd * 168, -900)], [40, 30, 28])}" fill="url(#s9Limb)" stroke="{OL}" stroke-width="6"/>')
        a(f'<path d="M{sd * 90},-1262 C{sd * 110},-1270 {sd * 130},-1262 {sd * 140},-1240" stroke="url(#s9Skin)" stroke-width="10" fill="none"/>')
        _G(a, P, 'fore' + n, sd * 168, -900)
        a(f'<path d="{blade([(sd * 168, -900), (sd * 172, -730), (sd * 160, -560)], [28, 24, 22])}" fill="url(#s9Limb)" stroke="{OL}" stroke-width="6"/>')
        _hand(a, sd, sd * 160, -560)
        a('</g></g>')
    # neck + head
    a(f'<path d="M-22,-1330 C-24,-1300 -20,-1280 -34,-1258 L34,-1258 C20,-1280 24,-1300 22,-1330 Z" fill="url(#s9Skin)" stroke="{OL}" stroke-width="5"/>')
    a('<path d="M-12,-1320 L-6,-1270 M12,-1320 L6,-1270" stroke="#a8a298" stroke-width="3"/>')
    _G(a, P, 'head', 0, -1330)
    # jaw: a long chin that drops (the mouth stretches open)
    _G(a, P, 'jaw', 0, -1370)
    a(f'<path d="M-40,-1350 C-40,-1312 -20,-1294 0,-1292 C20,-1294 40,-1312 40,-1350 Z" fill="url(#s9Head)" stroke="{OL}" stroke-width="6"/>')
    a('</g>')
    a(f'<path d="M-70,-1420 C-76,-1482 -44,-1502 0,-1502 C44,-1502 76,-1482 70,-1420 C68,-1380 54,-1350 40,-1330 C26,-1314 -26,-1314 -40,-1330 C-54,-1350 -68,-1380 -70,-1420 Z" fill="url(#s9Head)" stroke="{OL}" stroke-width="7"/>')
    a('<path d="M-40,-1476 C-20,-1490 20,-1490 40,-1476" stroke="#fff" stroke-width="4" fill="none" opacity=".7"/>')
    for sd in (-1, 1): a(f'<ellipse cx="{sd * 74}" cy="-1416" rx="10" ry="18" fill="#d8d3ca" stroke="{OL}" stroke-width="4"/>')   # small ears
    a(f'<g id="{P}_face">')
    a(f'<g id="{P}_eyes">' + ''.join(f'<ellipse cx="{sd * 28}" cy="-1416" rx="22" ry="19" fill="#7a746a" opacity=".55"/><ellipse cx="{sd * 27}" cy="{-1418 + (1 if sd > 0 else 0)}" rx="{12 if sd < 0 else 13}" ry="{12 if sd < 0 else 11}" fill="#050505" stroke="{OL}" stroke-width="2"/>' for sd in (-1, 1)) + '</g>')
    a('<path d="M-46,-1440 Q-28,-1448 -12,-1436 M46,-1440 Q28,-1448 12,-1436" stroke="#8a857c" stroke-width="3" fill="none"/>')
    a('<path d="M-4,-1404 L-8,-1384 L6,-1384" stroke="#8a857c" stroke-width="3" fill="none"/>')
    a(f'<path id="{P}_mouth" data-px="0" data-py="-1360" d="M-16,-1354 Q0,-1364 16,-1354 Q0,-1346 -16,-1354 Z" fill="#0a0606" stroke="{OL}" stroke-width="3"/>')
    a(f'<path d="M-52,-1404 C-48,-1384 -40,-1366 -30,-1352 M52,-1404 C48,-1384 40,-1366 30,-1352" stroke="#a8a298" stroke-width="3" fill="none" opacity=".8"/>')
    a('</g>')
    a(f'<g id="{P}_headB" opacity="0"><path d="M-74,-1420 C-80,-1480 -46,-1500 0,-1500 C46,-1500 80,-1480 74,-1420 C72,-1386 60,-1360 40,-1330 L-40,-1330 C-60,-1360 -72,-1386 -74,-1420 Z" fill="url(#s9Head)" stroke="{OL}" stroke-width="7"/>'
      '</g>')
    a('</g>')
    # the reveal pose: elbows out, both hands pressed over the face
    a(f'<g id="{P}_cover" opacity="0">')
    for sd in (-1, 1):
        a(f'<path d="{blade([(sd * 118, -1248), (sd * 230, -1130), (sd * 150, -1000)], [40, 30, 28])}" fill="url(#s9Limb)" stroke="{OL}" stroke-width="6"/>')
        a(f'<circle cx="{sd * 150}" cy="-1000" r="20" fill="#dcd7ce" stroke="{OL}" stroke-width="5"/>')
        a(f'<path d="{blade([(sd * 150, -1000), (sd * 90, -1200), (sd * 50, -1340)], [28, 24, 22])}" fill="url(#s9Limb)" stroke="{OL}" stroke-width="6"/>')
        # palm on the face, long fingers over the eyes and the scalp
        a(f'<path d="M{sd * 16},-1300 C{sd * 4},-1360 {sd * 10},-1400 {sd * 40},-1410 C{sd * 76},-1404 {sd * 84},-1350 {sd * 70},-1320 Z" fill="url(#s9Limb)" stroke="{OL}" stroke-width="5"/>')
        for j, (dx, L) in enumerate([(14, 100), (30, 116), (46, 108), (62, 88)]):
            bx, by = sd * dx, -1400; ex, ey = sd * (dx - 14), by - L
            a(f'<path d="M{bx},{by} Q{f(bx + sd * 10)},{f(by - L * .5)} {f(ex)},{f(ey)}" stroke="{OL}" stroke-width="17" stroke-linecap="round" fill="none"/>'
              f'<path d="M{bx},{by} Q{f(bx + sd * 10)},{f(by - L * .5)} {f(ex)},{f(ey)}" stroke="#e8e4dc" stroke-width="9" stroke-linecap="round" fill="none"/>')
        a(f'<path d="M{sd * 70},-1330 Q{sd * 100},-1370 {sd * 92},-1420" stroke="{OL}" stroke-width="16" stroke-linecap="round" fill="none"/><path d="M{sd * 70},-1330 Q{sd * 100},-1370 {sd * 92},-1420" stroke="#e8e4dc" stroke-width="8" stroke-linecap="round" fill="none"/>')
    a('</g>')
    a('</g></g></g>')
