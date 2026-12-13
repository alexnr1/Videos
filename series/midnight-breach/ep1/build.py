import json, base64, os
M='/home/user/Videos/work/months/'; ST='/home/user/Videos/work/story/'; LY='/home/user/Videos/work/cells/layers/'
d=json.load(open('vt.json'))
names=['w_bg','w_ring','w_bulbs0','w_bulbs1','w_hot','w_hub','w_head','stamp','wrong','sky','street','light','cst','jdive','jdive_cool','zface','zclaw','fin_bg','fin_eyes','seal','grade','redvig']
src={n:'data:image/png;base64,'+base64.b64encode(open(LY+n+'.png','rb').read()).decode() for n in names}
src['cell']='data:image/png;base64,'+base64.b64encode(open('/home/user/Videos/work/cells/preview.png','rb').read()).decode()
font=base64.b64encode(open('/home/user/Videos/work/legend/font/package/files/anton-latin-400-normal.woff2','rb').read()).decode()
s5=open(ST+'sched5.js').read(); s5=s5[:s5.index('function scheduleSound')]
head=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><title>Midnight Breach 1</title><style>@font-face{{font-family:Anton;src:url(data:font/woff2;base64,{font}) format('woff2');}}
body{{margin:0;background:#000}} canvas{{display:block}} .fw{{font-family:Anton;position:absolute;left:-999px}}</style></head><body><div class="fw">BREACH</div><canvas id="c" width="540" height="960"></canvas><script>
const cv=document.getElementById('c'); let ctx=cv.getContext('2d'); let SC=1;
const SRC={json.dumps(src)};
const VT={json.dumps(d['VT'])}; const CH={json.dumps(d['CH'])}; const END={d['END']};
'''
out=head+open('ep.js').read()+'\n'+open(M+'sound.js').read()+'\n'+s5+'\n'+open('sched.js').read()+'\n</script></body></html>'
open('ep.html','w').write(out); print(len(out)//1e6,'MB')
