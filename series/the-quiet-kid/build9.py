import re
M='../../work/months/'
h=open(M+'head.html').read()
h=h.replace('Last One Standing: The Floor Is Lava','The Quiet Kid, Part 5').replace('a stickman animation','an animated story')
h=re.sub(r'const END = [\d.]+, FREEZE = [\d.]+;','let END = 48.2, FREEZE = 44.6;',h)
s1=open('story.js').read(); s1=s1[:s1.index('// ======================================================= one frame')]
p2=open('p2.js').read(); p2=p2[:p2.index('// ======================================================= one frame (Part 2)')]
p3=open('p3.js').read(); p3=p3[p3.index('function gymBack'):p3.index('const CUTS3')]
s5=open('sched5.js').read(); s5=s5[:s5.index('function scheduleSound')]
p4=open('p4.js').read(); p4=p4[:p4.index('const CUTS4')]
out=h+s1+p2+p3+p4+open('p5.js').read()+'\n'+open(M+'sound.js').read()+'\n'+s5+open('sched9.js').read()+'\n'+open(M+'tail.html').read()
open('/home/user/Videos/work/qk5/p5.html','w').write(out); print(len(out))
