#!/usr/bin/env python3
"""THRILLER template (ep06 The Static Man): build index.html (window.setTime(t)) + shots.json.
0 - ~11 s: a live CSS-3D containment corridor (camera walks forward, gloved flashlight sweeps the cells, ratchet
buildup, lights cut to black, static tendrils creep over the floor), then THE STATIC MAN / CASE FILE 011.
~12 s on: second-person story with a live clock/location HUD and chunky yellow/white all-caps captions.
Timing comes from timeline.json (the voice) or, before the voice exists, timeline_est.json (estimates)."""
import json, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import brand as BRAND
import shutil
for tex in ("grain", "dust"):
    if not os.path.isdir(f"art/{tex}"): shutil.copytree(f"../../assets/{tex}", f"art/{tex}")
TLF = "timeline.json" if os.path.exists("timeline.json") else "timeline_est.json"
TL = json.load(open(TLF))
from script import HOLD, HUD
CELLS = json.load(open("cells.json"))
FPS = 30
END = round(TL[-1]["start"] + TL[-1]["dur"] + HOLD, 2)
LN = {l["id"]: l for l in TL}
def lend(i): return LN[i]["start"] + LN[i]["dur"]
BLACKOUT = round(max(7.5, lend("i04") + .55), 3)        # hallway lights cut to pitch black
TENDRIL = round(BLACKOUT + 1.5, 3)                       # static creeps across the floor in the beam
REVEAL = round(LN["i06"]["start"] + .06, 3)              # bass drop + sting: THE STATIC MAN
STORY_IN = round(LN["s01"]["start"] - .08, 3)
TITLE, SUB = "THE STATIC MAN", "CASE FILE 011"

SCENES = {   # 2D layer scenes: "art|modes", depth
 "reveal": [("sm_bg", 1), ("sm_tendrils|sway", 1.02), ("sm_glow|flick", 1), ("sm_body|tall", 1.03),
            ("sm_head0|cyc0 tall", 1.03), ("sm_head1|cyc1 tall", 1.03), ("sm_head2|cyc2 tall", 1.03), ("sm_head3|cyc3 tall", 1.03)],
 "marcus": [("m_office", 1), ("m_monglow|mon", 1), ("m_lamp|flick", 1), ("m_marcus|brth", 1.05), ("m_blink|blink brth", 1.05)],
}
NOSPLIT = {"reveal", "marcus", "cam4_man", "mug", "reflect"}
SWEEP = {"desk", "monitors", "floor", "lightson"}         # flashlight sweep in; every other story cut is a dark blink

# ---------------------------------------------------------------- shots
shots = [dict(scene="corridor", t0=0.0, t1=REVEAL, cam=[1, 540, 960, 1, 540, 960]),
         dict(scene="reveal", t0=REVEAL, t1=STORY_IN, cam=list(LN["i06"]["cam"]))]
story = [l for l in TL if l["id"].startswith("s")]
for i, l in enumerate(story):
    t0 = STORY_IN if i == 0 else round(l["start"] - .08, 3)
    t1 = END if i == len(story) - 1 else round(story[i + 1]["start"] - .08, 3)
    shots.append(dict(scene=l["scene"], t0=t0, t1=t1, cam=l["cam"]))
out = []
for s in shots:   # a fresh illustration every ~2.5-3.5 s: long lines get a second camera move
    d = s["t1"] - s["t0"]
    if s["scene"] not in NOSPLIT and s["scene"] not in ("corridor",) and d > 3.6:
        m = round(s["t0"] + d / 2, 3); c = s["cam"]
        out += [dict(s, t1=m, cam=[c[0], c[1], c[2], (c[0] + c[3]) / 2, (c[1] + c[4]) / 2, (c[2] + c[5]) / 2]),
                dict(s, t0=m, cam=[c[3] * 1.06, c[4], c[5] + 30, c[3] * 1.16, c[4], c[5] - 10])]
    else:
        out.append(s)
shots = out

# ---------------------------------------------------------------- captions: <=5 words / ~22 chars, all caps, yellow key words
INK = [False]
def chunks(text, start, dur):
    words = text.split(); groups, cur = [], []
    for w in words:
        cur.append(w)
        n = sum(len(x.replace("*", "")) + 1 for x in cur)
        if len(cur) == 5 or (len(cur) >= 3 and n > 21) or re.search(r"[.,?!:…]$", w.replace("*", "")):
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    merged = []
    for g in groups:
        if merged and len(g) == 1 and len(merged[-1]) <= 3 and not re.search(r"[.,?!:…]$", merged[-1][-1].replace("*", "")):
            merged[-1] = merged[-1] + g
        else: merged.append(g)
    weights = [sum(len(w.replace("*", "")) for w in g) + 3 + (4 if re.search(r"[.?!]$", g[-1].replace("*", "")) else 0) for g in merged]
    tot = sum(weights); t = start; res = []
    for g, wgt in zip(merged, weights):
        d = dur * wgt / tot; ws = []
        for w in g:
            if w.startswith("*") or w.startswith("...*"): INK[0] = True
            on = INK[0]
            if w.rstrip(".,?!:…").endswith("*"): INK[0] = False
            ws.append(f'<b>{w.replace("*", "")}</b>' if on else w.replace("*", ""))
        html = re.sub(r"<b>([^<]*?)([.,?!:…]+)</b>", r"<b>\1</b>\2", " ".join(ws))
        for _ in range(3): html = re.sub(r"<b>([^<]*)</b> <b>", r"<b>\1 ", html)
        res.append(dict(t0=round(t, 3), t1=round(t + d, 3), html=html)); t += d
    return res

caps = []
for l in TL:
    if l["id"] == "i06": continue                     # the title card IS this line: no caption over it
    c = []
    offs = l["offs"] + [l["dur"] + .2]
    for k, sent in enumerate(l["sents"]):
        sd = offs[k + 1] - .2 - offs[k] - (.12 if sent.endswith("...") else 0)
        c += chunks(sent, l["start"] + offs[k], max(.3, sd))
    if c: c[-1]["t1"] = round(min(c[-1]["t1"] + .25, l["start"] + l["dur"] + .3), 3)
    caps += c
for a_, b_ in zip(caps, caps[1:]):
    if 0 < b_["t0"] - a_["t1"] < .45: a_["t1"] = b_["t0"]
for c in caps:   # nothing over the reveal/title card
    if c["t0"] < REVEAL and c["t1"] > REVEAL - .04: c["t1"] = round(REVEAL - .04, 3)
for a_, b_ in zip(shots, shots[1:]):   # never ride a cut into a different scene
    if a_["scene"] != b_["scene"]:
        for c in caps:
            if c["t0"] < b_["t0"] - .2 and c["t1"] > b_["t0"]: c["t1"] = round(b_["t0"] - .04, 3)
caps = [c for c in caps if c["t1"] - c["t0"] > .12]

hud = [dict(t=round(LN[i]["start"] - .08, 3) if i != "s01" else STORY_IN, m=m, loc=loc) for i, m, loc in HUD]
EV = dict(blackout=BLACKOUT, tendril=TENDRIL, reveal=REVEAL, story=STORY_IN,
          cuts=[s_["t0"] for s_, p_ in zip(shots[1:], shots) if s_["scene"] != p_["scene"]],
          sweep=[s_["t0"] for s_, p_ in zip(shots[1:], shots) if s_["scene"] != p_["scene"] and s_["scene"] in SWEEP],
          scare=round(TL[-1]["start"] + TL[-1]["dur"] + .3, 3))
EV["boom"] = round(EV["scare"] + .5, 3)
sys.path.insert(0, "../../characters")
from vault import VAULT
EV["sub"] = SUB
DATA = dict(shots=shots, caps=caps, hud=hud, ev=EV, end=END, cells=CELLS,
            plates={c: VAULT[c][0] for c in CELLS["left"] + CELLS["right"]})
json.dump(DATA, open("shots.json", "w"), indent=1)

# ---------------------------------------------------------------- html
layers_html = []
for name, ls in SCENES.items():
    inner = []
    for src, depth in ls:
        key, _, mode = src.partition("|")
        inner.append(f'<img class="L {mode}" data-depth="{depth}" src="art/{key}.png">')
    layers_html.append(f'<div class="scene" id="sc-{name}">{"".join(inner)}</div>')

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="look.css"></head><body><div id="stage">
<div id="content">
 <div id="c3d"><div id="world"></div></div>
 <div id="vpfog"></div>
 {''.join(layers_html)}
</div>
<div id="dark"></div>
<svg id="beam" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>
 <linearGradient id="bg1" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff4d6" stop-opacity=".55"/>
  <stop offset=".6" stop-color="#ffe9b8" stop-opacity=".16"/><stop offset="1" stop-color="#ffe9b8" stop-opacity="0"/></linearGradient>
 <radialGradient id="spot"><stop offset="0" stop-color="#fff6dc" stop-opacity=".5"/><stop offset=".55" stop-color="#ffe8b0" stop-opacity=".16"/>
  <stop offset="1" stop-color="#ffe8b0" stop-opacity="0"/></radialGradient>
 <filter id="bb"><feGaussianBlur stdDeviation="10"/></filter></defs>
 <polygon id="cone" fill="url(#bg1)" filter="url(#bb)"/><ellipse id="spotE" fill="url(#spot)" rx="230" ry="200"/></svg>
<img id="hand" src="art/hand.png">
<div class="warm"></div><div class="lift"></div><div class="vig2"></div>
<img class="grain" id="grain" src="art/grain/g0.png"><img class="dust" id="dust" src="art/dust/d0.png"><div id="scratch"></div>
<div id="header">{BRAND.header_html()}</div>
<div id="hud"><div class="p1">LIGHTS OUT FILES · {SUB.replace("CASE FILE", "CASE")}</div><br><div class="p2"><i></i><span id="clock">DEC 14 · 11:48 PM</span></div><br><div class="p3" id="loc"></div></div>
<div id="title"><div class="n"><span class="g1">THE</span> <span class="g2">STATIC</span> <span class="g1">MAN</span></div><div class="c"><span id="tc"></span></div></div>
<div id="cap"></div>
<div id="black"></div><div id="flash"></div><div id="torch"></div>
</div>
<script>
const D = {json.dumps(DATA)};
{open("engine.js").read()}
</script>
</body></html>"""
open("index.html", "w").write(HTML)
print(f"{TLF}: {len(shots)} shots, {len(caps)} captions, END {END}; blackout {BLACKOUT} tendril {TENDRIL} reveal {REVEAL} story {STORY_IN}")
