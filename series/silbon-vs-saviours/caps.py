# captions: whisper words mapped onto the episode timeline, 1-2 words per pop
import json, re
W = json.load(open('vo/words.json'))
SEG = [('c1', 0, 14.76, 0.3), ('c2', 0, 12.0, 15.8), ('c2', 12.1, 24.2, 28.5), ('c2', 24.4, 32.0, 41.3), ('c2', 32.2, 40.2, 49.6),
       ('c3', 0, 8.0, 58.3), ('c3', 8.1, 17.4, 67.0), ('c3', 17.5, 24.45, 77.0), ('c3', 24.5, 32.6, 84.6), ('c4', 0, 14.4, 94.2), ('c4', 14.5, 20.4, 109.2)]
FIX = {'SILBON': 'SILBÓN', 'SAVIORS': 'SAVIOURS', 'SAVIOR': 'SAVIOUR', 'PLANES': 'PLAINS', 'CHUCKIE': 'CHUCKY', 'SILBOND': 'SILBÓN', 'RING': 'RINGS', '8': 'EIGHT'}
RED = {'ESCAPED', 'QUIET', 'BEHIND', 'WRONG', 'GONE', 'SILENCE', 'WORST', 'NEVER', 'SLEEPS', 'POPS', 'WAITING', 'SACK', 'DROPS', 'DOG', 'BARK', 'RUNS', 'NONE', 'DARK', 'LOUD'}
words = []
for c, a, b, at in SEG:
    for w, s, e in W[c]:
        if a - 0.05 <= s < b: words.append([w, at + s - a, at + min(e, b) - a])
out = []
for w in words:
    if w[0].lower() == 'elsilbon': w[0] = 'El'; words_ins = True
txt = []
for w, s, e in words:
    if w.lower().strip('.,?') == 'elsilbon': txt += [['EL', s, (s + e) / 2, ''], ['SILBÓN', (s + e) / 2, e, '.']]; continue
    core = re.sub(r'[^\w\'ÓÉ]', '', w.upper()); punct = re.sub(r'[\w\']', '', w)
    txt.append([FIX.get(core, core), s, e, punct])
i = 0
while i < len(txt):
    grp = [txt[i]]
    if not txt[i][3] and i + 1 < len(txt) and len(txt[i][0]) + len(txt[i + 1][0]) <= 13 and txt[i + 1][1] - txt[i][2] < 0.25:
        grp.append(txt[i + 1])
    i += len(grp)
    t0, t1 = grp[0][1], grp[-1][2]
    text = ' '.join(g[0] for g in grp) + ('?' if '?' in grp[-1][3] and grp[-1][0] != 'WAY' else '')
    out.append([round(t0, 3), round(t1, 3), text, [g[0] in RED for g in grp]])
for k in range(len(out) - 1): out[k][1] = round(max(min(max(out[k][1], out[k][0] + 0.3), out[k + 1][0] - 0.02), out[k][0] + 0.1), 3)
json.dump(out, open('caps.json', 'w'))
print(len(out)); print(out[:12]); print(out[-8:])
