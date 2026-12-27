from world import *
from mobs import *
import time; sys.modules['blocks3d'].BUILD = 'build'; reset(); B, H, soft, mush, tnts = make(); t0 = time.time(); k = sys.argv[1]; F = Fall(Mob(k), H, OX, soft, mush, tnts).build(); print(k, 'geoms', F.M.ngeom, round(time.time() - t0, 1))
for sd in range(int(sys.argv[2])):
    r = np.random.default_rng(sd); t0 = time.time(); F.run((r.uniform(-1.5, 1.5), 2.6, H[OX, 2] + .1), (r.uniform(-.6, .6), 5., 3.), (r.normal() * 2 - 5, r.normal() * 2, r.normal()), sd); p = F.T[:, 0, :3, 3]; print(sd, round(time.time() - t0, 1), 'dur %.1f' % (len(p) / 24), [(int(a[1]), int(a[2])) for a in p[::24]], ' '.join(f'{e[1]}@{e[0]:.1f}' for e in F.ev if e[1] not in ('leaf_snow', 'leaf_dark')))
