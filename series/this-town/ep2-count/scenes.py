"""In this town, every night at nine, everybody is counted: 41. Then one night there are 42. The boy telling the story is the extra one, and he doesn't know."""
import sys, os; HD = os.path.dirname(os.path.abspath(__file__)); os.environ['EPB'] = HD + '/build'; sys.path.insert(0, os.path.join(HD, '..')); from town3d import *; from home3d import _boards, _brick, _check, _paper; import town3d as T3
import json; TM = json.load(open(HD + '/timing.json')); AT = TM['at']
CUT = [(n, a, (TM['shots'] + [[0, TM['end']]])[i + 1][1]) for i, (n, a) in enumerate(TM['shots'])]; T0 = {n: a for n, a, _ in CUT}; WT = lambda w, k=0: [q[1] for q in TM['words'] if q[0].strip('.,!?').lower() == w][k]
strand = lock; PI = math.pi; WARM = '#ffb45a'
# --- people: everybody wears their number and carries a lantern, except one ----------------------------------------------------
BOY = dict(skin='#f2cbae', top='#5fa79c', leg='#5fa79c', hair='#14110f', style='mop', sleeve='long', sock=('#ffffff', '#dfe8ea'), face='calm')
DAD = dict(skin='#e6ae86', top='#3f5240', leg='#2c2824', hair='#5a3018', style='side', sleeve='long', sock=('#c9a13a', '#5a3018'))
MUM = dict(skin='#efc09a', top='#a8324a', leg='#4a2030', hair='#7a3418', style='bun', sleeve='long', sock=('#ffffff', '#a8324a'), skirt='#7a2438')
PIM = dict(skin='#ead9ca', top='#2b2b3a', leg='#1c1c26', hair='#9a9aa4', style='side', hat='top', sleeve='long', sock=('#8a5ac0', '#2b2b3a'), face='scared', sc=1.1)
FOLK = [dict(skin='#8a5434', top='#c8742c', leg='#33304a', hair='#1c1512', style='bun', sleeve='long', sock=('#fff3a8', '#3f9a42'), skirt='#8a4a1c'), dict(skin='#f3c6a0', top='#3f7f8a', leg='#4a3a2c', hair='#c9c5bc', style='side', beard='#d8d4ca', sleeve='long', sock=('#5b7fe0', '#ffffff')), dict(skin='#e0a070', top='#6a4a8e', leg='#2a2e44', hair='#20140e', style='long', sleeve='long', sock=('#ff9d3c', '#ffffff')),
        dict(skin='#6e4028', top='#2f62a6', leg='#d8d0c0', hair='#14100e', style='mop', hat='cap', sleeve='long', sock=('#e23b3b', '#ffd23c')), dict(skin='#f0b88c', top='#d8cfc0', leg='#9a4434', hair='#d8983a', style='long', sleeve='long', sock=('#b06be0', '#ffffff')), dict(skin='#c98a5c', top='#b8443a', leg='#33415c', hair='#3a2418', style='mop', hat='night', sleeve='long', sock=('#3f9a42', '#ffffff')),
        dict(skin='#f4d0b4', top='#7a8a3a', leg='#4a3a2c', hair='#b8502a', style='spike', sleeve='long', sock=('#ffffff', '#3f7fd0'), sc=.84), dict(skin='#a86a44', top='#c84a7a', leg='#2a2e44', hair='#2a1a12', style='bun', sleeve='long', sock=('#ffd23c', '#ffffff'), sc=.8)]
SCARF = ['#e2506a', '#ffc22e', '#4a9a6a', '#d8dce8', '#e8894a', '#4fb5c0', '#8a5ac0', '#c83a3a']
def par(o, p): o.parent = p; return o
def scarf(d, col, tail=1):
    m = stripes('sc' + col, col, '#f4ead6', 13, 0, .95, wool=1); par(rbox((.40, .36, .085), m, (0, -.005, .535), bev=.45), d.body)
    if tail: q = par(rbox((.10, .045, .26), m, (.10, -.155, .40), bev=.3), d.body); q.rotation_euler = (.06, -.10, 0)
def badge(d, n):
    par(rbox((.215, .018, .165), T('#fff8e8', rough=.5), (-.075, -.133, .30), bev=.3), d.body); par(text3d(str(n), .150, T('#1a1614', rough=.6, coat=0), (-.075, -.1435, .298), (PI / 2, 0, 0)), d.body)
def specs(d):
    k = T('#c9a13a', rough=.25, metallic=.8)
    for g in (-1, 1): o = Tube('sp', np.array([(g * .064 + .044 * math.cos(a), -.176, .183 + .044 * math.sin(a)) for a in np.linspace(0, 2 * PI, 25)]), np.full(25, .0055), k, 8).o; par(o, d.head); par(curve([(g * .108, -.176, .19), (g * .165, -.10, .195), (g * .172, .02, .19)], .005, k), d.head)
    par(curve([(-.022, -.177, .188), (0, -.180, .194), (.022, -.177, .188)], .005, k), d.head)
def tash(d, col): [par(strand((g * .008, -.172, .118), (g * .100, -.160, .092), .028, T(col, rough=.32, coat=.4), d.head), d.head) for g in (-1, 1)]
def lantern(s=1., lit=1):
    e = empty(); e.scale = (s,) * 3; k = T('#2a2420', rough=.4, metallic=.6); g = T(WARM, em=5.5 if lit else .02); P = [cyl(.070, .024, k, (0, 0, -.245)), cyl(.062, .02, k, (0, 0, -.085), r2=.05), cyl(.05, .05, k, (0, 0, -.055), r2=.012), blob(.034, .034, .055, g, (0, 0, -.17), 1)] + [cyl(.0065, .16, k, (.056 * math.cos(a), .056 * math.sin(a), -.165)) for a in np.arange(4) * PI / 2 + .78]; [par(o, e) for o in P]; par(curve([(-.03, 0, -.035), (0, 0, .012), (.03, 0, -.035)], .006, k), e); return e
def lamp_(d, sd='R', a=.95, power=0):   # lantern in the hand, always hanging straight down (a = arm + forearm angle)
    e = lantern(); par(e, d.fore[sd]); e.location = (0, 0, -.275); e.rotation_euler = (a, 0, 0); d.lan = e
    if power: l = point((0, -.02, -.17), power, WARM, .05); par(l, e)
    return e
def person(k, num=None, col=None, lamp=True, power=0, face='flat', **kw):
    c = dict(FOLK[k % 8] if isinstance(k, int) else k); c['face'] = face or c.get('face', 'flat'); c.update(kw); d = Doll(**c)
    if num: badge(d, num)
    if col is not False: scarf(d, col or SCARF[(num or 3) % 8])
    if lamp: lamp_(d, power=power)
    d.pose(arm=((.35, .02), (0, .05)), fore=((.6, 0), (.1, 0))); return d
def dad(face='flat', **k): d = person(DAD, 1, '#ffc22e', face=face, **k); tash(d, '#5a3018'); specs(d); return d
def mum(face='scared', **k): return person(MUM, 41, '#d8dce8', face=face, **k)
def boy(**k):
    d = Doll(**{**BOY, **k}); wh = T('#ffffff', rough=.4); [par(blob(.013, .006, .013, wh, (0, -.128, z), 1), d.body) for z in (.18, .27, .36)]; [par(rbox((.10, .02, .05), T('#e8f2f0', rough=.6), (g * .06, -.130, .455), (0, g * .45, 0), bev=.3), d.body) for g in (-1, 1)]; d.pose(arm=((0, .04), (0, .04)), fore=((.1, 0), (.1, 0))); return d
def idle(d, t, s=0, lamp=True, head=(0, 0, 0), **k): d.pose(arm=((.35 + .02 * math.sin(t * 1.3 + s), .02), (.02 * math.sin(t + s), .05)) if lamp else ((.03 * math.sin(t * 1.2 + s), .04), (-.03 * math.sin(t * 1.2 + s), .04)), fore=((.6, 0), (.1, 0)) if lamp else ((.1, 0), (.1, 0)), head=(head[0], head[1] + .012 * math.sin(t * .9 + s), head[2] + .02 * math.sin(t * .7 + 2 * s)), up=.004 * math.sin(t * 2.2 + s), **k)
def facing(d, x, y): p = d.root.location; return math.atan2(x - p.x, -(y - p.y))   # yaw that looks at a place
class Breath:   # little clouds from every mouth that is alive. The boy has none
    def __init__(s, D, seed=1, a=.17):
        s.a = a; m = M('breath'); lw = m.new('LayerWeight', i_Blend=.5); oi = m.new('ObjectInfo'); f = m.math('MULTIPLY', m.math('POWER', m.math('SUBTRACT', 1, lw.outputs['Facing']), 2.6), oi.outputs['Alpha']); e = m.new('Emission', i_Color=C('#b9c8ea'), i_Strength=.34); tr = m.new('BsdfTransparent'); x = m.new('MixShader'); m.l.new(f, x.inputs[0]); m.l.new(tr.outputs[0], x.inputs[1]); m.l.new(e.outputs[0], x.inputs[2]); m.l.new(x.outputs[0], m.out.inputs[0]); s.D, s.r = D, RG(seed).uniform(0, 1, len(D)); s.o = [[ball(.1, m.m, (0, 0, -9), 16) for _ in range(3)] for _ in D]; [setattr(o, 'visible_shadow', False) for q in s.o for o in q]
    def up(s, t, stop=1e9):
        for d, r, q in zip(s.D, s.r, s.o):
            f = ((t / 2.5 + r) % 1) / .62; p = d.root.location; y = d.root.rotation_euler[2] + d.head.rotation_euler[2]; k = d.sc
            for j, o in enumerate(q): g = f - j * .10; on = 0 < g < 1 and t - g * 1.55 < stop; o.hide_render = not on; o.location = (p.x + math.sin(y) * k * (.23 + .34 * g + .02 * j), p.y - math.cos(y) * k * (.23 + .34 * g), p.z + k * (1.12 + .02 * j + .16 * g * g)); z = k * (.018 + .060 * g + .010 * j); o.scale = (z * 1.2, z, z * .9); o.color = (1, 1, 1, s.a * max(0, math.sin(PI * min(1, max(0, g)))) ** .8)
# --- the square --------------------------------------------------------------------------------------------------------------
def _cob(n):   # rounded cobbles, no two the same grey
    A, h = _brick(n, '#59607c', '#8088a4', '#171a28', 14, 13, .13, .5, 5); f = fbm(n, 1.6, 6, 6); return A * (1 + .10 * f[..., None]), np.clip(gaussian_filter(h, 7, mode='wrap') * .9 + .05 * f, 0, 1)
def wood(k='a', c=('#3a2418', '#6a4428')): return tex('wd' + k, paint('wd' + k, lambda n: _boards(n, c[0], c[1], 6, 9)), .7, .7, .6, .012, dirt=.35)
def slate(c1, c2, k): return tex('sl' + k, paint('sl' + k, lambda n: _brick(n, c1, c2, '#0c0c14', 14, 9, .05, .5, 8)), .55, .55, .8, .03, dirt=.4)
def window(e, x, y, z, w=.52, h=.72, lit=1, col='#ffb050', bars=False, sill=True):   # in the house's own space, front = -y
    fr = T('#efe4cc', rough=.6, coat=0); g = T(col, em=2.1 if lit == 1 else 1.0) if lit else T('#141c34', rough=.08, coat=.6); P = [rbox((w + .12, .08, h + .12), fr, (x, y, z), bev=.15), rbox((w, .10, h), g, (x, y - .012, z), bev=.02), rbox((.035, .125, h), fr, (x, y - .012, z)), rbox((w, .125, .035), fr, (x, y - .012, z + h * .12))]
    if sill: P += [rbox((w + .24, .20, .06), wood(), (x, y - .06, z - h / 2 - .08), bev=.2)] + [rbox((.17, .05, h + .06), T('#2f4a5a' if int(x * 10) % 2 else '#5a2a30', rough=.7, coat=0), (x + q * (w / 2 + .15), y - .035, z), (0, 0, q * -.25), bev=.15) for q in (-1, 1)]
    [par(o, e) for o in P]
def thouse(x, y, yaw=0, w=3.4, fl=2, wall='#c9b48e', roof=0, seed=0, door='#5a2a30', lean=0., lit=None, noup=False):   # old crooked house: each floor sticks out over the one below, black beams, steep roof
    r = RG(seed + 11); e = empty((x, y, 0)); e.rotation_euler = (lean * .5, lean, yaw); W = paint_('wl' + wall, wall, wall, .5, (.75, .9), dirt='#3a3226'); B = wood(); D = 3.0; P = []; z = 0; fh = 2.0
    for f in range(fl):
        o = f * .20; ww = w + o * .9; P += [rbox((ww, D + o * 2, fh), W, (0, 0, z + fh / 2), bev=.01)]; yf = -(D / 2 + o) - .02; P += [rbox((ww + .10, .12, .16), B, (0, yf, z + .08), bev=.15), rbox((ww + .10, .12, .14), B, (0, yf, z + fh - .07), bev=.15)] + [rbox((.14, .12, fh), B, (q, yf, z + fh / 2), bev=.15) for q in (-ww / 2 + .05, ww / 2 - .05, *((0,) if f else (-.28 - .3,)))]
        if f:
            P += [rbox((.10, .10, 1.05), B, (s * (ww / 2 - .28), yf, z + .55), (0, s * -.42, 0), bev=.15) for s in (-1, 1)] if fl < 9 else []; P += [rbox((.16, o + .24, .16), B, (q, yf + .20, z - .10), (.5, 0, 0), bev=.2) for q in (-ww / 2 + .2, 0, ww / 2 - .2)]
            if not (noup and f == fl - 1):
                for s in (-1, 1): window(e, s * ww * .25, yf - .02, z + 1.10, lit=(r.random() < .62) if lit is None else lit, col='#ffb050' if r.random() < .8 else '#ff9440')
        else:
            dx = -w * .24 if seed % 2 else w * .24; wx = -dx * 1.02; window(e, wx, yf - .02, 1.12, .82, .82, (r.random() < .75) if lit is None else lit); P += [rbox((.92, .10, 1.72), B, (dx, yf, .86), bev=.1), rbox((.74, .14, 1.58), T(door, rough=.5, coat=.2), (dx, yf - .01, .80), bev=.06), rbox((.30, .16, .30), T('#ffb050', em=1.6), (dx, yf - .01, 1.28), bev=.1), ball(.04, T('#e8b93a', metallic=.7, rough=.25), (dx + .27, yf - .11, .78), 12), rbox((1.1, .55, .14), T('#4a4e60', rough=.9, coat=0), (dx, yf - .28, .07), bev=.15)] + [rbox((.60, .15, .03), B, (dx, yf - .015, q)) for q in (.35, .95)]
            l = lantern(1.5); l.location = (dx + .66, yf - .24, 1.80); P += [l, rbox((.03, .30, .03), T('#2a2420', metallic=.6), (dx + .66, yf - .12, 1.82))]
        z += fh
    o = (fl - 1) * .20; ww = w + o * .9 + .1; hd = D / 2 + o; gh = ww * .78; P += [mesh('gb', [(-ww / 2, -hd, z), (ww / 2, -hd, z), (0, -hd, z + gh), (-ww / 2, hd, z), (ww / 2, hd, z), (0, hd, z + gh)], [(0, 1, 2), (4, 3, 5)], W, False)]; RF = slate(*[('#2c3350', '#4a5478', 'b'), ('#4a2a30', '#74444a', 'r'), ('#26403e', '#446862', 'g')][roof % 3]); a = math.atan2(gh, ww / 2); L = math.hypot(gh, ww / 2) + .42
    P += [rbox((L, 2 * hd + .55, .12), RF, (s * (ww / 4 + .11), 0, z + gh / 2 - .10), (0, s * a, 0), bev=.2) for s in (-1, 1)] + [rbox((L, .10, .20), B, (s * (ww / 4 + .11), -hd - .27, z + gh / 2 - .10), (0, s * a, 0), bev=.15) for s in (-1, 1)]; P += [rbox((.10, .08, gh * .8), B, (0, -hd - .03, z + gh * .4), bev=.1), rbox((.5, 1.0 if False else .5, 1.5), slate('#5a3a34', '#7a5248', 'c'), (ww * .28, .3, z + gh * .75), bev=.05), rbox((.62, .62, .12), T('#2a2a34', rough=.9), (ww * .28, .3, z + gh * .75 + .78), bev=.2)]
    window(e, .0, -hd - .03, z + gh * .30, .40, .46, r.random() < .5, sill=False); [par(q, e) for q in P]; e['top'] = z; return e
def tower(x=0, y=15, hour=9.):   # the town clock
    e = empty((x, y, 0)); S_ = slate('#4a5068', '#6e748e', 'st'); B = wood(); P = [rbox((3.6, 3.6, 10), S_, (0, 0, 5), bev=.02), rbox((4.1, 4.1, .4), T('#3a3f56', rough=.9), (0, 0, 10.1), bev=.2), rbox((3.9, 3.9, 3.6), S_, (0, 0, 12.0), bev=.02), rbox((4.4, 4.4, .35), T('#3a3f56', rough=.9), (0, 0, 13.9), bev=.2)]; RF = slate('#2c3350', '#4a5478', 'b')
    P += [mesh('sp', [(-2.3, -2.3, 14), (2.3, -2.3, 14), (2.3, 2.3, 14), (-2.3, 2.3, 14), (0, 0, 19.5)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], RF, False), cyl(.05, 1.6, T('#c9a13a', metallic=.8, rough=.3), (0, 0, 20)), cyl(1.62, .16, T('#2a2420', rough=.4, metallic=.5), (0, -1.98, 12.0), (PI / 2, 0, 0)), cyl(1.46, .22, T('#ffe2a0', em=1.5), (0, -1.98, 12.0), (PI / 2, 0, 0))]; k = T('#17120f', rough=.6, coat=0)
    for i in range(12): a = i * PI / 6; P.append(rbox((.07 if i % 3 else .12, .05, .26 if i % 3 else .38), k, (1.22 * math.sin(a), -2.11, 12.0 + 1.22 * math.cos(a)), (0, a, 0)))
    s = [empty((0, -2.13, 12.0), e) for _ in range(2)]; par(rbox((.13, .05, .92), k, (0, 0, .40), bev=.2), s[0]); par(rbox((.09, .05, 1.28), k, (0, -.03, .56), bev=.2), s[1]); P.append(cyl(.12, .12, k, (0, -2.14, 12.0), (PI / 2, 0, 0))); [par(q, e) for q in P]; [window(e, q, -1.84, z, .5, .9, 1, sill=False) for q, z in ((0, 4.6), (0, 7.4))]
    def hands(h): s[0].rotation_euler = (0, h * PI / 6, 0); s[1].rotation_euler = (0, (h % 1) * 2 * PI, 0)
    hands(hour); e['h'] = 1; return hands
def skyline(sg=1):   # rows of dark roofs behind the square, so the town never ends
    r = RG(6 + sg); m, w = T('#1b2350', rough=1., coat=0), T('#ffb050', em=1.0)
    for row_, (y, n) in enumerate(((21, 13), (27, 15))):
        for i in range(n):
            x = (i - (n - 1) / 2) * 3.3 + r.uniform(-.5, .5); W_, H_ = r.uniform(3.0, 4.2), r.uniform(4.5, 7.5) + row_ * 2; g = W_ * r.uniform(.6, .95); Y = sg * (y + r.uniform(-1, 1)); f = Y - sg * .02
            mesh('sk', [(x - W_ / 2, Y, 0), (x + W_ / 2, Y, 0), (x + W_ / 2, Y, H_), (x, Y, H_ + g), (x - W_ / 2, Y, H_)], [(0, 1, 2, 3, 4)], m, False); rbox((.5, .5, 1.4), m, (x + W_ * .27, Y + sg * .3, H_ + g * .7)); [rbox((.38, .05, .55), w, (x + q * W_ * .24, Y - sg * .04, z)) for q in (-1, 1) for z in np.arange(1.4, H_, 1.8) if r.random() < .45]
class Fog:   # low drifting sheets; on(t)
    def __init__(s, ys=(-6, -3, 1.5, 5, 9, 12), h=1.9, k=.42, w=34, x=0):
        s.v = []
        for i, y in enumerate(ys):
            m = M(f'fog{i}'); uv = m.new('UVMap', uv_map='uv'); mp = m.new('Mapping'); mp.inputs['Scale'].default_value = (2.6, .42, 1); m.l.new(uv.outputs[0], mp.inputs[0]); t = m.new('TexImage', image=image(noise_img())); m.l.new(mp.outputs[0], t.inputs[0]); sp = m.new('SeparateColor'); m.l.new(t.outputs[0], sp.inputs[0]); u = m.new('SeparateXYZ'); m.l.new(uv.outputs[0], u.inputs[0]); v = m.math('MULTIPLY', m.rng(u.outputs[1], 0, .18), m.math('POWER', m.math('SUBTRACT', 1, u.outputs[1]), 1.7)); a = m.math('MULTIPLY', m.math('MULTIPLY', m.rng(sp.outputs[0], .30, .75), v), k); e = m.new('Emission', i_Color=C('#7288c4'), i_Strength=.60); tr = m.new('BsdfTransparent'); x_ = m.new('MixShader'); m.l.new(a, x_.inputs[0]); m.l.new(tr.outputs[0], x_.inputs[1]); m.l.new(e.outputs[0], x_.inputs[2]); m.l.new(x_.outputs[0], m.out.inputs[0]); o = quad(f'fog{i}', [(x - w / 2, y, .01), (x + w / 2, y, .01), (x + w / 2, y, h), (x - w / 2, y, h)], m.m); o.visible_shadow = o.visible_diffuse = o.visible_glossy = False; s.v.append(mp.inputs['Location'])
    def up(s, t): [setattr(v, 'default_value', (.31 * i + t * .035 * (1 if i % 2 else -1), .13 * i, 0)) for i, v in enumerate(s.v)]
def moon(p=(-34, 90, 62), r=9.):
    m = M('moon'); n = m.new('TexNoise', i_Scale=1.4, i_Detail=4.); m.l.new(m.new('TexCoord').outputs['Object'], n.inputs[0]); e = m.new('Emission', i_Strength=1.25); m.l.new(m.mix(m.rng(n.outputs[0], .38, .62), C('#fff6dc'), C('#c9c2b4')), e.inputs[0]); m.l.new(e.outputs[0], m.out.inputs[0]); o = ball(r, m.m, p, 40); o.visible_diffuse = False; g = M('halo'); u = g.new('TexCoord'); d = g.new('VectorMath', operation='LENGTH'); g.l.new(u.outputs['Object'], d.inputs[0]); a = g.math('MULTIPLY', g.math('POWER', g.rng(d.outputs['Value'], 0, r * 2.9, 1, 0), 2.6), .55); e = g.new('Emission', i_Color=C('#b8c4ff'), i_Strength=1.); tr = g.new('BsdfTransparent'); x = g.new('MixShader'); g.l.new(a, x.inputs[0]); g.l.new(tr.outputs[0], x.inputs[1]); g.l.new(e.outputs[0], x.inputs[2]); g.l.new(x.outputs[0], g.out.inputs[0]); q = mesh('halo', [(r * 3 * math.cos(a), 0, r * 3 * math.sin(a)) for a in np.linspace(0, 6.283, 40, endpoint=False)], [tuple(range(40))], g.m, False); q.location = Vector(p) + Vector((0, 11, 0)); q.visible_diffuse = q.visible_shadow = q.visible_glossy = False
def night(moonp=(-34, 90, 62), r=9., power=1.15):
    s = start(sund=(-.45, .75, .8), power=power, col='#9fb4ff', zen='#0a1238', hor='#2f3c78', cloud=.30, k=.62, haze=300.); T3.W3.HAZE[:] = ['#27315e', 70.]; moon(moonp, r); SC_().view_settings.exposure = .55; return s
def leaves(c=(0, 0, 1.6), box=(5, 5, 1.8), n=26, seed=3): return [Fluff(c, box, n // 2, .055, seed + i, (.35, -.12, -.34), q) for i, q in enumerate(('#c8642a', '#8a3a24'))]
def square(clock=9., north=True, south=False, fog=True, lamps=True, front=True):   # crowd stands round (0, 2) looking south at the crate and the board; clock tower north, the boy's house south
    night(); g = tex('cob', paint('cob', _cob), .30, .55, .9, .05, dirt=.35, spec=.5, wet=.56); terrain('sq', lambda x, y: 0 * x, g, 1., 400, 60); WL = ['#c9b48e', '#b8886a', '#8fa09a', '#c4a0a0', '#a8a47c', '#9a92b0']; H_ = []
    if north: H_ += [(-6.2, 13.2, .10, 2, 0), (6.4, 13.4, -.12, 3, 1), (-10.6, 11.6, .5, 3, 2), (11.0, 11.8, -.5, 2, 3), (-9.6, 7.0, 1.35, 2, 4), (9.8, 7.4, -1.3, 3, 5), (-9.9, 2.6, 1.6, 3, 6), (9.9, 2.8, -1.6, 2, 7)]; tower(0, 15.5, clock); skyline(1)
    if south: H_ += [(-6.3, -12.6, PI - .15, 3, 8), (6.2, -12.8, PI + .15, 2, 9), (-10.2, -9.0, PI - .9, 2, 10), (10.2, -9.0, PI + .9, 3, 11), (-10.0, -3.6, 1.6, 2, 12), (10.0, -3.4, -1.6, 2, 13), (-2.6 - 1.0, -14.2, PI, 3, 14), (3.4, -14.4, PI, 3, 15)]; skyline(-1)
    [thouse(x, y, a, 3.3 + .3 * (i % 3), fl, WL[i % 6], i, i, ['#5a2a30', '#2a4a5a', '#3a5a3a'][i % 3], .022 * math.sin(i * 2.3)) for x, y, a, fl, i in H_]
    if lamps:
        for x, y in ((-5.2, 8.4), (5.4, 8.2), *(((-6.0, -1.0), (6.0, -1.2)) if front else ())): cyl(.06, 2.7, T('#1c2030', rough=.4, metallic=.5), (x, y, 1.35), r2=.045); l = lantern(2.6); l.location = (x, y, 3.25); point((x, y, 2.9), 26, WARM, .2)
    P = props(); F = Fog() if fog else None; return F
def props():   # barrels, crates, pumpkins, a cart
    w, k = wood('b', ('#4a3020', '#7a5232')), T('#2a2a34', rough=.5, metallic=.6)
    for x, y in ((-4.6, 4.8), (-5.2, 4.2), (4.9, 5.2), (5.6, -2.6), (-5.3, -3.0)): lathe('brl', [(.0, 0), (.27, 0), (.34, .22), (.36, .40), (.34, .58), (.27, .80), (0, .80)], w, 24).location = (x, y, 0); [par(cyl(q, .05, k, (0, 0, z)), empty((x, y, 0))) for z, q in ((.16, .335), (.64, .335))]
    for x, y, a, s in ((-4.4, 4.0, .3, .55), (5.4, 4.5, -.2, .6), (5.3, 4.6, .4, .4), (4.7, -3.2, .5, .6), (-4.6, -3.4, -.3, .5)): rbox((s, s, s), w, (x, y, s / 2 + (.6 if s == .4 else 0)), (0, 0, a), bev=.04)
    for x, y, s in ((-3.9, 4.5, .24), (-4.0, 3.6, .17), (4.6, 4.4, .22), (4.2, -2.7, .2), (-3.9, -3.0, .24), (4.4, 3.7, .15)): e = empty((x, y, s * .75)); [par(blob(s * .42, s * .50, s * .78, T('#d8742a', rough=.45), (s * .55 * math.cos(a), s * .55 * math.sin(a), 0), 1, n=12, m=16), e) for a in np.arange(8) * PI / 4]; par(cyl(s * .10, s * .5, T('#4a5a2a', rough=.8), (0, 0, s * .85)), e)
class Board:   # the count: a frame on legs with one big card that drops over the last. faces -y. .flip(k)
    def __init__(s, x, y, yaw, a, b, sc=1.):
        e = s.e = empty((x, y, 0)); e.rotation_euler = (0, 0, yaw); e.scale = (sc,) * 3; w, w2 = wood('b', ('#4a3020', '#7a5232')), wood(); P = [rbox((.12, .12, 2.55), w2, (g * .78, .10, 1.27), bev=.15) for g in (-1, 1)] + [rbox((1.72, .10, 1.98), w, (0, .06, 1.62), bev=.03), rbox((1.90, .22, .12), w2, (0, .04, 2.66), bev=.2), rbox((1.44, .05, .30), T('#17141c', rough=.9, coat=0), (0, -.01, 2.38), bev=.1), text3d('TOWN COUNT', .205, T('#f4ead6', rough=.9, coat=0), (0, -.045, 2.375), (PI / 2, 0, 0))]; [par(o, e) for o in P]; [setattr(par(lantern(1.3), e), 'location', (g * .92, -.16, 2.60)) for g in (-1, 1)]; [par(cyl(.028, .12, T('#c9a13a', metallic=.8, rough=.3), (g * .4, -.06, 2.16), (PI / 2, 0, 0)), e) for g in (-1, 1)]
        s.c = []
        for n, red in ((a, 0), (b, 1)): h = empty((0, -.045 - .035 * red, 2.13), e); par(rbox((1.34, .028, 1.24), T('#f6ecd2' if not red else '#f3dcc0', rough=.8, coat=0), (0, 0, -.62), bev=.4), h); par(text3d(str(n), 1.12, T('#1a1614' if not red else '#a81818', rough=.8, coat=0), (0, -.0165, -.64), (PI / 2, 0, 0)), h); s.c.append(h)
        s.flip(0)
    def flip(s, k):   # 0 = old number, 1 = new card has swung down over it
        k = 1 - (1 - k) ** 2 if k < 1 else 1; s.c[1].rotation_euler = (-(PI * .98) * (1 - k), 0, 0); vis(s.c[1], k > .001)
def crate(x, y, s=.55): return rbox((1.0, .8, s), wood('b', ('#4a3020', '#7a5232')), (x, y, s / 2), bev=.04)
def nm(i): n = 2 + (i * 7) % 38; return 36 if n == 23 else n   # nobody shares a number: 23 is Mister Pim's
def crowd(n=22, face='scared', power=0, boyat=(2.12, 0), seed=1, cols=9, mumat=True, folk=None, y0=0.):   # rows facing south; the boy at the right end, next to his mum
    r = RG(seed); D = []; k = 0; j = 0
    while len(D) < n:
        for i in range(cols):
            if len(D) >= n: break
            x = (i - (cols - 1) / 2) * 1.06 + (.5 if j % 2 else 0) + r.uniform(-.06, .06); y = y0 + j * 1.15 + r.uniform(-.08, .08)
            if j == 0 and abs(x - boyat[0]) < .5: continue
            q = len(D); f = face if isinstance(face, str) else face[q % len(face)]; mu = mumat and j == 0 and 0 < boyat[0] - x < 1.3; pm = j == 0 and i == 2
            d = mum() if mu else person(PIM, 23, '#8a5ac0', face='scared') if pm else person(q * 3 + j, nm(q), face=f); d.at(x, y, 0, 0); d.nm = 'mum' if mu else 'pim' if pm else ''; D.append(d)
        j += 1
    return D
def key(p, t, pw, col=WARM, s=1.2): return area(p, t, s, pw, col)
def shot(e0, e1, lens=(30, 30), sway=.010, a=0., b=1.):
    def f(u, k, foc=None, fs=2.4): q = eio(seg(k, a, b)); p, g = Vector(e0[0]).lerp(Vector(e1[0]), q), Vector(e0[1]).lerp(Vector(e1[1]), q); cam(p + hh(u, sway), g + hh(u, sway, 3), lerp(lens[0], lens[1], q), focus=foc, f=fs)
    return f
# --- shots -------------------------------------------------------------------------------------------------------------------
def hook():   # rushing past a row of frightened faces that all follow you
    F = square(); D = crowd(18, 'scared', cols=7, boyat=(9, 0), mumat=False); Bd = Breath(D[:7], a=.10); L = leaves((0, .6, 1.6), (3, .8, 1.2), 20); lt = [point((x, -.75, .75), 9, WARM, .15) for x in (-2.6, -1.0, .6, 2.2)]; key((-1, -3, 3.2), (0, 0, 1), 60, '#8fa8ff', 2)
    def up(u, k):
        q = eio(k) * .75 + k * .25; x = lerp(-1.35, 2.2, q); p = Vector((x, lerp(-.98, -1.55, q), lerp(1.02, 1.12, q)))
        for i, d in enumerate(D): idle(d, u + 1, i, head=(-.04, 0, max(-1., min(1., facing(d, p.x, p.y)))))
        F.up(u); Bd.up(u + 1); [l.up(u) for l in L]; cam(p + hh(u, .006), (x + .30 - .2 * q, 0.1, lerp(1.24, 1.20, q)), 23, roll=lerp(-5, 2, q), focus=(x + .3, -.1, 1.1), f=3.5)
    return up
def clock():
    F = square(8.985, south=False); k_ = T('#0c0c12', rough=.8, coat=0); B_ = []
    for i in range(9): e = empty(); e.scale = (.8,) * 3; [B_.append((e, [par(mesh('wg', [(0, 0, 0), (g * .55, .12, .05), (g * .62, -.10, .03), (0, -.22, 0)], [(0, 1, 2, 3)], k_, False), e) for g in (-1, 1)], i)) for _ in (0,)]; par(blob(.07, .20, .07, k_, (0, -.05, 0), 1), e)
    area((-4, 6, 9), (0, 13, 12), 3, 500, '#ffcf90'); c = shot(((-1.6, 1.2, 1.0), (.1, 15, 10.6)), ((-1.0, 3.4, 1.3), (.1, 15, 11.4)), (31, 38), .012)
    def up(u, k):
        F.up(u)
        for e, w, i in B_: f = u * 1.0 + i * .13; e.location = (-1.5 + 3.4 * f * math.cos(i * 1.7) + .3 * i, 12.2 - 2 * f, 13.0 + 1.6 * f * (1 + .3 * math.sin(i)) - .3 * (i % 3)); e.rotation_euler = (.2, 0, -math.cos(i * 1.7)); [setattr(q, 'rotation_euler', (0, g * .75 * math.sin(u * 26 + i), 0)) for q, g in zip(w, (-1, 1))]
        c(u, k)
    return up
def count():   # over dad's shoulder: he points at every single one
    F = square(); D = crowd(20, 'flat', cols=7, boyat=(3.18, 0)); K = boy(); K.at(3.18, 0, 0); crate(-.28, -2.6, .5); A = dad(); A.at(-.28, -2.6, .5, PI); Bd = Breath(D[:7]); key((-3, -5, 4), (0, 0, 1), 130, '#ffc080', 1.5); [point((x, -.7, .8), 7, WARM, .15) for x in (-1.5, 1.2)]; c = shot(((.25, -5.3, 2.05), (-.05, 1.2, 1.35)), ((.40, -4.8, 2.0), (.25, 1.2, 1.32)), (27, 29))
    def up(u, k):
        n = u / .30; i = int(n); f = eio(min(1, (n - i) * 2.2)); aim = lerp(-.75 + .38 * i, -.75 + .38 * (i + 1), f); A.pose(arm=((1.42 + .10 * math.sin(n * 2 * PI), .0), (.35, .05)), fore=((.10, 0), (1.35, 0)), head=(.05, 0, -aim * .5), body=(0, 0, -aim * .6)); A.root.rotation_euler = (0, 0, PI)
        [idle(d, u, i_, head=(-.05, 0, facing(d, -.55, -2.6) * .8)) for i_, d in enumerate(D)]; idle(K, u, lamp=False, head=(-.05, 0, .25)); F.up(u); Bd.up(u); c(u, k, (0, 0, 1), 6)
    return up
def bset(a=41, b=42, dad_=True, face='flat'):
    F = square(north=False, south=True); Bo = Board(.55, -4.4, PI, a, b); dad_ and crate(-.85, -4.3, .5); A = None
    if dad_: A = dad(face, lamp=False); A.at(-.80, -4.2, .5, PI - .1)
    key((2.4, -1.4, 3.3), (.3, -4.4, 1.5), 70, '#ffcb90', 1.2); key((-4, -1, 4), (0, -4.4, 1.5), 60, '#8fa8ff', 2); return F, Bo, A
def board():
    F, Bo, A = bset(); L = leaves((0, -3, 1.6), (3, 2, 1.6), 20); c = shot(((-.9, .4, 1.25), (0, -4.4, 1.72)), ((-.35, -.3, 1.35), (.05, -4.4, 1.72)), (31, 33))
    def up(u, k): A.pose(arm=((.1, .1), (1.5, -.15 + .04 * math.sin(u * 9))), fore=((.2, 0), (.15, 0)), head=(.04 * math.sin(u * 7), 0, -.35 + .5 * ss(u, .5, .9))); A.say('smile' if u > .5 else 'line'); Bo.flip(0); F.up(u); [l.up(u) for l in L]; c(u, k, (.2, -4.4, 1.7), 5)
    return up
def flip():
    F, Bo, A = bset(face='scared'); L = leaves((0, -3, 1.6), (3, 2, 1.6), 20, 5); tf = WT('there', 1) - T0['flip'] + .08; c = shot(((.05, -.75, 1.55), (.20, -4.4, 1.60)), ((.20, -1.25, 1.58), (.28, -4.4, 1.58)), (30, 32), .012, .2, 1)
    def up(u, k): f = seg(u, tf, tf + .22); b = .10 * math.exp(-max(0, u - tf - .22) * 7) * math.sin(max(0, u - tf - .22) * 26); Bo.flip(f); Bo.c[1].rotation_euler[0] += b * (f >= 1); q = ss(u, tf + .1, tf + .35); A.pose(arm=((.1 + 1.0 * q, .1), (.1 + 1.0 * q, .1)), fore=((.2 + 1.5 * q, 0), (.2 + 1.5 * q, 0)), head=(-.05 * q, 0, -.7), body=(-.10 * q, 0, 0)); A.say('o' if q > .3 else 'line'); F.up(u); [l.up(u) for l in L]; c(u, k, (.4, -4.4, 1.6), 5)
    return up
def stare():   # everybody looks at the one next to them
    F = square(); D = crowd(20, 'scared', cols=7, boyat=(1.06, 0)); K = boy(); K.at(1.06, 0, 0); Bd = Breath(D[:6]); [point((x, -.8, .8), 9, WARM, .15) for x in (-2.0, .1, 2.1)]; key((2, -3.5, 3.4), (0, 0, 1), 60, '#8fa8ff', 2); c = shot(((.25, -3.0, 1.38), (.25, .6, 1.16)), ((.35, -2.35, 1.34), (.35, .6, 1.12)), (29, 30))
    def up(u, k):
        for i, d in enumerate(D): g = 1 if i % 2 else -1; q = ss(u, .05 + .05 * (i % 4), .28 + .05 * (i % 4)) - 2 * ss(u, .58 + .04 * (i % 5), .80 + .04 * (i % 5)); idle(d, u, i, head=(0, 0, g * .85 * q))
        idle(K, u, lamp=False, head=(0, 0, .7 * ss(u, .1, .35) - 1.4 * ss(u, .65, .9))); F.up(u); Bd.up(u); c(u, k, (0, 0, 1.1), 4)
    return up
def above():   # 42 people exactly, 41 lanterns: one stands in the dark
    F = square(fog=False); D, r = [], RG(4); X = [(q * math.cos(a), q * math.sin(a) + 1) for q, n, o in ((1.15, 6, .2), (2.35, 13, .1), (3.55, 22, .0)) for a in np.linspace(0, 2 * PI, n, endpoint=False) + o]; X = X[:41]; X[-1:] = [X[-1]]; bi = 11
    for i, (x, y) in enumerate(X):
        if i == bi: d = boy()
        else: d = mum() if i == bi + 1 else person(PIM, 23, '#8a5ac0', face='scared') if i == 2 else person(i * 3, 2 + (i * 7) % 38, face='flat')
        d.at(x, y, 0, math.atan2(-x, y - 1) + 0.); D.append(d)
    A = dad(); A.at(0, 1, 0, 0); D.append(A); [point((x, y + 1, 1.0), 24, WARM, .2) for x, y in ((0, 0), (2.4, 1.2), (-2.2, 1.6), (.3, -2.7), (-2.6, -1.4), (2.7, -1.6))]; area((0, 1, 12), (0, 1, 0), 6, 620, '#a9bcff'); L = leaves((0, 1, 3), (4, 4, 3), 26)
    def up(u, k): [idle(d, u, i, lamp=i != bi, head=(-.10, 0, .5 * math.sin(u * 1.1 + i * 2.2))) for i, d in enumerate(D)]; [l.up(u) for l in L]; a = .35 + .22 * k; z = lerp(10.6, 9.0, eio(k)); cam((3.4 * math.sin(a), 1 - 3.4 * math.cos(a), z), (0, 1.15, .4), 27, roll=0)
    return up
def faces():   # which one of them is it? it ends on the one who has no idea
    F = square(); D = crowd(18, 'scared', cols=7, boyat=(1.06, 0)); K = boy(face='smile'); K.at(1.06, -.05, 0); Bd = Breath(D[:6]); [point((x, -.85, .80), 7.5, WARM, .15) for x in (-2.1, -.4)]; key((2.0, -2.4, 2.4), (1.1, 0, 1), 22, '#a9bcff', .8); key((-2, -3.5, 3.4), (0, 0, 1), 40, '#8fa8ff', 2); L = leaves((0, 1.4, 1.5), (2.4, .6, 1.2), 14); t0 = AT["it doesn't"] - T0['faces']
    def up(u, k):
        q = ss(u, .1, t0 + .15); x = lerp(-2.0, 1.02, q); y = lerp(-1.75, -1.62, q) + .26 * ss(u, t0, t0 + 1.2); p = Vector((x, y, 1.13))
        for i, d in enumerate(D): idle(d, u, i, head=(0, 0, .55 * math.sin(u * 2.1 + i * 1.9)))
        idle(K, u, lamp=False, head=(0, .10 * ss(u, t0 + .35, t0 + .7), .75 * (1 - ss(u, t0 - .5, t0 - .1)) * math.sin(u * 2.4) + facing(K, x, y))); F.up(u); Bd.up(u); [l.up(u) for l in L]; cam(p + hh(u, .008), (x, 0, 1.10), 28, focus=(x, -.1, 1.1), f=2.2)
    return up
def pimset(n=7):
    F = square(); P_ = person(PIM, 23, '#8a5ac0', face='scared', lamp=False); P_.at(0, 0, 0); P_.say('line'); D = []
    for i, (x, y) in enumerate(((-.98, -.62), (-1.22, .50), (-.62, 1.15), (.62, 1.15), (1.22, .50), (.98, -.62), (0, 1.6))): d = dad('loud') if i == 1 else person(i * 3 + 1, 5 + i * 4, face='loud', lamp=True); d.at(x, y, 0, math.atan2(-x, y)); D.append(d)
    [point((x, y, .95), 10, WARM, .15) for x, y in ((-1.0, -.9), (1.0, -.9), (0, .8))]; key((0, -3, 3.2), (0, 0, 1), 95, '#ffd8a8', 1.); return F, P_, D
def blame():
    F, P_, D = pimset(); Bd = Breath(D + [P_]); c = shot(((-.5, -3.5, .75), (0, 0, 1.12)), ((0, -2.5, .85), (0, 0, 1.12)), (28, 29), .014)
    def up(u, k):
        q = ss(u, .10, .32)
        for i, d in enumerate(D): w = ss(u, .08 + .03 * i, .28 + .03 * i); d.pose(arm=((.35, .02), (1.5 * w + .04 * math.sin(u * 13 + i), -.05)), fore=((.6, 0), (.05, 0)), head=(0, 0, .05 * math.sin(u * 9 + i)), body=(.10 * w, 0, 0)); d.say('yell' if (u * 5 + i * .37) % 1 < .6 else 'o')
        P_.pose(arm=((.1, .08), (.1, .08)), fore=((.2, 0), (.2, 0)), head=(-.05 * q, 0, .8 * math.sin(u * 5) * (1 - ss(u, .8, 1.2)))); F.up(u); Bd.up(u); c(u, k, (0, -.1, 1.1), 4)
    return up
def pim():   # he really never blinks
    F, P_, D = pimset(); c = shot(((0, -1.35, 1.24), (0, 0, 1.25)), ((0, -.86, 1.27), (0, 0, 1.275)), (31, 33), .003); Bd = Breath([P_])
    def up(u, k): P_.pose(head=(0, .05 * math.sin(u * 1.4), 0)); [d.pose(arm=((.35, .02), (1.5, -.05)), fore=((.6, 0), (.05, 0))) for d in D]; [setattr(e.children[i], 'location', (.006 * math.sin(u * 19), e.children[i].location[1], e.children[i].location[2])) for e in P_.eye for i in (1, 2)]; F.up(u); Bd.up(u); c(u, k, (0, -.17, 1.25), 3)
    return up
def dog_(): g = Dog('#8c8f9c', '#eef0f4'); return g
def sniff():
    F, P_, D = pimset(); g = dog_(); g.root.scale = (1.15,) * 3; tg = par(rbox((.075, .15, .02), T('#ff7a8a', rough=.4, coat=.6), (0, -.33, .045), bev=.4), g.head); t1 = AT['She licked'] - T0['sniff']; Bd = Breath(D[2:5] + [P_]); [(vis(d.root, i not in (0, 5)), d.say('o')) for i, d in enumerate(D)]; c = shot(((-2.2, -1.75, .80), (.10, -.42, .72)), ((-1.75, -1.5, .92), (.08, -.40, .88)), (30, 33), .008)
    def up(u, k):
        q = ss(u, t1 - .30, t1 + .05); s = (1 - q) * math.sin(u * 22) * .04; b = 1.02 * q; P_.pose(arm=((.2 + .5 * q, .08), (.2 + .5 * q, .08)), fore=((.3, 0), (.3, 0)), body=(.62 * q, 0, 0), head=(.10 * q, 0, 0), leg=(.62 * q * 0, 0)); g.root.location = (0, -1.02 + .06 * q, .0 + .20 * q); g.root.rotation_euler = (-.42 * q, 0, PI); g.body.rotation_euler = (0, 0, 0); l = q * (.5 + .5 * math.sin((u - t1) * 15)); g.head.rotation_euler = (.30 * (1 - q) + s - .35 * q - .25 * l * q, 0, s); tg.scale = (1, .3 + 1.0 * l, 1); tg.hide_render = q < .5; g.tail.rotation_euler = (0, 0, .7 * math.sin(u * 17)); P_.say('o' if q > .8 else 'line'); [idle(d, u, i, head=(.15, 0, 0)) for i, d in enumerate(D)]; F.up(u); Bd.up(u); c(u, k, (0, -.45, .8), 3)
    return up
# --- the boy's house, inside -------------------------------------------------------------------------------------------------
def inside(k=.10, ex=.35): s = start(sund=(-.6, .1, .55), power=0, zen='#0a1238', hor='#1a2450', cloud=.2, k=k); T3.W3.HAZE[:] = [None, 1000.]; SC_().view_settings.exposure = ex; return s
def boards_(k, c, sc=.5): return tex('bd' + k, paint('bd' + k, lambda n: _boards(n, c[0], c[1], 8, 4)), sc, .55, .5, .01, dirt=.35)
def paper_(k, c): return tex('pp' + k, paint('pp' + k, lambda n: _paper(n, *c)), .8, .85, .1, .002, dirt=.25)
def room(x0, x1, y0, y1, h=2.7, wall=None, floor=None, open_=()):   # box with skirting; open_ = sides left out
    B = wood(); rbox((x1 - x0 + .4, y1 - y0 + .4, .1), floor, ((x0 + x1) / 2, (y0 + y1) / 2, -.05)); rbox((x1 - x0 + .4, y1 - y0 + .4, .1), wood('b', ('#4a3020', '#7a5232')), ((x0 + x1) / 2, (y0 + y1) / 2, h + .05)); [rbox((.12, y1 - y0, .16), B, (x, (y0 + y1) / 2, h - .08)) for x in np.arange(x0 + .5, x1, 1.0)]
    for n, sz, lo in (('w', (.1, y1 - y0, h), (x0 - .05, (y0 + y1) / 2, h / 2)), ('e', (.1, y1 - y0, h), (x1 + .05, (y0 + y1) / 2, h / 2)), ('n', (x1 - x0, .1, h), ((x0 + x1) / 2, y1 + .05, h / 2)), ('s', (x1 - x0, .1, h), ((x0 + x1) / 2, y0 - .05, h / 2))):
        if n not in open_: rbox(sz, wall, lo, bev=.001); rbox((sz[0] + .05 if sz[0] < .2 else sz[0], sz[1] + .05 if sz[1] < .2 else sz[1], .16), B, (lo[0], lo[1], .08), bev=.1)
def door(e, front=True, col='#6a4a34'):   # panelled door about 1 wide, 1.95 tall, hinged at x = -.5, in e's space
    w = wood('d', ('#4a2f1f', '#7a5436')); P = [rbox((1.0, .08, 1.95), w, (0, 0, .975), bev=.05)] + [rbox((.36, .11, .62), w, (x, 0, z), bev=.10) for x in (-.22, .22) for z in (.50, 1.38)] + [ball(.05, T('#c9a13a', metallic=.8, rough=.25), (.40, s * .09, .95), 14) for s in (-1, 1)]; [par(o, e) for o in P]
def drawing(x, y, z, yaw, s=.42, kind=0):   # a child's drawing pinned on the wall
    e = empty((x, y, z)); e.rotation_euler = (0, 0, yaw); par(rbox((s * 1.3, .01, s), T('#fff8ea', rough=.9, coat=0), (0, 0, 0), (0, .05, 0)), e); c = ['#d8503f', '#3f7fd0', '#4a9a6a', '#17120f']
    for i, (dx, h) in enumerate(((-.16, .20), (-.02, .19), (.13, .13))): m = T(c[i if i < 2 else 3], rough=.9, coat=0); par(curve([(dx, -.012, -.12 + h * .5), (dx, -.012, -.12)], .008, m), e); par(ball(.032, m, (dx, -.012, -.12 + h * .5 + .03), 10, sc=(1, .2, 1)), e); par(curve([(dx - .05, -.012, -.02), (dx + .05, -.012, -.02)], .006, m), e)
    return e
def bedset(op=0.):   # boy's room: bed on the right, door in the far wall, moon through the bars on the left
    inside(.12); room(-2.1, 2.1, -2.2, 2.2, 2.7, paper_('b', ('#3c5a72', '#4f7088')), boards_('f', ('#4a3222', '#7a553a')), open_=('w', 'n')); W = paper_('b', ('#3c5a72', '#4f7088')); B = wood()
    [rbox(s, W, l, bev=.001) for s, l in (((1.95, .1, 2.7), (-1.125, 2.25, 1.35)), ((1.15, .1, 2.7), (1.525, 2.25, 1.35)), ((1.1, .1, .72), (.40, 2.25, 2.34)), ((.1, 1.4, 2.7), (-2.15, -1.5, 1.35)), ((.1, 1.9, 2.7), (-2.15, 1.25, 1.35)), ((.1, 1.1, .9), (-2.15, -.25, .45)), ((.1, 1.1, .55), (-2.15, -.25, 2.42)))]; [rbox(s, B, l, bev=.1) for s, l in (((.10, .16, 2.05), (-.16, 2.2, 1.02)), ((.10, .16, 2.05), (.96, 2.2, 1.02)), ((1.22, .16, .10), (.40, 2.2, 2.02)))]
    [rbox((.05, .05, 1.3), T('#23232c', rough=.4, metallic=.7), (-2.10, y, 1.52), bev=.2) for y in (-.62, -.37, -.12, .12)]; rbox((.12, 1.2, .08), T('#efe4cc', rough=.6), (-2.08, -.25, .92)); s = sun((-.80, .10, .31), 3.6, '#a9c0ff', .01)
    fr = wood('d', ('#4a2f1f', '#7a5436')); rbox((1.25, .10, 1.15), fr, (1.35, -2.10, .575), bev=.1); rbox((1.25, .10, .70), fr, (1.35, .55, .35), bev=.1); rbox((1.2, 2.6, .30), fr, (1.35, -.78, .28), bev=.1); rbox((1.14, 2.5, .24), T('#e8e4da', rough=.9, coat=0), (1.35, -.80, .52), bev=.3); blob(.42, .26, .15, T('#f4f2ec', rough=.95, coat=0), (1.35, -1.72, .72), .6)
    q = tex('qlt', paint('qlt', lambda n: _check(n, '#8a3a4a', '#d8b070')), .9, .9, .3, .004, dirt=.2); u, v = np.meshgrid(np.linspace(-1, 1, 40), np.linspace(0, 1, 60), indexing='ij'); lp = lambda x: np.exp(-((v - x) / .10) ** 2); X = 1.35 + u * .66; Y = -1.28 + v * 1.80; Z = .69 + .13 * np.exp(-(u / .38) ** 2) * (1 - .3 * v) + .10 * np.exp(-((np.abs(u) - .22) / .14) ** 2) * lp(.90) - .30 * np.clip((np.abs(u) - .86) / .14, 0, 1) ** 2 + .012 * np.sin(9 * u + 14 * v); mesh('quilt', np.stack([X, Y, Z], -1).reshape(-1, 3), grid_faces(40, 60, False), q)
    sh = wood('b', ('#4a3020', '#7a5232')); rbox((1.3, .30, .06), sh, (-1.2, 2.02, 1.55)); [rbox((s_, .14, h_), T(c, rough=.7, coat=0), (x, 2.05, 1.58 + h_ / 2)) for x, s_, h_, c in ((-1.72, .08, .28, '#a83a3a'), (-1.62, .07, .24, '#c9a13a'), (-1.53, .09, .30, '#3f7fd0'), (-1.42, .07, .22, '#4a9a6a'))]; ball(.13, stripes('bl', '#e2506a', '#fff3dc', 9), (-1.0, 2.02, 1.71), 24); rbox((.7, .5, .55), sh, (-1.55, 1.7, .275), bev=.05); drawing(-1.2, 2.18, 2.15, 0); drawing(2.07, .9, 1.7, -PI / 2, .46); rg = lathe('rug', [(0, 0), (.75, 0), (.78, .012), (.75, .025), (0, .028)], stripes('rg', '#8a3a4a', '#d8b070', 6, 0, .95, wool=1), 48); rg.location = (-.45, .1, 0); [rbox((.16, .30, .09), T('#6a8aa0', rough=.95, coat=0), (.45 + i * .2, -.2 + i * .05, .05), (0, 0, .1 * i), bev=.4) for i in (0, 1)]
    d = empty((-.10, 2.2, 0)); e = empty((.50, 0, 0), d); door(e); d.rotation_euler = (0, 0, op); return d
def inbed(K, u, look=(0, 0), nod=0): K.pose(arm=((.5, .05), (.5, .05)), fore=((1.35, .25), (1.35, .25)), head=(.22 + look[1], nod, look[0])); K.root.location = (1.35, -1.36, .10); K.root.rotation_euler = (-.32, 0, PI)
def hallway(x0=-1.4, x1=2.2, y1=5.6, end=True):
    W = paper_('h', ('#5a4038', '#74564a')); room(x0, x1, 2.32, y1, 2.7, W, boards_('h', ('#3a261a', '#64432c')), open_=('s',) if end else ('s', 'n')); [rbox(s, W, l, bev=.001) for s, l in (((x1 - 1.0 + .0, .02, 2.7), ((x1 + 1.0) / 2, 2.32, 1.35)), ((-.2 - x0, .02, 2.7), ((x0 - .2) / 2, 2.32, 1.35)), ((1.2, .02, .68), (.4, 2.32, 2.36)))]; [rbox(s, wood(), l, bev=.1) for s, l in (((.12, .10, 2.05), (-.18, 2.36, 1.02)), ((.12, .10, 2.05), (.98, 2.36, 1.02)), ((1.30, .13, .13), (.40, 2.36, 2.045)))]
def growl():   # from the bed: she stands in the doorway, all night
    bedset(-1.9); hallway(); g = dog_(); g.root.scale = (1.35,) * 3; g.root.location = (.42, 1.75, 0); gl = T('#ff5a2a', em=5); [par(blob(.026, .010, .026, gl, (q * .072, -.186, .185), 1), g.head) for q in (-1, 1)]; wt = T('#ffffff', rough=.3); jw = empty((0, -.20, .05), g.head); par(rbox((.15, .15, .05), T('#eef0f4', rough=.5), (0, -.02, -.03), bev=.3), jw); [par(cyl(.014, .05, wt, (x, -.285, .035), (PI, 0, 0), r2=.001), g.head) for x in (-.055, -.02, .02, .055)]; [par(rbox((.10, .012, .022), T('#3a3c46'), (q * .075, -.187, .225), (0, q * -.45, 0), bev=.3), g.head) for q in (-1, 1)]
    K = boy(face='smile'); K.root.scale = (1,) * 3; point((.55, 3.6, 2.2), 85, WARM, .2); key((-.5, .2, 1.5), (.42, 1.7, .5), 9, '#a9bcff', .5); key((.9, -1.9, 2.2), (.8, .6, .6), 16, '#8fa8ff', 1.); [rbox((.23, .33, .26), T('#ffffff', rough=.9, coat=0), (x, .28, .86), (.15, 0, 0), bev=.35) for x in ()]; c = shot(((1.20, -1.55, 1.16), (.45, 1.8, .55)), ((1.02, -.75, 1.02), (.44, 1.8, .58)), (27, 31), .006)
    def up(u, k): inbed(K, u); K.root.location = (1.35, -9, 0); q = math.sin(u * 47) * .006; g.root.location = (.42 + q, 1.75 - .22 * ss(u, 1.3, 2.6), 0); g.body.location = (0, 0, .26 - .02 + .004 * math.sin(u * 40)); g.head.rotation_euler = (.12 + .02 * math.sin(u * 38), .03 * math.sin(u * 2), .02 * math.sin(u * 3) + .10); jw.rotation_euler = (.20 + .12 * abs(math.sin(u * 5)), 0, 0); g.tail.rotation_euler = (-.5, 0, .05 * math.sin(u * 9)); c(u, k, g.root.location + Vector((0, -.3, .5)), 4)
    return up
def tired():
    bedset(-1.9); hallway(); K = boy(face='smile'); point((.2, 3.6, 1.8), 40, WARM, .2); key((-.4, .8, 2.2), (1.35, -1.4, 1), 16, '#a9c0ff', .7); key((.9, -.2, 1.5), (1.35, -1.4, 1), 5, '#ffd8b0', .4); c = shot(((.72, .22, 1.40), (1.33, -1.45, 1.12)), ((.92, -.05, 1.36), (1.34, -1.45, 1.14)), (30, 32), .005)
    def up(u, k): inbed(K, u, (-.35 + .25 * ss(u, .1, .4), -.05), .16 * ss(u, .35, .75)); K.say('smile'); c(u, k, (1.35, -1.2, 1.25), 3)
    return up
def frame_(x, y, z, w, h, col='#c9a13a'): [rbox(s, T(col, rough=.3, metallic=.7), l, bev=.3) for s, l in (((w + .12, .07, .08), (x, y, z + h / 2)), ((w + .12, .07, .08), (x, y, z - h / 2)), ((.08, .07, h), (x - w / 2, y, z)), ((.08, .07, h), (x + w / 2, y, z)))]; rbox((w, .02, h), T('#8fa8a0', rough=.8, coat=0), (x, y + .02, z))
def plate_(x, y, z, food=True, s=1.):
    lathe('plt', [(.001, .02), (.12, .02), (.21, .055), (.215, .06), (.20, .045), (.12, .008), (0, .001)], T('#f4f8ff', rough=.12, coat=1), 36).location = (x, y, z)
    if food: blob(.085, .06, .035, T('#8a4a24', rough=.4), (x - .05, y, z + .05), .8); [ball(.018, T('#4a9a3a', rough=.4), (x + .07 + .035 * math.cos(i * 1.9), y + .04 * math.sin(i * 1.9), z + .035 + .012 * (i % 3)), 10) for i in range(9)]; blob(.05, .045, .03, T('#f0dc9a', rough=.7), (x + .03, y + .08, z + .05), .9)
    [rbox((.018, .20, .01), T('#d8dce4', metallic=.9, rough=.2), (x + g * .28, y, z + .012), bev=.3) for g in (-1, 1)]
def kitchen():
    inside(.10); room(-2.6, 2.6, -4.4, 1.9, 2.8, paper_('k', ('#6a5a34', '#83713f')), boards_('f', ('#4a3222', '#7a553a')), open_=('s',)); w, dk = wood('b', ('#4a3020', '#7a5232')), wood('d', ('#4a2f1f', '#7a5436')); rbox((2.5, 1.25, .08), dk, (0, 0, .80), bev=.2); [rbox((.10, .10, .78), dk, (x, y, .39), bev=.2) for x in (-1.12, 1.12) for y in (-.5, .5)]; cl_ = tex('tc', paint('tc', lambda n: _check(n, '#f0e8d8', '#b04a4a')), 1.3, .9, .15, .002, dirt=.1); rbox((1.7, 1.28, .012), cl_, (0, 0, .846), bev=.3); rbox((1.7, .012, .26), cl_, (0, -.64, .72), bev=.3)
    frame_(0, 1.84, 1.98, .92, .74); m = [Doll(**{**DAD, 'face': 'calm'}), Doll(**{**MUM, 'face': 'calm'})]; tash(m[0], '#5a3018'); [d.at(x, 1.80, 1.66) for d, x in zip(m, (-.20, .17))]; [setattr(d.root, 'scale', (.42, .10, .42)) for d in m]; g = dog_(); g.root.location = (.02, 1.77, 1.63); g.root.scale = (.34, .10, .34)
    rbox((1.4, .30, .06), w, (-1.75, 1.72, 1.65)); [plate_(x, 1.70, 1.68, False) for x in ()]; [cyl(.09, .20, T(c, rough=.4), (x, 1.72, 1.78), r2=.08) for x, c in ((-2.2, '#a83a3a'), (-1.93, '#3f7f8a'), (-1.66, '#c9a13a'), (-1.39, '#e8e2d4'))]; rbox((1.3, .5, .92), w, (1.85, 1.6, .46), bev=.05); cyl(.17, .20, T('#8a3a24', rough=.3, coat=.5), (1.7, 1.55, 1.02)); blob(.05, .05, .05, T('#8a3a24'), (1.7, 1.55, 1.14)); window(empty((1.75, 1.83, 0)), 0, 0, 1.85, .7, .8, 0); cyl(.012, .5, T('#17120f'), (0, -.5, 2.65)); cyl(.26, .16, T('#2f5a5a', rough=.35, coat=.5), (0, -.5, 2.40), r2=.08); ball(.07, T('#ffd9a0', em=9), (0, -.5, 2.32), 16); point((0, -.4, 2.15), 70, '#ffc27a', .10); area((0, -3.6, 2.4), (0, 0, 1), 1.6, 26, '#ffdcb0'); area((1.75, 1.6, 1.9), (0, -1, 1), .7, 10, '#8fa8ff')
    lit, _, _ = candle((-.02, .28, .85), .16, .03); [rbox((.52, .08, .80), dk, (x, y, 1.05), (0, 0, a), bev=.1) for x, y, a in ((-1.62, .05, PI / 2), (1.62, .05, PI / 2), (0, 1.12, 0))]; cyl(.07, .22, T('#d8e4ea', rough=.1, coat=1), (.40, .30, .96)); [cyl(.045, .13, T('#d8e4ea', rough=.1, coat=1), (x, y, .915)) for x, y in ((-.62, .28), (.62, -.30))]; blob(.20, .12, .09, T('#c88a44', rough=.6), (-.32, .34, .92), .8); return lit
def plate():   # two plates for three people
    lit = kitchen(); K = boy(face='smile'); K.at(0, .82, .06); A = dad(lamp=False, face='scared'); A.at(-1.02, .12, .06, PI / 2 - .55); U = mum(lamp=False); U.at(1.02, .12, .06, -PI / 2 + .55); plate_(-.60, -.16, .85); plate_(.60, -.16, .85); f = par(empty((0, 0, -.22)), K.fore['R']); f.rotation_euler = (1.9, 0, 0); [par(o, f) for o in (rbox((.022, .022, .20), T('#d8dce4', metallic=.9, rough=.2), (0, 0, .10)), rbox((.075, .022, .03), T('#d8dce4', metallic=.9, rough=.2), (0, 0, .20)), *[rbox((.014, .02, .08), T('#d8dce4', metallic=.9, rough=.2), (x, 0, .25)) for x in (-.03, 0, .03)])]; c = shot(((-.22, -3.1, 1.82), (0, .5, 1.30)), ((0, -2.55, 1.74), (0, .5, 1.32)), (28, 30), .006)
    def up(u, k): lit(1, u, 3.); q = ss(u, .5, .85); K.pose(arm=((.75, .05), (.75, .05)), fore=((.95 + .06 * math.sin(u * 8), .10), (.95, .10)), head=(.42 * q - .10 * ss(u, 1.3, 1.6), 0, .35 * math.sin(u * 3) * (1 - q))); K.say('smile' if u < .7 or u > 1.35 else 'line'); A.pose(arm=((.7, .05), (.7, .05)), fore=((.9, 0), (.9, 0)), head=(0, 0, .55)); U.pose(arm=((.7, .05), (.7, .05)), fore=((.9, 0), (.9, 0)), head=(0, 0, -.55)); c(u, k, (0, .6, 1.2), 5)
    return up
def mum_():   # she pours, and pours, and never looks away from you
    lit = kitchen(); U = mum(lamp=False); U.at(1.25, .02, .06, -PI / 2 + .25); plate_(.72, -.10, .85); G_ = cyl(.055, .15, plain('gls', '#bfe0f4', .04, coat=1, alpha=.38), (.52, .12, .925)); cyl(.047, .145, T('#6fb0e0', rough=.1, coat=1), (.52, .12, .925)); wt = T('#7ab4dc', rough=.05, coat=1); ju = empty(); [par(o, ju) for o in (lathe('jug', [(0, 0), (.075, 0), (.095, .07), (.085, .15), (.06, .19), (.075, .23), (.066, .23), (.05, .19), (0, .02)], T('#e8e2d4', rough=.25, coat=.8), 28), curve([(.085, 0, .06), (.15, 0, .10), (.14, 0, .18), (.07, 0, .20)], .012, T('#e8e2d4', rough=.25, coat=.8)))]; st = cyl(.011, .20, wt, (.52, .12, 1.10)); pd = blob(1, 1, .010, wt, (.52, .12, .855), 1); dr = [ball(.016, wt, (0, 0, 0), 10) for _ in range(6)]; ju.location = (.60, .10, 1.21); ju.rotation_euler = (0, -1.05, 0)
    key((.1, -1.0, 1.9), (1.2, 0, 1.2), 14, '#ffdcb0', .5); c = shot(((-.42, -.42, 1.26), (1.12, .04, 1.14)), ((-.20, -.34, 1.26), (1.14, .04, 1.17)), (29, 32), .005)
    def up(u, k): lit(1, u, 3.); U.pose(arm=((1.20, .0), (.75, .05)), fore=((.55, .15), (.8, 0)), head=(.0, .02 * math.sin(u * 23), .28 + .006 * math.sin(u * 31))); ju.location = (.60 + .003 * math.sin(u * 27), .10, 1.21); s = .10 + .11 * seg(u, 0, 1.6); pd.scale = (s, s * .8, 1); [setattr(o, 'location', (.52 + .056 * math.cos(i * 1.05), .12 + .056 * math.sin(i * 1.05), 1.0 - .13 * ((u * 2.2 + i * .37) % 1))) for i, o in enumerate(dr)]; c(u, k, (1.1, .04, 1.2), 3)
    return up
def lock():   # he waves at the door while dad works on the other side of it
    d = bedset(0); K = boy(face='smile'); key((-1.4, -1.6, 2.4), (.4, 1.5, .9), 60, '#a9c0ff', 1.); key((1.2, -.6, 2.3), (.4, 2.2, 1.0), 26, WARM, .5); point((1.7, -1.9, 1.5), 12, WARM, .1); l = lantern(1.6); l.location = (1.85, -1.55, 1.35); ln = area((.4, 2.10, .03), (.4, 0, .0), .9, 3, WARM); c = shot(((-1.15, -2.1, 1.50), (.30, 1.9, 1.02)), ((-.80, -1.75, 1.42), (.32, 1.9, 1.02)), (23, 25), .006); hits = [.35, .75, 1.15, 1.95, 2.35, 2.75, 3.25, 3.6]
    def up(u, k): b = max(math.exp(-max(0, u - h) * 16) * (u >= h) for h in hits); d.location = (-.10, 2.2 - .018 * b, .004 * b); d.rotation_euler = (0, 0, .010 * b * math.sin(u * 60)); w = ss(u, 1.5, 1.9); K.pose(arm=((.05, .04), (.1 + 2.5 * w, .10 + .15 * w)), fore=((.1, 0), (.2, (.45 * math.sin(u * 9)) * w)), head=(-.05, .06 * math.sin(u * 2), 0), up=.006 * abs(math.sin(u * 4))); K.at(.28, .25, .02, PI + .10); c(u, k, (.2, .6, 1), 5)
    return up
def padlock(x, y, z, s=1., g=0, col='#c9a13a'):
    e = empty((x, y, z)); e.scale = (s,) * 3; e.rotation_euler = (0, g, 0); m = T(col, rough=.28, metallic=.8); st = T('#aab0bc', rough=.2, metallic=.9); [par(o, e) for o in (rbox((.17, .06, .15), m, (0, 0, -.06), bev=.2), curve([(-.055, 0, .0), (-.055, 0, .075), (0, 0, .125), (.055, 0, .075), (.055, 0, .0)], .014, st), cyl(.018, .07, T('#17120f'), (0, 0, -.05), (PI / 2, 0, 0)), rbox((.012, .07, .05), T('#17120f'), (0, 0, -.075)))]; return e
def chain(a, b, y, sag=.06):
    m = T('#8a90a0', rough=.25, metallic=.9); a, b = Vector(a), Vector(b); n = int((b - a).length / .052)
    for i in range(n): t = (i + .5) / n; p = a.lerp(b, t); o = Tube('lk', np.array([(.036 * math.cos(q), 0, .021 * math.sin(q)) for q in np.linspace(0, 2 * PI, 15)]), np.full(15, .0085), m, 7).o if i == 0 else bpy.data.objects.new('lk', chain.me); (setattr(chain, 'me', o.data) if i == 0 else SC_().collection.objects.link(o)); o.location = (p.x, y, p.z - 4 * sag * t * (1 - t)); g = math.atan2(-(b - a).z + sag * 4 * (1 - 2 * t), (b - a).length); o.rotation_euler = (PI / 2 * (i % 2), g, 0)
def outside():   # the other side
    d = bedset(0); hallway(-1.2, 2.0, 7.2, False); y = 2.27; B = wood('b', ('#6a4a30', '#a07a4c')); [rbox((1.75, .05, .17), B, (.4, y + .12, z), (0, a, 0), bev=.1) for z, a in ((1.62, .13), (.42, -.10))]; [ball(.018, T('#aab0bc', metallic=.9, rough=.2), (.4 + g * .78 + q, y + .155, z - g * .78 * math.tan(a)), 10) for z, a in ((1.62, .13), (.42, -.10)) for g in (-1, 1) for q in (-.03, .03)]; chain((-.18, 0, 1.36), (.98, 0, .70), y + .17); chain((-.18, 0, .66), (.98, 0, 1.40), y + .20); padlock(.40, y + .23, .98, 1.55); [padlock(.86, y + .10, z, 1.0, g, c) for z, g, c in ((1.18, .1, '#aab0bc'), (.90, -.12, '#c9a13a'), (.62, .06, '#8a4a3a'))]; [rbox((.22, .02, .10), T('#6a7080', metallic=.8, rough=.3), (.80, y + .06, z + .06), bev=.2) for z in (1.18, .90, .62)]
    A = dad('scared', lamp=False); A.at(1.18, 2.95, 0, PI + .45); hm = par(empty((0, 0, -.22)), A.fore['R']); hm.rotation_euler = (1.5, 0, 0); [par(o, hm) for o in (cyl(.02, .40, T('#a07a4c', rough=.7), (0, 0, .12)), rbox((.20, .08, .08), T('#6a7080', metallic=.8, rough=.3), (0, 0, .32), bev=.15))]; U = mum(lamp=True, power=14); U.at(-.42, 3.05, 0, PI - .4); g = dog_(); g.root.location = (.15, 3.35, 0); g.root.scale = (1.15,) * 3; Bd = None; drawing(-1.17, 4.2, 1.6, PI / 2); point((.4, 4.0, 2.35), 34, WARM, .15); key((.4, 6.4, 2.2), (.4, 2.4, 1), 75, '#ffcf9a', 1.0); t1 = .25; c = shot(((.40, 3.25, 1.04), (.40, 2.3, 1.02)), ((.42, 5.35, 1.28), (.40, 2.4, 1.04)), (29, 27), .006, .10, .62)
    def up(u, k): s = math.sin(u * 30) * .01; A.pose(arm=((.7, .0), (.5, .0)), fore=((1.1, .2), (1.2, .4)), head=(0, s, .35 * math.sin(u * 3.1)), body=(-.06, 0, 0)); U.pose(arm=((.35, .02), (.8, -.1)), fore=((.6, 0), (1.7, .2)), head=(0, -s, -.30)); g.root.rotation_euler = (0, 0, .0); g.head.rotation_euler = (.05 + .02 * math.sin(u * 40), 0, 0); g.tail.rotation_euler = (-.5, 0, 0); b = max(math.exp(-max(0, u - h) * 10) * (u >= h) for h in (1.35, 1.62)); d.location = (-.10, 2.2 + .012 * b, 0); c(u, k, (.4, 2.5, 1), 5)
    return up
# --- the second count --------------------------------------------------------------------------------------------------------
def row(power=0):   # one long line: ... 35 36 37 38 39 40 41 and the boy
    F = square(front=False); D = []; sp = 1.05
    for i in range(12): n = 41 - (11 - i); d = mum('loud') if n == 41 else person([1, 4, 2, 0, 3, 7, 1, 6, 5, 0, 2, 5][i], n, face='loud'); d.say('line'); d.at((i - 10) * sp, 0, 0, 0); D.append(d)
    B_ = [person(i * 3 + 2, 3 + i * 2, face='scared') for i in range(12)]; [d.at((i - 9.6) * sp, 1.5 + .2 * (i % 2), 0, 0) for i, d in enumerate(B_)]; K = boy(); K.at(2 * sp, 0, 0); [point((x, -.8, .8), 9, WARM, .15) for x in (-7.5, -5.4, -3.2, -1.1, 1.0)]; key((-1, -4, 3.4), (0, 0, 1), 70, '#8fa8ff', 2.); return F, D, B_, K
def line():
    F, D, B_, K = row(); Bd = Breath(D); [point((x, -.8, .8), 9, WARM, .15) for x in (-9.6,)]
    def up(u, k): q = eio(k); x = lerp(-9.6, -5.2, q); [idle(d, u, i, head=(0, 0, .5 * ss(u, .3 + .1 * i, .6 + .1 * i) * math.sin(i * 1.7))) for i, d in enumerate(D + B_)]; idle(K, u, lamp=False); F.up(u); Bd.up(u); cam(Vector((x, -2.55, 1.20)) + hh(u, .01), (x + 1.5, 0, 1.08), 28, focus=(x + 1.3, 0, 1), f=5)
    return up
def shout(i, side=1, yb=-1.45):
    def mk():
        F, D, B_, K = row(); d = D[i]; x = d.root.location.x; Bd = Breath([e for j, e in enumerate(D) if 0 < abs(j - i) < 3]); key((x - .8 * side, -1.7, 1.9), (x, 0, 1.1), 10, '#ffcf9a', .5)
        def up(u, k): q = ss(u, .0, .10) * (1 - ss(u, .48, .62)); [idle(e, u, j, head=(0, 0, .9 * (1 if e.root.location.x < x else -1) * (abs(e.root.location.x - x) < 1.3))) for j, e in enumerate(D + B_)]; idle(K, u, lamp=False, head=(0, 0, -.9)); d.pose(arm=((.35, .02), (.3 * q, .15 * q)), fore=((.6, 0), (.4 * q, 0)), head=(-.22 * q, 0, 0), body=(-.05 * q, 0, 0), up=.05 * math.sin(PI * min(1, u / .22))); d.say('yell' if q > .3 else 'line'); F.up(u); Bd.up(u); z = 1.13 * d.sc; cam(Vector((x + .34 * side, yb + .20 * ss(u, 0, .16), z - .08)) + hh(u, .010), (x, 0, z - .02), 28, roll=3.5 * side, focus=(x, -.1, z), f=2.4)
        return up
    return mk
n37, n38, n39, n40 = shout(7, 1), shout(8, -1), shout(9, 1), shout(10 - 0, -1)
def n41(): return shout(11, 1, -1.65)()
def turn():   # silence
    F, D, B_, K = row(); Bd = Breath(D); mu = D[11]; x = 2.1; lv = leaves((1.6, 1.0, 1.4), (2, .8, 1.2), 14); [d.say('o') for d in B_]; key((2.6, -2.2, 2.2), (1.9, 0, 1), 14, '#a9bcff', .8); c = shot(((1.45, -2.85, 1.20), (1.52, 0, 1.02)), ((1.60, -2.35, 1.18), (1.58, 0, 1.05)), (29, 30), .006)
    def up(u, k):
        for i, d in enumerate(D[:11] + B_): idle(d, u, i, head=(.05, 0, facing(d, x, 0) * ss(u, .7 + .04 * (i % 7), 1.15 + .04 * (i % 7)) * .72), body=(.0, 0, 0))
        idle(mu, u, 3, head=(.20 * ss(u, .8, 1.7), 0, 1.05 * ss(u, .7, 1.6))); mu.say('line' if u < 1.3 else 'o'); a = ss(u, .55, .85) * (1 - ss(u, 1.6, 1.9)); K.pose(arm=((.04, .04), (.85 * a, -.05)), fore=((.1, 0), (.1 + 1.5 * a, .45 * a)), head=(.42 * a, 0, -.75 * ss(u, 1.75, 2.05) + .55 * ss(u, 2.3, 2.6))); K.say('smile' if u < .7 else 'line'); F.up(u); Bd.up(u); [l.up(u) for l in lv]; c(u, k, (1.8, 0, 1.05), 3)
    return up
def ringset():
    F = square(); K = boy(); K.at(0, 0, 0); D = []
    for q, n, o in ((1.5, 9, .35), (2.6, 15, .1)):
        for i, a in enumerate(np.linspace(0, 2 * PI, n, endpoint=False) + o): j = len(D); d = mum() if j == 2 else dad('scared') if j == 1 else person(PIM, 23, '#8a5ac0', face='scared') if j == 5 else person(j * 3, nm(j), face='scared'); d.a, d.q = a, q; d.say('o' if j % 3 else 'line'); D.append(d)
    [point((x, y, 1.0), 9, WARM, .2) for x, y in ((1.5, 1), (-1.5, 1), (-1.6, -1), (1.6, -1))]; return F, K, D
def place_(D, r): [d.at(r(d) * math.cos(d.a), r(d) * math.sin(d.a), 0, math.atan2(-math.cos(d.a), math.sin(d.a))) for d in D]
def nobody():
    F, K, D = ringset(); Bd = Breath(D); [vis(d.root, False) for d in D if abs((d.a % (2 * PI)) - 1.5 * PI) < .62]; key((.9, -1.9, 2.0), (0, 0, 1.1), 11, '#b8c8ff', .7); c = shot(((.12, -1.75, 1.10), (0, 0, 1.08)), ((.03, -1.30, 1.12), (0, 0, 1.12)), (28, 30), .005)
    def up(u, k): place_(D, lambda d: d.q - .35 + .75 * ss(u, .2, 1.5)); [idle(d, u, i, body=(-.08, 0, 0)) for i, d in enumerate(D)]; idle(K, u, lamp=False, head=(.0, .12 * ss(u, .3, .7), .10 * math.sin(u * 2))); K.say('line' if (u * 6) % 1 < .5 and u < 1.35 else 'o' if u < 1.35 else 'smile'); F.up(u); Bd.up(u); c(u, k, (0, -.15, 1.1), 2.6)
    return up
def ring():   # they all step back
    F, K, D = ringset(); area((0, 0, 9), (0, 0, 0), 3, 150, '#9fb4ff'); area((0, -2.6, 4.6), (0, 0, .7), .8, 120, '#ffe2b8'); L = leaves((0, 0, 3), (4, 4, 3), 26, 7); c = shot(((0, -2.6, 2.3), (0, .1, .8)), ((0, -4.2, 7.0), (0, .15, .3)), (26, 27), .012, 0, .95)
    def up(u, k): r = .40 + .75 * ss(u, 0, .9) + .15 * ss(u, 1.2, 2.2); place_(D, lambda d: d.q - .15 + r); w = u * 7; [(idle(d, u, i, body=(-.10, 0, 0), leg=(.35 * math.sin(w + i) * (1 - ss(u, .9, 1.1)), -.35 * math.sin(w + i) * (1 - ss(u, .9, 1.1))))) for i, d in enumerate(D)]; idle(K, u, lamp=False, head=(-.10, 0, .9 * math.sin(u * 1.9))); F.up(u); [l.up(u) for l in L]; c(u, k)
    return up
# --- now they count without him ----------------------------------------------------------------------------------------------
WX, WY, WZ = .0, -10.2, 5.0   # his window
def bay(twin=False):   # the house at the south side with one barred, lit window; returns the boys in it
    thouse(0, -12.8, PI, 3.9, 3, '#8f8a9c', 0, 21, '#5a2a30', .015, lit=0, noup=True); B, e = wood(), empty((WX, WY, WZ)); e.rotation_euler = (0, 0, PI); P = [rbox((1.75, .10, 1.75), T('#ffb860', em=1.25), (0, .62, 0), bev=.02), rbox((2.02, .79, .15), B, (0, .27, -.90), bev=.1), rbox((2.02, .79, .15), B, (0, .27, .90), bev=.1), rbox((.14, .75, 1.9), B, (-.92, .28, 0), bev=.1), rbox((.14, .75, 1.9), B, (.92, .28, 0), bev=.1)] + [cyl(.030, 1.75, T('#1c1c26', rough=.35, metallic=.7), (x, -.06, 0)) for x in (-.83, -.55, -.225, .225, .55, .83)] + [rbox((1.8, .05, .06), T('#1c1c26', rough=.35, metallic=.7), (0, -.06, z), bev=.2) for z in (-.45, .5)]; [par(o, e) for o in P]; l = point((WX, WY - .30, WZ + .62), 11, '#ffc27a', .1); K = [boy(face='smile') for _ in range(2 if twin else 1)]; [d.at(WX + q, WY - .30, WZ - .98, PI) for d, q in zip(K, ((.39, -.39) if twin else (0,)))]; return K
def wave_(K, u, a=1.): w = .40 * math.sin(u * 7.5); K.pose(arm=((.05, .04), (2.55 * a, .12)), fore=((.1, 0), (.25, w * a)), head=(.10, .05 * math.sin(u * 3.7), 0)); K.say('smile')
def crowds(n=21): D = crowd(n, 'scared', cols=7, boyat=(9, 0), y0=-1.0); return D
def without():   # from behind his bars
    F = square(9.); D = crowds(); crate(-1.0, -4.4, .5); A = dad(); A.at(-1.0, -4.4, .5, PI); Bo = Board(.9, -4.5, PI, 41, 41); [cyl(.030, 3.0, T('#1c1c26', rough=.35, metallic=.7), (x, -10.75, 4.6)) for x in (-1.13, -.83, -.55, -.225, .225, .55, .83)]; [rbox((3, .05, .06), T('#1c1c26', rough=.35, metallic=.7), (0, -10.75, z)) for z in (4.05, 5.15)]; K = boy(); K.at(.42, -11.18, 3.22, PI); [point((x, -1.9, .9), 16, WARM, .2) for x in (-2, .4, 2.4)]; key((0, -8, 6), (0, -2, .5), 260, '#9fb4ff', 2.); point((.8, -11.9, 5.2), 10, '#ffc27a', .1); Bd = Breath(D[:8] + [A]); c = shot(((-.10, -12.7, 5.35), (-.12, -3.2, 1.15)), ((-.20, -12.2, 5.25), (-.12, -3.2, 1.05)), (30, 33), .008)
    def up(u, k): n = u / .28; i = int(n); aim = -.7 + .2 * lerp(i, i + 1, eio(min(1, (n - i) * 2))); A.pose(arm=((1.42, 0), (.35, .05)), fore=((.1, 0), (1.3, 0)), body=(0, 0, -aim * .6 * (u < 1.8))); [idle(d, u, j) for j, d in enumerate(D)]; K.pose(arm=((.3, .1), (.3, .1)), head=(.12, .04 * math.sin(u * 2), .12 * math.sin(u * 1.6))); F.up(u); Bd.up(u); c(u, k, (0, -3, 1.2), 9)
    return up
def helpset(): F = square(north=False, south=False, lamps=False); K = bay()[0]; key((WX - .8, WY + 2.4, WZ + .6), (WX, WY, WZ), 26, '#b8c8ff', .8); return K
def help():
    K = helpset(); c = shot(((.45, WY + 2.35, WZ - .35), (WX, WY, WZ - .02)), ((.12, WY + 1.75, WZ - .08), (WX, WY, WZ + .04)), (30, 32), .006)
    def up(u, k): q = ss(u, .1, .5); K.pose(arm=((.95 * q, .20), (.95 * q, .20)), fore=((.95, 0), (.95, 0)), head=(.05, .10 * ss(u, .7, 1.1), .25 * math.sin(u * 2.2))); K.say('smile'); c(u, k, (WX, WY, WZ), 4)
    return up
def two():
    K = helpset(); c = shot(((.06, WY + 1.35, WZ + .05), (WX, WY, WZ + .08)), ((0, WY + 1.02, WZ + .06), (WX, WY, WZ + .10)), (30, 31), .006, 0, .4)
    def up(u, k): q = ss(u, 0, .12); K.pose(arm=((.95, .20), (.95, .20)), fore=((.95, 0), (.95, 0)), head=(-.12 * q, 0, 0)); K.say('yell' if .04 < u < .72 else 'smile'); c(u, k, (WX, WY - .2, WZ), 4)
    return up
def freeze():   # nobody breathes
    F = square(9.02); D = crowds(20); A = dad('scared'); crate(-.62, -2.9, .5); A.at(-.62, -2.9, .5, PI); Bd = Breath(D + [A]); [point((x, -1.8, .9), 11, WARM, .2) for x in (-2.2, 0, 2.2)]; key((0, -7, 5), (0, -1, 1), 170, '#ffcf90', 1.5); key((2, -5, 5), (0, -1, 1), 60, '#8fa8ff', 2); c = shot(((.40, -5.6, 2.25), (.0, -.6, 1.35)), ((.36, -4.9, 2.1), (.08, -.6, 1.36)), (28, 30), .005)
    def up(u, k):
        for i, d in enumerate(D): q = ss(u, .10 + .012 * ((i * 5) % 9), .30 + .012 * ((i * 5) % 9)); d.pose(arm=((.35, .02), (0, .05)), fore=((.6, 0), (.1, 0)), head=(-.42 * q, 0, facing(d, 0, -11) * q)); d.say('line' if q < .5 else 'o')
        q = ss(u, .85, 1.7); A.pose(arm=((1.42 - 1.0 * q, 0), (.35, .05)), fore=((.1, 0), (1.3, 0)), head=(-.2 * q, 0, 1.0 * q), body=(0, 0, .75 * q)); A.root.rotation_euler = (0, 0, PI + 1.1 * q); F.up(u); Bd.up(u + 1, 1.15); c(u, k, (0, -1, 1), 7)
    return up
def endset(twin):
    F = square(north=False, south=True); K = bay(twin); D = crowds(14); [d.at(d.root.location.x, d.root.location.y - 3.2, 0, 0) for d in D]; [point((x, -4.9, .9), 9, WARM, .2) for x in (-1.6, 1.4)]; key((0, -3, 7), (0, -11, 4), 130, '#9fb4ff', 2.); return F, K, D
def wave():
    F, K, D = endset(False); c = shot(((.5, 1.2, 1.55), (.1, -9, 3.0)), ((.25, -.6, 1.75), (.05, -9, 3.35)), (27, 32), .008)
    def up(u, k): [d.pose(arm=((.35, .02), (0, .05)), fore=((.6, 0), (.1, 0)), head=(-.40, 0, facing(d, 0, -11))) for d in D]; wave_(K[0], u + T0['wave'], ss(u, .15, .55)); F.up(u); c(u, k)
    return up
def twin():   # then another one stands up next to him
    F, K, D = endset(True); key((WX - .8, WY + 3.4, WZ + 1.0), (WX, WY, WZ), 30, '#b8c8ff', .8); c = shot(((.25, WY + 4.2, WZ - .85), (0, WY, WZ - .04)), ((.0, WY + 2.75, WZ - .30), (0, WY, WZ + .02)), (30, 32), .006); T_ = T0['twin']
    def up(u, k): wave_(K[0], u + T_); q = ss(u, .55, 1.35); K[0].root.location = (WX + .39 * q, WY - .24, WZ - .98); K[1].root.location = (WX - .39 * q, WY - .24 - .25 * (1 - ss(u, 1.0, 1.4)), WZ - .98); vis(K[1].root, u > .5); wave_(K[1], u + T_, ss(u, 1.25, 1.65)); K[1].head.rotation_euler = (.10, .05 * math.sin((u + T_) * 3.7), 0) if u > 1.6 else (.10, 0, -.5 * (1 - ss(u, 1.2, 1.6))); K[0].head.rotation_euler[2] = 0; F.up(u); c(u, k, (0, WY, WZ), 5)
    return up
def three():   # and the board counts by itself
    F, Bo, _ = bset(41, 43, False); L = leaves((0, -3, 1.6), (3, 2, 1.6), 24, 9); c = shot(((.45, -1.1, 1.58), (.55, -4.4, 1.62)), ((.55, -1.7, 1.58), (.55, -4.4, 1.60)), (30, 32), .006)
    def up(u, k): f = seg(u, .38, .58); b = .10 * math.exp(-max(0, u - .58) * 7) * math.sin(max(0, u - .58) * 26); Bo.flip(f); Bo.c[1].rotation_euler[0] += b * (f >= 1); F.up(u); [l.up(u) for l in L]; c(u, k, (.5, -4.4, 1.6), 5)
    return up
def _wrap(n, f):
    a, b = next((a, b) for m, a, b in CUT if m == n)
    def mk(): g = f(); return lambda t: g(t - a, seg(t, a, b))
    return mk
SC = {n: _wrap(n, globals()[{'mum': 'mum_'}.get(n, n)]) for n, _, _ in CUT}
CAPY = dict(count=.72, board=.735, flip=.755)   # captions clear of the faces and the big numbers
