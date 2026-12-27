"""Map -> build/world.bin (positions, uvs, light uvs, shade, soft id) + atlas pictures + light.png (path-traced once). usage: export.py <episode dir> [samples]"""
import sys, os, json, time; os.chdir(sys.argv[1]); sys.path.insert(0, os.getcwd()); os.makedirs('build', exist_ok=True)
from world import *
sys.modules['blocks3d'].BUILD = W3.BUILD = 'build'; SM = int(sys.argv[2]) if len(sys.argv) > 2 else 96; reset(); t0 = time.time(); B, H, soft, mush, tnts = make(); uv = atlas('build/atlas'); light(); W3.HAZE[0] = None; m = pixmat('blocks', 'build/atlas.png', 'build/atlas_e.png', haze=False)
S = [(x, y, z, k) for x, y, z, k in soft if k != 'mush'] + [(x, y, z, 'tnt') for x, y, z in tnts]; W = B.copy()
for x, y, z, k in S: W[x + OX, y, z] = 0
o = voxels('world', W, (-OX, 0, 0), uv, m); n0 = len(o.data.polygons); parts = [o]; sid = [np.full(n0, -1)]
for i, (x, y, z, k) in enumerate(S): b = np.zeros((1, 1, 1), np.uint8); b[0, 0, 0] = ID[k]; q = voxels(f's{i}', b, (x, y, z), uv, m, i); parts.append(q); sid.append(np.full(len(q.data.polygons), i))
for q in parts: q.select_set(True)
bpy.context.view_layer.objects.active = o; bpy.ops.object.join(); me = o.data; n = len(me.polygons); sid = np.concatenate(sid)
P = np.zeros(n * 12, np.float32); me.vertices.foreach_get('co', P); vi = np.zeros(n * 4, np.int32); me.loops.foreach_get('vertex_index', vi); P = P.reshape(-1, 3)[vi].reshape(n, 4, 3); U = np.zeros(n * 8, np.float32); me.uv_layers['uv'].data.foreach_get('uv', U); C_ = np.zeros(n * 16, np.float32); me.color_attributes['tone'].data.foreach_get('color', C_); tone = C_.reshape(n, 4, 4)[:, 0, 0]
K = 6; side = int(np.ceil(np.sqrt(n))); LW = side * K; cy, cx = np.divmod(np.arange(n), side); q = np.array([(0, 0), (1, 0), (1, 1), (0, 1)], np.float32); base = np.stack([cx, cy], 1)[:, None] * K
bk = (base + q[None] * (K - 1 + .88) + .06) / LW; run = (base + q[None] * (K - 1) + .5) / LW   # bake a hair inside each face, read back edge to edge
l = me.uv_layers.new(name='lm'); l.data.foreach_set('uv', bk.astype(np.float32).ravel()); me.uv_layers.active = l; l.active_render = True
im = bpy.data.images.new('lm', LW, LW, float_buffer=True); nt = m.node_tree; t = nt.nodes.new('ShaderNodeTexImage'); t.image = im; nt.nodes.active = t; s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = SM; s.cycles.use_denoising = False; s.cycles.max_bounces = 5; s.cycles.diffuse_bounces = 4; s.cycles.sample_clamp_indirect = 3; s.render.bake.margin = 0; print('faces', n, 'light', LW, round(time.time() - t0, 1), flush=True)
bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}, margin=0, use_clear=True); A = np.zeros(LW * LW * 4, np.float32); im.pixels.foreach_get(A); A = A.reshape(LW, LW, 4)[..., :3]; np.save('build/light.npy', A)
F = A[:side * K][:, :side * K].reshape(side, K, side, K, 3).transpose(0, 2, 1, 3, 4).reshape(-1, K, K, 3); G = F.copy()   # calm the grain: a small blur inside every face, edges kept
for a in (1, 2): G = (np.roll(G, 1, a) * 0 + np.concatenate([G.take([0], a), G.take(range(K - 1), a)], a) + 2 * G + np.concatenate([G.take(range(1, K), a), G.take([K - 1], a)], a)) / 4
A = G.reshape(side, side, K, K, 3).transpose(0, 2, 1, 3, 4).reshape(LW, LW, 3); Image.fromarray((np.clip(np.sqrt(A / 6.), 0, 1) * 255).astype(np.uint8)[::-1]).save('build/light.png')
dat = np.concatenate([P.reshape(-1, 3), U.reshape(-1, 2), run.reshape(-1, 2), np.repeat(tone, 4)[:, None], np.repeat(sid, 4)[:, None]], 1).astype(np.float32); dat.tofile('build/world.bin'); np.save('build/solid.npy', np.isin(B, [0, ID['leaf_dark'], ID['leaf_snow']], invert=True)); json.dump({'faces': n, 'light': LW, 'soft': [[x, y, z, k] for x, y, z, k in S]}, open('build/world.json', 'w')); print('done', round(time.time() - t0, 1), 'mean light', A.mean((0, 1)), 'p99', np.percentile(A, 99))
