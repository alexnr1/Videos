import re
M='../months/'
h=open(M+'head.html').read()
h=h.replace('Last One Standing: The Floor Is Lava','The Quiet Kid, Part 1').replace('a stickman animation','an animated story').replace('About 50 seconds','About 50 seconds')
h=re.sub(r'const END = [\d.]+, FREEZE = [\d.]+;','let END = 60, FREEZE = 57;',h)
out=h+open('story.js').read()+'\n'+open(M+'sound.js').read()+'\n'+open('sched5.js').read()+'\n'+open(M+'tail.html').read()
open('story.html','w').write(out); print(len(out))
