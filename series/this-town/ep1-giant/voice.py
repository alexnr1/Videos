"""voice.mp3 -> build/voice.wav (younger, tighter gaps) + timing.json (words, shot starts). usage: cb/bin/python voice.py"""
import librosa, numpy as np, json, soundfile as sf, subprocess as sp, re, os; from faster_whisper import WhisperModel
os.makedirs('build', exist_ok=True); UP, SPD = 1.27, 1.04   # voice size and pitch up 4 semitones, a touch quicker
sp.run(['ffmpeg', '-v', 'error', '-y', '-i', 'voice.mp3', '-af', f'aresample=48000,rubberband=pitch={UP}:tempo={SPD}:formant=shifted:pitchq=quality:transients=smooth', '-ac', '1', 'build/up.wav'], check=True); a, SR = librosa.load('build/up.wav', sr=None)
e = librosa.feature.rms(y=a, frame_length=2400, hop_length=480)[0]; q = e > .010 * e.max() / .3; q[-1] = True; out, i, n = [], 0, len(q); gaps = []
while i < n:   # keep speech, set every silence to its new length
    j = i
    while j < n and q[j] == q[i]: j += 1
    s = a[i * 480:j * 480]; L = len(s) / SR
    if not q[i]: gaps.append(L); w = L if L < .20 else min(L, .24 + .38 * (L - .20)); w = .95 if (n - j) * .01 < 1.4 and L > .3 else w; m = int(w * SR); s = np.r_[s[:min(len(s), m) // 2], np.zeros(max(0, m - len(s))), s[len(s) - (min(len(s), m) - min(len(s), m) // 2):]]
    out.append(s); i = j
v = np.concatenate(out); v = v[np.flatnonzero(np.abs(v) > .01)[0]:]; v = v / np.abs(v).max() * .9; sf.write('build/voice.wav', v, SR)
TXT = "In this town, nobody is allowed to make a sound. Because the hill we live on is not a hill. It's a giant. He's asleep. The last time he woke up, he sneezed. We used to have two towns. My name's Otis. I'm eleven. I've never heard my own voice. This is a guess. Shoes are illegal. The dog barks in writing. Our church bell is a sock. And babies live on a boat until they're four. My uncle dropped a plate once. He lives on the moon now. He loves it. He drops plates all day. But at night, the giant snores. And while he snores, nobody can hear us. So we save it all up. Drums. Popcorn. My mum and dad have been saving one argument since 2019. My gran is knitting a hat for his toe. It took her thirty years. He's got nine more. And me? I've got the most important job in town. I keep one fly off his nose. I've never lost it. Not once. Where's the fly?".split()
M = WhisperModel('small.en', device='cpu', compute_type='int8'); W = [(w.word.strip(), w.start, w.end) for s in M.transcribe(librosa.resample(v, orig_sr=SR, target_sr=16000), word_timestamps=True)[0] for w in s.words]; cl = lambda w: re.sub(r"[^a-z0-9]", '', w.lower()); al = {'11': 'eleven', '30': 'thirty', 'mom': 'mum'}
bad = [(x, y[0]) for x, y in zip(TXT, W) if cl(x) != al.get(cl(y[0]), cl(y[0]))]; print(len(TXT), len(W), 'different:', bad); assert len(TXT) == len(W)
ev = librosa.feature.rms(y=v, frame_length=1200, hop_length=240)[0]; ev = ev > .02 * ev.max() / .3   # snap word starts after a pause to where the sound begins
WD = []
for k, (t, (_, s, z)) in enumerate(zip(TXT, W)):
    if k == 0 or TXT[k - 1][-1] in '.,?': i0 = int(max(0, s - .05) * 200); c = [i for i in range(max(0, i0 - 30), min(len(ev), i0 + 90)) if ev[i] and not ev[max(0, i - 12):i].any()]; s = min(c, key=lambda i: abs(i / 200 - s)) / 200 if c else s
    WD.append([t, round(s, 3), round(z, 3)])
F = lambda phrase: next(WD[i][1] for i in range(len(TXT)) if ' '.join(TXT[i:]).startswith(phrase)); ST = [('hook', 0), ('street', F('allowed')), ('village', F('Because')), ('hill', F('is not')), ('face', F("He's asleep")), ('sneeze', F('The last')), ('crater', F('We used')), ('otis', F("My name's")), ('guess', F("I've never heard")), ('shoes', F('Shoes')), ('dog', F('The dog')), ('sock', F('Our')), ('babies', F('And babies')), ('plate', F('My uncle')), ('moon', F('He lives')), ('moon2', F('He drops')), ('night', F('But at')), ('party', F('And while')), ('chest', F('So we')), ('drums', F('Drums')), ('popcorn', F('Popcorn')), ('fight', F('My mum')), ('gran', F('My gran')), ('toe', F('It took')), ('nine', F("He's got")), ('job', F('And me')), ('pov', F('I keep')), ('eye', WD[-4][2] + .10)]
END = WD[-1][2] + 1.95; f = lambda t: round(max(0, round((t - .07) * 24)) / 24, 4); S = [[n, f(t)] for n, t in ST]; json.dump(dict(words=WD, shots=S, end=round(round(END * 24) / 24, 4), sneezed=F('sneezed'), fly=WD[-1][1], flyend=WD[-1][2], once=F('once. He')), open('timing.json', 'w'), indent=0); print('END', END); print([(n, t, round((S[i + 1][1] if i + 1 < len(S) else END) - t, 2)) for i, (n, t) in enumerate(S)])
x, _ = librosa.load('build/voice.wav', sr=16000, duration=15); p, _, _ = librosa.pyin(x, fmin=80, fmax=500, sr=16000); print('pitch', np.nanmedian(p))
