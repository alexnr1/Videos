"""All the sound, made in code (one real meow aside): a cheeky plucked tune, purrs you feel, one effect per joke, silence before she dares. timing.json + build/voice.wav + build/meow.wav -> build/mix.wav. usage: b3d/bin/python sound.py"""
import numpy as np, json, os; from scipy.signal import butter, sosfilt, resample; from scipy.io import wavfile
SR = 48000; TM = json.load(open('timing.json')); END = TM['end']; N = int(END * SR); R = np.random.default_rng(12); S = {n: a for n, a in TM['shots']}; E = {n: b for (n, _), b in zip(TM['shots'], [a for _, a in TM['shots'][1:]] + [END])}; LN = TM['lines']; tl = lambda d: np.arange(int(d * SR)) / SR
bp = lambda x, lo, hi, o=2: sosfilt(butter(o, [lo, min(hi, 23000)], 'band', fs=SR, output='sos'), x); lp = lambda x, f, o=2: sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
nz = lambda d: R.standard_normal(int(d * SR)); L = {k: np.zeros((N, 2)) for k in ('music', 'fx', 'air')}; hz = lambda m: 440 * 2 ** ((m - 69) / 12); env = lambda t, a, d: np.clip(t / a, 0, 1) * np.clip((d - t) / a, 0, 1)
def add(bus, at, s, g=1., pan=0.):
    i = int(at * SR); j = max(0, -i); i = max(0, i); s = s[j:]; n = min(len(s), N - i)
    if n > 0: p = (pan + 1) / 2 * np.pi / 2; L[bus][i:i + n, 0] += s[:n] * g * np.cos(p) * 1.2; L[bus][i:i + n, 1] += s[:n] * g * np.sin(p) * 1.2
# --- instruments
def pluck(m, d=.5, b=1.): t = tl(d); f = hz(m); return (np.sin(2 * np.pi * f * t) + .45 * b * np.sin(4 * np.pi * f * t) * np.exp(-t * 9) + .22 * b * np.sin(6 * np.pi * f * t) * np.exp(-t * 16)) * np.exp(-t * (5 + m / 22)) * np.clip(t / .003, 0, 1)
def marim(m, d=.6): t = tl(d); f = hz(m); return (np.sin(2 * np.pi * f * t) * np.exp(-t * 7) + .3 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 30)) * np.clip(t / .002, 0, 1)
def bass(m, d=.4): t = tl(d); f = hz(m); return np.tanh(1.6 * np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 5) * np.clip(t / .005, 0, 1)
def kick(): t = tl(.35); return np.sin(2 * np.pi * (48 * t + 90 * (1 - np.exp(-t * 32)) / 32)) * np.exp(-t * 10)
def snare(): t = tl(.22); return bp(nz(.22), 900, 9000) * np.exp(-t * 20) * .7 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 24) * .6
def hat(): t = tl(.06); return bp(nz(.06), 7000, 16000) * np.exp(-t * 60)
def brass(m, d=.3): t = tl(d); f = hz(m); return lp(sum(np.sin(2 * np.pi * f * h * t + .02 * h * np.sin(2 * np.pi * 5.5 * t)) / h for h in range(1, 9)), 2600) * np.clip(t / .02, 0, 1) * np.clip((d - t) / .05, 0, 1)
def pad(d, ms, a=.4): t = tl(d); return sum(np.sin(2 * np.pi * hz(m) * t * (1 + .0012 * q) + q) + .25 * np.sin(4 * np.pi * hz(m) * t + q) for m in ms for q in (-1, 1)) * env(t, a, d) * .1
def boom(d=1.4): t = tl(d); return (np.sin(2 * np.pi * (36 * t + 46 * (1 - np.exp(-t * 14)) / 14)) + lp(nz(d), 220) * 1.6 * np.exp(-t * 7)) * np.exp(-t * 3.4)
def whoosh(d=.4, lo=400, hi=5000): t = tl(d); return bp(nz(d), lo, hi) * np.sin(np.pi * t / d) ** 2
def ting(f=2100, d=.7): t = tl(d); return sum(np.sin(2 * np.pi * f * h * t) * np.exp(-t * (6 + 5 * i)) / (i + 1) for i, h in enumerate((1, 1.52, 2.31, 3.4)))
def clank(f=310, d=.8): t = tl(d); return sum(np.sin(2 * np.pi * f * h * t + i) * np.exp(-t * (7 + 3 * i)) / (1 + .5 * i) for i, h in enumerate((1, 1.58, 2.24, 2.92, 4.1, 5.3))) * np.clip(t / .001, 0, 1) + bp(nz(d), 2000, 9000) * np.exp(-t * 60)
def smash(d=.7): t = tl(d); o = bp(nz(d), 2500, 14000) * np.exp(-t * 22) * .9; [np.add.at(o, slice(i, i + len(q)), q[:len(o) - i]) for i, q in ((int(R.uniform(0, .28) * SR), ting(R.uniform(2600, 6200), .22) * R.uniform(.15, .45)) for _ in range(16))]; return o
def boing(f=180, d=.7, up=1.8): t = tl(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + (up - 1) * np.exp(-t * 3)) * (1 + .12 * np.sin(2 * np.pi * 14 * t) * np.exp(-t * 4))) / SR) * np.exp(-t * 5)
def bell(m=57, d=2.4): t = tl(d); f = hz(m); return sum(g * np.sin(2 * np.pi * f * h * t) * np.exp(-t * q) for h, g, q in ((.5, .7, .9), (1, 1, 1.2), (1.19, .7, 1.7), (1.5, .4, 2.2), (2, .6, 2.6), (2.74, .3, 4))) * np.clip(t / .002, 0, 1)
def foot(): t = tl(.09); return lp(nz(.09), 420) * np.exp(-t * 45) * 2 + np.sin(2 * np.pi * 95 * t) * np.exp(-t * 50) * .6
def crunch(d=.12): t = tl(d); return bp(nz(d) * (R.random(len(t)) > .7), 1200, 8000) * np.exp(-t * 26)
def vow(d, f0, F, amp=1.): t = tl(d); f = np.interp(np.linspace(0, 1, len(t)), np.linspace(0, 1, len(f0)), f0) * (1 + .012 * np.sin(2 * np.pi * 6 * t)); s = 2 * ((np.cumsum(f) / SR) % 1) - 1 + .15 * nz(d)[:len(t)]; return sum(bp(s, q * .86, q * 1.16, 1) * g for q, g in zip(F, (1, .7, .35))) * env(t, .03, d) * amp
crowd = lambda d, n=9, f=(150, 420), up=1.25: sum(np.r_[np.zeros(int(o * SR)), vow(d - o, [b, b * up, b * 1.1], (780, 1250, 2700)), np.zeros(9)][:int(d * SR)] * .5 for b, o in zip(R.uniform(*f, n), R.uniform(0, .2, n)))
def purr(d):   # breathing in and out, a 25 Hz flutter you feel more than hear
    t = tl(d); br = .55 + .45 * np.sin(2 * np.pi * t / 2.3); f = np.maximum(0, np.sin(2 * np.pi * np.cumsum(24 + 3 * br) / SR)) ** 5; return (bp(nz(d), 90, 520) * 2.2 + np.sin(2 * np.pi * 55 * t) * .7 + bp(nz(d), 500, 1500) * .35) * f * br * env(t, .12, d)
def snore(d=1.7): t = tl(d); return (bp(nz(d), 120, 620) * (1 + .7 * np.sin(2 * np.pi * 30 * t))) * np.sin(np.pi * t / d) ** 1.5
def jing(n=5, d=.5): o = np.zeros(int(d * SR) + SR); [np.add.at(o, slice(k, k + len(s)), s) for k, s in ((int(R.uniform(0, d) * SR), ting(R.uniform(3400, 5200), .16) * R.uniform(.3, .8)) for _ in range(n))]; return o   # everybody wears a collar with a bell
def rumble(d): t = tl(d); return lp(nz(d), 130, 3) * 3.2 * env(t, .15, d)
def splash(d=2.2): t = tl(d); return bp(nz(d), 250, 9000) * np.exp(-t * 2.4) * np.clip(t / .015, 0, 1) + lp(nz(d), 300) * np.exp(-t * 4) * 2
# --- the tune: C major, bouncy; tiptoe version, full version, chase version ------------------------------------------------------
B = 60 / 112; T1 = [72, None, 76, 79, None, 76, 72, None, 69, None, 72, 76, None, 72, 69, None, 65, None, 69, 72, None, 74, 72, 69, 67, None, 71, 74, 79, None, None, None]; BS = [48, 55, 48, 55, 45, 52, 45, 52, 41, 48, 41, 48, 43, 50, 43, 47]
def tune(a, b, g=1., full=0, sp=1., tr=0, k=0):
    x = a
    while x < b - .06:
        i = k % 32; m = T1[i]
        if m: add('music', x, pluck(m + tr, .45), .19 * g, .25 * np.sin(k)); full and add('music', x, marim(m + tr + 12, .5), .08 * g, -.3)
        if k % 2 == 0: add('music', x, bass(BS[(k // 2) % 16] + tr, .34), .17 * g)
        if full:
            k % 4 == 0 and add('music', x, kick(), .30 * g); k % 4 == 2 and add('music', x, snare(), .13 * g, .15); add('music', x, hat(), .045 * g, -.3); k % 8 == 6 and add('music', x, brass(BS[(k // 2) % 16] + 12 + tr, .16), .05 * g)
        x += B / 2 / sp; k += 1
    return k
k = tune(0, S['dawn'], .95, 1); tune(S['dawn'], S['meow'] - .35, .55, 0, .8); k = tune(S['fill'], S['never'], 1., 1); tune(S['never'], S['rake'], .7, 0, 1., 0, 16); tune(S['rake'], S['sneeze'] + .9, .95, 1); tune(S['shelf'], S['light'], 1., 1, 1., 0, 8)
add('music', S['light'], pad(E['secret'] - S['light'], (45, 52, 57, 60)), .75); [add('music', S['light'] + .15 + i * .42, marim(m, 1.), .10, .5 * np.sin(i * 2)) for i, m in enumerate((81, 76, 72, 76, 80, 76, 71, 68, 81, 76, 72))]
tune(S['truck'], S['truck'] + 1.55, .9, 1); add('music', S['truck'] + 1.55, boing(150, .6, .6), .12); add('music', S['mostly'], pad(1.6, (48, 55, 64)), .5); [add('music', S['mostly'] + .1 + i * B, pluck(m, .5), .16) for i, m in enumerate((72, 67, 64))]
x = S['tower']; i = 0
while x < S['dadno'] - .1: add('music', x, bass(45 if i % 4 < 2 else 46, .3), .24); i % 2 and add('music', x, hat(), .05, .3); x += B / 2; i += 1
add('music', S['churchf'], pad(E['turns'] - S['churchf'], (41, 48, 53, 56), .1), .9)
for i, x in enumerate(np.arange(S['churchf'], E['turns'] - .1, B)): add('music', x, boom(.5), .34)
add('music', S['still'], pad(E['still'] - S['still'], (40, 46, 52), .2), .9); tune(S['stairs'], S['dot'] - .05, .8, 1, 1.25, -3); add('music', S['dot'], pad(.8 + 1.9, (50, 57, 62, 66, 69), .1), .9); [add('music', S['dot'] + .1 + i * .09, marim(m, .8), .13) for i, m in enumerate((74, 78, 81, 86))]
for i, x in enumerate(np.arange(S['black'], E['wiggle'] - .35, B / 2)): add('music', x, kick(), .20 + .22 * (x - S['black']) / 3.3); i % 2 and add('music', x, snare(), .04 + .10 * (x - S['black']) / 3.3)
add('music', S['black'], pad(E['wiggle'] - S['black'] - .3, (45, 51, 57), .5), .8); tune(S['hills'], S['sleepy'] - .05, 1.15, 1, 1.35, 2); tune(S['sleepy'], S['leftbit'] - .1, .6, 0, .78, 0, 8); add('music', S['school'], pad(S['end'] - S['school'], (48, 55, 60, 64), .3), .7); [add('music', S['school'] + .1 + i * B, marim(m, 1.), .12) for i, m in enumerate((72, 76, 79, 76, 81, 79))]
t0 = LN['e3'][1] - .02; [add('music', t0 + q, pluck(m, .6) + .5 * marim(m + 12, .6), .26) for q, m in ((.10, 67), (.24, 72))]; add('music', t0 + .24, bass(36, .5), .3); add('music', t0 + .24, kick(), .4)   # ta-da
# --- effects, one per joke -------------------------------------------------------------------------------------------------------
for n, a in S.items(): n not in ('stare', 'dared', 'mostly', 'still') and add('fx', a - .12, whoosh(.24, 600, 7000), .06, R.uniform(-.5, .5))
for n in ('hook', 'owns', 'fill', 'stadium', 'eye', 'light', 'rake', 'dadno', 'stairs', 'car', 'nobody', 'end'): [add('fx', q, jing(4, .3), .05, R.uniform(-.5, .5)) for q in np.arange(S[n] + .05, E[n] - .2, .62)]
add('fx', 0, rumble(1.6), .5); add('fx', .0, boom(1.1), .55); add('fx', .85, boom(1.1), .45); add('fx', S['owns'] + .85, vow(.22, [520, 760, 640], (900, 1700, 3000)), .10)
add('air', S['hook'], purr(E['owns']), .20); add('fx', S['sleeps'], snore(1.1), .55); add('fx', S['eye'] + .55, ting(1500, .5), .10); add('fx', S['eye'] + .5, boing(300, .4, 1.5), .10); add('fx', S['eye'] + .75, crowd(.7, 7, up=1.5), .16)
add('air', S['dawn'], bp(nz(E['dawn'] - S['dawn']), 300, 900, 1) * .5, .05); [add('fx', S['dawn'] + .1 + .16 * i, ting(2600, .1), .05, .4) for i in range(6)]
me = 'build/meow.wav'; m = np.zeros(10)
if os.path.exists(me): sr, m = wavfile.read(me); m = m.astype(float); m = m.mean(1) if m.ndim > 1 else m; m = m / np.abs(m).max(); g = np.flatnonzero(np.abs(m) > .04); m = m[g[0]:g[-1]]
big = lambda k, d: (lambda s: (lambda t: np.tanh(1.8 * (s + .5 * lp(s, 400))) * np.clip((d - t) / .15, 0, 1))(np.arange(len(s)) / SR))(resample(m, int(len(m) * k))[:int(d * SR)])   # the same cat, much bigger
lo, hi = big(1.75, 1.45), big(1.2, 1.45); a = S['meow'] - .28; add('fx', a, lo, .95); add('fx', a, hi, .35, .3); add('fx', a, rumble(1.5), 1.0); add('fx', a + .02, boom(1.4), .6); [add('fx', a + .25 + .14 * i, clank(R.uniform(400, 900), .3), .05, (-1) ** i * .7) for i in range(6)]
for q in np.arange(S['fill'], S['never'], .055): add('fx', q, crunch(), .16 * (1 if q < S['stadium'] else .6), R.uniform(-.8, .8))
add('fx', S['stadium'] + .7, crowd(.6, 12, up=1.1), .12); a = S['never']; add('fx', a + .1, boing(120, .5, .7), .10); [add('fx', a + .3 + .5 * i, foot(), .2) for i in range(3)]
for i, q in enumerate(np.arange(S['rake'] + .1, S['sneeze'] - .1, .30)): add('fx', q, whoosh(.22, 900, 6000), .26, .5 * (-1) ** i)
add('air', S['rake'], purr(S['shelf'] - S['rake']), .30); z = LN['b5'][1] + .42; t = tl(.4); add('fx', z - .42, (bp(nz(.4), 300, 3000) * .5 + vow(.4, [130, 165, 235], (640, 1150, 2400))) * (t / .4) ** 1.3, .38); add('fx', z, bp(nz(.6), 400, 9000) * np.exp(-tl(.6) * 8), .55); add('fx', z, vow(.3, [270, 190, 120], (820, 1500, 2600)), .65)
a, d = S['shelf'], E['plates'] - S['shelf']; add('air', a, purr(d), .62); add('air', a, rumble(d), .35); [add('fx', q, clank(R.uniform(700, 1500), .15), .06, R.uniform(-.6, .6)) for q in np.arange(a, a + 1.6, .11)]; [add('fx', a + q, smash(), g, p) for q, g, p in ((.75, .22, -.5), (1.02, .26, .4), (1.25, .24, -.2), (1.55, .30, .5), (1.86, .24, 0))]; add('fx', S['plates'] + .3, boing(240, .4, .8), .10)
a = S['box']; add('fx', a + .1, lp(nz(.5), 900) * np.exp(-tl(.5) * 6), .4); add('fx', a + .35, boom(.7), .4); add('fx', S['mayor'] + .15, ting(1300, .8), .13); add('fx', S['mayor'] + .42, ting(1040, .8), .11)
add('fx', S['car'], snore(1.6), .65); add('fx', S['law'] + .05, snore(1.6), .5); [add('fx', q, foot(), .3) for q in np.arange(S['car'] + .1, E['car'] - .1, .34)]; add('fx', S['law'] + .25, foot() * 1.6, .5)
a, d = S['light'], S['truck'] - S['light']; t = tl(d); add('air', a, bp(nz(d), 180, 900, 1) * (.5 + .5 * np.sin(2 * np.pi * .35 * t)) * env(t, .3, d), .22); [add('fx', a + q, vow(.28, [900, 1300, 950], (1300, 2400, 3500)), .045, p) for q, p in ((.4, -.6), (.75, -.4), (2.2, .5))]; add('fx', S['secret'] + .45, bp(nz(.35), 2500, 7000) * np.hanning(int(.35 * SR)), .10)
a = S['truck']; t = tl(1.7); add('fx', a, lp(2 * ((np.cumsum(np.interp(t, [0, .9, 1.7], [64, 58, 14])) / SR) % 1) - 1, 700) * (.6 + .4 * np.sin(2 * np.pi * 9 * t)) * env(t, .04, 1.7), .22); [add('fx', a + q, clank(150, .3) + bp(nz(.3), 200, 3000) * np.exp(-tl(.3) * 25) * 2, .34) for q in (.62, 1.05, 1.5)]; add('fx', a + 1.55, bp(nz(.9), 3000, 9000) * np.exp(-tl(.9) * 3), .12)
a = S['bottom']; add('fx', a + .2, whoosh(.5, 500, 3000), .2); t = tl(1.); add('fx', S['stare'], np.sin(2 * np.pi * 52 * t) * np.exp(-t * 5) * 1.1, .8); add('fx', S['stare'] + .52, np.sin(2 * np.pi * 300 * tl(.05)) * np.exp(-tl(.05) * 90), .15)   # everything stops: one thud, one blink
a = S['tower']; t = tl(1.3); [add('fx', a + q, bp((np.sin(2 * np.pi * np.cumsum(np.linspace(26, 40, int(.8 * SR))) / SR) > .7) * nz(.8), 300, 2600) * env(tl(.8), .1, .8), .22, .3) for q in (.15, .95)]; add('fx', S['looks'] + .35, clank(150, .7), .10, .3); add('fx', S['looks'] + .85, clank(140, .7), .12, .3); a = S['nudge']; [add('fx', a + q, clank(130 - 6 * i, .8), .18 + .05 * i, .3) for i, q in enumerate((.02, .34, .66))]
a = S['falls']; add('fx', a, clank(120, 1.2), .3); t = tl(1.1); f = np.interp(t, [0, 1.1], [1150, 330]); add('fx', a + .1, np.sin(2 * np.pi * np.cumsum(f) / SR) * env(t, .08, 1.1), .10); add('fx', a + .97, splash(), .85); add('fx', a + .97, boom(1.6), .8)
a = S['churchf']; add('fx', a + .28, boom(1.2), .9); add('fx', a + .30, bell(56), .30); add('fx', a + .52, bell(55), .20); add('fx', a + .32, clank(200, .6), .22); add('fx', a + .4, lp(nz(.6), 1400) * np.exp(-tl(.6) * 5), .4)
a = S['bus']; t = tl(.5); add('fx', a + .05, sum(np.sign(np.sin(2 * np.pi * f * t)) for f in (392, 494)) * env(t, .02, .5), .07); add('fx', a + .42, boom(1.), .85); add('fx', a + .42, smash(), .30); add('fx', a + .42, clank(170, .8), .28)
a = S['turns']; add('fx', a, rumble(1.4), .7); add('fx', a + .2, whoosh(.9, 150, 1200), .4); add('fx', S['still'] + .05, boom(1.2), .4); add('air', S['still'], bp(nz(1.45), 180, 700, 1) * env(tl(1.45), .2, 1.45), .16)
for i, q in enumerate(np.arange(S['stairs'] + .02, E['stairs'] - .05, .135)): add('fx', q, foot(), .42, .3 * (-1) ** i); add('fx', q, clank(620 + 14 * i, .12), .035)
z = LN['d1'][1] - .06; add('fx', z, clank(190, .6), .42); add('fx', z, kick(), .7); t = tl(3.3); add('fx', z + .05, (np.sin(2 * np.pi * 110 * t) + .5 * np.sin(2 * np.pi * 220.7 * t) + .25 * np.sin(2 * np.pi * 441 * t)) * np.clip(t / .5, 0, 1) * np.clip((3.3 - t) / .4, 0, 1), .10); add('fx', S['dot'] + .08, ting(1900, 1.), .16)
a = S['found']; [add('fx', a + q, whoosh(.3, 300, 1800), .25, p) for q, p in ((.5, -.4), (1.1, .4), (1.7, -.4))]; add('fx', a + 1.35, vow(.35, [480, 700, 560], (900, 1700, 3000)), .13); t = tl(1.2); add('fx', S['black'], np.sin(2 * np.pi * np.cumsum(np.linspace(60, 170, len(t))) / SR) * env(t, .1, 1.2), .30); add('fx', S['black'] + .15, bp(nz(.9), 500, 3000) * np.linspace(0, 1, int(.9 * SR)) ** 2, .16)
for i, q in enumerate(np.arange(S['wiggle'] + .2, E['wiggle'] - .4, .19)): add('fx', q, boing(170 + 12 * i, .22, 1.3), .15, .5 * (-1) ** i); add('fx', q, rumble(.17), .5)
add('fx', E['wiggle'] - .28, whoosh(.5, 200, 5000), .55)
for i, q in enumerate(np.arange(S['hills'], S['sleepy'] - .15, .29)): add('fx', q, boom(.5), .55 if i % 2 == 0 else .38, .4 * (-1) ** i); add('fx', q, bp(nz(.2), 800, 5000) * np.exp(-tl(.2) * 18), .14)
add('fx', S['lake'] + .1, splash(1.), .26, -.4); a = S['postoff'] + .42; add('fx', a, boom(1.2), .9); add('fx', a, smash(), .20); add('fx', a, lp(nz(.7), 1500) * np.exp(-tl(.7) * 5), .5); [add('fx', a + .05 + .045 * i, bp(nz(.07), 1800, 9000) * np.hanning(int(.07 * SR)), .22, R.uniform(-.9, .9)) for i in range(24)]
a = S['sleepy']; yw = big(1.9, 1.1) * env(tl(9)[:len(big(1.9, 1.1))], .3, 1.1); add('fx', a + .05, lp(yw, 1100), .32); [add('fx', S['pick'] + q, clank(520, .12), .06) for q in (.1, .3, .5, .75, .95)]; add('fx', S['leftbit'] + .1, ting(3200, .15), .06); [add('fx', S['onto'] + q, foot(), .35) for q in (.1, .35)]
a = S['school']; add('fx', a - .06, boom(1.8), 1.0); add('fx', a - .04, lp(nz(1.), 900) * np.exp(-tl(1.) * 4), .6); add('fx', a, clank(420, .9), .12); [add('fx', q, snore(1.8), .42) for q in (a + .75, S['nobody'] + .55)]; add('air', S['school'], purr(END - S['school'] - .02), .34); [add('fx', S['school'] + .5 + .05 * i, bp(nz(.05), 1800, 9000) * np.hanning(int(.05 * SR)), .05, R.uniform(-.9, .9)) for i in range(12)]
add('air', 0, np.convolve(bp(R.standard_normal(N), 300, 1400, 1), np.ones(3) / 3, 'same') * .35, .05); [add('air', q, vow(.09, [R.uniform(2200, 3200)] * 2 + [2600], (2600, 3300, 4200)), .035, R.uniform(-.9, .9)) for q in np.arange(1, END, 1.7) if not (S['bottom'] < q < S['mostly'] or S['falls'] < q < S['stairs'])]
# --- hold: nothing at all while she stares, nor just before she dares
t = np.arange(N) / SR; hush = np.ones(N)
for a, b in ((S['stare'] + .35, S['stare'] + .50), (S['stare'] + .62, S['mostly'])): hush *= 1 - .93 * np.clip((t - a) / .05, 0, 1) * np.clip((b - t) / .03, 0, 1)
for q in ('music', 'air'): L[q] *= hush[:, None]
# --- mix ----------------------------------------------------------------------------------------------------------------------------
sr, v = wavfile.read('build/voice.wav'); v = v.astype(np.float64); v = v / np.abs(v).max(); v = sosfilt(butter(2, 95, 'high', fs=SR, output='sos'), v); v = v + .18 * bp(v, 2500, 7000); lv = np.sqrt(np.convolve(v ** 2, np.ones(4800) / 4800, 'same')); v = v / np.maximum(lv, .06) ** .35; v = np.r_[v, np.zeros(max(0, N - len(v)))][:N]; v /= np.abs(v).max(); v = np.tanh(1.5 * v) / np.tanh(1.5)
e = np.convolve(np.abs(v), np.ones(9600) / 9600, 'same'); d = np.clip(e / .10, 0, 1)[:, None]; room = sosfilt(butter(1, 40, 'low', fs=SR, output='sos'), R.standard_normal((N, 2)), axis=0) * .002; mix = L['music'] * .80 * (1 - .42 * d) + L['fx'] * .80 * (1 - .50 * d) + L['air'] * (1 - .35 * d) + room; mix = np.tanh(mix * 1.05) + (v * .74)[:, None]
mix *= np.clip((END - t) / .03, 0, 1)[:, None]; mix = mix / np.abs(mix).max() * .95; wavfile.write('build/mix.wav', SR, (mix * 32767).astype(np.int16)); print('ok', END, {k: round(float(np.abs(x).max()), 2) for k, x in L.items()})
r = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); [print(n.ljust(8), *('%s %5.1f' % (q[0], r((L[q] * .8)[int(S[n] * SR):int(E[n] * SR)])) for q in L), 'voice %5.1f' % r(v[int(S[n] * SR):int(E[n] * SR)] * .74)) for n in S]
