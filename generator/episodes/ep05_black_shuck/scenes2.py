#!/usr/bin/env python3
"""ep02 art: textured hallway strip + custom story scenes -> art/*.svg"""
import math, random, os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "characters")); sys.path.insert(0, HERE)
os.chdir(HERE); os.makedirs("art", exist_ok=True)
import lineup2 as LU
import brand as BRAND
from lineup2 import P, F, L, tlimb, rot, chain, OUT, pts
import legends as G
import jack as J

W, H = 1080, 1920
rng = random.Random(5)
LOOK_DEFS = """
<defs>
  <filter id="ink" x="-6%" y="-6%" width="112%" height="112%">
    <feTurbulence type="fractalNoise" baseFrequency=".02" numOctaves="2" seed="8" result="n"/>
    <feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G" result="d"/>
    <feMorphology in="d" operator="dilate" radius="2.6" result="dil"/>
    <feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="1" seed="3" result="n2"/>
    <feDisplacementMap in="dil" in2="n2" scale="3" xChannelSelector="R" yChannelSelector="G" result="dil2"/>
    <feFlood flood-color="#170e08" result="inkc"/>
    <feComposite in="inkc" in2="dil2" operator="in" result="outline"/>
    <feMerge><feMergeNode in="outline"/><feMergeNode in="d"/></feMerge>
  </filter>
  <filter id="paper" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="3" seed="12" result="f"/>
    <feTurbulence type="fractalNoise" baseFrequency=".006" numOctaves="3" seed="4" result="b"/>
    <feComposite in="f" in2="b" operator="arithmetic" k1="0" k2=".55" k3=".45" k4="0"/>
    <feColorMatrix values="0 0 0 0 .42  0 0 0 0 .32  0 0 0 0 .22  .9 .3 0 0 -.38"/>
  </filter>
  <filter id="hatch" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency=".004 .25" numOctaves="2" seed="9"/>
    <feColorMatrix values="0 0 0 0 .1  0 0 0 0 .07  0 0 0 0 .05  0 0 1.6 0 -.95"/>
  </filter>
  <radialGradient id="lampWarm" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="#ffd890" stop-opacity=".75"/><stop offset=".4" stop-color="#e7a24a" stop-opacity=".25"/><stop offset="1" stop-color="#e7a24a" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="warmCone" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#ffe2a8" stop-opacity=".55"/><stop offset=".6" stop-color="#f0b860" stop-opacity=".16"/><stop offset="1" stop-color="#f0b860" stop-opacity=".04"/>
  </linearGradient>
  <linearGradient id="concrete" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#4a4a4c"/><stop offset=".6" stop-color="#3a3a3e"/><stop offset="1" stop-color="#26262a"/>
  </linearGradient>
  <linearGradient id="pedSide" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#3a3836"/><stop offset=".35" stop-color="#7a766e"/><stop offset=".7" stop-color="#5a5650"/><stop offset="1" stop-color="#2a2826"/>
  </linearGradient>
  <linearGradient id="nightWarm" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0d1018"/><stop offset=".6" stop-color="#1c2230"/><stop offset="1" stop-color="#2a2a30"/>
  </linearGradient>
  <radialGradient id="blueCast" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="#7ad8ff" stop-opacity=".6"/><stop offset=".5" stop-color="#2f7dff" stop-opacity=".2"/><stop offset="1" stop-color="#2f7dff" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="doorWarm" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="#ffcf80" stop-opacity=".7"/><stop offset="1" stop-color="#ffcf80" stop-opacity="0"/>
  </radialGradient>
</defs>"""

def svg(w, h, body, bg="#000"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'{LU.DEFS}{LOOK_DEFS}<rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>')

def inked(art):
    return f'<g filter="url(#ink)">{art}</g>'

def paper(w=W, h=H, op=.55):
    return (f'<rect width="{w}" height="{h}" filter="url(#paper)" opacity="{op}" style="mix-blend-mode:multiply"/>'
            f'<rect width="{w}" height="{h}" filter="url(#hatch)" opacity=".18" style="mix-blend-mode:multiply"/>')

def vig(w=W, h=H, op=1):
    return f'<rect width="{w}" height="{h}" fill="url(#vig)" opacity="{op}"/>'

def text(x, y, s, size, fill, font="Anton", extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="middle" style="font-family:{font};font-size:{size}px" fill="{fill}" {extra}>{s}</text>'

# =================================================================== HALLWAY
BAY = 380
import legends2 as G2
import vault as V
EPISODE, BREACH = "ep05", "black_shuck"   # survival episode: no hallway, helpers only
_cells, STOP, _rest, FRESH = V.pick_lineup(EPISODE, BREACH)
LINEUP = [(name, fn, tag) for (_id, name, fn, tag) in _cells]

TOP, FLOOR = 560, 1500

def bay(i, name, f, tag):
    x0 = i * BAY
    sh = x0 + BAY / 2 - 540
    empty = f is None
    s = [f'<g transform="translate({sh:.0f},0)">']
    # back wall: concrete panels, rivets, stencil, vault door
    s.append(f'<rect x="350" y="{TOP}" width="{BAY}" height="{FLOOR-TOP}" fill="url(#concrete)"/>')
    s.append(f'<rect x="354" y="{TOP+6}" width="{BAY-8}" height="{FLOOR-TOP-12}" fill="none" stroke="#1e1e22" stroke-width="5"/>')
    for yy in (TOP + 6, FLOOR - 10):
        for k in range(8):
            s.append(f'<circle cx="{366+k*50}" cy="{yy+6}" r="4" fill="#6a6660" stroke="{OUT}" stroke-width="1.5"/>')
    s.append(f'<circle cx="430" cy="{TOP+120}" r="34" fill="#1e1e22" stroke="#5a5650" stroke-width="7"/>')
    for k in range(4):
        s.append(L(f"M{404+k*17},{TOP+100} L{404+k*17},{TOP+140}", "#5a5650", 3))
    s.append(text(640, TOP + 140, f"{BRAND.CELL_PREFIX}-{i+1:02d}", 40, "#8a6a3a", extra='opacity=".55" letter-spacing="4"'))
    door = P(f"M430,{TOP+200} L650,{TOP+200} L650,{FLOOR-60} L430,{FLOOR-60} Z", "#2c2c30", 5)
    if empty:
        s.append(f'<rect x="430" y="{TOP+200}" width="220" height="{FLOOR-TOP-260}" fill="#050405"/>')
        s.append(f'<g transform="rotate(-9 650 {TOP+200})">{door}</g>')
        s.append(f'<rect x="350" y="{TOP}" width="{BAY}" height="{FLOOR-TOP}" fill="#ff2a14" opacity=".12"/>')
        for k in range(3):
            s.append(L(f"M{380+k*22},{900+k*8} L{440+k*22},{1080+k*8}", "#0a0605", 10) + L(f"M{380+k*22},{900+k*8} L{440+k*22},{1080+k*8}", "#6a1610", 3))
    else:
        s.append(door)
        s.append(f'<circle cx="540" cy="{TOP+420}" r="34" fill="none" stroke="#4a4a50" stroke-width="8"/>')
        s.append(L(f"M506,{TOP+420} L574,{TOP+420} M540,{TOP+386} L540,{TOP+454}", "#4a4a50", 6))
    # hanging lamp on a cord + warm cone
    s.append(L(f"M540,{TOP-120} L540,{TOP+40}", "#111", 3))
    s.append(P(f"M500,{TOP+70} C500,{TOP+40} 580,{TOP+40} 580,{TOP+70} L606,{TOP+104} L474,{TOP+104} Z", "#2a3a2e", 4))
    s.append(f'<ellipse cx="540" cy="{TOP+104}" rx="58" ry="10" fill="#ffe2a8" filter="url(#glow)"/>')
    s.append(f'<circle cx="540" cy="{TOP+110}" r="180" fill="url(#lampWarm)" style="mix-blend-mode:screen"/>')
    s.append(f'<polygon points="{pts([(482, TOP+104), (598, TOP+104), (740, FLOOR+40), (340, FLOOR+40)])}" fill="url(#warmCone)" filter="url(#b24)" style="mix-blend-mode:screen"/>')
    # circular concrete pedestal
    s.append(f'<ellipse cx="540" cy="{FLOOR+78}" rx="168" ry="30" fill="#000" opacity=".55" filter="url(#b10)"/>')
    s.append(P(f"M380,{FLOOR} L380,{FLOOR+64} C380,{FLOOR+102} 700,{FLOOR+102} 700,{FLOOR+64} L700,{FLOOR} Z", "url(#pedSide)", 5))
    s.append(P(f"M380,{FLOOR} C380,{FLOOR-38} 700,{FLOOR-38} 700,{FLOOR} C700,{FLOOR+38} 380,{FLOOR+38} 380,{FLOOR} Z", "#8e8a80", 5))
    s.append(f'<ellipse cx="540" cy="{FLOOR}" rx="150" ry="30" fill="#000" opacity=".12"/>')
    for k in range(14):
        x, y = rng.uniform(400, 680), rng.uniform(FLOOR + 10, FLOOR + 80)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rng.uniform(1,2.4):.1f}" fill="#3a3632" opacity=".7"/>')
    # red name plate on the pedestal front
    s.append(P(f"M440,{FLOOR+40} L640,{FLOOR+40} L640,{FLOOR+76} L440,{FLOOR+76} Z", "#9e161c", 3.5))
    fs = 27 if len(name) < 14 else (22 if len(name) < 17 else 19)
    s.append(text(540, FLOOR + 68, name, fs, "#fff4e4", extra='letter-spacing="1.5"'))
    s.append(text(540, FLOOR + 132, tag, 17, "#d8b98a", font="JetBrains Mono", extra='font-weight="800" letter-spacing="3"'))
    if empty:
        s.append(chain([(450, FLOOR + 6), (520, FLOOR - 4), (600, FLOOR + 10)], 14))
        s.append(f'<g transform="translate(600,{FLOOR-10}) rotate(18)">' + P("M-14,0 L14,0 L10,22 L-10,22 Z", "#2a2f3c", 3) + "</g>")
        # the Skinwalker got out: shed deer hide, claw gouges, prints that start as hooves and end as hands
        hide = ("M420,{y} C430,{y2} 480,{y3} 540,{y3} C600,{y3} 660,{y2} 668,{y} L640,{y4} L600,{y} L560,{y5} L520,{y} L476,{y4} Z")
        s.append(P(hide.format(y=FLOOR - 4, y2=FLOOR - 30, y3=FLOOR - 40, y4=FLOOR + 16, y5=FLOOR + 22), "#5a4636", 4))
        s.append(F(f"M450,{FLOOR-20} C500,{FLOOR-34} 580,{FLOOR-34} 640,{FLOOR-20}", "none") + L(f"M450,{FLOOR-18} C500,{FLOOR-30} 580,{FLOOR-30} 640,{FLOOR-18}", "#7a6450", 4))
        for k in range(8):
            x = 440 + k * 28
            s.append(L(f"M{x},{FLOOR-22} l{(k % 3) - 1 * 3},12", "#3a2c20", 3))
        s.append(L(f"M700,{TOP+560} C690,{TOP+620} 700,{TOP+680} 690,{TOP+740}", "none", 1))
        for k in range(4):   # claw gouges on the doorframe
            x = 664 + k * 12
            s.append(L(f"M{x},{TOP+380} L{x+20},{TOP+560}", "#0a0605", 8) + L(f"M{x},{TOP+380} L{x+20},{TOP+560}", "#7a5a3a", 2.5))
        for k, kind in enumerate(("hoof", "hoof", "paw", "hand")):   # prints walking out of the cell
            x, y = 520 + k * 52, FLOOR + 150 + k * 46
            if kind == "hoof":
                s.append(f'<path d="M{x-12},{y} c0,-16 10,-18 10,0 Z M{x+2},{y} c0,-16 10,-18 10,0 Z" fill="#0a0806" opacity=".85"/>')
            elif kind == "paw":
                s.append(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="9" fill="#0a0806" opacity=".85"/>' + "".join(f'<circle cx="{x-12+j*8}" cy="{y-14}" r="4" fill="#0a0806" opacity=".85"/>' for j in range(4)))
            else:
                s.append(f'<ellipse cx="{x}" cy="{y}" rx="14" ry="11" fill="#0a0806" opacity=".85"/>' + "".join(L(f"M{x-12+j*6},{y-8} l{-6+j*4},-26", "#0a0806", 5, 'opacity=".85"') for j in range(5)))
        s.append(f'<circle class="eye" cx="512" cy="{TOP+560}" r="5" fill="#ffb01a" filter="url(#glow)"/><circle cx="540" cy="{TOP+560}" r="5" fill="#ffb01a" filter="url(#glow)"/>')
    else:
        s.append(f'<ellipse cx="540" cy="{FLOOR+4}" rx="120" ry="20" fill="#0a0604" opacity=".75" filter="url(#b3)"/>')    # contact shadow
        s.append(inked(f()))
    s.append("</g>")
    return "\n".join(s)

def hall():
    n = len(LINEUP)
    w = n * BAY + BAY
    b = [f'<rect width="{w}" height="{H}" fill="#1a1a1e"/>']
    b.append(f'<rect width="{w}" height="{TOP}" fill="#121216"/>')
    for y, hh in [(330, 22), (372, 14), (420, 30)]:
        b.append(f'<rect x="0" y="{y}" width="{w}" height="{hh}" fill="#26262c" stroke="{OUT}" stroke-width="3"/>')
        for x in range(40, w, 230):
            b.append(f'<rect x="{x}" y="{y-5}" width="16" height="{hh+10}" fill="#3a3a40" stroke="{OUT}" stroke-width="2"/>')
    b.append(f'<rect x="0" y="{TOP-30}" width="{w}" height="34" fill="#2a2a30" stroke="{OUT}" stroke-width="4"/>')
    for i, (nm, f, tag) in enumerate(LINEUP):
        b.append(bay(i, nm, f, tag))
    # sealed end-of-ward bulkhead (no pedestal)
    x0 = n * BAY
    b.append(f'<rect x="{x0}" y="{TOP}" width="{BAY*2}" height="{FLOOR-TOP+100}" fill="#202024"/>')
    b.append(P(f"M{x0+60},{TOP+140} L{x0+330},{TOP+140} L{x0+330},{FLOOR+90} L{x0+60},{FLOOR+90} Z", "#2c2c30", 6))
    for k in range(9):
        xx = x0 + 60 + k * 34
        b.append(f'<path d="M{xx},{TOP+140} l34,0 l-60,{FLOOR-TOP-50} l-34,0 Z" fill="#c9a02a" opacity=".22"/>')
    b.append(text(x0 + 195, TOP + 520, "NO EXIT", 72, "#b01818", extra='opacity=".8" letter-spacing="4"'))
    b.append(text(x0 + 195, TOP + 590, f"{BRAND.CELL_PREFIX}-END", 36, "#8a6a3a", extra='opacity=".6" letter-spacing="4"'))
    for i in range(n + 1):
        x = i * BAY
        b.append(f'<rect x="{x-12}" y="{TOP-30}" width="24" height="{FLOOR-TOP+130}" fill="#2e2e34" stroke="{OUT}" stroke-width="4"/>')
        b.append(L(f"M{x-4},{TOP} L{x-4},{FLOOR+90}", "#4a4a52", 3))
    b.append(f'<rect x="0" y="{FLOOR+100}" width="{w}" height="{H-FLOOR-100}" fill="#141416"/>')
    b.append(f'<rect x="0" y="{FLOOR+100}" width="{w}" height="8" fill="#0a0a0c"/>')
    b.append(f'<rect x="0" y="1300" width="{w}" height="360" filter="url(#fog)" opacity=".28"/>')
    b.append(paper(w, H, .6))
    stop_cx = STOP * BAY + BAY / 2
    json.dump({"width": w, "cw": BAY, "n": n, "stop_cx": stop_cx, "first_cx": BAY / 2}, open("art/hall.json", "w"))
    return svg(w, H, "\n".join(b))

# =================================================================== SCENE: the attack at Jane's door (l10)
def cottage_night(door_light=True):
    b = ['<rect width="1080" height="1920" fill="url(#nightWarm)"/>']
    b.append('<circle cx="860" cy="380" r="70" fill="#efe6c8" filter="url(#glow)" opacity=".85"/>')
    for k in range(5):
        b.append(f'<ellipse cx="{150+k*220}" cy="{420+(k%2)*70}" rx="210" ry="36" fill="#2a3040" opacity=".7" filter="url(#b10)"/>')
    tree = "M980,1400 L990,900 C1000,820 960,760 1000,700 M990,980 C1030,920 1060,900 1080,860 M992,1060 C940,1000 920,960 900,900 M1000,760 C1040,720 1050,690 1070,660"
    b.append(L(tree, OUT, 22) + L(tree, "#1e1a18", 12))
    # cottage (left)
    b.append(P("M-40,560 L460,560 L460,1500 L-40,1500 Z", "#4e3e34", 6))
    b.append(P("M-60,560 L210,380 L480,560 Z", "#2a2220", 6))
    for r in range(18):
        for c in range(6):
            x = -40 + c * 84 + (42 if r % 2 else 0); y = 580 + r * 52
            b.append(f'<rect x="{x}" y="{y}" width="80" height="48" fill="none" stroke="#3a2c24" stroke-width="3"/>')
    b.append(P("M60,700 L200,700 L200,860 L60,860 Z", "#1a1410", 5))
    b.append(f'<rect x="64" y="704" width="132" height="152" fill="{"#e7a24a" if door_light else "#141010"}" opacity=".85"/>')
    b.append(L("M130,700 L130,860 M60,780 L200,780", "#3a2c24", 6))
    b.append(P("M250,1000 L420,1000 L420,1500 L250,1500 Z", "#120c0a", 6))
    if door_light:
        b.append('<rect x="256" y="1006" width="158" height="494" fill="#f0b45a"/>')
        b.append('<rect x="256" y="1006" width="158" height="494" fill="url(#doorWarm)"/>')
        b.append('<polygon points="256,1500 414,1500 640,1700 120,1700" fill="#f0b45a" opacity=".35" filter="url(#b10)"/>')
    b.append(P("M236,980 L436,980 L436,1004 L236,1004 Z", "#3a2a1e", 4))
    # lane + picket fence + open gate
    b.append('<rect x="-40" y="1500" width="1160" height="460" fill="#24221f"/>')
    b.append('<path d="M460,1500 L1120,1460 L1120,1960 L460,1960 Z" fill="#2e2a24"/>')
    for k in range(9):
        x = 470 + k * 70
        if 3 <= k <= 4: continue
        b.append(P(f"M{x},1330 L{x+14},1310 L{x+28},1330 L{x+28},1500 L{x},1500 Z", "#8a7e6a", 4))
    b.append(L("M470,1370 L680,1370 M820,1370 L1100,1370 M470,1450 L680,1450 M820,1450 L1100,1450", "#6a604e", 8))
    return "\n".join(b)

def attack():
    b = [cottage_night()]
    b.append(f'<g transform="translate(300,1560) scale(1.15) translate(-540,-1500)">{inked(J.jane(True, True))}</g>')
    b.append(f'<g transform="translate(770,1580) scale(1.15) translate(-560,-1500)">{inked(J.jack_fire())}</g>')
    b.append(J.blue_flame(716, 836, 250, 780, 80))
    b.append('<circle cx="330" cy="800" r="420" fill="url(#blueCast)" style="mix-blend-mode:screen"/>')
    b.append('<circle cx="700" cy="860" r="320" fill="url(#blueCast)" style="mix-blend-mode:screen" opacity=".6"/>')
    b.append('<rect x="0" y="1400" width="1080" height="420" filter="url(#fog)" opacity=".4"/>')
    b.append(paper())
    b.append(vig())
    return svg(W, H, "\n".join(b))

# =================================================================== SCENE: climax — he's at YOUR door
def climax():
    b = ['<rect width="1080" height="1920" fill="#030304"/>']
    b.append('<rect x="300" y="0" width="780" height="1920" fill="#0b0d12"/>')
    b.append('<circle cx="600" cy="1180" r="560" fill="url(#blueCast)" style="mix-blend-mode:screen" opacity=".9"/>')
    b.append(f'<g transform="translate(610,900) scale(4.0)">{inked(J.head("open"))}</g>')
    b.append('<defs><linearGradient id="topShade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".92"/>'
             '<stop offset=".55" stop-color="#000" stop-opacity=".55"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient></defs>')
    b.append('<rect x="0" y="0" width="1080" height="1120" fill="url(#topShade)"/>')
    for sx in (-1, 1):   # eyes burn through the shadow
        b.append(f'<g class="eyes"><circle cx="{610+sx*104}" cy="{960}" r="120" fill="#ff1a0a" opacity=".45" filter="url(#b24)"/>'
                 f'<path transform="translate(610,900) scale(4)" d="M{sx*44},4 L{sx*12},12 L{sx*16},24 L{sx*40},20 Z" fill="#ff3a14" filter="url(#glow)"/>'
                 f'<circle cx="{610+sx*104}" cy="{960}" r="12" fill="#fff6e0"/></g>')
    b.append('<ellipse cx="610" cy="1188" rx="90" ry="64" fill="#bff0ff" filter="url(#glow)" opacity=".9"/>')
    b.append('<circle cx="610" cy="1188" r="260" fill="url(#blueCast)" style="mix-blend-mode:screen"/>')
    # door slab, opened a crack, foreground left; claws curl round its edge
    b.append(P("M-40,-40 L330,-40 L310,1960 L-40,1960 Z", "#2a1c14", 8))
    for x in (60, 200):
        b.append(P(f"M{x},140 L{x+90},140 L{x+86},880 L{x-2},880 Z", "#22160f", 5))
        b.append(P(f"M{x},1000 L{x+86},1000 L{x+84},1760 L{x-4},1760 Z", "#22160f", 5))
    b.append(f'<circle cx="300" cy="980" r="16" fill="#c9a04a" stroke="{OUT}" stroke-width="4"/>')
    b.append(P("M296,1000 L322,1000 L322,1060 L296,1060 Z", "#8a6a2a", 3))
    b.append(chain([(310, 1030), (440, 1060), (560, 1010)], 18))
    # long shadowed fingers hooked round the door edge (hand hidden behind it)
    for k in range(4):
        y = 560 + k * 72
        f = f"M430,{y+14} C390,{y+4} 350,{y-6} 318,{y}"
        b.append(L(f, OUT, 40) + L(f, "#4a4038", 28) + L(f"M420,{y+8} C390,{y} 360,{y-8} 330,{y-6}", "#6a5c4e", 6))
        b.append(f'<circle cx="{372}" cy="{y-2}" r="9" fill="#3a322b" stroke="{OUT}" stroke-width="3"/>')
        d = f"M320,{y} C290,{y-26} 262,{y-8} 250,{y+40}"
        b.append(L(d, OUT, 26) + L(d, J.STEEL, 15) + L(d, "#e8eef6", 3))
        b.append(f'<path d="M250,{y+40} l-14,30 l26,-16 Z" fill="#e8eef6" stroke="{OUT}" stroke-width="4"/>')
    b.append('<rect x="0" y="0" width="330" height="1920" fill="#2f7dff" opacity=".06" style="mix-blend-mode:screen"/>')
    b.append(paper(op=.5))
    b.append(vig())
    return svg(W, H, "\n".join(b))

def title():
    b = ['<rect width="1080" height="1920" fill="#0d0c10"/>']
    b.append(f'<polygon points="{pts([(490, -20), (590, -20), (860, 1580), (220, 1580)])}" fill="url(#warmCone)" filter="url(#b24)"/>')
    b.append('<ellipse cx="540" cy="1520" rx="320" ry="56" fill="url(#pool)"/>')
    b.append(f'<g transform="translate(0,30)">{inked(J.jack_stand())}</g>')
    b.append('<rect x="0" y="1300" width="1080" height="420" filter="url(#fog)" opacity=".35"/>')
    b.append(paper()); b.append(vig())
    return svg(W, H, "\n".join(b))

if __name__ == "__main__":
    which = sys.argv[1:] or ["hall", "attack", "climax", "title"]
    for k in which:
        open(f"art/{k}.svg", "w").write(globals()[k]())
        print("wrote", k)
