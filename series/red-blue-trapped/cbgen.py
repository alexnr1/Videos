# Chatterbox-Turbo (ONNX, CPU) batch voice generation.  usage: cbgen.py lines.json outdir
# lines: [{"id":..., "ref": "refs/narrator.wav", "text": "...", "temp_free": true}]
import json, os, sys, numpy as np, onnxruntime, librosa, soundfile as sf
from transformers import AutoTokenizer
from huggingface_hub import hf_hub_download
MODEL_ID = "ResembleAI/chatterbox-turbo-ONNX"; SR = 24000
START, STOP, SIL, KVH, HD = 6561, 6562, 4299, 16, 64
DT = os.environ.get("CB_DTYPE", "fp32")
def dl(name):
    fn = f"{name}{'' if DT == 'fp32' else '_quantized' if DT == 'q8' else '_' + DT}.onnx"
    g = hf_hub_download(MODEL_ID, subfolder="onnx", filename=fn); hf_hub_download(MODEL_ID, subfolder="onnx", filename=fn + "_data"); return g
so = onnxruntime.SessionOptions(); so.intra_op_num_threads = 4
S = {n: onnxruntime.InferenceSession(dl(n), so) for n in ["speech_encoder", "embed_tokens", "language_model", "conditional_decoder"]}
tok = AutoTokenizer.from_pretrained(MODEL_ID)
cache = {}
def cond(ref):
    if ref not in cache:
        a, _ = librosa.load(ref, sr=SR); cache[ref] = S["speech_encoder"].run(None, {"audio_values": a[None, :].astype(np.float32)})
    return cache[ref]
def gen(text, ref, rp=1.2, maxn=1000):
    ids = tok(text, return_tensors="np")["input_ids"].astype(np.int64)
    cond_emb, prompt_tok, spk_emb, spk_feat = cond(ref)
    out = np.array([[START]], dtype=np.int64); lm = S["language_model"]
    for i in range(maxn):
        emb = S["embed_tokens"].run(None, {"input_ids": ids})[0]
        if i == 0:
            emb = np.concatenate((cond_emb, emb), axis=1); b, L, _ = emb.shape
            pkv = {x.name: np.zeros([b, KVH, 0, HD], dtype=np.float16 if x.type == 'tensor(float16)' else np.float32) for x in lm.get_inputs() if "past_key_values" in x.name}
            am = np.ones((b, L), dtype=np.int64); pos = np.arange(L, dtype=np.int64).reshape(1, -1)
        logits, *pres = lm.run(None, dict(inputs_embeds=emb, attention_mask=am, position_ids=pos, **pkv))
        lg = logits[:, -1, :].copy(); sc = np.take_along_axis(lg, out, axis=1); sc = np.where(sc < 0, sc * rp, sc / rp); np.put_along_axis(lg, out, sc, axis=1)
        ids = np.argmax(lg, axis=-1, keepdims=True).astype(np.int64); out = np.concatenate((out, ids), axis=-1)
        if ids.item() == STOP: break
        am = np.concatenate([am, np.ones((1, 1), dtype=np.int64)], axis=1); pos = pos[:, -1:] + 1
        for j, k in enumerate(pkv): pkv[k] = pres[j]
    sp = out[:, 1:-1]; sp = np.concatenate([prompt_tok, sp, np.full((1, 3), SIL, dtype=np.int64)], axis=1)
    return S["conditional_decoder"].run(None, dict(speech_tokens=sp, speaker_embeddings=spk_emb, speaker_features=spk_feat))[0].squeeze(0)
lines = json.load(open(sys.argv[1])); od = sys.argv[2]; os.makedirs(od, exist_ok=True)
for L in lines:
    p = f"{od}/{L['id']}.wav"
    if os.path.exists(p): continue
    sf.write(p, gen(L["text"], L["ref"]), SR); print(L["id"], flush=True)
