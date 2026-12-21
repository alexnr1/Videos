# captions (1-3 words, one orange keyword) + a small sentence line, with absolute word times, from vo/words.json
import json, re
W = json.load(open('vo/words.json'))
AT = {'c1': 0.3, 'c2': 13.4, 'c3': 24.5, 'c4': 34.3, 'c5': 44.2, 'c6a': 56.1, 'c6b': 62.9, 'c6c': 65.1, 'c7': 68.6, 'c8': 75.4, 'c9': 87.8,
      'c10': 95.4, 'c11': 109.2, 'c12': 116.6, 't1': 120.6}
KEY = {'NIGHTMARE', 'EMPTY', 'SCP-096', 'COLD', 'RED', 'ALARM', 'OPEN', 'BURNT', 'FACE', 'PHO—', 'TORN', 'BODYCAM', 'RECORDING', 'BLACK', 'SCREEN',
       'EXIT', 'TEN', 'COUNTING', 'ONE', 'TWO', 'THREE', 'CRYING', 'STOP', 'STOPS', 'FOUR', 'FIVE', 'SIX', 'BACK', 'SEVEN', 'PALE', 'TURNED', 'AROUND',
       'EIGHT', 'NINE', 'DOOR', 'DAYLIGHT', 'MADE', 'LAST', 'FRAME', 'CORNER', 'LENS', 'STRAIGHT', 'SCREAM', 'RUNNING', 'CAMERA', 'COMMENT', 'TONIGHT', 'HALF'}
W = {c: W[c] for c in sorted(AT, key=AT.get)}
WT = {c: [[w, round(AT[c] + s, 3), round(AT[c] + e, 3)] for w, s, e in W[c]] for c in W}
json.dump(WT, open('wt.json', 'w'))
txt = [[re.sub(r"[^\w']", '', w.upper()), s, e, re.sub(r"[\w']", '', w)] for c in WT for w, s, e in WT[c]]
for x in txt:
    if x[0] == 'PHO': x[0] = 'PHO—'; x[3] = '.'
for i in range(len(txt) - 3):   # S.C.P. zero nine six -> SCP-096 ; "pho..." -> PHO—
    if [x[0] for x in txt[i:i + 4]] == ['SCP', 'ZERO', 'NINE', 'SIX']: txt[i:i + 4] = [['SCP-096', txt[i][1], txt[i + 3][2], '.']]
    
out, i = [], 0
STOP = {'BY', 'IS', 'OF', 'THE', 'A', 'TO', 'AND', 'AT', 'AN', 'IT', "IT'S", 'YOUR', 'THAT', 'IN', 'ON', 'ITS', 'FOR'}
while i < len(txt):
    grp = [txt[i]]
    while not grp[-1][3] and i + len(grp) < len(txt) and len(grp) < 3 and sum(len(g[0]) for g in grp) + len(txt[i + len(grp)][0]) <= 13 and txt[i + len(grp)][1] - grp[-1][2] < 0.3:
        grp.append(txt[i + len(grp)])
    if len(grp) > 1 and grp[-1][0] in STOP and not grp[-1][3] and i + len(grp) < len(txt): grp.pop()
    if len(grp) == 1 and grp[0][0] in STOP and not grp[0][3] and i + 1 < len(txt): grp.append(txt[i + 1])
    i += len(grp)
    red = [g[0] in KEY for g in grp]
    if sum(red) > 1: red = [False] * (len(grp) - 1 - red[::-1].index(True)) + [True] + [False] * red[::-1].index(True)
    out.append([grp[0][1], grp[-1][2], ' '.join(g[0] for g in grp) + ('?' if '?' in grp[-1][3] else ''), red])
for k in range(len(out) - 1): out[k][1] = round(max(min(max(out[k][1] + 0.4, out[k][0] + 0.6), out[k + 1][0] - 0.02), out[k][0] + 0.1), 3)
json.dump(out, open('caps.json', 'w')); print(len(out)); print(' | '.join(f'{a:.1f} {t}' for a, b, t, r in out))
# the sentence line: script sentences (split at . ? !), shown from the first word to 0.5 s after the last
S = json.load(open('script.json')); SUBS = []
for c in WT:
    base = c[:2] if c.startswith('c6') else c
    ws = WT[c]; cur = []
    def flush(cur):
        txt = lambda xs: ' '.join(x[0] for x in xs).replace('S.C.P. zero nine six', 'SCP-096').replace('pho...', 'pho—')
        chunk = []
        for x in cur:   # chunks of at most ~36 characters
            if chunk and len(txt(chunk + [x])) > 36: SUBS.append([chunk[0][1], chunk[-1][2] + 0.25, txt(chunk)]); chunk = []
            chunk.append(x)
        if chunk: SUBS.append([chunk[0][1], chunk[-1][2] + 0.5, txt(chunk)])
    for w in ws:
        cur.append(w)
        if (re.search(r'[.?!]$', w[0]) and not w[0].endswith('...') and w[0] != 'S.C.P.') or w[0] == 'pho...': flush(cur); cur = []
    if cur: flush(cur)
for k in range(len(SUBS) - 1): SUBS[k][1] = min(SUBS[k][1], SUBS[k + 1][0])
json.dump(SUBS, open('subs.json', 'w')); print(len(SUBS)); print('\n'.join(f'{a:.1f}-{b:.1f} {s}' for a, b, s in SUBS))
