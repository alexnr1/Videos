"""Voice against everything else, line by line, and quiet or loud holes. Then a word check of the finished mix: python mixcheck.py words <from> <to>"""
import numpy as np, soundfile as sf, json, sys, re, difflib, librosa
V = json.load(open('build/vo.json'))['V']
if len(sys.argv) > 1:
    import os; os.environ['HF_HUB_OFFLINE'] = '1'; from faster_whisper import WhisperModel; a, b = map(float, sys.argv[2:4]); x, _ = librosa.load('build/final.wav', sr=16000, offset=a, duration=b - a); n = lambda s: re.sub(r"[^a-z0-9 ]", '', s.lower()).split(); W = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=2); h = n(' '.join(s.text for s in W.transcribe(x, language='en', beam_size=1)[0])); w = n(' '.join(v[3] for v in V.values() if a <= v[0] < b)); m = difflib.SequenceMatcher(None, w, h, autojunk=False); print(round(m.ratio(), 3), [(' '.join(w[i:j]), ' '.join(h[k:l])) for t, i, j, k, l in m.get_opcodes() if t != 'equal'])
else:
    B = {k: sf.read(f'build/bus_{k}.wav')[0] for k in ('car', 'fx', 'music', 'vo')}; r = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-6); o = []
    for k, (a, b, *_) in V.items(): i, j = int(a * 24000), int(b * 24000); bed = B['car'][i:j] * .36 + B['fx'][i:j] * .41 + B['music'][i:j] * .21; o.append((round(r(B['vo'][i:j] * 1.25) - r(bed), 1), k))
    o.sort(); print('voice over bed, worst:', o[:14], 'median', o[len(o) // 2]); f, sr = sf.read('build/final.wav'); q = [round(r(f[i:i + sr]), 0) for i in range(0, len(f) - sr, sr)]; print('quiet seconds', [(i, x) for i, x in enumerate(q) if x < -33]); print('loud', [(i, x) for i, x in enumerate(q) if x > -11.5]); print('peak', abs(f).max())
