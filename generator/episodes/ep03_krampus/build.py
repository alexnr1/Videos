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
FPS, END = 30, 66.8
HALL_STOP, TITLE_IN, STORY_IN = 5.0, 6.5, 7.58

SCENES = {
 "title":    [("title", 1)],
 "alps":     [("alps", 1), ("snowfx|snow", 1.1)],
 "partner":  [("partner", 1), ("snowfx|snow", 1.1)],
 "claw":     [("claw", 1)],
 "calendar": [("calendar", 1)],
 "chains":   [("chains", 1), ("chains_shadow|creep", 1), ("snowfx|snow", 1.1)],
 "boots":    [("boots|candle", 1)],
 "basket":   [("basket_bg", 1), ("basket_kr|walk", 1), ("basket_legs|walk kick", 1), ("snowfx|snow", 1.1)],
 "cave":     [("cave", 1), ("cave_eyes|eyes", 1), ("snowfx|snow", 1.1)],
 "postcard": [("postcard", 1)],
 "postback": [("postback", 1)],
 "ban":      [("ban", 1), ("ban_stamp|stamp", 1)],
 "ban2":     [("ban2", 1), ("ban_slash|snap", 1)],
 "parade":   [("parade|torch", 1), ("parade_runners|march", 1.04), ("parade_crowd", 1.1)],
 "runners":  [("runners|torch", 1), ("runners_eyes|eyes", 1)],
 "list":     [("the_list|candle", 1)],
 "grin":     [("grin|candle", 1)],
 "roof":     [("roof", 1), ("snowfx|snow", 1.1)],
 "door":     [("door", 1)],
 "keyhole":  [("keyhole_bg", 1), ("keyhole_eye|snap", 1)],
 "climax":   [("climax|fade", 1), ("climax_eyes|eyes", 1)],
}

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
    if s["scene"] not in ("hall", "title") and (d > 3.4 or s["scene"] == "roof"):
        m = round(s["t0"] + d / 2, 3)
        c = s["cam"]
        a = dict(s, t1=m, cam=[c[0], c[1], c[2], (c[0] + c[3]) / 2, (c[1] + c[4]) / 2, (c[2] + c[5]) / 2])
        b = dict(s, t0=m, cam=[c[3] * 1.06, c[4], c[5] + 30, c[3] * 1.16, c[4], c[5] - 10])
        if s["scene"] == "roof":
            b = dict(b, scene="door", cam=[1.05, 540, 960, 1.15, 540, 1000])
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
BELLS = round(cap_with("sleigh")["t0"] + .05, 3)
CHAINS = round(cap_with("chains")["t0"] + .05, 3)
WHIP1 = round(cap_with("birch")["t0"] + .1, 3)
STAMP = round(cap_with("ban</b>")["t0"] + .08, 3)
SLASH = round(shot_of("ban2")["t0"] + .3, 3)
WHIP2 = round(cap_with("whipping")["t0"] + .05, 3)
k0 = cap_with("knocks")["t0"] + .2
KNOCKS = [round(k0, 3), round(k0 + .3, 3), round(k0 + .6, 3)]
L20 = TL[-1]
SCARE = round(L20["start"] + L20["dur"] + .02, 3)
EV = dict(bells=BELLS, chains=CHAINS, whip1=WHIP1, stamp=STAMP, slash=SLASH, whip2=WHIP2, knocks=KNOCKS, scare=SCARE)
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
#title .n{{font-size:176px;line-height:1.1}}
#scratch{{position:absolute;top:0;width:3px;height:1920px;background:rgba(255,246,220,.35);display:none}}
</style></head><body><div id="stage">
<div id="content">
<div id="hall"><img src="art/hall.png"></div>
{''.join(layers_html)}
<div id="flare"></div><div id="red"></div>
<div id="header" style="display:none">{BRAND.header_html()}</div>
<div id="title"><div class="n"><span>KRAMPUS</span></div><div class="c" id="tc"></div></div>
<div id="cap"></div>
</div>
<div class="warm"></div><div class="lift"></div><div class="vig2"></div>
<img class="grain" id="grain" src="art/grain/g0.png"><img class="dust" id="dust" src="art/dust/d0.png"><div id="scratch"></div>
<div id="black"></div><div id="flash"></div>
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
const SHAKES = [[0.0, 22], [D.hall_stop, 34], [D.title_in, 28], [D.story_in, 10], [E.chains, 26], [E.whip1, 22], [E.stamp, 36], [E.slash, 46], [E.whip2, 24], [E.scare, 52]];
D.knocks.forEach(k => SHAKES.push([k, 20]));
const PUNCH = [[D.hall_stop, .05], [E.chains, .04], [E.whip1, .03], [E.stamp, .07], [E.slash, .09], [E.whip2, .035], [E.scare, .12]];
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
        const d = t - E.scare;
        f = d < 0 ? `brightness(${{.95 + .1 * Math.sin(t * 6)}})` : `brightness(${{Math.max(.1, 1.6 * Math.exp(-d / .09) + .1 + .9 * Math.exp(-d / .22))}})`;
      }}
      if (L.classList.contains('eyes')) L.style.opacity = .85 + .15 * Math.sin(t * 9);
      L.style.filter = f;
      if (L.classList.contains('breathe')) L.style.opacity = .55 + .45 * Math.sin(t * 2.2) ** 2;
      if (L.classList.contains('snap')) L.style.opacity = lt < .3 ? 0 : 1;
    }});
  }}
  // ---- title card (no captions)
  const inTitle = sh.scene === 'title';
  $('title').style.display = inTitle ? 'block' : 'none';
  if (inTitle) {{
    const k = clamp(lt / .16, 0, 1);
    $('title').querySelector('.n').style.transform = `scale(${{1.7 - .7 * (1 - Math.pow(1 - k, 3))}})`;
    const sub = 'CASE FILE 003 // THE ALPS';
    const n = Math.floor(clamp((lt - .18) / .75, 0, 1) * sub.length);
    $('tc').textContent = sub.slice(0, n) + (n < sub.length && Math.floor(t * 8) % 2 ? '_' : '');
  }}
  // ---- black / flash
  let blk = 0;
  if (t > END_T - .1) blk = clamp((t - (END_T - .1)) / .1, 0, 1) * .85;
  $('black').style.opacity = blk;
  let fl = 0;
  for (const tf of [0.0, D.hall_stop, D.title_in, E.stamp, E.slash]) if (t >= tf && t < tf + .12) fl = Math.max(fl, .5 * (1 - (t - tf) / .12));
  if (t >= E.scare && t < E.scare + .16) fl = Math.max(fl, .6 * (1 - (t - E.scare) / .16));
  $('flash').style.opacity = fl;
  $('flash').style.background = (Math.abs(t - E.slash) < .2) ? '#ffb08a' : (t >= E.scare ? '#ff1a0a' : '#fff2dc');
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
