"""All sound in code: build/voice.wav + synthesised effects and score -> build/mix.wav (48 kHz stereo). Times match scenes.py."""
import numpy as np, subprocess as sp, os, re
from scipy.signal import butter, sosfilt, fftconvolve
os.chdir(os.path.dirname(os.path.abspath(__file__))); SR, END = 48000, 36.2; N = int(SR * END); rg = np.random.default_rng(3); T = lambda d: np.arange(int(SR * d)) / SR
def flt(x, kind, f, o=2): return sosfilt(butter(o, f, kind, fs=SR, output='sos'), x)
def env(d, a, r): t = T(d); return np.clip(t / a, 0, 1) * np.exp(-np.maximum(0, t - a) / r)
nz = lambda d: rg.standard_normal(int(SR * d)); fx, mus = np.zeros((N, 2)), np.zeros((N, 2))
def put(bus, t, x, g=1, pan=0):
    i = int(t * SR); x = x[:max(0, N - i)]; bus[i:i + len(x)] += (x * g)[:, None] * np.array([np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)]) * 1.414
def ting(f=2100, d=1.2, k=1): t = T(d); return sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / (r * k)) for m, a, r in ((1, .5, .30), (1.52, .3, .2), (2.33, .35, .14), (3.61, .25, .08), (5.1, .2, .04)))   # small steel ball
def thud(f=90, d=.35): t = T(d); return np.sin(2 * np.pi * (f * t + f * .06 * (1 - np.exp(-t * 30)) / 1)) * np.exp(-t / .07)
def wet(d=.22): return flt(nz(d), 'bandpass', [500, 2600]) * env(d, .006, .045) + .6 * flt(nz(d), 'bandpass', [180, 600]) * env(d, .01, .06)
def whoosh(d=.6, lo=200, hi=2500): x = nz(d); t = T(d); w = np.sin(np.pi * t / d) ** 2; return (flt(x, 'lowpass', hi) - flt(x, 'lowpass', lo)) * w * .5
def boom(d=2.0, f=46): t = T(d); return np.sin(2 * np.pi * np.cumsum(f + 60 * np.exp(-t * 18)) / SR) * np.exp(-t / .55)
def beat(): x = np.zeros(int(SR * .5)); a = thud(58, .3); b = thud(70, .25); x[:len(a)] += a; i = int(.2 * SR); x[i:i + len(b)] += .6 * b; return x
def gulp(): t = T(.45); f = 190 - 90 * np.sin(np.pi * t / .45); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / .45) ** 2 * .8 + .5 * flt(nz(.45), 'bandpass', [250, 900]) * np.sin(np.pi * t / .45) ** 4
def gurgle(d): t = T(d); o = np.zeros(len(t)); return sum((lambda s, f, l: np.pad(np.sin(2 * np.pi * np.cumsum(np.linspace(f, f * rg.uniform(1.3, 2.1), int(l * SR))) / SR) * np.hanning(int(l * SR)), (int(s * SR), 0))[:len(t)] if False else np.resize(np.r_[np.zeros(int(s * SR)), np.sin(2 * np.pi * np.cumsum(np.linspace(f, f * 1.7, int(l * SR))) / SR) * np.hanning(int(l * SR)), np.zeros(len(t))], len(t)))(rg.uniform(0, d - .2), rg.uniform(90, 330), rg.uniform(.05, .16)) for _ in range(int(d * 14))) * .4
def verb(x, d=1.1, g=.25): t = T(d); ir = np.stack([flt(nz(d), 'lowpass', 3500) * np.exp(-t / (d / 5)) for _ in (0, 1)], 1); ir /= np.sqrt((ir ** 2).sum(0)); return x + g * np.stack([fftconvolve(x[:, i], ir[:, i])[:len(x)] for i in (0, 1)], 1)
# mouth
for t, g in ((.1, 1), (.44, .45), (3.44, 1), (3.78, .45)): put(fx, t, thud(110), .5 * g); put(fx, t, wet(), .32 * g); put(fx, t, ting(1900, .8, .6), .10 * g)
put(fx, 0, whoosh(.35, 300, 4000), .5); put(fx, 1.75, gulp(), .55); put(fx, 1.9, whoosh(.5, 100, 900), .5); put(fx, 3.12, whoosh(.35, 300, 4000), .4); put(fx, 3.98, gulp(), .8); put(fx, 4.05, whoosh(.7, 80, 1400), .8)
for i in range(5): put(fx, 4.3 + i * .27, wet(), .16, (-1) ** i * .4)
put(fx, 5.33, ting(2300, .9), .2); put(fx, 5.31, ting(2650, .7), .14)
# body
put(fx, 5.6, boom(), .45); put(fx, 5.55, whoosh(.8), .35); [put(fx, t, beat(), .42) for t in np.arange(6.4, 10.6, .92)]
for i in range(9): t = T(.12); put(fx, 6.9 + i * .42, np.sin(2 * np.pi * 1320 * t) * np.exp(-t / .025), .045, .3)
# folds: wet slides, a rising pull, then the snap
put(fx, 10.7, whoosh(.6, 100, 1200), .5); [put(fx, 11 + i * .37 + .1 * rg.random(), wet(.3), .13, rg.uniform(-.6, .6)) for i in range(11)]
t = T(1.9); up = np.sin(2 * np.pi * np.cumsum(70 + 230 * (t / 1.9) ** 2.2) / SR) + .5 * np.sin(2 * np.pi * np.cumsum(1.505 * (70 + 230 * (t / 1.9) ** 2.2)) / SR); put(fx, 13.28, up * (t / 1.9) ** 1.8 * (1 + .5 * np.sin(2 * np.pi * 14 * t)), .20); put(fx, 13.98, whoosh(1.2, 300, 6000)[:int(.6 * SR) * 2] * np.linspace(0, 1, int(.6 * SR) * 2) ** 2, .7)
put(fx, 15.18, ting(1500, 1.8, 1.5), .75); put(fx, 15.18, ting(2240, 1.4, 1.2), .5); put(fx, 15.18, boom(2.2, 40), .95); put(fx, 15.18, wet(.35), .6); put(fx, 15.21, flt(nz(.09), 'highpass', 1500) * env(.09, .001, .015), .7); put(fx, 16.6, wet(.4), .3); put(fx, 17.7, wet(.3), .22)
# squeeze: the heartbeat fades out as the blood stops
[put(fx, t, beat(), g) for t, g in ((18.4, .5), (19.25, .5), (20.1, .5), (20.95, .34), (21.95, .2), (23.2, .1))]; put(fx, 18.3, whoosh(.5), .3)
for i in range(16): put(fx, 21.4 + i * .24, flt(nz(.05), 'bandpass', [900, 3000]) * env(.05, .002, .01), .06 + .006 * i, rg.uniform(-.7, .7))
put(fx, 24.4, whoosh(1.6, 80, 700)[:int(.8 * SR)], .5); put(fx, 25.2, wet(.45), .9); put(fx, 25.2, boom(1.4, 44), .7); put(fx, 25.27, ting(1500, 1.4, 1.1), .5)
# stomach bug, doctors
put(fx, 25.75, gurgle(2.4), .5); [put(fx, t, thud(60, .4), .4) for t in (25.9, 26.8, 27.7)]
t = T(1.35); put(fx, 28.3, (flt(nz(1.35), 'bandpass', [300, 700]) * .4 + .25 * np.sin(2 * np.pi * np.cumsum(np.linspace(160, 240, len(t))) / SR)) * np.hanning(len(t)) ** .4, .28); put(fx, 28.26, whoosh(.5), .35)
for q in (29.51, 29.68): put(fx, q, ting(3100, .4, .5), .3); put(fx, q, flt(nz(.03), 'highpass', 2000) * env(.03, .001, .006), .4)
t = T(.85); put(fx, 29.96, np.sin(2 * np.pi * np.cumsum(90 + 60 * t) / SR) * (t / .85) * (1 + .6 * np.sin(2 * np.pi * 21 * t)), .25); put(fx, 30.8, ting(1700, 1.3, 1.1), .42); put(fx, 30.8, wet(.3), .6); put(fx, 30.8, boom(1.0, 60), .35); put(fx, 30.9, whoosh(.5), .3)
# desk: the ball drops off the cube, bounces and rolls to us
for q, g in ((32.57, .5), (32.89, .28), (33.05, .12)): put(fx, q, ting(2600, .8, .7), g * .6); put(fx, q, thud(170, .15), g)
t = T(1.75); put(fx, 32.9, flt(nz(1.75), 'bandpass', [350, 1100]) * np.sin(np.pi * np.clip(t / 1.75, 0, 1)) ** .7 * (1 + .4 * np.sin(2 * np.pi * 9 * t)), .16); put(fx, 31.6, whoosh(.5), .3); put(fx, 35.75, whoosh(.8, 100, 1200)[:int(.4 * SR)], .5)
# score: a low minor pad that follows the story, and a soft pulse
t = np.arange(N) / SR
def pad(a, b, notes, g, cut=900):
    i, j = int(a * SR), min(N, int(b * SR)); u = t[i:j]; e = np.clip((u - a) / .5, 0, 1) * np.clip((b - u) / .4, 0, 1); L = np.zeros((j - i, 2))
    for k, f in enumerate(notes):
        for c in (0, 1):
            for det in (-.35, .3): f_ = f + det + (c - .5) * .3; ph = f_ * u + rg.random(); L[:, c] += (2 * (ph % 1) - 1) * (.5 if k else 1)
    mus[i:j] += np.stack([flt(L[:, c], 'lowpass', cut, 3) for c in (0, 1)], 1) * (e * g)[:, None]
D2, F2, A2, Bb1, Eb2, G2 = 73.42, 87.31, 110, 58.27, 77.78, 98
for a in ((0, 5.6, (D2, A2, 146.8), .05), (5.6, 10.8, (Bb1, F2, 146.8, 174.6), .05, 1100), (10.8, 13.4, (G2 / 2, D2, 116.5), .055), (13.3, 15.17, (Eb2, 81.5, 155.6), .06, 1600), (16.2, 18.4, (D2 / 2, D2, 110), .06, 500), (18.3, 25.2, (D2 / 2, Eb2, A2), .06, 480), (25.7, 28.3, (Bb1, F2, 138.6), .05), (28.2, 31.6, (G2 / 2, D2, 146.8, 174.6), .055, 1300), (31.6, 36.2, (D2, A2, 146.8, 164.8), .045, 900)): pad(*a)
for q in np.r_[np.arange(.6, 5.4, .6), np.arange(10.8, 15, .5), np.arange(28.4, 31.4, .45)]: put(mus, q, thud(52, .3), .22)
box = lambda f: (lambda t: (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * 3.01 * f * t) * np.exp(-t * 9)) * np.exp(-t * 3.2))(T(1.6))   # toy music box for the desk
for i, f in enumerate((587.3, 880, 698.5, 880, 622.3, 880, 587.3)): put(mus, 31.75 + i * .56, box(f), .085, .25 * (-1) ** i)
raw = sp.run(['ffmpeg', '-v', 'error', '-i', 'build/voice.wav', '-af', 'highpass=f=75,equalizer=f=3200:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=3:attack=6:release=120:makeup=2', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout; v = np.frombuffer(raw, np.float32).astype(float); vo = np.zeros(N); vo[:min(N, len(v))] = v[:N]; vo *= .11 / np.sqrt(np.mean(vo[np.abs(vo) > .01] ** 2))
e = np.sqrt(np.maximum(1e-12, flt(vo ** 2, 'lowpass', 4, 1))); duck = 1 - .5 * np.clip(e / .06, 0, 1); mus = verb(mus, 1.6, .3); fx = verb(fx, .9, .22); mix = vo[:, None] * 1.0 + fx * (.42 * (1 - .3 * np.clip(e / .06, 0, 1)))[:, None] + mus * (.9 * duck)[:, None]; mix[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]
def lufs(x): sp.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', 'build/mix.wav'], input=x.astype(np.float32).tobytes()); r = sp.run(['ffmpeg', '-hide_banner', '-i', 'build/mix.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; return float(re.findall(r'I:\s+(-?[\d.]+)', r)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+)', r)[-1])
lim = lambda x: np.where(np.abs(x) > .38, np.sign(x) * (.38 + .2 * np.tanh((np.abs(x) - .38) / .2)), x); g = 1
for _ in range(3): I, P = lufs(lim(mix * g)); print('LUFS', I, 'peak', P); g *= 10 ** ((-14.4 - I) / 20)
rms = lambda x, a, b: round(20 * np.log10(np.sqrt(np.mean(x[int(a * SR):int(b * SR)] ** 2)) + 1e-9), 1); print('voice', rms(vo, 0, 35), 'fx', rms(fx * .42, 0, 36), 'music', rms(mus * .9, 0, 36))
