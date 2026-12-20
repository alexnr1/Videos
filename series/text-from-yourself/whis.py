import json, wave, numpy as np
from faster_whisper import WhisperModel
w = wave.open('vo/all_16.wav'); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
m = WhisperModel('base.en', device='cpu', compute_type='int8')
segs, _ = m.transcribe(a, word_timestamps=True, language='en', beam_size=5)
ws = [[x.word.strip(), round(x.start, 3), round(x.end, 3)] for s in segs for x in s.words]
json.dump(ws, open('vo/words.json', 'w')); print(' '.join(f'{x[0]}@{x[1]:.2f}' for x in ws))
