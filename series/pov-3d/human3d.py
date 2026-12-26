"""Real people for the 3D films: MakeHuman's public-domain (CC0) body, skins, clothes and hair, posed by code.
Needs work/mh/assets (the CC0 system asset pack) and the makehuman repo's data folder (see README, 'People').
Human(...) -> .pose(P) sets joints, .o are Blender objects parented to .root. Metres, feet at z = 0, facing -y."""
from world3d import *
import json, glob
MH = os.environ.get('MH_DATA', '/home/user/makehumancommunity/makehuman/makehuman/data'); AS = os.path.join(H, '../../work/mh/assets'); CACHE = os.path.join(H, '../../work/mh/cache'); os.makedirs(CACHE, exist_ok=True)
unit = lambda v: np.asarray(v, float) / (np.linalg.norm(v) + 1e-12)
def obj(p):   # verts, uvs, faces (list of vertex tuples), face uvs, groups
    V, T_, F, FT, G, g = [], [], [], [], [], ''
    for l in open(p):
        q = l.split()
        if not q: continue
        if q[0] == 'v': V.append([float(x) for x in q[1:4]])
        elif q[0] == 'vt': T_.append([float(x) for x in q[1:3]])
        elif q[0] == 'g': g = q[1] if len(q) > 1 else ''
        elif q[0] == 'f': s = [x.split('/') for x in q[1:]]; F.append([int(x[0]) - 1 for x in s]); FT.append([int(x[1]) - 1 if len(x) > 1 and x[1] else 0 for x in s]); G.append(g)
    return np.array(V), np.array(T_ or [[0, 0]]), F, FT, G
class B_:   # the base body, loaded once
    def __init__(s):
        s.V, s.T, s.F, s.FT, s.G = obj(f'{MH}/3dobjs/base.obj'); sk = json.load(open(f'{MH}/rigs/default.mhskel')); s.bones = sk['bones']; s.joints = sk['joints']; w = json.load(open(f'{MH}/rigs/default_weights.mhw'))['weights']; s.names = []; left = dict(s.bones)
        while left:
            for k in list(left):
                if left[k]['parent'] is None or left[k]['parent'] in s.names: s.names.append(k); del left[k]
        s.ix = {k: i for i, k in enumerate(s.names)}; s.par = [s.ix[s.bones[k]['parent']] if s.bones[k]['parent'] else -1 for k in s.names]; s.W = np.zeros((len(s.V), len(s.names)), np.float32)
        for k, l in w.items():
            if k in s.ix and l: a = np.array(l); s.W[a[:, 0].astype(int), s.ix[k]] = a[:, 1]
        t = s.W.sum(1); bad = np.where(t < 1e-4)[0]
        if len(bad): from scipy.spatial import cKDTree; ok = np.where(t >= 1e-4)[0]; s.W[bad] = s.W[ok[cKDTree(s.V[ok]).query(s.V[bad])[1]]]
        s.W /= s.W.sum(1, keepdims=True)
_B = None
def base():
    global _B
    if _B is None: _B = B_()
    return _B
def target(n):   # one shape, cached
    p = f'{CACHE}/{n.replace("/", "_")}.npy'
    if not os.path.exists(p): np.save(p, np.array([[float(x) for x in l.split()] for l in open(f'{MH}/targets/{n}.target') if l.strip() and l[0] != '#']).reshape(-1, 4))
    return np.load(p)
def clo(p):   # .mhclo: which body points each clothes point hangs on
    q = p + '.npz.npy'; c = f'{CACHE}/{os.path.basename(p)}.npy'
    if os.path.exists(c): return np.load(c, allow_pickle=True).item()
    R = dict(idx=[], w=[], off=[], scale={}, delete=[]); sec = ''
    for l in open(p):
        s = l.split()
        if not s or s[0][0] == '#': continue
        if s[0] in ('verts', 'delete_verts', 'weights'): sec = s[0]; continue
        if s[0] in ('x_scale', 'y_scale', 'z_scale'): R['scale'][s[0][0]] = (int(s[1]), int(s[2]), float(s[3])); continue
        if sec == 'verts' and s[0].isdigit():
            if len(s) == 1: R['idx'].append([int(s[0])] * 3); R['w'].append([1, 0, 0]); R['off'].append([0, 0, 0])
            else: R['idx'].append([int(x) for x in s[:3]]); R['w'].append([float(x) for x in s[3:6]]); R['off'].append([float(x) for x in s[6:9]] if len(s) > 8 else [0, 0, 0])
        elif sec == 'delete_verts':
            i = 0
            while i < len(s):
                if i + 2 < len(s) and s[i + 1] == '-': R['delete'] += range(int(s[i]), int(s[i + 2]) + 1); i += 3
                else: R['delete'].append(int(s[i])) if s[i].isdigit() else 0; i += 1
        elif sec == 'verts' and s[0] == 'faces': sec = ''
    for k in ('idx', 'w', 'off'): R[k] = np.array(R[k])
    np.save(c, R, allow_pickle=True); return R
def zskin(src, name, k=1., veins=1., seed=1):   # dead skin painted over a living one: grey-green, dark veins, bruises
    p = f'{CACHE}/z_{name}.png'
    if os.path.exists(p): return p
    A = np.asarray(Image.open(src).convert('RGB').resize((2048, 2048)), np.float32) / 255; g = A.mean(2, keepdims=True); D = (g / g.mean()) ** 1.5 * np.array([.40, .435, .40]); B = A * (1 - .84 * k) + D * .84 * k
    f1, f2, f3, f4 = fbm(2048, 2.9, seed, 9), fbm(2048, 2.7, seed + 1, 22), fbm(1024, 2.8, seed + 2, 3), fbm(2048, 1.6, seed + 3, 30); up = lambda x: (x if len(x) == 2048 else np.asarray(Image.fromarray(x.astype(np.float32)).resize((2048, 2048), Image.BICUBIC)))[..., None]; ms = np.clip(.45 + .5 * up(f3), 0, 1); v = np.clip(1 - np.abs(up(f1)) / .045, 0, 1) + .7 * np.clip(1 - np.abs(up(f2)) / .05, 0, 1); soft = np.clip(1 - np.abs(up(f1)) / .22, 0, 1) * .35; v = np.clip(v + soft, 0, 1) * ms * veins; B = B * (1 - .80 * v) + np.array([.055, .05, .10]) * .80 * v; b = np.clip(-up(f3) - .55, 0, 1) * .5 * k; B = B * (1 - b) + np.array([.24, .17, .20]) * b; B = B * (1 + .07 * up(f4)); Image.fromarray((np.clip(B, 0, 1) * 255).astype(np.uint8)).save(p); return p
def zeye(name):   # milky iris, small pupil
    p = f'{CACHE}/zeye.png'
    if not os.path.exists(p): A = np.asarray(Image.open(f'{AS}/eyes/materials/ice_eye.png').convert('RGB'), np.float32) / 255; g = A.mean(2, keepdims=True); s = np.clip((A.max(2, keepdims=True) - A.min(2, keepdims=True)) * 3, 0, 1); B = np.clip(g * .55 + .42, 0, 1) * np.array([.93, .93, .80]); B = np.where(g < .16, np.array([.30, .30, .27]), B); al = np.asarray(Image.open(f'{AS}/eyes/materials/ice_eye.png').split()[-1])[..., None]; Image.fromarray(np.concatenate([(np.clip(B, 0, 1) * 255).astype(np.uint8), al], -1), 'RGBA').save(p)
    return p
def nologo(src, tint=None):   # plain shirts: paint the printed logo over, then recolour
    p = f'{CACHE}/{os.path.basename(src)[:-4]}_{(tint or "x").strip("#")}.png'
    if os.path.exists(p): return p
    I = Image.open(src).convert('RGB'); A = np.asarray(I, np.float32) / 255; r, g, b = A[..., 0], A[..., 1], A[..., 2]; o = (r > b * 1.25) & (r > .35); blue = (b > r * 1.5) & (b > .25)
    if 'casualsuit02' in src or 'casualsuit04' in src or 'casualsuit01' in src and 'female' in src:
        from scipy.ndimage import binary_dilation, uniform_filter; gy = (np.abs(r - b) < .12) & (g > .35); m = binary_dilation((o | gy) & (uniform_filter(blue.astype(np.float32), 301) > .3), iterations=5); w = uniform_filter(blue.astype(np.float32), 121) + 1e-4; fil = np.stack([uniform_filter(A[..., i] * blue, 121) / w for i in range(3)], -1); A = np.where(m[..., None], fil, A)
        if tint: L = A.mean(2, keepdims=True); q = ((A[..., 2] > A[..., 0] * 1.35))[..., None] | m[..., None]; sat = (A.max(2) - A.min(2) > .28)[..., None]; A = np.where(q & sat | m[..., None], L / .36 * np.array(C(tint)[:3]) ** .4545, A)
    elif tint: L = A.mean(2, keepdims=True); A = L / max(.12, L.mean()) * np.array(C(tint)[:3]) ** .4545 * .9 + A * .1
    Image.fromarray((np.clip(A, 0, 1) * 255).astype(np.uint8)).save(p); return p
def texmat(name, diff, normal=None, rough=.6, alpha=False, sss=0, spec=.35, dirt=0, dark=None, em=0, k=1., nk=1.):
    m = M(name); uv = m.new('UVMap', uv_map='uv'); t = m.new('TexImage', image=image(diff, False)); m.l.new(uv.outputs[0], t.inputs[0]); col = t.outputs[0]
    if k != 1: col = m.mix(1., col, (k, k, k, 1), 'MULTIPLY')
    if dark: col = m.mix(m.new('Attribute', attribute_name='dark').outputs['Fac'], col, C(dark))
    if dirt: n = m.new('TexImage', image=image(noise_img()), projection='BOX', projection_blend=.3); mp = m.new('Mapping'); mp.inputs['Scale'].default_value = (1.7,) * 3; m.l.new(m.new('Attribute', attribute_name='rest').outputs['Vector'], mp.inputs[0]); m.l.new(mp.outputs[0], n.inputs[0]); sp = m.new('SeparateColor'); m.l.new(n.outputs[0], sp.inputs[0]); col = m.mix(m.math('MULTIPLY', m.rng(sp.outputs[2], .45, .75), dirt, True), col, C('#1a1412'))
    m.l.new(col, m.b.inputs['Base Color']); m.set(Roughness=rough, Specular_IOR_Level=spec, Subsurface_Weight=sss, Subsurface_Scale=.012); m.b.inputs['Subsurface Radius'].default_value = (1, .3, .18)
    if em: m.l.new(col, m.b.inputs['Emission Color']); m.set(Emission_Strength=em)
    if alpha: m.l.new(m.rng(t.outputs[1], .25, .75), m.b.inputs['Alpha'])
    if normal: nt = m.new('TexImage', image=image(normal)); m.l.new(uv.outputs[0], nt.inputs[0]); nm = m.new('NormalMap', uv_map='uv', i_Strength=nk); m.l.new(nt.outputs[0], nm.inputs['Color']); m.l.new(nm.outputs[0], m.b.inputs['Normal'])
    return finish(m)
Y2Z = lambda V: np.stack([V[..., 0], -V[..., 2], V[..., 1]], -1) * .1   # MakeHuman (y up, dm) -> Blender (z up, m), still facing the viewer (-y)
def rot_to(a, b):   # smallest turn that takes direction a to b
    a, b = unit(a), unit(b); v = np.cross(a, b); c = a @ b
    if c < -.9999: x = unit(np.cross(a, [1, 0, 0]) if abs(a[0]) < .9 else np.cross(a, [0, 1, 0])); return 2 * np.outer(x, x) - np.eye(3)
    K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + K + K @ K / (1 + c)
def rot(ax, a): x, y, z = unit(ax); c, s = math.cos(a), math.sin(a); K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]]); return np.eye(3) + s * K + (1 - c) * K @ K
EXP = lambda **k: [('expression/units/caucasian/' + a.replace('_', '-'), v) for a, v in k.items()]
ZSHAPE = [('head/head-fat-decr', .7), ('cheek/l-cheek-inner-incr', 0), ('cheek/l-cheek-volume-decr', 1.0), ('cheek/r-cheek-volume-decr', 1.0), ('cheek/l-cheek-bones-incr', .8), ('cheek/r-cheek-bones-incr', .8), ('eyes/l-eye-bag-incr', 1.), ('eyes/r-eye-bag-incr', 1.), ('eyes/l-eye-push1-in', .6), ('eyes/r-eye-push1-in', .6)] + EXP(eyebrows_left_down=.7, eyebrows_right_down=.7, eye_left_opened_up=.55, eye_right_opened_up=.55, nose_left_elevation=.8, nose_right_elevation=.8, mouth_upward_retraction=.9, nose_compression=.4)
class Human:
    def __init__(s, sex='male', age='young', race='caucasian', clothes='male_casualsuit03', hair='short02', shoes='shoes01', dead=0, shapes=(), tint=None, hairk=1., skin=None, eye='brown', dirt=0, keep=None, sub=0, brow='eyebrow001', haircol=None, seed=1, build='averagemuscle-averageweight'):
        b = base(); V = b.V.copy(); s.sex = sex
        for n, k in [(f'macrodetails/{q}', w) for g, w in ({'middleage': [('young', .55), ('old', .45)]}.get(age, [(age, 1)])) for q in (f'{race}-{sex}-{g}', f'universal-{sex}-{g}-{build}')] + list(shapes): a = target(n); V[a[:, 0].astype(int)] += k * a[:, 1:]
        s.dm = V; J = {k: V[v].mean(0) for k, v in b.joints.items()}; s.head = Y2Z(np.array([J[b.bones[n]['head']] for n in b.names])); s.tail = Y2Z(np.array([J[b.bones[n]['tail']] for n in b.names])); lo = Y2Z(V[[i for f, g in zip(b.F, b.G) if g == 'body' for i in f]])[:, 2].min(); s.z0 = lo; s.parts = []; hide = set(); s.root = bpy.data.objects.new('human', None); bpy.context.scene.collection.objects.link(s.root); s.J = dict(zip(b.names, range(len(b.names))))
        cl = [(f'{AS}/clothes/{c}/{c}', c) for c in (clothes, shoes) if c]
        for p, c in cl: hide |= set(clo(p + '.mhclo')['delete'])
        sk = skin or glob.glob(f'{AS}/skins/{age}_{race}_{sex}/*.png')[0]; nm = f'{age}{race}{sex}{seed}'; sk2 = zskin(sk, nm, dead, 1, seed) if dead else sk; sm = texmat('skin', sk2, None, .55 if not dead else .48, sss=.18 if not dead else .08, dark='#1c0f12' if dead else None, spec=.4)
        bf = [(f, t) for f, t, g in zip(b.F, b.FT, b.G) if g == 'body' and not all(i in hide for i in f)]; s.add('body', V, b.W, bf, b.T, sm, sub, keep)
        if dead: v = Y2Z(V); e = [np.exp(-(np.linalg.norm((v - (s.tail[s.J['eye.' + q]] + s.head[s.J['eye.' + q]]) / 2 - [0, 0, -.004]) * [1, .8, 1.15], axis=1) / .024) ** 2) for q in 'LR']; mo = s.tail[s.J['jaw']] * .35 + s.head[s.J['special04']] * .65; mv = v[b.joints['oris05____head'] if 'oris05____head' in b.joints else b.joints['jaw____tail']].mean(0); l = .9 * np.exp(-(np.linalg.norm((v - mv) * [.8, .6, .9], axis=1) / .030) ** 2); s.setattr_('body', 'dark', np.clip(.78 * e[0] + .78 * e[1] + l * dead, 0, .92))
        em_ = zeye('z') if dead >= .5 else f'{AS}/eyes/materials/{eye}_eye.png'
        def item(p, mat, sb=0, kp=None):
            c = clo(p + '.mhclo'); v, t, f, ft, _ = obj(glob.glob(os.path.dirname(p) + '/*.obj')[0]); I, w, o = c['idx'], c['w'].astype(float), c['off'].astype(float)
            for ax, q in (('x', 0), ('y', 1), ('z', 2)):
                if ax in c['scale']: i, j, d = c['scale'][ax]; o[:, q] *= abs(V[i, q] - V[j, q]) / d
            X = (V[I] * w[..., None]).sum(1) + o; W = (b.W[I] * np.clip(w, 0, None)[..., None]).sum(1); W /= W.sum(1, keepdims=True); s.add(os.path.basename(p), X, W, list(zip(f, ft)), t, mat, sb, kp)
        if keep is None or 'eyes' in keep: item(f'{AS}/eyes/high-poly/high-poly', texmat('eye', em_, None, .08, True, spec=.8, em=.04 if dead >= .5 else 0)); item(f'{AS}/teeth/teeth_base/teeth_base', texmat('teeth', f'{AS}/teeth/teeth_base/teeth.png', None, .3, k=.45 if dead else .9)); item(f'{AS}/tongue/tongue01/tongue01', texmat('tongue', glob.glob(f'{AS}/tongue/tongue01/*.png')[0], None, .3, k=.10 if dead else 1))
        if brow and (keep is None or 'eyes' in keep): item(f'{AS}/eyebrows/{brow}/{brow}', texmat('brow', f'{AS}/eyebrows/{brow}/{brow}.png', None, .8, True)); item(f'{AS}/eyelashes/eyelashes01/eyelashes01', texmat('lash', glob.glob(f'{AS}/eyelashes/eyelashes01/*.png')[0], None, .8, True))
        if hair: ht = glob.glob(f'{AS}/hair/{hair}/*diffuse*.png')[0]; item(f'{AS}/hair/{hair}/{hair}', texmat('hair', ht, None, .45, True, k=hairk, spec=.25))
        for p, c in cl:
            d = glob.glob(p + '*diffuse.png') or glob.glob(os.path.dirname(p) + '/*diffuse.png'); n = glob.glob(p + '*normal.png'); d = nologo(d[0], tint if c == clothes else None) if c == clothes and (tint or 'casualsuit' in c) and c not in ('male_casualsuit05',) else d[0]; item(p, texmat(c, d, n[0] if n else None, .85, c in ('male_casualsuit05', 'female_elegantsuit01', 'male_elegantsuit01'), dirt=dirt, spec=.2), 0, keep)
        s.pose({})
    def add(s, name, V, W, FF, T_, mat, sub=0, keep=None):   # keep = set of bones: only the faces they move (first-person arms)
        v = Y2Z(np.asarray(V, float)); b = base(); W = np.asarray(W)
        if keep: k = W[:, [b.ix[n] for n in keep if n in b.ix]].sum(1) > .5; FF = [(f, t) for f, t in FF if all(k[i] for i in f)]
        if not FF: return
        us = np.unique([i for f, _ in FF for i in f]); re = np.full(len(v), -1); re[us] = np.arange(len(us)); v, W = v[us], W[us]; F = [tuple(int(re[i]) for i in f) for f, _ in FF]; o = mesh(name, v, F, mat); o.data.uv_layers.new(name='uv').data.foreach_set('uv', np.asarray(T_)[[i for _, t in FF for i in t]].astype(np.float32).ravel()); o.parent = s.root; nb = np.argsort(-W, 1)[:, :6]; w = np.take_along_axis(W, nb, 1); w /= w.sum(1, keepdims=True); o['p'] = 1
        if sub: q = o.modifiers.new('s', 'SUBSURF'); q.levels = q.render_levels = sub
        s.parts.append([name, o, np.c_[v, np.ones(len(v))], nb, w.astype(np.float64), us])
    def part(s, n): return next(p for p in s.parts if p[0] == n)
    def setattr_(s, n, name, val): p = s.part(n); attr(p[1], name, np.asarray(val)[p[5]])
    def pose(s, P, morph=None):
        """P: 'aim' {bone: direction} turns a bone to point that way (body space); 'rot' {bone: 3x3 or (axis, angle)} extra turn in body space; 'move' (x, y, z) lifts the hips."""
        b = base(); n = len(b.names); G = np.zeros((n, 4, 4)); aim, ro = P.get('aim', {}), P.get('rot', {}); mv = np.array(P.get('move', (0, 0, 0)), float)
        for i, k in enumerate(b.names):
            p = b.par[i]; A = np.eye(4) if p < 0 else G[p]
            if p < 0: A[:3, 3] = mv - [0, 0, s.z0]
            if k in aim or k in ro:
                hd = s.head[i]; R = np.eye(3)
                if k in aim: R = A[:3, :3].T @ rot_to(A[:3, :3] @ (s.end(k) - hd), aim[k]) @ A[:3, :3]
                if k in ro: q = ro[k]; q = q if isinstance(q, np.ndarray) else rot(*q); R = R @ q
                L = np.eye(4); L[:3, :3] = R; L[:3, 3] = hd - R @ hd; A = A @ L
            G[i] = A
        s.G = G
        for q in s.parts: _, o, v, nb, w, _ = q; move(o, np.einsum('vk,vkij,vj->vi', w, G[nb], v)[:, :3])
    END = {'upperarm01': 'lowerarm01', 'lowerarm01': 'wrist', 'upperleg01': 'lowerleg01', 'lowerleg01': 'foot', 'spine05': 'neck01', 'neck01': 'head', 'wrist': 'finger3-1'}
    def end(s, k): a, _, q = k.partition('.'); e = s.END.get(a); return s.head[s.J[e + ('.' + q if q else '')]] if e else s.tail[s.J[k]]
    def at(s, bone, tip=False): G = s.G[s.J[bone]]; return G[:3, :3] @ (s.tail if tip else s.head)[s.J[bone]] + G[:3, 3]   # where a joint is now, body space
    def fingers(s, side, curl, thumb=.3, spread=0.):   # curl: one number or four, radians per joint
        c = np.broadcast_to(curl, 4) if np.ndim(curl) < 2 else curl; R = {}; k = lambda j: s.head[s.J[f'{j}.{side}']]; w = k('wrist'); a, z = k('finger2-1') - w, k('finger5-1') - w; pn = unit(np.cross(a, z)) * (-1 if side == 'L' else 1)
        for i in range(2, 6):
            for j in range(1, 4): n = f'finger{i}-{j}.{side}'; d = unit(s.tail[s.J[n]] - s.head[s.J[n]]); ax = unit(np.cross(d, pn)); q = c[i - 2] if np.ndim(c[i - 2]) == 0 else c[i - 2][j - 1]; R[n] = rot(ax, float(q)) @ (rot(pn, spread * (3.5 - i) * (1 if side == 'L' else -1)) if j == 1 else np.eye(3))
        ac = unit(z - a)
        for j in range(1, 4): n = f'finger1-{j}.{side}'; d = unit(s.tail[s.J[n]] - s.head[s.J[n]]); ax = unit(np.cross(d, unit(pn * .6 + ac * .8))); R[n] = rot(ax, thumb * (.6 if j == 1 else 1))
        return R
YOU = dict(sex='male', age='young', race='caucasian', clothes='male_casualsuit02', hair='short04', shoes=None, tint='#5b6472')
class Arm:   # your own forearm and hand. Frame: wrist at the origin, fingers along +y, back of the hand +z
    def __init__(s, side='R', bandage=False, sick=False, **k):
        b = base(); s.side = side; kp = {n for n in b.names if n.endswith('.' + side) and n.split('-')[0].split('.')[0] in ('lowerarm01', 'lowerarm02', 'wrist', 'metacarpal1', 'metacarpal2', 'metacarpal3', 'metacarpal4', 'finger1', 'finger2', 'finger3', 'finger4', 'finger5')} | {'upperarm02.' + side}
        s.h = h = Human(**{**YOU, 'keep': kp, 'sub': 1, 'brow': None, 'hair': None, **k}); s.root = h.root; j = lambda n: h.head[h.J[f'{n}.{side}']]; w = j('wrist'); y = unit(j('finger3-1') - w); z = np.cross(j('finger2-1') - w, j('finger5-1') - w); z = unit(z) * (1 if side == 'L' else -1); z = unit(z - y * (z @ y)); x = np.cross(y, z); s.F0 = np.eye(4); s.F0[:3, :3] = np.stack([x, y, z], 1); s.F0[:3, 3] = w; s.x = x; s.wrap = None
        p = h.part('body'); q = (np.linalg.inv(s.F0) @ p[2].T).T[:, :3]; s.local = q; s.sick = None
        if bandage:   # gauze: the skin of the palm, grown outwards a little, in soft rolls
            o = p[1]; me = o.data; n = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('normal', n); n = n.reshape(-1, 3); W = np.zeros((len(p[2]), len(b.names))); np.put_along_axis(W, p[3], p[4], 1); th = W[:, [b.ix[f'finger1-{i}.{side}'] for i in (1, 2, 3)]].sum(1); fi = W[:, [b.ix[f'finger{i}-1.{side}'] for i in (2, 3, 4, 5)]].sum(1); ok = (q[:, 1] > -.030) & (q[:, 1] < .082) & (th < .80) & (fi < .62); F = [tuple(f.vertices) for f in me.polygons if all(ok[i] for i in f.vertices)]; us = np.unique([i for f in F for i in f]); re = np.full(len(q), -1); re[us] = np.arange(len(us)); F = [tuple(int(re[i]) for i in f) for f in F]; v = p[2][us].copy(); v[:, :3] += n[us] * .0026; m = M('gauze'); a = m.new('Attribute', attribute_name='rest').outputs['Vector']; t = m.new('TexImage', image=image(noise_img()), projection='BOX', projection_blend=.3); mp = m.new('Mapping'); mp.inputs['Scale'].default_value = (14,) * 3; m.l.new(a, mp.inputs[0]); m.l.new(mp.outputs[0], t.inputs[0]); sp = m.new('SeparateColor'); m.l.new(t.outputs[0], sp.inputs[0]); hh_ = m.new('Attribute', attribute_name='roll').outputs['Fac']; st = m.new('Attribute', attribute_name='stain').outputs['Fac']; wv = m.math('SINE', m.math('MULTIPLY', hh_, 6.283 * 6.5)); c = m.mix(m.rng(sp.outputs[1], .3, .7), C('#d8cfbd'), C('#a89c88')); c = m.mix(m.rng(wv, .55, 1, 0, .55), c, C('#6a5f50')); c = m.mix(m.rng(m.math('ADD', st, m.math('MULTIPLY', m.math('SUBTRACT', sp.outputs[0], .5), .5)), .35, .7), c, C('#4a1a14')); m.l.new(c, m.b.inputs['Base Color']); m.set(Roughness=.95); bp = m.new('Bump', i_Strength=.8, i_Distance=.0016); m.l.new(m.math('ADD', wv, m.math('MULTIPLY', sp.outputs[1], .8)), bp.inputs['Height']); m.l.new(bp.outputs[0], m.b.inputs['Normal'])
            g = mesh('gauze', v[:, :3], F, m.m); g.parent = s.root; so = g.modifiers.new('t', 'SOLIDIFY'); so.thickness = .0022; so.offset = -1; sd = g.modifiers.new('s', 'SUBSURF'); sd.levels = sd.render_levels = 1; ql = q[us]; attr(g, 'roll', (ql[:, 1] + ql[:, 0] * .28 * (1 if side == 'R' else -1)) / .11); attr(g, 'stain', np.exp(-(np.linalg.norm((ql - [0, .035, .015]) * [1, 1, .6], axis=1) / .021) ** 2)); h.parts.append(['gauze', g, v, p[3][us], p[4][us], us]); s.wrap = g
        if sick:   # bite on the back of the hand, black veins that spread from it
            o = p[1]; bt = np.array([.002, .040, .016]); d = np.linalg.norm(q - bt, axis=1); attr(o, 'dist', d); src = glob.glob(f'{AS}/skins/young_caucasian_male/*.png')[0]; z = zskin(src, 'arm', .9, 1.35, 7); m = o.data.materials[0]; N = m.node_tree; L_ = N.links; bs = N.nodes['Principled BSDF']; ol = bs.inputs['Base Color'].links[0].from_socket; new = lambda t: N.nodes.new('ShaderNode' + t); uv = new('UVMap'); uv.uv_map = 'uv'; t = new('TexImage'); t.image = image(z, False); L_.new(uv.outputs[0], t.inputs[0]); a = new('Attribute'); a.attribute_name = 'dist'; s.sick = new('Value'); nn = new('TexImage'); nn.image = image(noise_img()); mp = new('Mapping'); mp.inputs['Scale'].default_value = (6, 6, 6); L_.new(uv.outputs[0], mp.inputs[0]); L_.new(mp.outputs[0], nn.inputs[0]); ad = new('Math'); ad.operation = 'MULTIPLY_ADD'; L_.new(nn.outputs[0], ad.inputs[0]); ad.inputs[1].default_value = .10; L_.new(a.outputs['Fac'], ad.inputs[2]); su = new('Math'); su.operation = 'SUBTRACT'; L_.new(s.sick.outputs[0], su.inputs[0]); L_.new(ad.outputs[0], su.inputs[1]); mr = new('MapRange'); mr.inputs[1].default_value = -.02; mr.inputs[2].default_value = .035; L_.new(su.outputs[0], mr.inputs[0]); mx = new('Mix'); mx.data_type = 'RGBA'; L_.new(mr.outputs[0], mx.inputs[0]); L_.new(ol, mx.inputs[6]); L_.new(t.outputs[0], mx.inputs[7]); L_.new(mx.outputs[2], bs.inputs['Base Color']); s.sick.outputs[0].default_value = -1; s.teeth = []; tm = plain('bite', '#2a0a0c', .35, coat=.3); rm = plain('biter', '#6a2a2e', .6)
            for i in range(14): an = (-.95 + 1.9 * (i % 7) / 6) + (0 if i < 7 else np.pi); s.teeth.append((ball(1, tm, seg=10), bt + [.0175 * math.sin(an), .0135 * math.cos(an) * (1 if i < 7 else 1), 0], an))
        s.p = p
    def set(s, loc, fwd, up, curl=(.35,) * 4, thumb=.3, bend=0., side=0., spread=0., scale=1.):   # bend > 0 folds the hand down, side turns it left/right at the wrist
        h, sd = s.h, s.side; R = h.fingers(sd, curl, thumb, spread); z = s.F0[:3, 2]; R[f'wrist.{sd}'] = rot(s.x, -bend) @ rot(z, side); h.pose({'rot': R}); s.G = h.G; Fn = h.G[h.J[f'wrist.{sd}']] @ s.F0; f = unit(fwd); u = np.asarray(up, float); x = unit(np.cross(f, u)); u = np.cross(x, f); T_ = np.eye(4); T_[:3, :3] = np.stack([x, f, u], 1) * scale; T_[:3, 3] = loc; from mathutils import Matrix; s.root.matrix_world = Matrix((T_ @ np.linalg.inv(Fn)).tolist()); s.M = T_ @ np.linalg.inv(Fn)
        if getattr(s, 'teeth', None):
            for o, p, an in s.teeth: i = int(np.argmin(np.linalg.norm(s.local - p - [0, 0, 0], axis=1) + 9 * (s.local[:, 2] < 0))); g = np.einsum('k,kij->ij', s.p[4][i], s.G[s.p[3][i]]); q = s.F0 @ np.array([p[0], p[1], s.local[i, 2] + .0004, 1.]); o.location = Vector((s.M @ g @ q)[:3]); o.scale = (.0026, .0017, .0010); o.rotation_euler = s.root.matrix_world.to_euler()
    def show(s, on, wrap=True):
        for c in s.root.children_recursive: c.hide_render = not on or (c == s.wrap and not wrap)
        for o, _, _ in getattr(s, 'teeth', []): o.hide_render = not on or bool(wrap and s.wrap)
    def tip(s, f=2): b = s.h.at(f'finger{f}-3.{s.side}', True); return Vector((s.M @ np.r_[b, 1.])[:3])
