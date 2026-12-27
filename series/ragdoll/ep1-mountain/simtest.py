from world import *
kit3d_reset = reset; reset((360, 640), 8); import time
h = Human(dead=1, shapes=ZSHAPE, dirt=.75, clothes='male_casualsuit06', hair='short03', seed=11); R = Rag(h); hf = hfield(); rk = rocks(); [rk.append(('cylinder', np.array([x, y, z + 1.2]), np.array([.13, 1.4]), np.zeros(3), .5)) for x, y, z, _ in pines() if abs(x) < 5]
for sd in range(6):
    t0 = time.time(); r = np.random.default_rng(sd); R.run(hf, rk, (r.uniform(-1.2, 1.2), 2.0, float(ground(np.array(0.), np.array(2.))) + 2.6), (r.uniform(-.8, .8), 4.5, 1.), r.normal(size=3) * 4, 13., seed=sd); p = R.T[:, 0, :3, 3]; print(sd, round(time.time() - t0, 1), 's; y/z each second', [(round(a[1]), round(a[2])) for a in p[::24]], 'hits', len(R.hits), [round(q[1] / 1000) for q in R.hits][:14], 'x', p[:, 0].min().round(1), p[:, 0].max().round(1))
