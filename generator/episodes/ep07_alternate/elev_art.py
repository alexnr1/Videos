#!/usr/bin/env python3
"""ep07 elevator-drop art (pure code SVG -> PNG via render_art.cjs).
Screen space 1080x1920, first-person POV inside an old iron freight cage plunging down a concrete shaft.
  el_frame        the cage itself: riveted front header panel (0-490), side posts, diamond-plate floor (transparent opening)
  el_floor{k}     one shaft level, 1080x1500 (k = 1..13): concrete, FLOOR -NN stencil, a thick containment window
                  with a vault creature lit inside, brass name plate, landing slab with hazard edge
  el_floor14      FLOOR -14: the landing, outer doors torn open onto a dark corridor, red emergency lamp
  el_alt          THE ALTERNATE standing in that doorway (block coords), phone to his ear
  el_alt_eyes     the catch-light in his eyes, for the dark
  el_bulb_on/off  the caged overhead bulb
python3 elev_art.py  -> writes art/*.svg and floors.json (the shuffled lineup)"""
import json, math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../characters"))
os.chdir(HERE)
import lineup2 as LU
sys.path.insert(0, HERE)
from rim import RIM_DEFS, contact
from lineup2 import pts
from vault import VAULT
OUT = "#0c0907"

def P(d, fill, sw=6, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{OUT}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def F(d, fill, extra=""):
    return f'<path d="{d}" fill="{fill}" {extra}/>'
def L(d, col, w, extra=""):
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def T(x, y, txt, size, col, fam="Anton", anchor="middle", extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="font-family:{fam};font-size:{size}px" fill="{col}" {extra}>{txt}</text>'

DEF = """<defs>
<pattern id="hz" width="40" height="40" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
 <rect width="40" height="40" fill="#e2b21c"/><rect width="20" height="40" fill="#151210"/></pattern>
<pattern id="dia" width="44" height="44" patternUnits="userSpaceOnUse">
 <rect width="44" height="44" fill="#4a4740"/><path d="M6,14 L16,4 M28,40 L38,30 M28,4 L38,14 M6,30 L16,40" stroke="#7a766c" stroke-width="5" stroke-linecap="round"/>
 <path d="M6,14 L16,4 M28,40 L38,30 M28,4 L38,14 M6,30 L16,40" stroke="#26241f" stroke-width="2" stroke-linecap="round" transform="translate(1.5,2)"/></pattern>
<filter id="grit" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/>
 <feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.2 .62"/></filter>
<filter id="stain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".012 .03" numOctaves="4" seed="7"/>
 <feColorMatrix values="0 0 0 0 .1  0 0 0 0 .07  0 0 0 0 .04  0 0 0 1.6 -.72"/></filter>
<filter id="rust" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".02 .05" numOctaves="4" seed="12"/>
 <feColorMatrix values="0 0 0 0 .42  0 0 0 0 .2  0 0 0 0 .08  0 0 0 2.2 -1.1"/></filter>
<filter id="gl" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="10" result="a"/>
 <feMerge><feMergeNode in="a"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="glow" x="-300%" y="-300%" width="700%" height="700%"><feGaussianBlur stdDeviation="6" result="a"/>
 <feMerge><feMergeNode in="a"/><feMergeNode in="a"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="bl20" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="20"/></filter>
<filter id="bl50" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="50"/></filter>
<radialGradient id="pool" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe6b0" stop-opacity=".5"/>
 <stop offset=".6" stop-color="#ffd890" stop-opacity=".12"/><stop offset="1" stop-color="#ffd890" stop-opacity="0"/></radialGradient>
<radialGradient id="cellw" cx=".5" cy=".18" r=".9"><stop offset="0" stop-color="#8a6a3e"/><stop offset=".45" stop-color="#4a3824"/><stop offset="1" stop-color="#1a130c"/></radialGradient>
<radialGradient id="redg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ff3a20" stop-opacity=".7"/><stop offset="1" stop-color="#ff3a20" stop-opacity="0"/></radialGradient>
<linearGradient id="steel" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2a2c30"/><stop offset=".35" stop-color="#8a8e94"/>
 <stop offset=".55" stop-color="#5c6066"/><stop offset="1" stop-color="#1e2024"/></linearGradient>
<linearGradient id="post" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1c1a18"/><stop offset=".45" stop-color="#4e463e"/><stop offset="1" stop-color="#181614"/></linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#cfe8f0" stop-opacity=".14"/><stop offset=".5" stop-color="#cfe8f0" stop-opacity=".04"/><stop offset="1" stop-color="#cfe8f0" stop-opacity=".12"/></linearGradient>
</defs>"""
DEF = DEF.replace("</defs>", RIM_DEFS + "</defs>")

def svg(name, w, h, body, defs=DEF):
    os.makedirs("art", exist_ok=True)
    open(f"art/{name}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{defs}{body}</svg>')

def rivets(x0, x1, y, step, r=6):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#6a625a" stroke="{OUT}" stroke-width="2.5"/>'
                   f'<circle cx="{x-2}" cy="{y-2}" r="{r*.35:.1f}" fill="#b0a898"/>' for x in range(x0, x1 + 1, step))

# ================================================================ the cage (screen space, transparent opening)
GATE_TOP, GATE_BOT = 490, 1760
def frame():
    s = []
    # front header panel: riveted, rusty plates
    s.append(f'<rect x="0" y="0" width="1080" height="{GATE_TOP}" fill="#36302b"/>')
    for x in (0, 360, 720):
        s.append(f'<rect x="{x+4}" y="4" width="352" height="{GATE_TOP-40}" fill="#3e3731" stroke="{OUT}" stroke-width="5"/>')
        s.append(rivets(x + 22, x + 340, 24, 40, 5) + rivets(x + 22, x + 340, GATE_TOP - 58, 40, 5))
    s.append(f'<rect x="0" y="0" width="1080" height="{GATE_TOP}" filter="url(#rust)"/>')
    s.append(f'<rect x="0" y="0" width="1080" height="{GATE_TOP}" filter="url(#grit)" opacity=".55"/>')
    r = random.Random(3)
    for _ in range(9):   # rust streaks running down from the rivets
        x = r.uniform(40, 1040); y = r.uniform(30, 300)
        s.append(L(f"M{x:.0f},{y:.0f} C{x+4:.0f},{y+60:.0f} {x-3:.0f},{y+120:.0f} {x+2:.0f},{y+r.uniform(140,220):.0f}", "#6e3818", r.uniform(4, 9), 'opacity=".55"'))
    # gate track beam
    s.append(f'<rect x="0" y="{GATE_TOP-36}" width="1080" height="44" fill="#26221e" stroke="{OUT}" stroke-width="5"/>')
    s.append(F(f"M0,{GATE_TOP-32} L1080,{GATE_TOP-32} L1080,{GATE_TOP-22} L0,{GATE_TOP-22} Z", "#6a6258"))
    s.append(rivets(40, 1040, GATE_TOP - 12, 80, 5))
    # side posts
    for x0 in (0, 1006):
        s.append(f'<rect x="{x0}" y="{GATE_TOP-40}" width="74" height="{GATE_BOT-GATE_TOP+80}" fill="url(#post)" stroke="{OUT}" stroke-width="5"/>')
        s.append(f'<rect x="{x0}" y="{GATE_TOP-40}" width="74" height="{GATE_BOT-GATE_TOP+80}" filter="url(#rust)" opacity=".8"/>')
        for y in range(GATE_TOP + 20, GATE_BOT, 70):
            s.append(f'<circle cx="{x0+37}" cy="{y}" r="6" fill="#6a625a" stroke="{OUT}" stroke-width="2.5"/>')
    # cage floor: diamond plate with a hazard sill
    s.append(f'<rect x="0" y="{GATE_BOT}" width="1080" height="{1920-GATE_BOT}" fill="url(#dia)"/>')
    s.append(f'<rect x="0" y="{GATE_BOT}" width="1080" height="{1920-GATE_BOT}" filter="url(#rust)" opacity=".7"/>')
    s.append(f'<rect x="0" y="{GATE_BOT}" width="1080" height="26" fill="url(#hz)" stroke="{OUT}" stroke-width="4"/>')
    s.append(f'<rect x="0" y="{GATE_BOT}" width="1080" height="26" filter="url(#grit)" opacity=".6"/>')
    s.append(f'<ellipse cx="420" cy="1880" rx="520" ry="110" fill="url(#pool)" opacity=".8"/>')
    # inspection placard on the header panel (bottom left, clear of the plaque)
    s.append(f'<g transform="rotate(-3 120 330)"><rect x="18" y="300" width="196" height="64" fill="#c9bc9e" stroke="{OUT}" stroke-width="4"/>'
             + T(116, 328, "CONTAINMENT LIFT C", 18, "#2a1e14") + T(116, 352, "MAX 2000 KG · NO RIDERS", 15, "#8a1a10") + '</g>')
    return "".join(s)

def bulb(on):
    s = [L("M0,0 L0,520", "#1a1816", 8)]   # cord from the cage roof (drawn at x=0, placed by the engine)
    if on:
        s.append('<circle cx="0" cy="590" r="120" fill="#ffd890" opacity=".35" filter="url(#bl20)"/>')
        s.append('<ellipse cx="0" cy="596" rx="34" ry="44" fill="#fff4cc" filter="url(#glow)"/>')
    else:
        s.append('<ellipse cx="0" cy="596" rx="34" ry="44" fill="#5a5448" opacity=".9"/>')
        s.append(L("M-10,580 L0,600 L10,580", "#2a2620", 3))
    s.append(P("M-22,520 L22,520 L26,556 L-26,556 Z", "#3a332c", 4))                      # socket
    for k in range(-2, 3):                                                               # wire cage
        s.append(L(f"M{k*13},556 C{k*30},590 {k*30},620 {k*10},648", "#1c1a16", 4))
    s.append(L("M-38,600 C-20,610 20,610 38,600", "#1c1a16", 4) + L("M-30,630 C-14,640 14,640 30,630", "#1c1a16", 4))
    return f'<g transform="translate(100,0)">{"".join(s)}</g>'

# ================================================================ shaft levels (1080 x 1500, block coords)
FH = 1500
WIN = (236, 430, 844, 1176)   # containment window frame x0,y0,x1,y1
GL = (276, 470, 804, 1136)    # glass
SLAB = 1330

def wall(seed):
    r = random.Random(seed)
    s = ['<rect width="1080" height="1500" fill="#2b2825"/>', '<rect width="1080" height="1500" filter="url(#stain)"/>']
    for y in (250, 760, 1270):   # formwork seams
        s.append(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#1a1816" stroke-width="4"/>')
    for x in (300, 780):
        s.append(f'<line x1="{x}" y1="0" x2="{x}" y2="1500" stroke="#211f1c" stroke-width="3"/>')
    for _ in range(26):   # water stains, cracks
        x, y = r.uniform(80, 1000), r.uniform(0, 1300)
        s.append(L(f"M{x:.0f},{y:.0f} l{r.uniform(-30,30):.0f},{r.uniform(20,60):.0f} l{r.uniform(-20,20):.0f},{r.uniform(20,50):.0f}", "#151311", r.uniform(2, 4), 'opacity=".7"'))
    # guide rails (steel T-rails) with brackets, and conduit pipes
    for x0 in (84, 950):
        s.append(f'<rect x="{x0}" y="0" width="46" height="1500" fill="url(#steel)" stroke="{OUT}" stroke-width="4"/>')
        for y in range(60, 1500, 300):
            s.append(f'<rect x="{x0-18}" y="{y}" width="82" height="40" fill="#3c3a36" stroke="{OUT}" stroke-width="4"/>')
            s.append(f'<circle cx="{x0-4}" cy="{y+20}" r="6" fill="#8a847a"/><circle cx="{x0+50}" cy="{y+20}" r="6" fill="#8a847a"/>')
    for x, w in ((176, 22), (896, 16)):
        s.append(f'<rect x="{x}" y="0" width="{w}" height="1500" fill="#46423c" stroke="{OUT}" stroke-width="3"/>')
        s.append(f'<rect x="{x+3}" y="0" width="{w*.3:.0f}" height="1500" fill="#6e685e"/>')
    s.append('<rect width="1080" height="1500" filter="url(#grit)" opacity=".5"/>')
    return "".join(s)

def slab():
    s = [f'<rect x="0" y="{SLAB}" width="1080" height="{FH-SLAB}" fill="#423e38" stroke="{OUT}" stroke-width="5"/>',
         f'<rect x="0" y="{SLAB}" width="1080" height="{FH-SLAB}" filter="url(#stain)"/>',
         f'<rect x="0" y="{SLAB}" width="1080" height="30" fill="url(#hz)" stroke="{OUT}" stroke-width="4"/>',
         f'<rect x="0" y="{SLAB+30}" width="1080" height="12" fill="#77736a"/>',
         f'<rect x="0" y="{SLAB}" width="1080" height="{FH-SLAB}" filter="url(#grit)" opacity=".6"/>',
         f'<rect x="0" y="{FH-26}" width="1080" height="26" fill="#000" opacity=".55"/>']
    return "".join(s)

def stencil(n, y=360):
    return (f'<g opacity=".9">{T(540, y, f"FLOOR -{n:02d}", 124, "#d8c28a", "Anton", "middle", 'letter-spacing="10"')}</g>'
            f'<rect x="180" y="{y-120}" width="720" height="140" filter="url(#grit)" opacity=".9"/>')

def level(n, cid, seed):
    name = VAULT[cid][0]
    x0, y0, x1, y1 = WIN; g0, h0, g1, h1 = GL
    s = [wall(seed)]
    s.append(f'<ellipse cx="540" cy="800" rx="520" ry="520" fill="url(#pool)" opacity=".55"/>')   # light spilling from the window
    s.append(stencil(n))
    # status lamp
    s.append(f'<rect x="866" y="470" width="56" height="86" rx="8" fill="#26221e" stroke="{OUT}" stroke-width="4"/>')
    s.append(f'<circle cx="894" cy="500" r="15" fill="#ff3a20" filter="url(#glow)"/><circle cx="894" cy="534" r="9" fill="#3a2a1a"/>')
    # window: cell interior, the creature, glass, heavy riveted frame
    s.append(f'<clipPath id="g{n}"><rect x="{g0}" y="{h0}" width="{g1-g0}" height="{h1-h0}"/></clipPath>')
    inner = [f'<rect x="{g0}" y="{h0}" width="{g1-g0}" height="{h1-h0}" fill="url(#cellw)"/>',
             f'<rect x="{g0}" y="{h1-120}" width="{g1-g0}" height="120" fill="#2a2016"/>',
             f'<ellipse cx="540" cy="{h1-70}" rx="220" ry="40" fill="#ffe0a0" opacity=".22"/>',
             f'<rect x="510" y="{h0}" width="60" height="16" fill="#fff0c8" filter="url(#glow)"/>',
             f'<g transform="translate(540,{h1-34}) scale(.72) translate(-540,-1500)"><ellipse cx="540" cy="1506" rx="130" ry="16" fill="#000" opacity=".55"/>{VAULT[cid][1]()}</g>',
             f'<rect x="{g0}" y="{h0}" width="{g1-g0}" height="{h1-h0}" fill="url(#glass)"/>']
    for k, (a, w) in enumerate(((g0 + 40, 70), (g0 + 140, 24), (g0 + 330, 46))):   # reflections
        inner.append(f'<polygon points="{pts([(a, h0), (a + w, h0), (a + w - 260, h1), (a - 260, h1)])}" fill="#eaf6ff" opacity=".07"/>')
    s.append(f'<g clip-path="url(#g{n})">{"".join(inner)}</g>')
    s.append(f'<path d="M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z M{g0},{h0} L{g0},{h1} L{g1},{h1} L{g1},{h0} Z" fill="#3a3632" fill-rule="evenodd" stroke="{OUT}" stroke-width="6"/>')
    s.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" filter="url(#rust)" opacity=".6"/>')
    s.append(rivets(x0 + 20, x1 - 20, y0 + 20, 48, 5) + rivets(x0 + 20, x1 - 20, y1 - 20, 48, 5))
    for y in range(y0 + 68, y1 - 40, 48):
        s.append(f'<circle cx="{x0+20}" cy="{y}" r="5" fill="#6a625a" stroke="{OUT}" stroke-width="2"/><circle cx="{x1-20}" cy="{y}" r="5" fill="#6a625a" stroke="{OUT}" stroke-width="2"/>')
    # brass name plate
    s.append(f'<rect x="330" y="1204" width="420" height="78" rx="6" fill="#14110e" stroke="#8c6a2c" stroke-width="6"/>')
    s.append(T(540, 1262, name, 50 if len(name) < 15 else 40, "#f1e6c8", "Anton", "middle", 'letter-spacing="2"'))
    s.append(slab())
    return "".join(s)

def landing():   # FLOOR -14: the outer doors torn open onto a dark corridor
    s = [wall(140)]
    s.append(f'<g transform="translate(-80,0)">{stencil(14, 260)}</g>')
    d0, d1, top = 250, 830, 380
    s.append(f'<rect x="{d0-36}" y="{top-36}" width="{d1-d0+72}" height="{SLAB-top+36}" fill="url(#hz)" stroke="{OUT}" stroke-width="6"/>')
    s.append(f'<rect x="{d0-36}" y="{top-36}" width="{d1-d0+72}" height="{SLAB-top+36}" filter="url(#grit)" opacity=".7"/>')
    # the dark corridor beyond: receding walls, a far red emergency lamp
    s.append(f'<rect x="{d0}" y="{top}" width="{d1-d0}" height="{SLAB-top}" fill="#0a0808"/>')
    vx, vy = 540, 760
    s.append(f'<polygon points="{pts([(d0, SLAB), (d1, SLAB), (600, 900), (480, 900)])}" fill="#16110f"/>')
    s.append(f'<polygon points="{pts([(d0, top), (480, 640), (480, 900), (d0, SLAB)])}" fill="#120e0d"/>')
    s.append(f'<polygon points="{pts([(d1, top), (600, 640), (600, 900), (d1, SLAB)])}" fill="#100c0b"/>')
    s.append(f'<rect x="480" y="640" width="120" height="260" fill="#060505"/>')
    s.append('<ellipse cx="540" cy="600" rx="200" ry="90" fill="url(#redg)" opacity=".7"/>')
    s.append(f'<rect x="522" y="596" width="36" height="20" rx="4" fill="#ff4a2a" filter="url(#glow)"/>')
    # buckled outer doors, wrenched aside
    s.append(P(f"M{d0},{top} L{d0+70},{top+10} C{d0+110},{top+300} {d0+40},{top+520} {d0+80},{SLAB} L{d0},{SLAB} Z", "#4e4a44", 6))
    s.append(P(f"M{d1},{top} L{d1-60},{top+16} C{d1-30},{top+260} {d1-96},{top+560} {d1-50},{SLAB} L{d1},{SLAB} Z", "#46423c", 6))
    for k in range(4):   # claw scrapes on the frame
        x = d1 + 4 + k * 10
        s.append(L(f"M{x},{top+140+k*12} C{x+6},{top+260} {x-4},{top+380} {x+3},{top+470}", "#0c0a08", 6))
    s.append(f'<rect x="330" y="{top-122}" width="420" height="70" rx="6" fill="#14110e" stroke="#7a1810" stroke-width="6"/>')
    s.append(T(540, top - 70, "CASE FILE 019", 46, "#ff3a2a", "Anton", "middle", 'letter-spacing="4"'))
    s.append(slab())
    return "".join(s)

# ================================================================ THE ALTERNATE (block coords: stands in the -14 doorway)
SK, SK_S, SK_H = "#d6cbb6", "#a89c86", "#ece4d4"
def alternate_fig(rim="rimAlt", shadow=True, dim=False):
    sh = contact(540, 1328, 200, 30, .8) if shadow else ""
    s = []
    # legs: grey slacks, house slippers
    for sx in (-1, 1):
        s.append(P(f"M{540+sx*8},1000 L{540+sx*96},1000 L{540+sx*88},1300 L{540+sx*16},1300 Z", "#3c3a3a", 6))
        s.append(P(f"M{540+sx*6},1292 L{540+sx*96},1292 C{540+sx*112},1310 {540+sx*104},1330 {540+sx*80},1330 L{540+sx*10},1330 Z", "#5a3c2a", 5))
    # cardigan over an undershirt
    CD, CD2 = "#a8874e", "#7c6236"
    body = "M540,640 C470,640 400,652 372,690 C356,780 360,900 384,1030 L696,1030 C720,900 724,780 708,690 C680,652 610,640 540,640 Z"
    s.append(P(body, CD, 7))
    s.append(F("M650,660 C700,700 714,800 704,920 L700,1030 L640,1030 C670,900 672,760 650,660 Z", CD2))
    s.append(P("M500,644 L580,644 L562,1030 L518,1030 Z", "#e8e2d2", 5))
    for y in (740, 830, 920, 1000):
        s.append(f'<circle cx="572" cy="{y}" r="8" fill="#5a4426" stroke="{OUT}" stroke-width="2.5"/>')
    for k in range(9):   # knit ribs
        s.append(L(f"M{392+k*14},1008 L{392+k*14},1030", CD2, 3) + L(f"M{600+k*11},1008 L{600+k*11},1030", CD2, 3))
    # left arm hangs too long; the fingers too
    s.append(P("M378,690 C344,760 330,900 334,1080 C336,1140 344,1180 352,1210 L396,1204 C392,1150 390,1080 396,980 C402,880 410,780 412,720 Z", CD, 6))
    for k in range(4):
        fx = 346 + k * 14; ln = (86, 108, 112, 92)[k]
        d = f"M{fx},1200 C{fx-2},{1200+ln*.5:.0f} {fx+4},{1200+ln*.8:.0f} {fx+10},{1200+ln}"
        s.append(L(d, OUT, 17) + L(d, SK, 10))
    s.append(P("M340,1190 L400,1186 L404,1230 L342,1234 Z", SK, 4))
    # right arm bent up: an old phone pressed to his ear, screen glowing
    s.append(P("M702,690 C740,740 760,820 744,900 C732,940 700,950 680,930 C690,880 690,800 672,730 Z", CD, 6))
    s.append(P("M690,920 C700,860 690,760 652,640 L610,650 C640,760 650,850 644,910 Z", CD, 6))
    s.append(P("M598,560 C620,540 660,548 664,580 L660,650 C640,666 606,664 596,640 Z", SK, 5))   # hand
    s.append(P("M626,470 L676,476 L668,610 L618,604 Z", "#1c1e22", 5))                         # phone
    s.append(f'<rect x="630" y="488" width="36" height="96" fill="#7aff9a" opacity=".9" filter="url(#glow)" transform="rotate(4 648 536)"/>')
    for k in range(4):
        y = 566 + k * 18
        s.append(L(f"M600,{y} C620,{y-6} 640,{y-4} 662,{y+2}", SK_S, 3))
    # neck + head, tilted a little too far
    s.append(P("M506,560 L574,560 L580,650 L500,650 Z", SK, 5))
    head = "M540,360 C612,360 646,410 648,476 C650,540 628,598 540,610 C452,598 430,540 432,476 C434,410 468,360 540,360 Z"
    h = [P(head, SK, 7)]
    h.append(F("M610,390 C640,430 646,500 630,560 C612,594 580,606 556,608 C600,580 624,520 622,470 C620,430 614,404 610,390 Z", SK_S))
    # ordinary dad hair, side part
    h.append(P("M436,470 C426,404 470,350 540,348 C612,348 652,396 646,462 C630,420 600,398 560,396 C520,394 500,408 470,404 C452,420 442,446 436,470 Z", "#4a3424", 6))
    h.append(L("M500,372 C520,384 540,392 568,394", "#2a1c12", 4))
    # the seam: the borrowed face lifting at the hairline
    h.append(F("M462,446 C500,430 580,428 622,444 L620,452 C580,440 500,442 464,456 Z", "#1a0c08"))
    h.append(L("M462,452 C500,438 580,436 622,450", "#7a2a1e", 3))
    # eyes: too wide, pin pupils
    for sx in (-1, 1):
        ex = 540 + sx * 44
        h.append(P(f"M{ex-30},492 C{ex-26},462 {ex+26},462 {ex+30},492 C{ex+26},522 {ex-26},522 {ex-30},492 Z", "#f6f4ee", 4))
        h.append(f'<circle cx="{ex+sx*2}" cy="492" r="5" fill="#0a0808"/>')
        h.append(L(f"M{ex-30},{456} C{ex-10},{448} {ex+12},{448} {ex+30},{458}", "#3a2618", 5))   # brows, raised
    # nose
    h.append(L("M536,500 C530,530 524,546 534,552 C542,556 552,552 556,548", SK_S, 4))
    # the smile: ear to ear, too many teeth
    mouth = "M462,560 C500,584 580,584 618,560 C606,600 572,614 540,614 C508,614 474,600 462,560 Z"
    h.append(P(mouth, "#2a0c0a", 4))
    for k in range(14):
        x = 470 + k * 10.6
        yy = 566 + 14 * math.sin(math.pi * (k + .5) / 14)
        h.append(f'<rect x="{x:.1f}" y="{yy:.1f}" width="8.6" height="13" fill="#f2ecdc" stroke="{OUT}" stroke-width="1.2"/>')
    for sx in (-1, 1):
        h.append(L(f"M{540+sx*78},{556} C{540+sx*90},{548} {540+sx*96},{540} {540+sx*98},{528}", SK_S, 4))
    s.append(f'<g transform="rotate(-9 540 600)">{"".join(h)}</g>')
    fig = "".join(s)
    if dim: fig = f'<g filter="url(#dim)">{fig}</g>'
    if rim: fig = f'<g filter="url(#{rim})">{fig}</g>'
    # phone light on the cheek
    return sh + fig + '<ellipse cx="610" cy="540" rx="70" ry="90" fill="#7aff9a" opacity=".12" filter="url(#bl20)"/>'

def alternate_eyes():   # catch-lights only (the engine shows these in the dark)
    s = []
    for sx in (-1, 1):
        ex, ey = 540 + sx * 44, 492
        x = 540 + (ex - 540) * math.cos(math.radians(-9)) - (ey - 600) * math.sin(math.radians(-9))
        y = 600 + (ex - 540) * math.sin(math.radians(-9)) + (ey - 600) * math.cos(math.radians(-9))
        s.append(f'<ellipse class="eye" cx="{x:.0f}" cy="{y:.0f}" rx="22" ry="14" fill="#f4f0e6" opacity=".85" filter="url(#glow)"/>')
        s.append(f'<circle cx="{x+sx*2:.0f}" cy="{y:.0f}" r="4" fill="#000"/>')
    s.append('<rect x="630" y="488" width="36" height="96" fill="#7aff9a" opacity=".85" filter="url(#glow)" transform="rotate(4 648 536)"/>')
    s.append('<ellipse cx="620" cy="540" rx="90" ry="110" fill="#7aff9a" opacity=".14" filter="url(#bl20)"/>')
    return "".join(s)

# ================================================================ lineup
FLOORS_CORE = ["cheems", "siren", "bloody_mary", "gerald", "scp096", "mothman", "goose", "krampus", "skinwalker"]
FRESH = ["nuckelavee", "flatwoods", "baba_yaga"]   # never shown in an earlier episode
EXTRA = ["hat_man"]
def lineup():
    r = random.Random("ep07-elevator")
    cells = FLOORS_CORE + FRESH + EXTRA
    r.shuffle(cells)
    return cells   # floors -01 .. -13; -14 is THE ALTERNATE

if __name__ == "__main__":
    cells = lineup()
    json.dump({"note": "elevator floors -01..-13 (shuffled, seeded); -14 = the breached floor, THE ALTERNATE. Fresh: " + ", ".join(FRESH),
               "floors": cells, "breach": "alternate", "fresh": FRESH}, open("floors.json", "w"), indent=1)
    svg("el_frame", 1080, 1920, frame())
    svg("el_bulb_on", 200, 700, bulb(True)); svg("el_bulb_off", 200, 700, bulb(False))
    for n, cid in enumerate(cells, 1):
        svg(f"el_floor{n}", 1080, FH, level(n, cid, 100 + n), DEF + LU.DEFS)
    svg("el_floor14", 1080, FH, landing())
    svg("el_alt", 1080, FH, alternate_fig())
    svg("el_alt_eyes", 1080, FH, alternate_eyes())
    print("floors:", " ".join(f"-{n:02d} {c}" for n, c in enumerate(cells, 1)))
