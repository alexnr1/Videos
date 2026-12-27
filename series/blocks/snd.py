"""Sound helpers for the block videos: everything made in code (thuds, booms, boings, lava, blips) plus loading, mixing and mastering."""
import re, subprocess as sp, numpy as np
from scipy.signal import butter, sosfilt
SR = 48000; rg = np.random.default_rng(4); B = {}; N = 0
def start(D):
    global N; N = int(D * SR); [B.__setitem__(k, np.zeros((N + SR * 4, 2))) for k in ('music', 'fx', 'voice', 'air')]; return N
def load(p): return np.frombuffer(sp.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
def put(bus, x, t, g=1., pan=0.): a = int(t * SR); x = x[max(0, -a):]; a = max(a, 0); x = x[:max(0, len(B[bus]) - a)]; B[bus][a:a + len(x), 0] += x * g * min(1, 1 - pan); B[bus][a:a + len(x), 1] += x * g * min(1, 1 + pan)
tm = lambda d: np.arange(int(d * SR)) / SR
def flt(x, lo=None, hi=None, o=2):
    if lo: x = sosfilt(butter(o, lo, 'hp', fs=SR, output='sos'), x)
    if hi: x = sosfilt(butter(o, hi, 'lp', fs=SR, output='sos'), x)
    return x
nz = lambda d: rg.normal(size=int(d * SR)); env = lambda d, a, r: np.minimum(tm(d) / a, 1) * np.exp(-np.maximum(tm(d) - a, 0) / r); sq = lambda f, t, w=.5: np.where((f * t) % 1 < w, 1., -1.); sweep = lambda f: np.cumsum(f) / SR
def thud(s, y): d = .34; t = tm(d); x = np.sin(2 * np.pi * sweep(150 * np.exp(-t * 14) + 48)) * np.exp(-t * 13) * 1.1; tex = flt(nz(d), 1400, 7000) * np.exp(-t * 24) * .5 if y == 'snow' else flt(nz(d), 300, 3200) * np.exp(-t * 26) * .7; return (x + tex) * (.35 + .5 * s)
def boom(): d = 2.6; t = tm(d); x = np.tanh(2.2 * np.sin(2 * np.pi * sweep(95 * np.exp(-t * 3.4) + 27)) * np.exp(-t * 2.4)); return x * .9 + flt(nz(d), 60, 1400) * np.exp(-t * 3.2) * .9 + flt(nz(d), 1500, 9000) * np.exp(-t * 11) * .55 + flt(nz(d) * (rg.random(int(d * SR)) > .995), 500, 6000) * np.exp(-t * 1.6) * 2
def boing(): d = .6; t = tm(d); return np.sin(2 * np.pi * sweep(210 + 330 * t / d + 60 * np.sin(2 * np.pi * 17 * t) * np.exp(-t * 4))) * np.exp(-t * 6) * .8
def leaf(): d = .3; return flt(nz(d), 2500, 9500) * env(d, .01, .07) * .5
def crunch(): d = .28; x = flt(nz(d), 600, 5000) * env(d, .004, .05); return x * (1 + (np.sin(2 * np.pi * 70 * tm(d)) > .2)) * .7
def splash(): d = 1.7; t = tm(d); return flt(nz(d), 150, 1100) * env(d, .03, .3) * 1.1 + flt(nz(d), 3000, 11000) * env(d, .08, .55) * .42 + np.sin(2 * np.pi * sweep(180 - 90 * t / d)) * np.exp(-t * 7) * .5
def blips(fs, dl=.07, w=.25, r=.08): return np.sum([np.pad(sq(f, tm(.3), w) * np.exp(-tm(.3) / r), (int(i * dl * SR), int((len(fs) - i) * dl * SR))) for i, f in enumerate(fs)], 0) * .22
OUCH = blips([392, 311], .06, .5, .05); OUT = blips([440, 370, 294, 196], .11, .5, .10); GO = blips([523, 784], .07, .25, .07); WIN = blips([523, 659, 784, 1047, 784, 1047], .10, .25, .13)
rms = lambda x: np.sqrt((x ** 2).mean() + 1e-9)
def cuts(x, thr=.12):   # separate cries in one file
    m = np.sqrt(np.convolve(x ** 2, np.ones(2400) / 2400, 'same')) > thr * abs(x).max() * .5; i = np.flatnonzero(np.diff(np.r_[0, m.astype(int), 0])); out = []
    for a, b in zip(i[::2], i[1::2]):
        y = x[max(0, a - 300):b + 900].copy()
        if b - a > 2400 and len(y) > 1500: y[:200] *= np.linspace(0, 1, 200); y[-1200:] *= np.linspace(1, 0, 1200); out.append(y)
    return out or [x]
def finish(lufs=-14.5):
    vo = B['voice'][:N]; h = 480; e = np.sqrt((np.pad(vo.mean(1), (0, -N % h)).reshape(-1, h) ** 2).mean(1)); g = np.ones(len(e)); c = 1.
    for i in range(len(e)): tg = .42 if e[max(0, i - 2):i + 6].max() > .015 else 1.; c += (tg - c) * (.35 if tg < c else .05); g[i] = c
    g = np.repeat(g, h)[:N, None]; mix = B['music'][:N] * .55 * g + B['fx'][:N] * .75 * (g * .6 + .4) + B['air'][:N] * g + vo * 1.25; mix = np.tanh(mix * .9); mix[-2400:] *= np.linspace(1, 0, 2400)[:, None]
    sp.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', 'build/raw.wav'], input=mix.astype(np.float32).tobytes(), check=True); G = 0.
    for _ in range(4):
        sp.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/raw.wav', '-af', f'lowpass=f=16000,volume={G}dB,aresample=192000,alimiter=limit=0.66:level=false:attack=0.3:release=40,aresample=48000', '-c:a', 'pcm_s16le', 'build/mix.wav'], check=True); r = sp.run(['ffmpeg', '-hide_banner', '-i', 'build/mix.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; L, P = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+)', r)[-1]); G += (lufs - L) if abs(L - lufs) > .2 else 0
    print('loudness', L, 'peak', P)
