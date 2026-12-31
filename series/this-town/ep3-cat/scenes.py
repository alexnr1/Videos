"""In this town, nobody owns a cat. The cat owns us. Every shot is f() -> up(u, k): u = seconds into the shot, k = 0..1."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from world import *
TM = json.load(open(H3 + '/timing.json')); CUT = [(n, a, (TM['shots'] + [[0, TM['end']]])[i + 1][1]) for i, (n, a) in enumerate(TM['shots'])]; T0 = {n: a for n, a, _ in CUT}; LN = TM['lines']
CAPY = dict(never=.565, still=.74, law=.82, secret=.72, grandma=.78, truck=.80, stadium=.80, mayor=.80, plates=.80, box=.80, dawn=.82, leftbit=.80, end=.80, dadno=.80, nudge=.80, pick=.80, nobody=.80, rake=.80, shelf=.82, car=.80, school=.80)
V = Vector; sin, cos, pi = math.sin, math.cos, math.pi
def shot(e0, e1, lens=(30, 30), sway=.010, a=0., b=1., e=eio):   # camera from (place, target) to (place, target)
    def f(u, k, foc=None, fs=2.4, j=(0, 0)): q = e(seg(k, a, b)); p, g = V(e0[0]).lerp(V(e1[0]), q), V(e0[1]).lerp(V(e1[1]), q); d = (g - p).length; s = V((j[0], 0, j[1])); cam(p + hh(u, sway) + s, g + hh(u, sway * d / 12, 3) + s, lerp(lens[0], lens[1], q), focus=foc, f=fs)
    return f
def quake(u, t, a, w=.35, f=47): return (0, 0) if u < t else (a * math.exp(-(u - t) / w) * sin(u * f), a * math.exp(-(u - t) / w) * sin(u * f * 1.31 + 1))
curl_tail = lambda i: (0, 0, -.33 if i else 3.75)
sit_tail = lambda u, a=.12: (lambda i: (0, 0, (.95 if i == 0 else .50) + a * sin(u * 2.4 - i * .55)))
def swish(u, a=.22, up=.0): return lambda i: (up + (.12 if i else .25), 0, a * sin(u * 3.2 - i * .5))
def lawn(x0, x1, y0, y1, n=1500, s=.9, seed=3, fl=60, not_=None):   # real grass and flowers near the camera
    r = RG(seed); P = np.c_[r.uniform(x0, x1, n), r.uniform(y0, y1, n), np.zeros(n)]; q = (np.abs((P[:, 1] + 82 - 6.4 + 6.5) % 13 - 6.5) > 1.7) & (np.abs((P[:, 0] + 104 - 6.4 + 13) % 26 - 13) > 1.7); P = P[q]; P = P[~not_(P)] if not_ else P
    grass(np.repeat(P, 3, 0) + np.c_[r.uniform(-.5, .5, (3 * len(P), 2)), np.zeros(3 * len(P))], s * .42, ('#3f9f36', '#84d24e'), seed); c = ['#ffffff', '#ffd23c', '#ff7aa0', '#b06be0']; F = P[r.choice(len(P), min(fl, len(P)), replace=False)]; [many(f'flw{i}', fuse(('flw', i), lambda i=i: (cyl(.02, .5, T('#3f9f36'), (0, 0, .25)), [ball(.09, T(c[i], rough=.6), (.12 * cos(a), .12 * sin(a), .52), 10) for a in np.linspace(0, 5.03, 5)], ball(.08, T('#ffb020'), (0, 0, .56), 10))), F[i::4], r.uniform(.7, 1.1, len(F[i::4])), None, .2, i) for i in range(4)]
def zcat(w, x, y, z=0, yaw=0): w.cat.root.location = (x, y, z); w.cat.root.rotation_euler = (0, 0, yaw); return w.cat
def mouths(d, u, a, b, rest='line', set_=('o', 'yell', 'o', 'line')): d.say(rest if not a <= u < b else set_[int((u - a) * 11) % len(set_)])
def folk(i, face='flat', s=1.7): return person(FOLK[i % 8], face, s)
def hook():
    w = World('sit'); c = zcat(w, 4, 100); r = RG(1); D = [folk(i, f) for i, f in ((0, 'flat'), (3, 'calm'), (4, 'flat'), (6, 'scared'))]; X = [(4.9, -87.6), (8.2, -86.0), (6.0, -81), (8.6, -77)]; cr = Crowd(np.c_[6.4 + r.uniform(-1.3, 1.3, 40), r.uniform(-72, 40, 40), np.full(40, .1)], 0, 1.7, ('walk', 'walk2'), hop=.12, sp=14); lawn(-4, 17, -98, -70, 1700)
    cm = shot(((6, -32, 74), (4, 90, 76)), ((6.6, -97.4, 2.6), (5.0, 60, 32)), (25, 22), .02, .10, .86); c.tail(sit_tail(0))
    def up(u, k):
        q = ss(u, .0, 1.5); c.breathe(u); c.look(.10 * sin(u * 1.4), .30 * q + .05, .16 * q - .04, (0, -.5 * q, -.55 * q)); c.eyes(1 - .97 * pulse(u, 1.55, .07), .38 + .25 * ss(u, .2, 1.0), (0, -.12 * q)); c.ears(.25 * pulse(u, .5, .1), .2 * pulse(u, .7, .1)); c.tail(sit_tail(u)); cr.up(u, (0, -1.4))
        for i, (d, (x, y)) in enumerate(zip(D, X)): a = sin(u * 9 + i * 2); d.pose(arm=((.6 * a, .05), (-.6 * a, .05)), leg=(-.5 * a, .5 * a), shin=(max(0, .5 * a), max(0, -.5 * a)), head=(0, 0, .1 * a)); d.at(x, y - u * 1.0, .1); blink(d, u, i)
        cm(u, k)
    return up
def owns():
    w = World('sit', clear=[((6, -14), 30)]); c = zcat(w, 6, 6, -62); D = [folk(i, f, 1.7) for i, f in ((5, 'flat'), (0, 'flat'), (1, 'flat'), (4, 'flat'), (3, 'flat'))]; X = [(5.4, -82.6), (4.5, -84.8), (6.4, -85.3), (8.3, -84.7), (7.5, -82.6)]; lawn(-6, 19, -91, -70, 1500); cm = shot(((6.4, -93.2, 1.9), (6.3, -80, 3.6)), ((6.4, -91.6, 1.9), (6.3, -80, 3.4)), (24, 24))
    def up(u, k):
        z = -62 + 8 * eo(u / .5); c.root.location.z = z; c.look(.05 * sin(u * 2), .18, .05, (0, 0, 0)); c.eyes(1, .45, (0, -.3)); c.mouth(0)
        for i, (d, (x, y)) in enumerate(zip(D, X)): h = .10 * abs(sin(max(0, u - i * .06) * 9)) * math.exp(-u * 1.5); d.pose(arm=((.05, .04), (.05, .04)), head=(0, .05 * sin(u * 3 + i), .05 * sin(i * 3))); d.at(x, y, .1 + h, .04 * (2 - i)); d.bell.rotation_euler = (0, .8 * sin(u * 16 + i) * math.exp(-u), 0); blink(d, u, i * .5)
        cm(u, k)
    return up
def zzz(S, P, s=1.):
    O = [word('Z', q, '#ffffff', (0, 0, 0), deep=.5, em=.25) for q in (6 * s, 9 * s, 13 * s)]
    def up(u): [(setattr(o, 'location', (P[0] + i * 9 * s + 2 * sin(u * 2 + i), P[1], P[2] + i * 9 * s + 4 * u)), setattr(o, 'rotation_euler', (pi / 2, .15 * sin(u * 2 + i), 0))) for i, o in enumerate(O)]
    return up
def sleeps():
    w = World('curl', 13.); c = zcat(w, 0, 128, 0); c.eyes(0, .3); c.look(.12, .05, .10); c.tail(curl_tail); z = zzz(1, (30, 40, 44), 1.1); cm = shot(((30, -150, 62), (2, 70, 26)), ((16, -128, 52), (2, 70, 28)), (27, 28), .02)
    def up(u, k): c.breathe(u, 1.8, 2.6); z(u); cm(u, k)
    return up
def eye():
    w = World('sit', clear=[((-4, -8), 30)]); c = zcat(w, -8, 4, -66); D = folk(6, 'scared', 1.9); L = empty(); [setattr(o, 'parent', L) for o in [cap((g * .25, -2.6, 0), (g * .25, 2.6, 0), .05, .05, T('#d9b06a', rough=.6)) for g in (-1, 1)] + [cap((-.25, y, 0), (.25, y, 0), .04, .04, T('#d9b06a', rough=.6)) for y in np.linspace(-2.3, 2.3, 9)]]; lawn(-4, 17, -92, -66, 1500); cm = shot(((5.6, -90, 2.2), (2.6, -60, 6.6)), ((5.9, -87.5, 2.4), (.6, -50, 8.4)), (25, 27))
    def up(u, k):
        tb = .78; q = ss(u, tb, tb + .12); c.breathe(u, 1); c.look(-.05, .10, .05, (0, 0, .05 * sin(u * 2))); c.eyes(q, .16 + .25 * (1 - q), (.10 * q, -.22), o2=.0 + ss(u, tb + .28, tb + .4)); x = 7.6 - min(u, tb) * 2.0; f = u < tb
        D.tip(min(u, tb) * 8, .8); D.pose(arm=((2.6, .1), (2.6, .1)), fore=((.3, 0), (.3, 0)), leg=(.7 * max(0, sin(min(u, tb) * 8)), .7 * max(0, -sin(min(u, tb) * 8))), shin=(.8, .8) if f else (.3, .1), head=(0, 0, 0 if f else -.5), up=0); D.at(x, -80.5, .1, -1.35 if f else -.35); L.location = (x, -80.5, 3.75); L.rotation_euler = (0, 0, pi / 2 - .1); cm(u, k)
    return up
def room(w=9., d=7., h=5.2, wall='#8fc7e8', floor='#c98a54', win=None, dado='#ffffff', wx=0., wz=2.9, col='#fff4d8', pw=520):   # a toy room open to the camera (-y). win = (w, h) hole in the back wall
    start(cloud=.05, haze=9000.); y = d / 2; wl = T(wall, rough=.85, coat=0); B_((w + 1, d + 6, .3), floor, (0, -2, -.15)); [B_((.05, d + 6, .02), '#8a5a34', (q, -2, .01)) for q in np.arange(-w / 2, w / 2, .8)]
    if win: a, b = win; [rbox(s, wl, l, bev=.01) for s, l in ((((w - a) / 2 + wx, .3, h), (-w / 4 - a / 4 + wx / 2, y, h / 2)), (((w - a) / 2 - wx, .3, h), (w / 4 + a / 4 + wx / 2, y, h / 2)), ((a, .3, wz - b / 2), (wx, y, (wz - b / 2) / 2)), ((a, .3, h - wz - b / 2), (wx, y, h - (h - wz - b / 2) / 2)))]; [B_(s, dado, l, .1) for s, l in (((a + .5, .5, .25), (wx, y, wz + b / 2 + .1)), ((a + .7, .8, .25), (wx, y - .1, wz - b / 2 - .1)), ((.25, .5, b), (wx - a / 2 - .1, y, wz)), ((.25, .5, b), (wx + a / 2 + .1, y, wz)))]
    else: rbox((w, .3, h), wl, (0, y, h / 2), bev=.01)
    [rbox((.3, d + 6, h), wl, (g * w / 2, -2, h / 2), bev=.01) for g in (-1, 1)]; B_((w, .4, .35), dado, (0, y - .05, .18)); [B_((.4, d, .35), dado, (g * (w / 2 - .05), 0, .18)) for g in (-1, 1)]
    [blob(.10, .02, .10, T(dado, rough=.8), (x, y - .16, z), 1) for x in np.arange(-w / 2 + .6, w / 2, 1.1) for z in np.arange(1., h, 1.1) if not win or abs(x - wx) > win[0] / 2 + .3 or abs(z - wz) > win[1] / 2 + .3]; area((-2, -5, h + 1.5), (0, 0, 1.4), 5, pw, col); return y
def dawn():
    y = room(9, 7, 10, '#5a78c8', win=(6.2, 3.7), wz=4.0, col='#ffd9b8', pw=640); area((0, 7.5, 6), (0, 0, 2), 6, 420, '#ff9a6a'); c = Cat('sit', 5.); ey = c.hp + V((.92, -1.26, .20)) * 1.17; c.root.location = (-ey.x * 5, y + 5.4 - ey.y * 5, 4.2 - ey.z * 5); K = person(KID, 'flat', 2.3, True); bl = T('#ffc22e', rough=.85, coat=0); B_((3.6, 4.8, .8), '#ffffff', (0, 0, .75), .25); blob(1.75, 1.9, .55, bl, (0, -.9, 1.15), .55); [blob(.13, .02, .13, T('#ffffff'), (a, -2.72 + .12 * abs(a), 1.1), 1) for a in (-1.2, -.6, 0, .6, 1.2)]; B_((3.9, .3, 2.2), '#9a5a34', (0, 2.5, 1.2), .1); B_((3.9, .3, 1.2), '#9a5a34', (0, -2.75, .6), .1); blob(1.1, .5, .5, T('#ffffff', rough=.9, coat=0), (0, 1.7, 1.55), .6)
    B_((1.3, 1.2, 1.3), '#e8743c', (2.9, .6, .65), .06); B_((1.15, .5, .68), '#1c2030', (2.9, .3, 1.68), .2); word('5:00', .42, '#ff4a3a', (2.9, .04, 1.55), deep=.01, em=2.5); K.root.location = (0, .75, .45); cl = lambda x: None; cm = shot(((.5, -8.6, 2.9), (.1, 1, 2.9)), ((.2, -6.4, 2.9), (0, 1, 3.0)), (27, 27))
    def up(u, k):
        b = 1 - ss(u, .55, .80) if u < 1.5 else 0; c.eyes(ss(u, .10, .38) * (1 - .98 * pulse(u, 1.25, .08)), .25 + .55 * ss(u, 1.3, 1.9), (.10 * sin(u * 3), -.05)); K.pose(arm=((.5, .1), (.5, .1)), fore=((.5, 0), (.5, 0)), head=(.22 * (1 - ss(u, .7, .9)), .06 * sin(u), 0)); K.at(0, .75, .45, 0); q = ss(u, .75, .9) * (1 - .92 * pulse(u, 1.7, .06)); [setattr(e, 'scale', (1.34, 1, .10 + 1.24 * q)) for e in K.eye]; cm(u, k)
    return up
def meow():
    w = World('sit', dawn=True, clear=[((4, -4), 32)]); c = zcat(w, 5, 6, -52); r = RG(5); D = [(folk(i, 'loud', 1.7), r.uniform(-1, 1, 3)) for i in range(7)]; hs = [(put(m_house(i * 5 % 24), 0, 0, 0, 0, 1.4), r.uniform(-1, 1, 3)) for i in range(3)]; F = Fluff((6, -80, 7), (13, 16, 8), 130, .16, 4, (0, -26, 2)); cm = shot(((6.4, -93, 2.4), (5, -30, 27)), ((6.4, -95, 2.4), (5, -30, 25)), (22, 21)); env = [(put(m_tree(i), 0, 0, 0, 0, 1.4), r.uniform(-1, 1, 3)) for i in range(5)]
    def up(u, k):
        m = eo(u / .16) * (1 - .25 * ss(u, .85, 1.1)); c.mouth(.95 * m); c.eyes(1 - .8 * m, .1); c.look(0, -.10 * m + .12, .03 * sin(u * 40), (0, -.4 * m, 0)); c.ears(-.35 * m, -.35 * m); F.up(u)
        for i, (d, v) in enumerate(D): f = max(0, u - .05 * i); d.pose(arm=((2.7, .6), (2.5, .6)), leg=(-.7 * sin(u * 14 + i), .7 * sin(u * 14 + i)), shin=(.4, .4)); d.at(6.4 + (1 if v[0] > 0 else -1) * (2.2 + 3 * abs(v[0]) + 5 * f), -74 - v[1] * 3 - 17 * f, 2 + 3 * abs(v[2]) + 5 * f - 1.5 * f * f); d.root.rotation_euler = (1.2 + v[1] + 3 * f, v[0] * 2 * f, v[2] * 3)
        for L, zz in ((hs, 1), (env, 2)):
            for i, (o, v) in enumerate(L): f = max(0, u - .04 * i); sd = 1 if (i + zz) % 2 else -1; o.location = (6.4 + sd * (8 + 5 * f), -62 - 24 * f - 4 * v[1], 1 + 8 * f + 3 * abs(v[2])); o.rotation_euler = (f * 3 * v[0], f * 4 * v[1], v[2] + f * 3)
        cm(u, k, j=quake(u, 0, .16, .8))
    return up
def line_(P, n, jit=.5, seed=0): Q = smooth_path(np.array([(x, y, .1) for x, y in P], float), n); r = RG(seed); Q[:, :2] += r.normal(0, jit, (n, 2)); d = np.gradient(Q, axis=0); return Q, np.arctan2(d[:, 0], -d[:, 1])
def ramp(a):   # a wooden slide up to the bowl's edge
    e = empty((*BOWL, 0)); e.rotation_euler = (0, 0, a); wd = T('#d9a860', rough=.7); o = B_((3.4, 17, .4), wd, (0, -31.0, 5.4), rot=(-math.atan2(10, 15.5) * -1, 0, 0)); o.parent = e; [setattr(B_((.3, .3, h), '#a8743c', (g * 1.5, y, h / 2)), 'parent', e) for g in (-1, 1) for y, h in ((-25, 8.6), (-29, 6), (-33, 3.4))]; return e
def fill():
    w = World('sit', bw=.55, clear=[((-30, 6), 45)], skip=('school',)); c = zcat(w, -26, 100); r = RG(6); bx, by = BOWL; A = [-1.0, -.35, .35, 1.0, 2.0, -2.0]; [ramp(a) for a in A]; P, Y = [], []
    for i, a in enumerate(A): s, d = sin(a), -cos(a); Q = [(bx + s * q + 5 * sin(q * .12 + i) * (q > 45), by + d * q) for q in (118, 95, 75, 58, 40)]; p, yy = line_(Q, 190, 1.2, i); P.append(p); Y.append(yy); n = 16; t = np.linspace(0, 1, n); p = np.c_[bx + s * lerp(39, 24, t), by + d * lerp(39, 24, t), lerp(.8, 10.6, t)]; P.append(p); Y.append(np.full(n, math.atan2(-s, d) + pi if False else math.atan2(-s, d)))
    P = np.concatenate(P); Y = np.concatenate(Y); k = P[:, 0] < 80; cr = Crowd(P[k], Y[k], 1.75, ('carry', 'walk'), sack=False, hop=.45, sp=15); a = r.uniform(0, 6.28, 260); q = r.uniform(26, 36, 260); cr2 = Crowd(np.c_[bx + q * np.cos(a), by + q * np.sin(a), 0 * a + .1], r.uniform(0, 6.28, 260), 1.75, ('cheer', 'stand'), hop=.5, sp=13); fs = [(put(fishy() if i % 2 else fishy2(), 0, 0, 0, 0, 1.6), A[i % 6] + r.normal(0, .05), r.random(), r.uniform(-1, 1, 3)) for i in range(150)]; cm = shot(((-14, -96, 50), (-30, 10, 22)), ((-34, -74, 36), (-30, 14, 25)), (25, 25), .03); c.look(.02, .30, 0)
    def up(u, k):
        cr.up(u); cr2.up(u); c.tail(sit_tail(u, .3)); c.eyes(1, .6, (0, -.35)); c.breathe(u); c.look(.04 * sin(u * 2), .30, .06 * sin(u * 3))
        for o, a, ph, v in fs: t = (ph + u * 1.1) % 1; R = lerp(23, 9 + 5 * v[0], t); o.location = (bx + sin(a) * R + v[1] * 2 * t, by - cos(a) * R, 11 + 7 * t - 11 * t * t); o.rotation_euler = (t * 9 * v[0], t * 9 * v[1], v[2] * 6)
        cm(u, k)
    return up
def stadium():
    w = World('sit', bw=.8); c = zcat(w, -30, 104); bx, by = BOWL; e = empty((bx - 3, by + 15, 9)); st = T('#e8ecf2', rough=.4); [setattr(o, 'parent', e) for o in [cyl(.5, 12, st, (g * 8.5, 0, 3)) for g in (-1, 1)] + [B_((20, 1.2, 9), '#141a28', (0, 0, 12), .06), B_((21, .9, 10), '#e23b3b', (0, .3, 12), .06), word('CAT 9', 6.0, '#ffd23c', (-4.9, -.75, 11.3), em=1.2), word('US 0', 6.0, '#ffffff', (5.0, -.75, 11.3), em=1.0), word('FULL TIME', 2.6, '#7cf08a', (0, -.75, 8.4), em=1.)]]
    gp = empty((bx + 8, by - 9, 8.6)); gp.rotation_euler = (.12, .16, -.25); [setattr(o, 'parent', gp) for o in (cyl(.22, 7, T('#ffffff', rough=.3), (-3.4, 0, 1.6)), cyl(.22, 7, T('#ffffff', rough=.3), (3.4, 0, 1.6)), cyl(.22, 7, T('#ffffff', rough=.3), (0, 0, 5), (0, pi / 2, 0)))]; D = [person({**FOLK[i], 'top': '#e23b3b' if i % 2 else '#2f8ae6', 'leg': '#ffffff', 'print_': str(n), 'hat': None}, 'flat', 2.7) for i, n in ((3, 7), (5, 9), (0, 4))]; sh = []
    for d in D: s = empty(); [setattr(o, 'parent', s) for o in (cyl(.05, 2.0, T('#c08a54'), (0, 0, 0)), B_((.7, .1, .8), '#8a94a4', (0, 0, -1.3), .2))]; s.scale = (1.0,) * 3; bag(s, d, 'R', (.05, -.05, -.2), (pi / 2, 0, 0)); s.scale = (.45,) * 3; sh.append(s)
    cm = shot(((-31, -21, 16), (-30.6, 10, 16)), ((-30, -18.5, 16), (-30.6, 10, 17)), (24, 24))
    def up(u, k):
        c.eyes(1, .3, (0, -.4)); c.look(0, .3, 0); c.tail(sit_tail(u))
        for i, (d, (x, y, yw)) in enumerate(zip(D, ((-36, -7, .5), (-27, -9.6, -.3), (-31.6, -5, .1)))): q = sin(u * 5 + i * 2); d.pose(arm=((.9 + .5 * q, 0), (.8 + .5 * q, 0)), fore=((.5, 0), (.6, 0)), body=(.2 + .15 * q, 0, 0), head=(-.1, 0, 0)); d.at(x, y, 10.6 - (.0 if i else .3), yw); blink(d, u, i)
        cm(u, k)
    return up
def never():
    w = World('sit', bw=.9, clear=[((-30, 60), 30), ((-34, -40), 16)], full=False, skip=('hall', 'school')); bx, by = BOWL; c = zcat(w, bx, by + 40, -26); a = np.linspace(-2.6, -.54, 44); cr = Crowd(np.c_[bx + 25.5 * np.cos(a), by + 25.5 * np.sin(a), 0 * a + .1], a - pi / 2 + pi, 1.9, ('stand', 'cheer'), hop=.0); K = person(KID, 'scared', 1.8); b = board([('NEVER', '#d8322a'), ('LET HER SEE', None), ('THE BOTTOM', None)], (-33.1, -30.6, 0), .10, 2.7, 1.7, sz=.40, s=1.75); lawn(-44, -22, -42, -22, 1500); cm = shot(((-31.4, -41.5, 3.0), (-31, -6, 15.5)), ((-31.6, -40, 3.4), (-31, -6, 17)), (23, 24))
    def up(u, k):
        q = ss(u, .0, .9); ch = .5 + .5 * sin(u * 13); c.look(.04 * sin(u * 9), .55 + .30 * q, 0, (0, -.9 - .5 * q, -.4 - 1.9 * q)); c.mouth(.75 * q * ch + .3 * (1 - q)); c.eyes(.55 + .4 * (1 - q), .5, (0, -.4)); c.ears(.1 * ch, .1 * ch); K.pose(head=(-.35, 0, .3)); K.at(-27.4, -32.5, .1, 2.6); cm(u, k)
    return up
def bucket(x, y, z, s=3.2):   # the basket of a cherry picker, long yellow arm going down
    e = empty((x, y, z)); ye = T('#ffc22e', rough=.4, coat=.3); [setattr(o, 'parent', e) for o in (B_((2.9, 2.2, .3), ye, (0, 0, -.1)), B_((2.9, .2, 1.7), ye, (0, -1.1, .8)), B_((.2, 2.2, 1.7), ye, (-1.45, 0, .8)), B_((.2, 2.2, 1.7), ye, (1.45, 0, .8)), B_((3.1, .3, .25), '#22304c', (0, -1.1, 1.7)), cap((0, .6, -.3), (-9, -16, -60), .7, 1.1, ye))]; [setattr(B_((.35, .06, 1.75), '#22304c', (q, -1.21, .8), rot=(0, .5, 0)), 'parent', e) for q in (-.9, 0, .9)]; return e
def rake_():
    e = empty(); wd = T('#d9a860', rough=.6); gr = T('#e23b3b', rough=.4); [setattr(o, 'parent', e) for o in [cap((0, 0, -1.6), (0, 0, 4.2), .07, .07, wd), cap((-.9, 0, 4.2), (.9, 0, 4.2), .08, .08, gr)] + [curve([(q, 0, 4.2), (q, -.1, 4.6), (q, -.42, 4.75)], .045, gr, None, 10) for q in np.linspace(-.85, .85, 8)]]; return e
def rake():
    w = World('sit'); c = zcat(w, 0, 100); D = person(DAD, 'flat', 3.3); ex, ey, ez = -29.5, 70, 101; bucket(ex, ey, ez); R = rake_(); R.scale = (.42,) * 3; bag(R, D, 'R', (.04, -.06, -.2), (pi / 2 + 1.35, 0, 0)); F = Fluff((-22, 76, 108), (8, 8, 8), 60, .22, 3, (-1, -2, -2), '#f2a04a'); cm = shot(((-49, 44, 103), (-19.5, 82, 104.5)), ((-45, 50, 104), (-20, 82, 105)), (35, 36), .02)
    def up(u, k):
        q = sin(u * 11); c.breathe(u); c.look(-.10, .06, -.24 - .05 * q, (0, 0, -.1)); c.eyes(.42 - .3 * ss(u, .2, 1.2), .5); c.ears(.12 * q, 0); c.tail(sit_tail(u, .3)); F.up(u); D.pose(arm=((1.5 + .35 * q, -.1), (1.35 + .35 * q, -.25)), fore=((.5, 0), (.6, -.4)), head=(-.25, 0, -.9)); D.at(ex, ey, ez + .2, 2.85); blink(D, u); cm(u, k)
    return up
def sneeze():
    w = World('sit'); c = zcat(w, 0, 100); D = person({**DAD, 'face': 'flat'}, 'scared', 3.3); ex, ey, ez = -27.5, 74, 101; bucket(ex, ey, ez); nose = blob(.034, .034, .030, T('#ff3a3a', rough=.3, coat=.8), (0, -.185, .135), 1, D.head); F = Fluff((ex, ey - 4, ez + 5), (4, 5, 4), 70, .17, 3, (.4, -.4, -.5), '#f2a04a'); G = Fluff((ex, ey - 5, ez + 4), (3, 7, 3.4), 60, .10, 6, (0, -30, -2), '#ffffff'); cm = shot(((-30, 62, 106), (ex + .3, ey, ez + 3.9)), ((-29.4, 63.6, 105.6), (ex + .3, ey, ez + 4.0)), (30, 30)); tb = .92
    def up(u, k):
        a = seg(u, .1, tb - .04); b = u >= tb; q = math.exp(-max(0, u - tb) * 5) * b; D.pose(arm=((.3 + 1.0 * b, .15 + .3 * a), (.3 + 1.0 * b, .15 + .3 * a)), fore=((.6, 0), (.6, 0)), body=(-.20 * eio(a) * (not b) + .55 * q, 0, 0), head=(-.45 * eio(a) * (not b) + .35 * q, 0, .1), up=.05 * a); D.say('yell' if u > tb - .02 and u < tb + .35 else 'o' if a > .2 and not b else 'line'); [setattr(e, 'scale', (1.34, 1, max(.12, 1.34 * (1 - 1.0 * a)) if u < tb + .4 else 1.34)) for e in D.eye]; D.at(ex, ey + .1, ez + .2, -.15); F.up(u + 1.2 * b * (u - tb)); vis_(G.o, b); G.up(u); c.look(.3 * b, 0, 0); c.eyes(1, .3); cm(u, k, j=quake(u, tb, .22, .25))
    return up
def vis_(O, on): [setattr(o, 'hide_render', not on) for o in O]
def plate(i): c = ['#ffffff', '#ffd6c4', '#dcefff', '#fff2a8'][i % 4]; return fuse(('plate', i % 4), lambda: (lathe('pl', [(.01, .03), (.30, .03), (.52, .12), (.53, .15), (.50, .15), (.29, .07), (.01, .07)], T(c, rough=.15, coat=.8), 36), lathe('pr', [(.46, .137), (.50, .158), (.44, .13)], T(['#2f8ae6', '#e23b3b', '#ffffff', '#2fae78'][i % 4], rough=.2), 36)))
def shelf():
    y = room(8.5, 6, 10.5, '#ffd98a', win=(2.2, 2.4), wx=-2.7, wz=3.7); W = '#ffffff'; B_((8, 1.2, .3), '#c98a54', (.5, 2.4, 1.9)); B_((8, 1.1, 1.8), '#7fc4b0', (.5, 2.45, .9)); [B_((1.6, .1, 1.3), '#6ab09c', (q, 1.86, .95), .1) for q in (-2.4, -.6, 1.2, 3.0)]; [ball(.09, T('#ffc62e', metallic=.6), (q + .5, 1.78, 1.2), 12) for q in (-2.4, -.6, 1.2, 3.0)]; [B_((4.8, .9, .16), '#c98a54', (1.5, 2.6, z)) for z in (3.1, 4.3, 5.5)]; [B_((.16, .9, 3.0), '#c98a54', (q, 2.6, 4.3)) for q in (-.95, 3.95)]; r = RG(4)
    fur = Cat('sit', 10.); fur.root.location = (-2.7, 3.9 + 34, -30); fur.eyes(0, .3); P = []; [P.append((put(plate(i + j), 0, 0, 0), -.45 + j * .78, z + .60, .15 + r.random() * 1.75, r.uniform(-1, 1, 3))) for i, z in enumerate((3.1, 4.3, 5.5)) for j in range(6)]; M_ = person(MUM, 'scared', 2.1); cat_c = [put(plate(k), 0, 0, 0) for k in (0, 1)]; bits = [(blob(.10, .14, .03, T(['#ffffff', '#ffd6c4', '#dcefff'][i % 3], rough=.2), (0, 0, 0), .5), r.uniform(-1, 1, 3), r.uniform(-.4, 4), .7 + r.random() * 1.6) for i in range(60)]; [(setattr(o, 'name', 'bn')) for i in range(9) for o in [mesh('bn', [(-4 + i, 2.7, 7.4 - .5 * sin(i * .39)), (-3.2 + i, 2.7, 7.4 - .5 * sin((i + .8) * .39)), (-3.6 + i, 2.7, 6.5 - .5 * sin((i + .4) * .39))], [(0, 1, 2)], T(['#e23b3b', '#2f8ae6', '#ffffff', '#2fae78'][i % 4], rough=.8), False)]]; cm = shot(((.7, -7.4, 3.4), (.7, 2, 3.5)), ((.7, -6.2, 3.2), (.7, 2, 3.3)), (25, 25))
    def up(u, k):
        a = .045 * ss(u, 0, .2); fur.root.location.x = -2.7 + .05 * sin(u * 90)
        for i, (o, x, z, t, v) in enumerate(P): f = max(0, u - t); zz = z - 5.2 * f * f; o.location = (x + a * sin(u * 83 + i) + v[0] * f * .6, 2.75 - min(f * 3.2, 1.7), max(zz, -3 if zz < .1 else zz)); o.rotation_euler = (pi / 2 - .12 + f * 5 * abs(v[1]), a * sin(u * 71 + i * 2) + f * v[2] * 4, 0); o.hide_render = zz < .05
        for o, v, x, t in bits: f = u - t; o.hide_render = f < 0; f = max(0, f); o.location = (x + v[0] * f * 2, 1.0 + v[1] * f * 2, max(.05, .1 + 2.6 * abs(v[2]) * f - 5 * f * f)); o.rotation_euler = (v[0] * 9 * min(f, .5), v[1] * 9 * min(f, .5), v[2] * 3)
        M_.pose(arm=((2.0 + .4 * sin(u * 7), .55), (2.0 + .4 * sin(u * 7 + 2), .55)), fore=((.4, 0), (.4, 0)), leg=(.2 * sin(u * 10), -.2 * sin(u * 10)), head=(-.2, .1 * sin(u * 8), .4 * sin(u * 5))); M_.at(.4 + 1.3 * sin(u * 3.2), .4, 0, .2 * sin(u * 5)); blink(M_, u); [(setattr(o, 'location', M_.fore[s_].matrix_world @ V((0, -.05, -.36))), setattr(o, 'rotation_euler', (0, 0, 0))) for o, s_ in zip(cat_c, 'RL')]; bpy.context.view_layer.update(); cm(u, k, j=(.018 * sin(u * 80), .018 * sin(u * 67)))
    return up
def noodles(x, y, z, s, seed): r = RG(seed); m = T('#ffd873', rough=.35, coat=.4); [curve([(x + s * r.uniform(-.8, .8), y + s * r.uniform(-.6, .6), z + s * (.06 + .45 * r.random() * math.exp(-j * .1))) for j in range(7)], .040, m, None, 40) for _ in range(26)]; blob(.42 * s, .36 * s, .20 * s, T('#d8321e', rough=.25, coat=.6), (x, y, z + .42 * s), .8); [ball(.13 * s, T('#7a3a1c', rough=.6), (x + s * a, y + s * b, z + .60 * s), 16) for a, b in ((-.15, .05), (.14, -.08), (.02, .16))]
def plates():
    room(9, 7, 13, '#ffb8a0', win=(2.4, 2.2), wx=3.0, wz=4.4); B_((6.4, 2.6, .3), '#d9a060', (0, -.4, 1.75), .1); [B_((.3, .3, 1.7), '#a8703c', (a * 2.8, -.4 + b, .85)) for a in (-1, 1) for b in (-.9, .9)]; [noodles(x, -.75, 1.9, .85, i) for i, x in enumerate((-2.0, 0, 2.0))]; D = [person(DAD, 'flat', 2.2), person(KID, 'flat', 2.0), person(MUM, 'flat', 2.2)]; X = (-2.0, 0, 2.0); fk = []; B_((3.4, .15, 3.4), '#d9a83c', (-1.2, 3.3, 5.9), .05, metallic=.6, rough=.3); B_((2.9, .2, 2.9), '#8fd0f0', (-1.2, 3.27, 5.9), .02); blob(.95, .10, .80, T(OR, rough=.7), (-1.2, 3.14, 5.75), .95); blob(.45, .08, .32, T(CR, rough=.7), (-1.2, 3.05, 5.45), 1); blob(.10, .05, .07, T('#ef7f86'), (-1.2, 2.96, 5.6), 1); [(mesh('er', [(-1.2 + g * .85, 3.14, 6.2), (-1.2 + g * .20, 3.14, 6.45), (-1.2 + g * .72, 3.14, 7.0)], [(0, 1, 2)], T(OR, rough=.7), False), blob(.2, .06, .22, T('#8fe04a', rough=.1), (-1.2 + g * .4, 3.06, 5.95), 1), blob(.07, .05, .19, T('#111111', rough=.1), (-1.2 + g * .4, 3.02, 5.95), 1)) for g in (-1, 1)]
    for d in D: f = empty(); [setattr(o, 'parent', f) for o in [cap((0, 0, 0), (0, 0, .30), .016, .014, T('#dfe4ea', metallic=.8, rough=.2)), B_((.09, .02, .06), T('#dfe4ea', metallic=.8, rough=.2), (0, 0, .32))] + [cap((q, 0, .34), (q, 0, .44), .009, .007, T('#dfe4ea', metallic=.8, rough=.2)) for q in (-.035, 0, .035)]]; fk.append(hold(f, d))
    [setattr(cyl(.5, .1, T('#8a5a34'), (x, .9, 1.0)), 'name', 'st') for x in X]; cm = shot(((0, -7.6, 3.6), (0, 0, 3.6)), ((0, -6.7, 3.5), (0, 0, 3.5)), (25, 25))
    def up(u, k):
        for i, (d, x) in enumerate(zip(D, X)): q = .5 + .5 * sin(u * 4.5 + i * 2.1); d.pose(arm=((.75 + .25 * q, .05), (.7, .05)), fore=((.7 + .9 * q, -.2), (.5, -.1)), head=(.20 - .2 * q, 0, -.25 * (i - 1) * (u > .7))); d.at(x, .75, .85 - .1 * (i != 1), 0); blink(d, u, i * .8); d.say('line' if q < .7 else 'o')
        cm(u, k)
    return up
def hold(e, d, sd='R', a=2.9): return bag(e, d, sd, (0, -.05, -.215), (a, 0, 0))
def box():
    w = World('sit', clear=[((34, 52), 36)]); c = zcat(w, 34, 62, 3); cr = Crowd([(26, 8, .1), (30, 6, .1), (34, 5, .1), (39, 7, .1), (43, 9, .1), (47, 6, .1)], pi, 1.8, ('stand',)); cm = shot(((60, -84, 26), (33, 40, 46)), ((50, -74, 22), (33, 40, 46)), (24, 25), .02)
    def up(u, k): c.root.location.z = 3 + 9 * (1 - eo(u / .35)) - .8 * pulse(u, .42, .08); c.breathe(u); c.look(.05, .10, .04, (0, 0, -.2)); c.eyes(.95 - .75 * ss(u, .5, .9), .35, (0, -.15)); c.tail(sit_tail(u, .15)); c.leg('L', .06); c.leg('R', .06); cm(u, k, j=quake(u, .3, .5, .2))
    return up
def mayor():
    w = World('sit', clear=[((34, 52), 36), ((5, -76), 13)]); c = zcat(w, 34, 62, 3); c.look(.1, .2, 0); c.eyes(0, .3); c.tail(sit_tail(0)); D = person({**MAYOR, 'leg': '#ffc0d4'}, 'flat', 2.2); x, y = 5, -70; B_((3.6, 1.6, .22), '#a8683c', (x + .9, y - .3, 1.75), .1); [B_((.2, .2, 1.7), '#8a5230', (x + .9 + a * 1.6, y - .3 + b * .6, .85)) for a in (-1, 1) for b in (-1, 1)]; B_((1.0, .7, .06), '#c8ced8', (x + 1.0, y - .1, 1.9), .1); o = B_((1.0, .06, .72), '#c8ced8', (x + 1.0, y - .52, 2.24), .1, rot=(.25, 0, 0)); word('MAYOR', .34, '#8a4a1c', (x + .9, y - 1.16, 1.25), deep=.02); B_((1.9, .06, .56), '#ffe9b0', (x + .9, y - 1.10, 1.36), .1); cyl(.16, .34, T('#e23b3b', rough=.3), (x + 2.2, y - .4, 2.03)); [blob(.15, .02, .15, T('#e23b6a'), (0, -.128, z), 1, D.leg[s_]) for s_ in () for z in (0,)]; lawn(-6, 18, -82, -62, 1600, not_=lambda P: np.hypot(P[:, 0] - 6, P[:, 1] + 70) < 0); hs = put(m_house(3), 6.5, -60, 0, 0, 2.3)
    cm = shot(((3.0, -80.2, 2.6), (5.6, -68, 2.75)), ((3.8, -78.4, 2.5), (5.6, -68, 2.75)), (27, 27))
    def up(u, k): D.pose(arm=((.95, .02), (.95 + .05 * sin(u * 20), .02)), fore=((.55 + .1 * sin(u * 22), 0), (.55 + .1 * sin(u * 19 + 1), 0)), head=(.08 + .1 * pulse(u, .9, .2), 0, -.25 + .5 * ss(u, .7, .9))); D.at(x - .9 + .9, y + .75, .05, -.15); blink(D, u); c.breathe(u); cm(u, k)
    return up
def car():
    w = World('curl', 9.5, clear=[((4, 4), 58), ((11, -74), 17)], skip=('school', 'post', 'bowl')); c = zcat(w, -4, 3, 0); c.eyes(0, .3); c.look(.16, .10, .08); c.tail(curl_tail); r = RG(3); cr_ = put(m_car('#ff4a3a'), 12.5, -66, .3, .14, 2.4); cr_.rotation_euler = (-.10, .06, .14); D = person({**FOLK[7], 'top': '#33415c', 'sleeve': 'long'}, 'flat', 2.0); b = B_((.55, .22, .42), '#8a5230', (0, 0, 0), .15); b.parent = D.fore['L']; b.location = (0, -.05, -.42); lawn(-8, 26, -98, -74, 1700); cm = shot(((8.5, -97, 3.0), (7.6, -70, 9.0)), ((8.3, -95, 2.8), (7.0, -70, 8.5)), (24, 24)); z = zzz(1, (-12, -72, 30), .35)
    def up(u, k):
        z(u); c.breathe(u, 1.8, 2.6); t = 1.25; q = max(0, u - t); a = sin(q * 9); D.pose(arm=((.5 * a if q else .15, .05), (.1, .05)), leg=(-.5 * a, .5 * a), shin=(max(0, .5 * a), max(0, -.5 * a)), head=(-.12 if not q else .15, 0, 0), body=(.12 * (q > 0), 0, 0)); D.at(6.9 - q * 1.7, -87.0 - q * .3, .1, lerp(pi - .5, -1.2, ss(u, .85, 1.25)) if u < 1.25 else -1.2); blink(D, u); cm(u, k)
    return up
def law():
    w = World('curl', 9.5, clear=[((0, 4), 58)], skip=('school', 'post', 'bowl')); c = zcat(w, -2, 4, 0); c.eyes(0, .3); c.look(.05, .06, .05); c.tail(curl_tail); D = person(COP, 'flat', 2.1); D.say('o'); b = board([('LAW No. 1', '#d8322a'), ('NOBODY MOVES A', None), ('SLEEPING CAT', None)], (8.4, -85.6, 0), -.08, 2.9, 1.75, sz=.36, s=1.62); lawn(-8, 24, -97, -74, 1700, not_=lambda P: np.hypot(P[:, 0] - 7, P[:, 1] + 87) < 2.6); K = person(KID, 'scared', 1.8); cm = shot(((5.8, -98.5, 2.8), (5.8, -80, 5.2)), ((5.7, -96.9, 2.8), (5.7, -80, 5.0)), (25, 25)); z = zzz(1, (14, -72, 27), .4)
    def up(u, k): z(u + 1); c.breathe(u, 1.8, 2.6); D.pose(arm=((1.35, -.30), (.1, .05)), fore=((1.35, -.1), (.1, 0)), head=(.05, 0, .1 * sin(u * 2))); D.at(3.1, -88.2, .1, .15); blink(D, u); K.tip(u * 7); K.at(11.4 - u * .9, -91.2, .1, -1.3); blink(K, u, 1); cm(u, k)
    return up
def light():
    w = World('curl', 10.); c = zcat(w, -10, 118); c.eyes(0, .3); c.look(.1, .05, .1); c.tail(curl_tail); G = person(GRAN, 'flat', 2.0); x, y, z = LIT[0], LIT[1], w.light['z']; cm = shot(((172, -150, 6), (100, -46, 18)), ((146, -112, 26), (102, -48, 24)), (27, 29), .02); gl = [(blob(.9, .22, .12, T('#ffffff', rough=.7), (0, 0, 0), 1), i) for i in range(5)]
    def up(u, k): G.pose(arm=((2.6 + .3 * sin(u * 8), .3), (0, .05))); G.at(x + 3.2, y - 3.6, z + 32, .7); [(setattr(o, 'location', (112 + 8 * sin(u * .7 + i * 1.7) - i * 5, -82 + i * 5, 20 + 3 * i + 1.5 * sin(u * 3 + i))), setattr(o, 'rotation_euler', (0, .35 * sin(u * 9 + i), .5))) for o, i in gl]; cm(u, k)
    return up
def balcony(face='flat', kid=None, lamp=0, sheet=True, cat='sit', cp=(-10, 118, 0), **kw):
    w = World(cat, lamp=lamp, **kw); x, y, z = LIT[0], LIT[1], w.light['z'] + 32; zcat(w, *cp) if cat else 0; w.o = V((x, y, z)); G = person(GRAN, face, 1.9); K = person(KID, kid, 1.75) if kid else None
    if sheet: r = RG(2); a = np.linspace(0, 6.283, 60, endpoint=False); Q = [[((1.95 + .5 * t + .22 * t * sin(q * 9)) * cos(q), (1.95 + .5 * t + .22 * t * sin(q * 9)) * sin(q), 5.3 - 4.6 * t) for q in a] for t in np.linspace(0, 1, 12)]; o = mesh('sheet', np.array([[(0.01 * cos(q), .01 * sin(q), 5.5) for q in a]] + Q).reshape(-1, 3), [f[::-1] for f in grid_faces(13, 60)], T('#fdf8ee', rough=.9, coat=0)); o.location = w.o; w.sheet = o
    return w, G, K
def tea(d, sd='L'): e = empty(); [setattr(o, 'parent', e) for o in (cyl(.095, .17, T('#ffffff', rough=.2, coat=.6), (0, 0, 0)), cyl(.085, .01, T('#8a4a1c', rough=.2), (0, 0, .085)), mesh('hd', rings(np.array([(.09 + .06 * sin(q), 0, .055 * cos(q)) for q in np.linspace(0, pi, 14)]), np.full(14, .016), 8), grid_faces(14, 8), T('#ffffff', rough=.2)))]; bag(e, d, sd, (0, -.13, -.22), (1.75, 0, 0)); return e
def grandma():
    w, G, _ = balcony(); o = w.o; tea(G); b = empty(tuple(o + V((-1.45, -4.3, 3.35)))); b.scale = (.82,) * 3; [setattr(q, 'parent', b) for q in (B_((3.0, .14, 1.7), '#fff4dc', (0, 0, 0), .05), B_((3.2, .1, 1.9), '#8a5a34', (0, .05, 0), .05), word('LIGHT OFF', .62, '#d8322a', (0, -.1, .15), deep=.01), word('ON PURPOSE', .54, '#3a2418', (0, -.1, -.45), deep=.01))]; cm = shot(((o.x - .4, o.y - 12.6, o.z + 3.0), (o.x - .3, o.y, o.z + 2.7)), ((o.x - .1, o.y - 10.4, o.z + 2.9), (o.x + .0, o.y, o.z + 2.3)), (29, 30)); fd = person
    def up(u, k): G.pose(arm=((.1, .05), (1.0, -.05)), fore=((.2, 0), (1.1 + .25 * sin(u * 2.4), -.1)), head=(-.02, 0, .05)); G.at(o.x + .75, o.y - 4.6, o.z, -.06); blink(G, u, .6); w.cat.breathe(u); cm(u, k)
    return up
def secret():   # the scratches
    w, G, _ = balcony(cat='curl'); o = w.o; w.cat.eyes(0, .3); w.cat.tail(curl_tail); tea(G); cm = shot(((o.x - 20, o.y - 27, o.z - 24), (o.x - 2.0, o.y - 2, o.z - 10)), ((o.x - 18, o.y - 22, o.z - 20), (o.x - 2.6, o.y - 2, o.z - 9.0)), (28, 30))
    def up(u, k): G.pose(arm=((.1, .05), (1.0, -.05)), fore=((.2, 0), (1.3, -.1)), head=(0, 0, 1.0 * ss(u, .3, .6))); G.at(o.x - 3.0, o.y - 3.7, o.z, -.6); cm(u, k)
    return up
def fishtruck():
    e = empty(); wh = '#ffffff'; P = [B_((2.7, 6.4, 3.0), wh, (0, 1.2, 2.3), .05), B_((2.74, 6.5, .5), '#2f8ae6', (0, 1.2, 1.1), .05), B_((2.5, 1.9, 2.1), '#2f8ae6', (0, -3.0, 1.75), .12), B_((2.2, .2, .95), '#22303c', (0, -3.92, 2.2), .15, rough=.08), B_((2.4, 1.2, 1.0), '#2f8ae6', (0, -4.2, 1.15), .12), B_((2.5, .25, .4), '#d0d4da', (0, -4.85, .75))]
    P += [cyl(.56, .4, T('#1a1a1e', rough=.7), (g * 1.2, y, .56), (0, pi / 2, 0)) for g in (-1, 1) for y in (-3.4, 2.6)] + [cyl(.28, .44, T('#e8e8ee'), (g * 1.2, y, .56), (0, pi / 2, 0)) for g in (-1, 1) for y in (-3.4, 2.6)] + [blob(.24, .1, .24, T('#fff6d0', em=.5), (g * .85, -4.82, 1.25), 1) for g in (-1, 1)]; hd = empty((0, -3.7, 1.68)); q = B_((2.3, 1.3, .12), '#2f8ae6', (0, -.65, 0), .2); q.parent = hd; hd.rotation_euler = (-1.05, 0, 0); P.append(hd)
    f = empty((0, 1.2, 4.6)); [setattr(o, 'parent', f) for o in (blob(.62, 1.9, .95, T('#ff8a4a', rough=.3, coat=.5), (0, 0, 0), .95), mesh('t', [(0, 1.5, 0), (.1, 3.0, 1.1), (.1, 3.0, -1.0), (-.1, 3.0, 1.1), (-.1, 3.0, -1.0), (0, 2.5, 0)], [(0, 1, 5), (0, 5, 2), (0, 5, 3)[::-1], (0, 4, 5)[::-1], (1, 3, 5), (2, 5, 4)], T('#ff6a2e', rough=.3), False), blob(.66, .22, .22, T('#ffffff', rough=.2), (0, -1.05, .28), 1), blob(.70, .11, .12, T('#111111', rough=.1), (0, -1.08, .28), 1))]; P.append(f); t = word('FISH', 2.1, '#1d5fc0', (-1.38, 1.2, 2.2), (pi / 2, 0, -pi / 2)); P.append(t); [setattr(o, 'parent', e) for o in P]; return e
def truck():
    w = World('sit', clear=[((8, -76), 15)]); c = zcat(w, 24, 100); t = fishtruck(); t.location = (7.2, -78, .1); t.rotation_euler = (.0, .05, .52); t.scale = (1.25,) * 3; D = person({**FOLK[1], 'top': '#ffffff', 'hat': 'cap'}, 'flat', 2.1); lawn(-6, 20, -98, -68, 1700); r = RG(2); sm = [(ball(.8, toy('smk', '#e8ecf0', .95, 0, em=.15), (0, 0, 0), 16), i / 9, r.uniform(-1, 1, 3)) for i in range(9)]; cm = shot(((-3.6, -96, 3.6), (5.0, -78, 5.0)), ((-2.4, -93.4, 3.2), (5.0, -78, 5.2)), (25, 25)); hx, hy = 7.2 + 4.8 * 1.25 * sin(.52), -78 - 4.5 * 1.25 * cos(.52)
    def up(u, k):
        for o, ph, v in sm: q = (ph + u * .55) % 1; o.location = (hx + v[0] * .5 + q * 1.5, hy + 1.0 + v[1] * .5, 2.6 + 7 * q); o.scale = [.3 + 1.7 * q] * 3
        D.pose(arm=((2.35 + .15 * sin(u * 9), -.15), (.1, .3)), fore=((1.1, -.3), (1.2, -.5)), head=(.1, .1, -.25)); D.at(1.4, -88.6, .1, .15); blink(D, u); c.eyes(1, .35, (0, -.3)); c.look(-.2, .22, .10 * sin(u * 1.5)); c.tail(sit_tail(u, .4)); cm(u, k)
    return up
def bottom():
    w = World(None, bw=.9, hole=2.7); bx, by = BOWL; ln_ = curve([(bx + 3 - 1.0, by - 3 - .3, 1.03), (bx + 3, by - 3 - .75, 1.03), (bx + 3 + 1.0, by - 3 - .3, 1.03)], .10, T('#2f8ae6'), None, 16); [blob(.18, .18, .03, T('#2f8ae6'), (bx + 3 + g * .6, by - 3 + .55, 1.03), 1) for g in (-1, 1)]; a = np.linspace(0, 6.1, 60); cr = Crowd(np.c_[bx + 26.5 * np.cos(a), by + 26.5 * np.sin(a), 0 * a + .1], a - pi / 2, 1.9, ('stand',), 'scared'); cm = shot(((bx, by - 16, 62), (bx, by, 3)), ((bx + 2.6, by - 7.5, 25), (bx + 3, by - 3, 1)), (28, 33), .02)
    def up(u, k): cm(u, k)
    return up
def stare():
    w = World('sit'); c = zcat(w, 0, 100); c.tail(sit_tail(0)); cm = shot(((0, 10, 86), (0, 88, 89)), ((0, 24, 87.5), (0, 88, 90)), (24, 24), .02)
    def up(u, k): c.look(0, .06, 0); c.eyes(1, .85 - .85 * ss(u, .15, .45), (0, 0)); c.ears(-.5 * ss(u, .45, .65), -.5 * ss(u, .45, .65)); cm(u, k)
    return up
def mostly():
    w = World('sit', bw=.95, hole=2.7); bx, by = BOWL; c = zcat(w, bx + 6, 104); K = person(KID, 'flat', 3.4); cm = shot(((bx + 1, by - 27, 27), (bx - .6, by - 2, 9.5)), ((bx + 1.0, by - 21, 23), (bx - .6, by - 2, 9.5)), (25, 26))
    def up(u, k): c.look(0, .32, 0); c.eyes(1, .04, (0, -.4)); c.ears(-.5, -.5); c.tail(sit_tail(u, .5)); s = ss(u, .5, .75); K.pose(arm=((1.2 * s, .35), (.1, .1)), fore=((.2, 0), (.2, 0)), head=(.05, 0, .12), up=0); K.at(bx - 3.9, by - 6, 10.3, -.05 + .10); blink(K, u); cm(u, k)
    return up
def push_set(cx=46, cy=60, **k):
    w = World('sit', clear=[((cx, cy), 36), ((66, 10), 13)], full=False, skip=('hall',) + tuple(k.pop('skip', ())), **k); return w, zcat(w, cx, cy)
def tower_sh():
    w, c = push_set(); t = w.tower; cm = shot(((60, -66, 9), (57, 24, 43)), ((60, -62, 9), (57, 24, 45)), (23, 23), .02); c.leg('R', .04)
    def up(u, k): q = ss(u, .25, .75); c.breathe(u); P = V((lerp(56, 59.2, q), lerp(28, 11, q), lerp(16, 17, q) + 14 * sin(pi * q) * (q < 1))); c.reach('L', P, (0, .3, 1)); tp = pulse(u, .78, .05) + pulse(u, 1.15, .05); t.location.x = TOW[0] + 1.0 * ss(u, .74, .82) + 1.2 * ss(u, 1.1, 1.2); t.rotation_euler = (0, .05 * tp, 0); c.look(.18 * (1 - ss(u, .8, 1.1)), .28 - .12 * ss(u, .8, 1.1), 0); c.eyes(1, .25, (.15, -.3)); c.tail(sit_tail(u, .3)); cm(u, k)
    return up
def looks():
    w, c = push_set(); t = w.tower; t.location.x += 2.2; cm = shot(((60, -40, 34), (51, 40, 66)), ((59, -30, 40), (50, 42, 72)), (27, 28), .02); c.leg('R', .04)
    def up(u, k): c.breathe(u); c.reach('L', (61.4, 11, 17), (0, .3, 1)); q = ss(u, .10, .35); c.look(.35 * (1 - q) + .10 * q, .30 - .10 * q, .10 * q); c.eyes(1 - .30 * q, .12, (0, -.10)); c.ears(.12 * pulse(u, .8, .08), 0); c.tail(sit_tail(u, .4)); cm(u, k)
    return up
def dadno():
    w = World(None, sund=(-.4, -.8, .75)); D = person(DAD, 'loud', 2.2); lawn(-5, 18, -90, -62, 1500); r = RG(1); cr = [folk(i, 'scared', 1.7) for i in (0, 2, 5, 6)]; cm = shot(((6.6, -85.8, 3.0), (6.3, -78, 2.75)), ((6.5, -84.0, 3.0), (6.3, -78, 2.75)), (27, 28)); a0 = LN['c5'][0] - T0['dadno']
    def up(u, k):
        p = pulse(u, .22, .10) + pulse(u, .62, .12); D.pose(arm=((1.45 + .12 * p, -.05), (.1, .25)), fore=((.15 - .1 * p, 0), (1.0, -.5)), body=(.06 + .08 * p, 0, 0), head=(-.18 + .10 * p, 0, 0)); D.at(6.3, -78, .1, .05); D.say('yell' if .10 < u < .38 or .50 < u < .86 else 'line'); blink(D, u, 1)
        for i, (d, (x, y)) in enumerate(zip(cr, ((3.2, -73), (9.2, -72.4), (1.8, -69), (10.8, -68.6)))): d.pose(arm=((2.3, -.3), (2.3, -.3)), fore=((1.2, -.2), (1.2, -.2)), head=(-.25, 0, 0)); d.at(x, y, .1, .1 * (1 - i)); blink(d, u, i)
        cm(u, k)
    return up
def nudge():
    w, c = push_set(); t = w.tower; D = person(DAD, 'loud', 2.4); cm = shot(((61, -58, 6.5), (57, 24, 40)), ((61, -55, 7), (57, 24, 41)), (23, 23), .02); c.leg('R', .04)
    def up(u, k): q = sum(ss(u, a, a + .07) for a in (.12, .36, .62)); x = TOW[0] + 2.2 + 2.6 * q; t.location.x = x; t.rotation_euler = (0, .04 * sin(u * 40) * math.exp(-(u % .25) * 14), 0); c.reach('L', (x - 6.8, 11, 17), (0, .3, 1)); c.look(.08, .22, .10); c.eyes(.62, .10, (0, -.12)); c.breathe(u); c.tail(sit_tail(u, .4)); D.pose(arm=((1.6, 0), (1.6, 0)), head=(-.4, 0, 0)); D.at(56, -42, .1, pi); cm(u, k)
    return up
def splash(P, n=90, seed=2, s=1.):
    r = RG(seed); m = toy('spl', '#ffffff', .6, .2, em=.25); O = [(ball(1, m, (0, 0, -99), 12), r.uniform(-1, 1, 3), r.uniform(.35, 1.3)) for _ in range(n)]
    def up(q):
        for o, v, z in O: o.hide_render = q <= 0; f = max(0, q); o.location = (P[0] + s * v[0] * (4 + 13 * f), P[1] + s * v[1] * (4 + 13 * f), P[2] + s * (30 * (.35 + abs(v[2])) * f - 20 * f * f)); o.scale = [s * z * 1.4 * max(.05, 1 - .5 * f)] * 3
    return up
def falls():
    w, c = push_set(clear_=0) if False else push_set(); t = w.tower; c.leg('R', .04); sp = splash((104, 10, -40), 110, 2, 1.3); cm = shot(((152, -26, 0), (84, 20, 12)), ((146, -24, -12), (88, 16, -8)), (23, 22), .03, .15, .7)
    def up(u, k):
        s = ss(u, .0, .30); f = max(0, u - .26); x = lerp(TOW[0] + 9.5, 89, s) + 14 * f; t.location = (x, 10, 0 - 74 * f * f - 6 * f); t.rotation_euler = (0, .10 * s + 2.0 * f, 0); c.reach('L', (min(x - 7, 80), 11, 16), (0, .3, 1)); c.look(.45, .30, 0); c.eyes(1, .4, (.25, -.3)); vis(t, f < .80); sp(u - .26 - .70); cm(u, k, j=quake(u, .97, .5, .3))
    return up
def dared():
    w, c = push_set(); vis(w.tower, False); c.leg('R', .04); cm = shot(((38, -26, 80), (46, 48, 85)), ((40, -18, 82), (46, 48, 86)), (29, 30), .02)
    def up(u, k): q = ss(u, .15, .5); c.look(-.06, .05, .12, (0, 0, .1 * pulse(u, .3, .2))); c.eyes(.60 - .55 * pulse(u, .72, .16), .15, (0, 0)); c.mouth(0); c.ears(.1, .1); c.breathe(u); cm(u, k)
    return up
def churchf():
    w = World('sit', clear=[((30, 22), 34), ((52, -22), 14), ((70, -22), 14), ((60, -58), 13)], full=False, skip=('hall', 'post', 'tower')); c = zcat(w, 32, 22); c.leg('R', .04); e = w.church; cm = shot(((58, -92, 9), (56, -8, 30)), ((62, -88, 9), (60, -8, 30)), (23, 23), .02)
    def up(u, k): s = ss(u, .05, .75); x = 52 + 30 * s; e.location = (x, -22, 0); e.rotation_euler = (0, .10 * sin(u * 26) * (1 - s) + .30 * ss(u, .6, .86), 0); w.bell.rotation_euler = (0, .9 * sin(u * 17), 0); c.reach('L', (x - 6, -18, 9), (0, .3, 1)); c.look(.20 + .25 * s, .34, 0); c.eyes(1, .4, (.1, -.3)); cm(u, k)
    return up
def m_bus():
    e = empty(); ye = '#ffb81e'; P = [B_((2.7, 8.6, 2.7), ye, (0, .4, 2.0), .08), B_((2.4, 1.4, 1.3), ye, (0, -4.5, 1.3), .15), B_((2.2, .15, 1.1), '#22303c', (0, -3.95, 2.6), .1, rough=.08), B_((2.76, 8.4, .18), '#1a1a1a', (0, .4, 1.35)), B_((2.5, .25, .4), '#1a1a1a', (0, -5.2, .75))] + [B_((2.78, 1.0, .95), '#8fd0f0', (0, y, 2.55), .12, rough=.1) for y in np.arange(-2.7, 4.3, 1.35)] + [cyl(.6, .4, T('#1a1a1e', rough=.7), (g * 1.2, y, .6), (0, pi / 2, 0)) for g in (-1, 1) for y in (-3.2, 2.9)] + [cyl(.3, .44, T('#e8e8ee'), (g * 1.2, y, .6), (0, pi / 2, 0)) for g in (-1, 1) for y in (-3.2, 2.9)] + [word('BUS', .9, '#1a1a1a', (g * 1.36, 0, 1.58), (pi / 2, 0, g * pi / 2)) for g in (-1, 1)]; [setattr(o, 'parent', e) for o in P]; return e
def bus():
    w = World('sit', clear=[((44, 34), 36), ((66, 2), 14), ((66, -20), 15)], full=False, skip=('hall', 'church', 'tower')); c = zcat(w, 42, 36); b = m_bus(); b.scale = (1.9,) * 3; D = person({**FOLK[1], 'top': '#2f6fd6', 'hat': 'cap'}, 'flat', 2.3); D2 = [folk(i, 'flat', 1.8) for i in (0, 4, 6)]; cm = shot(((66, -36, 5), (70, 6, 11)), ((67, -34, 5), (72, 6, 11)), (24, 24)); c.leg('R', .04)
    def up(u, k):
        x = 66 + 26 * ss(u, .0, .8); f = max(0, u - .55); b.location = (x, 0, .1 - 12 * f * f); b.rotation_euler = (0, .25 * sin(u * 22) * math.exp(-u * 3) + 1.6 * f, pi / 2 + .1); c.reach('L', (x - 9, 2, 5), (0, .3, 1)); D.pose(arm=((1.0, -.25), (1.0, -.25)), fore=((1.0, -.7), (1.0, -.7)), head=(0, 0, .35 * ss(u, .2, .5))); D.at(63, -20, .1, .1); blink(D, u, 1); [(d.pose(head=(0, 0, .5 * ss(u, .2, .6))), d.at(66.4 + 2.6 * i, -18.5 + .6 * (i % 2), .1, 0), blink(d, u, i)) for i, d in enumerate(D2)]; cm(u, k)
    return up
def turns():
    w = World('sit', clear=[((20, 20), 36)], full=False, skip=('hall', 'church', 'tower')); c = zcat(w, 26, 26); cm = shot(((60, -66, 66), (34, 14, 82)), ((66, -58, 68), (38, 12, 82)), (29, 30), .02, .1, .9)
    def up(u, k): q = ss(u, .25, .85); c.breathe(u); c.look(-.15 + 1.05 * q, .10 + .10 * q, .05 * q); c.eyes(1 - .97 * pulse(u, .40, .06), .15 + .45 * ss(u, .9, 1.2), (.35 * ss(u, .1, .3) * (1 - q), -.1)); c.ears(.2 * q, -.1 * q); cm(u, k)
    return up
def still():
    w, G, _ = balcony(cat='sit', cp=(98, -4, -60), clear=[((92, -10), 40)], skip=('hall', 'church', 'tower'), full=False); o = w.o; c = w.cat; tea(G); cm = shot(((o.x + 2.5, o.y - 19, o.z + 1.0), (o.x - .6, o.y + 8, o.z + 6)), ((o.x + 2, o.y - 16.5, o.z + 1.2), (o.x - .6, o.y + 8, o.z + 6.6)), (24, 24), .02)
    def up(u, k): c.root.location.z = lerp(-72, -44, eio(seg(u, 0, 1.2))); c.look(.05, .16, .10); c.eyes(1, .35 + .3 * k, (.05, -.25)); G.pose(arm=((.1, .05), (1.0, -.05)), fore=((.2, 0), (1.0 + .3 * ss(u, .5, .8), -.1)), head=(0, 0, .45 * ss(u, .75, .95) * -1)); G.at(o.x + 2.2, o.y - 4.3, o.z, .2); blink(G, u, 1.4); cm(u, k)
    return up
def stairs():
    start(cloud=.05, haze=9000.); wl = T('#f3ead8', rough=.85, coat=0, em=.22); lathe('w', [(5.0, -30), (5.0, 14)], wl, 72); st, rl = T('#d99a5c', rough=.6, em=.10), T('#e23b3b', rough=.4); cyl(.8, 46, T('#e8dcc4', rough=.8, coat=0, em=.2), (0, 0, -8)); N = 90; da = .30; dz = .36
    for i in range(N): a = i * da; z = -26 + i * dz; o = B_((4.0, 1.75, .22), st, (2.8 * cos(a), 2.8 * sin(a), z), .06, rot=(0, 0, a)); (cyl(.05, 1.7, rl, (4.5 * cos(a), 4.5 * sin(a), z + .85)) if i % 2 == 0 else 0)
    Q = np.array([(4.5 * cos(i * da), 4.5 * sin(i * da), -26 + i * dz + 1.75) for i in range(N)]); mesh('rl', rings(Q, np.full(N, .10), 8), grid_faces(N, 8, True), rl); [B_((.3, 1.4, 2.2), '#cfeaff', (4.95 * cos(a), 4.95 * sin(a), z), rot=(0, 0, a), em=1.6) for a, z in ((1.2, 0), (2.6, -6), (4.4, -3), (5.6, 3))]; [point((1.5 * cos(a), 1.5 * sin(a), z), 700, '#ffe8c4', .5) for a, z in ((0, 6), (2, 1), (4, -4), (1, -9), (3, -14))]; K = person(KID, 'scared', 1.8)
    def up(u, k): i = 50 + u * 11.5; a = i * da; z = -26 + i * dz + .12; ph = u * 17; s = sin(ph); K.pose(arm=((1.0 * s, .1), (-1.0 * s, .1)), fore=((1.2, 0), (1.2, 0)), leg=(max(0, -s) * 1.1, max(0, s) * 1.1), shin=(max(0, -s) * 1.2, max(0, s) * 1.2), body=(.22, 0, 0), head=(-.35, 0, 0), up=.05 * abs(cos(ph))); K.at(2.9 * cos(a), 2.9 * sin(a), z, a + pi); b = a + 1.02; cam(V((2.6 * cos(b), 2.6 * sin(b), z + 4.0)) + hh(u, .05), V((2.9 * cos(a), 2.9 * sin(a), z + 1.3)) + hh(u, .04, 3), 20)
    return up
def lever():
    w, G, K = balcony('scared', 'flat', 0, True, clear=[((92, -10), 40)], cp=(80, 30, -30), skip=('hall', 'church', 'tower'), full=False); o = w.o; c = w.cat; bx = empty(tuple(o + V((-.9, -4.3, 0)))); [setattr(q, 'parent', bx) for q in (B_((1.5, .7, 2.5), '#5a6a80', (0, 0, 1.25), .08), B_((.66, .06, .5), '#1c2434', (.40, -.36, 1.95), .05))]; on_, of_ = word('ON', .36, '#7cf08a', (.40, -.41, 1.95), deep=.02, em=.9), word('OFF', .32, '#ff6a5a', (.40, -.41, 1.95), deep=.02); on_.parent = of_.parent = bx; L = empty((-.32, -.4, 1.35), bx); [setattr(q, 'parent', L) for q in (cap((0, 0, 0), (0, -1.3, 0), .07, .07, T('#e8ecf2', metallic=.6, rough=.3)), ball(.20, T('#ff2a2a', rough=.2, coat=1), (0, -1.35, 0), 24))]; Lp = point(tuple(o + V((0, -1, 3))), 0, '#ff2020', 1.2); lm = T('#ff2a2a', rough=.1, coat=1, em=.25); cm = shot(((o.x - 1.2, o.y - 12.2, o.z + 2.7), (o.x - .3, o.y, o.z + 2.1)), ((o.x - .9, o.y - 11.0, o.z + 2.7), (o.x - .3, o.y, o.z + 2.2)), (26, 26)); em = lm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; tb = .62
    def up(u, k): q = ss(u, tb - .15, tb); b = ss(u, tb, tb + .1); vis(on_, u >= tb); vis(of_, u < tb); L.rotation_euler = (lerp(-.75, .75, q), 0, 0); K.pose(arm=((2.35 - 1.25 * q, .1), (2.35 - 1.25 * q, .1)), fore=((.1, 0), (.1, 0)), body=(.05 + .18 * q, 0, 0), head=(-.15 + .1 * q, 0, .3)); K.at(o.x - .95, o.y - 5.35 + .0, o.z, pi - .75); K.at(o.x - 2.35, o.y - 5.2, o.z, 1.15); G.pose(arm=((2.4 * b, .3), (2.4 * b, .3)), head=(-.05, 0, -.4)); G.at(o.x + 1.9, o.y - 4.5, o.z, -.3); blink(G, u, 1.5); blink(K, u, 1.2); em.default_value = .25 + 1.3 * b; Lp.data.energy = 2600 * b; f = max(0, u - tb) * 1.6; w.sheet.location = o + V((3 * f * f + 2 * f, 4 * f, 9 * f)); w.sheet.rotation_euler = (.6 * f, 1.3 * f, 0); c.look(-.1, .3, 0); c.eyes(1, .5); cm(u, k, j=quake(u, tb, .06, .2))
    return up
def dotmat():
    m = M('dot'); g = m.new('Attribute', attribute_name='e').outputs['Fac']; e = m.new('Emission', i_Color=C('#ff1010')); m.l.new(m.rng(g, 0, 1, 1., 1.08), e.inputs[1]); t = m.new('BsdfTransparent'); x = m.new('MixShader'); m.l.new(m.math('POWER', g, .45), x.inputs[0]); m.l.new(t.outputs[0], x.inputs[1]); m.l.new(e.outputs[0], x.inputs[2]); m.l.new(x.outputs[0], m.out.inputs[0]); return m.m
class Dot:   # the red dot and its beam from the lighthouse
    def __init__(s, r=5., beam=True):
        a = np.linspace(0, 6.283, 48, endpoint=False); R = [0.02, .55, .62, 1.0]; E_ = [1, 1, .45, 0]; s.o = mesh('dot', np.array([[(q * cos(t), q * sin(t), .35 * (1 - q)) for t in a] for q in R]).reshape(-1, 3), grid_faces(4, 48), dotmat()); attr(s.o, 'e', np.repeat(E_, 48)); s.o.scale = (r,) * 3; s.o.visible_shadow = False; s.r = r; m = M('beam'); e = m.new('Emission', i_Color=C('#ff2020'), i_Strength=1.5); t = m.new('BsdfTransparent'); x = m.new('MixShader', i_Fac=.42); m.l.new(t.outputs[0], x.inputs[1]); m.l.new(e.outputs[0], x.inputs[2]); m.l.new(x.outputs[0], m.out.inputs[0]); s.b = None
        if beam: n = 12; q = np.linspace(0, 6.283, n, endpoint=False); s.b = mesh('bm', [(cos(t), sin(t), z) for z in (0, 1) for t in q], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m.m); s.b.visible_shadow = False
    def at(s, x, y, z=None, w=1.0):
        z = float(hf(np.array(float(x)), np.array(float(y)))) + .3 if z is None else z; s.o.location = (x, y, z)
        if s.b: p0 = V((LIT[0], LIT[1], 34)); d = V((x, y, z)) - p0; s.b.location = p0; s.b.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); s.b.scale = (w, w, d.length)
def dot():
    w = World('sit', lamp=1, clear=[((30, 30), 36)], full=False, skip=('hall', 'church', 'tower')); c = zcat(w, 26, 40); d = Dot(9.); cm = shot(((158, -150, 58), (56, -38, 26)), ((150, -146, 56), (50, -38, 26)), (25, 25), .03)
    def up(u, k): x = lerp(100, 62, eo(u / .5)) ; y = -96 + 6 * sin(u * 6) * ss(u, .4, .6); d.at(x, y); c.look(lerp(.9, .25, ss(u, .15, .5)), .3, 0); c.eyes(1, .6, (0, -.3)); c.tail(sit_tail(u)); cm(u, k)
    return up
def found():
    w = World('sit', lamp=1, clear=[((6, 10), 38), ((6, -38), 25)], full=False, skip=('hall', 'church', 'tower', 'bowl', 'post')); c = zcat(w, 6, 16); d = Dot(8., False); cr = Crowd([(-6, -62, .1), (-2, -66, .1), (3, -67, .1), (10, -66, .1), (15, -64, .1), (19, -60, .1)], pi, 1.9, ('stand',)); cm = shot(((8, -118, 26), (6, 0, 38)), ((7, -108, 26), (6, 0, 39)), (24, 24), .02); c.leg('R', .05); c.leg('L', .05)
    def pos(u): return 6 + 24 * sin(u * 4.2) * ss(u, 0, .3), -40 + 6 * sin(u * 8.4)
    def up(u, k): x, y = pos(u); d.at(x, y, .4); x, y = pos(max(0, u - .10)); c.look(math.atan2(x - 6, 60) * 1.25, .42, .10 * sin(u * 4.2 - .4), (.25 * sin(u * 4.2 - .3), 0, -.2)); c.eyes(1, .45 + .4 * k, (.25 * sin(u * 4.2), -.4)); c.ears(-.1, -.1); c.breathe(u); c.tail(sit_tail(u, .5)); cm(u, k)
    return up
def black():
    w = World('sit'); c = zcat(w, 0, 100); c.tail(sit_tail(0)); d = point((0, 30, 70), 60000, '#ff2020', 6); cm = shot(((0, 14, 88), (0, 88, 90)), ((0, 26, 88), (0, 88, 90.5)), (25, 25), .02)
    def up(u, k): q = eo(seg(u, .25, .75)); c.look(.03 * sin(u * 30) * q, .03, 0); c.eyes(1, .02 + .98 * q, (.12 * sin(u * 7) * (1 - q), 0)); c.ears(.15 * q, .15 * q); d.data.energy = 30000 * (.5 + .5 * sin(u * 9)); cm(u, k)
    return up
def crouch(c, u, wig=1., low=1.):
    c.bod.location = (0, .0, 4.75 - 1.85 * low); q = sin(u * 15) * wig; c.bod.rotation_euler = (.24 * low, .06 * q, .07 * q); bpy.context.view_layer.update(); R = c.root.matrix_world; [c.reach(n, R @ V((x + .0, y, .55)), p) for n, x, y, p in (('R', -1.25, -5.2, (0, 1, .4)), ('L', 1.25, -5.0, (0, 1, .4)), ('BR', -1.5, 2.6, (0, -1, .2)), ('BL', 1.5, 2.6, (0, -1, .2)))]
def wiggle():
    w = World('stand', 8.5, clear=[((6, 0), 50)], full=False, skip=('hall', 'church', 'tower', 'bowl', 'post')); c = zcat(w, 4, 10, 0, .55); cm = shot(((-30, -140, 50), (13, -2, 26)), ((-24, -130, 46), (19, -2, 27)), (25, 27), .02); d = Dot(6, False); cr = Crowd([(-10, -72, .1), (-6, -74, .1), (0, -75, .1), (12, -74, .1), (17, -73, .1)], pi, 1.9, ('stand',))
    def up(u, k): crouch(c, u, ss(u, .35, .7)); c.look(-.45, .08, .04 * sin(u * 15), (0, -.2, -.6)); c.eyes(1, 1., (0, -.2)); c.tail(lambda i: (.42 if i == 0 else .10, 0, .25 * sin(u * 9 - i * .6))); d.at(28 + 2 * sin(u * 13), -58 + 1 * sin(u * 17), .4); cr.up(u); cm(u, k)
    return up
def gallop(c, u, sp=9., am=1.):
    p = u * sp; s = sin(p); c.bod.location = (0, 0, 4.75 + .55 * am * max(-.3, sin(p + .6))); c.bod.rotation_euler = (.16 * am * sin(p - .5), 0, 0); f = .95 * am; c.leg('R', f * sin(p) + .1, .5 * max(0, cos(p))); c.leg('L', f * sin(p - .5) + .1, .5 * max(0, cos(p - .5))); c.leg('BR', -f * sin(p + .3), -.6 * max(0, cos(p))); c.leg('BL', -f * sin(p - .2), -.6 * max(0, cos(p - .5))); c.tail(lambda i: (.30 if i == 0 else .10 + .06 * sin(p - i * .5), 0, .10 * sin(p * .5 - i * .4)))
def run_at(c, x, y, x1, y1, z=None): c.root.location = (x, y, (float(hf(np.array(float(x)), np.array(float(y)))) if z is None else z)); c.root.rotation_euler = (0, 0, math.atan2(x1 - x, -(y1 - y)))
def hills():
    w = World('stand', 7.5, full=False, skip=('hall', 'church', 'tower', 'post', 'light')); c = w.cat; d = Dot(9., False); pth = lambda t: (-215 + 95 * t, 170 + 22 * sin(t * 1.3)); cm = None
    def up(u, k): t = u; x, y = pth(t); x1, y1 = pth(t + .05); run_at(c, x, y, x1, y1); gallop(c, u, 11.); c.look(0, .15, 0); c.eyes(1, 1.); dx, dy = pth(t + .62); d.at(dx, dy, float(hf(np.array(dx), np.array(dy))) + 15); z = c.root.location.z; cam(V((x + 24 + 20 * k, y - 135, z + 52)) + hh(u, .05), V((x + 12, y, z + 28)) + hh(u, .3, 3), 25)
    return up
LAKE = (-190, 40)
def lake():
    w = World('stand', 6., full=False, skip=('hall', 'church', 'tower', 'post', 'light'), trees=True, lake=(-190, 40, 72)); c = w.cat; zl = float(hf(np.array(-190.), np.array(40.))) ; zl += 6; o = cyl(56, 10, T('#e8d29a', rough=.9, coat=0), (*LAKE, zl - 4.6), n=90); m = T('#1fa4ee', rough=.06, coat=.5); cyl(44, .5, m, (*LAKE, zl + .5), n=90); cyl(105, 12, T('#5cb842', rough=.95, coat=0), (*LAKE, zl - 5.9), n=90); d = Dot(4.5, False); r = RG(3); a = r.uniform(0, 6.28, 40); q = r.uniform(78, 100, 40); [put(m_pine(i % 3), LAKE[0] + q[i] * cos(a[i]), LAKE[1] + q[i] * sin(a[i]), zl, 0, r.uniform(4, 6)) for i in range(40) if sin(a[i]) > .1]; [put(fuse('boat', lambda: (blob(1.6, 3.4, .8, T('#e23b3b', rough=.4), (0, 0, .3), .7), cyl(.1, 7, T('#c08a54'), (0, 0, 3.6)), mesh('sl', [(0, .2, 1.4), (0, 3.2, 1.6), (0, .2, 6.8)], [(0, 1, 2)], T('#ffffff'), False))), LAKE[0] + x, LAKE[1] + y, zl + .6, w_, 1.5) for x, y, w_ in ((-10, 6, .5), (14, -8, 2), (4, 22, 1.2))]
    def up(u, k): a = -2.4 + u * 4.6; p = lambda a: (LAKE[0] + 60 * cos(a), LAKE[1] + 60 * sin(a)); run_at(c, *p(a), *p(a + .02), zl); gallop(c, u, 12.); c.root.rotation_euler.y = -.2; c.look(.2, .15, 0); c.eyes(1, 1.); d.at(*p(a + .85), zl + .6); cam(V((LAKE[0] + 10, LAKE[1] - 165, zl + 135)) + hh(u, .05), V((LAKE[0], LAKE[1] - 4, zl + 14)), 22)
    return up
def postoff():
    w = World('stand', 4.6, full=False, clear=[((24, -20), 26), ((26, -70), 24)], skip=('hall', 'church', 'tower', 'light')); c = w.cat; px, py = POST; r = RG(8); env = fuse('env', lambda: (B_((1.0, .04, .66), '#ffffff', (0, 0, 0)), curve([(-.48, -.03, .30), (0, -.03, -.05), (.48, -.03, .30)], .018, T('#b8bcc4'), None, 12), blob(.09, .03, .09, T('#e23b3b'), (.34, -.02, .18), 1))); E_ = [(put(env, 0, 0, 0, 0, r.uniform(1.2, 2.0)), r.uniform(-1, 1, 3), r.uniform(-1, 1, 3)) for _ in range(300)]; kids = [o for o in w.post.children]; H0 = [(o, o.location.copy(), o.rotation_euler.copy(), r.uniform(-1, 1, 3)) for o in kids]; D = person({**FOLK[3], 'top': '#e23b3b'}, 'scared', 2.1); cm = shot(((31, -106, 22), (24, -36, 13)), ((30, -112, 23), (24, -36, 14)), (26, 26)); tb = .42; dt = Dot(3., False)
    def up(u, k):
        y = 62 - 150 * max(0, u) * .62 + 0; y = lerp(50, -36, min(1, u / .75)) if u < .75 else -36 - 14 * (u - .75); run_at(c, 24, y, 24, y - 1, 0); gallop(c, u, 12., 1 if u < .8 else .6); c.look(.1 * sin(u * 9), .10, 0); c.eyes(1, 1.); f = max(0, u - tb)
        for o, l, a, v in H0: o.location = l + V((v[0] * 46 * f, -abs(v[1]) * 40 * f, (22 + 20 * abs(v[2])) * f - 26 * f * f)); o.rotation_euler = (a.x + f * 5 * v[0], a.y + f * 5 * v[1], a.z + f * 4 * v[2])
        for o, v, q in E_: o.hide_render = f <= 0; o.location = (px + v[0] * (4 + 34 * f), py - 2 + v[1] * 4 - 48 * f * (.4 + .6 * abs(q[0])), 3 + 26 * f * (.4 + abs(v[2])) - 17 * f * f); o.rotation_euler = (q[0] * 9 * f, q[1] * 9 * f, q[2] * 6)
        D.pose(arm=((.2 + 2.3 * (f > 0), .3), (.2 + 2.3 * (f > 0), .3)), head=(0, 0, .6 * (u < tb))); D.at(33, -78, .1, -.1); blink(D, u, 1); dt.at(24 + 2 * sin(u * 9), -72, .4); cm(u, k, j=quake(u, tb, .5, .35))
    return up
def sleepy():
    w = World('sit', clear=[((0, 24), 38)], full=False, skip=('hall', 'church', 'tower', 'bowl')); c = zcat(w, 0, 26); cm = shot(((-14, -62, 66), (0, 14, 82)), ((-10, -54, 70), (0, 14, 84)), (28, 28), .02); c.leg('R', .04); c.leg('L', .04)
    def up(u, k): q = ss(u, .08, .45) * (1 - ss(u, .85, 1.15)); c.mouth(1.15 * q); c.look(.05, .05 - .30 * q, .06, (0, 0, .1 * q)); c.eyes(.42 * (1 - q), .7); c.ears(-.3 * q, -.3 * q); c.breathe(u); cm(u, k)
    return up
def pick():
    w, G, K = balcony('flat', 'flat', 1, False, clear=[((0, 24), 38)], cp=(0, 26, 0), skip=('hall', 'church', 'tower'), full=False); o = w.o; bx = empty(tuple(o + V((-.9, -4.95, 0)))); [setattr(q, 'parent', bx) for q in (cyl(.13, 1.0, T('#5a6a80', metallic=.5, rough=.3), (0, 0, .5)),)]; wh = empty((0, -.05, 1.12), bx); wh.rotation_euler = (.75, 0, 0); wh.scale = (.75,) * 3; a = np.linspace(0, 6.283, 40); wd = T('#a8602c', rough=.4, coat=.4); W_ = empty((0, 0, 0), wh); [setattr(q, 'parent', W_) for q in [mesh('wr', rings(np.array([(.75 * cos(t), .75 * sin(t), 0) for t in a]), np.full(40, .075), 10), grid_faces(40, 10), wd), ball(.16, T('#ffc62e', metallic=.7, rough=.2), (0, 0, 0), 16)] + [cap((0, 0, 0), (1.0 * cos(t), 1.0 * sin(t), 0), .045, .055, wd) for t in np.arange(8) * pi / 4]]; tea(G); point(tuple(o + V((0, -2.4, 4))), 900, '#ff3a2a', .8); cm = shot(((o.x + .9, o.y - 11.6, o.z + 3.0), (o.x + .3, o.y, o.z + 1.9)), ((o.x + .5, o.y - 10.4, o.z + 2.9), (o.x + .1, o.y, o.z + 1.9)), (28, 29))
    def up(u, k): q = sin(u * 4) * .5; W_.rotation_euler = (0, 0, q); K.pose(arm=((.75 + .2 * q, .12), (.75 - .2 * q, .12)), fore=((.55, 0), (.55, 0)), head=(-.05, .12 * ss(u, .5, .8), .55 - 1.1 * ss(u, .65, .95))); K.at(o.x - 1.0, o.y - 4.0, o.z, 0); G.pose(arm=((.1, .05), (1.0, -.05)), fore=((.2, 0), (1.2, -.1)), head=(0, 0, -.5)); G.at(o.x + 2.0, o.y - 4.3, o.z, 0); blink(K, u, 1.0); blink(G, u); cm(u, k)
    return up
def leftbit():
    w, G, _ = balcony('smug', None, 1, False, cat='curl', cp=(-160, 60, 0)); o = w.o; tea(G); w.cat.eyes(0, .3); point(tuple(o + V((0, -2.4, 4))), 500, '#ff3a2a', .8); cm = shot(((o.x + 1.6, o.y - 9.2, o.z + 2.5), (o.x + 1.2, o.y - 4, o.z + 2.0)), ((o.x + 1.5, o.y - 8.6, o.z + 2.5), (o.x + 1.2, o.y - 4, o.z + 2.0)), (30, 31)); a, b = LN['d6'][0] - T0['leftbit'], LN['d6'][1] - T0['leftbit']
    def up(u, k): G.pose(arm=((.1, .05), (1.0, -.05)), fore=((.2, 0), (1.35, -.1)), head=(.02, .08 * k, -.35 * ss(u, .05, .3))); G.at(o.x + 1.2, o.y - 4.2, o.z, 0); mouths(G, u, a, b - .05, 'smile'); [setattr(e, 'scale', (1.34, 1, 1.0)) for e in G.eye]; cm(u, k)
    return up
def onto():
    w = World(None, lamp=1, full=False, skip=('hall', 'tower')); d = Dot(5.5, False); sx, sy = SCH; e = Dot(1, False); cr = Crowd(np.c_[RG(2).uniform(sx - 12, sx + 12, 26), RG(3).uniform(sy - 24, sy - 13, 26), np.full(26, .1)], RG(4).uniform(-.6, .6, 26), 1.35, ('stand', 'cheer'), 'smile', hop=.3); vis(e.o, False); cm = shot(((sx + 26, sy - 60, 44), (sx + 10, sy, 4)), ((sx + 18, sy - 56, 40), (sx, sy, 5)), (28, 29), .02)
    def up(u, k): q = ss(u, .05, .55); x = lerp(sx + 34, sx, q); on = abs(x - sx) < 13; d.at(x, lerp(sy - 10, sy - 1.5, q), (.5 if not on else 9.9) + 7.0 * ss(4.8 - abs(x - sx), 0, 1.2)); d.o.scale = (5.5 + .5 * sin(u * 12),) * 3; cr.up(u); cm(u, k)
    return up
def school_():
    sx, sy = SCH; w = World('curl', 8.6, clear=[((sx, sy + 48), 54), ((sx + 4, sy - 40), 24)], skip=('hall', 'bowl'), full=False); c = zcat(w, sx - 8, sy + 48.5, 0); c.eyes(0, .3); c.look(.06, .06, .07, (0, 0, .95)); c.tail(curl_tail); w.school.location.y = sy - 5; r = RG(5); n = 60; cr = Crowd(np.c_[r.uniform(sx - 16, sx + 20, n), r.uniform(sy - 34, sy - 14, n), np.full(n, .1)], r.normal(0, .3, n), 1.5, ('cheer', 'run', 'cheer', 'cheer'), 'smile', hop=1.0, sp=11); z = zzz(1, (sx + 13, sy - 14, 40), 1.0); lawn(sx - 20, sx + 22, sy - 48, sy - 30, 1500); r2 = RG(1); pp = [(put(fuse(('pp', i % 4), lambda i=i: B_((.7, .03, .9), ['#ffffff', '#fff2a8', '#dcefff', '#ffd6c4'][i % 4], (0, 0, 0))), 0, 0, 0, 0, 1.), r2.uniform(-1, 1, 3), r2.random()) for i in range(60)]; cm = shot(((sx + 8, sy - 58, 6), (sx + 1, sy, 17)), ((sx + 5, sy - 52, 5), (sx + 1, sy, 18)), (24, 24), .02)
    def up(u, k):
        c.root.location.z = 26 * (1 - eo(u / .28)) ** 2; c.breathe(u, 1.8, 2.6); z(u); cr.up(u); [(setattr(o, 'location', (sx + v[0] * 18, sy - 24 + v[1] * 10, 4 + 12 * ((h - u * .35) % 1))), setattr(o, 'rotation_euler', (u * 4 * v[0], u * 3 * v[1], v[2] * 6))) for o, v, h in pp]; cm(u, k, j=quake(u, .2, .35, .2))
    return up
def view_set(kf, gf):   # from the sea side, the two of them on the balcony, the town and the sleeping cat behind
    sx, sy = SCH; w = World('curl', 10., lamp=0, clear=[((-68, -28), 58)], skip=('hall', 'bowl'), full=False, sund=(.75, -.62, .75)); c = zcat(w, -80, -20, 0, 1.04); c.eyes(0, .3); c.look(.0, .05, .05, (0, 0, .8)); c.tail(curl_tail); o = V((LIT[0], LIT[1], w.light['z'] + 32)); K = person(KID, kf, 1.8); G = person(GRAN, gf, 1.9); tea(G, 'L'); tea(K, 'L'); vis(w.light, True); return w, c, o, K, G
def nobody():
    w, c, o, K, G = view_set('calm', 'smug'); p = o + V((3.0, -3.0, 0)); d = V((.86, -.5, 0)); s = V((.5, .86, 0)); A, B = o + d * 4.55 - s * 1.35, o + d * 4.55 + s * 1.25; yw = math.atan2(d.x, -d.y); z = zzz(1, (0, 0, 70), .0001); cm = shot((tuple(o + d * 12.6 + s * 1.9 + V((0, 0, 4.2))), tuple(o - s * 1.9 + V((0, 0, 2.5)))), (tuple(o + d * 11.6 + s * 1.7 + V((0, 0, 4.1))), tuple(o - s * 1.9 + V((0, 0, 2.5)))), (27, 28))
    def up(u, k): c.breathe(u, 1.8, 2.6); q = ss(u, .5, .8) * (1 - ss(u, 1.2, 1.5)); K.pose(arm=((.1, .05), (.9 + .3 * q, .0)), fore=((.2, 0), (1.1, -.1)), head=(0, 0, .35)); G.pose(arm=((.1, .05), (.9 + .3 * q, .0)), fore=((.2, 0), (1.1, -.1)), head=(0, 0, -.35)); K.at(*A, yw); G.at(*B, yw); blink(K, u, .4); blink(G, u, 1.1); cm(u, k)
    return up
def end():
    w, c, o, K, G = view_set('flat', 'smug'); d = V((.86, -.5, 0)); s = V((.5, .86, 0)); A, B = o + d * 4.55 - s * 1.35, o + d * 4.55 + s * 1.25; yw = math.atan2(d.x, -d.y); cm = shot((tuple(A + d * 6.4 + s * 1.2 + V((0, 0, 3.0))), tuple(A - s * .2 + V((0, 0, 2.2)))), (tuple(A + d * 5.3 + s * 1.0 + V((0, 0, 2.9))), tuple(A - s * .2 + V((0, 0, 2.2)))), (28, 28)); K.say('line')
    def up(u, k): c.breathe(u, 1.8, 2.6); q = ss(u, .95, 1.15); K.say('smile' if u > 1.02 else 'line'); K.pose(arm=((.1, .05), (.9, .0)), fore=((.2, 0), (1.1 + .3 * ss(u, 1.3, 1.6), -.1)), head=(.02, .06 * q, .05 - .05 * q)); G.pose(arm=((.1, .05), (.9, .0)), fore=((.2, 0), (1.4, -.1)), head=(0, 0, -.55)); K.at(*A, yw - .15); G.at(*B, yw); blink(K, u, .3, 5.); blink(G, u, 1.1); cm(u, k)
    return up
S0 = {n: globals().get({'tower': 'tower_sh', 'school': 'school_'}.get(n, n)) for n, _, _ in CUT}; assert all(S0.values()), [n for n in S0 if not S0[n]]
def absolute(n, a, b):   # render3d.py counts in seconds from the start of the video
    def build(): up = S0[n](); return lambda t: up(t - a, (t - a) / (b - a))
    return build
SC = {n: absolute(n, a, b) for n, a, b in CUT}
