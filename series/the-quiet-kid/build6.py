import re
M='../months/'
h=open(M+'head.html').read()
h=h.replace('Last One Standing: The Floor Is Lava','The Quiet Kid, Part 2').replace('a stickman animation','an animated story')
h=re.sub(r'const END = [\d.]+, FREEZE = [\d.]+;','let END = 45.6, FREEZE = 42.0;',h)
s1=open('story.js').read(); s1=s1[:s1.index('// ======================================================= one frame')]
s5=open('sched5.js').read(); s5=s5[:s5.index('function scheduleSound')]
out=h+s1+open('p2.js').read()+'\n'+open(M+'sound.js').read()+'\n'+s5+open('sched6.js').read()+'\n'+open(M+'tail.html').read()
open('p2.html','w').write(out); print(len(out))
