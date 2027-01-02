"""word times for every line: build/words.json {id: [[start, end], ...]} in the order of the script's own words"""
import librosa, json, os, re, sys, difflib; os.environ['HF_HUB_OFFLINE'] = '1'; from script import L; from faster_whisper import WhisperModel
W = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=4); out = {}; n = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
for i, w, t in L:
    f = f'assets/vo/{i}.wav'; ws = t.split(); h = [(n(x.word), x.start, x.end) for s in W.transcribe(librosa.load(f, sr=16000)[0], language='en', word_timestamps=True, initial_prompt=t)[0] for x in s.words]; a = [n(x) for x in ws]; m = difflib.SequenceMatcher(None, a, [x[0] for x in h], autojunk=False); tm = [None] * len(ws)
    for x in m.get_matching_blocks():
        for k in range(x.size): tm[x.a + k] = [h[x.b + k][1], h[x.b + k][2]]
    import soundfile as sf; D = sf.info(f).duration
    for k in range(len(ws)):
        if tm[k] is None:
            p = tm[k - 1][1] if k else 0; q = next((j for j in range(k, len(ws)) if tm[j]), None); e = tm[q][0] if q else D; c = (q or len(ws)) - k; tm[k] = [p, p + (e - p) / c]
    out[i] = [[round(x, 3) for x in y] for y in tm]; r = sum(x.size for x in m.get_matching_blocks()) / len(ws)
    if r < .8: print(i, round(r, 2), t, '|', ' '.join(x[0] for x in h))
json.dump(out, open('build/words.json', 'w')); print('ok', len(out))
