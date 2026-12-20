import json, re
from timeline import seg_words
RED = {'SAM', 'GONE', 'EMPTY', 'RULES', 'NEVER', 'VOICE', 'TREES', 'SOUND', 'WATER', 'PINES', 'TALLER', 'PORCH', 'WAITING', 'INSIDE', 'COMING', 'WINDOW', 'DARK', 'THERE', 'HEARD',
       'BEHIND', 'SIRENS', 'CLOSER', 'STATIC', 'LOUD', 'ROCK', 'CANOE', 'FLASHLIGHT', 'HIGH', 'RISES', 'SHORE', 'MIDDLE', 'CROSS', 'SURVIVED', 'SCORE', 'HURRY!', 'HERE', 'QUICK!', 'ME'}
FIX = {'2AM': '2 AM', 'SCHOOL': 'SCORE', '1': 'ONE.', '2': 'TWO.', '3': 'THREE.'}
txt = []
segs, _ = seg_words()
for (n, t0, v1, L, c, a, b) in segs:
    if n.startswith('OPT'): continue        # the choice cards show these words
    for w, s, e in L:
        core = re.sub(r"[^\w'!]", '', w.upper()); core = FIX.get(core, core)
        if n in ('M1', 'M2'): core = {'HERE': 'HERE...', 'HURRY': 'HURRY!', 'KID': 'KID!', 'ME': 'ME!', 'QUICK': 'QUICK!'}.get(re.sub(r"[^A-Z]", '', core), re.sub(r"[^A-Z]", '', core))
        if core == 'MATE' and txt and txt[-1][0] == 'BUNK': txt[-1][0] = 'BUNKMATE'; txt[-1][2] = e; continue
        txt.append([core, s, e, re.sub(r"[\w'ó-]", '', w)])
out = []; i = 0
while i < len(txt):
    grp = [txt[i]]
    if not txt[i][3] and i + 1 < len(txt) and len(txt[i][0]) + len(txt[i + 1][0]) <= 13 and txt[i + 1][1] - txt[i][2] < 0.25: grp.append(txt[i + 1])
    i += len(grp)
    text = ' '.join(g[0] for g in grp) + ('?' if '?' in grp[-1][3] else '')
    out.append([round(grp[0][1], 3), round(grp[-1][2], 3), text, [any(p.strip('.!?') in RED or p in RED for p in g[0].split()) for g in grp]])
for k in range(len(out) - 1): out[k][1] = round(max(min(max(out[k][1], out[k][0] + 0.3), out[k + 1][0] - 0.02), out[k][0] + 0.1), 3)
json.dump(out, open('caps.json', 'w')); print(' | '.join(f'{a:.1f} {t}' for a, b, t, r in out))
