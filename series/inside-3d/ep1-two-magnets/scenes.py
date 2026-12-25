"""Two magnets: every scene is f() -> update(t) with t in video seconds. CUT = when each one is on screen."""
from kit3d import *
CUT = [('mouth', 0, 4.12), ('gullet', 4.12, 5.62), ('body', 5.62, 10.72), ('folds', 10.72, 18.32), ('squeeze', 18.32, 25.68), ('bug', 25.68, 28.26), ('doctor', 28.26, 31.62), ('desk', 31.62, 36.2)]
SNAP, HOLE = 15.18, 25.2; rn = lambda i: (math.sin(i * 127.1 + 3.7) * 43758.5453) % 1
STEEL = lambda: metal('magnet', '#eef0f4', .05)
def env(r=16, c=('#c86058', '#8a2c34')): ball(r, flesh('env', *c, '#5a0c18', 3.0, .4, 0, 0, .7), seg=48, name='env')
def mouth():
    world('#ffe8d0', '#3a1014', .35); fl = flesh('cheek', '#c84a4a', '#a83238', '#701824', .8, .3, .3, .35, .45, vs=.7); to = flesh('tongue', '#d86a6e', '#c04a54', '#a03040', 1.4, .32, .35, .9, .12); gum = flesh('gum', '#d8606a', '#c04850', '#8a2030', 1.2, .22, .35, .25, .25); en = M('tooth').set(Base_Color=C('#f4ead2'), Roughness=.16, Subsurface_Weight=.15, Subsurface_Scale=.05, Coat_Weight=.8).m
    y = np.linspace(-2.1, 5.2, 90); a = np.linspace(0, 2 * np.pi, 96, endpoint=False); co = []   # cheeks and palate, seen from inside
    for q in y:
        k = np.interp(q, [-2.1, -1.4, 0, 3, 5.2], [.86, 1.04, 1.1, .98, .8]); rx, rz = 2.45 * k, 1.95 * k; rid = 1 - .035 * np.maximum(0, np.sin(a)) ** 3 * (np.sin(q * 7 + .8 * np.cos(a * 2)) > 0) * np.exp(-((q + .4) / 1.4) ** 2); co.append(np.stack([rx * np.cos(a) * rid, np.full(96, q), .15 + rz * np.sin(a) * rid], 1))
    mesh('cheek', np.concatenate(co), grid_faces(90, 96), fl, uv=guv(90, 96, 3, 1.8))
    n, m = 110, 80; v, u = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 2 * np.pi, m, endpoint=False), indexing='ij'); ph = v * np.pi; X = 1.62 * np.sin(ph) ** .7 * np.cos(u); Y = -1.75 + 6.2 * v; Z = .62 * np.sin(ph) ** .6 * np.sin(u); up = np.sin(u) > 0; Z = Z - 1.0 + .34 * np.sin(np.clip(v * 1.1 - .05, 0, 1) * np.pi) - up * .16 * np.exp(-(X / .16) ** 2) * np.sin(ph); T0 = np.stack([X, Y, Z], -1).reshape(-1, 3); tg = mesh('tongue', T0, grid_faces(n, m), to, uv=guv(n, m, 2, 1.6))
    for s, z0 in ((1, 1.32), (-1, -1.1)):
        A = [];
        for i in range(-7, 8):
            q = i / 7; A.append((1.95 * math.sin(q * 1.45), -1.62 + 2.9 * (1 - math.cos(q * 1.45)) ** 1.05, z0))
        P, _ = smooth_path(A, 90); Tube('gum', P, .3 + .05 * np.sin(np.linspace(0, 14 * np.pi, 90)) ** 2, gum, 28)
        x = -7
        for i in range(-6, 7) if s > 0 else range(-6, 7):
            q = (i) / 7 * .98; w = [.34, .3, .33, .36, .42, .44, .42][abs(i)]; h = [.62, .56, .6, .5, .46, .44, .42][abs(i)] * (1.12 if s > 0 else .92); X_, Y_ = 1.95 * math.sin(q * 1.45), -1.62 + 2.9 * (1 - math.cos(q * 1.45)) ** 1.05
            rbox((w * 1.12, .24 + .05 * abs(i), h), en, (X_, Y_, z0 - s * (.24 + h / 2)), (.06 * s, 0, math.atan2(2.9 * math.sin(q * 1.45), 1.95 * math.cos(q * 1.45))), .34, 5)
    lip = flesh('lip', '#c85a58', '#b04848', '#8a3038', 2.2, .3, .3, .5, .1); a = np.linspace(0, 2 * np.pi, 121); L = np.stack([2.1 * np.cos(a), np.full(121, -2.35), .12 + 1.62 * np.sin(a) * (1 - .1 * np.exp(-((a - np.pi / 2) / .25) ** 2))], 1); Tube('lip', L, .42, lip, 28)
    uv = ball(.2, fl, (0, .95, 1.62), sc=(1, 1, 2.0)); bg = M('room'); tc = bg.new('TexCoord'); vo = bg.new('TexVoronoi', i_Scale=5.0); bg.l.new(tc.outputs['Generated'], vo.inputs['Vector']); cl = bg.mix(bg.rng(vo.outputs['Distance'], .1, .34, 1, 0), C('#5a86b8'), C('#ffe2b0')); e = bg.new('Emission', i_Strength=1.7); bg.l.new(cl, e.inputs[0]); bg.l.new(e.outputs[0], bg.out.inputs[0]); mesh('room', [(-14, -16, -14), (14, -16, -14), (14, -16, 16), (-14, -16, 16)], [(0, 1, 2, 3)], bg.m)
    area((0, -5, 1.6), (0, 1, -.6), 3, 300, '#fff0dc'); area((1.0, 3.2, 1.5), (0, -1, -.4), .9, 95, '#ffd8c8'); point((-1.3, 1.9, .9), 26, '#ffc8b4', .3)
    R = .52; B = [ball(R, STEEL(), name=f'b{i}') for i in (0, 1)]; top = lambda yy: float(np.interp(yy, Y[:, 0], Z.max(1)))
    def roll(b, q, x0, ac=2.1):   # falls in, bounces once, rolls down the throat past us
        q = max(q, 0)
        yy = lerp(-2.0, -.75, min(1, q / .3)) if q < .3 else -.75 + .55 * (q - .3) + ac * max(0, q - .55) ** 2; z = top(min(yy, 3.4)) + R; hz = 2.0 * (1 - (q / .3) ** 2) if q < .3 else .5 * abs(math.sin((q - .3) / .34 * np.pi)) * (q < .64) + .08 * abs(math.sin((q - .64) / .2 * np.pi)) * (.64 < q < .84); b.location = (x0 * math.exp(-max(0, q - .5)), yy, z + hz - .75 * eio((yy - .7) / 1.4)); b.rotation_euler = (-yy / R, 0, 0); b.hide_render = yy > 2.75
    def up(t):
        q1, q2 = t + .2, t - 3.14; roll(B[0], q1, .12, .5); roll(B[1], q2, -.25); B[1].hide_render |= q2 < -.02; hit = sum(math.exp(-(q - .3) * 7) * math.cos((q - .3) * 26) for q in (q1, q2) if q > .3)
        co = T0.copy()
        for b in B:
            if not b.hide_render: d = np.hypot(co[:, 0] - b.location.x, co[:, 1] - b.location.y); co[:, 2] -= .16 * np.exp(-(d / .55) ** 2) * (T0[:, 2] > -.9) * clamp(1 - (b.location.z - top(min(b.location.y, 3.4)) - R) * 3)
        co[:, 2] += .05 * np.sin(t * 2.2 + co[:, 1] * 1.3) - .04 * hit; move(tg, co); uv.location.z = 1.62 + .03 * math.sin(t * 5) ; uv.rotation_euler.x = .25 * math.sin(t * 6)
        k = eio(t / 3); cam((.12 * math.sin(t * .8), lerp(2.75, 2.35, k), .5 + .03 * hit), (0, -1.6, lerp(-.1, .0, k)), 21, 1.5 * math.sin(t), (0, min(2.2, max(-1, B[0].location.y if t < 2 else -1)), 0), 5.6)
    return up
def lumen(name, n=320, seg=96, L=9, r=1.5, seed=0, col=('#d05a58', '#a83238')):   # inside of a gut, with ring folds
    y = np.linspace(-1.5, L, n); a = np.linspace(0, 2 * np.pi, seg, endpoint=False); Yg, A = np.meshgrid(y, a, indexing='ij'); cx = lambda q: .5 * np.sin(q * .45 + seed) - .5 * math.sin(seed); cz = lambda q: .35 * np.sin(q * .38 + 1.2 + seed) - .35 * math.sin(1.2 + seed)
    ph = Yg * 5.2 + .9 * np.sin(A * 2 + Yg * .5) + .5 * np.sin(A * 3 + 1.7 * Yg); f = np.abs(np.sin(ph / 2)) ** .55; fl = flesh(name, *col, '#7a1424', 1.0, .22, .3, .4, .4, vs=.8)
    def shape(t, sq=0): k = r * (.80 + .2 * f) * (1 - .1 * np.sin(Yg * 1.1 - t * 3.2) - sq); return np.stack([cx(Yg) + k * np.cos(A), Yg, cz(Yg) + k * np.sin(A)], -1).reshape(-1, 3)
    return mesh(name, shape(0), grid_faces(n, seg), fl, uv=guv(n, seg, 2, 2.6)), shape, cx, cz
def gullet():
    world('#e08070', '#401018', .5); o, sh, cx, cz = lumen('gullet', r=1.35); B = [ball(.42, metal('m2', '#ffffff', .15)) for _ in (0, 1)]; li = point((0, -.8, .6), 170, '#ffe4d4', .5); l2 = point((0, 5, 0), 150, '#ff8a6a', .5)
    def up(t):
        q = t - 4.12; move(o, sh(t)); g = lerp(1.5, .5, eio(q / 1.1)) + .1 * math.sin(q * 16) * (1 - clamp(q)); y0 = 1.9 + 1.35 * q
        for i, b in enumerate(B): yy = y0 + (i - .5) * g * .9; b.location = (cx(yy) + (i - .5) * g * .75, yy, cz(yy) - .55 + .14 * abs(math.sin(q * 9 + i))); b.rotation_euler = (-yy * 2.4, 0, i)
        yy = y0 - 2.7; cam((cx(yy), yy, cz(yy) + .25), (cx(y0), y0 + .5, cz(y0) - .25), 24, 14 * q - 8, B[0].location, 4); li.location = (cx(yy), yy + .2, cz(yy) + .7); l2.location = (cx(y0 + 3), y0 + 3, cz(y0 + 3))
    return up
def coil():   # small bowel: three layers of switchbacks inside the belly
    P = []; k = 0
    for ly in range(3):
        for row in range(6):
            z = .78 - row * .31 if ly % 2 == 0 else -.77 + row * .31; w = .78 * math.sqrt(max(.2, 1 - (z / 1.12) ** 2)); xs = np.linspace(-w, w, 6); xs = xs if row % 2 == 0 else xs[::-1]
            for x in xs: k += 1; P.append((x + .05 * (rn(k) - .5), -.44 + ly * .3 - .13 * (1 - (x / .9) ** 2) + .1 * (rn(k * 3) - .5), z + .13 * (rn(k * 7) - .5)))
    return smooth_path(P, 1500)
def torso(pain=0):
    world('#1a2c4a', '#04060c', .5); from skimage.measure import marching_cubes; from scipy.ndimage import gaussian_filter
    G = np.stack(np.meshgrid(np.arange(-2.7, 2.7, .07), np.arange(-1.3, 1.3, .07), np.arange(-4.6, 5.9, .07), indexing='ij'), -1); D = np.full(G.shape[:3], 9.)
    def cap(a, b, ra, rb, fy=1.0, k=.22):   # tapered capsule, flattened front to back by fy, blended in softly
        nonlocal D; a, b = np.array(a, float), np.array(b, float); ab = b - a; h = np.clip(((G - a) @ ab) / (ab @ ab), 0, 1); d = G - a - h[..., None] * ab; d[..., 1] /= fy; d = np.linalg.norm(d, axis=-1) - (ra + (rb - ra) * h); m = np.clip(.5 + .5 * (D - d) / k, 0, 1); D = D * (1 - m) + d * m - k * m * (1 - m)
    for w in (-1, 1):
        cap((w * .42, .05, 2.45), (w * .3, .05, .9), .78, .74, .78); cap((w * .3, .05, .9), (w * .42, .08, -.75), .74, .72, .82); cap((w * .5, .08, 2.95), (w * 1.32, .1, 2.8), .3, .36, .9); cap((w * 1.38, .1, 2.75), (w * 1.75, .15, .95), .34, .25); cap((w * 1.75, .15, .95), (w * 1.95, -.05, -.75), .25, .17); cap((w * 1.95, -.05, -.8), (w * 1.98, -.1, -1.3), .17, .14, .7); cap((w * .55, .08, -.95), (w * .62, .1, -4.8), .6, .4)
    cap((0, .12, 2.9), (0, .08, 3.75), .34, .32); cap((0, .05, 4.55), (0, -.03, 4.15), .58, .42, 1.12, .12); D = gaussian_filter(D, 1.0); vv, ff, _, _ = marching_cubes(D, 0, spacing=(.07,) * 3); mesh('body', vv + np.array([-2.7, -1.3, -4.6]), ff[:, ::-1].tolist(), xray('skin', '#4aa8ff', 1.25, 2.0, .035))
    bone = xray('bone', '#cfe6ff', .75, 1.0, .12)
    for i in range(20): z = -1.4 + i * .26; rbox((.34, .26, .2), bone, (0, .42 + .1 * math.sin(z), z), (0, 0, 0), .3, 2)
    for i in range(9):
        for s in (-1, 1): z = 3.0 - i * .25; w = 1.05 * math.sin(.75 + i * .16); a = np.linspace(.15, 2.75 if i < 7 else 1.7, 30); Tube('rib', np.stack([s * w * np.sin(a), .42 * np.cos(a) + .05, z - .22 * a], 1), .05, bone, 10)
    big = flesh('colon', '#c87a70', '#a85850', '#702028', 1.6, .3, .2, .3, .5, alpha=(.18, .75)); P, _ = smooth_path([(-.85, .05, -1.0), (-1.0, .0, -.3), (-1.0, .0, .55), (-.92, -.05, .98), (-.3, -.25, .98), (.3, -.25, 1.0), (.92, .0, 1.12), (1.02, .05, .5), (1.0, .05, -.4), (.72, .05, -.95), (.25, .1, -1.15), (0, .2, -1.6)], 260); Tube('colon', P, .2 * (.82 + .18 * np.abs(np.sin(np.linspace(0, 34 * np.pi, 260))) ** .5), big, 24)
    sm = flesh('small', '#f08a80', '#d85a58', '#a02030', 1.8, .25, .3, .3, .5, vs=1.6); P, L = coil(); r = .135; tb = Tube('small', P, r, sm, 18)
    gut = flesh('stom', '#d87068', '#b04848', '#7a2028', 1.4, .28, .25, .3, .5); Q, _ = smooth_path([(.1, .1, 3.1), (.08, .1, 2.2), (.22, .0, 1.9), (.55, -.05, 1.75), (.5, -.1, 1.4), (.1, -.15, 1.22), (-.25, -.1, 1.25)], 90); Tube('stomach', Q, np.interp(np.arange(90), [0, 35, 45, 62, 80, 89], [.09, .1, .3, .36, .18, .1]), gut, 28)
    lv = ball(.62, flesh('liver', '#8a3028', '#6a2020', '#4a1018', 1, .25, .2, .2, .2), (-.45, -.05, 1.75), sc=(1.25, .75, .62))
    area((-3, -5, 4), (0, 0, 0), 2.5, 380, '#ffe8d8'); area((3.5, -2, .5), (0, 0, 0), 2, 220, '#6ab0ff'); area((0, 4, 3), (0, 0, 1), 3, 260, '#4a7aff'); return P, tb, r
def body():
    P, tb, r = torso(); g = [ball(.1, metal('g', '#ffffff', .1, ('#5ae8ff', 7.0))) for _ in (0, 1)]; ls = [point((0, 0, 0), 9, '#5ae0ff', .1) for _ in (0, 1)]; n = len(P); dv = np.arange(n)
    def up(t):
        q = t - 5.62; s = [lerp(60, 585, eio(q / 5.2)), lerp(30, 372, eio(q / 5.4))]; rr = r * (1 + .07 * np.sin(dv * .11 - t * 6)); 
        for i in (0, 1): p = P[int(s[i])]; g[i].location = p + np.array([0, -r * 1.05, 0]); ls[i].location = p + np.array([0, -.42, 0]); rr = rr + .035 * np.exp(-((dv - s[i]) / 7) ** 2)
        tb.set(P, rr); k = eio(q / 4.6); a = lerp(-.5, .28, eio(q / 5)); d = lerp(9.2, 4.7, k); cam((d * math.sin(a), -d * math.cos(a), lerp(1.8, .25, k)), (0, 0, lerp(1.35, -.02, k)), 40, 0, (0, -.4, 0), 4)
    return up
def bug():
    P, tb, r = torso(); n = len(P); dv = np.arange(n); m = plain('hot', '#ff2a10', em=9); b = ball(.13, m, (.12, -.62, .1)); l = point((.12, -.95, .1), 30, '#ff3a1a', .15); sh = [ball(1, xray(f'ring{i}', '#ff3a20', 1.6, 5, 0), (.12, -.5, .1)) for i in range(3)]
    def up(t):
        q = t - 25.68; pu = .5 + .5 * math.sin(q * 7); tb.set(P, r * (1 + .1 * np.sin(dv * .11 - t * 6))); l.data.energy = 18 + 46 * pu; b.scale = [.1 + .04 * pu] * 3
        for i, o in enumerate(sh): k = (q * .8 + i / 3) % 1; o.scale = [.12 + .95 * k] * 3; o.hide_render = k > .8
        a = lerp(.45, .1, eio(q / 2.6)); d = lerp(7.6, 6.2, q / 2.6); cam((d * math.sin(a), -d * math.cos(a), 1.6), (0, 0, 1.0), 38, 2 * math.sin(q * 3), (0, -.4, .3), 5)
    return up
def folds():
    world('#e8f0ff', '#401420', .9); kw = dict(vein='#8a1424', rough=.2, sss=.3, bump=.3, veins=.75); hero = lambda n: flesh(n, '#f0908a', '#d4605e', sc=.9, alpha=(.14, .97), vs=.9, wrinkle=0, **kw); back = flesh('back', '#c85a58', '#9a3438', sc=.8, vs=.8, **kw); N = 260; s = np.linspace(0, 1, N)
    A0, _ = smooth_path([(-6, .8, 3.2), (-3.4, .2, 2.4), (-1.4, 0, 1.62), (0, 0, 1.42), (1.4, 0, 1.62), (3.2, .3, 2.6), (5.5, 1, 3.4)], N); B0, _ = smooth_path([(-5.5, 1, -3.6), (-3.2, .4, -2.5), (-1.4, 0, -1.66), (0, 0, -1.46), (1.4, 0, -1.66), (3.3, .2, -2.5), (6, .8, -3.3)], N); r0 = 1.0; TA, TB = Tube('A', A0, r0, hero('ha'), 56), Tube('B', B0, r0, hero('hb'), 56)
    for i, pts in enumerate([[(-7, 3, 1.4), (-3, 2.6, .3), (0, 2.9, .6), (3, 2.6, -.2), (7, 3, .8)], [(-7, 3.4, -2.6), (-2, 3.0, -1.6), (1, 3.4, -2.4), (6, 3.2, -1.2)], [(-6, 3.4, 4.2), (-1, 2.9, 3.5), (2, 3.3, 4.4), (7, 3, 3.2)], [(-6, 2.8, -5.4), (-1, 2.3, -4.4), (3, 2.7, -5.2), (7, 2, -4.2)], [(-6, 2.6, 6.4), (0, 2.2, 5.4), (6, 2.6, 6.2)]]): Q, _ = smooth_path(pts, 160); Tube(f'bk{i}', Q, 1.05 * (1 + .06 * np.sin(np.arange(160) * .22 + i)), back, 36)
    mesh('back', [(-14, 5, -12), (14, 5, -12), (14, 5, 12), (-14, 5, 12)], [(0, 1, 2, 3)], plain('bw', '#5a1a22', .8)); R = .5; sm = metal('m2', '#f4f6fa', .16); ba, bb = ball(R, sm), ball(R, sm); area((-4, -6, 5), (0, 0, 0), 2.5, 700, '#ffe4d4'); area((5, -4, -3), (0, 0, 0), 2, 420, '#6a90ff'); area((0, 6, 6), (0, 0, 0), 4, 500, '#ff5a3a'); la, lb = point((0, 0, 0), 16, '#fff0e8', .3), point((0, 0, 0), 16, '#fff0e8', .3)
    fm = xray('field', '#7ae0ff', 1.1, 1.0, .0); fl = [Tube('f', np.stack([np.zeros(24), np.full(24, -1.0), np.linspace(-1, 1, 24)], 1), .01, fm, 8) for _ in range(5)]
    def up(t):
        q = t - 10.72; tr = eio(q / 3.3); xa, xb = lerp(-1.75, 0, tr), lerp(1.95, 0, eio(q / 3.5)); app = eio((t - 13.3) / 1.4); k = t - SNAP; sn = 0 if k < 0 else 1 - math.exp(-k * 26) * math.cos(k * 34); G = .42 * app + .0 * sn; tremble = .02 * math.sin(t * 60) * clamp((t - 14.3) / .8) * (k < 0)
        cz = lerp(1.44, 1.02, app); zc = lerp(cz, R + .1, sn) if k >= 0 else cz; Z = []
        for P0, T_, x, sg, b in ((A0, TA, xa, 1, ba), (B0, TB, xb, -1, bb)):
            P = P0.copy(); w = np.exp(-(P[:, 0] / 1.5) ** 2); base = sg * np.interp(0, P0[:, 0], P0[:, 2]); P[:, 2] += -sg * w * app * .4; pin = np.exp(-(P[:, 0] / .62) ** 2) * sn; P[:, 2] += .05 * np.sin(P[:, 0] * 1.4 - t * 3) * (1 - w); i = int(np.argmin(abs(P[:, 0] - x))); r = r0 * (1 + .05 * np.sin(P[:, 0] * 2.0 - sg * t * 4)); co = rings(P, r, 56); dz = (co[:, 2] - np.repeat(P[:, 2], 56)) * -sg / r0; near = np.clip(dz, 0, 1) ** 1.6; tz = sg * .015; wv = np.exp(-(co[:, 0] / .85) ** 2) * near * sn; co[:, 2] = co[:, 2] * (1 - wv) + tz * wv; bl = np.exp(-(((co[:, 0] - x) / .5) ** 2)) * near * (1 - sn) * .12; co[:, 2] -= sg * bl; move(T_.o, co); c = P[i]
            fz = c[2] - sg * (r[i] - R - .06); fz = lerp(fz, sg * (R + .025), sn); b.location = (x, c[1] - .12, fz + tremble * sg); b.rotation_euler = (0, x / R, 0); Z.append(fz)
        la.location = (xa, -1.2, Z[0] + .3); lb.location = (xb, -1.2, Z[1] - .3)
        for i, f in enumerate(fl):
            a = clamp((t - 13.4) / 1.0) * (k < .05); f.o.hide_render = a <= 0
            if a: u = np.linspace(-1, 1, 24); h = (Z[0] - Z[1]) / 2; f.set(np.stack([lerp(xb, xa, (u + 1) / 2) + (i - 2) * .34 * (1 - u ** 2), -1.25 - .3 * (1 - u ** 2) * (1 - abs(i - 2) * .3), u * h + (Z[0] + Z[1]) / 2], 1), .022 * a * (1 + .6 * math.sin(t * 22 + i * 2)))
        sh = .07 * math.exp(-max(0, k) * 6) * (k >= 0); d = lerp(10.5, 7.4, eio(q / 4.2)); d = lerp(d, 5.0, eo(k / .5) if k > 0 else 0) - (.35 * eio(k / 3) if k > 0 else 0); an = lerp(-.25, .12, q / 7.6); cam((d * math.sin(an) + sh * math.sin(t * 90), -d * math.cos(an), .25 + sh * math.cos(t * 77)), (0, 0, 0), 36, 3 * math.sin(q * .6) + 40 * sh, (0, -.4, 0), 4)
    return up
def squeeze():
    world('#e8f0ff', '#401420', .9); mesh('back', [(-20, 9, -14), (20, 9, -14), (20, 9, 14), (-20, 9, 14)], [(0, 1, 2, 3)], plain('bw', '#4a141c', .8)); N, D = 200, 26; x = np.linspace(-6.5, 6.5, N); R = 1.12; fr = flesh('wall', '#e88a80', '#cc5a58', '#8a1422', 1.3, .24, .3, .35, .5, dead=True, vs=1.4); mu = flesh('mus', '#a83034', '#8a2028', '#5a0c18', 2.4, .26, .2, .6, .3, dead=True); sm = metal('m2', '#f4f6fa', .1); B = [ball(R, sm), ball(R, sm)]; W = []; V = []
    for s in (1, -1):
        prof = 40; W.append([mesh(f'w{s}{j}', np.random.default_rng(1).random((N * prof, 3)), grid_faces(N, prof), m_, rest=np.stack([np.repeat(x, prof), np.tile(np.linspace(0, 6, prof), N), np.full(N * prof, s * 3. + j)], 1), uv=guv(N, prof, 1, 3.25)) for j, m_ in enumerate((fr, mu))])
        for j in range(3): V.append((s, j, Tube(f'v{s}{j}', np.stack([x, x * 0 - .1, x * 0], 1), .1, plain(f'bl{s}{j}', '#d81818', .2, .2, .8), 16)))
    red = plain('rbc', '#ff2a22', .3, .3, .5, em=.25); cells = [ball(.075, red, seg=16, sc=(1, 1, .5)) for _ in range(66)]
    area((-4, -7, 5), (0, 0, 0), 3, 900, '#ffe8dc'); area((5, -5, -4), (0, 0, 0), 2.5, 520, '#7a9cff'); area((0, 7, 6), (0, 0, 0), 5, 900, '#ff8a6a'); area((0, 7, -6), (0, 0, 0), 5, 700, '#8a6aff'); bk = flesh('bk', '#b04a48', '#7a2028', '#4a0a14', .5, .3, 0, .3, .5); [Tube(f'far{i}', np.stack([np.linspace(-12, 12, 60), np.full(60, 6.5) + .4 * np.sin(np.linspace(0, 6, 60) + i), np.full(60, -7.2 + i * 2.9) + .5 * np.sin(np.linspace(0, 8, 60) + 2 * i)], 1), 1.55, bk, 32) for i in range(6)]; u = np.linspace(0, 2 * np.pi, 40, endpoint=False)
    def lay(t):
        sq = eio((t - 18.3) / 1.2); pin = np.exp(-(x / 1.05) ** 2); th = lerp(1.5, 1.4, sq) * (1 - (.80 + .08 * sq) * pin); op = eo((t - HOLE) / .35) * .72; c = {}
        for s in (1, -1): inner = s * (.03 + 0 * x); c[s] = (inner, inner + s * th)
        return c, th, op, sq
    def up(t):
        c, th, op, sq = lay(t); dead = np.clip(1.25 * eio((t - 20.6) / 3.6) * np.exp(-(x / 1.75) ** 2) * 1.05 + .5 * eio((t - 23.6) / 1.4) * np.exp(-(x / 1.3) ** 2), 0, 1.4); gap = np.clip((np.abs(x) - op) / .22, 0, 1) ** .5 if op > 0 else np.ones(N)
        for s, (a, b) in zip((1, -1), W):
            lo, hi = c[s]; mid = (lo + hi) / 2 + s * .25 * op * np.exp(-((np.abs(x) - op) / .5) ** 2); h = np.abs(hi - lo) / 2 * gap
            for o, kz, y0, dy in ((a, 1.0, 1.9, 1.9), (b, .56, .82, .9)): cu, su = np.cos(u), np.sin(u); sx = np.sign(su) * np.abs(su) ** .45; sy = np.sign(cu) * np.abs(cu) ** .35; co = np.stack([np.repeat(x, 40), (y0 - dy * sy[None] * np.ones((N, 1)) * np.maximum(gap, .02)[:, None] - (0.05 if kz < 1 else 0)).ravel(), (mid[:, None] + h[:, None] * kz * sx[None]).ravel()], 1); move(o, co); attr(o, 'dead', np.repeat(dead, 40))
        go = 1 - eio((t - 20.9) / .7)
        for s, j, T_ in V: lo, hi = c[s]; k = (.24, .5, .76)[j]; z = lerp(lo, hi, k) + .05 * np.sin(x * 2.3 + j * 2 + s); r = np.maximum(.004, (.1, .075, .09)[j] * np.clip((th - .3) / .5, .04, 1) * (1 - .8 * np.clip(dead, 0, 1))) * (np.abs(x) > op + .25); T_.set(np.stack([x, -.13 - .02 * j + 0 * x, z], 1), r)
        for i, o in enumerate(cells):
            s, j = (1, -1)[i % 2], i % 3; v = .9 + .5 * rn(i); tt = min(t, 21.2) + max(0, min(t - 21.2, .6)) * .4; X = ((rn(i * 5) * 13 + tt * v * (1 if j != 1 else -1)) % 13) - 6.5; lim = 1.15 + .85 * rn(i * 11); 
            if abs(X) < lim and t > 20.6: X = math.copysign(lerp(abs(X), lim, eio((t - 20.6) / .5)), X)
            lo, hi = c[s]; z = lerp(np.interp(X, x, lo), np.interp(X, x, hi), (.24, .5, .76)[j]) + .05 * math.sin(X * 2.3 + j * 2 + s); o.location = (X, -.27, z); o.rotation_euler = (t * 3 + i, t * 2, i); o.hide_render = abs(X) < .55
        me = eo((t - HOLE - .02) / .12); jit = .012 * math.sin(t * 50) * math.exp(-max(0, t - HOLE) * 4) * (t > HOLE)
        for s, b in zip((1, -1), B): h = np.interp(0, x, th) + .03; b.location = (0, .55, s * (lerp(R + h, R + .005, me)) + jit); b.rotation_euler = (0, 0, s + .1 * me)
        q = t - 18.32; k = eio((t - 24.1) / 1.3); d = lerp(9.4, 7.2, eio(q / 2.6)); d = lerp(d, 5.6, k); sh = .06 * math.exp(-max(0, t - HOLE) * 7) * (t > HOLE); an = lerp(-.3, .22, q / 7.4); cam((d * math.sin(an) + sh * math.sin(t * 80), -d * math.cos(an), lerp(1.1, .25, eio(q / 5)) + sh), (0, .2, 0), 40, 2 * math.sin(q * .7), (0, -.1, 0), 4)
    return up
def doctor():
    world('#502028', '#0c0204', .25); o, sh, cx, cz = lumen('gut', r=1.7, seed=1.3, L=10); sm = metal('m2', '#ffffff', .17); B = ball(.5, sm); B2 = ball(.5, sm); blk = plain('scope', '#15171c', .35, coat=.6); st = metal('claw', '#c8ccd2', .22); em = plain('led', '#f4faff', em=30); gl = plain('lens', '#0a1a30', .03, coat=1)
    E_ = bpy.data.objects.new('scope', None); bpy.context.scene.collection.objects.link(E_); parts = [cyl(.62, 6, blk, (0, 3.0, 0), (np.pi / 2, 0, 0), bev=.08), cyl(.64, .1, st, (0, .3, 0), (np.pi / 2, 0, 0)), cyl(.2, .05, gl, (0, -.02, .28), (np.pi / 2, 0, 0)), cyl(.25, .04, st, (0, -.01, .28), (np.pi / 2, 0, 0))] + [cyl(.1, .06, em, (s * .34, -.02, .05), (np.pi / 2, 0, 0)) for s in (-1, 1)] + [cyl(.14, .06, plain('port', '#050608', .5), (0, -.02, -.3), (np.pi / 2, 0, 0))]
    for p in parts: p.parent = E_
    cable = cyl(.075, 4, st, (0, .4, -.3), (np.pi / 2, 0, 0)); cable.parent = E_; hinge = bpy.data.objects.new('h', None); bpy.context.scene.collection.objects.link(hinge); hinge.parent = E_; F = []
    for i in range(3):
        piv = bpy.data.objects.new('p', None); bpy.context.scene.collection.objects.link(piv); piv.parent = hinge; P, _ = smooth_path([(0, 0, 0), (0, -.25, .46), (0, -.75, .66), (0, -1.2, .34)], 26); f = Tube('fing', P, np.interp(np.arange(26), [0, 20, 25], [.085, .075, .03]), st, 12).o; f.parent = piv; piv.rotation_euler = (0, i * 2.094 + .5, 0); F.append((piv, f))
    li = area((0, 0, 0), (0, -5, 0), .5, 34, '#eef6ff'); li.parent = E_; li.location = (0, -.15, 0); li.rotation_euler = (np.pi / 2, 0, np.pi); po = point((0, -1, .5), 60, '#ffe0d4', .5); dk = ball(.62, flesh('sore', '#5a1a24', '#2a0a12', '#180408', 2, .3, .2, .5, .3), sc=(1, 1, .09))
    def up(t):
        q = t - 28.26; y0 = 2.7; fz = cz(y0) - 1.28; move(o, sh(t)); re = eo(q / 1.25); pull = eio((q - 2.5) / .28); tug = .05 * math.sin(q * 40) * (1.7 < q < 2.55); X, Z = cx(y0), fz + .42; dk.location = (X, y0, fz + .04); grip = eio((q - 1.25) / .22); bp = Vector((X, y0, Z)) + Vector((0, 1.2, .95)) * pull + Vector((0, tug, abs(tug))); B.location = bp; B2.location = (X, y0, fz - .52); B.rotation_euler = (pull * 2, 0, 0)
        tip = Vector((X, lerp(8.0, y0 + .78, re), lerp(cz(6), Z + .02, re))) if pull == 0 else bp + Vector((0, .78, .02)); E_.location = tip + Vector((0, .85, .3)); E_.rotation_euler = (.06 * math.sin(q * 3), 0, .05 * math.sin(q * 2.2)); hinge.location = (0, -.85, -.3)
        for piv, f in F: f.rotation_euler = (lerp(.62, .0, grip), 0, 0)
        cam((cx(0) + .75, .1, cz(0) + .3), (cx(3), 2.95, cz(3) - .72 + .25 * pull), 29, 3 * math.sin(q * 1.4), B.location, 4); po.location = (cx(1) - .5, .6, cz(1) + .9)
    return up
def desk():
    world('#3a4a6a', '#1a1410', .45); wd = M('wood'); tc = wd.new('Attribute', attribute_name='rest'); mp = wd.new('Mapping'); mp.inputs['Scale'].default_value = (.5, 6, 1); wd.l.new(tc.outputs['Vector'], mp.inputs[0]); n = wd.new('TexNoise', i_Scale=1.6, i_Detail=8.0, i_Distortion=1.2); wd.l.new(mp.outputs[0], n.inputs['Vector']); wd.l.new(wd.mix(wd.rng(n.outputs[0], .35, .65), C('#5a3018'), C('#a8683a')), wd.b.inputs['Base Color']); bp = wd.new('Bump', i_Strength=.12); wd.l.new(n.outputs[0], bp.inputs['Height']); wd.l.new(bp.outputs[0], wd.b.inputs['Normal']); wd.set(Roughness=.28, Coat_Weight=.4); mesh('desk', [(-14, -8, 0), (14, -8, 0), (14, 9, 0), (-14, 9, 0)], [(0, 1, 2, 3)], wd.m, False)
    r = .25; st = STEEL(); src = ball(r, st, (0, 0, -50), 32); c0 = np.array([-1.0, 2.2, r])
    def inst(loc, s=src): o = s.copy(); bpy.context.scene.collection.objects.link(o); o.location = loc; return o
    for i in range(6):
        for j in range(6):
            for k in range(6):
                if (i, j, k) != (5, 0, 5): inst(c0 + np.array([i, j, k]) * 2 * r)
    cols = ['#ff3a5a', '#ffb020', '#3ac86a', '#3a9aff', '#ff7ac0', '#ffe04a', '#f4f4f4']; sw = [ball(r * 1.05, plain(f'sw{i}', c, .18, .25, 1.0), (0, 0, -40 - i), 32) for i, c in enumerate(cols)]; bw = plain('bowl', '#f4f0ea', .12, .1, 1); P = [(0, .06), (1.0, .08), (1.6, .5), (1.95, 1.15), (2.0, 1.2), (1.9, 1.2), (1.5, .55), (.9, .2), (0, .18)]; a = np.linspace(0, 2 * np.pi, 64, endpoint=False); bx, by = 1.75, 1.25; mesh('bowl', np.concatenate([np.stack([bx + p * np.cos(a), by + p * np.sin(a), np.full(64, z)], 1) for p, z in P]), grid_faces(len(P), 64), bw); rg = np.random.default_rng(4); pts = []
    for lvl, (rad, z) in enumerate(((1.35, .62), (1.6, .98), (1.35, 1.32), (.85, 1.62), (.35, 1.88))):
        for _ in range(420):
            q, g = rg.uniform(0, 2 * np.pi), rad * math.sqrt(rg.random()); p = np.array([bx + g * math.cos(q), by + g * math.sin(q), z + rg.uniform(-.06, .06)])
            if all(np.linalg.norm(p - o) > .5 for o in pts): pts.append(p); inst(p, sw[rg.integers(len(sw))])
    spil = [(.15, -.35, 0), (-.75, -.15, 1), (.95, -.75, 2), (-1.35, -1.0, 3), (1.15, -1.45, 4), (-2.3, -1.3, 5), (1.5, -.35, 6), (-1.9, -.3, 1), (-1.15, -1.95, 0)]; [inst((x, y, r * 1.05), sw[c]) for x, y, c in spil]; B = ball(r, st, (0, 0, 0), 64)
    for i in range(16): m = plain(f'bk{i}', ['#ffb060', '#ff7a50', '#6ab0ff', '#ffe0a0'][i % 4], em=5 + 5 * rn(i)); ball(.25 + .22 * rn(i * 3), m, (-9 + 18 * rn(i * 7), 15 + 4 * rn(i), 1.2 + 9 * rn(i * 5)), 20)
    mesh('wallb', [(-30, 20, -4), (30, 20, -4), (30, 20, 24), (-30, 20, 24)], [(0, 1, 2, 3)], plain('wb', '#1a2440', .9)); area((-5, -3, 7), (0, 1, 0), 2.5, 620, '#ffe0b8'); area((6, 3, 4), (0, 1, .5), 2, 360, '#7ab0ff'); area((0, 7, 6), (0, 1, 1), 3, 300, '#ffb080')
    def up(t):
        q = t - 31.62; f = clamp((q - .55) / .42); s = c0 + np.array([5, 0, 5]) * 2 * r; e1 = np.array([1.75 - .35, -.05, r])
        if q < .55: p = s + np.array([0, -.02, .0])
        elif f < 1: p = np.array([lerp(s[0], .35, f), lerp(s[1], .9, f), lerp(s[2], r, f * f)])
        else: k = q - .97; g = eio(k / 1.9); hop = .22 * abs(math.sin(min(k / .3, 1) * np.pi)); p = np.array([lerp(.35, -.12, g), lerp(.9, -1.05, g), r + hop])
        z = eio((q - 3.55) / .8); p = p + np.array([0, 0, 0]); B.location = p; B.rotation_euler = (p[1] / r, p[0] / r, 0); k = eio((q - .5) / 2.3); L = lerp(np.array([1.6, -8.0, 3.6]), np.array([.35, -4.6, 1.25]), k); L = lerp(L, np.array([-.08, -1.75, .42]), z); T_ = lerp(np.array([.3, 1.8, 1.2]), np.array([-.05, -.8, .42]), k); cam(L, T_, lerp(42, 38, k), 0, B.location if q > .5 else (0, 2.2, 1.2), 2.0)
    return up
SC = dict(mouth=mouth, gullet=gullet, body=body, folds=folds, squeeze=squeeze, bug=bug, doctor=doctor, desk=desk)
