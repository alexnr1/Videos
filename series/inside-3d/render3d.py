"""render3d.py <ep> still <outdir> t t t ...      single frames, half size
   render3d.py <ep> run <scene|all> [i/n]         every frame of a scene to build/f/00000.png (skips finished ones)"""
import sys, os, time; H = os.path.dirname(os.path.abspath(__file__)); ep = os.path.join(H, sys.argv[1]); sys.path[:0] = [H, ep]
import bpy, kit3d; kit3d.TEX = f'{ep}/build/flesh.png'; import scenes; FPS = 24; at = lambda t: next((c for c in scenes.CUT if c[1] <= t < c[2]), scenes.CUT[-1])
def quiet(f):
    sys.stdout.flush(); o = os.dup(1); n = os.open(os.devnull, 1); os.dup2(n, 1)
    try: f()
    finally: sys.stdout.flush(); os.dup2(o, 1); os.close(n)
if sys.argv[2] in ('still', 'small'):
    out = sys.argv[3]; os.makedirs(out, exist_ok=True); cur = None
    for t in map(float, sys.argv[4:]):
        n = at(t)[0]
        if n != cur: s = kit3d.reset(*(((360, 640), 24) if sys.argv[2] == 'still' else ((180, 320), 8))); up = scenes.SC[n](); cur = n
        up(t); s.render.filepath = f'{out}/{t:06.2f}.png'; t0 = time.time(); quiet(lambda: bpy.ops.render.render(write_still=True)); print(n, t, round(time.time() - t0, 1), 's', flush=True)
else:
    os.makedirs(f'{ep}/build/f', exist_ok=True)
    for n, a, b in scenes.CUT:
        if sys.argv[3] not in ('all', n): continue
        s = kit3d.reset((720, 1280), 5); s.cycles.denoising_prefilter, s.cycles.denoising_quality, s.cycles.use_light_tree = 'FAST', 'BALANCED', False; up = scenes.SC[n]()
        for i in range(round(a * FPS), round(b * FPS)):
            p = f'{ep}/build/f/{i:05d}.png'
            if os.path.exists(p): continue
            up(i / FPS); w = f'{ep}/build/w_{n}.png'; s.render.filepath = w; quiet(lambda: bpy.ops.render.render(write_still=True)); os.replace(w, p)   # only whole frames get a number
        print('done', n, time.strftime('%H:%M:%S'), flush=True)
