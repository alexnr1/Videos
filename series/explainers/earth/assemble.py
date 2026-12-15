# Check each narration line with faster-whisper, trim it, lay the lines out with gaps, and write vo.wav + timing.json
import json, re, sys, difflib, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
D = '/home/user/Videos/work/earth/'
SP = {l['id']: l['text'] for l in json.load(open(D + 'lines.json'))}
SCR = json.load(open(D + 'script.json'))
only = sys.argv[1:]
m = WhisperModel('base.en', device='cpu', compute_type='int8')
norm = lambda s: re.sub(r"[^a-z' ]", ' ', s.lower().replace('-', ' ')).split()
try: W = json.load(open(D + 'words.json'))
except Exception: W = {}
bad = []
for i, sc, show in SCR:
    if only and i not in only: continue
    au16 = sf.read(D + f'vo/{i}.wav', dtype='float32')[0]; au16 = au16.mean(1) if au16.ndim > 1 else au16
    from scipy.signal import resample_poly; au16 = resample_poly(au16, 2, 3).astype('float32')
    segs, _ = m.transcribe(au16, word_timestamps=True, language='en', beam_size=5)
    ws = [[w.word.strip(), w.start, w.end] for s in segs for w in s.words]
    W[i] = ws
    a, b = norm(SP[i]), norm(' '.join(w[0] for w in ws))
    miss = [x for op in difflib.SequenceMatcher(None, a, b).get_opcodes() if op[0] in ('delete', 'replace') for x in a[op[1]:op[2]]]
    if miss: bad.append((i, miss, ' '.join(b)))
json.dump(W, open(D + 'words.json', 'w'))
for x in bad: print('CHECK', x)
if only: sys.exit()
# ---- layout
SR = 24000; out = []; t = 0.5; LINES = []; CAPS = []; prev = None
for i, sc, show in SCR:
    au, sr = sf.read(D + f'vo/{i}.wav'); assert sr == SR
    if au.ndim > 1: au = au.mean(1)
    ws = W[i]; s0 = max(0, ws[0][1] - 0.08); s1 = min(len(au) / SR, ws[-1][2] + 0.25)
    gap = 0 if prev is None else (0.85 if sc != prev else 0.38)
    t += gap; out.append((t, au[int(s0 * SR):int(s1 * SR)]))
    st, en = t, t + (s1 - s0); LINES.append([i, sc, round(st, 3), round(en, 3)])
    # caption chunks: split shown text at punctuation / every ~6 words, time them by the spoken word times
    words = show.split(); chunks = []; cur = []
    for w in words:
        cur.append(w)
        if (re.search(r'[.,?!:]$', w) and len(' '.join(cur)) >= 14) or len(cur) >= 7: chunks.append(cur); cur = []
    if cur:
        if chunks and len(cur) < 2: chunks[-1] += cur
        else: chunks.append(cur)
    tot = sum(len(' '.join(c)) for c in chunks); acc = 0; n = len(ws)
    for c in chunks:
        f0, acc = acc / tot, acc + len(' '.join(c)); f1 = acc / tot
        k0, k1 = min(n - 1, int(f0 * n + 0.001)), min(n - 1, max(0, int(round(f1 * n)) - 1))
        a = st + ws[k0][1] - s0 if k0 else st; b = st + ws[k1][2] - s0 + 0.12
        CAPS.append([round(a, 3), round(b, 3), ' '.join(c)])
    t = en; prev = sc
for k in range(len(CAPS) - 1): CAPS[k][1] = min(CAPS[k][1] if CAPS[k][1] > CAPS[k + 1][0] - 0.5 else CAPS[k + 1][0], CAPS[k + 1][0])
N = int((t + 1) * SR); mix = np.zeros(N)
for st, au in out: k = int(st * SR); mix[k:k + len(au)] += au
mix /= max(1e-6, np.abs(mix).max()) / 0.9
sf.write(D + 'vo.wav', mix, SR)
END = round(t + 15.0, 2)   # about 15 s after the last line: the outro choice, then the end-screen window
def wt(lid, word, which=2):
    st = [l for l in LINES if l[0] == lid][0][2]; ws = W[lid]; s0 = max(0, ws[0][1] - 0.08)
    w = [x for x in ws if word in x[0].lower()][-1]; return round(st + w[which] - s0, 3)
EV = {'STOP': wt('h3', 'second', 2), 'BRAKE': wt('x1', 'stop', 2) + 0.15, 'FLING': wt('a1', "don't", 1)}
print(EV)
json.dump({'LINES': LINES, 'CAPS': CAPS, 'END': END, 'EV': EV}, open(D + 'timing.json', 'w'))
print('VO', round(t, 1), 's  END', END, ' caps', len(CAPS))
