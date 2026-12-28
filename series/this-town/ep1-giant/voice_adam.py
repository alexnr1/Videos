"""voice-adam-1/2.mp3 -> build/voice.wav on the timing of a finished picture (each phrase starts where the old one did), then the
caption words in timing.json are moved to the new voice. The picture's shots stay as they are. usage: cb/bin/python voice_adam.py"""
import json, re, numpy as np, soundfile as sf, subprocess as sp, librosa, os; from faster_whisper import WhisperModel
SR, K = 48000, 1.2   # K = sped up like a tape, so higher too
T = json.load(open('timing-picture.json' if os.path.exists('timing-picture.json') else 'timing.json')); json.dump(T, open('timing-picture.json', 'w'), indent=0); W = T['words']; M = WhisperModel('small.en', device='cpu', compute_type='int8')
cl = lambda w: re.sub(r"[^a-z0-9]", '', w.lower()); al = {'11': 'eleven', '30': 'thirty', 'mom': 'mum', '9': 'nine'}
def words(x): return [(cl(w.word), w.start, w.end) for s in M.transcribe(librosa.resample(x, orig_sr=SR, target_sr=16000), word_timestamps=True)[0] for w in s.words]
def same(A, B): bad = [(a, b) for a, b in zip(A, B) if cl(a) != al.get(b, b)]; assert len(A) == len(B) and not bad, (len(A), len(B), bad)
A, src = [], []
for f in ('voice-adam-1.mp3', 'voice-adam-2.mp3'):
    y, _ = librosa.load(f, sr=SR); e = np.convolve(librosa.feature.rms(y=y, frame_length=960, hop_length=480)[0], np.ones(3) / 3, 'same'); src.append((y / np.sqrt(np.mean(y[np.abs(y) > .02] ** 2)) * .12, e)); A += [(w, a, b, len(src) - 1) for w, a, b in words(y)]
same([w for w, _, _ in W], [a[0] for a in A])
P, i = [], 0
for j, (w, _, _) in enumerate(W):
    if w[-1] in '.,?!': P.append((i, j)); i = j + 1
o = np.zeros(int(T['end'] * SR)); cut = {}
def quiet(k):   # the stillest moment between word k-1 and word k
    y, e = src[A[k][3]]; a, b = A[k - 1][2] - .10, A[k][1] + .10; a, b = min(a, b - .12), b; n = np.arange(int(max(0, a) * 100), int(b * 100)); return n[np.argmin(e[n])] / 100
for i, j in P:
    y, e = src[A[i][3]]; first, last = i == 0 or A[i - 1][3] != A[i][3], j == len(A) - 1 or A[j + 1][3] != A[j][3]; a = 0 if first else quiet(i); b = len(y) / SR if last else quiet(j + 1)
    k = np.flatnonzero(e[int(a * 100):int(b * 100)] > .035 * e.max()) + int(a * 100); s = y[int(max(0, k[0] / 100 - .03) * SR):int(min(b + .02, k[-1] / 100 + .07) * SR)]
    t0 = W[i][1]; nx = W[j + 1][1] if j + 1 < len(W) else T['end']; room = min(nx - t0 - .06, W[j][2] - t0 + .12); te = float(np.clip(len(s) / SR / K / room, .90, 1.5)); sf.write('build/s.wav', s, SR)
    sp.run(['ffmpeg', '-v', 'error', '-y', '-i', 'build/s.wav', '-af', f'asetrate={int(SR * K)},aresample={SR},rubberband=tempo={te}:formant=preserved:pitchq=quality', 'build/s2.wav'], check=True)
    z, _ = librosa.load('build/s2.wav', sr=SR); f = min(200, len(z) // 4); z[:f] *= np.linspace(0, 1, f); z[-f:] *= np.linspace(1, 0, f); n = int(t0 * SR); z = z[:len(o) - n]; o[n:n + len(z)] += z; over = t0 + len(z) / SR - nx
    print(f"{t0:6.2f} x{te:.2f} {'OVER ' + str(round(over, 2)) if over > 0 else ''} {' '.join(w[0] for w in W[i:j + 1])}")
o = o / np.abs(o).max() * .9; sf.write('build/voice.wav', (o * 32767).astype(np.int16), SR); os.remove('build/s.wav'); os.remove('build/s2.wav')
N = words(o.astype(np.float32)); same([w for w, _, _ in W], [n[0] for n in N]); starts = {i for i, _ in P}; NW = []
for k, (w, a, b) in enumerate(W): s = a if k in starts else round(max(N[k][1], NW[-1][1] + .08), 3); NW.append([w, s, round(max(N[k][2], s + .08), 3)])
D = sorted(((round(n[1] - w[1], 2), w[0], w[1]) for n, w in zip(NW, W)), key=lambda x: -abs(x[0])); print('words moved most:', D[:6]); T['words'] = NW; json.dump(T, open('timing.json', 'w'), indent=0); print('all', len(NW), 'words right')
