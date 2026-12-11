import re
h=open('head.html').read()
h=h.replace('<title>Last One Standing: The Floor Is Lava</title>','<title>Birthday Battle: The Sweeper</title>')
h=h.replace('aria-label="Last One Standing: The Floor Is Lava, a stickman animation"','aria-label="Birthday Battle, Episode 1: The Sweeper, a stickman animation"')
h=h.replace('About 50 seconds','About 40 seconds')
h=h.replace('Last One Standing: The Floor Is Lava Original','Birthday Battle, Episode 1: The Sweeper. Original')
h=re.sub(r'const END = [\d.]+, FREEZE = [\d.]+;','const END = 38.6, FREEZE = 35.0;',h)
assert 'END = 38.6' in h
out=h+open('ep.js').read()+'\n'+open('sound.js').read().replace('function scheduleSound','function scheduleSoundOld')+'\n'+open('sched.js').read()+'\n'+open('tail.html').read()
open('months.html','w').write(out)
print(len(out))
