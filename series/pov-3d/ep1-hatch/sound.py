"""All sound in code + the seven voice lines -> build/mix.wav (48 kHz stereo) and build/words.json (caption times). Times match scenes.py. No real alert tones are copied."""
import numpy as np, subprocess as sp, os, re, json; from scipy.signal import butter, sosfilt, fftconvolve
os.chdir(os.path.dirname(os.path.abspath(__file__))); SR, END = 48000, 65.0; N = int(SR * END); rg = np.random.default_rng(4); T = lambda d: np.arange(int(SR * d)) / SR; TAU = 2 * np.pi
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
# day: wind, grass, birds, the hand on the lid
bed(0, 21.6, [180, 900], .05); bed(0, 21.6, [1800, 6000], .012, mod=.8)
for t in np.r_[rg.uniform(0, 5.2, 13)]:
    f = rg.uniform(2600, 4300); d = rg.uniform(.07, .16); n = rg.integers(2, 5); pn = rg.uniform(-.8, .8); [put(fx, t + i * d * 1.25, sweep(f, f * rg.uniform(.75, 1.3), d) * np.hanning(int(SR * d)), .035, pn) for i in range(n)]
x = flt(nz(1.7), 'bandpass', [1100, 6500]) * np.sin(np.pi * T(1.7) / 1.7) ** .7 * (1 + .6 * np.sin(TAU * 7 * T(1.7))); put(fx, .05, x, .11); [put(fx, t, click(3200), .10, rg.uniform(-.5, .5)) for t in rg.uniform(.15, 1.8, 40)]; put(fx, .05, metal(210, .8, .5), .06); put(fx, 1.75, metal(160, 1.6), .10); put(fx, 2.45, flt(nz(.6), 'bandpass', [300, 1600]) * np.hanning(int(SR * .6)), .07)
# the phone: my own buzz and a three-note warning (not a real alert tone)
put(fx, 4.55, flt(nz(.35), 'bandpass', [700, 3000]) * np.hanning(int(SR * .35)), .06)
for k in range(6):
    t0 = 5.25 + k * .625; d = .34; t = T(d); sq = np.sign(np.sin(TAU * 172 * t)) * .5; put(fx, t0, flt(sq, 'lowpass', 900) * np.hanning(len(t)) ** .3, .16 if k else .22); [put(fx, t0 + i * .11, (np.sin(TAU * f * T(.1)) + .3 * np.sin(TAU * 2 * f * T(.1))) * np.hanning(int(SR * .1)) ** .4, .13) for i, f in enumerate((1180, 1480, 1180))]
put(fx, 6.1, sum(np.roll(flt(nz(1.6), 'bandpass', [900, 3800]) * np.sin(np.pi * T(1.6) / 1.6) * (np.sin(TAU * f * T(1.6)) > .2), i * 700) for i, f in enumerate((11, 13, 14.5))), .045)   # wings
# the siren over the valley, until the light
t = T(15.4); f = 250 + 215 * (.5 - .5 * np.cos(TAU * t / 5.1)) ** .8; ph = np.cumsum(f) / SR; s = sum((2 * ((ph * m) % 1) - 1) for m in (1, 1.2)); s = flt(flt(s, 'lowpass', 1500), 'highpass', 220) * np.clip(t / 2.5, 0, 1); put(fx, 6.2, s, .062, -.25); put(fx, 6.52, s, .030, .5); put(fx, 6.95, s, .016, -.7)
# the wheel
for a, d in ((9.35, .7), (10.25, .55), (11.0, .8), (12.05, .85)): put(fx, a, groan(d, 80 + 25 * rg.random()), .13); put(fx, a, breath(d, (300, 1500)), .10)
[put(fx, a, metal(230, .7, .4), .10) for a in (9.3, 10.2, 10.95, 12.0, 12.75)]
t = T(1.95); put(fx, 13.1, flt(nz(1.95), 'bandpass', [90, 700]) * (t / 1.95) ** 1.5, .28, -.3); put(fx, 13.1, sweep(1500, 520, 1.95, 1.4) * (t / 1.95) ** 1.3, .05, -.3)
put(fx, 15.05, groan(.4, 110), .2); put(fx, 15.2, metal(260, .9, .5), .3); put(fx, 15.25, squeal(1.05, 1500, 2300), .045); [put(fx, 15.3 + .11 * i, metal(330 + 8 * i, .3, .2), .06) for i in range(9)]; put(fx, 16.3, metal(120, 1.4), .3); put(fx, 16.35, groan(1.1, 70), .32); put(fx, 17.42, metal(88, 2.4, 1.2), .55); put(fx, 17.42, thud(62, .6, .12), .7)
[put(fx, 17.9 + i * .62, breath(.34, (500, 2600)), .10 if i % 2 else .07) for i in range(6)]; [put(fx, 17.75 + i * .327, step(1.2), .035 + .006 * i, .15) for i in range(12)]
# the light: everything drops away, a ringing in the ears, then the lid
t = T(3.4); put(fx, 21.58, flt(nz(.25), 'highpass', 900) * env(.25, .002, .05), .35); put(fx, 21.6, (np.sin(TAU * 3150 * t) + .5 * np.sin(TAU * 3178 * t)) * np.clip(t / .15, 0, 1) * np.exp(-t / 2.2), .05); put(fx, 21.6, np.sin(TAU * 41 * t) * np.clip(t / .4, 0, 1), .30); bed(21.7, 24.86, [40, 220], .26, .8, .05); [put(fx, a, thud(56, .4, .07), .55) for a in (22.0, 22.25, 22.85, 23.1, 23.65, 23.9)]; put(fx, 23.4, breath(.5, (400, 2200)), .16); put(fx, 23.9, groan(.9, 65), .3); put(fx, 24.84, metal(78, 3., 1.3), .9); put(fx, 24.84, thud(48, .9, .2), 1.1); put(fx, 24.86, click(900, .02), .5)
# in the shaft, counting; the blast wave lands
bed(24.9, 28.2, [50, 160], .10); [put(fx, a, thud(54, .4, .07), .6) for q in (25.6, 26.5, 27.4) for a in (q, q + .22)]; [put(fx, a, breath(.4, (400, 2000)), .09) for a in (25.2, 26.05, 26.95, 27.8)]; [put(fx, a, metal(300, .4, .25), .06) for a in (25.35, 25.95, 26.6, 27.2)]
t = T(3.4); bl = np.tanh((flt(nz(3.4), 'lowpass', 150) * 5 + flt(nz(3.4), 'bandpass', [150, 1100]) * .8 * np.exp(-t / .5)) * np.clip(t / .012, 0, 1) * np.exp(-t / .95)) + np.sin(TAU * np.cumsum(28 + 50 * np.exp(-t * 5)) / SR) * np.exp(-t / .9); put(fx, 28.2, bl, 1.05); put(fx, 28.22, metal(70, 3, 1.3), .8); bed(28.4, 31.2, [30, 130], .55, .05, 1.6)
[put(fx, 28.35 + 2.2 * rg.random() ** 1.6, click(rg.uniform(600, 3500), .012), rg.uniform(.05, .22), rg.uniform(-.8, .8)) for _ in range(90)]; [put(fx, a, flt(nz(.09), 'bandpass', [2000, 7000]) * env(.09, .001, .02), .25) for a in (28.7, 29.0, 29.2)]
# the shelter: hum, creak of the lamp, geiger clicks
bed(31, 38.6, [90, 240], .035); put(fx, 31, np.sin(TAU * 100 * T(7.6)) + .4 * np.sin(TAU * 200 * T(7.6)), .012); [put(fx, 31.4 + i * 1.02, groan(.35, 260), .03 * .8 ** i, .2) for i in range(6)]
for a, b, r0, r1, g in ((31.2, 38.5, 9, 13, .07), (49.6, 53.3, 26, 5, .07), (55.6, 59.7, 5, 4, .035)):
    t_ = a
    while t_ < b: put(fx, t_, click(2600, .0025), g * 4, .35); t_ += rg.exponential(1 / (r0 + (r1 - r0) * (t_ - a) / (b - a)))
put(fx, 31.05, flt(nz(7.5), 'bandpass', [900, 4200]) * (.5 + .5 * np.clip(flt(rg.standard_normal(int(SR * 7.5)), 'lowpass', 3) * 60, -1, 1)) * np.clip((7.5 - T(7.5)) / .2, 0, 1), .020, .3)
# one hour later: the knocks
bed(38.6, 49.6, [50, 170], .055); hum = np.sin(TAU * 58 * T(11)) * .5; put(fx, 38.6, hum, .05)
def knock(g=1, far=1): x = metal(150, 1.2, .7) * .6; y = thud(105, .3, .05); x[:len(y)] += y; return flt(x, 'lowpass', 1500 if far else 4000) * g
[put(fx, a, knock(), .75) for a in (39.5, 39.95, 40.4, 45.3, 45.65, 46.0)]; [put(fx, a, thud(54, .4, .07), g) for q, g in ((42.6, .25), (43.4, .3), (44.1, .36), (44.75, .4), (46.6, .36), (47.3, .3), (48.1, .24), (49.0, .16)) for a in (q, q + .2)]; put(fx, 43.4, flt(nz(1.2), 'bandpass', [500, 2500]) * np.hanning(int(SR * 1.2)), .035)
# days
for i in range(13): a = 49.6 + i * 3.1 / 13; put(fx, a, click(1400, .008), .5); put(fx, a, metal(420, .25, .15), .06); put(fx, a + .05, metal(700 + 90 * (i % 4), .3, .15), .04, -.4)
put(fx, 52.7, thud(50, 1.2, .3), .8)
# out: the lid, the dead wind, footsteps in ash
put(fx, 53.4, groan(1.0, 62), .34); put(fx, 54.28, metal(84, 2.4, 1.1), .4); bed(53.5, 65, [120, 480], .11, .8, .1, .7); bed(53.8, 65, [700, 1800], .018, 1, .1, .9); [put(fx, 56.05 + i * .604, step(1.6), .30, .25 * (-1) ** i) for i in range(6)]; [put(fx, 56.12 + i * .604, flt(nz(.2), 'highpass', 2500) * env(.2, .02, .04), .05) for i in range(6)]
[put(fx, a, knock(1, 0), .95) for a in (60.75, 61.1, 61.45)]; [put(fx, a, thud(54, .4, .07), .34) for q in (62.0, 62.75) for a in (q, q + .2)]; put(fx, 64.38, click(1700, .01), .7); put(fx, 64.38, thud(40, .6, .16), .9)
# score
t = np.arange(N) / SR
def pad(a, b, notes, g, cut=700, fi=.6, fo=.5):
    i, j = int(a * SR), min(N, int(b * SR)); u = t[i:j]; e = np.clip((u - a) / fi, 0, 1) * np.clip((b - u) / fo, 0, 1); L = np.zeros((j - i, 2))
    for k, f in enumerate(notes):
        for c in (0, 1):
            for det in (-.4, .3): f_ = f + det + (c - .5) * .3; L[:, c] += (2 * ((f_ * u + rg.random()) % 1) - 1) * (.6 if k else 1)
    mus[i:j] += np.stack([flt(L[:, c], 'lowpass', cut, 3) for c in (0, 1)], 1) * (e * g)[:, None]
pad(0, 5.3, (110, 164.8, 220, 277.2), .030, 1000); pad(5.25, 9.3, (55, 58.27, 116.5), .060, 420, .1); pad(9.2, 13.1, (55, 82.4, 87.3), .06, 520, .1); pad(13.0, 15.1, (51.9, 77.8, 110, 116.5), .06, 900, .8, .05); pad(15, 17.8, (55, 82.4, 130.8), .06, 900, .1); pad(17.7, 21.6, (58.27, 87.3, 138.6, 174.6), .062, 1300, .2, .02)
pad(22.4, 24.9, (41.2, 61.7), .06, 260, 1.4, .05); pad(31, 38.6, (55, 82.4, 98), .035, 380); pad(40.9, 46.4, (55, 58.27, 110), .055, 420, 2); pad(46.3, 49.7, (49, 73.4, 77.8), .045, 360); pad(49.6, 53.4, (55, 82.4, 116.5, 130.8), .05, 800, .8); pad(53.6, 60.2, (55, 82.4, 130.8, 196), .042, 900, 1.4, .8); pad(61.6, 64.4, (51.9, 55, 110), .055, 420, 1.2, .03)
q = 5.75
while q < 21.5: put(mus, q, thud(50, .3, .06), .34); put(mus, q, click(3000, .003), .10, .3); q += .5 if q < 13 else (.4 if q < 17.7 else .3)
[put(mus, 56.2 + i * 1.2, sum(np.sin(TAU * f * m * T(2.4)) * np.exp(-T(2.4) / (.9 / m)) / m for m in (1, 2.01, 3.02)), .035, .3 * (-1) ** i) for i, f in enumerate((523.3, 493.9, 392, 370))]
# voices: name, start, level, treatment
W = []; words = {'no': 'No... no, no, no.', 'comeon': 'Come on... COME ON!', 'wait': 'WAIT! Please! WAIT FOR ME!', 'radio': 'This is an emergency broadcast. Stay inside. Do not open any door for 24 hours.', 'letmein': "Please! I know you're in there! Let me in!", 'dontme': "Don't open it... Don't open it.", 'donther': "Don't open it."}
tm = {'comeon': [(0, .4), (.4, .78), (1.56, 1.68), (1.68, 2.12)], 'donther': [(0, .58), (.58, 1.04), (1.04, 1.38)], 'dontme': [(0, .46), (.46, .7), (.7, 1.06), (1.68, 2.), (2., 2.3), (2.3, 2.62)], 'letmein': [(0, .54), (.94, 1.12), (1.12, 1.38), (1.38, 1.7), (1.7, 1.84), (1.84, 2.1), (2.48, 2.6), (2.6, 2.8), (2.8, 3.14)], 'no': [(0, .44), (.94, 1.18), (1.22, 1.32), (1.32, 1.52)], 'radio': [(0, .34), (.34, .6), (.6, .74), (.74, 1.2), (1.2, 1.84), (2.62, 2.72), (2.72, 3.18), (3.78, 3.86), (3.86, 4.18), (4.18, 4.52), (4.52, 4.9), (4.9, 5.24), (5.24, 5.74), (5.74, 6.26), (6.26, 6.7)], 'wait': [(0, .44), (.84, 1.26), (1.76, 1.88), (1.88, 2.12), (2.12, 2.44)]}
def rd(n): return np.frombuffer(sp.run(['ffmpeg', '-v', 'error', '-i', f'assets/voice/{n}.mp3', '-af', 'highpass=f=80,acompressor=threshold=-22dB:ratio=3:attack=5:release=100', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float)
def nr(x, r): return x * r / np.sqrt(np.mean(x[np.abs(x) > .02 * np.abs(x).max()] ** 2))
def wide(x, d, g, lp=3500): m = np.zeros((len(x) + int(SR * d), 2)); m[:len(x)] = x[:, None]; return verb(m, d, g, lp)
def say(n, at, r, f, room=None, pan=0):
    x = nr(f(rd(n)), r); y = wide(x, *room) if room else np.repeat(x[:, None], 2, 1); i = int(at * SR); y = y[:N - i]; vox[i:i + len(y)] += y * np.array([1 - max(0, pan), 1 + min(0, pan)]); ws = words[n].split(); assert len(ws) == len(tm[n]), n; W.extend([w, round(at + a, 3), round(at + b, 3)] for w, (a, b) in zip(ws, tm[n]))
say('no', 7.35, .11, lambda x: x); say('comeon', 9.95, .12, lambda x: x); say('wait', 18.0, .10, lambda x: flt(x, 'highpass', 260), (.9, .5)); say('radio', 31.3, .105, lambda x: np.tanh(flt(flt(x, 'highpass', 420, 3), 'lowpass', 2900, 3) * 7) / 3, (.5, .25), .2)
say('letmein', 40.95, .055, lambda x: flt(x, 'lowpass', 1500) + .22 * x, (1.0, .7, 1800)); say('dontme', 46.5, .10, lambda x: x); say('donther', 63.0, .115, lambda x: flt(x, 'highpass', 180), (.7, .35))
json.dump(W, open('build/words.json', 'w'))
e = np.sqrt(np.maximum(1e-12, flt((vox ** 2).mean(1), 'lowpass', 4, 1))); k = np.clip(e / .05, 0, 1); fx = verb(fx, 1.2, .22); mus = verb(mus, 1.8, .3); mix = vox + fx * (.62 * (1 - .5 * k))[:, None] + .72 * mus * (1 - .5 * k)[:, None]; mix[-int(.05 * SR):] *= np.linspace(1, 0, int(.05 * SR))[:, None]
def lufs(x): sp.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', 'build/mix.wav'], input=x.astype(np.float32).tobytes()); r = sp.run(['ffmpeg', '-hide_banner', '-i', 'build/mix.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; return float(re.findall(r'I:\s+(-?[\d.]+)', r)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+)', r)[-1])
# cold open: 1.25 s of the blast and the scream first, then a hard cut to the quiet field
CO = 1.25; nc = int(CO * SR); pre = mix[int(28.2 * SR):int(28.2 * SR) + nc].copy(); w_ = vox[int(18.0 * SR):int(18.0 * SR) + nc]; pre = pre * (.8 * (1 - .4 * np.clip(np.arange(nc) / SR / .1, 0, 1)))[:, None]; pre[:len(w_)] += 1.5 * w_; pre[-int(.05 * SR):] *= np.linspace(1, 0, int(.05 * SR))[:, None]; mix = np.concatenate([pre, mix])
lim = lambda x: np.where(np.abs(x) > .42, np.sign(x) * (.42 + .24 * np.tanh((np.abs(x) - .42) / .24)), x); g = 1
for _ in range(3): I, P = lufs(lim(mix * g)); print('LUFS', I, 'peak', P); g *= 10 ** ((-14.4 - I) / 20)
rms = lambda x, a, b: round(20 * np.log10(np.sqrt(np.mean(x[int(a * SR):int(b * SR)] ** 2)) + 1e-9), 1)
for n, a, b in (('birds', 0, 5), ('no', 7.35, 9), ('comeon', 9.95, 12), ('sky', 13.1, 15), ('wait', 18, 20.4), ('white', 22, 24.6), ('count', 25, 28), ('BLAST', 28.2, 30), ('radio', 31.3, 38), ('letmein', 41, 44), ('dontme', 46.5, 49), ('days', 49.6, 53), ('ash', 54, 60), ('her', 63, 64.4)): print(f'{n:8} voice {rms(vox, a, b):6} fx {rms(fx * .62, a, b):6} music {rms(mus, a, b):6}')
