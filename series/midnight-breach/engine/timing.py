#!/usr/bin/env python3
"""One source of truth for time. usage: timing.py <episode dir>   ->  build/timing.json
Reads episode.json (clips: id, text, gap, pauses) + assets/vo/words.json + cues.json, and works out: where every clip (and
every piece of a clip split by a pause) starts, absolute word times, named cues, captions, the sentence line and END.
Cue syntax: "c6", "c6.end", "c6:scrapes" (error if the word is there twice), "c6:one#2" (2nd one), "c6:4" (word index),
another cue's name, each with an optional +0.3 / -0.15."""
import json, re, sys, os
os.chdir(sys.argv[1]); os.makedirs('build', exist_ok=True)
EP = json.load(open('episode.json')); W = json.load(open('assets/vo/words.json'))
norm = lambda s: re.sub(r"[^A-Z0-9']", '', s.upper())
t, WT, PIECES, SPAN = 0.0, {}, [], {}
for c in EP['clips']:
    k = c['id']; ws = W[k]; t += c.get('gap', 0.5); start = t; shift = 0.0; cut = 0.0; out = []
    pauses = dict(c.get('pauses', {}))
    for i, (w, s, e) in enumerate(ws):
        out.append([w, round(start + shift + s, 3), round(start + shift + e, 3)])
        if w in pauses and i + 1 < len(ws):
            mid = (e + ws[i + 1][1]) / 2 if ws[i + 1][1] - e > 0.06 else ws[i + 1][1] - 0.02
            PIECES.append({'clip': k, 'ss': round(cut, 3), 'len': round(mid - cut, 3), 'at': round(start + shift + cut, 3)}); cut = mid; shift += pauses.pop(w)
    assert not pauses, f'{k}: pause word not found {pauses}'
    PIECES.append({'clip': k, 'ss': round(cut, 3), 'len': round(ws[-1][2] + 0.45 - cut, 3), 'at': round(start + shift + cut, 3)})
    WT[k] = out; t = out[-1][2]; SPAN[k] = [start, t]
END = round(t + EP.get('tail', 1.0), 3); FR = round(END * EP['fps']); END = FR / EP['fps']
# ---- cues
RAW = json.load(open('cues.json')) if os.path.exists('cues.json') else {}; CUE = {}
def res(expr, seen=()):
    m = re.fullmatch(r'\s*([A-Za-z_][\w]*)(\.end)?(?::([^#+\-\s]+)(?:#(\d+))?)?\s*((?:[+-]\s*[\d.]+\s*)*)', str(expr)); assert m, f'bad cue {expr!r}'
    n, end, word, occ, off = m.groups(); d = sum(float(x.replace(' ', '')) for x in re.findall(r'[+-]\s*[\d.]+', off))
    if n in RAW and n not in SPAN:
        assert n not in seen, f'cue loop {n}'; return res(RAW[n], seen + (n,)) + d
    assert n in SPAN, f'unknown clip/cue {n!r} in {expr!r}'
    if word is None: return SPAN[n][1 if end else 0] + d
    if word.isdigit(): return WT[n][int(word)][1] + d
    hits = [x[1] for x in WT[n] if norm(x[0]) == norm(word)]
    assert hits, f'{expr!r}: no such word'; assert occ or len(hits) == 1, f'{expr!r}: word occurs {len(hits)} times, use #1..#{len(hits)}'
    return hits[int(occ or 1) - 1] + d
for k, v in RAW.items(): CUE[k] = round(res(v), 3)
# ---- captions: 1-3 words, one orange keyword; never across a sentence, a pause or a trailing small word
KEY = set(EP.get('key', [])); SMALL = {'BY', 'IS', 'OF', 'THE', 'A', 'TO', 'AND', 'AT', 'AN', 'IT', "IT'S", 'YOUR', 'THAT', 'IN', 'ON', 'ITS', 'FOR', 'SO', 'IF', 'YOU', 'HIS'}
caps = []
for k in WT:
    T = [[(re.sub(r"[^\w']", '', w).upper() if w != 'st...' else 'ST—'), s, e, re.sub(r"[\w']", '', w)] for w, s, e in WT[k]]; i = 0
    while i < len(T):
        g = [T[i]]
        while not g[-1][3] and i + len(g) < len(T) and len(g) < 3 and sum(len(x[0]) for x in g) + len(T[i + len(g)][0]) <= 13 and T[i + len(g)][1] - g[-1][2] < 0.3: g.append(T[i + len(g)])
        while len(g) > 1 and g[-1][0] in SMALL and not g[-1][3]: g.pop()
        if len(g) == 1 and g[0][0] in SMALL and not g[0][3] and i + 1 < len(T): g.append(T[i + 1])
        i += len(g); hot = [x[0] in KEY for x in g]
        if sum(hot) > 1: j = len(hot) - 1 - hot[::-1].index(True); hot = [q == j for q in range(len(hot))]
        caps.append([g[0][1], g[-1][2], ' '.join(x[0] for x in g) + ('?' if '?' in g[-1][3] else ''), hot])
for a, b in zip(caps, caps[1:]): a[1] = round(max(min(max(a[1] + 0.4, a[0] + 0.6), b[0] - 0.02), a[0] + 0.1), 3)
# ---- the sentence line: whole phrases. Break at , ... first, then before a small word; never leave one word alone
MAXC = 38
def split(ws):
    n = len(ws); L = lambda i, j: len(' '.join(w[0] for w in ws[i:j])); best = [0] + [1e9] * n; prev = [0] * (n + 1)
    for j in range(1, n + 1):
        for i in range(j):
            if L(i, j) > MAXC and j - i > 1: continue
            c = best[i] + 30 + (90 if j - i == 1 and n > 1 else 0) + abs(L(i, j) - 26) * 0.3
            if j < n: c += 0 if re.search(r'[,;]$|\.\.\.$', ws[j - 1][0]) else (12 if norm(ws[j][0]) in SMALL and norm(ws[j - 1][0]) not in SMALL else 60)
            if c < best[j]: best[j], prev[j] = c, i
    out, j = [], n
    while j: out.append(ws[prev[j]:j]); j = prev[j]
    return out[::-1]
subs = []
for k in WT:
    cur = []
    for x in WT[k]:
        cur.append(x)
        if re.search(r'[.?!]$', x[0]) and not x[0].endswith('...') or x[0] == 'st...':
            subs += [[p[0][1], p[-1][2] + 0.45, ' '.join('st—' if w[0] == 'st...' else w[0] for w in p)] for p in split(cur)]; cur = []
    if cur: subs += [[p[0][1], p[-1][2] + 0.45, ' '.join(w[0] for w in p)] for p in split(cur)]
for a, b in zip(subs, subs[1:]): a[1] = round(min(a[1], b[0]), 3)
SZ = EP.get('size', [1080, 1920])
json.dump({'SIZE': SZ, 'NAME': f"{EP['slug']}-{'16x9' if SZ[0] > SZ[1] else '9x16'}", 'END': END, 'FRAMES': FR, 'FPS': EP['fps'], 'CUE': CUE, 'WT': WT, 'SPAN': SPAN, 'PIECES': PIECES, 'CAPS': caps, 'SUBS': subs}, open('build/timing.json', 'w'))
print(f'END {END:.2f}s  frames {FR}  captions {len(caps)}  lines {len(subs)}')
if '-v' in sys.argv:
    print(' '.join(f'{k}={v[0]:.1f}' for k, v in SPAN.items())); print(' | '.join(c[2] for c in caps)); print('\n'.join(f'{a:6.2f} {s}' for a, b, s in subs))
