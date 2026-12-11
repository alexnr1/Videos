import json
V = [dict(n=1, a=69.5, b=99.05, l1="BLACK HOLES DON'T", l2='SUCK THINGS IN?!', next='THE GLOWING DISK'),
     dict(n=2, a=160.45, b=209.8, l1='WHY BLACK HOLES', l2='LOOK LIKE THIS', next='THE PHOTON SPHERE'),
     dict(n=3, a=213.2, b=244.6, l1="YOU'D SEE THE BACK", l2='OF YOUR OWN HEAD', next='SPAGHETTI'),
     dict(n=4, a=244.95, b=272.0, l1="WHY YOU'D TURN", l2='INTO SPAGHETTI', next='GOING INSIDE'),
     dict(n=5, a=273.3, b=324.3, l1='WHAT HAPPENS INSIDE', l2='A BLACK HOLE?', next=None)]
json.dump(V, open('shorts.json', 'w'))
T = open('blackhole.html').read(); k = '<script>\n"use strict";'
assert T.count(k) == 1
T = T.replace(k, k + '\nwindow.VERT = ' + json.dumps(V) + ';')
open('blackhole_v.html', 'w').write(T); print('ok')
