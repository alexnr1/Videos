from cast import *
def line():
    world('#1a2030', '#0a0c12', .5); P = cast(); box((9, 4, .1), wood(), (0, .5, -.05)); box((9, .1, 4), felt('#3a4a4a'), (0, 1.6, 2))
    for i, (k, p) in enumerate(P.items()): p.pose((-1.65 + (i % 4) * 1.1, 0 if i < 4 else 0, 0 if i < 4 else 0), yaw=(12 - 8 * (i % 4))) if i < 4 else p.pose((-1.65 + (i % 4) * 1.1, -.0, 1.95), yaw=(12 - 8 * (i % 4)), mouth=.5 * (i % 2), brow=.4)
    box((9, 1.2, .08), wood(), (0, .2, 1.9)); area((-3, -4, 5), (0, 0, 1.5), 1.5, 380, '#ffd8a8'); area((4, -2, 3), (0, 0, 1.5), 1, 120, '#88a8ff'); cam((0, -9.5, 1.95), (0, 0, 1.85), 82)
