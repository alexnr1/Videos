"""Realistic 3D shorts in Blender's Cycles, all from code. Tubes, flesh, metal, lights; scenes live in the episode's scenes.py."""
import bpy, numpy as np, math, random
from mathutils import Vector
C = lambda h, k=1: tuple((((int(h[i:i + 2], 16) / 255) ** 2.2) * k) for i in (1, 3, 5)) + (1,)
eio = lambda x: (lambda k: k * k * (3 - 2 * k))(min(1, max(0, x))); eo = lambda x: 1 - (1 - min(1, max(0, x))) ** 3; clamp = lambda x: min(1, max(0, x)); lerp = lambda a, b, k: a + (b - a) * k
def reset(res=(720, 1280), spp=16):
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; r = s.render; r.engine = 'CYCLES'; c = s.cycles; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .06; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'
    c.max_bounces = 4; c.diffuse_bounces = 1; c.glossy_bounces = 3; c.transmission_bounces = 2; c.transparent_max_bounces = 8; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4
    r.resolution_x, r.resolution_y = res; r.use_persistent_data = True; r.image_settings.file_format = 'PNG'; r.image_settings.compression = 15; s.view_settings.view_transform = 'AgX'
    try: s.view_settings.look = 'AgX - Medium High Contrast'
    except Exception: pass
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); s.collection.objects.link(cam); s.camera = cam; cam.data.clip_start = .01; return s
def world(top, bot, k=1):   # vertical gradient, so metal has something to reflect
    N = bpy.context.scene.world.node_tree; n, l = N.nodes, N.links; bg = n['Background']; tc, sp, mr, rp = (n.new('ShaderNode' + x) for x in ('TexCoord', 'SeparateXYZ', 'MapRange', 'ValToRGB'))
    l.new(tc.outputs['Generated'], sp.inputs[0]); mr.inputs[1].default_value = -1; l.new(sp.outputs[2], mr.inputs[0]); l.new(mr.outputs[0], rp.inputs[0]); e = rp.color_ramp.elements; e[0].color, e[1].color = C(bot), C(top); e[0].position, e[1].position = .3, .75; l.new(rp.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = k
def cam(loc, tgt, lens=35, roll=0, focus=None, f=2.8):
    c = bpy.context.scene.camera; c.location = loc; q = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y'); c.rotation_euler = q.to_euler(); c.rotation_euler.rotate_axis('Z', math.radians(roll)); c.data.lens = lens; c.data.sensor_fit = 'VERTICAL'; c.data.sensor_height = 36
    c.data.dof.use_dof = focus is not None
    if focus is not None: c.data.dof.focus_distance = (Vector(focus) - Vector(loc)).length; c.data.dof.aperture_fstop = f
def area(loc, tgt, size, power, col='#ffffff', name='area'):
    d = bpy.data.lights.new(name, 'AREA'); d.size = size; d.energy = power; d.color = C(col)[:3]; o = bpy.data.objects.new(name, d); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def point(loc, power, col='#ffffff', r=.1):
    d = bpy.data.lights.new('p', 'POINT'); d.energy = power; d.color = C(col)[:3]; d.shadow_soft_size = r; o = bpy.data.objects.new('p', d); bpy.context.scene.collection.objects.link(o); o.location = loc; return o
class M:   # tiny node helper
    def __init__(s, name): s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.n, s.l = s.m.node_tree.nodes, s.m.node_tree.links; s.b = s.n['Principled BSDF']; s.b.subsurface_method = 'BURLEY'; s.out = s.n['Material Output']
    def new(s, t, **k):
        x = s.n.new('ShaderNode' + t)
        for a, v in k.items():
            if a.startswith('i_'): x.inputs[a[2:].replace('_', ' ')].default_value = v
            else: setattr(x, a, v)
        return x
    def set(s, **k):
        for a, v in k.items(): s.b.inputs[a.replace('_', ' ')].default_value = v
        return s
    def mix(s, fac, a, b, blend='MIX'):
        x = s.n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = blend
        for i, v in ((0, fac), (6, a), (7, b)):
            if hasattr(v, 'links'): s.l.new(v, x.inputs[i])
            else: x.inputs[i].default_value = v
        return x.outputs[2]
    def math(s, op, a, b=0, c=False):
        x = s.n.new('ShaderNodeMath'); x.operation = op; x.use_clamp = c
        for i, v in ((0, a), (1, b)):
            if hasattr(v, 'links'): s.l.new(v, x.inputs[i])
            else: x.inputs[i].default_value = v
        return x.outputs[0]
    def rng(s, v, a, b, c=0, d=1): x = s.new('MapRange'); s.l.new(v, x.inputs[0]); [setattr(x.inputs[i + 1], 'default_value', q) for i, q in enumerate((a, b, c, d))]; return x.outputs[0]
TEX = None
def flesh(name, c1, c2, vein='#7a1020', sc=1.0, rough=.28, sss=.25, bump=.25, veins=.6, alpha=None, wrinkle=0, coat=.7, dead=False, attr='rest', vs=1.1):   # one painted image instead of live noise: ten times faster
    m = M(name); im = bpy.data.images.get('flesh.png') or bpy.data.images.load(TEX); im.colorspace_settings.name = 'Non-Color'; uv = m.new('UVMap', uv_map='uv'); mp = m.new('Mapping'); mp.inputs['Scale'].default_value = (sc,) * 3; m.l.new(uv.outputs[0], mp.inputs[0]); tx = m.new('TexImage', image=im); m.l.new(mp.outputs[0], tx.inputs[0]); sp = m.new('SeparateColor'); m.l.new(tx.outputs[0], sp.inputs[0]); R_, G_, B_ = sp.outputs[:3]
    col = m.mix(m.math('MULTIPLY', G_, veins, True), m.mix(R_, C(c1), C(c2)), C(vein))
    if dead: d = m.new('Attribute', attribute_name='dead').outputs['Fac']; e = m.math('ADD', d, m.math('MULTIPLY', m.math('SUBTRACT', R_, .5), .6)); col = m.mix(m.rng(e, .15, .5), col, C('#c4a6a4')); col = m.mix(m.rng(e, .55, .95), col, C('#1c0d14'))
    if bump: bp = m.new('Bump', i_Strength=bump, i_Distance=.12); m.l.new(B_, bp.inputs['Height']); m.l.new(bp.outputs[0], m.b.inputs['Normal'])
    m.l.new(col, m.b.inputs['Base Color']); m.set(Roughness=rough, Subsurface_Weight=sss, Subsurface_Scale=.12, Coat_Weight=coat, Coat_Roughness=.08); m.b.inputs['Subsurface Radius'].default_value = (1, .25, .15)
    if alpha: lw = m.new('LayerWeight', i_Blend=.35); m.l.new(m.rng(lw.outputs['Facing'], 0, .8, *alpha), m.b.inputs['Alpha'])
    return m.m
def metal(name='steel', col='#e8eaee', rough=.07, em=None):
    m = M(name).set(Base_Color=C(col), Metallic=1.0, Roughness=rough)
    if em: m.set(Emission_Color=C(em[0]), Emission_Strength=em[1])
    return m.m
def plain(name, col, rough=.4, sss=0, coat=0, em=0, metallic=0, trans=0, alpha=1): return M(name).set(Base_Color=C(col), Roughness=rough, Subsurface_Weight=sss, Subsurface_Scale=.08, Coat_Weight=coat, Emission_Color=C(col), Emission_Strength=em, Metallic=metallic, Transmission_Weight=trans, Alpha=alpha).m
def xray(name, col, k=1.2, p=2.2, base=.02):   # glowing edges, see-through middle
    m = M(name); lw = m.new('LayerWeight', i_Blend=.5); f = m.math('ADD', m.math('POWER', lw.outputs['Facing'], p), base, True); e = m.new('Emission', i_Color=C(col), i_Strength=k); t = m.new('BsdfTransparent'); x = m.new('MixShader'); m.l.new(f, x.inputs[0]); m.l.new(t.outputs[0], x.inputs[1]); m.l.new(e.outputs[0], x.inputs[2]); m.l.new(x.outputs[0], m.out.inputs[0]); return m.m
def mesh(name, co, faces, mat, smooth=True, rest=None, uv=None):   # uv = (n, m, wrap, U, V) with U, V of shape (n, m + 1) so the seam is clean
    me = bpy.data.meshes.new(name); me.from_pydata(np.asarray(co).tolist(), [], faces); a = me.attributes.new('rest', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', np.asarray(co if rest is None else rest, np.float32).ravel())
    if uv is not None: n, m, wr, U, V = uv; i, j = np.meshgrid(np.arange(n - 1), np.arange(m if wr else m - 1), indexing='ij'); q = np.stack([np.stack([X[i, j], X[i, j + 1], X[i + 1, j + 1], X[i + 1, j]], -1) for X in (np.asarray(U, np.float32), np.asarray(V, np.float32))], -1); me.uv_layers.new(name='uv').data.foreach_set('uv', q.astype(np.float32).ravel())
    me.polygons.foreach_set('use_smooth', [smooth] * len(me.polygons)); o = bpy.data.objects.new(name, me); me.materials.append(mat); bpy.context.scene.collection.objects.link(o); return o
def move(o, co): o.data.vertices.foreach_set('co', np.asarray(co, np.float32).ravel()); o.data.update()
def attr(o, name, val):
    a = o.data.attributes.get(name) or o.data.attributes.new(name, 'FLOAT', 'POINT'); a.data.foreach_set('value', np.asarray(val, np.float32).ravel()); o.data.update()
def guv(n, m, lu, lv, wrap=True): u, v = np.meshgrid(np.linspace(0, lu, m + 1), np.linspace(0, lv, n)); return (n, m, wrap, u, v)   # lu, lv in texture tiles (one tile = 4 units at sc 1)
def grid_faces(n, m, wrap=True): return [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n - 1) for j in range(m if wrap else m - 1)]
def smooth_path(P, n):   # Catmull-Rom through the points, even spacing
    P = np.asarray(P, float); P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); out = []
    for i in range(1, len(P) - 2):
        for u in np.linspace(0, 1, 24, endpoint=False): a, b, c, d = P[i - 1:i + 3]; out.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    out.append(P[-2]); out = np.array(out); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(out, axis=0), axis=1))]; s = np.linspace(0, L[-1], n); return np.stack([np.interp(s, L, out[:, k]) for k in range(3)], 1), L[-1]
def rings(P, r, seg=32, sq=None):
    P = np.asarray(P, float); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; u = np.cross(T[0], [0, 0, 1.]); u = u if np.linalg.norm(u) > .1 else np.cross(T[0], [1., 0, 0]); u /= np.linalg.norm(u); a = np.linspace(0, 2 * np.pi, seg, endpoint=False); out = []; r = np.broadcast_to(np.asarray(r, float).reshape(len(P) if np.ndim(r) else 1, -1), (len(P), seg))
    for i, t in enumerate(T): u = u - t * (u @ t); u /= np.linalg.norm(u) + 1e-9; w = np.cross(t, u); out.append(P[i] + r[i][:, None] * (np.cos(a)[:, None] * u + np.sin(a)[:, None] * w))
    return np.concatenate(out)
class Tube:
    def __init__(s, name, P, r, mat, seg=32): s.seg, s.n = seg, len(P); co = rings(P, r, seg); L = float(np.linalg.norm(np.diff(P, axis=0), axis=1).sum()); s.o = mesh(name, co, grid_faces(s.n, seg), mat, uv=guv(s.n, seg, max(.25, round(2 * np.pi * float(np.mean(r)) / 4 * 4) / 4), L / 4))
    def set(s, P, r): move(s.o, rings(P, r, s.seg))
def ball(r, mat, loc=(0, 0, 0), seg=48, name='ball', sc=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=1, location=loc); o = bpy.context.object; o.name = name; o.scale = [r * k for k in sc]; o.data.uv_layers[0].name = 'uv'; o.data.materials.append(mat); o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); a = o.data.attributes.new('rest', 'FLOAT_VECTOR', 'POINT'); co = np.zeros(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get('co', co); a.data.foreach_set('vector', (co.reshape(-1, 3) * np.array(sc) * r).astype(np.float32).ravel()); return o
def rbox(size, mat, loc=(0, 0, 0), rot=(0, 0, 0), bev=.25, seg=4):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = size; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); b = o.modifiers.new('b', 'BEVEL'); b.width = bev * min(size); b.segments = seg; o.data.materials.append(mat); o.data.polygons.foreach_set('use_smooth', [True] * 6); return o
def cyl(r, h, mat, loc=(0, 0, 0), rot=(0, 0, 0), r2=None, bev=.02):
    bpy.ops.mesh.primitive_cone_add(vertices=64, radius1=r, radius2=r if r2 is None else r2, depth=h, location=loc, rotation=rot); o = bpy.context.object; o.data.materials.append(mat); o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 3; b.limit_method = 'ANGLE'; return o
