import json,numpy as np,soundfile as sf,subprocess as sp,librosa
T=json.load(open('ep/timing.json'));W=T['words'];SR=48000;y,_=librosa.load('adam.mp3',sr=SR);K=1.2
e=librosa.feature.rms(y=y,frame_length=960,hop_length=480)[0];on=e>.05*e.max()
# phrases: (first word, last word) by number, Adam start/end from the voice's own word list
P=[(0,2,0,1.2),(3,9,1.2,3.8),(10,19,3.85,6.84),(20,22,6.84,8.3),(23,24,8.3,9.62),(25,30,9.62,11.1),(31,32,11.1,12.6),(33,38,12.6,14.5)]
o=np.zeros(int(13.2*SR))
for i,j,a,b in P:
    k=np.flatnonzero(on[int(a*100):int(b*100)])+int(a*100); s=y[int((k[0]/100-.02)*SR) if k[0]>2 else 0:int((k[-1]/100+.05)*SR)]
    t0,t1=W[i][1],(1.05 if i==0 else W[j][2]); ln=len(s)/SR/K; te=np.clip(ln/(t1-t0+.05),.9,1.6); sf.write('s.wav',s,SR)
    sp.run(['ffmpeg','-v','error','-y','-i','s.wav','-af',f'asetrate={int(SR*K)},aresample={SR},rubberband=tempo={te}:formant=preserved:pitchq=quality','s2.wav'],check=True)
    z,_=librosa.load('s2.wav',sr=SR); f=min(240,len(z)//4); z[:f]*=np.linspace(0,1,f); z[-f:]*=np.linspace(1,0,f); n=int(t0*SR); z=z[:len(o)-n]; o[n:n+len(z)]+=z
    print(' '.join(w[0] for w in W[i:j+1]),'tempo',round(float(te),2),'ends',round(t0+len(z)/SR,2),'was',t1)
sf.write('ep/build/voice.wav',(o/abs(o).max()*.9*32767).astype(np.int16),SR)
