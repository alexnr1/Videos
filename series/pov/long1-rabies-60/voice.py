#!/usr/bin/env python3
"""work/tts/rb/*.wav (free local voice) -> level-matched mp3s in assets/vo. The virus gets a deeper, colder sound with a faint double."""
import subprocess, re, os, sys
from concurrent.futures import ThreadPoolExecutor
from script import L
S = '../../../work/tts/rb/'
def one(x):
    i, w = x[0], x[3]; base = 'highpass=f=70,silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.03,'
    f = base + ('rubberband=pitch=0.935,equalizer=f=140:t=q:w=1:g=3,equalizer=f=3400:t=q:w=1.2:g=3,acompressor=threshold=0.16:ratio=3:attack=6:release=120,asplit[a][b];[b]rubberband=pitch=0.62,lowpass=f=1400,volume=0.20,adelay=14[c];[a][c]amix=inputs=2:normalize=0:duration=first,aecho=0.9:0.5:38|71:0.10|0.06' if w == 'V' else 'equalizer=f=3200:t=q:w=1.2:g=2,acompressor=threshold=0.18:ratio=2.5:attack=8:release=120')
    m = float(re.search(r'mean_volume: ([-\d.]+)', subprocess.run(['ffmpeg', '-hide_banner', '-i', f'{S}{i}.wav', '-filter_complex', f + ',volumedetect', '-f', 'null', '-'], capture_output=True, text=True).stderr)[1])
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{S}{i}.wav', '-filter_complex', f + f',volume={-22 - m}dB,alimiter=limit=0.85,aresample=44100', '-b:a', '160k', f'assets/vo/{i}.mp3'], check=True)
with ThreadPoolExecutor(4) as ex: list(ex.map(one, [x for x in L if len(sys.argv) < 2 or x[0] in sys.argv[1:]]))
