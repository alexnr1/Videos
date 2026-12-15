import json, re, sys, difflib, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
D = '/home/user/Videos/work/door1/'
LN = json.load(open(D + 'lines.json'))
GAP = {'l2': 0.3, 'd1': 0.35, 'd2': 0.3, 'd3': 0.3, 'd4': 0.3, 'c1': 0.4, 'r1': 0.35, 'r2': 0.55, 'r4': 0.55, 'r3': 0.55, 'e1': 0.6}
m = WhisperModel('base.en', device='cpu', compute_type='int8')
norm = lambda s: re.sub(r"[^a-z0-9' ]", ' ', s.lower()).split()
W = {}; SR = 24000; out = []; t = 0.35; LINES = []; WORDS = []
for l in LN:
    i = l['id']; au = sf.read(D + f'vo/{i}.wav', dtype='float32')[0]; au = au.mean(1) if au.ndim > 1 else au
    segs, _ = m.transcribe(resample_poly(au, 2, 3).astype('float32'), word_timestamps=True, language='en', beam_size=5)
    ws = [[w.word.strip(), w.start, w.end] for s in segs for w in s.words]; W[i] = ws
    a, b = norm(l['text']), norm(' '.join(w[0] for w in ws)); miss = [x for op in difflib.SequenceMatcher(None, a, b).get_opcodes() if op[0] in ('delete', 'replace') for x in a[op[1]:op[2]]]
    if miss: print('CHECK', i, miss, '|', ' '.join(w[0] for w in ws))
    s0 = max(0, ws[0][1] - 0.06); s1 = min(len(au) / SR, ws[-1][2] + 0.2)
    t += GAP.get(i, 0); out.append((t, au[int(s0 * SR):int(s1 * SR)])); st = t; t = st + s1 - s0; LINES.append([i, round(st, 3), round(t, 3)])
    cur = []
    for k, (w, a0, a1) in enumerate(ws):
        cur.append([w, st + a0 - s0, st + a1 - s0])
        if re.search(r'[.,?!]$', w) or len(cur) == 3 or k == len(ws) - 1 or (i == 'c1' and len(cur) >= 1 and k >= 1):
            WORDS.append([round(cur[0][1], 3), round(cur[-1][2] + 0.08, 3), re.sub(r'[.,!]$', '', ' '.join(x[0] for x in cur).upper())]); cur = []
for k in range(len(WORDS) - 1):
    if WORDS[k + 1][0] - WORDS[k][1] < 0.6: WORDS[k][1] = WORDS[k + 1][0]
N = int((t + 3) * SR); mix = np.zeros(N)
for st, au in out: k = int(st * SR); mix[k:k + len(au)] += au
mix /= np.abs(mix).max() / 0.9; sf.write(D + 'vo.wav', mix, SR)
END = round(t + 2.6, 2)
json.dump({'LINES': LINES, 'WORDS': WORDS, 'END': END}, open(D + 'timing.json', 'w')); json.dump(W, open(D + 'words.json', 'w'))
print('VO', round(t, 2), 'END', END); print(WORDS)
