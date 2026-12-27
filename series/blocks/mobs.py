"""Box mobs drawn pixel by pixel, and the physics that throws them down the course (MuJoCo)."""
from blocks3d import *
import mujoco
from mathutils import Matrix
P_ = {'#': '#2a1c1c', 'w': '#ffffff', 'k': '#141014', 'n': '#c96a72', 'd': '#8a3a44', 'p': '#f3a8a6', 'g': '#5f9a4a', 'v': '#d06af0', 'V': '#f4b8ff', 'y': '#f0b429', 'o': '#d98a1c', 'r': '#c8281e', 's': '#3c3c40', 'l': '#a8d890', 'e': '#1c4a1c'}
def legs4(x, y, z, w, d, h, f): return {f'leg{i}': ('body', (sx * x, sy * y, z), [((w, d, h), (-w / 2, -d / 2, -h), f(i))]) for i, (sx, sy) in enumerate(((1, -1), (-1, -1), (1, 1), (-1, 1)))}
def spec(kind):   # part: (parent, joint in pixels, [(size w d h, corner from the joint, faces)])
    if kind == 'pig':
        c = ['#f0a5a2', '#eb9a98', '#f5b2ae', '#e58f8e']; hf = lambda i: six(4, 4, 6, c, 20 + i, front=(['.dd.', '.dd.'], 0, 4, {'d': '#b8626a'}))
        return {'body': (None, (0, 0, 10), [((10, 16, 8), (-5, -8, -4), six(10, 16, 8, c, 1))]), 'head': ('body', (0, -7, 12), [((8, 8, 8), (-4, -7, -4), six(8, 8, 8, c, 2, front=(['kw....wk', 'kw....wk'], 0, 3, P_))), ((4, 1, 3), (-2, -8, -3), six(4, 1, 3, ['#f5b8b2', '#efaca8'], 3, front=(['d..d', 'd..d'], 0, 1, P_)))]), **legs4(3, 5.5, 6, 4, 4, 6, hf)}, 1.25
    if kind == 'skeleton':
        c = ['#d4d4d0', '#c6c6c2', '#e0e0dc', '#b8b8b4']; rib = np.concatenate([noisy(12, 8, c, 7), np.full((12, 8, 1), 255.)], 2); rib[1:9:2, 0:8, 3] = 0; rib[1:9, 3:5, 3] = 255; rib[9:, [0, 1, 6, 7], 3] = 0; rib[1:9:2, 0, 3] = 255; rib[1:9:2, 7, 3] = 255; b = six(8, 4, 12, c, 8); b['front'], b['back'] = rib, rib.copy(); sd = np.concatenate([noisy(12, 4, c, 9), np.full((12, 4, 1), 255.)], 2); sd[2:9:2, 1:3, 3] = 0; sd[9:, :, 3] = 0; b['left'], b['right'] = sd, sd.copy(); face = (['.kk..kk.', '.kk..kk.', '...kk...', '.kskskk.'], 0, 3, P_); l = lambda i: six(2, 2, 12, c, 30 + i)
        return {'body': (None, (0, 0, 17), [((8, 4, 12), (-4, -2, -5), b)]), 'head': ('body', (0, 0, 24), [((8, 8, 8), (-4, -4, 0), six(8, 8, 8, c, 6, front=face))]), 'armR': ('body', (-5, 0, 23), [((2, 2, 12), (-1, -1, -11), l(1))]), 'armL': ('body', (5, 0, 23), [((2, 2, 12), (-1, -1, -11), l(2))]), 'legR': ('body', (-2, 0, 12), [((2, 2, 12), (-1, -1, -12), l(3))]), 'legL': ('body', (2, 0, 12), [((2, 2, 12), (-1, -1, -12), l(4))])}, 1.05
    if kind == 'zombie':   # our own: grey-violet skin, torn brown coat, one lit eye
        c = ['#8d9a86', '#7f8c79', '#9ba893', '#737f70']; co = ['#6a4a34', '#5d402c', '#76543c', '#503626']; pa = ['#3c4258', '#343a4e', '#454c64']; q = {'k': '#191418', 'y': '#ffe24a', 'r': '#8e1f1c', 'w': '#ded6c0', 'h': '#3a2c24', 's': '#8d9a86', 't': '#5a3f8a'}
        face = (['hhhhhhhh', 'h.hh.hhh', '........', '.kk..kk.', '.ky..yk.', '...kk...', '.kwkwkk.', '..rrrr..'], 0, 0, q); bd = six(8, 4, 12, co, 41, front=(['...tt...', '...tt...', 'k..tt..k', '...tt...', '..s.t...', '..ss....', '...s..k.', '........', 'kkkkkkkk', '.....ss.', '......s.', '........'], 0, 0, q))
        arm = lambda i: six(3, 4, 12, co, 44 + i, **{f: ([('.s.' if j == 5 else 'sss' if j > 7 else 's.s' if j == 7 else '...') + ('s' if j > 7 else '.') for j in range(12)] if f in ('left', 'right') else [('.s.' if j == 5 else 'sss' if j > 7 else '...') for j in range(12)], 0, 0, q) for f in ('front', 'back', 'left', 'right')})
        leg = lambda i: six(4, 4, 12, pa, 48 + i, front=(['....', '....', '....', '....', '.ss.' if i else '....', '..s.' if i else '....', '....', '....', '....', 'kkkk', 'kkkk', 'kkkk'], 0, 0, q))
        return {'body': (None, (0, 0, 17), [((8, 4, 12), (-4, -2, -5), bd)]), 'head': ('body', (0, 0, 24), [((8, 8, 8), (-4, -4, 0), six(8, 8, 8, c, 42, front=face, top=(['hhhhhhhh'] * 8, 0, 0, q), back=(['hhhhhhhh', 'hhhhhhhh', 'hh.hhhh.'], 0, 0, q), left=(['hhhhhhhh', 'hhh.hhh.'], 0, 0, q), right=(['hhhhhhhh', '.hhh.hhh'], 0, 0, q)))]), 'armR': ('body', (-5.5, 0, 23), [((3, 4, 12), (-1.5, -2, -11), arm(1))]), 'armL': ('body', (5.5, 0, 23), [((3, 4, 12), (-1.5, -2, -11), arm(2))]), 'legR': ('body', (-2, 0, 12), [((4, 4, 12), (-2, -2, -12), leg(0))]), 'legL': ('body', (2, 0, 12), [((4, 4, 12), (-2, -2, -12), leg(1))])}, 1.05
    if kind == 'pumpkin':   # scarecrow: carved glowing head, plaid shirt, straw hands
        c = ['#e07c1c', '#d67216', '#ea8a28']; q = {'y': '#ffe680', 'o': '#ffb030', 'g': '#4c7a2c', 'b': '#5a3a20', 'n': '#2c4a8a', 'l': '#6a8ad0', 's': '#e2c05a', 'd': '#b85c10'}; sh = ['#3a5aa0', '#34529a', '#4264ac']; st = ['#e2c05a', '#d2ae48', '#eccd70']
        pl = ['nn.ll.nn', '..n..n..', 'nnnnnnnn', '..n..n..', 'llnllnll', '..n..n..', 'nnnnnnnn', '..n..n..', 'bbbyybbb', '..n..n..', 'nnnnnnnn', 's.s.ss.s']; f9 = (['d..d..d..', '.........', '.yy...yy.', '.yyy.yyy.', '....y....', 'y.......y', 'yyoyyyoyy', '.yyy.yyy.', '..d...d..'], 0, 0, q)
        arm = lambda i: six(3, 3, 12, sh, 55 + i, **{f: ([('nnn' if j % 4 == 2 else 'sss' if j > 8 else '.l.') for j in range(12)], 0, 0, q) for f in ('front', 'back', 'left', 'right')}); leg = lambda i: six(3, 3, 12, ['#7a5a38', '#6e5030', '#866442'], 58 + i, **{f: ([('sss' if j > 9 else '...') for j in range(12)], 0, 0, q) for f in ('front', 'back', 'left', 'right')})
        return {'body': (None, (0, 0, 17), [((8, 4, 12), (-4, -2, -5), six(8, 4, 12, sh, 52, front=(pl, 0, 0, q), back=(pl, 0, 0, q)))]), 'head': ('body', (0, 0, 24), [((9, 9, 9), (-4.5, -4.5, 0), six(9, 9, 9, c, 53, front=f9, **{k: (['d..d..d..'] * 9, 0, 0, q) for k in ('back', 'left', 'right', 'top')})), ((2, 2, 3), (-1, -1, 9), six(2, 2, 3, ['#4c7a2c', '#5a8a34'], 54))]), 'armR': ('body', (-5.5, 0, 23), [((3, 3, 12), (-1.5, -1.5, -11), arm(1))]), 'armL': ('body', (5.5, 0, 23), [((3, 3, 12), (-1.5, -1.5, -11), arm(2))]), 'legR': ('body', (-2, 0, 12), [((3, 3, 12), (-1.5, -1.5, -12), leg(1))]), 'legL': ('body', (2, 0, 12), [((3, 3, 12), (-1.5, -1.5, -12), leg(2))])}, 1.02
    if kind == 'chicken':
        c = ['#f6f6f2', '#ececE6'.lower(), '#ffffff', '#e2e2dc']; y = ['#e8a82a', '#dc9c22']; lf = lambda i: six(1, 1, 5, y, 80 + i)
        return {'body': (None, (0, 0, 8), [((6, 8, 6), (-3, -4, -3), six(6, 8, 6, c, 71))]), 'head': ('body', (0, -4, 9), [((4, 3, 6), (-2, -2, 0), six(4, 3, 6, c, 72, front=(['k..k'], 0, 1, P_), left=(['.k.'], 0, 1, P_), right=(['.k.'], 0, 1, P_))), ((4, 2, 2), (-2, -4, 2), six(4, 2, 2, y, 73)), ((2, 2, 2), (-1, -3, 0), six(2, 2, 2, ['#c8281e', '#b82018'], 74))]), 'wingR': ('body', (-3, 0, 11), [((1, 6, 4), (-1, -3, -4), six(1, 6, 4, c, 75))]), 'wingL': ('body', (3, 0, 11), [((1, 6, 4), (0, -3, -4), six(1, 6, 4, c, 76))]), 'legR': ('body', (-1.5, 1, 5), [((1, 1, 5), (-.5, -.5, -5), lf(0)), ((3, 3, .4), (-1.5, -2.5, -5), {k: np.tile(hx('#dc9c22'), (max(1, int(np.ceil(a))), max(1, int(np.ceil(b))), 1)) for k, (a, b) in {'top': (3, 3), 'bottom': (3, 3), 'left': (1, 3), 'right': (1, 3), 'front': (1, 3), 'back': (1, 3)}.items()})]), 'legL': ('body', (1.5, 1, 5), [((1, 1, 5), (-.5, -.5, -5), lf(1))])}, 1.5
    if kind == 'slime':
        c = ['#5cb848', '#52aa40', '#6cc858', '#48983a']; f = (['.ee..ee.', '.ee..ee.', '........', '...e....'], 0, 2, {'e': '#1c4a1c'}); a = {k: np.concatenate([v, np.full(v.shape[:2] + (1,), 255.)], 2) for k, v in six(8, 8, 8, ['#86dc6c', '#7ad060', '#94e67c'], 90).items()}
        return {'body': (None, (0, 0, 4), [((6, 6, 6), (-3, -3, -3), six(6, 6, 6, c, 91, front=(['ee..ee', 'ee..ee', '......', '..e...'], 0, 1, P_)))])}, 3.
class Mob:
    def __init__(s, kind, tag='', size=1.):
        s.kind = kind; s.sp, k = spec(kind); k *= size; s.S = S = k / 16; s.names = list(s.sp); s.J = {n: np.array(v[1], float) * S for n, v in s.sp.items()}; s.obj, s.mats, s.box = {}, [], {}
        for n, (p, j, bx) in s.sp.items():
            L = []
            for i, (z, off, fc) in enumerate(bx):
                z2 = tuple(max(1, int(round(q))) for q in z); 
                if z2 != tuple(z): fc = {k_: v for k_, v in fc.items()}
                o, m = boxmesh(f'{kind}{tag}_{n}{i}', *z2, off, fc, S); s.mats.append(m); L.append(o)
            s.obj[n] = L; z, off, _ = bx[0]; s.box[n] = (np.array(z, float) * S / 2, (np.array(off) + np.array(z) / 2) * S)
        if kind == 'slime':
            g = plain('goo', '#7ee060', .12, alpha=.42, coat=.5); o = rbox((8 * S,) * 3, g, bev=.001); s.obj['body'].append(o)
    def show(s, on): [setattr(o, 'hide_render', not on) for L in s.obj.values() for o in L]
    def flash(s, k, col=(1, .03, .02, 1)): [(setattr(m.fl.outputs[0], 'default_value', k), setattr(m.fc.outputs[0], 'default_value', col)) for m in s.mats]
    def put(s, T, scale=1.):   # T: {part: 4x4} joint frames
        for n, L in s.obj.items():
            M4 = np.array(T[n]); M4[:3, :3] = M4[:3, :3] * scale
            for o in L: o.matrix_world = Matrix(M4.tolist())
    def rest(s, at=(0, 0, 0), yaw=0., sw=0.):   # standing; sw swings the legs
        c, q = math.cos(yaw), math.sin(yaw); R = np.array([[c, -q, 0], [q, c, 0], [0, 0, 1]]); T = {}
        for i, n in enumerate(s.names): M4 = np.eye(4); M4[:3, :3] = R; M4[:3, 3] = np.array(at) + R @ s.J[n]; T[n] = M4
        return T
class Fall:
    def __init__(s, mob, H, OX, soft, mush, tnts, extra=()): s.m, s.H, s.OX, s.soft, s.mush, s.tnts, s.extra = mob, H, OX, soft, mush, tnts, extra
    def xml(s, X=11, Y1=100):
        f3 = lambda v: ' '.join(f'{x:.4f}' for x in v); H = s.H; g = []; s.g = {}
        for x in range(-X, X + 1):
            for y in range(0, Y1):
                h = H[x + s.OX, y]; h = 5 if 66 <= y <= 76 else 6 if 78 <= y else h; lo = min(H[max(0, x + s.OX - 1):x + s.OX + 2, max(0, y - 1):y + 2].min(), h) - 1.5
                if 66 <= y <= 76 and abs(y - 71) <= 4.5: continue
                g.append(f'<geom type="box" pos="{x + .5} {y + .5} {(h + lo) / 2}" size=".5 .5 {(h - lo) / 2}"/>')
        def add(k, x, y, z, i): n = f'{k}_{i}'; s.g[n] = (k, x, y, z); g.append(f'<geom name="{n}" type="box" pos="{x + .5} {y + .5} {z + .5}" size=".5 .5 .5"/>')
        for i, (x, y, z, k) in enumerate(s.soft): add(k, x, y, z, i)
        for i, (x, y, z) in enumerate(s.tnts): add('tnt', x, y, z, i)
        for i, (x, y, z, R) in enumerate(s.mush): g.append(f'<geom name="mush_{i}" type="box" pos="{x + .5} {y + .5} {z}" size="{R + .3} {R + .3} .98"/>'); s.g[f'mush_{i}'] = ('mush', x, y, z)
        m = s.m; kids = {n: [k for k, v in m.sp.items() if v[0] == n] for n in m.names}
        def body(n, off):
            hs, c = m.box[n]; v = 8 * np.prod(hs); d = max(.6, v * 90); root = m.sp[n][0] is None; o = f'<body name="{n}" pos="{f3(m.J[n] - off)}">' + ('<freejoint/>' if root else f'<joint type="ball" range="0 75" damping="{.05 * d:.3f}" stiffness="{.10 * d:.3f}" armature=".004"/>') + f'<geom name="b_{n}" type="box" size="{f3(hs)}" pos="{f3(c)}" mass="{d:.2f}" friction=".12 .004 .0005"/>'; return o + ''.join(body(k, m.J[n]) for k in kids[n]) + '</body>'
        return f'<mujoco><compiler angle="degree" autolimits="true"/><option timestep="0.002" gravity="0 0 -13"/><size memory="120M"/><default><geom friction=".12 .004 .0005" solref=".008 .45" condim="3"/></default><worldbody>{"".join(g)}{body("body", np.zeros(3))}</worldbody></mujoco>'
    def build(s): s.M = mujoco.MjModel.from_xml_string(s.xml()); s.ct = s.M.geom_contype.copy(); s.ca = s.M.geom_conaffinity.copy(); s.gn = [s.M.geom(i).name for i in range(s.M.ngeom)]; s.mine = np.array([n.startswith('b_') for n in s.gn]); return s
    def run(s, at, vel, spin, seed=0, T=12., pushes=(), boom=12., glide=0., fwd=5.2, fps=60, g=13., gone=()):   # glide: a flapping chicken falls slowly and drifts forward
        M_, d = s.M, mujoco.MjData(s.M); M_.geom_contype[:] = s.ct; M_.geom_conaffinity[:] = s.ca; d.qpos[:3] = np.array(at) + s.m.J['body']; r = np.random.default_rng(seed); a = r.uniform(-.5, .5); d.qpos[3:7] = [math.cos(a / 2), 0, 0, math.sin(a / 2)]; d.qvel[:3] = vel; d.qvel[3:6] = spin; ids = [M_.body(n).id for n in s.m.names]; F = np.zeros(6); s.T, s.ev = [], []; last, lb, dead = -1, {}, None; W = float(M_.body_mass.sum()); acc = 0.; pushes = list(pushes)
        M_.opt.gravity[2] = -g
        for n in gone: M_.geom_contype[M_.geom(n).id] = M_.geom_conaffinity[M_.geom(n).id] = 0
        for f in range(int(T * fps)):
            M4 = np.tile(np.eye(4), (len(ids), 1, 1)); M4[:, :3, :3] = d.xmat[ids].reshape(-1, 3, 3) if f else np.eye(3); M4[:, :3, 3] = d.xpos[ids]; s.T.append(M4); acc += 1 / fps / .002; k = int(acc); acc -= k
            for _ in range(k):
                mujoco.mj_step(M_, d); p = d.qpos[:3]; big = 0; wh = None
                if not np.isfinite(d.qpos).all() or abs(d.qpos[:3]).max() > 300: s.T, s.ev = np.zeros((1, len(ids), 4, 4)), []; return s
                if glide and dead is None: d.qvel[2] = max(d.qvel[2], -glide); d.qvel[1] += (fwd - d.qvel[1]) * .004; d.qvel[0] -= p[0] * .002; d.qvel[3:6] *= .97
                while pushes and d.time > pushes[0][0]: d.qvel[:3] += pushes[0][1]; pushes.pop(0)
                for c in range(d.ncon):
                    g1, g2 = d.contact[c].geom1, d.contact[c].geom2; w = g1 if not s.mine[g1] else g2
                    if s.mine[g1] and s.mine[g2]: continue
                    n = s.gn[w]; mujoco.mj_contactForce(M_, d, c, F)
                    if n and M_.geom_contype[w]:
                        kd, x, y, z = s.g[n]
                        if kd == 'mush':
                            if d.time - lb.get(n, -9) > .35 and d.qvel[2] < 3: d.qvel[2] = r.uniform(7.5, 10); d.qvel[1] = max(d.qvel[1], 0) * .6 + r.uniform(3.5, 6); d.qvel[0] = d.qvel[0] * .5 - p[0] * .25; lb[n] = d.time; s.ev.append((d.time, 'boing', x, y, z, F[0]))
                        elif kd == 'tnt':
                            s.ev.append((d.time, 'boom', x, y, z, F[0])); v = p - np.array([x + .5, y - .6, z - .6]); v /= np.linalg.norm(v); d.qvel[:3] = d.qvel[:3] * .2 + v * boom + [-p[0] * .3, boom * .35, boom * .55]; d.qvel[3:6] = r.normal(size=3) * 9
                            for i, q in enumerate(s.gn):
                                if q.startswith('tnt') and np.linalg.norm(np.array(s.g[q][1:]) - [x, y, z]) < 2.3: M_.geom_contype[i] = M_.geom_conaffinity[i] = 0; q != n and s.ev.append((d.time + .08, 'boom', *s.g[q][1:], 0))
                        elif F[0] > 1.2 * W or kd == 'cactus': M_.geom_contype[w] = M_.geom_conaffinity[w] = 0; s.ev.append((d.time, kd, x, y, z, F[0]))
                    if F[0] > big: big = F[0]; wh = d.contact[c].pos.copy()
                if big > 60 * W and d.time - last > .22: s.ev.append((d.time, 'hit', *wh, big / W)); last = d.time
                if dead is None and 66 <= p[1] <= 77 and p[2] < 5.4: dead = d.time; s.ev.append((d.time, 'lava', *p, 0))
                if dead is not None: d.qvel[:] *= .90; d.qvel[2] = max(d.qvel[2], -1.1)
            if dead is not None and d.time > dead + 1.6: break
            if f > 90 and dead is None and np.linalg.norm(s.T[-1][0, :3, 3] - s.T[-60][0, :3, 3]) < .12: break
        s.T = np.array(s.T); return s

def loose(F, T, f, parts, dur=5., fps=60, seed=0, kick=0., keep=None, gone=(), g=13., aim=None):   # parts come off at frame f: every one becomes its own flying box. T: frames x parts x 4 x 4
    m = F.m; f = max(1, min(f, len(T) - 1)); x0 = F.xml(); x0 = x0[:x0.index('<body name=')]; b = ''; r = np.random.default_rng(seed); ix = [m.names.index(p) for p in parts]
    for p in parts: hs, c = m.box[p]; b += f'<body name="{p}"><freejoint/><geom name="b_{p}" type="box" size="{" ".join("%.4f" % v for v in hs)}" pos="{" ".join("%.4f" % v for v in c)}" density="90" friction=".7 .03 .03" condim="6" contype="0" conaffinity="1" priority="1" solref=".01 .7"/></body>'
    M_ = mujoco.MjModel.from_xml_string(x0 + b + '</worldbody></mujoco>'); M_.opt.gravity[2] = -g; d = mujoco.MjData(M_); from scipy.spatial.transform import Rotation as Ro
    for n in gone: k = M_.geom(n).id; M_.geom_contype[k] = M_.geom_conaffinity[k] = 0
    for i, j in enumerate(ix): a = i * 7; b_ = i * 6; A0, A1 = T[f - 1][j], T[f][j]; d.qpos[a:a + 3] = A1[:3, 3]; q = Ro.from_matrix(A1[:3, :3]).as_quat(); d.qpos[a + 3:a + 7] = [q[3], *q[:3]]; d.qvel[b_:b_ + 3] = (A1[:3, 3] - A0[:3, 3]) * fps + r.normal(size=3) * kick; d.qvel[b_ + 3:b_ + 6] = np.clip(Ro.from_matrix(A0[:3, :3].T @ A1[:3, :3]).as_rotvec() * fps, -9, 9) + r.normal(size=3) * kick * 1.5
    if aim: i = parts.index(aim[0]); z = d.qpos[i * 7 + 2] - aim[3]; vz = max(d.qvel[i * 6 + 2], 2.); t = (vz + math.sqrt(max(.1, vz * vz + 2 * g * z))) / g; d.qvel[i * 6:i * 6 + 3] = [(aim[1] - d.qpos[i * 7]) / t, (aim[2] - d.qpos[i * 7 + 1]) / t, vz]
    ids = [M_.body(p).id for p in parts]; out, acc = [], 0.; lava = np.zeros(len(parts))
    for _ in range(int(dur * fps)):
        M4 = np.tile(np.eye(4), (len(ids), 1, 1)); mujoco.mj_kinematics(M_, d); M4[:, :3, :3] = d.xmat[ids].reshape(-1, 3, 3); M4[:, :3, 3] = d.xpos[ids]; out.append(M4); acc += 1 / fps / .002; k = int(acc); acc -= k
        for _ in range(k):
            mujoco.mj_step(M_, d)
            for i in range(len(ids)):
                p = d.qpos[i * 7:i * 7 + 3]
                if lava[i] or (66 <= p[1] <= 77 and p[2] < 5.3): lava[i] = lava[i] or d.time; d.qvel[i * 6:i * 6 + 6] *= .9; d.qvel[i * 6 + 2] = max(d.qvel[i * 6 + 2], -1.1)
    return np.array(out), lava
