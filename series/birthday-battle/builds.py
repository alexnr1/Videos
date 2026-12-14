import re
h=open('head.html').read()
h=h.replace('<title>Last One Standing: The Floor Is Lava</title>','<title>Birthday Battle: The Sinking Submarine</title>')
h=h.replace('aria-label="Last One Standing: The Floor Is Lava, a stickman animation"','aria-label="Birthday Battle: The Sinking Submarine, a stickman animation"')
h=h.replace('Last One Standing: The Floor Is Lava Original','Birthday Battle: The Sinking Submarine. Original')
h=re.sub(r'const END = [\d.]+, FREEZE = [\d.]+;','let END = 60, FREEZE = 57;',h)
open('sub_top.js') and None
js=open('sub_top.js').read()+open('sub_scene.js').read(); open('sub.js','w').write(js)
out=h+js+'\n'+open('sound.js').read()+'\n'+open('scheds.js').read()+'\n'+open('tail.html').read()
open('sub.html','w').write(out); print(len(out))
