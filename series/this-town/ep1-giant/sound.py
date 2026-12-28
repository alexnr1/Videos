"""All the sound, made in code: sneaky tune, night party, one effect per joke. timing.json + build/voice.wav -> build/mix.wav (stereo). usage: b3d/bin/python sound.py"""
import numpy as np, json, os; from scipy.signal import butter, sosfilt; from scipy.io import wavfile
SR = 48000; TM = json.load(open('timing.json')); END = TM['end']; N = int(END * SR); R = np.random.default_rng(4); S = {n: a for n, a in TM['shots']}; E = {n: b for (n, _), b in zip(TM['shots'], [a for _, a in TM['shots'][1:]] + [END])}; tl = lambda d: np.arange(int(d * SR)) / SR
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, min(hi, 23000)], 'band', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
nz = lambda d: R.standard_normal(int(d * SR)); L = {k: np.zeros((N, 2)) for k in ('music', 'fx', 'air')}
def add(bus, at, s, g=1., pan=0.):   # pan -1..1
    i = int(at * SR); j = max(0, -i); i = max(0, i); s = s[j:]; n = min(len(s), N - i)
    if n > 0: p = (np.asarray(pan) + 1) / 2 * np.pi / 2; p = p[j:j + n] if np.ndim(p) else p; L[bus][i:i + n, 0] += s[:n] * g * np.cos(p) * 1.2; L[bus][i:i + n, 1] += s[:n] * g * np.sin(p) * 1.2
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def pluck(m, d=.5, b=1.): t = tl(d); f = hz(m); return (np.sin(2 * np.pi * f * t) + .45 * b * np.sin(4 * np.pi * f * t) * np.exp(-t * 9) + .22 * b * np.sin(6 * np.pi * f * t) * np.exp(-t * 16)) * np.exp(-t * (5 + m / 22)) * np.clip(t / .003, 0, 1)   # pizzicato
def marim(m, d=.6): t = tl(d); f = hz(m); return (np.sin(2 * np.pi * f * t) * np.exp(-t * 7) + .3 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 30)) * np.clip(t / .002, 0, 1)
def bass(m, d=.4): t = tl(d); f = hz(m); return np.tanh(1.6 * np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 5) * np.clip(t / .005, 0, 1)
def kick(): t = tl(.35); return np.sin(2 * np.pi * (48 * t + 90 * (1 - np.exp(-t * 32)) / 32)) * np.exp(-t * 10)
def snare(): t = tl(.22); return bp(nz(.22), 900, 9000) * np.exp(-t * 20) * .7 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 24) * .6
def hat(): t = tl(.06); return bp(nz(.06), 7000, 16000) * np.exp(-t * 60)
def brass(m, d=.3): t = tl(d); f = hz(m); return lp(sum(np.sin(2 * np.pi * f * h * t + .02 * h * np.sin(2 * np.pi * 5.5 * t)) / h for h in range(1, 9)), 2600) * np.clip(t / .02, 0, 1) * np.clip((d - t) / .05, 0, 1)
# --- tiptoe tune in D minor for the day, the same tune loud at night --------------------------------------------------------
BPM = 104; B = 60 / BPM; T1 = [62, None, 65, None, 69, 68, 69, None, 67, None, 64, None, 61, None, 57, None, 62, None, 65, None, 69, 70, 72, None, 70, 69, 67, 64, 62, None, None, None]; Bs = [38, 45, 38, 45, 43, 45, 37, 45, 38, 45, 34, 41, 36, 33, 38, 33]; nt, day2 = S['night'], S['gran']; stop = S['eye'] - .15
def tune(a, b, quiet=1., seed=0):
    k = 0; t = a
    while t < b - .1:
        i = k % 32; m = T1[i]; h = .006 * R.standard_normal()
        if m: add('music', t + h, pluck(m, .5), .20 * quiet, .25 * np.sin(k)); (k // 32) % 2 and add('music', t + h, marim(m + 12, .5), .09 * quiet, -.3)
        if k % 2 == 0: add('music', t, bass(Bs[(k // 2) % 16], .35), .15 * quiet)
        if k % 4 == 2: add('music', t, hat(), .035 * quiet, .4)
        t += B / 2; k += 1
tune(0, S['plate'] + .35); tune(S['gran'], stop, .95)
def party(a, b, g):
    k = 0; t = a
    while t < b - .05:
        i = k % 32; m = T1[i]
        if k % 4 == 0: add('music', t, kick(), .55 * g)
        if k % 8 == 4: add('music', t, snare(), .32 * g, .1)
        add('music', t, hat(), .07 * g * (1.4 if k % 2 else .8), -.35)
        if m: add('music', t, brass(m + 12, .24), .085 * g, .3); add('music', t, brass(m, .24), .08 * g, -.3)
        if k % 2 == 0: add('music', t, bass(Bs[(k // 2) % 16], .3), .26 * g)
        t += B / 2; k += 1
party(S['party'], S['gran'] - .02, .9)
t = tl(E['moon2'] - S['moon']); sp_ = sum(np.sin(2 * np.pi * hz(m) * t * (1 + .0008 * i) + .5 * np.sin(2 * np.pi * .3 * t + i)) for i, m in enumerate((50, 57, 62, 66, 69, 73))) * .028; add('music', S['moon'], sp_ * np.clip(t / .25, 0, 1) * np.clip((t[-1] - t) / .3, 0, 1), 1.6); [add('music', S['moon'] + .3 + i * .42, marim(m, 1.2), .11, .6 * np.sin(i * 2)) for i, m in enumerate((74, 78, 81, 85, 86, 81, 78, 74, 81, 85))]
t = tl(E['night'] - S['night']); add('music', S['night'], sum(np.sin(2 * np.pi * hz(m) * t) for m in (38, 45, 50)) * .045 * np.clip(t / .2, 0, 1) * np.clip((t[-1] - t) / .1, 0, 1))
# --- the giant breathing under everything ---------------------------------------------------------------------------------
def breath(d, inh=True): t = tl(d); e_ = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.4; return (bp(nz(d), 120, 520) * 1.0 + bp(nz(d), 500, 1500) * (.35 if inh else .15)) * e_
for a, b, g in ((0, S['sneeze'], .30), (S['otis'], S['babies'], .15), (S['job'], S['eye'] + .3, .34)):
    t0 = a
    while t0 < b - 1: add('air', t0, breath(1.5), g); add('air', t0 + 1.6, breath(1.5, False), g * 1.1); t0 += 3.2
def snore(d=1.15): t = tl(d); f = 62 + 14 * np.sin(np.pi * t / d); ph = 2 * np.pi * np.cumsum(f) / SR; r = np.maximum(0, np.sin(ph)) ** 6; return (lp(r * (1 + .4 * nz(d)[:len(t)]), 700) * 2.2 + bp(nz(d), 150, 700) * r * 1.2) * np.sin(np.pi * t / d) ** .7
whst = lambda d, a, b: (lambda t: np.sin(2 * np.pi * np.cumsum(a + (b - a) * (t / d)) / SR + .1 * np.sin(2 * np.pi * 6 * t)) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .6)(tl(d))
for i, a in enumerate(np.arange(S['night'] + .05, S['gran'] - .9, 2.4)): add('fx', a, snore(), .62 if i == 0 else .26); add('fx', a + 1.25, whst(.85, 520, 300), .07 if i == 0 else .03)
# --- effects, one for each joke ----------------------------------------------------------------------------------------------
def boom(d=1.4): t = tl(d); return (np.sin(2 * np.pi * (36 * t + 46 * (1 - np.exp(-t * 14)) / 14)) + lp(nz(d), 220) * 1.6 * np.exp(-t * 7)) * np.exp(-t * 3.4)
def whoosh(d=.4, lo=400, hi=5000): t = tl(d); return bp(nz(d), lo, hi) * np.sin(np.pi * t / d) ** 2
def foot(): t = tl(.09); return lp(nz(.09), 420) * np.exp(-t * 45) * 2 + np.sin(2 * np.pi * 95 * t) * np.exp(-t * 50) * .6
def boing(f=180, d=.7, up=1.8): t = tl(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + (up - 1) * np.exp(-t * 3)) * (1 + .12 * np.sin(2 * np.pi * 14 * t) * np.exp(-t * 4))) / SR) * np.exp(-t * 5)
def ting(f=2100, d=.7): t = tl(d); return sum(np.sin(2 * np.pi * f * h * t) * np.exp(-t * (6 + 5 * i)) / (i + 1) for i, h in enumerate((1, 1.52, 2.31, 3.4)))
def clank(f=310, d=.8): t = tl(d); return sum(np.sin(2 * np.pi * f * h * t + i) * np.exp(-t * (7 + 3 * i)) / (1 + .5 * i) for i, h in enumerate((1, 1.58, 2.24, 2.92, 4.1, 5.3))) * np.clip(t / .001, 0, 1) + bp(nz(d), 2000, 9000) * np.exp(-t * 60)
def smash(d=.7): t = tl(d); o = bp(nz(d), 2500, 14000) * np.exp(-t * 22) * .9; [np.add.at(o, slice(i, i + len(q)), q[:len(o) - i]) for i, q in ((int(R.uniform(0, .28) * SR), ting(R.uniform(2600, 6200), .22) * R.uniform(.15, .45)) for _ in range(16))]; return o
def vow(d, f0, F, amp=1.):   # little vowel voice: f0 curve and formants
    t = tl(d); f0 = np.interp(np.linspace(0, 1, len(t)), np.linspace(0, 1, len(f0)), f0) * (1 + .012 * np.sin(2 * np.pi * 6 * t)); ph = np.cumsum(f0) / SR; src = 2 * (ph % 1) - 1 + .15 * nz(d)[:len(t)]; return sum(bp(src, f * .86, f * 1.16, 1) * g for f, g in zip(F, (1, .7, .35))) * np.clip(t / .03, 0, 1) * np.clip((d - t) / .06, 0, 1) * amp
def crowd(d, n=9, f=(150, 420)): return sum(np.r_[np.zeros(int(o * SR)), vow(d - o, [b, b * 1.25, b * 1.1], (780, 1250, 2700)), np.zeros(9)][:int(d * SR)] * .5 for b, o in zip(R.uniform(*f, n), R.uniform(0, .25, n)))
fit = lambda s, d: s[:int(d * SR)] * np.clip((d - np.arange(min(len(s), int(d * SR))) / SR) / .04, 0, 1)
for a in S.values(): add('fx', a - .12, whoosh(.24, 600, 7000), .06, R.uniform(-.5, .5))   # soft cut
add('fx', 0, boing(330, .4, 1.4), .10); [add('fx', a, foot(), .30, .5 * np.sin(a * 9)) for n in ('hook', 'street', 'village', 'otis') for a in np.arange(S[n] + .1, E[n] - .05, .31)]
a = S['hill']; add('fx', a, whoosh(1.9, 200, 2600), .22); add('fx', a + 1.55, boom(), .50); add('fx', a + 1.5, sum(brass(m, 1.0) for m in (38, 45, 50, 53)), .06)
z = TM['sneezed'] + .06; t = tl(.95); add('fx', z - 1.0, (bp(nz(.95), 300, 3000) * .55 + vow(.95, [130, 165, 235], (640, 1150, 2400)) * 1.1) * (t / .95) ** 1.3, .50); add('fx', z, boom(1.6), 1.0); t = tl(1.5); add('fx', z, bp(nz(1.5), 250, 9000) * np.exp(-t * 3.2), .62); add('fx', z, vow(.5, [260, 180, 110], (820, 1500, 2600)), .75); [add('fx', z + .15 + .12 * i, whoosh(.5, 300, 3500), .30, (-1) ** i * .8) for i in range(6)]; [add('fx', z + .2 + .11 * i, clank(R.uniform(160, 420), .4), .07, (-1) ** i * .7) for i in range(7)]
a = S['crater']; t = tl(1.9); add('fx', a, bp(nz(1.9), 250, 900) * (.6 + .4 * np.sin(2 * np.pi * .7 * t)) * np.sin(np.pi * t / 1.9), .16); add('fx', a + .55, boing(150, .5, .7), .12)
add('fx', TM['once'] if 0 else S['guess'] + 1.95, boing(260, .35, 1.3), .09)
a = S['shoes']; add('fx', a + .02, clank(230, 1.0), .24, .2); add('fx', a + .16, clank(310, .7), .12, .2)
a = S['dog']; [add('fx', a + .15 + .19 * i, bp(nz(.14), 2200, 7000) * np.sin(np.pi * tl(.14) / .14), .10, .15) for i in range(5)]; add('fx', a + 1.35, foot(), .3)
for i in range(3): a = S['sock'] + .1 + i * .87 / 1; t = tl(.3); a < E['sock'] - .2 and add('fx', a, lp(nz(.3), 600) * np.exp(-t * 16) * 1.6 + np.sin(2 * np.pi * 120 * t) * np.exp(-t * 18), .36, .4 * (-1) ** i)
a, d = S['babies'], E['babies'] - S['babies']; t = tl(d); add('fx', a, (bp(nz(d), 200, 1400) * (.5 + .5 * np.sin(2 * np.pi * .5 * t))) * np.clip(t / .1, 0, 1) * np.clip((d - t) / .05, 0, 1), .16)
for i in range(6):
    q = a + .05 * i
    while q < a + d - .25: w = R.uniform(.35, .6); w = min(w, a + d - q); f = R.uniform(380, 560); add('fx', q, vow(w, [f, f * 1.35, f * 1.2, f * .85], (980, 1750, 3300)), .20, -.8 + .32 * i); q += w + R.uniform(.08, .2)
a = S['plate']; add('fx', a + .1, whst(E['plate'] - a - .1, 1500, 420), .10)   # it falls... and we cut before it lands
[add('fx', a_, smash(), .19, R.uniform(-.7, .7)) for a_ in np.arange(S['moon2'] + .12, E['moon2'] - .1, .29)]
a, d = S['party'], E['fight'] - S['party']; add('fx', a, fit(crowd(E['party'] - a), E['party'] - a), .34); [add('fx', a + x, pop, .22) for x, pop in ((.0, boom(.7)),)]; add('fx', S['chest'] + .04, clank(120, .5), .18); add('fx', S['chest'] + .10, fit(crowd(E['chest'] - S['chest'] - .1, 6), 9), .20); [add('fx', S['chest'] + .15 + .13 * i, (brass(R.choice([62, 65, 69, 72, 74]), .16), ting(R.uniform(900, 1900), .4) * .8, snare() * .7)[i % 3], .15, .8 * np.sin(i * 2.1)) for i in range(11)]
a = S['drums']; [add('fx', a + .02 + i * .104, (snare(), kick(), snare(), np.sin(2 * np.pi * (170 - 12 * i) * tl(.2)) * np.exp(-tl(.2) * 14))[i % 4], .55, .5 * np.sin(i)) for i in range(8)]; add('fx', a + .02, bp(nz(.8), 5000, 15000) * np.exp(-tl(.8) * 5), .20)
for _ in range(34): q = tl(.05); f = R.uniform(350, 1100); add('fx', S['popcorn'] + R.uniform(0, E['popcorn'] - S['popcorn'] - .06), np.sin(2 * np.pi * f * q * (1 + 6 * q)) * np.exp(-q * 75) + bp(nz(.05), 1500, 8000) * np.exp(-q * 120) * .6, .28, R.uniform(-.8, .8))
for who, f0, F, pn in ((0, 260, ((760, 1500, 2800), (450, 2000, 2800), (600, 1000, 2500)), -.55), (1, 135, ((680, 1150, 2500), (420, 1700, 2500), (520, 880, 2300)), .55)):   # blah blah blah
    q = S['fight'] + .05 + .11 * who
    while q < E['fight'] - .2: w = R.uniform(.11, .20); b = f0 * R.uniform(.85, 1.35); add('fx', q, vow(w, [b, b * 1.15, b * .9], F[R.integers(3)]), .26, pn); q += w + R.uniform(.01, .07) + (.18 if R.random() < .15 else 0)
[add('fx', a_, ting(R.uniform(3100, 3700), .09), .055, -.2 + .4 * (i % 2)) for i, a_ in enumerate(np.arange(S['gran'] + .1, E['toe'] - .6, .175))]; add('fx', S['toe'] + .05, whoosh(1.6, 180, 1800), .20); add('fx', S['toe'] + 1.15, sum(brass(m, .6) for m in (50, 57, 62, 66)), .05); [add('fx', S['nine'] + .25 + .19 * i, marim(62 + 2 * i, .4), .13, -.4 + .2 * i) for i in range(4)]
def buzz(a, b, pan, g):   # the fly: a rough 190 Hz whine that wanders
    t = tl(b - a); f = 192 + 16 * np.sin(2 * np.pi * 1.1 * t) + 9 * np.sin(2 * np.pi * 3.7 * t + 1); ph = np.cumsum(f) / SR; s = bp((2 * (ph % 1) - 1) * (.75 + .25 * np.sin(2 * np.pi * 27 * t)), 170, 3600); add('fx', a, s * g * np.clip(t / .15, 0, 1) * np.clip((b - a - t) / .06, 0, 1), 1, np.clip(pan(t), -1, 1))
buzz(S['job'] + 1.4, S['pov'], lambda t: -.6 + .3 * np.sin(2 * t), .035); buzz(S['pov'], S['eye'], lambda t: .75 * np.sin(4.4 * t), .105); buzz(S['eye'], S['eye'] + .46, lambda t: .5 - .9 * t, .12); [add('fx', S['pov'] + x, whoosh(.18, 900, 6500), .24, .3) for x in (np.pi / 2 + 2 * np.pi * np.arange(4)) / 5.2 - .09 if S['pov'] + x < S['eye'] - .1]
o = TM['flyend'] + .10; add('fx', o, boing(210, .5, 1.7), .22, -.3); add('fx', o + .03, boing(250, .5, 1.7), .22, .3); add('fx', o, boom(1.8), .85); add('fx', o, sum(np.sin(2 * np.pi * hz(m) * tl(1.9) * (1 + .002 * i)) for i, m in enumerate((38, 39, 45, 51, 57))) * np.exp(-tl(1.9) * .9) * np.clip(tl(1.9) / .02, 0, 1), .10); t = tl(1.0); add('fx', o + .80, (bp(nz(1.0), 300, 3000) * .6 + vow(1.0, [130, 165, 230], (640, 1150, 2400))) * (t / 1.0) ** 1.4, .55)   # he breathes in... and we are back at the start
# --- mix ----------------------------------------------------------------------------------------------------------------------
sr, v = wavfile.read('build/voice.wav'); v = v.astype(np.float64); v = v / np.abs(v).max(); v = sosfilt(butter(2, 95, 'high', fs=SR, output='sos'), v); v = v + .18 * bp(v, 2500, 7000); lv = np.sqrt(np.convolve(v ** 2, np.ones(4800) / 4800, 'same')); v = v / np.maximum(lv, .06) ** .35; v = np.r_[v, np.zeros(max(0, N - len(v)))][:N]; v /= np.abs(v).max(); v = np.tanh(1.5 * v) / np.tanh(1.5)
e = np.convolve(np.abs(v), np.ones(9600) / 9600, 'same'); d = np.clip(e / .10, 0, 1)[:, None]; room = sosfilt(butter(1, 40, 'low', fs=SR, output='sos'), R.standard_normal((N, 2)), axis=0) * .002; mix = L['music'] * .80 * (1 - .42 * d) + L['fx'] * .80 * (1 - .50 * d) + L['air'] * (1 - .3 * d) + room; mix = np.tanh(mix * 1.05) + (v * .74)[:, None]
mix *= np.clip((END - np.arange(N) / SR) / .03, 0, 1)[:, None]; mix = mix / np.abs(mix).max() * .95; wavfile.write('build/mix.wav', SR, (mix * 32767).astype(np.int16)); print('ok', END, {k: round(float(np.abs(x).max()), 2) for k, x in L.items()})
