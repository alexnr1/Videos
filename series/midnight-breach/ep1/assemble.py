import soundfile as sf, numpy as np, json, re, librosa
from faster_whisper import WhisperModel
SR=24000; L=json.load(open('lines.json')); ids=[x['id'] for x in L]; TXT={x['id']:x['text'] for x in L}
RED={'l01':'breached thirteen','l02':'jack','l03':'rooftops leap','l04':'red fire','l05':'blue flame','l06':'claws metal','l07':'run','l08':'wrong','l09':'witnesses','l10':'light scream','l11':'lamps dark','l12':'contained','l13':'now'}
GAP={'l01':0.55,'l02':0.35,'l03':0.3,'l04':0.3,'l05':0.3,'l06':0.5,'l07':0.25,'l08':0.5,'l09':0.2,'l10':0.35,'l11':0.6,'l12':0.4}
m=WhisperModel('base.en',device='cpu',compute_type='int8')
t=0.2; VT={}; WT={}; CH=[]; segs=[]
for i in ids:
    a,_=sf.read(f'vp/{i}.wav'); idx=np.where(np.abs(a)>0.02)[0]; a=a[max(0,idx[0]-720):idx[-1]+2400]
    a16=librosa.resample(a.astype(np.float32),orig_sr=SR,target_sr=16000); ws,_=m.transcribe(a16,word_timestamps=True,condition_on_previous_text=False)
    W=[(w.start,w.end,w.word.strip()) for s in ws for w in s.words]
    # map script words to whisper times by character fraction
    sw=TXT[i].replace('...','… ').split(); tot=sum(len(re.sub(r'\W','',x)) for x in sw); wtot=sum(len(re.sub(r'\W','',x[2])) for x in W) or 1
    cum=[]; c=0
    for x in W: cum.append(c/wtot); c+=len(re.sub(r'\W','',x[2]))
    st=[]; c=0
    for x in sw:
        f=c/tot; j=max([k for k in range(len(W)) if cum[k]<=f+1e-6] or [0]); seg0=W[j]; nxt=cum[j+1] if j+1<len(W) else 1
        frac=(f-cum[j])/max(1e-6,nxt-cum[j]); st.append(t+seg0[0]+(seg0[1]-seg0[0])*min(frac,1)); c+=len(re.sub(r'\W','',x))
    endt=t+(W[-1][1] if W else len(a)/SR)
    VT[i]=[round(t+(W[0][0] if W else 0),3), round(endt,3)]; WT[i]=[round(x,3) for x in st]
    reds=set(RED.get(i,'').split()); cur=[]
    def flush(k_end):
        if cur: CH.append({'id':i,'s':cur[0][1],'txt':' '.join(('*'+w+'*') if re.sub(r'[^a-z]','',w.lower()) in reds else w for w,_ in cur).upper()})
    phrases=[]; ph=[]
    for k,(w,s0) in enumerate(zip(sw,st)):
        ph.append((w,s0))
        if re.search(r'[.,!?…]$',w) or k==len(sw)-1: phrases.append(ph); ph=[]
    for ph in phrases:
        n=len(ph); kk=-(-n//3); sizes=[n//kk+(1 if j<n%kk else 0) for j in range(kk)]; p=0
        for z in sizes: cur=ph[p:p+z]; flush(0); p+=z
        cur=[]
    segs.append((t,a)); t+=len(a)/SR+GAP.get(i,0.32)
for k,c in enumerate(CH): c['s']=round(c['s'],3); n=CH[k+1]['s'] if k+1<len(CH) else None; c['e']=round(min(n, c['s']+1.6) if n and n-c['s']<1.6 else c['s']+1.2,3)
FREEZE=round(VT['l13'][1]+1.15,2); END=FREEZE
REP=[('CELL THIRTEEN','CELL *13*'),('CELL *THIRTEEN*','CELL *13*'),('SPRING HEELED','SPRING-HEELED'),('EIGHTEEN THIRTY SEVEN','1837')]
for c in CH:
    for x,y in REP: c['txt']=c['txt'].replace(x,y)
out=np.zeros(int((END+0.5)*SR))
for s,a in segs: i0=int(s*SR); out[i0:i0+len(a)]+=a
out=out/np.abs(out).max()*0.89; sf.write('vo_full.wav',out,SR)
json.dump({'VT':VT,'WT':WT,'CH':CH,'FREEZE':FREEZE,'END':END},open('vt.json','w')); print(FREEZE,END,len(CH)); print([c['txt'] for c in CH])
