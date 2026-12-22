# Chatterbox-Turbo, sampled, with automatic quality control.  cb2.py lines.json outdir [seedbase]
# lines: [{"id","ref","text"}] -> best take per line (checked by whisper), prints score
import json,os,sys,re,difflib,numpy as np,onnxruntime,librosa,soundfile as sf
from transformers import AutoTokenizer
from huggingface_hub import hf_hub_download as h
os.environ["HF_HUB_OFFLINE"]="1"
M="ResembleAI/chatterbox-turbo-ONNX"; SR=24000; START,STOP,SIL,KVH,HD=6561,6562,4299,16,64
TH=int(os.environ.get("TH","4")); so=onnxruntime.SessionOptions(); so.intra_op_num_threads=TH
S={n:onnxruntime.InferenceSession(h(M,f"onnx/{n}.onnx"),so) for n in ["speech_encoder","embed_tokens","language_model","conditional_decoder"]}
tok=AutoTokenizer.from_pretrained(M); cache={}
def cond(r):
    if r not in cache: cache[r]=S["speech_encoder"].run(None,{"audio_values":librosa.load(r,sr=SR)[0][None,:].astype(np.float32)})
    return cache[r]
def gen(text,ref,rng,temp=.75,top_p=.95,top_k=1000,rp=1.2):
    ids=tok(text,return_tensors="np")["input_ids"].astype(np.int64); ce,pt,se,sfe=cond(ref); lm=S["language_model"]; out=[START]
    words=len(re.sub(r'\[.*?\]','',text).split()); maxn=int(25*(words*.62+2.2))
    for i in range(maxn):
        emb=S["embed_tokens"].run(None,{"input_ids":ids})[0]
        if i==0:
            emb=np.concatenate((ce,emb),1); L=emb.shape[1]; pk={x.name:np.zeros([1,KVH,0,HD],np.float32) for x in lm.get_inputs() if "past_key_values" in x.name}; am=np.ones((1,L),np.int64); pos=np.arange(L)[None].astype(np.int64)
        lg,*pr=lm.run(None,dict(inputs_embeds=emb,attention_mask=am,position_ids=pos,**pk)); x=lg[0,-1].astype(np.float64); u=np.unique(out); x[u]=np.where(x[u]<0,x[u]*rp,x[u]/rp); x/=temp
        k=np.argpartition(-x,top_k)[:top_k] if len(x)>top_k else np.arange(len(x)); k=k[np.argsort(-x[k])]; p=np.exp(x[k]-x[k[0]]); p/=p.sum(); c=np.searchsorted(np.cumsum(p),top_p)+1; p=p[:c]/p[:c].sum(); t=int(rng.choice(k[:c],p=p)); out.append(t)
        if t==STOP: break
        ids=np.array([[t]],np.int64); am=np.concatenate([am,np.ones((1,1),np.int64)],1); pos=pos[:,-1:]+1
        for j,kk in enumerate(pk): pk[kk]=pr[j]
    ok=out[-1]==STOP; sp=np.array([out[1:-1] if ok else out[1:]],np.int64); sp=sp[:,sp[0]<START]; sp=np.concatenate([pt,sp,np.full((1,3),SIL,np.int64)],1)
    return S["conditional_decoder"].run(None,dict(speech_tokens=sp,speaker_embeddings=se,speaker_features=sfe))[0].squeeze(),ok
NUM={'twenty':'20','eighteen':'18','nine':'9','three':'3','two':'2','forty':'40','minus':'','one':'1'}
nm=lambda s:[w for w in re.sub(r"[^a-z0-9 ]"," ",re.sub(r'\[.*?\]','',s.lower()).replace("'","").replace('-',' ')).split()]
def main():
    from faster_whisper import WhisperModel
    W=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=TH); Ls=json.load(open(sys.argv[1])); od=sys.argv[2]; os.makedirs(od,exist_ok=True); sb=int(sys.argv[3]) if len(sys.argv)>3 else 0
    for n,L in enumerate(Ls):
        p=f"{od}/{L['id']}.wav"
        if os.path.exists(p): continue
        best=(-9,)
        for a in range(L.get('tries',3)):
            y,ok=gen(L["text"],L["ref"],np.random.default_rng(sb+1000*a+sum(map(ord,L['id']))),temp=L.get('temp',.75)); y,_=librosa.effects.trim(y,top_db=42,frame_length=1024,hop_length=256)
            hy=' '.join(s.text for s in W.transcribe(librosa.resample(y,orig_sr=SR,target_sr=16000),language='en',beam_size=3)[0]); A,B=''.join(nm(L.get('hear',L['text']))),''.join(nm(hy)); r=difflib.SequenceMatcher(None,A,B,autojunk=False).ratio(); sc=r-(0 if ok else .3)
            if sc>best[0]: best=(sc,y,hy)
            if sc>.97: break
        sf.write(p,best[1],SR); print(f"{L['id']:8s} {best[0]:.2f} try{a+1} {len(best[1])/SR:.1f}s | {best[2].strip()}",flush=True)
if __name__=="__main__": main()
