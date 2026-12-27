"""Real physics for real-looking people: MuJoCo throws a jointed body down any ground, Blender wears the result.
R = Rag(human); R.run(ground, rocks, ...) -> R.T[frame][part] 4x4, R.hits [(t, force, part, xyz)]; R.wear(human, frame) poses the skin."""
import os, sys; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, '../pov-3d'))
from home3d import *
import mujoco
# part: (parent, joint bone, end bone, radius, mass, bend range in degrees, first bones it carries)
PARTS = {'hips': (None, 'spine05', None, .115, 14, 0), 'chest': ('hips', 'spine03', 'neck01', .125, 22, 32), 'head': ('chest', 'neck02', 'head', .088, 5, 48)}
for q in 'LR': PARTS.update({f'uarm{q}': ('chest', f'upperarm01.{q}', f'lowerarm01.{q}', .045, 2.4, 95), f'larm{q}': (f'uarm{q}', f'lowerarm01.{q}', f'wrist.{q}', .038, 1.6, 75), f'hand{q}': (f'larm{q}', f'wrist.{q}', f'finger3-1.{q}', .034, .6, 40), f'uleg{q}': ('hips', f'upperleg01.{q}', f'lowerleg01.{q}', .072, 8, 80), f'lleg{q}': (f'uleg{q}', f'lowerleg01.{q}', f'foot.{q}', .052, 4, 68), f'foot{q}': (f'lleg{q}', f'foot.{q}', f'toe1-1.{q}', .042, 1.2, 28)})
START = {v[1]: k for k, v in PARTS.items()}
class Rag:
    def __init__(s, h):
        b = base(); s.h = h; P = {k: h.head[h.J[v[1]]] for k, v in PARTS.items()}; s.P0 = P; s.names = list(PARTS); own = []
        for i, k in enumerate(b.names): own.append(START.get(k) or (own[b.par[i]] if b.par[i] >= 0 else 'hips'))
        s.own = np.array([s.names.index(o) for o in own])
    def xml(s, hf, rocks, kids=None):
        d = {k: [] for k in PARTS}; [d[v[0]].append(k) for k, v in PARTS.items() if v[0]]; h = s.h; f3 = lambda v: ' '.join(f'{x:.4f}' for x in v)
        def body(k, off):
            p, jb, eb, r, m, rng = PARTS[k]; q = s.P0[k]; o = f'<body name="{k}" pos="{f3(q - off)}">'; o += '<freejoint/>' if p is None else f'<joint name="j{k}" type="ball" range="0 {rng}" limited="true" damping="{.06 * m + .25:.3f}" stiffness="{.25 * m:.2f}" armature=".01"/>'
            if k == 'hips': a, b_ = [h.head[h.J[f'upperleg01.{x}']] - q for x in 'LR']; o += f'<geom name="g{k}" type="capsule" fromto="{f3(a * .7)} {f3(b_ * .7)}" size="{r}" mass="{m}"/>'
            elif k == 'chest': a, b_ = [h.head[h.J[f'upperarm01.{x}']] - q for x in 'LR']; o += f'<geom name="g{k}" type="capsule" fromto="{f3(a * .62 - [0, 0, .06])} {f3(b_ * .62 - [0, 0, .06])}" size="{r}" mass="{m * .6}"/><geom type="capsule" fromto="0 0 0 {f3((h.head[h.J["neck01"]] - q) * .7)}" size="{r}" mass="{m * .4}"/>'
            elif k == 'head': e = h.tail[h.J['head']] - q; o += f'<geom name="g{k}" type="capsule" fromto="{f3(e * .45)} {f3(e * .72)}" size="{r}" mass="{m}"/>'
            else: e = h.head[h.J[eb]] - q; o += f'<geom name="g{k}" type="capsule" fromto="0 0 0 {f3(e * (1.6 if k[:4] == "hand" else 1))}" size="{r}" mass="{m}"/>'
            return o + ''.join(body(c, q) for c in d[k]) + '</body>'
        g = ''.join(f'<geom name="r{i}" type="{t}" pos="{f3(p)}" size="{f3(np.atleast_1d(z))}" euler="{f3(e)}" friction="{fr} .005 .001" class="s"/>' for i, (t, p, z, e, fr) in enumerate(rocks)); X, Y, Z = hf
        return f'<mujoco><compiler angle="degree" autolimits="true"/><option timestep="0.002" integrator="implicitfast" cone="elliptic"/><size memory="80M"/><default><geom friction=".10 .005 .001" solref=".006 .55" condim="3"/><default class="s"><geom contype="1" conaffinity="1"/></default></default><asset><hfield name="h" nrow="{Z.shape[0]}" ncol="{Z.shape[1]}" size="{X} {Y} {Z.max() - Z.min():.4f} 2"/></asset><worldbody><geom name="ground" type="hfield" hfield="h" pos="0 {Y} {Z.min():.4f}" friction=".10 .005 .001"/>{g}{body("hips", np.zeros(3))}</worldbody></mujoco>'
    def run(s, hf, rocks, at, vel, spin, T=9., fps=24, pose=None, seed=0):
        m = mujoco.MjModel.from_xml_string(s.xml(hf, rocks)); Z = hf[2]; m.hfield_data[:] = ((Z - Z.min()) / (Z.max() - Z.min())).astype(np.float32).ravel(); d = mujoco.MjData(m); d.qpos[:3] = at; r = np.random.default_rng(seed); ax = unit(r.normal(size=3)); an = r.uniform(0, 3); d.qpos[3:7] = np.r_[math.cos(an / 2), ax * math.sin(an / 2)]; d.qvel[:3] = vel; d.qvel[3:6] = spin; ids = [mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, k) for k in s.names]; s.T, s.hits, s.v = [], [], []; F = np.zeros(6); n = round(1 / fps / m.opt.timestep / .9999); sub = 1 / fps / m.opt.timestep; acc = 0.; last = -1
        for f in range(int(T * fps)):
            M4 = np.tile(np.eye(4), (len(ids), 1, 1)); M4[:, :3, :3] = d.xmat[ids].reshape(-1, 3, 3); M4[:, :3, 3] = d.xpos[ids]; s.T.append(M4); s.v.append(np.linalg.norm(d.qvel[:3])); acc += sub; k = int(acc); acc -= k
            for _ in range(k):
                mujoco.mj_step(m, d); tot = 0; wh = None
                for c in range(d.ncon):
                    mujoco.mj_contactForce(m, d, c, F)
                    if F[0] > tot: g1, g2 = d.contact[c].geom1, d.contact[c].geom2; tot = F[0]; wh = (m.body(m.geom_bodyid[max(g1, g2)]).name, d.contact[c].pos.copy())
                if tot > 2500 and d.time - last > .16: s.hits.append((d.time, tot, *wh)); last = d.time
        s.T = np.array(s.T); return s
    def wear(s, f, extra=None):   # put the skin on frame f (fractions are fine: motion blur); extra = {bone: 3x3} e.g. fingers, jaw
        i = min(int(f), len(s.T) - 1); j = min(i + 1, len(s.T) - 1); k = f - int(f); T = s.T[i] * (1 - k) + s.T[j] * k; u, _, v = np.linalg.svd(T[:, :3, :3]); T[:, :3, :3] = u @ v; Q = T.copy()
        for n, a in enumerate(s.names): Q[n, :3, 3] = T[n, :3, 3] - T[n, :3, :3] @ s.P0[a]
        G = Q[s.own]; b = base(); s.h.G = G
        if extra:
            G = G.copy(); L = [np.eye(4)] * len(b.names)
            for i, n in enumerate(b.names):
                a = L[b.par[i]] if b.par[i] >= 0 else np.eye(4)
                if n in extra: R = np.eye(4); R[:3, :3] = extra[n]; hd = s.h.head[i]; R[:3, 3] = hd - extra[n] @ hd; a = a @ R
                L[i] = a
            G = np.einsum('nij,njk->nik', G, np.array(L)); s.h.G = G
        for q in s.h.parts: _, o, v, nb, w, _ = q; move(o, np.einsum('vk,vkij,vj->vi', w, G[nb], v)[:, :3])
