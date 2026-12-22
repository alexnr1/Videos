#!/usr/bin/env python3
"""Word timings for every voice clip: faster-whisper, aligned onto the script words. usage: words.py <episode dir>
Writes assets/vo/words.json and FAILS (exit 1) when whisper hears something different from the script."""
import json, re, sys, difflib, os, subprocess
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from faster_whisper import WhisperModel
os.chdir(sys.argv[1]); EP = json.load(open('episode.json'))
NUM = {'1': 'one', '2': 'two', '3': 'three', '4': 'four', '5': 'five', '6': 'six', '7': 'seven', '8': 'eight', '9': 'nine', '10': 'ten', '11': 'eleven', '12': 'twelve', '13th': 'thirteenth', '4th': 'fourth'}
nm = lambda s: (lambda x: NUM.get(x, x))(re.sub(r"[^a-z0-9]", '', s.lower()))
def script_words(txt): return [w for w in re.sub(r'\[[a-z ]+\]', '', txt).split() if re.search(r'\w', w)]
m = WhisperModel(EP.get('whisper', 'small.en'), device='cpu', compute_type='int8', cpu_threads=2, num_workers=2)
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
def one(c):
    sw = script_words(c['text']); segs, _ = m.transcribe(load(f"assets/vo/{c['id']}.mp3"), word_timestamps=True, beam_size=5, language='en')
    ww = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]; tm = [None] * len(sw); bad = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [nm(w) for w in sw], [nm(w[0]) for w in ww], autojunk=False).get_opcodes():
        if op != 'equal' and (i2 > i1 or any(nm(w[0]) for w in ww[j1:j2])): bad.append(f"{' '.join(sw[i1:i2])!r} heard as {' '.join(w[0] for w in ww[j1:j2])!r}")
        if op == 'equal' or (op == 'replace' and i2 - i1 == j2 - j1):
            for d in range(i2 - i1): tm[i1 + d] = (ww[j1 + d][1], ww[j1 + d][2])
        elif op == 'replace':   # numbers: 'eighteen thousand' heard as '18,000' -> share the time out by word length
            a, b, L = ww[j1][1], ww[j2 - 1][2], [len(w) + 1 for w in sw[i1:i2]]; q = a
            for d, l in enumerate(L): tm[i1 + d] = (q, q + (b - a) * l / sum(L)); q += (b - a) * l / sum(L)
    for i in range(len(sw)):
        if tm[i] is None:
            p = next((tm[j][1] for j in range(i - 1, -1, -1) if tm[j]), 0.0); n = next((tm[j][0] for j in range(i + 1, len(sw)) if tm[j]), p + 0.5)
            tm[i] = (p + 0.02, max(p + 0.2, n - 0.02))
    return c['id'], [[w, round(s, 3), round(e, 3)] for w, (s, e) in zip(sw, tm)], bad
with ThreadPoolExecutor(2) as ex: R = list(ex.map(one, EP['clips']))
for k, v, _ in R:   # hand-set times for words whisper cannot place (names): episode.json "word_fix": {"clip": {"4": [start, end]}}
    for i, (a, b) in EP.get('word_fix', {}).get(k, {}).items(): v[int(i)][1:] = [a, b]
json.dump({k: v for k, v, _ in R}, open('assets/vo/words.json', 'w'), indent=0)
allowed = EP.get('whisper_ok', []); fail = 0
for k, v, bad in R:
    for b in bad:
        ok = any(a in b for a in allowed); fail += not ok; print(k, 'OK (allowed)' if ok else 'CHECK', b)
print('words', sum(len(v) for _, v, _ in R), 'mismatches', fail); sys.exit(1 if fail else 0)
