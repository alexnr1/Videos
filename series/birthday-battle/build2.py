import re
h=open('head.html').read()
h=h.replace('<title>Last One Standing: The Floor Is Lava</title>','<title>Birthday Battle: The Race</title>')
h=h.replace('aria-label="Last One Standing: The Floor Is Lava, a stickman animation"','aria-label="Birthday Battle: The Race, a stickman animation"')
h=h.replace('About 50 seconds','About 60 seconds')
h=h.replace('Last One Standing: The Floor Is Lava Original','Birthday Battle: The Race. Original')
h=re.sub(r'const END = [\d.]+, FREEZE = [\d.]+;','const END = 59.6, FREEZE = 56.4;',h)
out=h+open('race.js').read()+'\n'+open('sound.js').read()+'\n'+open('sched2.js').read()+'\n'+open('tail.html').read()
open('race.html','w').write(out); print(len(out))
