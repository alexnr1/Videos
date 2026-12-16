import json, re
T = json.load(open('timing.json')); W = json.load(open('words.json')); S = {r[0]: r[2] for r in json.load(open('script.json'))}
def ts(x, sep): h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60; return f"{h:02d}:{m:02d}:{int(s):02d}{sep}{int(round((s % 1) * 1000)) % 1000:03d}"
cues = []
for lid, sc, st, en in T['LINES']:
    ws = W[lid]; s0 = max(0, ws[0][1] - 0.1); words = S[lid].split(); chunks = []; cur = []
    for w in words:
        cur.append(w)
        if (re.search(r'[.,?!:;]$', w) and len(cur) >= 3) or len(cur) >= 9: chunks.append(cur); cur = []
    if cur:
        if chunks and len(cur) < 3: chunks[-1] += cur
        else: chunks.append(cur)
    n = len(ws); tot = sum(len(c) for c in chunks); acc = 0
    for c in chunks:
        k0 = min(n - 1, round(acc / tot * n)); acc += len(c); k1 = min(n - 1, max(k0, round(acc / tot * n) - 1))
        cues.append([st + ws[k0][1] - s0, st + ws[k1][2] - s0 + 0.25, ' '.join(c)])
for k in range(len(cues) - 1): cues[k][1] = min(cues[k][1], cues[k + 1][0] - 0.02)
open('fall-asleep-in-pompeii-16x9.srt', 'w').write('\n'.join(f"{i+1}\n{ts(a, ',')} --> {ts(b, ',')}\n{t}\n" for i, (a, b, t) in enumerate(cues)))
open('fall-asleep-in-pompeii-16x9.vtt', 'w').write('WEBVTT\n\n' + '\n'.join(f"{ts(a, '.')} --> {ts(b, '.')}\n{t}\n" for a, b, t in cues))
print(len(cues), 'cues')
CH = [('i1', 'The bay at night'), ('d1', 'Before sunrise'), ('h1', 'The atrium'), ('s1', 'The street'), ('b1', 'The bakery'), ('f1', 'The forum'), ('t1', 'Street food'), ('w1', 'The baths'), ('a1', 'The amphitheatre'),
      ('g1', 'The garden'), ('e1', 'Dinner'), ('n1', 'Night'), ('m1', 'Vesuvius'), ('x1', 'Rediscovered'), ('z1', 'Pompeii today')]
L = {l[0]: l[2] for l in T['LINES']}
for i, (lid, name) in enumerate(CH):
    x = 0 if i == 0 else max(0, L[lid] - 1.5); print(f"{int(x // 60)}:{int(x % 60):02d} {name}")
