#!/usr/bin/env python3
"""A family dog that fits next to the realistic people: smooth sculpted shapes (distance fields -> mesh) with painted fur. usage: work/b3d/bin/python real/dog.py <episode dir>  -> build/dog.js (DOG3)"""
import sys, json, base64, numpy as np
from skimage.measure import marching_cubes
rg = np.random.default_rng(4)
el = lambda c, r: lambda P: (lambda q: (np.linalg.norm(q / r, axis=-1) - 1) * min(r) * .9)(P - np.array(c)) if True else 0
def ell(c, r):
    c, r = np.array(c, float), np.array(r, float)
    def f(P): q = P - c; k0 = np.linalg.norm(q / r, axis=-1); k1 = np.linalg.norm(q / r ** 2, axis=-1); return k0 * (k0 - 1) / np.maximum(k1, 1e-6)
    return f
def cap(a, b, ra, rb):
    a, b = np.array(a, float), np.array(b, float); d = b - a; L = d @ d
    def f(P): h = np.clip((P - a) @ d / L, 0, 1); return np.linalg.norm(P - a - h[..., None] * d, axis=-1) - (ra + (rb - ra) * h)
    return f
def smin(a, b, k): h = np.maximum(k - abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k / 4
def uni(F, k): return lambda P: __import__('functools').reduce(lambda x, y: smin(x, y, k), [f(P) for f in F])
def sub(f, g, k): return lambda P: -smin(-f(P), g(P), k)
def sym(fn): return [fn(1), fn(-1)]
def n3(P, s, sd):   # cheap value noise
    r = np.random.default_rng(sd); o = r.uniform(0, 6.28, (6, 1)); d = r.normal(size=(6, 3)); return np.mean([np.sin((P * s) @ d[i] + o[i]) for i in range(6)], 0)
hx = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]) ** 2.2
BR, DK, WH, TA = hx('#a06a38'), hx('#33241c'), hx('#efe6d6'), hx('#c89458')
sm = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
mixc = lambda a, b, k: a * (1 - k[:, None]) + b * k[:, None]
def mesh(f, lo, hi, h, col, flow):
    ax = [np.arange(a, b + h, h) for a, b in zip(lo, hi)]; G = np.stack(np.meshgrid(*ax, indexing='ij'), -1); D = f(G); v, i, _, _ = marching_cubes(D, 0, spacing=(h, h, h)); v = v + np.array(lo); e = 1e-3
    n = np.stack([f(v + e * np.eye(3)[k]) - f(v - e * np.eye(3)[k]) for k in range(3)], -1); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
    a, b, c = v[i[:, 0]], v[i[:, 1]], v[i[:, 2]]; flip = (np.cross(b - a, c - a) * n[i[:, 0]]).sum(1).mean() < 0; i = i[:, ::-1] if flip else i
    k = col(v, n); t = np.array(flow, float); t /= np.linalg.norm(t); q = v - (v @ t)[:, None] * t * .86; s = n3(q, 260, 1) * .6 + n3(q, 520, 2) * .5 + n3(v, 60, 3) * .3; k = k * (1 + .30 * s)[:, None]; v = v + n * (.0014 * n3(q, 300, 5))[:, None]
    assert len(v) < 65536; b64 = lambda x, T: base64.b64encode(x.astype(T).tobytes()).decode(); print(len(v), 'verts'); return dict(v=b64(v, '<f4'), n=b64(n, '<f4'), c=b64(np.clip(k, 0, 1), '<f4'), i=b64(i, '<u2'))
O = {}
# head: origin at the top of the neck, nose towards +z
skull = uni([ell((0, .038, .0), (.063, .058, .078)), *sym(lambda s: ell((s * .030, .060, .050), (.024, .020, .026))), *sym(lambda s: ell((s * .040, .004, .028), (.028, .040, .050))), ell((0, .016, .118), (.031, .028, .082)), *sym(lambda s: ell((s * .020, -.010, .126), (.017, .024, .056))), ell((0, .024, .186), (.021, .017, .020)), ell((0, -.02, -.02), (.052, .055, .06))], .026)
head = sub(uni([skull], .01), uni(sym(lambda s: ell((s * .041, .046, .075), (.013, .011, .014))), .004), .012)
def chead(v, n):
    k = np.tile(BR, (len(v), 1)); k = mixc(k, DK, sm(v[:, 1], .055, .085) * sm(-v[:, 2], -.03, .03) * .8); blaze = 1 - sm(abs(v[:, 0]) + .004 * n3(v, 90, 8), .008, .016); k = mixc(k, WH, blaze * sm(v[:, 2], .0, .03)); k = mixc(k, WH, sm(v[:, 2] - .45 * v[:, 1] + .006 * n3(v, 80, 9), .088, .108)); k = mixc(k, WH, sm(-v[:, 1], .012, .03) * .85); r = np.minimum(np.hypot(v[:, 0] - .041, v[:, 1] - .046), np.hypot(v[:, 0] + .041, v[:, 1] - .046)); k = mixc(k, DK, (1 - sm(r, .012, .021)) * sm(v[:, 2], .04, .055)); return mixc(k, DK * .5, (1 - sm(v[:, 1], -.031, -.024)) * sm(v[:, 2], .05, .08) * (n[:, 1] < -.3))
O['head'] = mesh(head, (-.1, -.1, -.11), (.1, .12, .23), .0036, chead, (0, -.1, -1))
jaw = uni([cap((0, -.004, .0), (0, -.004, .122), .026, .016), *sym(lambda s: cap((s * .026, 0, -.01), (s * .010, -.002, .118), .015, .011))], .016)
O['jaw'] = mesh(sub(jaw, ell((0, .022, .07), (.017, .022, .085)), .008), (-.07, -.05, -.06), (.07, .04, .16), .0034, lambda v, n: mixc(np.tile(WH * .92, (len(v), 1)), hx('#5a1a20'), sm(v[:, 1], .0, .007) * (n[:, 1] > .1)), (0, 0, 1))
for s, nm in ((1, 'earR'), (-1, 'earL')):   # origin at the root, hanging
    ear = uni([ell((s * .012, -.004, .0), (.020, .011, .028)), ell((s * .028, -.034, .006), (.0085, .044, .030)), ell((s * .032, -.066, .016), (.0075, .026, .019))], .016); O[nm] = mesh(ear, (-.09, -.12, -.06), (.09, .05, .07), .0034, lambda v, n: np.tile(DK * 1.5, (len(v), 1)) * .6 + BR * .35, (0, 1, 0))
neck = uni([cap((0, -.06, -.03), (0, .25, .13), .092, .058), ell((0, -.05, .02), (.10, .11, .11))], .05)
O['neck'] = mesh(neck, (-.16, -.2, -.2), (.16, .36, .24), .0062, lambda v, n: mixc(mixc(np.tile(BR, (len(v), 1)), DK, sm(-v[:, 2] + .55 * v[:, 1], .02, .10)), WH, sm(v[:, 2] - .55 * v[:, 1] + .010 * n3(v, 50, 11), .03, .055) * (1 - sm(abs(v[:, 0]), .045, .07))), (0, -1, -.4))
body = uni([ell((0, -.03, .16), (.115, .155, .16)), ell((0, -.005, -.02), (.112, .130, .23)), ell((0, .025, -.22), (.088, .098, .15)), *sym(lambda s: ell((s * .062, -.035, -.285), (.058, .125, .10))), *sym(lambda s: ell((s * .078, -.03, .185), (.050, .135, .085))), ell((0, .07, .25), (.085, .10, .10))], .06)
def cbody(v, n): k = np.tile(BR, (len(v), 1)); k = mixc(k, DK, sm(v[:, 1] + .02 * n3(v, 26, 12) - .25 * abs(v[:, 0]), .005, .05) * sm(-abs(v[:, 2] + .03), -.29, -.20)); return mixc(k, WH, np.maximum(sm(-v[:, 1] + .012 * n3(v, 40, 13), .085, .12), sm(v[:, 2] + .35 * -v[:, 1] + .01 * n3(v, 40, 14), .29, .32)))
O['body'] = mesh(body, (-.18, -.24, -.44), (.18, .22, .40), .0078, cbody, (0, -.25, -1))
pw = uni([ell((0, .0, .0), (.034, .026, .040)), *[ell((x, -.004, .036), (.0115, .017, .024)) for x in (-.026, -.0088, .0088, .026)]], .008); O['paw'] = mesh(pw, (-.05, -.04, -.06), (.05, .04, .08), .0034, lambda v, n: np.tile(WH, (len(v), 1)), (0, -.2, 1))
open(sys.argv[1] + '/build/dog.js', 'w').write('const DOGM = ' + json.dumps(O) + ';\n')
