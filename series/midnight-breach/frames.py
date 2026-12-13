# Midnight Breach test frames: wheel (0-3 s), choice (20-40 s), ending (40-50 s).
import math, sys
from lib import *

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
    jack_head(d, CX, CY + 34, 0.74)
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
def alley(d, top, bot):
    a = d.a; R = d.R
    VX, VY = 540, top + 470
    P = lambda X, Y, z: (VX + X / z, VY + Y / z)
    a(f'<rect x="0" y="{top}" width="1080" height="{bot-top}" fill="url(#sky)"/>')
    for _ in range(60): a(f'<circle cx="{f(R.uniform(0,1080))}" cy="{f(R.uniform(top, top+320))}" r="{f(R.uniform(.8,2))}" fill="#fff" opacity="{f(R.uniform(.2,.7))}"/>')
    mx, my = 700, top + 330
    a(f'<circle cx="{mx}" cy="{my}" r="330" fill="url(#moonHalo)"/><circle cx="{mx}" cy="{my}" r="150" fill="url(#moon)" stroke="#040406" stroke-width="3"/>')
    for cx, cy, r in ((-40, -30, 26), (30, 40, 18), (50, -50, 12), (-20, 60, 14), (-70, 20, 10)): a(f'<circle cx="{mx+cx}" cy="{my+cy}" r="{r}" fill="#a9a594" opacity=".45"/>')
    # distant rooftops + chimneys at the vanishing point
    a(f'<path d="M300,{VY+20} L300,{VY-80} L340,{VY-80} L340,{VY-120} L360,{VY-120} L360,{VY-80} L420,{VY-110} L480,{VY-80} L520,{VY-90} L520,{VY-130} L540,{VY-130} L540,{VY-90} L620,{VY-120} L680,{VY-80} L700,{VY-100} L720,{VY-100} L720,{VY-80} L780,{VY-80} L780,{VY+20} Z" fill="#0b0e1a" stroke="#040406" stroke-width="3"/>')
    for k in range(6): a(f'<rect x="{330 + k*72}" y="{VY-56 + (k%2)*14}" width="14" height="20" fill="#ffc86a" opacity="{.5 if k%3 else .9}"/>')
    # walls (left/right) in perspective, brick courses
    for sd in (-1, 1):
        Xn = sd * 600; Yt, Yb = -900, 560
        n1t, n1b, f1t, f1b = P(Xn, Yt, 1), P(Xn, Yb, 1), P(Xn, Yt, 2.4), P(Xn, Yb, 2.4)
        a(f'<path d="M{f(n1t[0])},{f(n1t[1])} L{f(f1t[0])},{f(f1t[1])} L{f(f1b[0])},{f(f1b[1])} L{f(n1b[0])},{f(n1b[1])} Z" fill="#2a1d1c" stroke="#040406" stroke-width="4"/>')
        for j in range(1, 40):
            Y = Yt + j * (Yb - Yt) / 40; p0, p1 = P(Xn, Y, 1), P(Xn, Y, 2.4)
            a(f'<path d="M{f(p0[0])},{f(p0[1])} L{f(p1[0])},{f(p1[1])}" stroke="#0d0808" stroke-width="{f(3.2 - j*0.02)}" opacity=".75"/>')
            for i in range(14):
                z = 1 + (i + (0.5 if j % 2 else 0)) * 1.4 / 14
                q0, q1 = P(Xn, Y, z), P(Xn, Y - (Yb - Yt) / 40, z)
                a(f'<path d="M{f(q0[0])},{f(q0[1])} L{f(q1[0])},{f(q1[1])}" stroke="#0d0808" stroke-width="2" opacity=".6"/>')
        a(f'<path d="M{f(n1t[0])},{f(n1t[1])} L{f(f1t[0])},{f(f1t[1])} L{f(f1b[0])},{f(f1b[1])} L{f(n1b[0])},{f(n1b[1])} Z" fill="#000" opacity=".35" filter="url(#grime)"/>')
        # windows: dark, one boarded
        for z0, Y0 in ((1.25, -560), (1.7, -560), (1.25, -160), (1.9, -160)):
            c = [P(Xn, Y0, z0), P(Xn, Y0, z0 + .22), P(Xn, Y0 + 260, z0 + .22), P(Xn, Y0 + 260, z0)]
            a('<path d="M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in c) + f' Z" fill="#06070c" stroke="#3a2a28" stroke-width="5"/>')
        # a lit window with a watching silhouette on the right wall
    # gas lamp on the left wall
    lx, ly = P(-600, -260, 1.5)
    a(f'<circle cx="{f(lx+40)}" cy="{f(ly)}" r="190" fill="url(#warm)"/><path d="M{f(lx)},{f(ly+10)} l40,0" stroke="#040406" stroke-width="8"/><path d="M{f(lx+28)},{f(ly-26)} l24,0 l8,30 l-40,0 Z" fill="#ffe7a8" stroke="#040406" stroke-width="4"/>')
    # cobbled ground with puddles
    g0, g1, g2, g3 = P(-600, 560, 1), P(-600, 560, 2.4), P(600, 560, 2.4), P(600, 560, 1)
    a(f'<path d="M{f(g0[0])},{f(g0[1])} L{f(g1[0])},{f(g1[1])} L{f(g2[0])},{f(g2[1])} L{f(g3[0])},{f(g3[1])} L1080,{bot} L0,{bot} Z" fill="#14161e"/>')
    for j in range(16):
        z = 2.4 - j * (1.6 / 16);
        for i in range(int(12 + j)):
            X = -600 + (i + R.uniform(.1, .9)) * 1200 / (12 + j); x, y = P(X, 560, z); s = 1 / z
            a(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(44*s)}" ry="{f(12*s)}" fill="#22252f" stroke="#08090d" stroke-width="{f(3*s)}"/>')
    a(f'<ellipse cx="560" cy="{bot-110}" rx="200" ry="26" fill="#2a3456" opacity=".7"/><ellipse cx="600" cy="{bot-112}" rx="60" ry="8" fill="#dfe8ff" opacity=".5" filter="url(#soft)"/>')
    a(f'<ellipse cx="300" cy="{bot-160}" rx="120" ry="14" fill="#ffb060" opacity=".25" filter="url(#blur8)"/>')
    for _ in range(12): a(f'<ellipse cx="{f(R.uniform(0,1080))}" cy="{f(R.uniform(VY+60, bot))}" rx="{f(R.uniform(100,260))}" ry="{f(R.uniform(12,26))}" fill="#9aa8c8" opacity=".07" filter="url(#blur8)"/>')
    # Jack leaping the rooftops across the moon, blue fire trail
    a(f'<path d="M120,{top+560} C260,{top+380} 420,{top+300} 600,{top+330}" stroke="#6fd0ff" stroke-opacity=".35" stroke-width="22" fill="none" stroke-linecap="round" filter="url(#blur20)"/>')
    for k in range(5): a(f'<path d="M{150 + k*70},{top+520 - k*40} q-20,-10 -40,6" stroke="#bfe9ff" stroke-opacity=".4" stroke-width="5" fill="none"/>')
    jack_leap(d, 700, top + 390, 0.74)
    a(f'<ellipse cx="790" cy="{top+270}" rx="70" ry="40" fill="url(#blueFire)" filter="url(#soft)"/>')
    # you, running into the dark
    human(d, 360, bot - 30, 0.74, 'run', look=1)
    a(f'<ellipse cx="540" cy="{bot-44}" rx="62" ry="12" fill="#000" opacity=".6" filter="url(#soft)"/>')

def doorway(d, top, bot):
    a = d.a; R = d.R
    a(f'<rect x="0" y="{top}" width="1080" height="{bot-top}" fill="#1a1312"/>')
    # brick facade
    y = top; j = 0
    while y < bot:
        x = -(j % 2) * 40
        while x < 1080:
            l = R.randint(16, 24); a(f'<rect x="{x+2}" y="{y+2}" width="76" height="24" rx="2" fill="hsl({R.randint(4,14)},{R.randint(28,40)}%,{l}%)"/>'); x += 80
        y += 28; j += 1
    a(f'<rect x="0" y="{top}" width="1080" height="{bot-top}" filter="url(#grime)" opacity=".8"/>')
    # doorway: warm interior, door swung open, fanlight
    DX0, DX1, DT, DB = 560, 820, top + 230, bot - 120
    a(f'<path d="M{DX0-34},{DB} L{DX0-34},{DT} A{(DX1-DX0)/2+34},{(DX1-DX0)/2+34} 0 0 1 {DX1+34},{DT} L{DX1+34},{DB} Z" fill="#e8e0cf" stroke="#040406" stroke-width="5"/>')
    a(f'<path d="M{DX0},{DT} A{(DX1-DX0)/2},{(DX1-DX0)/2} 0 0 1 {DX1},{DT} Z" fill="url(#interior)" stroke="#040406" stroke-width="4"/>')
    for k in range(7):
        t = math.pi + k * math.pi / 6; cx = (DX0 + DX1) / 2
        a(f'<path d="M{cx},{DT} L{f(cx + math.cos(t)*(DX1-DX0)/2)},{f(DT + math.sin(t)*(DX1-DX0)/2)}" stroke="#3a2010" stroke-width="4"/>')
    a(f'<rect x="{DX0}" y="{DT}" width="{DX1-DX0}" height="{DB-DT}" fill="url(#interior)" stroke="#040406" stroke-width="4"/>')
    a(f'<rect x="{DX0+60}" y="{DT+70}" width="70" height="{DB-DT-70}" fill="#8a4a1c" opacity=".5"/>')   # hallway depth
    # family silhouette holding the door, the door itself swung inward
    a(f'<path d="M{DX1-10},{DT} L{DX1-90},{DT+30} L{DX1-90},{DB-20} L{DX1-10},{DB} Z" fill="#2a1408" stroke="#040406" stroke-width="4"/>')
    a(f'<g transform="translate({DX1-140},{DB}) scale(.78)"><path d="M-30,0 L-26,-150 C-40,-200 -40,-250 -30,-280 C-10,-300 10,-300 30,-280 C40,-250 40,-200 26,-150 L30,0 Z" fill="#160a04"/><circle cx="0" cy="-318" r="30" fill="#160a04"/><path d="M28,-260 L80,-230" stroke="#160a04" stroke-width="22" stroke-linecap="round"/></g>')
    # light spilling onto steps and street
    a(f'<path d="M{DX0},{DB} L{DX1},{DB} L1080,{bot} L300,{bot} Z" fill="url(#spill)"/>')
    a(f'<circle cx="{(DX0+DX1)/2}" cy="{DT+200}" r="360" fill="url(#warm)" opacity=".7"/>')
    for k in range(3):   # steps
        sy = DB + k * 40
        a(f'<rect x="{DX0-60 - k*30}" y="{sy}" width="{DX1-DX0+120 + k*60}" height="40" fill="#3a3430" stroke="#040406" stroke-width="4"/><rect x="{DX0-60 - k*30}" y="{sy}" width="{DX1-DX0+120 + k*60}" height="7" fill="#ffd9a0" opacity=".35"/>')
    # railings
    for x in range(DX0 - 230, DX0 - 80, 26):
        a(f'<path d="M{x},{DB+120} L{x},{DB-80}" stroke="#040406" stroke-width="7"/><path d="M{x-6},{DB-80} l6,-18 l6,18 Z" fill="#040406"/>')
    a(f'<path d="M{DX0-240},{DB-60} L{DX0-70},{DB-60}" stroke="#040406" stroke-width="8"/>')
    # lit window on the left with curtains
    a(f'<rect x="880" y="{top+250}" width="170" height="300" fill="#ffc870" stroke="#e8e0cf" stroke-width="14"/><rect x="880" y="{top+250}" width="170" height="300" fill="none" stroke="#040406" stroke-width="4"/>')
    a(f'<path d="M887,{top+257} C920,{top+340} 915,{top+480} 900,{top+543} L887,{top+543} Z M1043,{top+257} C1010,{top+340} 1015,{top+480} 1030,{top+543} L1043,{top+543} Z" fill="#7a1a20"/><path d="M965,{top+257} L965,{top+543} M887,{top+400} L1043,{top+400}" stroke="#3a2010" stroke-width="6"/>')
    a(f'<circle cx="965" cy="{top+400}" r="200" fill="url(#warm)" opacity=".5"/>')
    # Jack in the dark on the left, recoiling from the light
    a(f'<rect x="0" y="{top}" width="300" height="{bot-top}" fill="#000" opacity=".55" filter="url(#blur40)"/>')
    jack_leap(d, 210, top + 470, 0.72)
    a(f'<rect x="0" y="{top}" width="360" height="{bot-top}" fill="#05060c" opacity=".35"/>')
    # you, reaching the door, shouting
    human(d, 470, bot - 56, 0.74, 'scream', rimA='rimR', rimB='rimL', look=-1)
    a(f'<g font-family="Anton" transform="translate(940,{top+190}) rotate(8)"><text x="0" y="0" text-anchor="middle" font-size="100" fill="#fff" stroke="#000" stroke-width="14" paint-order="stroke">HELP!</text></g>')
    for k in range(3): a(f'<path d="M{830 + k*14},{top+120 - k*18} l{-26 - k*6},{-12 + k*4}" stroke="#fff" stroke-width="6" stroke-linecap="round"/>')

def choice():
    d = Doc(21); a = d.a
    a('<rect width="1080" height="1920" fill="#000"/>')
    A0, A1, B0, B1 = 230, 1005, 1075, 1810
    a(f'<clipPath id="pa"><rect x="0" y="{A0}" width="1080" height="{A1-A0}"/></clipPath><clipPath id="pb"><rect x="0" y="{B0}" width="1080" height="{B1-B0}"/></clipPath>')
    a('<g clip-path="url(#pa)">'); alley(d, A0, A1); a(f'<rect x="0" y="{A0}" width="1080" height="{A1-A0}" fill="url(#vig)"/></g>')
    a('<g clip-path="url(#pb)">'); doorway(d, B0, B1); a(f'<rect x="0" y="{B0}" width="1080" height="{B1-B0}" fill="url(#vig)" opacity=".8"/></g>')
    for y0, y1 in ((A0, A1), (B0, B1)): a(f'<rect x="3" y="{y0}" width="1074" height="{y1-y0}" fill="none" stroke="#040406" stroke-width="6"/>')
    # header
    a('<rect x="0" y="0" width="1080" height="230" fill="#07080c"/>')
    a('<text x="540" y="138" text-anchor="middle" font-family="Anton" font-size="122" fill="#fff" stroke="#000" stroke-width="14" paint-order="stroke" letter-spacing="2">WHAT DO YOU DO?</text>')
    a('<text x="540" y="202" text-anchor="middle" font-family="Anton" font-size="38" fill="#ff3b30" letter-spacing="7">CELL 13 · SPRING-HEELED JACK IS ON YOU</text>')
    # option plates
    for y, L, txt in ((A0 + 24, 'A', 'RUN INTO THE ALLEY'), (B0 + 24, 'B', 'SCREAM & GET INSIDE')):
        a(f'<g filter="url(#drop)" font-family="Anton"><rect x="30" y="{y}" width="640" height="104" rx="14" fill="#0b0c12" stroke="#040406" stroke-width="5"/><rect x="30" y="{y}" width="104" height="104" rx="14" fill="#ff2a2a" stroke="#040406" stroke-width="5"/>'
          f'<text x="82" y="{y+82}" text-anchor="middle" font-size="84" fill="#fff" stroke="#000" stroke-width="8" paint-order="stroke">{L}</text><text x="158" y="{y+76}" font-size="58" fill="#fff" letter-spacing="2">{txt}</text></g>')
    # divider bar + centred OR badge
    a('<rect x="0" y="1005" width="1080" height="70" fill="#0b0c12"/><rect x="0" y="1031" width="1080" height="18" fill="#ff2a2a" filter="url(#glowR)"/><rect x="0" y="1005" width="1080" height="6" fill="#040406"/><rect x="0" y="1069" width="1080" height="6" fill="#040406"/>')
    a('<g filter="url(#drop)"><circle cx="540" cy="1040" r="66" fill="#ff2a2a" stroke="#040406" stroke-width="8"/><circle cx="540" cy="1040" r="52" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="3"/><text x="540" y="1070" text-anchor="middle" font-family="Anton" font-size="80" fill="#fff" stroke="#000" stroke-width="10" paint-order="stroke">OR</text></g>')
    # countdown bar
    a('<rect x="0" y="1810" width="1080" height="110" fill="#07080c"/><rect x="60" y="1846" width="820" height="34" rx="17" fill="#1c1f27" stroke="#040406" stroke-width="4"/><rect x="60" y="1846" width="300" height="34" rx="17" fill="#ff2a2a" filter="url(#glowR)"/>')
    a('<text x="990" y="1884" text-anchor="middle" font-family="Anton" font-size="64" fill="#fff">3</text>')
    grade(d)
    return d.save('f_choice')

# ============================================================== 3. ENDING / COMMENT HOOK
def ending():
    d = Doc(40); a = d.a; R = d.R
    a('<rect width="1080" height="1920" fill="#0a0b10"/>')
    for y in range(380, 1340, 120):   # concrete corridor wall
        for x in range(-60 * ((y // 120) % 2), 1080, 240):
            a(f'<rect x="{x+3}" y="{y+3}" width="234" height="114" rx="6" fill="hsl(222,{R.randint(6,10)}%,{R.randint(13,17)}%)" stroke="#06070a" stroke-width="4"/>')
    a('<rect x="0" y="380" width="1080" height="960" filter="url(#grime)" opacity=".9"/><rect x="0" y="380" width="1080" height="960" fill="url(#wallShade)"/>')
    a('<rect x="0" y="1290" width="1080" height="100" fill="url(#floorOut)"/><path d="M0,1290 L1080,1290" stroke="#040406" stroke-width="6"/>')
    doors = ((196, '04', '#7dff6a', 41), (540, '09', '#ffc83a', 27), (884, '17', '#c07bff', 12))
    for cx, num, ec, pct in doors:
        w, h = 316, 640; x0, y0 = cx - w // 2, 600
        a(f'<path d="M{cx-40},400 L{cx+40},400 L{cx+210},1290 L{cx-210},1290 Z" fill="url(#cone)" opacity=".38" filter="url(#blur20)"/>')
        a(f'<rect x="{x0-14}" y="{y0-16}" width="{w+28}" height="{h+16}" rx="8" fill="#1c1f27" stroke="#040406" stroke-width="6"/>')
        a(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="4" fill="url(#steelV)" stroke="#040406" stroke-width="5"/><rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="url(#steel)" opacity=".5"/>')
        for yy in (y0 + 22, y0 + h - 22):
            for xx in range(x0 + 20, x0 + w, 46): a(f'<circle cx="{xx}" cy="{yy}" r="5" fill="#5a6070" stroke="#040406" stroke-width="2"/>')
        wx, wy = cx - 85, y0 + 80
        a(f'<rect x="{wx}" y="{wy}" width="170" height="112" rx="6" fill="#030305" stroke="#040406" stroke-width="6"/><rect x="{wx}" y="{wy}" width="170" height="112" fill="{ec}" opacity=".08"/>')
        a(f'<g filter="url(#eyeGlow)"><path d="M{cx-50},{wy+58} q16,-14 32,0 q-16,11 -32,0 Z M{cx+18},{wy+58} q16,-14 32,0 q-16,11 -32,0 Z" fill="{ec}"/></g>')
        a(f'<ellipse cx="{cx-34}" cy="{wy+58}" rx="2.5" ry="7" fill="#000"/><ellipse cx="{cx+34}" cy="{wy+58}" rx="2.5" ry="7" fill="#000"/>')
        for k in range(4): a(f'<rect x="{wx + 20 + k*40}" y="{wy}" width="11" height="112" fill="url(#bar)" stroke="#040406" stroke-width="2"/>')
        a(f'<rect x="{cx-64}" y="{y0+290}" width="128" height="16" rx="3" fill="#07080b"/><rect x="{x0+w-48}" y="{y0+350}" width="22" height="96" rx="6" fill="#5a6070" stroke="#040406" stroke-width="3"/>')
        a(f'<clipPath id="hz{num}"><rect x="{x0}" y="{y0+h-92}" width="{w}" height="54"/></clipPath><g clip-path="url(#hz{num})">' + ''.join(f'<path d="M{x0 + k*40},{y0+h-38} l40,-54 l22,0 l-40,54 Z" fill="#e8b82a"/>' for k in range(-2, 10)) + f'<rect x="{x0}" y="{y0+h-92}" width="{w}" height="54" fill="#000" opacity=".25"/></g>')
        for _ in range(4): a(f'<path d="M{f(x0 + R.uniform(20,w-60))},{f(y0 + R.uniform(220,480))} l{f(R.uniform(20,50))},{f(R.uniform(40,90))}" stroke="#000" stroke-width="4" opacity=".6"/>')
        col = '#ff2a2a' if pct < 20 else '#ffb02a'
        a(f'<g font-family="Anton"><rect x="{cx-82}" y="{y0-136}" width="164" height="100" rx="10" fill="#c9b47a" stroke="#040406" stroke-width="5"/><text x="{cx}" y="{y0-58}" text-anchor="middle" font-size="80" fill="#1a1408">{num}</text>')
        a(f'<rect x="{x0+20}" y="{y0+h-30}" width="{w-40}" height="20" rx="10" fill="#0b0c12" stroke="#040406" stroke-width="3"/><rect x="{x0+20}" y="{y0+h-30}" width="{(w-40)*pct/100:.0f}" height="20" rx="10" fill="{col}" filter="url(#glowR)"/>')
        a(f'<text x="{cx}" y="{y0+h+46}" text-anchor="middle" font-size="38" fill="{col}" stroke="#000" stroke-width="6" paint-order="stroke" letter-spacing="3">LOCK {pct}%</text></g>')
    # header
    a('<rect x="0" y="0" width="1080" height="420" fill="#000" opacity=".65"/>')
    a('<text x="540" y="150" text-anchor="middle" font-family="Anton" font-size="112" fill="#fff" stroke="#000" stroke-width="14" paint-order="stroke" letter-spacing="2">WOULD YOU SURVIVE</text>')
    a('<text x="540" y="356" text-anchor="middle" font-family="Anton" font-size="220" fill="#ff2a2a" stroke="#000" stroke-width="20" paint-order="stroke" letter-spacing="4" filter="url(#glowR)">CELL 13?</text>')
    # bottom banner: the comment card
    a('<rect x="0" y="1360" width="1080" height="560" fill="#07080c"/><rect x="0" y="1360" width="1080" height="14" fill="#ff2a2a" filter="url(#glowR)"/>')
    a('<g font-family="Anton">')
    a('<rect x="40" y="1410" width="1000" height="470" rx="34" fill="#12131a" stroke="#ff2a2a" stroke-width="7" filter="url(#drop)"/>')
    # comment icon
    a('<path d="M90,1452 h96 a16,16 0 0 1 16,16 v52 a16,16 0 0 1 -16,16 h-50 l-26,24 v-24 h-20 a16,16 0 0 1 -16,-16 v-52 a16,16 0 0 1 16,-16 Z" fill="#fff" stroke="#000" stroke-width="5"/><circle cx="114" cy="1494" r="7" fill="#12131a"/><circle cx="138" cy="1494" r="7" fill="#12131a"/><circle cx="162" cy="1494" r="7" fill="#12131a"/>')
    a('<text x="580" y="1508" text-anchor="middle" font-size="84" fill="#fff" stroke="#000" stroke-width="10" paint-order="stroke" letter-spacing="2">COMMENT WHICH CELL</text>')
    a('<text x="540" y="1620" text-anchor="middle" font-size="104" fill="#ff2a2a" stroke="#000" stroke-width="12" paint-order="stroke" letter-spacing="4" filter="url(#glowR)">BREACHES NEXT</text>')
    for cx, num, ec, pct in doors:
        a(f'<rect x="{cx-140}" y="1668" width="280" height="160" rx="26" fill="{ec}" opacity=".35" filter="url(#blur20)"/>')
        a(f'<rect x="{cx-132}" y="1676" width="264" height="144" rx="24" fill="#0b0c12" stroke="{ec}" stroke-width="8"/><rect x="{cx-120}" y="1688" width="240" height="40" rx="16" fill="#fff" opacity=".07"/>')
        a(f'<text x="{cx}" y="1786" text-anchor="middle" font-size="110" fill="{ec}" stroke="#000" stroke-width="10" paint-order="stroke" filter="url(#glowR)">{num}</text>')
    a('</g>')
    grade(d, red=True)
    return d.save('f_ending')

for fn in sys.argv[1:] or ['wheel', 'choice', 'ending']: print(fn, globals()[fn]())
