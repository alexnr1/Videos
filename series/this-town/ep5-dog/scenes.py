"""In this town, we live on a dog. Every shot is f() -> up(u, k): u = seconds into the shot, k = 0..1. Camera places are metres from the dog's feet (rig(None)), or in the town / ear / tail group."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from place import *; import re as _re
TM = json.load(open(HD + '/timing.json')); CUT = [(n, a, (TM['shots'] + [[0, TM['end']]])[i + 1][1]) for i, (n, a) in enumerate(TM['shots'])]; T0 = {n: a for n, a, _ in CUT}; LN = TM['lines']
CAPY = dict(hook=0.78, street=0.78, wide=0.78, nowhere=0.78, hold=0.78, shake=0.78, shaket=0.78, scratch=0.78, land=0.78, sign=0.78, never=0.78, rule=0.84, terry=0.78, rent=0.78, ear=0.70, night=0.82, words=0.78, whisper=0.83, laugh=0.78, answer=0.82, why=0.78, promised=0.82, dark=0.82, chair=0.78, nobody=0.82, paw=0.78, still=0.78, lay=0.78, cold=0.78, bells=0.84, shout=0.78, push=0.78, climb=0.78, table=0.78, under=0.78, flip=0.78, tag=0.84, reads=0.84, alone=0.78, lost=0.78, lamp=0.78, said=0.82, eye=0.78, rise=0.78, step=0.78, ran=0.78, hills=0.78, sea=0.78, all=0.78, far=0.78, house=0.78, porch=0.86, lady=0.78, sip=0.78, twitch=0.78, wagt=0.78, wag=0.78, hug=0.78, end=0.78)
_s = open(HD + '/../ep3-cat/scenes.py').read(); [exec(_re.search(r'^def ' + f + r'\(.*?(?=^def |^class |^[a-z_]+ = )', _s, _re.M | _re.S)[0], globals()) for f in ('quake', 'mouths', 'room')]
def rig(P, par, K, sway=.0025, e=eio):   # camera through keys (k, place, target, lens) in a group's own metres; par 'root' follows the dog's feet, None = the world
    def f(u, k, j=(0, 0), foc=None, fs=2.8):
        i = max(0, min(len(K) - 2, sum(k >= q[0] for q in K) - 1)); a, b = K[i], K[i + 1] if len(K) > 1 else K[0]; q = e(seg(k, a[0], b[0])) if len(K) > 1 else 0; p, g = V(a[1]).lerp(V(b[1]), q), V(a[2]).lerp(V(b[2]), q); d = (g - p).length; p = p + hh(u, sway * d); g = g + hh(u, sway * d * 1.5, 3)
        if par == 'root': o = P.d.root.location; p, g = p + o, g + o
        elif par is not None: bpy.context.view_layer.update(); mw = par.matrix_world; p, g = mw @ p, mw @ g
        s = V((j[0], 0, j[1])); cam(p + s, g + s, lerp(a[3], b[3], q), focus=foc, f=fs)
    return f
def ppl(par, L, s=1.7): D = []; [D.append((actor(q[0], q[1], q[6] if len(q) > 6 else s, par), q)) for q in L]; [d.at(q[2], q[3], q[4], q[5]) for d, q in D]; return [d for d, _ in D]
def strollers(par, n=46, seed=1, y=(-44, 62), x=1.9, poses=('walk', 'walk2')): r = RG(seed); Y = r.uniform(*y, n); g = r.choice([-1, 1], n); return Folk(par, np.c_[g * r.uniform(.5, x, n), Y, np.full(n, GZ)], np.where(g > 0, 0, pi), 1.7, poses, hop=.14, sp=14, seed=seed)
def wk(d, u, i=0, sp=9): a = sin(u * sp + i * 2); d.pose(arm=((.6 * a, .05), (-.6 * a, .05)), leg=(-.5 * a, .5 * a), shin=(max(0, .5 * a), max(0, -.5 * a)), head=(0, 0, .1 * a))
def puffs(n, P, spread, size, col='#e8dcc4', seed=0, up=14):   # billowing dust from a paw: small copies of the cotton-wool clouds
    r = RG(seed); n = max(10, n // 4); m = T(col, rough=1., coat=0, em=.10); O = []
    for i in range(n): o = cumulus(i % 4, 0, 0, -999, 1); me = o.data.copy(); me.materials.clear(); me.materials.append(m); o.data = me; O.append((o, 6.283 * i / n + r.uniform(-.2, .2), r.uniform(.6, 1), r.uniform(.6, 1.2)))
    def f(t): [(vis(o, 0 < t < 1.3), setattr(o, 'location', (P[0] + cos(a) * spread * q * eo(min(1, t / 1.0)), P[1] + sin(a) * spread * q * eo(min(1, t / 1.0)), P[2] + up * z * .5 * eo(min(1, t / 1.2)))), setattr(o, 'rotation_euler', (0, 0, a + .6 * t)), setattr(o, 'scale', (size * z * (.35 + .9 * eo(min(1, t / .5))) * (1 - ss(t, .35, 1.3)) + .001,) * 3)) for o, a, q, z in O]
    return f
# --- day --------------------------------------------------------------------------------------------------------------------------
def hook():
    P = Place(); c = rig(P, 'root', ((0, (-80, -395, 24), (-2, -120, 128), 24), (.42, (-120, -330, 165), (0, -95, 160), 27), (1, (-62, -44, 186), (6, 30, 147), 25))); s = strollers(P.tn, 60); D = puffs(60, (-26, -96, 2), 40, 7, up=9)
    def up(u, k): P.go(u, 1.7, .84); P.d.mouth(.25 + .1 * sin(u * 7)); P.d.eyes(1 - .97 * pulse(u, .62, .06)); s.up(u); D(u - .27); c(u, k, quake(u, .27, 3.0, .2))
    return up
def street():
    P = Place(); D = ppl(P.tn, [(0, 'flat', -1.6, 41, GZ, 0), (KID, 'calm', 1.5, 44.5, GZ, pi), (3, 'calm', -1.9, 36, GZ, 0), (4, 'flat', 1.9, 33, GZ, 0)]); s = strollers(P.tn, 40, 2, (-44, 28)); c = rig(P, P.tn, ((0, (-.6, 52.5, 3.3), (0, -40, 15), 22), (1, (-.3, 49.5, 3.3), (0, -40, 17), 22)))
    def up(u, k): P.go(u, 1.7, .2); s.up(u); [(wk(d, u, i), d.at(x, y - u * 1.6 * (-1 if i == 1 else 1), GZ, yw), act(d, u)) for i, (d, (x, y, yw)) in enumerate(zip(D, ((-1.6, 41, 0), (1.5, 42.5, pi), (-1.9, 36, 0), (1.9, 33, 0))))]; c(u, k)
    return up
def wide():
    P = Place(); c = rig(P, 'root', ((0, (-560, -330, 92), (0, -50, 112), 27), (1, (-520, -360, 86), (0, -66, 114), 27)))
    def up(u, k): P.go(u, 1.7, .55); P.d.mouth(.3); c(u, k)
    return up
def nowhere():
    P = Place(); c = rig(P, P.tn, ((0, (.6, -26.3, 3.0), (.3, -16, 3.4), 26), (1, (.5, -25.0, 3.0), (.3, -16, 3.35), 26))); m = actor(MAYOR, 'flat', 1.9, P.tn); m.at(-1.1, -17.6, GZ, .15); e = empty((1.75, -16.0, GZ), P.tn); hold(point((-1, -24, 6.5), 2600, '#fff0d8', 1.5), P.tn); hold(cyl(.13, 5.4, '#9a6234' and T('#9a6234', rough=.7), (0, 0, 2.7)), e)
    for i, (t, a, z, col) in enumerate((('SOMEWHERE', .10, 4.9, '#ffd23c'), ('ELSEWHERE', -.14, 3.95, '#7ad0f0'), ('NOT SURE', .06, 3.0, '#ff9ab0'))): q = empty((0, -.16, z), e); q.rotation_euler = (0, a, .18 * (-1) ** i); hold(B_((3.0, .14, .78), col, (0, 0, 0), .08), q); hold(word(t, .46, '#2a1a10', (0, -.10, -.0), deep=.01), q)
    mp = empty(); hold(B_((.62, .02, .44), '#fff6df', (0, 0, 0), .02), mp); hold(curve([(-.22, -.016, -.1), (-.1, -.016, .1), (.05, -.016, -.05), (.2, -.016, .12)], .012, T('#e23b3b'), mp), mp); hold(word('?', .2, '#2f6fd6', (.18, -.02, -.1), deep=.002), mp); mp.parent = m.body; mp.location = (0, -.40, .30); mp.rotation_euler = (-.5, 0, 0)
    def up(u, k): P.go(u, 1.7, .8); h = .35 * sin(u * 3.4); m.pose(arm=((.95, -.10), (.95, -.10)), fore=((.55, -.2), (.55, -.2)), head=(.28 if u < .75 else -.05, .25 * ss(u, .8, 1.), h * (u < .75))); mp.rotation_euler = (-.5, pi * ss(u, .25, .6), 0); act(m, u); c(u, k)
    return up
def rope_line(P, n=6):
    L = [(KID, 'calm', -3.35, -3.4, GZ, .25), (0, 'flat', -3.3, -.9, GZ, .2), (1, 'flat', -3.35, 1.7, GZ, .1), (4, 'flat', -3.3, 4.2, GZ, .2), (5, 'flat', 3.3, .2, GZ, -.2), (2, 'flat', 3.3, 3.0, GZ, -.1), (6, 'flat', 3.3, 5.8, GZ, -.2)]; return ppl(P.tn, L), L
def hold_():
    P = Place(); D, L = rope_line(P); c = rig(P, P.tn, ((0, (-.3, -10.2, 2.7), (-2.6, -1, 2.3), 27), (1, (-.4, -9.0, 2.6), (-2.7, -1, 2.3), 27)))
    def up(u, k):
        P.go(u * .5, 1.7, .1)
        for i, (d, q) in enumerate(zip(D, L)): g = ss(u, .35 + .05 * i, .55 + .05 * i); r = q[2] < 0; a, b = (lerp(.1, .75, g), lerp(.05, .75, g)), (lerp(.1, .5, g), .05); d.pose(arm=(a, b) if r else (b, a), fore=((.3 * g, 0), (.3 * g, 0)), leg=(.25 * g, -.25 * g), head=(-.06 * g, 0, 0), up=-.05 * g); d.at(q[2], q[3], q[4], q[5]); act(d, u, .3 * g)
        c(u, k)
    return up
SHK = lambda u: sin(u * 27) * min(1, u / .12)
def shaking(P, u, a=1.): d = P.d; q = SHK(u) * a; d.stand(.1); d.bod.rotation_euler = (0, .17 * q, .05 * sin(u * 27 + 1)); d.neck(.62, .10 * q); d.look(.25 * sin(u * 27 - 1), .05, .55 * sin(u * 27 - .9)); d.eyes(.25); d.ears(.35 * q, .9 + .5 * q, 0); d.mouth(.25)
def shake():
    P = Place(); c = rig(P, 'root', ((0, (-210, -560, 130), (0, -60, 118), 27), (1, (-190, -520, 130), (0, -60, 122), 27))); F = Fluff((0, -60, 150), (190, 260, 130), 240, 2.6, 4, (10, -40, 20), '#fbd08a'); F2 = Fluff((0, -60, 190), (160, 200, 90), 90, 3.4, 7, (-30, -60, 50), '#9fdcff')
    def up(u, k): shaking(P, u + .1); F.up(u * 4); F2.up(u * 4); c(u, k)
    return up
def shaket():
    P = Place(); D, L = rope_line(P); c = rig(P, P.tn, ((0, (-.3, -10.2, 3.1), (-2.3, -1, 2.9), 25), (1, (-.4, -9.7, 3.1), (-2.4, -1, 2.9), 25))); hats = [put(m_cap(), 0, 0, 0, 0, 1.8, P.tn) for _ in range(5)]; r = RG(2)
    def up(u, k):
        shaking(P, u + .7)
        for i, (d, q) in enumerate(zip(D, L)): s = SHK(u + .7 - .03 * i); g = -1 if q[2] < 0 else 1; d.pose(arm=((2.9, .1), (2.9, .1)), leg=(.3 * s + .2, -.3 * s), shin=(.4, .7), head=(-.3, 0, 0)); d.say('yell'); act(d, u, .6, 1.15, False); d.root.location = (g * 3.9, q[3] + .1 * s, 2.0); d.root.rotation_euler = (0, -g * (1.35 + .35 * s), .2 * s)
        [(setattr(o, 'location', (-2 + 1.3 * i + 2 * u * (i - 2), -5 + 1.6 * i, 4.2 + 5 * u - 6 * u * u + .4 * i)), setattr(o, 'rotation_euler', (u * 9 + i, i, u * 7))) for i, o in enumerate(hats)]; c(u, k)
    return up
def scratch():
    P = Place(skip=((4, 5), (5, 5), (5, 6), (4, 6), (5, 4))); c = rig(P, P.tn, ((0, (-7, -24, 17), (24, 16, 12), 21), (1, (-5, -21, 16), (24, 15, 14), 21))); hs = put(m_house(2), 21, 9, .3, .4, 2.3, P.tn); r = RG(3); deb = [(put(m_tree(i), 0, 0, 0, 0, 1.2, P.tn), r.uniform(-1, 1, 3)) for i in range(7)]; F = Fluff((26, 12, 9), (24, 26, 18), 150, .45, 4, (-8, -4, 6), '#f4c468'); cr = Folk(P.tn, np.c_[RG(5).uniform(-2, 2, 26), RG(6).uniform(-14, 22, 26), np.full(26, GZ)], RG(7).uniform(0, 6.28, 26), 1.7, ('run',), 'scared', hop=.5, sp=15)
    def up(u, k):
        d = P.d; d.stand(.1); q = ss(u, .05, .55); w = sin(u * 24) * ss(u, .5, .65); d.bod.rotation_euler = (0, -.05 * q + .012 * w, 0); d.neck(.75, .15 * q); d.look(.3 * q, .1, .35 * q); d.paw('BL', (lerp(1.3, 1.55 + .05 * w, q), lerp(3.15, .95 + .34 * w, q), lerp(.46, 7.05 + .12 * w, ss(u, .05, .5)))); f = max(0, u - .78); cr.up(u); F.up(u * (1 + 3 * ss(u, .5, .7)))
        hs.location = (21 - 17 * f, 9 - 21 * f, .3 + 26 * f - 11 * f * f); hs.rotation_euler = (2.6 * f, -3.4 * f, .4 + 2 * f); [(setattr(o, 'location', (24 + 4 * v[0] - (9 + 9 * v[1]) * f2, 12 + 9 * v[1] - 14 * f2 * (1 + v[2]), .2 + (26 + 8 * v[0]) * f2 - 19 * f2 * f2)), setattr(o, 'rotation_euler', (5 * f2 * v[0], 5 * f2 * v[1], 0))) for i, (o, v) in enumerate(deb) for f2 in (max(0, u - .62 - .09 * i),)]; c(u, k, quake(u, .55, .25, .9, 30))
    return up
def land():
    P = Place(skip=((2, 4), (3, 4), (2, 3), (3, 3), (2, 5), (3, 5))); e = empty((0, 1, .5), P.tn); put(m_house(2), 0, 3.0, 0, 0, 2.5, e); s = signboard([('THE', '#3a2418'), ('HENDERSONS', '#e23b3b')], 4.6, 1.9, .8, e, (-4.4, 0, -.2), .12, size=.66); D = ppl(e, [(dict(FOLK[1]), 'flat', -1.9, -1.6, 0, .05), (dict(FOLK[4]), 'flat', 1.9, -1.5, 0, -.05), (dict(FOLK[0]), 'flat', .75, -2.2, 0, 0, 1.25), (dict(FOLK[6]), 'flat', -.6, -2.3, 0, 0, 1.1)]); c = rig(P, P.tn, ((0, (-.3, -11.5, 4.0), (-1.0, 1, 3.4), 24), (1, (-.3, -9.6, 3.4), (-1.0, 1, 2.9), 24))); b = puffs(18, (0, 3, 1.0), 7, 1.1, up=2)
    for d in D[:2]: m = empty(); [hold(o, m) for o in (cyl(.085, .13, T('#ffffff', rough=.3), (0, 0, 0)),)]; bag(m, d, 'R', (0, -.10, -.27), (1.2, 0, 0))
    def up(u, k):
        P.go(u * .6, 1.7, .3); t = .17; z = (1 - (u / t) ** 2) * 12 if u < t else .9 * abs(sin((u - t) * 11)) * math.exp(-(u - t) * 7); e.location.z = .5 + z; e.rotation_euler = (0, .10 * math.exp(-max(0, u - t) * 5) * cos(u * 18), 0); b.__call__(u - t)
        for i, d in enumerate(D): h = .3 * math.exp(-max(0, u - t) * 4) * abs(sin(u * 13 + i)); d.pose(arm=((1.0, -.05), (0, .05)) if i < 2 else ((0, .05), (0, .05)), fore=((.9, 0), (.1, 0)) if i < 2 else ((.1, 0), (.1, 0)), head=(0, .05 * sin(i * 3), .1 * sin(u * 2 + i)), up=h); act(d, u)
        c(u, k, quake(u, t, .22, .2))
    return up
def nosign(P): e = signboard([('NO BUILDING', '#e23b3b'), 'ON THE TAIL'], 6.6, 3.0, 1.0, P.tn, (0, 67, .2), 0, size=.92); return e
def sign():
    P = Place(); nosign(P); cop = actor(WD.COP, 'flat', 1.9, P.tn); c = rig(P, P.tn, ((0, (4.5, 53.5, 7.0), (-.6, 69, 4.0), 23), (1, (13, 50.5, 17), (-3, 84, .5), 23)))
    def up(u, k): P.go(u * .7, 1.7, .4); P.d.wag(); cop.at(-4.9, 65.6, .3, .15); cop.pose(arm=((.0, .05), (2.1, .2)), fore=((.1, 0), (.9, -.4)), head=(0, 0, .15 * sin(u * 2))); act(cop, u); c(u, k)
    return up
def never():
    P = Place(); c = rig(P, 'root', ((0, (-250, 400, 190), (-6, 100, 128), 24), (1, (-280, 350, 186), (-6, 90, 128), 24)))
    def up(u, k): P.go(u, 1.7, .0); P.d.wag(); c(u, k)
    return up
def rule():
    P = Place(); nosign(P); cop = actor(WD.COP, 'flat', 1.9, P.tn); c = rig(P, P.tn, ((0, (-2.2, 56.4, 3.0), (-1.9, 67, 3.9), 25), (1, (-2.2, 57.0, 3.0), (-1.9, 67, 3.9), 25)))
    def up(u, k): P.go(u * .7, 1.7, .2); s = pulse(u, .55, .25); cop.at(-4.0, 65.8, .3, .2); cop.pose(arm=((.5 * s, .5 * s), (.5 * s, .5 * s)), fore=((1.0 * s, .6 * s), (1.0 * s, .6 * s)), head=(0, .18 * s, 0), up=.02 * s); act(cop, u, 0); c(u, k)
    return up
def tailshot(K, mode='day', **kw):
    def f():
        P = Place(mode, **kw); c = rig(P, P.tl, K)
        def up(u, k): P.go(u * .7, 1.7, .1); P.d.wag(); sit(P.terry, u); act(P.terry, u); c(u, k)
        return up
    return f
terry = tailshot(((0, (7.5, -17, 9.0), (-.3, 3, 2.9), 25), (1, (5.6, -13.5, 6.0), (.2, 2, 2.9), 25)))
def rent():
    P = Place(); c = rig(P, P.tl, ((0, (.5, -7.4, 2.7), (1.5, -.9, 2.2), 29), (1, (.6, -6.6, 2.7), (1.5, -.9, 2.25), 29)))
    def up(u, k): P.go(u * .7, 1.7, .1); q = ss(u, .45, .65); sit(P.terry, 0); P.terry.pose(arm=((1.05 + .6 * q, .1), (.35, .25)), fore=((1.0 + .5 * q, .2), (.5, .2)), leg=(1.35, 1.35), shin=(.9, .9), body=(-.45, 0, 0), head=(.35, .12 * q, .1 * sin(u * 3)), up=.18); c(u, k)
    return up
def ear():
    P = Place(); c = rig(P, 'root', ((0, (-70, -430, 205), (-14, -130, 190), 30), (1, (-50, -196, 212), (-36, -122, 207), 30)))
    def up(u, k): P.go(u, 2.2, .0); P.d.eyes(1 - .97 * pulse(u, .7, .07)); P.gp.at(-3.0, -6.0, 0, .2); P.gp.pose(arm=((2.5 + .3 * sin(u * 9), .3), (.2, .05))); act(P.gp, u); c(u, k)
    return up
# --- night ------------------------------------------------------------------------------------------------------------------------
NK = ((0, (-120, -470, 200), (-10, -120, 178), 29), (1, (-104, -400, 204), (-14, -120, 182), 29)); MOON = (1500, 5200, 2700)
def night():
    P = Place('night', moonp=MOON, lit=False); c = rig(P, 'root', NK)
    def up(u, k): P.go(u, 2.2, .1); q = ss(u, .62, .72) * (1 - .25 * pulse(u, .80, .04)); P.lit(q); P.d.eyes(.8 - .78 * pulse(u, 1.25, .07)); P.gp.at(-4.6, -5.6, 0, .3); P.gp.pose(arm=((2.6, .1), (.2, .05)), fore=((.2, 0), (0, 0))); c(u, k)
    return up
def words():
    P = Place('night', moonp=MOON, lit=True); K = actor(KID, 'calm', 1.7, P.den); c = rig(P, P.den, ((0, (-9.5, -20, 6.5), (.5, -2, 3.0), 23), (1, (-6.5, -18, 5.6), (1.2, -2, 3.0), 23))); l = point((-2, -9, 6), 900, '#ffc070', 1.); hold(l, P.den)
    def up(u, k): P.go(u * .6, 2.2, .3); x = lerp(1.0, 5.2, min(1, u / 1.2)); wk(P.gp, u if u < 1.2 else 0, 0, 8); P.gp.at(x, -5.2, 0, 1.2); act(P.gp, u); K.at(-2.6, -3.4, 0, .5); K.pose(head=(-.05, 0, .5)); act(K, u); c(u, k)
    return up
def furwall(par, loc, yaw): e = empty(loc, par); e.rotation_euler = (0, 0, yaw); furry('wall', lambda X, Y, Z: ell(X, Y, Z, (0, 2.0, 0), (4.2, 2.0, 3.6)), (-4.4, -.3, -3.8), (4.4, 4.2, 3.8), .2, 26000, lambda P: np.stack([.3 * P[:, 0], 0 * P[:, 0], -1 + 0 * P[:, 0]], 1), lambda P: .55 + 0 * P[:, 0], ('t', .05, 0.), .022, par=e); return e
def whisperer(who, kid=False):   # the same picture twice: first Grandpa, later the kid
    def f():
        P = Place('night', moonp=MOON, lit=True, gp=False, town_=False, trees=5000); d = actor(who, 'calm', 2.3 if not kid else 1.9, P.den, True); furwall(P.den, (8.6, -6.2, 3.2), .95 - pi / 2 + .35); z = 3.55 if not kid else 2.75; c = rig(P, P.den, ((0, (3.4, -13.6, z + .2), (6.0, -7.0, z - .05), 40), (1, (3.8, -12.6, z + .15), (6.0, -7.0, z - .05), 40))); hold(point((2.2, -10.5, 5.2), 420, '#ffb868', .6), P.den); hold(point((8.5, -13, 6.5), 130, '#8fa8ff', 1.), P.den); ln = LN['k1' if kid else 'g1']; a = ln[0] - T0['said' if kid else 'whisper']; b = a + ln[1] - ln[0] - .1
        if kid: P.d.lie(1); P.d.ears(0, .05); P.d.eyes(0)
        def up(u, k):
            if not kid: P.go(u * .4, 2.2, .3)
            d.at(5.5, -7.3, 0, .12); d.pose(arm=((.2, .05), (1.75, .12)), fore=((.3, 0), (.35, 0)), body=(.12, .05, 0), head=(.03, -.05, .22 - .1 * ss(u, .1, .5))); act(d, u, .75 if kid else .5, 1 if not (kid and u > b + .05) else .1 + .9 * (1 - ss(u, b + .05, b + .2)), True); mouths(d, u, a, b, 'line' if kid else 'smile', ('o', 'line', 'o', 'yell', 'line') if False else ('o', 'line', 'smile')); c(u, k)
        return up
    return f
whisper = whisperer(GPA); said = whisperer(KID, True)
def laugh():
    P = Place('night', moonp=MOON, lit=True); L = [(3, 'loud', -2.0, -24.5, GZ, .2), (0, 'loud', -.5, -23.3, GZ, 0), (1, 'loud', 1.0, -24.3, GZ, -.1), (4, 'loud', 2.4, -23.2, GZ, -.25), (5, 'loud', -3.2, -22.6, GZ, .2)]; D = ppl(P.tn, L); hold(point((-1, -30, 6), 900, '#ffcf90', 1.), P.tn); c = rig(P, P.tn, ((0, (.2, -30.9, 2.3), (-.1, -23, 2.7), 25), (1, (.1, -30.0, 2.3), (-.1, -23, 2.7), 25)))
    def up(u, k):
        P.go(u * .6, 2.2, .3)
        for i, (d, q) in enumerate(zip(D, L)): s = abs(sin(u * 12 + i * 1.3)); d.pose(arm=((2.1, .15) if i % 2 == 0 else (.9, -.3), (.9, -.35)), fore=((.2, 0) if i % 2 == 0 else (1.1, 0), (1.1, 0)), body=(-.10 - .10 * s, 0, 0), head=(-.25 - .12 * s, 0, .1 * sin(u * 4 + i)), up=.05 * s); d.at(*q[2:6]); act(d, u, .2, .55 + .3 * s, False)
        c(u, k)
    return up
def answer():
    P = Place('night', moonp=MOON, lit=True, town_=False, trees=9000); c = rig(P, 'root', ((0, (-60, -330, 178), (-7, -150, 178), 36), (1, (-54, -306, 180), (-8, -150, 180), 36)))
    def up(u, k): P.go(u * .4, 2.2, .3); P.d.eyes(.85 * (1 - .97 * pulse(u, .55, .09)), .2, (.05, .02), .25); P.d.ears(.25 * pulse(u, .85, .12), .1); c(u, k)
    return up
# --- Grandpa's kitchen --------------------------------------------------------------------------------------------------------------
GOLD = dict(metallic=.92, rough=.20)
def tagdisc(txt=True):   # the breakfast table: a round gold tag, writing on its underside (local -z), a ring at one end
    e = empty(); g = T('#f2b632', **GOLD); hold(lathe('tg', [(.01, .12), (2.45, .12), (2.6, .05), (2.6, -.05), (2.45, -.12), (.01, -.12)], g, 90), e); hold(mesh('rm', rings(np.array([(2.36 * cos(a), 2.36 * sin(a), -.13) for a in np.linspace(0, 6.2832, 80)]), np.full(80, .07), 8), grid_faces(80, 8), g), e); hold(mesh('lo', rings(np.array([(.46 * cos(a), 2.95 + .46 * sin(a), 0) for a in np.linspace(0, 6.2832, 40)]), np.full(40, .12), 10), grid_faces(40, 10), g), e)
    if txt:
        for s, z, y in (('MY NAME IS', .42, 1.35), ('BISCUIT', .98, .62), ("IF I'M LOST", .46, -.38), ('PLEASE HELP', .46, -.95), ('ME HOME', .46, -1.52)): w = word(s, z, '#4a2c08', (0, y, -.135), (pi, 0, 0), deep=.02); w.scale = (1, 1, 1); w.rotation_euler = (pi, 0, pi); hold(w, e)
    f = empty(); f.rotation_euler = (0, 0, pi); [hold(o, f) for o in list(e.children)]; hold(f, e); return e
def chair(x, y, yaw, col): e = empty((x, y, 0)); e.rotation_euler = (0, 0, yaw); [hold(B_(s, col, l, .15), e) for s, l in (((1.3, 1.2, .18), (0, 0, 1.15)), ((1.3, .18, 1.7), (0, .6, 2.1)))]; [hold(cyl(.08, 1.1, T(col, rough=.6), (a * .5, b * .45, .55)), e) for a in (-1, 1) for b in (-1, 1)]; return e
def bowl_(x, y, z, par=None): e = empty((x, y, z), par); hold(lathe('bw', [(.01, .02), (.25, .02), (.46, .30), (.42, .30), (.2, .08), (.01, .08)], T('#5aa8f0', rough=.25, coat=.6), 40), e); hold(lathe('por', [(.41, .24), (.2, .27), (.01, .29)], T('#f6e2b8', rough=.8), 30), e); return e
def kitchen(mood='warm'):
    col, pw = {'warm': ('#ffe2b0', 560), 'dim': ('#9db2e8', 150), 'grey': ('#cddcf0', 430)}[mood]; y = room(10, 8, 13, '#f0cd92', '#b8824a', win=(2.6, 2.0), wx=-2.4, wz=3.7, col=col, pw=pw); o = B_((9, .2, 6), '#8ec4f2' if mood != 'dim' else '#1c2a66', (-2.4, y + 2.6, 3.7), em=.9 if mood == 'warm' else .55)
    t = tagdisc(); t.location = (0, 0, 2.0); t.rotation_euler = (0, 0, -pi / 2 - .5); leg = [hold(cyl(.28, 1.8, T('#8a5a34', rough=.6), (0, 0, .9), r2=.45), empty())]; B_((2.4, .5, .16), '#a8743c', (2.6, y - .2, 4.3), .1); [cyl(.16, .5, T(c, rough=.3, coat=.4), (x, y - .25, 4.62)) for x, c in ((1.8, '#e23b3b'), (2.3, '#ffd23c'), (2.8, '#5aa8f0'), (3.3, '#ffffff'))]
    pic = empty((2.5, y - .17, 2.9)); [hold(o, pic) for o in (B_((1.9, .1, 1.5), '#8a5a34', (0, 0, 0), .1), B_((1.6, .12, 1.2), '#bfe3fb', (0, -.01, 0), .02), blob(.42, .05, .36, T('#e9a548', rough=.9), (.2, -.08, -.12), 1), blob(.12, .05, .28, T('#8f4f22', rough=.9), (.55, -.10, -.10), 1), blob(.09, .05, .07, T('#1d1414'), (.14, -.13, -.16), 1), blob(.05, .03, .06, T('#1d1414'), (.02, -.13, .03), 1), blob(.05, .03, .06, T('#1d1414'), (.30, -.13, .03), 1), blob(.16, .05, .18, T('#f0c0a0', rough=.6), (-.42, -.08, .08), .7), blob(.18, .05, .09, T('#7a6244', rough=.9), (-.42, -.10, .25), .8), blob(.20, .05, .22, T('#3f8a5a', rough=.8), (-.42, -.07, -.36), .7))]
    hg = empty((0, .2, 5.3)); L, lit_ = lantern_(.38, mood == 'warm'); L.parent = hg; L.location = (0, 0, -.9); L['p'] = 160.; lit_(1 if mood == 'warm' else 0); hold(cyl(.03, 2.0, T('#3a3230'), (0, 0, 1.0)), hg); return y, t, leg, hg
def sitting(d, x, y, yaw, **k): d.at(x, y, .74, yaw); d.pose(**{**dict(arm=((.7, .0), (.7, .0)), fore=((.75, -.2), (.75, -.2)), leg=(1.45, 1.45), shin=(1.4, 1.4)), **k})
def why():
    y, t, leg, hg = kitchen(); chair(-2.5, 1.3, -.9, '#c8503c'); chair(2.5, 1.3, .9, '#3f7fd0'); G = actor(GPA, 'calm', 2.1, None, True); K = actor(KID, 'flat', 1.9); bowl_(-1.1, .25, 2.12); bowl_(1.1, .25, 2.12); c = rig(None, None, ((0, (0, -9.8, 4.6), (0, .6, 2.7), 27), (1, (.3, -8.6, 4.3), (.1, .6, 2.8), 27)))
    def up(u, k): hg.rotation_euler = (.03 * sin(u * 2), .05 * sin(u * 1.7), 0); sitting(K, -2.35, 1.1, 1.0, head=(0, 0, .15)); mouths(K, u, .1, 1.1, 'line'); act(K, u, .3); q = .25 * sin(u * 6); sitting(G, 2.35, 1.1, -1.0, arm=((.7, 0), (.9 + .2 * q, 0)), fore=((.75, -.2), (1.0 + q, -.2)), head=(.25, 0, 0)); act(G, u, .1); c(u, k)
    return up
def promised():
    y, t, leg, hg = kitchen(); chair(2.5, 1.3, .9, '#3f7fd0'); G = actor(GPA, 'calm', 2.1, None, True); bowl_(.7, .25, 2.12); c = rig(None, None, ((0, (.3, -3.7, 3.95), (2.15, 1.0, 3.35), 36), (1, (.5, -3.1, 3.9), (2.15, 1.0, 3.38), 37)))
    def up(u, k): hg.rotation_euler = (.03 * sin(u * 2), .05 * sin(u * 1.7), 0); q = ss(u, .85, 1.25); sitting(G, 2.35, 1.1, -.62, arm=((.85, .05), (.75, .0)), fore=((.45, -.1), (.5, -.1)), head=(.08 + .30 * q, 0, .05)); mouths(G, u, .24, .85, 'line', ('o', 'line', 'smile')); act(G, u, .8, 1 - .45 * q, False); c(u, k)
    return up
# --- the lamp stays off ------------------------------------------------------------------------------------------------------------
def dark():
    P = Place('night', moonp=MOON, lit=False, gp=False); c = rig(P, 'root', ((0, *NK[0][1:]), (1, (-82, -300, 210), (-26, -120, 194), 30)))
    def up(u, k): P.go(u, 2.6, .1); P.d.eyes(.8 - .78 * pulse(u, .9, .07), 0, (0, .05), .3 * k); P.d.ears(.30 * pulse(u, 1.45, .14) - .1, .1); c(u, k)
    return up
def chair_():
    y, t, leg, hg = kitchen('dim'); chair(.3, .9, .25, '#3f7fd0'); o = put(m_cap(), .42, 1.42, 3.02, .25, 2.3); o.rotation_euler = (.25, .12, .3); t.location = (3.1, 1.2, 2.0); leg[0].location = (3.1, 1.2, .9); c = rig(None, None, ((0, (-.9, -5.6, 3.2), (.5, 1.0, 2.3), 30), (1, (-.8, -5.2, 3.2), (.5, 1.0, 2.35), 30)))
    area((-5, -2, 6), (.4, 1, 2), 2, 420, '#a8bcff'); return lambda u, k: c(u, k)
def nobody():
    P = Place('night', moonp=(1500, 5200, 2000), lit=False, gp=False); K = actor(KID, 'flat', 1.7, P.tn); hold(point((-3, -14, 5), 320, '#ffcf98', 1.), P.tn); hold(point((3, -3, 7), 200, '#8fa8ff', 1.), P.tn); c = rig(P, P.tn, ((0, (.8, -10.8, 2.6), (.12, -6, 2.65), 34), (1, (.5, -9.5, 2.65), (.05, -6, 2.72), 36)))
    def up(u, k): P.go(u * .35, 2.6, .3); K.at(0, -6, GZ, .08); K.pose(arm=((.05, .02), (.05, .02)), head=(-.30 + .28 * ss(u, .9, 1.5), 0, -.08)); act(K, u, .9); c(u, k)
    return up
# --- she stops -----------------------------------------------------------------------------------------------------------------------
def paw():
    P = Place('dawn', lit=False, gp=False, trees=9000); c = rig(P, None, ((0, (-74, -195, 9), (-27, -88, 24), 27), (1, (-72, -190, 9), (-27, -88, 22), 27))); D = puffs(64, (-25, -92, 1), 62, 4.5, '#f2d8c0', up=4)
    def up(u, k): d = P.d; d.stand(.15); q = min(1, u / .30); d.paw('R', (-1.15, -2.95 - .55 * 1 - (1 - q) * -.9, .46 + 1.0 * (1 - q * q))); d.neck(.7); D(u - .30); c(u, k, quake(u, .30, 2.4, .16))
    return up
def still():
    P = Place('dawn', lit=False, gp=False); c = rig(P, None, ((0, (-250, -600, 92), (0, -60, 112), 28), (1, (-240, -575, 92), (0, -60, 110), 28)))
    def up(u, k): d = P.d; d.stand(.1 + .15 * k); q = ss(u, .1, 1.3); d.neck(lerp(.80, .30, q)); d.look(.1 * q, .18 * q, .04); d.eyes(1 - .45 * q - .5 * pulse(u, .5, .07), 0, (0, -.1 * q), .6 * q); d.ears(.5 * q, .05); d.wag(lambda i: (.06 - .5 * q if i == 0 else -.03, 0, 0)); c(u, k)
    return up
def lay():
    P = Place('dawn', lit=False, gp=False); c = rig(P, None, ((0, (-380, -470, 110), (0, -70, 88), 27), (1, (-350, -450, 76), (0, -84, 62), 27))); D = puffs(90, (0, -60, 4), 150, 10, '#f2d8c0', up=16)
    def up(u, k): q = min(1, u / .85); P.d.lie(q); P.d.eyes(.6 - .25 * q, 0, (0, -.1), .7); P.d.ears(.55, .1); P.d.wag(lambda i: (lerp(-.44, -.62, q) if i == 0 else lerp(-.03, .07, q), 0, .05 * q)); D(u - .74); c(u, k, quake(u, .74, 5., .2))
    return up
def lying(P, sad=.7, open_=.35): P.d.lie(1); P.d.eyes(open_, 0, (0, -.08), sad); P.d.ears(.55, .1); P.d.wag(lambda i: (-.62 if i == 0 else .07, 0, .05))
def breath(D, u):
    for d, o, p in D: q = ((u * .8 + p) % 1) / .7; vis(o, q < 1); o.location = (.10 * min(1, q), -.24 - .22 * min(1, q), .07 - .02 * min(1, q)); o.scale = (.02 + .05 * min(1, q) * (1.02 - min(1, q) ** 3),) * 3
def cold():
    P = Place('grey', lit=False, gp=False); lying(P); L = [(KID, 'flat', .1, -7.2, GZ, .05), (0, 'flat', -2.3, -4.4, GZ, .2), (1, 'flat', 2.3, -4.6, GZ, -.2), (5, 'flat', -1.1, -2.2, GZ, .1), (4, 'flat', 1.3, -1.8, GZ, 0)]; D = ppl(P.tn, L); m = M('br'); m.set(Base_Color=C('#ffffff'), Emission_Color=C('#ffffff'), Emission_Strength=.5, Alpha=.35); B = [(d, hold(ball(1, m.m, (0, 0, 0), 14), d.head), i * .23) for i, d in enumerate(D)]; c = rig(P, P.tn, ((0, (.9, -14.6, 2.2), (0, -5, 2.0), 27), (1, (.6, -13.2, 1.9), (0, -5.6, 1.7), 27)))
    for d, cl in zip(D[1:], ('#8a5ac0', '#2f8a7a', '#c8503c', '#3f6fc0')): hold(mesh('bk', rings(smooth_path(np.array([(0, 0, .55), (0, .02, .42), (0, .04, .1), (0, .05, -.3)]), 12), np.interp(np.linspace(0, 1, 12), [0, .2, 1], [.22, .40, .50]), 28), grid_faces(12, 28), stripes('blk' + cl, cl, '#fff3de', 5, 2, .95)), d.body)
    def up(u, k):
        for i, (d, q) in enumerate(zip(D, L)): s = .05 * sin(u * 42 + i * 2); d.pose(arm=((.6, -.35), (.6, -.35)), fore=((1.3, 0), (1.3, 0)), head=(.05, s, s)); d.at(q[2] + s * .3, q[3], q[4], q[5]); act(d, u, .7)
        q = ss(u, .35, .7); K = D[0]; K.pose(arm=((.25 + .55 * q, .05), (.1, .05)), leg=(1.9 * q, 1.5 * q), shin=(2.1 * q, 2.1 * q), body=(.25 * q, 0, 0), head=(.1 - .30 * q, 0, 0), up=-.24 * q); act(K, u, .9); breath(B, u); c(u, k)
    return up
def bells():
    P = Place('grey', lit=False, gp=False, grass_=False); lying(P); m = actor(MAYOR, 'loud', 1.9, P.tn); hold(cyl(.06, 9, T('#e8dcc4', rough=.9), (9.0, 32.0, 8.5)), P.tn); c = rig(P, P.tn, ((0, (-3.5, 25, 10.5), (11.4, 34, 9.6), 25), (1, (-2.5, 26, 10.0), (11.2, 34, 8.8), 25)))
    def up(u, k): a = sin(u * 9.5); P.bell.rotation_euler = (.85 * a, 0, 0); m.at(9.0, 31.4, 3.9 + 1.2 * abs(a), -pi / 2 + .6); m.pose(arm=((2.9, .05), (2.9, .05)), leg=(.5 * a, -.5 * a), shin=(.6, .6), head=(-.1, 0, 0)); act(m, u, .5, 1.1); c(u, k)
    return up
def shout():
    P = Place('grey', lit=False, gp=False); lying(P); L = [(2, 'loud', -2.4, -28, GZ, .15), (3, 'loud', -.8, -29, GZ, .05), (0, 'loud', .9, -29, GZ, -.05), (4, 'loud', 2.5, -28, GZ, -.15), (1, 'loud', -1.6, -26.3, GZ, 0), (5, 'loud', 1.7, -26.3, GZ, 0), (6, 'loud', 0, -26.6, GZ, 0)]; D = ppl(P.tn, L); c = rig(P, P.tn, ((0, (.3, -36.4, 2.6), (0, -27, 2.7), 25), (1, (.3, -35.4, 2.6), (0, -27, 2.7), 25)))
    for d in D[1:4:2]: o = mesh('mg', rings(np.array([(0, -.20, .09), (0, -.34, .09), (0, -.62, .11)]), np.array([.03, .06, .18]), 24), grid_faces(3, 24), T('#ffffff', rough=.4, coat=.4)); hold(o, d.head); hold(mesh('mr', rings(np.array([(.18 * cos(a), -.62, .11 + .18 * sin(a)) for a in np.linspace(0, 6.2832, 30)]), np.full(30, .016), 8), grid_faces(30, 8), T('#e23b3b')), d.head)
    def up(u, k): [(d.pose(arm=((1.9, -.25), (1.9, -.25)) if i % 2 else ((2.7, .3), (2.7, .3)), fore=((.9, 0), (.9, 0)) if i % 2 else ((.1, 0), (.1, 0)), body=(.12 + .05 * sin(u * 16 + i), 0, 0), head=(-.15, 0, 0), up=.05 * abs(sin(u * 14 + i))), d.at(*q[2:6]), act(d, u, .4, 1, False)) for i, (d, q) in enumerate(zip(D, L))]; c(u, k)
    return up
def push():
    P = Place('grey', lit=False, gp=False, skip=((2, 4), (3, 4), (2, 3), (3, 3), (2, 5), (3, 5))); lying(P); h = put(m_house(8), 3.9, 2.5, .3, 0, 2.7, P.tn); L = [(i % 7, 'scared', x, y, GZ, pi / 2 + .05 * (-1) ** i) for i, (x, y) in enumerate(((-.5, 1.1), (-.5, 2.6), (-.5, 4.0), (-1.9, 1.9), (-1.9, 3.4), (-3.2, 2.5)))]; D = ppl(P.tn, L); K = actor(KID, 'flat', 1.7, P.tn); c = rig(P, P.tn, ((0, (-.6, -10.4, 2.9), (-.1, 2, 2.7), 25), (1, (-.6, -9.4, 2.8), (-.1, 2, 2.6), 25)))
    def up(u, k):
        h.location.x = 3.9 + .04 * sin(u * 20)
        for i, (d, q) in enumerate(zip(D, L)): s = sin(u * 13 + i); d.pose(arm=((1.6, 0), (1.6, 0)), fore=((.05, 0), (.05, 0)), leg=(-.7 + .15 * s, .2 - .15 * s), shin=(.1, .5), body=(.45 + .04 * s, 0, 0), head=(-.3, 0, 0)); d.at(q[2] + .05 * s, q[3], q[4], q[5]); act(d, u, .5, .5, False)
        K.at(-2.5, -1.9, GZ, .1); K.pose(head=(0, .05, -.5 + .6 * ss(u, .35, .55))); act(K, u, .1); c(u, k)
    return up
def climb():
    P = Place('grey', lit=False, gp=False); lying(P, .7, .3); P.d.ears(0, .1); K = actor(KID, 'flat', 1.9, P.den); c = rig(P, P.den, ((0, (-16, -34, -3), (-2, -9, -5), 25), (1, (-12, -30, 4), (-1.5, -8, -.5), 25)))
    def up(u, k): z = lerp(-15.5, -2.2, k); s = sin(u * 10); K.at(-1, -10.5 + .118 * z, z, pi); K.pose(arm=((2.4 + .5 * s, .05), (2.4 - .5 * s, .05)), leg=(.8 + .5 * s, .8 - .5 * s), shin=(1.0, 1.0), head=(-.35, 0, 0)); c(u, k)
    return up
# --- the table ----------------------------------------------------------------------------------------------------------------------
def table():
    y, t, leg, hg = kitchen('grey'); chair(-2.5, 1.3, -.9, '#c8503c'); chair(2.5, 1.3, .9, '#3f7fd0'); o = put(m_cap(), 2.75, 1.75, 3.05, .9, 2.3); K = actor(KID, 'flat', 1.9); bowl_(-1.1, .25, 2.12); c = rig(None, None, ((0, (0, -9.8, 4.6), (0, .6, 2.7), 27), (1, (-.5, -8.0, 4.2), (-.35, .6, 2.7), 28)))
    def up(u, k): sitting(K, -2.35, 1.1, .9, head=(.28 - .15 * ss(u, 1.1, 1.5), 0, .35 * ss(u, .5, .9))); act(K, u, .9); c(u, k)
    return up
def under():
    y, t, leg, hg = kitchen('grey'); leg[0].hide_render = True; cyl(.2, 1.8, T('#8a5a34', rough=.6), (-1.7, 1.2, .9)); cyl(.2, 1.8, T('#8a5a34', rough=.6), (1.7, 1.2, .9)); K = actor(KID, 'flat', 1.9); t.rotation_euler = (0, 0, 0); area((0, -4.5, .6), (0, 0, 2), 1.5, 160, '#fff0c8'); c = rig(None, None, ((0, (.9, -6.4, .75), (0, 1.0, 1.55), 27), (1, (.7, -5.6, .55), (0, 1.0, 1.6), 27)))
    def up(u, k): q = eb(min(1, u / .5)) if 'eb' in globals() else ss(u, 0, .45); K.at(0, 2.7, lerp(.9, .02, q), 0); K.pose(arm=((.9, .2), (.9, .2)), leg=(1.6, 1.6), shin=(2.0, 2.0), body=(.75, 0, 0), head=(-.95 * q, .35 * ss(u, .5, .9), 0), up=-.28); act(K, u, .3, 1 + .15 * ss(u, .6, .8)); c(u, k)
    return up
def tagroom(): y, t, leg, hg = kitchen('grey'); [vis(q, False) for q in list(leg) + list(hg.children_recursive)]; area((-3, -6, 5), (0, 0, 2.5), 3, 420, '#ffe2a8'); return y, t
def flip():
    y, t = tagroom(); K = actor(KID, 'flat', 1.9); c = rig(None, None, ((0, (.6, -9.4, 3.7), (0, .8, 2.9), 27), (1, (.3, -8.4, 3.3), (0, .8, 3.0), 27))); D = puffs(12, (0, .9, .2), 3.0, .10, '#f6e6c8', up=.5)
    def up(u, k): q = 1.02 * seg(u, .12, .55) ** 2 - .02 * math.exp(-max(0, u - .55) * 6) * (u > .55); a = -pi / 2 * min(1.02, q); t.location = (0, 1.1 + .6 * q, lerp(2.0, 2.75, q)); t.rotation_euler = (a * -1 * -1, 0, 0); K.at(-3.3, .2, .02, .9); K.pose(arm=((1.7 + .8 * q, .1), (1.7 + .8 * q, .1)), leg=(-.3, .3), body=(.15 * (1 - q), 0, 0), head=(-.1, 0, .2)); act(K, u, .3); D(u - .55); c(u, k, quake(u, .55, .07, .15))
    return up
def tag():
    y, t = tagroom(); K = actor(KID, 'flat', 1.9); t.location = (0, 1.7, 2.75); t.rotation_euler = (-pi / 2, 0, 0); c = rig(None, None, ((0, (.1, -6.2, 3.4), (0, 1.5, 2.95), 30), (1, (.05, -5.0, 3.5), (0, 1.5, 3.1), 30)))
    def up(u, k): K.at(-3.1, -.6, .02, 1.9); K.pose(head=(-.05, 0, .25)); act(K, u, .5); c(u, k)
    return up
def reads():
    y, t = tagroom(); K = actor(KID, 'flat', 1.9); t.location = (0, 1.7, 2.75); t.rotation_euler = (-pi / 2, 0, 0); c = rig(None, None, ((0, (.05, -3.6, 2.15), (0, 1.5, 1.95), 32), (.42, (.05, -3.2, 2.1), (0, 1.5, 1.9), 32), (.43, (-.2, -4.3, 2.9), (-1.15, -.2, 2.62), 38), (1, (-.35, -3.8, 2.85), (-1.1, -.2, 2.62), 38))); area((1.5, -2.5, 3.4), (-1, -.4, 2.5), 1, 90, '#ffd070')
    def up(u, k): f = k >= .43; K.at(-1.1 if f else -9, -.3, .02, .62); q = ss(u, 1.5, 2.1); K.pose(arm=((.1, .03), (.1, .03)), head=(.02 + .05 * q, 0, .1)); act(K, u, 1., 1.12 - .2 * q, u < 1.2); K.say('o' if f and u < 1.75 else 'line'); c(u, k)
    return up
def alone():
    P = Place('dawn', lit=False, gp=False, trees=20000, den_=False, town_=False, tail=False); c = rig(P, None, ((0, (-900, -900, 760), (60, -40, 30), 30), (1, (-1040, -1010, 900), (60, -40, 30), 30)))
    def up(u, k): P.go(u, 1.9, .2); c(u, k)
    return up
def lost():
    P = Place('grey', lit=False, gp=False, trees=9000); lying(P); c = rig(P, None, ((0, (-64, -440, 62), (-4, -165, 48), 34), (1, (-54, -400, 58), (-5, -165, 48), 34))); tr = blob(3.4, 2.2, 4.6, T('#bfe6ff', rough=.05, coat=1., em=.15), (0, 0, 0), 1)
    def up(u, k): P.d.eyes(.52 - .45 * pulse(u, .85, .10), 0, (-.06, .05), .9); q = seg(u, .9, 1.5); tr.parent = P.d.hd; tr.scale = (1 / 26.8,) * 3; tr.location = (-.70 - .05 * q, -1.86 - .10 * q, -.06 - .55 * q * q); vis(tr, u > .88); c(u, k)
    return up
def lamp():
    P = Place('night', moonp=MOON, lit=False, gp=False, trees=9000); lying(P, .6, .0); P.d.ears(0, .1); K = actor(KID, 'flat', 1.9, P.den, True); wd = T('#d8a860', rough=.7); [hold(cap((-5.6 + g * .5, -5.1, 0), (-5.6 + g * .4, -4.6, 5.2), .09, .09, wd), P.den) for g in (-1, 1)]; [hold(cap((-6.0, -5.05 + .09 * z, z), (-5.2, -5.05 + .09 * z, z), .07, .07, wd), P.den) for z in np.arange(.8, 5, .8)]; c = rig(P, P.den, ((0, (-10.5, -15.5, 8.4), (-4.4, -3.5, 6.9), 29), (1, (-9.8, -14.2, 8.2), (-4.3, -3.5, 7.0), 29))); hold(point((-9, -9, 10), 160, '#9fb4ff', 1.), P.den)
    def up(u, k): q = ss(u, .48, .56); P.lan['p'] = 2600.; P.lit(q * (1 - .25 * pulse(u, .66, .035))); K.at(-4.0 - 1.1, -5.0, 4.6, -1.9 - 1.0); K.pose(arm=((1.9, .1), (1.5, .1)), fore=((.5, 0), (.6, 0)), leg=(.3, .1), head=(-.1, 0, .5)); act(K, u, .5); c(u, k)
    return up
# --- home ------------------------------------------------------------------------------------------------------------------------------
def eye():
    P = Place('night', moonp=MOON, lit=True, gp=False, town_=False, trees=6000); P.d.lie(1); P.d.ears(.55, .1); c = rig(P, None, ((0, (-62, -262, 56), (-18, -160, 50), 36), (1, (-56, -248, 56), (-18, -160, 51), 36))); pt = point((-60, -215, 90), 90000, '#ffb868', 8)
    def up(u, k): q = ss(u, .10, .34); P.d.eyes(.95 * q, 0, (-.1 * ss(u, .45, .6), .12 * ss(u, .45, .6)), .5 * (1 - q)); P.d.ears(.55 - .65 * ss(u, .3, .5), .1); c(u, k)
    return up
def rise():
    P = Place('night', moonp=MOON, lit=True, gp=False); c = rig(P, None, ((0, (-170, -470, 30), (0, -110, 70), 25), (1, (-160, -450, 34), (0, -100, 150), 25)))
    def up(u, k): P.d.lie(1 - ss(u, 0, .72)); P.d.eyes(1, 0, (0, .05)); P.d.ears(-.1, .2); P.d.mouth(.3 * ss(u, .4, .7)); c(u, k)
    return up
def step():
    P = Place('night', moonp=MOON, lit=True, gp=False); c = rig(P, None, ((0, (-62, -470, 12), (-6, -150, 120), 23), (1, (-58, -470, 12), (-6, -170, 130), 23))); D = puffs(56, (-25, -99, 2), 40, 7, '#7f8fc8', up=9)
    def up(u, k): P.go(u * .85, 1.5, .78); P.d.mouth(.25); D(u - .40); c(u, k, quake(u, .40, 2.5, .18))
    return up
def runshot(K, sea=False, ph=0., T_=.62, moonp=MOON, par='root', cam_=None):
    def f():
        P = Place('night', moonp=moonp, lit=True, gp=False, sea=sea, trees=0 if sea else 15000); c = rig(P, par, K); K_ = actor(KID, 'loud', 1.9, P.den, True); F = puffs(40, (0, -120, -38), 150, 22, '#dff2ff', up=70) if sea else None; F2 = puffs(34, (0, 20, -38), 150, 20, '#dff2ff', 3, up=70) if sea else None; W = Fluff((0, -80, 30), (230, 330, 90), 260, 2.4, 4, (0, 160, 20), '#dff2ff') if sea else None
        if sea: P.d.root.location.z = -40 - 62
        def up(u, k):
            P.go(u, T_, ph, True); P.d.mouth(.75); P.d.eyes(.95); K_.at(-2.2, -7.2, 0, .1); K_.pose(arm=((2.8, .3), (2.7, .35)), up=.05 * abs(sin(u * 14))); act(K_, u)
            if sea: y = P.d.root.location.y; W.up(u * 3); F((u * 1.3) % .9); F2((u * 1.3 + .45) % .9); c(u, k); return
            c(u, k, (1.1 * sin(u * 31), .9 * sin(u * 37)))
        return up
    return f
ran = runshot(((0, (-150, -560, 74), (0, -90, 128), 28), (1, (-120, -500, 64), (0, -90, 132), 28)))
hills = runshot(((0, (-620, -330, 88), (0, -20, 112), 27), (1, (-590, -350, 92), (0, -20, 114), 27)), ph=.3)
sea = runshot(((0, (-300, -520, 76), (0, -70, 118), 26), (1, (-270, -480, 74), (0, -70, 120), 26)), True, .15)
def all_():
    P = Place('night', moonp=(900, 5200, 1500), lit=True, gp=False); D, L = rope_line(P); K = D[0]; flatcap(K); hold(point((0, -8, 6), 800, '#ffcf98', 1.), P.tn); c = rig(P, P.tn, ((0, (-.2, -10.4, 2.6), (-2.3, -1, 2.9), 26), (1, (-.3, -9.0, 2.6), (-2.4, -1, 2.9), 26))); hats = [put(m_cap(), 0, 0, 0, 0, 1.8, P.tn) for _ in range(4)]; cr = Folk(P.tn, np.c_[RG(3).uniform(-2.2, 2.2, 34), RG(4).uniform(5, 40, 34), np.full(34, GZ)], 0, 1.7, ('cheer',), 'loud', hop=.5, sp=17); F = Fluff((0, 0, 4), (9, 16, 6), 120, .10, 3, (0, 22, .5), '#ffe9a0')
    def up(u, k):
        P.go(u, .62, .1, True); F.up(u); cr.up(u)
        for i, (d, q) in enumerate(zip(D, L)): r = q[2] < 0; s = abs(sin(u * 10 + i)); a, b = (.8, .7), (2.8, .2 + .2 * s); d.pose(arm=(a, b) if r else (b, a), fore=((.3, 0), (.1, 0)), leg=(.3 * s, -.2), body=(.10, 0, 0), head=(-.2, 0, 0), up=.10 * s); d.say('yell'); d.at(q[2], q[3], q[4], q[5]); act(d, u, 0, 1)
        [(setattr(o, 'location', (-1.8 + 1.2 * i, -6 + (16 + 3 * i) * (u - .15 * i), 4 + .5 * i + 2 * sin(u * 3 + i))), setattr(o, 'rotation_euler', (-u * 8, i, u * 5))) for i, o in enumerate(hats)]; c(u, k)
    return up
def gianthouse(y, s=150., yaw=pi, light=True):
    o = put(m_house(1), 0, y, -4, yaw, s); g = T('#ffcf70', em=9.); q = ball(s * .11, g, (-s * .55, y + s * 1.14, s * 1.28), 24); q.visible_shadow = False; h = point((-s * .55, y + s * 1.40, s * 1.25), 9e6 if light else 0, '#ffb45a', 14); cyl(s * .03, s * .2, T('#3a3230'), (-s * .55, y + s * 1.14, s * 1.42)); return o
def glow(loc, r, k=1.):   # soft halo that always faces the camera's side of the world
    g = M('glow'); u = g.new('TexCoord'); d = g.new('VectorMath', operation='LENGTH'); g.l.new(u.outputs['Object'], d.inputs[0]); a = g.math('MULTIPLY', g.math('POWER', g.math('SUBTRACT', 1, g.math('MINIMUM', d.outputs['Value'], 1)), 2.4), k); e = g.new('Emission', i_Color=C('#ffb860'), i_Strength=2.4); t = g.new('BsdfTransparent'); x = g.new('MixShader'); g.l.new(a, x.inputs[0]); g.l.new(t.outputs[0], x.inputs[1]); g.l.new(e.outputs[0], x.inputs[2]); g.l.new(x.outputs[0], g.out.inputs[0]); n = 40; o = mesh('gl', [(0, 0, 0)] + [(cos(a), 0, sin(a)) for a in np.linspace(0, 2 * pi, n, endpoint=False)], [(0, i + 1, (i + 1) % n + 1) for i in range(n)], g.m); o.location = loc; o.scale = (r,) * 3; o.visible_shadow = o.visible_diffuse = o.visible_glossy = False; return o
def far():
    P = Place('night', lit=True, gp=False, trees=17000); K = actor(KID, 'flat', 1.9, P.den, True); gianthouse(-2900, 130.); gl = glow((-70, -2700, 190), 420); c = rig(P, P.den, ((0, (-3.4, 1.2, 3.9), (-2.2, -30, 1.6), 24), (1, (-3.0, -.2, 3.7), (-2.0, -30, 2.0), 26)))
    def up(u, k): P.go(u * .7, 1.5, .2); P.d.ears(0, .1); gl.location.x = -70; K.at(-1.9, -6.6, 0, .05); K.pose(arm=((.3, .25), (.3, .25)), head=(-.05, 0, 0)); gl.scale = (420 + 15 * sin(u * 4),) * 3; c(u, k)
    return up
def house():
    P = Place('night', moonp=(-1700, -5200, 2500), lit=True, gp=False, clear=((0, -640, 330),)); gianthouse(-760, 190.); glow((-105, -520, 245), 210, .8); point((420, 420, 420), 3e7, '#b8c8ff', 40); c = rig(P, None, ((0, (560, 470, 150), (128, -110, 178), 23), (1, (520, 400, 146), (108, -170, 182), 23)))
    def up(u, k): P.go(u, 1.4, .2); c(u, k)
    return up
def porchset():   # the doorstep, at people size
    heaven('night'); stars(160); rng = RG(4); B_((14, 7, .5), '#b8824a', (0, 1.5, -.25)); [B_((.05, 7, .03), '#7a5030', (x, 1.5, .01)) for x in np.arange(-7, 7, .9)]; B_((14, .5, 9), '#fff1d6', (0, 4.6, 4.5), .01); [B_((14, .1, .06), '#e0cfae', (0, 4.33, z)) for z in np.arange(.7, 9, .8)]; B_((2.9, .3, 5.0), '#ffffff', (-2.6, 4.35, 2.5)); B_((2.4, .35, 4.6), '#c0392b', (-2.6, 4.3, 2.35), .06); ball(.13, T('#ffd23c', metallic=.8), (-1.7, 4.0, 2.3), 16); window(2.9, 4.3, 3.5, 2.4, 2.4); B_((14.5, 2.6, .4), '#e2503c', (0, 3.6, 7.6), rot=(.25, 0, 0)); [cyl(.22, 7.6, T('#ffffff'), (g * 6.3, -1.4, 3.8)) for g in (-1, 1)]
    L, lit_ = lantern_(.45, True); L.location = (-.1, 3.5, 5.0); L['p'] = 330.; lit_(1); cyl(.05, 1.2, T('#3a3230'), (-.1, 3.5, 6.7)); glow((-.1, 4.0, 5.5), 2.6, .35); mth = [(ball(.05, T('#fff3c8', em=1.), (0, 0, 0), 8), rng.uniform(0, 6.28), rng.uniform(.5, 1.1)) for _ in range(7)]
    b = empty((3.0, -.6, 0)); hold(lathe('bo', [(1.05, 0), (.85, .55), (.72, .55), (.6, .12), (.01, .10)], T('#2f7fe0', rough=.25, coat=.7), 60), b)
    for i, ch in enumerate('BISCUIT'): a = -pi / 2 + (i - 3) * .24 - .15; q = word(ch, .34, '#ffffff', (.965 * cos(a), .965 * sin(a), .28), (pi / 2 - .35, 0, a + pi / 2), .01); hold(q, b)
    ch = empty((.3, .9, 0)); wd = T('#8a5a34', rough=.5); [hold(o, ch) for o in [B_((1.9, 1.6, .18), '#8a5a34', (0, 0, 1.2), .1), B_((1.9, .18, 2.6), '#8a5a34', (0, .8, 2.5), .1, (-.12, 0, 0))] + [curve([(g * .85, -1.2, .35), (g * .85, -.5, .10), (g * .85, .4, .10), (g * .85, 1.2, .38)], .09, wd) for g in (-1, 1)] + [cap((g * .8, y, .15), (g * .8, y, 1.9 if y < 0 else 1.2), .08, .08, wd) for g in (-1, 1) for y in (-.6, .65)] + [B_((.2, 1.5, .14), '#8a5a34', (g * .85, 0, 1.95), .2) for g in (-1, 1)]]; W = actor(LADY, 'calm', 2.2, ch)
    k = T('#c9a13a', rough=.25, metallic=.8); [hold(curve([(g * .078 + .052 * cos(a), -.182, .183 + .052 * sin(a)) for a in np.linspace(0, 2 * pi, 16)], .006, k), W.head) for g in (-1, 1)]; hold(curve([(-.026, -.184, .19), (0, -.188, .196), (.026, -.184, .19)], .006, k), W.head); bl = stripes('sh', '#f0a0c0', '#fff3de', 7, 0, .95); hold(rbox((.62, .44, .16), bl, (0, -.01, .47), bev=.45), W.body); hold(rbox((.70, .60, .05), bl, (0, -.33, .16), (.10, 0, 0), bev=.4), W.body)
    def moths(u): [setattr(o, 'location', (-.1 + .9 * q * cos(u * 4 * q + a), 3.2 + .3 * sin(u * 5 + a), 5.5 + .7 * sin(u * 3.3 * q + a * 2))) for o, a, q in mth]
    def seat(rock, head, **kw): ch.rotation_euler = (rock, 0, 0); W.at(0, .05, .18, 0); W.pose(**{**dict(arm=((.45, .02), (.45, .02)), fore=((1.0, -.15), (1.0, -.15)), leg=(1.45, 1.45), shin=(1.4, 1.4), head=head), **kw})
    return W, seat, moths
def porch():
    W, seat, moths = porchset(); c = rig(None, None, ((0, (1.9, -11.5, 3.3), (.5, 1.5, 3.3), 25), (1, (1.7, -9.6, 2.7), (.9, 1.2, 2.5), 26)))
    def up(u, k): moths(u); seat(.05 * sin(u * 2.2), (.38, .10, 0)); act(W, u, .2, .07, False); c(u, k)
    return up
def lady():
    W, seat, moths = porchset(); a = LN['o1'][0] - T0['lady']; b = LN['o1'][1] - T0['lady']; c = rig(None, None, ((0, (-.9, -4.4, 3.5), (.3, .6, 3.45), 40), (1, (-.7, -3.7, 3.5), (.3, .6, 3.5), 42))); l = point((-1.5, -5, 6), 0, '#ffb060', .8)
    def up(u, k): moths(u); q = ss(u, .10, .28); seat(.04 * (1 - q) * sin(u * 2), (lerp(.38, -.16, q), .10 * (1 - q), -.05)); act(W, u, .9, .07 + 1.1 * q, False); W.say('o' if a < u < b else 'smile' if u > b + .25 else 'line'); l.data.energy = 260 * q; c(u, k)
    return up
# --- the tail ---------------------------------------------------------------------------------------------------------------------------
def sip():
    P = Place('night', moonp=(900, 5200, 1900), lit=True, gp=False); hold(point((-2, -7, 6), 420, '#ffd098', 1.), P.tl); c = rig(P, P.tl, ((0, (-.1, -8.2, 2.9), (1.4, -.7, 2.3), 28), (1, (.2, -7.2, 2.8), (1.4, -.7, 2.3), 28)))
    def up(u, k): P.d.stand(); P.d.neck(.75); r = .02 * sin(u * 55) * ss(u, .55, .9); P.d.wag(lambda i: ((.06 if i == 0 else -.03), 0, .004 * sin(u * 50) * ss(u, .55, .9))); sit(P.terry, 0); P.terry.pose(arm=((1.35 + r, .05), (.35, .25)), fore=((1.35 + r * 3, .25), (.5, .2)), leg=(1.35, 1.35), shin=(.9, .9), body=(-.45, 0, 0), head=(.35 + .1 * ss(u, .8, 1.), 0, -.15 * ss(u, .8, 1.)), up=.18); c(u, k)
    return up
def wagf(u, a, w=9.): return lambda i: (.06 + .25 * a if i == 0 else -.03 + .05 * a, 0, a * (.42 if i == 0 else .17) * sin(u * w - i * .30))
def twitch():
    P = Place('night', moonp=(900, 5200, 1900), lit=True, gp=False); nosign(P); hold(point((-3, 56, 8), 900, '#ffd098', 1.), P.tn); cop = actor(WD.COP, 'scared', 1.9, P.tn); c = rig(P, P.tn, ((0, (13, 50.5, 17), (-3, 84, 1.5), 23), (1, (12.4, 49.5, 17), (-2, 84, 2.5), 23)))
    def up(u, k): P.d.stand(); q = pulse(u, .45, .09) - .8 * pulse(u, .68, .09) + 1.3 * ss(u, .95, 1.25); P.d.wag(lambda i: (.06 + .12 * ss(u, .9, 1.3) if i == 0 else -.03 + .05 * ss(u, .9, 1.3), 0, (.12 if i == 0 else .05) * q)); cop.at(-4.9, 64.8, .3, .15 + (pi - .3) * ss(u, .5, .7)); cop.pose(arm=((.3, .1), (.3, .1)), head=(0, 0, 0)); act(cop, u, .4, 1.15); c(u, k)
    return up
def wagt():
    P = Place('night', moonp=(900, 5200, 1900), lit=True, gp=False); hold(point((-2, -7, 6), 420, '#ffd098', 1.), P.tl); c = rig(P, P.tl, ((0, (.3, -7.6, 2.9), (1.5, -.7, 2.3), 27), (1, (.4, -6.8, 2.8), (1.5, -.7, 2.4), 25)))
    def up(u, k): P.d.stand(); P.d.neck(.8); P.d.wag(wagf(u + .05, .55 * ss(u, .05, .5), 7.)); sit(P.terry, 0); P.terry.say('yell' if u > .25 else 'line'); P.terry.pose(arm=((1.9, .5), (1.9, .5)), fore=((.4, 0), (.4, 0)), leg=(1.35 + .3 * sin(u * 20), 1.35 - .3 * sin(u * 20)), shin=(.4, .4), body=(-.45, 0, 0), head=(.2, 0, .25 * sin(u * 9)), up=.18 + .08 * ss(u, .4, .8)); P.chair.rotation_euler = (0, .18 * sin(u * 9), -.25); c(u, k)
    return up
def arrive(P, u): d = P.d; d.stand(.25 + .1 * abs(sin(u * 9))); d.bod.rotation_euler = (.04, .03 * sin(u * 9), .09 * sin(u * 9 + pi)); d.neck(.42); d.look(.06 * sin(u * 4), -.02, .10 * sin(u * 5)); d.ears(.45, .35 + .15 * sin(u * 9)); d.mouth(.55)
def bigLady(y=-262, s=142.):
    W = actor(LADY, 'calm', s); W.at(0, y, 0, pi); k = T('#c9a13a', rough=.25, metallic=.8); [hold(curve([(g * .078 + .052 * cos(a), -.182, .183 + .052 * sin(a)) for a in np.linspace(0, 2 * pi, 16)], .006, k), W.head) for g in (-1, 1)]; hold(rbox((.62, .44, .16), stripes('sh', '#f0a0c0', '#fff3de', 7, 0, .95), (0, -.01, .47), bev=.45), W.body); return W
def wag():
    P = Place('night', moonp=(1500, -5200, 2300), lit=True, gp=False, clear=((0, -560, 330),)); gianthouse(-640, 170.); W = bigLady(); glow((-94, -420, 220), 190, .7); point((120, 560, 330), 2.2e7, '#b8c8ff', 40); c = rig(P, None, ((0, (230, 430, 196), (-14, 20, 138), 23), (1, (214, 400, 200), (-14, 10, 142), 23))); r = RG(8); deb = [(put(m_tree(i) if i % 2 else m_pine(i % 3), 0, 0, -900, 0, 5.), r.uniform(-1, 1, 3)) for i in range(9)]; flown = {}
    def up(u, k):
        arrive(P, u); P.d.eyes(.3); P.d.wag(wagf(u + .12, 1.15 * ss(u, .0, .15), 9.)); W.pose(arm=((1.7, .25), (1.7, .25)), fore=((.3, 0), (.3, 0)), head=(-.05, 0, 0)); tb = .36
        for o, v in ((P.thouse, V((250, 330, 150))), (P.chair, V((96, 230, 205)))):
            if u < tb: o.hide_render = False; continue
            if o not in flown: P.d.wag(wagf(tb + .12, 1.15, 9.)); bpy.context.view_layer.update(); flown[o] = (o.matrix_world.copy(), v); P.d.wag(wagf(u + .12, 1.15, 9.))
            m, v_ = flown[o]; f = u - tb; o.parent = None; L_ = m.to_translation() + v_ * f - V((0, 0, 120)) * f * f; import mathutils; o.matrix_world = mathutils.Matrix.Translation(L_) @ mathutils.Euler((3.2 * f, -4.4 * f, 2 * f)).to_matrix().to_4x4() @ m.to_3x3().to_4x4()
        c(u, k)
    return up
def hug():   # nose to nose, both faces turned a little to us
    P = Place('night', moonp=(4600, -1500, 2300), lit=True, gp=False, clear=((0, -560, 360), (-260, -200, 170))); gianthouse(-650, 170.); W = bigLady(-246); W.root.rotation_euler.z = pi + .70; W.say('smile'); glow((-94, -430, 220), 190, .7); point((-330, -60, 230), 1.5e6, '#ffe2c4', 30); point((-94, -420, 200), 6e5, '#ffb468', 20); c = rig(P, None, ((0, (-500, -230, 166), (0, -182, 140), 38), (1, (-458, -228, 166), (0, -188, 142), 38)))
    def up(u, k): arrive(P, u); P.d.neck(.42, -.20); P.d.look(-.30 + .05 * sin(u * 4), .02, .08 * sin(u * 5)); P.d.eyes(.10 + .04 * sin(u * 5)); P.d.wag(wagf(u + .1, 1.1, 9.)); W.pose(arm=((1.75, .10), (1.55, .10)), fore=((.55, -.1), (.55, -.1)), body=(.08, 0, 0), head=(.0, .08 * sin(u * 4), .40)); act(W, u, .3, .55, False); c(u, k)
    return up
def end():
    heaven('night'); stars(300, (40, 1500, 300), 190); [cumulus(i % 4, x, y, z, s) for i, (x, y, z, s) in enumerate(((-190, 420, -96, 62), (160, 520, -120, 80), (10, 800, -160, 120), (-330, 900, -120, 110), (420, 1000, -150, 130), (60, 260, -84, 36), (-60, 1500, -260, 220), (-90, 300, -150, 60), (110, 330, -165, 70), (10, 260, -150, 50), (-20, 420, -240, 110), (190, 400, -250, 100), (-220, 420, -250, 100)))]; d = type('D', (), {})(); d.S = 1.; d.tl = [empty() for _ in range(6)]; e, t, ch, cup, h = tailtown(d); ch.parent = None; e.scale = (.001,) * 3; e.location.z = -9999; ch.scale = (1, 1, 1); point((-4, -9, 6), 620, '#ffd098', 1.5); point((6, 5, 6), 500, '#9fb4ff', 1.5); fl = put(m_house(3), 30, 120, 10, 0, 2.3); c = rig(None, None, ((0, (0, -13.5, 1.9), (0, 0, 1.9), 26), (1, (0, -11.8, 1.9), (0, 0, 1.9), 26))); F = Fluff((0, 0, 2), (14, 14, 12), 60, .07, 3, (-3, 0, -1), '#dfe8ff'); drops = [ball(.05, T('#a8622a', rough=.1, coat=1), (0, 0, 0), 10) for _ in range(5)]
    def up(u, k):
        x = lerp(-6.2, -.35, eo(min(1, u / 1.5))) + .14 * u; ch.location = (x, 0, .5 + .5 * sin(u * 1.7)); ch.rotation_euler = (.12 * sin(u * 1.2), .30 * sin(u * 1.1) + .1, .28 + .22 * sin(u * .9)); sit(t, 0); q = ss(u, 1.75, 2.2); t.pose(arm=((1.05 + .35 * q, .05), (.35, .25)), fore=((1.0 + .75 * q, .25 * q + .1), (.5, .2)), leg=(1.35, 1.35), shin=(.9, .9), body=(-.45, 0, 0), head=(.35, 0, .2 * sin(u)), up=.18); t.say('smile' if u > 2.2 else 'line'); fl.location = (34 - 7 * u, 130, 16 + 2 * u); fl.rotation_euler = (u, u * .8, .3); F.up(u); [setattr(o, 'location', (x + .6 + .3 * i, -1.2 + .2 * sin(i), 3.2 + .35 * i + .2 * sin(u * 2 + i))) for i, o in enumerate(drops)]; c(u, k)
    return up
S0 = {n: globals().get(n + '_' if n in ('hold', 'chair', 'all') else n) for n, _, _ in CUT}
def _w(n, a, b): return lambda: (lambda up: (lambda t: up(max(0, t - a), (t - a) / (b - a))))(S0[n]())
SC = {n: _w(n, a, b) for n, a, b in CUT}
