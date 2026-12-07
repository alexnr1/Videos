import os
D = os.path.dirname(os.path.abspath(__file__))
src = open('/home/user/Videos/videos/2026-12-06-the-pencil-part-4/the-pencil-part-4.html').read()
def between(a, b):
    i = src.index(a); j = src.index(b, i); return src[i:j]
rd = lambda n: open(os.path.join(D, n)).read()
A = src[:src.index('// ------------------------------------------------- Part 4: one pencil again')]
Dh = between('// ======================================================= drawing helpers', 'const ZIG = ')
E1 = between('const ZIG = ', '// ------------------------------------------------- the scribble (drawn by the pencil tip')
E2 = between('// ------------------------------------------------- small extras', 'function drawCrown(')
F = between('function drawCrown(', '// ======================================================= one frame')
Hs = between('// ======================================================= sound', 'function scheduleSound(')
J = src[src.index('// ======================================================= playback'):]
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a, s.count(a)); return s.replace(a, b)
A = rep(A, '<title>The Pencil, Part 4: The Scribble</title>', '<title>The Pencil, Part 7: The Finale</title>')
A = rep(A, 'aria-label="The Pencil, Part 4: The Scribble, a stickman animation"', 'aria-label="The Pencil, Part 7: The Finale, a stickman animation"')
A = rep(A, 'The Pencil, Part 4: The Scribble. Original stickman animation', 'The Pencil, Part 7: The Finale. Original stickman animation')
A = rep(A, 'const END = 62.2, FREEZE = 57.8;', 'const END = 33.2, FREEZE = 25.95;')
I6 = open('/home/user/Videos/work/2026-12-06-the-pencil-part-6/sec_I6.js').read()
out = A + open('/home/user/Videos/work/2026-12-06-the-pencil-part-6/sec_C6.js').read() + '\n' + rd('sec_C7.js') + '\n' + Dh + E1 + open('/home/user/Videos/work/2026-12-06-the-pencil-part-6/sec_E6.js').read() + '\n' + rd('sec_E7.js') + '\n' + E2 + F + rd('sec_G7.js') + '\n' + Hs + I6[:I6.index('function scheduleSound')] + rd('sec_I7.js') + '\n' + J
dst = '/home/user/Videos/videos/2026-12-06-the-pencil-part-7'
os.makedirs(dst, exist_ok=True)
open(dst + '/the-pencil-part-7.html', 'w').write(out)
print(len(out.splitlines()), 'lines')
