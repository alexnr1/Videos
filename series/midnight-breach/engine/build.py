#!/usr/bin/env python3
"""Put an episode page together: build/ep.html. usage: build.py <episode dir>   (runs timing.py first)
episode.json "rigs": files from ../midnight-breach/characters; "js": the episode's own files, in order (last one = story)."""
import base64, json, os, subprocess, sys
E = os.path.dirname(os.path.abspath(__file__)); D = os.path.abspath(sys.argv[1]); subprocess.run([sys.executable, f'{E}/timing.py', D], check=True)
R = lambda p: open(p).read(); EP = json.loads(R(f'{D}/episode.json')); fs = R(f'{E}/../audio/fsched.js'); fs = fs[:fs.index('function scheduleSound')]
IM = {}
if EP.get('busts'):   # reel portraits: SVG from characters/busts.py, embedded as images
    sys.path.insert(0, f'{E}/../characters'); import busts
    raw = {}
    for k in EP['busts']: L = []; busts.ROSTER[k][2](L.append); raw[k] = ''.join(L)
    for k, v in raw.items():
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="960" viewBox="0 0 320 320"><defs>{busts.defs()}<filter id="blur8" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter></defs>{v}</svg>'
        IM[k] = 'data:image/svg+xml;base64,' + base64.b64encode(svg.encode()).decode()
    NAMES = {k: busts.ROSTER[k][:2] for k in EP['busts']}
else: NAMES = {}
js = [f'window.SIZE = {json.dumps(EP.get("size", [1080, 1920]))}; const TIMING = {R(D + "/build/timing.json")}, FONT64 = "{base64.b64encode(open(E + "/../assets/Anton.ttf", "rb").read()).decode()}", IMAGES = {json.dumps(IM)}, NAMES = {json.dumps(NAMES)};', R(f'{E}/core.js'), R(f'{E}/kid.js'), R(f'{E}/reel.js')]
js += [R(f'{E}/../characters/{r}') for r in EP.get('rigs', [])] + [R(f'{D}/{j}') for j in EP['js']]
snd = [R(f'{E}/../audio/sound.js'), fs, R(f'{D}/sched.js') if os.path.exists(f'{D}/sched.js') else 'function scheduleSound() {}']
open(f'{D}/build/ep.html', 'w').write('<!DOCTYPE html><html><head><meta charset="utf-8"></head><body style="margin:0;background:#000"><script>' + '\n'.join(js) + '</script><script>' + '\n'.join(snd) + '</script></body></html>')
