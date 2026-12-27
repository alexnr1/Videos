import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ragdoll3d import *
from home3d import _boards
import world3d as W3
SX, SY = 14., 32.   # half size of the mountain in metres
_n = None
def ground(x, y):   # the mountain: steep snow, four ledges, a gully that keeps bodies in the middle, flat village at the bottom
    global _n; x, y = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float)); sh = x.shape; x, y = np.atleast_1d(x), np.atleast_1d(y)
    if _n is None: _n = fbm(512, 2.3, 11, 2), fbm(512, 1.6, 12, 8)
    s = lambda c, w: 1 / (1 + np.exp(-(y - c) / w)); z = 44 - 27 * np.clip((y - 1) / 43, 0, 1) - 4.0 * s(8, .35) - 3.4 * s(17, .3) - 5.0 * s(26.5, .3) - 3.6 * s(36, .4); q = 1 - s(43, 1.5); z = z + (.022 * np.minimum(np.abs(x), 15) ** 2.2 + .35 * np.maximum(np.abs(x) - 15, 0)) * (.35 + .65 * q) + 20 * s(96, 7) * (1 + .5 * np.sin(x * .11 + 1) + .25 * np.sin(x * .31)) ; u, v = (x + SX) / (2 * SX) * 360 % 511, (y / (2 * SY) * 500) % 511
    return (z + map_coordinates(_n[0], [v, u], order=1, mode='wrap') * .19 * (.3 + .7 * q) + map_coordinates(_n[1], [v, u], order=1, mode='wrap') * .07 * q).reshape(sh)
def hfield(n=(400, 176)): y, x = np.mgrid[0:2 * SY:n[0] * 1j, -SX:SX:n[1] * 1j]; return SX, SY, ground(x, y)
def rocks(seed=3):
    r = np.random.default_rng(seed); out = []
    for y, c in ((5.5, 2), (11, 3), (14.5, 2), (20, 3), (24, 3), (30, 3), (33.5, 2), (39, 3)):
        for _ in range(c): x = r.uniform(-4.2, 4.2); yy = y + r.uniform(-1, 1); z = r.uniform(.28, .62); out.append(('ellipsoid', np.array([x, yy, float(ground(np.array(x), np.array(yy))) + z * .25]), np.array([z * r.uniform(.8, 1.3), z * r.uniform(.7, 1.1), z * .8]), r.uniform(-25, 25, 3), .6))
    return out
def pines(seed=5):
    r = np.random.default_rng(seed); P = []
    for y in np.arange(2, 60, 1.15):
        for sd in (-1, 1): x = sd * r.uniform(4.2, 11.5); yy = y + r.uniform(-.6, .6); P.append((x, yy, float(ground(np.array(x), np.array(yy))), r.uniform(2.6, 5.4)))
    for x, y in ((-1.7, 13.2), (2.3, 22.2), (-2.6, 31.5), (1.2, 40.)): P.append((x, y, float(ground(np.array(x), np.array(y))), 3.4))
    return P

def build():   # what the camera sees: moonlit snow, pines, a village with warm windows far below
    W3.HAZE[:] = ['#2c3a55', 62.]; sky('mnight', '#0b1226', '#50608a', (.55, 1, .42), (.75, .85, 1.), .5, '#2a3450', '#8a9cc4', 1.15, 9, .9, '#3a4a6e'); sun((.55, .75, .62), 3.4, '#a8c4ff', .03); area((-9, -6, 60), (0, 14, 34), 9, 5200, '#ffb27a')
    snow = surf('snow', '#dfe8f4', '#c3d0e4', '#a9b8d2', .5, (.55, .85), .55, .03, box=True, haze=True, stain=(.6, .85)); rock = surf('rock', '#5a5c66', '#3e4048', '#2a2b32', .8, (.7, .95), .7, .03, box=True, haze=True); m = snow.node_tree if hasattr(snow, 'node_tree') else None
    n, k = 640, 420; y, x = np.mgrid[-8:125:n * 1j, -1:1:k * 1j]; x = 20 * x + 45 * x ** 5; V = np.stack([x, y, ground(x, np.clip(y, 0, 1e9))], -1).reshape(-1, 3); g = np.gradient(V[:, 2].reshape(n, k), 133 / n, axis=0); st = np.clip((-g - 1.9) / 1.2, 0, 1); F = np.array(grid_faces(n, k, False)); sf = st.ravel()[F].mean(1) > .35
    o = mesh('mount', V, [tuple(f) for f in F.tolist()], snow); o.data.materials.append(rock); o.data.polygons.foreach_set('material_index', sf.astype(np.int32)); rk = rocks(); RG_ = np.random.default_rng(1)
    for t, p, z, e, _ in rk:
        b = ball(1, rock, p, 24, 'rock', tuple(z)); b.rotation_euler = np.radians(e); c = ball(1, snow, p + [0, 0, z[2] * .30], 20, 'cap', tuple(z * [.86, .86, .78])); c.rotation_euler = np.radians(e * .4)
    bark = surf('bark', '#3a2c22', '#241a14', '#16100c', 2, (.8, 1), .6, .02, haze=True); need = surf('needle', '#1c3a30', '#122a24', '#0c1c1a', 3, (.7, .95), .8, .05, haze=True); protos = []
    for q in range(4):
        r = np.random.default_rng(q); P, Fg, Ps, Fs = [], [], [], []
        for i in range(8):
            z0 = .16 + i * .105; R = .30 * (1 - i / 8.6); m_ = 34; a = np.linspace(0, 6.2832, m_, endpoint=False); rr = R * (1 + .30 * np.cos(a * m_ / 2) + .16 * r.normal(size=m_)); b0 = len(P); P += [(rr[j] * math.cos(a[j]), rr[j] * math.sin(a[j]), z0 - .05 - .07 * (rr[j] / R) + .015 * r.normal()) for j in range(m_)] + [(0, 0, z0 + .15)]; Fg += [(b0 + j, b0 + (j + 1) % m_, b0 + m_) for j in range(m_)]; b1 = len(Ps); rs = rr * .80; Ps += [(rs[j] * math.cos(a[j]), rs[j] * math.sin(a[j]), z0 - .012 - .045 * (rs[j] / R)) for j in range(m_)] + [(0, 0, z0 + .165)]; Fs += [(b1 + j, b1 + (j + 1) % m_, b1 + m_) for j in range(m_)]
        protos.append((P, Fg, Ps, Fs))
    M_ = [[mesh('pine', np.array(P), Fg, need), mesh('psnow', np.array(Ps), Fs, snow), cyl(.022, .3, bark, (0, 0, .12))] for P, Fg, Ps, Fs in protos]
    for i, (x, y, z, h) in enumerate(pines()):
        for o in M_[i % 4]:
            c = bpy.data.objects.new('p', o.data); bpy.context.scene.collection.objects.link(c); c.scale = (h * 1.15, h * 1.15, h); c.location = (x, y, z - .1 + (o.location.z * h if o.name.startswith('cyl') else 0)); c.rotation_euler = (0, 0, i * 2.4)
    for l in M_: [setattr(o, 'hide_render', True) for o in l]
    log = tex('log', paint('log', lambda n: _boards(n, '#6a4a30', '#4a3222', 9)), .5, .85, .8, .03, True); lit = plain('vlit', '#ffab50', em=9); roof = snow
    for i, (x, y) in enumerate(((-6.5, 53), (5.8, 55), (-10, 62), (10.5, 64), (-3.2, 67), (4, 70))):
        z = float(ground(x, y)); rbox((3.6, 3.2, 2.5), log, (x, y, z + 1.2), bev=.02); V = np.array([(-2.2, -2., 0), (2.2, -2., 0), (2.2, 2., 0), (-2.2, 2., 0), (0, -2., 1.7), (0, 2., 1.7)]) + [x, y, z + 2.4]; mesh('roof', V, [(0, 1, 4), (2, 3, 5), (0, 4, 5, 3), (1, 2, 5, 4), (0, 3, 2, 1)], roof, False); [rbox((.62, .05, .75), lit, (x + s_ * .95, y - 1.62, z + 1.3), bev=.02) for s_ in (-1, 1)]; point((x, y - 2.6, z + 1.4), 90, '#ff9a48', .3)
    for i in range(15): x = -4.9 + i * .7; z = float(ground(x, 50.)); rbox((.09, .09, 1.15), log, (x, 50, z + .5), bev=.1); i < 14 and rbox((.74, .05, .1), log, (x + .35, 50, z + .75), bev=.1)
