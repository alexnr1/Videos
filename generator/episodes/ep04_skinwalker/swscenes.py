#!/usr/bin/env python3
"""ep04 THE SKINWALKER story scenes -> art/*.svg  (caption band: art y ~1200-1450 kept clear of faces/text).
Every scene is split into a still background plus small moving layers (eyes, paws, reels, fog...) that the
page animates: the 'living illustration' rule in CLAUDE.md."""
import math, random, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.chdir(HERE)
import scenes3 as S3
from scenes3 import svg, inked, paper, vig, W, H, note, T, place, layer, finish, fog
from lineup2 import P, F, L, tlimb, rot, chain, OUT, pts
from legends import floating
import legends2 as G2

AMB = "#ffb01a"         # skinwalker eyes: flat dead amber
EYESHINE = "#9dffb0"    # real animal eyeshine
NIGHT = "#0b0f18"

SILDEFS = ('<defs><filter id="silF" color-interpolation-filters="sRGB"><feColorMatrix values="0 0 0 0 .035  0 0 0 0 .035  0 0 0 0 .05  0 0 0 1 0"/></filter>'
           '<filter id="rimB" color-interpolation-filters="sRGB"><feColorMatrix values="0 0 0 0 .62  0 0 0 0 .72  0 0 0 0 .95  0 0 0 1 0"/></filter>'
           '<filter id="rimA" color-interpolation-filters="sRGB"><feColorMatrix values="0 0 0 0 1  0 0 0 0 .62  0 0 0 0 .2  0 0 0 1 0"/></filter></defs>')

def silh(art, rim="rimB", dx=-5, dy=-4):
    return SILDEFS + f'<g filter="url(#{rim})" transform="translate({dx},{dy})">{art}</g><g filter="url(#silF)">{art}</g>'

def stars(n=80, y1=900, seed=2):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(0,1080):.0f}" cy="{r.uniform(0,y1):.0f}" r="{r.uniform(1,2.6):.1f}" fill="#f4ecd4" opacity="{r.uniform(.3,.9):.2f}"/>' for _ in range(n))

def moon(x, y, r=80, col="#efe6c8"):
    return (f'<circle cx="{x}" cy="{y}" r="{r*2.6}" fill="{col}" opacity=".1" filter="url(#b24)"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" filter="url(#glow)" opacity=".92"/>'
            f'<circle cx="{x-r*.25}" cy="{y-r*.2}" r="{r*.22}" fill="#d8ccaa" opacity=".6"/><circle cx="{x+r*.3}" cy="{y+r*.25}" r="{r*.14}" fill="#d8ccaa" opacity=".6"/>')

def pines(y, col, seed, hmin=260, hmax=520, step=(60, 110), x0=-60, x1=1140):
    """a jagged pine tree line standing on y."""
    r = random.Random(seed)
    o, x = [], x0
    while x < x1:
        h = r.uniform(hmin, hmax); w = h * r.uniform(.28, .36); x += r.uniform(*step)
        tiers = []
        for k in range(6):
            ty = y - h + k * h / 6.5
            tw = w * (k + 1) / 6
            tiers.append(f"M{x:.0f},{ty:.0f} L{x+tw:.0f},{ty + h/4.5:.0f} L{x-tw:.0f},{ty + h/4.5:.0f} Z")
        o.append(f'<path d="{" ".join(tiers)}" fill="{col}"/>')
        o.append(f'<rect x="{x-5:.0f}" y="{y-h*.2:.0f}" width="10" height="{h*.2+4:.0f}" fill="{col}"/>')
    return "".join(o) + f'<rect x="-20" y="{y}" width="1120" height="{1960-y}" fill="{col}"/>'

def grass(y0, y1, col, seed, n=260, hmax=60):
    r = random.Random(seed)
    o = []
    for _ in range(n):
        x, y = r.uniform(-20, 1100), r.uniform(y0, y1)
        h = r.uniform(.4, 1) * hmax * (.6 + .4 * (y - y0) / max(1, y1 - y0))
        o.append(f"M{x:.0f},{y:.0f} q{r.uniform(-8,8):.0f},{-h*.6:.0f} {r.uniform(-14,14):.0f},{-h:.0f}")
    return f'<path d="{" ".join(o)}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round"/>'

def amber_eyes(x, y, gap=26, r=7, halo=22, slit=True, cls="eye"):
    o = []
    for sx in (-1, 1):
        ex = x + sx * gap / 2
        o.append(f'<circle class="{cls}" cx="{ex}" cy="{y}" r="{halo}" fill="{AMB}" opacity=".45" filter="url(#b10)"/>')
        o.append(f'<circle class="{cls}" cx="{ex}" cy="{y}" r="{r}" fill="#ffcf6a" filter="url(#glow)"/>')
        if slit: o.append(f'<rect x="{ex - r*.18:.1f}" y="{y - r*.8:.1f}" width="{r*.36:.1f}" height="{r*1.6:.1f}" rx="{r*.18:.1f}" fill="#2a1404"/>')
    return "".join(o)

# ------------------------------------------------------------------ the creature
def sw_body():
    """the vault Skinwalker (deer skull, too-long arms) without its joke tag."""
    return G2.skinwalker().rsplit("\n", 1)[0]

def skull(eyes="amber", tilt=-9):
    """deer skull, local coords centred ~ (540, 800); eyes: amber | dark."""
    sk = []
    for sx in (-1, 1):
        a = f"M{540+sx*30},716 C{540+sx*50},670 {540+sx*80},660 {540+sx*96},620 M{540+sx*70},668 L{540+sx*62},630 M{540+sx*88},644 L{540+sx*110},638"
        sk.append(L(a, OUT, 14) + L(a, "#cfc2a6", 7))
    sk.append(P("M540,700 C590,700 600,740 590,780 C584,808 566,830 560,860 C556,884 548,900 540,902 C532,900 524,884 520,860 "
                "C514,830 496,808 490,780 C480,740 490,700 540,700 Z", "#e8e0cc", 5))
    sk.append(F("M560,706 C596,720 598,760 590,780 C580,810 566,834 560,860 C556,884 548,900 540,902 C560,840 572,760 560,706 Z", "#b9ae96"))
    for sx in (-1, 1):
        sk.append(P(f"M{540+sx*12},746 C{540+sx*12},730 {540+sx*42},728 {540+sx*42},752 C{540+sx*42},772 {540+sx*16},772 {540+sx*12},746 Z", "#050303", 3))
        if eyes == "amber":
            sk.append(f'<circle cx="{540+sx*27}" cy="752" r="7" fill="{AMB}" filter="url(#glow)"/>')
    sk.append(P("M532,870 L548,870 L546,892 L534,892 Z", "#3a2a1a", 2))
    sk.append(L("M520,800 L530,830 M560,800 L550,830", "#8a7e66", 2.5))
    return f'<g transform="rotate({tilt} 540 860)">{"".join(sk)}</g>'

# ------------------------------------------------------------------ animals (side views, ground at y=0, centred x=0)
def coyote(col="#6a5a46"):
    o = [f'<ellipse cx="0" cy="-120" rx="112" ry="44" fill="{col}"/>', f'<ellipse cx="-82" cy="-128" rx="46" ry="52" fill="{col}"/>',
         f'<polygon points="-100,-160 -148,-206 -176,-200 -238,-172 -234,-158 -172,-150 -118,-112" fill="{col}"/>',
         f'<polygon points="-160,-198 -150,-250 -134,-200" fill="{col}"/><polygon points="-178,-196 -176,-244 -160,-200" fill="{col}"/>',
         f'<path d="M100,-140 C160,-130 196,-80 204,-30 C176,-56 146,-84 104,-104 Z" fill="{col}"/>']
    for a, b, c in (((-92, -100), (-96, -50), (-98, 0)), ((-60, -96), (-56, -50), (-52, 0)), ((66, -100), (84, -54), (72, 0)), ((94, -100), (114, -54), (104, 0))):
        o.append(L(f"M{a[0]},{a[1]} L{b[0]},{b[1]} L{c[0]},{c[1]}", col, 16))
    return "".join(o)

def deer(col="#6a5a46", antlers=True):
    o = [f'<ellipse cx="0" cy="-236" rx="130" ry="56" fill="{col}"/>', f'<polygon points="80,-262 150,-392 190,-392 150,-232" fill="{col}"/>',
         f'<ellipse cx="190" cy="-400" rx="44" ry="24" transform="rotate(20 190 -400)" fill="{col}"/>',
         f'<polygon points="210,-404 262,-372 256,-358 206,-380" fill="{col}"/>',
         f'<polygon points="168,-418 140,-450 176,-430" fill="{col}"/><polygon points="196,-418 214,-454 204,-414" fill="{col}"/>']
    if antlers:
        for d in ("M178,-420 C170,-470 150,-500 120,-520 M160,-470 L190,-500 M140,-500 L136,-540",
                  "M196,-420 C210,-470 236,-500 260,-530 M224,-480 L250,-470 M244,-508 L276,-504"):
            o.append(L(d, col, 9))
    for a, b, c in (((-96, -200), (-72, -110), (-100, 0)), ((-70, -196), (-44, -108), (-70, 0)), ((70, -200), (74, -100), (68, 0)), ((100, -200), (104, -100), (98, 0))):
        o.append(L(f"M{a[0]},{a[1]} L{b[0]},{b[1]} L{c[0]},{c[1]}", col, 13))
    o.append(f'<path d="M-124,-250 C-150,-262 -150,-232 -132,-226 Z" fill="{col}"/>')
    return "".join(o)

def dog_side(col="#6a5a46"):
    o = [f'<ellipse cx="0" cy="-96" rx="92" ry="40" fill="{col}"/>', f'<ellipse cx="-70" cy="-104" rx="40" ry="44" fill="{col}"/>',
         f'<circle cx="-112" cy="-152" r="36" fill="{col}"/>', f'<polygon points="-130,-150 -188,-136 -186,-120 -126,-122" fill="{col}"/>',
         f'<path d="M-104,-182 C-84,-186 -74,-150 -86,-118 C-100,-130 -106,-160 -104,-182 Z" fill="{col}"/>',
         f'<path d="M84,-118 C120,-150 130,-196 116,-216 C134,-200 140,-150 92,-96 Z" fill="{col}"/>']
    for a, c in (((-84, -80), (-88, 0)), ((-54, -80), (-50, 0)), ((56, -80), (66, 0)), ((80, -80), (90, 0))):
        o.append(L(f"M{a[0]},{a[1]} L{c[0]},{c[1]}", col, 15))
    return "".join(o)

def sleeping_dog():
    """your golden dog, curled asleep; centred (0,0), ~420 wide."""
    GO, GS, GH = "#d9a45a", "#a8763a", "#efc584"
    o = [P("M-200,10 C-220,-90 -120,-150 10,-150 C150,-150 220,-80 210,10 C200,70 100,90 0,90 C-110,90 -190,70 -200,10 Z", GO, 5),
         F("M60,-146 C160,-136 218,-80 210,10 C202,64 120,86 40,90 C140,40 160,-60 60,-146 Z", GS),
         F("M-150,-90 C-110,-130 -40,-140 10,-138 C-60,-120 -120,-90 -150,-60 Z", GH, 'opacity=".7"'),
         P("M150,40 C230,40 250,-20 220,-60 C250,-10 220,30 160,20 Z", GO, 4)]                     # tail wrapped round
    o.append(P("M-230,40 C-240,-10 -200,-50 -150,-50 C-100,-50 -70,-10 -80,30 C-90,70 -130,80 -170,78 C-210,76 -226,64 -230,40 Z", GO, 5))   # head on paws
    o.append(P("M-150,-46 C-120,-70 -100,-30 -110,10 C-130,0 -150,-20 -150,-46 Z", GS, 4))     # floppy ear
    o.append(L("M-206,10 Q-196,18 -186,10", OUT, 3.5))                                        # closed eye
    o.append(f'<ellipse cx="-238" cy="44" rx="11" ry="8" fill="#2a1a12" stroke="{OUT}" stroke-width="2"/>')
    o.append(P("M-250,62 C-200,90 -120,94 -70,76 L-60,96 C-130,116 -220,110 -260,82 Z", GO, 4))  # front paws
    o.append(P("M-96,-10 C-90,-30 -70,-34 -64,-14 L-70,40 C-80,44 -92,40 -96,30 Z", "#b01c1c", 3))  # collar
    o.append(f'<circle cx="-74" cy="46" r="15" fill="#e8c04a" stroke="{OUT}" stroke-width="3"/>')
    o.append(T(-74, 51, "MAX", 11, "#3a2a10", "Anton"))
    return "".join(o)

def rule_header(n, word):
    return (f'<g transform="rotate(-2 540 260)"><rect x="300" y="200" width="480" height="110" fill="#efe2c4" stroke="{OUT}" stroke-width="5"/>'
            f'<rect x="300" y="200" width="480" height="110" filter="url(#paper)" opacity=".5"/>'
            + T(540, 278, f"RULE {n}: {word}", 62, "#2a1a10", "Anton", extra='letter-spacing="2"') + "</g>")

# =================================================================== title
def title():
    b = ['<rect width="1080" height="1920" fill="#0d0c10"/>']
    b.append(f'<polygon points="{pts([(490, -20), (590, -20), (860, 1580), (220, 1580)])}" fill="url(#warmCone)" filter="url(#b24)"/>')
    b.append('<ellipse cx="540" cy="1520" rx="320" ry="56" fill="url(#pool)"/>')
    b.append(place(inked(sw_body()), 540, 1500, 1.05, 540, 1500))
    b.append('<rect x="0" y="1300" width="1080" height="420" filter="url(#fog)" opacity=".35"/>')
    return finish(b)

# =================================================================== l03 someone in the woods is calling your name
def woods():
    b = [f'<rect width="1080" height="1920" fill="url(#nightWarm)"/>', stars(90, 700, 4), moon(800, 330, 70)]
    b.append(pines(1060, "#111720", 5, 380, 640, (50, 90)))
    b.append(pines(1220, "#080b10", 6, 300, 520, (70, 120)))
    # your backyard: lit back window, porch step, lawn
    b.append(P("M-40,1180 L330,1180 L330,1960 L-40,1960 Z", "#3a3036", 6))
    for k in range(14):
        b.append(L(f"M-36,{1210+k*52} L326,{1210+k*52}", "#2a2228", 3))
    b.append(P("M60,1300 L250,1300 L250,1520 L60,1520 Z", "#f2b25a", 6) + L("M155,1300 L155,1520 M60,1410 L250,1410", "#3a2418", 7))
    b.append('<circle cx="155" cy="1410" r="330" fill="url(#lampWarm)" style="mix-blend-mode:screen"/>')
    b.append(f'<rect x="330" y="1560" width="760" height="400" fill="#141a14"/>')
    b.append(grass(1560, 1920, "#24301e", 7, 320, 70))
    b.append(note(600, 820, "...(your name)?", 66, "#d8e4ff", -4))
    b.append(note(760, 960, "come outside...", 44, "#b8c4dc", 3))
    return finish(b)

def woods_eyes():
    o = [amber_eyes(430, 1010, 22, 5, 16), amber_eyes(860, 1080, 20, 4.5, 14)]
    return layer("".join(o))

def motes(seed=11, n=60, col="#e8ecf4"):
    """drifting dust/pollen near the lens (mode: drift)."""
    r = random.Random(seed)
    o = []
    for _ in range(n):
        x, y, s = r.uniform(0, 1080), r.uniform(0, 1920), r.uniform(1.5, 4.5)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s:.1f}" fill="{col}" opacity="{r.uniform(.25, .7):.2f}"/>')
    for _ in range(8):
        x, y, s = r.uniform(0, 1080), r.uniform(0, 1920), r.uniform(10, 18)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s:.1f}" fill="{col}" opacity=".18" filter="url(#b3)"/>')
    return layer("".join(o))

def fogfx():
    return layer('<rect x="-200" y="1000" width="1480" height="700" filter="url(#fog)" opacity=".5"/>')

# =================================================================== l04 desert mesas, Four Corners night
def mesa():
    b = ['<defs><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0c1c"/><stop offset=".55" stop-color="#2a1a2e"/>'
         '<stop offset=".8" stop-color="#5a2a24"/><stop offset="1" stop-color="#1a0e0c"/></linearGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#dusk)"/>', stars(120, 900, 8), moon(250, 380, 90, "#f4e2c0")]
    for (x0, x1, top, base, col) in ((-80, 420, 760, 1150, "#3a1e22"), (560, 1160, 700, 1150, "#331a20"), (300, 760, 860, 1150, "#4a2420")):
        b.append(P(f"M{x0},{base} L{x0+60},{top+40} L{x0+90},{top} L{x1-90},{top} L{x1-60},{top+40} L{x1},{base} Z", col, 6))
        for k in range(3):
            y = top + 70 + k * 90
            b.append(L(f"M{x0+70+k*10},{y} L{x1-70-k*10},{y}", "#00000040", 4))
    b.append(P("M-40,1150 C300,1120 700,1170 1120,1130 L1120,1960 L-40,1960 Z", "#2a1612", 6))
    r = random.Random(3)
    for _ in range(26):   # sagebrush
        x, y = r.uniform(0, 1080), r.uniform(1180, 1880); s = r.uniform(.5, 1.4) * (y - 1000) / 600
        bush = " ".join(f"M{x:.0f},{y:.0f} l{math.cos(math.radians(a))*60*s:.0f},{-abs(math.sin(math.radians(a)))*44*s:.0f}" for a in range(200, 341, 14))
        b.append(f'<path d="{bush}" stroke="{OUT}" stroke-width="{7*s+3:.1f}" stroke-linecap="round" fill="none"/><path d="{bush}" stroke="#5a5a40" stroke-width="{4*s+1:.1f}" stroke-linecap="round" fill="none"/>')
    b.append(f'<rect x="0" y="1100" width="1080" height="300" filter="url(#fog)" opacity=".25"/>')
    return finish(b)

def mesa_fig():
    """a hunched figure in a coyote hide, walking the mesa rim (mode: creep)."""
    fig = place(sw_body(), 0, 0, .34, 540, 1500)
    o = [place(silh(fig, "rimA"), 760, 704, 1.0), amber_eyes(760 + 3, 704 - 255, 9, 2.6, 9, False)]
    return layer("".join(o))

# =================================================================== l05 it wears the skin... and the voice
def pelt():
    PE, PS = "#7a6248", "#4e3c2a"
    b = ['<rect width="1080" height="1920" fill="#0e0808"/>', '<circle cx="540" cy="1500" r="700" fill="#ff6a1a" opacity=".2" filter="url(#b24)"/>']
    r = random.Random(5)
    for k in range(10):   # smoke
        b.append(f'<ellipse cx="{r.uniform(100,980):.0f}" cy="{r.uniform(200,900):.0f}" rx="{r.uniform(160,320):.0f}" ry="{r.uniform(40,90):.0f}" fill="#3a2a2a" opacity=".35" filter="url(#b24)"/>')
    # shoulders + hide draped over them
    hide = "M150,1960 C170,1500 260,1180 380,1040 L700,1040 C820,1180 910,1500 930,1960 Z"
    b.append(P(hide, PE, 7))
    b.append(F("M660,1050 L700,1040 C820,1180 910,1500 930,1960 L830,1960 C820,1560 760,1240 660,1050 Z", PS))
    for k in range(60):
        x, y = r.uniform(220, 880), r.uniform(1080, 1900)
        b.append(L(f"M{x:.0f},{y:.0f} l{r.uniform(-8,8):.0f},{r.uniform(14,26):.0f}", PS, 3))
    # coyote head worn as a hood: snout forward, empty eye holes, ears up
    b.append(P("M360,1060 C340,900 400,760 540,740 C680,760 740,900 720,1060 Z", PE, 7))
    b.append(F("M600,752 C690,790 732,900 720,1060 L670,1060 C690,940 670,820 600,752 Z", PS))
    for sx in (-1, 1):
        b.append(P(f"M{540+sx*80},790 L{540+sx*150},560 L{540+sx*170},820 Z", PE, 6))
        b.append(F(f"M{540+sx*96},790 L{540+sx*146},620 L{540+sx*156},806 Z", "#2a1a10"))
    b.append(P("M440,880 C460,840 620,840 640,880 L600,1010 C580,1040 500,1040 480,1010 Z", "#8a7256", 6))   # snout
    b.append(f'<ellipse cx="540" cy="1000" rx="26" ry="16" fill="#140c08" stroke="{OUT}" stroke-width="3"/>')
    for sx in (-1, 1):
        b.append(P(f"M{540+sx*70},850 C{540+sx*70},834 {540+sx*104},834 {540+sx*104},852 C{540+sx*100},866 {540+sx*74},866 {540+sx*70},850 Z", "#050303", 4))
    # under the hood: no face, just darkness and eyes
    b.append(P("M420,1060 C420,1010 660,1010 660,1060 L640,1160 C600,1190 480,1190 440,1160 Z", "#050303", 5))
    # grey hands with long nails clutching the hide
    for sx in (-1, 1):
        for k in range(4):
            x = 540 + sx * (190 + k * 22); y0 = 1160 + k * 14
            d = f"M{x},{y0} C{x - sx*8},{y0+40} {x - sx*20},{y0+70} {x - sx*30},{y0+92}"
            b.append(L(d, OUT, 26) + L(d, "#8e8a80", 16))
            b.append(L(f"M{x - sx*30},{y0+92} l{-sx*10},22", OUT, 9) + L(f"M{x - sx*30},{y0+92} l{-sx*10},22", "#2a2420", 5))
    b.append('<defs><linearGradient id="pshade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".75"/><stop offset=".45" stop-color="#000" stop-opacity=".35"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></linearGradient></defs>')
    b.append('<rect width="1080" height="1920" fill="url(#pshade)"/>')
    b.append(note(250, 520, "skin.", 70, "#ffd9a0", -8))
    b.append(note(840, 470, "voice.", 70, "#ffd9a0", 7))
    return finish(b)

def pelt_eyes():
    return layer(amber_eyes(540, 1090, 70, 10, 30))

# =================================================================== l06 coyotes. deer. even your own dog.
def animals_bg():
    b = [f'<rect width="1080" height="1920" fill="url(#nightWarm)"/>', stars(80, 800, 9), moon(540, 420, 120)]
    b.append(P("M-40,1100 C300,1060 800,1080 1120,1100 L1120,1960 L-40,1960 Z", "#0c0f16", 5))
    b.append(grass(1100, 1900, "#161c22", 12, 300, 60))
    b.append(f'<rect x="0" y="1060" width="1080" height="160" filter="url(#fog)" opacity=".3"/>')
    return finish(b)

def _animal_layer(art, x, y, s, eye_xy, label, lx, ly):
    ex, ey = eye_xy
    o = place(silh(art), x, y, s) + amber_eyes(x + ex * s, y + ey * s, 1, 4, 14, False)
    o += note(lx, ly, label, 50, "#f3e3b8", -4)
    return layer(o)

def an_coyote(): return _animal_layer(coyote(), 290, 1100, .9, (-190, -176), "coyote.", 240, 800)
def an_deer():   return _animal_layer(deer(), 560, 1100, .86, (206, -404), "deer.", 600, 580)
def an_dog():    return _animal_layer(dog_side(), 880, 1100, 1.05, (-124, -158), "your dog.", 860, 820)

# =================================================================== l07 how to spot one: the notebook
def notebook():
    b = ['<rect width="1080" height="1920" fill="#2a1c12"/>']
    r = random.Random(2)
    for k in range(9):   # table planks
        b.append(f'<rect x="0" y="{k*220}" width="1080" height="218" fill="#000" opacity="{r.uniform(0,.25):.2f}"/>')
        b.append(L(f"M0,{k*220} L1080,{k*220}", "#170e08", 6))
    page = []
    page.append(P("M140,380 L940,380 L940,1180 L140,1180 Z", "#efe6cc", 6))
    page.append('<rect x="140" y="380" width="800" height="800" filter="url(#paper)" opacity=".55"/>')
    for k in range(14):
        page.append(L(f"M170,{470+k*50} L910,{470+k*50}", "#9ab4d4", 2, 'opacity=".6"'))
    page.append(L("M230,390 L230,1170", "#d06060", 3, 'opacity=".7"'))
    for k in range(9):
        page.append(f'<circle cx="{200+k*85}" cy="372" r="16" fill="none" stroke="#8a8a92" stroke-width="7"/>')
    page.append(T(560, 500, "HOW TO SPOT ONE", 66, "#2a1a10", "Anton", extra='letter-spacing="2"'))
    page.append(L("M300,520 C460,512 640,526 820,516", "#c01818", 6))
    items = [("1. the EYES", 650), ("2. the JOINTS", 830), ("3. the VOICE", 1010)]
    for txt, y in items:
        page.append(f'<text x="270" y="{y}" style="font-family:Caveat;font-weight:700;font-size:78px" fill="#1a1a2a">{txt}</text>')
    # doodles: an eye, a backwards knee, a cassette
    page.append(P("M720,620 Q790,570 860,620 Q790,668 720,620 Z", "none", 4) + f'<circle cx="790" cy="620" r="18" fill="{AMB}" stroke="{OUT}" stroke-width="3"/>')
    page.append(L("M740,760 L790,830 L760,900 M790,830 L840,800", "#1a1a2a", 6))
    page.append(P("M720,960 L870,960 L870,1040 L720,1040 Z", "none", 4) + '<circle cx="760" cy="1000" r="14" fill="none" stroke="#1a1a2a" stroke-width="4"/><circle cx="830" cy="1000" r="14" fill="none" stroke="#1a1a2a" stroke-width="4"/>')
    b.append(f'<g transform="rotate(-3 540 780)">{"".join(page)}</g>')
    b.append(L("M900,1300 L1040,1200", OUT, 26) + L("M900,1300 L1040,1200", "#c8a040", 16))   # pencil
    return finish(b)

def notebook_light():
    return layer('<circle cx="540" cy="760" r="620" fill="url(#lampWarm)" style="mix-blend-mode:screen" opacity=".55"/>')

# =================================================================== l08 rule 1: the eyes
def eyes_bg():
    b = ['<rect width="1080" height="1920" fill="#05070a"/>', pines(1300, "#0a0e14", 21, 600, 1100, (80, 140))]
    for x in (120, 330, 700, 930):   # trunks
        b.append(f'<rect x="{x-26}" y="300" width="52" height="1500" fill="#0e1218" stroke="{OUT}" stroke-width="4"/>')
    # flashlight beam from bottom-left, lighting the deer
    b.append('<defs><linearGradient id="beam" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#fff6d8" stop-opacity=".55"/>'
             '<stop offset="1" stop-color="#fff6d8" stop-opacity=".05"/></linearGradient></defs>')
    b.append(f'<polygon points="{pts([(-40, 1900), (60, 1960), (560, 760), (120, 620)])}" fill="url(#beam)" filter="url(#b24)" style="mix-blend-mode:screen"/>')
    b.append(f'<ellipse cx="330" cy="700" rx="260" ry="200" fill="#fff6d8" opacity=".16" filter="url(#b24)"/>')
    b.append(place(inked(deer("#7a6450")), 300, 1000, .82))
    b.append(rule_header(1, "THE EYES"))
    b.append(note(300, 1120, "real deer: shines", 46, "#d8ffe0", -4))
    return finish(b)

def eyes_deer():   # green eyeshine, only where the beam hits; blinks (mode: blinkg)
    x, y = 300 + 206 * .82, 1000 - 404 * .82
    return layer(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="18" fill="{EYESHINE}" opacity=".55" filter="url(#b10)"/><circle cx="{x:.0f}" cy="{y:.0f}" r="6" fill="#eafff0" filter="url(#glow)"/>')

def eyes_amber():   # in the dark, outside the beam: never blinks
    return layer(amber_eyes(820, 700, 46, 9, 26) + note(800, 860, "this one: doesn't", 46, "#ffcf8a", 4))

def eyes2():
    b = ['<rect width="1080" height="1920" fill="#030304"/>']
    for x in (150, 930):
        b.append(f'<rect x="{x-60}" y="0" width="120" height="1920" fill="#0a0c10" stroke="{OUT}" stroke-width="5"/>')
    b.append(f'<g opacity=".16">{place(skull("dark", 0), 540, 820, 2.6, 540, 800)}</g>')
    return finish(b, .4)

def eyes2_glow():
    o = []
    for sx in (-1, 1):
        ex = 540 + sx * 70
        o.append(f'<circle cx="{ex}" cy="770" r="90" fill="{AMB}" opacity=".35" filter="url(#b24)"/>')
        o.append(f'<circle cx="{ex}" cy="770" r="34" fill="#ffc24a" filter="url(#glow)"/>')
        o.append(f'<circle cx="{ex}" cy="770" r="9" fill="#2a1404"/>')
    o.append(note(540, 1080, "(no blink.)", 52, "#ffcf8a", -3))
    return layer("".join(o))

# =================================================================== l09 rule 2: the joints (it stands up)
def joints():
    b = [f'<rect width="1080" height="1920" fill="url(#nightWarm)"/>', stars(70, 700, 14), moon(820, 300, 64)]
    b.append(pines(1060, "#0c1018", 15, 300, 520, (50, 90)))
    b.append(P("M-40,1060 L1120,1060 L1120,1960 L-40,1960 Z", "#1a2018", 4))
    b.append(grass(1070, 1900, "#26301f", 16, 300, 50))
    b.append(rule_header(2, "THE JOINTS"))
    return finish(b)

def upright_deer():
    """a 'deer' standing on two hind legs, ground y=0, ~760 tall; knees bend the wrong way."""
    FU, FS = "#5a4a3a", "#3a2e22"
    o = []
    for sx in (-1, 1):   # hind legs: hock bends forward like a human knee
        o.append(tlimb([(sx * 30, -380, 46), (sx * 40, -250, 30), (sx * 10, -150, 20), (sx * 36, -10, 14)], FU, FS))
        o.append(P(f"M{sx*36-12},-14 L{sx*36+14},-14 L{sx*36+10},4 L{sx*36-10},4 Z", "#141010", 3))
    o.append(P("M-60,-640 C-50,-680 50,-680 60,-640 L70,-400 C40,-360 -40,-360 -70,-400 Z", FU, 5))
    o.append(F("M30,-668 C50,-660 60,-650 60,-640 L70,-400 C60,-388 50,-380 40,-374 C56,-470 54,-580 30,-668 Z", FS))
    for sx in (-1, 1):   # front legs dangling like arms, hooves at the end
        o.append(tlimb([(sx * 56, -630, 22), (sx * 92, -500, 16), (sx * 86, -370, 12)], FU, FS))
        o.append(P(f"M{sx*86-10},-372 L{sx*86+10},-372 L{sx*86+8},-346 L{sx*86-8},-346 Z", "#141010", 3))
    o.append(tlimb([(0, -660, 40), (14, -740, 30), (20, -790, 28)], FU, FS))                     # neck
    o.append(P("M-20,-820 C-10,-850 50,-850 70,-820 L110,-780 C110,-766 96,-760 80,-764 L20,-772 C0,-780 -24,-800 -20,-820 Z", FU, 5))
    for sx in (-1, 1):
        o.append(P(f"M{14+sx*24},-836 L{14+sx*44},-876 L{14+sx*36},-830 Z", FU, 4))
        a = f"M{24+sx*14},-846 C{24+sx*30},-900 {24+sx*60},-920 {24+sx*80},-960 M{24+sx*50},-904 L{24+sx*44},-940"
        o.append(L(a, OUT, 11) + L(a, "#cfc2a6", 5))
    return "".join(o)

def joints_fig():   # mode: rise (stands up from the grass over the line)
    s = .8
    o = place(inked(upright_deer()), 560, 1190, s) + amber_eyes(560 + 40 * s, 1190 - 812 * s, 16, 4, 13, False)
    o += note(800, 560, "wrong way.", 54, "#ffcf8a", 6)
    return layer(o)

def joints_grass():
    return layer(grass(1080, 1300, "#1e2618", 31, 260, 120))

# =================================================================== l10 rule 3: the voice (broken tape recorder)
def tape():
    b = ['<rect width="1080" height="1920" fill="#16100c"/>', '<circle cx="540" cy="860" r="700" fill="#ff9a3a" opacity=".12" filter="url(#b24)"/>']
    b.append(P("M-40,1080 L1120,1080 L1120,1960 L-40,1960 Z", "#2a1a10", 5))
    b.append(rule_header(3, "THE VOICE"))
    rec = []
    rec.append(P("M200,700 L880,700 L880,1080 L200,1080 Z", "#4a4a52", 7))
    rec.append(F("M820,704 L876,704 L876,1076 L820,1076 Z", "#34343a"))
    rec.append(P("M330,760 L750,760 L750,980 L330,980 Z", "#1a1a1e", 5))   # cassette window
    rec.append(P("M360,790 L720,790 L720,950 L360,950 Z", "#c8b890", 4))   # cassette label
    rec.append(T(540, 830, "DO NOT PLAY", 30, "#7a1010", "Anton"))
    rec.append(f'<rect x="400" y="842" width="280" height="80" rx="40" fill="#2a2420" stroke="{OUT}" stroke-width="3"/>')
    for k in range(5):   # keys
        rec.append(P(f"M{240+k*90},660 L{310+k*90},660 L{310+k*90},700 L{240+k*90},700 Z", "#8a8a92" if k != 0 else "#b01818", 4))
    for k in range(6):   # speaker grille
        rec.append(L(f"M{220+k*16},1010 L{220+k*16},1060", "#1a1a1e", 6))
    rec.append(L("M760,1000 L860,1000", "#1a1a1e", 8))
    b.append(inked("".join(rec)))
    # tape spilling out, tangled, down onto the table
    r = random.Random(4)
    d = "M520,980 " + " ".join(f"C{r.uniform(380,700):.0f},{1000 + k*40:.0f} {r.uniform(380,760):.0f},{1040 + k*40:.0f} {r.uniform(420,720):.0f},{1060 + k*40:.0f}" for k in range(6))
    b.append(L(d, "#140a06", 10) + L(d, "#5a3420", 5))
    b.append(note(300, 560, "...h-help me...", 54, "#ffd0b0", -6))
    b.append(note(800, 600, "...c-come out...", 50, "#ffd0b0", 6))
    return finish(b)

def _reel(cx):
    o = f'<circle cx="{cx}" cy="882" r="30" fill="#efe6d4" stroke="{OUT}" stroke-width="4"/>'
    for k in range(6):
        a = math.radians(k * 60)
        o += L(f"M{cx + math.cos(a)*8:.1f},{882 + math.sin(a)*8:.1f} L{cx + math.cos(a)*26:.1f},{882 + math.sin(a)*26:.1f}", OUT, 4)
    return layer(o)

def tape_reelL(): return _reel(470)
def tape_reelR(): return _reel(610)

def tape_rec():   # mode: blinkr
    return layer('<circle cx="275" cy="640" r="16" fill="#ff2a14" filter="url(#glow)"/>' + T(330, 650, "REC", 30, "#ff6a4a", "Anton"))

# =================================================================== l11 your dog, asleep at the foot of your bed
def bed():
    b = ['<rect width="1080" height="1920" fill="#10141e"/>']
    b.append(P("M600,260 L980,260 L980,760 L600,760 Z", "#1c2a44", 8))   # window
    b.append(f'<rect x="608" y="268" width="364" height="484" fill="#3a5a8a" opacity=".55"/>' + moon(830, 400, 50, "#e8f0ff"))
    b.append(L("M790,260 L790,760 M600,510 L980,510", "#0c1018", 10))
    b.append(f'<polygon points="{pts([(600, 760), (980, 760), (900, 1500), (300, 1500)])}" fill="#7aa0d8" opacity=".14" filter="url(#b24)"/>')
    # the bed from the foot end
    b.append(P("M180,700 C180,640 900,640 900,700 L900,920 L180,920 Z", "#3a2a22", 6))          # headboard
    b.append(P("M220,840 C220,800 860,800 860,840 L860,900 L220,900 Z", "#d8d0c4", 5))            # pillow
    b.append(P("M120,900 L960,900 L1000,1560 L80,1560 Z", "#2e3e66", 7))                         # blanket
    b.append(F("M860,900 L960,900 L1000,1560 L900,1560 Z", "#1e2a4a"))
    for k in range(5):
        b.append(L(f"M{180+k*170},940 C{170+k*170},1200 {200+k*170},1400 {150+k*180},1550", "#24325a", 4))
    b.append(P("M60,1540 L1020,1540 L1020,1640 L60,1640 Z", "#3a2a22", 6))                       # footboard
    # nightstand + clock
    b.append(P("M40,980 L270,980 L270,1420 L40,1420 Z", "#2a1e18", 6) + L("M40,1120 L270,1120", "#1a120e", 5) + P("M140,1060 L170,1060 L170,1080 L140,1080 Z", "#5a4030", 3))
    b.append(P("M85,895 L245,895 L245,980 L85,980 Z", "#141414", 5) + T(165, 958, "3:07", 52, "#ff2a1a", "Anton", extra='filter="url(#glow)"'))
    b.append(note(800, 980, "z z z", 56, "#d8e4ff", -6))
    return finish(b)

def bed_dog():   # mode: breathe2
    return layer(place(inked(sleeping_dog()), 520, 1060, 1.15))

# =================================================================== l12 scratching at the front door
def hallway():
    b = ['<rect width="1080" height="1920" fill="#07080c"/>']
    # corridor in perspective to the front door
    b.append('<polygon points="0,0 400,620 400,1200 0,1920" fill="#14161e"/>')
    b.append('<polygon points="1080,0 680,620 680,1200 1080,1920" fill="#101219"/>')
    b.append('<polygon points="0,1920 1080,1920 680,1200 400,1200" fill="#1a140e"/>')
    for k in range(1, 8):
        b.append(L(f"M{400 + k*40},1200 L{k*135},1920", "#0c0a08", 4))
    b.append(P("M440,660 L640,660 L640,1200 L440,1200 Z", "#2a1c12", 6))   # front door
    for y0 in (700, 960):
        b.append(P(f"M466,{y0} L614,{y0} L614,{y0+200} L466,{y0+200} Z", "#22160e", 4))
    b.append(f'<circle cx="618" cy="940" r="10" fill="#c9a04a" stroke="{OUT}" stroke-width="3"/>')
    b.append('<rect x="444" y="1188" width="192" height="10" fill="#ffd890" filter="url(#glow)"/>')     # porch light under the door
    b.append('<polygon points="444,1198 636,1198 760,1420 320,1420" fill="#ffd890" opacity=".14" filter="url(#b10)"/>')
    # bedroom door frame in the foreground, ajar
    b.append(P("M-40,-40 L250,-40 L230,1960 L-40,1960 Z", "#1c140e", 8))
    b.append(P("M830,-40 L1120,-40 L1120,1960 L850,1960 Z", "#1a120c", 8))
    b.append(note(300, 560, "scratch... scratch...", 50, "#f3e3b8", -6))
    b.append(note(780, 1060, "*whimper*", 46, "#f3e3b8", 5))
    return finish(b)

def hallway_paws():   # shadows of 'paws' in the light gap (mode: scratch)
    o = ""
    for x in (500, 572):
        o += f'<rect x="{x}" y="1186" width="26" height="14" rx="6" fill="#050302"/>'
        o += "".join(f'<rect x="{x+2+k*7}" y="1182" width="4" height="10" fill="#050302"/>' for k in range(3))
    return layer(o)

# =================================================================== l13 do not open it: the dark window
def window():
    b = ['<rect width="1080" height="1920" fill="#0a0c12"/>']
    b.append(P("M220,360 L860,360 L860,1180 L220,1180 Z", "#1a1410", 10))
    b.append('<rect x="240" y="380" width="600" height="780" fill="#0c1220"/>')
    b.append(f'<g clip-path="url(#win)"><defs><clipPath id="win"><rect x="240" y="380" width="600" height="780"/></clipPath></defs>'
             + pines(1160, "#05070c", 41, 200, 420, (60, 100), 200, 900) + '</g>')
    b.append(f'<g opacity=".22">{place(skull("dark", -4), 560, 800, 1.4, 540, 800)}</g>')
    b.append(L("M540,380 L540,1160 M240,770 L840,770", "#1a1410", 14))
    b.append(P("M200,1180 L880,1180 L880,1220 L200,1220 Z", "#2a1e16", 5))
    for k in range(6):   # half-open blinds
        b.append(P(f"M240,{380+k*26} L840,{380+k*26} L840,{394+k*26} L240,{394+k*26} Z", "#b8b0a0", 2))
    return finish(b)

def window_eyes():   # mode: snap
    return layer(amber_eyes(574, 788, 62, 9, 30))

# =================================================================== l14 climax: through the peephole
def climax():
    b = ['<rect width="1080" height="1920" fill="#1c120a"/>']
    r = random.Random(8)
    for k in range(7):   # door wood
        x = k * 160
        b.append(f'<rect x="{x}" y="0" width="158" height="1920" fill="#000" opacity="{r.uniform(0,.3):.2f}"/>' + L(f"M{x},0 L{x},1920", "#0e0804", 6))
    view = []
    view.append('<rect x="0" y="0" width="1080" height="1920" fill="#2a2016"/>')
    view.append('<circle cx="540" cy="300" r="300" fill="#ffd890" opacity=".4" filter="url(#b24)"/>')    # porch light
    for k in range(12):   # boards, bent by the fisheye
        view.append(L(f"M0,{1180+k*40} Q540,{1140+k*44} 1080,{1180+k*40}", "#1a120a", 5))
    body = P("M230,1500 C240,1260 360,1120 540,1100 C720,1120 840,1260 850,1500 Z", "#4e4236", 7)
    view.append(body)
    view.append(F("M640,1110 C760,1140 840,1260 850,1500 L760,1500 C760,1320 720,1180 640,1110 Z", "#342a20"))
    view.append(place(inked(skull("dark", -12)), 540, 820, 3.1, 540, 800))
    view.append(P("M380,1100 C440,1140 640,1140 700,1100 L704,1146 C640,1186 440,1186 376,1146 Z", "#b01c1c", 5))   # YOUR dog's collar
    view.append(f'<circle cx="560" cy="1188" r="34" fill="#e8c04a" stroke="{OUT}" stroke-width="4"/>' + T(560, 1200, "MAX", 26, "#3a2a10", "Anton"))
    b.append('<defs><clipPath id="peep"><circle cx="540" cy="860" r="430"/></clipPath>'
             '<radialGradient id="fish" cx=".5" cy=".5" r=".5"><stop offset=".72" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".85"/></radialGradient></defs>')
    b.append(f'<g clip-path="url(#peep)">{"".join(view)}<circle cx="540" cy="860" r="430" fill="url(#fish)"/></g>')
    b.append(f'<circle cx="540" cy="860" r="436" fill="none" stroke="#b8963a" stroke-width="16"/><circle cx="540" cy="860" r="452" fill="none" stroke="{OUT}" stroke-width="10"/>')
    return finish(b, .45)

def climax_eyes():
    o = []
    for sx in (-1, 1):   # skull sockets at local (540±27, 752), skull rotated -12 about (540,860), placed x3.1
        a = math.radians(-12)
        lx, ly = sx * 27, 752 - 860
        rx, ry = lx * math.cos(a) - ly * math.sin(a), lx * math.sin(a) + ly * math.cos(a)
        x, y = 540 + rx * 3.1, 820 + (ry + 60) * 3.1
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="70" fill="{AMB}" opacity=".45" filter="url(#b24)"/>')
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="22" fill="#ffc24a" filter="url(#glow)"/>')
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6" fill="#2a1404"/>')
    return layer('<defs><clipPath id="peep2"><circle cx="540" cy="860" r="430"/></clipPath></defs>'
                 f'<g clip-path="url(#peep2)">{"".join(o)}</g>')

NAMES = ["title", "woods", "woods_eyes", "motes", "fogfx", "mesa", "mesa_fig", "pelt", "pelt_eyes", "animals_bg", "an_coyote", "an_deer", "an_dog",
         "notebook", "notebook_light", "eyes_bg", "eyes_deer", "eyes_amber", "eyes2", "eyes2_glow", "joints", "joints_fig", "joints_grass",
         "tape", "tape_reelL", "tape_reelR", "tape_rec", "bed", "bed_dog", "hallway", "hallway_paws", "window", "window_eyes", "climax", "climax_eyes"]
if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for k in sys.argv[1:] or NAMES:
        open(f"art/{k}.svg", "w").write(globals()[k]())
        print("wrote", k)
