"""work/tts/dog/*.wav (free local voices) -> younger, faster town voice: build/voice.wav, timing.json (words, shot starts), subtitles use the same."""
import sys, os, json, re, subprocess as sp; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = ['.', '../../pov/ep20-shadows']; import librosa, numpy as np, soundfile as sf; from script import L, SHOTS, TAIL
S = '/home/user/Videos/work/tts/dog/'; SR = 24000; UP = dict(N=1.2, K=1.22, G=.97, O=.90); TP = dict(N=.95, K=.84, G=.95, O=.98)
src = open('../../pov/ep20-shadows/voice.py').read(); exec(src[src.index('def tight'):src.index('UP =')])
from faster_whisper import WhisperModel; W = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=3); os.makedirs('build', exist_ok=True); t = 0.; out = []; words = []; idx = {}
nm = lambda w: re.sub('[^a-z0-9]', '', w.lower())
for i, gap, who, text in L:
    a, _ = librosa.load(S + i + '.wav', sr=SR); sf.write('build/_t.wav', tight(a), SR); f = f'asetrate={SR}*{UP[who]},aresample=48000,atempo={TP[who]},highpass=f=90,equalizer=f=3200:t=q:w=1.1:g=3,acompressor=threshold=0.14:ratio=3:attack=5:release=90'; sp.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/_t.wav', '-af', f, '-ac', '1', 'build/_u.wav'], check=True); y, _ = sf.read('build/_u.wav'); e = np.abs(y); g = .13 / np.sqrt(np.mean(y[e > .02] ** 2)); y = np.tanh(y * g * 1.1) / 1.1
    t += gap; T = text.split(); H = [w for s in W.transcribe(librosa.resample(y.astype(np.float32), orig_sr=48000, target_sr=16000), language='en', word_timestamps=True, beam_size=3)[0] for w in s.words]; d = len(y) / 48000
    import difflib; A, B = [nm(w) for w in T], [nm(w.word) for w in H]; st = [None] * len(T); [st.__setitem__(m.a + k, H[m.b + k].start) for m in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks() for k in range(m.size)]; st[0] = 0. if st[0] is None else min(st[0], .05)
    for k in range(len(T)):
        if st[k] is None: n = next((q for q in range(k, len(T)) if st[q] is not None), None); hi = st[n] if n else d; p = k - 1; st[k] = st[p] + (hi - st[p]) / ((n or len(T)) - p)
    en = st[1:] + [d]; words += [[w, round(t + s, 3), round(t + q, 3)] for w, s, q in zip(T, st, en)]; idx[i] = (t, st, d); out.append((t, y)); print(i, round(t, 2), round(d, 2), ' '.join(w.word.strip() for w in H)); t += d
END = round(t + TAIL, 2); Y = np.zeros(int(END * 48000) + 1); [Y.__setitem__(slice(int(a * 48000), int(a * 48000) + len(y)), Y[int(a * 48000):int(a * 48000) + len(y)] + y) for a, y in out]; sf.write('build/voice.wav', Y, 48000)
sh = [[n, round(max(0, (idx[i][0] + (idx[i][1][k] if k < 99 else idx[i][2])) + dt - (.04 if k < 99 else 0)), 3)] for n, i, k, dt in SHOTS]; sh[0][1] = 0; json.dump(dict(end=END, words=words, shots=sh, lines={i: [round(v[0], 3), round(v[0] + v[2], 3)] for i, v in idx.items()}), open('timing.json', 'w'), indent=0)
for (n, a), (m, b) in zip(sh, sh[1:] + [['end', END]]): print(f'{n}:{b - a:.2f}', end='  ')
print('\nEND', END, 'wpm', round(len(words) / END * 60))
