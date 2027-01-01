import sys, time; ARG = sys.argv[1:]; sys.argv = ['x']; from dog3d import *; import kit3d; kit3d.TEX = ''
O = '/tmp/claude-0/s/606989560101/scratchpad/'
for nm, a, b, l in [q for q in (('side', (460, -420, 110), (0, -30, 100), 32), ('face', (-60, -560, 150), (0, -130, 150), 48), ('lie', (-260, -560, 150), (0, -60, 50), 38)) if q[0] in ARG]:
    s = kit3d.reset((450, 800), 5); start(haze=1700.); s.cycles.denoising_prefilter, s.cycles.denoising_quality = 'FAST', 'BALANCED'; t = time.time(); d = Dog(22.); print('build', time.time() - t); mesh('g', [(-9999, -9999, 0), (9999, -9999, 0), (9999, 9999, 0), (-9999, 9999, 0)], [(0, 1, 2, 3)], T('#7ac04a'))
    if nm == 'side': d.walk(.2)
    elif nm == 'lie': d.lie(1); d.eyes(.5, sad=.6); d.ears(.5, .1)
    else: d.look(-.15, .05, .12); d.mouth(.3)
    cam(a, b, l); s.render.filepath = O + 'dg_' + nm + '.png'; t = time.time(); bpy.ops.render.render(write_still=True); print('r', time.time() - t)
