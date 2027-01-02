"""voice clips -> start times. Writes build/vo.js (times, words, mouth movement) and assets/vo/*.wav (trimmed, level)."""
import json, os, re, numpy as np, soundfile as sf; from script import L
S = '/home/user/Videos/work/tts/fc/'; G = dict(x.split('=') for x in '''o1=.3 o2=.5 o3=.35 o5=.5 o6=.4 m1=.9 m2=.7 m3=.7 m4=.7 m5=.7 m6=.7 a1=1.0 n2=3.0 a2=.35 a3=1.3 a4=1.7 a5=2.2 a6=1.3 c2=.8 a7=.5 a8=3.3 c3=.5 a9=.5 b1=1.0 b2=.8 b3=.9 b4=1.5 b5=1.3 b6=.7 b7=1.3 b8=1.4 n3=.4 b9=.7 e1=1.0 e2=.9 e3=1.0 e4=1.0 e5=1.2 e6=1.3 k2=1.0 e7=.7 e8=1.5 e9=1.0 k3=3.0 e10=.6 e11=.6 f1=1.0 f2=.7 f3=1.3 c4=.4 f4=1.7 f5=.9 f6=1.0 f7=1.8 f8=2.8 f9=1.2 n4=.6 f10=.9 f11=2.0 f12=1.1 f13=1.1 f14=3.3 f15=1.5 g1=1.4 g2=.7 g3=.8 g4=3.2 d2=.5 g5=.4 g6=3.2 g7=.9 g8=.9 g9=2.0 g10=1.2 g11=.9 h1=1.8 h2=.9 c5=.7 h3=.7 h4=1.8 c6=.3 h5=.4 c7=.9 h6=1.1 h7=3.6 h8=1.0 h9=.5 h10=.8 h11=.9 i1=1.3 i2=.5 i3=.7 i4=.4 i5=2.4 j1=2.0 n5=.7 n6=2.6 d3=.35 j2=.9 j3=.9'''.split())
W = json.load(open('build/words.json')) if os.path.exists('build/words.json') else {}; T = .0; V = {}; miss = []
for i, w, t in L:
    f = S + i + '.wav'
    if os.path.exists(f):
        y, sr = sf.read(f); m = np.abs(y) > .012; a, b = np.where(m)[0][[0, -1]]; y = y[max(0, a - 480):b + 1400]; r = np.sqrt((y[np.abs(y) > .01] ** 2).mean()); y = np.clip(y * .11 / r, -.95, .95); y[:240] *= np.linspace(0, 1, 240); y[-900:] *= np.linspace(1, 0, 900); sf.write(f'assets/vo/{i}.wav', y, sr); d = len(y) / sr; e = [round(float(min(1, 5.5 * np.sqrt((y[k:k + 800] ** 2).mean()))), 2) for k in range(0, len(y), 800)] if w != 'N' else []
    else: d = len(t.split()) * .36 + .2; e = []; miss.append(i)
    T += float(G.get(i, .32)); V[i] = [round(T, 3), round(T + d, 3), w, t, e, W.get(i, [])]; T += d
END = T + 7.5; open('build/vo.js', 'w').write('const VO = ' + json.dumps(V) + ', END = ' + str(round(END, 2)) + ';\n'); json.dump(dict(V={k: v[:4] for k, v in V.items()}, END=END), open('build/vo.json', 'w')); print('END', round(END, 1), 'missing', miss)
