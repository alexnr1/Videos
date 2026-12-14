"""Write ep05_black_shuck.srt / .vtt: one cue per sentence, timed from timeline.json."""
import json
TL = json.load(open("timeline.json"))
cues = []
for l in TL:
    for i, (s, o) in enumerate(zip(l["sents"], l["offs"])):
        a = l["start"] + o
        b = l["start"] + (l["offs"][i + 1] - .05 if i + 1 < len(l["offs"]) else l["dur"])
        cues.append((a, b, s.replace("*", "")))
def ts(t, sep):
    ms = round(t * 1000); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d}{sep}{ms%1000:03d}"
open("ep05_black_shuck.srt", "w").write("".join(f"{i}\n{ts(a, ',')} --> {ts(b, ',')}\n{t}\n\n" for i, (a, b, t) in enumerate(cues, 1)))
open("ep05_black_shuck.vtt", "w").write("WEBVTT\n\n" + "".join(f"{ts(a, '.')} --> {ts(b, '.')}\n{t}\n\n" for a, b, t in cues))
print(len(cues), "cues")
