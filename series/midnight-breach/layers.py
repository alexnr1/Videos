# Midnight Breach ep1: export animatable layers (transparent PNGs, 1080x1920) from the approved frames.
import math, sys, json
from lib import *
from characters import jack, constable as cst

L = {}
def layer(name):
    def deco(fn):
        L[name] = fn; return fn
    return deco

CX, CY, RO = 540, 905, 440
N = 20; R1, R0 = RO - 38, 196
def _p(r, t): return f'{f(CX + math.cos(t)*r)},{f(CY + math.sin(t)*r)}'

@layer('w_bg')
def _(d):
    a = d.a; R = d.R
    a('<rect width="1080" height="1920" fill="#0a0b10"/>')
    for x in range(-40, 1080, 180):
        a(f'<rect x="{x}" y="0" width="176" height="1920" fill="url(#steel)" stroke="#040406" stroke-width="5"/><rect x="{x+6}" y="0" width="5" height="1920" fill="#fff" opacity=".05"/>')
        for y in range(40, 1920, 120): a(f'<circle cx="{x+18}" cy="{y}" r="6" fill="#4a5262" stroke="#040406" stroke-width="2.5"/><circle cx="{x+158}" cy="{y}" r="6" fill="#4a5262" stroke="#040406" stroke-width="2.5"/>')
        for _ in range(3): a(f'<rect x="{f(x + R.uniform(20,150))}" y="{f(R.uniform(0,1900))}" width="{f(R.uniform(3,10))}" height="{f(R.uniform(80,260))}" fill="#000" opacity=".3" filter="url(#blur8)"/>')
    a('<rect x="0" y="0" width="1080" height="1920" filter="url(#grime)" opacity=".7"/>')
    for x in (90, 990):
        a(f'<path d="M{x-30},330 a30,30 0 0 1 60,0 Z" fill="#ff3b30" stroke="#040406" stroke-width="4"/><rect x="{x-36}" y="330" width="72" height="14" rx="3" fill="#2a2e38" stroke="#040406" stroke-width="3"/>')

@layer('w_ring')
def _(d):
    a = d.a
    a(f'<circle cx="{CX}" cy="{CY+30}" r="{RO+30}" fill="#000" opacity=".8" filter="url(#blur40)"/>')
    a(f'<circle cx="{CX}" cy="{CY}" r="{RO}" fill="url(#rim)" stroke="#040406" stroke-width="6"/><circle cx="{CX}" cy="{CY}" r="{RO-34}" fill="#0b0c11" stroke="#040406" stroke-width="5"/>')
    for k in range(40):
        t = k / 40 * 2 * math.pi; x, y = CX + math.cos(t) * (RO - 17), CY + math.sin(t) * (RO - 17)
        a(f'<circle cx="{f(x)}" cy="{f(y)}" r="9" fill="#4a1010" stroke="#040406" stroke-width="3"/>')
    for k in range(N):
        n = (13 + k - 1) % N + 1
        t0 = -math.pi/2 + (k - 0.5) * 2*math.pi/N; t1 = t0 + 2*math.pi/N
        a(f'<path d="M{_p(R0,t0)} L{_p(R1,t0)} A{R1},{R1} 0 0 1 {_p(R1,t1)} L{_p(R0,t1)} A{R0},{R0} 0 0 0 {_p(R0,t0)} Z" fill="{"#1c1f28" if k % 2 else "#262a35"}" stroke="#040406" stroke-width="4"/>')
        tm = (t0 + t1) / 2; rr = (R0 + R1) / 2 + 30; tx, ty = CX + math.cos(tm)*rr, CY + math.sin(tm)*rr
        rot = math.degrees(tm) + 90
        if 90 < rot % 360 < 270: rot += 180
        a(f'<text x="{f(tx)}" y="{f(ty)}" transform="rotate({f(rot)} {f(tx)} {f(ty)})" text-anchor="middle" dominant-baseline="middle" font-family="Anton" font-size="50" fill="#8a93a6">{n:02d}</text>')
        gx, gy = CX + math.cos(tm)*(R0 + 46), CY + math.sin(tm)*(R0 + 46)
        a(f'<g transform="rotate({f(math.degrees(tm) + 90)} {f(gx)} {f(gy)})"><rect x="{f(gx-11)}" y="{f(gy-14)}" width="22" height="28" rx="3" fill="none" stroke="#4a5262" stroke-width="3"/>' + ''.join(f'<path d="M{f(gx-5+j*5)},{f(gy-14)} L{f(gx-5+j*5)},{f(gy+14)}" stroke="#4a5262" stroke-width="2"/>' for j in range(3)) + '</g>')

for par in (0, 1):
    def _bulbs(d, par=par):
        for k in range(40):
            if k % 2 != par: continue
            t = k / 40 * 2 * math.pi; x, y = CX + math.cos(t) * (RO - 17), CY + math.sin(t) * (RO - 17)
            d.a(f'<circle cx="{f(x)}" cy="{f(y)}" r="16" fill="#ff3020" opacity=".4" filter="url(#soft)"/><circle cx="{f(x)}" cy="{f(y)}" r="9" fill="#ff4a3a" stroke="#040406" stroke-width="3"/>')
    L[f'w_bulbs{par}'] = _bulbs

@layer('w_hot')
def _(d):
    a = d.a; t0 = -math.pi/2 - math.pi/N; t1 = -math.pi/2 + math.pi/N
    seg = f'M{_p(R0,t0)} L{_p(R1,t0)} A{R1},{R1} 0 0 1 {_p(R1,t1)} L{_p(R0,t1)} A{R0},{R0} 0 0 0 {_p(R0,t0)} Z'
    a(f'<path d="{seg}" fill="url(#segHot)" stroke="#040406" stroke-width="4"/>')
    tm = -math.pi/2; rr = (R0 + R1) / 2 + 30; tx, ty = CX, CY - rr
    a(f'<text x="{tx}" y="{f(ty)}" text-anchor="middle" dominant-baseline="middle" font-family="Anton" font-size="70" fill="#fff" stroke="#000" stroke-width="8" paint-order="stroke">13</text>')
    gx, gy = CX, CY - (R0 + 46)
    a(f'<rect x="{gx-11}" y="{f(gy-14)}" width="22" height="28" rx="3" fill="none" stroke="#ffd0c8" stroke-width="3"/>' + ''.join(f'<path d="M{gx-5+j*5},{f(gy-14)} L{gx-5+j*5},{f(gy+14)}" stroke="#ffd0c8" stroke-width="2"/>' for j in range(3)))
    a(f'<path d="{seg}" fill="none" stroke="#ffb0a0" stroke-width="6" filter="url(#glowR)"/>')

@layer('w_hub')
def _(d):
    a = d.a
    a(f'<circle cx="{CX}" cy="{CY}" r="{R0}" fill="url(#rim)" stroke="#040406" stroke-width="5"/>')
    for k in range(12):
        t = k / 12 * 2*math.pi; a(f'<circle cx="{f(CX+math.cos(t)*(R0-16))}" cy="{f(CY+math.sin(t)*(R0-16))}" r="7" fill="#5a6070" stroke="#040406" stroke-width="3"/>')
    a(f'<clipPath id="port"><circle cx="{CX}" cy="{CY}" r="{R0-32}"/></clipPath><g clip-path="url(#port)">')
    a(f'<rect x="{CX-200}" y="{CY-200}" width="400" height="400" fill="#140608"/><circle cx="{CX}" cy="{CY}" r="170" fill="#ff2a20" opacity=".25" filter="url(#blur20)"/>')
    jack.head(d, CX, CY + 34, 0.74)
    a(f'<rect x="{CX-200}" y="{CY-200}" width="400" height="400" fill="#ff1020" opacity=".12"/></g>')
    a(f'<circle cx="{CX}" cy="{CY}" r="{R0-32}" fill="url(#glass)" stroke="#040406" stroke-width="6"/>')
    a(f'<path d="M{CX-120},{CY-90} A150,150 0 0 1 {CX+20},{CY-150}" stroke="#fff" stroke-opacity=".35" stroke-width="8" fill="none" stroke-linecap="round"/>')
    for k in range(3):
        t = math.radians(20 + k * 37); x0, y0 = CX + 40, CY + 60
        a(f'<path d="M{x0},{y0} l{f(math.cos(t)*60)},{f(math.sin(t)*60)} l{f(math.cos(t+0.4)*50)},{f(math.sin(t+0.4)*50)}" stroke="#fff" stroke-opacity=".5" stroke-width="2" fill="none"/>')
    py = CY - RO - 6
    a(f'<path d="M{CX-58},{py-66} L{CX+58},{py-66} L{CX},{py+64} Z" fill="#ff2a2a" stroke="#040406" stroke-width="6" filter="url(#glowR)"/><path d="M{CX-30},{py-50} L{CX-4},{py-50} L{CX-8},{py+20} Z" fill="#fff" opacity=".35"/>')
    a(f'<rect x="{CX-80}" y="{py-96}" width="160" height="36" rx="8" fill="#2a2e38" stroke="#040406" stroke-width="5"/><circle cx="{CX}" cy="{py-78}" r="10" fill="#5a6070" stroke="#040406" stroke-width="3"/>')

@layer('w_head')
def _(d):
    a = d.a
    a('<rect x="0" y="0" width="1080" height="330" fill="#000" opacity=".55"/>')
    a('<text x="540" y="176" text-anchor="middle" font-family="Anton" font-size="138" stroke="#000" stroke-width="18" paint-order="stroke" letter-spacing="3"><tspan fill="#fff">MIDNIGHT </tspan><tspan fill="#ff2a2a">BREACH</tspan></text>')
    a('<rect x="250" y="206" width="580" height="64" rx="6" fill="#ff2a2a" stroke="#000" stroke-width="5"/><text x="540" y="256" text-anchor="middle" font-family="Anton" font-size="46" fill="#0a0000" letter-spacing="8">SURVIVAL PROTOCOL</text>')

@layer('stamp')
def _(d): stamp(d, 540, 960, 'ESCAPED', 132, -9, w=590, h=178)
@layer('wrong')
def _(d): stamp(d, 540, 960, 'WRONG', 150, -8, w=520, h=190)

def street_bg(d, moon=(330, 330), mr=190):
    a = d.a; R = d.R
    a('<rect width="1080" height="1920" fill="url(#sky)"/>')
    for _ in range(90): a(f'<circle cx="{f(R.uniform(0,1080))}" cy="{f(R.uniform(0,900))}" r="{f(R.uniform(.8,2.2))}" fill="#fff" opacity="{f(R.uniform(.15,.6))}"/>')
    mx, my = moon
    a(f'<circle cx="{mx}" cy="{my}" r="{mr*2.2:.0f}" fill="url(#moonHalo)"/><circle cx="{mx}" cy="{my}" r="{mr}" fill="url(#moon)" stroke="#040406" stroke-width="3"/>')
    for cx, cy, r in ((-60, -40, 34), (40, 50, 24), (70, -70, 16), (-30, 80, 18), (-90, 30, 12)): a(f'<circle cx="{mx+cx*mr/190:.0f}" cy="{my+cy*mr/190:.0f}" r="{r*mr/190:.0f}" fill="#a9a594" opacity=".4"/>')

@layer('sky')
def _(d):
    a = d.a; R = d.R
    street_bg(d, (540, 760), 330)
    a('<path d="M0,880 C300,850 700,900 1080,840 L1080,960 C700,990 300,950 0,990 Z" fill="#3a4466" opacity=".3" filter="url(#blur20)"/>')
    sky = 'M0,1920 L0,1360 L120,1360 L120,1280 L170,1280 L170,1360 L330,1310 L460,1360 L460,1240 L500,1240 L500,1330 L640,1290 L760,1340 L760,1250 L810,1250 L810,1320 L940,1280 L1080,1330 L1080,1920 Z'
    a(f'<path d="{sky}" fill="#0b0e1a" stroke="#040406" stroke-width="4"/>')
    for k in range(12): a(f'<rect x="{50 + k*86}" y="{1400 + (k%3)*40}" width="18" height="28" fill="#ffc86a" opacity="{.25 + (k%4)*.18:.2f}"/>')
    a('<rect x="0" y="1280" width="1080" height="260" fill="#9aa8c8" opacity=".12" filter="url(#blur40)"/>')

@layer('street')
def _(d):
    a = d.a; R = d.R
    street_bg(d)
    a('<path d="M0,420 C200,400 400,440 1080,380 L1080,470 C600,500 300,470 0,500 Z" fill="#3a4466" opacity=".35" filter="url(#blur20)"/>')
    sky = 'M0,1000 L0,930 L90,930 L90,880 L130,880 L130,930 L250,900 L330,930 L330,860 L360,860 L360,930 L480,890 L560,920 L560,840 L590,840 L590,900 L700,880 L760,910 L760,850 L800,850 L800,900 L900,870 L1080,900 L1080,1000 Z'
    a(f'<path d="{sky}" fill="#0d1120" stroke="#040406" stroke-width="3"/>')
    for k in range(14): a(f'<rect x="{40 + k*74}" y="{930 + (k%3)*18}" width="12" height="18" fill="#ffc86a" opacity="{.25 + (k%4)*.18:.2f}"/>')
    a('<rect x="0" y="880" width="1080" height="160" fill="#9aa8c8" opacity=".12" filter="url(#blur40)"/>')
    a('<path d="M0,1000 L640,1000 L640,1560 L0,1560 Z" fill="#141018"/>')   # far end of the street (no more empty void)
    for y in range(1010, 1560, 26): a(f'<path d="M250,{y} L640,{y}" stroke="#0a080c" stroke-width="3" opacity=".6"/>')
    for wx in (300, 470):
        a(f'<rect x="{wx}" y="1120" width="100" height="160" fill="#ffb860" opacity=".22" stroke="#2a2228" stroke-width="6"/>')
    a('<path d="M640,760 L1080,700 L1080,1560 L640,1560 Z" fill="#17131a" stroke="#040406" stroke-width="5"/>')
    for y in range(780, 1560, 26): a(f'<path d="M640,{y} L1080,{y - 40 + (y-780)*0.05:.0f}" stroke="#0a080c" stroke-width="3" opacity=".7"/>')
    a('<rect x="640" y="700" width="440" height="860" filter="url(#grime)" opacity=".8"/>')
    for wx, wy in ((700, 860), (900, 830), (700, 1130), (900, 1110)):
        a(f'<rect x="{wx}" y="{wy}" width="120" height="190" fill="#06070c" stroke="#2a2228" stroke-width="8"/><path d="M{wx+60},{wy} L{wx+60},{wy+190} M{wx},{wy+95} L{wx+120},{wy+95}" stroke="#2a2228" stroke-width="5"/>')
    a('<path d="M0,560 L250,680 L250,1560 L0,1560 Z" fill="#100e14" stroke="#040406" stroke-width="5"/>')
    a('<path d="M0,520 L290,660 L290,690 L0,560 Z" fill="#1c2030" stroke="#040406" stroke-width="5"/>')
    for k in range(9): a(f'<path d="M{k*32},{535 + k*15} L{k*32 + 6},{572 + k*15}" stroke="#040406" stroke-width="3"/>')
    a('<path d="M60,400 L150,400 L150,560 L60,520 Z" fill="#2a1d1c" stroke="#040406" stroke-width="5"/>')
    for k in range(3): a(f'<rect x="{70 + k*26}" y="360" width="18" height="44" fill="#3a2a26" stroke="#040406" stroke-width="3"/>')
    for k in range(5): a(f'<path d="M60,{420 + k*24} L150,{420 + k*24}" stroke="#0a0606" stroke-width="2"/>')
    a('<path d="M0,1560 L1080,1560 L1080,1920 L0,1920 Z" fill="#14161e"/>')
    for j in range(10):
        y = 1570 + j * j * 4 + j * 8; h = 10 + j * 3
        for i in range(10 + j % 2):
            x = (i + (0.5 if j % 2 else 0)) * 1080 / 10 + R.uniform(-8, 8)
            a(f'<ellipse cx="{f(x)}" cy="{y}" rx="{f(40 + j*3)}" ry="{f(h*0.55)}" fill="#22252f" stroke="#08090d" stroke-width="3"/>')
    for _ in range(14): a(f'<ellipse cx="{f(R.uniform(0,1080))}" cy="{f(R.uniform(1380,1640))}" rx="{f(R.uniform(120,300))}" ry="{f(R.uniform(16,34))}" fill="#9aa8c8" opacity=".08" filter="url(#blur8)"/>')

C_X, C_Y, C_S = 800, 1450, 0.98
LX, LY = C_X + C_S * (-320), C_Y + C_S * (-702)
EX, EY = LX - 40 * C_S, LY + 116 * C_S
@layer('light')
def _(d):
    a = d.a
    a(f'<path d="M{f(EX)},{f(EY-20)} L-200,-60 L560,-160 Z" fill="url(#ray)" opacity=".75" filter="url(#blur20)"/>')
    for x2, y2, x3, y3, op in ((-140, 40, 180, -60, .7), (-160, 330, 60, 150, .55), (330, -40, 470, -60, .45)):
        a(f'<path d="M{f(EX)},{f(EY)} L{x2},{y2} L{x3},{y3} Z" fill="url(#ray)" opacity="{op}" filter="url(#blur8)"/>')
    a(f'<circle cx="{f(EX)}" cy="{f(EY)}" r="640" fill="url(#lanternGlow)"/>')
    a(f'<ellipse cx="{f(EX + 120)}" cy="1640" rx="420" ry="70" fill="#ffb860" opacity=".22" filter="url(#blur20)"/>')
@layer('cst')
def _(d):
    cst.constable(d, C_X, C_Y, C_S); cst.lantern(d, LX, LY, C_S, glow=False)
    d.a(f'<circle cx="{f(EX)}" cy="{f(EY)}" r="70" fill="#fff4d0" opacity=".55" filter="url(#blur20)"/>')
@layer('jdive')
def _(d): jack.dive(d, 540, 960, 1.0, rot=0)
@layer('jdive_cool')
def _(d): jack.dive(d, 540, 960, 1.0, rot=0, rim='rimCoolT')
@layer('jhead')
def _(d): jack.head(d, 540, 900, 2.0, flames=False)
@layer('fin_bg')
def _(d):
    a = d.a
    a('<rect width="1080" height="1920" fill="#000"/>')
    for k in range(40):
        t = k / 40 * 2 * math.pi; x, y = 540 + math.cos(t) * 423, 905 + math.sin(t) * 423
        a(f'<circle cx="{f(x)}" cy="{f(y)}" r="8" fill="#ff3020" opacity="{.10 if k % 2 else .04}"/>')
    a('<circle cx="540" cy="905" r="440" fill="none" stroke="#1a1c22" stroke-width="5" opacity=".5"/>')
@layer('fin_eyes')
def _(d):
    a = d.a
    for sd in (-1, 1):
        for k in range(3): a(f'<path d="M{540 + sd*(250 + k*40)},{860 + (k-1)*36} l{sd*(120 - k*20)},0" stroke="#ff4a30" stroke-width="{6 - k*1.5}" stroke-linecap="round" opacity=".55"/>')
    jack.eyes(d, 540, 860, 1.45)
    a('<g opacity=".16">' + ''.join(f'<path d="M{f(400 + i*24)},{f(1010 + 18*math.sin(math.pi*i/11))} l12,0 l-6,{f(16 + 10*math.sin(math.pi*i/11))} Z" fill="#efe9d6"/>' for i in range(12)) + '</g>')
@layer('seal')
def _(d):
    a = d.a
    a('<g transform="translate(540,960) rotate(-10)" filter="url(#stampDistress)" font-family="Anton" fill="#ff2a2a">')
    a('<circle r="262" fill="none" stroke="#ff2a2a" stroke-width="16"/><circle r="236" fill="none" stroke="#ff2a2a" stroke-width="5"/><circle r="156" fill="none" stroke="#ff2a2a" stroke-width="5"/>')
    a('<path id="sTop" d="M-184,0 A184,184 0 0 1 184,0" fill="none"/><path id="sBot" d="M-214,0 A214,214 0 0 0 214,0" fill="none"/>')
    a('<text font-size="48" letter-spacing="7"><textPath href="#sTop" startOffset="50%" text-anchor="middle">SURVIVAL PROTOCOL</textPath></text>')
    a('<text font-size="42" letter-spacing="7"><textPath href="#sBot" startOffset="50%" text-anchor="middle">CELL 13 · LONDON 1837</textPath></text>')
    for sd in (-1, 1): a(f'<path d="M{sd*196},-14 l6,12 l13,1 l-10,9 l3,13 l-12,-7 l-12,7 l3,-13 l-10,-9 l13,-1 Z" transform="translate({sd*2},2)"/>')
    a('<text y="-60" text-anchor="middle" font-size="70" letter-spacing="8">BREACH</text>')
    a('<rect x="-300" y="-44" width="600" height="124" fill="#ff2a2a"/><text y="58" text-anchor="middle" font-size="112" fill="#000" letter-spacing="6">CONTAINED</text>')
    a('<text y="136" text-anchor="middle" font-size="40" letter-spacing="6">★ ★ ★</text></g>')
@layer('grade')
def _(d): d.a('<rect width="1080" height="1920" fill="url(#vig)"/><rect width="1080" height="1920" filter="url(#grain)"/>')
@layer('redvig')
def _(d): d.a('<rect width="1080" height="1920" fill="url(#redVig)"/>')

if __name__ == '__main__':
    import os; os.makedirs('layers', exist_ok=True)
    names = sys.argv[1:] or list(L)
    for n in names:
        d = Doc(sum(map(ord, n))); L[n](d); d.save('layers/' + n)
    json.dump({'EX': EX, 'EY': EY, 'LX': LX, 'LY': LY}, open('layers/geo.json', 'w'))
    print(' '.join(names))
