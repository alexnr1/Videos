import json, re
W = json.load(open('vo/whisper.json'))
AT = {'c2': 9.4, 'c3': 21.5, 'c4': 36.5, 'c5': 52.4, 'c6': 67.5}
RED = {'STORM', 'RED', 'EYES', 'EYES...', 'TAKES', 'NEVER', 'RUNS', '1577', 'BUNGAY', 'DOG', 'CHURCH', 'THUNDER', 'SLAM', 'DARK', "DON'T", 'FOOTSTEPS', 'MYERS', 'NOTHING', 'MASK', 'HOLES', 'LUNGES', 'LIGHTNING', 'SCORCH', 'BLYTHBURGH', 'TODAY', 'EITHER', 'NAME', 'SHUCK', 'RUN', 'TURNS', 'OPEN', 'BURST', 'DREAMS', 'LOUD', 'FAR', 'QUIET', 'CLOSE', 'HOLDING', 'BACK', 'WHISTLE', 'OVER', 'GLOVE', 'WAKE', 'SPARKS', 'FLINCH', 'ROPE', 'BONES', 'MISTAKE', 'MAN', 'GRAB', 'SACK', 'LEAVING', 'SAVED', 'AGAIN', 'NAME', 'WAIT'}
txt = []
for c, at in AT.items():
    for w, s, e in W[c]:
        core = re.sub(r"[^\wÓÉ']", '', w.upper()); core = {'SILBONNE': 'SILBÓN', 'SILBON': 'SILBÓN', 'ELSIE': 'EL', 'BORNE': 'SILBÓN', 'LC': 'EL SILBÓN', "SILBON'S": "SILBÓN'S", 'SAVIOR': 'SAVIOUR', 'SHOCK': 'SHUCK', 'SHUCKS': 'SHUCK', 'STAIRS': 'STARES', "MAYA'S": "MYERS'", 'BLITHEBOROUGH': 'BLYTHBURGH', 'BLYTHEBOROUGH': 'BLYTHBURGH'}.get(core, core); core and txt.append([core, at + s, at + e, re.sub(r"[\w'ó]", '', w)])
out = []; i = 0
while i < len(txt):
    grp = [txt[i]]
    if not txt[i][3] and i + 1 < len(txt) and len(txt[i][0]) + len(txt[i + 1][0]) <= 13 and txt[i + 1][1] - txt[i][2] < 0.25: grp.append(txt[i + 1])
    i += len(grp)
    text = ' '.join(g[0] for g in grp) + ('?' if '?' in grp[-1][3] else '')
    out.append([round(grp[0][1], 3), round(grp[-1][2], 3), text, [g[0] in RED for g in grp]])
for k in range(len(out) - 1): out[k][1] = round(max(min(max(out[k][1], out[k][0] + 0.3), out[k + 1][0] - 0.02), out[k][0] + 0.1), 3)
for o in out: o[2] = o[2].replace("MYERS' DOESN'T", "MYERS DOESN'T")
json.dump(out, open('caps.json', 'w')); print(' | '.join(f'{a:.1f} {t}' for a, b, t, r in out))
