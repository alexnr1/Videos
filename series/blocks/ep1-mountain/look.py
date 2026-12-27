from world import *
import time; W3.BUILD = sys.modules['blocks3d'].BUILD = 'build'; reset((360, 640), 12); t0 = time.time(); B, H, soft, mush, tnts = make(); uv = atlas('build/atlas'); light(); m = pixmat('blocks', 'build/atlas.png', 'build/atlas_e.png'); o = voxels('world', B, (-OX, 0, 0), uv, m); beam(); print('faces', len(o.data.polygons), round(time.time() - t0, 1))
CAMS = [((0.5, -3, 69), (.5, 60, 10), 24), ((.5, 14, 52), (.5, 32, 28), 24), ((.5, 32, 30), (.5, 52, 11), 24), ((.5, 50, 19), (.5, 74, 4), 24), ((.5, 68, 14), (.5, 90, 5), 24)]
for i, (a, b, l) in enumerate(CAMS): cam(Vector(a), Vector(b), l); s = bpy.context.scene; s.render.filepath = f'{sys.argv[1]}/{i}.png'; t0 = time.time(); bpy.ops.render.render(write_still=True); print(i, round(time.time() - t0, 1))
