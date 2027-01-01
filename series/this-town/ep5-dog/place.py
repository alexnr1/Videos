"""Where the dog walks, and the town she carries. Place(mode) -> .d dog, .tn town group (metres, z 0 = top of her back), .den Grandpa's place in her ear, .tail things on the tail."""
from dog3d import *; import world as WD; from world import *; from world import _fz; from dog3d import Dog
C3.CACHE = HD + '/build/cache'; WD.CACHE = HD + '/build/cache'; V = Vector; sin, cos, pi = math.sin, math.cos, math.pi; GZ = .55
def hf_(X, Y):   # a flat valley to walk in, woods and hills both sides, lakes, mountains far away
    a = np.abs(X); h = smooth3(120, 520, a) * (46 + 30 * np.sin(X * .008 + 1) * np.cos(Y * .006) + 16 * np.sin(X * .021) * np.sin(Y * .017 + 2)); m = smooth3(800, 2400, np.hypot(X, Y)) * smooth3(300, 1100, a + np.clip(np.abs(Y) - 1300, 0, 9e9) * .6) * (190 + 240 * np.abs(np.sin(X * .0021 + .8) * np.cos(Y * .0019 + .3)) + 80 * np.abs(np.sin(X * .007 + Y * .004))); z = h + m
    for x, y, rx, ry in ((-330, -260, 130, 190), (380, 60, 120, 220), (-420, 520, 190, 160)): z = z - (z + 62) * np.exp(-(((X - x) / rx) ** 2 + ((Y - y) / ry) ** 2) ** 2)
    return z
def f_land(): WD.hf = hf_; WD.edge = lambda y: 9e5 + 0 * np.asarray(y, float); q, WD.far = None, None; return None
def ground(sea=False):   # own grid, same painted material as the cat's hills
    src = __import__('inspect').getsource(WD.land); src = src.replace("q = lambda a, b, d", "q = lambda a, b, d"); i = src.index("    q = lambda"); g = dict(WD.__dict__); exec(src[:i] + "    return m.m\n", g); mt = g['land']()
    s = np.sign; x = np.linspace(-1, 1, 190); x = s(x) * (np.abs(x) * 700 + np.abs(x) ** 5 * 6000); X, Y = np.meshgrid(x, x, indexing='ij'); Z = hf_(X, Y) if not sea else hf_(X * .5, Y) * 1.0 - 150 * (1 - smooth3(900, 1500, np.hypot(X, Y))); n = len(x); mesh('land', np.stack([X, Y, Z], -1).reshape(-1, 3), [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)], mt)
    w = M('sea'); t = w.new('TexNoise', i_Scale=.035, i_Detail=6.); w.l.new(w.new('NewGeometry').outputs['Position'], t.inputs[0]); w.l.new(w.mix(w.rng(t.outputs[0], .4, .62), C('#0f78c8'), C('#38b4ea')), w.b.inputs['Base Color']); w.set(Roughness=.12, Specular_IOR_Level=.5); b_ = w.new('Bump', i_Strength=.6, i_Distance=5.); w.l.new(t.outputs[0], b_.inputs['Height']); w.l.new(b_.outputs[0], w.b.inputs['Normal']); finish(w); mesh('sea', [(-60000, -60000, -40), (60000, -60000, -40), (60000, 60000, -40), (-60000, 60000, -40)], [(0, 1, 2, 3)], w.m)
def woods(n=15000, gap=100., clear=(), seed=12):
    r = RG(seed); Q = np.c_[r.normal(0, 620, n), r.normal(0, 620, n)]; g = np.sin(Q[:, 0] * .017 + 1) * np.sin(Q[:, 1] * .014) + .5 * np.sin(Q[:, 0] * .04 + Q[:, 1] * .03); k = ((g > -.1) | (r.random(n) < .2)) & (np.abs(Q[:, 0]) > gap + 14 * np.sin(Q[:, 1] * .03))
    for x, y, q in clear: k &= np.hypot(Q[:, 0] - x, Q[:, 1] - y) > q
    Q = Q[k]; Z = hf_(Q[:, 0], Q[:, 1]); k = Z > -36; Q, Z = Q[k], Z[k] - .4
    for i in range(7): k = np.arange(len(Q)) % 7 == i; many(f'wd{i}', m_pine(i % 3) if i < 5 else m_tree(i), np.c_[Q[k], Z[k]], r.uniform(4.2, 8.2, k.sum()), None, 0, i)
def heaven(mode):
    s = SC_()
    if mode == 'day': start((-.55, -.8, .75), 1., '#1468dc', '#b4e0ff', 4.3, '#fff0d2', .05, 5200.); sky('dday', '#1468dc', '#b4e0ff', (-.55, -.8, .75), (1., .92, .75), .05, '#cfdcea', '#ffffff', 1., 5, .6, '#dff2ff'); W3.HAZE[0] = '#b8def8'
    if mode == 'dawn': start((-.85, -.5, .32), .85, '#6a8ad8', '#ffd0b0', 3.2, '#ffc08a', .12, 3600.); W3.HAZE[0] = '#f0cfc6'
    if mode == 'grey': start((-.5, -.7, .8), .9, '#7f93ae', '#cfd9e2', 1.5, '#e8eef8', .5, 2600.); W3.HAZE[0] = '#c4d0da'
    if mode == 'night': N = (-.35, -.80, .62); start(N, .62, '#10206a', '#5068c0', 2.1, '#b4c6ff', .10, 3600.); sky('dnight', '#10206a', '#5068c0', N, (.5, .6, 1.), .10, '#6f82c4', '#c4d0f4', .62, 5, .05, '#5068c0'); W3.HAZE[0] = '#3a4c98'; s.view_settings.exposure = .55
    s.camera.data.clip_end = 90000; s.camera.data.clip_start = .05
def stars(n=420, moonp=None, r=240, seed=2):
    q = RG(seed); a, e = q.uniform(0, 2 * pi, n), np.arcsin(q.uniform(.10, .95, n)); o = ball(1, T('#ffffff', em=3.0), (0, 0, -900), 8); [o.__setattr__(k, False) for k in ('visible_diffuse', 'visible_shadow')]; P = np.c_[np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)] * 9000
    for p, z in zip(P, q.uniform(8, 24, n)): u = bpy.data.objects.new('st', o.data); SC_().collection.objects.link(u); u.location = p; u.scale = (z,) * 3; u.visible_diffuse = u.visible_shadow = False
    if moonp: m = M('moon'); t = m.new('TexNoise', i_Scale=1.4, i_Detail=4.); m.l.new(m.new('TexCoord').outputs['Object'], t.inputs[0]); e = m.new('Emission', i_Strength=1.5); m.l.new(m.mix(m.rng(t.outputs[0], .38, .62), C('#fff6dc'), C('#d5ceb8')), e.inputs[0]); m.l.new(e.outputs[0], m.out.inputs[0]); o = ball(r, m.m, moonp, 40); o.visible_diffuse = False
def hold(o, p): o.parent = p; return o
# --- people -----------------------------------------------------------------------------------------------------------------------
KID = dict(skin='#f5cba6', top='#e23b3b', leg='#2f6fd6', hair='#f0b63c', style='spike', sock=('#ffffff', '#e23b3b'), face='calm', brow='#a8741c')
GPA = dict(skin='#f0c0a0', top='#3f8a5a', leg='#6a5238', hair='#f0eeea', style='side', beard='#f6f4f0', sock=('#ffc22e', '#6a5238'), face='calm', sleeve='long', brow='#d8d4cc')
TERRY = dict(skin='#eeaa84', top='#ff7a2e', leg='#38c0e0', hair='#6a3a1a', style='side', sock=('#ffffff', '#ff7a2e'), face='smug', fat=1.22, print_='')
LADY = dict(skin='#f3cdb0', top='#a87ad0', leg='#6a4a7a', hair='#eceaf0', style='bun', sock=('#ffffff', '#f0a0c0'), face='calm', sleeve='long', skirt='#7a5aa8', brow='#c4c0cc')
MAYOR = {**WD.MAYOR, 'top': '#7a2438'}
E0 = 1.62
def actor(k, face=None, s=1.7, par=None, cap_=False):   # a Doll that can act: big eyes, blink, moving brows
    c = dict(FOLK[k % 8] if isinstance(k, int) else k); c.update(dict(face=face) if face else {}); c = {a: b for a, b in c.items() if b != ''}; soft = c['face'] == 'flat' and not isinstance(k, int) and k in (KID, GPA, LADY); c.update(dict(face='calm') if soft else {}); d = Doll(**c); d.say('line') if soft else 0; d.k = s; d.root.scale = (d.sc * s,) * 3; d.root.parent = par; d.ph = RG(int(abs(hash(str(sorted(c))) % 9999))).random() * 3
    for e in d.eye: e.scale = (E0, 1, E0); e.location.x *= 1.22; e.location.z -= .004
    d.br = [e for e in d.head.children if e.type == 'EMPTY' and abs(abs(e.location.x) - .063) < .002 and e.location.z > .2]; [setattr(e.location, 'z', e.location.z + .004) for e in d.br]; [setattr(e, 'scale', (1.15, 1, 1.15)) for e in d.br]; [setattr(e.location, 'x', e.location.x * 1.2) for e in d.br]
    if cap_: flatcap(d)
    return d
def act(d, u, sad=0., open_=1., bl=True, look=0.):   # sad 0..1 (brows up in the middle)
    if sad >= .85: d.say('frown')
    q = (u + d.ph) % 2.9; k = (1 - .92 * math.exp(-((q - .12) / .05) ** 2) if bl else 1) * open_; [setattr(e, 'scale', (E0, 1, E0 * max(.07, k))) for e in d.eye]
    for e in d.br: g = -1 if e.location.x < 0 else 1; e.rotation_euler = (0, g * .62 * sad, 0)
def flatcap(d):
    m = T('#7a6244', rough=.9, coat=0); blob(.205, .215, .066, m, (0, .0, .318), .8, d.head); blob(.155, .11, .018, m, (0, -.185, .285), .85, d.head); blob(.024, .024, .012, m, (0, 0, .388), 1, d.head); return d
def m_cap(): return fuse('capo', lambda: (blob(.205, .215, .066, T('#7a6244', rough=.9, coat=0), (0, 0, .03), .8), blob(.155, .11, .018, T('#7a6244', rough=.9, coat=0), (0, -.185, 0), .85)))
def lantern_(s=1., lit=True):   # Grandpa's lamp. .lit(k)
    e = empty(); e.scale = (s,) * 3; k = T('#3a3230', rough=.4, metallic=.6); P = [cyl(.9, .22, k, (0, 0, 0)), cyl(.85, .2, k, (0, 0, 2.3), r2=.6), cyl(.5, .5, k, (0, 0, 2.6), r2=.1)] + [cyl(.06, 2.2, k, (.75 * cos(a), .75 * sin(a), 1.15)) for a in np.arange(4) * pi / 2 + .78]; on = blob(.60, .60, .85, T('#ffb84a', em=7.), (0, 0, 1.15), 1); off = blob(.60, .60, .85, T('#8f9aa8', rough=.15, coat=.8), (0, 0, 1.15), 1); [hold(o, e) for o in P + [on, off]]; on.visible_shadow = False; l = point((0, 0, 1.15), 0, '#ffb45a', .5); hold(l, e); e['p'] = 1.
    def lit_(q): vis(on, q > .05); vis(off, q <= .05); on.scale = (max(.05, q),) * 3; l.data.energy = e['p'] * q
    lit_(1 if lit else 0); return e, lit_
def signboard(lines, w=5., h=3.2, s=1., par=None, loc=(0, 0, 0), yaw=0., ink='#3a2418', size=.62, face='#fff6df'):
    e = empty(loc, par); e.rotation_euler = (0, 0, yaw); e.scale = (s,) * 3; old = set(bpy.data.objects); B_((w, .22, h), face, (0, 0, 3.0 + h / 2), .06); B_((w + .4, .16, h + .4), '#9a6234', (0, .08, 3.0 + h / 2), .06); [B_((.26, .26, 3.4), '#9a6234', (g * w * .36, .1, 1.6)) for g in (-1, 1)]; n = len(lines)
    for i, q in enumerate(lines): t, c = q if isinstance(q, tuple) else (q, ink); word(t, size, c, (0, -.16, 3.0 + h * (1 - (i + .62) / (n + .15))), deep=.01)
    [hold(o, e) for o in bpy.data.objects if o not in old and o.parent is None and o is not e]; return e
class Folk(Crowd):
    def __init__(s, par, *a, **k): super().__init__(*a, **k); [setattr(e, 'parent', par) for e in s.g]
# --- the town ---------------------------------------------------------------------------------------------------------------------
XS, YS = (-26.5, -17.5, -8.8, 8.8, 17.5, 26.5), np.arange(-38, 62, 9.2)
def town(tn, r=None, skip=(), grass_=True, lit=False):
    r = RG(4); rd = T('#f6e2b4', rough=.95, coat=0); hold(rbox((6.4, 116, .9), rd, (0, 10, .08), bev=.3), tn); [hold(rbox((62, 2.6, .8), rd, (0, y, .08), bev=.3), tn) for y in YS[1::3] + 4.6]; H = []
    for i, x in enumerate(XS):
        for j, y in enumerate(YS):
            if (i, j) in skip or (x > 0 and 24 < y < 46 and x < 24) or r.random() < .05: continue
            o = put(m_house((i * 7 + j * 5) % 24), x + r.uniform(-.6, .6), y + r.uniform(-.7, .7), .3, (pi / 2 if x < 0 else -pi / 2) if abs(x) < 9 else r.choice([0, 0, pi / 2]), r.uniform(1.65, 2.15), tn); H.append(o)
    c, b = church(); c.parent = tn; c.location = (15.5, 34, .2); c.rotation_euler = (0, 0, -pi / 2); c.scale = (.95,) * 3
    lp = lamp_post(); many('lp', lp, [(g * 3.7, y, .3) for g in (-1, 1) for y in np.arange(-44, 66, 13.)], 1.35, None, 0, 0, tn)
    po = fuse('post', lambda: (cyl(.11, 1.7, T('#ffffff', rough=.5), (0, 0, .85)), ball(.17, T('#e23b3b', rough=.4), (0, 0, 1.75), 12))); many('ps', po, [(g * 4.3, y, .2) for g in (-1, 1) for y in np.arange(-47, 67, 3.2)], 1., np.zeros(2 * len(np.arange(-47, 67, 3.2))), 0, 0, tn); rp = T('#d8a860', rough=.9, coat=0)
    for g in (-1, 1): Q = np.array([(g * 4.3, y, 1.62 - .22 * sin(pi * ((y + 47) % 3.2) / 3.2)) for y in np.arange(-47, 67.01, .4)]); hold(mesh('rope', rings(Q, np.full(len(Q), .07), 6), grid_faces(len(Q), 6), rp), tn)
    n = 130; Q = np.c_[r.uniform(-31, 31, n), r.uniform(-44, 64, n)]; hp = np.array([(h.location.x, h.location.y) for h in H]); q = (cKDTree(hp).query(Q)[0] > 4.) & (np.abs(Q[:, 0]) > 5.6) & (np.hypot(Q[:, 0] - 15, Q[:, 1] - 34) > 11); Q = Q[q]; [many(f'tt{i}', m_tree(i), np.c_[Q[i::5], 0 * Q[i::5, 0]], r.uniform(1.0, 1.7, len(Q[i::5])), None, 0, i, tn) for i in range(5)]
    if grass_: n = 2600; P = np.c_[r.uniform(-33, 33, n), r.uniform(-47, 68, n), np.full(n, .1)]; P = P[np.abs(P[:, 0]) > 4.4]; hold(grass(P, .75, ('#c98a34', '#f4c468'), 3), tn)
    return H, b
def tailtown(d, sleep=False):   # Uncle Terry's place, four parts down the tail. Returns group, Terry, chair group, cup
    e = empty((0, .4, .50), d.tl[5]); e.scale = (1 / d.S,) * 3; h = put(m_house(3), 0, 6.5, -.1, 0, 2.3, e); B_s = signboard(['FOR RENT', ('TAKEN', '#e23b3b')], 3.4, 2.2, .8, e, (-5.4, 2.5, -.3), .25, size=.66); ch = empty((1.6, -1.2, 0), e); ch.rotation_euler = (0, 0, -.25); cl = stripes('dk', '#2f8ae6', '#ffffff', 2.6, 0, .8); wd = T('#c98a4a', rough=.6)
    q = rbox((1.5, .10, 2.6), cl, (0, .75, 1.5), (-.75, 0, 0), bev=.3); q2 = rbox((1.5, 1.5, .10), cl, (0, -.55, .72), (.10, 0, 0), bev=.3); L = [q, q2] + [cap((g * .8, -1.3, .05), (g * .8, 1.5, 2.35), .07, .07, wd) for g in (-1, 1)] + [cap((g * .8, 1.3, .05), (g * .8, -1.3, .85), .07, .07, wd) for g in (-1, 1)]; [hold(o, ch) for o in L]; t = actor(TERRY, 'smug', 1.9, ch); t.at(0, -.35, -.05)
    k = T('#1a1416', rough=.15, coat=1); [blob(.052, .012, .036, k, (g * .066, -.185, .185), .8, t.head) for g in (-1, 1)]; hold(curve([(-.16, -.16, .195), (0, -.19, .197), (.16, -.16, .195)], .007, k), t.head); m = T('#6a3a1a', rough=.35, coat=.3); [lock((g * .008, -.172, .120), (g * .105, -.160, .100), .032, m, t.head) for g in (-1, 1)]
    cup = empty(); [hold(o, cup) for o in (cyl(.085, .13, T('#ffffff', rough=.3, coat=.5), (0, 0, 0), r2=.10), cyl(.085, .01, T('#a8622a', rough=.2), (0, 0, .062)))]; bag(cup, t, 'R', (0, -.10, -.28), (1.55, 0, 0)); um = empty((-2.3, .8, 0), e); [hold(o, um) for o in (cyl(.07, 5.2, T('#ffffff'), (0, 0, 2.6)), lathe('um', [(2.5, 4.3), (1.6, 4.9), (.6, 5.25), (.01, 5.35)], stripes('ums', '#ff5a7a', '#fff3a8', 1.2, 0, .7), 8))]
    for i, (x, y) in enumerate(((5.2, -1), (5.9, .6))): f = empty((x, y, 0), e); f.rotation_euler = (0, 0, .6 * i); pk = T('#ff7ab0', rough=.35, coat=.4); [hold(o, f) for o in (cyl(.05, 1.3, pk, (0, 0, .65)), blob(.40, .58, .34, pk, (0, 0, 1.45), 1), curve([(0, -.45, 1.5), (0, -.75, 1.9), (0, -.55, 2.4), (0, -.85, 2.5), (0, -.98, 2.3)], .09, pk))]
    return e, t, ch, cup, h
def sit(t, u=0., arm=.6): t.pose(arm=((1.05 + .25 * sin(u * 2), .05), (.35, .25)), fore=((1.0, .2), (.5, .2)), leg=(1.35, 1.35), shin=(.9, .9), body=(-.45, 0, 0), head=(.35, 0, 0), up=.18)
def den(d, lit=True, gp=True):   # deck, cabin and lamp in the cup of her good ear
    e = empty((-.04, -.80, .30), d.ear['R']); k = d.S * 1.22 / 1.65; e.scale = (1 / k,) * 3; e.rotation_mode = 'QUATERNION'; d.ears(); e.rotation_quaternion = d.ear['R'].rotation_euler.to_quaternion().inverted(); wd = T('#b8824a', rough=.7, coat=0); hold(cyl(9.5, .8, wd, (0, 0, -.45)), e); [hold(B_((.06, 18, .04), '#8a5a30', (x, 0, -.03)), e) for x in np.arange(-8, 8.1, 1.3)]; put(m_house(6), 2.0, 3.2, 0, -.12, 3.0, e)
    for a in np.linspace(-pi * .98, -.02, 17): hold(cyl(.10, 1.5, T('#ffffff'), (9.1 * cos(a), 9.1 * sin(a), .7)), e)
    hold(mesh('rl', rings(np.array([(9.1 * cos(a), 9.1 * sin(a), 1.5) for a in np.linspace(-pi * .98, -.02, 40)]), np.full(40, .11), 8), grid_faces(40, 8), T('#ffffff')), e); hold(cyl(.16, 7., wd, (-5.6, -3.4, 3.5)), e); hold(cap((-5.6, -3.4, 6.8), (-4.0, -4.2, 7.2), .12, .12, wd), e); L, lit_ = lantern_(1.25, lit); L.location = (-5.6, -3.4, 7.0); L.parent = e; L['p'] = 9000.; lit_(1 if lit else 0)
    for g in (-1, 1): hold(cap((g * .7 - 1, -9.4, .2), (g * .7 - 1, -12.5, -26), .09, .09, T('#d8a860', rough=.9)), e)
    [hold(cap((-1.7, -9.5 - .118 * q, -q), (-.3, -9.5 - .118 * q, -q), .08, .08, wd), e) for q in np.arange(.8, 26, 1.1)]; g = actor(GPA, None, 2.3, e, True) if gp else None; (g.at(-3.4, -5.2, 0), g.pose()) if gp else 0; return e, g, lit_, L
class Place:
    def __init__(s, mode='day', town_=True, tail=True, den_=True, lit=False, gp=True, sea=False, land=True, trees=15000, skip=(), clear=(), dens=1., clouds=True, moonp=None, grass_=True, gap=100.):
        heaven(mode); s.mode = mode; ground(sea) if land else 0; woods(trees, gap, clear) if trees and not sea else 0; s.d = d = Dog(22., dens); s.tn = empty((0, 0, TOP), d.bod); s.tn.scale = (1 / d.S,) * 3; s.H = []
        if town_: s.H, s.bell = town(s.tn, skip=skip, grass_=grass_)
        if tail: s.tl, s.terry, s.chair, s.cup, s.thouse = tailtown(d); sit(s.terry)
        if den_: s.den, s.gp, s.lit, s.lan = den(d, lit, gp)
        if mode == 'night': stars(moonp=moonp)
        elif clouds: [cumulus(k % 4, *p) for k, p in enumerate(((-900, 1800, 620, 190), (700, 2100, 760, 230), (-100, 2700, 900, 280), (1500, 1500, 640, 200), (-1900, 1200, 700, 220), (1800, -300, 600, 180), (-1700, -500, 560, 170), (-700, -1900, 600, 190), (800, -2100, 700, 220), (0, -2800, 900, 280)))]
    def go(s, u, T_=1.7, ph0=0., run=False, y0=0.):   # walk on for u seconds
        ph = ph0 + u / T_; d = s.d; (d.run if run else d.walk)(ph); d.root.location.y = y0 - (d.RSP if run else d.SP) * u / T_; a = 2 * pi * ph; d.neck(.80 + (.05 if not run else -.25 + .10 * 0) + .04 * sin(2 * a), .02 * sin(a)); d.look(.03 * sin(a), .05 * sin(2 * a + 1) * (1 if not run else 2), .03 * sin(a + .5)); d.ears(.06 * sin(2 * a), (.10 if not run else .55) * (1 + sin(2 * a)), .05 * sin(2 * a)); return ph
