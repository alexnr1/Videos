#!/usr/bin/env python3
"""build/world.bin + light + runs -> one page (build/ep.html). usage: build.py <episode dir>"""
import base64, json, os, subprocess, sys
P = os.path.dirname(os.path.abspath(__file__)); D = os.path.abspath(sys.argv[1]); N = f'{P}/../../work/pov/node_modules'; R = lambda p: open(p).read(); b = lambda p: base64.b64encode(open(p, 'rb').read()).decode(); B = f'{D}/build/'
th = R(f'{N}/three/build/three.module.min.js'); i = th.rindex('export{'); pairs = [p.strip().split(' as ') for p in th[i + 7:th.rindex('}')].split(',')]; th = '(function(){' + th[:i] + 'window.THREE={' + ','.join(f'{p[-1]}:{p[0]}' for p in pairs) + '};})();'
data = {'world': b(B + 'world.bin'), 'runs': b(B + 'runs.bin'), 'atlas': b(B + 'atlas.png'), 'emis': b(B + 'atlas_e.png'), 'light': b(B + 'light.png')}
fl = R(f'{D}/film.js'); js = R(f'{P}/game.js') + '\n' + (R(f'{P}/common.js') + '\n' if 'uses common.js' in fl[:200] else '') + fl; open(B + 'all.js', 'w').write(js); subprocess.run(['node', '--check', B + 'all.js'], check=True)
open(B + 'ep.html', 'w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>@font-face{{font-family:PX;src:url(data:font/woff2;base64,{b(f"{N}/@fontsource/silkscreen/files/silkscreen-latin-700-normal.woff2")})}}</style></head><body style="margin:0;background:#000"><script>{th}</script><script>const R={R(B + "runs.json")},DATA={json.dumps(data)};</script><script>(function(){{{js}}})();</script></body></html>'); print('page', round(os.path.getsize(B + 'ep.html') / 1e6, 1), 'MB')
