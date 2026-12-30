"""render3d.py <ep> still <outdir> t t t ...      single frames, half size
   render3d.py <ep> run <scene|all> [i/n]         every frame of a scene to build/f/00000.png (skips finished ones)"""
import sys, os, time; H = os.path.dirname(os.path.abspath(__file__)); ep = os.path.join(H, sys.argv[1]); sys.path[:0] = [H, ep]
import bpy, kit3d; kit3d.TEX = f'{ep}/build/flesh.png'; import scenes; FPS = int(os.environ.get('FPS', 24)); FD = 'f' if FPS == 24 else f'f{FPS}'; at = lambda t: next((c for c in scenes.CUT if c[1] <= t < c[2]), scenes.CUT[-1])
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
else:   # run scene|all; key t t t = the same final frames, but only at those times (check these before the long render)
    os.makedirs(f'{ep}/build/{FD}', exist_ok=True); KEY = {round(float(t) * FPS) for t in sys.argv[3:]} if sys.argv[2] == 'key' else None
    for n, a, b in scenes.CUT:
        if KEY is not None:
            if not any(round(a * FPS) <= k < round(b * FPS) for k in KEY): continue
        elif sys.argv[3] not in ('all', n): continue
        s = kit3d.reset((720, 1280), int(os.environ.get('SPP', 5))); s.cycles.denoising_prefilter, s.cycles.denoising_quality, s.cycles.use_light_tree = 'FAST', 'BALANCED', False; up = scenes.SC[n](); s.world.cycles.sampling_method = 'NONE' if os.environ.get('SPP') else s.world.cycles.sampling_method
        for i in range(round(a * FPS), round(b * FPS)):
            p = f'{ep}/build/{FD}/{i:05d}.png'
            if KEY is not None and i not in KEY: continue
            if os.path.exists(p) or i % int(os.environ.get('STEP', 1)): continue   # STEP=2: every other frame first, the rest later
            up(i / FPS); w = f'{ep}/build/w_{n}.png'; s.render.filepath = w; quiet(lambda: bpy.ops.render.render(write_still=True)); os.replace(w, p); KEY is not None and print(i / FPS, time.strftime('%H:%M:%S'), flush=True)   # only whole frames get a number
        print('done', n, time.strftime('%H:%M:%S'), flush=True)
