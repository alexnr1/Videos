"""The race: every mob is a round body that is pushed along the terraces, bumps into the others and into walls, slides on ice, jumps the gap. Key times (KEY) say roughly where each one should be; the pushing decides the rest.
-> build/race.json + build/runs.bin (positions 60 a second) + build/runs.json (textures, icons, map). usage: race.py [pack]"""
from world import *
import base64, json
from scipy.ndimage import minimum_filter1d, gaussian_filter1d
from heapq import heappush, heappop
KS = ['pig', 'slime', 'zombie', 'pumpkin', 'chicken', 'skeleton']; FPS = 60; T_END = 62.; F = walk()
RAD = dict(pig=.50, slime=.56, zombie=.42, pumpkin=.44, chicken=.42, skeleton=.36, mini1=.27, mini2=.27, mini3=.27)
def P(s):   # distance along the course -> point
    s = max(-2., min(s, 19 * LN - 6.01)); i = min(LN - 1, int(max(0, s) // 19)); u = s - 19 * i; d = 1 if right(i) else -1; y = Y0 + 6 * i + 2.5
    return np.array([.5 - 6.5 * d + d * min(u, 13.), y + max(0, u - 13)])
def Sof(p, near):   # point -> distance along the course, looked up close to where it was
    q = np.arange(near - 3, near + 5, .1); return q[np.argmin([np.hypot(*(P(a) - p)) for a in q])]
# --- time tables: mob -> [(time, distance, sideways)] ------------------------------------------------------------------
G = 62.6   # just before the gate
KEY = dict(
 pig=[(0, 3.4, 1.2), (3.0, 3.4, 1.2), (4.6, 9.5, 0), (6.2, 15.5, 0), (7.6, 21.5, .9), (8.8, 25.5, 1.6), (10.2, 26.2, 1.5), (11.6, 26.8, .5), (13, 28, .4), (60, 28, 0)],
 slime=[(0, 1.6, .9), (3.1, 1.6, .9), (6.4, 14, .3), (9, 24, -.5), (12, 34.5, 0), (13.6, 40.0, -.4), (14.9, 41.7, -.8), (60, 41.7, 0)],
 zombie=[(0, -.2, -.9), (3.2, -.2, -.9), (6.8, 12.5, -.4), (9.5, 24, -1.0), (12.4, 34, .6), (14.5, 41, 1.6), (17, 49, .8), (19.6, 57, .2), (21.6, 61.2, 1.2), (25.0, 61.4, 1.3), (26.6, 62.1, 1.5), (28.2, 64, 1.2), (60, 66, 1)],
 pumpkin=[(0, 3.3, -1.1), (2.95, 3.3, -1.1), (6.3, 15, .6), (8.8, 25, -1.2), (11.4, 34.5, -.6), (13.8, 42.5, 1.3), (16.2, 50.5, .2), (18.6, 58, -.2), (20.4, G, -.2), (25.4, G, -.2), (26.6, 66, .1), (28.6, 73, 0), (30.2, 77.6, -.2), (31, 80.0, -.3), (32.0, 87.6, -.2), (34.4, 94, 0), (36.0, 99.4, 1.5), (37.2, 103.6, .9), (38.6, 108, 0), (40.6, 113, .2), (42, 116.6, .3), (60, 117, 0)],
 chicken=[(0, .2, 1.3), (3.0, .2, 1.3), (6.7, 13, 1.1), (9.3, 24.5, .5), (12.0, 34.5, .9), (14.3, 42.6, 1.7), (16.8, 50, -.5), (19.3, 57.5, .6), (21.0, 62.0, .75), (25.4, 62.2, .75), (26.9, 65.8, .5), (29.3, 73, .5), (31.3, 78.2, 1.2), (32, 80.0, 1.2), (33.4, 87.4, 1.0), (35.2, 94, .8), (36.9, 98.2, 1.6), (37.6, 98.9, 1.7), (60, 98.9, 1.7)],
 skeleton=[(0, 1.4, -.9), (3.05, 1.4, -.9), (6.5, 14.2, -.3), (9.1, 25, -.2), (11.8, 34.5, .2), (14.1, 42.8, -1.2), (16.5, 50, .9), (19.0, 57.6, -.7), (20.7, 62.2, -1.2), (25.4, 62.3, -1.2), (26.7, 65.6, -.8), (29.0, 73, -.5), (30.8, 78, .6), (31.5, 80.0, .5), (32.6, 87.2, .5), (34.8, 94, .4), (36.6, 98.6, .1), (37.3, 100.4, -.4), (60, 100.4, 0)],
 mini1=[(14.9, 41.7, -.9), (15.8, 42.4, -1.2), (17.2, 43.6, -.6), (19, 44, -.5), (60, 44, 0)],
 mini2=[(14.9, 41.9, .4), (16, 43.6, .6), (17.6, 45.4, .2), (19.4, 46.2, .2), (60, 46, 0)],
 mini3=[(14.9, 42.4, -.2), (17.2, 50, 0), (20, 57.5, .3), (21.6, 62.4, .35), (22.7, 62.6, .35), (23.5, 65.5, .3), (26, 74, .4), (28, 79.9, .4), (29.2, 87.4, .3), (33, 104, 1.6), (37, 120, 1.7), (40, 136, 1.4), (41.2, 142.6, 1.2), (60, 142.6, 1.2)])
GAPS = [(0, 6), (3, 5), (6, 4.2), (10, 3.6), (13, 3.2), (16, 3.2), (20, 4), (22.5, 3), (24.6, 1.5), (25.6, 1.3), (27, 2.2), (30, 3), (33, 3.6), (37, 3.6), (40, 4.5), (42.5, 2.6), (45, 1.5), (46.5, 1.7), (48.5, 1.9), (52, 1.8), (54, 3.0), (62, 3.2)]   # how close the lava stays behind the last mob that should still live
UNTIL = dict(pig=9.4, slime=14.9, zombie=25.6, pumpkin=46.05, chicken=62., skeleton=37.35)   # after this the lava no longer waits for them
GATE_T, SPLIT, BOOM, GRAB, SLASH = 25.5, 14.9, 37.35, 40.9, 46.05
# chicken after the blast: over the wall, straight to the sword; then the fight and the run to the gold. (time, x, y)
yc = lambda i: Y0 + 6 * i + 2.5
CK = [(39.0, -.6, yc(6) - .2), (39.6, -.5, yc(6)), (40.7, .7, yc(6) + .1), (42.4, .7, yc(6) + .1), (43.6, -.3, yc(6)), (45.0, -1.6, yc(6)), (45.85, -2.3, yc(6)), (46.1, -3.2, yc(6)), (46.9, -2.8, yc(6)), (47.7, -1, yc(6) + 1.), (49.4, 6.2, yc(6) + 1), (50.6, 6.4, yc(7) - .4), (52.6, .4, yc(7) + .2), (53.2, -1.0, yc(7)), (53.9, -1.25, yc(7) + .3), (62, -1.25, yc(7) + .3)]
PK = [(41.0, -6.0, yc(6) - 1.4), (42.2, -3.4, yc(6) + .1), (43.2, -3.2, yc(6) + .1), (44.6, -3.9, yc(6)), (45.8, -4.3, yc(6)), (62, -4.3, yc(6))]
SLALOM = [(36, .4), (40.6, 1.1), (42.2, .9), (43.0, -1.0), (44.2, -1.3), (45.0, -2.0), (46.4, -1.9), (47.2, -.9), (49, -.1), (52, 0)]   # the way through the cactus
def lerpk(K, t):
    K = np.array(K, float); return [np.interp(t, K[:, 0], K[:, j]) for j in range(1, K.shape[1])]
smooth = lambda K, t: np.mean([lerpk(K, t + a) for a in (-.3, -.15, 0, .15, .3)], 0)
def solids(t):
    S = [(x + OX, Y0 + 12 + w) for x, w in CACT] + [(SWORD + OX, Y0 + 37)] + ([(GATE + OX, Y0 + 18 + w) for w in range(5)] if t < GATE_T + .25 else []); return S
def field():   # how far the lava has to flow to reach each cell: spreads like water, with a few faster fingers
    D = np.full((NX, NY), 1e9); r = np.random.default_rng(3); c = 1 + .35 * fbm(128, 1.2, 11, 10)[:NX, :NY]; c = np.clip(c, .75, 1.5); q = []; bl = {(x + OX, Y0 + 12 + w) for x, w in CACT} | {(SWORD + OX, Y0 + 37)}; Fl = F.copy(); Fl[OX + GAP[0]:OX + GAP[1] + 1, Y0 + 24:Y0 + 29] = 1
    for x in range(-8, -1): D[x + OX, Y0] = abs(x + 5) * .3; heappush(q, (D[x + OX, Y0], x + OX, Y0))
    while q:
        d, x, y = heappop(q)
        if d > D[x, y]: continue
        for a, b, w in ((1, 0, 1), (-1, 0, 1), (0, 1, 1), (0, -1, 1), (1, 1, 1.45), (1, -1, 1.45), (-1, 1, 1.45), (-1, -1, 1.45)):
            i, j = x + a, y + b
            if 0 <= i < NX and 0 <= j < NY and Fl[i, j] and (i, j) not in bl and d + w * c[i, j] < D[i, j]: D[i, j] = d + w * c[i, j]; heappush(q, (D[i, j], i, j))
    return D
D = field(); SS = np.arange(-1, 19 * LN - 6, .5); DS = np.maximum.accumulate([D[int(np.floor(P(a)[0])) + OX, int(np.floor(P(a)[1]))] for a in SS])
FR = None
def front(t): return -9. if FR is None else float(np.interp(t * FPS, np.arange(len(FR)), FR))   # how far the lava has got, in the same measure as D
def pace(A):
    n = int(T_END * FPS); raw = np.full(n, 1e9); near = minimum_filter1d(np.where(D > 1e8, 1e9, D), 1, 0)
    for k, u in UNTIL.items():
        R = A[k]['rec']
        for f in range(int(u * FPS)):
            if k == 'chicken' and BOOM < f / FPS < BOOM + 1.9: continue
            x, y = int(np.floor(R[f, 0])) + OX, int(np.floor(R[f, 1])); raw[f] = min(raw[f], near[x, y] if near[x, y] < 1e8 else 1e9)
    raw = np.where(raw > 1e8, np.nan, raw); ix = np.arange(n); ok = ~np.isnan(raw); raw = np.interp(ix, ix[ok], raw[ok]); gap = np.interp(ix / FPS, *zip(*GAPS)); w = raw - gap; w = minimum_filter1d(np.minimum.accumulate(w[::-1])[::-1], 25); return np.maximum.accumulate(gaussian_filter1d(w, 9))
def level(t, x, y): i, j = int(np.floor(x)) + OX, int(np.floor(y)); return float(np.clip((front(t) - D[i, j]) / 2.6, 0, 1))
def sim(seed=1, kill=True):
    r = np.random.default_rng(seed); dt = 1 / 120; A = {}; ev = []; n = int(T_END * FPS); wob = {k: (r.uniform(0, 6, 4), r.uniform(.5, 1.6, 4)) for k in KEY}
    for k in KEY: s = KEY[k][0]; p = P(s[1]) + [0, s[2]]; A[k] = dict(p=p.astype(float), v=np.zeros(2), z=float(hl(0)), vz=0., s=s[1], t0=s[0], on=s[0] == 0, dead=None, yaw=math.pi, air=0, rec=np.zeros((n, 7), np.float32), st=0, slow=0.)
    for f in range(n):
        for sub in range(2):
            t = f / FPS + sub * dt; sol = solids(t)
            for k, a in A.items():
                if not a['on'] and t >= a['t0'] and k.startswith('mini'): b = A['slime']; a['on'] = True; a['p'] = b['p'] + r.normal(size=2) * .15; a['v'] = b['v'] + [(-1, 1, .4)[int(k[-1]) - 1] * 3, (-3, 2, 3)[int(k[-1]) - 1]]; a['z'] = b['z'] + .5; a['vz'] = 6.; a['s'] = b['s']
                if not a['on'] or a['dead']: continue
                if k == 'slime' and t >= SPLIT: a['dead'] = t; ev.append((t, 'split', k, *a['p'], a['z'])); continue
                p, v = a['p'], a['v']; i = int(np.floor(p[0])) + OX; j = int(np.floor(p[1])); fl = F[i, j] if 0 <= i < NX and 0 <= j < NY else 0; lane_i = min(LN - 1, max(0, int((p[1] - Y0) // 6))); ice = lane_i == 1 and p[1] - Y0 - 6 < 5.2; onair = a['z'] > max(fl, hl(4) - 6) + .05
                if k == 'chicken' and t >= BOOM + .05 and a['st'] == 0: a['st'] = 1; a['vz'] = 13.5; a['z'] += .1; tgt = np.array([-.6, yc(6) - .2]); a['fly'] = (t, p.copy(), tgt, 1.75); ev.append((t, 'blown', k, *p, a['z']))
                if k == 'chicken' and a['st'] == 1:
                    t0, p0, tg, du = a['fly']; u = min(1, (t - t0) / du); a['p'] = p0 + (tg - p0) * u; a['v'] = (tg - p0) / du; z0 = hl(5); a['z'] = z0 + (hl(6) - z0) * u + 4 * 5.2 * u * (1 - u); a['yaw'] += (9 * (1 - u)) * dt
                    if u >= 1: a['st'] = 2; a['z'] = hl(6); a['v'][:] = 0; a['vz'] = 0; ev.append((t, 'land', k, *a['p'], a['z']))
                    continue
                if k == 'pumpkin' and t >= SLASH and a['st'] < 5: a['st'] = 5; a['v'][:] = [-7.5, .3]; a['vz'] = 8.; a['z'] += .1; ev.append((t, 'slash', k, *p, a['z']))
                w, q = wob[k]; stg = (k == 'chicken' and a['st'] >= 2) or (k == 'pumpkin' and t > PK[0][0])
                if a['st'] == 5: want = v.copy(); acc = 0
                elif stg:
                    K = CK if k == 'chicken' else PK; tg = smooth(K, t); tv = (smooth(K, t + .05) - tg) / .05; want = tv + (tg - p) * 5; m = np.hypot(*want); want *= min(1, 9 / max(m, 1e-6)); acc = 40
                else:
                    a['s'] = Sof(p, a['s']) if sub == 0 else a['s']; st, off = smooth(KEY[k], t); st2 = smooth(KEY[k], t + .1)[0]; sp = max(0, (st2 - st) / .1 + 1.7 * (st - a['s'])); sp = min(sp, 8.5); la = P(a['s'] + 1.1 + .16 * sp); u = a['s'] - 19 * (a['s'] // 19); lat = off + .28 * math.sin(t * q[0] + w[0]) + .15 * math.sin(t * 2.3 * q[1] + w[1]); lat *= np.clip((14.5 - u) / 2, .3, 1) if u > 11 else np.clip(u / 1.5 + .3, .3, 1); la = la + [lat if u > 14 else 0, lat if u <= 14 else 0]; 
                    if lane_i == 2 and k not in ('mini1', 'mini2') and a['s'] < 51 and not (k == 'slime' and a['s'] > 41.6): la[1] = yc(2) + np.interp(a['s'] + 1.0, *zip(*SLALOM)) + .22 * (la[1] - yc(2))
                    h = la - p; h /= max(np.hypot(*h), 1e-6); want = h * sp; acc = 5.5 if ice and k == 'pig' else 11 if ice else 34
                    if st2 - st < .004 and abs(st - a['s']) < .5: want = (P(st) + [0, off] - p) * 3 + [.5 * math.sin(t * 5 + w[2]), .7 * math.sin(t * 6 + w[3])]
                if onair: acc *= .25
                dv = want - v; m = np.hypot(*dv); v += dv * min(1, acc * dt / max(m, 1e-6))
                # jump off the mushrooms, over the lava river
                if not onair and lane_i == 4 and k not in ('pig', 'slime') and MUSH - 1 <= p[0] < GAP[0] and a['s'] > 77: fast = 6.4; a['vz'] = 24. * (GAP[1] + 1.9 - p[0]) / fast / 2 * (1.0 if k != 'skeleton' else .93); a['z'] += .06; v[:] = [fast, v[1] * .2]; a['hop'] = t; ev.append((t, 'boing', k, *p, a['z']))
                if a['z'] > hl(4) + .1 and lane_i == 4 and a.get('hop', -9) > t - 2: v[0] = 6.4 * (.94 if k == 'skeleton' else 1)
                # everybody else
                for k2, b in A.items():
                    if k2 == k or not b['on'] or b['dead'] or abs(b['z'] - a['z']) > 1.6: continue
                    e = p - b['p']; m = np.hypot(*e); R = RAD[k] + RAD[k2]
                    if 1e-6 < m < R: e /= m; pen = R - m; a['p'] = p = p + e * pen * .3; rv = np.dot(v - b['v'], e); v += e * (max(0, -rv) * .55 + pen * 6) if RAD[k] > .3 or RAD[k2] < .3 else e * 2.2; sub == 0 and rv < -2.2 and ev.append((t, 'bump', k, *p, a['z']))
                # walls: cells you cannot stand on, or a step up
                for x in range(i - 1, i + 2):
                    for y in range(j - 1, j + 2):
                        fh = F[x, y] if 0 <= x < NX and 0 <= y < NY else 0; gap = Y0 + 24 <= y < Y0 + 29 and GAP[0] <= x - OX <= GAP[1]; blk = (fh == 0 and not gap) or ((x, y) in sol) or (fh > a['z'] + 1.05)
                        if (x, y) in sol and k == 'mini3' and x == GATE + OX: blk = False
                        if (x, y) in sol and y < Y0 + 18 and a['z'] > hl(2) + 1.6: blk = False
                        if not blk or a['st'] == 5: continue
                        cx, cy = np.clip(p[0], x - OX, x - OX + 1), np.clip(p[1], y, y + 1); e = p - [cx, cy]; m = np.hypot(*e); R = RAD[k]
                        if m < 1e-6: e = p - [x - OX + .5, y + .5]; m = np.hypot(*e); a['p'] = p = p + e / m * .1; continue
                        if m < R:
                            e /= m; a['p'] = p = p + e * (R - m); vn = np.dot(v, e)
                            if vn < 0:
                                v -= e * vn * (1.75 if ice else 1.35)
                                if vn < -1.6: ev.append((t, 'cactus' if (x, y) in sol and y < Y0 + 18 else 'gate' if (x, y) in sol and x == GATE + OX else 'wall', k, cx, cy, a['z'], -vn))
                a['p'] = p + v * dt; i = int(np.floor(a['p'][0])) + OX; j = int(np.floor(a['p'][1])); fl = F[i, j]; a['z'] += a['vz'] * dt
                if a['z'] > fl + 1e-3: a['vz'] -= 24 * dt
                if a['z'] <= fl:
                    if a['vz'] < -6: ev.append((t, 'land', k, *a['p'], fl))
                    a['z'] = a['z'] + (fl - a['z']) * min(1, 22 * dt) if fl - a['z'] > .02 else float(fl); a['vz'] = max(0, a['vz']) if fl else a['vz']
                sp = np.hypot(*v)
                if sp > .5 and a['st'] != 5: ty = math.atan2(v[0], -v[1]); dy = (ty - a['yaw'] + math.pi) % (2 * math.pi) - math.pi; a['yaw'] += dy * min(1, 9 * dt)
                elif t < 2.9 or (a['s'] > 60 and t < GATE_T): dy = (math.pi + (1.0 if right(lane_i) else -1.0) * (-.2 if t < 2.9 else -.75) - a['yaw'] + math.pi) % (2 * math.pi) - math.pi; a['yaw'] += dy * min(1, 4 * dt)
                if k == 'pumpkin' and stg and a['st'] != 5: ty = math.pi / 2 if t < 43.3 or t > 44.4 else -math.pi / 2; dy = (ty - a['yaw'] + math.pi) % (2 * math.pi) - math.pi; a['yaw'] += dy * min(1, 8 * dt)
                if k == 'chicken' and stg and (40.6 < t < 47.0 or t > 53.3): ty = -math.pi / 2 if t < 47 else math.pi - .15; dy = (ty - a['yaw'] + math.pi) % (2 * math.pi) - math.pi; a['yaw'] += dy * min(1, 8 * dt)
                if k == 'skeleton' and t >= BOOM: a['dead'] = t; ev.append((t, 'boom', k, *a['p'], a['z'])); continue
                lv = level(t, *a['p']) if fl else 0
                if kill and lv > .30 and a['z'] < fl + lv * .9: a['dead'] = t; ev.append((t, 'lava', k, *a['p'], fl + lv * .8))
                elif fl == 0 and a['z'] < hl(4) - 3.6: a['dead'] = t; ev.append((t, 'lava', k, *a['p'], hl(4) - 4))
        for k, a in A.items(): a['rec'][f] = [*a['p'], a['z'], a['yaw'], np.hypot(*a['v']), a['s'], 0 if not a['on'] else 1 if not a['dead'] else 2]
    return A, ev
if __name__ == '__main__':
    import time; t0 = time.time(); sd = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 1; A, ev = sim(sd, False); FR = pace(A); A, ev = sim(sd); print('sim', round(time.time() - t0, 1), 's'); fr = np.array([front(f / FPS) for f in range(int(T_END * FPS))], np.float32)
    for k, a in A.items(): R = a['rec']; print(k.ljust(9), 'dead', a['dead'] and round(a['dead'], 2), ' '.join(f"{t}:{R[t * 60, 5]:.0f}{'*' if level(t, *R[t * 60, :2]) > 0 and R[t * 60, 6] == 1 else ''}" for t in range(3, 60, 3) if R[t * 60, 6] == 1), 'end', R[-1, :3].round(1))
    print([(round(e[0], 1), e[1], e[2]) for e in ev if e[1] in ('split', 'boom', 'lava', 'boing', 'blown', 'slash')]); from collections import Counter; print(Counter((e[1]) for e in ev)); print('lava', ' '.join(f'{t}:{np.interp(front(t), DS, SS):.0f}' for t in range(0, 62, 3)))
    json.dump({'mobs': {k: {'dead': a['dead'], 't0': a['t0'], 'i': i} for i, (k, a) in enumerate(A.items())}, 'ev': [[round(float(q), 3) if not isinstance(q, str) else q for q in e] for e in ev], 'T': T_END, 'times': dict(gate=GATE_T, split=SPLIT, boom=BOOM, grab=GRAB, slash=SLASH), 'D': np.where(D < 1e8, D, -1).round(2).tolist(), 'F': F.tolist(), 'tnt': len(TNT), 'front': fr.round(3).tolist(), 'cell': dict(gate=GATE, gap=GAP, sword=SWORD, pod=POD, Y0=Y0, HT=HT, moon=MOON)}, open('build/race.json', 'w')); np.concatenate([a['rec'] for a in A.values()]).astype(np.float32).tofile('build/runs.bin')
    if 'pack' in sys.argv:
        from pack import pack
        import mobs; W3.BUILD = sys.modules['blocks3d'].BUILD = 'build'; reset(); B, H, *_ = make(); pack(KS, B, H, OX, {'night': 1, 'moon': MOON, 'race': json.load(open('build/race.json'))}); print('packed')
