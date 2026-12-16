# Slow each line slightly (atempo), check it word by word with faster-whisper, lay lines out with calm gaps, write vo.wav + timing.json
import json, re, sys, os, subprocess, difflib, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
D = '/home/user/Videos/work/pompeii/'; TEMPO = '0.92'
SP = {l['id']: l['text'] for l in json.load(open(D + 'lines.json'))}
SCR = json.load(open(D + 'script.json')); only = sys.argv[1:]; LAY = only == ['layout']
if LAY: only = ['__none__']
os.makedirs(D + 'vos', exist_ok=True)
for i, sc, show in SCR:
    if only and i not in only: continue
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', D + f'vo/{i}.wav', '-af', f'atempo={TEMPO}', '-ar', '24000', '-ac', '1', D + f'vos/{i}.wav'], check=True)
m = WhisperModel('base.en', device='cpu', compute_type='int8')
norm = lambda s: re.sub(r"[^a-z' ]", ' ', s.lower().replace('-', ' ')).split()
try: W = json.load(open(D + 'words.json'))
except Exception: W = {}
bad = []
for i, sc, show in SCR:
    if only and i not in only: continue
    au = sf.read(D + f'vos/{i}.wav', dtype='float32')[0]; au = au.mean(1) if au.ndim > 1 else au
    segs, _ = m.transcribe(resample_poly(au, 2, 3).astype('float32'), word_timestamps=True, language='en', beam_size=5)
    ws = [[w.word.strip(), w.start, w.end] for s in segs for w in s.words]; W[i] = ws
    a, b = norm(SP[i]), norm(' '.join(w[0] for w in ws))
    miss = [x for op in difflib.SequenceMatcher(None, a, b).get_opcodes() if op[0] in ('delete', 'replace') for x in a[op[1]:op[2]]]
    extra = [x for op in difflib.SequenceMatcher(None, a, b).get_opcodes() if op[0] in ('insert', 'replace') for x in b[op[3]:op[4]]]
    if miss or extra: bad.append((i, miss, extra))
json.dump(W, open(D + 'words.json', 'w'))
for x in bad: print('CHECK', x)
if only and not LAY: sys.exit()
SR = 24000; out = []; t = 3.0; LINES = []; prev = None
for i, sc, show in SCR:
    au, sr = sf.read(D + f'vos/{i}.wav'); assert sr == SR
    ws = W[i]; s0 = max(0, ws[0][1] - 0.1); s1 = min(len(au) / SR, ws[-1][2] + 0.35)
    gap = 0 if prev is None else (2.6 if sc != prev else 1.15)
    if i == 'm1': gap = 3.4
    t += gap; seg = au[int(s0 * SR):int(s1 * SR)].copy(); f = int(0.02 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    out.append((t, seg)); LINES.append([i, sc, round(t, 3), round(t + len(seg) / SR, 3)]); t += len(seg) / SR; prev = sc
N = int((t + 1) * SR); mix = np.zeros(N)
for st, au in out: k = int(st * SR); mix[k:k + len(au)] += au
mix /= max(1e-6, np.abs(mix).max()) / 0.9
sf.write(D + 'vo.wav', mix, SR)
END = round(t + 12.0, 2)
json.dump({'LINES': LINES, 'END': END, 'EV': {}}, open(D + 'timing.json', 'w'))
print('VO', round(t, 1), 's  END', END)
