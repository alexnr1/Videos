import json,subprocess
W=json.load(open('words.json'))
# clip start times (s) on the episode clock
SP=1.045
GAP={'n2':None,'n3':0.6,'n4':0.9,'n5':0.9,'h1':0.6,'n6':0.6,'n6b':4.6,'h2':0.35,'n7':0.5,'n8':0.8,'n9':1.2}
AT={'n1':0.35,'n2':5.3}
ORDER=['n1','n2','n3','n4','n5','h1','n6','n6b','h2','n7','n8','n9']
dur={k:float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'vof/{k}.mp3'])) for k in ORDER}
for a,b in zip(ORDER,ORDER[1:]):
  if b not in AT: AT[b]=round(AT[a]+dur[a]+GAP[b],3)
ks=list(AT); prev=None
for k in ks:
  if prev: assert AT[k]>=AT[prev]+dur[prev]-0.05,(k,AT[k],AT[prev]+dur[prev])
  prev=k
END=AT['n9']+dur['n9']+3.0
inp=[];flt=[]
for i,k in enumerate(ks): inp+=['-i',f'vof/{k}.mp3']; flt.append(f'[{i}]aresample=48000,adelay={int(AT[k]*1000)}:all=1[a{i}]')
flt.append(''.join(f'[a{i}]' for i in range(len(ks)))+f'amix=inputs={len(ks)}:normalize=0,apad=whole_dur={END}[o]')
subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-filter_complex',';'.join(flt),'-map','[o]','-ac','2','-t',str(END),'vo.wav'],check=True)
words=[]
for k in ks:
  for i,w in enumerate(W[k]): words.append({'c':k,'i':i,'w':w['text'],'a':round(AT[k]+w['start']/SP,3),'b':round(AT[k]+w['end']/SP,3)})
open('timeline.js','w').write(f'const END = {END:.2f};\nconst CLIP = {json.dumps(AT)};\nconst CDUR = {json.dumps({k:round(v,2) for k,v in dur.items()})};\nconst WORDS = {json.dumps(words)};\n')
print('END',END)
for k in ks: print(k, AT[k], round(AT[k]+dur[k],2))
