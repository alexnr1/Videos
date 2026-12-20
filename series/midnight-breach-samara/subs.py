import json
C = json.load(open('caps.json')); L = []; cur = None
for a, b, t, r in C:
    t = t.capitalize() if False else t
    if cur and a - cur[1] < 0.5 and len(cur[2]) + len(t) < 34: cur[1] = b; cur[2] += ' ' + t
    else:
        if cur: L.append(cur)
        cur = [a, b, t]
L.append(cur)
f = lambda s, sep: f"{int(s // 3600):02d}:{int(s % 3600 // 60):02d}:{int(s % 60):02d}{sep}{int(round(s % 1 * 1000)) % 1000:03d}"
open('out/s.srt', 'w').write(''.join(f"{i + 1}\n{f(a, ',')} --> {f(b, ',')}\n{t}\n\n" for i, (a, b, t) in enumerate(L)))
open('out/s.vtt', 'w').write('WEBVTT\n\n' + ''.join(f"{f(a, '.')} --> {f(b, '.')}\n{t}\n\n" for a, b, t in L))
print(len(L)); print(open('out/s.srt').read()[:300])
