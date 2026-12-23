#!/usr/bin/env python3
"""Voice + sfx.json layers + the synth bed (build/bed.wav) -> build/final.wav at -14.5 LUFS. usage: mix.py <episode dir>
sfx.json: [{"f":"scrape","ss":2.6,"len":2,"at":"SCRAPE+0.1","gain":0.8,"lp":1800,"in":0.02,"out":0.4,"pan":-0.4,"rate":0.9,"loop":true}, ...]"""
import json, sys, os, re, subprocess as sp
from concurrent.futures import ThreadPoolExecutor
os.chdir(sys.argv[1]); T = json.load(open('build/timing.json')); EP = json.load(open('episode.json')); D = T['END']; SR = 48000
import numpy as np
def load(p, extra=()): return np.frombuffer(sp.run(['ffmpeg', '-v', 'error', '-i', p, *extra, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
def cue(x):
    if isinstance(x, (int, float)): return float(x)
    m = re.fullmatch(r'(\w+)((?:[+-][\d.]+)*)', x.replace(' ', '')); assert m and m[1] in T['CUE'], f'sfx.json: unknown cue {x!r}'
    return T['CUE'][m[1]] + sum(float(v) for v in re.findall(r'[+-][\d.]+', m[2]))
N = int(D * SR) + SR; vo = np.zeros(N, np.float32); el = np.zeros((N, 2), np.float32); ve = np.zeros((N, 2), np.float32)   # ve: layers with "voice": true (spoken lines), they duck the rest
with ThreadPoolExecutor(4) as ex:
    V = dict(zip([c['id'] for c in EP['clips']], ex.map(lambda c: load(f"assets/vo/{c['id']}.mp3"), EP['clips'])))
    SF = json.load(open('sfx.json'))
    def layer(s):
        x = load(f"assets/sfx/{s['f']}.mp3", ('-af', ','.join(([f"asetrate=44100*{s['rate']},aresample={SR}"] if 'rate' in s else []) + ([f"lowpass=f={s['lp']}"] if 'lp' in s else []) + ['anull'])))
        a = int(s.get('ss', 0) * SR); n = int((cue(s['end']) - cue(s['at']) if 'end' in s else s['len']) * SR); x = x[a:]
        if s.get('loop') and len(x) < n:   # crossfaded loop
            xf = int(.8 * SR); r = np.linspace(0, 1, xf, dtype=np.float32); y = x.copy()
            while len(y) < n: y = np.concatenate([y[:-xf], y[-xf:] * (1 - r) + x[:xf] * r, x[xf:]])
            x = y
        x = x[:n].copy(); i, o = int(s.get('in', .02) * SR), int(min(s.get('out', .4), len(x) / SR * .9) * SR)
        x[:i] *= np.linspace(0, 1, i); x[len(x) - o:] *= np.linspace(1, 0, o); return s, x * s.get('gain', 1)
    LAY = list(ex.map(layer, SF))
for p in T['PIECES']:
    x = V[p['clip']][int(p['ss'] * SR):int((p['ss'] + p['len']) * SR)].copy(); f = int(.012 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); a = int(p['at'] * SR); vo[a:a + len(x)] += x[:N - a]
for s, x in LAY:
    a = int(cue(s['at']) * SR); x = x[:max(0, N - a)]; p = s.get('pan', 0); q = ve if s.get('voice') else el; q[a:a + len(x), 0] += x * min(1, 1 - p); q[a:a + len(x), 1] += x * min(1, 1 + p)
bed = np.frombuffer(sp.run(['ffmpeg', '-v', 'error', '-i', 'build/bed.wav', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
fx = el; n = min(len(bed), N); fx[:n] += bed[:n]
# duck the effects under the voice (fast attack, slow release), soft-limit, sum
h = int(.01 * SR); vs = vo + ve.mean(1); e = np.sqrt(np.convolve(np.pad(vs ** 2, (0, -len(vs) % h)).reshape(-1, h).mean(1), np.ones(3) / 3, 'same')); g = np.empty_like(e); cur = 1.0
for i, v in enumerate(e):
    tgt = 1.0 if v < .012 else max(.34, (.012 / v) ** .45); cur += (tgt - cur) * (.5 if tgt < cur else .035); g[i] = cur
fx *= np.repeat(g, h)[:N, None]; fx = fx + ve; fx = np.tanh(fx * 1.15) / 1.15
mix = (fx + vo[:, None] * EP.get('voice_gain', 1.5))[:int(D * SR)]; fo = int(.5 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
sp.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', 'build/raw.wav'], input=mix.astype(np.float32).tobytes(), check=True)
j = sp.run(['ffmpeg', '-hide_banner', '-i', 'build/raw.wav', '-af', 'loudnorm=I=-14.5:TP=-2.6:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(j[j.rindex('{'):j.rindex('}') + 1])
def master(gain):
    sp.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/raw.wav', '-af', f'volume={gain}dB,aresample=192000,alimiter=limit={EP.get("peak", 0.7)}:level=false:attack=0.3:release=40,aresample=48000', '-c:a', 'pcm_s16le', 'build/final.wav'], check=True)
    r = sp.run(['ffmpeg', '-hide_banner', '-i', 'build/final.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+)', r)[-1])
G = -14.5 - float(j['input_i']); I, P = master(G)
if abs(I + 14.5) > .3: G += -14.5 - I; I, P = master(G)
print(f'loudness {I} LUFS, peak {P} dBFS, layers {len(LAY)}')
