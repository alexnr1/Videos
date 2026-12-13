import re
h=open('head.html').read()
h=h.replace('<title>Last One Standing: The Floor Is Lava</title>','<title>Birthday Battle: The Pirate Ship</title>')
h=h.replace('aria-label="Last One Standing: The Floor Is Lava, a stickman animation"','aria-label="Birthday Battle: The Pirate Ship, a stickman animation"')
h=h.replace('Last One Standing: The Floor Is Lava Original','Birthday Battle: The Pirate Ship. Original')
h=re.sub(r'const END = [\d.]+, FREEZE = [\d.]+;','let END = 60, FREEZE = 57;',h)
out=h+open('pirate.js').read()+'\n'+open('sound.js').read()+'\n'+open('schedp.js').read()+'\n'+open('tail.html').read()
open('pirate.html','w').write(out); print(len(out))
