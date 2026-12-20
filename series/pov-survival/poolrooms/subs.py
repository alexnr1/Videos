import json
d = json.load(open('vo/whisper.json')); segs = [s.split(':') for s in open('segs.txt').read().split()]
W = []
for c, a, b, at in segs:
    a, b, at = float(a), float(b), float(at)
    for w, s, e in d[c]:
        if a - 0.01 <= s < b - 0.01:
            w = {'weighed': 'wade'}.get(w, w)
            if c == 'c11' and w.lower().strip(',.') == 'but': continue
            W.append([w, at + (s - a) / 1.05, at + (min(e, b) - a) / 1.05])
cues, cur = [], []
for i, x in enumerate(W):
    cur.append(x)
    gap = W[i + 1][1] - x[2] if i + 1 < len(W) else 9
    if x[0][-1] in '.?!' or len(cur) >= 8 or gap > 0.8: cues.append(cur); cur = []
if cur: cues.append(cur)
def ts(t, sep): h, m, s = int(t // 3600), int(t % 3600 // 60), t % 60; return f'{h:02}:{m:02}:{s:06.3f}'.replace('.', sep)
srt, vtt = [], ['WEBVTT', '']
for i, c in enumerate(cues):
    a, b = c[0][1], max(c[-1][2], c[0][1] + 0.6); t = ' '.join(x[0] for x in c)
    if i == 0 or cues[i - 1][-1][0][-1] in '.?!': t = t[0].upper() + t[1:]
    srt += [str(i + 1), f'{ts(a, ",")} --> {ts(b, ",")}', t, '']; vtt += [f'{ts(a, ".")} --> {ts(b, ".")}', t, '']
open('out/poolrooms.srt', 'w').write('\n'.join(srt)); open('out/poolrooms.vtt', 'w').write('\n'.join(vtt)); print(len(cues)); print('\n'.join(srt[:16]))
