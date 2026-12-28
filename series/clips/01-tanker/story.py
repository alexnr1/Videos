import json, os
START, RATE, GAP, TAIL = .10, 1.07, .26, .55; PAUSE = {'d': .30, 'g': .45}
SOURCES = {'t': 'tanker.mp4'}
TITLE = (('THE PLANE FOUND THEM', 'white'), ("BUT COULDN'T SAVE THEM", '#ffd23c')); TSIZE = 96; TINT = (.90, 1.0, 1.10)
HOT = {'THREE', '450', '20', 'PROBLEM', 'RIPPED', "CAN'T", 'GIANT', 'CRUSH', '11', 'NOBODY', 'SINKING', 'FIVE', 'SMALL'}
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build/lines.json'); L = json.load(open(_p)) if os.path.exists(_p) else {k: [i * 5., i * 5 + 4.] for i, k in enumerate('abcdefghi')}
s, e = (lambda k: L[k][0] - .08), (lambda k: L[k][1]); END = L['i'][1] + TAIL
MAP = dict(home=(-81.02, 29.21), boat=(-73.6, 29.6), hname='FLORIDA', dist=450, z=(48, 84), c0=(-79, 29), c1=(-77.3, 29.1))
SHOTS = [
 dict(t=0, src='t', **{'in': (42.6, 45.8)}, c=((490, 330, 560), (420, 360, 430)), hit=1, ring=(350, 445, 350, 445, .2, 62), v=.9),
 dict(t=1.75, src='t', **{'in': (15.0, 17.5)}, c=((640, 330, 570), (650, 320, 480)), hit=.6),
 dict(t=s('b'), src='map'),
 dict(t=(s('b') + e('b')) / 2 + .55, src='t', **{'in': (22.3, 24.6)}, c=((640, 330, 520), (640, 340, 440)), hit=.4),
 dict(t=s('c'), src='t', **{'in': (5.2, 11.5)}, c=((640, 300, 540), (640, 270, 260)), ring=(620, 288, 645, 285, .5, 56)),
 dict(t=(s('c') + e('c')) / 2 + .75, src='t', **{'in': (17.7, 22.05)}, c=((430, 340, 480), (640, 300, 420)), hit=.7),
 dict(t=s('d'), src='t', **{'in': (11.75, 14.35)}, c=((640, 300, 520), (640, 285, 330)), hit=.8),
 dict(t=s('e'), src='t', **{'in': (24.0, 26.1)}, c=((640, 330, 330), (640, 340, 540)), punch=0),
 dict(t=s('f'), src='t', **{'in': (34.4, 37.9)}, c=((640, 400, 520), (720, 430, 430)), hit=1, tint=(.92, 1.0, 1.08)),
 dict(t=(s('f') + e('f')) / 2 + .45, src='t', **{'in': (26.3, 30.5)}, c=((900, 370, 470), (930, 390, 540))),
 dict(t=s('g'), src='t', **{'in': (38.05, 42.4)}, c=((600, 300, 480), (635, 370, 300)), hit=.7, ring=(630, 385, 630, 385, .5, 62)),
 dict(t=(s('g') + e('g')) / 2 + .1, src='t', **{'in': (43.6, 45.8)}, c=((420, 360, 420), (560, 330, 560)), hit=1),
 dict(t=s('h'), src='t', **{'in': (46.0, 49.4)}, c=((640, 330, 500), (680, 350, 380)), hit=.3),
 dict(t=s('i'), src='t', **{'in': (17.7, 22.05)}, c=((560, 330, 570), (440, 380, 470)), hit=.5)]
CLOCK = [(s('c') + .2, s('d') - .1, '8:30 PM', '5 HOURS AFTER THE ALARM'), (s('h') + .1, s('i') - .1, '2:20 AM', '11 HOURS AFTER THE ALARM')]
NOTE = (3.6, "Real footage: U.S. Coast Guard. Its appearance does not imply or constitute DoW endorsement.")
PULSE = (s('d'), s('h') - .3); RADIO = [s('e') + .1, e('e') + .02]; PLANE = (s('b') + 2, s('f')); RELIEF = s('h')
