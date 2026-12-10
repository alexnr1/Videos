import re
T = open('/home/user/Videos/series/engine-template.html').read()
three = open('node_modules/three/build/three.module.min.js').read()
i = three.rindex('export{'); exp = three[i+7:three.rindex('}')]
pairs = []
for p in exp.split(','):
    p = p.strip(); a, b = p.split(' as ') if ' as ' in p else (p, p); pairs.append(f'{b.strip()}:{a.strip()}')
three = '(function(){' + three[:i] + 'window.THREE={' + ','.join(pairs) + '};})();'
ep = open('ep.js').read(); ep, snd = ep.split('//@SOUND')
kit = open('kit3d.js').read(); ksnd = open('kitsnd.js').read()
T = T.replace('const END = 3.0, FREEZE = 99;', re.search(r'//@END (.*)\n', ep).group(1))
a = T.index('function frame(T) {'); b = T.index('// ======================================================= sound')
T = T[:a] + kit + '\n' + ep + '\n' + T[b:]
a = T.index('function scheduleSound(T0) {   // REPLACE'); b = T.index('// ======================================================= playback')
T = T[:a] + ksnd + '\n' + snd + '\n' + T[b:]
T = T.replace('<script>\n"use strict";', '<script>' + three + '</script>\n<script>\n"use strict";', 1)
T = T.replace('<title>Stickman engine template</title>', '<title>Tiny Trouble, Part 1: We Shrank! (3D)</title>')
T = T.replace('About 1 minute', 'About 70 seconds')
open('tiny1.html', 'w').write(T); print('ok', len(T))
