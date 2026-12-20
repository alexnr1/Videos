# Cut the 6 narration clips into beats, place them on the timeline (VO sped up by TEMPO), write beats.js + segs.txt.
import json, re
TEMPO = 1.1
SEGS = [  # name, clip, a, b, tail (extra seconds of picture after the line), first word, last word
 ('HOOK','c1',0,5.76,0.45,'your','rule'), ('JAN','c2',0,5.35,0.9,'january','looks'), ('FEB','c2',5.45,11.62,0.35,'february','coffees'), ('MAR','c2',11.7,16.48,0.95,'march','swim'),
 ('APR','c3',0,5.95,0.75,'april','him'), ('MAY','c3',6.55,11.95,0.95,'may','answers'), ('JUN','c3',12.0,20.08,0.45,'june','confused'),
 ('JUL','c4',0,5.2,0.95,'july','up:2'), ('AUG','c4',5.45,12.55,0.45,'august','quiet'), ('SEP','c4',12.7,19.52,0.95,'september','dare'),
 ('OCT','c5',0,6.95,0.95,'october','snacks'), ('NOV','c5',7.0,12.75,0.95,'november','around'), ('DEC','c5',12.85,19.68,0.6,'december','runs'),
 ('END','c6',0,7.55,1.0,'five','yawns'), ('CTA','c6',7.6,10.08,2.2,'did','it')]
W = json.load(open('vo/whisper.json'))
key = lambda w: re.sub(r"[^a-z0-9']", '', w.lower())
def seg_words():
    """yield (seg, t0, [(word, start, end)] on the final timeline)"""
    pos = {c: 0 for c in W}; t = 0.25; out = []
    for (n, c, a, b, tail, fw, lw) in SEGS:
        ws = W[c]; i = pos[c]
        while key(ws[i][0]) != fw: i += 1
        lw, nth = (lw.split(':') + ['1'])[:2]; j = i - 1
        for _ in range(int(nth)):
            j += 1
            while key(ws[j][0]) != lw: j += 1
        pos[c] = j + 1; d = (b - a) / TEMPO
        L = [(w, round(t + max(0, s - a) / TEMPO, 3), round(t + min(max(0, e - a), b - a) / TEMPO, 3)) for (w, s, e) in ws[i:j + 1]]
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
    open('segs.txt', 'w').write(' '.join(f'{c}:{a}:{b}:{t0:.3f}' for (n, t0, v1, L, c, a, b) in segs))
    print('END', end)
