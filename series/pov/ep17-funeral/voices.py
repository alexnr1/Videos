#!/usr/bin/env python3
"""Where every spoken line sits: one table -> captions + mouths (build/say.js), subtitles (subs.json), voice layers in sfx.json. usage: python3 voices.py (before build.py)"""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs('build', exist_ok=True)
# who, file, cue, offset, ss, len, gain, extra, [[caption, start, end] in clip time]
L = [
('mum', 'v_mum', 'HOOK', .45, .80, 3.03, 2.6, {}, [['Goodbye,', .88, 1.44], ['Adam...', 1.52, 2.4], ['my sweet', 2.6, 3.2], ['boy.', 3.28, 3.8]]),
('ben', 'v_ben', 'NOTME', .22, .08, 1.35, 1.9, {}, [["I'm not", .16, .64], ['*Adam.*', .72, 1.3]]),
('ben', 'v_ben', 'TWIN', .1, 2.7, 4.1, 1.9, {}, [["That's", 2.86, 2.98], ['Adam.', 3.0, 3.76], ['My *twin.*', 4.08, 5.08], ["And that's", 5.56, 5.9], ['*my jacket.*', 5.92, 6.7]]),
('ben', 'v_ben', 'STUCK', .55, 7.6, 1.4, 1.9, {}, [["Why can't", 7.76, 8.2], ['I *move?*', 8.24, 8.9]]),
('lily', 'v_lily', 'WRONG', .0, .05, 3.5, 1.7, {'rate': 1.06}, [['Daddy?', .16, .8], ['Why is', 1.12, 1.6], ['your watch', 1.72, 2.16], ['on the', 2.24, 2.42], ['*wrong hand?*', 2.48, 3.4]]),
('adam', 'v_adam', 'NOTNOW', .15, .06, 1.35, 1.7, {}, [['Not now,', .16, .66], ['sweetheart.', .72, 1.34]]),
('wife', 'v_wife', 'DOG', .8, .15, 3.6, 2.4, {}, [["That's", .24, .7], ['strange.', .76, 1.5], ['He never', 1.84, 2.4], ['*growls*', 2.52, 2.76], ['at you, Ben.', 2.8, 3.7]]),
('adam', 'v_adam', 'WHISPER', .6, 2.45, 3.75, 2.2, {}, [['You always', 2.56, 3.12], ['had the', 3.2, 3.46], ['better life,', 3.52, 4.2], ['Ben.', 4.24, 4.7], ['*My turn.*', 5.52, 6.2]]),
('ben', 'v_pan', 'LID', .62, .1, 2.35, 1.7, {}, [['No.', .16, .9], ['No, no,', 1.0, 1.65], ['no, *NO!*', 1.7, 2.4]]),
('ben', 'v_pan', 'SOIL', .1, 3.45, 2.7, 1.7, {}, [['Come on...', 3.52, 4.36], ['move.', 4.6, 5.28], ['*MOVE!*', 5.45, 6.15]]),
('ben', 'v_ben', 'NOTE', 1.2, 9.95, 4.32, 1.9, {}, [['He owed', 10.2, 10.52], ['them money.', 10.6, 11.4], ['So he', 11.8, 12.2], ['made sure...', 12.24, 13.2], ['*Adam died.*', 13.4, 14.3]]),
('ben', 'v_pan', 'LEAVE', .55, 7.6, 2.6, 2.2, {'lp': 2300}, [['*HELP!*', 7.7, 8.06], ["I'm ALIVE!", 8.08, 9.0], ["I'm down", 9.02, 9.44], ['here!', 9.48, 10.2]]),
('lily', 'v_lily', 'DADDY', .2, 4.95, 3.21, 1.9, {'rate': 1.06}, [['Daddy?', 5.0, 5.75], ['Is that you', 6.5, 7.38], ['*in there?*', 7.42, 8.2]]),
('adam', 'v_adam', 'STEPS', 1.15, 7.15, 2.21, 1.9, {}, [['Lily.', 7.24, 7.95], ['Come away', 8.3, 8.68], ['from there.', 8.7, 9.44]]),
]
B = json.load(open('beats.json')); cue = {}; t = 0
for b in B: cue[b['id']] = t; t += round(b['dur'] * 30) / 30
S = json.load(open('sfx.json')) if os.path.exists('sfx.json') else []; S = [s for s in S if not s.get('voice')]; say = []; subs = []
for who, f, c, off, ss, n, g, ex, W in L:
    r = ex.get('rate', 1); S.append({'f': f, 'ss': round(ss / r, 3), 'at': f'{c}+{off}', 'gain': g, 'len': round(n / r, 3), 'out': .06, 'voice': True, **ex}); T0 = cue[c] + off
    q = [[w, round(T0 + (a - ss) / r, 3), round(T0 + (b - ss) / r, 3)] for w, a, b in W]; say.append([who, c, q]); subs.append([q[0][1], q[-1][2] + .15, ' '.join(w for w, *_ in W).replace('*', '')])
for b in B:
    if b['cap']: subs.append([cue[b['id']] + .05, cue[b['id']] + b['dur'] - .05, b['cap'].replace('*', '').replace('|', ' ')])
a = cue['CHOICE']; subs.append([a + .9, a + 4.7, 'What do you do? 1: shout. 2: stay quiet. Comment 1 or 2.'])
json.dump(S, open('sfx.json', 'w'), indent=0); open('build/say.js', 'w').write('const SAYS = ' + json.dumps(say) + ';\n'); json.dump(sorted(subs), open('build/subs.json', 'w')); print(f'{len(L)} lines, {t:.1f}s')
