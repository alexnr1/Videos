#!/usr/bin/env python3
"""SURVIVAL template (ep05 Black Shuck): build index.html (animated timeline, length END) + shots.json from timeline.json.
0-5 s: first-person hook shot under a huge two-line top banner. Then the reveal, the title card and the story;
each of the three rules keeps its banner up for both of its lines. Length comes from the voice."""
import json, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import brand as BRAND
import shutil
for tex in ("grain", "dust"):   # film-texture frames live in generator/assets
    if not os.path.isdir(f"art/{tex}"): shutil.copytree(f"../../assets/{tex}", f"art/{tex}")
TL = json.load(open("timeline.json"))
from script import HOLD, RULES
FPS = 30
END = round(TL[-1]["start"] + TL[-1]["dur"] + HOLD, 2)          # length comes from the voice
HOOK_END = 5.0                                                  # the top banner holds 0.0-5.0 s
HOOK = ("IF YOU SEE THIS DOG AT 3 AM", "DO NOT RUN.")
RULE_TXT = {1: ("NEVER LOOK AT ITS EYES", ""), 2: ("NEVER RUN", ""), 3: ("NEVER TURN AROUND", "WHEN YOU HEAR HEAVY PAWS BEHIND YOU")}
TITLE, SUB = "BLACK SHUCK", "CASE FILE 005 // EAST ANGLIA"
LN = {l["id"]: l for l in TL}
TITLE_IN = round(LN["b04"]["start"] + LN["b04"]["dur"] + .06, 3)
STORY_IN = round(LN["b05"]["start"] - .08, 3)

SCENES = {   # layer "art|modes" -- modes animate the still art (living illustrations)
 "hook":    [("hook", 1), ("hook_glow|flick", 1), ("hook_eyes|eyes", 1), ("mistroll|fogd", 1.03), ("hook_phone", 1.0), ("motes|drift", 1.12)],
 "lamp":    [("lamp", 1), ("lamp_glow1|dies", 1), ("lamp_eyes|eyes", 1), ("mistroll|fogd", 1.03)],
 "phone":   [("phone_bg", 1), ("phone_eyes|appear", 1), ("phone_lit|lit", 1)],
 "reveal":  [("reveal", 1), ("reveal_glow|flick", 1), ("reveal_eyes|eyes", 1), ("reveal_breath|breathe", 1), ("mistroll|fogd", 1.03)],
 "title":   [("title", 1)],
 "rule1":   [("rule1", 1), ("rule1_eyes|eyes", 1), ("mistroll|fogd", 1.04)],
 "shoes":   [("shoes", 1), ("shoes_breath|breathe", 1.04)],
 "rule2":   [("rule2", 1), ("rule2_eyes|eyes", 1), ("mistroll|fogd", 1.04)],
 "hedge":   [("hedge|bob", 1), ("hedge_glow|flick bob", 1), ("hedge_front|breatheH bob", 1.06), ("hedge_eyes|eyes breatheH bob", 1.06),
             ("hedge_breath|breathe bob", 1.06), ("motes|drift", 1.12)],
 "shadow":  [("shadow|bob", 1), ("shadow_dog|loom bob", 1), ("shadow_me|bob", 1)],
 "paws":    [("paws", 1), ("lamps_die|dieseq", 1), ("paw_big|stomp", 1.05)],
 "cottage": [("cottage|bob", 1), ("cottage_glow|flick bob", 1), ("mistroll|fogd", 1.03)],
 "home":    [("home", 1), ("home_bolt|slide", 1)],
 "mirror":  [("mirror|fade", 1), ("mirror_eyes|eyes", 1), ("mirror_crack|crack", 1)],
}
ALT = {"paws": "shadow"}                                   # long line: the second camera move cuts to a different shot
NOSPLIT = {"hook", "lamp", "title", "mirror", "reveal", "phone", "rule2", "shadow"}
SWEEP = {"phone", "rule1", "hedge", "cottage"}             # phone-torch sweep in; every other cut is a dark blink
SAME = {("hook", "lamp")}                                  # one continuous moment: captions may ride this cut

# ---------------------------------------------------------------- shots
l1, l2 = TL[0], TL[1]
shots = [dict(scene=l1["scene"], t0=0.0, t1=HOOK_END, L0=0.0, L1=HOOK_END, cam=list(l1["cam"])),
         dict(scene=l2["scene"], t0=HOOK_END, t1=round(TL[2]["start"] - .08, 3), L0=HOOK_END, L1=round(TL[2]["start"] - .08, 3), cam=list(l2["cam"]))]
TITLE_AFTER = "b04"
for i, l in enumerate(TL[2:], 2):
    t0 = round(l["start"] - .08, 3)
    if TL[i - 1]["id"] == TITLE_AFTER: t0 = STORY_IN
    t1 = END if i == len(TL) - 1 else round(TL[i + 1]["start"] - .08, 3)
    if l["id"] == TITLE_AFTER: t1 = TITLE_IN
    shots.append(dict(scene=l["scene"], t0=t0, t1=t1, L0=t0, L1=t1, cam=l["cam"] or [1.05, 540, 960, 1.15, 540, 960]))
    if l["id"] == TITLE_AFTER:
        shots.append(dict(scene="title", t0=TITLE_IN, t1=STORY_IN, cam=[1.12, 540, 900, 1.03, 540, 940]))
out = []
for s in shots:   # cuts every ~2.5-4 s: long lines get a second camera move (or a second shot)
    d = s["t1"] - s["t0"]
    if s["scene"] not in NOSPLIT and d > 3.4:
        m = round(s["t0"] + d / 2, 3)
        c = s["cam"]
        a = dict(s, t1=m, cam=[c[0], c[1], c[2], (c[0] + c[3]) / 2, (c[1] + c[4]) / 2, (c[2] + c[5]) / 2])
        b = dict(s, t0=m, cam=[c[3] * 1.06, c[4], c[5] + 30, c[3] * 1.16, c[4], c[5] - 10])
        if s["scene"] in ALT:
            b = dict(b, scene=ALT[s["scene"]], cam=[1.16, 540, 1080, 1.26, 540, 1100])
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
    merged = []   # never leave one orphan word on its own card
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
            if w.startswith("*") or w.startswith("...*"): INK[0] = True
            on = INK[0]
            if w.rstrip(".,?!:…").endswith("*") or w.endswith("*"): INK[0] = False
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
for c in caps:
    for _ in range(3):
        c["html"] = re.sub(r"<b>([^<]*)</b> <b>", r"<b>\1 ", c["html"])
    c["html"] = re.sub(r"\*", "", c["html"])
for a_, b_ in zip(caps, caps[1:]):   # hold each caption through the short sentence pauses
    if 0 < b_["t0"] - a_["t1"] < .45: a_["t1"] = b_["t0"]
# captions: nothing over the title card ...
for c in caps:
    if c["t0"] < STORY_IN and c["t1"] > TITLE_IN - .04:
        c["t1"] = round(min(c["t1"], TITLE_IN - .04), 3)
caps = [c for c in caps if c["t1"] - c["t0"] > .12]
# ... and never let a caption ride across a cut into a different scene
for a_, b_ in zip(shots, shots[1:]):
    if a_["scene"] != b_["scene"] and (a_["scene"], b_["scene"]) not in SAME:
        for c in caps:
            if c["t0"] < b_["t0"] - .2 and c["t1"] > b_["t0"]:
                c["t1"] = round(b_["t0"] - .04, 3)

def cap_with(word): return next(c for c in caps if word in c["html"])
def shot_of(name): return next(x for x in shots if x["scene"] == name)
def shot_t(name): return shot_of(name)["t0"]
SCARE = round(TL[-1]["start"] + TL[-1]["dur"] + .3, 3)          # the snarl right behind you
BOOM = round(SCARE + .45, 3)
RULESPAN = []
for n in (1, 2, 3):
    ids = [k for k, v in RULES.items() if v == n]
    a = round(LN[ids[0]]["start"] - .08, 3)
    nxt = [l for l in TL if l["start"] > LN[ids[-1]]["start"]]
    RULESPAN.append([a, round(nxt[0]["start"] - .08, 3)])
def cap_re(pat, after=0): return next(c for c in caps if re.search(pat, c["html"]) and c["t0"] >= after)
die0 = cap_with("lamps")["t0"]
EV = dict(reveal=shot_t("reveal"), lampout=round(cap_re(r"out</b>")["t0"] + .12, 3),
          rules=[r[0] for r in RULESPAN], rulespan=RULESPAN,
          black=round(cap_with("black")["t0"] + .1, 3), eyes=round(cap_re("eyes", LN["b16"]["start"] - .1)["t0"] + .05, 3),
          die=[round(die0 + k * .42, 3) for k in range(3)],
          lock=round(cap_with("lock")["t0"] + .3, 3), stop=round(cap_re("stop", LN["b14"]["start"])["t0"] + .05, 3),
          loom=[shot_t("shadow"), RULESPAN[2][1]], step=.87, strike=[],
          scare=SCARE, boom=BOOM,
          cuts=[s_["t0"] for s_, p_ in zip(shots[1:], shots) if s_["scene"] != p_["scene"]],
          sweep=[s_["t0"] for s_, p_ in zip(shots[1:], shots) if s_["scene"] != p_["scene"] and s_["scene"] in SWEEP])
print("events", EV)
json.dump(dict(shots=shots, caps=caps, title_in=TITLE_IN, story_in=STORY_IN, hook_end=HOOK_END, ev=EV, end=END),
          open("shots.json", "w"), indent=1)

# ---------------------------------------------------------------- html
layers_html = []
for name, ls in SCENES.items():
    inner = []
    for src, depth in ls:
        key, _, mode = src.partition("|")
        inner.append(f'<img class="L {mode}" data-depth="{depth}" src="art/{key}.png">')
    layers_html.append(f'<div class="scene" id="sc-{name}">{"".join(inner)}</div>')
rules_html = "".join(f'<div class="rule" id="rule{n}"><div class="n">RULE {n}</div><div class="t">{a}</div>'
                     + (f'<div class="s">{b}</div>' if b else "") + '</div>' for n, (a, b) in RULE_TXT.items())
HTML = f"""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="look.css"><style>
.scene{{position:absolute;left:0;top:0;width:1080px;height:1920px;display:none;transform-origin:0 0}}
.L{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0}}
#flash{{position:absolute;inset:0;background:#fff2dc;opacity:0}}
#black{{position:absolute;inset:0;background:#000;opacity:0}}
#torch{{position:absolute;inset:0;opacity:0;pointer-events:none}}
#scratch{{position:absolute;top:0;width:3px;height:1920px;background:rgba(255,246,220,.35);display:none}}
#title{{display:none;top:1250px}}
#title .n{{font-size:150px;line-height:1.05}}
#title .r{{font-family:Anton;font-size:70px;color:#fff;letter-spacing:3px;margin-top:14px;-webkit-text-stroke:8px #000;paint-order:stroke fill;text-shadow:0 6px 0 #000}}
#header{{display:none}}
#hook{{position:absolute;left:0;top:232px;width:1080px;text-align:center;transform-origin:50% 0}}
#hook .a{{font-family:Anton;font-size:82px;line-height:1.02;color:#fff;letter-spacing:1px;-webkit-text-stroke:11px #000;paint-order:stroke fill;
  text-shadow:0 8px 0 #000, 0 0 34px rgba(0,0,0,.95)}}
#hook .b{{font-family:Anton;font-size:178px;line-height:.98;color:#ec1c12;letter-spacing:2px;margin-top:4px;-webkit-text-stroke:13px #000;paint-order:stroke fill;
  text-shadow:0 10px 0 #000, 0 0 46px rgba(255,30,10,.55)}}
.rule{{position:absolute;left:40px;width:1000px;top:236px;text-align:center;display:none;transform-origin:50% 0}}
.rule .n{{display:inline-block;font-family:Anton;font-size:58px;line-height:1.1;color:#fff;background:#c81c10;padding:0 30px 4px;letter-spacing:6px;
  border:6px solid #000;transform:rotate(-2.5deg);box-shadow:0 8px 0 #000}}
.rule .t{{font-family:Anton;font-size:96px;line-height:1.0;color:#fff;margin-top:16px;-webkit-text-stroke:11px #000;paint-order:stroke fill;text-shadow:0 8px 0 #000;text-wrap:balance}}
.rule .s{{font-family:Anton;font-size:52px;line-height:1.05;color:#ff4a32;margin-top:8px;-webkit-text-stroke:8px #000;paint-order:stroke fill;text-shadow:0 6px 0 #000;text-wrap:balance}}
</style></head><body><div id="stage">
<div id="content">
{''.join(layers_html)}
<div id="title"><div class="n"><span>{TITLE}</span></div><div class="r">3 RULES TO SURVIVE</div><div class="c" id="tc"></div></div>
<div id="cap"></div>
</div>
<div class="warm"></div><div class="lift"></div><div class="vig2"></div>
<img class="grain" id="grain" src="art/grain/g0.png"><img class="dust" id="dust" src="art/dust/d0.png"><div id="scratch"></div>
<div id="header">{BRAND.header_html()}</div>
<div id="hook"><div class="a">{HOOK[0]}</div><div class="b">{HOOK[1]}</div></div>
{rules_html}
<div id="torch"></div><div id="black"></div><div id="flash"></div>
</div>
<script>
const D = {json.dumps(dict(shots=shots, caps=caps, title_in=TITLE_IN, story_in=STORY_IN, hook_end=HOOK_END, ev=EV))};
const $ = id => document.getElementById(id);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const ease = u => -(Math.cos(Math.PI * clamp(u, 0, 1)) - 1) / 2;
const hash = n => {{ const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }};
const E = D.ev, END_T = {END};
const SHAKES = [[E.lampout, 22], [E.reveal, 26], [E.black, 18], [E.eyes, 30], [D.title_in, 28], [D.story_in, 10], [E.lock, 16], [E.scare, 40], [E.boom, 56]];
E.rules.forEach(r => SHAKES.push([r + .05, 24]));
E.strike.forEach(r => SHAKES.push([r, 14]));
const PUNCH = [[E.lampout, .04], [E.reveal, .05], [E.eyes, .06], [E.lock, .03], [E.scare, .07], [E.boom, .12]];
E.rules.forEach(r => PUNCH.push([r + .05, .04]));
function punch(t) {{ let p = 0; for (const [t0, a] of PUNCH) {{ const d = t - t0; if (d >= 0 && d < .7) p += a * Math.exp(-d / .13); }} return p; }}
D.shots.forEach(s => {{ if (s.t0 > 0) SHAKES.push([s.t0, 7]); }});
function shake(t) {{
  let x = 0, y = 0, r = 0;
  for (const [t0, a] of SHAKES) {{
    const d = t - t0; if (d < 0 || d > .6) continue;
    const k = a * Math.exp(-d / .1);
    x += k * (hash(t * 60 + t0) - .5) * 2; y += k * (hash(t * 73 + t0 + 9) - .5) * 2; r += k * .02 * (hash(t * 51 + t0) - .5);
  }}
  return [x, y, r];
}}
function stampIn(el, d) {{   // banner slam: big -> settle with a tiny overshoot
  const k = clamp(d / .16, 0, 1);
  const s = d < .16 ? 1.35 - .38 * (1 - Math.pow(1 - k, 3)) : 1 + .03 * Math.exp(-(d - .16) / .08) * Math.cos((d - .16) * 40);
  el.style.transform = `scale(${{s}})`; el.style.opacity = clamp(d / .06, 0, 1);
}}
function setTime(t) {{
  const sh = D.shots.find(s => t >= s.t0 && t < s.t1) || D.shots[D.shots.length - 1];
  const lt = t - sh.t0, dur = sh.t1 - sh.t0, u = lt / dur;
  document.querySelectorAll('.scene').forEach(e => e.style.display = 'none');
  const [sx, sy, sr] = shake(t);
  const sway = [5 * Math.sin(t * 1.1) + 3 * Math.sin(t * 2.3), 4 * Math.sin(t * .9 + 1), .25 * Math.sin(t * .7)];
  const el = $('sc-' + sh.scene);
  el.style.display = 'block';
  const c = sh.cam;
  const k = ease(u);
  const s = Math.max(1.03, c[0] + (c[3] - c[0]) * k) * (1 + punch(t));
  const fx = c[1] + (c[4] - c[1]) * k, fy = c[2] + (c[5] - c[2]) * k;
  const LU = sh.L0 !== undefined ? clamp((t - sh.L0) / (sh.L1 - sh.L0), 0, 1) : u;   // progress over the whole line
  const step = E.step, ph = (t / step) % 1;
  el.querySelectorAll('.L').forEach(L => {{
    const d = +L.dataset.depth || 1;
    const ls = 1 + (s - 1) * d;
    let lfx = 540 + (fx - 540) * d, lfy = 960 + (fy - 960) * d;
    lfx = clamp(lfx, 540 / ls + 14, 1080 - 540 / ls - 14); lfy = clamp(lfy, 960 / ls + 14, 1920 - 960 / ls - 14);
    let tf = `translate(${{540 - lfx * ls + sx + sway[0] * d}}px,${{960 - lfy * ls + sy + sway[1] * d}}px) rotate(${{sway[2] + sr}}deg) scale(${{ls}})`;
    const has = c => L.classList.contains(c);
    if (has('bob')) tf += ` translate(${{4 * Math.sin(t * Math.PI / step)}}px,${{9 * Math.abs(Math.sin(t * Math.PI / step))}}px)`;   // your walking steps
    if (has('drift')) tf += ` translate(${{18 * Math.sin(t * .5) + 30 * u}}px,${{-40 * u + 8 * Math.sin(t * .7)}}px)`;
    if (has('fogd')) tf += ` translate(${{-70 + 140 * u}}px,0px)`;
    if (has('march')) tf += ` translate(${{-160 + 300 * LU}}px,${{-5 * Math.abs(Math.sin(t * 5))}}px)`;
    if (has('rain')) {{ const f = (t * 2.6) % 1; tf += ` translate(${{-80 * f}}px,${{560 * f}}px)`; }}
    if (has('breatheH')) tf += ` translate(-40px,1000px) scale(${{1 + .03 * Math.sin(t * 1.7)}}) translate(40px,-1000px)`;
    if (has('loom')) {{ const q = ease(clamp((t - E.loom[0]) / (E.loom[1] - E.loom[0]), 0, 1)); const sc = .62 + .62 * q;
      tf += ` translate(540px,1960px) scale(${{sc}}) translate(-540px,-1960px)`; L.style.opacity = .45 + .55 * q; }}
    if (has('stomp')) tf += ` translate(0px,${{-26 * Math.max(0, Math.sin(ph * 2 * Math.PI))}}px)`;
    if (has('slide')) tf += ` translate(${{-100 * ease((t - E.lock) / .22)}}px,0px)`;
    if (has('pend')) tf += ` translate(200px,820px) rotate(${{16 * Math.sin(t * 2.6)}}deg) translate(-200px,-820px)`;
    if (has('ripple')) tf += ` translate(540px,840px) scale(${{1 + .03 * Math.sin(t * 5)}},${{1 - .04 * Math.sin(t * 5)}}) translate(-540px,-840px)`;
    L.style.transform = tf;
    let f = '';
    if (has('candle')) f = `brightness(${{.9 + .12 * Math.sin(t * 17) + .07 * Math.sin(t * 41)}})`;
    if (has('fade')) {{
      const dd = t - E.boom;
      f = dd < 0 ? `brightness(${{.95 + .1 * Math.sin(t * 6)}})` : `brightness(${{Math.max(.06, 1.6 * Math.exp(-dd / .09) + .06 + .9 * Math.exp(-dd / .22))}})`;
    }}
    L.style.filter = f;
    if (has('eyes')) L.style.opacity = .8 + .2 * Math.sin(t * 9) * Math.sin(t * 3.3);
    if (has('breathe')) L.style.opacity = .5 * Math.max(0, Math.sin(t * 1.7)) ** 2;
    if (has('strike')) L.style.opacity = E.strike.some(s0 => (t - s0 >= 0 && t - s0 < .07) || (t - s0 >= .13 && t - s0 < .2)) ? 1 : 0;
    if (has('crack')) L.style.opacity = t >= E.boom ? 1 : 0;
    const fl1 = hash(Math.floor(t * 18)) > .12 ? 1 : .35;
    if (has('flick')) L.style.opacity = (.86 + .14 * Math.sin(t * 13) * Math.sin(t * 5.3)) * fl1;
    if (has('dies')) {{ const dd = t - E.lampout; L.style.opacity = dd >= 0 ? 0 : dd > -1.1 ? (hash(Math.floor(t * 22)) > .45 ? 1 : .08) : .9 + .1 * Math.sin(t * 13); }}
    if (has('lit')) {{ const dd = t - E.black; L.style.opacity = dd >= 0 ? 0 : dd > -.25 ? (hash(Math.floor(t * 30)) > .5 ? 1 : 0) : 1; }}
    if (has('appear')) L.style.opacity = ease(clamp((t - E.eyes) / .5, 0, 1));
    if (has('dieseq')) L.style.opacity = (1 - E.die.filter(x => t >= x).length / 3) * fl1;
  }});
  // ---- the hook banner: 0.0-5.0 s, already up on the very first frame (no fade-in, no flash)
  const hk = $('hook');
  if (t < D.hook_end) {{
    hk.style.display = 'block';
    const p = 1 + .018 * Math.sin(t * 7);
    hk.style.transform = `scale(${{t < .12 ? 1.06 - .5 * t : 1}})`;
    hk.querySelector('.b').style.transform = `scale(${{p}})`;
  }} else hk.style.display = 'none';
  // ---- rule banners: up for both lines of each rule
  E.rulespan.forEach(([a, b], i) => {{
    const r = $('rule' + (i + 1));
    if (t >= a && t < b) {{ r.style.display = 'block'; stampIn(r, t - a); }} else r.style.display = 'none';
  }});
  // ---- title card (no captions) + the channel plaque
  const inTitle = sh.scene === 'title';
  $('title').style.display = inTitle ? 'block' : 'none';
  $('header').style.display = inTitle ? 'block' : 'none';
  if (inTitle) {{
    const kk = clamp(lt / .16, 0, 1);
    $('title').querySelector('.n').style.transform = `scale(${{1.7 - .7 * (1 - Math.pow(1 - kk, 3))}})`;
    const sub = '{SUB}';
    const n = Math.floor(clamp((lt - .18) / .75, 0, 1) * sub.length);
    $('tc').textContent = sub.slice(0, n) + (n < sub.length && Math.floor(t * 8) % 2 ? '_' : '');
  }}
  // ---- black / flash
  let blk = 0;
  for (const c0 of E.cuts) if (!E.sweep.includes(c0)) {{ const dd = Math.abs(t - c0); if (dd < .13) blk = Math.max(blk, 1 - dd / .13); }}   // dark blink
  if (t > E.boom + .35) blk = Math.max(blk, clamp((t - E.boom - .35) / .25, 0, 1));                                                          // dark hold to the end
  $('black').style.opacity = blk;
  const tr = $('torch'); let tw = -1;    // flashlight sweep: your phone torch swings across the dark and lands on the new shot
  for (const c0 of E.sweep) if (t >= c0 - .04 && t < c0 + .62) tw = t - c0;
  if (tw >= 0) {{
    const q = ease(clamp(tw / .5, 0, 1));
    const x = -10 + 70 * q, y = 34 + 16 * Math.sin(q * 3.1), r = 160 + 900 * Math.pow(q, 2.2);
    tr.style.background = `radial-gradient(circle at ${{x}}% ${{y}}%, rgba(220,232,255,.10) 0px, rgba(0,0,0,0) ${{r}}px, rgba(0,0,0,.96) ${{r + 140}}px)`;
    tr.style.opacity = 1 - clamp((tw - .45) / .17, 0, 1);
  }} else tr.style.opacity = 0;
  let fl = 0, fc = '#fff2dc';
  if (t >= D.title_in && t < D.title_in + .12) fl = .5 * (1 - (t - D.title_in) / .12);
  for (const s0 of E.strike) if (t >= s0 && t < s0 + .2) {{ fl = Math.max(fl, .35 * (1 - (t - s0) / .2)); fc = '#dde4ff'; }}
  if (t >= E.boom && t < E.boom + .16) {{ fl = .6 * (1 - (t - E.boom) / .16); fc = '#ff3a10'; }}
  $('flash').style.opacity = fl; $('flash').style.background = fc;
  // ---- caption
  const cp = D.caps.find(c0 => t >= c0.t0 && t < c0.t1);
  const cap = $('cap');
  if (cp && !inTitle) {{
    if (cap.dataset.h !== cp.html) {{ cap.innerHTML = cp.html; cap.dataset.h = cp.html; }}
    const kk = clamp((t - cp.t0) / .09, 0, 1);
    cap.style.transform = `translateY(-50%) scale(${{1.1 - .1 * kk}})`; cap.style.opacity = .4 + .6 * kk;
  }} else {{ cap.innerHTML = ''; cap.dataset.h = ''; }}
  // ---- film texture: grain every frame, dust/scratches every couple of frames
  const fr = Math.floor(t * 30);
  $('grain').src = `art/grain/g${{fr % 6}}.png`;
  const dk = Math.floor(fr / 2);
  $('dust').src = `art/dust/d${{Math.floor(hash(dk) * 10)}}.png`;
  $('dust').style.opacity = hash(dk + .5) > .25 ? .8 : 0;
  const scr = $('scratch');
  if (hash(Math.floor(fr / 3) + 3.3) > .72) {{ scr.style.display = 'block'; scr.style.left = (80 + hash(Math.floor(fr / 3)) * 920) + 'px'; }}
  else scr.style.display = 'none';
  $('content').style.filter = `sepia(.3) saturate(.95) contrast(1.08) brightness(${{(1.1 + .025 * (hash(fr * .37) - .5)).toFixed(3)}})`;
}}
window.setTime = setTime;
</script>
</body></html>"""
open("index.html", "w").write(HTML)
print(len(shots), "shots;", len(caps), "captions; END", END)
for s in shots: print(f'{s["t0"]:6.2f}-{s["t1"]:6.2f} {s["t1"]-s["t0"]:4.2f}s {s["scene"]}')
