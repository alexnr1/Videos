"""Block world kit: our own 16x16 pixel textures, a voxel world as one mesh, box mobs with jointed limbs. Everything is drawn here, nothing is taken from any game.
1 block = 1 m. x = right, y = down the course, z = up."""
import os, sys; HB = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HB, '../pov-3d'))
from world3d import *
import world3d as W3
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
T_ = {}; EMIT = {}
def pal(name, cols, w=None, seed=None, fn=None, k=1):   # a 16x16 tile from a few colours; fn(A, r) paints on top
    r = np.random.default_rng(abs(hash_(name)) if seed is None else seed); c = np.array([hx(x) for x in cols]); n = 16 // k; i = r.choice(len(c), (n, n), p=w); A = np.concatenate([np.repeat(np.repeat(c[i], k, 0), k, 1), np.full((16, 16, 1), 255.)], 2)
    if fn: fn(A, r)
    T_[name] = A; return A
def hash_(s): h = 7; [h := (h * 31 + ord(ch)) % 1000003 for ch in s]; return h
def put(A, rows, x0, y0, key):   # paint a little picture, one character per pixel, '.' = leave
    for j, l in enumerate(rows):
        for i, ch in enumerate(l):
            if ch in key: A[y0 + j, x0 + i, :3] = hx(key[ch])
def textures():
    g, d = ['#6fa83c', '#7bb544', '#619534', '#86c04c'], ['#79553a', '#8a6244', '#6a4a32', '#93694a']
    pal('grass', g); pal('dirt', d); sd = pal('grass_side', d)
    r = np.random.default_rng(3); [sd.__setitem__((slice(0, 3 + int(r.integers(0, 3))), x, slice(0, 3)), hx(g[int(r.integers(4))])) for x in range(16)]
    pal('snow', ['#f4f8ff', '#e8f0fb', '#ffffff', '#dde8f6'], [.4, .3, .2, .1]); s2 = pal('snow_side', ['#8d8f96', '#7d8087', '#9a9ca3', '#74767d']); [s2.__setitem__((slice(0, 5 + int(r.integers(0, 4))), x, slice(0, 3)), hx('#eef4fd')) for x in range(16)]
    pal('stone', ['#8d8f96', '#7d8087', '#9a9ca3', '#74767d'], k=1); pal('ice', ['#9cc4f4', '#8ab6ee', '#b4d4fa', '#a4caf6'], fn=lambda A, r: [A.__setitem__((i, (i * 2 + 3) % 16, slice(0, 3)), hx('#d6e8ff')) for i in range(16)])
    for n, c in (('red', '#b5532e'), ('orange', '#cf7a35'), ('white', '#d9b79c'), ('brown', '#7a4028'), ('yellow', '#d9a044')): h = hx(c); pal('terra_' + n, ['#%02x%02x%02x' % tuple(np.clip(h * q, 0, 255).astype(int)) for q in (1, .94, 1.05, .9)])
    pal('sand', ['#d98a4a', '#cf7f42', '#e09552', '#c9783c'])
    def cact(A, r): [A.__setitem__((slice(None), x, slice(0, 3)), hx('#2f6e2a')) for x in (0, 4, 8, 12, 15)]; [A.__setitem__((int(y), int(x), slice(0, 3)), hx('#e9f0c8')) for x, y in zip(r.integers(1, 15, 14), r.integers(0, 16, 14))]
    pal('cactus', ['#4d9a3c', '#458c36', '#56a644'], fn=cact); pal('cactus_top', ['#6fb850', '#63aa48', '#7cc45c'])
    def ring(A, r):
        y, x = np.mgrid[0:16, 0:16]; q = np.maximum(abs(x - 7.5), abs(y - 7.5)).astype(int); A[q % 2 == 1, :3] *= .84; A[q == 7, :3] = hx('#4a3520')
    pal('log', ['#5c4328', '#4e3822', '#6a4e30'], fn=lambda A, r: [A.__setitem__((slice(None), x, slice(0, 3)), A[:, x, :3] * .78) for x in (2, 5, 6, 10, 13)]); pal('log_top', ['#b8945a', '#ac8850'], fn=ring)
    def holes(A, r): m = r.random((16, 16)) < .20; A[m, 3] = 0; q = r.random((16, 16)) < .2; A[q, :3] *= .72
    pal('leaf_dark', ['#2f5a3a', '#376844', '#284e32', '#3f744c'], fn=holes); pal('leaf_snow', ['#dfeaf6', '#c9d8ea', '#3f744c', '#f2f7ff'], [.35, .25, .15, .25], fn=holes)
    def spots(A, r): [A.__setitem__((slice(y, y + h), slice(x, x + w), slice(0, 3)), hx('#f3ece2')) for x, y, w, h in ((2, 2, 4, 4), (10, 1, 3, 3), (7, 8, 4, 4), (1, 11, 3, 3), (12, 11, 3, 4))]
    pal('mush_red', ['#c8231f', '#b81d1b', '#d42c26'], fn=spots); pal('mush_plain', ['#c8231f', '#b81d1b', '#d42c26']); pal('mush_stem', ['#d8cdb8', '#cdc1aa', '#e2d8c6']); pal('mush_under', ['#c7a987', '#b99a78', '#d2b594'])
    def tnt(A, r): A[5:11, :, :3] = hx('#efe9e0'); put(A, ('###.#..#.###', '.#..##.#..#.', '.#..#.##..#.', '.#..#..#..#.'), 2, 6, {'#': '#1c1a1a'}); [A.__setitem__((slice(None), x, slice(0, 3)), A[:, x, :3] * .82) for x in (0, 5, 10, 15)]
    pal('tnt', ['#d6402b', '#c93824', '#e04b34'], fn=tnt)
    def ttop(A, r): y, x = np.mgrid[0:16, 0:16]; A[((x % 5 == 0) | (y % 5 == 0)), :3] = hx('#a82c1c'); A[6:10, 6:10, :3] = hx('#2a2422'); A[7:9, 7:9, :3] = hx('#8a857c')
    pal('tnt_top', ['#d6402b', '#c93824'], fn=ttop)
    def lava(A, r): f = fbm(16, 2.2, 5, 1); A[f > .5, :3] = hx('#ffd75a'); A[f < -.4, :3] = hx('#d8480c'); A[f < -1.1, :3] = hx('#a83006')
    pal('lava', ['#ff8a1c', '#f7780f', '#ff9a2c'], fn=lava)
    def mag(A, r): f = fbm(16, 1.9, 8, 1); A[abs(f) < .22, :3] = hx('#ff8a2a'); A[abs(f) < .10, :3] = hx('#ffd060')
    pal('magma', ['#4a2018', '#3a1812', '#5a2a1e'], fn=mag); pal('black', ['#2a2630', '#221f28', '#332e3a', '#1b1820'])
    def bev(A, r): A[0, :, :3] = hx('#fff6b0'); A[:, 0, :3] = hx('#fff0a0'); A[15, :, :3] = hx('#c98a1e'); A[:, 15, :3] = hx('#d2962a'); [A.__setitem__((i, 14 - i, slice(0, 3)), hx('#fff8c8')) for i in range(3, 9)]
    pal('gold', ['#f8d23c', '#f4c92e', '#fbdc52'], fn=bev); pal('beacon', ['#bff4f0', '#8fe8e4', '#e8fffd'])
    def pl(A, r): [A.__setitem__((y, slice(None), slice(0, 3)), A[y, :, :3] * .66) for y in (3, 7, 11, 15)]; [A.__setitem__((slice(y, y + 3), x, slice(0, 3)), A[y:y + 3, x, :3] * .7) for y, x in ((0, 6), (4, 12), (8, 3), (12, 9))]
    pal('plank', ['#b08a50', '#a88248', '#ba945a'], fn=pl); pal('plank_dark', ['#5a3c22', '#523620', '#634426'], fn=pl)
    def cob(A, r): y, x = np.mgrid[0:16, 0:16]; p = r.uniform(0, 16, (11, 2)); q = np.sort(np.stack([np.hypot((x - a + 8) % 16 - 8, (y - b + 8) % 16 - 8) for a, b in p]), 0); A[q[1] - q[0] < 1.1, :3] = hx('#55575c')
    pal('cobble', ['#8b8d92', '#7c7e84', '#999ba0'], fn=cob)
    def win(A, r): A[:, :, :3] = hx('#ffcf6a'); A[2:14, 2:14, :3] = hx('#ffe29a'); A[[0, 15], :, :3] = hx('#4a321c'); A[:, [0, 15], :3] = hx('#4a321c'); A[7:9, :, :3] = hx('#4a321c'); A[:, 7:9, :3] = hx('#4a321c')
    pal('window', ['#ffcf6a'], fn=win); pal('water', ['#2f62c8', '#3a70d6', '#2856b8', '#4a82e4']); pal('path', ['#a88a50', '#9c7e46', '#b4965c'])
    def hay(A, r): A[[4, 11], :, :3] = hx('#a8321e'); [A.__setitem__((slice(None), x, slice(0, 3)), A[:, x, :3] * .86) for x in range(1, 16, 3)]
    pal('hay', ['#d8b030', '#cca428', '#e4bc3c'], fn=hay); pal('hay_top', ['#d8b030', '#c0981f', '#ecc850'], fn=ring)
    def pumpkin(A, r): [A.__setitem__((slice(None), x, slice(0, 3)), A[:, x, :3] * .85) for x in (0, 3, 7, 11, 15)]
    pal('pumpkin', ['#e07c1c', '#d67216', '#ea8a28'], fn=pumpkin); pal('pumpkin_top', ['#c86a16', '#d67216', '#8a6a24'], [.5, .4, .1])
    def lamp(A, r): A[4:12, 4:12, :3] = hx('#fff3c0'); A[[0, 15], :, :3] = hx('#6a4a20'); A[:, [0, 15], :3] = hx('#6a4a20')
    pal('lamp', ['#ffce60', '#ffc04a', '#ffdc80'], fn=lamp)
    def bri(A, r):   # stone bricks: two rows, bevelled
        for y0, xs in ((0, (0, 8)), (8, (4, 12))):
            A[y0 + 7, :, :3] = hx('#3c3f48'); A[y0, :, :3] *= 1.14
            for x in xs: A[y0:y0 + 8, (x + 15) % 16, :3] = hx('#3c3f48'); A[y0:y0 + 7, x, :3] *= 1.12
    def mossy(A, r): bri(A, r); f = fbm(16, 1.8, 21, 1); A[f > .35, :3] = np.array([hx('#4f8a3a'), hx('#5f9c44'), hx('#437a34')])[r.integers(0, 3, (f > .35).sum())]
    def crack(A, r): bri(A, r); [A.__setitem__((y, x, slice(0, 3)), hx('#262a33')) for x, y in ((5, 1), (6, 2), (6, 3), (7, 4), (8, 5), (8, 6), (9, 8), (9, 9), (10, 10), (7, 5), (6, 6), (5, 7), (11, 11), (11, 12))]
    pal('brick', ['#7f8594', '#767c8b', '#888e9d', '#6e7483'], fn=bri); pal('brick_moss', ['#7f8594', '#767c8b', '#888e9d'], fn=mossy); pal('brick_crack', ['#7f8594', '#767c8b', '#888e9d'], fn=crack); pal('brick_dark', ['#4a4d5c', '#434654', '#525566'], fn=bri)
    pal('bone', ['#d9d3bd', '#cfc8b0', '#e4dfcc', '#c4bca2']); pal('soul', ['#7fe9ff', '#5fd4f4', '#a8f4ff'], fn=lambda A, r: [A.__setitem__(q, hx('#23404a')) for q in ((0, slice(None), slice(0, 3)), (15, slice(None), slice(0, 3)), (slice(None), 0, slice(0, 3)), (slice(None), 15, slice(0, 3)))])
# block: (top, side, bottom); numbers are ids in the world array, 0 = air
BL = ['air', 'grass', 'dirt', 'snow', 'stone', 'ice', 'terra_red', 'terra_orange', 'terra_white', 'terra_brown', 'terra_yellow', 'sand', 'cactus', 'log', 'leaf_dark', 'leaf_snow', 'mush', 'mush_stem', 'tnt', 'lava', 'magma', 'black', 'gold', 'beacon', 'plank', 'plank_dark', 'cobble', 'window', 'water', 'path', 'hay', 'pumpkin', 'lamp', 'brick', 'brick_moss', 'brick_crack', 'brick_dark', 'bone', 'soul']
ID = {k: i for i, k in enumerate(BL)}
FACE = {'grass': ('grass', 'grass_side', 'dirt'), 'snow': ('snow', 'snow_side', 'stone'), 'cactus': ('cactus_top', 'cactus', 'cactus_top'), 'log': ('log_top', 'log', 'log_top'), 'mush': ('mush_red', 'mush_red', 'mush_under'), 'tnt': ('tnt_top', 'tnt', 'tnt_top'), 'hay': ('hay_top', 'hay', 'hay_top'), 'pumpkin': ('pumpkin_top', 'pumpkin', 'pumpkin_top')}
SEE = {'leaf_dark', 'leaf_snow'}; GLOW = {'lava': 5., 'magma': 1.6, 'window': 3.2, 'beacon': 7., 'lamp': 6., 'soul': 5., 'gold': .25}
def atlas(path):   # all tiles in one picture, each with a copied border so nothing bleeds
    textures(); n = sorted(T_); N = 8; S = 32; A = np.zeros((N * S, N * S, 4)); E = np.zeros((N * S, N * S, 4)); uv = {}
    for i, k in enumerate(n): y, x = i // N * S, i % N * S; t = np.pad(T_[k], ((8, 8), (8, 8), (0, 0)), 'wrap'); A[y:y + S, x:x + S] = t; E[y:y + S, x:x + S, :3] = t[..., :3] * min(1, GLOW.get(k, 0) / 7); E[y:y + S, x:x + S, 3] = 255; uv[k] = ((x + 8) / (N * S), 1 - (y + 24) / (N * S), 16 / (N * S))
    Image.fromarray(A.astype(np.uint8), 'RGBA').save(path + '.png'); Image.fromarray(E.astype(np.uint8), 'RGBA').save(path + '_e.png'); return uv
def pixmat(name, path, glow=None, k=8., rough=.85, alpha=True, haze=True, spec=.25, flash=False):
    m = M(name); uv = m.new('UVMap', uv_map='uv'); t = m.new('TexImage', image=image(path, False)); t.interpolation = 'Closest'; m.l.new(uv.outputs[0], t.inputs[0]); col = m.mix(1., t.outputs[0], m.new('Attribute', attribute_name='tone').outputs['Color'], 'MULTIPLY')
    if flash: m.fl = m.new('Value'); m.fl.outputs[0].default_value = 0; m.fc = m.new('RGB'); m.fc.outputs[0].default_value = (1, .03, .02, 1); col = m.mix(m.fl.outputs[0], col, m.fc.outputs[0]); m.l.new(col, m.b.inputs['Emission Color']); m.l.new(m.math('MULTIPLY', m.fl.outputs[0], .7), m.b.inputs['Emission Strength'])
    m.l.new(col, m.b.inputs['Base Color']); m.set(Roughness=rough, Specular_IOR_Level=spec)
    if alpha: m.l.new(t.outputs[1], m.b.inputs['Alpha'])
    if glow: e = m.new('TexImage', image=image(glow, False)); e.interpolation = 'Closest'; m.l.new(uv.outputs[0], e.inputs[0]); m.l.new(e.outputs[0], m.b.inputs['Emission Color']); m.set(Emission_Strength=k)
    out = finish(m, haze); return (m if flash else out)
DIR = np.array([(0, 0, 1), (0, 0, -1), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0)])
QUAD = {0: [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)], 1: [(0, 1, 0), (1, 1, 0), (1, 0, 0), (0, 0, 0)], 2: [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)], 3: [(0, 1, 0), (0, 0, 0), (0, 0, 1), (0, 1, 1)], 4: [(1, 1, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1)], 5: [(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)]}
UVQ = np.array([(0, 0), (1, 0), (1, 1), (0, 1)], float)
def tone_attr(o, t): a = o.data.color_attributes.new('tone', 'FLOAT_COLOR', 'CORNER'); c = np.ones((len(t) * 4, 4), np.float32); c[:, :3] = np.repeat(np.asarray(t, np.float32), 4)[:, None]; a.data.foreach_set('color', c.ravel())
def voxels(name, B, org, uv, mat, seed=1):   # only the faces you can see, with soft corner shade baked per face from a height blur
    solid = np.isin(B, [0] + [ID[k] for k in SEE], invert=True); P = np.pad(B, 1); PS = np.pad(solid, 1); V, U, tn = [], [], []; r = np.random.default_rng(seed)
    for f in range(6):
        d = DIR[f]; nb = PS[1 + d[0]:PS.shape[0] - 1 + d[0], 1 + d[1]:PS.shape[1] - 1 + d[1], 1 + d[2]:PS.shape[2] - 1 + d[2]]; nid = P[1 + d[0]:P.shape[0] - 1 + d[0], 1 + d[1]:P.shape[1] - 1 + d[1], 1 + d[2]:P.shape[2] - 1 + d[2]]; m = (B > 0) & ~nb & ~((nid == B) & ~solid); I = np.argwhere(m)
        if not len(I): continue
        V.append((I[:, None, :] + np.array(QUAD[f])[None]).reshape(-1, 3)); ids = B[m]; tl = np.array([uv[(FACE.get(k) or (k, k, k))[0 if f == 0 else 2 if f == 1 else 1]] if k != 'air' else (0, 0, 0) for k in BL]); q = tl[ids]; ro = r.integers(0, 4, len(I)) if f < 2 else np.zeros(len(I), int); uq = UVQ[(np.arange(4)[None] + ro[:, None]) % 4]; U.append((q[:, None, :2] + uq * q[:, None, 2:]).reshape(-1, 2)); tn.append(r.uniform(.93, 1.04, len(I)))
    V = np.concatenate(V) + np.array(org); n = len(V) // 4; o = mesh(name, V, [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(n)], mat, False); o.data.uv_layers.new(name='uv').data.foreach_set('uv', np.concatenate(U).astype(np.float32).ravel()); tone_attr(o, np.concatenate(tn)); return o
# --- mobs: boxes in pixels (16 px = 1 m x scale) ---------------------------------------------------------------------
def boxmesh(name, w, d, h, off, faces, S):   # faces: dict front/back/left/right/top/bottom -> (hh, ww, 3or4) pixel arrays; front looks at -y
    k = {'top': 0, 'bottom': 1, 'right': 2, 'left': 3, 'back': 4, 'front': 5}; dims = {'top': (d, w), 'bottom': (d, w), 'right': (h, d), 'left': (h, d), 'back': (h, w), 'front': (h, w)}; H = max(a for a, _ in dims.values()); W = sum(b for _, b in dims.values()) + 12; A = np.zeros((H + 2, W, 4)); V, U = [], []; x = 1
    for n, f in k.items():
        a, b = dims[n]; t = np.asarray(faces[n], float); t = t if t.shape[2] == 4 else np.concatenate([t, np.full(t.shape[:2] + (1,), 255.)], 2); A[1:1 + a, x:x + b] = t; A[0, x:x + b] = t[0]; A[1 + a, x:x + b] = t[-1]; A[1:1 + a, x - 1] = t[:, 0]; A[1:1 + a, x + b] = t[:, -1]
        V += [((np.array(c) * [w, d, h] + np.array(off)) * S).tolist() for c in QUAD[f]]; U += [((x + u * b) / W, 1 - (1 + a - v * a) / (H + 2)) for u, v in UVQ]; x += b + 2
    p = f'{BUILD}/mob_{name}.png'; Image.fromarray(np.clip(A, 0, 255).astype(np.uint8), 'RGBA').save(p); m = pixmat('mob_' + name, p, flash=True, haze=False, rough=.75); o = mesh(name, np.array(V), [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(6)], m.m, False); o.data.uv_layers.new(name='uv').data.foreach_set('uv', np.array(U, np.float32).ravel()); tone_attr(o, [1] * 6); return o, m
def noisy(h, w, cols, seed, p=None): r = np.random.default_rng(seed); return np.array([hx(c) for c in cols])[r.choice(len(cols), (h, w), p=p)]
def six(w, d, h, cols, seed, p=None, **paint):   # plain noisy box, with pictures on some faces: front=(rows, x, y, key)
    D = {'top': (d, w), 'bottom': (d, w), 'right': (h, d), 'left': (h, d), 'back': (h, w), 'front': (h, w)}; F = {n: noisy(a, b, cols, seed + i, p) for i, (n, (a, b)) in enumerate(D.items())}
    for n, jobs in paint.items(): [put(F[n], rows, x, y, key) for rows, x, y, key in (jobs if isinstance(jobs, list) else [jobs])]
    return F
