"""Every mob falls for real, many times (different push each time); this lists which seeds give which ending. usage: cast.py <mob> <first> <last>"""
from world import *
from mobs import *
sys.modules['blocks3d'].BUILD = 'build'; reset(); B, H, soft, mush, tnts = make()
def fall(F, k, sd, T=11.):
    r = np.random.default_rng(sd); return F.run((r.uniform(-1.5, 1.5), 2.6, H[OX, 2] + .1), (r.uniform(-.6, .6), r.uniform(5.5, 7.5), r.uniform(3, 4.5)), (r.normal() * 2 - 5, r.normal() * 2, r.normal()), sd, T, glide=4.2 if k == 'chicken' else 0, boom=13.5 if k == 'skeleton' else 12.)
if __name__ == '__main__':
    k = sys.argv[1]; F = Fall(Mob(k), H, OX, soft, mush, tnts).build(); out = []
    for sd in range(int(sys.argv[2]), int(sys.argv[3])):
        fall(F, k, sd); p = F.T[:, 0, :3, 3]; e = {}; [e.setdefault(q[1], round(q[0], 1)) for q in F.ev]; out.append((sd, round(len(p) / 60, 1), [round(float(v), 1) for v in p[-1]], round(float(p[:, 1].max())), e.get('cactus'), sum(q[1] == 'boing' for q in F.ev), e.get('boom'), e.get('lava'), round(max([abs(v) for v in p[:, 0]]), 1)))
    for q in out: print(k, *q, flush=True)
