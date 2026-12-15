import json
C = json.load(open('timing.json')); END = C['END']
T = open('/home/user/Videos/series/engine-template.html').read()
ep, snd = open('ep.js').read().split('//@SOUND')
for old, new in [('const W = 540, H = 960, G = 780;', 'const W = 960, H = 540, G = 480;'), ('const END = 3.0, FREEZE = 99;', f'const END = {END}, FREEZE = 99;'),
                 ('<title>Stickman engine template</title>', '<title>What If Earth Stopped Spinning?</title>')]:
    assert old in T, old; T = T.replace(old, new)
data = f"const EV = {json.dumps(C['EV'])};\nconst LINES = {json.dumps(C['LINES'])};\nconst CAPS = {json.dumps(C['CAPS'])};\n"
a = T.index('function frame(T) {'); b = T.index('// ======================================================= sound')
T = T[:a] + data + ep + '\n' + T[b:]
a = T.index('function scheduleSound(T0) {   // REPLACE'); b = T.index('// ======================================================= playback')
T = T[:a] + snd + '\n' + T[b:]
open('earth.html', 'w').write(T); print('ok', len(T) // 1024, 'KB END', END)
