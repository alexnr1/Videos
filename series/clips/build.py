"""story folder -> build/lines.json, words.json, mix.wav.   usage: cb/bin/python build.py <folder> <raw voice folder>
Trims the voice, closes long gaps, times every word (faster-whisper), makes the sound bed in code."""
import sys, os, json, re, importlib.util, numpy as np, soundfile as sf, librosa
from faster_whisper import WhisperModel
from scipy.signal import butter, sosfilt
D = os.path.abspath(sys.argv[1]); B = D + '/build'; V = sys.argv[2]; os.makedirs(B, exist_ok=True); SR = 48000
sp = importlib.util.spec_from_file_location('story', D + '/story.py'); S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
M = WhisperModel('small.en', device='cpu', compute_type='int8'); t = S.START; LN, WD, vo = {}, [], []
for L in json.load(open(D + '/lines.json')):
    a, _ = librosa.load(f"{V}/{L['id']}.wav", sr=SR); a = librosa.effects.time_stretch(a, rate=S.RATE); e = np.convolve(np.abs(a), np.ones(960) / 960, 'same'); on = np.flatnonzero(e > .012 * np.abs(a).max() / .5); a = a[max(0, on[0] - 1200):on[-1] + 4800]; e = np.convolve(np.abs(a), np.ones(960) / 960, 'same') > .012 * np.abs(a).max() / .5; keep = np.ones(len(a), bool); i = 0   # shorten silences to S.GAP
    while i < len(a):
        if e[i]: i += 1; continue
        j = i
        while j < len(a) and not e[j]: j += 1
        g = int(S.GAP * SR)
        if j - i > g and j < len(a): keep[i + g // 2:j - g // 2] = False
        i = j
    a = a[keep]; q = librosa.resample(a, orig_sr=SR, target_sr=16000); s, _ = M.transcribe(q, word_timestamps=True); W = [(w.word.strip(), w.start, w.end) for r in s for w in r.words]; print(L['id'], round(t, 2), round(len(a) / SR, 2), ' '.join(w[0] for w in W)); LN[L['id']] = [t, t + len(a) / SR]; g = []
    for k, w in enumerate(W):
        g.append(w); end = w[0][-1] in '.,?!' or len(g) == 3 or len(' '.join(x[0] for x in g)) + len(W[k + 1][0]) > 13 if k + 1 < len(W) else True
        if end: WD.append([' '.join(x[0] for x in g).strip('.,'), t + g[0][1], t + g[-1][2]]); g = []
    vo.append((t, a)); t += len(a) / SR + S.PAUSE.get(L['id'], .16)
for i, w in enumerate(WD): n = WD[i + 1][1] if i + 1 < len(WD) else w[2] + .5; w[2] = n if n - w[2] < .45 else w[2] + .15
END = t - .16 + S.TAIL; json.dump(LN, open(B + '/lines.json', 'w')); json.dump(WD, open(B + '/words.json', 'w')); print('END', round(END, 2)); N = int((END + .5) * SR); T = np.arange(N) / SR; R = np.random.default_rng(3)
bp = lambda x, lo, hi, o=2: sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
lfo = lambda f, p=0: .5 + .5 * np.sin(2 * np.pi * f * T + p); n1, n2 = R.standard_normal(N), R.standard_normal(N)
sea = bp(n1, 60, 700) * (.35 + .65 * lfo(.13) * lfo(.21, 1)) * 1.0 + bp(n2, 700, 4200) * .30 * lfo(.17, 2) ** 2
plane = sum(np.sin(2 * np.pi * 68 * h * T * (1 + 0 * h) + .35 * np.sin(2 * np.pi * 5.1 * T) + h) / h ** 1.1 for h in range(1, 9)) * (.8 + .2 * lfo(1.7)) * .10
root = 55.; pad = sum(np.sin(2 * np.pi * f * T + .4 * np.sin(2 * np.pi * .11 * T + i)) for i, f in enumerate((root, root * 1.5, root * 2, root * 2.4))) * .05; up = sum(np.sin(2 * np.pi * f * T + i) for i, f in enumerate((root * 2, root * 2.52, root * 3, root * 4, root * 5.04))) * .035
def add(x, at, s, g): i = int(at * SR); n = min(len(s), N - i); x[i:i + n] += s[:n] * g if n > 0 else 0
fx = np.zeros(N); k = np.arange(int(1.4 * SR)) / SR; boom = (np.sin(2 * np.pi * (38 * k + 34 * (1 - np.exp(-k * 14)) / 14)) * np.exp(-k * 3.6) + bp(R.standard_normal(len(k)), 50, 260) * np.exp(-k * 9) * .5); k2 = np.arange(int(.45 * SR)) / SR; who = bp(R.standard_normal(len(k2)), 500, 5000) * np.sin(np.pi * k2 / .45) ** 2 * .5; k3 = np.arange(int(.11 * SR)) / SR; tick = np.sin(2 * np.pi * 58 * k3) * np.exp(-k3 * 38); sq = bp(R.standard_normal(int(.28 * SR)), 900, 3200) * .5; bee = np.sin(2 * np.pi * 1050 * np.arange(int(.12 * SR)) / SR) * .3
for s in S.SHOTS[1:]: add(fx, s['t'] - .22, who, .12); add(fx, s['t'], boom, .55 if s.get('hit') else .16)
add(fx, 0, boom, .8); b0, b1 = S.PULSE; tt = b0
while tt < b1: add(fx, tt, tick, .5); add(fx, tt + .19, tick, .32); tt += .86
for a in S.RADIO: add(fx, a, sq, .22); add(fx, a + .30, bee, .16)
env = lambda a, b, f=.8: np.clip((T - a) / f, 0, 1) * np.clip((b - T) / f, 0, 1); rl = S.RELIEF; bed = sea * .20 + plane * .42 * env(*S.PLANE) + pad * (1 - np.clip((T - rl) / .8, 0, 1) * .8) + up * np.clip((T - rl) / 1.2, 0, 1) + fx
v = np.zeros(N); [add(v, a, x / np.abs(x).max() * .8, 1) for a, x in vo]; e = np.convolve(np.abs(v), np.ones(7200) / 7200, 'same'); duck = 1 - .45 * np.clip(e / .06, 0, 1); mix = v + bed * duck; mix *= np.clip((END - T) / .25, 0, 1); sf.write(B + '/mix.wav', np.clip(mix / np.abs(mix).max() * .9, -1, 1)[:int(END * SR)], SR)
