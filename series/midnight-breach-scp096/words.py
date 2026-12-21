# word timings: whisper small.en, aligned onto the script words (captions use the script's spelling)
import json, re, difflib, soundfile as sf
from faster_whisper import WhisperModel
S = json.load(open('script.json')); m = WhisperModel('small.en', device='cpu', compute_type='int8'); OUT = {}
nm = lambda s: re.sub(r"[^a-z0-9]", '', s.lower().replace('1', 'one').replace('3', 'three').replace('5', 'five').replace('6', 'six').replace('7', 'seven').replace('096','zeroninesix'))
for k, txt in S.items():
    sw = [w for w in re.sub(r'\[[a-z ]+\]', '', txt).replace('...', ' ').split() if re.search(r'\w', w)]
    a = sf.read(f'vo/{k}_16.wav', dtype='float32')[0]
    segs, _ = m.transcribe(a, word_timestamps=True, beam_size=5, language='en')
    ww = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    sm = difflib.SequenceMatcher(None, [nm(w) for w in sw], [nm(w[0]) for w in ww])
    tm = [None] * len(sw)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal' or (op == 'replace' and i2 - i1 == j2 - j1):
            for d in range(i2 - i1): tm[i1 + d] = (ww[j1 + d][1], ww[j1 + d][2])
    for i in range(len(sw)):   # interpolate gaps
        if tm[i] is None:
            p = next((tm[j][1] for j in range(i - 1, -1, -1) if tm[j]), 0.0); n = next((tm[j][0] for j in range(i + 1, len(sw)) if tm[j]), p + 0.5)
            tm[i] = (p + 0.02, max(p + 0.2, n - 0.02))
    OUT[k] = [[w, round(s, 3), round(e, 3)] for w, (s, e) in zip(sw, tm)]
    print(k, sum(1 for t in tm if t), len(sw), [sw[i] for i in range(len(sw)) if tm[i] is None])
json.dump(OUT, open('vo/words.json', 'w'))
