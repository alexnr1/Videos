# Night 1 timeline: narration beats (sped up by TEMPO) and choice countdown gaps -> beats.js + segs.txt
import json, re
TEMPO = 1.05; HOOK = 1.9; COUNT = 3.4
SEGS = [  # name, clip, a, b, tail   (None clip = countdown gap)
 ('WAKE','c1',0,9.48,0.35), ('RULES','c2',0,12.28,0.5),
 ('PORCH','c3',0,7.35,0.15), ('OPT1','c3',7.35,11.89,0.2), ('CD1',None,0,0,COUNT),
 ('R1D','c4',0,2.9,0.9), ('R1B','c4',2.9,7.3,0.9), ('R1W','c4',7.3,12.04,0.3),
 ('SAM','c5',0,1.8,0.1), ('M1','m1',0,2.27,0.25), ('OPT2','c5',1.9,5.72,0.2), ('CD2',None,0,0,COUNT),
 ('R2F','c6',0,2.9,0.9), ('R2W','c6',2.9,5.4,0.9), ('R2K','c6',5.4,10.03,0.4),
 ('LAKE','c7',0,6.75,0.15), ('OPT3','c7',6.75,12.12,0.2), ('CD3',None,0,0,COUNT),
 ('R3R','c8',0,4.9,0.9), ('R3S','c8',4.9,7.9,0.9), ('R3K','c8',7.9,15.23,0.4),
 ('HALF','c9',0,3.98,0.1), ('M2','m2',0,2.59,0.25), ('OPT4','c9',3.98,8.05,0.2), ('CD4',None,0,0,COUNT),
 ('R4T','c10',0,3.2,0.9), ('R4L','c10',3.2,11.45,0.8), ('R4M','c10',11.45,14.45,0.6),
 ('SUN','c11',0,5.75,0.3), ('CTA','c11',5.75,9.64,2.6)]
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
