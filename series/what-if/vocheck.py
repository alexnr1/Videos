"""word check + true speech length of every line: work/venv/bin/python vocheck.py <episode dir>"""
import json, sys, os, subprocess, numpy as np; from faster_whisper import WhisperModel
d = sys.argv[1]; m = WhisperModel('small.en', compute_type='int8', cpu_threads=3, local_files_only=True)
for l in json.load(open(d + '/lines.json')):
    f = f"{d}/assets/vo/{l['id']}.wav"
    if not os.path.exists(f): print(l['id'], 'MISSING'); continue
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ar', '16000', '-ac', '1', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32); q = np.where(np.abs(a) > .02 * np.abs(a).max())[0]; s, _ = m.transcribe(np.pad(a, 8000), language='en'); print(l['id'], round((q[-1] - q[0]) / 16000, 2), '|', l['text'], '|', ' '.join(x.text.strip() for x in s))
