"""Toy-town kit for the "In this town..." shorts: our own peg-doll people (big round heads, bean bodies, striped socks), cottages, puffy trees and clouds, sculpted giants."""
import os, sys; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H_ + '/../pov-3d']
import world3d as W3; W3.BUILD = os.environ.get('EPB', H_ + '/ep1-giant/build'); from home3d import *; from home3d import _boards, _legs; from skimage.measure import marching_cubes
from mathutils.bvhtree import BVHTree
SC_ = lambda: bpy.context.scene
_sp = smooth_path; smooth_path = lambda P, n: _sp(P, n)[0]
_me = {}
def share(key, make):   # the same shape again = the same mesh, so a wood of 200 trees builds in a second
    try: me = _me[key]; me.name
    except Exception: o = make(); _me[key] = o.data; return o
    o = bpy.data.objects.new('i', me); SC_().collection.objects.link(o); return o
def ball(r, mat, loc=(0, 0, 0), seg=48, name='ball', sc=(1, 1, 1)):
    def mk(): n = max(8, seg // 2); u = np.linspace(1e-3, np.pi - 1e-3, n)[:, None]; v = np.linspace(0, 2 * np.pi, seg, endpoint=False)[None]; return mesh('ball', np.stack([np.sin(u) * np.cos(v), np.sin(u) * np.sin(v), np.cos(u) * np.ones_like(v)], -1).reshape(-1, 3), [f[::-1] for f in grid_faces(n, seg)], mat)
    o = share(('ball', mat.name, seg), mk); o.location = loc; o.scale = [r * k for k in sc]; return o
def empty(loc=(0, 0, 0), par=None): o = bpy.data.objects.new('e', None); SC_().collection.objects.link(o); o.location = loc; o.parent = par; return o
def seg(t, a, b): return min(1., max(0., (t - a) / (b - a)))
def ss(t, a, b): return eio(seg(t, a, b))
def pulse(t, a, w=.12): return math.exp(-((t - a) / w) ** 2)
def toy(name, col, rough=.36, coat=.35, bump=.0, em=0, sc=30., metallic=0):   # moulded vinyl with the faintest dimples
    m = M(name); m.set(Base_Color=C(col), Roughness=rough, Coat_Weight=coat, Coat_Roughness=.12, Metallic=metallic, Emission_Color=C(col), Emission_Strength=em)
    if bump: n = m.new('TexNoise', i_Scale=sc); m.l.new(m.new('TexCoord').outputs['Object'], n.inputs[0]); b = m.new('Bump', i_Strength=bump, i_Distance=.02); m.l.new(n.outputs[0], b.inputs['Height']); m.l.new(b.outputs[0], m.b.inputs['Normal'])
    return m.m
_mc = {}
def T(col, **k):   # cached by colour
    q = (col, tuple(sorted(k.items())))
    try: _mc[q].name; return _mc[q]
    except Exception: _mc[q] = toy('t' + col, col, **k); return _mc[q]
def stripes(name, c1, c2, n=9., axis=2, rough=.75, off=0, wool=0):
    m = M(name); s = m.new('SeparateXYZ'); m.l.new(m.new('TexCoord').outputs['Object'], s.inputs[0]); w = m.math('GREATER_THAN', m.math('FRACT', m.math('ADD', m.math('MULTIPLY', s.outputs[axis], n), off)), .5); m.l.new(m.mix(w, C(c1), C(c2)), m.b.inputs['Base Color']); m.set(Roughness=rough)
    if wool: v = m.new('TexVoronoi', i_Scale=34.); m.l.new(m.new('TexCoord').outputs['Object'], v.inputs[0]); b = m.new('Bump', i_Strength=.8, i_Distance=.02); b.invert = True; m.l.new(v.outputs[0], b.inputs['Height']); m.l.new(b.outputs[0], m.b.inputs['Normal']); k = m.b.inputs['Base Color'].links[0].from_socket; m.l.new(m.mix(m.rng(v.outputs[0], .25, .75, 0, .45), k, C('#3a2a20')), m.b.inputs['Base Color'])
    return m.m
def start(sund=(-.55, -.8, .75), k=1., zen='#1f6fd8', hor='#bfe3fb', power=4.2, col='#fff0d0', cloud=.34, haze=420.):
    s = SC_(); s.view_settings.view_transform = 'Khronos PBR Neutral'; s.view_settings.look = 'None'; s.view_settings.exposure = 0; s.camera.data.clip_end = 30000; W3.HAZE[:] = ['#bfe0f5', haze]; sky('toy' + zen[1:], zen, hor, sund, (1., .92, .75), cloud, '#cfdcea', '#ffffff', k, 5, .6, '#ffffff'); return sun(sund, power, col, .03)
def sup(a, p): return np.sign(a) * np.abs(a) ** p
def blob(rx, ry, rz, mat, loc=(0, 0, 0), p=.8, par=None, n=28, m=44, taper=0., name='blob'): o = share(('blob', mat.name, rx, ry, rz, p, n, m, taper), lambda: _blob(rx, ry, rz, mat, p, n, m, taper)); o.location = loc; o.parent = par; return o
def _blob(rx, ry, rz, mat, p, n, m, taper, name='blob'):   # rounded-box ball, optional taper to the top
    u = np.linspace(-np.pi / 2, np.pi / 2, n)[:, None]; v = np.linspace(0, 2 * np.pi, m, endpoint=False)[None]; z = sup(np.sin(u), p); r = sup(np.cos(u), p); k = 1 - taper * (z * .5 + .5); o = mesh(name, np.stack([rx * r * sup(np.cos(v), p) * k, ry * r * sup(np.sin(v), p) * k, rz * z * np.ones_like(v)], -1).reshape(-1, 3), grid_faces(n, m), mat); return o
def cap(a, b, r0, r1, mat, par=None, seg_=20, name='cap'):   # capsule from a to b
    a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.linalg.norm(d); d = d / L; q = np.linspace(0, np.pi / 2, 6); P = [a - d * r0 * math.cos(x) for x in q] + [a + (b - a) * i / 6 for i in range(1, 6)] + [b + d * r1 * math.sin(x) for x in q]; R = [r0 * math.sin(x) + 1e-4 for x in q] + [r0 + (r1 - r0) * i / 6 for i in range(1, 6)] + [r1 * math.cos(x) + 1e-4 for x in q]; o = mesh(name, rings(np.array(P), np.array(R), seg_), grid_faces(len(P), seg_), mat); o.parent = par; return o
def curve(P, r, mat, par=None, n=20): o = Tube('c', smooth_path(np.array(P, float), n), np.full(n, r), mat, 10).o; o.parent = par; return o
def sdf(fn, lo, hi, vox, mat, name='sdf'):   # sculpt: fn(X, Y, Z) < 0 inside
    ax = [np.arange(a, b, vox, dtype=np.float32) for a, b in zip(lo, hi)]; D = fn(*np.meshgrid(*ax, indexing='ij')); v, f, _, _ = marching_cubes(np.pad(D, 1, constant_values=9.), 0); return mesh(name, (v - 1) * vox + np.array(lo), f[:, ::-1].tolist(), mat)
smin = lambda a, b, k: (lambda h: np.minimum(a, b) - h * h * k * .25)(np.maximum(k - np.abs(a - b), 0) / k)
ell = lambda X, Y, Z, c, r: (lambda k0, k1: k0 * (k0 - 1) / (k1 + 1e-6))(np.sqrt(((X - c[0]) / r[0]) ** 2 + ((Y - c[1]) / r[1]) ** 2 + ((Z - c[2]) / r[2]) ** 2), np.sqrt(((X - c[0]) / r[0] ** 2) ** 2 + ((Y - c[1]) / r[1] ** 2) ** 2 + ((Z - c[2]) / r[2] ** 2) ** 2))
def capd(X, Y, Z, a, b, r0, r1): a, b = np.array(a, float), np.array(b, float); d = b - a; h = np.clip(((X - a[0]) * d[0] + (Y - a[1]) * d[1] + (Z - a[2]) * d[2]) / (d @ d), 0, 1); return np.sqrt((X - a[0] - d[0] * h) ** 2 + (Y - a[1] - d[1] * h) ** 2 + (Z - a[2] - d[2] * h) ** 2) - (r0 + (r1 - r0) * h)
class Ground:   # ray down (or any way) onto a mesh: where it hits and which way it faces
    def __init__(s, o): me = o.data; s.b = BVHTree.FromPolygons([v.co for v in me.vertices], [p.vertices for p in me.polygons])
    def __call__(s, x, y, z=200, d=(0, 0, -1)): h = s.b.ray_cast(Vector((x, y, z)), Vector(d)); return h[0], (h[1] if h[0] is None or d[2] >= 0 or h[1].z > 0 else -h[1])
# --- people ------------------------------------------------------------------------------------------------------------------
def lock(a, b, r, mat, par):   # one thick moulded strand, fat at the root and pointed
    a, b = np.array(a, float), np.array(b, float); m = (a + b) / 2 + np.array((0, 0, .02)); P = smooth_path(np.array([a, m, b]), 9); return (lambda o: (setattr(o, 'parent', par), o)[1])(mesh('lk', rings(P, np.interp(np.linspace(0, 1, 9), [0, .15, .55, 1], [r * .7, r, r * .8, .004]), 12), grid_faces(9, 12), mat))
def hairdo(mat, par, front=.24, side=.12, back=.02, bangs=5, jag=.03, vol=.0, top=True, n=34, m=132):   # one moulded shell round the head: grooves between strands, jagged fringe
    v = np.linspace(0, 2 * np.pi, m, endpoint=False); f = -np.sin(v); c = np.abs(np.cos(v)); lo = np.where(f > 0, lerp(side, front, eio_(f * 2.1 - .75)), lerp(side, back, np.clip(-f * 1.4, 0, 1))); lo = lo - jag * np.abs(np.sin(v * (bangs or 7) + .6)) ** .6 * np.where(f > .3, 1, .6)
    hi = np.full(m, .30 if top else .20); u = np.linspace(0, 1, n)[:, None]; hx, hy, hz = .182 + vol, .178 + vol, .168 + vol; cz = .160; e0 = np.arcsin(np.clip(sup((lo - cz) / hz, 1 / .5), -1, 1)); e1 = np.pi / 2 - 1e-3 if top else .55; E_ = e0 + (e1 - e0) * u; r = sup(np.cos(E_), .5); g = 1 + (.050 + .4 * vol) * (np.abs(np.sin(v * 11 + 2.2 * u + .7 * np.sin(v * 3))) ** .55 - .5) * np.clip((1 - u) * 3, .25, 1); X = np.stack([hx * r * sup(np.cos(v), .5) * g, hy * r * sup(np.sin(v), .5) * g, cz + hz * 1.04 * sup(np.sin(E_), .5) * (1 + (g - 1) * .5)], -1)
    o = mesh('hair', X.reshape(-1, 3), grid_faces(n, m), mat); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .022; q.offset = -1; o.parent = par; return o
eio_ = lambda x: (lambda k: k * k * (3 - 2 * k))(np.clip(x, 0, 1))
class Doll:   # blocky toy person, 1.35 units tall, faces -y: square limbs in pieces, big block hands, moulded glossy hair, small printed face. .pose(...) then .at(x, y, z, yaw)
    def __init__(s, skin='#f0b88c', top='#2f6fd6', leg='#2b3a67', hair='#5a3520', style='mop', sock=('#ffffff', '#e23b3b'), face='flat', hat=None, sc=1., fat=1., extra=(), brow=None, beard=None, print_=None, sleeve='short', skirt=None):
        s.root = empty(); s.root.scale = (sc,) * 3; s.body = empty((0, 0, .5), s.root); s.sc = sc; sk = T(skin, rough=.42, coat=.15); tp, lg, hr = T(top, rough=.6, coat=.08), T(leg, rough=.6, coat=.08), T(hair, rough=.26, coat=.5); so = stripes('so' + sock[0] + sock[1], *sock, 11); ink = T('#17120f', rough=.3, coat=.6); wh = T('#ffffff', rough=.3); w = .25 * fat; s.fat = fat
        B = lambda size, m, loc, par, bev=.16: (lambda o: (setattr(o, 'parent', par), o)[1])(rbox(size, m, loc, bev=bev))
        B((2 * w - .012, .25, .47), tp, (0, 0, .275), s.body, .14); B((2 * w + .012, .262, .055), T('#2a2320', rough=.45), (0, 0, .055), s.body, .3); B((.075, .02, .06), T('#e8b93a', metallic=.7, rough=.25), (0, -.135, .055), s.body, .2); B((2 * w - .012, .25, .06), lg, (0, 0, .01), s.body, .3)
        B((.20, .262, .05), T(top, rough=.6, coat=.08), (0, 0, .505), s.body, .4)
        if print_: q = text3d(print_, .20, T('#ffffff', rough=.6), (0, -.128, .315), (np.pi / 2, 0, 0)); q.data.extrude = .003; q.parent = s.body
        if skirt: o = mesh('sk', [(x * k * (w + .02 + .07 * z), y * (.14 + .08 * z), .06 - .30 * z) for z in (0, 1) for x, y, k in ((-1, -1, 1), (0, -1.12, 1), (1, -1, 1), (1, 1, 1), (0, 1.12, 1), (-1, 1, 1))], [(i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i) for i in range(6)], T(skirt, rough=.6), False); o.modifiers.new('s', 'SOLIDIFY').thickness = .03; o.parent = s.body
        s.head = empty((0, 0, .53), s.body); hx, hy, hz = .165, .160, .160; blob(hx, hy, hz, sk, (0, 0, hz), .42, s.head); s.arm, s.fore, s.leg, s.shin = {}, {}, {}, {}
        for sd, g in (('R', -1), ('L', 1)):
            a = s.arm[sd] = empty((g * (w + .118), 0, .40), s.body); B((.232, .245, .23), tp, (0, 0, 0), a, .16); B((.215, .228, .13), tp if sleeve == 'long' else sk, (0, 0, -.135), a, .14); (B((.24, .253, .05), T(top, rough=.6, coat=.08), (0, 0, -.095), a, .3) if sleeve != 'long' else 0); f = s.fore[sd] = empty((0, 0, -.20), a); fm = tp if sleeve == 'long' else sk; blob(.10, .105, .10, fm, (0, 0, 0), .7, f); B((.205, .218, .17), fm, (0, 0, -.075), f, .16)
            blob(.112, .118, .098, sk, (0, 0, -.215), .5, f); blob(.034, .040, .062, sk, (-g * .098, -.045, -.195), .6, f)
            l = s.leg[sd] = empty((g * w * .5, 0, .0), s.body); B((w - .012, .25, .26), lg, (0, 0, -.12), l, .12); q = s.shin[sd] = empty((0, 0, -.24), l); blob(w * .46, .11, .10, lg, (0, 0, .0), .7, q); B((w - .025, .235, .20), so, (0, 0, -.11), q, .12); B((w - .004, .33, .085), so, (0, -.045, -.215), q, .35)
        yf = -hy + .001; s.eye = []; cb = T('#ffffff', rough=.25, coat=.6); irc = T({'#1': '#3a2412', '#2': '#3a2412'}.get(hair[:2], '#4a3018'), rough=.2)
        for g in (-1, 1):
            e = empty((g * .062, yf, .185), s.head); big = face in ('scared', 'loud'); hw, hh_ = (.030, .034) if big else (.026, .024 if face in ('flat', 'smug') else .029)
            if face == 'sleep': curve([(-.03, 0, .004), (0, -.004, -.010), (.03, 0, .004)], .0055, ink, e)
            else:
                blob(hw, .006, hh_, cb, (0, 0, 0), .9, e); k = .55 if big else .72; blob(hw * k, .006, hw * k * 1.02, irc, (0, -.003, -.002), 1, e); blob(hw * k * .55, .006, hw * k * .55, ink, (0, -.005, -.002), 1, e); blob(.0062, .004, .0062, wh, (.007, -.0095, .007), 1, e)
                curve([(-hw * 1.05, -.002, hh_ * .55), (0, -.006, hh_ * 1.02), (hw * 1.05, -.002, hh_ * .55)], .0055, ink, e, 10)
                if face in ('flat', 'smug'): blob(hw * 1.02, .007, .010, sk, (0, -.004, hh_ * .92), .8, e)
            s.eye.append(e); bz = {'scared': .066, 'loud': .058, 'flat': .043, 'smug': .046}.get(face, .055); i_, o_ = {'scared': (.012, -.006), 'loud': (-.014, .010), 'smug': (-.006, .012), 'flat': (0, 0)}.get(face, (.002, 0)); curve([(-g * .032, yf - .002, i_), (0, yf - .006, .007 + (i_ + o_) / 2), (g * .032, yf - .002, o_)], .0078, T(brow or hair, rough=.5), empty((g * .063, 0, .185 + bz), s.head), 10)
        s.mouth = {}
        for n in ('line', 'smile', 'o', 'yell', 'frown'):
            q = s.mouth[n] = empty((0, yf, .092), s.head)
            if n == 'line': curve([(-.030, 0, 0), (0, -.003, -.002), (.030, 0, .002)], .0052, ink, q)
            elif n == 'smile': curve([(-.046, 0, .012), (0, -.004, -.012), (.046, 0, .012)], .0058, ink, q)
            elif n == 'frown': curve([(-.034, 0, -.008), (0, -.004, .008), (.034, 0, -.008)], .0056, ink, q)
            elif n == 'o': blob(.016, .006, .019, ink, (0, 0, 0), 1, q)
            else: blob(.050, .007, .040, T('#4a1218', rough=.3), (0, 0, -.004), .85, q); blob(.034, .007, .016, T('#e4606a'), (0, -.002, -.026), 1, q); blob(.040, .007, .009, wh, (0, -.003, .026), .8, q)
        s.say({'smile': 'smile', 'smug': 'smile', 'scared': 'o', 'loud': 'yell', 'calm': 'smile'}.get(face, 'line')); h = s.head; HR = lambda *a, **k: hairdo(hr, h, *a, **k)
        if style == 'mop': HR(front=.235, side=.13, back=.02, bangs=5, jag=.030)
        if style == 'spike': HR(front=.262, side=.185, back=.09, bangs=6, jag=.022, vol=.012); r = RG(5); [lock((x, y, .315 - .10 * abs(x)), (x * 1.45 + r.uniform(-.015, .015), y * 1.25 - .035, .405 + .02 * r.uniform(-1, 1) - .25 * abs(x)), .050, hr, h) for x in (-.125, -.065, 0, .065, .125) for y in (-.105, -.03, .05, .12)]; [lock((x, -.150, .312), (x * 1.1 + .022, -.195, .272 + .012 * math.sin(x * 90)), .036, hr, h) for x in (-.11, -.055, 0, .055, .11)]
        if style == 'bun': HR(front=.262, side=.12, back=.06, bangs=2, jag=.030, vol=.010); blob(.080, .080, .070, hr, (0, .02, .400), .9, h); [curve([(.068 * math.cos(a), .02 + .068 * math.sin(a), .37 + .02 * math.sin(3 * a)) for a in np.linspace(k, k + 3.4, 8)], .018, hr, h, 16) for k in (0, 2.1, 4.2)]
        if style == 'long': HR(front=.245, side=-.10, back=-.13, bangs=4, jag=.028, vol=.014)
        if style == 'side': HR(front=.30, side=.10, back=.05, bangs=0, jag=.012, top=False)
        if beard: b = T(beard, rough=.32, coat=.4); r = RG(8); [lock((x, -.135 - .02 * math.cos(x * 9), .085 - .1 * abs(x) * 0), (x * .72, -.175, -.10 - .06 * math.cos(x * 11)), .046, b, h) for x in np.linspace(-.13, .13, 7)]; [lock((g * .012, -.170, .112), (g * .088, -.158, .088), .024, b, h) for g in (-1, 1)]
        if hat == 'cap': c = T('#e23b3b', rough=.6); blob(.182, .178, .085, c, (0, .004, .285), .55, h); blob(.12, .10, .012, c, (0, -.21, .262), .8, h); blob(.02, .02, .012, c, (0, 0, .372), 1, h)
        if hat == 'night': c = stripes('nc', '#5b7fe0', '#ffffff', 16); o = mesh('nc', rings(smooth_path(np.array([(0, .0, .225), (0, .0, .32), (.03, .02, .42), (.12, .05, .455), (.20, .07, .36)], float), 18), np.interp(np.linspace(0, 1, 18), [0, .22, .5, 1], [.190, .178, .10, .022]), 28), grid_faces(18, 28), c); o.parent = h; blob(.036, .036, .036, wh, (.205, .072, .335), 1, h); B((.385, .375, .055), wh, (0, 0, .235), h, .45)
        if hat == 'helm': c = T('#c9a13a', rough=.25, metallic=.8); blob(.185, .180, .115, c, (0, 0, .262), .6, h); o = cyl(.225, .018, c, (0, 0, .232)); o.parent = h; blob(.022, .022, .035, c, (0, 0, .39), 1, h)
        if hat == 'top': c = T('#4a3526', rough=.6); o = cyl(.27, .022, c, (0, 0, .272)); o.parent = h; o = cyl(.165, .16, c, (0, 0, .355), r2=.175); o.parent = h; o = cyl(.172, .035, T('#17120f', rough=.5), (0, 0, .30)); o.parent = h
    def say(s, n): [[setattr(c, 'hide_render', k != n) for c in e.children] for k, e in s.mouth.items()]
    def pose(s, arm=((0, 0), (0, 0)), fore=((0, 0), (0, 0)), leg=(0, 0), shin=(0, 0), head=(0, 0, 0), body=(0, 0, 0), up=0.):   # arm: (forward, outward) R then L in radians
        for i, (sd, g) in enumerate((('R', -1), ('L', 1))): s.arm[sd].rotation_euler = (-arm[i][0], -g * (.05 + arm[i][1]), 0); s.fore[sd].rotation_euler = (-fore[i][0], g * fore[i][1], 0); s.leg[sd].rotation_euler = (-leg[i], 0, 0); s.shin[sd].rotation_euler = (abs(shin[i]), 0, 0)
        s.head.rotation_euler = head; s.body.rotation_euler = body; s.body.location = (0, 0, .5 + up)
    def tip(s, ph, k=1.):   # tiptoe: slow high knees, arms out, body bobbing
        a = math.sin(ph); s.pose(arm=((-.5 * a + .3, .42), (.5 * a + .3, .42)), fore=((.5, 0), (.5, 0)), leg=(max(0, a) * 1.0 * k, max(0, -a) * 1.0 * k), shin=(max(0, a) * 1.2 * k, max(0, -a) * 1.2 * k), body=(.10, .07 * math.cos(ph), 0), head=(-.05, 0, .12 * math.sin(ph * .5)), up=.02 * abs(math.cos(ph)))
    def at(s, x, y, z, yaw=0): s.root.location = (x, y, z + .02 * 0); s.root.rotation_euler = (0, 0, yaw); return s
def bag(o, d, sd='R', loc=(0, 0, -.2), rot=(0, 0, 0)): o.parent = d.fore[sd]; o.location = loc; o.rotation_euler = rot; return o
# --- things ------------------------------------------------------------------------------------------------------------------
def cottage(x, y, z, yaw=0, wall='#f6e3c0', roof='#d8503f', door='#3f7fd0', s=1., seed=0, pil=True):   # rounded walls, scalloped roof, lit windows, felt bumpers
    e = empty((x, y, z)); e.rotation_euler = (0, 0, yaw); e.scale = (s,) * 3; w = tex('cw' + wall, paint('plas', lambda n: (np.ones((n, n, 3)) * (.93 + .05 * fbm(n, 2., 3, 3)[..., None]), .5 + .16 * fbm(n, 1.8, 4, 6))), .5, .8, .35, .02, tint=C(wall)[:3], dirt=.10) if False else toy('cw' + wall, wall, .8, 0, .5, sc=6); rf, wd, gl, dr = T(roof, rough=.45), T('#8a5a34', rough=.6, coat=.1), T('#ffe08a', em=.9), T(door, rough=.4); r = RG(seed); P = []
    P += [rbox((2.2, 1.9, 1.5), w, (0, 0, .75), bev=.10)]; g = mesh('gab', [(-1.08, -.93, 1.42), (1.08, -.93, 1.42), (0, -.93, 2.55), (-1.08, .93, 1.42), (1.08, .93, 1.42), (0, .93, 2.55)], [(0, 1, 2), (4, 3, 5), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)], w, False); P += [g]
    for sd in (-1, 1):
        a = math.atan2(1.13, 1.08)
        for i in range(6):
            for j in range(7): k = i / 5; P.append(blob(.20, .185, .055, rf, (sd * lerp(1.36, .10, k), -1.08 + (j + (i % 2) * .5) * .335, lerp(1.17, 2.62, k)), .75, n=8, m=14)); P[-1].rotation_euler = (0, sd * a * 1.0, 0)
    P += [blob(.13, 1.18, .11, rf, (0, 0, 2.70), .8), rbox((.56, .10, .98), dr, (0, -.96, .50), bev=.20), ball(.045, T('#ffd23c', metallic=.6), (.17, -1.03, .48), 12)]; P += [rbox((.70, .06, 1.10), wd, (0, -.95, .54), bev=.10)]
    for wx in (-.72, .72): P += [rbox((.46, .08, .50), T('#ffffff'), (wx, -.95, .92), bev=.12), rbox((.36, .10, .40), gl, (wx, -.96, .92), bev=.08), rbox((.04, .13, .40), T('#ffffff'), (wx, -.96, .92)), rbox((.36, .13, .04), T('#ffffff'), (wx, -.96, .92)), rbox((.56, .22, .10), wd, (wx, -1.04, .62), bev=.2)] + [ball(.07, T(r.choice(['#ff5a7a', '#ffd23c', '#ffffff', '#b06be0'])), (wx + q, -1.08, .71), 10) for q in (-.18, -.06, .06, .18)]
    P += [rbox((.34, .34, .8), w, (.62, .35, 2.45), bev=.1), rbox((.44, .44, .12), wd, (.62, .35, 2.88), bev=.2)]; [setattr(o, 'parent', e) for o in P]
    if pil: [setattr(blob(.42, .16, .24, T(c, rough=.85, coat=0), (qx, -1.10, .20), .62), 'parent', e) for qx, c in ((-1.0, '#ffffff'), (1.0, '#ffd9e4'))]   # pillows tied to the corners
    return e
def puff(x, y, z, s=1., col='#4fae4a', seed=0, trunk=True):   # toy tree: soft balls on a stick
    r = RG(seed); e = empty((x, y, z)); e.scale = (s,) * 3; m = toy('lf' + col, col, .7, .05, .8, sc=5)
    if trunk: cyl(.13, 1.0, T('#7a5030', rough=.7, coat=0), (0, 0, .5), r2=.10).parent = e
    [setattr(ball(q, m, (a, b, c), 18), 'parent', e) for q, a, b, c in [(.72, 0, 0, 1.45)] + [(r.uniform(.36, .5), .5 * math.cos(k), .5 * math.sin(k), r.uniform(1.15, 1.75)) for k in np.linspace(0, 5.4, 6)] + [(.42, 0, 0, 2.05)]]; return e
def cloud(x, y, z, s=1., seed=0):   # lumpy flat-shaded puffs, no two alike
    r = RG(seed + 50); m = toy('cl', '#ffffff', .95, 0, em=.28); n = r.integers(7, 11); e = empty((x, y, z)); e.scale = (s,) * 3
    for i in range(n):
        q = r.uniform(.45, 1.05); c = np.array((r.uniform(-1.9, 1.9), r.uniform(-.5, .5), r.uniform(-.55, .9) * (1 if i > 2 else .2))); u = np.linspace(.02, np.pi - .02, 11)[:, None]; v = np.linspace(0, 2 * np.pi, 16, endpoint=False)[None]; k = 1 + .045 * r.normal(size=(11, 16)); o = mesh('cl', (np.stack([np.sin(u) * np.cos(v), np.sin(u) * np.sin(v), np.cos(u) * np.ones_like(v)], -1) * (k * q)[..., None]).reshape(-1, 3) + c * (1.05 - .1 * q), [f[::-1] for f in grid_faces(11, 16)], m, False); o.parent = e
    return e
def board(txts, loc, yaw=0, w=1.7, h=1.2, col='#8a5a34', face='#fff6df', ink='#3a2418', sz=.2, s=1.):   # wooden sign on two posts; lines of text (text, colour or None)
    e = empty(loc); e.rotation_euler = (0, 0, yaw); e.scale = (s,) * 3; wd = tex('bw', paint('bwood', lambda n: _boards(n, '#7a4c2a', '#a8703f', 6, 9)), .6, .7, .5, .01, dirt=.2); P = [rbox((.12, .12, 1.1 + h), wd, (g * (w / 2 - .12), .06, (1.1 + h) / 2), bev=.2) for g in (-1, 1)] + [rbox((w + .16, .10, h + .16), wd, (0, 0, 1.0 + h / 2), bev=.15), rbox((w, .06, h), T(face, rough=.7, coat=0), (0, -.05, 1.0 + h / 2), bev=.1)]
    for i, (q, c) in enumerate(txts): P.append(text3d(q, sz, T(c or ink, rough=.5), (0, -.10, 1.0 + h - (i + .62) * h / len(txts)), (np.pi / 2, 0, 0)))
    [setattr(o, 'parent', e) for o in P]; return e
class Fluff:   # feathers and fluff that never stop drifting (the town is padded with pillows). .up(t)
    def __init__(s, c, box=(3, 4, 3), n=46, size=.05, seed=0, wind=(.25, -.1, -.12), col='#ffffff'):
        r = RG(seed); s.r0 = r.uniform(-1, 1, (n, 3)); s.c, s.box, s.wind = np.array(c, float), np.array(box, float), np.array(wind, float); s.ph = r.uniform(0, 6.28, (n, 3)); s.o = []; m = toy('fth' + col, col, .9, 0, em=.12)
        for i in range(n):
            def mk(): u = np.linspace(-1, 1, 9)[:, None]; v = np.linspace(-1, 1, 5)[None]; w = .30 * np.sqrt(np.clip(1 - u ** 2, 0, 1)) * (1 - .35 * u); X = np.stack([w * v, u * np.ones_like(v), .28 * u ** 2 + .22 * v ** 2 * w], -1); return mesh('fth', X.reshape(-1, 3), grid_faces(9, 5, False), m)
            o = share(('fth', col), mk); q = size * r.uniform(.5, 1.5); o.scale = (q,) * 3; s.o.append(o)
    def up(s, t):
        P = ((s.r0 + s.wind * t / s.box + .08 * np.sin(t * .9 + s.ph)) + 1) % 2 - 1
        for o, p, h in zip(s.o, P * s.box + s.c, s.ph): o.location = p; o.rotation_euler = (h[0] + t * .9, h[1] + .6 * math.sin(t * 1.3 + h[2]), h[2] + t * .5)
class Dog:   # blocky dog, faces -y, about .7 tall
    def __init__(s, c='#d9a05c', c2='#fff3dc'):
        s.root = empty(); m, w, k = T(c, rough=.5), T(c2, rough=.5), T('#17120f', rough=.2, coat=1); B = lambda z_, mt, l, par, b=.2: (lambda o: (setattr(o, 'parent', par), o)[1])(rbox(z_, mt, l, bev=b)); s.body = empty((0, 0, .26), s.root); B((.26, .46, .24), m, (0, 0, .06), s.body); B((.20, .30, .06), w, (0, -.02, -.05), s.body); B((.275, .06, .07), T('#e23b3b'), (0, -.20, .16), s.body, .3)
        [B((.095, .10, .26), m if y > 0 else w, (x, y, .13), s.root) for x in (-.085, .085) for y in (-.16, .17)]; s.head = empty((0, -.22, .22), s.body); B((.30, .26, .27), m, (0, -.05, .13), s.head, .22); B((.17, .14, .13), w, (0, -.22, .08), s.head, .25); blob(.034, .02, .026, k, (0, -.295, .125), .8, s.head); [blob(.020, .008, .024, k, (g * .072, -.182, .185), .9, s.head) for g in (-1, 1)]; [setattr(B((.09, .05, .19), T('#8a5a34', rough=.5), (g * .175, -.04, .14), s.head, .3), 'rotation_euler', (0, g * -.18, 0)) for g in (-1, 1)]; curve([(-.045, -.292, .062), (0, -.297, .052), (.045, -.292, .062)], .006, k, s.head, 8); s.tail = empty((0, .22, .14), s.body); cap((0, 0, 0), (0, .10, .16), .040, .028, m, s.tail)
def card(txt, w=.62, h=.36, size=.16, col='#1c1a18', stick=True):   # white card on a stick
    e = empty(); (setattr(cyl(.014, .5, T('#c08a54', rough=.6), (0, 0, .15)), 'parent', e) if stick else 0); z = .40 if stick else 0; [setattr(o, 'parent', e) for o in (rbox((w, .022, h), T('#fffaf0', rough=.7, coat=0), (0, 0, z + h / 2 - .08), bev=.4),)]; L = txt.split('|'); [setattr(text3d(q, size, T(col, rough=.6, coat=0), (0, -.0135, z + h / 2 - .08 + (len(L) / 2 - .5 - i) * size * 1.08), (np.pi / 2, 0, 0)), 'parent', e) for i, q in enumerate(L)]; return e
def grass(P, s=.22, col=('#2f8a34', '#6fd04e'), seed=1): m = leafy('gr', *col, haze=False, tip='#b4ec6a'); c = blades('gb', m, 26, .6, (.6, 1.2), .07, .5, seed)[0]; return scatter('grs', c, P, s, seed=seed)
# --- the giant ---------------------------------------------------------------------------------------------------------------
def gskin(green=True):   # warm vinyl skin, rosy nose and cheeks, grass and moss creeping over the top (attributes g = green, r = rosy)
    m = M('gskin'); tc = m.new('TexCoord').outputs['Object']; n = m.new('TexNoise', i_Scale=.35, i_Detail=6.); m.l.new(tc, n.inputs[0]); f = m.new('TexNoise', i_Scale=2.6, i_Detail=5.); m.l.new(tc, f.inputs[0]); a = m.new('Attribute', attribute_name='g').outputs['Fac']; r = m.new('Attribute', attribute_name='r').outputs['Fac']; col = m.mix(m.rng(n.outputs[0], .35, .65), C('#e0986c'), C('#f0b084')); col = m.mix(m.math('MULTIPLY', r, .75), col, C('#e8604e')); v = m.new('TexVoronoi', i_Scale=1.1); m.l.new(tc, v.inputs[0]); fr = m.math('MULTIPLY', m.rng(v.outputs[0], .10, .16, 1, 0), m.math('MULTIPLY', r, .5)); col = m.mix(fr, col, C('#9a4a2c')); gk = m.rng(m.math('ADD', a, m.math('MULTIPLY', m.math('SUBTRACT', f.outputs[0], .5), .55)), .46, .54); gc = m.mix(m.rng(f.outputs[0], .3, .7), C('#3d9a3a'), C('#74c84a')); m.l.new(m.mix(gk, col, gc), m.b.inputs['Base Color']); m.l.new(m.rng(gk, 0, 1, .42, .9), m.b.inputs['Roughness']); m.set(Coat_Weight=.15, Subsurface_Weight=0); b = m.new('Bump', i_Strength=.35, i_Distance=.25); m.l.new(f.outputs[0], b.inputs['Height']); m.l.new(b.outputs[0], m.b.inputs['Normal']); return m.m
class Giant:   # asleep on his front, chin on his arms, facing -y; nose at about (0, -19, 17). .breathe(t) .lid(k 0 shut..1 open) .sniff(k)
    def __init__(s, back=True, vox=.36, hair=True, houses=True, trees=True, seed=2, clear=0):
        import hashlib; r = RG(seed)
        def head(X, Y, Z):
            Xa = np.abs(X); d = ell(X, Y, Z, (0, 0, 21), (15.5, 13.5, 16)); d = smin(d, ell(Xa, Y, Z, (8.6, -8.5, 13.2), (6.6, 5.8, 6.0)), 5.); d = smin(d, ell(X, Y, Z, (0, -9.5, 7.6), (6.5, 5, 4.4)), 5.); d = smin(d, capd(Xa, Y, Z, (2.6, -13.0, 26.6), (10.5, -9.6, 26.8), 1.7, 1.5), 3.2); d = smin(d, capd(X, Y, Z, (0, -12, 24), (0, -16.5, 18.6), 1.6, 3.2), 3.2); d = smin(d, ell(X, Y, Z, (0, -18.0, 17.4), (4.4, 3.9, 3.9)), 1.6); d = smin(d, ell(Xa, Y, Z, (3.9, -15.4, 16.2), (2.7, 2.9, 2.7)), 1.2)
            d = smin(d, capd(Xa, Y, Z, (0, -14.4, 11.9), (4.6, -13.2, 11.3), 1.35, .8), 1.6); d = smin(d, capd(Xa, Y, Z, (0, -13.9, 8.9), (4.2, -12.9, 9.6), 1.5, .8), 1.4); d = np.maximum(d, -ell(X, Y, Z, (0, -15.0, 10.35), (4.6, 4.2, .62 + .0 * X))); d = -smin(-d, ell(Xa, Y, Z, (2.0, -19.6, 13.9), (1.25, 2.0, 2.1)), .9)
            ear = ell(Xa, Y, Z, (16.4, 1.5, 20), (2.4, 3.6, 5.0)); ear = np.maximum(ear, -ell(Xa, Y, Z, (17.6, -1.0, 20.2), (1.5, 2.6, 3.3))); return smin(d, ear, 1.6)
        def arms(X, Y, Z):
            d = capd(X, Y, Z, (27, -1, 3.6), (-9, -11.5, 3.4), 4.6, 3.4); d = np.minimum(d, 9e9); q = capd(X, Y, Z, (-27, 1, 3.4), (8, -5.5, 3.2), 4.6, 3.6); d = smin(d, q, .8)
            for i, (a, b) in enumerate((((-9, -12.2, 4.6), (-17.5, -12.0, 4.4)), ((-9, -14.2, 3.2), (-18.4, -14.6, 2.6)), ((-9, -14.6, 1.6), (-17.6, -15.6, 1.2)))): d = smin(d, capd(X, Y, Z, a, b, 1.75, 1.45), .9)
            return smin(d, capd(X, Y, Z, (-7, -13.6, 5.0), (-10.5, -16.6, 4.6), 1.6, 1.4), .8)
        m = s.skin = gskin(); s.head = s._mk('ghead', head, (-20, -24, 2), (20, 16, 38.5), vox, m); s.arms = s._mk('garms', arms, (-33, -20, -1), (33, 8, 9), vox * 1.15, m)
        v = s._co(s.head); g = np.clip((v[:, 2] - 30.5 + .55 * np.maximum(0, v[:, 1] + 4)) / 7 + .30, 0, 1); ro = np.clip(1.25 - np.linalg.norm((v - (0, -19, 17.2)) / (4.6, 4.4, 4.4), axis=1), 0, 1) + .8 * np.clip(1.1 - np.linalg.norm((np.abs(v) * (1, 0, 0) + v * (0, 1, 1) - (10, -13, 14)) / (4.6, 5, 4), axis=1), 0, 1); attr(s.head, 'g', g); attr(s.head, 'r', np.clip(ro, 0, 1)); a = s._co(s.arms); attr(s.arms, 'g', np.clip((np.abs(a[:, 0]) - 19) / 12, 0, 1) * np.clip(a[:, 2] / 5, 0, 1)); attr(s.arms, 'r', np.zeros(len(a)))
        s.hd = empty(); s.head.parent = s.hd; sg = Ground(s.head); s.sg = sg; sk = T('#e8a478', rough=.42); s.lids = []; ink = T('#2a1a14', rough=.5)
        for q in (-1, 1):   # eyes: ball, upper lid that turns, lashes
            c = Vector((q * 6.0, -10.2, 21.4)); b = ball(3.35, T('#fff8ee', rough=.08, coat=1), c, 40); b.parent = s.hd; ir = ball(1.55, T('#4a8a3c', rough=.1, coat=1), c + Vector((-q * .3, -2.25, -.2)), 32, sc=(1, .72, 1)); pu = ball(.85, T('#0c0a08', rough=.05, coat=1), c + Vector((-q * .35, -3.05, -.2)), 24, sc=(1, .6, 1)); gl = ball(.26, T('#ffffff', em=1), c + Vector((-q * .35 + .4, -3.5, .35)), 12); ir.parent = pu.parent = gl.parent = s.hd; e = empty(c, s.hd); s.lids.append(e)
            n_, m_ = 22, 44; u = np.linspace(0, np.pi, n_)[:, None]; w = np.linspace(-.42, np.pi + .02, m_)[None]; R = 3.62; L = mesh('lid', np.stack([R * np.cos(u) * np.ones_like(w), -R * np.sin(u) * np.sin(w), R * np.sin(u) * np.cos(w)], -1).reshape(-1, 3) if False else np.stack([R * np.cos(u) * np.ones_like(w), -R * np.sin(u) * np.cos(w), R * np.sin(u) * np.sin(w)], -1).reshape(-1, 3), grid_faces(n_, m_, False), sk); so = L.modifiers.new('t', 'SOLIDIFY'); so.thickness = .30; L.parent = e
            for k in np.linspace(.35, 2.79, 9): p = np.array((R * math.cos(k), -R * math.sin(k) * math.cos(-.42), R * math.sin(k) * math.sin(-.42))); d = np.array((math.cos(k) * .75, -.9 * math.sin(k) - .25, -.62)); curve([p, p + d * .55 + (0, 0, -.05), p + d * 1.15 + (0, 0, .28)], .13, ink, e, 8)
        if trees:   # hedges for eyebrows, a wood for hair
            for q in (-1, 1): [setattr(puff(p.x, p.y - .1, p.z - .5, .95 + .25 * math.sin(i * 1.3), '#2f7a3a', i), 'parent', s.hd) for i, x in enumerate(np.linspace(2.0, 11.2, 9)) for p, n in [sg(q * x, -30, 27.9 + .4 * math.sin(i) - .10 * max(0, x - 7) ** 1.6, (0, 1, 0))] if p]
            n = 0
            while n < 90:
                x, y = r.uniform(-15, 15), r.uniform(-9, 11); p, _ = sg(x, y)
                if p and p.z > 31.5 + .22 * abs(x) * 0: setattr(puff(p.x, p.y, p.z - .3, r.uniform(1.1, 2.1), r.choice(['#3f9a42', '#57b44a', '#2f8a4a', '#86c84e']), int(r.integers(99))), 'parent', s.hd)
                n += 1
        s.back = s.bk = None
        if back:
            f = lambda X, Y, Z: smin(smin(ell(X, Y, Z, (0, 52, 2), (36, 42, 36)), ell(np.abs(X), Y, Z, (22, 18, 6), (15, 15, 15)), 9.), ell(np.abs(X), Y, Z, (17, 100, 0), (15, 26, 16)), 10.); s.back = s._mk('gback', f, (-44, -2, -2), (44, 130, 42), .9, m); v = s._co(s.back); attr(s.back, 'g', np.clip(v[:, 2] / 9 + .15, 0, 1)); attr(s.back, 'r', np.zeros(len(v))); s.bk = empty((0, 0, 0)); s.back.parent = s.bk; bg = s.bg = Ground(s.back)
            if houses:
                W_ = ['#f6e3c0', '#ffd1c4', '#d6ecf7', '#fff3a8', '#e6dcf8', '#d3f0cf']; Rf = ['#d8503f', '#3f7fd0', '#e0912f', '#4a9a6a', '#8a5ac0']; i = 0; pts = []
                while i < 22:
                    x, y = r.uniform(-24, 24), r.uniform(22, 80); p, n = bg(x, y)
                    if p is None or n.z < .62 or (clear and (p.x - .5) ** 2 + (p.y - 56) ** 2 < 170) or any((p.x - a) ** 2 + (p.y - b) ** 2 < 44 for a, b in pts): i += .05; continue
                    pts.append((p.x, p.y)); c = cottage(p.x, p.y, p.z - .25, r.uniform(-.4, .4), W_[int(i) % 6], Rf[int(i * 3) % 5], s=2.1, seed=int(i), pil=False); c.parent = s.bk; i += 1
                for _ in range(120):
                    x, y = r.uniform(-32, 32), r.uniform(12, 90); p, n = bg(x, y)
                    if p and n.z > .35 and not (clear and abs(p.x) < 5.5 and 42 < p.y < 62) and all((p.x - a) ** 2 + (p.y - b) ** 2 > 12 for a, b in pts): puff(p.x, p.y, p.z - .2, r.uniform(1.1, 2.2), r.choice(['#3f9a42', '#57b44a', '#86c84e']), _).parent = s.bk
        s.lid(0)
    def _mk(s, n, f, lo, hi, vox, m):   # sculpting is slow, so keep the result
        p = f'{CACHE}/{n}_{vox:.2f}_{abs(hash(f.__code__.co_code + repr(f.__code__.co_consts).encode())) % 10 ** 9 if False else __import__("zlib").crc32(f.__code__.co_code + repr(f.__code__.co_consts).encode())}.npz'
        if os.path.exists(p): z = np.load(p); return mesh(n, z['v'], z['f'].tolist(), m)
        o = sdf(f, lo, hi, vox, m, n); np.savez(p[:-4] + f'.{os.getpid()}.npz', v=s._co(o), f=np.array([list(q.vertices) for q in o.data.polygons])); os.replace(p[:-4] + f'.{os.getpid()}.npz', p); return o
    def _co(s, o): a = np.zeros(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', a); return a.reshape(-1, 3)
    def lid(s, k, k2=None): [setattr(e, 'rotation_euler', (-1.15 * (k if i == 0 or k2 is None else k2), 0, 0)) for i, e in enumerate(s.lids)]
    def breathe(s, t, a=1., per=4.6):
        q = math.sin(t * 2 * math.pi / per); s.hd.location = (0, 0, .28 * q * a); s.hd.rotation_euler = (.012 * q * a, 0, 0)
        if s.bk: s.bk.scale = (1 + .012 * q * a, 1, 1 + .055 * q * a)
        return q
