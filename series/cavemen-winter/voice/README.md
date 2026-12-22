# Free narrator voice (Chatterbox-Turbo on the CPU)
1. `mkdir -p work/tts/refs && cd work/tts && uv venv --python 3.12 cb && uv pip install --python cb/bin/python onnxruntime librosa soundfile transformers huggingface_hub numpy jinja2 kokoro-onnx faster-whisper`
2. Copy the three scripts there. `cb/bin/python dlm.py` downloads the models (about 3.5 GB, 10 s).
3. `cb/bin/python koref.py` makes the narrator's reference clip with Kokoro's synthetic voices (nobody real is copied). The narrator is **`bm_fable`**.
4. `cb/bin/python cb2.py cave0.json cave` records the lines. One or two sentences per line (long lines ramble); whisper checks each take and keeps the best of 3.
   Two copies with `TH=2` side by side do about 65 lines in 12 minutes. Numbers score low because whisper writes digits: read the text it prints.
5. Convert to mp3 at the same level (-22 dB mean, light EQ and compression) into `assets/vo/`.
