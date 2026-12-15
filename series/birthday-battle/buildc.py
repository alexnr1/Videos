import re
h=open('head.html').read()
h=h.replace('<title>Last One Standing: The Floor Is Lava</title>','<title>Zodiac Battle: The Burning Castle</title>')
h=h.replace('aria-label="Last One Standing: The Floor Is Lava, a stickman animation"','aria-label="Zodiac Battle: The Burning Castle, a stickman animation"')
h=h.replace('Last One Standing: The Floor Is Lava Original','Zodiac Battle: The Burning Castle. Original')
h=re.sub(r'const END = [\d.]+, FREEZE = [\d.]+;','let END = 60, FREEZE = 57;',h)
open('castle_top.js') and None
js=open('castle_top.js').read()+open('castle_scene.js').read(); open('castle.js','w').write(js)
out=h+js+'\n'+open('sound.js').read()+'\n'+open('schedc.js').read()+'\n'+open('tail.html').read()
open('castle.html','w').write(out); print(len(out))
