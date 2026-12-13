import re
h=open('head.html').read()
h=h.replace('<title>Last One Standing: The Floor Is Lava</title>','<title>Birthday Battle: The Haunted Hospital</title>')
h=h.replace('aria-label="Last One Standing: The Floor Is Lava, a stickman animation"','aria-label="Birthday Battle: The Haunted Hospital, a stickman animation"')
h=h.replace('Last One Standing: The Floor Is Lava Original','Birthday Battle: The Haunted Hospital. Original')
h=re.sub(r'const END = [\d.]+, FREEZE = [\d.]+;','let END = 60, FREEZE = 57;',h)
open('hosp_top.js') and None
js=open('hosp_top.js').read()+open('hosp_scene.js').read(); open('hospital.js','w').write(js)
out=h+js+'\n'+open('sound.js').read()+'\n'+open('schedh.js').read()+'\n'+open('tail.html').read()
open('hospital.html','w').write(out); print(len(out))
