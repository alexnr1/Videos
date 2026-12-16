import json, sys
C = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'timing.json')); END = C['END']
T = open('/home/user/Videos/series/engine-template.html').read()
B = '/home/user/Videos/work/blackout2/'
ep = open(B + 'ep_head.js').read() + open(B + 'ep_lib.js').read() + ''.join(open(f).read() for f in ['p_sets.js', 'p_world.js', 'p_world2.js', 'p_world3.js', 'p_world4.js', 'p_shots.js'])
snd = open('p_sound.js').read().replace('//@SOUND', '')
for old, new in [('const W = 540, H = 960, G = 780;', 'const W = 960, H = 540, G = 480;'), ('const END = 3.0, FREEZE = 99;', f'const END = {END}, FREEZE = 99;'),
                 ('<title>Stickman engine template</title>', '<title>Fall Asleep in Pompeii</title>')]:
    assert old in T, old; T = T.replace(old, new)
data = f"const EV = {json.dumps(C.get('EV', {}))};\nconst LINES = {json.dumps(C['LINES'])};\nconst CAPS = [];\n"
a = T.index('function frame(T) {'); b = T.index('// ======================================================= sound')
T = T[:a] + data + ep + '\n' + T[b:]
a = T.index('function scheduleSound(T0) {   // REPLACE'); b = T.index('// ======================================================= playback')
T = T[:a] + snd + '\n' + T[b:]
open('pompeii.html', 'w').write(T); print('ok', len(T) // 1024, 'KB END', END)
