"""The chosen falls -> build/runs.bin + runs.json (every piece of every mob, 60 poses a second), mob shapes + skins -> build/mobs.json"""
from cast import *
import base64, json
KS = ['pig', 'slime', 'zombie', 'pumpkin', 'chicken', 'skeleton']; from scipy.spatial.transform import Rotation as Ro
SID = {(x, y, z): i for i, (x, y, z, k) in enumerate([q for q in soft if q[3] != 'mush'] + [(*q, 'tnt') for q in tnts])}
buf, off = [], [0]
def piece(kind, part, T, t0=0., size=1.):   # T: frames x 4 x 4
    q = Ro.from_matrix(T[:, :3, :3]).as_quat(); [q.__setitem__(slice(i, None), q[i:] * (-1 if (q[i] * q[i - 1]).sum() < 0 else 1)) for i in range(1, len(q))]; a = np.concatenate([T[:, :3, 3], q], 1).astype(np.float32); buf.append(a.ravel()); d = {'mob': kind, 'part': part, 't0': round(t0, 4), 'n': len(a), 'o': off[0], 'size': size}; off[0] += a.size; return d
def hearts(ev, die, total=5, fixed={'cactus': 1, 'boom': 2}):   # hazards always hurt, the hardest knocks take the rest; the last heart goes at `die`
    H_ = []; [H_.append((e[0], fixed[e[1]])) for e in ev if e[1] in fixed and e[0] < die - .3 and not any(abs(e[0] - h[0]) < .8 for h in H_)]; left = total - 1 - sum(h[1] for h in H_)
    for e in sorted([e for e in ev if e[1] == 'hit' and .7 < e[0] < die - .5], key=lambda e: -e[5]):
        if left > 0 and all(abs(e[0] - h[0]) > .75 for h in H_): H_.append((e[0], 1)); left -= 1
    H_.append((die, 1 + max(0, left))); return [[round(float(a), 3), b] for a, b in sorted(H_)]
evs = lambda ev: [[round(float(e[0]), 3), e[1], *[round(float(v), 2) for v in e[2:5]], SID.get((int(e[2]), int(e[3]), int(e[4])), -1) if e[1] not in ('hit', 'lava', 'boing') else -1, round(float(e[5]), 1)] for e in sorted(ev, key=lambda e: e[0])]
gone_at = lambda F, t: [n for n, q in F.g.items() if q[0] != 'mush' and any(tuple(map(int, e[2:5])) == tuple(q[1:]) and e[0] <= t for e in F.ev if e[1] in ('tnt', 'boom', 'cactus', 'leaf_snow', 'leaf_dark'))]
def make_fall(k): f = Fall(Mob(k), H, OX, soft, mush, tnts).build(); return f
runs = {}
def base(F, k, end): n = int(end * 60); return [piece(k, p, F.T[:n, i]) for i, p in enumerate(F.m.names)]
def go(k):
    F = make_fall(k); nm = F.m.names
    if k == 'pig': fall(F, k, 77); cs = [e[0] for e in F.ev if e[1] == 'cactus']; die = cs[-1]; r = dict(pieces=base(F, k, die + .02), ev=[e for e in F.ev if e[0] <= die + .02], die=die, how='cactus')
    if k == 'slime':
        fall(F, k, 44); bo = [e[0] for e in F.ev if e[1] == 'boing'][0]; f = int(bo * 60) + 9; P0, V0 = F.T[f, 0, :3, 3], (F.T[f, 0, :3, 3] - F.T[f - 1, 0, :3, 3]) * 60; r = dict(pieces=base(F, k, f / 60), ev=[e for e in F.ev if e[0] <= f / 60], split=f / 60); die = 0
        for i, (dx, dy, dz, sd) in enumerate(((-2.6, -1.2, 1, 1), (2.6, .2, 2.5, 5), (0, 1.8, 4, 9))):
            G = Fall(Mob('slime', f'_{i}', .5), H, OX, soft, mush, tnts).build(); best = None
            for s2 in range(40):
                G.run(P0 - [0, 0, .4], V0 * [.4, .8, 1] + [dx, dy, dz], (-4, dx, 0), sd * 100 + s2, 7., gone=gone_at(F, f / 60)); l = [e[0] for e in G.ev if e[1] == 'lava']; bm = any(e[1] == 'boom' for e in G.ev)
                if l and not bm and (best is None or l[0] < best[0]): best = (l[0], G.T.copy(), list(G.ev))
                if best and s2 > 12: break
            assert best, i; r['pieces'].append(piece('slime', 'body', best[1][:int((best[0] + 1.5) * 60), 0], f / 60, .5)); r['ev'] += [(e[0] + f / 60, *e[1:]) for e in best[2]]; die = max(die, f / 60 + best[0])
        r.update(die=die, how='lava')
    if k == 'zombie':
        fall(F, k, 17); ca = [e[0] for e in F.ev if e[1] == 'cactus'][0]; bm = [e[0] for e in F.ev if e[1] == 'boom'][0]; fa, fb = int(ca * 60) + 1, int(bm * 60) + 3; g1 = gone_at(F, ca); A, _ = loose(F, F.T, fa, ['armR'], 3.5, seed=3, kick=2.5, gone=g1); r = dict(pieces=[piece(k, p, F.T[:fa if p == 'armR' else fb, i]) for i, p in enumerate(nm)] + [piece(k, 'armR', A[:, 0], fa / 60)], ev=[e for e in F.ev if e[0] <= fb / 60 + .2], die=bm, how='boom', arm=fa / 60); ps = [p for p in nm if p != 'armR']; L, lv = loose(F, F.T, fb, ps, 4., seed=2, kick=3.2, gone=gone_at(F, bm + .2)); r['pieces'] += [piece(k, p, L[:, i], fb / 60) for i, p in enumerate(ps)]; r['ev'] += [(fb / 60 + v, 'plop', *L[min(len(L) - 1, int(v * 60)), i, :3, 3], 0) for i, v in enumerate(lv) if v]
    if k == 'pumpkin':
        fall(F, k, 15); p = F.T[:, 0, :3, 3]; still = next(i for i in range(60, len(p)) if p[i, 1] > 78 and np.linalg.norm(p[i] - p[min(len(p) - 1, i + 20)]) < .1 or i == len(p) - 1); die = still / 60 + .5; T = np.concatenate([F.T, np.repeat(F.T[-1:], 60, 0)]); F.T = T; r = dict(pieces=base(F, k, die), ev=[e for e in F.ev if e[0] <= die], die=die, how='close'); print('pumpkin rest', p[still], die)
    if k == 'chicken':
        best = None
        for gl, fw in ((5.4, 6.4), (5.8, 7.), (6.2, 7.4), (5.4, 7.), (6.4, 7.)):
            for sd in range(14):
                q = np.random.default_rng(sd); F.run((q.uniform(-1, 1), 2.6, H[OX, 2] + .1), (q.uniform(-.4, .4), 6.5, 4.5), (-1, 0, q.normal() * .5), sd, 14., glide=gl, fwd=fw); l = [e for e in F.ev if e[1] == 'lava']; h = sum(e[1] == 'hit' for e in F.ev)
                if l and 71.5 < l[0][3] < 76.4 and not any(e[1] in ('boom', 'cactus') for e in F.ev): sc = h - l[0][3] * .4; best = min(best or (9e9,), (sc, sd, gl, fw, l[0][0], F.T.copy(), list(F.ev), l[0][3]), key=lambda v: v[0])
        F.T, F.ev = best[5], best[6]; print('chicken', best[1:5], 'y', best[7], 'hits', sum(e[1] == 'hit' for e in F.ev)); die = best[4]; r = dict(pieces=base(F, k, die + 1.5), ev=F.ev, die=die, how='lava')
    if k == 'skeleton':
        best = None
        for sd in [59, 62, 43, 8, 6, 4] + list(range(90, 104)):
            fall(F, k, sd); b_ = [e for e in F.ev if e[1] == 'boom']
            if not b_ or b_[0][0] < 5: continue
            bm = b_[0][0]
            for dt in (.35, .55):
                f = int((bm + dt) * 60)
                if f >= len(F.T): continue
                for s2 in range(6):
                    L, lv = loose(F, F.T, f, nm, 5., seed=s2, kick=1.8, gone=gone_at(F, bm + .2), aim=('head', .5 + .3 * s2 - .6, 78.6 + .35 * s2, 6.4)); i = nm.index('head'); e = L[-1, i, :3, 3]
                    if -2.7 < e[0] < 3.7 and 78.3 < e[1] < 84.7 and e[2] < 7.2 and not lv[i]: sc = (4 - np.count_nonzero(lv)) + bm * .4 + abs(e[0] - .5) * .2; best = min(best or (9e9,), (sc, sd, f, L.copy(), lv.copy(), F.T.copy(), list(F.ev), bm), key=lambda v: v[0])
            if best and best[0] < 5: break
        _, sd, f, L, lv, F.T, F.ev, bm = best; i = nm.index('head'); print('skeleton', sd, 'boom', bm, 'in lava', np.count_nonzero(lv), 'head', L[-1, i, :3, 3]); r = dict(pieces=base(F, k, f / 60) + [piece(k, p, L[:, j], f / 60) for j, p in enumerate(nm)], ev=[e for e in F.ev if e[0] <= f / 60] + [(f / 60 + v, 'plop', *L[min(len(L) - 1, int(v * 60)), j, :3, 3], 0) for j, v in enumerate(lv) if v], die=99., how='win', apart=f / 60); rest = next(j for j in range(len(L)) if np.linalg.norm(L[j, i, :3, 3] - L[-1, i, :3, 3]) < .12); r['rest'] = f / 60 + rest / 60
    h = hearts(r['ev'], r['die']) if k != 'chicken' and k != 'skeleton' else [[round(r['die'], 3), 5]] if k == 'chicken' else None
    if h is None: a = hearts(r['ev'], r['apart'] - .3, 5); h = a[:-1]; n = sum(q[1] for q in h); h = h + ([[round(r['apart'], 3), 4 - n]] if n < 4 else [])
    r['hearts'] = h; r['ev'] = evs(r['ev']); return r
if __name__ == '__main__' and sys.argv[1] in KS:
    k = sys.argv[1]; r = go(k); np.concatenate(buf).tofile(f'build/run_{k}.bin'); json.dump(r, open(f'build/run_{k}.json', 'w')); print(k, r['how'], 'die', round(r['die'], 2), 'hearts', r['hearts'], 'pieces', len(r['pieces']))
elif sys.argv[1] == 'pack':
    R_, o = {}, 0; bs = []
    for k in KS:
        r = json.load(open(f'build/run_{k}.json')); b = np.fromfile(f'build/run_{k}.bin', np.float32); [p.__setitem__('o', p['o'] + o) for p in r['pieces']]; o += len(b); bs.append(b); R_[k] = r
    np.concatenate(bs).tofile('build/runs.bin'); G = {}
    for k in KS:
        m = Mob(k, 'x'); m.put(m.rest()); G[k] = {}
        for n in m.names:
            G[k][n] = {'j': [round(float(v), 4) for v in m.J[n]], 'b': []}
            for i, ob in enumerate(m.obj[n]):
                me = ob.data; v = np.array([me.vertices[l.vertex_index].co[:] for l in me.loops])
                if 'uv' not in me.uv_layers: G[k][n]['b'].append({'goo': round(4 * m.S, 4)}); continue
                u = np.array([d.uv[:] for d in me.uv_layers['uv'].data]); G[k][n]['b'].append({'v': np.round(v, 4).ravel().tolist(), 'u': np.round(u, 5).ravel().tolist(), 'p': base64.b64encode(open(f'build/mob_{k}x_{n}{i}.png', 'rb').read()).decode()})
    IC = {}
    for k in KS:   # little face pictures for the row of icons
        bx = spec(k)[0].get('head', spec(k)[0]['body'])[2]; f = bx[0][2]['front'][..., :3].copy()
        if k == 'pig': f[4:7, 2:6] = bx[1][2]['front'][..., :3]
        if k == 'chicken': f = np.pad(f, ((1, 1), (2, 2), (0, 0)), constant_values=0); f[:, :2] = f[:, -2:] = hx('#7fb8e8'); f[0] = f[-1] = hx('#7fb8e8'); f[3:5, 2:6] = hx('#e8a82a'); f[5:7, 3:5] = hx('#c8281e')
        if k == 'slime': f = np.pad(f, ((1, 1), (1, 1), (0, 0)), constant_values=0); f[[0, -1]] = hx('#86dc6c'); f[:, [0, -1]] = hx('#86dc6c')
        Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)).save('build/ic.png'); IC[k] = base64.b64encode(open('build/ic.png', 'rb').read()).decode()
    s = (B > 0) & (B != ID['leaf_dark']) & (B != ID['leaf_snow']); textures(); names = sorted(T_); TL = {n: [names.index(n) % 8 * 32 + 8, names.index(n) // 8 * 32 + 8] for n in ('tnt', 'leaf_dark', 'leaf_snow')}; json.dump({'tiles': TL, 'icons': IC, 'mobs': G, 'runs': R_, 'mush': mush, 'top': int(H[OX, 2]), 'H': H.tolist(), 'OX': OX, 'solid': base64.b64encode(np.packbits(s, axis=None).tobytes()).decode(), 'dim': [NX, NY, NZ]}, open('build/runs.json', 'w')); print('packed', o)
