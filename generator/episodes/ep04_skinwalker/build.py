#!/usr/bin/env python3
"""Build index.html (animated timeline, length END) + shots.json from timeline.json."""
import json, re, os, math, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brand as BRAND

os.chdir(os.path.dirname(os.path.abspath(__file__)))
import shutil
for tex in ("grain", "dust"):   # film-texture frames live in generator/assets
    if not os.path.isdir(f"art/{tex}"): shutil.copytree(f"../../assets/{tex}", f"art/{tex}")
TL = json.load(open("timeline.json"))
HALL = json.load(open("art/hall.json"))
from script import HOLD
FPS = 30
END = round(TL[-1]["start"] + TL[-1]["dur"] + HOLD, 2)          # length comes from the voice
HALL_STOP = 5.0
TITLE_IN = round(TL[1]["start"] + TL[1]["dur"] + .06, 3)         # title card right after "lock your doors"
STORY_IN = round(TL[2]["start"] - .08, 3)

SCENES = {   # layer "art|mode" -- modes animate the still art (living illustrations)
 "title":    [("title", 1)],
 "woods":    [("woods", 1), ("woods_eyes|eyes", 1), ("fogfx|fogd", 1.03), ("motes|drift", 1.12)],
 "mesa":     [("mesa", 1), ("mesa_fig|prowl", 1), ("motes|drift", 1.12)],
 "pelt":     [("pelt", 1), ("pelt_eyes|eyes", 1), ("motes|drift", 1.12)],
 "animals":  [("animals_bg", 1), ("an_coyote|seq1", 1), ("an_deer|seq2", 1), ("an_dog|seq3", 1)],
 "notebook": [("notebook", 1), ("notebook_light|candle", 1)],
 "eyes":     [("eyes_bg", 1), ("eyes_deer|blinkg", 1), ("eyes_amber|eyes", 1), ("motes|drift", 1.12)],
 "eyes2":    [("eyes2", 1), ("eyes2_glow|eyes", 1)],
 "joints":   [("joints", 1), ("joints_fig|rise", 1), ("joints_grass", 1.04), ("motes|drift", 1.12)],
 "tape":     [("tape", 1), ("tape_reelL|spinL", 1), ("tape_reelR|spinR", 1), ("tape_rec|blinkr", 1)],
 "bed":      [("bed", 1), ("bed_dog|breathe2", 1)],
 "hallway":  [("hallway", 1), ("hallway_paws|scratch", 1)],
 "window":   [("window", 1), ("window_eyes|late", 1)],
 "climax":   [("climax|fade", 1), ("climax_eyes|eyes", 1)],
}
ALT = {"eyes": "eyes2"}                     # long line: the second camera move cuts to a different shot
SWEEP = {"woods", "eyes", "joints", "hallway", "window"}   # flashlight-sweep in; every other cut is a dark blink

# ---------------------------------------------------------------- shots
shots = [dict(scene="hall", t0=0.0, t1=TITLE_IN),
         dict(scene="title", t0=TITLE_IN, t1=STORY_IN, cam=[1.12, 540, 900, 1.03, 540, 940])]
story = [l for l in TL if l["scene"] != "hall"]
for i, l in enumerate(story):
    t0 = STORY_IN if i == 0 else round(l["start"] - .08, 3)
    t1 = END if i == len(story) - 1 else round(story[i + 1]["start"] - .08, 3)
    shots.append(dict(scene=l["scene"], t0=t0, t1=t1, L0=t0, L1=t1, cam=l["cam"] or [1.05, 540, 960, 1.15, 540, 960]))
out = []
for s in shots:   # cuts every ~2.5-3 s: long lines get a second camera move
    d = s["t1"] - s["t0"]
    if s["scene"] not in ("hall", "title", "climax", "animals") and d > 3.4:
        m = round(s["t0"] + d / 2, 3)
        c = s["cam"]
        a = dict(s, t1=m, cam=[c[0], c[1], c[2], (c[0] + c[3]) / 2, (c[1] + c[4]) / 2, (c[2] + c[5]) / 2])
        b = dict(s, t0=m, cam=[c[3] * 1.06, c[4], c[5] + 30, c[3] * 1.16, c[4], c[5] - 10])
        if s["scene"] in ALT:
            b = dict(b, scene=ALT[s["scene"]], cam=[1.06, 540, 860, 1.22, 540, 800])
        out += [a, b]
    else:
        out.append(s)
shots = out

# ---------------------------------------------------------------- captions (hidden during the title card)
INK = [False]
def chunks(text, start, dur):
    words = text.split()
    groups, cur = [], []
    for w in words:
        cur.append(w)
        plain = w.replace("*", "")
        if len(cur) == 3 or re.search(r"[.,?!:…]$", plain):
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    merged = []   # never leave one orphan word ("Do not open / it.") on its own card
    for g in groups:
        if merged and len(g) == 1 and len(merged[-1]) <= 3 and not re.search(r"[.,?!:…]$", merged[-1][-1].replace("*", "")):
            merged[-1] = merged[-1] + g
        else:
            merged.append(g)
    groups = merged
    weights = [sum(len(w.replace("*", "")) for w in g) + 3 + (4 if re.search(r"[.?!]$", g[-1].replace("*", "")) else 0) for g in groups]
    tot = sum(weights); t = start; res = []
    for g, wgt in zip(groups, weights):
        d = dur * wgt / tot
        ws = []
        for w in g:
            st = w.startswith("*")
            if st: INK[0] = True
            on = INK[0]
            if w.rstrip(".,?!:…").endswith("*") or (w.endswith("*") ): INK[0] = False
            ws.append(f'<b>{w.replace("*", "")}</b>' if on else w)
        html = " ".join(ws)
        html = re.sub(r"<b>([^<]*?)([.,?!:…]+)</b>", r"<b>\1</b>\2", html)
        res.append(dict(t0=round(t, 3), t1=round(t + d, 3), html=html))
        t += d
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
# multi-word keyword spans ("*blue fire.*", "*Marquis of Waterford.*")
for c in caps:
    for _ in range(3):
        c["html"] = re.sub(r"<b>([^<]*)</b> <b>", r"<b>\1 ", c["html"])
    c["html"] = re.sub(r"\*", "", c["html"])

# ---------------------------------------------------------------- hall scroll profile (shared with audio ticks)
def hall_cx(t):
    a, b = 540, HALL["stop_cx"]
    u = min(max(t / HALL_STOP, 0), 1)
    if u < .93:
        e = .99 * (u / .93) ** 1.08
    else:
        v = (u - .93) / .07
        e = .99 + .01 * (1 + 3.2 * (v - 1) ** 3 + 2.2 * (v - 1) ** 2)
    return a + (b - a) * e
ticks, prev = [], hall_cx(0)
for f in range(1, int(HALL_STOP * 200) + 1):
    t = f / 200; x = hall_cx(t)
    for k in range(HALL["n"] + 1):
        px = k * HALL["cw"] + 13
        if prev < px <= x:
            ticks.append(round(t, 3))
    prev = x
# hold each caption through the short sentence pauses
for a_, b_ in zip(caps, caps[1:]):
    if 0 < b_["t0"] - a_["t1"] < .45: a_["t1"] = b_["t0"]
# captions: clear before the title card (merge a trailing fragment into the previous chunk) ...
cut_t = TITLE_IN - .1
for i, c in enumerate(caps):
    if c["t0"] < STORY_IN and c["t1"] > cut_t:
        if c["t0"] > TITLE_IN - .5 and i > 0 and caps[i - 1]["t1"] >= c["t0"] - .05:
            caps[i - 1]["html"] += " " + c["html"]; caps[i - 1]["html"] = re.sub(r"</b> <b>", " ", caps[i - 1]["html"]); caps[i - 1]["t1"] = round(cut_t, 3); c["drop"] = True
        else:
            c["t1"] = round(min(c["t1"], cut_t), 3)
caps = [c for c in caps if not c.get("drop") and c["t1"] - c["t0"] > .12]
# ... and never let a caption ride across a cut into a different scene
for a_, b_ in zip(shots, shots[1:]):
    if a_["scene"] != b_["scene"] and a_["t0"] >= STORY_IN:
        for c in caps:
            if c["t0"] < b_["t0"] - .2 and c["t1"] > b_["t0"]:
                c["t1"] = round(b_["t0"] - .04, 3)
def cap_with(word):
    return next(c for c in caps if word in c["html"])
def shot_of(name): return next(x for x in shots if x["scene"] == name)
def shot_t(name): return shot_of(name)["t0"]
SEQ = [round(cap_with(w)["t0"] + .02, 3) for w in ("Coyotes", "Deer", "dog")]
SCARE = round(TL[-1]["start"] + TL[-1]["dur"] + .3, 3)          # the wrong bark
BOOM = round(SCARE + .45, 3)
EV = dict(howl=SEQ[0], flash=round(shot_t("eyes") + .1, 3), rules=[shot_t(x) for x in ("eyes", "joints", "tape")],
          tape=shot_t("tape"), scratch=shot_t("hallway"), window=round(shot_t("window") + .5, 3),
          scare=SCARE, boom=BOOM, seq=SEQ, cuts=[s_["t0"] for s_, p_ in zip(shots[2:], shots[1:]) if s_["scene"] != p_["scene"]],
          sweep=[s_["t0"] for s_, p_ in zip(shots[2:], shots[1:]) if s_["scene"] != p_["scene"] and s_["scene"] in SWEEP])
KNOCKS = []
print("events", EV)
json.dump(dict(shots=shots, caps=caps, ticks=ticks, hall_stop=HALL_STOP, title_in=TITLE_IN, story_in=STORY_IN, knocks=KNOCKS, ev=EV),
          open("shots.json", "w"), indent=1)

# ---------------------------------------------------------------- html
layers_html = []
for name, ls in SCENES.items():
    inner = []
    for src, depth in ls:
        key, _, mode = src.partition("|")
        inner.append(f'<img class="L {mode}" data-depth="{depth}" src="art/{key}.png">')
    layers_html.append(f'<div class="scene" id="sc-{name}">{"".join(inner)}</div>')
hall_w = HALL["width"]
HTML = f"""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="look.css"><style>
.scene{{position:absolute;left:0;top:0;width:1080px;height:1920px;display:none;transform-origin:0 0}}
.L{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0}}
#hall{{position:absolute;left:0;top:0;height:1920px;width:{hall_w}px;display:none;transform-origin:0 0}}
#hall img{{height:1920px;width:{hall_w}px;display:block}}
#flare{{position:absolute;inset:0;background:radial-gradient(circle at 50% 50%, rgba(255,240,210,.95) 0%, rgba(255,190,120,.5) 24%, rgba(255,60,30,.22) 46%, rgba(0,0,0,0) 70%);opacity:0;mix-blend-mode:screen}}
#red{{position:absolute;inset:0;background:#c8200e;opacity:0;mix-blend-mode:screen}}
#flash{{position:absolute;inset:0;background:#fff2dc;opacity:0}}
#black{{position:absolute;inset:0;background:#000;opacity:0}}
#title{{display:none;top:1390px}}
#title .n{{font-size:150px;line-height:1.1}}
#torch{{position:absolute;inset:0;opacity:0;pointer-events:none}}
#scratch{{position:absolute;top:0;width:3px;height:1920px;background:rgba(255,246,220,.35);display:none}}
</style></head><body><div id="stage">
<div id="content">
<div id="hall"><img src="art/hall.png"></div>
{''.join(layers_html)}
<div id="flare"></div><div id="red"></div>
<div id="header" style="display:none">{BRAND.header_html()}</div>
<div id="title"><div class="n"><span>SKINWALKER</span></div><div class="c" id="tc"></div></div>
<div id="cap"></div>
</div>
<div class="warm"></div><div class="lift"></div><div class="vig2"></div>
<img class="grain" id="grain" src="art/grain/g0.png"><img class="dust" id="dust" src="art/dust/d0.png"><div id="scratch"></div>
<div id="torch"></div><div id="black"></div><div id="flash"></div>
</div>
<script>
const D = {json.dumps(dict(shots=shots, caps=caps, hall=HALL, hall_stop=HALL_STOP, title_in=TITLE_IN, story_in=STORY_IN, knocks=KNOCKS, ev=EV))};
const $ = id => document.getElementById(id);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const ease = u => -(Math.cos(Math.PI * clamp(u, 0, 1)) - 1) / 2;
const hash = n => {{ const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }};
function hallCx(t) {{
  const a = 540, b = D.hall.stop_cx;
  const u = clamp(t / D.hall_stop, 0, 1);
  let e;
  if (u < .93) e = .99 * Math.pow(u / .93, 1.08);
  else {{ const v = (u - .93) / .07; e = .99 + .01 * (1 + 3.2 * Math.pow(v - 1, 3) + 2.2 * Math.pow(v - 1, 2)); }}
  return a + (b - a) * e;
}}
const E = D.ev, END_T = {END};
const SHAKES = [[0.0, 22], [D.hall_stop, 34], [D.title_in, 28], [D.story_in, 10], [E.window, 26], [E.scare, 40], [E.boom, 56]];
E.rules.forEach(r => SHAKES.push([r + .05, 22]));
D.knocks.forEach(k => SHAKES.push([k, 20]));
const PUNCH = [[D.hall_stop, .05], [E.window, .06], [E.scare, .06], [E.boom, .12]];
E.rules.forEach(r => PUNCH.push([r + .05, .035]));
D.knocks.forEach(k => PUNCH.push([k, .025]));
function punch(t) {{ let p = 0; for (const [t0, a] of PUNCH) {{ const d = t - t0; if (d >= 0 && d < .7) p += a * Math.exp(-d / .13); }} return p; }}
D.shots.forEach(s => SHAKES.push([s.t0, 7]));
function shake(t) {{
  let x = 0, y = 0, r = 0;
  for (const [t0, a] of SHAKES) {{
    const d = t - t0; if (d < 0 || d > .6) continue;
    const k = a * Math.exp(-d / .1);
    x += k * (hash(t * 60 + t0) - .5) * 2; y += k * (hash(t * 73 + t0 + 9) - .5) * 2; r += k * .02 * (hash(t * 51 + t0) - .5);
  }}
  return [x, y, r];
}}
const flick = t => (hash(Math.floor(t * 14)) > .3 ? 1 : 0) * (hash(Math.floor(t * 31) + 7) > .15 ? 1 : .4);
function setTime(t) {{
  const sh = D.shots.find(s => t >= s.t0 && t < s.t1) || D.shots[D.shots.length - 1];
  const lt = t - sh.t0, dur = sh.t1 - sh.t0, u = lt / dur;
  const inHall = sh.scene === 'hall';
  $('hall').style.display = inHall ? 'block' : 'none';
  $('header').style.display = inHall ? 'block' : 'none';
  document.querySelectorAll('.scene').forEach(e => e.style.display = 'none');
  const [sx, sy, sr] = shake(t);
  const sway = [5 * Math.sin(t * 1.1) + 3 * Math.sin(t * 2.3), 4 * Math.sin(t * .9 + 1), .25 * Math.sin(t * .7)];
  if (inHall) {{
    const cx = hallCx(t);
    let s = 1.0, fy = 960;
    if (t > D.hall_stop) {{ const k = ease((t - D.hall_stop) / .7); s = 1 + .1 * k; fy = 960 + 120 * k; }}
    const img = $('hall');
    img.style.transform = `translate(${{540 - cx * s + sx + sway[0] * .4}}px,${{960 - fy * s + sy}}px) scale(${{s}})`;
    const v = t < D.hall_stop ? Math.abs(hallCx(t + .01) - hallCx(t)) * 100 : 0;
    img.style.filter = v > 60 ? `url(#mb${{Math.min(4, Math.round(v / 320))}})` : 'none';
    $('flare').style.opacity = t > D.hall_stop ? Math.exp(-(t - D.hall_stop) / .3) : 0;
    $('red').style.opacity = t > D.hall_stop ? .3 * Math.exp(-(t - D.hall_stop) / .4) * (0.6 + .4 * Math.sin(t * 40)) : 0;
  }} else {{
    $('flare').style.opacity = 0; $('red').style.opacity = 0;
    const el = $('sc-' + sh.scene);
    el.style.display = 'block';
    const c = sh.cam;
    const k = ease(u);
    const s = Math.max(1.03, c[0] + (c[3] - c[0]) * k) * (1 + punch(t));
    const fx = c[1] + (c[4] - c[1]) * k, fy = c[2] + (c[5] - c[2]) * k;
    const LU = sh.L0 !== undefined ? clamp((t - sh.L0) / (sh.L1 - sh.L0), 0, 1) : u;   // progress over the whole line
    el.querySelectorAll('.L').forEach(L => {{
      const d = +L.dataset.depth || 1;
      const ls = 1 + (s - 1) * d;
      let lfx = 540 + (fx - 540) * d, lfy = 960 + (fy - 960) * d;
      lfx = clamp(lfx, 540 / ls + 14, 1080 - 540 / ls - 14); lfy = clamp(lfy, 960 / ls + 14, 1920 - 960 / ls - 14);
      let tf = `translate(${{540 - lfx * ls + sx + sway[0] * d}}px,${{960 - lfy * ls + sy + sway[1] * d}}px) rotate(${{sway[2] + sr}}deg) scale(${{ls}})`;
      if (L.classList.contains('snow')) tf += ` translate(${{12 * Math.sin(t * .8)}}px,${{-150 + 170 * u}}px)`;
      if (L.classList.contains('drift')) tf += ` translate(${{18 * Math.sin(t * .5) + 30 * u}}px,${{-40 * u + 8 * Math.sin(t * .7)}}px)`;
      if (L.classList.contains('fogd')) tf += ` translate(${{-60 + 120 * u}}px,0px)`;
      if (L.classList.contains('prowl')) tf += ` translate(${{-150 + 180 * LU}}px,${{-4 * Math.abs(Math.sin(t * 5))}}px)`;
      if (L.classList.contains('rise')) {{ const k = 1 - ease(clamp((LU - .05) / .45, 0, 1)); tf += ` translate(0px,${{300 * k}}px)`; }}
      if (L.classList.contains('spinL')) tf += ` translate(470px,882px) rotate(${{-t * 220}}deg) translate(-470px,-882px)`;
      if (L.classList.contains('spinR')) tf += ` translate(610px,882px) rotate(${{-t * 260 + 40 * Math.sin(t * 9)}}deg) translate(-610px,-882px)`;
      if (L.classList.contains('breathe2')) tf += ` translate(520px,1080px) scale(${{1 + .012 * Math.sin(t * 2.2)}},${{1 + .03 * Math.sin(t * 2.2)}}) translate(-520px,-1080px)`;
      if (L.classList.contains('scratch')) tf += ` translate(${{5 * Math.sin(t * 37) + 3 * Math.sin(t * 13)}}px,${{2 * Math.sin(t * 29)}}px)`;
      if (L.classList.contains('creep')) tf += ` translate(${{-260 + 300 * ease(LU)}}px,0px)`;
      if (L.classList.contains('march')) tf += ` translate(${{-150 + 260 * LU}}px,${{-6 * Math.abs(Math.sin(t * 8))}}px)`;
      if (L.classList.contains('walk')) {{
        const sc = 1 - .14 * LU;
        tf += ` translate(${{60 * LU}}px,${{-30 * LU - 8 * Math.abs(Math.sin(t * 5))}}px) translate(600px,1540px) scale(${{sc}}) translate(-600px,-1540px)`;
      }}
      if (L.classList.contains('kick')) tf += ` translate(600px,830px) rotate(${{9 * Math.sin(t * 15)}}deg) translate(-600px,-830px)`;
      if (L.classList.contains('stamp')) {{
        const d = t - E.stamp;
        const k2 = d < 0 ? 0 : 1.4 - .4 * clamp(d / .1, 0, 1);
        L.style.opacity = d < 0 ? 0 : 1;
        tf += ` translate(540px,820px) scale(${{k2 || 1}}) translate(-540px,-820px)`;
      }}
      L.style.transform = tf;
      let f = '';
      if (L.classList.contains('pulse')) f = `brightness(${{1 + .12 * Math.sin(t * 23) * Math.sin(t * 7)}})`;
      if (L.classList.contains('candle') || L.classList.contains('torch')) f = `brightness(${{.94 + .08 * Math.sin(t * 17) + .05 * Math.sin(t * 41)}})`;
      if (L.classList.contains('glow')) f = `brightness(${{.95 + .1 * Math.sin(t * 6)}})`;
      if (L.classList.contains('fade')) {{
        const d = t - E.boom;
        f = d < 0 ? `brightness(${{.95 + .1 * Math.sin(t * 6)}})` : `brightness(${{Math.max(.06, 1.6 * Math.exp(-d / .09) + .06 + .9 * Math.exp(-d / .22))}})`;
      }}
      if (L.classList.contains('eyes')) L.style.opacity = .85 + .15 * Math.sin(t * 9);
      L.style.filter = f;
      if (L.classList.contains('breathe')) L.style.opacity = .55 + .45 * Math.sin(t * 2.2) ** 2;
      if (L.classList.contains('snap')) L.style.opacity = lt < .3 ? 0 : 1;
      if (L.classList.contains('late')) L.style.opacity = t < E.window ? 0 : 1;
      if (L.classList.contains('blinkg')) L.style.opacity = (t % 1.7) < .16 ? 0 : 1;
      if (L.classList.contains('blinkr')) L.style.opacity = Math.floor(t * 2.5) % 2 ? .15 : 1;
      ['seq1', 'seq2', 'seq3'].forEach((c, i) => {{ if (L.classList.contains(c)) {{ const d = t - E.seq[i]; L.style.opacity = clamp(d / .12, 0, 1); }} }});
    }});
  }}
  // ---- title card (no captions)
  const inTitle = sh.scene === 'title';
  $('title').style.display = inTitle ? 'block' : 'none';
  if (inTitle) {{
    const k = clamp(lt / .16, 0, 1);
    $('title').querySelector('.n').style.transform = `scale(${{1.7 - .7 * (1 - Math.pow(1 - k, 3))}})`;
    const sub = 'CASE FILE 004 // FOUR CORNERS';
    const n = Math.floor(clamp((lt - .18) / .75, 0, 1) * sub.length);
    $('tc').textContent = sub.slice(0, n) + (n < sub.length && Math.floor(t * 8) % 2 ? '_' : '');
  }}
  // ---- black / flash
  let blk = 0;
  for (const c of E.cuts) if (!E.sweep.includes(c)) {{ const d = Math.abs(t - c); if (d < .13) blk = Math.max(blk, 1 - d / .13); }}   // dark blink
  if (t > E.boom + .35) blk = Math.max(blk, clamp((t - E.boom - .35) / .25, 0, 1));                                                      // dark hold to the end
  $('black').style.opacity = blk;
  // flashlight sweep: a torch beam swings across the dark and lands on the new shot
  const tr = $('torch'); let tw = -1;
  for (const c of E.sweep) if (t >= c - .04 && t < c + .62) tw = t - c;
  if (tw >= 0) {{
    const k = ease(clamp(tw / .5, 0, 1));
    const x = -10 + 70 * k, y = 34 + 16 * Math.sin(k * 3.1), r = 160 + 900 * Math.pow(k, 2.2);
    tr.style.background = `radial-gradient(circle at ${{x}}% ${{y}}%, rgba(255,246,220,.10) 0px, rgba(0,0,0,0) ${{r}}px, rgba(0,0,0,.96) ${{r + 140}}px)`;
    tr.style.opacity = 1 - clamp((tw - .45) / .17, 0, 1);
  }} else tr.style.opacity = 0;
  let fl = 0;
  for (const tf of [0.0, D.hall_stop, D.title_in, E.window]) if (t >= tf && t < tf + .12) fl = Math.max(fl, .5 * (1 - (t - tf) / .12));
  if (t >= E.boom && t < E.boom + .16) fl = Math.max(fl, .6 * (1 - (t - E.boom) / .16));
  $('flash').style.opacity = fl;
  $('flash').style.background = t >= E.window - .2 ? '#ffb01a' : '#fff2dc';
  // ---- caption
  const cp = D.caps.find(c => t >= c.t0 && t < c.t1);
  const cap = $('cap');
  if (cp && !inTitle) {{
    if (cap.dataset.h !== cp.html) {{ cap.innerHTML = cp.html; cap.dataset.h = cp.html; }}
    const k = clamp((t - cp.t0) / .09, 0, 1);
    cap.style.transform = `translateY(-50%) scale(${{1.1 - .1 * k}})`; cap.style.opacity = .4 + .6 * k;
  }} else {{ cap.innerHTML = ''; cap.dataset.h = ''; }}
  // ---- film texture: grain every frame, dust/scratches every couple of frames, gate weave
  const fr = Math.floor(t * 30);
  $('grain').src = `art/grain/g${{fr % 6}}.png`;
  const dk = Math.floor(fr / 2);
  $('dust').src = `art/dust/d${{Math.floor(hash(dk) * 10)}}.png`;
  $('dust').style.opacity = hash(dk + .5) > .25 ? .8 : 0;
  const scr = $('scratch');
  if (hash(Math.floor(fr / 3) + 3.3) > .72) {{ scr.style.display = 'block'; scr.style.left = (80 + hash(Math.floor(fr / 3)) * 920) + 'px'; }}
  else scr.style.display = 'none';
  $('content').style.filter = `sepia(.36) saturate(.92) contrast(1.07) brightness(${{(.97 + .025 * (hash(fr * .37) - .5)).toFixed(3)}})`;
}}
window.setTime = setTime;
</script>
<svg width="0" height="0" style="position:absolute"><defs>
""" + "".join(f'<filter id="mb{k}" x="-5%" y="0" width="110%" height="100%"><feGaussianBlur stdDeviation="{1+k*0.6:.1f} 0"/></filter>' for k in range(5)) + """
</defs></svg>
</body></html>"""
open("index.html", "w").write(HTML)
print(len(shots), "shots;", len(caps), "captions;", len(ticks), "ticks")
for s in shots: print(f'{s["t0"]:6.2f}-{s["t1"]:6.2f} {s["t1"]-s["t0"]:4.2f}s {s["scene"]}')
