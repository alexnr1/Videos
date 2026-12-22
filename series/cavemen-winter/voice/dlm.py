from huggingface_hub import hf_hub_download as h
from concurrent.futures import ThreadPoolExecutor as T
M="ResembleAI/chatterbox-turbo-ONNX"
J=[(M,f"onnx/{n}.onnx{s}") for n in ["speech_encoder","embed_tokens","language_model","conditional_decoder"] for s in ["","_data"]]+[(M,f) for f in ["tokenizer.json","tokenizer_config.json","config.json","generation_config.json"]]+[("onnx-community/Kokoro-82M-v1.0-ONNX","onnx/model.onnx")]+[("onnx-community/Kokoro-82M-v1.0-ONNX",f"voices/{v}.bin") for v in ["bm_george","bm_fable","bm_lewis","bm_daniel"]]
with T(8) as e: print([p[-40:] for p in e.map(lambda a:h(*a),J)][-3:])
