#!/usr/bin/env python3
"""ELEVATOR template (ep07 The Alternate): build index.html (window.setTime(t)) + shots.json.
0 - ~10 s: first-person in an iron freight cage plunging down a containment shaft (FLOOR -01 .. -13 fly up past the
bars, each with a vault creature behind thick glass, a Nixie indicator ticking down), brakes screech at 6.5 s, the
cage slams to a halt at FLOOR -14, the bulb flickers out, the grille slides open: THE ALTERNATE / CASE FILE 019.
10 s on: second-person story with a live clock/location HUD and chunky yellow/white all-caps captions.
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
FLOORS = json.load(open("floors.json"))
FPS = 30
END = round(TL[-1]["start"] + TL[-1]["dur"] + HOLD, 2)
LN = {l["id"]: l for l in TL}
def lend(i): return LN[i]["start"] + LN[i]["dur"]
BRAKE, STOP = 6.5, 7.4                                   # brakes bite / the cage slams to a halt at FLOOR -14
BULB0, BULB1 = 7.5, 7.9                                 # the overhead bulb stutters, then dies
GRILLE0 = 7.95                                           # the scissor grille starts sliding open
REVEAL = round(max(8.6, LN["i05"]["start"] + .04), 3)   # sub-bass boom + title: THE ALTERNATE
STORY_IN = round(LN["s01"]["start"] - .08, 3)
TITLE, SUB = "THE ALTERNATE", "CASE FILE 019"

# Studio Quality depth: BACKGROUND 0.3x, shared HAZE 0.6x, CHARACTERS 1.0x, FOREGROUND (frames, rails, slats, mist) 1.4x
BG, MID, FG = .3, 1, 1.4
HAZE, DUST = ("fx_haze|haze", .6), ("fx_dust|drift", FG)
LEO = lambda k, x="", m="": [(f"l_center{m}", BG), ("l_lamp|flick", BG), HAZE, (f"{k}|brth{x}", MID), ("l_glow|mon", MID), ("l_front", FG), DUST]
DESK = lambda *mid: [("dk_room", BG), HAZE, *mid, ("dk_front", FG), DUST]
SCENES = {   # 2D layer scenes: "art|modes", depth.  modes: in<a>-<b> / out<a>-<b> fade over the LINE's progress,
             # cy<n>_<k> cycling frames, brth/tall breathing, shake, flick, mon, blink, sway, slideL/R, die, ring, knock, haze, drift
 "leo": [("l_center", BG), ("l_lamp|flick", BG), HAZE, ("l_leo|brth", MID), ("l_blink|blink brth", MID), ("l_glow|mon", MID), ("l_front", FG), DUST],
 "leo_fear": LEO("l_fear", " shake", 16), "leo_talk": LEO("l_talk", "", 17), "silence": LEO("l_frozen", "", 19),
 "call": DESK(("cl_screen", MID), ("cl_flash|ring", MID)),
 "closet": [("cs_bg", BG), HAZE, ("cs_woman|brth", MID), ("cs_stripes|flick", MID), ("cs_door", FG), DUST],
 "downstairs": [("ds_room", BG), HAZE, ("ds_stairs", MID), ("ds_rail", FG), DUST],
 "callerid": DESK(("ci_screen", MID)), "callerid2": DESK(("ci_screen", MID), ("ci_mark|in0.05-0.35", MID)),
 "lines": DESK(("ln_phone", MID), ("ln_ring|ring", MID)),
 "wave": DESK(("wv_screen", MID), ("wv_match|in0.3-0.4", MID)),
 "slats": [("sl_room", BG), HAZE, ("sl_alt|brth", MID), ("sl_slats", FG), DUST],
 "dossier": [("dx_desk", BG), HAZE, ("dx_file", MID), ("dx_marks|in0.55-0.7", MID), ("dx_fg", FG), DUST],
 "face": [("fc_bg", BG), HAZE, ("fc_face|brth", MID), ("fc_gap|in0.35-0.6", FG), DUST],
 "stairs": [("st_bg", BG), HAZE, ("st_stairs", MID), ("st_shadow|in0.1-0.9", MID), ("st_rail", FG), DUST],
 "stairs2": [("sf_bg", BG), HAZE, ("st_feet", MID), ("sf_front", FG), DUST],
 "closet_open": [("co_bg", BG), HAZE, ("co_alt|brth", MID), ("co_L|slideL", FG), ("co_R|slideR", FG), DUST],
 "receiver": [("rc_bg", BG), HAZE, ("rc_alt|brth", MID), ("rc_jambs", FG), DUST],
 "map": DESK(("mp_map", MID), ("mp_route|in0.05-0.85", MID)),
 "dead": DESK(("dd_screen", MID), ("dd_lit|die", MID)),
 "sensor": [("hs_hall", BG), HAZE, ("hs_sensor", MID), ("hs_red|in0.62-0.72", MID), ("hs_fg", FG), DUST],
 "glassdoor": [("gd_bg", BG), HAZE, ("gd_door", MID), ("gd_knock|knock", MID), ("gd_fg", FG), DUST],
 "keys": [("ky_bg", BG), HAZE, ("ky_fig|brth", MID), ("ky_glass", FG), DUST],
}
SCENES["closet_cu"] = SCENES["closet"]; SCENES["receiver2"] = SCENES["receiver"]
ALT_LINE = {"s03": "closet", "s04": "closet_cu", "s08": "leo_fear"}   # long lines: the second half cuts to a new picture
ALT_CAM = {"closet_cu": [1.25, 470, 960, 1.4, 450, 960]}
NOSPLIT = {"leo", "silence", "receiver2", "keys", "face", "slats", "dossier", "closet_open", "map", "glassdoor"}
SWEEP = {"call", "downstairs", "slats", "stairs", "dead", "sensor"}   # flashlight sweep in; every other story cut is a dark blink

# ---------------------------------------------------------------- shots
shots = [dict(scene="elevator", t0=0.0, t1=STORY_IN, cam=[1, 540, 960, 1, 540, 960])]
story = [l for l in TL if l["id"].startswith("s")]
for i, l in enumerate(story):
    t0 = STORY_IN if i == 0 else round(l["start"] - .08, 3)
    t1 = END if i == len(story) - 1 else round(story[i + 1]["start"] - .08, 3)
    shots.append(dict(scene=l["scene"], t0=t0, t1=t1, cam=l["cam"], L0=t0, L1=t1, line=l["id"],
                      cutpts=[round(l["start"] + o - .1, 3) for o in l["offs"][1:]]))
out = []
for s in shots:   # a fresh picture every ~2.5-3.5 s: long lines cut on a sentence break (or halfway) to a second shot
    d = s["t1"] - s["t0"]
    if s["scene"] not in NOSPLIT and s["scene"] != "elevator" and d > 3.6:
        good = [x for x in s.get("cutpts", []) if s["t0"] + .3 * d < x < s["t0"] + .72 * d]
        m = round(min(good, key=lambda x: abs(x - s["t0"] - d / 2)) if good else s["t0"] + d / 2, 3)
        c = s["cam"]
        a_ = dict(s, t1=m, cam=[c[0], c[1], c[2], (c[0] + c[3]) / 2, (c[1] + c[4]) / 2, (c[2] + c[5]) / 2])
        b_ = dict(s, t0=m, cam=[c[3] * 1.06, c[4], c[5] + 30, c[3] * 1.16, c[4], c[5] - 10])
        if s.get("line") in ALT_LINE:
            b_ = dict(b_, scene=ALT_LINE[s["line"]], cam=ALT_CAM.get(ALT_LINE[s["line"]], [1.03, 540, 960, 1.13, 540, 930]), L0=m)
        out += [a_, b_]
    else:
        out.append(s)
shots = out
for k, s in enumerate(shots): s.pop("cutpts", None); s["dir"] = 1 if k % 2 else -1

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
        if merged and len(g) == 1 and len(merged[-1]) <= 3 and sum(len(w.replace("*", "")) + 1 for w in merged[-1] + g) <= 25 and not re.search(r"[.,?!:…]$", merged[-1][-1].replace("*", "")):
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
    if l["id"] == "i05": continue                     # the title card IS this line: no caption over it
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
EV = dict(brake=BRAKE, stop=STOP, bulb0=BULB0, bulb1=BULB1, grille0=GRILLE0, reveal=REVEAL, story=STORY_IN, nfl=len(FLOORS["floors"]) + 1,
          cuts=[s_["t0"] for s_, p_ in zip(shots[1:], shots) if s_["scene"] != p_["scene"]],
          sweep=[s_["t0"] for s_, p_ in zip(shots[1:], shots) if s_["scene"] != p_["scene"] and s_["scene"] in SWEEP],
          scare=round(TL[-1]["start"] + TL[-1]["dur"] + .3, 3))
EV["boom"] = round(EV["scare"] + .5, 3)
_kc = next(c for c in caps if "KNOCKS" in c["html"].upper())   # three knocks, right on the word
EV["knocks"] = [round(_kc["t0"] + .12 + .3 * k, 3) for k in range(3)]
EV["sub"] = SUB
# Dutch tilts (degrees, 2-3) on every jumpscare / impact
def shot_t0(scene): return next(s_["t0"] for s_ in shots if s_["scene"] == scene)
_sn = next(s_ for s_ in shots if s_["scene"] == "sensor")
EV["tilt"] = [[STOP, 2.6], [REVEAL, -3.0], [shot_t0("callerid2"), 2.2], [shot_t0("face"), -2.6], [shot_t0("stairs2"), 2.3],
              [shot_t0("closet_open"), -2.5], [shot_t0("receiver2"), 2.4], [round(_sn["L0"] + .66 * (_sn["L1"] - _sn["L0"]), 3), -2.2],
              *[[kt, 2.0 * (-1) ** k] for k, kt in enumerate(EV["knocks"])], [EV["boom"], 3.0]]
from script import HUD_DATE
DATA = dict(shots=shots, caps=caps, hud=hud, ev=EV, end=END, floors=FLOORS["floors"], date=HUD_DATE)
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
            m_ = re.fullmatch(r"cy(\d)_(\d)", tok)
            if m_: data += f' data-cy="{m_.group(1)},{m_.group(2)}"'
        cls = " ".join(t for t in mode.split() if not re.match(r"(in|out)[\d.]|cy\d", t))
        inner.append(f'<img class="L {cls}" data-depth="{depth}"{data} src="art/{key}.png">')
    layers_html.append(f'<div class="scene" id="sc-{name}">{"".join(inner)}</div>')

FLOORS_HTML = "".join(f'<img class="fl" id="fl{k}" src="art/el_floor{k}.png">' for k in range(1, len(FLOORS["floors"]) + 2))
HTML = f"""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="look.css"></head><body><div id="stage">
<div id="content">
 <div id="elev">
  <div id="shaft">{FLOORS_HTML}<img class="alt" id="alt" src="art/el_alt.png"></div>
  <svg id="sparks" width="1080" height="1920" viewBox="0 0 1080 1920"></svg>
  <svg id="gate" width="1080" height="1920" viewBox="0 0 1080 1920"></svg>
  <img id="frame" src="art/el_frame.png">
  <img id="bulb" src="art/el_bulb_on.png">
  <div id="bglow"></div>
  <div id="edark"></div>
  <img class="alt" id="alteyes" src="art/el_alt_eyes.png">
  <div id="nixie"><div class="lb">FLOOR</div><div class="ar"></div><div class="tubes"><div class="tb"><i>8</i><span id="nx0">-</span></div><div class="tb"><i>8</i><span id="nx1">0</span></div><div class="tb"><i>8</i><span id="nx2">1</span></div></div></div>
 </div>
 {''.join(layers_html)}
</div>
<svg width="0" height="0" style="position:absolute"><filter id="vblur" x="0" y="-10%" width="100%" height="120%"><feGaussianBlur id="vbs" stdDeviation="0 0"/></filter></svg>
<div class="warm"></div><div class="lift"></div><div class="vig2"></div>
<img class="grain" id="grain" src="art/grain/g0.png"><img class="dust" id="dust" src="art/dust/d0.png"><div id="scratch"></div>
<div id="header">{BRAND.header_html()}</div>
<div id="hook"><span>WHICH FLOOR STOPS?</span></div>
<div id="hud"><div class="p1">LIGHTS OUT FILES · {SUB.replace("CASE FILE", "CASE")}</div><br><div class="p2"><i></i><span id="clock">{HUD_DATE} · 02:14 AM</span></div><br><div class="p3" id="loc"></div></div>
<div id="title"><div class="n"><span class="g1">THE</span> <span class="g2">ALTERNATE</span></div><div class="c"><span id="tc"></span></div></div>
<div id="cap"></div>
<div id="black"></div><div id="flash"></div><div id="torch"></div>
</div>
<script>
const D = {json.dumps(DATA)};
{open("engine.js").read()}
</script>
</body></html>"""
open("index.html", "w").write(HTML)
print(f"{TLF}: {len(shots)} shots, {len(caps)} captions, END {END}; brake {BRAKE} stop {STOP} reveal {REVEAL} story {STORY_IN}")
