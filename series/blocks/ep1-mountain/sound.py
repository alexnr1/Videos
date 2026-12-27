"""All sound from code (music, hits, booms, lava) + one voice take + 5 small sound files -> build/final.wav. Reads build/info.json, so every sound sits on its picture."""
import json, os, re, subprocess as sp, numpy as np
from scipy.signal import butter, sosfilt
os.chdir(os.path.dirname(os.path.abspath(__file__))); I = json.load(open('build/info.json')); SR = 48000; D = I['FRAMES'] / I['FPS']; N = int(D * SR); RN = {r['k']: r for r in I['runs']}; rg = np.random.default_rng(4)
B = {k: np.zeros((N + SR * 4, 2)) for k in ('music', 'fx', 'voice', 'air')}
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
# ---- the voice: one take, cut at the pauses ----
v = load('assets/vo/vo.mp3'); e = np.sqrt(np.convolve(v ** 2, np.ones(960) / 960, 'same'))
def cut(a, b): # widen to the quietest point near each side
    f = lambda c: int((c - .05) * SR) + int(np.argmin(e[max(0, int((c - .05) * SR)):int((c + .05) * SR)])); i, j = max(0, f(a)), min(len(v), f(b)); x = v[i:j].copy(); n = 400; x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x
W = {'q': (.04, 2.02), 'pig': (2.08, 2.74), 'slime': (2.76, 3.68), 'zombie': (3.70, 4.56), 'pumpkin': (4.62, 5.56), 'chicken': (5.66, 6.41), 'skeleton': (6.46, 7.48), 'wait': (7.54, 8.18), 'count': (8.26, 9.43)}
rms = lambda x: np.sqrt((x ** 2).mean() + 1e-9); say = lambda k, t: put('voice', (lambda x: x * .16 / rms(x))(cut(*W[k])), t)
say('q', .05); [say(k, r['s'] + .04) for k, r in RN.items()]; sk = RN['skeleton']; say('wait', sk['rest'] + .28); say('count', sk['rest'] + 1.18)
# ---- effects on every event ----
fuse = flt(nz(1.7), 3500, 12000) * (.5 + .5 * rg.random(int(1.7 * SR))) * np.linspace(.12, .4, int(1.7 * SR)); put('fx', fuse, 0, .35); put('fx', boom(), 1.70, .85)
for i, u in enumerate(np.arange(.2, 1.7, .25)): put('fx', blips([880 + 60 * i], w=.5, r=.03), u, .5)
BOOM, BOING, SPL = boom(), boing(), splash()
for r in I['runs']:
    lh = -9
    for t, k, s in r['ev']:
        pan = float(rg.uniform(-.25, .25)); y = (t - r['s']) / r['len']
        if k == 'hit': put('fx', thud(min(1.3, s / 230), 'snow' if y < .3 else 'dirt'), t, .62, pan)
        elif k == 'boom': put('fx', BOOM, t, 1. if t > lh + .3 else .4); lh = t
        elif k == 'boing': put('fx', BOING, t, .75)
        elif k in ('lava', 'plop'): put('fx', SPL, t, .85 if k == 'lava' else .45, pan)
        elif k == 'cactus': put('fx', crunch(), t, .8)
        elif k.startswith('leaf'): put('fx', leaf(), t, .35, pan)
    for t, n in r['hearts']: put('fx', OUCH, t + .03, .8)
    put('fx', GO, r['s'], .7)
    if r['k'] != 'skeleton': put('fx', OUT, r['die'] + .22, 1.)
S = {k: load(f'assets/sfx/{k}.mp3') for k in ('pig', 'chicken', 'bones', 'slime', 'zombie')}; S = {k: x * .13 / rms(x[abs(x) > .02]) for k, x in S.items()}
def cuts(x, thr=.12):   # separate cries in one file
    m = np.sqrt(np.convolve(x ** 2, np.ones(2400) / 2400, 'same')) > thr * abs(x).max() * .5; i = np.flatnonzero(np.diff(np.r_[0, m.astype(int), 0])); L = [(a, b) for a, b in zip(i[::2], i[1::2]) if b - a > 2400]; return [np.r_[x[max(0, a - 300):b + 900]] * np.r_[np.linspace(0, 1, 200), np.ones(max(0, len(x[max(0, a - 300):b + 900]) - 1400)), np.linspace(1, 0, 1200)][:len(x[max(0, a - 300):b + 900])] for a, b in L if len(x[max(0, a - 300):b + 900]) > 1500] or [x]
C = {k: cuts(S[k]) for k in ('pig', 'zombie', 'slime')}; print({k: [round(len(c) / SR, 2) for c in L] for k, L in C.items()})
for k in ('pig', 'zombie'): [put('fx', C[k][i % len(C[k])][:int(1.1 * SR)], t + .05, .9) for i, (t, n) in enumerate(RN[k]['hearts'])]
r = RN['slime']; i = 0; last = -9
for t, k, s in r['ev']:
    if k in ('hit', 'boing') and t > last + .28: put('fx', C['slime'][i % len(C['slime'])][:int(.7 * SR)], t, .7); i += 1; last = t
r = RN['chicken']; x = S['chicken']; t = r['s'] + .5
while t < r['die'] - .1: n = min(len(x), int((r['die'] - t) * SR)); y = x[:n].copy(); y[-min(n, 2400):] *= np.linspace(1, 0, min(n, 2400)); put('fx', y, t, .62); t += len(x) / SR - .15
put('fx', S['bones'][:int(2.2 * SR)], sk['apart'], .95); [put('fx', S['bones'][int(a * SR):][:int(.5 * SR)] * np.linspace(1, 0, int(.5 * SR)), t, .7) for a, (t, k, s) in zip(np.arange(0, 3, .4), [q for q in sk['ev'] if q[1] == 'hit'][:7])]
for i, u in enumerate((0, .16, .29, .39, .47)): put('fx', S['bones'][int(.3 * i * SR):][:int(.16 * SR)] * np.linspace(1, 0, int(.16 * SR)), sk['rest'] - .62 + u, .8 - .1 * i)
put('fx', WIN, sk['rest'] + .02, .9)
for dl in (.15, .55, .95): d = .9; t = tm(d); put('fx', flt(nz(d), 400, 6000) * np.exp(-t * 7) * .5 + np.sin(2 * np.pi * sweep(500 + 900 * t)) * np.exp(-t * 9) * .15, sk['rest'] + dl, .35)
# ---- music: bouncy chip tune, one step higher for every mob ----
bpm = 138; q = 60 / bpm; ROOT = 45; prog = [0, 0, 5, 3, 0, 0, 7, 5]; mel = [0, 3, 7, 12, 10, 7, 3, 7, 0, 3, 5, 10, 7, 5, 3, -2]; f = lambda m: 440 * 2 ** ((m - 69) / 12); marks = [0.] + [r['s'] for r in I['runs']]; cuts_ = [(r['die'], r['s'] + r['len']) for r in I['runs'] if r['k'] != 'skeleton'] + [(1.7, 2.4), (sk['apart'], sk['rest'] + 9)]
quiet = lambda t: any(a <= t < b - .02 for a, b in cuts_)
kick = (lambda t: np.sin(2 * np.pi * sweep(120 * np.exp(-t * 26) + 46)) * np.exp(-t * 11))(tm(.3)); snare = (lambda t: flt(nz(.2), 900, 8000) * np.exp(-t * 24) * .6 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 26) * .4)(tm(.2)); hat = flt(nz(.05), 7000, 14000) * np.exp(-tm(.05) * 90)
for k, a in enumerate(marks):
    b = marks[k + 1] if k + 1 < len(marks) else D; n = int((b - a) / (q / 4)); up = [0, 0, 1, 2, 3, 5, 7][k]
    for i in range(n):
        t = a + i * q / 4
        if quiet(t): continue
        bar = prog[(i // 16) % 8]; st = i % 16; m = ROOT + up + bar; lead = 1 if i >= 32 or k > 2 else 0
        if st % 4 == 0: put('music', kick, t, .8)
        if st % 8 == 4: put('music', snare, t, .55)
        if st % 2 == 0: put('music', hat, t, .28 if st % 4 else .16, .2); T = tm(q / 2 * .92); put('music', flt(sq(f(m - 12 + (12 if st % 8 == 6 else 0)), T, .5), None, 900) * np.exp(-T * 3.5), t, .34)
        T = tm(q / 4 * .9); put('music', sq(f(m + 24 + [0, 3, 7, 12][i % 4]), T, .25) * np.exp(-T * 14), t, .075, -.35)
        if lead and st % 2 == 0: T = tm(q / 2 * .95); put('music', sq(f(m + 24 + mel[(i // 2) % 16]) * 1., T, .5) * np.exp(-T * 5) * (1 + .0 * T), t, .10, .3)
a, b = sk['apart'], sk['rest']; T = tm(b - a); put('music', flt(nz(b - a), 500, 5000) * (T / (b - a)) ** 2 * .16 + np.sin(2 * np.pi * sweep(220 + 660 * (T / (b - a)) ** 2)) * (T / (b - a)) ** 1.5 * .10, a)   # the skull's long flight
for i, u in enumerate(np.arange(0, b - a, .16)): put('music', kick, a + u, .15 + .45 * u / (b - a))
# ---- air: wind on the peak, lava rumble near the bottom ----
w = flt(nz(D), 250, 900) * .05; rum = flt(nz(D), None, 140) * .5; gw = np.zeros(N); gl = np.zeros(N)
for r in I['runs']: a, b = int(r['s'] * SR), min(N, int((r['s'] + r['len']) * SR)); u = np.linspace(0, 1, b - a); gw[a:b] = np.clip(1 - u * 2.2, 0, 1); gl[a:b] = np.clip(u * 2 - 1, 0, 1) if r['k'] != 'pig' else 0
gw[:int(2.4 * SR)] = 1; B['air'][:N] += (w * gw + rum * gl * .25)[:, None]
# ---- mix ----
vo = B['voice'][:N]; h = 480; e = np.sqrt((np.pad(vo.mean(1), (0, -N % h)).reshape(-1, h) ** 2).mean(1)); g = np.ones(len(e)); c = 1.
for i in range(len(e)): tg = .42 if e[max(0, i - 2):i + 6].max() > .015 else 1.; c += (tg - c) * (.35 if tg < c else .05); g[i] = c
g = np.repeat(g, h)[:N, None]; mix = B['music'][:N] * .55 * g + B['fx'][:N] * .75 * (g * .6 + .4) + B['air'][:N] * g + vo * 1.25; mix = np.tanh(mix * .9); mix[-2400:] *= np.linspace(1, 0, 2400)[:, None]
sp.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', 'build/raw.wav'], input=mix.astype(np.float32).tobytes(), check=True)
def master(G): sp.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/raw.wav', '-af', f'lowpass=f=16000,volume={G}dB,aresample=192000,alimiter=limit=0.66:level=false:attack=0.3:release=40,aresample=48000', '-c:a', 'pcm_s16le', 'build/mix.wav'], check=True); r = sp.run(['ffmpeg', '-hide_banner', '-i', 'build/mix.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+)', r)[-1])
G = 0.
for _ in range(4): L, P = master(G); G += (-14.5 - L) if abs(L + 14.5) > .2 else 0
print('loudness', L, 'peak', P)
