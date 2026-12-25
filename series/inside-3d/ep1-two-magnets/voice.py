"""assets/voice.mp3 -> build/voice.wav + build/words.json: long pauses cut down, a little faster, true word times (faster-whisper on the result)."""
import subprocess as sp, numpy as np, json, os
from faster_whisper import WhisperModel
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs('build', exist_ok=True); SR = 48000
x = np.frombuffer(sp.run('ffmpeg -v error -i assets/voice.mp3 -af atempo=1.1 -ac 1 -ar 48000 -f f32le -', shell=True, capture_output=True, check=True).stdout, np.float32)
h = 480; r = np.sqrt(np.convolve((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1), np.ones(3) / 3, 'same')); q = r < .012; keep = np.ones(len(r), bool); i = 0
while i < len(r):
    if q[i]:
        j = i
        while j < len(r) and q[j]: j += 1
        if j - i > 24: keep[i + 13:j - 9] = False      # leave about 0.22 s of any longer pause
        i = j
    else: i += 1
out = []; k = 0; f = 240
while k < len(r):
    j = k
    while j < len(r) and keep[j] == keep[k]: j += 1
    if keep[k]: s = x[k * h:j * h].copy(); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f); out.append(s)
    k = j
y = np.concatenate([np.zeros(int(.05 * SR), np.float32)] + out); sp.run('ffmpeg -y -v error -f f32le -ar 48000 -ac 1 -i - build/voice.wav', shell=True, input=y.tobytes(), check=True)
a = np.frombuffer(sp.run('ffmpeg -v error -i build/voice.wav -ac 1 -ar 16000 -f f32le -', shell=True, capture_output=True).stdout, np.float32)
W = [(w.word.strip(), round(float(w.start), 2), round(float(w.end), 2)) for s in WhisperModel('small.en', compute_type='int8', cpu_threads=4).transcribe(a, word_timestamps=True)[0] for w in s.words]
json.dump(W, open('build/words.json', 'w')); print(len(y) / SR, W)
