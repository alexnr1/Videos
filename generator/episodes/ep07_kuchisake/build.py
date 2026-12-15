#!/usr/bin/env python3
"""COLD-OPEN STORY template (ep07 Kuchisake-onna): no corridor, no title card. Frame 1 is the story.
build index.html (window.setTime(t)) + shots.json from timeline.json (voice) or timeline_est.json (estimates)."""
import json, re, os, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for tex in ("grain", "dust"):
    if not os.path.isdir(f"art/{tex}"): shutil.copytree(f"../../assets/{tex}", f"art/{tex}")
TLF = "timeline.json" if os.path.exists("timeline.json") else "timeline_est.json"
TL = json.load(open(TLF))
from script import HOLD, HUD, DATE, CASE
END = round(TL[-1]["start"] + TL[-1]["dur"] + HOLD, 2)
LN = {l["id"]: l for l in TL}

STREET = lambda woman, glow="flick": [("st_bg", 1), (f"st_glow|{glow}", 1)] + woman + [("st_dark", 1)]
SCENES = {   # "art|modes", depth.  modes: in<a>-<b>/out<a>-<b> fade over the LINE's progress, brth (breathing), walk (step bob),
             # flick (lamp), strobe (lamp dying + coming back), buzz (phone vibrates at the start), buzz2 (keeps ringing), glint
 "street_far":   STREET([("st_woman|tall", 1), ("st_ren|brth", 1.06)]),
 "street_flick": STREET([("st_woman|in0.5-0.66 tall", 1), ("st_ren|brth", 1.06)], "strobe"),
 "alley_in":     STREET([("al_ren|walk", 1.03)]),
 "woman_aside":  STREET([("as_woman|tall", 1), ("st_ren|brth", 1.06)]),
 "woman_close":  [("wc_bg", .9), ("wc_woman|brth", 1.04)],
 "woman_tilt":   [("wc_bg", .9), ("wt_woman|brth", 1.04)],
 "ren_scared":   [("rs_bg", .9), ("rs_ren|brth shake", 1.04)],
 "ren_speak":    [("rs_bg", .9), ("rk_ren|brth", 1.04), ("rk_coat", 1.12)],
 "cram":         [("cr_bg", 1), ("cr_ren|walk", 1.03)],
 "phone_msg":    [("ph_bg", .9), ("ph_phone|buzz", 1.04), ("ph_msg|in0.24-0.32 buzz", 1.04)],
 "notice":       [("nt_board", 1)],
 "notebook":     [("nb_page", 1)],
 "fork":         [("fk_bg", 1), ("fk_tag1|in0.04-0.12", 1), ("fk_tag2|in0.5-0.58", 1)],
 "woman_full":   [("wf_bg|tall", 1), ("wf_glow|flick", 1)],
 "scissors":     [("sc_hand|brth", 1), ("sc_glint|glint", 1)],
 "rumor_title":  [("rt_page", 1)],
 "rumor_no":     [("rn_page", 1), ("rn_x|in0.08-0.2", 1)],
 "rumor_yes":    [("ry_page", 1), ("ry_mouth|in0.36-0.5", 1)],
 "rumor_again":  [("ra_page", 1)],
 "rumor_avg":    [("rv_page", 1), ("rv_x1|in0.3-0.35", 1), ("rv_x2|in0.47-0.52", 1), ("rv_ok|in0.74-0.84", 1)],
 "walk_past":    [("wp_bg", .92), ("wp_ren|walk", 1.05)],
 "genkan":       [("gk_bg", .95), ("gk_ren|brth", 1.04)],
 "phone_call":   [("pc_bg", 1), ("pc_phone|buzz2", 1.04)],
 "ren_phone":    [("gk_bg", .95), ("rp_ren|brth", 1.04)],
 "ren_lie":      [("gk_bg", .95), ("rl_ren|brth", 1.04)],
 "door_glass":   [("dg_door", 1), ("dg_sil|in0.0-0.4 brth", 1)],
 "peephole":     [("pp_bg", 1), ("pp_mouth|in0.12-0.3", 1)],
}
# lines that may cut on a sentence break to a second picture: (scene, cam) of the second half
ALT_LINE = {"k01": ("street_far", [1.62, 597, 985, 1.95, 597, 975]),
            "k04": ("cram", [1.4, 540, 940, 1.6, 540, 900]),
            "k06": ("notice", [1.35, 540, 900, 1.5, 560, 860])}
SPLIT = set(ALT_LINE)
SWEEP = {"cram", "street_flick", "rumor_title", "ren_speak", "genkan"}   # flashlight sweep in; every other cut is a dark blink

# ---------------------------------------------------------------- shots
shots = []
for i, l in enumerate(TL):
    t0 = 0.0 if i == 0 else round(l["start"] - .08, 3)
    t1 = END if i == len(TL) - 1 else round(TL[i + 1]["start"] - .08, 3)
    shots.append(dict(scene=l["scene"], t0=t0, t1=t1, cam=list(l["cam"]), L0=t0, L1=t1, line=l["id"],
                      cutpts=[round(l["start"] + o - .1, 3) for o in l["offs"][1:]]))
out = []
for s in shots:
    d = s["t1"] - s["t0"]
    if s["line"] in SPLIT and d > 3.4:
        good = [x for x in s["cutpts"] if s["t0"] + .25 * d < x < s["t0"] + .75 * d]
        m = round(min(good, key=lambda x: abs(x - s["t0"] - d / 2)) if good else s["t0"] + d / 2, 3)
        c = s["cam"]
        a_ = dict(s, t1=m, cam=[c[0], c[1], c[2], (c[0] + c[3]) / 2, (c[1] + c[4]) / 2, (c[2] + c[5]) / 2])
        sc, cam = ALT_LINE[s["line"]]
        b_ = dict(s, t0=m, scene=sc, cam=cam)
        out += [a_, b_]
    else:
        out.append(s)
shots = out
for s in shots: s.pop("cutpts", None)

# ---------------------------------------------------------------- captions: <=5 words / ~21 chars, all caps, yellow key words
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
    c = []
    offs = l["offs"] + [l["dur"] + .2]
    for k, sent in enumerate(l["sents"]):
        sd = offs[k + 1] - .2 - offs[k] - (.12 if sent.endswith("...") else 0)
        c += chunks(sent, l["start"] + offs[k], max(.3, sd))
    if c: c[-1]["t1"] = round(min(c[-1]["t1"] + .25, l["start"] + l["dur"] + .3), 3)
    caps += c
for a_, b_ in zip(caps, caps[1:]):
    if 0 < b_["t0"] - a_["t1"] < .45: a_["t1"] = b_["t0"]
for a_, b_ in zip(shots, shots[1:]):   # never ride a cut into a different scene
    if a_["scene"] != b_["scene"] or a_.get("line") != b_.get("line"):
        for c in caps:
            if c["t0"] < b_["t0"] - .2 and c["t1"] > b_["t0"]: c["t1"] = round(b_["t0"] - .04, 3)
caps = [c for c in caps if c["t1"] - c["t0"] > .12]

hud = [dict(t=0.0 if i == TL[0]["id"] else round(LN[i]["start"] - .08, 3), m=m, loc=loc) for i, m, loc in HUD]
cuts = [s_["t0"] for s_, p_ in zip(shots[1:], shots) if s_["scene"] != p_["scene"]]
EV = dict(cuts=cuts, sweep=[s_["t0"] for s_, p_ in zip(shots[1:], shots) if s_["scene"] != p_["scene"] and s_["scene"] in SWEEP],
          rewind=round(LN["k04"]["start"] - .08, 3), scare=round(TL[-1]["start"] + TL[-1]["dur"] + .3, 3), date=DATE)
EV["boom"] = round(EV["scare"] + .5, 3)
DATA = dict(shots=shots, caps=caps, hud=hud, ev=EV, end=END)
json.dump(DATA, open("shots.json", "w"), indent=1)

# ---------------------------------------------------------------- html
layers_html = []
for name, ls in SCENES.items():
    inner = []
    for src, depth in ls:
        key, _, mode = src.partition("|")
        data = ""
        for tok in mode.split():
            m_ = re.fullmatch(r"(in|out)([\d.]+)-([\d.]+)", tok)
            if m_: data += f' data-{m_.group(1)}="{m_.group(2)},{m_.group(3)}"'
        cls = " ".join(t for t in mode.split() if not re.match(r"(in|out)[\d.]", t))
        inner.append(f'<img class="L {cls}" data-depth="{depth}"{data} src="art/{key}.png">')
    layers_html.append(f'<div class="scene" id="sc-{name}">{"".join(inner)}</div>')
missing = sorted({s["scene"] for s in shots} - set(SCENES))
assert not missing, f"scenes without layers: {missing}"

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="look.css"></head><body><div id="stage">
<div id="content">
 {''.join(layers_html)}
</div>
<div class="warm"></div><div class="lift"></div><div class="vig2"></div>
<img class="grain" id="grain" src="art/grain/g0.png"><img class="dust" id="dust" src="art/dust/d0.png"><div id="scratch"></div>
<div id="rew"></div>
<div id="hud"><div class="p1">LIGHTS OUT FILES · {CASE}</div><br><div class="p2"><i></i><span id="clock"></span></div><br><div class="p3" id="loc"></div></div>
<div id="cap"></div>
<div id="black"></div><div id="flash"></div><div id="torch"></div>
</div>
<script>
const D = {json.dumps(DATA)};
{open("engine.js").read()}
</script>
</body></html>"""
open("index.html", "w").write(HTML)
print(f"{TLF}: {len(shots)} shots, {len(caps)} captions, END {END}; scare {EV['scare']} boom {EV['boom']}")
