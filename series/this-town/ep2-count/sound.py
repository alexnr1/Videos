"""All the sound, made in code: night wind, a music box, the town clock, one effect per beat, then silence when it's his turn. timing.json + build/voice.wav + build/people.wav -> build/mix.wav. usage: b3d/bin/python sound.py"""
import numpy as np, json; from scipy.signal import butter, sosfilt, fftconvolve; from scipy.io import wavfile
SR = 48000; TM = json.load(open('timing.json')); END = TM['end']; N = int(END * SR); R = np.random.default_rng(9); S = {n: a for n, a in TM['shots']}; E = {n: b for (n, _), b in zip(TM['shots'], [a for _, a in TM['shots'][1:]] + [END])}; AT = TM['at']; tl = lambda d: np.arange(int(d * SR)) / SR; W = TM['words']
bp = lambda x, lo, hi, o=2: sosfilt(butter(o, [lo, min(hi, 23000)], 'band', fs=SR, output='sos'), x); lp = lambda x, f, o=2: sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
nz = lambda d: R.standard_normal(int(d * SR)); L = {k: np.zeros((N, 2)) for k in ('music', 'fx', 'air')}; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(bus, at, s, g=1., pan=0.):
    i = int(at * SR); j = max(0, -i); i = max(0, i); s = s[j:]; n = min(len(s), N - i)
    if n > 0: p = (pan + 1) / 2 * np.pi / 2; L[bus][i:i + n, 0] += s[:n] * g * np.cos(p) * 1.2; L[bus][i:i + n, 1] += s[:n] * g * np.sin(p) * 1.2
ir = nz(1.6) * np.exp(-tl(1.6) * 4.2); ir = bp(ir, 200, 5000); ir /= np.sqrt((ir ** 2).sum()); verb = lambda s, k=.5: np.r_[s, np.zeros(len(ir))] * (1 - k * .4) + np.r_[fftconvolve(s, ir), 0][:len(s) + len(ir)] * k
env = lambda t, a, d: np.clip(t / a, 0, 1) * np.clip((d - t) / a, 0, 1)
# instruments
def box(m, d=1.6, det=0.): t = tl(d); f = hz(m) * 2 ** (det / 1200); return (np.sin(2 * np.pi * f * t) * np.exp(-t * 3.2) + .35 * np.sin(2 * np.pi * f * 2.01 * t) * np.exp(-t * 6) + .22 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 26)) * np.clip(t / .002, 0, 1)
def bell(m=50, d=4.): t = tl(d); f = hz(m); return sum(g * np.sin(2 * np.pi * f * h * t * (1 + .0006 * i)) * np.exp(-t * q) for i, (h, g, q) in enumerate(((.5, .7, .7), (1, 1, 1.0), (1.19, .7, 1.5), (1.5, .4, 2.0), (2.0, .6, 2.4), (2.74, .3, 4), (3.8, .2, 6)))) * np.clip(t / .002, 0, 1) + bp(nz(d), 800, 5000) * np.exp(-t * 60) * .6
def drone(d, ms=(26, 33, 38), a=.4): t = tl(d); return sum(np.sin(2 * np.pi * hz(m) * t * (1 + .002 * q) + q) + .3 * np.sin(4 * np.pi * hz(m) * t + q) for m in ms for q in (-1, 1)) * env(t, a, d) * .12
def strings(d, ms, a=.05, up=0): t = tl(d); return sum(lp(2 * ((np.cumsum(hz(m) * 2 ** (up * (t / d) / 12) * (1 + .006 * np.sin(2 * np.pi * 6.3 * t + i))) / SR) % 1) - 1, 4200) for i, m in enumerate(ms)) * env(t, a, d) * .16
def boom(d=1.6): t = tl(d); return (np.sin(2 * np.pi * (34 * t + 46 * (1 - np.exp(-t * 14)) / 14)) + lp(nz(d), 200) * 1.5 * np.exp(-t * 7)) * np.exp(-t * 3)
def whoosh(d=.3, lo=300, hi=5000): t = tl(d); return bp(nz(d), lo, hi) * np.sin(np.pi * t / d) ** 2
def knock(f=140, d=.3): t = tl(d); return (np.sin(2 * np.pi * f * t) * np.exp(-t * 26) + .6 * np.sin(2 * np.pi * f * 2.3 * t) * np.exp(-t * 45) + lp(nz(d), 1800) * np.exp(-t * 90) * 1.2) * np.clip(t / .001, 0, 1)
def clack(): t = tl(.25); return bp(nz(.25), 700, 6000) * np.exp(-t * 55) * 1.4 + knock(210, .25)
def ting(f=2100, d=.7): t = tl(d); return sum(np.sin(2 * np.pi * f * h * t) * np.exp(-t * (6 + 5 * i)) / (i + 1) for i, h in enumerate((1, 1.52, 2.31, 3.4)))
def vow(d, f0, F, amp=1.): t = tl(d); f = np.interp(np.linspace(0, 1, len(t)), np.linspace(0, 1, len(f0)), f0) * (1 + .012 * np.sin(2 * np.pi * 6 * t)); s = 2 * ((np.cumsum(f) / SR) % 1) - 1 + .15 * nz(d)[:len(t)]; return sum(bp(s, q * .86, q * 1.16, 1) * g for q, g in zip(F, (1, .7, .35))) * env(t, .04, d) * amp
def gasp(d=.45, n=7): return sum(np.r_[np.zeros(int(o * SR)), (bp(nz(d - o), 700, 5200) * .5 + vow(d - o, [b, b * 1.5], (700, 1300, 2700)) * .35) * (tl(d - o) / (d - o)) ** .8, np.zeros(9)][:int(d * SR)] for b, o in zip(R.uniform(140, 380, n), R.uniform(0, .10, n))) / 3
def murmur(d, n=9):
    o = np.zeros(int(d * SR) + SR)
    for i in range(n):
        q = R.uniform(0, .2); f0 = R.uniform(100, 260)
        while q < d - .25: w = R.uniform(.09, .2); b = f0 * R.uniform(.9, 1.2); s = vow(w, [b, b * .95], [(680, 1150, 2500), (420, 1700, 2500), (520, 880, 2300)][R.integers(3)]); k = int(q * SR); o[k:k + len(s)] += s; q += w + R.uniform(.01, .12)
    return lp(o[:int(d * SR)] * env(tl(d), .08, d), 1900) * .5
def growl(d): t = tl(d); am = (.5 + .5 * np.sin(2 * np.pi * np.cumsum(25 + 5 * np.sin(2 * np.pi * 1.1 * t)) / SR)) ** 2.5; s = 2 * ((np.cumsum(72 + 10 * np.sin(2 * np.pi * .8 * t)) / SR) % 1) - 1; return (lp(s, 620) * 1.2 + bp(nz(d), 180, 1300) * .8) * am * env(t, .18, d)
def creak(d=.9, a=180, b=320): t = tl(d); f = np.linspace(a, b, len(t)) * (1 + .1 * np.sin(2 * np.pi * 3 * t)); p = np.cumsum(f) / SR; return bp((np.sin(2 * np.pi * p * .16) > .7) * nz(d) + .3 * np.sin(2 * np.pi * p) ** 9, 300, 3000) * env(t, .1, d)
def chain_(d=.9): o = np.zeros(int(d * SR) + SR); [np.add.at(o, slice(k, k + len(s)), s) for k, s in ((int(R.uniform(0, d - .1) ** 1.2 * SR), ting(R.uniform(1500, 4200), .22) * R.uniform(.2, .7)) for _ in range(26))]; return o
def water(d): t = tl(d); o = bp(nz(d), 500, 5000) * .35; [np.add.at(o, slice(k, k + len(s)), s[:len(o) - k]) for k, s in ((int(q * SR), np.sin(2 * np.pi * np.cumsum(np.linspace(f, f * 1.7, int(.05 * SR))) / SR) * np.hanning(int(.05 * SR)) * .8) for q, f in zip(np.arange(0, d - .06, .037), R.uniform(380, 1000, 999)))]; return o * env(t, .06, d)
heart = lambda: np.r_[boom(.28) * 1., np.zeros(1), boom(.4) * .7][:int(.6 * SR)]
foot = lambda: lp(nz(.12), 900) * np.exp(-tl(.12) * 42) * 1.8 + np.sin(2 * np.pi * 90 * tl(.12)) * np.exp(-tl(.12) * 45) * .5
# --- the air: wind outside, a ticking house inside, and nothing at all when everybody freezes -----------------------------------
t = np.arange(N) / SR; g_ = np.interp(t, *zip(*[(0, 1), (S['growl'] - .05, 1), (S['growl'] + .05, .30), (S['line'] - .05, .30), (S['line'] + .1, 1), (S['turn'], 1), (S['turn'] + .6, 1.7), (S['without'], 1.2), (S['help'], .55), (S['freeze'], .55), (S['freeze'] + .2, .22), (S['wave'], .5), (S['three'], 1.3), (END, 1.6)])); w1 = np.convolve(R.standard_normal(N // 4800 + 40), np.hanning(26) / 13, 'same'); w = np.interp(t, np.arange(len(w1)) / 10, w1); wn = R.standard_normal(N)
for c, k in ((0, 1), (1, -1)): L['air'][:, c] += (lp(wn, 420) * (.55 + .3 * w) + bp(np.roll(wn, 999 * c), 420, 900, 1) * np.clip(.25 + .5 * np.roll(w, k * 9000), .05, 1.4) * .8) * g_ * .20
for a_ in np.arange(S['tired'], S['lock'], .5): add('air', a_, knock(1300, .06), .055, .4)
# --- music box in D minor, and a low drone -------------------------------------------------------------------------------------
B = 60 / 96; TU = [74, 69, 77, 74, 76, 69, 73, None, 74, 70, 79, 77, 76, 73, 69, None]; BS = [50, None, 57, None, 49, None, 57, None, 46, None, 53, None, 45, None, 52, None]
def tune(a, b, g=1., slow=0., det=0., oct_=0, start=0):
    k, x = start, a
    while x < b - .05:
        m, l = TU[k % 16], BS[k % 16]; m and add('music', x, box(m + oct_, 1.8, det + 6 * np.sin(k * 1.7)), .16 * g, .3 * np.sin(k * .9)); l and add('music', x, box(l, 2., det), .13 * g, -.2); x += B / 2 * (1 + slow * (x - a)) if slow else B / 2; k += 1
    return k
def dr(a, b, g=1., ms=(26, 33, 38)): add('music', a, drone(b - a, ms), g)
tune(0, S['flip'] + .5, .9); dr(0, S['flip'] + .6, .5); dr(S['stare'], S['blame'], .75, (26, 32, 38)); tune(S['above'] + .1, S['faces'] + 1.5, .7, start=4); dr(S['blame'], S['growl'], .55); tune(S['blame'], S['pim'] + 1.4, 1.); tune(S['sniff'], S['growl'] - .1, .9, start=8); dr(S['growl'], S['tired'], 1.1, (25, 26, 32)); tune(S['tired'], S['mum'], .75, start=2); dr(S['mum'], S['lock'], .7, (27, 33, 39)); tune(S['lock'], S['outside'] - .25, .8, start=0); dr(S['outside'], S['line'], 1.1, (24, 25, 31))
for i, a_ in enumerate(np.arange(S['line'], S['turn'] - .1, B / 2)): add('music', a_, boom(.5), .42 if i % 4 == 0 else .20); i % 2 and add('music', a_, bp(nz(.07), 3000, 9000) * np.exp(-tl(.07) * 50), .06, .3)
dr(S['line'], S['turn'], .8); a = S['line']; add('music', a, strings(S['turn'] - a, (50, 57, 62), .6, 3.), .10); add('music', S['turn'] + 1.2, strings(S['nobody'] - S['turn'] - 1.2, (74, 75), .8), .05); dr(S['nobody'], S['without'], 1.2, (24, 25, 31)); add('music', S['ring'], strings(E['ring'] - S['ring'], (62, 63, 69), 1.0, 2.), .11); tune(S['without'] + .1, S['two'], .55, start=0); k = tune(S['wave'] + .25, S['three'] - .2, .95, .10, start=0); tune(S['twin'] + 1.0, S['three'] - .2, .6, .14, 55, 12, 3); dr(S['twin'], END, 1.2, (24, 25, 31))
# --- effects -------------------------------------------------------------------------------------------------------------------
for n, a in S.items():
    if n not in ('turn', 'nobody', 'freeze', 'tired', 'pim'): add('fx', a - .10, whoosh(.22, 500, 6500), .06, R.uniform(-.4, .4))
add('fx', 0, whoosh(.9, 250, 5200), .42); add('fx', 0, gasp(.4), .45); add('fx', 0, boom(1.0), .5); add('fx', S['clock'] + .02, verb(bell(), .5), .42); [add('fx', S['clock'] + q, vow(.16, [720, 560], (1100, 1900, 3200)), .16, p) for q, p in ((.35, -.4), (.55, .5), (.72, .1))]; add('fx', S['count'], murmur(E['count'] - S['count']), .16); [add('fx', S['count'] + .08 + .30 * i, whoosh(.12, 1500, 7000), .08, -.4 + .2 * i) for i in range(5)]
tf = [q[1] for q in W if q[0].lower() == 'there'][1] + .08; add('fx', S['board'] + .05, clack(), .20); add('fx', tf - .02, whoosh(.26, 500, 6000), .30); add('fx', tf + .20, verb(clack(), .4), .75); add('fx', tf + .22, strings(1.5, (62, 63, 68, 74), .02) * np.exp(-tl(1.5) * 1.6), .34); add('fx', tf + .21, boom(), .75); add('fx', tf + .5, gasp(.5, 10), .55)
[add('fx', S['stare'] + q, whoosh(.16, 700, 5000), .24, p) for q, p in ((.06, -.5), (.16, .5), (.60, .6), (.72, -.6))]; add('fx', S['stare'], murmur(E['stare'] - S['stare'], 7), .10); add('fx', S['above'], whoosh(1.4, 150, 1600), .14)
add('fx', S['blame'] + .02, whoosh(.3, 500, 7000), .32); add('fx', S['blame'] + .12, sum(np.r_[np.zeros(int(o * SR)), vow(1.0, [b, b * 1.2, b * .9], (800, 1250, 2700)), np.zeros(int((.3 - o) * SR))][:int(1.25 * SR)] for b, o in zip(R.uniform(140, 380, 8), R.uniform(0, .25, 8))), .13); add('fx', S['pim'], strings(E['pim'] - S['pim'], (86, 87), .3), .06); [add('fx', S['pim'] + q, heart(), .55) for q in (.15, .95)]
sl = AT['She licked']; [add('fx', S['sniff'] + .12 + .17 * i, bp(nz(.10), 1200, 6500) * np.sin(np.pi * tl(.10) / .10), .26, .2) for i in range(int((sl - .4 - S['sniff']) / .17))]; [add('fx', sl + .02 + .42 * i, bp(nz(.24), 600, 3200) * np.sin(np.pi * tl(.24) / .24) ** 2 * (1 + .8 * np.sin(2 * np.pi * 34 * tl(.24))), .30, .2) for i in range(3)]
add('fx', S['growl'] + .02, growl(E['growl'] - S['growl'] + .25), .80, -.1); add('fx', S['growl'], boom(1.8), .55); add('fx', S['growl'] + 1.5, creak(.7), .12, -.4); add('fx', S['tired'] + .2, growl(1.3), .13, -.5)
add('fx', S['plate'] + .30, ting(2600, .5), .10, .1); add('fx', S['plate'] + .85, ting(2350, .6), .08, .1); add('fx', S['mum'], water(E['mum'] - S['mum']), .24, -.2)
for h in (.35, .75, 1.15, 1.95, 2.35, 2.75, 3.25, 3.6): add('fx', S['lock'] + h, lp(knock(120, .35), 900) * 1.3 + .1 * lp(chain_(.2)[:int(.35 * SR)], 2500), .55, .1)
a = S['outside']; add('fx', a, verb(boom(1.4), .4), .95); add('fx', a + .02, chain_(1.0), .20); add('fx', a + .05, verb(ting(900, .9), .4), .10); add('fx', a + .6, growl(1.7), .26, .2); [add('fx', a + q, verb(lp(knock(105, .4), 1200), .3), .75) or add('fx', a + q, chain_(.3), .10) for q in (1.35, 1.62)]
add('fx', S['line'], murmur(1.8, 8), .10); [add('fx', AT[n], verb(boom(.6), .2), .42) for n in ('n37', 'n38', 'n39', 'n40', 'n41')]
[add('fx', S['turn'] + q, heart(), g) for q, g in ((.55, .45), (1.35, .55), (2.10, .65))]; [add('fx', S['turn'] + .72 + .07 * i, whoosh(.18, 500, 3800), .13, -.6 + .3 * i) for i in range(5)]; add('fx', S['turn'] + .9, creak(.8, 140, 220), .05, .5)
[add('fx', S['nobody'] + .2 + R.uniform(0, 1.3), foot(), .16, R.uniform(-.8, .8)) for _ in range(16)]; [add('fx', S['ring'] + R.uniform(0, 1.1), foot(), .26, R.uniform(-.9, .9)) for _ in range(34)]; add('fx', S['ring'] + .05, gasp(.6, 11), .40); add('fx', S['ring'] + .3, whoosh(1.6, 150, 1500), .22)
add('fx', S['freeze'] + .10, whoosh(.30, 400, 4500), .55); add('fx', S['freeze'] + .30, verb(boom(.9), .3), .35); [add('fx', S['freeze'] + q, heart(), .55) for q in (.75, 1.45)]; add('fx', S['freeze'] + 1.0, creak(.8, 200, 260), .07, -.4); add('fx', S['twin'] + .5, whoosh(1.0, 200, 1800), .20); add('fx', S['twin'] + 1.0, strings(E['twin'] - S['twin'] - 1.0, (74, 75, 81), .7, 1.), .10)
a = S['three']; add('fx', a + .05, creak(.35, 220, 420), .22); add('fx', a + .36, whoosh(.26, 500, 6000), .34); add('fx', a + .57, verb(clack(), .5), .95); add('fx', a + .58, boom(1.6), 1.0); add('fx', a + .58, strings(END - a - .58, (50, 51, 57, 62, 63, 68), .02), .30); add('fx', a + .62, verb(bell(38, 2.5), .5), .35)
# --- mix ----------------------------------------------------------------------------------------------------------------------
def rd(p): sr, v = wavfile.read(p); v = v.astype(np.float64); v = v / np.abs(v).max(); return np.r_[v, np.zeros(max(0, N - len(v)))][:N]
v = rd('build/voice.wav'); v = sosfilt(butter(2, 90, 'high', fs=SR, output='sos'), v); v = v + .16 * bp(v, 2500, 7000); lv = np.sqrt(np.convolve(v ** 2, np.ones(4800) / 4800, 'same')); v = v / np.maximum(lv, .06) ** .35; v /= np.abs(v).max(); v = np.tanh(1.5 * v) / np.tanh(1.5)
i0 = int((AT['Forty-two.'] - .05) * SR); ec = np.zeros(N); q = v[i0:i0 + int(1.1 * SR)]
for d_, g in ((.27, .34), (.55, .20), (.84, .10)): k = i0 + int(d_ * SR); ec[k:k + len(q)] += lp(q, 2600)[:N - k] * g   # his shout comes back off the houses
ec += np.r_[np.zeros(i0), fftconvolve(q, ir)][:N].tolist() + [0.] * max(0, N - i0 - len(q) - len(ir) + 1) if False else 0; p = rd('build/people.wav'); far = int((AT['#2'] - .1) * SR); near = p.copy(); near[far:] = 0; dist = p.copy(); dist[:far] = 0; p = near + .16 * np.r_[np.zeros(9000), near][:N] + lp(dist, 2600) * .62 + .30 * np.r_[np.zeros(8000), lp(dist, 1800)][:N]
sp_ = v + p; e = np.convolve(np.abs(sp_), np.ones(9600) / 9600, 'same'); d = np.clip(e / .10, 0, 1)[:, None]; mix = L['music'] * 1.0 * (1 - .40 * d) + L['fx'] * .80 * (1 - .45 * d) + L['air'] * (1 - .3 * d); mix = np.tanh(mix * 1.05) + (v * .74 + p * .62 + ec * .74)[:, None]
mix *= np.clip((END - np.arange(N) / SR) / .03, 0, 1)[:, None]; mix = mix / np.abs(mix).max() * .95; wavfile.write('build/mix.wav', SR, (mix * 32767).astype(np.int16)); print('ok', END, {k: round(float(np.abs(x).max()), 2) for k, x in L.items()})
