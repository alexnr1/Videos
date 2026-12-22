import sys,json,numpy as np,onnxruntime as o,soundfile as sf
from huggingface_hub import hf_hub_download as h
from kokoro_onnx.tokenizer import Tokenizer
R="onnx-community/Kokoro-82M-v1.0-ONNX"; s=o.InferenceSession(h(R,"onnx/model.onnx")); T=Tokenizer()
def say(txt,v,sp=1.0):
    ph=T.phonemize(txt,"en-gb"); ids=T.tokenize(ph); V=np.fromfile(h(R,f"voices/{v}.bin"),np.float32).reshape(-1,1,256)
    return s.run(None,{"input_ids":np.array([[0,*ids,0]],np.int64),"style":V[len(ids)],"speed":np.array([sp],np.float32)})[0].squeeze()
if __name__=="__main__":
    t="Right, here's the thing nobody tells you! The mammoth is enormous, it's furious, and you've brought... a stick. Brilliant. So what do you do now? You run! You run faster than you have ever run in your life, and you hope your friends are slower."
    for v in ["bm_george","bm_fable","bm_lewis","bm_daniel"]:
        a=say(t,v,1.0); sf.write(f"refs/{v}.wav",a,24000); f=np.abs(a); print(v,round(len(a)/24000,1))
