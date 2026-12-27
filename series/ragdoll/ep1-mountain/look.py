from world import *
import time; A, B_, ST = map(int, sys.argv[2:5]); reset((360, 640), 7); sc = bpy.context.scene; sc.cycles.denoising_prefilter, sc.cycles.denoising_quality, sc.cycles.use_light_tree = 'FAST', 'BALANCED', False; build()
h = Human(dead=1, shapes=ZSHAPE, dirt=.75, clothes='male_casualsuit06', hair='short03', tint='#6a5a48', seed=11); R = Rag(h); rk = rocks(); [rk.append(('cylinder', np.array([x, y, z + 1.2]), np.array([.13, 1.4]), np.zeros(3), .5)) for x, y, z, _ in pines() if abs(x) < 5]; hf = hfield(); best = None
for sd in range(0, 30):
    r = np.random.default_rng(sd); R.run(hf, rk, (r.uniform(-1.2, 1.2), 2.0, float(ground(0., 2.)) + 2.6), (r.uniform(-.8, .8), 4.5, 1.), r.normal(size=3) * 4, 11., seed=sd); e = R.T[-1, 0, 1, 3]
    if best is None or e > best[0]: best = (e, sd, len(R.hits), R.T, R.hits)
print('best end y %.1f seed %d hits %d' % best[:3], [(round(q[0], 1), round(q[1] / 1000), q[2]) for q in best[4]]); R.T, R.hits = best[3:]; P = R.T[:, 0, :3, 3]; print([(round(a[1]), round(a[2])) for a in P[::24]]); S_ = gaussian_filter(P, (7, 0))
json_ = [(round(q[0], 3), float(q[1])) for q in R.hits]; json.dump(json_, open('build/hits.json', 'w'))
for i in range(A, B_, ST):
    R.wear(i, {'jaw': rot((1, 0, 0), .35)}); p = S_[i]; q = P[i] * .55 + p * .45; c = Vector((p[0] * .8, p[1] - 3.1, 0)); c.z = max(p[2] + 2.5, float(ground(c.x, max(c.y, 0))) + 1.2); cam(c, Vector((q[0], q[1] + .9, q[2] + .35)), 26); sc.render.filepath = f'{sys.argv[1]}/{i:05d}.png'; bpy.ops.render.render(write_still=True)
