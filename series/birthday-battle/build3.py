import re
h=open('head.html').read()
h=h.replace('<title>Last One Standing: The Floor Is Lava</title>','<title>Birthday Battle: The Facility</title>')
h=h.replace('aria-label="Last One Standing: The Floor Is Lava, a stickman animation"','aria-label="Birthday Battle: The Facility, a stickman animation"')
h=h.replace('About 50 seconds','About 60 seconds')
h=h.replace('Last One Standing: The Floor Is Lava Original','Birthday Battle: The Facility. Original')
h=re.sub(r'const END = [\d.]+, FREEZE = [\d.]+;','let END = 60, FREEZE = 57;',h)
out=h+open('facility.js').read()+'\n'+open('sound.js').read()+'\n'+open('sched3.js').read()+'\n'+open('tail.html').read()
open('facility.html','w').write(out); print(len(out))
