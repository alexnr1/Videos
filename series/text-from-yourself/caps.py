import json, re
W = json.load(open('vo/words.json'))
RED = {'LIGHT', 'WARDROBE', 'AWAKE', 'OPEN', 'INCH', 'TOMORROW', 'READ', 'EMPTY', 'BLINKS', 'SCREEN', '9%', 'BATHROOM', 'ELEVEN', 'SIXTH', 'POLICE', 'NINE',
       'ANOTHER', 'REAL', 'BROKEN', 'RUN', 'TWO', 'TYPES', 'LISTEN', 'TAP', 'OUTSIDE', 'SCRAPE', 'COIN', 'TURNING', 'FOUR', 'THREE', 'WINDOW', 'SWINGS',
       'TALL', 'IPAD', 'HIM', 'SMILES', 'FOUND', 'GONE', 'WEEKS', 'SLEEPING', 'TURN', 'YESTERDAY', '3:07 AM', '3:06 AM', 'DELIVERED', 'OWN', 'RULE 1', 'RULE 2', 'HOUSE', 'SECOND'}
txt = []; i = 0
while i < len(W):
    w, s, e = W[i]; u = w.upper()
    if u == '307' or u == '306':   # "307 a .m." / "306 AM."
        j = i + 1
        while j < len(W) and W[j][0].upper().strip('.') in ('A', 'M', 'AM', '.M'): j += 1
        txt.append([('3:07 AM' if u == '307' else '3:06 AM'), s, W[j - 1][2], '.']); i = j; continue
    if u == 'RULE' and i + 1 < len(W):
        txt.append(['RULE ' + W[i + 1][0].strip('.'), s, W[i + 1][2], '.']); i += 2; continue
    core = re.sub(r"[^\w%']", '', u); core = {'IPAD': 'IPAD'}.get(core, core)
    if core: txt.append([core, s, e, re.sub(r"[\w'%]", '', w)])
    i += 1
txt[0][1] = 0.3
out = []; i = 0
while i < len(txt):
    grp = [txt[i]]
    if not txt[i][3] and i + 1 < len(txt) and len(txt[i][0]) + len(txt[i + 1][0]) <= 12 and txt[i + 1][1] - txt[i][2] < 0.3: grp.append(txt[i + 1])
    i += len(grp)
    text = ' '.join(g[0] for g in grp) + ('?' if '?' in grp[-1][3] else '')
    red = [g[0] in RED for g in grp]
    if text.startswith(('3:0', 'RULE')): red = [True]
    out.append([round(grp[0][1], 3), round(grp[-1][2], 3), text, red])
FIX = {'SKIP THE': 53.45, 'SIXTH BOARD': 54.0, 'FOUR': 55.3, 'STAY': 81.72, 'THE NEXT': 158.0, 'NIGHT': 158.4}
for o in out:
    if o[2] in FIX and (o[2] != 'STAY' or 80 < o[0] < 82) and (o[2] != 'FOUR' or o[0] < 60): o[0] = FIX[o[2]]; o[1] = max(o[1], o[0] + 0.3)
for k in range(len(out) - 1): out[k][1] = round(max(min(max(out[k][1], out[k][0] + 0.3), out[k + 1][0] - 0.02), out[k][0] + 0.1), 3)
json.dump(out, open('caps.json', 'w')); print(len(out), ' | '.join(f'{a:.1f} {t}' for a, b, t, r in out))
