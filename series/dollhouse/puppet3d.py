"""Miniature stop-motion films: clay puppets, felt clothes and dollhouse furniture, all from code. Built on ../pov-3d/home3d.py. 1 unit = 1 m of the model's world.
Puppets face -y (the camera); yaw + turns them to screen right. Everything in a pose is in the puppet's own space."""
import os, sys; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, '../pov-3d'))
from home3d import *; from home3d import _brick, _boards, _check, _paper; import world3d as W3; from mathutils import Matrix, Euler
V = lambda *a: Vector(a); rad = math.radians; LINK = lambda o: (bpy.context.scene.collection.objects.link(o), o)[1]
def empty(loc=(0, 0, 0), par=None): o = LINK(bpy.data.objects.new('e', None)); o.location = loc; o.parent = par; return o
def put(o, par): o.parent = par; return o
# ---- materials
def _whorl(n):   # clay: thumb prints and dents
    r = RG(5); y, x = np.mgrid[0:n, 0:n] / n; h = .5 + .10 * fbm(n, 2.6, 1, 2) + .03 * fbm(n, 1.0, 2, 40); A = np.ones((n, n, 3)) * (1 + .05 * fbm(n, 2.2, 3, 2))[..., None] * .92
    for _ in range(26): cx, cy, R, a = r.random(), r.random(), r.uniform(.05, .10), r.uniform(0, 3.1); dx = (x - cx + .5) % 1 - .5; dy = (y - cy + .5) % 1 - .5; u = dx * math.cos(a) + dy * math.sin(a); w = -dx * math.sin(a) + dy * math.cos(a); d = np.hypot(u, w * .7 + 6 * u * u); m = np.clip(1.3 - np.hypot(u, w * .75) / R, 0, 1); h = h + m * .13 * np.sin(d * 2 * np.pi * 95)
    return A, h
def _wool(n): y, x = np.mgrid[0:n, 0:n] / n; k = 40; v = np.abs(np.sin(y * np.pi * k + np.abs(((x * k) % 1) - .5) * 3.0)); g = np.abs(np.sin(x * np.pi * k)); f = fbm(n, .7, 8, 60); h = .25 + .5 * v * g ** .5 + .06 * f; return np.ones((n, n, 3)) * (.62 + .4 * h + .03 * f)[..., None], h
def _felt(n): f = fbm(n, 1.0, 9, 30); g = fbm(n, 2.2, 10, 3); return np.ones((n, n, 3)) * (.9 + .07 * f + .05 * g)[..., None], np.clip(.5 + .22 * f, 0, 1)
def _stripe(n, c1, c2, k=10, w=.3): x = np.mgrid[0:n, 0:n][1] / n; q = ((x * k) % 1 < w).astype(float)[..., None]; f = fbm(n, .9, 12, 40)[..., None]; return (hexc(c1) * (1 - q) + hexc(c2) * q) * (.95 + .05 * f), .5 + .15 * f[..., 0]
def _tile(n, c1, grout='#6a6e6c', k=8): return _brick(n, c1, c1, grout, k, k, .035, 0, 7)
def _floral(n, c1, c2, c3): 
    r = RG(3); A = np.ones((n, n, 3)) * hexc(c1); y, x = np.mgrid[0:n, 0:n] / n
    for i in range(16): cx, cy = (i % 4 + .5 * (i // 4 % 2)) / 4 + .06, (i // 4) / 4 + .1; dx = (x - cx + .5) % 1 - .5; dy = (y - cy + .5) % 1 - .5; d = np.hypot(dx, dy); a = np.arctan2(dy, dx); p = d < .042 * (.7 + .3 * np.abs(np.cos(2.5 * a))); A[p] = hexc(c2); A[d < .013] = hexc(c3); s = (np.abs(dx - .012 * np.sin(dy * 60)) < .003) & (dy > .03) & (dy < .15); A[s] = hexc(c3)
    return A * (1 + .06 * fbm(n, 2, 2, 2))[..., None], .5 + .05 * fbm(n, 1, 3, 20)
_MC = {}
def cached(f):
    def g(*a, **k):
        q = (f.__name__, a, tuple(sorted(k.items())))
        try: _MC[q].name; return _MC[q]
        except (KeyError, ReferenceError): _MC[q] = f(*a, **k); return _MC[q]
    return g
@cached
def clay(col, sss=.18, rough=.5): m = tex('clay' + col, paint('whorl2', _whorl), 1.6, rough, .5, .004, tint=col, dirt=.05); b = m.node_tree.nodes['Principled BSDF']; b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Scale'].default_value = .02; b.inputs['Subsurface Radius'].default_value = (1, .35, .2); return m
def _sheen(m, k=.5): b = m.node_tree.nodes['Principled BSDF']; b.inputs['Sheen Weight'].default_value = k; b.inputs['Sheen Roughness'].default_value = .5; return m
@cached
def felt(col): return _sheen(tex('felt' + col, paint('felt', _felt), 2.4, .95, .8, .006, tint=col, dirt=.15, spec=.1))
@cached
def wool(col, sc=1.8): return _sheen(tex('wool' + col, paint('wool', _wool), sc, .95, 1., .012, tint=col, dirt=.12, spec=.1))
@cached
def check(a, b, sc=2.2): return _sheen(tex('chk' + a + b, paint('chk' + a[1:] + b[1:], lambda n: _check(n, a, b)), sc, .9, .4, .004, spec=.1, dirt=.2))
@cached
def stripe(a, b, sc=1.6, k=10, w=.3): return tex('str' + a + b, paint(f'str{a[1:]}{b[1:]}{k}{int(w * 100)}', lambda n: _stripe(n, a, b, k, w)), sc, .85, .3, .003, dirt=.35, spec=.15)
@cached
def wood(a='#6a4428', b='#8a5c36', sc=.9, rough=.5): return tex('wood' + a + b, paint('w' + a[1:] + b[1:], lambda n: _boards(n, a, b, 1, 3)), sc, rough, .3, .004, dirt=.35, coat=.12)
@cached
def boards(a='#5a3c26', b='#7c5636', sc=.8): return tex('brd' + a + b, paint('b' + a[1:] + b[1:], lambda n: _boards(n, a, b, 8, 5)), sc, .5, .5, .008, dirt=.55, coat=.1)
@cached
def paint2(col, col2=None, rough=(.35, .6), dirt='#2a2018', metallic=0, coat=0, sc=1.2): return paint_('pt' + col, col, col2 or col, sc, rough, False, .2, dirt, coat, metallic)
@cached
def brass(): return M('brass').set(Base_Color=C('#c8963c'), Metallic=1., Roughness=.24).m
@cached
def steel(): return M('steel').set(Base_Color=C('#a8adb0'), Metallic=1., Roughness=.32).m
@cached
def iron(): return paint_('iron', '#26282a', '#3a3432', 2, (.45, .8), False, .5, '#6a3a20', 0, .6)
@cached
def glow(col, k): return plain('glow' + col, col, .5, em=k)
# ---- shapes
def blob(r, mat, loc=(0, 0, 0), sc=(1, 1, 1), par=None, rot=(0, 0, 0), seg=28):
    n, m = seg // 2 + 1, seg; th = np.linspace(0, np.pi, n)[:, None]; ph = np.linspace(0, 2 * np.pi, m, endpoint=False)[None]; co = np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th) + 0 * ph], -1).reshape(-1, 3) * r * np.array(sc); o = mesh('blob', co, grid_faces(n, m), mat); o.location = loc; o.rotation_euler = rot; o.parent = par; return o
def box(size, mat, loc, par=None, rot=(0, 0, 0), bev=.12): o = rbox(size, mat, loc, rot, bev, 3); o.parent = par; return o
def rod(r, h, mat, loc, par=None, rot=(0, 0, 0), r2=None, bev=.008, n=28): o = cyl(r, h, mat, loc, rot, r2, bev, n); o.parent = par; return o
def turn(prof, mat, loc=(0, 0, 0), par=None, rot=(0, 0, 0), sc=(1, 1, 1), seg=40): o = lathe('turn', prof, mat, seg); o.location = loc; o.rotation_euler = rot; o.scale = sc; o.parent = par; return o
class Pipe(Tube):
    def __init__(s, P, r, mat, par=None, seg=14, n=None): P = smooth_path(P, n or max(8, len(P) * 7))[0] if len(P) > 2 or n else np.array(P, float); s.P = P; super().__init__('pipe', P, r, mat, seg); s.o.parent = par
def ik(a, b, l1, l2, pole):   # middle joint of a two-bone limb; the end is pulled in if out of reach
    d = b - a; L = max(1e-4, d.length); q = min(L, (l1 + l2) * .995); d = d / L; b = a + d * q; x = (l1 * l1 - l2 * l2 + q * q) / (2 * q); h = math.sqrt(max(0, l1 * l1 - x * x)); p = pole - d * pole.dot(d); p = p.normalized() if p.length > 1e-4 else V(0, 1, 0); return a + d * x + p * h, b
# ---- people
class Puppet:
    HR = (.180, .172, .212)   # half width, depth and height of the head
    def __init__(s, skin='#d9a684', top=None, legs=None, hair='#3a2a20', style='short', k=1., old=0, skirt=None, iris='#4a3826', shoes='#2a1c16', nose=1., wide=1., belly=0, sleeve=None, seed=0, cheeks='#c8705a', bare=0):
        s.k, s.wide, s.skirt, s.seed, s.parts = k, wide, skirt, seed, []; s.R = empty(); s.R.scale = (k,) * 3; s.T = empty(par=s.R); s.H = empty(par=s.R); sk = s.sk = clay(skin); top = top or felt('#5a6a7a'); legs = legs or felt('#3a3a44'); s.top = top
        P = [(0, -.02), (.11, -.02), (.135, .04), (.128 + .05 * belly, .15), (.135 + .02 * belly, .27), (.142, .36), (.115, .435), (.055, .475), (.05, .5), (0, .5)]; s.torso = turn(P, top, par=s.T, sc=(1.12 * wide, .86 + .3 * belly, 1)); rod(.048, .14, sk, (0, 0, .5), s.T)
        if skirt: s.sk_ = mesh('skirt', np.zeros((9 * 48, 3)), grid_faces(9, 48), skirt); s.sk_.parent = s.R
        s.head(sk, skin, nose, old, cheeks); s.eyes(iris, skin); s.mouth_(); s.brow = [Tube('brow', np.zeros((6, 3)) + np.linspace(0, .01, 6)[:, None], .01, clay(hair if style != 'bald' else '#8a8480', .05, .7), 8) for _ in (0, 1)]; [put(b.o, s.H) for b in s.brow]
        s.arm = [[Tube('arm', np.linspace((0, 0, 0), (0, 0, 1), 16), .05, sleeve or (top if not bare else sk), 16), s.hand_(sk, x)] for x in (-1, 1)]; [put(a[0].o, s.R) for a in s.arm]
        s.leg = [[Tube('leg', np.linspace((0, 0, 0), (0, 0, 1), 14), .06, legs, 16), s.shoe(clay(shoes, .02, .35))] for _ in (0, 1)]; [put(a[0].o, s.R) for a in s.leg]; hair and s.hair_(clay(hair, .06, .6), style)
    def head(s, sk, skin, nose, old, cheeks):
        rx, ry, rz = s.HR; s.skull = blob(1., sk, par=s.H, seg=56); o = s.skull; n = len(o.data.vertices); c = np.zeros(n * 3); o.data.vertices.foreach_get('co', c); c = c.reshape(-1, 3); x, y, z = c.T; jaw = np.clip(-z, 0, 1); fr = np.clip(-y, 0, 1)
        w = 1 - .30 * jaw ** 1.6 + .05 * np.exp(-((z + .25) / .3) ** 2); X = x * rx * w; Y = y * ry * (1 - .16 * jaw ** 2); Z = z * rz
        for sx in (-1, 1): d = np.hypot((X - sx * .068) / .05, (Z - .02) / .045); Y = Y + fr * .020 * np.exp(-d ** 2 * 1.2); d = np.hypot((X - sx * .085) / .045, (Z + .065) / .04); Y = Y - fr * .012 * np.exp(-d ** 2)
        Y = Y - fr * .008 * np.exp(-((Z - .085) / .03) ** 2) - fr * .016 * np.exp(-(X / .05) ** 2 - ((Z + .17) / .035) ** 2); c = np.stack([X, Y, Z], 1) + .0025 * np.sin(c[:, [1, 2, 0]] * 9 + s.seed); move(o, c)
        blob(.034 * nose, clay(skin, .25), (0, -.176, -.032), (.86, 1.0, .95), s.H); blob(.022 * nose, sk, (0, -.166, .0), (.75, .8, 1.5), s.H); [blob(.018 * nose, sk, (q * .021 * nose, -.168, -.04), (1, .9, .8), s.H) for q in (-1, 1)]
        for q in (-1, 1): blob(.042, sk, (q * .172, .012, -.005), (.42, .8, 1.15), s.H, (0, 0, q * .35)); blob(.022, clay(cheeks), (q * .176, -.004, -.005), (.4, .7, 1.2), s.H, (0, 0, q * .35)); blob(.036, clay(cheeks, .3), (q * .098, -.119, -.064), (1, .16, .7), s.H, (0, 0, q * .62)) if cheeks else 0
        if old:
            dk = clay(s.dark(skin, .72)); L = [[(q * .036, -.158, -.052), (q * .062, -.151, -.09), (q * .066, -.139, -.125)] for q in (-1, 1)] + [[(q * .045, -.160, -.022), (q * .072, -.153, -.032), (q * .1, -.138, -.026)] for q in (-1, 1)] + [[(-.06, -.151, .108 + j * .022), (0, -.160 + .003 * j, .113 + j * .022), (.06, -.151, .108 + j * .022)] for j in (0, 1)]
            for P in L: Pipe(P, .0032, dk, s.H, 8)
    dark = staticmethod(lambda h, k: '#' + ''.join(f'{int(int(h[i:i + 2], 16) * k):02x}' for i in (1, 3, 5)))
    def eyes(s, iris, skin):
        s.eye = []; wh = M('white').set(Base_Color=C('#ece6d8'), Roughness=.12, Coat_Weight=1.).m; ir = M('iris').set(Base_Color=C(iris), Roughness=.15, Coat_Weight=1.).m; pu = M('pup').set(Base_Color=(.004, .004, .004, 1), Roughness=.08, Coat_Weight=1.).m; lid = clay(s.dark(skin, .86))
        th = np.linspace(0, np.pi / 2, 9)[:, None]; ph = np.linspace(0, 2 * np.pi, 32, endpoint=False)[None]; cap = (np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th) + 0 * ph], -1) * .0385).reshape(-1, 3)
        for q in (-1, 1): e = empty((q * .067, -.128, .020), s.H); e.scale = (1.14,) * 3; blob(.036, wh, par=e); g = empty(par=e); blob(.0195, ir, (0, -.0245, 0), (1, .72, 1), g); blob(.011, pu, (0, -.0335, 0), (1, .55, 1), g); u, d = mesh('lid', cap, grid_faces(9, 32), lid), mesh('lid2', cap * .99, grid_faces(9, 32), lid); [put(w, e) for w in (u, d)]; [setattr(w.modifiers.new('s', 'SOLIDIFY'), 'thickness', .004) for w in (u, d)]; s.eye.append((e, g, u, d))
    def mouth_(s): s.lip = Tube('lip', np.linspace((-.05, 0, 0), (.05, 0, 0), 12), .0045, clay('#7a3a34', .2), 10); put(s.lip.o, s.H); s.hole = blob(1, M('mouthin').set(Base_Color=C('#2a0a0c'), Roughness=.6).m, par=s.H); s.teeth = blob(1, clay('#e8e0cc'), par=s.H)
    surf_ = lambda s, x, z, k=1.: -(s.HR[1] * (1 - .16 * max(0, -z / s.HR[2]) ** 2) * math.sqrt(max(.02, 1 - (x / (s.HR[0] * (1 - .3 * max(0, -z / s.HR[2]) ** 1.6))) ** 2 - (z / s.HR[2]) ** 2)) * k)
    def hand_(s, sk, x):
        e = empty(par=s.R); blob(.042, sk, (0, 0, -.035), (.95, .5, 1.1), e); s_ = []
        for i in range(4): P = np.array([((i - 1.5) * .0185, -.002, -.06), ((i - 1.5) * .021, -.012, -.095), ((i - 1.5) * .02, -.030, -.118)]); s_.append(Pipe(P, np.linspace(.0115, .0095, 9)[:, None], sk, e, 10, 9).o); blob(.0098, sk, P[2], par=e, seg=12)
        Pipe([(-x * .03, -.004, -.025), (-x * .052, -.016, -.05), (-x * .05, -.030, -.075)], .0118, sk, e, 10); blob(.0118, sk, (-x * .05, -.030, -.075), par=e, seg=12); return e
    def shoe(s, m): e = empty(par=s.R); blob(.07, m, (0, -.05, -.02), (.72, 1.5, .62), e); box((.09, .2, .025), clay('#1a1210', .02), (0, -.045, -.055), e, bev=.3); return e
    def hair_(s, m, style):
        r = RG(s.seed + 3); rx, ry, rz = (q * 1.05 for q in s.HR); pt = lambda th, ph, k=1.: (rx * k * math.sin(th) * math.sin(ph), -ry * k * math.sin(th) * math.cos(ph), rz * k * math.cos(th))
        line = lambda ph: {'short': .84, 'boy': 1.0, 'slick': .70, 'bob': 1.0, 'bun': .98, 'plaits': 1.02}.get(style, 1) + (.95 if abs(ph) > 1.35 else .95 * clamp((abs(ph) - .75) / .6) ** 1.5)   # how far down the hair reaches, front to back
        if style == 'bald':
            for q in (-1, 1): [Pipe([pt(1.25 + .12 * j, q * (1.5 + .3 * i), .99), pt(1.5 + .12 * j, q * (1.62 + .3 * i), 1.06), pt(1.75 + .1 * j, q * (1.7 + .3 * i), 1.02)], .02, m, s.H, 8) for i in range(5) for j in (0, 1)]
            return
        n, mm = 24, 64; TH, PH = np.linspace(0, 1, n), np.linspace(-np.pi, np.pi, mm, endpoint=False); mesh('cap', [pt(max(.001, u * line(p) * .97), p, 1.0) for u in TH for p in PH], grid_faces(n, mm), m).parent = s.H
        N = 54; back = {'bob': .55, 'plaits': .1}.get(style, 0)
        for i in range(N):
            ph = -np.pi + (i + r.uniform(-.3, .3)) * 2 * np.pi / N; L = line(ph) * r.uniform(.94, 1.04); part = .30 if style in ('slick', 'short', 'boy') else 0; c = (.35 * part, 0); up = {'boy': .10, 'short': .05}.get(style, .035); T = []
            if style == 'slick' and abs(ph) < 1.5: x0 = pt(L, ph)[0]; Pipe([pt(L, ph, 1.0), (x0 * 1.08, -.09, .19), (x0 * 1.1, .03, .222), (x0 * 1.02, .13, .15), (x0 * .9, .175, .02)], .0165, m, s.H, 8); continue
            if style == 'bun':   # combed back to the bun
                a = pt(L, ph, 1.0); b = pt(.5, np.pi * .999, 1.05); mid = pt((L + .3) * .55, ph + (.35 if ph > 0 else -.35), 1.09); Pipe([a, mid, b], .0165, m, s.H, 8); continue
            for u in np.linspace(.04, 1, 7): th = u * L; T.append(pt(th, ph + (.25 if style != 'bob' else .0) * (1 - u) * (1 if ph > part else -1), 1 + up * math.sin(u * 2.6) * r.uniform(.6, 1.3)))
            if style == 'boy': T[-1] = tuple(np.array(T[-1]) * (1 + r.uniform(0, .1)) + np.array([r.uniform(-.02, .02), 0, r.uniform(-.01, .02)]))
            if back and abs(ph) > 1.1: e = T[-1]; T += [(e[0] * 1.08, e[1] * 1.05 + .0, e[2] - .07), (e[0] * 1.10, e[1] * 1.1 - .01, e[2] - .15), (e[0] * .98, e[1] * 1.0, e[2] - .19)] if style == 'bob' else []
            Pipe(T, np.interp(np.linspace(0, 1, len(T) * 7), [0, .3, .85, 1], [.012, .019, .018, .007])[:, None], m, s.H, 8)
        if style == 'bun': blob(.085, m, (0, .115, .185), (1, .9, .85), s.H); [Pipe([(.075 * math.cos(a), .115 + .068 * math.sin(a), .15), (.09 * math.cos(a + .6), .115 + .08 * math.sin(a + .6), .19), (.03 * math.cos(a + 1.4), .115 + .03 * math.sin(a + 1.4), .262)], .014, m, s.H, 8) for a in np.linspace(0, 6.28, 12, endpoint=False)]
        if style == 'plaits':
            for q in (-1, 1): P = np.array([(q * .165, .03, -.09), (q * .20, .0, -.17), (q * .205, -.03, -.27), (q * .19, -.05, -.38)]); [Pipe(smooth_path(P, 40)[0] + np.stack([.014 * np.sin(np.linspace(0, 22, 40) + a), .012 * np.cos(np.linspace(0, 22, 40) + a), np.zeros(40)], 1), .017, m, s.H, 8, 60) for a in (0, 2.09, 4.19)]; blob(.026, felt('#b02a2a'), P[-1], (1.2, 1.2, .6), s.H); blob(.024, m, P[-1] + np.array([0, 0, -.03]), (.8, .8, 1.5), s.H)
    def glasses(s, col='#2a1c14'): m = plain('frame', col, .3); [Pipe([(q * .066 + .049 * math.cos(a), -.178, .014 + .046 * math.sin(a)) for a in np.linspace(0, 6.4, 20)], .0052, m, s.H, 8, 40) for q in (-1, 1)]; Pipe([(-.018, -.18, .022), (0, -.186, .028), (.018, -.18, .022)], .005, m, s.H, 8); [Pipe([(q * .115, -.176, .02), (q * .165, -.09, .02), (q * .182, .03, .012)], .0045, m, s.H, 8) for q in (-1, 1)]
    def tache(s, col, w=.075, r=.013, drop=.02): [Pipe([(0, s.surf_(0, -.075) - .012, -.072), (q * w * .5, s.surf_(w * .5, -.08) - .012, -.078), (q * w, s.surf_(w, -.08 - drop) - .006, -.08 - drop)], np.interp(np.linspace(0, 1, 21), [0, .4, 1], [r, r * 1.1, r * .3])[:, None], clay(col, .05, .7), s.H, 8) for q in (-1, 1)]
    def beard(s, col, n=70):
        r = RG(s.seed); m = clay(col, .05, .75)
        for i in range(n): a = r.uniform(-1.45, 1.45); z = -.09 - .085 * r.random() * math.cos(a) - .02; x = .155 * math.sin(a); y = s.surf_(min(.14, abs(x)), max(-.19, z)) if abs(a) < 1 else -.03; Pipe([(x, y, z), (x * 1.08, y - .014, z - .03), (x * .95, y - .008, z - .062)], np.linspace(.014, .005, 21)[:, None], m, s.H, 6)
    def no_mirror(s):   # ghosts have no reflection
        def go(o): [(setattr(c, 'visible_glossy', False), go(c)) for c in o.children]
        go(s.R)
    def hide(s, h):
        def go(o): o.hide_render = h; [go(c) for c in o.children]
        go(s.R)
    def pose(s, loc=(0, 0, 0), yaw=0, z=0, lean=0, side=0, twist=0, head=(0, 0, 0), LH=(-.25, -.05, .62), RH=(.25, -.05, .62), LF=(-.09, 0, 0), RF=(.09, 0, 0), lid=.0, mouth=0, smile=.2, brow=0, frown=0, look=(0, 0), wl=(0, 0, 0), wr=(0, 0, 0), knee=-1, elbow=(1, .7, -.5), hips=(0, 0)):
        s.R.location = loc; s.R.rotation_euler = (0, 0, rad(yaw)); hip = V(hips[0], hips[1], .76 + z); Q = Euler((rad(lean), rad(side), rad(twist))).to_matrix(); s.T.location = hip; s.T.rotation_euler = Q.to_euler(); nk = hip + Q @ V(0, 0, .52); HQ = Euler((rad(lean * .35 + head[1]), rad(side * .4 + head[2]), rad(twist * .5 + head[0]))).to_matrix(); s.H.location = nk + HQ @ V(0, -.012, .185); s.H.rotation_euler = HQ.to_euler()
        for i, (q, tg, w) in enumerate(((-1, LH, wl), (1, RH, wr))):
            a = hip + Q @ V(q * .155 * s.wide, 0, .395); m, b = ik(a, V(*tg), .275, .255, V(q * elbow[0], elbow[1], elbow[2])); P = smooth_path([a - Q @ V(q * .02, 0, -.012), a.lerp(m, .6), m, m.lerp(b, .5), b + (b - m).normalized() * .012], 16)[0]; s.arm[i][0].set(P, np.interp(np.linspace(0, 1, 16), [0, .035, .1, .2, .5, .9, .97, 1], [.004, .036, .054, .058, .046, .043, .049, .040])[:, None]); h = s.arm[i][1]; h.location = b + (b - m).normalized() * .006; d = (b - m).normalized(); h.rotation_euler = (d.to_track_quat('-Z', 'Y').to_matrix() @ Euler([rad(v) for v in w]).to_matrix()).to_euler()
        for i, (q, f) in enumerate(((-1, LF), (1, RF))): a = hip + V(q * .075, 0, -.01); m, b = ik(a, V(f[0], f[1], f[2] + .07), .355, .35, V(q * .1, knee, .1)); P = smooth_path([a, a.lerp(m, .6), m, m.lerp(b, .5), b], 14)[0]; s.leg[i][0].set(P, np.interp(np.linspace(0, 1, 14), [0, .5, .96, 1], [.078, .061, .054, .05])[:, None]); s.leg[i][1].location = V(*f) + V(0, 0, .065); s.leg[i][1].rotation_euler = (0, 0, q * .25)
        if s.skirt:
            u = np.linspace(0, 1, 9)[:, None]; a = np.linspace(0, 2 * np.pi, 48, endpoint=False)[None]; k0, k1 = (V(*LF) + V(*RF)) / 2, (s.leg[0][0].o, s.leg[1][0].o); R = .14 + .15 * u ** .8 + .018 * np.sin(a * 9) * u; cx = hip.x + (k0.x - hip.x) * u * .5; cy = hip.y + (k0.y - hip.y) * u * .55; zb = min(.33, .33 + z * .55); move(s.sk_, np.stack([cx + R * 1.1 * np.cos(a), cy + R * np.sin(a) * (1 + .3 * (z < -.1) * u), hip.z + .03 + (zb - hip.z - .03) * u + 0 * a], -1).reshape(-1, 3))
        for i, (e, g, u, d) in enumerate(s.eye): l = lid[i] if isinstance(lid, tuple) else lid; g.rotation_euler = (rad(-look[1]), 0, rad(look[0])); u.rotation_euler = (rad(lerp(-34, 62, l)), rad((-1, 1)[i] * 8), 0); d.rotation_euler = (rad(180 + lerp(28, 14, l)), 0, 0)
        for i, b in enumerate(s.brow): q = (-1, 1)[i]; X = np.linspace(.032, .108, 6); Z = .082 + brow * .022 + .012 * np.sin((X - .03) / .078 * 2.6) + frown * (X - .07) * .34; b.set(np.stack([q * X, [s.surf_(x, z_) - .006 for x, z_ in zip(X, Z)], Z], 1), np.array([.008, .0105, .011, .0105, .009, .006])[:, None])
        zm = -.118; w = .052 * (1 - .35 * mouth); X = np.linspace(-w, w, 24); a = np.linspace(0, 2 * np.pi, 12)
        if mouth > .08: A = np.linspace(0, 2 * np.pi, 12); hh_ = .012 + .034 * mouth; P = np.stack([w * np.cos(A), np.zeros(12), zm + hh_ * np.sin(A) + smile * .012 * np.cos(A) ** 2], 1)
        else: P = np.stack([np.linspace(-w, w, 12), np.zeros(12), zm + smile * .02 * (np.linspace(-1, 1, 12) ** 2 - .4)], 1)
        P[:, 1] = [s.surf_(x, z_) - .001 for x, _, z_ in P]; s.lip.set(P, .0052); o = mouth > .08; s.hole.hide_render = s.teeth.hide_render = not o
        if o: s.hole.location = (0, s.surf_(0, zm) + .007, zm); s.hole.scale = (w, .012, hh_); s.teeth.location = (0, s.surf_(0, zm) + .001, zm + hh_ * .72); s.teeth.scale = (w * .62, .008, hh_ * .22)
    def grip(s, i): return s.arm[i][1]   # the empty of a hand: parent a prop to it
