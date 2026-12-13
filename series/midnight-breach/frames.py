# Midnight Breach test frames: wheel (0-3 s), choice (20-40 s), ending (40-50 s).
import math, sys
from lib import *
from characters import jack, constable as cst

# ============================================================== 1. THE BREACH WHEEL
def wheel():
    d = Doc(13); a = d.a; R = d.R
    # bulkhead wall: steel panels, rivets, hazard stripes
    a('<rect width="1080" height="1920" fill="#0a0b10"/>')
    for i, x in enumerate(range(-40, 1080, 180)):
        a(f'<rect x="{x}" y="0" width="176" height="1920" fill="url(#steel)" stroke="#040406" stroke-width="5"/>')
        a(f'<rect x="{x+6}" y="0" width="5" height="1920" fill="#fff" opacity=".05"/>')
        for y in range(40, 1920, 120): a(f'<circle cx="{x+18}" cy="{y}" r="6" fill="#4a5262" stroke="#040406" stroke-width="2.5"/><circle cx="{x+158}" cy="{y}" r="6" fill="#4a5262" stroke="#040406" stroke-width="2.5"/>')
        for _ in range(3): a(f'<rect x="{f(x + R.uniform(20,150))}" y="{f(R.uniform(0,1900))}" width="{f(R.uniform(3,10))}" height="{f(R.uniform(80,260))}" fill="#000" opacity=".3" filter="url(#blur8)"/>')
    a('<rect x="0" y="0" width="1080" height="1920" filter="url(#grime)" opacity=".7"/>')
    # rotating red beacon beams
    for cx, ang in ((90, 25), (990, 155)):
        a(f'<g transform="translate({cx},330) rotate({ang})"><path d="M0,0 L1400,-260 L1400,260 Z" fill="url(#beacon)" filter="url(#blur20)"/></g>')
    # wheel
    CX, CY, RO = 540, 905, 440
    a(f'<circle cx="{CX}" cy="{CY+30}" r="{RO+30}" fill="#000" opacity=".8" filter="url(#blur40)"/>')
    a(f'<circle cx="{CX}" cy="{CY}" r="{RO+40}" fill="#ff1a1a" opacity=".22" filter="url(#blur40)"/>')
    a(f'<circle cx="{CX}" cy="{CY}" r="{RO}" fill="url(#rim)" stroke="#040406" stroke-width="6"/>')
    a(f'<circle cx="{CX}" cy="{CY}" r="{RO-34}" fill="#0b0c11" stroke="#040406" stroke-width="5"/>')
    for k in range(40):   # rim bulbs
        t = k / 40 * 2 * math.pi; x, y = CX + math.cos(t) * (RO - 17), CY + math.sin(t) * (RO - 17); on = k % 2 == 0
        a(f'<circle cx="{f(x)}" cy="{f(y)}" r="9" fill="{"#ff4a3a" if on else "#4a1010"}" stroke="#040406" stroke-width="3"/>')
        if on: a(f'<circle cx="{f(x)}" cy="{f(y)}" r="16" fill="#ff3020" opacity=".35" filter="url(#soft)"/>')
    N = 20; R1, R0 = RO - 38, 196
    for k in range(N):
        n = (13 + k - 1) % N + 1   # cell 13 sits at the top
        t0 = -math.pi/2 + (k - 0.5) * 2*math.pi/N; t1 = t0 + 2*math.pi/N
        p = lambda r, t: f'{f(CX + math.cos(t)*r)},{f(CY + math.sin(t)*r)}'
        hot = n == 13
        fill = 'url(#segHot)' if hot else ('#1c1f28' if k % 2 else '#262a35')
        a(f'<path d="M{p(R0,t0)} L{p(R1,t0)} A{R1},{R1} 0 0 1 {p(R1,t1)} L{p(R0,t1)} A{R0},{R0} 0 0 0 {p(R0,t0)} Z" fill="{fill}" stroke="#040406" stroke-width="4"/>')
        tm = (t0 + t1) / 2; rr = (R0 + R1) / 2 + 30; tx, ty = CX + math.cos(tm)*rr, CY + math.sin(tm)*rr
        rot = math.degrees(tm) + 90
        if 90 < rot % 360 < 270: rot += 180
        col = '#ffffff' if hot else '#8a93a6'
        a(f'<text x="{f(tx)}" y="{f(ty)}" transform="rotate({f(rot)} {f(tx)} {f(ty)})" text-anchor="middle" dominant-baseline="middle" font-family="Anton" font-size="{70 if hot else 50}" fill="{col}" stroke="#000" stroke-width="{8 if hot else 0}" paint-order="stroke">{n:02d}</text>')
        # little cell-door glyph under each number
        gx, gy = CX + math.cos(tm)*(R0 + 46), CY + math.sin(tm)*(R0 + 46)
        a(f'<g transform="rotate({f(rot)} {f(gx)} {f(gy)})"><rect x="{f(gx-11)}" y="{f(gy-14)}" width="22" height="28" rx="3" fill="none" stroke="{"#ffd0c8" if hot else "#4a5262"}" stroke-width="3"/>' +
          ''.join(f'<path d="M{f(gx-5+j*5)},{f(gy-14)} L{f(gx-5+j*5)},{f(gy+14)}" stroke="{"#ffd0c8" if hot else "#4a5262"}" stroke-width="2"/>' for j in range(3)) + '</g>')
    # motion streaks: the wheel is still slowing
    for k in range(7):
        r = R0 + 30 + k * 26; t0 = math.radians(-40 + k * 9); t1 = t0 + math.radians(70 + k * 6)
        a(f'<path d="M{f(CX+math.cos(t0)*r)},{f(CY+math.sin(t0)*r)} A{r},{r} 0 0 1 {f(CX+math.cos(t1)*r)},{f(CY+math.sin(t1)*r)}" stroke="#ffffff" stroke-opacity=".07" stroke-width="10" fill="none" stroke-linecap="round"/>')
    # hot segment glow on top
    t0 = -math.pi/2 - math.pi/N; t1 = -math.pi/2 + math.pi/N
    a(f'<path d="M{f(CX+math.cos(t0)*R0)},{f(CY+math.sin(t0)*R0)} L{f(CX+math.cos(t0)*R1)},{f(CY+math.sin(t0)*R1)} A{R1},{R1} 0 0 1 {f(CX+math.cos(t1)*R1)},{f(CY+math.sin(t1)*R1)} L{f(CX+math.cos(t1)*R0)},{f(CY+math.sin(t1)*R0)} Z" fill="none" stroke="#ffb0a0" stroke-width="6" filter="url(#glowR)"/>')
    # hub: a porthole with Jack behind thick glass
    a(f'<circle cx="{CX}" cy="{CY}" r="{R0}" fill="url(#rim)" stroke="#040406" stroke-width="5"/>')
    for k in range(12):
        t = k / 12 * 2*math.pi; a(f'<circle cx="{f(CX+math.cos(t)*(R0-16))}" cy="{f(CY+math.sin(t)*(R0-16))}" r="7" fill="#5a6070" stroke="#040406" stroke-width="3"/>')
    a(f'<clipPath id="port"><circle cx="{CX}" cy="{CY}" r="{R0-32}"/></clipPath><g clip-path="url(#port)">')
    a(f'<rect x="{CX-200}" y="{CY-200}" width="400" height="400" fill="#140608"/><circle cx="{CX}" cy="{CY}" r="170" fill="#ff2a20" opacity=".25" filter="url(#blur20)"/>')
    jack.head(d, CX, CY + 34, 0.74)
    a(f'<rect x="{CX-200}" y="{CY-200}" width="400" height="400" fill="#ff1020" opacity=".12"/>')
    a('</g>')
    a(f'<circle cx="{CX}" cy="{CY}" r="{R0-32}" fill="url(#glass)" stroke="#040406" stroke-width="6"/>')
    a(f'<path d="M{CX-120},{CY-90} A150,150 0 0 1 {CX+20},{CY-150}" stroke="#fff" stroke-opacity=".35" stroke-width="8" fill="none" stroke-linecap="round"/>')
    for k in range(3):   # cracks in the glass
        t = math.radians(20 + k * 37); x0, y0 = CX + 40, CY + 60
        a(f'<path d="M{x0},{y0} l{f(math.cos(t)*60)},{f(math.sin(t)*60)} l{f(math.cos(t+0.4)*50)},{f(math.sin(t+0.4)*50)}" stroke="#fff" stroke-opacity=".5" stroke-width="2" fill="none"/>')
    # pointer
    py = CY - RO - 6
    a(f'<path d="M{CX-58},{py-66} L{CX+58},{py-66} L{CX},{py+64} Z" fill="#ff2a2a" stroke="#040406" stroke-width="6" filter="url(#glowR)"/>')
    a(f'<path d="M{CX-30},{py-50} L{CX-4},{py-50} L{CX-8},{py+20} Z" fill="#fff" opacity=".35"/>')
    a(f'<rect x="{CX-80}" y="{py-96}" width="160" height="36" rx="8" fill="#2a2e38" stroke="#040406" stroke-width="5"/><circle cx="{CX}" cy="{py-78}" r="10" fill="#5a6070" stroke="#040406" stroke-width="3"/>')
    # header
    a('<rect x="0" y="0" width="1080" height="330" fill="#000" opacity=".55"/>')
    a('<text x="540" y="176" text-anchor="middle" font-family="Anton" font-size="138" stroke="#000" stroke-width="18" paint-order="stroke" letter-spacing="3"><tspan fill="#fff">MIDNIGHT </tspan><tspan fill="#ff2a2a">BREACH</tspan></text>')
    a('<rect x="250" y="206" width="580" height="64" rx="6" fill="#ff2a2a" stroke="#000" stroke-width="5"/><text x="540" y="256" text-anchor="middle" font-family="Anton" font-size="46" fill="#0a0000" letter-spacing="8">SURVIVAL PROTOCOL</text>')
    for x in (90, 990):   # alarm lamps
        a(f'<circle cx="{x}" cy="330" r="150" fill="url(#alarm)"/><path d="M{x-30},330 a30,30 0 0 1 60,0 Z" fill="#ff3b30" stroke="#040406" stroke-width="4"/><rect x="{x-36}" y="330" width="72" height="14" rx="3" fill="#2a2e38" stroke="#040406" stroke-width="3"/>')
    # stamp, caption, HUD
    stamp(d, 560, 1470, 'ESCAPED', 132, -9, w=590, h=178)
    caption(d, 'CELL 13', 1720, 170, words_red=('13',))
    a('<g font-family="Anton"><circle cx="300" cy="1826" r="11" fill="#ff2a2a" filter="url(#glowR)"/><text x="324" y="1838" font-size="34" fill="#c9cfdb" letter-spacing="5">BREACH DETECTED · 00:00:03</text></g>')
    grade(d, red=True)
    return d.save('f_wheel')

# ============================================================== 2. THE CHOICE (A: alley / B: door)
# ============================================================== 2. ACTION: the Constable's lantern drives Jack back
def action():
    d = Doc(21); a = d.a; R = d.R
    a('<rect width="1080" height="1920" fill="url(#sky)"/>')
    for _ in range(90): a(f'<circle cx="{f(R.uniform(0,1080))}" cy="{f(R.uniform(0,900))}" r="{f(R.uniform(.8,2.2))}" fill="#fff" opacity="{f(R.uniform(.15,.6))}"/>')
    a('<circle cx="330" cy="330" r="420" fill="url(#moonHalo)"/><circle cx="330" cy="330" r="190" fill="url(#moon)" stroke="#040406" stroke-width="3"/>')
    for cx, cy, r in ((-60, -40, 34), (40, 50, 24), (70, -70, 16), (-30, 80, 18), (-90, 30, 12)): a(f'<circle cx="{330+cx}" cy="{330+cy}" r="{r}" fill="#a9a594" opacity=".4"/>')
    a('<path d="M0,420 C200,400 400,440 1080,380 L1080,470 C600,500 300,470 0,500 Z" fill="#3a4466" opacity=".35" filter="url(#blur20)"/>')   # cloud band over the moon
    # distant rooftops, chimneys and lit windows
    sky = 'M0,1000 L0,930 L90,930 L90,880 L130,880 L130,930 L250,900 L330,930 L330,860 L360,860 L360,930 L480,890 L560,920 L560,840 L590,840 L590,900 L700,880 L760,910 L760,850 L800,850 L800,900 L900,870 L1080,900 L1080,1000 Z'
    a(f'<path d="{sky}" fill="#0d1120" stroke="#040406" stroke-width="3"/>')
    for k in range(14): a(f'<rect x="{40 + k*74}" y="{930 + (k%3)*18}" width="12" height="18" fill="#ffc86a" opacity="{.25 + (k%4)*.18:.2f}"/>')
    a('<rect x="0" y="880" width="1080" height="160" fill="#9aa8c8" opacity=".12" filter="url(#blur40)"/>')
    # near building on the right (the street the Constable stands in)
    a('<path d="M640,760 L1080,700 L1080,1560 L640,1560 Z" fill="#17131a" stroke="#040406" stroke-width="5"/>')
    for y in range(780, 1560, 26): a(f'<path d="M640,{y} L1080,{y - 40 + (y-780)*0.05:.0f}" stroke="#0a080c" stroke-width="3" opacity=".7"/>')
    a('<rect x="640" y="700" width="440" height="860" filter="url(#grime)" opacity=".8"/>')
    for wx, wy in ((700, 860), (900, 830), (700, 1130), (900, 1110)):
        a(f'<rect x="{wx}" y="{wy}" width="120" height="190" fill="#06070c" stroke="#2a2228" stroke-width="8"/><path d="M{wx+60},{wy} L{wx+60},{wy+190} M{wx},{wy+95} L{wx+120},{wy+95}" stroke="#2a2228" stroke-width="5"/>')
    # near rooftop on the left: where Jack leapt from (slate roof, chimney stack)
    a('<path d="M0,560 L250,680 L250,1560 L0,1560 Z" fill="#100e14" stroke="#040406" stroke-width="5"/>')
    a('<path d="M0,520 L290,660 L290,690 L0,560 Z" fill="#1c2030" stroke="#040406" stroke-width="5"/>')
    for k in range(9): a(f'<path d="M{k*32},{535 + k*15} L{k*32 + 6},{572 + k*15}" stroke="#040406" stroke-width="3"/>')
    a('<path d="M60,400 L150,400 L150,560 L60,520 Z" fill="#2a1d1c" stroke="#040406" stroke-width="5"/>')
    for k in range(3): a(f'<rect x="{70 + k*26}" y="360" width="18" height="44" fill="#3a2a26" stroke="#040406" stroke-width="3"/>')
    for k in range(5): a(f'<path d="M60,{420 + k*24} L150,{420 + k*24}" stroke="#0a0606" stroke-width="2"/>')
    a('<path d="M120,360 C100,300 160,260 130,200" stroke="#9aa8c8" stroke-opacity=".18" stroke-width="18" fill="none" filter="url(#blur8)"/>')   # chimney smoke
    # street
    a('<path d="M0,1560 L1080,1560 L1080,1920 L0,1920 Z" fill="#14161e"/>')
    for j in range(10):
        y = 1570 + j * j * 4 + j * 8; h = 10 + j * 3
        for i in range(10 + j % 2):
            x = (i + (0.5 if j % 2 else 0)) * 1080 / 10 + R.uniform(-8, 8)
            a(f'<ellipse cx="{f(x)}" cy="{y}" rx="{f(40 + j*3)}" ry="{f(h*0.55)}" fill="#22252f" stroke="#08090d" stroke-width="3"/>')
    for _ in range(14): a(f'<ellipse cx="{f(R.uniform(0,1080))}" cy="{f(R.uniform(1380,1640))}" rx="{f(R.uniform(120,300))}" ry="{f(R.uniform(16,34))}" fill="#9aa8c8" opacity=".08" filter="url(#blur8)"/>')
    # Constable + lantern geometry (lantern ring in page space)
    CX, CY, CS = 800, 1450, 0.98
    LX, LY = CX + CS * (-320), CY + CS * (-702)
    ex, ey = LX - 40 * CS, LY + 116 * CS   # the lens
    # light: rays fanning up-left at Jack, big warm bloom, pool on the street
    a(f'<path d="M{f(ex)},{f(ey-20)} L-200,-60 L560,-160 Z" fill="url(#ray)" opacity=".75" filter="url(#blur20)"/>')
    for x2, y2, x3, y3, op in ((-140, 40, 180, -60, .7), (-160, 330, 60, 150, .55), (330, -40, 470, -60, .45)):
        a(f'<path d="M{f(ex)},{f(ey)} L{x2},{y2} L{x3},{y3} Z" fill="url(#ray)" opacity="{op}" filter="url(#blur8)"/>')
    a(f'<circle cx="{f(ex)}" cy="{f(ey)}" r="640" fill="url(#lanternGlow)"/>')
    a(f'<ellipse cx="{f(ex + 120)}" cy="1640" rx="420" ry="70" fill="#ffb860" opacity=".22" filter="url(#blur20)"/>')
    # the dark Jack is being pushed back into (top-left corner)
    a('<path d="M0,0 L620,0 L0,900 Z" fill="#000" opacity=".35" filter="url(#blur40)"/>')
    # Jack: diving off the roof, claws out, blasted by the light; blue fire torn backwards
    for k in range(6):
        a(f'<path d="M{330 - k*10},{352 + k*6} C{250 - k*24},{300 - k*10} {180 - k*30},{300 + k*8} {90 - k*20},{240 + k*16}" stroke="#6fd0ff" stroke-opacity="{.45 - k*.05:.2f}" stroke-width="{14 - k*1.5:.1f}" fill="none" stroke-linecap="round" filter="url(#soft)"/>')
    jack.dive(d, 320, 500, 1.08, rot=24)
    for k in range(8):   # light-pressure streaks across his body
        x0 = 380 + R.uniform(-160, 160); y0 = 520 + R.uniform(-160, 160)
        a(f'<path d="M{f(x0)},{f(y0)} l{f(-70 - R.uniform(0,60))},{f(-60 - R.uniform(0,40))}" stroke="#ffe2a0" stroke-opacity=".35" stroke-width="3" stroke-linecap="round"/>')
    cst.constable(d, CX, CY, CS)
    cst.lantern(d, LX, LY, CS, glow=False)
    a(f'<circle cx="{f(ex)}" cy="{f(ey)}" r="70" fill="#fff4d0" opacity=".55" filter="url(#blur20)"/>')
    # HUD + caption
    a('<g font-family="Anton"><circle cx="70" cy="96" r="12" fill="#ff2a2a" filter="url(#glowR)"/><text x="96" y="109" font-size="38" fill="#c9cfdb" letter-spacing="5">CELL 13 · ESCAPED</text></g>')
    caption(d, 'RAISE THE LANTERN', 1800, 124, words_red=('LANTERN',))
    grade(d)
    return d.save('f_action')

# ============================================================== 3. FINALE (2 s, loops into the wheel)
def finale():
    d = Doc(40); a = d.a
    a('<rect width="1080" height="1920" fill="#000"/>')
    # the faint wheel rim in the dark, so the loop back to frame 1 feels seamless
    for k in range(40):
        t = k / 40 * 2 * math.pi; x, y = 540 + math.cos(t) * 423, 905 + math.sin(t) * 423
        a(f'<circle cx="{f(x)}" cy="{f(y)}" r="8" fill="#ff3020" opacity="{.10 if k % 2 else .04}"/>')
    a('<circle cx="540" cy="905" r="440" fill="none" stroke="#1a1c22" stroke-width="5" opacity=".5"/>')
    # snap lines: the eyes have just flicked open
    for sd in (-1, 1):
        for k in range(3): a(f'<path d="M{540 + sd*(250 + k*40)},{860 + (k-1)*36} l{sd*(120 - k*20)},0" stroke="#ff4a30" stroke-width="{6 - k*1.5}" stroke-linecap="round" opacity=".55"/>')
    jack.eyes(d, 540, 860, 1.45)
    a('<g opacity=".16">' + ''.join(f'<path d="M{f(400 + i*24)},{f(1010 + 18*math.sin(math.pi*i/11))} l12,0 l-6,{f(16 + 10*math.sin(math.pi*i/11))} Z" fill="#efe9d6"/>' for i in range(12)) + '</g>')
    # BREACH CONTAINED seal
    a('<g transform="translate(540,1380) rotate(-10)" filter="url(#stampDistress)" font-family="Anton" fill="#ff2a2a">')
    a('<circle r="262" fill="none" stroke="#ff2a2a" stroke-width="16"/><circle r="236" fill="none" stroke="#ff2a2a" stroke-width="5"/><circle r="156" fill="none" stroke="#ff2a2a" stroke-width="5"/>')
    a('<path id="sTop" d="M-184,0 A184,184 0 0 1 184,0" fill="none"/><path id="sBot" d="M-214,0 A214,214 0 0 0 214,0" fill="none"/>')
    a('<text font-size="48" letter-spacing="7"><textPath href="#sTop" startOffset="50%" text-anchor="middle">SURVIVAL PROTOCOL</textPath></text>')
    a('<text font-size="42" letter-spacing="7"><textPath href="#sBot" startOffset="50%" text-anchor="middle">CELL 13 · LONDON 1837</textPath></text>')
    for sd in (-1, 1): a(f'<path d="M{sd*196},-14 l6,12 l13,1 l-10,9 l3,13 l-12,-7 l-12,7 l3,-13 l-10,-9 l13,-1 Z" transform="translate({sd*2},2)"/>')
    a('<text y="-60" text-anchor="middle" font-size="70" letter-spacing="8">BREACH</text>')
    a('<rect x="-300" y="-44" width="600" height="124" fill="#ff2a2a"/><text y="58" text-anchor="middle" font-size="112" fill="#000" letter-spacing="6">CONTAINED</text>')
    a('<text y="136" text-anchor="middle" font-size="40" letter-spacing="6">★ ★ ★</text>')
    a('</g>')
    grade(d, red=True)
    return d.save('f_finale')

for fn in sys.argv[1:] or ['wheel', 'action', 'finale']: print(fn, globals()[fn]())
