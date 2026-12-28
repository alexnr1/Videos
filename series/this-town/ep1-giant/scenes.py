"""In this town, nobody is allowed to make a sound: the hill they live on is a sleeping giant."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); from town3d import *; from home3d import _boards, _brick, _check; import town3d as T3
import json; TM = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'timing.json')))   # made by voice.py
CAPY = dict(dog=.745, gran=.80, shoes=.80, fight=.80, crater=.72, babies=.76, plate=.80, drums=.80, job=.74, eye=.71)   # shots whose captions sit lower than usual, clear of a sign or a face
CUT = [(n, a, (TM['shots'] + [[0, TM['end']]])[i + 1][1]) for i, (n, a) in enumerate(TM['shots'])]; T0 = {n: a for n, a, _ in CUT}
KID = dict(skin='#f0b88c', top='#ffc22e', leg='#2f5fb8', hair='#6a3b1f', style='spike', sock=('#ffffff', '#e23b3b'), face='flat', print_='Zz')
CROWD = [dict(skin='#8a5434', top='#e2506a', leg='#3a3f5c', hair='#1c1512', style='bun', sock=('#fff3a8', '#3f9a42')), dict(skin='#f3c6a0', top='#3f9a7a', leg='#5a4632', hair='#c9c5bc', style='side', beard='#d8d4ca', sock=('#5b7fe0', '#ffffff')), dict(skin='#e0a070', top='#8a5ac0', leg='#2a2e44', hair='#20140e', style='long', sock=('#ff9d3c', '#ffffff')), dict(skin='#6e4028', top='#2f8ad6', leg='#e8e2d4', hair='#14100e', style='mop', hat='cap', sock=('#e23b3b', '#ffd23c')), dict(skin='#f0b88c', top='#e8e2d4', leg='#b0503c', hair='#e0a03c', style='long', sock=('#b06be0', '#ffffff')), dict(skin='#c98a5c', top='#d8503f', leg='#33415c', hair='#3a2418', style='mop', hat='night', sock=('#3f9a42', '#ffffff'))]
def flat(x, y): return 0 * x
def lampost(x, y): cyl(.07, 2.6, T('#33415c', rough=.4), (x, y, 1.3), r2=.05); blob(.30, .30, .22, T('#ffffff', rough=.9, coat=0), (x, y, .85), .7); blob(.17, .17, .20, T('#ffe9a8', em=1.6), (x, y, 2.75), .9); blob(.22, .22, .05, T('#33415c'), (x, y, 2.98), .8)
def ground(col=('#4fa53e', '#83cf55'), road=True, y0=-90, y1=-24):
    m = M('lawn'); n = m.new('TexNoise', i_Scale=.5, i_Detail=5.); m.l.new(m.new('TexCoord').outputs['Object'], n.inputs[0]); m.l.new(m.mix(m.rng(n.outputs[0], .3, .7), C(col[0]), C(col[1])), m.b.inputs['Base Color']); m.set(Roughness=.95, Specular_IOR_Level=.1); terrain('lawn', flat, finish(m), 1., 16000, 110)
    if road:   # the street is one long line of rugs, so nobody's steps can be heard
        r = RG(7); P = ['#e2506a', '#3f7fd0', '#ffc22e', '#4a9a6a', '#8a5ac0', '#e8894a', '#4fb5c0']; y = y0; i = 0
        while y < y1:
            L = r.uniform(3.4, 5.2); a, b = P[i % 7], ['#fff3dc', '#ffd9a0'][i % 2]; m = stripes(f'rug{i}', a, b, r.uniform(.9, 1.7), 1, .95, wool=1); o = rbox((5.0 + r.uniform(-.3, .4), L, .09), m, (r.uniform(-.12, .12), y + L / 2, .045 + .002 * (i % 2)), (0, 0, r.uniform(-.03, .03)), bev=.4); [rbox((.05, .22, .03), T(b, rough=.95, coat=0), (o.location.x + q, y + e, .03), bev=.2) for q in np.linspace(-2.3, 2.3, 24) for e in (-.06, L + .06)] if y > y1 - 40 or True else 0; y += L + .22; i += 1
def clutter(y0=-52, y1=-32, n=26):   # pillows, slippers, toy balls and flower pots along the edge of the rugs
    r = RG(21); cs = ['#ffffff', '#ffd9e4', '#bfe3fb', '#fff3a8', '#e6dcf8', '#ffc9a0']
    for i in range(n):
        sd = -1 if i % 2 else 1; x, y = sd * r.uniform(2.0, 3.1), r.uniform(y0, y1); k = i % 4
        if k < 2: blob(r.uniform(.26, .36), r.uniform(.20, .28), .10, T(cs[r.integers(6)], rough=.9, coat=0), (x, y, .18), .55).rotation_euler = (0, .1, r.uniform(-1, 1))
        elif k == 2: cyl(.15, .22, T('#c8643c', rough=.8, coat=0), (x, y, .20), r2=.19); ball(.20, T('#4fae4a', rough=.8, coat=0), (x, y, .40), 14); [ball(.055, T(cs[(i + j) % 6] if j % 2 else '#ff5a7a', rough=.6), (x + .15 * math.cos(j * 1.3), y - .08 + .12 * math.sin(j * 1.3), .46 + .06 * math.sin(j * 2)), 10) for j in range(6)]
        else: [(blob(.06, .13, .045, T('#e2506a', rough=.9, coat=0), (x + q, y, .13), .8), blob(.055, .05, .05, T('#ffffff', rough=.95, coat=0), (x + q, y - .04, .17), .9)) for q in (-.08, .08)]
def town(giant=True, houses=True, cl=True, **k):
    start(**k); ground(); G = Giant(back=False) if giant else None; r = RG(2); W_ = ['#f6e3c0', '#ffd1c4', '#d6ecf7', '#fff3a8', '#e6dcf8', '#d3f0cf']; Rf = ['#d8503f', '#3f7fd0', '#e0912f', '#4a9a6a', '#8a5ac0']
    if houses: [cottage(sd * r.uniform(6.2, 6.8), y, 0, -sd * 1.35, W_[(i * 2 + (sd > 0)) % 6], Rf[(i + 2 * (sd > 0)) % 5], ['#3f7fd0', '#e2506a', '#4a9a6a'][i % 3], 1.65, i * 2 + (sd > 0)) for i, y in enumerate(np.arange(-68, -27, 6.4)) for sd in (-1, 1)]; [lampost(sd * 3.4, y) for y in np.arange(-64, -26, 9.5) for sd in (-1, 1)]
    [puff(sd * r.uniform(10, 34), y, 0, r.uniform(1.6, 3.0), r.choice(['#3f9a42', '#57b44a', '#86c84e']), i) for i, y in enumerate(np.arange(-70, 0, 4.)) for sd in (-1, 1)]
    P = np.c_[r.uniform(-9, 9, 1800), r.uniform(-74, -28, 1800), np.zeros(1800)]; P = P[np.abs(P[:, 0]) > 2.9]; grass(P, .42); clutter()
    if cl: [cloud(x, y, z, q, i) for i, (x, y, z, q) in enumerate(((-26, 30, 46, 5), (24, 60, 58, 7), (6, 90, 70, 9), (-40, 90, 74, 8), (34, 20, 40, 4), (-9, 40, 56, 4)))]
    return G
def cast(L): return [Doll(**CROWD[i % 6], face=f) for i, f in L]
def shot(e0, e1, lens=(30, 30), sway=.010, a=0., b=1.):   # camera from e0 to e1 (place, target) over the shot, a touch of handheld
    def f(u, k, foc=None, fs=2.4): q = eio(seg(k, a, b)); p, g = Vector(e0[0]).lerp(Vector(e1[0]), q), Vector(e0[1]).lerp(Vector(e1[1]), q); cam(p + hh(u, sway), g + hh(u, sway, 3), lerp(lens[0], lens[1], q), focus=foc, f=fs)
    return f
def shh_sign(d, sd='R'):   # a little paddle that says SHHH
    e = empty((0, 0, 0)); cyl(.014, .34, T('#c08a54', rough=.6), (0, 0, .08)).parent = e; [setattr(o, 'parent', e) for o in (cyl(.150, .026, T('#e23b3b', rough=.5), (0, 0, .37), (np.pi / 2, 0, 0)), cyl(.130, .032, T('#ffffff', rough=.6), (0, 0, .37), (np.pi / 2, 0, 0)), text3d('SHHH', .092, T('#d8322a', rough=.5), (0, -.0175, .37), (np.pi / 2, 0, 0)))]; bag(e, d, sd, (0, 0, -.215), (math.pi / 2 + .32, 0, 0)); return e
def hold(e, d, sd='R', a=1.9): return bag(e, d, sd, (0, 0, -.215), (a, 0, 0))   # a = pi/2 + how far the forearm is up
def walkers(D, X, u, sp=.42, fr=5.5): [(d.tip(u * fr + i * 1.7), d.at(x, y - u * sp, .09, .10 * math.sin(i * 3))) for i, (d, (x, y)) in enumerate(zip(D, X))]
def hook():
    G = town(); K = Doll(**KID); K.say('o'); shh_sign(K); cr = cast([(0, 'scared'), (1, 'flat'), (3, 'scared')]); F = Fluff((0, -45.5, 1.4), (1.5, 1.6, 1.4), 34, .03); c = shot(((.10, -48.1, 1.02), (0, -30, 4.6)), ((.06, -47.6, .98), (0, -30, 4.1)), (21, 21))
    def up(u, k): G.breathe(u, 1.4, 3.2); K.pose(arm=((.42, -.06), (0, .06)), fore=((1.62, .10), (.1, 0)), head=(-.03, .04 * math.sin(u * 3), .10 * math.sin(u * 2.2)), up=.004 * math.sin(u * 5)); K.at(.06, -46.0, .09, 0); walkers(cr, [(-1.7, -40), (1.7, -38.6), (-1.1, -35)], u, .5); F.up(u); c(u, k, (0, -46.2, .9), 7)
    return up
def street():
    G = town(); D = cast([(0, 'scared'), (1, 'flat'), (2, 'scared'), (3, 'flat'), (4, 'scared'), (5, 'sleep')]); X = [(-.95, -49.6), (.75, -49.0), (-1.6, -46), (1.9, -45.0), (.1, -43.6), (-.8, -39.5)]; F = Fluff((0, -50, 1.4), (2.2, 3, 1.6), 40, .035, 1); c = shot(((1.1, -53.8, .62), (-.1, -46, 1.7)), ((.4, -53.2, .66), (0, -46, 1.9)), (27, 27))
    def up(u, k): G.breathe(u, 1.4, 3.2); walkers(D, X, u); F.up(u); c(u, k, (0, -49.4, .7), 6)
    return up
def hill_set(clear=0):
    start(haze=2600.); ground(('#4fa53e', '#83cf55'), road=False); G = Giant(clear=clear); r = RG(3); [puff(q * math.cos(a), q * math.sin(a) + 20, 0, r.uniform(1.8, 4.2), r.choice(['#3f9a42', '#57b44a', '#86c84e']), i) for i, (a, q) in enumerate(zip(r.uniform(-3.1, .5, 170), r.uniform(62, 210, 170)))]; [cloud(x, y, z, q, i) for i, (x, y, z, q) in enumerate(((-40, 70, 60, 6), (46, 110, 74, 8), (4, 170, 92, 10), (-80, 150, 60, 8), (74, 66, 46, 5)))]
    rd = [(-8, -44, .1), (-3, -60, .1), (6, -90, .1), (-4, -140, .1), (10, -230, .1)]; P = smooth_path(np.array(rd, float), 60); T_ = np.gradient(P, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; N_ = np.c_[-T_[:, 1], T_[:, 0], 0 * T_[:, 0]] * 2.6; mesh('path', np.concatenate([P - N_, P + N_]), [(i, i + 1, 61 + i, 60 + i) for i in range(59)], T('#e8d3a0', rough=.95, coat=0)); return G
def village():   # on the hill: just a pretty village, no giant to be seen yet
    G = hill_set(8); g = G.bg; D = cast([(4, 'smile'), (0, 'smile'), (3, 'smile')]); X = [(-1.3, 50.5), (.9, 51.6), (3.0, 50.2)]; p0, _ = g(0, 45); F = Fluff((0, 50, p0.z + 2.4), (3, 4, 2.4), 36, .05, 2); r = RG(8); W_ = ['#f6e3c0', '#ffd1c4', '#d6ecf7', '#fff3a8']; Rf = ['#d8503f', '#3f7fd0', '#e0912f', '#8a5ac0']
    for i, (x, y, a) in enumerate(((-6.2, 55, .5), (5.8, 56.5, -.45), (-.4, 60.5, 0), (-9.6, 61, .4), (10.4, 62, -.4), (4.6, 66, -.1))): p, _ = g(x, y); cottage(x, y, p.z - .25, a, W_[i % 4], Rf[i % 4], ['#3f7fd0', '#e2506a', '#4a9a6a'][i % 3], 2.0, i, pil=False).parent = G.bk
    P = [g(x, y)[0] for x, y in np.c_[r.uniform(-8, 8, 2200), r.uniform(44, 58, 2200)]]; P = np.array([tuple(q) for q in P if q and not (abs(q.x - .8) < 2.6 and q.y > 47)]); grass(P, .46); fl = [blob(.07, .07, .05, T(c_, rough=.6), tuple(q + (0, 0, .30)), 1) for q, c_ in zip(P[:160], ['#ffd23c', '#ffffff', '#ff7aa0', '#b06be0'] * 40)]; c = shot(((-1.6, 44.2, p0.z + 2.5), (.7, 56, p0.z + 2.9)), ((-.6, 44.9, p0.z + 2.5), (.7, 56, p0.z + 2.9)), (24, 24))
    def up(u, k):
        G.breathe(u, 0, 3.2)
        for i, (d, (x, y)) in enumerate(zip(D, X)): p, _ = g(x, y - u * .4); d.tip(u * 5.5 + i * 2); d.at(x, y - u * .4, p.z, .2 * math.sin(i * 2)); d.root.scale = (1.5,) * 3
        F.up(u); c(u, k)
    return up
def hill():
    G = hill_set(); c = shot(((19, 4, 47), (1, 46, 36)), ((37, -88, 52), (0, 16, 22)), (30, 27), .03, .06, .78)
    def up(u, k): G.breathe(u, 1.7, 3.0); c(u, k)
    return up
def face():
    G = town(houses=False); F = Fluff((-1, -40, 15), (6, 6, 9), 40, .16, 3, (-.6, -1.2, .3)); c = shot(((-9, -45, 11), (.5, -12, 18.5)), ((-6.5, -41, 11.5), (.5, -12, 18.2)), (30, 30))
    def up(u, k): G.breathe(u, 2.2, 3.0); F.up(u); c(u, k)
    return up
def sneeze():   # the old days: he wakes, sneezes, and town number two leaves
    G = town(); r = RG(9); H_ = [(cottage(0, 0, 0, 0, w, rf, s=1.5, seed=i, pil=False), r.uniform(-1, 1, 3), r.uniform(0, .5)) for i, (w, rf) in enumerate((('#f6e3c0', '#3f7fd0'), ('#ffd1c4', '#d8503f'), ('#fff3a8', '#4a9a6a'), ('#d6ecf7', '#8a5ac0'), ('#e6dcf8', '#e0912f')))]; tr = [(puff(0, 0, 0, 1.4, '#57b44a', i), r.uniform(-1, 1, 3), r.uniform(0, .5)) for i in range(8)]; D = [(Doll(**CROWD[i], face='loud'), r.uniform(-1, 1, 3), r.uniform(0, .4)) for i in range(4)]; F = Fluff((0, -42, 6), (6, 12, 6), 90, .12, 4, (0, -16, 1)); c = shot(((-.7, -54, 1.8), (0, -20, 13)), ((-.5, -56.0, 2.0), (0, -20, 12.4)), (24, 22)); m = blob(3.3, .7, 2.6, T('#4a1416', rough=.6), (0, -14.75, 10.2), .9, G.hd); blob(1.9, .5, .9, T('#e4606a', rough=.4), (0, -.35, -1.4), 1, m)
    def up(u, k):
        tb = TM['sneezed'] - T0['sneeze'] + .06; w = seg(u, tb - 1.0, tb - .08); b = seg(u, tb, tb + .15); q = max(0, u - tb) * .8; G.lid(.95 * ss(u, .1, .5) * (1 - ss(u, tb - .2, tb - .05))); G.hd.location = (0, 1.8 * eio(w) - 5.2 * eo(b) * math.exp(-q * 1.2), .8 * w); G.hd.rotation_euler = (-.16 * eio(w) + .30 * eo(b) * math.exp(-q * 1.0), 0, 0); m.scale = (1, 1, .35 + .65 * w); F.up(u * (.05 + b) if q else u * .05)
        for L, sp in ((H_, 1), (tr, 1.2), (D, 1.3)):
            for o, v, d in L: o = getattr(o, 'root', o); f = max(0, q - d * .5); sg_ = 1 if v[0] > 0 else -1; o.location = (sg_ * (3.0 + 4 * abs(v[0])) + sg_ * f * (1.2 + 4 * abs(v[0])), -31 + v[1] * 3 - f * 19 * sp, .1 + 10 * f * (1.25 + .8 * v[2]) - 3.0 * f * f); o.rotation_euler = (f * 3 * v[1], f * 4 * v[2], v[0] + f * 3)
        j = .22 * math.exp(-q * 1.6) * (q > 0); c(u, k); SC_().camera.location += Vector((j * math.sin(u * 61), 0, j * math.sin(u * 47)))
    return up
def crater():
    start(); s0 = lambda X, Y: -5.6 * np.clip(1 - (np.hypot(X - 1, Y - 13) / 10.5) ** 2, 0, 1) + 1.5 * np.exp(-((np.hypot(X - 1, Y - 13) - 11.6) / 1.7) ** 2) + .18 * np.sin(X * 1.7) * np.sin(Y * 1.3) * np.clip(1.4 - np.hypot(X - 1, Y - 13) / 12, 0, 1); m = M('crat'); n = m.new('TexNoise', i_Scale=.9, i_Detail=6.); geo = m.new('TexCoord').outputs['Object']; m.l.new(geo, n.inputs[0]); sp = m.new('SeparateXYZ'); m.l.new(geo, sp.inputs[0]); dx = m.math('SUBTRACT', sp.outputs[0], 1); dy = m.math('SUBTRACT', sp.outputs[1], 13); d = m.math('SQRT', m.math('ADD', m.math('MULTIPLY', dx, dx), m.math('MULTIPLY', dy, dy))); g_ = m.rng(m.math('ADD', d, m.math('MULTIPLY', n.outputs[0], 4)), 14.6, 14.8); m.l.new(m.mix(g_, m.mix(m.rng(n.outputs[0], .3, .7), C('#6a4228'), C('#b07a4a')), m.mix(m.rng(n.outputs[0], .3, .7), C('#4fa53e'), C('#83cf55'))), m.b.inputs['Base Color']); m.set(Roughness=.95)
    x = np.sign(np.linspace(-1, 1, 300)) * np.abs(np.linspace(-1, 1, 300)) ** 3 * 900; x = np.sort(np.r_[np.linspace(-26, 28, 200), x[np.abs(x) > 28]]); y = np.sort(np.r_[np.linspace(-14, 34, 180), x[x > 34], x[x < -14]]); X, Y = np.meshgrid(x, y, indexing='ij'); a, b = X.shape; mesh('cr', np.stack([X, Y, s0(X, Y)], -1).reshape(-1, 3), [(i * b + j, (i + 1) * b + j, (i + 1) * b + j + 1, i * b + j + 1) for i in range(a - 1) for j in range(b - 1)], finish(m))
    h = cottage(3.0, 13.5, -2.8, .5, '#ffd1c4', '#3f7fd0', s=1.7, pil=False); h.rotation_euler = (2.9, .35, .6); q = puff(-3.4, 13, -4.6, 1.4, '#86c84e', 3); q.rotation_euler = (.9, .7, 0); [ball(r_, T('#7a5238', rough=.95, coat=0), p, 9, sc=(1, .8, .7)) for r_, p in ((.5, (-1, 9, -3.9)), (.8, (4.8, 7.5, -3)), (.35, (1, 6.8, -2.8)), (.6, (-5, 9, -2.5)))]
    board([('TOWN 1', None), ('POP. 212', None)], (-1.35, -2.4, 0), .20, 1.75, .95, sz=.34); b2 = board([('TOWN 2', None), ('POP. 0', '#d8322a')], (1.05, -1.2, 0), -.18, 1.75, .95, sz=.34); [setattr(rbox((1.9, .03, .10), T('#d8322a', rough=.7), (0, -.13, 1.47), (0, g * .42, 0), bev=.2), 'parent', b2) for g in ((1,) if True else ())]; r = RG(4); P = np.c_[r.uniform(-7, 8, 5000), r.uniform(-9, 3, 5000)]; P = P[(np.hypot(P[:, 0] - 1, P[:, 1] - 13) > 14.2) & (P[:, 1] > -5.4)]; grass(np.c_[P, s0(P[:, 0], P[:, 1])], .26); [puff(x_, y_, 0, r.uniform(1.8, 3.2), '#57b44a', i) for i, (x_, y_) in enumerate(((-16, 26), (-22, 34), (19, 30), (26, 38), (-13, 40), (12, 44)))]; [cloud(x_, y_, z_, q_, i + 3) for i, (x_, y_, z_, q_) in enumerate(((-14, 60, 26, 4), (18, 80, 34, 5)))]
    D = Doll(**CROWD[1], face='flat'); F = Fluff((0, -2, 2), (3, 4, 2), 30, .05, 5); c = shot(((-.3, -7.6, 1.9), (-.1, 0, 1.45)), ((.1, -9.6, 7.4), (.5, 9, -1.6)), (26, 25), .012, .25, .95)
    def up(u, k): D.pose(head=(.25, 0, .3 * math.sin(u * 1.2))); D.at(2.6, .4, float(s0(np.array(2.6), np.array(.4))), 2.7); F.up(u); c(u, k)
    return up
def otis():
    G = town(); K = Doll(**KID); K.say('line'); e = hold(card('OTIS|AGE 11', .50, .34, .135), K, 'R', 1.95); D = cast([(4, 'scared'), (2, 'flat')]); F = Fluff((0, -46, 1.2), (1.8, 2, 1.4), 34, .032, 6); c = shot(((.5, -49.7, .80), (-.02, -46, 1.22)), ((.30, -49.0, .82), (-.02, -46, 1.22)), (29, 29))
    def up(u, k): G.breathe(u, 1, 3.4); K.pose(arm=((.45, .02), (.1 , .1)), fore=((1.52, .05), (.1, 0)), head=(0, .05 * math.sin(u * 2.5), .06)); K.at(0, -46, .09, .05); walkers(D, [(-1.7, -41), (1.6, -39.6)], u, .5); F.up(u); c(u, k, (0, -46.2, .9), 4)
    return up
def guess():
    G = town(); K = Doll(**KID); K.say('line'); D = cast([(3, 'flat'), (0, 'scared')]); F = Fluff((0, -46, 1.2), (1.5, 1.6, 1.2), 30, .028, 7); c = shot(((-.35, -47.75, 1.22), (.0, -46, 1.17)), ((-.14, -47.15, 1.22), (.0, -46, 1.20)), (29, 29))
    def up(u, k): G.breathe(u, 1, 3.4); s = ss(k, .55, .68); K.pose(arm=((.25 * s, .05 + .35 * s), (.25 * s, .05 + .35 * s)), fore=((1.1 * s, -.5 * s), (1.1 * s, -.5 * s)), head=(.02, .16 * s, -.12 + .2 * s), up=.012 * s); K.at(0, -46, .09, .05); walkers(D, [(-1.4, -42), (1.5, -41)], u, .5); F.up(u); c(u, k, (0, -46.18, 1.15), 4)
    return up
COP = dict(skin='#8a5434', top='#2f4a7a', leg='#22304c', hair='#1c1512', style='side', hat=None, sock=('#ffffff', '#5b7fe0'), face='flat', brow='#1c1512', sleeve='long')
def shoes():
    G = town(); wd = T('#5a6270', rough=.35, metallic=.6); z = .09; cx, cy = .55, -46.2; [cyl(.022, 1.25, wd, (cx + x, cy + y, z + .72)) for x in np.linspace(-.62, .62, 9) for y in (-.45, .45)]; [cyl(.022, 1.25, wd, (cx + x, cy + y, z + .72)) for x in (-.62, .62) for y in np.linspace(-.3, .3, 5)]; [rbox((1.36, 1.02, .08), wd, (cx, cy, z + q), bev=.2) for q in (.06, 1.36)]; red = T('#e23b3b', rough=.3, coat=.7); sole = T('#fff3dc', rough=.6)
    for g in (-1, 1): e = empty((cx + g * .22, cy - .12, z + .12)); e.rotation_euler = (0, 0, g * .12); e.scale = (1.7,) * 3; blob(.115, .24, .035, sole, (0, -.03, .03), .7, e); blob(.105, .20, .085, red, (0, -.06, .10), .8, e); blob(.095, .11, .20, red, (0, .07, .20), .7, e); [curve([(-.05, -.12 + i * .05, .175 + i * .03), (0, -.14 + i * .05, .195 + i * .03), (.05, -.12 + i * .05, .175 + i * .03)], .010, sole, e, 8) for i in range(3)]
    [setattr(o, 'location', (cx + x_, cy - .56, z + z_)) for o, x_, z_ in ((rbox((.92, .05, .32), T('#8a5a34', rough=.6), bev=.2), 0, 1.24), (rbox((.84, .06, .24), T('#fff6df', rough=.7), bev=.2), 0, 1.24), (text3d('GUILTY', .20, T('#d8322a', rough=.5), (0, 0, 0), (np.pi / 2, 0, 0)), 0, 1.24))]; [setattr(o, 'location', (cx, cy - .60, z + 1.24)) for o in [bpy.data.objects[-1]] if o.type == 'FONT']; P = Doll(**COP); c_ = T('#22304c', rough=.5); blob(.185, .18, .075, c_, (0, 0, .315), .6, P.head); blob(.12, .09, .012, T('#17120f', rough=.2, coat=1), (0, -.205, .270), .8, P.head); blob(.034, .012, .034, T('#e8b93a', metallic=.8, rough=.25), (0, -.185, .325), .9, P.head); F = Fluff((0, -47, 1.2), (1.8, 2, 1.4), 30, .03, 8); c = shot(((.45, -49.9, .72), (.12, -46, 1.12)), ((.25, -49.2, .72), (.12, -46, 1.10)), (29, 29))
    def up(u, k): G.breathe(u, 1, 3.4); P.pose(arm=((.1, .1), (.3, .02)), fore=((.2, 0), (.9, -.2)), head=(.18, 0, .5 + .1 * math.sin(u * 3))); P.at(-.68, -46.3, .09, -.18); F.up(u); c(u, k, (.2, -46.5, .7), 5)
    return up
def dog():
    G = town(); d = Dog(); d.root.scale = (1.55,) * 3; e = card('WOOF.', .44, .21, .14, stick=False); e.location = (0, -.315, -.20); e.parent = d.head; e.rotation_euler = (-.06, 0, 0); [curve([(g * .055, -.30, .055), (g * .10, -.31, -.05), (g * .17, -.318, -.16)], .006, T('#c08a54'), d.head, 8) for g in (-1, 1)]; K = Doll(**CROWD[4], face='flat'); K2 = Doll(**CROWD[5], face='sleep'); F = Fluff((0, -46, .8), (1.5, 2, 1.0), 30, .026, 9); c = shot(((.55, -49.1, .62), (.02, -46, .92)), ((.34, -48.5, .60), (.02, -46, .92)), (29, 29))
    def up(u, k): G.breathe(u, 1, 3.4); d.root.location = (0, -46.1, .09); d.root.rotation_euler = (0, 0, .15); d.head.rotation_euler = (.0 + .05 * math.sin(u * 4), 0, .06 * math.sin(u * 2)); d.tail.rotation_euler = (0, .7 * math.sin(u * 14), 0); K.pose(arm=((.0, .05), (0, .05)), head=(.35, 0, -.35)); K.at(-.95, -45.2, .09, .55); K2.tip(u * 5.5); K2.at(1.6, -41.5 - u * .4, .09); F.up(u); c(u, k, (0, -46.4, .6), 3.6)
    return up
def sock():
    G = town(giant=True); st = tex('ston', paint('ston', lambda n: _brick(n, '#f2e6cf', '#dcc9a8', '#b39c7a', 10, 5)), .5, .85, .5, .03, dirt=.2); x, y = 1.0, -44.0; z = .0; rbox((2.5, 2.5, 5.2), st, (x, y, 2.6), bev=.03); [rbox((.5, .5, 2.6), st, (x + a * 1.0, y + b * 1.0, 6.4), bev=.08) for a in (-1, 1) for b in (-1, 1)]; rbox((2.9, 2.9, .28), T('#fff3dc', rough=.6), (x, y, 5.25), bev=.2); rbox((2.9, 2.9, .28), T('#fff3dc', rough=.6), (x, y, 7.75), bev=.2); rf = mesh('sp', [(x - 1.6, y - 1.6, 7.9), (x + 1.6, y - 1.6, 7.9), (x + 1.6, y + 1.6, 7.9), (x - 1.6, y + 1.6, 7.9), (x, y, 11.2)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (3, 2, 1, 0)], T('#d8503f', rough=.45), False); blob(.2, .2, .2, T('#e8b93a', metallic=.8, rough=.2), (x, y, 11.3), 1); h = empty((x, y, 7.5)); P = smooth_path(np.array([(0, 0, -.15), (0, 0, -.8), (0, 0, -1.35), (.05, -.05, -1.72), (.32, -.12, -1.95), (.75, -.2, -1.95)], float), 40); so = stripes('bigso', '#ffffff', '#e23b3b', 3.6, 2); a = np.linspace(0, 1, 40); mesh('bs', rings(P, np.interp(a, [0, .08, .5, .72, .93, .98, 1], [.42, .40, .37, .42, .36, .22, .01]), 32), grid_faces(40, 32), so).parent = h; mesh('bc', rings(np.array([(.42 * math.cos(q), .42 * math.sin(q), -.12) for q in np.linspace(0, 6.283, 36)]), np.full(36, .09), 10), grid_faces(36, 10), T('#e23b3b', rough=.9, coat=0)).parent = h; cyl(.03, .5, T('#c08a54'), (0, 0, .08)).parent = h; rp = cyl(.03, 5.6, T('#d9b06a', rough=.8), (x - .2, y - 1.45, 4.4)); K = Doll(**CROWD[3], face='flat'); F = Fluff((0, -48, 5), (2.6, 3, 3), 34, .05, 10); c = shot(((-2.0, -52.4, 1.0), (.7, -44, 5.4)), ((-1.5, -51.5, 1.5), (.7, -44, 5.9)), (25, 26))
    def up(u, k): G.breathe(u, 1, 3.4); q = math.sin(u * 3.6); h.rotation_euler = (0, .42 * q, 0); K.pose(arm=((2.5 + .25 * q, -.05), (2.5 + .25 * q, -.05)), fore=((.2, 0), (.2, 0)), head=(-.45, 0, 0)); K.at(x - .2, y - 1.72, .09, math.pi); F.up(u); c(u, k)
    return up
def baby(i, bl):
    d = Doll(**{**CROWD[i % 6], 'style': 'side', 'beard': None, 'hat': None, 'top': bl, 'leg': '#ffffff'}, face='loud'); d.root.scale = (.62,) * 3; d.head.scale = (1.35,) * 3; return d
def babies():
    start(haze=900.); m = M('sea'); n = m.new('TexNoise', i_Scale=.9, i_Detail=5.); m.l.new(m.new('TexCoord').outputs['Object'], n.inputs[0]); m.set(Base_Color=C('#1f8fd6'), Roughness=.12, Coat_Weight=.4); b = m.new('Bump', i_Strength=.35, i_Distance=.3); m.l.new(n.outputs[0], b.inputs['Height']); m.l.new(b.outputs[0], m.b.inputs['Normal']); finish(m); X, Y = np.meshgrid(np.linspace(-26, 26, 150), np.linspace(-14, 60, 170), indexing='ij'); fc = [(i * 170 + j, (i + 1) * 170 + j, (i + 1) * 170 + j + 1, i * 170 + j + 1) for i in range(149) for j in range(169)]; W = lambda u: np.stack([X, Y, .16 * np.sin(X * .7 + u * 1.6) + .13 * np.sin(Y * .9 - u * 1.9 + X * .3) + .06 * np.sin(X * 1.9 - Y * 1.4 + u * 3)], -1).reshape(-1, 3); wv = mesh('sea', W(0), fc, m.m); terrain('far', lambda x, y: 0 * x - .35, m.m, 1., 16000, 80)
    e = empty(); pl = tex('hull', paint('hullw', lambda n: _boards(n, '#d8503f', '#e8644f', 5, 3)), .6, .5, .5, .02, dirt=.15); a = np.linspace(0, 1, 26); L = 2.6; hw = lambda t: 1.05 * np.sin(np.pi * np.clip(t * .82 + .13, 0, 1)) ** .6; V = []; [V.extend([((t - .5) * 2 * L, sd * hw(t) * q, z_ + .5 * (2 * t - 1) ** 4) for sd, q, z_ in ((-1, 1.0, .95), (-1, .82, .3), (-1, .35, -.25), (1, .35, -.25), (1, .82, .3), (1, 1.0, .95))]) for t in a]; h = mesh('hull', V, [(i * 6 + j, (i + 1) * 6 + j, (i + 1) * 6 + j + 1, i * 6 + j + 1) for i in range(25) for j in range(5)], pl); h.modifiers.new('s', 'SOLIDIFY').thickness = .09; h.parent = e; [curve([((t - .5) * 2 * L, sd * (hw(t) + .03), .99 + .5 * (2 * t - 1) ** 4) for t in a[::3]], .07, T('#fff3dc', rough=.5), e, 40) for sd in (-1, 1)]; rbox((4.4, 1.7, .08), T('#c08a54', rough=.7), (0, 0, .30)).parent = e; cyl(.06, 4.2, T('#8a5a34', rough=.6), (.1, .35, 2.3)).parent = e; sl = np.linspace(0, 1, 14); q = [[(.15 + x_ * 1.75 * (1 - .8 * z_), .35 - .55 * math.sin(math.pi * x_) * math.sin(math.pi * min(1, z_ + .2)), 1.75 + 2.5 * z_) for x_ in sl] for z_ in sl]; mesh('sail', np.array(q).reshape(-1, 3), grid_faces(14, 14, False), stripes('sail', '#ffffff', '#ffd23c', 1.4)).parent = e; text3d('MISS NOISY', .26, T('#fff3dc', rough=.5), (.1, -1.09, .62), (np.pi / 2, 0, 0)).parent = e
    B_ = [baby(i, c_) for i, c_ in enumerate(('#ffd1e0', '#bfe3fb', '#fff3a8', '#d3f0cf', '#e6dcf8', '#ffd1c4'))]; X_ = [(-1.7, -.35), (-1.05, .2), (-.45, -.42), (.35, .0), (.95, -.42), (1.65, .1)]; [setattr(d.root, 'parent', e) for d in B_]; tm = T('#bfe8ff', rough=.05, coat=1); td = [[blob(.018, .014, .026, tm, (0, 0, 0), 1, d.head) for _ in range(4)] for d in B_]; isl = blob(9, 6, 3.2, T('#4fa53e', rough=.95, coat=0), (13, 58, -.6), .9); [cloud(x_, y_, z_, q_, i + 7) for i, (x_, y_, z_, q_) in enumerate(((-13, 60, 21, 4), (15, 80, 32, 5), (-4, 120, 46, 7)))]; c = shot(((-1.0, -5.6, 2.1), (.05, 0, 1.45)), ((.6, -4.9, 2.1), (.05, 0, 1.40)), (27, 27))
    def up(u, k):
        move(wv, W(u)); e.location = (0, 0, .12 * math.sin(u * 1.7)); e.rotation_euler = (.05 * math.sin(u * 1.3), .06 * math.sin(u * 1.7 + 1), 0)
        for i, (d, (x, y)) in enumerate(zip(B_, X_)):
            v = u * 9 + i * 1.9; d.pose(arm=((2.7 + .3 * math.sin(v), -.60), (2.7 + .3 * math.cos(v), -.60)), fore=((.1, 0), (.1, 0)), leg=(1.35, 1.35), head=(-.22 + .10 * math.sin(v * .7), .12 * math.sin(v * .5), 0), up=.02 * math.sin(v)); d.root.location = (x, y, .72); d.root.rotation_euler = (0, 0, .25 * math.sin(i * 2.3)); d.body.location.z = .16
            for j, o in enumerate(td[i]): f = (u * 1.8 + j / 4 + i * .13) % 1; g = 1 if j % 2 else -1; o.location = (g * (.075 + .22 * f), -.17 - .05 * f, .19 + .28 * f - .62 * f * f)
        c(u, k)
    return up
UNCLE = dict(skin='#e8a478', top='#3f9a7a', leg='#6a4a32', hair='#3a2418', style='side', beard='#3a2418', sock=('#ffd23c', '#e23b3b'), fat=1.12)
def dish(): return lathe('dish', [(.001, .02), (.10, .02), (.12, .025), (.19, .055), (.195, .06), (.19, .045), (.12, .008), (.10, 0), (.001, 0)], T('#f4f8ff', rough=.12, coat=1), 40)
def plate():
    s = start(k=.55, power=0); wl = toy('kw', '#ffd98a', .85, 0, .3, sc=8); fl = tex('kfl', paint('kfl', lambda n: _check(n, '#fff3dc', '#e8894a')), .5, .4, .2, .01, dirt=.15, coat=.3); [rbox(z_, m_, l_, bev=.0) for z_, m_, l_ in (((8, .1, 5), wl, (0, 2.2, 2.5)), ((.1, 8, 5), wl, (-2.6, 0, 2.5)), ((.1, 8, 5), wl, (2.9, 0, 2.5)), ((8, 8, .1), fl, (0, 0, -.05)))]; cu = T('#4fb5c0', rough=.4); tp = T('#fff3dc', rough=.3)
    [(rbox((.78, .7, .9), cu, (x, 1.80, .45), bev=.03), rbox((.66, .04, .66), T('#6fcbd4', rough=.4), (x, 1.44, .47), bev=.3), ball(.035, T('#e8b93a', metallic=.8), (x + .22, 1.40, .70), 12)) for x in np.arange(-2.1, 2.6, .8)]; rbox((5.4, .82, .09), tp, (.1, 1.78, .94), bev=.2); [(rbox((.78, .42, .85), cu, (x, 1.95, 2.55), bev=.03), rbox((.66, .04, .7), T('#6fcbd4', rough=.4), (x, 1.72, 2.55), bev=.3)) for x in (-2.1, -1.3, 1.7, 2.5)]; W_ = rbox((1.5, .06, 1.1), T('#bfe3fb', em=1.5), (.2, 2.14, 2.35), bev=.1); [rbox(z_, tp, l_, bev=.2) for z_, l_ in (((1.66, .10, .1), (.2, 2.10, 2.92)), ((1.66, .10, .1), (.2, 2.10, 1.78)), ((.1, .10, 1.2), (-.6, 2.10, 2.35)), ((.1, .10, 1.2), (1.0, 2.10, 2.35)), ((.05, .1, 1.1), (.2, 2.1, 2.35)))]
    for i in range(6): q = dish(); q.location = (1.5, 1.75, 1.0 + i * .035)
    [cyl(.09, .20, T(c_, rough=.3, coat=.6), (x, 1.72, 1.09)) for x, c_ in ((-1.7, '#e2506a'), (-1.4, '#ffc22e'), (-1.1, '#4a9a6a'))]; [blob(.17, .13, .30, T('#ffffff', rough=.9, coat=0), (x, 1.36, .25), .6) for x in (-1.7, 2.2)]; board([('SILENCE', '#d8322a')], (-1.4, 2.06, 0), 0, 1.0, .4, sz=.26).location.z = .95; a = area((-1.2, -2.2, 3.6), (0, 0, .8), 1.6, 160, '#fff0d8'); area((.2, 1.6, 2.5), (0, 0, .8), 1.2, 60, '#cfe8ff')
    U = Doll(**UNCLE, face='scared'); U.say('o'); K = Doll(**KID | {'face': 'scared'}); K.say('o'); K.root.scale = (.82,) * 3; d = dish(); F = Fluff((0, 0, 1.3), (1.6, 1.4, 1.2), 26, .024, 11); c = shot(((-.25, -3.3, .55), (.05, 0, 1.0)), ((.05, -2.5, .40), (.05, 0, .82)), (27, 27))
    def up(u, k): q = eio(seg(u, .15, .9)); U.pose(arm=((1.25 + .25 * q, .10), (1.25 + .25 * q, .10)), fore=((.55, .1), (.55, .1)), head=(.10 + .30 * q, 0, -.05), body=(.10 * q, 0, 0)); U.at(.52, .35, 0, -.12); K.pose(arm=((2.2 * q, -.25), (2.2 * q, -.25)), fore=((.9 * q, .5 * q), (.9 * q, .5 * q)), head=(.1, 0, .35)); K.at(-.72, .55, 0, .35); d.location = (-.02, -.45, lerp(1.02, .16, seg(u, .10, 1.5) ** 1.5)); d.rotation_euler = (.9 + 1.5 * q, .4 + 1.2 * q, 0); F.up(u); c(u, k, tuple(d.location), 4)
    return up
def moon_set():
    start(sund=(-.6, -.7, .5), zen='#05060f', hor='#0a0d20', cloud=0, power=5.); world('#070918', '#04050c', .6); m = M('moon'); n = m.new('TexNoise', i_Scale=.7, i_Detail=6.); m.l.new(m.new('TexCoord').outputs['Object'], n.inputs[0]); m.l.new(m.mix(m.rng(n.outputs[0], .35, .65), C('#a9a69c'), C('#dedacb')), m.b.inputs['Base Color']); m.set(Roughness=.95); r = RG(6); K = r.normal(size=(60, 3)); K /= np.linalg.norm(K, axis=1)[:, None]; K = np.r_[K, [[.12, -.45, .88], [-.35, -.30, .89], [.42, -.62, .66], [-.2, -.75, .63]]]; q = r.uniform(.05, .20, 64); u = np.linspace(0, np.pi, 260)[:, None]; w = np.linspace(0, 2 * np.pi, 420, endpoint=False)[None]; D = np.stack([np.sin(u) * np.cos(w), np.sin(u) * np.sin(w), np.cos(u) * np.ones_like(w)], -1); h = np.zeros(D.shape[:2])
    for k_, qq in zip(K, q): d = np.arccos(np.clip(D @ k_, -1, 1)) / qq; h += qq * (np.where(d < 1, -.30 * (1 - d ** 2), 0) + .12 * np.exp(-((d - 1) / .18) ** 2))
    g = Ground(mesh('moon', (D * (6 + 6 * h[..., None] * .55)).reshape(-1, 3), [f[::-1] for f in grid_faces(260, 420)], m.m)); st = r.normal(size=(420, 3)); st /= np.linalg.norm(st, axis=1)[:, None]; [ball(r.uniform(.12, .42), T('#ffffff', em=3.), tuple(p * 160), 8) for p in st if p[1] > .15]
    ea = empty((3, 70, 31)); ob = ball(9, T('#2f86de', rough=.35), (0, 0, 0), 60); ob.parent = ea; r = RG(12)   # continents sit just above the water
    for i, (la, lo, s_) in enumerate(((-.15, -1.9, .5), (.45, -1.3, .42), (-.5, -1.15, .34), (.75, -2.2, .3), (.1, -.6, .4), (-.7, -2.1, .25), (.2, -2.7, .4))): 
        th = np.linspace(0, 6.283, 40, endpoint=False); z_ = np.array((math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la))); e1 = np.cross(z_, (0, 0, 1)); e1 /= np.linalg.norm(e1); e2 = np.cross(z_, e1); rr = s_ * (1 + .25 * np.sin(th * 3 + i) + .14 * np.sin(th * 5 + 2 * i) + .08 * np.sin(th * 9)); R_ = [np.array([z_ * 9.12] * 40)]
        for f, rad in ((.5, 9.14), (.9, 9.12), (1., 9.0)): v = z_ + f * rr[:, None] * (np.cos(th)[:, None] * e1 + np.sin(th)[:, None] * e2); R_.append(v / np.linalg.norm(v, axis=1)[:, None] * rad)
        o = mesh('cont', np.concatenate(R_), [f[::-1] for f in grid_faces(4, 40)], T('#57b44a', rough=.8, coat=0)); o.parent = ea
    for i in range(9): a, b = r.uniform(-.8, .9), r.uniform(-2.7, -.5); o = blob(.25, r.uniform(1.2, 2.4), r.uniform(.35, .6), T('#ffffff', rough=.9, coat=0), (9.5 * math.cos(a) * math.cos(b), 9.5 * math.cos(a) * math.sin(b), 9.5 * math.sin(a)), 1); o.parent = ea; o.rotation_euler = (0, -a, b)
    ea.rotation_euler = (0, .4, -.2); U = Doll(**UNCLE, face='smile'); pr = (-.62, -.48); z = g(*pr)[0].z; rd = T('#e2506a', rough=.5); wh = T('#ffffff'); [stripes for _ in ()]; ch = empty((pr[0], pr[1], z)); ch.rotation_euler = (0, 0, .35); [setattr(o, 'parent', ch) for o in (rbox((.46, .42, .06), stripes('dk', '#ffffff', '#e2506a', 9, 0), (0, 0, .22), bev=.3), rbox((.46, .06, .60), stripes('dk', '#ffffff', '#e2506a', 9, 0), (0, .27, .46), (-.32, 0, 0), bev=.3))]; [setattr(cyl(.018, .30, T('#c08a54'), (x, y, .10)), 'parent', ch) for x in (-.2, .2) for y in (-.18, .18)]; return g, U, ea
def moon():
    g, U, ea = moon_set(); z = g(.12, -.62)[0].z; c = shot(((-.6, -5.6, 7.0), (.35, 2, 7.6)), ((-.35, -4.2, 6.85), (.25, 2, 7.35)), (28, 28))
    def up(u, k): U.pose(arm=((.2, 2.35 + .35 * math.sin(u * 7)), (.1, .1)), fore=((.2, 0), (.4, 0)), head=(-.05, .08 * math.sin(u * 3), 0)); U.at(.12, -.62, z, .08); ea.rotation_euler[2] = -.2 + u * .03; c(u, k)
    return up
def moon2():
    g, U, ea = moon_set(); z = g(.12, -.62)[0].z; U.say('smile'); r = RG(3); P = [(dish(), r.uniform(-1, 1, 3), i) for i in range(10)]; [setattr(o, 'scale', (.72,) * 3) for o, _, _ in P]; bw = T('#f4f8ff', rough=.12, coat=1); sh = []
    for i in range(46): x, y = r.normal(.1, .75), r.normal(-1.15, .35); q, n = g(x, y); a = r.uniform(.03, .09); o = mesh('shd', [(0, 0, 0), (a, .2 * a, 0), (.6 * a, a, 0)], [(0, 1, 2)], bw, False); o.modifiers.new('s', 'SOLIDIFY').thickness = .012; o.location = q + Vector((0, 0, .015)); o.rotation_euler = (r.uniform(-.3, .3), r.uniform(-.3, .3), r.uniform(0, 6)); sh.append(o)
    pile = [dish() for _ in range(14)]; [(setattr(o, 'location', (.85 + .01 * math.sin(i * 5), -.70, g(.85, -.70)[0].z + i * .04))) for i, o in enumerate(pile)]; c = shot(((-.7, -4.3, 6.45), (.22, 0, 6.95)), ((-.35, -3.8, 6.5), (.22, 0, 6.90)), (28, 28))
    def up(u, k):
        v = u * 2 * math.pi / .8; U.pose(arm=((1.3 + .5 * math.sin(v), .1), (1.3 - .5 * math.sin(v), .1)), fore=((.4, 0), (.4, 0)), head=(.12, 0, .10 * math.sin(v))); U.at(.12, -.62, z, .05)
        for o, q, i in P: f = (u / 1.6 + i / 10) % 1; sd = -1 if i % 2 else 1; o.location = (.12 + sd * (.34 + .85 * f), -.95 - .12 * f * (1 + q[1]), z + .60 + 1.9 * f * (1 + .25 * q[2]) - 2.7 * f * f); o.rotation_euler = (f * 7 + i, f * 5 * q[0], 0)
        ea.rotation_euler[2] = -.2 + u * .03; c(u, k)
    return up
def night_town(giant=True, big=True):
    s = start(sund=(.5, -.6, .7), power=1.9, col='#a9c0ff', zen='#12226a', hor='#4a62b8', cloud=.20, k=.85, haze=300.); T3.W3.HAZE[:] = ['#1c2860', 260.]; return s
def fair():   # the street at night with lanterns strung across
    night_town(); ground(); clutter(); r = RG(2); W_ = ['#f6e3c0', '#ffd1c4', '#d6ecf7', '#fff3a8', '#e6dcf8', '#d3f0cf']; Rf = ['#d8503f', '#3f7fd0', '#e0912f', '#4a9a6a', '#8a5ac0']; [cottage(sd * 5.4, y, 0, -sd * 1.35, W_[(i * 2 + (sd > 0)) % 6], Rf[(i + 2 * (sd > 0)) % 5], ['#3f7fd0', '#e2506a', '#4a9a6a'][i % 3], 1.65, i * 2 + (sd > 0)) for i, y in enumerate(np.arange(-50, -27, 5.6)) for sd in (-1, 1)]; G = Giant(back=False); cs = ['#ffb03c', '#ff6a6a', '#6ad0ff', '#8aff9a', '#ffe06a', '#d08aff']; B_ = []
    for j, y in enumerate(np.arange(-49, -30, 3.1)):
        P = np.array([(x, y, 4.3 - 1.0 * (1 - (x / 4.4) ** 2)) for x in np.linspace(-4.4, 4.4, 24)]); curve(P, .012, T('#17120f'), None, 24)
        for i, x in enumerate(np.linspace(-3.8, 3.8, 9)): B_.append(ball(.13, T(cs[(i + j) % 6], em=3.2), (x, y, 4.3 - 1.0 * (1 - (x / 4.4) ** 2) - .16), 14))
    [point((x, y, 2.9), 26, c_, .5) for x, y, c_ in ((-1.8, -47, '#ffb46a'), (1.9, -45, '#ff9a8a'), (-1.6, -40, '#9ad0ff'), (1.6, -36, '#ffd08a'))]; [ball(r.uniform(.1, .28), T('#ffffff', em=2.5), (r.uniform(-120, 120), 150, r.uniform(10, 150)), 8) for _ in range(160)]; area((-4, -56, 10), (0, -20, 15), 8, 7000, '#ffc89a'); area((-3, -52.5, 5), (0, -46, .8), 2.4, 20, '#f4f6ff'); return G
def night():
    G = fair(); m = T('#ffffff', em=2.2); Z = []
    for i, (n, q) in enumerate((('Z', 1.6), ('Z', 2.4), ('Z', 3.4))): o = text3d(n, q * 1.9, m, (0, 0, 0), (np.pi / 2, 0, 0)); o.data.extrude = .22; o.data.bevel_depth = .06; Z.append(o)
    F = Fluff((0, -36, 7), (6, 8, 7), 60, .11, 13, (.1, -5, .4)); c = shot(((-2.8, -52.5, 1.6), (.8, -18, 13.5)), ((-1.8, -51.0, 1.6), (.8, -18, 13.2)), (24, 24))
    def up(u, k):
        G.breathe(u, 3.4, 2.4)
        for i, o in enumerate(Z): f = (u / 2.4 + i / 3) % 1; o.location = (1.5 + 3.0 * f + .6 * math.sin(f * 9), -26, 15 + 9.5 * f); o.scale = (min(1, f * 5) * (.6 + .5 * f) * min(1, (1 - f) * 6),) * 3; o.rotation_euler = (np.pi / 2, .25 * math.sin(f * 7 + i), 0)
        F.up(u); c(u, k)
    return up
def confetti(c, n=70, seed=3, box=(2.4, 2.4, 2.2)): return [Fluff(c, box, n // 5, .035, seed + i, (.1, 0, -.9), q) for i, q in enumerate(('#ff5a7a', '#ffd23c', '#5ad0ff', '#8aff7a', '#ffffff'))]
def party():
    G = fair(); D = [Doll(**CROWD[i % 6], face='loud') for i in (0, 1, 2, 3, 4, 5, 3, 0)]; [d.say('yell') for d in D]; X = [(-1.7, -46.5), (-.55, -47.2), (.65, -46.8), (1.75, -46.2), (-1.2, -44.6), (.1, -44.8), (1.2, -44.2), (2.6, -45.2)]; F = confetti((0, -47, 1.8)); c = shot(((-.5, -51.6, .55), (0, -46, 1.45)), ((.4, -50.8, .6), (0, -46, 1.45)), (25, 25))
    def up(u, k):
        G.breathe(u, 3, 2.4)
        for i, (d, (x, y)) in enumerate(zip(D, X)): v = u * 8.5 + i * 1.3; j = abs(math.sin(v)); d.pose(arm=((2.7 + .25 * math.sin(v), -.62), (2.7 - .25 * math.sin(v), -.62)), fore=((.3, 0), (.3, 0)), leg=(.35 * j, .35 * j), shin=(.7 * j, .7 * j), head=(-.12, .1 * math.sin(v * .5), 0)); d.at(x, y, .09 + .26 * j, .25 * math.sin(i))
        [f.up(u) for f in F]; c(u, k)
    return up
def chest():   # everything loud lives in one box until dark
    G = fair(); wd = tex('chw', paint('chw', lambda n: _boards(n, '#7a4c2a', '#a8703f', 5, 11)), .8, .6, .5, .01, dirt=.2); g_ = T('#e8b93a', metallic=.9, rough=.22); y = -46.9; [rbox(z_, m_, l_, bev=.12) for z_, m_, l_ in (((1.7, .08, .72), wd, (0, y - .46, .46)), ((1.7, .08, .72), wd, (0, y + .46, .46)), ((.08, .92, .72), wd, (-.81, y, .46)), ((.08, .92, .72), wd, (.81, y, .46)), ((1.7, .92, .08), wd, (0, y, .14)))]; [rbox((.10, .96 if 0 else .11, .80), g_, (x, y - .47, .46), bev=.2) for x in (-.80, .80)]; rbox((1.74, .10, .07), g_, (0, y - .48, .82), bev=.2); rbox((1.0, .03, .34), T('#fff6df', rough=.7), (0, y - .515, .47), bev=.3); text3d('NOISE', .27, T('#d8322a', rough=.5), (0, y - .54, .47), (np.pi / 2, 0, 0))
    lid = empty((0, y + .46, .84)); c_ = np.linspace(0, np.pi, 18); [setattr(o, 'parent', lid) for o in [mesh('lid', [(x, -.46 + .46 * math.cos(a), .34 * math.sin(a)) for x in (-.85, .85) for a in c_], [(i, i + 1, 19 + i, 18 + i) for i in range(17)] + [tuple(range(18)), tuple(range(35, 17, -1))], wd, False)] + [curve([(x, -.46 + .48 * math.cos(a), .36 * math.sin(a)) for a in c_], .045, g_, None, 24) for x in (-.80, 0, .80)]]
    point((0, y, .75), 14, '#ffd98a', .1); r = RG(5); cs = ['#ff5a7a', '#5ad0ff', '#ffd23c', '#8aff7a', '#d08aff']; IT = []
    for i in range(22):
        e = empty(); k = i % 4
        if k == 0: lathe('tr', [(.022, -.34), (.022, .10), (.035, .20), (.075, .29), (.135, .34), (.13, .345), (.06, .29), (.001, .20)], g_, 28).parent = e; curve([(0, 0, -.12), (.10, 0, -.10), (.10, 0, .06), (0, 0, .08)], .018, g_, e, 16)
        elif k == 1: lathe('bl', [(.001, .16), (.05, .155), (.08, .10), (.095, .0), (.14, -.07), (.13, -.075), (.001, -.05)], g_, 28).parent = e; ball(.03, T('#17120f'), (0, 0, -.08), 12).parent = e; cyl(.02, .12, T('#8a5a34'), (0, 0, .21)).parent = e
        elif k == 2: m = T(cs[i % 5], rough=.25, coat=.8); blob(.13, .13, .16, m, (0, 0, 0), 1, e); cap((0, 0, -.15), (0, 0, -.18), .02, .03, m, e); curve([(0, 0, -.18), (.03, 0, -.28), (-.02, 0, -.40)], .005, T('#ffffff'), e, 10)
        else: cyl(.13, .13, T(cs[(i + 2) % 5], rough=.3), (0, 0, 0)).parent = e; [setattr(cyl(.135, .02, T('#fff8ee'), (0, 0, z_)), 'parent', e) for z_ in (-.065, .065)]
        IT.append((e, r.uniform(-1, 1, 3), .10 + .035 * i, k))
    D = Doll(**CROWD[0], face='loud'); D.say('yell'); D2 = Doll(**CROWD[4], face='loud'); D2.say('yell'); F = confetti((0, -47, 1.7), 50, 11, (1.8, 1.4, 1.6)); c = shot(((-.7, -50.2, 1.35), (0, -46.9, 1.20)), ((.25, -49.5, 1.45), (0, -46.9, 1.35)), (26, 26))
    def up(u, k):
        G.breathe(u, 3, 2.4); q = eo(seg(u, .05, .35)); lid.rotation_euler = (-1.9 * q + .15 * math.sin(u * 20) * math.exp(-u * 3), 0, 0)
        for e, v, d, n in IT: f = max(0, u - d); e.location = (v[0] * (.25 + .75 * f), y + v[1] * .25 - .25 * f, .50 + (3.4 + .9 * v[2]) * f - (1.3 if n == 2 else 2.6) * f * f); e.rotation_euler = (f * 5 * v[1] * (n != 2), f * 6 * v[0] * (n != 2) + .2 * v[2], v[2] * 3); e.scale = (1.25 * min(1, .3 + f * 6),) * 3
        for d, x, ph in ((D, -1.32, 0), (D2, 1.32, 1)): v = u * 9 + ph; d.pose(arm=((2.75, -.6), (2.75, -.6)), head=(-.15, 0, 0)); d.at(x, y + .35, .09 + .16 * abs(math.sin(v)), .25 if x < 0 else -.25)
        [f.up(u) for f in F]; c(u, k)
    return up
def drums():
    G = fair(); D = Doll(**CROWD[3], face='loud'); D.say('yell'); r_ = T('#e23b3b', rough=.25, coat=.8); wh = T('#fff8ee', rough=.5); g_ = T('#e8b93a', metallic=.9, rough=.2); y = -47.0; K_ = [(cyl(q, h, r_, l), cyl(q * 1.03, .035, g_, (l[0], l[1], l[2] + h / 2)), cyl(q * .97, .04, wh, (l[0], l[1], l[2] + h / 2 + .01))) for q, h, l in ((.30, .30, (-.42, y - .55, .74)), (.30, .30, (.42, y - .55, .74)), (.34, .38, (.98, y - .25, .55)), (.26, .22, (-.98, y - .3, .84)))]; b = cyl(.46, .46, r_, (0, y - .62, .50), (np.pi / 2, 0, 0)); cyl(.45, .02, wh, (0, y - .86, .50), (np.pi / 2, 0, 0)); text3d('LOUD', .24, r_, (0, y - .875, .50), (np.pi / 2, 0, 0)); cy = [(cyl(.30, .015, g_, (g * 1.08, y - .15, 1.38)), cyl(.014, 1.3, T('#8a929c', metallic=.8), (g * 1.08, y - .15, .72))) for g in (-1, 1)]; ST = [cap((0, 0, 0), (0, 0, -.42), .016, .013, T('#c08a54'), None) for _ in 'RL']; [bag(o, D, sd, (0, 0, -.21), (-1.2, 0, 0)) for o, sd in zip(ST, 'RL')]; F = confetti((0, -47, 1.5), 50, 5, (1.8, 1.4, 1.6)); c = shot(((-.7, -49.9, .85), (0, -47, .98)), ((.1, -49.4, .8), (0, -47, .98)), (27, 27))
    def up(u, k): v = u * 19; D.pose(arm=((.85 + .45 * math.sin(v), .12), (.85 - .45 * math.sin(v), .12)), fore=((.7 + .3 * math.sin(v), 0), (.7 - .3 * math.sin(v), 0)), head=(.2 * math.sin(v * .5), .12 * math.sin(v * .25), 0)); D.at(0, -46.8, .30, 0); [setattr(a, 'rotation_euler', (.2 * math.sin(v + i), .15 * math.sin(v * 1.3), 0)) for i, (a, _) in enumerate(cy)]; [f.up(u) for f in F]; c(u, k)
    return up
def popcorn():
    G = fair(); D = Doll(**CROWD[4], face='loud'); D.say('yell'); rd, wh = T('#e23b3b', rough=.3, coat=.7), T('#fff8ee', rough=.5); y = -46.9; rbox((1.3, .8, .75), stripes('pcs', '#ffffff', '#e23b3b', 4.5, 0), (0, y, .46), bev=.06); gl = M('glas').set(Base_Color=C('#dff2ff'), Alpha=.16, Roughness=.05, Coat_Weight=1).m; [rbox((.05, .05, .85), rd, (x, y + q, 1.25), bev=.2) for x in (-.62, .62) for q in (-.36, .36)]; rbox((1.36, .86, .10), rd, (0, y, 1.70), bev=.3); rbox((1.36, .86, .06), rd, (0, y, .86), bev=.3); text3d('POP', .22, wh, (0, y - .44, 1.70 + .16), (np.pi / 2, 0, 0)); rbox((1.1, .06, .30), rd, (0, y - .40, 1.86), bev=.2); point((0, y - .1, 1.6), 7, '#ffe2b0', .1); r = RG(6); pm = T('#fff2c4', rough=.8, coat=0); pm2 = T('#ffd23c', rough=.6)
    def kern(): e = empty(); [setattr(blob(q, q, q * .9, pm, tuple(r.normal(0, .028, 3)), .9, None, 8, 10), 'parent', e) for q in (.036, .032, .034, .028)]; blob(.016, .016, .014, pm2, (0, 0, -.03), 1, e, 6, 8); return e
    [setattr(kern(), 'location', (r.uniform(-.55, .55), y + r.uniform(-.33, .33), .92 + .22 * r.random() ** 2)) for _ in range(150)]; P = [(kern(), r.uniform(-1, 1, 3), r.random()) for _ in range(70)]; c = shot(((.6, -49.7, 1.05), (.05, -46.9, 1.38)), ((.1, -49.2, 1.1), (.05, -46.9, 1.42)), (27, 27))
    def up(u, k):
        D.pose(arm=((2.8 + .25 * math.sin(u * 11), -.55), (2.8 - .25 * math.sin(u * 11), -.55)), fore=((.1, 0), (.1, 0)), head=(-.1, 0, .1 * math.sin(u * 6))); D.at(-.0, -46.15, .34, 0)
        for o, q, a in P: f = (u / .95 + a) % 1; o.location = (q[0] * (.3 + 1.1 * f), y - .1 + q[1] * .3 - .75 * f * abs(q[1]), 1.75 + (2.5 + q[2]) * f * 1.1 - 3.3 * f * f); o.rotation_euler = (f * 9 + a, f * 7 * q[0], 0); o.scale = (1.35,) * 3
        G.breathe(u, 3, 2.4); c(u, k)
    return up
MUM = dict(skin='#f0b88c', top='#8a5ac0', leg='#33415c', hair='#b0502c', style='long', sock=('#ffd23c', '#8a5ac0'), face='loud'); DAD = dict(skin='#e8a878', top='#d8503f', leg='#5a4632', hair='#4a2c1a', style='mop', sock=('#4a9a6a', '#ffffff'), face='loud', beard='#4a2c1a')
def fight():
    G = fair(); A, B = Doll(**MUM), Doll(**DAD); [d.say('yell') for d in (A, B)]; K = Doll(**KID); K.say('line'); rb = T('#c9a13a'); q = [text3d(s_, .16, T('#ffffff', rough=.6), (0, 0, 0)) for s_ in ()]; e = card('SINCE|2019', .62, .42, .17, '#d8322a'); hold(e, K, 'R', 1.95); L = []
    for i, (n, g) in enumerate((('BLAH', 1), ('BLAH!', -1), ('BLAH', 1), ('BLAH!', -1))): o = text3d(n, .17, T('#ffe14a' if g > 0 else '#ff7a6a', em=1.2), (0, 0, 0), (np.pi / 2, 0, 0)); o.data.extrude = .015; L.append((o, g, i / 4))
    F = confetti((0, -47, 1.5), 40, 9, (1.8, 1.4, 1.6)); c = shot(((0, -50.0, .95), (0, -46.8, 1.25)), ((0, -49.3, .95), (0, -46.8, 1.22)), (27, 27))
    def up(u, k):
        G.breathe(u, 3, 2.4)
        for d, x, yw, p in ((A, -.80, 1.05, 0), (B, .80, -1.05, 1.6)): v = u * 10 + p; d.pose(arm=((1.5 + .4 * math.sin(v), .1), (.9 + .5 * math.cos(v * .8), .2)), fore=((.5 + .3 * math.sin(v), 0), (1.0, 0)), head=(.10 + .08 * math.sin(v), 0, 0), body=(.08 * math.sin(v * .5), 0, 0)); d.at(x, -46.6, .09, yw)
        K.pose(arm=((.45, .04), (0, .06)), fore=((1.52, .05), (.1, 0)), head=(0, 0, .5 * math.sin(u * 2.4))); K.at(0, -46.95, .09, 0); K.root.scale = (.72,) * 3
        for o, g, a in L: f = (u / 1.5 + a) % 1; o.location = (g * (-.70 + .55 * f), -47.0 - .02 * g, 1.62 + .95 * f + .1 * math.sin(f * 8) + (.0 if g > 0 else .22)); o.scale = (min(1, f * 6) * (1 + .3 * f) * min(1, (1 - f) * 6),) * 3; o.rotation_euler = (np.pi / 2, g * .2 * math.sin(f * 6), 0)
        [f.up(u) for f in F]; c(u, k)
    return up
def nose_set():   # the platform under the giant's nose
    G = town(houses=True, cl=True); wd = tex('plk', paint('plk', lambda n: _boards(n, '#8a5a34', '#c08a54', 7, 5)), .35, .7, .6, .02, dirt=.2); z = 12.0; [rbox((1.16, 5.6, .22), wd, (x, -25.6, z - .11), (0, 0, 0), bev=.1) for x in np.arange(-4.2, 4.3, 1.2)]; [cyl(.16, z, wd, (x, y, z / 2)) for x in (-4.5, 4.5) for y in (-28.2, -23.2)]; [cyl(.05, 5.2, T('#d9b06a', rough=.8), (x, -25.6, z + h), (np.pi / 2, 0, 0)) for x in (-4.7, 4.7) for h in (.55, 1.0)]; [cyl(.07, 1.15, wd, (x, y, z + .57)) for x in (-4.7, 4.7) for y in (-28.2, -26.4, -24.6, -23.0)]
    board([('DAYS WITHOUT', None), ('A SNEEZE', None), ('14,610', '#d8322a')], (1.75, -23.6, z), -.22, 1.9, 1.3, sz=.28); return G, z
def swatter(sc=1.):
    e = empty(); cyl(.018, .62, T('#e23b3b', rough=.4), (0, 0, .31)).parent = e; m = T('#ff5a4a', rough=.4); [setattr(rbox((.018, .02, .34), m, (x, 0, .80)), 'parent', e) for x in np.linspace(-.13, .13, 7)]; [setattr(rbox((.28, .02, .018), m, (0, 0, zz)), 'parent', e) for zz in np.linspace(.64, .96, 8)]; mesh('sr', rings(np.array([(.16 * sup(math.cos(a), .5), 0, .80 + .19 * sup(math.sin(a), .5)) for a in np.linspace(0, 6.283, 40)]), np.full(40, .016), 8), grid_faces(40, 8), m).parent = e; e.scale = (sc,) * 3; return e
def job():
    G, z = nose_set(); K = Doll(**KID); K.say('line'); hold(swatter(.9), K, 'R', 1.75); F = Fluff((0, -27, z + 1.4), (2, 2, 1.8), 30, .03, 14); c = shot(((-.9, -29.4, z + .55), (.35, -22, z + 2.6)), ((-.55, -30.6, z + .75), (.35, -22, z + 3.0)), (25, 25))
    def up(u, k): G.breathe(u, 1.6, 3.0); K.pose(arm=((.60, .08), (0, .08)), fore=((1.25, .05), (.1, 0)), head=(-.04, 0, .16 * math.sin(u * 1.7))); K.at(-.15, -26.3, z, .08); F.up(u); c(u, k, (0, -26.5, z + .9), 7)
    return up
def fly(sc=1.):
    e = empty(); e.scale = (sc,) * 3; blob(.10, .15, .10, T('#1c2a24', rough=.2, coat=1), (0, 0, 0), 1, e); blob(.075, .07, .075, T('#16201c', rough=.2), (0, -.17, .01), 1, e); [blob(.045, .04, .055, T('#c02a2a', rough=.1, coat=1), (g * .05, -.20, .03), 1, e) for g in (-1, 1)]; w = M('wing').set(Base_Color=C('#dfeaf5'), Alpha=.45, Roughness=.15).m; W_ = []
    for g in (-1, 1): h = empty((g * .05, .02, .08), e); blob(.09, .19, .008, w, (g * .10, .10, 0), 1, h); W_.append(h)
    [curve([(g * .06, y, -.05), (g * .15, y * 1.2, -.05), (g * .19, y * 1.4, -.14)], .010, T('#1c2a24'), e, 6) for g in (-1, 1) for y in (-.08, .01, .10)]; return e, W_
def myhands(sw=True):   # your own block hands in yellow sleeves
    sk = T(KID['skin'], rough=.42, coat=.15); sl = T(KID['top'], rough=.6, coat=.08); H2 = []
    for g in (-1, 1): e = empty(); [setattr(o, 'parent', e) for o in (rbox((.17, .18, .62), sk, (0, 0, -.42), bev=.14), blob(.095, .10, .085, sk, (0, 0, -.02), .5), blob(.030, .036, .055, sk, (-g * .085, -.035, .0), .6), rbox((.195, .21, .40), sl, (0, 0, -.86), bev=.14))]; H2.append(e)
    if sw: s1 = swatter(.95); s1.parent = H2[1]; s1.location = (0, -.03, .02)
    return H2
def pov():
    G, z = nose_set(); H2 = myhands(); F, W_ = fly(1.3); fl = Fluff((0, -24.5, z + 3), (2.2, 1.6, 2.4), 26, .035, 15)
    def up(u, k):
        G.breathe(u, 1.6, 3.0); e = Vector((0, -27.6, z + 1.25)) + hh(u, .03); f = seg(k, 0, .97); p = Vector((-1.5, -25.0, z + 2.5)).lerp(Vector((.5, -23.9, z + 5.0)), f) + Vector((.8 * math.sin(u * 4.4), .3 * math.sin(u * 3), .55 * math.sin(u * 6.1))) * (1 - .8 * f); tg = Vector((0, -20, z + 3.9)).lerp(p, .35); cam(e, tg, 21, 1.2 * math.sin(u * 1.6)); fw = (tg - e).normalized(); rt = fw.cross(Vector((0, 0, 1))).normalized(); u_ = rt.cross(fw)
        sw = max(0, math.sin(u * 5.2)) ** 3; H2[1].location = e + fw * (.80 + .12 * sw) + rt * (.20 - .06 * sw) - u_ * (.36 - .06 * sw); H2[1].rotation_euler = (-.35 - .75 * sw, -.05, .10); H2[0].location = e + fw * .74 - rt * .27 - u_ * (.46 + .03 * math.sin(u * 5)); H2[0].rotation_euler = (-.5, .25, -.2)
        F.location = p; F.rotation_euler = (.2, .3 * math.sin(u * 7), 1.0 * math.sin(u * 3)); [setattr(w, 'rotation_euler', (0, g * (.4 + .7 * math.sin(u * 90)), 0)) for w, g in zip(W_, (-1, 1))]; fl.up(u)
    return up
def eye():   # the fly has landed; the eye opens
    a = TM['fly'] - T0['eye']; z_ = TM['flyend'] - T0['eye'] + .10
    G, z = nose_set(); K = Doll(**KID | {'face': 'scared'}); K.say('o'); hold(swatter(.9), K, 'R', 1.75); F, W_ = fly(4.2); p, n = G.sg(-.9, -40, 18.6, (0, 1, 0)); F.parent = G.hd; F.location = p + Vector((0, -.46, .22)); F.rotation_euler = (1.15, 0, .15); c = shot(((-1.5, -30.6, z + .60), (-.2, -20, z + 4.2)), ((-.4, -45.5, z + 3.4), (0, -20, z + 6.3)), (22, 34), .010, .42, .62); fl = Fluff((0, -27, z + 2), (2.4, 2, 2.4), 30, .035, 16)
    def up(u, k):
        G.breathe(u, 1 - .95 * ss(u, .5, 1.3), 3.0); q = eo(seg(u, z_, z_ + .22)); q -= .8 * pulse(u, z_ + .72, .07); G.lid(.85 * q, .95 * q); F.location = p + Vector((0, -.46, .22)) + Vector((.5, -1.6, 1.8)) * (1 - eio(seg(u, 0, .45))); K.pose(arm=((.60, .08), (0, .1 + .3 * q)), fore=((1.25, .05), (.1, 0)), head=(-.30 * ss(u, z_ + .25, z_ + .6), 0, lerp(.55 * math.sin(u * 4.2), 2.6, eio(seg(u, z_ + .25, z_ + .6))))); K.at(-.55, -26.9, z, .1); [setattr(w, 'rotation_euler', (0, g * (.15 + .12 * math.sin(u * (70 if u < .45 else 9))) , 0)) for w, g in zip(W_, (-1, 1))]; fl.up(u); c(u, k)
    return up
def _knitp(n):   # fat stitches in stripes
    y, x = np.mgrid[0:n, 0:n] / n; k = 16; u, v = x * k % 1, (y * k + .0) % 1; s = np.abs(u - .5) * 2; h = np.clip(1 - np.abs(((v + s * .55) % 1) - .5) * 2, 0, 1) ** .7 * np.clip(1.15 - np.abs(s - .5) * 1.6, 0, 1); b = (np.floor(y * 4) % 4).astype(int); P = np.array([hexc(c) for c in ('#d8503f', '#fff3dc', '#3f7fd0', '#ffc22e')]); return P[b] * (.55 + .5 * h[..., None]), h
def toe_set():
    start(); ground(road=False); m = gskin(); c0 = [(0, 0), (6.1, .8), (10.0, 1.8), (13.5, 3.2), (16.5, 5.0)]; R_ = [3.5, 2.1, 1.9, 1.7, 1.5]; Hh = [12.5, 11.0, 9.8, 8.6, 7.4]
    def f(X, Y, Z):
        d = ell(X, Y, Z, (6.5, 15, 1), (11.5, 11, 8))
        for (x, y), r_, h in zip(c0, R_, Hh): d = smin(d, capd(X, Y, Z, (x * .9 + .6, y + 9, 1), (x, y, h - r_), r_ * .9, r_), .9)
        return d
    o = sdf(f, (-7, -5, -1), (20, 27, 14), .3, m, 'foot'); v = np.zeros(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); attr(o, 'g', np.clip((v[:, 1] - 13) / 7, 0, 1)); attr(o, 'r', np.clip(1 - np.abs(v[:, 2] - 11) / 4, 0, 1) * .6); [blob(r_ * .58, .35, r_ * .62, T('#ffdcc4', rough=.2, coat=.6), (x, y - r_ * .93, h - r_ * .75), .75) for (x, y), r_, h in list(zip(c0, R_, Hh))[1:]]
    kn = tex('knit', paint('knit', _knitp), .30, .95, .9, .06, dirt=0); a = np.linspace(0, 6.283, 80, endpoint=False); pr = smooth_path(np.array([(r_, 0, z_) for r_, z_ in [(3.95, 5.3), (3.95, 6.6), (3.95, 8.6), (3.85, 10.2), (3.2, 11.9), (2.0, 13.0), (.05, 13.4)]], float), 40); lathe('cosy', [(max(.01, p[0]), p[2]) for p in pr], kn, 80); mesh('cuff', rings(np.array([(3.95 * math.cos(q), 3.95 * math.sin(q), 5.3) for q in a]), np.full(80, .5), 12), grid_faces(80, 12), kn); blob(.9, .9, .9, T('#ffffff', rough=.95, coat=0), (0, 0, 13.9), .95)
    g = Doll(skin='#f3c6a0', top='#c86a9a', leg='#8a5ac0', hair='#eceae6', style='bun', sock=('#ffffff', '#b06be0'), face='flat', brow='#cfcbc2', sleeve='long'); g.say('smile'); [mesh('gl', rings(np.array([(q * .062 + .042 * math.cos(a_), -.172, .185 + .042 * math.sin(a_)) for a_ in np.linspace(0, 6.283, 28)]), np.full(28, .0055), 8), grid_faces(28, 8), T('#e8b93a', metallic=.8, rough=.2)).__setattr__('parent', g.head) for q in (-1, 1)]; wd = T('#8a5a34', rough=.6); ch = empty((-3.0, -7.0, 0)); [setattr(o, 'parent', ch) for o in [rbox((.66, .55, .07), wd, (0, 0, .34)), rbox((.66, .07, .85), wd, (0, .30, .75))] + [mesh('rk', rings(np.array([(q * .29, u, .06 + .22 * u * u) for u in np.linspace(-.55, .55, 14)]), np.full(14, .035), 8), grid_faces(14, 8), wd) for q in (-1, 1)] + [cyl(.03, .30, wd, (x, y, .2)) for x in (-.29, .29) for y in (-.2, .2)] + [rbox((.05, .5, .05), wd, (x, -.0, .62)) for x in (-.36, .36)]]
    ball(1.25, tex('yarn', paint('knit', _knitp), .8, .95, .9, .05, dirt=0), (-.6, -6.6, 1.2), 40); yr = T('#d8503f', rough=.9, coat=0); curve([(-1.4, -6.9, .5), (-1.9, -7.4, .06), (-2.4, -7.5, .1), (-2.85, -7.42, .62)], .022, yr, None, 24); sw = [(-3.0 + .02 * i, -7.42, 0) for i in range(1)]; kn2 = tex('kn2', paint('knit', _knitp), 1.6, .95, .9, .02, dirt=0); th = np.linspace(-1.2, 1.2, 14); sq = mesh('kw', [(.22 * math.sin(a_), -.02 * math.cos(a_ * 3) - .05, -z_) for z_ in np.linspace(0, .42, 8) for a_ in th], grid_faces(8, 14, False), kn2); sq.modifiers.new('s', 'SOLIDIFY').thickness = .03; sq.parent = ch; sq.location = (0, -.42, .78)
    N_ = [cyl(.014, .50, T('#c9a13a', metallic=.6), (0, 0, 0)) for _ in (0, 1)]; [(setattr(n, 'parent', g.fore[sd]), setattr(n, 'location', (0, -.06, -.26))) for n, sd in zip(N_, 'RL')]; r = RG(4); [puff(x, y, 0, r.uniform(1.4, 2.6), r.choice(['#3f9a42', '#86c84e']), i) for i, (x, y) in enumerate(((-16, 14), (-22, 24), (24, 26), (28, 14), (-11, 30), (-30, 36)))]; P = np.c_[r.uniform(-16, 18, 4600), r.uniform(-19, 0, 4600), np.zeros(4600)]; area((-6, -13, 4), (-3, -7, .9), 2.5, 170, '#fff0d8'); area((-4.5, -9.5, .9), (-1.0, 0, 6), 3.0, 420, '#ffe0c8'); P = P[(np.hypot(P[:, 0], P[:, 1]) > 4.3)]; grass(P[~((np.abs(P[:, 0] + 3) < .8) & (np.abs(P[:, 1] + 7.2) < .9))], .36); [cloud(x, y, z_, q, i) for i, (x, y, z_, q) in enumerate(((-16, 60, 34, 5), (22, 70, 42, 6)))]
    def up(u): w = math.sin(u * 9); g.pose(arm=((.62 + .08 * w, -.02), (.62 - .08 * w, -.02)), fore=((.95, .35), (.95, .35)), leg=(1.5, 1.5), shin=(1.4, 1.4), head=(.20, 0, .04 * w)); g.root.location = (0, -.02, -.10); g.root.parent = ch; ch.rotation_euler = (.05 * math.sin(u * 2), 0, .30); [setattr(n, 'rotation_euler', (1.2 + .2 * w * q, .5 * q, 0)) for n, q in zip(N_, (1, -1))]
    return up
def gran():
    k_ = toe_set(); F = Fluff((-3, -8, 1.2), (1.4, 1.5, 1.2), 26, .026, 17); c = shot(((-3.9, -10.4, .85), (-2.85, -7, .82)), ((-3.75, -9.8, .9), (-2.85, -7, .84)), (30, 30))
    def up(u, k): k_(u); F.up(u); c(u, k, (-3, -7.3, .8), 4)
    return up
def toe():
    k_ = toe_set(); F = Fluff((-3, -12, 3), (4, 4, 3), 30, .06, 18); c = shot(((-3.9, -11.6, 1.1), (-2.0, -4, 2.0)), ((-7.0, -25, 3.0), (1.0, 0, 6.8)), (30, 27), .012, 0, .8)
    def up(u, k): k_(u); F.up(u); c(u, k)
    return up
def nine():
    k_ = toe_set(); c = shot(((-9, -17, 8), (1.0, 0, 9.2)), ((2, -17.5, 7.5), (11.5, 3, 7.6)), (28, 28), .012, .1, .95)
    def up(u, k): k_(u); c(u, k)
    return up
def _wrap(n, f):
    a, b = next((a, b) for m, a, b in CUT if m == n)
    def mk(): g = f(); return lambda t: g(t - a, seg(t, a, b))
    return mk
SC = {n: _wrap(n, globals()[n]) for n, _, _ in CUT}
