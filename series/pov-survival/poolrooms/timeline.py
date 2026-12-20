# Poolrooms timeline: narration beats (sped up by TEMPO) + choice countdown gaps -> beats.js + segs.txt
import json, re
TEMPO = 1.05; HOOK = 1.9; COUNT = 3.4
SEGS = [  # name, clip, a, b, tail   (None clip = countdown gap)
 ('WAKE','c1',0,8.95,0.1), ('SIGN','c1',8.95,11.31,0.3), ('RULES','c2',0,11.96,0.5),
 ('HALL','c3',0,6.75,0.15), ('OPT1','c3',6.75,12.28,0.2), ('CD1',None,0,0,COUNT),
 ('R1R','c4',0,4.6,0.9), ('R1T','c4',4.6,8.4,0.9), ('R1W','c4',8.4,12.59,0.4),
 ('TWO','c5',0,5.0,0.1), ('M1','m1',0,3.4,0.25), ('OPT2','c5',5.0,9.56,0.2), ('CD2',None,0,0,COUNT),
 ('R2L','c6',0,4.5,0.9), ('R2D','c6',4.5,9.68,0.9), ('R2R','c6',9.68,13.01,0.4),
 ('HALLC','c7',0,8.85,0.15), ('OPT3','c7',8.85,13.09,0.2), ('CD3',None,0,0,COUNT),
 ('R3R','c8',0,1.85,0.9), ('R3H','c8',1.85,5.15,0.9), ('R3J','c8',5.15,11.89,0.5),
 ('LADDER','c9',0,4.1,0.1), ('M2','m2',0,2.56,0.2), ('BOTTOM','c9',4.1,7.05,0.1), ('OPT4','c9',7.05,10.72,0.2), ('CD4',None,0,0,COUNT),
 ('R4B','c10',0,2.3,0.9), ('R4L','c10',2.3,9.95,0.9), ('R4S','c10',9.95,12.64,0.5),
 ('SURF','c11',0,5.9,0.2), ('LOOKW','c11',5.9,7.75,0.6), ('CTA','c11',7.75,10.72,2.6)]
W = json.load(open('vo/whisper.json'))
key = lambda w: re.sub(r"[^a-z0-9']", '', w.lower())
def seg_words():
    t = HOOK; out = []
    for (n, c, a, b, tail) in SEGS:
        if c is None: out.append((n, round(t, 3), round(t, 3), [], None, 0, 0)); t += tail; continue
        d = (b - a) / TEMPO
        L = [(w, round(t + max(0, s - a) / TEMPO, 3), round(t + min(e - a, b - a) / TEMPO, 3)) for (w, s, e) in W[c] if a <= (s + e) / 2 < b]
        out.append((n, round(t, 3), round(t + d, 3), L, c, a, b)); t += d + tail
    return out, t
if __name__ == '__main__':
    segs, end = seg_words(); B = {}
    for (n, t0, v1, L, c, a, b) in segs:
        wm = {}
        for (w, s, e) in L:
            k = key(w); n2 = 2
            while k in wm: k = key(w) + str(n2); n2 += 1
            wm[k] = s
        B[n] = {'t0': t0, 'v1': v1, 'w': wm}
        print(n, t0, v1, ' '.join(f'{key(w)}@{s}' for w, s, e in L))
    B['_END'] = round(end, 3)
    open('beats.js', 'w').write('const B = ' + json.dumps(B) + ';\nconst END = B._END;\n')
    open('segs.txt', 'w').write(' '.join(f'{c}:{a}:{b}:{t0:.3f}' for (n, t0, v1, L, c, a, b) in segs if c))
    print('END', end)
