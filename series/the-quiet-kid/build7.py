import re
M='../months/'
h=open(M+'head.html').read()
h=h.replace('Last One Standing: The Floor Is Lava','The Quiet Kid, Part 3').replace('a stickman animation','an animated story')
h=re.sub(r'const END = [\d.]+, FREEZE = [\d.]+;','let END = 47.6, FREEZE = 44.0;',h)
s1=open('story.js').read(); s1=s1[:s1.index('// ======================================================= one frame')]
s5=open('sched5.js').read(); s5=s5[:s5.index('function scheduleSound')]
out=h+s1+(lambda x: x[:x.index('// ======================================================= one frame (Part 2)')])(open('p2.js').read())+open('p3.js').read()+'\n'+open(M+'sound.js').read()+'\n'+s5+open('sched7.js').read()+'\n'+open(M+'tail.html').read()
open('p3.html','w').write(out); print(len(out))
