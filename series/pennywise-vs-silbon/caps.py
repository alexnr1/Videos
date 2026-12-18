import json, re
W = json.load(open('vo/words.json'))
AT = {'c2': 9.4, 'c3': 22.0, 'c4': 34.4, 'c5': 55.4}
RED = {'QUIET', 'BEHIND', 'FEAR', 'SPIDER', 'DARK', 'WHIP', 'CHILI', 'PEPPER', 'DOGS', 'DOG', 'RUNS', 'RED', 'BALLOON', 'LOUDEST', 'WINS', 'CLOSER'}
txt = []
for c, at in AT.items():
    for w, s, e in W[c]:
        core = re.sub(r"[^\wÓÉ']", '', w.upper()); txt.append([core, at + s, at + e, re.sub(r"[\w'ó]", '', w)])
out = []; i = 0
while i < len(txt):
    grp = [txt[i]]
    if not txt[i][3] and i + 1 < len(txt) and len(txt[i][0]) + len(txt[i + 1][0]) <= 13 and txt[i + 1][1] - txt[i][2] < 0.25: grp.append(txt[i + 1])
    i += len(grp)
    text = ' '.join(g[0] for g in grp) + ('?' if '?' in grp[-1][3] else '')
    out.append([round(grp[0][1], 3), round(grp[-1][2], 3), text, [g[0] in RED for g in grp]])
for k in range(len(out) - 1): out[k][1] = round(max(min(max(out[k][1], out[k][0] + 0.3), out[k + 1][0] - 0.02), out[k][0] + 0.1), 3)
json.dump(out, open('caps.json', 'w')); print(' | '.join(f'{a:.1f} {t}' for a, b, t, r in out))
