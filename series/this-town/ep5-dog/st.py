"""st.py <outdir> <half> name[:frac] ...  quick stills. frac default .55"""
import sys, os, time, traceback; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.abspath(__file__)) + '/../../inside-3d']; import bpy, kit3d; kit3d.TEX = ''; import scenes
def quiet(f):
    sys.stdout.flush(); o = os.dup(1); n = os.open(os.devnull, 1); os.dup2(n, 1)
    try: f()
    finally: sys.stdout.flush(); os.dup2(o, 1); os.close(n)
out = sys.argv[1]; os.makedirs(out, exist_ok=True); H = int(sys.argv[2]); cur = None
for q in sys.argv[3:]:
    n, _, f = q.partition(':'); a, b = next((a, b) for m, a, b in scenes.CUT if m == n)
    try:
        if n != cur: t0 = time.time(); s = kit3d.reset((H * 9 // 16, H), 5); s.cycles.denoising_prefilter, s.cycles.denoising_quality, s.cycles.use_light_tree = 'FAST', 'BALANCED', False; up = scenes.S0[n](); cur = n; t1 = time.time() - t0
        for g in (f or '.55').split(','): k = float(g); up(k * (b - a), k); s.render.filepath = f'{out}/{n}_{int(k * 100):03d}.png'; t0 = time.time(); quiet(lambda: bpy.ops.render.render(write_still=True)); print(n, g, 'build', round(t1, 1), 'frame', round(time.time() - t0, 1), flush=True)
    except Exception: print('FAIL', n); traceback.print_exc(limit=-3); cur = None
