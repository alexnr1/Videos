import re
h=open('head.html').read()
h=h.replace('<title>Last One Standing: The Floor Is Lava</title>','<title>Birthday Battle: The Frozen Lake</title>')
h=h.replace('aria-label="Last One Standing: The Floor Is Lava, a stickman animation"','aria-label="Birthday Battle: The Frozen Lake, a stickman animation"')
h=h.replace('Last One Standing: The Floor Is Lava Original','Birthday Battle: The Frozen Lake. Original')
h=re.sub(r'const END = [\d.]+, FREEZE = [\d.]+;','let END = 60, FREEZE = 57;',h)
open('ice_top.js') and None
js=open('ice_top.js').read()+open('ice_scene.js').read(); open('ice.js','w').write(js)
out=h+js+'\n'+open('sound.js').read()+'\n'+open('schedi.js').read()+'\n'+open('tail.html').read()
open('ice.html','w').write(out); print(len(out))
