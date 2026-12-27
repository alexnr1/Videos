"""The course: snow peak -> red cliffs -> giant mushrooms -> TNT field -> lava moat -> golden finish and the village."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from blocks3d import *
OX, NX, NY, NZ = 34, 69, 150, 74   # world x = index - OX
def height():
    x = np.arange(NX) - OX; y = np.arange(NY); r1, r2 = fbm(256, 2.2, 3, 3)[:NX, :NY], fbm(256, 1.6, 4, 12)[:NX, :NY]
    K = [(0, 62), (4, 61), (7, 57), (13, 50), (18, 44), (20, 43), (20.6, 37), (25, 35), (25.6, 30), (30, 28), (30.6, 23), (36, 20), (46, 14), (52, 11), (62, 7.5), (66, 6), (150, 6)]; z = np.interp(y, *zip(*K))[None] * np.ones((NX, 1)); a = np.abs(x)[:, None]; side = np.clip(a - 6.5, 0, 40); up = np.interp(y, [0, 60, 66, 100, 150], [.75, .55, .22, .10, .10])[None]; z = z + side ** 1.12 * up * np.where(y < 66, 1, 1) + r1 * np.interp(a, [0, 5, 12], [.35, .8, 1.8]) * np.interp(y, [0, 60, 70], [1, .8, .25]) + r2 * .3 * (y < 60); z = z + 26 / (1 + np.exp(-(y[None] - 132) / 5)) * (1 + .3 * np.sin(x * .22))[:, None]; far = np.clip(-y + 3, 0, 5)[None] * -.4; return np.clip(np.round(z + far), 1, NZ - 14).astype(int)
def make():
    H = height(); B = np.zeros((NX, NY, NZ), np.uint8); r = np.random.default_rng(8); soft = []; Zi = np.arange(NZ)[None, None]; h = H[..., None]; Y = np.arange(NY)[None, :, None]; X = np.arange(NX)[:, None, None] - OX
    snow, mesa, green = Y < 20 + (X % 3 == 0), (Y < 36 + (X % 4 == 1)) , Y >= 0
    band = np.array([ID['terra_' + c] for c in ('red', 'orange', 'orange', 'white', 'red', 'brown', 'orange', 'yellow', 'red', 'white', 'orange')])[(np.arange(NZ) // 1) % 11]
    B[np.broadcast_to(Zi < h, B.shape)] = ID['stone']; q = np.broadcast_to((Zi < h) & (Zi >= h - 1), B.shape); B[q & np.broadcast_to(snow, B.shape)] = ID['snow']; m2 = np.broadcast_to(~snow & mesa, B.shape); s_ = np.broadcast_to(Zi < h, B.shape); B[m2 & s_] = np.broadcast_to(band[None, None], B.shape)[m2 & s_]; B[m2 & q & np.broadcast_to(Y % 7 < 3, B.shape)] = ID['sand']; m3 = np.broadcast_to(~snow & ~mesa, B.shape); B[m3 & s_] = ID['dirt']; B[m3 & q] = ID['grass']
    ic = r.random((NX, NY)) < .07; [B.__setitem__((i, j, H[i, j] - 1), ID['ice']) for i, j in np.argwhere(ic[:, :20])]
    top = lambda x, y: int(H[x + OX, y])
    def setb(x, y, z, k, sf=None):
        if 0 <= x + OX < NX and 0 <= y < NY and 0 <= z < NZ: B[x + OX, y, z] = ID[k]; sf is not None and soft.append((x, y, z, k))
    def spruce(x, y, n=7, sn=True, path=False):
        z = top(x, y); [setb(x, y, z + i, 'log') for i in range(n - 1)]
        for i in range(2, n + 1):
            R = 0 if i == n else 1 if i >= n - 2 or (n - i) % 2 == 0 else 2
            for a in range(-R, R + 1):
                for b in range(-R, R + 1):
                    if (abs(a) + abs(b) <= R + (R > 1)) and (a or b or i >= n - 1) and 0 <= x + a + OX < NX and 0 <= y + b < NY and B[x + a + OX, y + b, z + i] == 0: setb(x + a, y + b, z + i, 'leaf_snow' if sn and (i >= n - 1 or r.random() < .55) else 'leaf_dark', path or None)
    for x, y, n in ((-9, 5, 7), (8, 7, 8), (-7, 11, 7), (10, 13, 7), (-12, 14, 8), (7, 17, 6), (-15, 7, 7), (15, 9, 7), (-20, 12, 8), (21, 15, 8), (13, 3, 6), (-13, 2, 6)): spruce(x, y, n)
    spruce(-2, 9, 6, True, True); spruce(3, 15, 6, True, True)
    for x, y, n in ((-3, 23, 3), (4, 22, 2), (1, 28, 3), (-5, 33, 3), (5, 32, 4), (-9, 27, 4), (9, 26, 3), (11, 34, 3)): [setb(x, y, top(x, y) + i, 'cactus', 1 if abs(x) < 6 else None) for i in range(n)]
    mush = []
    for x, y, n, R in ((-3, 40, 3, 2), (3, 44, 3, 2), (-1, 49, 2, 2), (-10, 41, 7, 3), (10, 46, 8, 3), (-12, 52, 6, 3), (12, 38, 5, 2)):   # giant red mushrooms: caps bounce
        z = top(x, y); [setb(x, y, z + i, 'mush_stem') for i in range(n)]
        for a in range(-R, R + 1):
            for b in range(-R, R + 1):
                e = max(abs(a), abs(b)) == R; c = abs(a) == R and abs(b) == R
                if not c: setb(x + a, y + b, z + n - (1 if e else 0), 'mush')
        mush.append((x, y, z + n, R))
    tnts = []
    for x, y in ((-4, 55), (0, 54), (3, 56), (-2, 58), (5, 59), (1, 60), (-5, 60), (-7, 57), (7, 55)): z = top(x, y); setb(x, y, z, 'tnt'); tnts.append((x, y, z)); x in (0, -4, 7) and (setb(x, y, z + 1, 'tnt'), tnts.append((x, y, z + 1)))
    for x, y in ((9, 60), (-10, 55), (-16, 60), (17, 56), (22, 50), (-21, 46)): spruce(x, y, 8, False)
    for i in range(NX):   # the moat
        for j in range(66, 77):
            x = i - OX; w = abs(j - 71) <= 4.5 - .6 * (math.sin(x * .7) > .5); e = abs(j - 71) <= 5.6
            if w: B[i, j, 4:] = 0; B[i, j, 4] = ID['lava']; B[i, j, :4] = ID['black']
            elif e: B[i, j, 5:] = 0; B[i, j, 5] = ID['magma'] if r.random() < .55 else ID['black']
    for x, y in ((-6, 70), (5, 72), (-12, 73), (13, 69)): [setb(x, y, z, 'black') for z in range(4, 6 + (x % 3))]
    for x in range(-2, 3):   # the golden finish
        for y in range(78, 85): B[x + OX, y, 6:] = 0; setb(x, y, 5, 'gold'); None
    setb(0, 87, 6, 'gold'); setb(0, 87, 7, 'beacon'); [setb(a, b, 6, 'gold') for a in (-1, 0, 1) for b in (86, 87, 88)]
    def cottage(x, y, w=6, d=6):
        z = 6; B[x + OX:x + w + OX, y:y + d, z:z + 9] = 0; 
        for a in range(w):
            for b in range(d):
                setb(x + a, y + b, z - 1, 'cobble')
                if a in (0, w - 1) or b in (0, d - 1):
                    for c in range(4): cn = a in (0, w - 1) and b in (0, d - 1); setb(x + a, y + b, z + c, 'log' if cn else 'cobble' if c == 0 else 'window' if c == 2 and (a + b) % 3 == 2 else 'plank')
        for i in range(w // 2 + 1):
            for b in range(-1, d + 1):
                for a in range(-1 + i, w + 1 - i): setb(x + a, y + b, z + 4 + i, 'plank_dark') if a in (-1 + i, w - i) or i == w // 2 else (b in (0, d - 1) and setb(x + a, y + b, z + 4 + i, 'plank'))
    for x, y in ((-13, 82), (8, 81), (-15, 93), (10, 94), (-7, 101), (3, 104), (17, 86), (-23, 87), (18, 101), (-21, 104)): cottage(x, y)
    for y in range(89, 101): [setb(x, y, 5, 'path') for x in (-1, 0, 1)]
    for x, y in ((-5, 80), (5, 80), (-5, 88), (5, 90), (3, 97), (-3, 96)): setb(x, y, 6, 'log'); setb(x, y, 7, 'log'); setb(x, y, 8, 'lamp')
    for x, y in ((-6, 85), (-6, 86), (-7, 85), (6, 86)): setb(x, y, 6, 'hay')
    setb(-7, 85, 7, 'hay'); [setb(x, y, 6, 'pumpkin') for x, y in ((6, 91), (-5, 92), (7, 89), (-4, 78), (4, 78))]
    for x, y in ((-17, 78), (15, 77), (-28, 80), (27, 82), (24, 96), (-27, 97), (-14, 110), (12, 112), (0, 115), (22, 110)): spruce(x, y, 9, False)
    return B, H, soft, mush, tnts
def light():
    W3.HAZE[:] = ['#c98a78', 210.]; sky('bsun', '#4a68c0', '#b8b0e0', (-.75, 1, .16), (1., .78, .50), .40, '#7a5a80', '#ffc8a0', 1.25, 4, 1.25, '#c8a8d0'); sun((-.80, .35, .52), 5.6, '#ffd29a', .012)
def beam(): m = plain('beam', '#8ff0ff', em=2.2, alpha=.28); return rbox((.5, .5, 110), m, (.5, 87.5, 63), bev=.01)
