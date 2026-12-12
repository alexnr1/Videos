import json, numpy as np, soundfile as sf, sys
lines = json.load(open('voice_lines.json'))
out = {}; tot = 0
for L in lines:
    i = L['id']; y, sr = sf.read(f'vo/{i}.wav')
    if y.ndim > 1: y = y.mean(1)
    fr = int(sr * 0.02); n = len(y) // fr
    rms = np.array([np.sqrt(np.mean(y[k*fr:(k+1)*fr]**2)) for k in range(n)])
    thr = max(rms.max() * 0.06, 1e-4); on = np.where(rms > thr)[0]
    a = max(0, on[0] - 2) * fr; b = min(len(y), (on[-1] + 4) * fr)
    y = y[a:b]
    pk = np.max(np.abs(y)); y = y / pk * 0.89
    sf.write(f'vt/{i}.wav', y, sr)
    hop = sr // 30; m = len(y) // hop
    e = np.array([np.sqrt(np.mean(y[k*hop:(k+1)*hop]**2)) for k in range(m)])
    e = np.clip(e / (np.percentile(e, 90) + 1e-6), 0, 1)
    out[i] = [round(len(y) / sr, 3), ''.join(str(int(round(v * 9))) for v in e)]
    tot += len(y) / sr
open('vo_data.js', 'w').write('const VOD = ' + json.dumps(out) + ';\n')
print('total speech s', round(tot, 1)); print({k: v[0] for k, v in out.items()})
