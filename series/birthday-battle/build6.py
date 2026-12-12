import re
h=open('head.html').read()
h=h.replace('<title>Last One Standing: The Floor Is Lava</title>','<title>Birthday Battle: The Volcano</title>')
h=h.replace('aria-label="Last One Standing: The Floor Is Lava, a stickman animation"','aria-label="Birthday Battle: The Volcano, a stickman animation"')
h=h.replace('Last One Standing: The Floor Is Lava Original','Birthday Battle: The Volcano. Original')
h=re.sub(r'const END = [\d.]+, FREEZE = [\d.]+;','let END = 60, FREEZE = 57;',h)
out=h+open('volcano.js').read()+'\n'+open('sound.js').read()+'\n'+open('sched6.js').read()+'\n'+open('tail.html').read()
open('volcano.html','w').write(out); print(len(out))
