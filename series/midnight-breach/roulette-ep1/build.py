import re,sys,base64
H=open('/home/user/Videos/work/months/head.html').read().split('\n')
head='\n'.join(H[:44])
font=base64.b64encode(open('/home/user/Videos/work/legend/font/package/files/anton-latin-400-normal.woff2','rb').read()).decode()
head=head.replace('</style>',"@font-face{font-family:Anton;src:url(data:font/woff2;base64,%s) format('woff2');}\n</style>"%font)
head=head.replace('Last One Standing: The Floor Is Lava','Midnight Breach: The Slit-Mouthed Woman').replace('About 50 seconds','About 3 minutes')
pre='\n'.join(l for l in H[47:78] if not l.startswith('const END'))
files=sys.argv[2:] if len(sys.argv)>2 else ['timeline.js','rl_rigs.js','rl_scenes.js']
js='\n'.join(open(f).read() for f in files)
snd=open('/home/user/Videos/work/months/sound.js').read()+'\n'+(open('sched.js').read() if 'test' not in sys.argv[1] else 'function scheduleSound(){}')
out=head+'\n'+pre+'\n'+js+'\n'+snd+'\n'+open('/home/user/Videos/work/months/tail.html').read()
open(sys.argv[1],'w').write(out); print(len(out))
