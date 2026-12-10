import re, json, os, sys, subprocess
import numpy as np, soundfile as sf
sys.path.insert(0, '/home/user/Videos/work/tts')
from kokoro_onnx import Kokoro
K = Kokoro('/home/user/Videos/work/tts/kokoro-v1.0.onnx', '/home/user/Videos/work/tts/voices-v1.0.bin')
VOICE, SR = 'af_heart', 24000
SAY = {'Sagittarius A-star': 'Sagittarius A star', 'S2': 'S two', 'In 2022': 'In twenty twenty-two'}
SHOW = {'Sagittarius A-star': 'Sagittarius A*'}
START_GAP = {'1': 0.6, '2': 3.0, '3': 3.0, '4': 3.0, '5': 3.0}
EXTRA = {"Let's find out.": 1.4, "Okay. Let's go.": 1.6, 'And then... you cross the event horizon.': 1.6, 'Nothing happens.': 0.4,
         "What happens next? Honestly, nobody knows.": 1.0, 'From here, you have less than a minute.': 1.0, 'It would just get very cold, and very dark.': 0.4}
os.makedirs('sent', exist_ok=True)
def trim(a):
    i = np.where(np.abs(a) > 0.006)[0]; return a[max(0, i[0] - 240): i[-1] + 480] if len(i) else a
def chunks(s):
    w = s.split(); n = len(w)
    if n <= 12: return [s]
    # split at a comma near the middle, else by word count
    best = None
    for i in range(3, n - 2):
        if w[i - 1].endswith((',', '.', ';', ':', '?')): 
            d = abs(i - n / 2)
            if best is None or d < best[0]: best = (d, i)
    i = best[1] if best and best[0] < n * 0.3 else (n + 1) // 2
    return chunks(' '.join(w[:i])) + chunks(' '.join(w[i:]))
out, CAPS, t = [], [], 0.0
for k in '12345':
    paras = [p.strip() for p in open(f'n{k}.txt').read().split('\n\n') if p.strip()]
    t += START_GAP[k]; out.append(np.zeros(int(START_GAP[k] * SR))); idx = 0
    for pi, para in enumerate(paras):
        sents = re.findall(r'[^.?!]+(?:\.\.\.|[.?!])+', para) or [para]
        sents = [s.strip() for s in sents]
        # keep tiny fragments with the next sentence
        merged = []
        for s in sents:
            if merged and len(merged[-1].split()) <= 2 and not merged[-1].endswith('...'): merged[-1] += ' ' + s
            else: merged.append(s)
        for si, s in enumerate(merged):
            f = f'sent/{k}_{pi:02d}_{si:02d}.wav'
            say = s
            for a, b in SAY.items(): say = say.replace(a, b)
            if not os.path.exists(f) or open(f + '.txt').read() != say + VOICE + '93':
                a, sr = K.create(say, voice=VOICE, speed=0.93, lang='en-us'); sf.write(f, a, sr); open(f + '.txt', 'w').write(say + VOICE + '93')
            a = trim(sf.read(f)[0]); dur = len(a) / SR
            show = s
            for x, y in SHOW.items(): show = show.replace(x, y)
            parts = chunks(show); L = sum(len(p) for p in parts); c0 = t
            for p in parts:
                d = dur * len(p) / L; CAPS.append([round(c0, 3), round(c0 + d, 3), p, k, idx]); idx += 1; c0 += d
            out.append(a); t += dur
            gap = 0.4 if si < len(merged) - 1 else 0.95
            for key, v in EXTRA.items():
                if s == key or (key in para and s == merged[-1] and para.endswith(key)): gap += v; break
            out.append(np.zeros(int(gap * SR))); t += gap
END = round(t + 5.0, 2)
audio = np.concatenate(out); audio = np.concatenate([audio, np.zeros(int(END * SR) - len(audio))])
sf.write('vo24.wav', audio, SR)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'vo24.wav', '-ar', '48000', '-ac', '1', 'vo.wav'], check=True)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'vo.wav', '-b:a', '48k', 'vo.mp3'], check=True)
json.dump({'CAPS': CAPS, 'END': END}, open('caps.json', 'w'))
for c in CAPS: print(f'{c[3]}{c[4]:>3} {c[0]:7.2f} {c[2]}')
print('END', END)
