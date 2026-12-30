"""work/tts/tw/*.wav (free local voices) -> the sped-up, higher "town" voice in assets/vo, and the little extra voices in assets/sfx."""
import librosa, numpy as np, soundfile as sf, subprocess as sp, os, sys
from concurrent.futures import ThreadPoolExecutor
from script import L
S = '../../../work/tts/tw/'; SR = 24000
def tight(a, keep=.17):   # shorten the pauses inside a line
    e = librosa.feature.rms(y=a, frame_length=720, hop_length=240)[0]; q = e > .022 * e.max(); out = []; i = 0; n = len(q)
    while i < n:
        j = i
        while j < n and q[j] == q[i]: j += 1
        s = a[i * 240:j * 240]; d = len(s) / SR
        if not q[i]:
            if i == 0: s = s[-int(.02 * SR):]
            elif j == n: s = s[:int(.05 * SR)]
            elif d > keep: m = int((keep + .12 * (d - keep)) * SR); s = np.r_[s[:m // 2], s[len(s) - (m - m // 2):]]
        out.append(s); i = j
    return np.concatenate(out)
def one(x):
    i, w = x; a, _ = librosa.load(S + i + '.wav', sr=SR); sfx = w == 'S'; a = a if i in ('d4', 'umm') else tight(a); sf.write(f'build/{i}.t.wav', a, SR); up = {'N': 1.2, 'K': 1.3, 'P': 1.2, 'S': {'yep1': 1, 'yep2': 1.12, 'park': 1.06}.get(i, 1.42 if i[:3] == 'why' else 1.2)}[w]; tp = {'N': 1.03, 'K': .86, 'P': .82, 'S': {'umm': .95, 'park': 1.35}.get(i, 1) / (up ** (i[:3] in ('yep', 'par')))}[w]
    f = f'asetrate={SR}*{up},aresample=48000,atempo={max(.5, tp if tp != 1 else 1):.3f},highpass=f=90,equalizer=f=3200:t=q:w=1.1:g=3,acompressor=threshold=0.14:ratio=3:attack=5:release=90' + (',acompressor=threshold=0.1:ratio=6:attack=2:release=60,equalizer=f=1800:t=q:w=1:g=4,aecho=0.9:0.6:60|130:0.16|0.08' if w == 'K' else '')
    r = sp.run(['ffmpeg', '-hide_banner', '-i', f'build/{i}.t.wav', '-af', f + ',volumedetect', '-f', 'null', '-'], capture_output=True, text=True).stderr; m = float(r.split('mean_volume: ')[1].split(' ')[0]); os.remove if 0 else None
    sp.run(['ffmpeg', '-y', '-v', 'error', '-i', f'build/{i}.t.wav', '-af', f + f',volume={(-19 if w == "K" else -21) - m}dB,alimiter=limit=0.88,aresample=44100', '-b:a', '160k', f"assets/{'sfx' if sfx else 'vo'}/{i}.mp3"], check=True); os.remove(f'build/{i}.t.wav')
    return i, float(sp.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f"assets/{'sfx' if sfx else 'vo'}/{i}.mp3"], capture_output=True, text=True).stdout)
J = [(i, w) for i, g, w, t in L] + [(k, 'S') for k in ('why0', 'why1', 'why2', 'yep1', 'yep2', 'park', 'umm') if os.path.exists(S + k + '.wav')]
with ThreadPoolExecutor(4) as ex: R = list(ex.map(one, [x for x in J if len(sys.argv) < 2 or x[0] in sys.argv[1:]]))
v = [d for i, d in R if any(i == l[0] for l in L)]; print(R); print('voice', round(sum(v), 1), '+ gaps', round(sum(l[1] for l in L), 1))
