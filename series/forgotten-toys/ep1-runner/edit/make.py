import subprocess as sp, numpy as np, soundfile as sf
R=48000
def load(f,af=None):
    c=['ffmpeg','-v','error','-i',f]+(['-af',af] if af else [])+['-ac','1','-ar',str(R),'-f','f32le','-']
    return np.frombuffer(sp.run(c,capture_output=True,check=True).stdout,np.float32).astype(float)
F=24; T=685/F; n=int(T*R); O=[0,222/F,444/F]; CUT=[(0,236/F),(8/F,236/F),(8/F,241/F)]
clips=[load(f'clip{i}.mov') for i in(1,2,3)]
mix=np.zeros(n); k=int(.12*R)
# voice for the chase
T1,S1=1.18,.12; T2,S2=1.04,2.72
v1=load('vo/n1B.wav',f'asetrate=24000*1.03,aresample=48000,atempo={T1/1.03},highpass=f=100'); v2=load('vo/g1B.wav',f'asetrate=24000*1.03,aresample=48000,atempo={T2/1.03},highpass=f=100')
vo=np.zeros(n)
for v,s in((v1,S1),(v2,S2)):
    i=int(s*R); v=v/np.abs(v).max()*.62; vo[i:i+len(v)]+=v
env=np.convolve(np.abs(vo),np.ones(int(.12*R))/int(.12*R),'same'); duck=1-.62*np.clip(np.convolve((env>.02).astype(float),np.ones(int(.2*R))/int(.2*R),'same'),0,1)
g=[.85,1.35,1.35]
for j,(c,a) in enumerate(zip(clips,g)):
    p,q=[int(x*R) for x in CUT[j]]; x=c[p:q].copy()*a
    if j>0: x[:k]*=np.linspace(0,1,k)
    x[-k if j<2 else -900:]*=np.linspace(1,0,k if j<2 else 900); i=int(O[j]*R)+p; x=x[:n-i]; mix[i:i+len(x)]+=x
# soft yard air so the quiet parts are never dead
r=np.random.default_rng(3); w=r.standard_normal(n); f=np.fft.rfftfreq(n,1/R); W=np.fft.rfft(w)/np.maximum(f,40)**.8; W[(f<70)]=0; W*=1/(1+(f/1400)**4); w=np.fft.irfft(W,n); w/=w.std(); t=np.arange(n)/R
air=w*.0075*(1+.35*np.sin(2*np.pi*t*3/T)+.2*np.sin(2*np.pi*t*7/T+1))
out=mix*duck+vo+air; out=np.tanh(out*1.1)/1.1; sf.write('mix0.wav',out,R)
sp.run('ffmpeg -v error -y -i mix0.wav -af "acompressor=threshold=-20dB:ratio=2.2:attack=8:release=160:makeup=2,volume=5dB,alimiter=limit=0.72:attack=3:release=60:level=0" -ar 48000 mix.wav',shell=True,check=True)
W=[]
def line(s,tempo,ws): W.extend((s+a/tempo,s+b/tempo,x) for a,b,x in ws)
line(S1,T1,[(.03,.5,'Nope!'),(.62,1.2,'Nope,'),(1.28,1.66,'nope,'),(1.74,2.3,'nope!')])
line(S2,T2,[(0,.18,'This'),(.18,.46,"guy's"),(.46,.58,'been'),(.58,.82,'chasing'),(.82,1.1,'me'),(1.1,1.28,'since'),(1.28,2.35,'2012!')])
o=O[1]; line(o,1,[(1.28,1.9,'Okay...'),(2.0,2.6,'okay.'),(2.8,2.93,'You'),(2.93,3.05,'got'),(3.05,3.2,'me,'),(3.2,3.75,'man.'),(7.35,8.0,'Wait...'),(8.25,8.42,'is'),(8.42,8.57,'that'),(8.57,8.72,'my'),(8.72,9.4,'bag?')])
o=O[2]; line(o,1,[(1.08,1.2,'You'),(1.2,1.3,'were'),(1.3,1.46,'just'),(1.46,1.68,'trying'),(1.68,1.8,'to'),(1.8,1.94,'give'),(1.94,2.06,'it'),(2.06,2.7,'back?'),(3.05,3.42,'For'),(3.42,3.72,'fifteen'),(3.72,4.35,'years?'),(5.45,5.95,'So...'),(6.1,6.35,'same'),(6.35,6.6,'time'),(6.6,7.25,'tomorrow?')])
import json; json.dump(W,open('words.json','w')); print(T,max(b for a,b,_ in W))
