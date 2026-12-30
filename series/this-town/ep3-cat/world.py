"""The cat's town: cliff, sea, hills, houses, the stadium bowl, lighthouse, school, church, water tower. One map for every shot (1 unit = about a metre, people 1.35 tall)."""
from cat3d import *; import town3d as T3; from scipy.interpolate import griddata
BOWL, HALL, SCH, CHU, TOW, LIT, POST = (-30, 6), (34, 52), (-34, -46), (52, -22), (66, 10), (104, -52), (24, -34)
WALL = ['#fff1d6', '#ffd6c4', '#dcefff', '#fff2a8', '#ece0ff', '#d9f5d2']; ROOF = ['#e2503c', '#2f80e0', '#ff9a2e', '#2fae78', '#9a5ad6', '#f0568a']; DOOR = ['#2f80e0', '#e2506a', '#2fae78', '#ffc22e']
# --- many copies of one thing ---------------------------------------------------------------------------------------------------
_fz = {}
def fuse(key, make):   # everything make() builds becomes one mesh, so it can be copied thousands of times
    try: me = _fz[key]; me.name; return me
    except Exception: pass
    old = set(bpy.data.objects); make(); new = [o for o in bpy.data.objects if o not in old]; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); V, F, I, S, mats, n = [], [], [], [], [], 0
    for o in new:
        if o.type not in ('MESH', 'FONT', 'CURVE') or o.hide_render: continue
        e = o.evaluated_get(dg); me = e.to_mesh(); k = len(me.vertices)
        if not k: continue
        a = np.zeros(k * 3, np.float32); me.vertices.foreach_get('co', a); m = np.array(o.matrix_world); V.append(a.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]); flip = np.linalg.det(m[:3, :3]) < 0; mt = (o.data.materials[0] if len(o.data.materials) else None); mats.append(mt) if mt not in mats else 0; mi = mats.index(mt)
        for p in me.polygons: q = [v + n for v in p.vertices]; F.append(q[::-1] if flip else q); I.append(mi); S.append(p.use_smooth)
        n += k; e.to_mesh_clear()
    me = bpy.data.meshes.new(str(key)[:40]); me.from_pydata(np.concatenate(V).tolist(), [], F); [me.materials.append(m) for m in mats]; me.polygons.foreach_set('material_index', I); me.polygons.foreach_set('use_smooth', S); me.update(); [bpy.data.objects.remove(o) for o in new]; _fz[key] = me; return me
def put(me, x=0, y=0, z=0, yaw=0, s=1., par=None): o = bpy.data.objects.new('i', me); SC_().collection.objects.link(o); o.location = (x, y, z); o.rotation_euler = (0, 0, yaw); o.scale = (s,) * 3 if not hasattr(s, '__len__') else s; o.parent = par; return o
def many(name, me, P, size=1., rot=None, tilt=.0, seed=0, par=None): o = scatter(name, put(me), np.asarray(P, float), size, rot, tilt, seed); o.parent = par; return o
def smooth3(a, b, x): return eio_((x - a) / (b - a))
# --- land -------------------------------------------------------------------------------------------------------------------------
def edge(y): return 84 + 3 * np.sin(y * .09) + 1.5 * np.sin(y * .23 + 1) + 34 * np.exp(-((y - LIT[1]) / 17) ** 2)   # where the cliff starts, with the lighthouse's headland
def hf(X, Y):
    r = np.hypot((X + 10) * .95, Y - 10); hill = smooth3(120, 420, r) * (34 + 22 * np.sin(X * .011 + 1) * np.cos(Y * .013) + 12 * np.sin(X * .03) * np.sin(Y * .027 + 2)) + smooth3(95, 170, r) * 5 * (1 + np.sin(X * .05) * np.sin(Y * .045)); mt = (1 - smooth3(-330, 60, X)) * smooth3(420, 900, r) * (170 + 130 * np.abs(np.sin(X * .0062 + .8) * np.cos(Y * .0052 + .3)) + 60 * np.abs(np.sin(X * .017 + Y * .011))) * (Y > -200); z = hill + mt * np.clip((Y + 200) / 200, 0, 1); e = edge(Y); c = smooth3(e, e + 7, X + 1.2 * np.sin(Y * .8) + .8 * np.sin(Y * 1.9)); return z * (1 - smooth3(40, 90, X)) * (1 - c) + c * -52 + (1 - c) * smooth3(e - 14, e, X) * .8 * np.sin(Y * .4)
def land():
    m = M('land'); g = m.new('NewGeometry'); ps = g.outputs['Position']; n = m.new('TexNoise', i_Scale=.055, i_Detail=6.); m.l.new(ps, n.inputs[0]); f = m.new('TexNoise', i_Scale=.9, i_Detail=4.); m.l.new(ps, f.inputs[0]); s = m.new('SeparateXYZ'); m.l.new(g.outputs['Normal'], s.inputs[0]); sp = m.new('SeparateXYZ'); m.l.new(ps, sp.inputs[0])
    c = m.mix(m.rng(n.outputs[0], .35, .65), C('#46a83a'), C('#8ad24c')); c = m.mix(m.rng(f.outputs[0], .45, .75, 0, .45), c, C('#2f8f36')); st = m.math('ADD', sp.outputs[2], m.math('MULTIPLY', n.outputs[0], 60)); k = m.new('TexNoise', i_Scale=.25, i_Detail=5.); m.l.new(ps, k.inputs[0]); rock = m.mix(m.rng(k.outputs[0], .3, .7), C('#8d7a6a'), C('#d8c4a4')); c = m.mix(m.rng(s.outputs[2], .60, .74, 1, 0), c, rock); sn = m.mix(m.rng(st, 165, 185), c, C('#ffffff')); m.l.new(sn, m.b.inputs['Base Color']); m.set(Roughness=.95, Specular_IOR_Level=.05); b = m.new('Bump', i_Strength=.5, i_Distance=1.2); m.l.new(k.outputs[0], b.inputs['Height']); m.l.new(b.outputs[0], m.b.inputs['Normal']); finish(m)
    q = lambda a, b, d: np.arange(a, b, d); far = lambda a, b, n: np.sign(b - a) * np.geomspace(1, abs(b - a) + 1, n) + a - np.sign(b - a); x = np.unique(np.r_[far(-130, -5000, 60), q(-130, 60, 4), q(60, 134, 1.1), far(134, 5000, 30)]); y = np.unique(np.r_[far(-150, -3000, 40), q(-150, 160, 2.2), far(160, 5000, 90)]); X, Y = np.meshgrid(x, y, indexing='ij'); a, b = X.shape; Z = hf(X, Y); me = mesh('land', np.stack([X, Y, Z], -1).reshape(-1, 3), [(i * b + j, (i + 1) * b + j, (i + 1) * b + j + 1, i * b + j + 1) for i in range(a - 1) for j in range(b - 1)], m.m)
    w = M('sea'); n = w.new('TexNoise', i_Scale=.22, i_Detail=5.); w.l.new(w.new('NewGeometry').outputs['Position'], n.inputs[0]); w.l.new(w.mix(w.rng(n.outputs[0], .4, .62), C('#0f86d8'), C('#38bff0')), w.b.inputs['Base Color']); w.set(Roughness=.10, Specular_IOR_Level=.5); b_ = w.new('Bump', i_Strength=.5, i_Distance=.8); w.l.new(n.outputs[0], b_.inputs['Height']); w.l.new(b_.outputs[0], w.b.inputs['Normal']); finish(w); mesh('sea', [(-60000, -60000, -40), (60000, -60000, -40), (60000, 60000, -40), (-60000, 60000, -40)], [(0, 1, 2, 3)], w.m); return me
def f_cum(k):
    r = RG(k); B = [(r.normal(0, 1.0), r.normal(0, .45), 0, r.uniform(.6, 1.0)) for _ in range(9)]; B = [(x, y, .55 * q + .55 * max(0, 1 - abs(x) / 1.8) * r.random() * 1.6, q) for x, y, z, q in B]
    B += [(x + r.normal(0, .55) * q, y - r.random() * .5 * q, z + r.uniform(-.2, .75) * q, q * r.uniform(.28, .5)) for x, y, z, q in B for _ in range(9)]
    def f(X, Y, Z):
        d = np.full(X.shape, 9., np.float32)
        for x, y, z, q in B: d = smin(d, np.sqrt((X - x) ** 2 + (Y - y) ** 2 + (Z - z) ** 2) - q, .14)
        return np.maximum(d, -Z - .25 + .1 * np.sin(X * 3) * np.sin(Y * 3))
    return f
def cumulus(k, x, y, z, s):   # big cauliflower clouds, like cotton wool
    p = f'{CACHE}/cumb{k}.npz'; me = _fz.get(('cum', k))
    try: me.name
    except Exception:
        m = toy('cumu', '#ffffff', .95, 0, em=.34)
        if os.path.exists(p): q = np.load(p); o = mesh('cum', q['v'], q['f'].tolist(), m)
        else: o = sdf(f_cum(k), (-4.4, -2.4, -.5), (4.4, 2.4, 3.2), .10, m, 'cum'); a = np.zeros(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', a); np.savez(p[:-4] + f'.{os.getpid()}.npz', v=a.reshape(-1, 3), f=np.array([list(t.vertices) for t in o.data.polygons])); os.replace(p[:-4] + f'.{os.getpid()}.npz', p)
        me = _fz[('cum', k)] = o.data; bpy.data.objects.remove(o)
    return put(me, x, y, z, 0, s)
# --- buildings --------------------------------------------------------------------------------------------------------------------
B_ = lambda size, col, loc, bev=.05, rot=(0, 0, 0), **k: rbox(size, T(col, **{**dict(rough=.6, coat=.1), **k}) if isinstance(col, str) else col, loc, rot, bev=bev)
def window(x, y, z, w=1.4, h=1.8, face=-1, lit='#ffe9a0'): B_((w + .35, .25, h + .35), '#ffffff', (x, y, z)); B_((w, .3, h), lit, (x, y + face * .03, z), em=.5); B_((.12, .36, h), '#ffffff', (x, y + face * .04, z)); B_((w, .36, .12), '#ffffff', (x, y + face * .04, z)); B_((w + .6, .5, .2), '#c98a54', (x, y + face * .15, z - h / 2 - .2))
def word(s, size, col, loc, rot=(np.pi / 2, 0, 0), deep=.12, **k): o = text3d(s, size, T(col, rough=.5, **k), loc, rot); o.data.extrude = deep; return o
def m_house(i): return fuse(('house', i), lambda: cottage(0, 0, 0, 0, WALL[i % 6], ROOF[(i * 5 + i // 6) % 6], DOOR[i % 4], 1., i, pil=False))
def m_tree(i): return fuse(('tree', i), lambda: puff(0, 0, 0, 1., ['#3f9a3c', '#58b848', '#2f8f4a', '#86cc4c', '#4aa83e'][i % 5], i))
def m_pine(i):
    def mk(): cyl(.14, .8, T('#7a5030', rough=.8, coat=0), (0, 0, .4)); [setattr(mesh('pn', rings(np.array([(0, 0, .5 + k * .62), (0, 0, .62 + k * .62), (0, 0, 1.75 + k * .62)]), np.array([.86 - .19 * k, .90 - .19 * k, .02]), 14), grid_faces(3, 14), T(['#2f7f3e', '#3c944a', '#287240'][i], rough=.85, coat=0)), 'name', 'pn') for k in range(4)]
    return fuse(('pine', i), mk)
def lamp_post(): return fuse('lamp', lambda: (cyl(.07, 3.2, T('#33415c', rough=.4), (0, 0, 1.6), r2=.05), blob(.2, .2, .24, T('#fff0b0', em=1.2), (0, 0, 3.35), .9), blob(.26, .26, .06, T('#33415c'), (0, 0, 3.62), .8)))
def m_car(c):
    def mk():
        P = T(c, rough=.22, coat=.8); g = T('#22303c', rough=.08, coat=1); k = T('#1a1a1e', rough=.7); B_((2.0, 4.2, .75), P, (0, 0, .78), .3); blob(.92, 1.25, .62, g, (0, .15, 1.30), .6); blob(.86, 1.0, .10, P, (0, .15, 1.86), .7)
        for x in (-.95, .95):
            for y in (-1.3, 1.3): cyl(.40, .3, k, (x, y, .40), (0, np.pi / 2, 0)); cyl(.2, .34, T('#e8e8ee', rough=.3), (x, y, .40), (0, np.pi / 2, 0))
        for x in (-.65, .65): blob(.20, .08, .16, T('#fff6d0', em=.8), (x, -2.1, .85), .9); blob(.18, .06, .12, T('#ff3a3a', em=.4), (x, 2.1, .88), .8)
        B_((1.9, .2, .2), '#d0d4da', (0, -2.12, .50), .3)
    return fuse(('car', c), mk)
def fishy():   # one cat biscuit
    def mk(): m = T('#c9782e', rough=.75, coat=0); blob(.62, .34, .16, m, (0, 0, .1), .9); mesh('ft', [(.45, 0, .02), (.95, .34, .02), (.95, -.34, .02), (.45, 0, .2), (.95, .34, .2), (.95, -.34, .2)], [(3, 5, 4), (0, 1, 2), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], m, False); blob(.05, .05, .03, T('#5a2e10'), (-.35, .08, .25), 1)
    return fuse('fishy', mk)
def fishy2():
    def mk(): m = T('#e0a050', rough=.75, coat=0); blob(.62, .34, .16, m, (0, 0, .1), .9); mesh('ft', [(.45, 0, .02), (.95, .34, .02), (.95, -.34, .02), (.45, 0, .2), (.95, .34, .2), (.95, -.34, .2)], [(3, 5, 4), (0, 1, 2), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], m, False)
    return fuse('fishy2', mk)
def bowl(fill=1., hole=0., n=9000, extra=True):   # the old stadium: a cat bowl 46 m wide with floodlights still round it. fill 0..1, hole = bare patch radius
    x, y = BOWL; e = empty((x, y, 0)); bl, wh = T('#1f7fe6', rough=.18, coat=.9), T('#ffffff', rough=.25, coat=.6); o = lathe('bowl', [(19.5, 0), (21.5, .3), (23.0, 5.5), (23.6, 9.0), (23.3, 9.7), (22.5, 9.9), (21.8, 9.4), (20.6, 5.5), (18.5, 1.6), (13, 1.0), (.01, .9)], bl, 96); o.parent = e; o = lathe('bowlrim', [(23.75, 8.5), (23.9, 9.4), (22.9, 10.15), (21.7, 9.6), (22.9, 10.0)], wh, 96); o.parent = e; o = lathe('bfloor', [(18.4, 1.66), (13, 1.08), (.01, .98)], wh, 64); o.parent = e
    for i, ch in enumerate('BREAKFAST'): a = -np.pi / 2 + (i - 4) * .135; q = word(ch, 4.6, '#ffffff', (22.95 * math.cos(a), 22.95 * math.sin(a), 4.5), (np.pi / 2 - .16, 0, a + np.pi / 2), .1); q.parent = e
    r = RG(3); q = 21.6 * np.sqrt(r.random(n)); a = r.uniform(0, 6.283, n); top = 2.0 + 8.0 * fill + 1.8 * fill * np.cos(q / 21.6 * 1.5) + .5 * np.sin(q * .9 + a * 3); R = np.interp(top, [1.6, 5.5, 9.4], [18.5, 20.6, 21.8]); k = q < R - .3; P = np.c_[q * np.cos(a), q * np.sin(a), top + r.uniform(-.35, .25, n)]
    if hole: d = np.hypot(P[:, 0] - 3, P[:, 1] + 3); P[:, 2] = np.minimum(P[:, 2], 1.0 + np.clip(d - hole, 0, 99) * 1.1 + r.uniform(0, .3, n)); k &= d > hole
    P = P[k]; h = len(P) // 2; many('fa', fishy(), P[:h], r.uniform(1.0, 1.5, h), None, .5, 1, e); many('fb', fishy2(), P[h:], r.uniform(1.0, 1.5, len(P) - h), None, .5, 2, e)
    f = T('#8f5520', rough=.9, coat=0); g = np.linspace(0, 1, 26); 
    if hole: pr = [(max(.02, hole + (20.8 - hole) * t), min(1.0 + (20.8 - hole) * t * 1.1, 1.8 + 8.0 * fill + 1.6 * fill * math.cos(t * 1.5)) - .25) for t in g]
    else: pr = [(20.9 * (1 - t) + .02, 1.8 + 8.0 * fill + 1.6 * fill * math.cos((1 - t) * 1.45) - .25) for t in g]
    o = lathe('food', pr, f, 64); o.parent = e; o.location = (3 * (1 if hole else 0), -3 * (1 if hole else 0), 0) if hole else (0, 0, 0); o.scale = (.86, .86, 1) if hole else (1, 1, 1)
    if extra:
        for a in (.7, 2.44, 3.9, 5.5):   # floodlights
            px, py = 27.5 * math.cos(a), 27.5 * math.sin(a); L = [cyl(.35, 17, T('#e8ecf2', rough=.4), (px, py, 8.5), r2=.22)]; h = empty((px, py, 17.5), e); h.rotation_euler = (0, 0, a - np.pi / 2); [setattr(c, 'parent', e) for c in L]; q = B_((5.2, .4, 3.0), '#cfd6e0', (0, 0, 0)); q.parent = h; [setattr(blob(.42, .2, .42, T('#fffbe0', em=1.1), (u, .28, v), 1), 'parent', h) for u in (-1.8, -.6, .6, 1.8) for v in (-.75, .75)]
    return e
def lighthouse(marks=True, lamp=0):
    x, y = LIT; e = empty((x, y, float(hf(np.array(float(x)), np.array(float(y)))) - .3)); P = []; wh, rd = T('#fffaf0', rough=.45, coat=.2), T('#e8372e', rough=.4, coat=.3); R = lambda z: 5.4 - z * .062
    for i in range(6): z = i * 5.2; P.append(lathe('lh', [(R(z), z), (R(z + 5.2), z + 5.2)], rd if i % 2 else wh, 56))
    P += [lathe('lb', [(.01, 31.2), (5.4, 31.2), (5.6, 31.6), (5.6, 32.0), (.01, 32.0)], T('#33415c', rough=.5), 48), lathe('lrf', [(3.9, 37.6), (4.1, 37.9), (2.4, 40.0), (.4, 41.2), (.3, 42.4), (.01, 42.6)], rd, 40), lathe('ls', [(6.2, 0), (6.4, .5), (6.0, 1.0), (5.3, 1.1)], T('#b8b0a4', rough=.8, coat=0), 48)]
    for i in range(24): a = i * np.pi / 12; P.append(cyl(.06, 1.5, T('#33415c'), (5.35 * math.cos(a), 5.35 * math.sin(a), 32.7)))
    P.append(mesh('rl', rings(np.array([(5.35 * math.cos(q), 5.35 * math.sin(q), 33.4) for q in np.linspace(0, 6.283, 50)]), np.full(50, .09), 8), grid_faces(50, 8), T('#33415c')))
    for i in range(8): a = i * np.pi / 4 + .39; P.append(cyl(.14, 5.6, T('#33415c'), (3.5 * math.cos(a), 3.5 * math.sin(a), 34.8)))
    lens = lathe('lens', [(.6, 32.6), (1.5, 33.0), (1.75, 34.8), (1.5, 36.6), (.6, 37.0)], T('#ff2a2a', rough=.1, coat=1, em=.25 + 1.2 * lamp), 32); P.append(lens)
    B_dr = B_((1.8, .5, 3.0), '#2f80e0', (0, -R(1) - .02, 2.2)); P.append(B_dr)
    for z, a in ((8, -.5), (14, .5), (20, -.35), (26, .3)): q = empty((R(z) * math.sin(a), -R(z) * math.cos(a), z), e); q.rotation_euler = (0, 0, a); [setattr(c, 'parent', q) for c in (B_((1.5, .3, 2.0), '#ffffff', (0, 0, 0)), B_((1.1, .36, 1.6), '#ffe9a0', (0, 0, 0), em=.6))]
    if marks:   # the clue: four giant scratches
        for k in range(4): a0 = -1.05 + k * .20; Q = [((R(z) + .03) * math.sin(a0 + (27 - z) * .022), -(R(z) + .03) * math.cos(a0 + (27 - z) * .022), z) for z in np.linspace(27 - k % 2, 12 + (k % 3), 14)]; P.append(mesh('sc', rings(np.array(Q), np.interp(np.linspace(0, 1, 14), [0, .15, .8, 1], [.05, .26, .22, .02]), 8), grid_faces(14, 8), T('#4a2a22', rough=.9, coat=0)))
    [setattr(o, 'parent', e) for o in P if o.parent is None]; e['z'] = e.location.z; return e, lens
def school(x=None, y=None):
    x, y = (x, y) if x is not None else SCH; old = set(bpy.data.objects); br, wh = '#e0563f', '#fff6e6'; B_((26, 12, 9), br, (0, 0, 4.5), .02); B_((26.8, 12.8, .7), wh, (0, 0, 9.2)); B_((9, 13.4, 12.5), br, (0, 0, 6.2), .02); mesh('gb', [(-5, -7, 12.4), (5, -7, 12.4), (0, -7, 16), (-5, 7, 12.4), (5, 7, 12.4), (0, 7, 16)], [(0, 1, 2), (4, 3, 5), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)], T('#2f6fc8', rough=.5), False); [window(wx, -6.1, z) for wx in (-10.5, -7.2, 7.2, 10.5) for z in (2.6, 6.4)]; B_((3.4, .4, 4.2), '#2f80e0', (0, -6.8, 2.1)); B_((8, .5, 2.2), wh, (0, -6.9, 6.6)); word('SCHOOL', 1.75, '#1d3c7a', (0, -7.2, 6.55)); cyl(1.35, .4, T('#ffffff', rough=.4), (0, -6.9, 10.4), (np.pi / 2, 0, 0)); B_((.14, .1, .9), '#1a1a1a', (0, -7.15, 10.75)); B_((.7, .1, .14), '#1a1a1a', (.3, -7.15, 10.4)); B_((5, 2.4, .5), '#d8d0c4', (0, -8, .25)); cyl(.14, 14, T('#e8ecf2'), (9, -8, 7)); P = [(9 + 3.4 * u, -8 + .35 * math.sin(u * 5) * u, 13.6 - 2.2 * v) for u in np.linspace(0, 1, 10) for v in (0, 1)]; mesh('fl', P, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(9)], T('#ffc22e', rough=.7), True).modifiers.new('s', 'SOLIDIFY').thickness = .08
    e = empty((x, y, 0)); [setattr(o, 'parent', e) for o in bpy.data.objects if o not in old and o.parent is None and o is not e]; return e
def hall(x=None, y=None, w=46, d=40, h=17):   # the town hall: four walls, columns and no roof. A box.
    x, y = (x, y) if x is not None else HALL; old = set(bpy.data.objects); st, wh = '#f3dfb4', '#fffaf0'; [B_(s, st, l, .01) for s, l in (((w, 2.4, h), (0, -d / 2, h / 2)), ((w, 2.4, h), (0, d / 2, h / 2)), ((2.4, d, h), (-w / 2, 0, h / 2)), ((2.4, d, h), (w / 2, 0, h / 2)))]; [B_(s, wh, l, .1) for s, l in (((w + 3.4, 3.8, 1.3), (0, -d / 2, h + .3)), ((w + 3.4, 3.8, 1.3), (0, d / 2, h + .3)), ((3.8, d + 3, 1.3), (-w / 2, 0, h + .3)), ((3.8, d + 3, 1.3), (w / 2, 0, h + .3)))]; [cyl(.95, 12, T(wh, rough=.5), (q, -d / 2 - 2.6, 6), r2=.8) for q in (-11, -6.5, 6.5, 11)]; B_((28, 5, 1.6), wh, (0, -d / 2 - 2, 12.6)); B_((28, 6, .8), '#d8cdb4', (0, -d / 2 - 2.6, .4)); word('TOWN HALL', 2.6, '#8a4a1c', (0, -d / 2 - 1.3, 15.2)); B_((5, .5, 7.4), '#2f7a5a', (0, -d / 2 - 1.1, 4.2)); [window(q, -d / 2 - 1.2, z, 2.0, 2.6) for q in (-19.5, -15.6, 15.6, 19.5) for z in (4.5, 10.5)]
    e = empty((x, y, 0)); [setattr(o, 'parent', e) for o in bpy.data.objects if o not in old and o.parent is None and o is not e]; return e
def church():
    old = set(bpy.data.objects); wh = '#fdf6e8'; B_((7, 12, 7), wh, (0, 3, 3.5), .02); mesh('r', [(-4.2, -3.4, 6.7), (4.2, -3.4, 6.7), (0, -3.4, 11.4), (-4.2, 9.6, 6.7), (4.2, 9.6, 6.7), (0, 9.6, 11.4)], [(0, 1, 2), (4, 3, 5), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)], T('#7a5ac8', rough=.5), False); B_((4.6, 4.6, 9), wh, (0, -4, 4.5), .02); [B_((.7, .7, 4), wh, (a * 1.9, -4 + b * 1.9, 11)) for a in (-1, 1) for b in (-1, 1)]; B_((5.2, 5.2, .6), '#ffffff', (0, -4, 9.2)); B_((5.2, 5.2, .6), '#ffffff', (0, -4, 13.2)); mesh('s', [(-2.8, -6.8, 13.4), (2.8, -6.8, 13.4), (2.8, -1.2, 13.4), (-2.8, -1.2, 13.4), (0, -4, 20.5)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (3, 2, 1, 0)], T('#7a5ac8', rough=.5), False); B_((2, .4, 3.4), '#c0392b', (0, -6.3, 1.7)); window(0, -6.3, 6, 1.2, 2)
    b = empty((0, -4, 12.8)); [setattr(o, 'parent', b) for o in (lathe('bell', [(.01, 0), (.5, -.1), (.8, -.9), (1.0, -1.9), (1.35, -2.4), (1.25, -2.45), (.01, -2.2)], T('#f2b632', metallic=.85, rough=.2), 32), ball(.3, T('#6a4a1a'), (0, 0, -2.6), 16))]
    e = empty((*CHU, 0)); [setattr(o, 'parent', e) for o in bpy.data.objects if o not in old and o.parent is None and o is not e]; return e, b
def tower(x=None, y=None):
    old = set(bpy.data.objects); st = T('#5a6a80', rough=.4, metallic=.4); [cap((a * 4.2, b * 4.2, 0), (a * 3.0, b * 3.0, 12.5), .32, .28, st) for a in (-1, 1) for b in (-1, 1)]; [cap(p, q, .14, .14, st) for z, w in ((4, 3.8), (8.5, 3.4)) for p, q in (((-w, -w, z), (w, -w, z)), ((w, -w, z), (w, w, z)), ((w, w, z), (-w, w, z)), ((-w, w, z), (-w, -w, z)))]; [cap((-4 * g, -4, .5), (3.4 * g, -3.4, 8.5), .1, .1, st) for g in (-1, 1)]; lathe('tk', [(.01, 11.6), (3, 12.0), (4.9, 13.2), (5.1, 14.2), (5.1, 19.6), (5.4, 19.8), (5.4, 20.2)], T('#ff8f6a', rough=.35, coat=.4), 48); lathe('tr', [(5.6, 20.1), (.4, 23.4), (.01, 23.5)], T('#ffffff', rough=.5), 48); [word(ch, 2.3, '#ffffff', (5.12 * math.sin(a), -5.12 * math.cos(a), 16.9), (np.pi / 2, 0, a), .1) for ch, a in zip('WATER', np.linspace(-.72, .72, 5))]; ball(.4, T('#ffc22e', rough=.3), (0, 0, 23.7), 16)
    e = empty((*((x, y) if x is not None else TOW), 0)); [setattr(o, 'parent', e) for o in bpy.data.objects if o not in old and o.parent is None and o is not e]; return e
def post():
    old = set(bpy.data.objects); B_((12, 9, 7), '#f7d9a0', (0, 0, 3.5), .02); B_((13, 10, .8), '#d8322a', (0, 0, 7.3)); B_((9, .4, 1.7), '#d8322a', (0, -4.6, 5.6)); word('POST', 1.5, '#ffffff', (0, -4.85, 5.5)); window(-3.8, -4.6, 2.6); window(3.8, -4.6, 2.6); B_((2, .4, 3.4), '#2f80e0', (0, -4.6, 1.7)); e = empty((*POST, 0)); [setattr(o, 'parent', e) for o in bpy.data.objects if o not in old and o.parent is None and o is not e]; return e
# --- people -----------------------------------------------------------------------------------------------------------------------
KID = dict(skin='#f3c6a0', top='#17b3a6', leg='#33508f', hair='#c4532a', style='mop', sock=('#ffffff', '#ff9a2e'), face='calm')
DAD = dict(skin='#f0b88c', top='#e8483c', leg='#33415c', hair='#7a3a1c', style='side', beard='#8a4520', sock=('#ffffff', '#2f80e0'), face='flat', sc=1.12, fat=1.12, sleeve='long')
MUM = dict(skin='#f3c6a0', top='#8a5ac0', leg='#2a2e44', hair='#d8642e', style='long', sock=('#ffc22e', '#ffffff'), face='flat')
GRAN = dict(skin='#f3cdb0', top='#4a7ad0', leg='#5a4632', hair='#e8e6ea', style='bun', sock=('#ffffff', '#e2506a'), face='flat', sleeve='long', skirt='#c8507a', brow='#b8b4bc')
MAYOR = dict(skin='#8a5434', top='#2a3350', leg='#dfe7f5', hair='#1c1512', style='side', hat='top', sock=('#ffffff', '#9a5ad6'), face='flat', sleeve='long', brow='#1c1512')
COP = dict(skin='#c98a5c', top='#2f4a7a', leg='#22304c', hair='#2a1810', style='side', hat='helm', sock=('#ffffff', '#5b7fe0'), face='flat', sleeve='long')
FOLK = [dict(skin='#8a5434', top='#ff5a7a', leg='#3a3f5c', hair='#1c1512', style='bun', sock=('#fff3a8', '#3f9a42')), dict(skin='#f3c6a0', top='#2fae78', leg='#5a4632', hair='#c9c5bc', style='side', beard='#d8d4ca', sock=('#5b7fe0', '#ffffff')), dict(skin='#e0a070', top='#9a5ad6', leg='#2a2e44', hair='#20140e', style='long', sock=('#ff9d3c', '#ffffff')), dict(skin='#6e4028', top='#2f8ae6', leg='#e8e2d4', hair='#14100e', style='mop', hat='cap', sock=('#e23b3b', '#ffd23c')), dict(skin='#f0b88c', top='#ffc22e', leg='#b0503c', hair='#e0a03c', style='long', sock=('#b06be0', '#ffffff')), dict(skin='#c98a5c', top='#ff7a2e', leg='#33415c', hair='#3a2418', style='mop', sock=('#3f9a42', '#ffffff')), dict(skin='#f5d0b0', top='#38c0e0', leg='#7a4a8a', hair='#3a2010', style='spike', sock=('#ffffff', '#ff5a7a')), dict(skin='#7a4a2e', top='#ffffff', leg='#2f6fd6', hair='#1c1512', style='side', sock=('#ffc22e', '#ffffff'))]
def collar(d, col='#e23b3b'):   # the cat owns everybody: a collar with a bell
    P = np.array([(.158 * math.cos(q) * 1.02, .150 * math.sin(q), .012 - .018 * math.sin(q) * -1) for q in np.linspace(0, 6.283, 40)]); o = mesh('co', rings(P, np.full(40, .030), 10), grid_faces(40, 10), T(col, rough=.4, coat=.4)); o.parent = d.head; g = T('#ffc62e', metallic=.75, rough=.18); b = empty((0, -.175, -.030), d.head); blob(.044, .044, .046, g, (0, 0, -.012), 1, b); blob(.046, .046, .008, g, (0, 0, -.012), 1, b); blob(.030, .008, .008, T('#3a2410'), (0, -.040, -.030), 1, b); d.bell = b; return d
def person(spec, face=None, s=1., bell=True):   # a Doll with bigger eyes that can blink, and a collar
    d = Doll(**{**spec, **({'face': face} if face else {})}); d.k = s; d.root.scale = (d.sc * s,) * 3; [(setattr(e, 'scale', (1.34, 1, 1.34)), setattr(e, 'location', (e.location.x * 1.16, e.location.y, e.location.z))) for e in d.eye]; collar(d) if bell else 0; return d
def blink(d, t, ph=0., per=2.7): q = (t + ph) % per; k = 1 - .92 * math.exp(-((q - .12) / .055) ** 2); [setattr(e, 'scale', (1.34, 1, 1.34 * k)) for e in d.eye]
POSES = {'stand': {}, 'cheer': dict(arm=((2.7, .25), (2.7, .25)), fore=((.2, 0), (.2, 0))), 'walk': dict(arm=((.6, .05), (-.5, .05)), leg=(-.5, .5), shin=(.1, .5)), 'walk2': dict(arm=((-.5, .05), (.6, .05)), leg=(.5, -.5), shin=(.5, .1)), 'carry': dict(arm=((1.3, .0), (1.3, .0)), fore=((.4, -.1), (.4, -.1)), leg=(-.4, .4)), 'run': dict(arm=((2.4, .5), (2.6, .5)), leg=(-.8, .9), shin=(.3, 1.0), body=(.2, 0, 0))}
def m_folk(i, pose='stand', face='flat', sack=False):
    def mk():
        d = person(FOLK[i % 8], face); d.pose(**POSES[pose]); d.at(0, 0, 0)
        if sack: q = blob(.30, .24, .30, T('#f0e2c0', rough=.9, coat=0), (0, -.42, .95), .7); w = word('FISH', .16, '#2f6fd6', (0, -.665, .95), deep=.01)
    return fuse(('folk', i, pose, face, sack), mk)
class Crowd:   # P = places, yaw = one number or one each. Six groups that hop out of step
    def __init__(s, P, yaw=0., size=1.7, poses=('stand',), face='flat', sack=False, seed=0, hop=.25, sp=9.):
        r = RG(seed); P = np.asarray(P, float); n = len(P); yaw = np.broadcast_to(yaw, n); s.g = []; s.hop, s.sp = hop, sp; w = r.integers(0, 8, n)
        for i in range(8):
            k = w == i
            if k.any(): e = empty(); s.g.append(e); many(f'cw{i}', m_folk(i, poses[i % len(poses)], face, sack), P[k], size * r.uniform(.92, 1.1, k.sum()), yaw[k] + r.normal(0, .12, k.sum()), 0., i, e)
    def up(s, t, mv=(0, 0)): [setattr(e, 'location', (mv[0] * t, mv[1] * t, s.hop * abs(math.sin(t * s.sp * .5 + i * 1.1)))) for i, e in enumerate(s.g)]
# --- the whole place ----------------------------------------------------------------------------------------------------------------
class World:
    def __init__(s, cat=None, S=10., bw=1., hole=0., full=True, skip=(), haze=1700., clouds=True, trees=True, lamp=0, dawn=False, sund=(-.55, -.8, .75), clear=(), lake=None, dens=1., nfish=9000):
        if dawn: start((-.85, -.45, .28), .85, '#5a78d8', '#ffc0a0', 3.4, '#ffb27a', .12, haze); W3.HAZE[0] = '#f3c4c0'
        else: start(sund, 1., '#1468dc', '#b4e0ff', 4.3, '#fff0d2', .05, haze); SC_().camera.data.clip_end = 90000; sky('town3', '#1468dc', '#b4e0ff', sund, (1., .92, .75), .05, '#cfdcea', '#ffffff', 1., 5, .6, '#dff2ff'); W3.HAZE[0] = '#b8def8'
        land(); r = RG(12); s.t = {}; C_ = lambda n: n not in skip
        keep = [(BOWL, 31), (SCH, 21), (CHU, 11), (TOW, 10), (POST, 12), (LIT, 14)] + ([(HALL, 34)] if C_('hall') else []) + list(clear)
        if C_('bowl'): s.bowl = bowl(bw, hole, nfish)
        if C_('hall') and full: s.hall = hall()
        if C_('school'): s.school = school()
        if C_('church'): s.church, s.bell = church()
        if C_('tower'): s.tower = tower()
        if C_('post'): s.post = post()
        if C_('light'): s.light, s.lens = lighthouse(lamp=lamp)
        s.houses = []; rd = T('#f0dcae', rough=.95, coat=0); xs, ys = np.arange(-104, 82, 13.), np.arange(-82, 70, 13.)
        for i, x in enumerate(xs):
            for j, y in enumerate(ys):
                hx, hy = x + r.uniform(-1.2, 1.2), y + r.uniform(-1, 1)
                if hx > float(edge(np.array(hy))) - 7 or np.hypot(hx + 10, hy - 0) > 105 or any(np.hypot(hx - a, hy - b) < q for (a, b), q in keep) or r.random() < .10: continue
                s.houses.append(put(m_house((i * 7 + j * 5) % 24), hx, hy, 0, r.choice([0, 0, 0, .12, -.12, np.pi / 2]), r.uniform(1.75, 2.35)))
        for y in ys[::1] + 6.4: L, x0 = 182, -108; rbox((180, 3.0, .12), rd, (-18, y, .02), bev=.2)
        for x in xs[::2] + 6.4: rbox((3.0, 196, .13), rd, (x, -26, .025), bev=.2)
        lp = lamp_post(); P = [(x + 6.4 + 2.1, y + 8.5) for x in xs[::2] for y in ys[::1]]; many('lp', lp, [(x, y, 0) for x, y in P if x < float(edge(np.array(y))) - 4 and not any(np.hypot(x - a, y - b) < q - 3 for (a, b), q in keep)], 1.3)
        cs = ['#ff5a4a', '#2f8ae6', '#ffc22e', '#ffffff', '#2fae78', '#9a5ad6']; [put(m_car(cs[i % 6]), r.choice(xs[::2]) + 6.4 + .7, r.uniform(-80, 60), .08, r.choice([0, np.pi]), 1.05) for i in range(0)]; s.cars = [put(m_car(cs[i % 6]), x + 6.4 - .75, y, .08, 0, 1.0) for i, (x, y) in enumerate([(xs[k], q) for k, q in ((0, -20), (2, -66), (2, 48), (4, -30), (6, -70), (6, 40), (8, -52), (8, 8), (10, -8), (10, 30), (12, -60), (12, 40))])]
        if trees:
            n = 260; Q = np.c_[r.uniform(-112, 78, n), r.uniform(-92, 76, n)]; hp = np.array([(h.location.x, h.location.y) for h in s.houses]); d, _ = cKDTree(hp).query(Q); q = (d > 5.2) & (np.abs((Q[:, 1] - ys[0] - 6.4 + 6.5) % 13 - 6.5) > 2.6) & (np.abs((Q[:, 0] - xs[0] - 6.4 + 13) % 26 - 13) > 2.6) & (Q[:, 0] < edge(Q[:, 1]) - 4)
            for (a, b), k in keep: q &= np.hypot(Q[:, 0] - a, Q[:, 1] - b) > k - 1.5
            Q = Q[q]; [many(f'tt{i}', m_tree(i), np.c_[Q[i::5], 0 * Q[i::5, 0]], r.uniform(1.5, 2.6, len(Q[i::5])), None, 0, i) for i in range(5)]
            n = 9000; a, q = r.uniform(-.55, 3.75, n), 112 + 560 * r.random(n) ** 1.35; Q = np.c_[q * np.cos(a) - 10, q * np.sin(a) + 5]; g = np.sin(Q[:, 0] * .021 + 1) * np.sin(Q[:, 1] * .018) + .5 * np.sin(Q[:, 0] * .05 + Q[:, 1] * .04); Q = Q[((g > .02) | (r.random(n) < .12)) & (Q[:, 0] < 66)]; Q = Q[np.hypot(Q[:, 0] - lake[0], Q[:, 1] - lake[1]) > lake[2]] if lake else Q; Z = hf(Q[:, 0], Q[:, 1]) - .3
            for i in range(6): k = np.arange(len(Q)) % 6 == i; many(f'wd{i}', m_pine(i % 3) if i < 4 else m_tree(i), np.c_[Q[k], Z[k]], r.uniform(3.2, 6.2, k.sum()) * (1 + np.hypot(*Q[k].T) / 900), None, 0, i)
        if clouds: s.cl = [cumulus(k % 4, *p) for k, p in enumerate(((-260, 620, 190, 58), (210, 700, 240, 70), (-40, 900, 330, 90), (430, 760, 170, 60), (-560, 700, 260, 80), (90, 520, 300, 34), (-170, 420, 250, 26), (330, 460, 260, 30), (640, 300, 200, 60), (700, -100, 220, 55), (-620, 200, 230, 60)))]
        s.cat = Cat(cat, S, dens=dens) if cat else None
