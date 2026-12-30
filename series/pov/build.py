#!/usr/bin/env python3
"""POV series build (no voice): beats.json -> build/timing.json, then core.js + three.js + kit.js + the episode -> build/ep.html. usage: build.py <episode dir>
Everything else (still, sweep, render, bed, mix, qa) is the shared engine in ../midnight-breach/engine. Needs work/pov/node_modules (npm i three@0.170.0 @fontsource/baloo-2)."""
import base64, json, os, re, subprocess, sys
P = os.path.dirname(os.path.abspath(__file__)); D = os.path.abspath(sys.argv[1]); E = f'{P}/../midnight-breach/engine'; N = f'{P}/../../work/pov/node_modules'; R = lambda p: open(p).read(); os.makedirs(f'{D}/build', exist_ok=True)
EP = json.loads(R(f'{D}/episode.json')); F = EP['fps']
if EP.get('clips') and os.path.exists(f'{D}/cues.json'):   # voiced (long) videos: times come from the spoken words, shots are named by cues, "size" may be [1920, 1080]
    subprocess.run([sys.executable, f'{E}/timing.py', D], check=True); T = json.loads(R(f'{D}/build/timing.json')); B = []; t = T['END']
else:
    B = json.loads(R(f'{D}/beats.json')); t = 0; cue = {}
    for b in B: cue[b['id']] = round(t, 4); t += round(b['dur'] * F) / F
    T = {'SIZE': [1080, 1920], 'NAME': EP['slug'] + '-9x16', 'END': t, 'FRAMES': round(t * F), 'FPS': F, 'CUE': cue, 'WT': {}, 'SPAN': {}, 'PIECES': [], 'CAPS': [], 'SUBS': []}
    json.dump(T, open(f'{D}/build/timing.json', 'w'))
cue = T['CUE']; ts = lambda x, c=',': '%02d:%02d:%02d%s%03d' % (x // 3600, x % 3600 // 60, x % 60, c, round(x % 1 * 1000) % 1000); L = [(cue[b['id']] + .05, cue[b['id']] + b['dur'] - .05, re.sub(r'[*|]', lambda m: ' ' if m[0] == '|' else '', b['cap'])) for b in B] or [tuple(x) for x in T['SUBS']]
SUB = f'{D}/build/subs.json'; L = [tuple(x) for x in json.loads(R(SUB))] if os.path.exists(SUB) else L   # spoken episodes write their own subtitle list (ep17-funeral/voices.py)
open(f"{D}/build/{EP['slug']}.srt", 'w').write('\n'.join(f'{i + 1}\n{ts(a)} --> {ts(b)}\n{c}\n' for i, (a, b, c) in enumerate(L))); open(f"{D}/build/{EP['slug']}.vtt", 'w').write('WEBVTT\n\n' + '\n'.join(f"{ts(a, '.')} --> {ts(b, '.')}\n{c}\n" for a, b, c in L))
th = R(f'{N}/three/build/three.module.min.js'); i = th.rindex('export{'); pairs = [p.strip().split(' as ') for p in th[i + 7:th.rindex('}')].split(',')]
th = '(function(){' + th[:i] + 'window.THREE={' + ','.join(f'{p[-1]}:{p[0]}' for p in pairs) + '};})();'
font = base64.b64encode(open(f'{N}/@fontsource/baloo-2/files/baloo-2-latin-800-normal.woff2', 'rb').read()).decode(); fs = R(f'{E}/../audio/fsched.js'); fs = fs[:fs.index('function scheduleSound')]
js = [f'window.SIZE = {json.dumps(T["SIZE"])}; const TIMING = {json.dumps(T)}, BEATS = {json.dumps(B)}, METER = {json.dumps(EP.get('meter', {}))}, FONT64 = "{font}", IMAGES = {{}}, NAMES = {{}}, EPWHO = {json.dumps(EP.get("who", {}))};', R(f'{E}/core.js'), R(f'{P}/kit.js')] + [R(f'{D}/{j}') for j in EP['js']]
for j in EP['js']: subprocess.run(['node', '--check', f'{D}/{j}'], check=True)   # syntax errors show at once
open(f'{D}/build/all.js', 'w').write('\n'.join(js)); subprocess.run(['node', '--check', f'{D}/build/all.js'], check=True)   # names used twice across files show here
snd = [R(f'{E}/../audio/sound.js'), fs, R(f'{D}/sched.js') if os.path.exists(f'{D}/sched.js') else 'function scheduleSound() {}']
chk = '\n'.join(js + snd); open(f'{D}/build/chk.js', 'w').write(chk); subprocess.run(['node', '--check', f'{D}/build/chk.js'], check=True); os.remove(f'{D}/build/chk.js')   # names that clash with the sound code
open(f'{D}/build/ep.html', 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8"></head><body style="margin:0;background:#000"><script>' + th + '</script><script>' + '\n'.join(js) + '</script><script>' + '\n'.join(snd) + '</script></body></html>'); print(f'END {t:.2f}s, {len(B)} beats')
