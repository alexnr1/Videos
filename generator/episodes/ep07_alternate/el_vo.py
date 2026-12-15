#!/usr/bin/env python3
"""ElevenLabs voice: one request per script line (natural prosody), with character timestamps for captions.
Brian (nPczCjzI2devNBz1zQrb), eleven_turbo_v2_5, stability .45 / similarity .75 / speed 1.0, no pitch/FX on any line.
The key is injected by the environment's network proxy (xi-api-key); nothing secret lives here.
Cache: vo_el/<id>.mp3 + .json -- an existing file is never requested again (no double charges).
-> vo/<id>.wav + timeline.json (start, dur, per-sentence offsets)"""
import json, re, os, sys, base64, subprocess, urllib.request
import numpy as np, soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ".")  # run from this folder
from script import LINES, HOLD

VOICE, MODEL = "nPczCjzI2devNBz1zQrb", "eleven_turbo_v2_5"   # Brian: warm, calm late-night storyteller (ep06, ep07)
SETTINGS = {"stability": 0.45, "similarity_boost": 0.75, "speed": 1.0}
SR = 24000
os.makedirs("vo_el", exist_ok=True); os.makedirs("vo", exist_ok=True)

def sentences(text):
    return [p for p in re.split(r"(?<=[.!?:])\s+|(?<=[.!?:]\*)\s+|(?<=\.\.\.)\s+", text) if p.strip()]

def fetch(lid, text, prev, nxt):
    mp3, js = f"vo_el/{lid}.mp3", f"vo_el/{lid}.json"
    if os.path.exists(mp3) and os.path.exists(js):
        return mp3, json.load(open(js))
    body = {"text": text, "model_id": MODEL, "voice_settings": SETTINGS}
    if prev: body["previous_text"] = prev
    if nxt: body["next_text"] = nxt
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128",
        data=json.dumps(body).encode(), headers={"Content-Type": "application/json"}, method="POST")
    try:
        r = json.load(urllib.request.urlopen(req, timeout=120))
    except urllib.error.HTTPError as e:
        sys.exit(f"{lid}: HTTP {e.code} {e.read()[:300]!r}")
    open(mp3, "wb").write(base64.b64decode(r["audio_base64"]))
    al = r.get("alignment") or r.get("normalized_alignment")
    json.dump(al, open(js, "w"))
    return mp3, al

def decode(mp3):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", mp3, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32).copy()

def bounds(x, thr=.012, pad=.03):
    a = np.abs(x); idx = np.where(a > thr * a.max())[0]
    return max(0, idx[0] - int(pad * SR)), min(len(x), idx[-1] + int(pad * 1.6 * SR))

clean = [l[4].replace("*", "") for l in LINES]
out, t = [], 0.0
for i, (lid, v, mn, gap, text, scene, cam) in enumerate(LINES):
    mp3, al = fetch(lid, clean[i], clean[i - 1] if i else None, clean[i + 1] if i + 1 < len(LINES) else None)
    x = decode(mp3); i0, i1 = bounds(x)
    # End the clip just after the last spoken letter: ElevenLabs sometimes leaves up to 0.9 s of silence and then a
    # short noise burst at the very end of a file, which played as a hiccup (word ... gap ... "tk"). Cut that off.
    k_last = max(k for k, c in enumerate(al["characters"]) if c.isalnum())
    i1 = min(i1, int((al["character_end_times_seconds"][k_last] + .22) * SR))
    y = x[i0:i1].copy(); lead = i0 / SR
    fi, fo = int(.008 * SR), int(.09 * SR)   # short fades: no click at either edge
    y[:fi] *= np.linspace(0, 1, fi); y[-fo:] *= np.linspace(1, 0, fo) ** 2
    sents = sentences(text)
    # sentence start = time of its first character in the alignment
    chars, st = al["characters"], al["character_start_times_seconds"]
    s_txt = "".join(chars); offs, pos = [], 0
    for s in sents:
        k = s_txt.find(s.replace("*", ""), pos)
        if k < 0: k = pos
        offs.append(round(max(0.0, st[min(k, len(st) - 1)] - lead), 3)); pos = k + 1
    offs[0] = 0.0
    sf.write(f"vo/{lid}.wav", y, SR)
    d = len(y) / SR
    start = max(t + gap, mn)
    out.append(dict(id=lid, voice=v, text=text, start=round(start, 3), dur=round(d, 3), scene=scene, cam=cam,
                    sents=sents, offs=offs))
    t = start + d
    print(f"{lid} {start:6.2f} +{d:5.2f} = {t:6.2f}  {offs}  {text}")
json.dump(out, open("timeline.json", "w"), indent=1)
print("speech ends", round(t, 2), " END =", round(t + HOLD, 2))
