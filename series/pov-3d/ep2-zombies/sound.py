"""Voices and three bought effects (shriek, breath, crowd) + everything else in code -> build/mix.wav (48 kHz stereo) and build/words.json (caption times). Times match scenes.py. No real alert tones are copied."""
import numpy as np, subprocess as sp, os, re, json; from scipy.signal import butter, sosfilt, fftconvolve
os.chdir(os.path.dirname(os.path.abspath(__file__))); SR, END = 48000, 76.0; N = int(SR * END); rg = np.random.default_rng(12); T = lambda d: np.arange(int(SR * d)) / SR; TAU = 2 * np.pi
def flt(x, kind, f, o=2): return sosfilt(butter(o, f, kind, fs=SR, output='sos'), x)
nz = lambda d: rg.standard_normal(int(SR * d)); fx, mus, vox = (np.zeros((N, 2)) for _ in range(3))
def env(d, a, r): t = T(d); return np.clip(t / a, 0, 1) * np.exp(-np.maximum(0, t - a) / r)
def put(bus, t, x, g=1, pan=0): i = int(t * SR); x = x[:max(0, N - i)]; bus[i:i + len(x)] += (x * g)[:, None] * np.array([np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)]) * 1.414
def bed(a, b, f, g, fi=.3, fo=.3, mod=.4):   # stereo wind / air / rumble
    d = b - a; t = T(d); e = np.clip(t / fi, 0, 1) * np.clip((d - t) / fo, 0, 1); i = int(a * SR)
    for c in (0, 1): m = 1 + mod * np.sin(TAU * .23 * t + 2 * c) * np.sin(TAU * .37 * t + c); y = flt(nz(d), 'bandpass', f) * e * m * g; fx[i:i + len(y), c] += y[:N - i]
def sweep(f0, f1, d, p=1): return np.sin(TAU * np.cumsum(f0 + (f1 - f0) * (T(d) / d) ** p) / SR)
def thud(f=80, d=.5, r=.09): t = T(d); return np.sin(TAU * (f * t + .5 * (1 - np.exp(-t * 34)))) * np.exp(-t / r)
def metal(f=180, d=2., k=1): t = T(d); return sum(a * np.sin(TAU * f * m * t + m) * np.exp(-t / (r * k)) for m, a, r in ((1, .5, .5), (1.47, .35, .4), (2.09, .4, .3), (2.76, .3, .2), (4.1, .25, .12), (6.3, .18, .06)))
def click(f=2000, r=.006): return flt(nz(.05), 'bandpass', [f * .6, f * 1.5]) * env(.05, .0008, r)
def groan(d, f=95): t = T(d); w = np.cumsum(rg.standard_normal(len(t))); w = flt(w - w.mean(), 'lowpass', 6); w /= np.abs(w).max() + 1e-9; ph = np.cumsum(f * (1 + .35 * w)) / SR; s = 2 * (ph % 1) - 1; return sum(flt(s, 'bandpass', [q * .93, q * 1.07]) * g for q, g in ((310, 1), (690, .8), (1240, .5), (2150, .25))) * np.sin(np.pi * t / d) ** .5 * (.6 + .4 * np.abs(w)) * 2.2
def squeal(d, f0, f1): t = T(d); f = f0 + (f1 - f0) * t / d + 60 * np.sin(TAU * 7 * t); return (np.sin(TAU * np.cumsum(f) / SR) + .5 * np.sin(TAU * np.cumsum(2.02 * f) / SR)) * (.5 + .5 * np.sin(TAU * (3 + 2 * t) * t) ** 2) * np.sin(np.pi * t / d) ** .6
def step(k=1): return flt(nz(.22), 'bandpass', [120, 900 * k]) * env(.22, .02, .05)
def breath(d, f=(500, 2400)): return flt(nz(d), 'bandpass', list(f)) * np.sin(np.pi * T(d) / d) ** 2
def verb(x, d=1.1, g=.25, lp=3500): t = T(d); ir = np.stack([flt(nz(d), 'lowpass', lp) * np.exp(-t / (d / 5)) for _ in (0, 1)], 1); ir /= np.sqrt((ir ** 2).sum(0)); return x + g * np.stack([fftconvolve(x[:, i], ir[:, i])[:len(x)] for i in (0, 1)], 1)
def sfx(n, a=0, b=None): x = np.frombuffer(sp.run(['ffmpeg', '-v', 'error', '-i', f'assets/sfx/{n}.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float); x = x[int(a * SR):int(b * SR) if b else None]; k = int(.03 * SR); x = x.copy(); x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k); return x / (np.sqrt(np.mean(x[np.abs(x) > .05 * np.abs(x).max()] ** 2)) + 1e-9) * .1
def fade(x, a, b): n = len(x); t = np.arange(n) / SR; return x * np.clip(t / max(a, .001), 0, 1) * np.clip((n / SR - t) / max(b, .001), 0, 1)
def rustle(d, f=(900, 5200)): x = flt(nz(d), 'bandpass', list(f)); m = np.clip(flt(rg.standard_normal(len(x)), 'lowpass', 14) * 40, 0, 1.5); return x * m * np.sin(np.pi * T(d) / d) ** .5
def bang(g=1): x = metal(74, 1.4, .9) * .45; y = thud(58, .7, .13) * 1.3; z = flt(nz(.5), 'bandpass', [90, 1300]) * env(.5, .001, .05); x[:len(y)] += y; x[:len(z)] += z * 1.1; r = flt(nz(.5), 'bandpass', [1500, 5000]) * env(.5, .02, .1) * .08; x[:len(r)] += r; return np.tanh(x * 1.3) * g
def wail(d, a, b, p): t = T(d); f = a + b * (.5 - .5 * np.cos(TAU * t / p)); s = np.sin(TAU * np.cumsum(f) / SR); return flt(s + .3 * np.sin(2 * TAU * np.cumsum(f) / SR), 'lowpass', 900) * np.clip(t / 1.5, 0, 1) * np.clip((d - t) / 1.5, 0, 1)
crowd = sfx('crowd'); br = sfx('breath'); shr = sfx('shriek')
# bedroom: my own beep, the slap, a town going wrong outside
for k in range(3): put(fx, .02 + k * .625, sum(np.concatenate([np.sin(TAU * f * T(.09)) * np.hanning(int(SR * .09)) ** .3 * (i == j) if i == j else np.zeros(int(SR * .09)) for i in range(2)]) for j, f in enumerate((1760, 1760))), .10)
put(fx, 1.62, thud(120, .3, .04), .5); put(fx, 1.62, click(1500, .012), .5); put(fx, .5, rustle(1.0), .05); put(fx, 2.5, rustle(.9), .07); bed(0, 9.4, [60, 260], .05); put(fx, 0, flt(fade(crowd[:int(9.4 * SR)], 1, .1), 'lowpass', 420), .42); put(fx, .6, wail(8.6, 430, 260, 3.4), .022, .5)
t = T(.55); [put(fx, 6.02 + i * .0, flt(np.sign(np.sin(TAU * 172 * t)) * .5, 'lowpass', 900) * np.hanning(len(t)) ** .3, .30) for i in (0,)]; [put(fx, 6.02 + i * .10, np.sin(TAU * f * T(.16)) * np.exp(-T(.16) / .05), .12) for i, f in enumerate((988, 1318))]; put(fx, 5.05, click(2400, .004), .25); put(fx, 7.75, rustle(.7), .09); [put(fx, 8.05 + i * .36, step(.7), .18) for i in range(4)]; put(fx, 7.7, fade(flt(shr, 'lowpass', 700), .05, .6), .5, .3)
# the street
put(fx, 9.45, rustle(.75, (600, 4200)), .16); put(fx, 9.5, metal(900, .5, .2), .03); put(fx, 9.45, fade(crowd[int(1.0 * SR):int(5.9 * SR)], .25, .9), 2.6, -.1); put(fx, 9.5, fade(flt(crowd[int(9 * SR):int(13.8 * SR)], 'highpass', 500), .4, 1.0), 1.2, .4); bed(9.4, 20.2, [40, 180], .13, .4, .05); bed(9.6, 20.2, [300, 1100], .030, .8, .05, .8)
[put(fx, a, step(1.4), .10 + .14 * rg.random() * min(1, (a - 9.3) / 2.5), rg.uniform(-.7, .7)) for a in np.sort(rg.uniform(9.8, 14.4, 72))]; put(fx, 12.3, fade(flt(shr, 'lowpass', 2200), .02, .5), .30, .3); put(fx, 13.1, fade(shr[:int(1.5 * SR)] * .8, .02, .5), .35, -.4); [put(fx, a, click(950, .010), .09) for a in np.arange(9.6, 20, .4)]; put(fx, 9.6, wail(9, 480, 300, 2.9), .020, -.5)
[put(fx, 17.70 + a, click(f, .006), g) for a, f, g in ((0, 1500, 1.0), (.035, 900, .8), (.08, 2100, .9), (.13, 1200, .6), (.19, 1700, .4))]; put(fx, 17.72, thud(46, 1.2, .3), .9); put(fx, 18.25, fade(br[int(.3 * SR):int(1.3 * SR)], .05, .2), 1.0, .3); put(fx, 18.98, fade(shr[:int(1.25 * SR)], .005, .1), .85, .2); [put(fx, 19.1 + i * .21, step(1.6), .20 + .10 * i, .2) for i in range(6)]
# the front door
bed(20.2, 30.6, [70, 300], .035); put(fx, 20.2, flt(fade(crowd[int(6 * SR):int(16.4 * SR)], .05, .4), 'lowpass', 500), .40); put(fx, 20.95, flt(nz(.24), 'bandpass', [1200, 5000]) * np.hanning(int(SR * .24)), .20); put(fx, 21.17, metal(520, .5, .25), .30); put(fx, 21.17, click(1600, .01), 1.0)
[put(fx, a, metal(rg.uniform(1500, 3200), .22, .1), rg.uniform(.02, .06), .3) for a in np.r_[rg.uniform(21.4, 22.45, 26), rg.uniform(22.95, 23.4, 10), rg.uniform(23.75, 24.1, 6), rg.uniform(24.3, 24.6, 6)]]; put(fx, 22.4, click(2600, .006), .7)
for a, g in ((22.95, 1.0), (23.75, 1.05), (24.3, .9), (27.2, 1.0), (28.35, .7), (29.7, 1.15)): put(fx, a, bang(), .85 * g)
[put(fx, 23.05 + i * .42, breath(.30, (500, 2600)), .10 if i % 2 else .07) for i in range(10)]; t = T(2.2); put(fx, 24.5, flt(nz(2.2), 'bandpass', [140, 900]) * (.6 + .4 * np.abs(np.sin(np.pi * 19 / 2.2 / 2 * t))) * np.sin(np.pi * t / 2.2) ** .4, .42); put(fx, 24.5, groan(2.1, 82), .22); put(fx, 26.68, thud(76, .5, .09), .9); put(fx, 26.68, click(700, .02), .8)
put(fx, 27.42, metal(780, .8, .4), .16); put(fx, 27.42, click(2100, .008), .7); put(fx, 27.4, fade(br[int(2.0 * SR):int(5.2 * SR)], .15, .15), 1.15); [put(fx, a, flt(nz(.10), 'bandpass', [1800, 6500]) * env(.10, .01, .03), rg.uniform(.04, .10), rg.uniform(-.3, .3)) for a in rg.uniform(28.2, 30.5, 22)]
# the news
bed(30.6, 37.2, [90, 260], .03); put(fx, 30.62, click(1200, .02), .5); put(fx, 30.65, np.sin(TAU * 100 * T(6.5)) * .5, .015); [put(fx, 35.55 + i * .118, flt(nz(.09), 'bandpass', [1500, 6000]) * env(.09, .02, .025), .16 * (.7 + .3 * (i % 2))) for i in range(14)]; put(fx, 32, flt(fade(crowd[int(11 * SR):int(16 * SR)], 1, 1), 'lowpass', 380), .22)
# that night: the match, things walking past, no pain
put(fx, 37.18, thud(42, 1.6, .5), .9); bed(37.2, 46, [50, 200], .045); x = flt(nz(.22), 'bandpass', [1500, 7500]) * np.linspace(.3, 1, int(SR * .22)); put(fx, 37.74, x, .30); put(fx, 37.95, flt(nz(1.2), 'bandpass', [500, 6000]) * env(1.2, .03, .22), .34); bed(38.2, 45.1, [2200, 7000], .008, .4, .05, .9)
[put(fx, 39.6 + i * .78 + .1 * rg.random(), flt(step(1.0), 'lowpass', 900), .24 + .10 * math_, -.6 + i * .16) for i, math_ in enumerate((0, .3, .7, 1, 1, .8, .5))]; put(fx, 40.7, flt(fade(br[int(6 * SR):int(9.6 * SR)], .5, .9), 'lowpass', 1300), 1.0, -.2); t = T(1.7); put(fx, 43.3, flt(nz(1.7), 'highpass', 3000) * np.clip(t / .4, 0, 1) * np.clip((1.7 - t) / .1, 0, 1) * (rg.random(len(t)) > .6), .035); [put(fx, a, click(rg.uniform(2500, 5000), .004), .16) for a in rg.uniform(43.2, 45, 14)]; put(fx, 45.08, breath(.3, (700, 4500)), .30); put(fx, 38.9, breath(.8), .05); put(fx, 41.5, breath(.7), .06)
# knocks, the spyhole
def knock(g=1): x = metal(150, 1.0, .6) * .5; y = thud(110, .3, .05); c = click(900, .012); x[:len(y)] += y; x[:len(c)] += c * .8; return x * g
[put(fx, a, knock(), .85) for a in (46.15, 46.45, 46.72, 47.95, 48.2)]; bed(46, 57.2, [60, 220], .035); [put(fx, 46.9 + i * .5, step(.6), .10) for i in range(4)]; bed(48.6, 57.2, [250, 900], .03, .1, .1, .8); put(fx, 50.9, flt(fade(br[int(10 * SR):int(12.4 * SR)], .3, .6), 'lowpass', 1600), .45, .4); put(fx, 54.2, flt(fade(br[int(2 * SR):int(4.4 * SR)], .3, .6), 'lowpass', 1800), .55, -.4); [put(fx, a, rustle(.4), .05) for a in (51.1, 51.9, 53.2, 55.7)]; [put(fx, a, breath(.35, (500, 2600)), .07) for a in (51.35, 54.7, 55.1)]
# the letterbox: gauze, the bite
bed(57.2, 66.2, [50, 180], .04); put(fx, 57.5, metal(780, .7, .35), .12); put(fx, 57.5, squeal(.4, 900, 1250), .012); [put(fx, 58.95 + i * .345, rustle(.36, (700, 4200)), .15, .2 * (-1) ** i) for i in range(6)]; put(fx, 60.78, thud(44, 1.6, .5), .9); t = T(1.8); put(fx, 60.75, flt(nz(1.8), 'bandpass', [200, 900]) * (t / 1.8) ** 2, .10); [put(fx, 60.9 + i * .13, click(rg.uniform(500, 1200), .010), .10) for i in range(11)]
put(fx, 65.56, metal(620, .7, .3), .30); put(fx, 65.56, click(1500, .01), 1.0); [put(fx, 65.35 + i * .215, step(1.4), .30 * .84 ** i, .1 + .05 * i) for i in range(10)]
# the mirror: the heart slows down and stops, then it moves
bed(66.2, 74.4, [40, 150], .035, .5, .02)
a, d = 60.9, .72
while a < 71.6:
    g = .30 + .45 * min(1, max(0, (a - 60.9) / 6)); put(fx, a, thud(54, .4, .07), g); put(fx, a + .2, thud(50, .4, .07), g * .8); a += d; d *= 1.0 if a < 66.5 else 1.155
[put(fx, a, breath(.75, (400, 2300)), .11 * g) for a, g in ((66.6, 1), (67.9, 1), (69.2, .9), (70.3, .6))]; put(fx, 70.45, flt(nz(.5), 'bandpass', [300, 1800]) * np.hanning(int(SR * .5)), .10); t = T(2.2); put(fx, 71.5, (np.sin(TAU * 3150 * t) + .4 * np.sin(TAU * 3176 * t)) * np.clip(t / .8, 0, 1) * np.clip((2.2 - t) / .3, 0, 1), .014); [put(fx, 71.9 + q, click(f, .006), .30) for q, f in ((0, 1300), (.12, 900), (.5, 1600), (.95, 1100), (1.02, 800))]; put(fx, 73.0, fade(br[int(.3 * SR):int(1.7 * SR)], .5, .05), .95)
def slam(): x = np.tanh(bang() * 1.2); g_ = sum(np.sin(TAU * f * T(.6)) * np.exp(-T(.6) / r) for f, r in ((2300, .05), (3710, .04), (5200, .03), (6900, .02))) * .16; x[:len(g_)] += g_; return x
put(fx, 74.42, shr[:int(1.58 * SR)], 1.75); put(fx, 74.60, slam(), 1.0); put(fx, 75.15, slam(), .95, .2); [put(fx, 74.62 + rg.random() ** 2 * .5, click(rg.uniform(3000, 7000), .008), rg.uniform(.1, .3), rg.uniform(-.5, .5)) for _ in range(24)]; put(fx, 74.42, thud(36, 1.5, .5), .9)
t = np.arange(N) / SR
def pad(a, b, notes, g, cut=700, fi=.6, fo=.5):
    i, j = int(a * SR), min(N, int(b * SR)); u = t[i:j]; e = np.clip((u - a) / fi, 0, 1) * np.clip((b - u) / fo, 0, 1); L = np.zeros((j - i, 2))
    for k, f in enumerate(notes):
        for c in (0, 1):
            for det in (-.4, .3): f_ = f + det + (c - .5) * .3; L[:, c] += (2 * ((f_ * u + rg.random()) % 1) - 1) * (.6 if k else 1)
    mus[i:j] += np.stack([flt(L[:, c], 'lowpass', cut, 3) for c in (0, 1)], 1) * (e * g)[:, None]
pad(0, 9.4, (55, 82.4, 110), .034, 420, 1.0); pad(6.0, 9.6, (58.27, 116.5), .045, 520, .1); pad(9.5, 14.4, (55, 58.27, 82.4, 116.5), .058, 1000, .2, .3); pad(14.2, 17.74, (51.9, 55, 103.8), .055, 480, .8, .03); pad(17.72, 20.2, (55, 58.27, 116.5, 123.5, 233), .075, 1500, .03, .02)
pad(20.2, 27.3, (55, 82.4, 87.3), .052, 620, .1); pad(27.3, 30.6, (51.9, 55, 77.8), .06, 520, .3, .1); pad(30.6, 37.2, (55, 82.4, 98), .030, 380); pad(38.4, 45.2, (49, 73.4, 77.8), .046, 400, 2.0); pad(42.9, 45.6, (98, 103.8, 146.8), .030, 900, 1.6, .3); pad(48.6, 57.2, (55, 82.4, 110), .036, 460, 1.0); pad(55.2, 60.8, (51.9, 103.8), .045, 420, 1.0, .05); pad(60.76, 66.3, (55, 58.27, 116.5, 174.6), .062, 900, .05, 1.0); pad(66.2, 71.4, (55, 82.4), .034, 340, 1, 1.0); pad(73.0, 74.44, (51.9, 55, 110, 116.5), .070, 900, 1.3, .02); pad(74.42, 76, (55, 58.27, 116.5, 123.5, 233), .075, 1800, .01, .05)
q = 9.6
while q < 30.4: put(mus, q, thud(50, .3, .06), .34 if not 14.2 < q < 17.7 else .16); put(mus, q, click(3000, .003), .08, .3); q += .375 if not 14.2 < q < 17.7 else .75
# voices: name, start, level, treatment
W = []; words = {'calls': 'Thirty-seven missed calls?', 'run': 'RUN! Get inside! GET INSIDE!', 'lookup': "Don't look up... don't look up...", 'news': 'It spreads through bites. The signs are cold skin... black veins... and no pain.', 'itsme': "It's me! It's Sam! Open the door!", 'clean': "Look! No bites. I'm clean! Okay... now show me yours.", 'dog': 'You told me... it was a dog.'}
tm = {'calls': [(0, 1.22), (1.4, 2.12), (2.12, 2.7)], 'run': [(0, .7), (.98, 1.12), (1.12, 1.6), (1.86, 1.94), (1.94, 2.6)], 'lookup': [(0, .42), (.42, .56), (.56, 1.1), (1.6, 1.94), (1.94, 2.14), (2.14, 2.6)], 'news': [(0, .16), (.16, .48), (.48, .84), (.84, 1.4), (1.86, 1.98), (1.98, 2.3), (2.3, 2.62), (2.62, 2.9), (2.9, 3.5), (4.0, 4.1), (4.1, 4.7), (4.98, 5.14), (5.14, 5.4), (5.4, 5.95)], 'itsme': [(0, .32), (.32, .65), (.98, 1.12), (1.12, 1.6), (1.88, 2.0), (2.0, 2.2), (2.2, 2.7)], 'clean': [(0, .5), (.78, 1.02), (1.02, 1.5), (1.78, 2.04), (2.04, 2.5), (3.6, 4.3), (4.5, 4.9), (5.04, 5.24), (5.24, 5.38), (5.38, 5.85)], 'dog': [(.1, .42), (.42, .8), (.8, 1.32), (1.76, 1.94), (1.94, 2.14), (2.14, 2.32), (2.32, 3.0)]}
def rd(n): return np.frombuffer(sp.run(['ffmpeg', '-v', 'error', '-i', f'assets/voice/{n}.mp3', '-af', 'highpass=f=80,acompressor=threshold=-22dB:ratio=3:attack=5:release=100', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float)
def nr(x, r): return x * r / np.sqrt(np.mean(x[np.abs(x) > .02 * np.abs(x).max()] ** 2))
def wide(x, d, g, lp=3500): m = np.zeros((len(x) + int(SR * d), 2)); m[:len(x)] = x[:, None]; return verb(m, d, g, lp)
def say(n, at, r, f, room=None, pan=0):
    x = nr(f(rd(n)), r); y = wide(x, *room) if room else np.repeat(x[:, None], 2, 1); i = int(at * SR); y = y[:N - i]; vox[i:i + len(y)] += y * np.array([1 - max(0, pan), 1 + min(0, pan)]); ws = words[n].split(); assert len(ws) == len(tm[n]), n; W.extend([w, round(at + a, 3), round(at + b, 3)] for w, (a, b) in zip(ws, tm[n]))
door = lambda x: flt(x, 'lowpass', 2600) + .35 * x
say('calls', 3.7, .11, lambda x: x); say('run', 10.45, .085, lambda x: flt(x, 'highpass', 240), (.9, .5)); say('lookup', 14.85, .10, lambda x: x); say('news', 30.75, .105, lambda x: np.tanh(flt(flt(x, 'highpass', 300, 3), 'lowpass', 4200, 3) * 5) / 3, (.5, .22))
say('itsme', 48.8, .10, door, (.7, .3, 2400)); say('clean', 51.75, .10, door, (.7, .3, 2400)); say('dog', 62.6, .10, lambda x: x, (.6, .25, 2600))
json.dump(W, open('build/words.json', 'w'))
e = np.sqrt(np.maximum(1e-12, flt((vox ** 2).mean(1), 'lowpass', 4, 1))); k = np.clip(e / .05, 0, 1); fx = verb(fx, 1.2, .22); mus = verb(mus, 1.8, .3); mix = vox + fx * (.62 * (1 - .5 * k))[:, None] + .72 * mus * (1 - .5 * k)[:, None]; mix[-int(.05 * SR):] *= np.linspace(1, 0, int(.05 * SR))[:, None]
def lufs(x): sp.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', 'build/mix.wav'], input=x.astype(np.float32).tobytes()); r = sp.run(['ffmpeg', '-hide_banner', '-i', 'build/mix.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; return float(re.findall(r'I:\s+(-?[\d.]+)', r)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+)', r)[-1])
# cold open: the last 1.25 seconds of the story first
CO, SRC = 1.25, 74.5; nc = int(CO * SR); pre = mix[int(SRC * SR):int(SRC * SR) + nc].copy() * .92; pre[:int(.025 * SR)] *= np.linspace(0, 1, int(.025 * SR))[:, None] ** 2; pre[-int(.05 * SR):] *= np.linspace(1, 0, int(.05 * SR))[:, None]; mix = np.concatenate([pre, mix])
lim = lambda x: np.where(np.abs(x) > .42, np.sign(x) * (.42 + .24 * np.tanh((np.abs(x) - .42) / .24)), x); g = 1
for _ in range(3): I, P = lufs(lim(mix * g)); print('LUFS', I, 'peak', P); g *= 10 ** ((-14.4 - I) / 20)
rms = lambda x, a, b: round(20 * np.log10(np.sqrt(np.mean(x[int(a * SR):int(b * SR)] ** 2)) + 1e-9), 1)
for n, a, b in (('bed', 0, 9), ('street', 9.5, 14.2), ('neighb', 14.9, 17.4), ('SNAP', 17.7, 19), ('door', 20.9, 24.6), ('drag', 24.6, 27), ('slot', 27.4, 30.5), ('news', 30.8, 36.7), ('match', 37.7, 45), ('knock', 46.1, 48.6), ('sam', 48.8, 57), ('gauze', 58.9, 62), ('dog', 62.6, 65.5), ('mirror', 66.5, 74), ('LUNGE', 74.4, 76)): print(f'{n:8} voice {rms(vox, a, b):6} fx {rms(fx * .62, a, b):6} music {rms(mus, a, b):6}')
