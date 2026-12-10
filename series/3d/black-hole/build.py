import json, base64
C = json.load(open('caps.json')); CAPS, END = C['CAPS'], C['END']
T = open('/home/user/Videos/series/engine-template.html').read()
three = open('node_modules/three/build/three.module.min.js').read()
i = three.rindex('export{'); exp = three[i+7:three.rindex('}')]
pairs = []
for p in exp.split(','):
    p = p.strip(); a, b = p.split(' as ') if ' as ' in p else (p, p); pairs.append(f'{b.strip()}:{a.strip()}')
three = '(function(){' + three[:i] + 'window.THREE={' + ','.join(pairs) + '};})();'
ep, snd = open('ep.js').read().split('//@SOUND')
ep = ep.replace('@HELPERS@', open('helpers.js').read())
kit = open('kit3d.js').read()
ksnd = open('kitsnd.js').read() + '\n' + open('commonsnd.js').read()
for old, new in [('const W = 540, H = 960, G = 780;', 'const W = 960, H = 540, G = 480;'), ('const END = 3.0, FREEZE = 99;', f'const END = {END}, FREEZE = 99;'),
                 ('<title>Stickman engine template</title>', '<title>What If You Fell Into a Black Hole?</title>')]:
    assert old in T, old; T = T.replace(old, new)
data = f'const CAPS = {json.dumps(CAPS)};\n'
a = T.index('function frame(T) {'); b = T.index('// ======================================================= sound')
T = T[:a] + data + kit + '\n' + ep + '\n' + T[b:]
a = T.index('function scheduleSound(T0) {   // REPLACE'); b = T.index('// ======================================================= playback')
T = T[:a] + ksnd + '\n' + snd + '\n' + T[b:]
T = T.replace('<script>\n"use strict";', '<script>' + three + '</script>\n<script>\n"use strict";', 1)
vo = base64.b64encode(open('vo.mp3', 'rb').read()).decode()
k = T.index('// ======================================================= playback')
T = T[:k] + 'window.VO_B64 = "' + vo + '";\n' + T[k:]
open('blackhole.html', 'w').write(T); print('ok', len(T) // 1024, 'KB', 'END', END)
