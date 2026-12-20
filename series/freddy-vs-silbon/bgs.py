# Extra locations for Pennywise vs El Silbón: storm drain, old barn, farmhouse porch (rasterised once to PNG).
import math
from lib import f, poly, blade

def _sky(d, top, h, moon=(800, 330)):
    a = d.a; R = d.R
    a(f'<linearGradient id="skyX{top}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#04061a"/><stop offset=".6" stop-color="#17205a"/><stop offset="1" stop-color="#4a3a86"/></linearGradient>')
    a(f'<rect y="{top}" width="1080" height="{h}" fill="url(#skyX{top})"/>')
    for _ in range(90):
        a(f'<circle cx="{f(R.uniform(0, 1080))}" cy="{f(top + R.uniform(0, h * .8))}" r="{R.choice([1, 1.3, 1.8])}" fill="#fff" opacity="{f(R.uniform(.3, .9))}"/>')
    if moon:
        a(f'<circle cx="{moon[0]}" cy="{moon[1]}" r="420" fill="url(#moonHalo)"/><circle cx="{moon[0]}" cy="{moon[1]}" r="110" fill="url(#moon)"/>')

def _planks(d, x0, x1, y0, y1, w, cols, seam='#07040a', knots=True, gaps=0):
    a = d.a; R = d.R; x = x0
    while x < x1:
        ww = w * R.uniform(.8, 1.2); c = R.choice(cols)
        a(f'<rect x="{f(x)}" y="{y0}" width="{f(ww)}" height="{y1 - y0}" fill="{c}"/>')
        for _ in range(3):   # grain
            gx = x + R.uniform(4, ww - 4)
            a(f'<path d="M{f(gx)},{y0} Q{f(gx + R.uniform(-6, 6))},{f((y0 + y1) / 2)} {f(gx + R.uniform(-4, 4))},{y1}" stroke="#000" stroke-width="1.5" opacity=".25" fill="none"/>')
        if knots and R.random() < .5:
            ky = R.uniform(y0 + 40, y1 - 40); a(f'<ellipse cx="{f(x + ww / 2)}" cy="{f(ky)}" rx="7" ry="11" fill="#000" opacity=".35"/>')
        a(f'<rect x="{f(x + ww - 3)}" y="{y0}" width="{3 + gaps}" height="{y1 - y0}" fill="{seam}"/>')
        x += ww + gaps

def bg_drain(d):
    """Storm-drain culvert under a country road: Pennywise's turf."""
    a = d.a; R = d.R
    _sky(d, 0, 700, (820, 300))
    # road embankment + guardrail
    a('<path d="M0,560 L1080,520 L1080,760 L0,800 Z" fill="#141a2c"/>')
    a('<path d="M0,560 L1080,520" stroke="#3a4668" stroke-width="6"/>')
    for x in range(30, 1080, 150):
        a(f'<rect x="{x}" y="{f(470 - x * 0.037)}" width="16" height="90" fill="#2a3048" stroke="#05060c" stroke-width="3"/>')
    a('<path d="M0,500 L1080,460 L1080,490 L0,530 Z" fill="#6a7698" stroke="#05060c" stroke-width="4"/><path d="M0,512 L1080,472" stroke="#9aa8cc" stroke-width="3" opacity=".6"/>')
    # concrete headwall
    a('<linearGradient id="conc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a5266"/><stop offset=".5" stop-color="#2c3242"/><stop offset="1" stop-color="#141822"/></linearGradient>')
    a('<rect x="0" y="700" width="1080" height="760" fill="url(#conc)" stroke="#05060c" stroke-width="4"/>')
    for i in range(7):   # pour lines
        y = 760 + i * 100; a(f'<path d="M0,{y} L1080,{y + R.uniform(-6, 6)}" stroke="#0c0e16" stroke-width="3" opacity=".5"/>')
    for _ in range(40):   # stains, drips, moss
        x = R.uniform(0, 1080); y = R.uniform(720, 1300); h = R.uniform(40, 240)
        a(f'<path d="M{f(x)},{f(y)} l{f(R.uniform(-4, 4))},{f(h)}" stroke="#0a0c08" stroke-width="{f(R.uniform(3, 12))}" opacity="{f(R.uniform(.15, .4))}" stroke-linecap="round"/>')
    for _ in range(26):
        x = R.uniform(0, 1080); y = R.uniform(1250, 1450)
        a(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(R.uniform(30, 90))}" ry="{f(R.uniform(10, 30))}" fill="#2a4a2a" opacity=".55"/>')
    for (x, y) in [(120, 820), (960, 900), (180, 1200), (900, 1260)]:   # cracks
        pts = [(x, y)]
        for _ in range(6): pts.append((pts[-1][0] + R.uniform(-30, 30), pts[-1][1] + R.uniform(10, 40)))
        a(f'<path d="M' + ' L'.join(f'{f(p[0])},{f(p[1])}' for p in pts) + '" stroke="#05060a" stroke-width="3" fill="none"/>')
    # big pipe mouth
    cx, cy, r = 540, 1080, 400
    a(f'<radialGradient id="pipeIn" cx=".5" cy=".55" r=".5"><stop offset="0" stop-color="#000"/><stop offset=".6" stop-color="#05070a"/><stop offset=".9" stop-color="#141a20"/><stop offset="1" stop-color="#262e36"/></radialGradient>')
    a(f'<circle cx="{cx}" cy="{cy}" r="{r + 60}" fill="#1c2230" stroke="#05060c" stroke-width="6"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="{r + 60}" fill="none" stroke="#6a7490" stroke-width="5" stroke-dasharray="40 30" opacity=".35"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#pipeIn)" stroke="#05060c" stroke-width="8"/>')
    for k in range(1, 6):   # ribs into the dark
        rr = r * (1 - k * 0.15); a(f'<circle cx="{cx}" cy="{cy + k * 12}" r="{f(rr)}" fill="none" stroke="#2a323c" stroke-width="{f(6 - k)}" opacity="{f(.5 - k * .07)}"/>')
    a(f'<ellipse cx="{cx}" cy="{cy + 40}" rx="90" ry="70" fill="#3a5a2a" opacity=".25" filter="url(#blur40)"/>')   # sickly glow deep inside
    # broken grate
    for i, x in enumerate(range(cx - 330, cx + 340, 66)):
        h = math.sqrt(max(0, r * r - (x - cx) ** 2)); top = cy - h; bot = cy + h
        if i in (3, 4, 5): bot = top + R.uniform(80, 160)   # bent open in the middle
        a(f'<path d="M{x},{f(top + 8)} L{x + (14 if i in (3, 4, 5) else 0)},{f(bot - 8)}" stroke="#05060a" stroke-width="16" stroke-linecap="round"/><path d="M{x},{f(top + 8)} L{x + (14 if i in (3, 4, 5) else 0)},{f(bot - 8)}" stroke="#5a3a22" stroke-width="9" stroke-linecap="round"/>')
    a(f'<path d="M{cx - r + 30},{cy - 140} L{cx + r - 30},{cy - 140}" stroke="#05060a" stroke-width="16"/><path d="M{cx - r + 30},{cy - 140} L{cx + r - 30},{cy - 140}" stroke="#6a4428" stroke-width="9"/>')
    # water channel out to the camera
    a('<linearGradient id="wat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1418"/><stop offset="1" stop-color="#1a2c36"/></linearGradient>')
    a('<rect x="0" y="1440" width="1080" height="480" fill="#0c1016"/>')
    a('<path d="M380,1440 L700,1440 L1000,1920 L80,1920 Z" fill="url(#wat)" stroke="#05060a" stroke-width="4"/>')
    for _ in range(30):
        y = R.uniform(1460, 1900); w = 20 + (y - 1440) * .25; x = 540 + R.uniform(-1, 1) * (160 + (y - 1440) * .6)
        a(f'<path d="M{f(x - w)},{f(y)} L{f(x + w)},{f(y)}" stroke="#8aa0c8" stroke-width="{f(1 + (y - 1440) / 200)}" opacity="{f(R.uniform(.15, .45))}"/>')
    a('<ellipse cx="820" cy="1700" rx="120" ry="20" fill="#c0c8ff" opacity=".14" filter="url(#blur8)"/>')   # moon in the water
    # muddy banks + weeds
    for side in (0, 1):
        pts = [(0, 1440), (380, 1440), (80, 1920), (0, 1920)] if side == 0 else [(700, 1440), (1080, 1440), (1080, 1920), (1000, 1920)]
        a(f'<path d="{poly(pts)}" fill="#141812" stroke="#05060a" stroke-width="3"/>')
    for (x0, x1) in ((-20, 300), (780, 1100)):
        for _ in range(60):
            x = R.uniform(x0, x1); y = R.uniform(1400, 1500); h = R.uniform(40, 170)
            a(f'<path d="M{f(x - 4)},{f(y)} Q{f(x + h * .1)},{f(y - h * .6)} {f(x + R.uniform(-30, 30))},{f(y - h)} Q{f(x + 3)},{f(y - h * .5)} {f(x + 4)},{f(y)} Z" fill="{R.choice(["#0e1a14", "#14241a", "#0a120e"])}"/>')
    # litter: an old paper boat in the water (a nod, not a copy)
    a('<path d="M700,1760 L790,1760 L770,1785 L715,1785 Z" fill="#c8c0a8" stroke="#05060a" stroke-width="3"/><path d="M745,1700 L760,1760 L725,1760 Z" fill="#e0d8c0" stroke="#05060a" stroke-width="3"/>')

def bg_barn(d):
    """Inside an old barn: moonlight through the slats, open door onto the plains."""
    a = d.a; R = d.R
    a('<rect width="1080" height="1920" fill="#0a0810"/>')
    # back wall planks
    _planks(d, -20, 1100, 380, 1460, 64, ['#2a1c18', '#24181a', '#301e18', '#1e1418'], gaps=0)
    # open door (right) onto the moonlit plains
    a('<clipPath id="doorC"><rect x="640" y="760" width="360" height="700"/></clipPath>')
    a('<g clip-path="url(#doorC)">')
    a('<rect x="640" y="760" width="360" height="700" fill="#1a2260"/><rect x="640" y="1200" width="360" height="260" fill="#16303a"/>')
    a('<circle cx="860" cy="900" r="300" fill="url(#moonHalo)"/><circle cx="860" cy="900" r="70" fill="url(#moon)"/>')
    a('<path d="M640,1210 Q760,1185 880,1205 T1000,1195 L1000,1220 L640,1220 Z" fill="#141440"/>')
    for x in (690, 950): a(f'<path d="M{x},1210 L{x},{1120}" stroke="#0c0c30" stroke-width="6"/>')
    a('</g>')
    a('<rect x="632" y="752" width="376" height="716" fill="none" stroke="#05030a" stroke-width="16"/>')
    a('<path d="M640,760 L1000,1460 M1000,760 L640,1460" stroke="#05030a" stroke-width="0"/>')
    # swung door leaf
    a('<path d="M1000,760 L1080,700 L1080,1520 L1000,1460 Z" fill="#20140f" stroke="#05030a" stroke-width="5"/>')
    # rafters + loft beam
    a('<path d="M0,380 L1080,380 L1080,430 L0,430 Z" fill="#160e0c" stroke="#05030a" stroke-width="5"/>')
    for x in (60, 360, 600, 1050):
        a(f'<path d="M{x - 26},0 L{x + 26},0 L{x + 26},1460 L{x - 26},1460 Z" fill="#1c120e" stroke="#05030a" stroke-width="5"/>')
        a(f'<path d="M{x - 18},0 L{x - 18},1460" stroke="#3a2618" stroke-width="4" opacity=".6"/>')
    a('<path d="M0,0 L1080,0 L1080,380 L0,380 Z" fill="#0c080c"/>')
    for x in range(-200, 1200, 180):
        a(f'<path d="M{x},380 L{x + 260},0" stroke="#160e0c" stroke-width="30"/><path d="M{x},380 L{x + 260},0" stroke="#05030a" stroke-width="4" opacity=".7"/>')
    a('<path d="M0,160 L1080,160" stroke="#1e140e" stroke-width="44"/><path d="M0,140 L1080,140" stroke="#05030a" stroke-width="4"/>')
    # hanging rope + chain + lantern (unlit)
    a('<path d="M200,160 Q205,420 196,640" stroke="#6a5030" stroke-width="7" fill="none"/><path d="M178,640 q18,30 36,0" stroke="#6a5030" stroke-width="7" fill="none"/>')
    for i in range(14): a(f'<ellipse cx="520" cy="{180 + i * 22}" rx="6" ry="11" fill="none" stroke="#4a4e58" stroke-width="4"/>')
    a('<path d="M500,488 L540,488 L548,540 L492,540 Z" fill="#2a2e38" stroke="#05030a" stroke-width="4"/>')
    # moon shafts through the slats
    for (x, w) in [(150, 40), (420, 26), (600, 60), (880, 34)]:
        a(f'<path d="M{x},380 L{x + w},380 L{x + w + 520},1920 L{x + 380},1920 Z" fill="#9ab4ff" opacity=".07"/>')
        a(f'<rect x="{x}" y="380" width="{w}" height="6" fill="#c8d4ff" opacity=".6"/>')
    # floor (dirt + straw)
    a('<linearGradient id="barnF" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2018"/><stop offset="1" stop-color="#0c0806"/></linearGradient>')
    a('<rect x="0" y="1460" width="1080" height="460" fill="url(#barnF)"/>')
    a('<path d="M640,1460 L1000,1460 L1300,1920 L420,1920 Z" fill="#9ab4ff" opacity=".1"/>')   # door light on the floor
    for _ in range(420):
        y = R.uniform(1470, 1920); x = R.uniform(-20, 1100); L = 6 + (y - 1460) * .05; ang = R.uniform(-.6, .6)
        a(f'<path d="M{f(x)},{f(y)} l{f(math.cos(ang) * L)},{f(math.sin(ang) * L * .4)}" stroke="{R.choice(["#8a7038", "#6a5428", "#4a3a1c"])}" stroke-width="{f(1 + (y - 1460) / 220)}" opacity=".7"/>')
    # hay bales (left)
    def bale(x, y, w, h):
        a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#6a5224" stroke="#05030a" stroke-width="5"/>')
        a(f'<rect x="{x}" y="{y}" width="{w}" height="{h * .3}" rx="8" fill="#8a6c30" opacity=".6"/>')
        for k in (0.3, 0.7): a(f'<path d="M{f(x + w * k)},{y} L{f(x + w * k)},{y + h}" stroke="#2a1c0c" stroke-width="5"/>')
        for _ in range(int(w / 6)):
            sx = R.uniform(x, x + w); sy = R.uniform(y, y + h)
            a(f'<path d="M{f(sx)},{f(sy)} l{f(R.uniform(-10, 10))},{f(R.uniform(-6, 6))}" stroke="#a88a44" stroke-width="2" opacity=".6"/>')
    bale(-40, 1290, 300, 180); bale(40, 1130, 260, 170); bale(230, 1330, 220, 140)
    # cobwebs in the corners
    for (cx, cy, s) in [(0, 430, 1), (1080, 430, -1)]:
        for k in range(5):
            ang = math.pi / 2 * k / 4
            a(f'<path d="M{cx},{cy} L{f(cx + s * math.cos(ang) * 220)},{f(cy + math.sin(ang) * 220)}" stroke="#c8ccd8" stroke-width="1.5" opacity=".35"/>')
        for rr in (60, 110, 160, 210):
            pts = [(cx + s * math.cos(math.pi / 2 * k / 4) * rr, cy + math.sin(math.pi / 2 * k / 4) * rr) for k in range(5)]
            a(f'<path d="M' + ' Q'.join([f'{f(pts[0][0])},{f(pts[0][1])}'] + [f'{f((pts[k - 1][0] + pts[k][0]) / 2 + s * 0)},{f((pts[k - 1][1] + pts[k][1]) / 2 - 6)} {f(pts[k][0])},{f(pts[k][1])}' for k in range(1, 5)]) + '" stroke="#c8ccd8" stroke-width="1.5" fill="none" opacity=".3"/>')
    a('<rect width="1080" height="1920" fill="#000" opacity=".12"/>')

def bg_porch(d):
    """Farmhouse porch at night: warm window and lantern on the left, the dark plains on the right."""
    a = d.a; R = d.R
    _sky(d, 0, 1200, (900, 420))
    a('<path d="M0,1180 Q300,1160 600,1175 T1080,1170 L1080,1200 L0,1200 Z" fill="#14143c"/>')
    a('<rect x="0" y="1190" width="1080" height="730" fill="#0e2228"/>')
    for (x, h) in [(700, 140), (1000, 190), (860, 110)]:
        a(f'<path d="M{x},1185 l-5,-{h} l10,0 z" fill="#10103a"/>')
    # house wall (left 60%)
    a('<rect x="-20" y="380" width="640" height="1120" fill="#2a2430" stroke="#05040a" stroke-width="6"/>')
    for y in range(400, 1500, 34):
        a(f'<path d="M-20,{y} L620,{y + 4}" stroke="#14101a" stroke-width="5"/><path d="M-20,{y + 6} L620,{y + 10}" stroke="#4a4050" stroke-width="2" opacity=".5"/>')
    a('<path d="M-40,380 L360,120 L680,380 Z" fill="#1a141c" stroke="#05040a" stroke-width="8"/>')
    for k in range(8): a(f'<path d="M{f(-40 + k * 50)},{f(380 - k * 32.5)} L{f(680 - k * 40)},{f(380 - k * 32.5)}" stroke="#0a080c" stroke-width="3" opacity=".6"/>')
    # warm window with curtains
    a('<rect x="140" y="720" width="260" height="320" fill="#ffb84a" stroke="#05040a" stroke-width="10"/>')
    a('<circle cx="270" cy="880" r="420" fill="url(#warm)" opacity=".55"/>')
    a('<path d="M150,730 Q200,880 170,1030 L150,1030 Z M390,730 Q340,880 370,1030 L390,1030 Z" fill="#8a2a1a" stroke="#05040a" stroke-width="4"/>')
    a('<path d="M270,720 L270,1040 M140,880 L400,880" stroke="#3a2010" stroke-width="10"/>')
    a('<path d="M200,930 q20,-50 50,-10 l0,90 l-60,0 z" fill="#3a2010" opacity=".7"/>')   # someone inside
    # porch roof + posts + rail + floor
    a('<path d="M-20,560 L700,560 L760,620 L-20,620 Z" fill="#1c1620" stroke="#05040a" stroke-width="6"/>')
    for x in (40, 620):
        a(f'<rect x="{x}" y="620" width="34" height="880" fill="#3a3038" stroke="#05040a" stroke-width="5"/>')
    a('<rect x="-20" y="1500" width="700" height="60" fill="#3a2e2a" stroke="#05040a" stroke-width="6"/>')
    a('<path d="M-20,1300 L654,1300" stroke="#05040a" stroke-width="22"/><path d="M-20,1300 L654,1300" stroke="#4a3c40" stroke-width="14"/>')
    for x in range(10, 640, 46): a(f'<rect x="{x}" y="1300" width="14" height="200" fill="#3a3038" stroke="#05040a" stroke-width="3"/>')
    for i, y in enumerate((1560, 1620, 1680)):   # steps
        a(f'<rect x="{-20}" y="{y}" width="{700 + i * 40}" height="60" fill="#2a221e" stroke="#05040a" stroke-width="5"/>')
    # lantern on the post
    a('<path d="M600,700 L620,700" stroke="#05040a" stroke-width="6"/><path d="M584,700 L616,700 L622,780 L578,780 Z" fill="#ffcf6a" stroke="#05040a" stroke-width="5"/>')
    a('<circle cx="600" cy="740" r="320" fill="url(#warm)" opacity=".6"/>')
    # rocking chair
    a('<path d="M380,1300 L400,1150 M480,1300 L470,1150 M390,1200 L480,1200 M400,1150 L470,1150" stroke="#05040a" stroke-width="12" fill="none"/>')
    a('<path d="M380,1300 L400,1150 M480,1300 L470,1150 M390,1200 L480,1200 M400,1150 L470,1150" stroke="#4a3426" stroke-width="6" fill="none"/>')
    # yard: grass + a path of moonlight
    for j, y in enumerate(range(1200, 1920, 30)):
        k = (y - 1200) / 720
        for _ in range(int(30 + 30 * k)):
            x = R.uniform(560, 1100) if y < 1700 else R.uniform(-20, 1100)
            h = 8 + 60 * k * k + R.uniform(0, 10)
            a(f'<path d="M{f(x - 3 - 4 * k)},{y} Q{f(x + h * .1)},{f(y - h * .6)} {f(x + R.uniform(-.2, .2) * h)},{f(y - h)} Q{f(x + 2)},{f(y - h * .5)} {f(x + 3 + 4 * k)},{y} Z" fill="{["#163434", "#122c2c", "#0e2424", "#0b1c1e"][min(3, int(k * 4))]}"/>')
    a('<ellipse cx="860" cy="1260" rx="300" ry="30" fill="#9ab0e0" opacity=".14" filter="url(#blur8)"/>')
    # dog bowl + chewed rope by the steps
    a('<ellipse cx="760" cy="1830" rx="60" ry="18" fill="#7a1a1a" stroke="#05040a" stroke-width="5"/><ellipse cx="760" cy="1824" rx="44" ry="10" fill="#2a0a0a"/>')
