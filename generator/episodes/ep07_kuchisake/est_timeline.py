#!/usr/bin/env python3
"""Placeholder timing (no voice, 0 ElevenLabs credits): estimates each line at ~16.7 characters (Brian)/s so the look can be
previewed before the voice exists. Writes timeline_est.json; build.py uses timeline.json once el_vo.py has made it."""
import json, os, re, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ".")
from script import LINES

def sentences(text):
    return [p for p in re.split(r"(?<=[.!?:])\s+|(?<=[.!?:]\*)\s+|(?<=\.\.\.)\s+", text) if p.strip()]

out, t = [], 0.0
for lid, v, mn, gap, text, scene, cam in LINES:
    sents = sentences(text)
    offs, o = [], 0.0
    for s in sents:
        offs.append(round(o, 3)); o += len(s.replace("*", "")) / 16.7 + .3
    d = round(o - .3, 3)
    start = max(t + gap, mn)
    out.append(dict(id=lid, voice=v, text=text, start=round(start, 3), dur=d, scene=scene, cam=cam, sents=sents, offs=offs))
    t = start + d
json.dump(out, open("timeline_est.json", "w"), indent=1)
print("estimated speech end", round(t, 2))
