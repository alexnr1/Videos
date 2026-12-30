"""A mountain-sized furry cat: sculpted parts, each with its own coat of real hair strands, so it can move and still render fast.
Cat('sit' | 'stand' | 'curl')  ->  .hd head empty, .leg(sd, a, b, out), .look(yaw, pitch, roll), .eyes(open, pupil), .mouth(k), .tail(fn), .breathe(t)"""
import sys, os; H3 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H3 + '/..'); os.environ.setdefault('EPB', H3 + '/build'); os.makedirs(H3 + '/build', exist_ok=True)
from town3d import *; from scipy.spatial import cKDTree; import zlib
OR, OR2, DK, CR = '#f29a3e', '#ffb457', '#b9561c', '#fff4e0'
lin = lambda h: np.array(C(h)[:3])
def fbm3(P, sc, seed=0):   # cheap smooth noise from sines, about -1..1
    r = RG(seed); q = np.zeros(len(P))
    for i in range(7): d = r.normal(size=3); d /= np.linalg.norm(d); q += np.sin(P @ d * sc * (1 + i * .35) + r.uniform(0, 6.28)) / (1 + i * .35)
    return q / 2.6
def hairmat():
    m = M('fur'); a = m.new('Attribute', attribute_name='col').outputs['Color']; hi = m.new('HairInfo'); k = m.rng(hi.outputs['Intercept'], 0, 1, .55, 0); m.l.new(m.mix(k, a, C('#5a2408'), 'MULTIPLY'), m.b.inputs['Base Color']); m.set(Roughness=.62, Specular_IOR_Level=.22); return finish(m)
def skinmat(): m = M('skin3'); m.l.new(m.new('Attribute', attribute_name='col').outputs['Color'], m.b.inputs['Base Color']); m.set(Roughness=.9, Specular_IOR_Level=.05); return finish(m)
def tabby(P, part):   # colour of every hair from where it grows (part's own space)
    x, y, z = P.T; n = fbm3(P, 1.3, 3); base = lin(OR) + (lin(OR2) - lin(OR)) * np.clip(.5 + .7 * n, 0, 1)[:, None]; ax = np.abs(x)
    if part == 'head': s = np.maximum(np.clip(np.cos(ax * 5.4) * 2.2 - .6, 0, 1) * np.clip((z - .75) * 2.2, 0, 1) * (ax < 1.5), np.clip(np.sin(z * 5.2 + ax * 1.6) * 2 - .5, 0, 1) * np.clip((ax - 1.35) * 3, 0, 1) * (z < .9)); w = np.clip(1.5 - np.hypot(ax * .95, (z + .95) * 1.15) * 1.0, 0, 1) * np.clip((-y - .5) * 2, 0, 1) * 1.8; w = np.maximum(w, np.clip((-z - .75) * 2.4, 0, 1)); w = np.maximum(w, np.clip(1 - ax * 5 / (1.2 - np.clip(z, 0, 1)), 0, 1) * np.clip((-y - .8) * 2, 0, 1) * (z < .8))
    elif part == 'sit': s = np.clip(np.sin(z * 2.5 + .5 * n + np.abs(y - .3) * .9) * 2.2 - .6, 0, 1) * np.clip((ax - .75 + np.clip(y, 0, 3)) * 2, 0, 1); w = np.clip(1.35 - ax * .85, 0, 1) * np.clip((-y - .55) * 1.6, 0, 1) * 1.7; w = np.maximum(w, np.clip(1.6 - z * 2.2, 0, 1) * (y < .2))
    elif part == 'stand': s = np.clip(np.sin(y * 2.6 + .5 * n + ax * .5) * 2.2 - .6, 0, 1) * np.clip((z + .6) * 2, 0, 1); w = np.clip((-z - 1.0) * 2.2, 0, 1)
    elif part == 'curl': a = np.arctan2(y, x) * 3.4; s = np.clip(np.sin(a * 2.2 + .6 * n) * 2.2 - .6, 0, 1); w = np.zeros(len(P))
    elif part == 'fore': s = np.clip(np.sin(z * 4.4 + .3 * n) * 2.2 - .7, 0, 1) * (z > -1.1); w = np.clip((-z - 1.25) * 4, 0, 1)
    elif part == 'arm': s = np.clip(np.sin(z * 4.4 + 1.2 + .3 * n) * 2.2 - .7, 0, 1); w = np.zeros(len(P))
    elif part == 'ear': s = np.clip((z - 1.15) * 2, 0, 1) * .45; w = np.zeros(len(P))
    else: s = np.full(len(P), part[1]); w = np.full(len(P), part[2])
    c = base + (lin(DK) - base) * (np.clip(s, 0, 1) * .85)[:, None]; return c + (lin(CR) - c) * np.clip(w, 0, 1)[:, None]
_fur = {}
def furry(name, fn, lo, hi, vox, n, flow, length, part, rad=.016, seed=1, stand=.42, clump=.55, par=None):   # sculpt + coat. flow(P) = combing direction, length(P) = how long
    p = f'{CACHE}/fur_{name}_{zlib.crc32((__import__("inspect").getsource(sys.modules[__name__]) if False else repr((lo, hi, vox, n, seed, stand, clump, part)) + 'v3' + repr([f.__code__.co_code + repr(f.__code__.co_consts).encode() for f in (fn, flow, length)])).encode())}.npz'
    if os.path.exists(p): z = np.load(p); v, f, Q, vn, vt = z['v'], z['f'], z['Q'], z['vn'], z['vt']
    else:
        ax = [np.arange(a, b, vox, dtype=np.float32) for a, b in zip(lo, hi)]; D = fn(*np.meshgrid(*ax, indexing='ij')); v, f, _, _ = marching_cubes(np.pad(D, 1, constant_values=9.), 0); v = ((v - 1) * vox + np.array(lo)).astype(np.float32); f = f[:, ::-1]; A, B, C_ = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; fnm = np.cross(B - A, C_ - A); ar = np.linalg.norm(fnm, axis=1); vn = np.zeros_like(v); [np.add.at(vn, f[:, i], fnm) for i in range(3)]; vn /= np.linalg.norm(vn, axis=1)[:, None] + 1e-9; vn *= 1 if ((v - v.mean(0)) * vn).sum() > 0 else -1
        r = RG(seed); i = r.choice(len(f), n, p=ar / ar.sum()); a, b = r.random((2, n)); q = a + b > 1; a[q], b[q] = 1 - a[q], 1 - b[q]; W = np.c_[1 - a - b, a, b][:, :, None]; P = (v[f[i]] * W).sum(1); N = (vn[f[i]] * W).sum(1); N /= np.linalg.norm(N, axis=1)[:, None]; F = flow(P); F = F - N * (F * N).sum(1)[:, None]; F /= np.linalg.norm(F, axis=1)[:, None] + 1e-6; L = length(P) * r.uniform(.72, 1.18, n); wv = np.stack([fbm3(P, 2.2, k) for k in (5, 6, 7)], 1) * .35 + r.normal(0, .16, (n, 3)); d0 = N * (stand + .25) + F * .75 + wv; d0 /= np.linalg.norm(d0, axis=1)[:, None]; d1 = N * stand * .35 + F + wv; d1 /= np.linalg.norm(d1, axis=1)[:, None]
        K = [P - N * .02, P + d0 * L[:, None] * .38, P + (d0 * .5 + d1 * .5) * L[:, None] * .72, P + (d0 * .32 + d1 * .68) * L[:, None]]; cc = r.choice(n, max(8, n // 38), replace=False); _, j = cKDTree(P[cc]).query(P); tip = K[3][cc[j]]; [K.__setitem__(k, K[k] + (tip - K[3]) * clump * g) for k, g in ((1, .10), (2, .45))]; K[3] = K[3] + (tip - K[3]) * clump; Q = np.stack(K, 1).astype(np.float32); vt = P.astype(np.float32); np.savez(p[:-4] + f'.{os.getpid()}.npz', v=v, f=f, Q=Q, vn=vn, vt=vt); os.replace(p[:-4] + f'.{os.getpid()}.npz', p)
    try: _fur['sk'].name, _fur['hr'].name
    except Exception: _fur['sk'], _fur['hr'] = skinmat(), hairmat()
    o = mesh(name, v, f.tolist(), _fur['sk']); a = o.data.attributes.new('col', 'FLOAT_COLOR', 'POINT'); cv = np.c_[tabby(v, part) * .72, np.ones(len(v))]; a.data.foreach_set('color', cv.astype(np.float32).ravel()); o.parent = par
    hc = bpy.data.hair_curves.new(name + 'h'); m = len(Q); hc.add_curves([4] * m); hc.attributes['position'].data.foreach_set('vector', Q.reshape(-1, 3).ravel()); ra = hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT'); ra.data.foreach_set('value', np.tile(np.array([1., .95, .7, .12], np.float32) * rad, m)); ca = hc.attributes.new('col', 'FLOAT_COLOR', 'CURVE'); g = RG(9).normal(1, .09, m)[:, None]; ca.data.foreach_set('color', np.c_[np.clip(tabby(vt, part) * g, 0, 1), np.ones(m)].astype(np.float32).ravel()); hc.materials.append(_fur['hr']); h = bpy.data.objects.new(name + 'h', hc); SC_().collection.objects.link(h); h.parent = par; return o, h
def f_head(X, Y, Z):
    A = np.abs(X); d = ell(X, Y, Z, (0, 0, 0), (2.15, 1.9, 1.85)); d = smin(d, ell(A, Y, Z, (1.15, -.75, -.60), (1.12, 1.0, .92)), .7); d = smin(d, capd(X, Y, Z, (0, -1.35, .55), (0, -1.95, -.32), .55, .40), .5); d = smin(d, ell(A, Y, Z, (.40, -1.92, -.66), (.60, .58, .46)), .28); d = -smin(-d, ell(A, Y, Z, (.93, -1.62, .22), (.60, .50, .56)), .25); return d
f_lidu = lambda X, Y, Z: np.maximum(np.sqrt(X * X + Y * Y + Z * Z) - .765, .01 - Z)
f_lidl = lambda X, Y, Z: np.maximum(np.sqrt(X * X + Y * Y + Z * Z) - .765, Z + .01)
def cap_(r, x, z, R, n=4, m=24): a = np.linspace(0, 2 * np.pi, m, endpoint=False)[None]; q = np.linspace(.01, 1, n)[:, None]; X, Z = x + r * q * np.cos(a), z + r * q * np.sin(a); return np.stack([X, -np.sqrt(np.clip(R * R - X * X - Z * Z, .01, 9)), Z], -1).reshape(-1, 3)
def pup_(w, h): a = np.linspace(0, 2 * np.pi, 40, endpoint=False)[None]; q = np.linspace(.01, 1, 9)[:, None]; X, Z = w * q * np.cos(a), h * q * np.sin(a); R = .728 - .03 * q ** 8; return np.stack([X, -np.sqrt(np.clip(R * R - X * X - Z * Z, .003, 9)), Z], -1).reshape(-1, 3)
def f_ear(X, Y, Z): d = np.maximum(ell(X, Y, Z, (0, 0, .2), (1.02, .46, 1.45)), -Z - .5); d = smin(d, capd(X, Y, Z, (0, 0, .2), (0, 0, 1.55), .62, .06), .5); return np.maximum(d, -ell(X, Y, Z, (0, -.50, .25), (.72, .55, 1.12)))
def f_jaw(X, Y, Z): return ell(X, Y, Z, (0, -1.25, -.10), (.62, .72, .34))
def f_sit(X, Y, Z):
    A = np.abs(X); d = ell(X, Y, Z, (0, .9, 2.7), (2.35, 2.35, 2.7)); d = smin(d, ell(X, Y, Z, (0, -.35, 5.0), (2.15, 1.95, 2.7)), 1.6); d = smin(d, ell(A, Y, Z, (1.95, .75, 1.75), (1.30, 2.2, 1.85)), .7); d = smin(d, capd(X, Y, Z, (0, -.4, 6.4), (0, -.9, 7.8), 1.55, 1.35), 1.0); return smin(d, capd(A, Y, Z, (2.35, -1.9, .42), (2.35, .4, .5), .62, .7), .4)
def f_arm(X, Y, Z): return smin(ell(X, Y, Z, (0, .1, -.1), (.92, 1.0, 1.15)), capd(X, Y, Z, (0, 0, -.4), (0, 0, -2.2), .80, .60), .5)
def f_fore(X, Y, Z):
    d = capd(X, Y, Z, (0, 0, 0), (0, -.05, -1.75), .62, .54); d = smin(d, ell(X, Y, Z, (0, -.36, -2.02), (.70, .90, .46)), .4)
    for x in (-.45, -.15, .15, .45): d = smin(d, ell(X, Y, Z, (x, -1.06 + abs(x) * .3, -2.10), (.20, .30, .30)), .10)
    return d
def f_stand(X, Y, Z): A = np.abs(X); d = capd(X, Y, Z, (0, -2.4, .1), (0, 2.6, .15), 1.75, 1.75); d = smin(d, ell(X, Y, Z, (0, -2.6, .1), (1.75, 1.7, 2.1)), .8); d = smin(d, ell(A, Y, Z, (.9, 2.7, -.1), (1.15, 1.7, 1.9)), .8); return smin(d, capd(X, Y, Z, (0, -3.2, .9), (0, -4.0, 1.5), 1.4, 1.3), 1.0)
def f_curl(X, Y, Z):
    d = np.full(X.shape, 9., np.float32); T_ = np.linspace(-.25, 4.1, 9); Pn = [(3.0 * math.cos(a), 2.6 * math.sin(a), 1.65) for a in T_]; R = [1.75, 1.95, 2.15, 2.25, 2.3, 2.3, 2.25, 2.1, 1.9]
    for a, b, p, q in zip(Pn, Pn[1:], R, R[1:]): d = smin(d, capd(X, Y, Z * .95, a, b, p, q), .8)
    return np.maximum(smin(d, ell(X, Y, Z, (0, 0, 1.0), (2.6, 2.3, 1.4)), 1.2), -Z)
CACHE = H3 + '/build/cache'; os.makedirs(CACHE, exist_ok=True)
class Cat:
    def __init__(s, kind='sit', S=10., seed=1, dens=1.):
        s.kind, s.root = kind, empty(); s.root.scale = (S,) * 3; s.bod = empty((0, 0, 4.75 if kind == 'stand' else 0), s.root); K = lambda n: int(n * dens)
        fl = dict(sit=lambda P: np.stack([P[:, 0] * .25, .35 + 0 * P[:, 0], -1 + 0 * P[:, 0]], 1), stand=lambda P: np.stack([0 * P[:, 0], 1 + 0 * P[:, 0], -.45 - .2 * np.abs(P[:, 0])], 1), curl=lambda P: np.stack([P[:, 1], -P[:, 0], -.6 + 0 * P[:, 0]], 1))
        if kind == 'sit': furry('sit', f_sit, (-3.6, -3.2, -.2), (3.6, 3.7, 9.4), .16, K(80000), fl['sit'], lambda P: .56 + .75 * np.clip(-P[:, 1] - .6, 0, 1) * np.clip(P[:, 2] - 3.2, 0, 1), 'sit', .017, par=s.bod); hp, sh = (0, -1.15, 8.75), 4.75
        if kind == 'stand': furry('stand', f_stand, (-3, -5.8, -2.6), (3, 5, 3.2), .16, K(70000), fl['stand'], lambda P: .50 + .25 * np.clip(-P[:, 1] - 2.5, 0, 1), 'stand', .017, par=s.bod); hp, sh = (0, -4.9, 2.35), 0
        if kind == 'curl': furry('curl', f_curl, (-5.8, -5.4, -.1), (5.8, 5.4, 4.6), .18, K(100000), fl['curl'], lambda P: .55 + 0 * P[:, 0], 'curl', .018, par=s.bod); hp, sh = (1.0, -4.3, 1.80), 0
        s.hp = Vector(hp); h = s.hd = empty(hp, s.bod); h.scale = (1.17,) * 3; s._head(h, K); s.arm, s.fore = {}, {}
        L = {'sit': [('R', -1.0, -1.35, 4.35), ('L', 1.0, -1.35, 4.35)], 'stand': [('R', -.95, -2.7, -.35), ('L', .95, -2.7, -.35), ('BR', -1.0, 2.9, -.35), ('BL', 1.0, 2.9, -.35)], 'curl': []}[kind]
        for n, x, y, z in L:
            a = s.arm[n] = empty((x, y, z), s.bod); furry('arm', f_arm, (-1.3, -1.4, -3.2), (1.3, 1.4, 1.4), .11, K(12000), lambda P: np.stack([0 * P[:, 0], .2 + 0 * P[:, 0], -1 + 0 * P[:, 0]], 1), lambda P: .40 + 0 * P[:, 0], 'arm', .016, par=a); f = s.fore[n] = empty((0, 0, -2.05), a); furry('fore', f_fore, (-1.1, -1.7, -2.7), (1.1, 1, .8), .09, K(15000), lambda P: np.stack([0 * P[:, 0], -.25 * (P[:, 2] < -1.6), -1 + .7 * (P[:, 2] < -1.8)], 1), lambda P: np.where(P[:, 2] < -1.7, .15, .28), 'fore', .013, par=f)
        s.tl = []; p = empty({'sit': (0, 2.9, .75), 'stand': (0, 4.1, .9), 'curl': (3.6, -1.2, 1.2)}[kind], s.bod); s.tl.append(p); N_ = 10
        for i in range(N_):
            r0, r1 = .62 - .012 * i, .61 - .012 * i; furry(f'tail{i}', (lambda r0, r1: lambda X, Y, Z: capd(X, Y, Z, (0, 0, 0), (0, .85, 0), r0, r1))(r0, r1) if i < N_ - 1 else lambda X, Y, Z: capd(X, Y, Z, (0, 0, 0), (0, .8, 0), .5, .28), (-.9, -.9, -.9), (.9, 1.8, .9), .12, K(3600), lambda P: np.stack([0 * P[:, 0], 1 + 0 * P[:, 0], 0 * P[:, 0]], 1), lambda P: .48 + 0 * P[:, 0], ('t', float(i % 2), 1. if i >= N_ - 1 else 0.), .017, par=p); p = empty((0, .85, 0), p); s.tl.append(p)
        s.eyes(1, .3); s.mouth(0)
    def _head(s, h, K):
        def fl(P): x, y, z = P.T; q = np.stack([x, y * .0 + .9, z + .25], 1); return q + np.stack([x * .6, 0 * x, 0 * x], 1)
        def ln(P): x, y, z = P.T; A = np.abs(x); e = np.sqrt((A - .93) ** 2 + ((z - .22)) ** 2 + np.clip(y + 1.2, 0, 9) ** 2); q = .30 + .55 * np.clip((A - 1.35) * 1.4, 0, 1) * np.clip(.55 - z, 0, 1) + .12 * np.clip(z - 1, 0, 1); q = q * np.clip((e - .42) * 1.5, .16, 1); m = np.sqrt(x ** 2 + (z + .6) ** 2 + np.clip(y + 1.9, 0, 9) ** 2); q = q * np.clip(m * .95 - .28, .20, 1); return q * np.where((y < -2.22) & (A < .3) & (z > -.55), .1, 1)
        furry('head', f_head, (-2.9, -3, -2.3), (2.9, 2.4, 2.3), .085, K(75000), fl, ln, 'head', .0135, stand=.30, par=h); s.ear = {}
        for n, g in (('R', -1), ('L', 1)):
            e = s.ear[n] = empty((g * 1.32, .05, 1.38), h); e.rotation_euler = (-.10, g * .34, g * .22); o, _ = furry('ear', f_ear, (-1.2, -.7, -.6), (1.2, .7, 2.4), .075, K(9000), lambda P: np.stack([P[:, 0] * .3, 0 * P[:, 0], 1 + 0 * P[:, 0]], 1), lambda P: .20 + 0 * P[:, 0], 'ear', .012, par=e); blob(.60, .05, .92, T('#f2a08e', rough=.7, coat=0), (0, -.12, .28), .95, e, taper=.85)
            r = RG(4); [curve([(q * .36 + g * -.12, -.22, -.15), (q * .30, -.44, .25 + .1 * r.random()), (q * .22 + .1 * r.normal(), -.48, .62 + .3 * r.random())], .012, T(CR, rough=.8, coat=0), e, 8) for q in np.linspace(-1, 1, 16)]
        s.ir, s.pu, s.lid, s.hl = [], [], [], []; m = M('iris'); tc = m.new('TexCoord').outputs['Object']; sp = m.new('SeparateXYZ'); m.l.new(tc, sp.inputs[0]); d = m.math('SQRT', m.math('ADD', m.math('MULTIPLY', sp.outputs[0], sp.outputs[0]), m.math('MULTIPLY', sp.outputs[2], sp.outputs[2]))); n = m.new('TexNoise', i_Scale=3.2, i_Detail=3.); m.l.new(tc, n.inputs[0]); d = m.math('ADD', d, m.math('MULTIPLY', m.math('SUBTRACT', n.outputs[0], .5), .22)); c = m.mix(m.rng(d, .30, .62), C('#e9f25a'), C('#5cc13a')); c = m.mix(m.rng(d, .66, .86), c, C('#123c1c')); m.l.new(c, m.b.inputs['Base Color']); m.l.new(c, m.b.inputs['Emission Color']); m.set(Roughness=.08, Coat_Weight=1., Emission_Strength=.22); iris = m.m; blk = T('#050505', rough=.04, coat=1); rim = T('#2a120a', rough=.5)
        for g in (-1, 1):
            c = Vector((g * .92, -1.26, .20)); e = empty(c, h); q = ball(.70, iris, (0, 0, 0), 48); q.parent = e; s.ir.append(e); p = mesh('pup', pup_(.2, .5), [f[::-1] for f in grid_faces(9, 40)], blk); p.parent = e; s.pu.append(p); hl = []; s.hl.append(hl)
            for r, x_, z_ in ((.125, .17, .22), (.055, -.17, -.18)): q = mesh('hl', cap_(r, x_, z_, .738), grid_faces(4, 24), T('#ffffff', em=1.5)); q.parent = e; hl.append(q)
            a = np.linspace(0, 6.283, 40); E_ = [(g * .92 + .665 * math.cos(t), -1.62 - .10 * math.cos(t - (0 if g < 0 else math.pi)) * 0 + .10 * abs(math.cos(t)) ** 2, .20 + .60 * math.sin(t)) for t in a]; curve(E_, .05, rim, h, 60); L = empty(c, h); s.lid.append(L); u = np.linspace(0, np.pi, 24)[:, None]
            for sg, sp_ in ((1, 1), (-1, -1)):
                q = empty((0, 0, 0), L); furry('lidu' if sg > 0 else 'lidl', f_lidu if sg > 0 else f_lidl, (-.9, -.9, -.9), (.9, .9, .9), .05, K(5000), lambda P: np.stack([P[:, 0] * .8, .5 + 0 * P[:, 0], P[:, 2] * 1.2], 1), lambda P: .10 + 0 * P[:, 0], ('t', 0., 0. if sg > 0 else .35), .010, par=q); R = .775; k = curve([(R * 1.01 * math.cos(t), -R * 1.01 * math.sin(t), 0) for t in np.linspace(0, np.pi, 12)], .035, rim, q, 24); L[f'l{sg}'] = 1
        blob(.25, .17, .16, T('#ef7f86', rough=.28, coat=.6), (0, -2.40, -.36), .8, h, taper=-.35); s.mo = empty((0, 0, 0), h); ln_ = T('#5a2414', rough=.6); [curve([(0, -2.50, -.50), (0, -2.66, -.74), (g * .17, -2.70, -.92), (g * .40, -2.62, -.95), (g * .60, -2.44, -.86)], .036, ln_, h, 16) for g in (-1, 1)]
        s.jaw = empty((0, -.75, -.85), h); furry('jaw', f_jaw, (-1, -2.2, -.7), (1, 0, .5), .08, K(5000), lambda P: np.stack([0 * P[:, 0], .6 + 0 * P[:, 0], -.6 + 0 * P[:, 0]], 1), lambda P: .10 + 0 * P[:, 0], ('j', 0., 1.), .010, par=s.jaw); s.th = blob(.60, .62, .60, T('#7a1722', rough=.4), (0, -1.55, -.95), .9, h); s.tg = blob(.34, .60, .09, T('#f0808a', rough=.35, coat=.5), (0, -1.15, .26), .9, s.jaw); s.fg = []
        for g in (-1, 1): f = mesh('fang', rings(np.array([(g * .30, -2.12, -.78), (g * .31, -2.16, -1.0), (g * .30, -2.13, -1.24)]), np.array([.085, .06, .005]), 10), grid_faces(3, 10), T('#ffffff', rough=.2, coat=.6)); f.parent = h; s.fg.append(f)
        r = RG(3); wh = T('#ffffff', rough=.4)
        for g in (-1, 1):
            for i in range(6): a = lerp(-.30, .34, i / 5); q = r.uniform(2.0, 2.9); p0 = np.array((g * (.55 + .12 * (i % 3)), -2.18 + .06 * (i % 3), -.66 + .08 * (i % 3 - 1))); d = np.array((g * math.cos(a), -.30, math.sin(a))); curve([p0, p0 + d * q * .5, p0 + d * q + (0, .1, -.30)], .014, wh, h, 14)
            for i in range(3): curve([(g * (.75 + .15 * i), -1.45, 1.0), (g * (.95 + .25 * i), -1.75, 1.6), (g * (1.2 + .35 * i), -1.7, 2.1)], .011, wh, h, 10)
    def eyes(s, o=1., pup=.3, gaze=(0, 0), low=0., o2=None):   # o = open 0..1 (0 shut), pup = 0 slit .. 1 huge, gaze = (x, z) small turns
        for i, (e, p, L) in enumerate(zip(s.ir, s.pu, s.lid)):
            k = o if o2 is None or i == 0 else o2; e.rotation_euler = (-gaze[1], 0, gaze[0]); move(p, pup_(lerp(.095, .545, pup), lerp(.50, .56, pup))); vis(p, k > .04); [vis(q, k > .5) for q in s.hl[i]]; u, d = [c for c in L.children]; u.rotation_euler = (lerp(.12, -.98, k), 0, 0); d.rotation_euler = (lerp(.05, .88 - .55 * low, min(1, k * 1.3)), 0, 0)
    def mouth(s, k): s.jaw.rotation_euler = (-.62 * k * -1 * -1, 0, 0) if False else (.62 * k, 0, 0); s.jaw.location = (0, -.75 + .12 * k, -.85 - .42 * k); s.th.scale = (1, 1, .12 + .95 * k); s.th.location = (0, -1.55, -.80 - .42 * k); vis(s.th, k > .03); vis(s.tg, k > .03); [vis(f, k > .06) for f in s.fg]
    def look(s, yaw=0, pitch=0, roll=0, off=(0, 0, 0)): s.hd.rotation_euler = (pitch, roll, yaw); s.hd.location = s.hp + Vector(off)
    def leg(s, n, a=0, b=0, out=0, yaw=0): s.arm[n].rotation_euler = (-a, out, yaw); s.fore[n].rotation_euler = (-b, 0, 0)
    def reach(s, n, tgt, pole=(0, 1, .2)):   # paw goes to a point in the world
        bpy.context.view_layer.update(); a, f = s.arm[n], s.fore[n]; p = s.bod.matrix_world.inverted() @ Vector(tgt) - a.location; l1, l2 = 2.05, 2.10; d = min(p.length, (l1 + l2) * .999); u = p.normalized(); k = Vector(pole); k = (k - u * k.dot(u)).normalized(); c = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d); e = u * l1 * c + k * l1 * math.sqrt(max(0, 1 - c * c)); q1 = (-e).to_track_quat('Z', 'Y'); q2 = (-(u * d - e)).to_track_quat('Z', 'Y'); a.rotation_mode = f.rotation_mode = 'QUATERNION'; a.rotation_quaternion = q1; f.rotation_quaternion = q1.inverted() @ q2
    def tail(s, fn): [setattr(e, 'rotation_euler', fn(i)) for i, e in enumerate(s.tl[:-1])]
    def ears(s, r=0, l=0): s.ear['R'].rotation_euler = (-.10, -.34 - r * .5, -.22 - r); s.ear['L'].rotation_euler = (-.10, .34 + l * .5, .22 + l)
    def breathe(s, t, a=1., per=4.): q = math.sin(t * 2 * math.pi / per); s.bod.scale = (1 + .010 * q * a, 1 + .010 * q * a, 1 + .018 * q * a); return q
