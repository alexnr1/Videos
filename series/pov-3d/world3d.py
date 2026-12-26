"""POV in realistic 3D: noise textures, skies, terrain, grass, trees, gloves, phone, hatch, people. Built on ../inside-3d/kit3d.py. Units are metres."""
import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '../inside-3d'))
from kit3d import *
from scipy.ndimage import map_coordinates, gaussian_filter; from skimage.measure import marching_cubes
from PIL import Image, ImageDraw, ImageFont
BUILD = '.'; FONT = os.path.join(H, '../midnight-breach/assets/Anton.ttf'); RG = np.random.default_rng
def hh(t, a=1, s=0): return Vector((a * (.6 * math.sin(t * 1.7 + s) + .4 * math.sin(t * 3.9 + 1 + s) + .15 * math.sin(t * 9.1 + s)), a * (.5 * math.sin(t * 1.3 + 2 + s) + .3 * math.sin(t * 4.3 + s)), a * (.5 * math.sin(t * 2.1 + 4 + s) + .4 * math.sin(t * 5.1 + s) + .15 * math.sin(t * 8.3 + s))))   # a hand-held head
def fbm(n, beta, seed, lo=1, hi=1e9):
    r = RG(seed); f = np.fft.fftfreq(n) * n; k = np.hypot(*np.meshgrid(f, f)); k[0, 0] = 1; a = np.where((k >= lo) & (k <= hi), k ** (-beta / 2), 0); x = np.fft.ifft2(np.fft.fft2(r.standard_normal((n, n))) * a).real; return (x - x.mean()) / x.std()
def save_img(name, A): p = f'{BUILD}/{name}.png'; Image.fromarray((np.clip(A, 0, 1) * 255).astype(np.uint8)).save(p); return p
def noise_img():   # R = big soft patches, G = fine grain, B = stains, streaks and scratches
    p = f'{BUILD}/noise.png'
    if not os.path.exists(p): n = 1024; s = fbm(n, 1.2, 4, 3); save_img('noise', np.stack([.5 + .19 * fbm(n, 2.4, 1, 2), .5 + .17 * fbm(n, 1.1, 2, 24), np.clip(.5 + .3 * (np.abs(fbm(n, 2.6, 3, 2)) - .8) + .06 * s, 0, 1)], -1))
    return p
def image(p, data=True): im = bpy.data.images.load(p, check_existing=True); im.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; return im
HAZE = [None, 1000.]   # colour, distance
HZ = []   # every haze strength, so a flash or dusk can change them all at once
def finish(m, haze=True):
    if haze and HAZE[0]:
        cd = m.new('CameraData'); f = m.math('SUBTRACT', 1, m.math('POWER', 2.718, m.math('DIVIDE', cd.outputs['View Distance'], -HAZE[1]))); e = m.new('Emission', i_Color=C(HAZE[0]) if isinstance(HAZE[0], str) else HAZE[0], i_Strength=1.0); x = m.new('MixShader'); m.l.new(f, x.inputs[0]); m.l.new(m.b.outputs[0], x.inputs[1]); m.l.new(e.outputs[0], x.inputs[2]); m.l.new(x.outputs[0], m.out.inputs[0]); HZ.append(e.inputs[1])
    return m.m
def surf(name, c1, c2, c3=None, sc=1., rough=(.5, .8), bump=.3, bd=.01, metallic=0, box=True, haze=False, coat=0, uv='uv', stain=(.55, .75), var=None):   # painted-noise material
    m = M(name); im = image(noise_img()); mp = m.new('Mapping'); mp.inputs['Scale'].default_value = (sc,) * 3
    if box: m.l.new(m.new('Attribute', attribute_name='rest').outputs['Vector'], mp.inputs[0]); tx = m.new('TexImage', image=im, projection='BOX', projection_blend=.3)
    else: m.l.new(m.new('UVMap', uv_map=uv).outputs[0], mp.inputs[0]); tx = m.new('TexImage', image=im)
    m.l.new(mp.outputs[0], tx.inputs[0]); sp = m.new('SeparateColor'); m.l.new(tx.outputs[0], sp.inputs[0]); R_, G_, B_ = sp.outputs[:3]; f = m.rng(m.math('ADD', m.math('MULTIPLY', R_, .7), m.math('MULTIPLY', G_, .3)), .32, .68); col = m.mix(f, C(c1), C(c2))
    if c3: col = m.mix(m.rng(B_, *stain), col, C(c3))
    if var: oi = m.new('ObjectInfo'); col = m.mix(m.math('MULTIPLY', oi.outputs['Random'], .8), col, C(var))
    m.l.new(col, m.b.inputs['Base Color']); m.l.new(m.rng(G_, .3, .7, *rough), m.b.inputs['Roughness']); m.set(Metallic=metallic, Coat_Weight=coat, Coat_Roughness=.2)
    if bump: b = m.new('Bump', i_Strength=bump, i_Distance=bd); m.l.new(m.math('ADD', G_, m.math('MULTIPLY', B_, .7)), b.inputs['Height']); m.l.new(b.outputs[0], m.b.inputs['Normal'])
    return finish(m, haze)
def leafy(name, c1, c2, haze=True, tip=None):   # root to tip colour from the vertex attribute 'h', different on every clump
    m = M(name); a = m.new('Attribute', attribute_name='h').outputs['Fac']; oi = m.new('ObjectInfo'); c = m.mix(m.math('MULTIPLY', oi.outputs['Random'], .9), C(c1), C(c2)); c = m.mix(m.rng(a, 0, 1, .75, 0), c, C('#0a1206'), 'MIX'); c = m.mix(m.rng(a, .55, 1, 0, .6), c, C(tip)) if tip else c; m.l.new(c, m.b.inputs['Base Color']); m.set(Roughness=.5, Specular_IOR_Level=.25); return finish(m, haze)
def sky(name, zen, hor, sun=None, sunc=(1, .9, .7), cloud=.5, cdark='#8a94a8', clight='#ffffff', k=1, seed=1, glow=1., low=None):   # equirect sky painted in numpy, used as the light too
    p = f'{BUILD}/sky_{name}.exr'; h, w = 768, 1536; el = (np.arange(h) + .5)[:, None] / h * np.pi - np.pi / 2; az = (np.arange(w) + .5)[None] / w * 2 * np.pi - np.pi; D = np.stack([np.cos(el) * np.sin(-az) * 0 + np.cos(el) * np.cos(az), np.cos(el) * np.sin(az), np.sin(el) + 0 * az], -1); L = lambda c: np.array(C(c)[:3]); u = np.clip(D[..., 2:], 0, 1); A = L(hor) * (1 - u ** .45) + L(zen) * u ** .45
    n = fbm(1024, 2.7, seed, 2); q = 90 / (u[..., 0] + .13); X, Y = D[..., 0] * q, D[..., 1] * q; smp = lambda dx=0, dy=0: map_coordinates(n, [(Y + dy) % 1024, (X + dx) % 1024], order=1, mode='wrap'); d = np.clip((smp() - (1 - 2 * cloud)) * .9, 0, 1) * np.clip(u[..., 0] * 9, 0, 1); s = np.array(sun if sun else (0, 1, 1.)); s = s / np.linalg.norm(s); lit = np.clip(.55 + .5 * (smp() - smp(-14 * s[0], -14 * s[1])), 0, 1)[..., None]; A = A * (1 - d[..., None]) + (L(cdark) * (1 - lit) + L(clight) * lit) * d[..., None]
    if sun: c = np.clip(D @ s, 0, 1)[..., None]; A = A + np.array(sunc) * glow * (.35 * c ** 14 + 1.2 * c ** 160)
    A = np.where(D[..., 2:] < 0, L(low or hor) * .5, A) * k; im = bpy.data.images.new('sky_' + name, w, h, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; im.pixels.foreach_set(np.concatenate([A, np.ones((h, w, 1))], -1).astype(np.float32).ravel()); im.update(); N = bpy.context.scene.world.node_tree; [N.nodes.remove(x) for x in list(N.nodes) if x.type == 'TEX_ENVIRONMENT']; e = N.nodes.new('ShaderNodeTexEnvironment'); e.image = im; N.links.new(e.outputs[0], N.nodes['Background'].inputs[0]); N.nodes['Background'].inputs[1].default_value = 1; return N.nodes['Background']
def sun(dirn, power, col, ang=.02): d = bpy.data.lights.new('sun', 'SUN'); d.energy = power; d.color = C(col)[:3]; d.angle = ang; o = bpy.data.objects.new('sun', d); bpy.context.scene.collection.objects.link(o); o.rotation_euler = Vector(dirn).to_track_quat('Z', 'Y').to_euler(); return o
def scatter(name, child, P, size, rot=None, tilt=.15, seed=0):   # one child copied onto thousands of tiny quads
    n = len(P); r = RG(seed); a = r.uniform(0, 2 * np.pi, n) if rot is None else np.asarray(rot); s = np.broadcast_to(size, n) / 2; nx = r.normal(0, tilt, (n, 2)); Z = np.c_[nx, np.ones(n)]; Z /= np.linalg.norm(Z, axis=1)[:, None]; X = np.stack([np.cos(a), np.sin(a), 0 * a], 1); X -= Z * (X * Z).sum(1)[:, None]; X /= np.linalg.norm(X, axis=1)[:, None]; Y = np.cross(Z, X); co = np.stack([P - s[:, None] * X - s[:, None] * Y, P + s[:, None] * X - s[:, None] * Y, P + s[:, None] * X + s[:, None] * Y, P - s[:, None] * X + s[:, None] * Y], 1).reshape(-1, 3)
    me = bpy.data.meshes.new(name); me.from_pydata(co.tolist(), [], np.arange(4 * n).reshape(-1, 4).tolist()); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); child.parent = o; o.instance_type = 'FACES'; o.use_instance_faces_scale = True; o.show_instancer_for_render = False; return o
def blades(name, mat, n=36, rad=.5, h=(1., 2.2), w=.035, bend=.7, seed=0, seg=3):   # a clump about one unit wide
    r = RG(seed); V, F, A = [], [], []
    for i in range(n):
        q, a, b = rad * math.sqrt(r.random()), r.uniform(0, 6.28), r.uniform(0, 6.28); base = np.array([q * math.cos(a), q * math.sin(a), 0]); H_ = r.uniform(*h); d = np.array([math.cos(b), math.sin(b), 0]); sd = np.array([-d[1], d[0], 0]); k = r.uniform(.2, 1) * bend; o = len(V)
        for j in range(seg + 1): u = j / seg; c = base + d * k * H_ * u ** 2 * .6 + np.array([0, 0, H_ * (u - .25 * k * u ** 2)]); ww = w * (1 - u ** 1.5) + .003; V += [c - sd * ww, c + sd * ww]; A += [u, u]
        F += [(o + 2 * j, o + 2 * j + 1, o + 2 * j + 3, o + 2 * j + 2) for j in range(seg)]
    o = mesh(name, V, F, mat); attr(o, 'h', A); o['base'] = 1; return o, np.array(V), np.array(A)
def terrain(name, hf, mat, near=.1, far=1500, n=260, hole=None, uvs=.25):
    u = np.linspace(-1, 1, n); s = near * n / 2 * u + (far - near * n / 2) * np.sign(u) * np.abs(u) ** 6; X, Y = np.meshgrid(s, s, indexing='ij'); Z = hf(X, Y); F = [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1) if not (hole and np.hypot(X[i, j] + near / 2 - hole[0], Y[i, j] + near / 2 - hole[1]) < hole[2])]; o = mesh(name, np.stack([X, Y, Z], -1).reshape(-1, 3), F, mat); lp = np.array([v for f in F for v in f]); q = np.stack([X.ravel()[lp], Y.ravel()[lp]], 1) * uvs; o.data.uv_layers.new(name='uv').data.foreach_set('uv', q.astype(np.float32).ravel()); return o
def tree(seed, trunk, leaf=None, h=6., loc=(0, 0, 0), depth=5, leaves=2600, sz=.5):   # branches grown by recursion, leaves scattered at the tips
    r = RG(seed); tips = []; V, F, off = [], [], 0
    def grow(p, d, L, rad, lv):
        nonlocal off; pts = [p]; q = np.array(d, float)
        for i in range(5): q = q + r.normal(0, .13, 3) + np.array([0, 0, .05]); q /= np.linalg.norm(q); pts.append(pts[-1] + q * L / 5)
        sg = max(5, 12 - 2 * lv); V.append(rings(np.array(pts), np.linspace(rad, rad * .62, 6), sg)); F.extend([tuple(k + off for k in f) for f in grid_faces(6, sg)]); off += 6 * sg
        if lv >= depth - 2: tips.extend(pts[2:])
        if lv < depth:
            for k in range(3 if lv else 4):
                a = r.uniform(0, 6.28); sp = r.uniform(.45, .95); x = np.cross(q, [.3, .2, 1]); x /= np.linalg.norm(x); y = np.cross(q, x); grow(pts[-1 if k else -2], q * math.cos(sp) + (x * math.cos(a) + y * math.sin(a)) * math.sin(sp), L * r.uniform(.62, .8), rad * .58, lv + 1)
    grow(np.array(loc, float), (0, 0, 1), h * .32, h * .045, 0); o = mesh('tree', np.concatenate(V), F, trunk)
    if leaf: T_ = np.array(tips); P = T_[r.integers(0, len(T_), leaves)] + r.normal(0, h * .05, (leaves, 3)); lf, _, _ = blades('leaves', leaf, 16, .5, (.3, .7), .13, 1.4, seed, 2); scatter('leaf', lf, P, r.uniform(.6, 1.2, leaves) * sz, tilt=1.2, seed=seed)
    return o
# --- soft-blended solids: gloves and people -------------------------------------------------------------------------------
def solid(caps, lo, hi, vox, k=.006, smooth=.6):   # caps: (a, b, ra, rb, flat axis scale or None, tag) -> verts, faces, tag of the nearest part
    ax = [np.arange(l, h_, vox) for l, h_ in zip(lo, hi)]; G = np.stack(np.meshgrid(*ax, indexing='ij'), -1).astype(np.float32); D = np.full(G.shape[:3], 9., np.float32); T_ = np.zeros(G.shape[:3], np.uint8); B = D.copy()
    for a, b, ra, rb, fl, tag in caps:
        a, b = np.asarray(a, np.float32), np.asarray(b, np.float32); ab = b - a; h = np.clip(((G - a) @ ab) / max(1e-9, float(ab @ ab)), 0, 1); d = G - a - h[..., None] * ab
        if fl is not None: d = d / np.asarray(fl, np.float32)
        d = np.linalg.norm(d, axis=-1) - (ra + (rb - ra) * h); T_ = np.where(d < B, tag, T_); B = np.minimum(B, d); m = np.clip(.5 + .5 * (D - d) / k, 0, 1); D = D * (1 - m) + d * m - k * m * (1 - m)
    v, f, _, _ = marching_cubes(gaussian_filter(D, smooth), 0, spacing=(vox,) * 3); i = np.clip(np.round(v / vox).astype(int), 0, np.array(D.shape) - 1); return v + np.array(lo), f[:, ::-1], T_[i[:, 0], i[:, 1], i[:, 2]]
POSE = dict(flat=([8, 10, 6], [6, 10, 6], [8, 12, 8], [12, 14, 8], (.55, .1), 1.), grip=([62, 78, 45], [66, 80, 45], [68, 80, 45], [70, 78, 45], (.15, 1.0), .2), fist=([84, 98, 62], [86, 100, 62], [88, 100, 62], [90, 98, 60], (.05, 1.25), .1), phone=([6, 20, 14], [6, 20, 14], [8, 22, 14], [10, 24, 14], (.62, .62), .5), reach=([22, 30, 18], [16, 26, 16], [22, 30, 18], [30, 36, 20], (.6, .35), .8))
def hand(pose, mats, right=True, sleeve=.62):   # palm down, fingers along +y; mats = (leather, dark trim, sleeve). Returns an empty to move
    P = POSE[pose]; caps = []; sg = 1 if right else -1; rx = lambda a: np.array([0, math.cos(a), -math.sin(a)])
    for i, (x, L, r) in enumerate(((-.031, (.046, .028, .022), .0112), (-.0105, (.051, .032, .023), .0116), (.0105, (.047, .030, .022), .0111), (.030, (.036, .022, .019), .0098))):
        p = np.array([x, .092 - .004 * abs(i - 1), 0.]); a = 0; sp = (i - 1.4) * .10 * P[5]; caps.append(((x * .8, .03, 0), p, .0145, .0135, None, 0))
        for j in range(3): a += math.radians(P[i][j]); d = rx(a); d = np.array([math.sin(sp) * max(.0, math.cos(a)), d[1], d[2]]); q = p + d * L[j]; caps.append((p, q, r * (1 - .05 * j), r * (.95 - .06 * j), None, 0)); p = q
        caps.append(((x, .088, .009), (x, .096, .008), .0072, .0062, None, 1))   # knuckle guard
    sp, dn = P[4]; b = np.array([-.026, .018, -.006]); d1 = np.array([-math.sin(sp + .35), math.cos(sp + .35) * math.cos(dn), -math.sin(dn) * .8 - .12]); d1 /= np.linalg.norm(d1); p1 = b + d1 * .046; d2 = np.array([-math.sin(sp) * .55 + .25 * dn, math.cos(sp) * math.cos(dn * .9), -math.sin(dn) * .8 - .1]); d2 /= np.linalg.norm(d2); p2 = p1 + d2 * .034; caps += [((0, .012, -.002), b, .02, .0175, None, 0), (b, p1, .0165, .0135, None, 0), (p1, p2, .0128, .0112, None, 0), (p2, p2 + (d2 + np.array([.25 * dn, 0, 0])) * .024, .0112, .0095, None, 0)]
    caps += [((0, .0, 0), (0, .075, .001), .036, .040, (1, 1, .46), 0), ((0, -.035, 0), (0, .0, 0), .029, .033, (1, 1, .72), 0), ((0, -.036, 0), (0, -.030, 0), .0345, .0345, (1, 1, .76), 1), ((0, -.062, 0), (0, -.044, 0), .037, .034, (1, 1, .82), 0)]
    v, f, tg = solid(caps, (-.105, -.075, -.115), (.075, .2, .045), .0022); v = v * [sg, 1, 1]; f = f if right else f[:, ::-1]; E_ = bpy.data.objects.new('hand', None); bpy.context.scene.collection.objects.link(E_); o = mesh('glove', v, f.tolist(), mats[0]); o.data.materials.append(mats[1]); o.data.polygons.foreach_set('material_index', (tg[f[:, 0]] == 1).astype(np.int32)); o.parent = E_
    y = np.linspace(-.052, -sleeve, 60); a = np.arange(60); r = np.interp(y, [-sleeve, -.12, -.052], [.066, .05, .046]); nw = fbm(64, 2.2, 9, 3); w = 0 * y; A = np.linspace(0, 6.283, 40, endpoint=False); wr = map_coordinates(nw, np.meshgrid(np.linspace(0, 40, 60), np.linspace(0, 16, 40, endpoint=False), indexing='ij'), order=3, mode='wrap') * .0036 * np.clip((-.05 - y) / .06, 0, 1)[:, None]; co = np.concatenate([np.stack([(R_ + wr[i]) * np.cos(A), np.full(40, yy), (R_ + wr[i]) * .86 * np.sin(A)], 1) for i, (yy, R_) in enumerate(zip(y, r))]); s = mesh('sleeve', co, grid_faces(60, 40), mats[2]); s.parent = E_
    for yy in (-.056, -.066): c = Tube('cuff', np.stack([.047 * np.cos(np.linspace(0, 6.283, 33)), np.full(33, yy), .041 * np.sin(np.linspace(0, 6.283, 33))], 1), .0035, mats[2], 8); c.o.parent = E_
    return E_
def place(o, loc, fwd, up, scale=1):   # +y looks along fwd, +z along up
    f = Vector(fwd).normalized(); u = Vector(up); x = f.cross(u).normalized(); u = x.cross(f); from mathutils import Matrix; o.matrix_world = Matrix.Translation(Vector(loc)) @ Matrix((x, f, u)).transposed().to_4x4() @ Matrix.Scale(scale, 4)
def glove_mats(dirty=0): return surf('leather', '#a07a52' if not dirty else '#7a6450', '#80583a' if not dirty else '#5a4a3e', '#4a3220' if not dirty else '#8a8680', 5, (.45, .7), .3, .0025, stain=(.66, .9)), surf('trim', '#2a2622', '#1c1a18', None, 9, (.5, .7), .3, .002), surf('jacket', '#3c4632', '#2c3426', '#262e20' if not dirty else '#74726c', 9, (.75, .95), .5, .003)
class Person:   # rebuilt every frame from joint angles; colours by part
    def __init__(s, cols, haze=False):
        s.mats = [surf(f'p{i}', c, c, None, 3, (.6, .9), .2, .004, haze=haze) for i, c in enumerate(cols)]; me = bpy.data.meshes.new('person'); [me.materials.append(m) for m in s.mats]; s.o = bpy.data.objects.new('person', me); bpy.context.scene.collection.objects.link(s.o)
    def run(s, ph, wave=0, lean=.22, vox=.018):   # facing -y; parts 0 coat 1 trousers 2 skin 3 hair 4 shoes
        J = lambda p, a, L, side=0: np.array(p) + L * np.array([side, -math.sin(a), -math.cos(a)]); bob = .05 * abs(math.sin(ph)); hip = np.array([0, 0, .93 + bob]); ch = hip + np.array([0, -math.sin(lean) * .46, math.cos(lean) * .46]); hd = ch + np.array([0, -.1, .27]); c = [(hip, ch, .125, .155, (1.15, .8, 1), 0), (hip + [0, 0, -.04], hip + [0, .01, .0], .135, .125, (1.12, .85, 1), 1), (hip + [0, 0, .06], hip + [0, 0, .10], .138, .125, (1.18, .86, 1), 0), (ch + [0, -.02, .1], hd - [0, 0, .06], .05, .05, None, 2), (hd + [0, -.01, 0], hd + [0, -.01, .055], .070, .080, (.92, 1, 1.02), 2), (hd + [0, .004, .098], hd + [0, .045, .05], .083, .098, (1, .95, 1), 3)] + [(hd + [x_, .022, .05], hd + [x_ * 1.12 + .02 * math.sin(ph * 2), .05, -.12], .034, .022, None, 3) for x_ in (-.076, .076)] + [(hd + [x_, -.084, .050], hd + [x_, -.085, .051], .006, .006, None, 3) for x_ in (-.030, .030)] + [(hd + [0, .07, .02], hd + [0, .26 + .05 * math.sin(ph * 2), -.04 + .06 * math.cos(ph * 2)], .06, .022, None, 3)]
        for i, sd in enumerate((-1, 1)):
            a = math.sin(ph + i * np.pi); th = .15 + .85 * a; kn = J(hip + [sd * .085, 0, -.03], th, .43); sh = th - (.35 + .95 * max(0, -math.cos(ph + i * np.pi)) + .1); an = J(kn, sh, .42); c += [(hip + [sd * .085, 0, -.03], kn, .085, .062, None, 1), (kn, an, .06, .042, None, 1), (an + [0, .03, -.03], an + [0, -.12, -.05], .042, .035, None, 4)]; S = ch + np.array([sd * .185, 0, .02]); b = -a * .9
            if wave and i: el = S + np.array([.1, -.08, .24]); ha = el + np.array([.10 * math.sin(ph * 1.5), -.05, .27])
            else: el = J(S, b, .28, sd * .25); ha = J(el, b + 1.35, .25, -sd * .1)
            c += [(S, el, .062, .05, None, 0), (el, ha, .048, .04, None, 0), (ha, ha + (ha - el) * .25, .035, .03, None, 2)]
        v, f, tg = solid(c, (-.62, -.85, -.12), (.62, .75, 2.1), vox, .03, .5); me = s.o.data; me.clear_geometry(); me.from_pydata(v.tolist(), [], f.tolist()); me.polygons.foreach_set('use_smooth', [True] * len(f)); me.polygons.foreach_set('material_index', tg[f[:, 0]].astype(np.int32)); a = me.attributes.new('rest', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', v.astype(np.float32).ravel()); me.update()
# --- the hatch -----------------------------------------------------------------------------------------------------------
def text3d(s, size, mat, loc, rot=(0, 0, 0)):
    c = bpy.data.curves.new('txt', 'FONT'); c.body = s; c.size = size; c.font = bpy.data.fonts.load(FONT, check_existing=True); c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = .0006; o = bpy.data.objects.new('txt', c); c.materials.append(mat); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; return o
def lathe(name, prof, mat, seg=72): P = np.array(prof, float); a = np.linspace(0, 6.28318, seg, endpoint=False); return mesh(name, np.concatenate([np.stack([p * np.cos(a), p * np.sin(a), np.full(seg, z)], 1) for p, z in P]), grid_faces(len(P), seg), mat)
class Hatch:   # lid hinged at the far (+y) side; .open(angle) .turn(angle)
    def __init__(s, loc=(0, 0, 0), num='1', ash=0, depth=4.2, ladder=True):
        E = lambda p=None: (lambda e: (bpy.context.scene.collection.objects.link(e), setattr(e, 'parent', p), e)[2])(bpy.data.objects.new('e', None)); s.root = E(); s.root.location = loc; con = surf('conc', '#8f8b80' if not ash else '#77756f', '#6a675e' if not ash else '#5c5a56', '#3e4a30' if not ash else '#3a3836', 1.6, (.8, .95), .6, .012); st = surf('hsteel', '#4d5a4a' if not ash else '#4a5046', '#3a4538' if not ash else '#54402e', '#7a4526' if not ash else '#8e8a86', 2.2, (.38, .62), .35, .004, metallic=.35 if not ash else .1, stain=(.52, .64) if not ash else (.44, .62)); s.steel = st; ed = surf('worn', '#8c8a84', '#5c5852', '#6a3a20', 5, (.25, .5), .3, .002, metallic=.85)
        for o in (lathe('collar', [(.455, -.3), (.455, .1), (.47, .115), (.62, .115), (.64, .1), (.66, -.3)], con), lathe('ring', [(.44, .02), (.44, .125), (.45, .13), (.505, .13), (.51, .12), (.51, .1)], ed)): o.parent = s.root
        s.lid = E(s.root); s.lid.location = (0, .52, .13); s.shell = L = lathe('lid', [(.0, .055), (.2, .052), (.38, .04), (.47, .025), (.5, .012), (.502, 0), (.49, -.012), (.43, -.014), (.42, -.035), (.0, -.035)], st); L.parent = s.lid; L.location = (0, -.52, 0)
        for i in range(12): a = i * np.pi / 6 + .26; b = cyl(.017, .014, ed, (.435 * math.cos(a), .435 * math.sin(a) - .52, .037), (0, 0, a), bev=.003); b.parent = s.lid
        for x in (-.13, .13): b = rbox((.07, .16, .03), ed, (x, -.03, .012), bev=.2); b.parent = s.lid; b = cyl(.022, .1, ed, (x, .52, .135), (0, np.pi / 2, 0), bev=.003); b.parent = s.root
        s.wheel = E(s.lid); s.wheel.location = (0, -.52, .135); red = surf('wheel', '#a03022', '#7a2218', '#4a3a30', 4, (.35, .6), .3, .002, metallic=.2, stain=(.56, .7)); a = np.linspace(0, 6.2832, 65); w = Tube('rim', np.stack([.185 * np.cos(a), .185 * np.sin(a), 0 * a], 1), .0145, red, 14).o; w.parent = s.wheel
        for i in range(4): q = i * np.pi / 2; b = Tube('spoke', np.array([(.03 * math.cos(q), .03 * math.sin(q), -.004), (.1 * math.cos(q), .1 * math.sin(q), -.012), (.18 * math.cos(q), .18 * math.sin(q), 0)]), .0105, red, 12).o; b.parent = s.wheel
        b = cyl(.036, .036, red, (0, 0, 0), bev=.006); b.parent = s.wheel; b = cyl(.02, .1, ed, (0, -.52, .09), bev=.003); b.parent = s.lid; pt = surf('paint', '#d8b83a', '#b89a30', '#5a5a40', 3, (.6, .8), 0, stain=(.5, .62)); text3d('SHELTER ' + num, .115, pt, (0, -.81, .058), (.11, 0, 0)).parent = s.lid
        s.in_wheel = E(s.lid); s.in_wheel.location = (0, -.52, -.10); w = Tube('rim2', np.stack([.15 * np.cos(a), .15 * np.sin(a), 0 * a], 1), .012, red, 12).o; w.parent = s.in_wheel
        for i in range(3): q = i * 2.094; b = Tube('sp2', np.array([(0, 0, 0), (.08 * math.cos(q), .08 * math.sin(q), .006), (.148 * math.cos(q), .148 * math.sin(q), 0)]), .009, red, 10).o; b.parent = s.in_wheel
        b = cyl(.022, .08, ed, (0, -.52, -.07), bev=.003); b.parent = s.lid
        for i in range(4): q = i * np.pi / 2 + .78; b = rbox((.3, .045, .02), ed, (.27 * math.cos(q), .27 * math.sin(q) - .52, -.045), (0, 0, q), .2); b.parent = s.lid
        if depth: w = lathe('shaft', [(.445, .1), (.445, -depth)], surf('shaftw', '#6e6a62', '#4c4a45', '#2a2622', 1.1, (.7, .9), .6, .012, stain=(.54, .68))); w.parent = s.root; [setattr(lathe('sring', [(.445, z + .03), (.425, z + .02), (.425, z - .02), (.445, z - .03)], ed), 'parent', s.root) for z in (-.7, -1.7, -2.7)]
        if ladder and depth:
            for x in (-.17, .17): Tube('rail', np.array([(x, .37, .02), (x, .37, -depth / 2), (x, .37, -depth)]), .016, ed, 10).o.parent = s.root
            for i in range(int(depth / .28)): b = cyl(.0125, .34, ed, (0, .37, -.12 - i * .28), (0, np.pi / 2, 0), bev=.002); b.parent = s.root
    def open(s, a): s.lid.rotation_euler = (-a, 0, 0)
    def turn(s, a): s.wheel.rotation_euler = (0, 0, a); s.in_wheel.rotation_euler = (0, 0, a)
def phone_img(name, alert):
    W_, H_ = 540, 1140; f = lambda s: ImageFont.truetype(FONT, s); im = Image.new('RGB', (W_, H_)); y = np.linspace(0, 1, H_)[:, None, None]; g = np.array([24, 38, 74]) * (1 - y) + np.array([150, 92, 96]) * y; im = Image.fromarray(np.broadcast_to(g, (H_, W_, 3)).astype(np.uint8)); d = ImageDraw.Draw(im); d.text((W_ / 2, 190), '14:07', font=f(150), fill='#ffffff', anchor='mm'); d.text((W_ / 2, 300), 'SATURDAY', font=f(40), fill='#e8e8f0', anchor='mm')
    if alert: im = im.point(lambda v: int(v * .35)); d = ImageDraw.Draw(im); d.rounded_rectangle((22, 200, W_ - 22, 900), 40, fill='#f6f2f0'); d.rounded_rectangle((22, 200, W_ - 22, 350), 40, fill='#d01818'); d.rectangle((22, 300, W_ - 22, 350), fill='#d01818'); d.text((W_ / 2, 275), 'EMERGENCY ALERT', font=f(66), fill='#ffffff', anchor='mm'); [d.text((W_ / 2, 430 + i * 92), s, font=f(z), fill=c, anchor='mm') for i, (s, z, c) in enumerate((('MISSILE WARNING', 72, '#141414'), ('FIND SHELTER NOW', 68, '#141414'), ('THIS IS NOT', 72, '#d01818'), ('A DRILL', 80, '#d01818')))]; d.rounded_rectangle((150, 806, W_ - 150, 870), 30, fill='#d8d4d2'); d.text((W_ / 2, 838), 'OK', font=f(40), fill='#141414', anchor='mm')
    p = f'{BUILD}/{name}.png'; im.save(p); return p
class Phone:   # in the xy plane, screen up (+z), top towards +y
    def __init__(s):
        s.root = bpy.data.objects.new('ph', None); bpy.context.scene.collection.objects.link(s.root); b = rbox((.076, .158, .0085), surf('phb', '#16181c', '#101114', None, 6, (.2, .35), 0, coat=.6), bev=.42, seg=5); b.parent = s.root; s.scr = []
        for i, al in enumerate((0, 1)):
            m = M(f'scr{i}'); t = m.new('TexImage', image=image(phone_img(f'phone{i}', al), False)); m.l.new(m.new('UVMap', uv_map='uv').outputs[0], t.inputs[0]); m.l.new(t.outputs[0], m.b.inputs['Emission Color']); m.set(Base_Color=(0, 0, 0, 1), Roughness=.08, Emission_Strength=1.5); o = mesh('scr', [(-.0355, -.075, .0045), (.0355, -.075, .0045), (.0355, .075, .0045), (-.0355, .075, .0045)], [(0, 1, 2, 3)], m.m, False); o.data.uv_layers.new(name='uv').data.foreach_set('uv', [0, 0, 1, 0, 1, 1, 0, 1]); o.parent = s.root; s.scr.append(o)
    def show(s, alert): s.scr[0].hide_render = bool(alert); s.scr[1].hide_render = not alert
