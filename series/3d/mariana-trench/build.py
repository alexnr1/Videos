import json, base64, subprocess
from spec import CLIPS, CAPS, END, SRC, TAKES
T = open('/home/user/Videos/series/engine-template.html').read()
three = open('node_modules/three/build/three.module.min.js').read()
i = three.rindex('export{'); exp = three[i+7:three.rindex('}')]
pairs = []
for p in exp.split(','):
    p = p.strip(); a, b = p.split(' as ') if ' as ' in p else (p, p); pairs.append(f'{b.strip()}:{a.strip()}')
three = '(function(){' + three[:i] + 'window.THREE={' + ','.join(pairs) + '};})();'
ep, snd = open('ep.js').read().split('//@SOUND')
kit = open('kit3d.js').read()
ksnd = open('kitsnd.js').read() + '\n' + open('commonsnd.js').read()
T = T.replace('const W = 540, H = 960, G = 780;', 'const W = 960, H = 540, G = 480;')
T = T.replace('const END = 3.0, FREEZE = 99;', f'const END = {END}, FREEZE = 99;')
data = f'const CAPS = {json.dumps(CAPS)};\n'
a = T.index('function frame(T) {'); b = T.index('// ======================================================= sound')
T = T[:a] + data + kit + '\n' + ep + '\n' + T[b:]
a = T.index('function scheduleSound(T0) {   // REPLACE'); b = T.index('// ======================================================= playback')
T = T[:a] + ksnd + '\n' + snd + '\n' + T[b:]
T = T.replace('<script>\n"use strict";', '<script>' + three + '</script>\n<script>\n"use strict";', 1)
T = T.replace('<title>Stickman engine template</title>', '<title>What If You Fell Into the Mariana Trench?</title>')
import os
if not os.path.exists('vo.wav') or os.path.getmtime('vo.wav') < os.path.getmtime('spec.py'):
    f = []
    for i, (k, a, b, at, idx) in enumerate(CLIPS):
        f.append(f"[{TAKES.index(k)}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b-a-0.08:.3f}:d=0.08,adelay={int(at*1000)}[c{i}]")
    f.append(''.join(f'[c{i}]' for i in range(len(CLIPS))) + f"amix=inputs={len(CLIPS)}:normalize=0,apad,atrim=0:{END}[o]")
    cmd = ['ffmpeg', '-y', '-loglevel', 'error'] + sum([['-i', SRC[k]] for k in TAKES], []) + ['-filter_complex', ';'.join(f), '-map', '[o]', '-ar', '48000', '-ac', '1', 'vo.wav']
    subprocess.run(cmd, check=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'vo.wav', '-ac', '1', '-b:a', '48k', 'vo.mp3'], check=True)
vo = base64.b64encode(open('vo.mp3', 'rb').read()).decode()
k = T.index('// ======================================================= playback')
T = T[:k] + 'window.VO_B64 = "' + vo + '";\n' + T[k:]
open('trench.html', 'w').write(T); print('ok', len(T) // 1024, 'KB', 'END', END)
