import json, re
W = json.load(open('vo/whisper.json'))
AT = {'c2': 9.3, 'c3': 23.6, 'c4': 35.0, 'c5': 49.8, 'c6': 66.2}
RED = {'DREAMS', 'LOUD', 'FAR', 'QUIET', 'CLOSE', 'HOLDING', 'BACK', 'WHISTLE', 'OVER', 'GLOVE', 'WAKE', 'SPARKS', 'FLINCH', 'ROPE', 'BONES', 'MISTAKE', 'MAN', 'GRAB', 'SACK', 'LEAVING', 'SAVED', 'AGAIN', 'NAME', 'WAIT'}
txt = []
for c, at in AT.items():
    for w, s, e in W[c]:
        core = re.sub(r"[^\wÓÉ']", '', w.upper()); core = {'SILBONNE': 'SILBÓN', 'SILBON': 'SILBÓN', 'ELSIE': 'EL', 'BORNE': 'SILBÓN', 'LC': 'EL SILBÓN', "SILBON'S": "SILBÓN'S", 'SAVIOR': 'SAVIOUR'}.get(core, core); (not core.isdigit()) and txt.append([core, at + s, at + e, re.sub(r"[\w'ó]", '', w)])
out = []; i = 0
while i < len(txt):
    grp = [txt[i]]
    if not txt[i][3] and i + 1 < len(txt) and len(txt[i][0]) + len(txt[i + 1][0]) <= 13 and txt[i + 1][1] - txt[i][2] < 0.25: grp.append(txt[i + 1])
    i += len(grp)
    text = ' '.join(g[0] for g in grp) + ('?' if '?' in grp[-1][3] else '')
    out.append([round(grp[0][1], 3), round(grp[-1][2], 3), text, [g[0] in RED for g in grp]])
for k in range(len(out) - 1): out[k][1] = round(max(min(max(out[k][1], out[k][0] + 0.3), out[k + 1][0] - 0.02), out[k][0] + 0.1), 3)
json.dump(out, open('caps.json', 'w')); print(' | '.join(f'{a:.1f} {t}' for a, b, t, r in out))
