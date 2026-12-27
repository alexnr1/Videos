from t_house import *
def cut_window(p, w, h):   # a real hole in the back wall instead of painted night
    for o in list(bpy.data.objects):
        if o.type == 'MESH' and o.data.materials and o.data.materials[0].name.startswith('nightw') and abs(o.location.x - p.x) < .05: bpy.data.objects.remove(o)
    b = box((w, 1.2, h), paint2('#cfc4ac'), p); b.hide_render = True; [setattr(o.modifiers.new('hole', 'BOOLEAN'), 'object', b) for o in bpy.data.objects if o.type == 'MESH' and abs(o.location.y - (D_ + .05)) < .001]
class Giant:   # a real-looking person, 1:20 to the dolls
    def __init__(s, k=20, **a): s.h = Human(**{**dict(sex='female', age='young', hair='long01', clothes=None, shoes=None, eye='green', sub=2, seed=9), **a}); s.k = k; s.h.root.scale = (k,) * 3; s.h.pose({}); s.eye = Vector([(a + b) / 2 for a, b in zip(s.h.at('eye.L'), s.h.at('eye.L', True))])
    def at(s, p, yaw=0, pitch=0, roll=0): R = Euler((rad(pitch), rad(roll), rad(yaw))); s.h.root.rotation_euler = R; s.h.root.location = V(*p) - R.to_matrix() @ (s.eye * s.k)
def hook(hl=(55, 0, 10), hr=(40, 0, -10)):
    world('#0a1220', '#05070c', .3); P = cast(); O = girlroom(P, 1.15, 1.2, 0); A = lambda u, y, h: V(rx(1) + u, y, rz(2) + h); w = A(1.75, D_ - .02, 1.5); cut_window(w, 1.15, 1.2); room  # noqa
    g = Giant(33, shapes=EXP(eye_left_opened_up=1., eye_right_opened_up=1., eyebrows_left_inner_up=.3)); g.at(w + V(-.02, .92, -.02), yaw=5, pitch=2)
    for o in list(bpy.data.objects):
        if o.type == 'MESH' and abs(o.location.y - (w.y - .015)) < .002: bpy.data.objects.remove(o); area(w + V(-1.6, .1, 1.3), w + V(0, 1.1, 0), .8, 60, '#ffd2a0'); area(w + V(1.8, .3, -.6), w + V(0, 1.1, 0), .8, 18, '#7aa0ff')
    O['lamp21'].data.energy *= 1.2; area(A(1.6, -.8, 2.3), A(1.6, 1.5, .8), 1.2, 16, '#ffcf9a')
    P['girl'].pose(A(1.14, 1.30, .03), yaw=20, smile=1.3, head=(8, 0, 3), look=(24, -2), brow=.7); O['horn'].hide_render = True; [setattr(c, 'hide_render', True) for c in O['horn'].children]
    P['boy'].pose(A(2.30, 1.22, .03), yaw=-20, smile=1.3, head=(-8, 0, -3), look=(-24, -2), brow=.8, RH=(.02, -.2, 1.16) if 0 else (.25, -.05, .62)); [P[k].hide(True) for k in ('lady', 'cook', 'man', 'woman', 'shave', 'care')]
    c = A(1.7, -.62, 1.22); you = Puppet('#d9a684', wool('#4a5a72'), None, '#3a2a20', 'short', seed=11); you.pose(c + V(0, -.02, -1.56), yaw=180, LH=(-.115, -.50, 1.34), RH=(.105, -.52, 1.31), elbow=(.5, .2, -1.2), wl=hl, wr=hr); [o.__setattr__('hide_render', True) for e in (you.H, you.T) for o in e.children_recursive]
    cam(c, A(1.74, 2.4, 1.34), 27, focus=w, f=2.6); bpy.context.scene.view_settings.exposure = .55
def hook2(): hook((-55, 0, 10), (-40, 0, -10))
