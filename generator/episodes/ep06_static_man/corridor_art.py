#!/usr/bin/env python3
"""ep06 3D corridor textures (pure code SVG -> PNG via render_art.cjs).
World units: corridor x -300..300, bays out to +-600, floor y=+400, ceiling y=-560, one cell = 460 deep (z).
Textures: floor / ceiling tiles (one cell long), cell fronts (bars), bay back walls, end bulkhead,
vault characters as camera-facing billboards, and the gloved flashlight hand."""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../characters"))
os.chdir(HERE)
import lineup2 as LU
from lineup2 import P, F, L, pts
from vault import VAULT
OUT = "#0c0907"

DEF = """<defs>
<pattern id="hz" width="40" height="40" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
 <rect width="40" height="40" fill="#e2b21c"/><rect width="20" height="40" fill="#151210"/></pattern>
<filter id="grit" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/>
 <feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.2 .62"/></filter>
<filter id="stain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".012 .03" numOctaves="4" seed="7"/>
 <feColorMatrix values="0 0 0 0 .1  0 0 0 0 .07  0 0 0 0 .04  0 0 0 1.6 -.72"/></filter>
<filter id="gl" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="10" result="a"/>
 <feMerge><feMergeNode in="a"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="bl6"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="bl20" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="20"/></filter>
<radialGradient id="pool" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff0c4" stop-opacity=".55"/>
 <stop offset=".6" stop-color="#ffe2a0" stop-opacity=".12"/><stop offset="1" stop-color="#ffe2a0" stop-opacity="0"/></radialGradient>
<linearGradient id="steel" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2a2c30"/><stop offset=".35" stop-color="#8a8e94"/>
 <stop offset=".55" stop-color="#5c6066"/><stop offset="1" stop-color="#1e2024"/></linearGradient>
<linearGradient id="pil" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2c2a28"/><stop offset=".4" stop-color="#5e5a54"/>
 <stop offset="1" stop-color="#24221f"/></linearGradient>
</defs>"""

def svg(name, w, h, body):
    open(f"art/{name}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{DEF}{body}</svg>')

R = random.Random(11)

# ---------------------------------------------------------------- floor tile: 1200 (x -600..600) x 460 (one cell)
def floor():
    s = ['<rect width="1200" height="460" fill="#191715"/>']                      # bay floors
    s.append('<rect x="300" y="0" width="600" height="460" fill="#6a655d"/>')    # corridor concrete
    s.append('<ellipse cx="600" cy="230" rx="330" ry="250" fill="url(#pool)"/>')  # lamp pool
    for y in (0, 230):
        s.append(f'<line x1="300" y1="{y}" x2="900" y2="{y}" stroke="#3e3a35" stroke-width="3"/>')
    for x in (450, 750):
        s.append(f'<line x1="{x}" y1="0" x2="{x}" y2="460" stroke="#4a4640" stroke-width="2"/>')
    s.append('<rect x="300" y="0" width="600" height="460" filter="url(#stain)"/>')
    s.append('<rect x="0" y="0" width="1200" height="460" filter="url(#grit)" opacity=".5"/>')
    s.append('<rect x="588" y="0" width="24" height="460" fill="#e0ad1e"/>')      # yellow centre line
    s.append('<rect x="588" y="0" width="24" height="460" filter="url(#grit)" opacity=".7"/>')
    for x in (276, 900):                                                          # hazard kick strips under the bars
        s.append(f'<rect x="{x}" y="0" width="24" height="460" fill="url(#hz)" stroke="{OUT}" stroke-width="3"/>')
    s.append('<rect x="0" y="0" width="276" height="460" fill="#000" opacity=".35"/><rect x="924" y="0" width="276" height="460" fill="#000" opacity=".35"/>')
    return "".join(s)

# ---------------------------------------------------------------- ceiling tile (lit / off)
def ceiling(lit):
    s = ['<rect width="1200" height="460" fill="#24252a"/>']
    for x in range(0, 1200, 150):
        s.append(f'<line x1="{x}" y1="0" x2="{x}" y2="460" stroke="#18191c" stroke-width="3"/>')
    s.append('<line x1="0" y1="230" x2="1200" y2="230" stroke="#18191c" stroke-width="3"/>')
    for x, w in ((380, 22), (414, 12), (800, 26)):                                # pipes running down the hall
        s.append(f'<rect x="{x}" y="0" width="{w}" height="460" fill="#3b3d42" stroke="{OUT}" stroke-width="2"/>')
    s.append(f'<rect x="510" y="150" width="180" height="160" rx="6" fill="#3c3e44" stroke="{OUT}" stroke-width="4"/>')
    if lit:
        s.append('<rect x="490" y="130" width="220" height="200" rx="40" fill="#ffe9b8" opacity=".55" filter="url(#bl20)"/>')
        s.append('<rect x="522" y="162" width="156" height="136" rx="4" fill="#fff6dc"/>')
    else:
        s.append('<rect x="522" y="162" width="156" height="136" rx="4" fill="#4a4b4e"/>')
    for x in (560, 600, 640):
        s.append(f'<line x1="{x}" y1="162" x2="{x}" y2="298" stroke="{"#d8c79c" if lit else "#3a3b3e"}" stroke-width="3"/>')
    s.append('<rect width="1200" height="460" filter="url(#grit)" opacity=".45"/>')
    return "".join(s)

# ---------------------------------------------------------------- cell front: 460 (z) x 960 (y -560..400), bars see-through
def cell_front(open_=False):
    s = []
    s.append(f'<rect x="0" y="0" width="460" height="120" fill="#3a3733" stroke="{OUT}" stroke-width="4"/>')   # header beam
    s.append('<rect x="0" y="0" width="460" height="120" filter="url(#grit)" opacity=".5"/>')
    s.append(f'<rect x="0" y="106" width="460" height="20" fill="url(#hz)" stroke="{OUT}" stroke-width="3"/>')
    for x in (16, 444):
        s.append(f'<circle cx="{x}" cy="60" r="5" fill="#6e6a62" stroke="{OUT}" stroke-width="2"/>')
    xs = [52 + k * 36 for k in range(11)]
    for x in xs:
        if open_ and 100 < x < 400:
            continue
        s.append(f'<rect x="{x-6}" y="126" width="12" height="784" fill="url(#steel)" stroke="{OUT}" stroke-width="3"/>')
    if open_:   # the door is slid open and buckled: only a stub of the gate remains, wrenched outward
        for k, x in enumerate((110, 140)):
            d = f"M{x},126 L{x},420 C{x},520 {x+60+k*20},560 {x+70+k*24},660 L{x+40},910"
            s.append(L(d, OUT, 16) + L(d, "#6c7076", 9))
        s.append(f'<rect x="392" y="126" width="22" height="784" fill="#2e2b28" stroke="{OUT}" stroke-width="3"/>')
    for y in (300, 760):
        x0, x1 = (34, 426)
        if open_:
            s.append(f'<rect x="{x0}" y="{y-9}" width="{110-x0}" height="18" fill="#56585c" stroke="{OUT}" stroke-width="3"/>')
        else:
            s.append(f'<rect x="{x0}" y="{y-9}" width="{x1-x0}" height="18" fill="#56585c" stroke="{OUT}" stroke-width="3"/>')
    for x in (0, 426):   # pillars
        s.append(f'<rect x="{x}" y="120" width="34" height="840" fill="url(#pil)" stroke="{OUT}" stroke-width="4"/>')
        s.append(f'<rect x="{x}" y="120" width="34" height="840" filter="url(#grit)" opacity=".5"/>')
    s.append(f'<rect x="0" y="910" width="460" height="50" fill="url(#hz)" stroke="{OUT}" stroke-width="4"/>')   # kick plate
    if open_:
        s.append('<rect x="200" y="910" width="190" height="50" fill="#151210"/>')
    s.append('<rect x="0" y="910" width="460" height="50" filter="url(#grit)" opacity=".4"/>')
    return "".join(s)

# ---------------------------------------------------------------- bay back wall: 460 x 960
def back_wall(static=False):
    s = ['<rect width="460" height="960" fill="#2b2824"/>', '<rect width="460" height="960" filter="url(#stain)"/>',
         '<rect width="460" height="960" filter="url(#grit)" opacity=".5"/>']
    for y in (300, 620):
        s.append(f'<line x1="0" y1="{y}" x2="460" y2="{y}" stroke="#1d1b18" stroke-width="3"/>')
    s.append('<ellipse cx="230" cy="200" rx="150" ry="120" fill="#ffd890" opacity=".22" filter="url(#bl20)"/>')
    s.append(f'<rect x="206" y="150" width="48" height="26" rx="6" fill="#ffe7b0" stroke="{OUT}" stroke-width="3"/>')
    for x in (214, 230, 246):
        s.append(f'<line x1="{x}" y1="146" x2="{x}" y2="180" stroke="{OUT}" stroke-width="2"/>')
    if static:   # the empty cell: TV snow burned into the wall, claw-like scorch streaks
        r = random.Random(5)
        st = []
        for k in range(900):
            g = r.randint(40, 235)
            st.append(f'<rect x="{r.uniform(40,420):.0f}" y="{r.uniform(260,900):.0f}" width="{r.choice((3,5,8))}" height="3" fill="rgb({g},{g},{g})" opacity=".55"/>')
        s.append("".join(st))
        for k in range(6):
            x = 90 + k * 55
            s.append(L(f"M{x},{330+k*9} C{x+20},{480} {x-16},{620} {x+8},{860}", "#060504", 14, 'opacity=".8"'))
    return "".join(s)

# ---------------------------------------------------------------- end bulkhead: 1200 x 960
def end_wall():
    s = ['<rect width="1200" height="960" fill="#2a2724"/>', '<rect width="1200" height="960" filter="url(#stain)"/>']
    s.append(f'<rect x="380" y="180" width="440" height="780" fill="url(#hz)" stroke="{OUT}" stroke-width="5"/>')
    s.append(f'<rect x="410" y="210" width="380" height="750" fill="#4a4640" stroke="{OUT}" stroke-width="5"/>')
    for y in range(260, 960, 90):
        s.append(f'<line x1="410" y1="{y}" x2="790" y2="{y}" stroke="#2e2b27" stroke-width="4"/>')
    s.append(f'<rect x="470" y="420" width="260" height="90" fill="#141210" stroke="{OUT}" stroke-width="4"/>')
    s.append('<text x="600" y="490" text-anchor="middle" style="font-family:Anton;font-size:66px;letter-spacing:6px" fill="#e0ddd2">LOF-END</text>')
    s.append('<circle cx="600" cy="120" r="34" fill="#ff3020" filter="url(#gl)"/>')
    s.append('<rect width="1200" height="960" filter="url(#grit)" opacity=".5"/>')
    return "".join(s)

# ---------------------------------------------------------------- vault billboards (480 x 960 crop around the figure)
def billboard(cid):
    name, fn, tag, kind = VAULT[cid]
    body = (f'<g transform="translate(-300,-560)"><ellipse cx="540" cy="1506" rx="130" ry="16" fill="#000" opacity=".55"/>{fn()}</g>')
    open(f"art/cell_{cid}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="960" viewBox="0 0 480 960">{LU.DEFS}{body}</svg>')

# ---------------------------------------------------------------- the gloved flashlight hand (pivot at 700,330; lens at the left)
def hand():
    s = []
    # beam-end glow on the lens
    s.append('<ellipse cx="120" cy="236" rx="40" ry="62" fill="#fff6d8" opacity=".9" filter="url(#gl)"/>')
    # flashlight: head (left), body, tail cap (right)
    body = "M150,206 L250,214 L560,250 L700,262 L700,318 L560,322 L250,290 L150,286 Z"
    s.append(P("M110,180 L180,184 L250,210 L250,292 L180,302 L110,300 C96,270 96,210 110,180 Z", "#2e3034", 6))
    s.append(F("M118,188 L178,190 L240,214 L240,230 L120,214 Z", "#6a6e74"))
    s.append(P(body, "#3a3c42", 6))
    s.append(F("M250,218 L560,252 L700,264 L700,276 L560,266 L250,236 Z", "#80848c"))
    for x in range(300, 520, 22):   # knurled grip
        s.append(L(f"M{x},{224+ (x-250)*.12:.0f} L{x},{286+ (x-250)*.11:.0f}", "#1c1d20", 3))
    s.append(P("M700,258 L740,262 L742,318 L700,322 Z", "#25272b", 5))
    s.append(P("M104,184 C92,214 92,272 104,298 L120,298 C110,270 110,214 120,184 Z", "#fff3cc", 4))   # lens
    # glove: fingers wrapped over the top, thumb along the side, knuckle seams
    glove, gs, gh = "#24252a", "#141518", "#4a4c54"
    s.append(P("M470,214 C500,170 560,166 610,178 C660,190 700,214 718,250 L728,350 C700,388 640,404 580,396 "
               "C520,388 476,366 462,330 C450,296 452,248 470,214 Z", glove, 6))
    for k in range(4):
        x = 488 + k * 52
        s.append(P(f"M{x},{214+k*2} C{x+8},{178} {x+44},{176} {x+50},{212+k*4} L{x+52},{318} C{x+38},{338} {x+12},{336} {x+2},{318} Z", glove, 5))
        s.append(L(f"M{x+12},{200} C{x+22},{188} {x+36},{190} {x+40},{204}", gh, 4))
        s.append(L(f"M{x+6},{270} L{x+46},{272}", gs, 4))
    s.append(P("M470,300 C430,292 400,300 384,318 C374,334 386,352 410,352 C440,352 470,346 500,336 Z", glove, 5))   # thumb
    s.append(L("M392,326 C410,320 440,320 466,326", gh, 3))
    s.append(P("M520,360 L640,372 L640,392 L520,384 Z", "#3a3c44", 3))                 # strap
    # sleeve: navy security jacket cuff + arm running to the bottom right
    s.append(P("M690,236 L900,180 L1000,250 L1000,520 L860,520 L720,380 Z", "#1f2a3e", 6))
    s.append(F("M780,260 L960,220 L1000,262 L1000,330 L840,360 Z", "#2c3a54"))
    s.append(P("M690,236 L760,220 L790,390 L722,384 Z", "#16202f", 5))                 # cuff band
    s.append(L("M700,250 L740,240", "#3e4c66", 4))
    return "".join(s)

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    svg("c_floor", 1200, 460, floor())
    svg("c_ceil", 1200, 460, ceiling(True))
    svg("c_ceil_off", 1200, 460, ceiling(False))
    svg("c_front", 460, 960, cell_front())
    svg("c_front_open", 460, 960, cell_front(True))
    svg("c_back", 460, 960, back_wall())
    svg("c_back_static", 460, 960, back_wall(True))
    svg("c_end", 1200, 960, end_wall())
    svg("hand", 1000, 520, hand())
    import json
    for cid in json.load(open("cells.json"))["cells"]:
        if cid: billboard(cid)
    print("corridor art written")
