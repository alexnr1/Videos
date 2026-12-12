import json, numpy as np, soundfile as sf, librosa
tl = json.load(open('out/timeline.json')); SR = 48000
ref = sf.info('out/audio.wav'); n = ref.frames
vo = np.zeros(n)
spk = {s[0]: s[1] for s in json.load(open('script.json'))}
for e in tl:
    y, sr = sf.read(f"vt/{e['file']}.wav"); y = librosa.resample(y, orig_sr=sr, target_sr=SR)
    act = y[np.abs(y) > 0.02]; rms = np.sqrt(np.mean(act ** 2)) if len(act) else 0.1
    g = 0.16 / rms * (0.9 if spk.get(e['id']) == 'nar' else 1.0)
    y = np.tanh(y * g * 1.1) / 1.1
    a = int(e['t0'] * SR); b = min(n, a + len(y)); vo[a:b] += y[:b - a]
sf.write('out/voice.wav', vo.astype(np.float32), SR); print('voice peak', np.abs(vo).max())
