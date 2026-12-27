"""Lava race: a zigzag temple at night. Eight terraces, each 2 blocks lower than the last, down from a giant skull that spits lava. The camera stands in front (large y) and looks back up."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from blocks3d import *
OX, NX, NY, NZ = 32, 64, 92, 58   # world x = index - OX
Y0, LN, HT = 18, 8, 26            # first terrace: rows Y0..Y0+4, one curb row, next terrace
lane = lambda y: (y - Y0) // 6; hl = lambda i: HT - 2 * i; right = lambda i: i % 2 == 0   # even terraces are run left to right
CACT = [(-3, 0), (-3, 1), (-1, 3), (-1, 4), (1, 1), (1, 2), (3, 4), (3, 3), (4, 0)]        # on terrace 2 (x, row)
TNT = [(2, 1), (1, 1), (2, 2), (1, 2)]                                                     # on terrace 5
GATE, GAP, MUSH, SWORD, POD = -1, (-2, 3), -3, 1, -4
def walk():   # floor height of every cell you can run on (0 = you cannot)
    F = np.zeros((NX, NY), int)
    for i in range(LN):
        y = Y0 + 6 * i; F[OX - 8:OX + 9, y:y + 5] = hl(i)
        if i < LN - 1: a, b = (4, 9) if right(i) else (-8, -3); F[OX + a:OX + b, y + 5] = hl(i) - 1
    y = Y0 + 24; F[OX + GAP[0]:OX + GAP[1] + 1, y:y + 5] = 0
    return F
def make():
    r = np.random.default_rng(5); B = np.zeros((NX, NY, NZ), np.uint8); n1, n2 = fbm(256, 2.4, 5, 3)[:NX, :NY], fbm(256, 1.7, 9, 10)[:NX, :NY]; X = np.arange(NX) - OX; Y = np.arange(NY); F = walk()
    base = np.interp(Y, [0, Y0 - 5, Y0, Y0 + 48, Y0 + 54, NY], [50, 47, HT, hl(7), 5, 5]); side = np.clip(np.abs(X + .5) - 9.5, 0, 40); H = base[None] + (side ** 1.15 * .62)[:, None] * np.interp(Y, [0, 60, 70, NY], [1, 1, .45, .45])[None] + n1 * np.clip(side / 4, .3, 2.4)[:, None] + n2 * .5; H = np.clip(np.round(H), 2, 50).astype(int)
    inx = (X >= -9) & (X <= 9)
    for i in range(LN): H[inx, Y0 + 6 * i:Y0 + 6 * i + 5] = hl(i); H[inx, Y0 + 6 * i + 5] = hl(i)
    Z = np.arange(NZ)
    for x in range(NX):
        for y in range(NY):
            h = H[x, y]; B[x, y, :h] = ID['stone']; B[x, y, max(0, h - 3):h - 1] = ID['dirt']; B[x, y, h - 1] = ID['grass']
            if h > 40 + n2[x, y] * 2: B[x, y, h - 1] = ID['snow']
            if y < Y0 and h > 24: B[x, y, :h - 1] = ID['stone'] if n2[x, y] > -.6 else ID['cobble']
    def s(x, y, z, k):
        if 0 <= x + OX < NX and 0 <= y < NY and 0 <= z < NZ: B[x + OX, y, z] = ID[k]
    pick = lambda L: L[int(r.integers(len(L)))]
    FL = [['grass', 'grass', 'path', 'brick_moss'], ['ice', 'ice', 'ice', 'snow'], ['sand', 'sand', 'sand', 'terra_orange'], ['brick', 'brick', 'brick_moss', 'brick_crack'], ['grass', 'dirt', 'brick_moss', 'path'], ['plank', 'plank', 'plank', 'plank_dark'], ['black', 'brick_dark', 'black', 'brick_dark'], ['gold', 'brick', 'gold', 'brick']]
    CU = ['brick_moss', 'snow', 'terra_red', 'brick', 'log', 'plank_dark', 'brick_dark', 'brick']
    for i in range(LN):   # floors, curbs, faces
        y0, h = Y0 + 6 * i, hl(i)
        for x in range(-9, 10):
            for y in range(y0, y0 + 6):
                B[x + OX, y, h:] = 0; [s(x, y, z, pick(['brick', 'brick', 'brick_moss', 'brick_crack', 'brick_dark'])) for z in range(max(0, h - 5), h)]
                if y < y0 + 5: s(x, y, h - 1, ('gold' if (x + y) % 2 else 'brick') if i == 7 else pick(FL[i]))
            op = i < LN - 1 and (4 <= x <= 8 if right(i) else -8 <= x <= -4)
            if op: s(x, y0 + 5, h - 1, 'air'); s(x, y0 + 5, h - 2, 'brick_crack' if x % 2 else 'brick')
            else:
                s(x, y0 + 5, h, 'gold' if i == 7 and x % 3 == 0 else CU[i])
                if i < LN - 1 and x % 6 == 1 and abs(x) < 8: s(x, y0 + 5, h - 1, 'lamp' if i not in (1, 6) else 'soul')
                if i in (0, 3, 4) and r.random() < .35: s(x, y0 + 5, h, 'brick_moss'); 
        for x in (-9, 9):   # end walls with towers and lamps
            for y in range(y0, y0 + 6): [s(x, y, z, pick(['brick', 'brick', 'brick_moss', 'brick_crack'])) for z in range(h - 2, h + 2 + (y % 2 == 0))]
            for y in (y0 + 5,):
                [s(x, y, z, 'brick_dark') for z in range(h - 2, h + 5)]; s(x, y, h + 5, 'soul' if i % 2 else 'lamp'); s(x, y, h + 6, 'brick_dark')
    # terrace 2: cactus; terrace 4: broken bridge over a lava river, bouncy mushrooms on the edge; terrace 6: magma cracks and the sword stone; terrace 7: the golden podium
    y2, y4, y5, y6, y7 = (Y0 + 6 * i for i in (2, 4, 5, 6, 7))
    for x, w in CACT: [s(x, y2 + w, hl(2) + k, 'cactus') for k in range(1 + (x + w) % 2 + 1)]
    for x in range(GAP[0], GAP[1] + 1):
        for y in range(y4, y4 + 5): B[x + OX, y, hl(4) - 4:hl(4)] = 0; s(x, y, hl(4) - 5, 'lava'); s(x, y, hl(4) - 6, 'black')
    for y in range(y4, y4 + 5): s(MUSH, y, hl(4) - 1, 'mush'); s(MUSH - 1, y, hl(4) - 1, 'mush')
    tnts = [(x, y5 + w, hl(5)) for x, w in TNT]
    for x in range(-8, 9):
        for y in range(y6, y6 + 5): r.random() < .16 and s(x, y, hl(6) - 1, 'magma')
    s(SWORD, y6 + 1, hl(6), 'brick_dark'); [s(SWORD + a, y6 + 1 + b, hl(6) - 1, 'gold') for a in (-1, 0, 1) for b in (-1, 0, 1)]
    [s(x, y, hl(7), 'gold') for x in range(POD - 1, POD + 2) for y in range(y7 + 1, y7 + 4)]; s(POD, y7 + 2, hl(7) + 1, 'gold')
    # gate frame on terrace 3
    y3, h3 = Y0 + 18, hl(3)
    [s(GATE, y3 - 1, z, 'brick_dark') for z in range(h3, h3 + 4)]; s(GATE, y3 - 1, h3 + 4, 'bone'); s(GATE, y3 + 5, h3, 'bone')
    # the skull: 17 wide, eyes and mouth full of lava, right behind the start
    SK = ['....#########....', '..#############..', '.###############.', '#################', '#################', '#################', '##ooooo###ooooo##', '##ooooo###ooooo##', '##oo*oo###oo*oo##', '##ooooo###ooooo##', '.#####.#n#.#####.', '..#####nnn#####..', '...###########...', '..##T#T#T#T#T##..', '..#ooooooooooo#..', '..#o*********o#..', '..#o*********o#..', '..#o*********o#..']; cx, zt = -5, HT + len(SK)
    for j, row in enumerate(SK):
        for i, c in enumerate(row):
            x, z = cx - 8 + i, zt - 1 - j
            if c == '.': continue
            k = {'#': 'bone', 'T': 'bone', 'o': 'black', 'n': 'black', '*': 'lava'}[c]; d = Y0 - 1 - (1 if c == 'o' else 2 if c == '*' else 0) - (1 if j < 3 or i in (0, 1, 15, 16) else 0) + (1 if c == 'T' or (5 <= j <= 6 and c == '#') else 0)
            [s(x, y, z, k) for y in range(d, d - 5, -1)]
            for y in range(d + 1, Y0): B[x + OX, y, z] = 0
            if c == '#' and r.random() < .12: s(x, d, z, 'brick_moss')
    for x in range(cx - 4, cx + 5): s(x, Y0 - 1, HT - 1, 'magma'); s(x, Y0 - 2, HT - 1, 'magma'); [s(x, y, z, 'air') for y in (Y0 - 1, Y0 - 2) for z in range(HT, HT + 3)]
    for x in list(range(3, 10)): [s(x, Y0 - 1, z, pick(['brick', 'brick_moss', 'brick_crack'])) for z in range(HT - 1, HT + 3 + (x % 2))]
    # trees, vines, broken columns, torches outside
    def spruce(x, y, n):
        z = int(H[x + OX, y]); [s(x, y, z + i, 'log') for i in range(n - 1)]
        for i in range(2, n + 1):
            R = 0 if i == n else 1 if i >= n - 2 or (n - i) % 2 == 0 else 2
            for a in range(-R, R + 1):
                for b in range(-R, R + 1):
                    if abs(a) + abs(b) <= R + (R > 1) and (a or b or i >= n - 1) and abs(x + a + .5) > 10 and 0 <= x + a + OX < NX and 0 <= y + b < NY and 0 <= z + i < NZ and B[x + a + OX, y + b, z + i] == 0: s(x + a, y + b, z + i, 'leaf_dark')
    for _ in range(60):
        x, y = int(r.integers(12, 29)) * (1 if r.random() < .5 else -1), int(r.integers(10, 88)); B[x + OX, y, int(H[x + OX, y]):].any() or spruce(x, y, int(r.integers(6, 10)))
    for _ in range(26):
        x, y = int(r.integers(-20, 20)), int(r.integers(74, 90)); B[x + OX, y, int(H[x + OX, y]):].any() or spruce(x, y, int(r.integers(5, 8)))
    for x, y, n in ((-12, 24, 5), (12, 30, 6), (-12, 36, 4), (13, 42, 5), (-13, 48, 6), (12, 54, 4), (-12, 60, 5), (13, 64, 6)):
        z = int(H[x + OX, y]); [s(x, y, z + k, 'brick' if k % 3 else 'brick_moss') for k in range(n)]; s(x, y, z + n, 'lamp' if (x + y) % 3 else 'soul')
    for i in range(LN - 1):   # vines on the faces
        for x in range(-8, 9):
            if r.random() < .16 and i not in (1, 5): y = Y0 + 6 * i + 6; h = hl(i); op = 4 <= x <= 8 if right(i) else -8 <= x <= -4; op or [s(x, y, z, 'leaf_dark') for z in range(h - 1, h + 1 - int(r.integers(0, 2)))]
    for x in range(NX):   # a dark lake of lava at the very bottom
        for y in range(Y0 + 54, Y0 + 60):
            if abs(y - Y0 - 57 + 1.5 * math.sin((x - OX) * .4)) < 1.7: h = H[x, y]; B[x, y, h - 1:] = 0; B[x, y, h - 2] = ID['lava']
    top = np.where(F > 0, F, H); return B, top, [], [], tnts
MOON = (.55, .60, .80)
def light():
    W3.HAZE[:] = ['#2a3568', 210.]; sky('night', '#0c1a48', '#3a4a90', MOON, (.7, .8, 1.), .35, '#1c2450', '#6a7ac0', 1.35, 6, .8, '#28305a'); sun(MOON, 2.1, '#a9c4ff', .02)
