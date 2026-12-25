"""Hears a finished file back, word by word (run with work/tts/cb/bin/python). usage: wordcheck.py <file>"""
import subprocess as sp, numpy as np, sys
from faster_whisper import WhisperModel
x = np.frombuffer(sp.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32); print(' '.join(s.text.strip() for s in WhisperModel('small.en', compute_type='int8', cpu_threads=2).transcribe(x)[0]))
