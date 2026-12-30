"""work/tts/sh/*.wav (free local voices) -> the sped-up, higher "town" voice in assets/vo, and the little extra voices in assets/sfx."""
import librosa, numpy as np, soundfile as sf, subprocess as sp, os, sys
from concurrent.futures import ThreadPoolExecutor
from script import L
S = '../../../work/tts/sh/'; SR = 24000
def tight(a, keep=.30):   # shorten the pauses inside a line
    e = librosa.feature.rms(y=a, frame_length=720, hop_length=240)[0]; q = e > .022 * e.max(); out = []; i = 0; n = len(q)
    while i < n:
        j = i
        while j < n and q[j] == q[i]: j += 1
        s = a[i * 240:j * 240]; d = len(s) / SR
        if not q[i]:
            if i == 0: s = s[-int(.02 * SR):]
            elif j == n: s = s[:int(.05 * SR)]
            elif d > keep: m = int((keep + .12 * (d - keep)) * SR); s = np.r_[s[:m // 2], s[len(s) - (m - m // 2):]]
        out.append(s); i = j
    return np.concatenate(out)
UP = {'N': 1.2, 'M': 1.0, 'W': 1.02}; TP = {'N': .915, 'M': 1.04, 'W': .98}
def one(x):
    i, w = x; a, _ = librosa.load(S + i + '.wav', sr=SR); sf.write(f'build/{i}.t.wav', tight(a), SR); up, tp = UP[w], TP[w]
    f = f'asetrate={SR}*{up},aresample=48000,atempo={tp:.3f},highpass=f={60 if w == "M" else 90},equalizer=f=3200:t=q:w=1.1:g={2 if w == "W" else 3},acompressor=threshold=0.14:ratio=3:attack=5:release=90'
    if i in ('d2', 'd4', 'd3'): f += ',aecho=0.92:0.55:70|150:0.14|0.07'   # the empty theater
    r = sp.run(['ffmpeg', '-hide_banner', '-i', f'build/{i}.t.wav', '-af', f + ',volumedetect', '-f', 'null', '-'], capture_output=True, text=True).stderr; m = float(r.split('mean_volume: ')[1].split(' ')[0])
    sp.run(['ffmpeg', '-y', '-v', 'error', '-i', f'build/{i}.t.wav', '-af', f + f',volume={-21 - m}dB,alimiter=limit=0.88,aresample=44100', '-b:a', '160k', f'assets/vo/{i}.mp3'], check=True); os.remove(f'build/{i}.t.wav')
    y, _ = librosa.load(f'assets/vo/{i}.mp3', sr=24000); e = librosa.feature.rms(y=y, frame_length=1200, hop_length=800)[0]; e = np.clip((e / (np.percentile(e, 92) + 1e-6)) ** 1.2 * 1.02 - .1, 0, 1)   # mouth opening, 30 a second
    return i, len(y) / 24000, [round(float(v), 2) for v in e]
with ThreadPoolExecutor(4) as ex: R = list(ex.map(one, [(i, w) for i, g, w, t in L]))
import json; open('lips.js', 'w').write('// mouth opening per spoken line, 30 a second (made by voice.py)\nconst LIPS = ' + json.dumps({i: e for i, d, e in R}) + ';\n')
print('voice', round(sum(d for _, d, _ in R), 1), '+ gaps', round(sum(l[1] for l in L), 1))
