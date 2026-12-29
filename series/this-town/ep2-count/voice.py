"""voice-adam.mp3 (one ElevenLabs take, sped up 1.2x like a tape) + the townspeople's numbers (free voices, people/*.wav)
-> build/voice.wav + build/people.wav + timing.json (words, shots). usage: work/tts/cb/bin/python voice.py"""
import librosa, numpy as np, json, re, os, subprocess as sp, soundfile as sf; from faster_whisper import WhisperModel
os.makedirs('build', exist_ok=True); SR, K = 48000, 1.2; cl = lambda w: re.sub(r"[^a-z0-9]", '', w.lower())
sp.run(['ffmpeg', '-v', 'error', '-y', '-i', 'voice-adam.mp3', '-af', f'aresample={SR},asetrate={int(SR * K)},aresample={SR}', '-ac', '1', 'build/a.wav'], check=True); y, _ = librosa.load('build/a.wav', sr=SR); y = y / np.abs(y).max() * .9
TXT = open('script.txt').read().split(); M = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=3)
if not os.path.exists('build/raw.json'): json.dump([(w.word.strip(), w.start, w.end) for s in M.transcribe(librosa.resample(y, orig_sr=SR, target_sr=16000), word_timestamps=True)[0] for w in s.words], open('build/raw.json', 'w'))
RW = json.load(open('build/raw.json')); al = {'mom': 'mum', '41': 'fortyone', '42': 'fortytwo', 'mr': 'mister', '9': 'nine'}; bad = [(a, b[0]) for a, b in zip(TXT, RW) if cl(a) != al.get(cl(b[0]), cl(b[0]))]; print(len(TXT), len(RW), 'different:', bad); assert len(TXT) == len(RW)
e = np.convolve(librosa.feature.rms(y=y, frame_length=960, hop_length=480)[0], np.ones(3) / 3, 'same'); e = e[:len(y) // 480]
# phrase (first words of it), pause before it
PL = [('In this town,', 0), ('every night at nine,', .10), ('we count', .10), ('There are', .34), ('Last Monday,', .42), ('there were', .10), ('Dad says', 1.30), ('And the worst', .34), ("it doesn't", .42), ('Everybody', .62), ('because he', .10), ('So the dog', .42), ('She licked', .40), ('Then she', .62), ('I think', 1.10), ('Mum forgot', .75), ("She's tired too", .50), ('And Dad', .62), ('to keep', .10), ("It's on", 1.20), ('So on Tuesday,', 1.30), ('we all', .08), ('#', .45), ('Then it', .55), ('Nobody', 1.90), ('Now they', 2.95), ('#2', .45), ('But I', .85), ('Forty-two.', .95)]
CALL = [('Thirty-seven!', 'n37', 1.0, .0), ('Thirty-eight!', 'n38', 1.32, .08), ('Thirty-nine!', 'n39', .94, .08), ('Forty!', 'n40', 1.12, .10), ('Forty-one!', 'n41', 1.42, .12)]
idx = {}; k = 0
for p, _ in PL:
    if p[0] != '#': idx[p] = next(i for i in range(k, len(TXT)) if ' '.join(TXT[i:]).startswith(p)); k = idx[p]
st = sorted(idx.values()) + [len(TXT)]; T = np.zeros(SR * 90); C = np.zeros(SR * 90); t = 0.; W = []; at = {}
def quiet(k): a, b = RW[k - 1][2] - .08, RW[k][1] + .08; b = max(b, a + .10); n = np.arange(int(max(0, a) * 100), int(b * 100)); return n[np.argmin(e[n])] / 100
def put(B, z, t): f = min(240, len(z) // 4); z = z.copy(); z[:f] *= np.linspace(0, 1, f); z[-f:] *= np.linspace(1, 0, f); n = int(t * SR); B[n:n + len(z)] += z
for p, g in PL:
    t += g; at[p] = t
    if p[0] == '#':
        for w, f, pi, g2 in (CALL if p == '#' else [('Forty-one.', 'd41', .94, 0)]):
            t += g2; sp.run(['ffmpeg', '-v', 'error', '-y', '-i', f'people/{f}.wav', '-af', f'aresample={SR},rubberband=pitch={pi}:tempo=1.12:formant=shifted:pitchq=quality', '-ac', '1', 'build/s.wav'], check=True); z, _ = librosa.load('build/s.wav', sr=SR); q = np.flatnonzero(np.abs(z) > .03 * np.abs(z).max()); z = z[max(0, q[0] - 400):q[-1] + 2400]; z = z / np.sqrt(np.mean(z ** 2)) * .10; put(C, z, t); at[f] = t; W.append([w, t, t + len(z) / SR]); t += len(z) / SR
        continue
    i = idx[p]; j = st[st.index(i) + 1]; a = 0 if i == 0 else quiet(i); b = len(y) / SR if j == len(TXT) else quiet(j); q = np.flatnonzero(e[int(a * 100):int(b * 100)] > .035 * e.max()) + int(a * 100); a, b = max(0, q[0] / 100 - .03), min(len(y) / SR, q[-1] / 100 + .07); z = y[int(a * SR):int(b * SR)]; put(T, z, t)
    for k in range(i, j): s = max(0, RW[k][1] - a) if k > i else .02; W.append([TXT[k], t + s, t + max(s + .08, RW[k][2] - a)])
    t += len(z) / SR
sf.write('build/voice.wav', T[:int((t + 9) * SR)] / np.abs(T).max() * .9, SR); sf.write('build/people.wav', C[:int((t + 9) * SR)] / np.abs(C).max() * .8, SR); w0 = lambda p, n: next(w[1] for k, w in enumerate(W) if k >= [i for i, x in enumerate(W) if abs(x[1] - at[p] - .02) < .03][0] and cl(w[0]) == n)
ST = [('hook', 0), ('clock', at['every night at nine,'] + .10), ('count', at['we count']), ('board', at['There are']), ('flip', at['Last Monday,']), ('stare', w0('there were', 'fortytwo') + .75), ('above', at['Dad says']), ('faces', at['And the worst']), ('blame', at['Everybody']), ('pim', at['because he']), ('sniff', at['So the dog']), ('growl', at['Then she']), ('tired', at['I think']), ('plate', at['Mum forgot']), ('mum', at["She's tired too"]), ('lock', at['And Dad']), ('outside', at["It's on"] - .25), ('line', at['So on Tuesday,']), ('n37', at['n37']), ('n38', at['n38']), ('n39', at['n39']), ('n40', at['n40']), ('n41', at['n41']), ('turn', at['Then it']), ('nobody', at['Nobody']), ('ring', at['Nobody'] + 1.75), ('without', at['Now they']), ('help', at['But I']), ('two', at['Forty-two.']), ('freeze', t + .30), ('wave', t + 2.4), ('twin', t + 4.4), ('three', t + 6.9)]
f = lambda x: round(max(0, round((x - .06) * 60)) / 60, 4); END = f(t + 8.6 + .06); json.dump(dict(words=[[w, round(a, 3), round(b, 3)] for w, a, b in W], shots=[[n, f(a)] for n, a in ST], end=END, at={k: round(v, 3) for k, v in at.items()}), open('timing.json', 'w'), indent=0); S = [[n, f(a)] for n, a in ST] + [['', END]]
print('END', END); print([(S[i][0], S[i][1], round(S[i + 1][1] - S[i][1], 2)) for i in range(len(S) - 1)])
