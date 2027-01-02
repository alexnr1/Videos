import json; from script import L; R='/home/user/Videos/work/tts/refs/'; W=dict(N='bm_george',NAN='bf_emma',CHAD='am_fenrir',TONY='bm_fable',KEITH='bm_lewis',DAVE='bm_daniel')
Q=[dict(id=i,ref=R+W[w]+'.wav',text=t) for i,w,t in L]; T='/home/user/Videos/work/tts/'; [json.dump(Q[k::2],open(f'{T}fc{k}.json','w')) for k in (0,1)]; print(len(Q),sum(len(t.split()) for _,w,t in L))
