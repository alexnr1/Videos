"""Biscuit: a dog the size of a mountain with a town on her back. Same real-hair coat as the cat (ep3-cat/cat3d.py), new sculpt, neck, tail and gait.
Dog(S) -> .walk(ph) .stand() .lie(k) .neck(pitch, yaw) .look(yaw, pitch, roll) .eyes(open) .mouth(k) .wag(fn) .ears(...)   (1 dog unit = S metres, faces -y)"""
import sys, os; HD = os.path.dirname(os.path.abspath(__file__)); os.environ['EPB'] = HD + '/build'; sys.path[:0] = [HD, HD + '/../ep3-cat', HD + '/..', HD + '/../../inside-3d']
import cat3d as C3; C3.CACHE = HD + '/build/cache'; os.makedirs(C3.CACHE, exist_ok=True); from cat3d import *
GO, GO2, BR, WH = '#e9a548', '#fbd08a', '#8f4f22', '#fff3de'
def coat(P, part):   # colour of every hair: gold, brown ears and patch, cream face, chest and feet, grey in the muzzle
    x, y, z = P.T; ax = np.abs(x); n = fbm3(P, 1.2, 3); base = lin(GO) + (lin(GO2) - lin(GO)) * np.clip(.5 + .7 * n, 0, 1)[:, None]; s = np.zeros(len(P)); w = np.zeros(len(P))
    if part == 'head': w = np.clip((-y - .95) * 2.2, 0, 1) * np.clip(1.25 - z * 1.5, 0, 1); w = np.maximum(w, np.clip(1 - ax * 3.4, 0, 1) * np.clip((-y + .6) * 1.5, 0, 1)); s = np.clip(1.5 - np.hypot(x - .75, z - .55) * 1.25 + .25 * n, 0, 1) * (x > .18)
    elif part == 'body': w = np.clip((-z - .75) * 1.6, 0, 1); w = np.maximum(w, np.clip((-y - 3.3) * 1.8, 0, 1) * np.clip(1.3 - ax, 0, 1)); s = np.clip(1.9 - np.hypot((y - 2.1) * .8, (z - .6) * 1.1) + .3 * n, 0, 1) * np.clip((ax - 1.6) * 4, 0, 1) * (x > 0)
    elif part == 'neck': w = np.clip((-z - .2) * 1.6, 0, 1)
    elif part == 'fore': w = np.clip((-z - .9) * 2.2, 0, 1)
    elif part in ('ear', 'flop'): s = np.full(len(P), .92) if part == 'flop' else np.clip((z - .7) * 1.3, 0, .9)
    elif part == 'arm': pass
    else: s, w = np.full(len(P), part[1]), np.full(len(P), part[2])
    c = base + (lin(BR) - base) * (np.clip(s, 0, 1) * .92)[:, None]; return c + (lin(WH) - c) * np.clip(w, 0, 1)[:, None]
C3.tabby = coat
def rb_(X, Y, Z, h, r): q = [np.abs(a) - b for a, b in zip((X, Y, Z), h)]; return np.sqrt(sum(np.maximum(a, 0) ** 2 for a in q)) + np.minimum(np.maximum(np.maximum(q[0], q[1]), q[2]), 0) - r
TOP = 1.70
def f_body(X, Y, Z): A = np.abs(X); d = rb_(X, Y, Z, (1.35, 3.0, .75), .95); d = smin(d, ell(X, Y, Z, (0, -3.1, -.25), (1.95, 1.45, 1.75)), .5); return smin(d, ell(A, Y, Z, (1.1, 3.0, -.45), (1.25, 1.45, 1.75)), .5)
def f_neck(X, Y, Z): return capd(X, Y, Z, (0, .3, 0), (0, -2.2, 0), 1.45, 1.20)
def f_dhead(X, Y, Z):
    A = np.abs(X); d = ell(X, Y, Z, (0, 0, .10), (1.72, 1.55, 1.55)); d = smin(d, ell(A, Y, Z, (.85, -.45, -.55), (.95, .95, .90)), .6); d = smin(d, capd(X, Y, Z, (0, -1.0, -.45), (0, -2.45, -.55), .98, .70), .55); d = smin(d, ell(A, Y, Z, (.34, -2.35, -.72), (.52, .62, .46)), .3); d = smin(d, ell(A, Y, Z, (.72, -1.18, .92), (.52, .34, .26)), .3); return -smin(-d, ell(A, Y, Z, (.74, -1.50, .36), (.48, .42, .46)), .22)
def f_up(X, Y, Z): d = np.maximum(ell(X, Y, Z, (0, 0, .5), (.95, .42, 1.55)), -Z - .5); d = smin(d, capd(X, Y, Z, (0, 0, .5), (0, -.05, 1.85), .55, .16), .5); return np.maximum(d, -ell(X, Y, Z, (0, -.48, .45), (.70, .52, 1.20)))
def f_flop(X, Y, Z): d = capd(X, Y, Z, (0, 0, .1), (0, .1, -.9), .42, .62); return np.maximum(smin(d, ell(X, Y, Z, (0, .05, -1.35), (.78, .5, .95)), .4), np.abs(Y - .05 * Z) - .30)
def f_djaw(X, Y, Z): return capd(X, Y, Z, (0, -.7, -.1), (0, -1.75, -.05), .55, .40)
class Dog(C3.Cat):
    L1, L2 = 2.05, 2.10; H0 = 5.05
    def __init__(s, S=22., dens=1., head=True):
        s.S, s.root = S, empty(); s.root.scale = (S,) * 3; s.bod = empty((0, 0, s.H0), s.root); K = lambda n: int(n * dens); Z0 = lambda P: 0 * P[:, 0]
        def bl(P): x, y, z = P.T; top = np.clip((z - 1.35) * 5, 0, 1) * np.clip((2.05 - np.abs(x)) * 4, 0, 1); return (.55 + .25 * np.clip(-z - .6, 0, 1)) * (1 - top) + .035 * top
        furry('dbody', f_body, (-2.9, -5.2, -2.7), (2.9, 5, 2.2), .15, K(105000), lambda P: np.stack([.5 * np.sign(P[:, 0]) * np.clip(P[:, 2] - .8, 0, 1), .55 + Z0(P), -1.0 + Z0(P)], 1), bl, 'body', .017, par=s.bod)
        s.nk = empty((0, -3.2, .35), s.bod); furry('dneck', f_neck, (-1.8, -3.8, -1.8), (1.8, 2.1, 1.8), .14, K(32000), lambda P: np.stack([Z0(P), 1 + Z0(P), -.4 + Z0(P)], 1), lambda P: .50 + .35 * np.clip(-P[:, 2], 0, 1), 'neck', .016, par=s.nk)
        s.hd = empty((0, 0, 0), s.bod); s.hd.scale = (1.22,) * 3; s.arm, s.fore, s.hl, s.foot = {}, {}, [], {}; s._head(s.hd, K)
        for n, x, y, z in (('R', -1.15, -2.85, -.95), ('L', 1.15, -2.85, -.95), ('BR', -1.25, 3.0, -.95), ('BL', 1.25, 3.0, -.95)):
            a = s.arm[n] = empty((x, y, z), s.bod); furry('darm', f_arm, (-1.3, -1.4, -3.2), (1.3, 1.4, 1.4), .11, K(13000), lambda P: np.stack([Z0(P), .2 + Z0(P), -1 + Z0(P)], 1), lambda P: .50 + Z0(P), 'arm', .016, par=a); f = s.fore[n] = empty((0, 0, -2.05), a); furry('dfore', f_fore, (-1.1, -1.7, -2.7), (1.1, 1, .8), .09, K(15000), lambda P: np.stack([Z0(P), -.25 * (P[:, 2] < -1.6), -1 + .7 * (P[:, 2] < -1.8)], 1), lambda P: np.where(P[:, 2] < -1.7, .20, .40), 'fore', .014, par=f)
        s.tl = []; p = empty((0, 3.75, .95), s.bod); s.tl.append(p); N_ = 10
        for i in range(N_):
            r0, r1 = (.50, .50) if i < N_ - 2 else (.48, .40); furry(f'dtail{i}', (lambda r0, r1: lambda X, Y, Z: capd(X, Y, Z, (0, 0, 0), (0, .85, 0), r0, r1))(r0, r1) if i < N_ - 1 else lambda X, Y, Z: capd(X, Y, Z, (0, 0, 0), (0, .7, 0), .40, .12), (-.9, -.9, -.9), (.9, 1.8, .9), .12, K(6500), lambda P: np.stack([Z0(P), .8 + Z0(P), -.6 + Z0(P)], 1), lambda P: .62 * (1 - .85 * np.clip((P[:, 2] - .28) * 5, 0, 1)), ('t', .0, 1. if i >= N_ - 2 else 0.), .016, par=p); p = empty((0, .85, 0), p); s.tl.append(p)
        s.eyes(1); s.mouth(0); s.neck(); s.look(); s.ears(); s.wag(); s.stand()
    def _head(s, h, K):
        def fl(P): x, y, z = P.T; return np.stack([x * .7, .7 + 0 * x, .1 + z * .5 - .9 * np.clip(-y - 1.2, 0, 1)], 1)
        def ln(P):
            x, y, z = P.T; A = np.abs(x); e = np.sqrt((A - .74) ** 2 + (z - .36) ** 2 + np.clip(y + 1.0, 0, 9) ** 2); q = .42 + .25 * np.clip(-z - .5, 0, 1); q = q * np.clip((e - .36) * 1.5, .12, 1); q += .30 * np.exp(-((z - 1.0) / .16) ** 2) * (y < -.9) * (A > .3) * (A < 1.15); q = np.where((A < .42) & (y < -1.2) & (z > -.5), .10, q); m = np.sqrt(x ** 2 + (z + .45) ** 2 + np.clip(y + 2.6, 0, 9) ** 2); return q * np.clip(m * 1.1 - .30, .15, 1)
        furry('dhead', f_dhead, (-2.3, -3.6, -2), (2.3, 2.1, 2.2), .08, K(70000), fl, ln, 'head', .0135, stand=.34, par=h); Z0 = lambda P: 0 * P[:, 0]; s.ear = {}
        e = s.ear['R'] = empty((-1.05, .15, 1.05), h); furry('dear', f_up, (-1.2, -.7, -.7), (1.2, .7, 2.6), .07, K(12000), lambda P: np.stack([P[:, 0] * .3, Z0(P), 1 + Z0(P)], 1), lambda P: .24 + Z0(P), 'ear', .012, par=e); blob(.60, .05, 1.0, T('#e8a08a', rough=.7, coat=0), (0, -.06, .48), .95, e, taper=.75); s.den = empty((0, -.34, -.12), e)
        e = s.ear['L'] = empty((1.35, .05, 1.05), h); furry('dflop', f_flop, (-1.1, -.7, -2.6), (1.1, .9, .7), .07, K(13000), lambda P: np.stack([P[:, 0] * .3, Z0(P), -1 + Z0(P)], 1), lambda P: .34 + Z0(P), 'flop', .013, par=e)
        s.ir, s.lid = [], []; blk = T('#0a0605', rough=.04, coat=1); rim = T('#2a120a', rough=.5); m = M('diris'); tc = m.new('TexCoord').outputs['Object']; sp = m.new('SeparateXYZ'); m.l.new(tc, sp.inputs[0]); d = m.math('SQRT', m.math('ADD', m.math('MULTIPLY', sp.outputs[0], sp.outputs[0]), m.math('MULTIPLY', sp.outputs[2], sp.outputs[2]))); c = m.mix(m.rng(d, .30, .52), C('#e08a34'), C('#7a3a12')); c = m.mix(m.rng(d, .55, .64), c, C('#1c0a04')); c = m.mix(m.rng(d, .66, .70), c, C('#fff6ea')); m.l.new(c, m.b.inputs['Base Color']); m.l.new(c, m.b.inputs['Emission Color']); m.set(Roughness=.06, Coat_Weight=1., Emission_Strength=.14); iris = m.m
        for g in (-1, 1):
            c = Vector((g * .74, -1.20, .36)); e = empty(c, h); e.scale = (.80,) * 3; q = ball(.70, iris, (0, 0, 0), 48); q.parent = e; s.ir.append(e); p = mesh('pup', pup_(.40, .42), [f[::-1] for f in grid_faces(9, 40)], blk); p.parent = e; hl = []; s.hl.append(hl)
            for r, x_, z_ in ((.165, .17, .20), (.075, -.18, -.17), (.045, .24, -.05)): q = mesh('hl', cap_(r, x_, z_, .738), grid_faces(4, 24), T('#ffffff', em=1.5)); q.parent = e; hl.append(q)
            hl.append(p); L = empty(c, h); L.scale = (.80,) * 3; s.lid.append(L)
            for sg in (1, -1): q = empty((0, 0, 0), L); furry('dlidu' if sg > 0 else 'dlidl', f_lidu if sg > 0 else f_lidl, (-.9, -.9, -.9), (.9, .9, .9), .05, K(5000), lambda P: np.stack([P[:, 0] * .8, .5 + Z0(P), P[:, 2] * 1.2], 1), lambda P: .10 + Z0(P), ('t', .45 if g > 0 else 0., 0. if g > 0 else .2), .010, par=q); R = .775; curve([(R * 1.01 * math.cos(t), -R * 1.01 * math.sin(t), 0) for t in np.linspace(0, np.pi, 12)], .045, rim, q, 24)
        nz = T('#1d1414', rough=.22, coat=.9); blob(.44, .30, .31, nz, (0, -3.10, -.22), .8, h, taper=-.25); [blob(.10, .06, .07, T('#050303', rough=.6), (g * .19, -3.375, -.28), 1, h) for g in (-1, 1)]; ln_ = T('#3a1a10', rough=.6); [curve([(0, -3.16, -.48), (0, -3.14, -.80), (g * .22, -3.04, -1.00), (g * .52, -2.72, -1.00), (g * .82, -2.25, -.84)], .038, ln_, h, 16) for g in (-1, 1)]
        s.jaw = empty((0, -.95, -.95), h); furry('djaw', f_djaw, (-1, -2.5, -.9), (1, .2, .7), .08, K(6000), lambda P: np.stack([Z0(P), .2 + Z0(P), -1 + Z0(P)], 1), lambda P: .10 + .28 * np.clip(-P[:, 2] * 3, 0, 1), ('j', 0., 1.), .011, par=s.jaw); s.th = blob(.50, .80, .42, T('#6a1620', rough=.4), (0, -2.05, -.95), .9, h); s.tg = blob(.34, .85, .09, T('#f0808a', rough=.35, coat=.5), (0, -1.45, .30), .9, s.jaw)
    def eyes(s, o=1., low=0., gaze=(0, 0), sad=0.):   # sad = lids slope down at the outside
        for i, (e, L) in enumerate(zip(s.ir, s.lid)):
            g = -1 if i == 0 else 1; e.rotation_euler = (-gaze[1], 0, gaze[0]); [vis(q, o > .18) for q in s.hl[i]]; u, d = [c for c in L.children]; u.rotation_euler = (lerp(.12, -.95, o), g * sad * .45, 0); d.rotation_euler = (lerp(.05, .85 - .5 * low, min(1, o * 1.3)), 0, 0)
    def mouth(s, k): s.jaw.rotation_euler = (.50 * k, 0, 0); s.jaw.location = (0, -.95, -.95 - .22 * k); s.th.scale = (1, 1, .12 + .95 * k); s.th.location = (0, -2.0, -.86 - .28 * k); vis(s.th, k > .03); vis(s.tg, k > .03)
    def neck(s, pitch=.80, yaw=0., ln=2.35):   # 0 = straight ahead, 1 = nearly straight up
        s.nk.rotation_euler = (-pitch, 0, yaw); d = Vector((0, -ln * math.cos(pitch), ln * math.sin(pitch))); c, q = math.cos(yaw), math.sin(yaw); s.hp = Vector((-d.y * q * -1 * -1 if False else -d.y * q, d.y * c, d.z)) + s.nk.location + Vector((0, 0, .35)); s.hd.location = s.hp
    def ears(s, r=0., l=0., lo=0.): s.ear['R'].rotation_euler = (-.10 + lo, -.30 - r * .5, -.20 - r); s.ear['L'].rotation_euler = (-.05 + l * .6, -.42 + l, .15)
    def wag(s, fn=None): fn = fn or (lambda i: ((.06 if i == 0 else -.03), 0, 0)); [setattr(e, 'rotation_euler', fn(i)) for i, e in enumerate(s.tl[:-1])]
    def paw(s, n, p):   # paw centre to a point in dog units (root space)
        a, f = s.arm[n], s.fore[n]; q = Vector(p) - s.bod.location; R = s.bod.rotation_euler.to_matrix(); q = R.inverted() @ q - a.location; l1, l2 = s.L1, s.L2; d = min(max(q.length, .5), (l1 + l2) * .999); u = q.normalized(); k = Vector((0, -1 if n[0] == 'B' else 1, .15)); k = (k - u * k.dot(u)).normalized(); c = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d); e = u * l1 * c + k * l1 * math.sqrt(max(0, 1 - c * c)); q1 = (-e).to_track_quat('Z', 'Y'); q2 = (-(u * d - e)).to_track_quat('Z', 'Y'); a.rotation_mode = f.rotation_mode = 'QUATERNION'; a.rotation_quaternion = q1; f.rotation_quaternion = q1.inverted() @ q2
    FT = dict(R=(-1.15, -2.95), L=(1.15, -2.95), BR=(-1.3, 3.15), BL=(1.3, 3.15))
    def stand(s, dn=0., sh=(0, 0, 0)): s.bod.location = (sh[0], sh[1], s.H0 - dn); [s.paw(n, (x, y, .46)) for n, (x, y) in s.FT.items()]
    def walk(s, ph, L=2.3, up=.95, duty=.62, bob=.13, off=dict(R=0., BL=.06, L=.5, BR=.56), lean=.03):   # ph in strides. Move the root L / duty dog units forward per stride and the feet stay planted
        s.bod.location = (.10 * math.sin(2 * math.pi * ph), 0, s.H0 - .12 + bob * math.cos(4 * math.pi * ph)); s.bod.rotation_euler = (.018 * math.sin(4 * math.pi * ph + .6), lean * math.sin(2 * math.pi * ph), .02 * math.sin(2 * math.pi * ph + 1))
        for n, (x, y) in s.FT.items():
            p = (ph + off[n]) % 1
            if p < duty: yy, zz = -L / 2 + L * p / duty, 0
            else: q = (p - duty) / (1 - duty); yy, zz = L / 2 - L * eio(q), up * math.sin(math.pi * q) ** .8
            s.paw(n, (x, y + yy, .46 + zz))
    def run(s, ph): s.walk(ph, 3.6, 1.7, .42, .42, dict(R=0., L=.14, BR=.52, BL=.64), .02); s.bod.rotation_euler.x = .10 * math.sin(2 * math.pi * ph + .6)
    SP = property(lambda s: 2.3 / .62 * s.S)
    RSP = property(lambda s: 3.6 / .42 * s.S)
    def lie(s, k=1.):   # k 0 standing .. 1 flat on her belly, chin on the ground
        e = eio(k); s.bod.location = (0, 0, lerp(s.H0, 1.80, e)); s.bod.rotation_euler = (.16 * math.sin(math.pi * k), 0, 0)
        for n, (x, y) in s.FT.items(): x2, y2 = ((x * 1.25, -5.4) if n[0] != 'B' else (x * 1.75, 2.0)); s.paw(n, (lerp(x, x2, e), lerp(y, y2, e), .46 + .25 * math.sin(math.pi * k)))
        s.neck(lerp(.80, -.10, e), 0, lerp(2.35, 2.55, e)); s.hd.location.z = lerp(s.hd.location.z, 1.72 / 1 - 1.80 + .05, e ** 2)
