# captions (1-3 words, one orange keyword) + absolute word times, from vo/words.json
import json, re
W = json.load(open('vo/words.json'))
AT = {'c1': 0.3, 'c2': 10.2, 'c3': 26.3, 'c4': 28.9, 'c5': 47.6, 'c6': 71.6, 'c7': 98.0}
KEY = {'NIGHTMARE', 'EMPTY', 'SAMARA', "GRANDMA'S", 'ATTIC', 'TAPE', 'LABEL', 'WATCH', 'RING', 'LADDER', 'WELL', 'BLACK', 'PHONE', 'RINGS', 'SEVEN', 'DAYS',
       'ONE', 'THREE', 'FIVE', 'SIX', 'TV', 'STATIC', 'WET', 'FOOTPRINTS', 'BLURRED', 'SLEEP', 'MIDNIGHT', 'CLIMBS', 'HAIR', 'THROUGH', 'WATER', 'MOVE', 'COLD',
       'WHITE', 'BEHIND', 'GRANDMA', 'SCARED', 'COPY', 'FIRST', 'LEFT', 'YOU', 'PAST', 'LOOK', 'SAFE', 'NOT', 'SAVE', 'COMMENT', 'YOURSELF', 'BOX', 'SCREEN', 'SOMEONE', 'TONIGHT'}
WT = {c: [[w, round(AT[c] + s, 3), round(AT[c] + e, 3)] for w, s, e in W[c]] for c in W}
json.dump(WT, open('wt.json', 'w'))
txt = [[re.sub(r"[^\w']", '', w.upper()), s, e, re.sub(r"[\w']", '', w)] for c in WT for w, s, e in WT[c]]
out, i = [], 0
while i < len(txt):
    grp = [txt[i]]
    while not grp[-1][3] and i + len(grp) < len(txt) and len(grp) < 3 and sum(len(g[0]) for g in grp) + len(txt[i + len(grp)][0]) <= 13 and txt[i + len(grp)][1] - grp[-1][2] < 0.3:
        grp.append(txt[i + len(grp)])
    STOP = {'OF', 'THE', 'A', 'TO', 'AND', 'AT', 'AN', 'IS', 'HER', 'IT', "IT'S", 'YOUR', 'THAT', 'SHE', 'IN'}
    if len(grp) > 1 and grp[-1][0] in STOP and not grp[-1][3] and i + len(grp) < len(txt): grp.pop()
    if len(grp) == 1 and grp[0][0] in STOP and not grp[0][3] and i + 1 < len(txt): grp.append(txt[i + 1])
    i += len(grp)
    red = [g[0] in KEY for g in grp]
    if sum(red) > 1: red = [False] * (len(grp) - 1 - red[::-1].index(True)) + [True] + [False] * red[::-1].index(True)   # keep only the last keyword
    out.append([grp[0][1], grp[-1][2], ' '.join(g[0] for g in grp) + ('?' if '?' in grp[-1][3] else ''), red])
for k in range(len(out) - 1): out[k][1] = round(max(min(max(out[k][1], out[k][0] + 0.35), out[k + 1][0] - 0.02), out[k][0] + 0.1), 3)
json.dump(out, open('caps.json', 'w')); print(len(out)); print(' | '.join(f'{a:.1f} {t}' for a, b, t, r in out))
