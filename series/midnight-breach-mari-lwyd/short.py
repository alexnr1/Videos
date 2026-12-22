"""1-minute cut of the finished episode: hook, rule, one rhyme, the trap, the twist. usage: short.py <out dir>   (cuts land on shot changes; 60 ms sound crossfades)"""
import json, re, subprocess, sys, wave, numpy as np
C = json.load(open('build/timing.json'))['CUE']; F = 30; SR = 48000
E = [(0, C['REEL']), (C['FIN'], C['KNOCK'] - .03), (C['SPLIT'], C['SHUT']), (C['CANDLE'], C['LATCH']), (C['SWING'] + .16, C['ONLY']), (C['PRINTS'], C['WET']), (C['AWAYP'] + .14, C['ASK'])]
E = [(int(np.ceil(a * F - .001)), int(np.ceil(b * F - .001))) for a, b in E]   # frames
w = wave.open('build/final.wav'); assert w.getframerate() == SR; ch = w.getnchannels(); A = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, ch).astype(float)
X = int(.03 * SR); n = sum(b - a for a, b in E); O = np.zeros((n * SR // F + X, ch)); p = 0
for i, (a, b) in enumerate(E):
    s0, s1 = a * SR // F, b * SR // F; lo = max(0, s0 - X) if i else s0; seg = A[lo:s1 + X].copy(); k = np.sin(np.linspace(0, np.pi / 2, 2 * X))[:, None]
    if i: seg[:2 * X] *= k
    seg[-2 * X:] *= k[::-1]; q = p - (s0 - lo); m = min(len(seg), len(O) - q); O[q:q + m] += seg[:m]; p += (b - a) * SR // F
o = wave.open('build/short.wav', 'wb'); o.setnchannels(ch); o.setsampwidth(2); o.setframerate(SR); o.writeframes(np.clip(O[:n * SR // F], -32768, 32767).astype('<i2').tobytes()); o.close()
sel = '+'.join(f'between(n,{a},{b - 1})' for a, b in E); out = f'{sys.argv[1]}/midnight-breach-mari-lwyd-1min-9x16.mp4'
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/midnight-breach-mari-lwyd-9x16.mp4', '-i', 'build/short.wav', '-filter_complex', f"[0:v]select='{sel}',setpts=N/{F}/TB[v]", '-map', '[v]', '-map', '1:a', '-r', str(F), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-maxrate', '9000k', '-bufsize', '9000k', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], check=True)
ts = lambda x: '%02d:%02d:%02d,%03d' % (x // 3600, x % 3600 // 60, x % 60, round(x % 1 * 1000) % 1000); sec = lambda s: sum(float(v) * m for v, m in zip(s.replace(',', '.').split(':'), (3600, 60, 1)))
L = []; p = 0; src = re.findall(r'(\S+) --> (\S+)\n(.*?)(?:\n\n|\Z)', open(f'{sys.argv[1]}/midnight-breach-mari-lwyd.srt').read(), re.S)
for a, b in E:
    a, b = a / F, b / F
    for s, e, t in src:
        s, e = sec(s), sec(e)
        if min(e, b) - max(s, a) > .5 * (e - s): L.append((max(s, a) - a + p, min(e, b) - a + p, t.strip()))
    p += b - a
srt = '\n'.join(f'{i + 1}\n{ts(s)} --> {ts(e)}\n{t}\n' for i, (s, e, t) in enumerate(L)); b = f'{sys.argv[1]}/midnight-breach-mari-lwyd-1min'
open(b + '.srt', 'w').write(srt); open(b + '.vtt', 'w').write('WEBVTT\n\n' + re.sub(r'(\d),(\d{3})', r'\1.\2', srt)); print(round(n / F, 2), 's', len(L), 'lines'); print(' / '.join(t for _, _, t in L))
