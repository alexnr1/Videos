#!/usr/bin/env python3
"""1-minute cut of a finished episode. usage: short.py <episode dir> <videos/... dir> "A:B C:D ..."   ranges of cues to KEEP (a cue may have +0.1 / -0.1; START and END exist)
Cuts land on shot changes, 60 ms sound crossfades. Writes <slug>-1min-9x16.mp4 + .srt/.vtt next to the full video. Then listen: check the words with whisper."""
import json, os, re, subprocess, sys, wave, numpy as np
D, O_, R = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]), sys.argv[3].split(); os.chdir(D)
T = json.load(open('build/timing.json')); C = {**T['CUE'], 'START': 0, 'END': T['END']}; F = T['FPS']; SR = 48000; slug = json.load(open('episode.json'))['slug']
def at(q): m = re.fullmatch(r'(\w+?)([+-][\d.]+)?', q); return C[m[1]] + float(m[2] or 0)
E = [tuple(int(np.ceil(at(q) * F - .001)) for q in r.split(':')) for r in R]; assert all(a < b for a, b in E) and all(x[1] <= y[0] for x, y in zip(E, E[1:]))
w = wave.open('build/final.wav'); assert w.getframerate() == SR; ch = w.getnchannels(); A = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, ch).astype(float)
X = int(.03 * SR); n = sum(b - a for a, b in E); O = np.zeros((n * SR // F + X, ch)); p = 0
for i, (a, b) in enumerate(E):
    s0, s1 = a * SR // F, b * SR // F; lo = max(0, s0 - X) if i else s0; seg = A[lo:s1 + X].copy(); k = np.sin(np.linspace(0, np.pi / 2, 2 * X))[:, None]
    if i: seg[:2 * X] *= k
    if i < len(E) - 1: seg[-2 * X:] *= k[::-1]
    q = p - (s0 - lo); m = min(len(seg), len(O) - q); O[q:q + m] += seg[:m]; p += (b - a) * SR // F
o = wave.open('build/short.wav', 'wb'); o.setnchannels(ch); o.setsampwidth(2); o.setframerate(SR); o.writeframes(np.clip(O[:n * SR // F], -32768, 32767).astype('<i2').tobytes()); o.close()
sel = '+'.join(f'between(n,{a},{b - 1})' for a, b in E); out = f'{O_}/{slug}-1min-9x16.mp4'
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f"build/{T['NAME']}.mp4", '-i', 'build/short.wav', '-filter_complex', f"[0:v]select='{sel}',setpts=N/{F}/TB[v]", '-map', '[v]', '-map', '1:a', '-r', str(F), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-maxrate', '9000k', '-bufsize', '9000k', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], check=True)
ts = lambda x: '%02d:%02d:%02d,%03d' % (x // 3600, x % 3600 // 60, x % 60, round(x % 1 * 1000) % 1000); L = []; p = 0
for a, b in E:
    a, b = a / F, b / F
    for s, e, t in T['SUBS']:
        if min(e, b) - max(s, a) > .5 * (e - s): L.append((max(s, a) - a + p, min(e, b) - a + p, t.strip()))
    p += b - a
srt = '\n'.join(f'{i + 1}\n{ts(s)} --> {ts(e)}\n{t}\n' for i, (s, e, t) in enumerate(L)); q = f'{O_}/{slug}-1min'
open(q + '.srt', 'w').write(srt); open(q + '.vtt', 'w').write('WEBVTT\n\n' + re.sub(r'(\d),(\d{3})', r'\1.\2', srt)); print(round(n / F, 2), 's', len(L), 'lines'); print(' / '.join(t for _, _, t in L)); print('joins at', [round(sum(b - a for a, b in E[:i]) / F, 2) for i in range(1, len(E))])
