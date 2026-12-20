import json, re
from timeline import seg_words
W = json.load(open('vo/whisper.json'))
RED = {'MONSTER', 'RULE', 'LOOK', 'LOOKS', 'ASLEEP', 'COFFEES', 'LAKE', 'SWIM', 'FEAR', 'LAUGHS', 'PHONE', 'ANSWERS', 'PRETTY?', 'PRETTY', 'AVERAGE', 'CONFUSED', 'DOLL', 'NAME', 'QUIET',
       'THREE', 'DARE', 'HOUSE', 'SNACKS', 'BACK', 'AROUND', 'CLOSE', 'RUNS', 'YAWNS', 'SURVIVE?', 'SURVIVE', 'SUNRISE', 'SLENDER', 'MAN', 'FREDDY', 'JASON', 'PENNYWISE', 'GHOSTFACE',
       'SLIT-MOUTHED', 'WOMAN', 'CHUCKY', 'SIREN', 'HEAD', 'BLOODY', 'MARY', 'LEATHERFACE', 'MICHAEL', 'MYERS', 'EL', 'SILBÓN', 'SLENDERMAN'}
FIX = {'SLENDERMAN': 'SLENDER MAN', 'LC': 'EL SILBÓN', 'YOUR': None, '20': 'TWENTY', 'SLITMOUTHED': 'SLIT-MOUTHED'}
txt = []
segs, _ = seg_words()
for (n, t0, v1, L, c, a, b) in segs:
    for w, s, e in L:
        if w.startswith('-') and not re.sub(r'[^a-zA-Z]', '', w): continue
        if w.startswith('-') and txt: txt[-1][0] += re.sub(r"[^\wÓÉ'-]", '', w.upper()); txt[-1][2] = e; continue
        core = re.sub(r"[^\wÓÉ'-]", '', w.upper())
        if core == 'YOUR' and n == 'JUN': core = "YOU'RE"
        core = FIX.get(core, core) if core != "YOU'RE" else core
        if core is None: core = 'YOUR'
        if not re.sub(r'[-0-9]', '', core): continue
        txt.append([core, s, e, re.sub(r"[\w'ó-]", '', w)])
out = []; i = 0
while i < len(txt):
    grp = [txt[i]]
    if not txt[i][3] and i + 1 < len(txt) and len(txt[i][0]) + len(txt[i + 1][0]) <= 13 and txt[i + 1][1] - txt[i][2] < 0.25: grp.append(txt[i + 1])
    i += len(grp)
    text = ' '.join(g[0] for g in grp) + ('?' if '?' in grp[-1][3] else '')
    out.append([round(grp[0][1], 3), round(grp[-1][2], 3), text, [any(p in RED for p in g[0].split()) for g in grp]])
for k in range(len(out) - 1): out[k][1] = round(max(min(max(out[k][1], out[k][0] + 0.3), out[k + 1][0] - 0.02), out[k][0] + 0.1), 3)
json.dump(out, open('caps.json', 'w')); print(' | '.join(f'{a:.1f} {t}' for a, b, t, r in out))
