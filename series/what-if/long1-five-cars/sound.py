"""All the sound in code for the long video: a band, five engines, an ice cream jingle that will not stop (until it does), thumps, crashes, ducks. Voice = free local voices (assets/vo). -> build/final.wav
usage: work/tts/cb/bin/python sound.py"""
import numpy as np, json, os, soundfile as sf, librosa, subprocess as sp; from scipy.signal import butter, sosfilt
os.chdir(os.path.dirname(os.path.abspath(__file__))); SR = 48000; I = json.load(open('build/info.json')); E = I['ev']; VV = json.load(open('build/vo.json')); V = VV['V']; END = 404.0; N = int(END * SR); R = np.random.default_rng(7)
S_ = lambda k: V[k][0]; F_ = lambda k: V[k][1]; tl = lambda d: np.arange(int(d * SR)) / SR; nz = lambda d: R.standard_normal(int(d * SR))
bp = lambda x, lo, hi, o=2: sosfilt(butter(o, [lo, min(hi, 23000)], 'band', fs=SR, output='sos'), x); lp = lambda x, f, o=2: sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x); hp = lambda x, f, o=2: sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
L = {k: np.zeros((N, 2), np.float32) for k in ('car', 'fx', 'music', 'vo')}
def add(bus, at, s, g=1., pan=0.):
    i = int(at * SR); s = s[max(0, -i):]; i = max(0, i); n = min(len(s), N - i)
    if n > 0: p = (pan + 1) / 2 * np.pi / 2; L[bus][i:i + n, 0] += s[:n] * g * np.cos(p) * 1.3; L[bus][i:i + n, 1] += s[:n] * g * np.sin(p) * 1.3
env = lambda d, a=.02, r=.1: np.clip(tl(d) / a, 0, 1) * np.clip((d - tl(d)) / r, 0, 1); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
wob = lambda d, r=7, k=1.: np.interp(tl(d), np.arange(0, d + 1, 1 / r), R.standard_normal(len(np.arange(0, d + 1, 1 / r)))) * k
# ---------------- effects
boom = lambda d=1.2, f0=38, f1=60: (np.sin(2 * np.pi * (f0 * tl(d) + f1 * (1 - np.exp(-tl(d) * 16)) / 16)) + lp(nz(d), 220) * 1.4 * np.exp(-tl(d) * 9)) * np.exp(-tl(d) * 4.2)
def metal(d=.5, n=9, lo=300, hi=3200): x = tl(d); return sum(np.sin(2 * np.pi * q * x + R.random() * 6) * np.exp(-x * R.uniform(9, 26)) for q in R.uniform(lo, hi, n)) / n * 2
def lay(d, *p):
    o = np.zeros(int(d * SR))
    for at, s in p: i = int(at * SR); n = min(len(s), len(o) - i); o[i:i + n] += s[:n]
    return o
def thump(k): return lay(1.1, (0, boom(1.) * (.5 + .7 * k)), (0, lp(nz(.12), 1500) * np.exp(-tl(.12) * 40) * (1 + k)), (.01, metal(.5) * (.2 + .7 * k)))
def rattle(d, k, lo=900, hi=5200): return lay(d + .3, *[(R.uniform(0, 1) ** 1.6 * d, metal(.12, 4, lo, hi) * R.uniform(.2, .8) * k) for _ in range(int(10 + 22 * k))])
def creak(d=.5, a=240, b=420): x = tl(d); p = np.cumsum(np.linspace(a, b, len(x)) * (1 + .1 * np.sin(2 * np.pi * 5 * x))) / SR; return bp((np.sin(2 * np.pi * p * .16) > .7) * nz(d) + .3 * np.sin(2 * np.pi * p) ** 9, 300, 3000) * env(d, .06, .2)
def squeak(d=.16, f=1500): x = tl(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + .45 * np.sin(np.pi * x / d))) / SR) * np.sin(np.pi * x / d) ** .7 + .3 * bp(nz(d), 2000, 6000) * np.sin(np.pi * x / d)
def glass(d=1.1): x = tl(d); return hp(nz(d), 3000) * np.exp(-x * 24) + lay(d, *[(R.uniform(0, .5) ** 1.5, np.sin(2 * np.pi * R.uniform(2600, 8200) * tl(.35)) * np.exp(-tl(.35) * R.uniform(18, 50)) * R.uniform(.1, .4)) for _ in range(26)])
whoosh = lambda d=.5, lo=300, hi=4000: bp(nz(d), lo, hi) * np.sin(np.pi * tl(d) / d) ** 2
def crash(k=1.): return lay(3.0, (0, boom(1.6, 32, 80) * 1.2), (0, bp(nz(1.1), 250, 6000) * np.exp(-tl(1.1) * 7) * .9), (.02, metal(1.0, 16, 180, 2600) * 1.2), (.06, glass()), (.25, rattle(1.5, 1.) * .8), (.55, thump(.6) * .5), (.95, metal(.5, 6, 400, 1500) * .5)) * k
def quack(f=430, d=.16): x = tl(d); p = np.cumsum(f * (1.18 - .35 * x / d)) / SR; s = (2 * (p % 1) - 1); return (bp(s, 700, 1500) * 1.3 + bp(s, 1900, 3000) * .8) * env(d, .012, .05)
def cheer(d, k): return lay(d, *[(R.uniform(0, 1) ** 1.3 * (d - .4), quack(R.uniform(330, 680), R.uniform(.09, .2)) * R.uniform(.15, .6)) for _ in range(int(d * 26 * k))])
def hiss(d): return bp(nz(d), 1200, 9000, 1) * env(d, .06, .3) * (1 + .15 * wob(d, 20)[:int(d * SR)])
def people(d, up=1.): return sum(bp(2 * ((np.cumsum(f * (1 + .25 * up * np.sin(np.pi * np.clip(tl(d) / d, 0, 1)) + .01 * np.sin(2 * np.pi * 6 * tl(d) + f))) / SR) % 1) - 1, a, a * 1.6) * env(d, .08 + .1 * R.random(), .4) for f, a in ((240, 750), (290, 820), (330, 900), (205, 700), (380, 980))) * .5
ding = lambda: lay(1.2, (0, sum(np.sin(2 * np.pi * q * tl(1.1)) * g for q, g in ((1760, 1), (4400, .3), (2640, .3))) * np.exp(-tl(1.1) * 5)))
tick = lambda f=1800: bp(nz(.05), f * .6, f * 1.5) * np.exp(-tl(.05) * 110) * 2
def wind(d, lo=250, hi=1400): return bp(nz(d), lo, hi) * np.clip(.75 + .3 * wob(d, 2)[:int(d * SR)], .1, 2)
# ---------------- engines: kind -> harmonics, roughness, brightness
EK = {'nan': (((.5, .6), (1, 1), (1.5, .35), (2, .5), (3, .25), (4, .12)), .30, 1100, .18), 'chad': (((.5, .5), (1, 1), (1.5, .6), (2, .9), (2.5, .5), (3, .7), (4, .5), (5, .4), (6, .3)), .25, 4200, .0), 'tony': (((.5, .9), (1, 1), (1.5, .5), (2, .45), (3, .2)), .55, 900, .12), 'bus': (((.5, 1), (1, 1), (1.5, .7), (2, .5), (3, .3)), .7, 750, .14), 'mon': (((.25, .7), (.5, 1), (1, 1), (1.5, .8), (2, .7), (2.5, .5), (3, .5), (4, .35), (5, .2)), .6, 2300, .10)}
def engine(k, d, pts):   # pts: [(time, firing Hz)]
    H, rough, br, put = EK[k]; f = np.interp(tl(d), [p[0] for p in pts], [p[1] for p in pts]) * (1 + .008 * wob(d, 18)[:int(d * SR)]); ph = 2 * np.pi * np.cumsum(f) / SR; x = sum(a * np.sin(ph * h + h * 2.3) for h, a in H); x = np.tanh(x * 1.2) + rough * bp(nz(d), 120, 1500) * (.4 + .6 * np.sin(ph * .5)) ** 2; x = x * (1 - put + put * np.sign(np.sin(ph * .25))); return lp(x, br) * env(d, .12, .25)
def roll(d, k=1.): return (bp(nz(d), 70, 420) * .9 + bp(nz(d), 500, 2400) * .25) * k * env(d, .1, .2)
def trolley(d, v=1.): return lay(d, (0, bp(nz(d), 300, 2600) * .35 * env(d, .1, .2)), *[(q + R.uniform(0, .03), metal(.09, 5, 1100, 5200) * R.uniform(.3, 1)) for q in np.arange(0, d - .15, .085 / v)]) * (1 + .3 * wob(d, 9)[:int(d * SR)])
def eng(k, a, b, pts, g, pan=0, rl=.05):   # pts in seconds from a
    d = b - a; add('car', a, engine(k, d, pts), g, pan); rl and add('car', a, roll(d), rl)
c = I['cuts']
# cold open
eng('bus', 0, 3.3, [(0, 34), (2.2, 42), (3.3, 46)], .12); add('fx', .1, creak(1.1, 130, 200), .35); add('fx', 1.4, creak(1.3, 160, 320), .4); add('fx', .5, people(1.2, .8), .05)
add('fx', 3.3, hiss(1.9), .10); add('fx', 3.3, wind(2.1, 90, 400), .10); add('fx', F_('o3') - 1.0, thump(.4), .35)
for i, q in enumerate((S_('o4') + .1, S_('o4') + 1.75, S_('o4') + 2.55)): add('fx', q, thump(.35 + .3 * i), .3 + .16 * i); add('fx', q, creak(.6, 160 - 30 * i, 420 - 50 * i), .18)
add('fx', S_('o6') + 1.0, ding(), .10, .1); add('fx', F_('o6') - .5, boom(1.4, 32, 40), .5)
# meet them
eng('nan', S_('m1') - .5, S_('m2') - .6, [(0, 30), (3, 31), (8, 30)], .085, -.1, 0); add('fx', S_('n1') - .3, squeak(.14, 700), .05)
eng('chad', S_('m2') - .5, S_('m3') - .6, [(0, 60), (.3, 190), (.8, 75), (1.3, 230), (2.0, 80), (2.6, 260), (3.2, 90), (4.5, 62), (5.3, 62)], .10, .1, 0)
eng('tony', S_('m3') - .5, S_('m4') - .6, [(0, 27), (7, 27)], .06, 0, 0); eng('bus', S_('m4') - .5, S_('m5') - .6, [(0, 22), (8, 22)], .10, 0, 0); add('fx', S_('k1') - .5, bp(nz(.5), 1500, 7000) * env(.5, .01, .35), .09); add('fx', F_('k1') + .1, ding(), .08)
add('fx', S_('m5') - .3, trolley(1.2, .6) * env(1.2, .05, .7), .10); add('fx', S_('m5') + 2.0, metal(.4, 6, 700, 3000), .15); add('fx', S_('m6') + .2, quack(360, .2), .22, .1); add('fx', F_('m6') - .2, quack(330, .24), .25, .1)
# round 1
def go(k, a, b, f0, f1, at=None, g=.1, kk=.3, two=.25): eng(k, a, b, [(0, f0), ((at or b) - a, f1), (b - a + .01, f1 * .92)], g); at and (add('fx', at, thump(kk), .5 * (.5 + kk)), add('fx', at + two, thump(kk * .8), .42 * (.5 + kk)), add('fx', at + .05, rattle(.35, kk), .18))
go('nan', c[24] - .2, 72.3, 34, 42, 69.1, .09, .15, .22); go('tony', 72.3, 76.9, 30, 36, 73.1, .08, .3, .3); add('fx', 73.1, metal(.5, 6, 600, 2000), .12); go('bus', 76.9, S_('a5') - .5, 26, 34, 77.9, .12, .45, .5); add('fx', S_('a4') + 2.5, ding(), .16); add('fx', F_('a4') + .25, ding(), .13)
add('car', S_('a5') - .6, trolley(1.4, 1.2), .15); add('fx', E['DH'], thump(.3), .5); add('fx', E['DH'] + .05, whoosh(.9, 300, 2500), .35); add('fx', E['DH'] + .1, lay(1.3, (0, rattle(1.0, .5))), .2); add('fx', E['DH'] + 2.3, thump(.35), .5); add('fx', E['DH'] + 2.35, rattle(.6, .8), .35); add('car', E['DH'] + 2.3, trolley(1.9, .8), .11)
eng('chad', S_('a6') - .5, S_('a7') - .4, [(0, 62), (.4, 200), (.9, 80), (1.3, 240), (1.9, 90), (2.3, 280), (3.0, 95), (3.9, 66)], .12, 0, 0); eng('chad', F_('a7') - .1, E['HITC'] + .05, [(0, 90), (.35, 260), (.36, 190), (.9, 330), (1.55, 400)], .17, 0, .12); add('fx', F_('a7') - .1, bp(nz(.8), 900, 3200) * env(.8, .05, .4), .12)
add('fx', E['HITC'], crash(1.), .95); add('fx', E['HITC'] + 1.0, metal(.9, 12, 200, 1400), .35); add('fx', E['HITC'] + 1.55, thump(.9), .7); add('fx', E['HITC'] + 1.7, rattle(.9, 1.), .3)
for i, q in enumerate(E['HITC'] + 1.9 + np.array([0, .42, .74, .98, 1.16, 1.3])): add('fx', q, thump(.1) * .8 ** i, .35, -.3 - .08 * i)   # the wheel bounces away
add('fx', S_('a8') + .1, bp(nz(2.6), 2500, 9000) * env(2.6, .1, 1.5), .04); add('fx', F_('c3') + .05, metal(.5, 5, 300, 1200), .22); add('fx', S_('a9') + 1.9, lay(.9, *[(i * .16, tick(2400)) for i in range(5)]), .25)
# the bump grows
for k, g in (('b1', .5), ('e1', .6), ('f1', .7), ('g1', .8), ('h1', 1.0)): q = S_(k) - .5; add('fx', q, lay(3., (0, lp(nz(2.0), 160) * env(2.0, .3, .5) * 2.2), (1.9, boom(1.1, 30, 50))), .55 * g); add('fx', q + .1, creak(1.7, 90, 260), .25 * g)
# round 2
eng('bus', S_('b2') - .5, 116.2, [(0, 26), (2.4, 44), (3.2, 60), (4.6, 30)], .14); add('fx', E['BJ'], thump(.6), .7); add('fx', E['BJ'] + .1, people(1.6), .16); add('fx', E['BJ'] + .1, whoosh(1.0, 200, 1800), .35); add('fx', E['BJ'] + 1.05, thump(1.1), .95); add('fx', E['BJ'] + 1.1, rattle(.9, 1.), .3)
go('tony', 116.2, 118.9, 34, 46, E['CO'] - .05, .10, .5, .3); add('fx', E['CO'] + .1, whoosh(1.0, 400, 3000), .35); add('fx', 118.9, wind(2.4, 400, 2200) * env(2.4, .3, .3), .14); add('fx', 118.9, np.sin(2 * np.pi * np.cumsum(np.linspace(1900, 520, int(2.7 * SR))) / SR) * env(2.7, .2, .1), .05); add('fx', E['CL'], lp(nz(.5), 900) * np.exp(-tl(.5) * 13) * 2.2, .55); add('fx', E['CL'], squeak(.2, 500), .15)
add('fx', F_('b6') - .25, tick(1500), .5); add('fx', F_('b6') - .1, hiss(4.2), .20); add('car', F_('b6') - .05, trolley(E['DJ'] - F_('b6') + .05, 1.8), .17); add('fx', E['DJ'], thump(.4), .5); add('fx', E['DJ'], whoosh(1.3, 300, 2600), .35); add('fx', E['DJ'] + 1.3, thump(.5), .55); add('fx', E['DJ'] + 1.35, rattle(.8, 1.), .35); add('car', E['DJ'] + 1.4, trolley(1.0, 1.6), .14)
go('nan', F_('b7') + .5, S_('n3') - .3, 30, 33, S_('b8') + .5, .10, .12, .7); add('fx', F_('b9') - .3, quack(300, .34), .28, .1)
# round 3
eng('nan', S_('e2') - .5, S_('e3') - .5, [(0, 44), (2, 52), (3.8, 50)], .12, 0, .03); eng('tony', S_('e3') - .4, S_('e5') - .7, [(0, 26), (3, 27), (4, 36), (9, 40)], .08); add('fx', S_('e3') + 1.9, ding(), .09); add('car', S_('e4') - .2, trolley(6.0, 1.1), .09)
eng('bus', S_('e5') - .6, S_('e6') + .3, [(0, 30), (1.4, 46), (2.6, 50), (3.4, 26), (4.5, 20)], .15); add('fx', S_('e5') + .9, thump(.7), .6); add('fx', F_('e5') - .3, metal(1.1, 12, 160, 900), .4); add('fx', F_('e5') - .2, lp(nz(1.0), 700) * env(1., .02, .6), .5)
for q in np.arange(S_('e6'), S_('e9') + .5, 1.55): add('fx', q, creak(1.2, 110 + 30 * np.sin(q), 190 + 40 * np.sin(q)), .30)
add('fx', S_('k2') - .5, ding(), .14); add('fx', S_('e7') + 1.4, lay(3.4, *[(R.uniform(0, 3.0), lp(nz(.09), 500) * np.exp(-tl(.09) * 40) * 2) for _ in range(46)]), .28); add('fx', S_('e8') - .3, creak(2.0, 120, 330), .45); add('fx', S_('e9') + .3, creak(2.1, 180, 620), .6); add('fx', S_('e9') + .9, people(1.6, 1.), .12)
add('fx', E['SN'], crash(1.), 1.); add('fx', E['SN'], np.sign(np.sin(2 * np.pi * 70 * tl(.4))) * np.exp(-tl(.4) * 14), .25); add('fx', E['SN'] + .45, thump(1.), .8); add('fx', E['SN'] + 1.1, thump(.8), .6); add('fx', E['SN'] + .9, rattle(1.3, 1.), .3); add('fx', S_('k3') - .45, ding(), .14); add('fx', F_('k3') + .1, metal(.5, 5, 500, 1800), .2)
add('car', S_('e10') - .1, roll(3.6) * env(3.6, .3, 1.5), .10); add('fx', S_('e10') + 2.9, quack(360, .2), .2); add('fx', F_('e11') - .5, lay(.8, (0, quack(360)), (.28, quack(330, .22))), .25)
# round 4: Chad is back
eng('mon', S_('f2') - .6, S_('f5') - .6, [(0, 22), (1.6, 30), (3.0, 52), (3.6, 34), (4.2, 74), (5.0, 36), (6.3, 66), (7.0, 40), (8.7, 62), (9.6, 72), (10.6, 40)], .19, .05, .08); add('fx', E['OVR'] - .4, metal(1.2, 16, 150, 1600), .5); add('fx', E['OVR'] - .4, crash(.8), .6); add('fx', E['OVR'] + .7, glass(), .25)
add('fx', S_('f5') + .1, bp(nz(.5), 2000, 8000) * env(.5, .02, .3), .12); add('fx', F_('f5') - .15, squeak(.18, 1200), .2)
eng('mon', S_('f6') - .5, S_('f7') - .5, [(0, 40), (1.0, 76), (1.9, 84), (2.0, 110), (3.3, 104), (3.7, 60), (5.4, 44)], .20, 0, .06); add('fx', S_('f6') + 2.9, thump(1.2), .95); add('fx', S_('f6') + 3.35, thump(.8), .6)
add('fx', F_('f7') - .1, hiss(E['HEDT'] - F_('f7') + .5), .22); add('car', F_('f7'), trolley(1.4, 2.0), .17); add('fx', E['HEDT'] - 2.0, whoosh(1.7, 300, 2600), .4); add('fx', E['HEDT'], bp(nz(.9), 1200, 7000) * np.exp(-tl(.9) * 6), .5); add('fx', E['HEDT'] + .15, rattle(.9, .9), .3); add('fx', E['HEDT'] + .9, lay(1., (0, thump(.3))), .4)
eng('nan', S_('f9') - 1.0, S_('n4') - .3, [(0, 52), (1.6, 48), (2.2, 30), (3, 29)], .11, 0, .03); add('fx', S_('f9') + .8, creak(.5, 500, 300), .16)
eng('tony', E['TU'] - 2.2, E['TS'] + .2, [(0, 28), (1.9, 26), (2.0, 26), (2.5, 44), (3.3, 40), (4.3, 56), (6.0, 38), (8.0, 24), (8.6, 20)], .15); add('car', E['TS'] + .7, roll(E['TC'] - E['TS'] - .7) * np.linspace(.1, 1, int((E['TC'] - E['TS'] - .7) * SR)) ** 1.6, .5); add('fx', E['TS'] + .9, creak(1.4, 200, 120), .2); add('fx', E['TC'], crash(.95), .95)
add('fx', F_('f15') - 2.2, cheer(3.4, 1.), .5); add('fx', F_('f15') - 2.2, lay(2.4, *[(.1 * i * i * .5, lp(nz(.12), 3000) * np.exp(-tl(.12) * 30)) for i in range(5)]), .5)
# round 5
eng('mon', S_('g2') - .4, S_('g4') - .5, [(0, 24), (4.0, 24), (4.8, 60), (6.2, 88), (7.0, 96), (7.4, 120), (8.6, 112), (9.2, 60), (10.6, 40)], .19, 0, .05); add('fx', S_('g3') + 4.0, thump(1.3), .9); add('fx', S_('g3') + 4.4, thump(.9), .6)
for i in range(12): add('fx', S_('g4') + 1.5 + i * .13, metal(.16, 5, 500, 2600), .14, -.5 + i * .09)
add('fx', F_('d2') + .05, ding(), .10); x = E['DL']; add('fx', x - .9, lay(.8, *[(i * .25, tick(1300)) for i in range(3)]), .5); add('fx', x - .2, hiss(3.2), .42); add('fx', x - .2, lp(nz(2.6), 300) * env(2.6, .1, 1.1), .8); add('car', x - .1, trolley(1.6, 2.6), .22); add('fx', x + 1.35, boom(1.0, 34, 60), .6); add('fx', x + .9, whoosh(1.7, 250, 3200), .6); add('fx', x + 4.1, hiss(3.5) * np.linspace(1, 0, int(3.5 * SR)) ** 1.5, .12)
for q in (S_('g8') - .4, S_('g8') + .35, S_('g8') + 1.1, S_('g8') + 1.9): add('fx', q, lay(.4, *[(i * .045, np.sin(2 * np.pi * 4300 * tl(.03)) * np.hanning(int(.03 * SR))) for i in range(5)]), .05, .4)   # crickets
add('fx', S_('g9') - 1.0, lp(nz(.5), 1500) * np.exp(-tl(.5) * 12) * 2, .5); add('fx', S_('g9') + .9, hiss(2.0), .07)
eng('nan', S_('g10') - .5, S_('g10') + 2.5, [(0, 56), (3, 50)], .11, 0, .02); add('fx', F_('g10') - .5, lay(1.2, *[(i * .3, bp(nz(.16), 500, 2200) * np.hanning(int(.16 * SR))) for i in range(4)]), .25); eng('nan', E['GOD'], S_('h1') - .7, [(0, 30), (1.5, 60), (3.3, 104), (5.8, 112)], .14, 0, .14); add('fx', E['GOD'] + 1.0, wind(4.2, 300, 2200) * np.linspace(0, 1, int(4.2 * SR)), .20)
# the final
eng('mon', S_('h2') - .5, S_('c5') - .3, [(0, 26), (2, 26), (2.5, 66), (3.0, 30), (7.5, 26)], .15, .1, 0); eng('nan', S_('h2') + 4.4, S_('c5') - .3, [(0, 30), (3, 30)], .08, 0, 0)
a = F_('c5'); z = E['CF']; eng('mon', a, z, [(0, 30), (.5, 84), (1.9, 104), (4.0, 96), (7.0, 84), (9.5, 70), (z - a - 1.6, 46), (z - a, 28)], .22, 0, .05); add('fx', a + .1, bp(nz(1.6), 800, 3000) * env(1.6, .05, .7), .14); add('fx', z - .9, creak(.9, 300, 160), .25)
d = E['CB'] - z; add('fx', z, np.sin(2 * np.pi * np.cumsum(np.linspace(1500, 260, int(d * SR))) / SR) * env(d, .1, .05), .05); add('car', z, roll(d) * np.linspace(.05, 1, int(d * SR)) ** 1.5, .7); add('car', z + .2, wind(d - .2, 250, 2400) * np.linspace(0, 1, int((d - .2) * SR)) ** 1.5, .4); add('fx', E['CB'], crash(1.15), 1.1); add('fx', E['CB'] + .1, boom(2.2, 26, 50), .8)
for i, q in enumerate(E['CB'] + .7 + np.array([0, .5, .9, 1.2, 1.42])): add('fx', q, thump(.25) * .82 ** i, .4, .3 + .1 * i)
add('fx', F_('h7') - 1.1, lay(1.6, (0, metal(.7, 6, 200, 900)), (.5, metal(.5, 5, 400, 1500))), .3); add('fx', S_('h7') + 1.0, bp(nz(4.0), 2500, 9000) * env(4., .3, 2.), .035)
eng('nan', S_('h8') - .5, S_('h9') - .3, [(0, 30), (5, 30)], .09, 0, 0)
for i, q in enumerate(np.arange(S_('h10') - .35, S_('i2') + .2, .36)): add('fx', q, tick(2300 if i % 2 else 1700), .55)   # the indicator
eng('nan', S_('i1') - .3, S_('i2') - .3, [(0, 30), (1, 42)], .10, 0, .04); eng('nan', S_('i4') - .3, S_('j1') + 1.0, [(0, 40), (2, 52), (4, 54), (7, 34)], .10, 0, .05); add('fx', S_('i2') + .2, lay(.9, *[(i * .2, tick(2400)) for i in range(4)]), .2)
add('fx', S_('i5') - .1, cheer(3.6, 1.3), .55); add('fx', S_('i5') - .1, lay(1.5, *[(.16 * i, lp(nz(.12), 3000) * np.exp(-tl(.12) * 30)) for i in range(5)]), .5)
# the shop: something is falling
add('fx', S_('j1') + .2, lay(1.2, (0, metal(.6, 4, 1400, 2600)), (.16, metal(.6, 4, 1800, 3200))), .16); d = E['LD'] - F_('n5') - .1; add('fx', F_('n5') + .1, np.sin(2 * np.pi * np.cumsum(np.linspace(2000, 420, int(d * SR))) / SR) * env(d, .3, .03) * np.linspace(.2, 1, int(d * SR)), .09); add('fx', E['LD'], thump(1.), .9); add('fx', E['LD'] + .03, rattle(1.0, 1.), .45); add('fx', F_('n5') + .25, people(.1), 0)
add('fx', S_('j2') - .2, ding(), .10); add('fx', S_('j2') + .2, trolley(2.0, .6), .09); add('fx', S_('j2') + 1.1, metal(.5, 5, 900, 2600), .15); add('fx', S_('j3') + 1.35, quack(380, .18), .22); add('fx', F_('j3') + .5, lay(.9, (0, quack(360)), (.3, quack(330, .2))), .25); eng('nan', F_('j3') - .5, END - .4, [(0, 40), (7, 40)], .045, 0, .02)
# birds over the village, but not in space
add('car', 0, lp(nz(END), 500) * np.clip(.7 + .4 * np.interp(tl(END), np.arange(0, END + 2, 1.5), R.standard_normal(len(np.arange(0, END + 2, 1.5)))), .15, 2), .022)
[add('car', 252.75 + i * .5, lay(.7, *[(j * .1, np.sin(2 * np.pi * np.cumsum(np.linspace(f, f * 1.15, int(.07 * SR))) / SR) * np.hanning(int(.07 * SR))) for j in range(3)]), .05, .5) for i, f in enumerate((4100, 3600, 4300))]   # the village without the jingle
for q in np.arange(1, END, 1.35):
    if R.random() < .55 and not (3.2 < q < 5.4 or S_('g9') - 1.2 < q < F_('g9') + .6): f = R.uniform(3200, 5200); n = R.integers(2, 6); add('car', q + R.random(), lay(.7, *[(i * .09, np.sin(2 * np.pi * np.cumsum(np.linspace(f, f * R.uniform(.8, 1.25), int(.06 * SR))) / SR) * np.hanning(int(.06 * SR))) for i in range(n)]), .014, R.uniform(-.8, .8))
# ---------------- the ice cream jingle: our own little tune on bells. It plays whenever Tony is about
JT = [7, 4, 7, 9, 7, None, 4, None, 5, 2, 5, 7, 5, None, 2, None, 4, 0, 4, 7, 12, None, 9, 7, 5, 7, 4, 2, 0, None, None, None]
def bell(f, d=.5): x = tl(d); return (np.sin(2 * np.pi * f * x) + .5 * np.sin(2 * np.pi * f * 2.76 * x) * np.exp(-x * 8) + .28 * np.sin(2 * np.pi * f * 5.4 * x) * np.exp(-x * 14)) * np.exp(-x * 6)
def jingle(a, b, g, skip=None, die=None):
    q = a; n = 0
    while q < b:
        sl = 0 if die is None else max(0, min(1, (q - die) / (b - die))); m = JT[n % 32]
        if m is not None and not (skip and skip[0] < q < skip[1]): f = hz(79 + m) * 2 ** (-sl * 8 / 12); add('fx', q, lp(hp(bell(f), 500), 6500), g * (1 - .4 * sl), .1)
        n += 1; q += .172 * (1 + 2.2 * sl ** 1.5)
jingle(S_('m3') - .5, S_('m4') - .7, .15); jingle(72.3, 76.8, .15, (73.05, 73.6)); add('fx', 73.1, bp(nz(.3), 1500, 7000) * env(.3, .01, .1), .12); jingle(116.0, 118.8, .15); jingle(S_('e3') - .4, S_('e5') - .7, .11); jingle(S_('f10') - .3, S_('f14') - .35, .16, None, E['TC']); add('fx', S_('f14') - .3, lay(.6, (0, bell(hz(62), .5)), (.02, metal(.3, 4, 300, 900) * .5)), .2)
# ---------------- the band
NOTE = {}
def note(kind, m, d):
    k = (kind, m, round(d, 2))
    if k in NOTE: return NOTE[k]
    x = tl(d); f = hz(m); ad = lambda a, r: np.clip(x / a, 0, 1) * np.clip((d - x) / r, 0, 1)
    if kind == 'tuba': s = np.tanh(sum(np.sin(2 * np.pi * f * h * x) / h ** 1.1 for h in (1, 2, 3, 4)) * 1.2) * ad(.015, .05) * np.exp(-x * 3)
    elif kind == 'pizz': s = sum(np.sin(2 * np.pi * f * h * x) / h ** 1.2 * np.exp(-x * (7 + 4 * h)) for h in (1, 2, 3, 4, 5)) * np.clip(x / .003, 0, 1) * np.clip((d - x) / .02, 0, 1)
    elif kind == 'clar': s = sum(np.sin(2 * np.pi * f * h * (x + .0006 * np.sin(2 * np.pi * 5.2 * x) / 5 * np.clip(x / .2, 0, 1))) * g for h, g in ((1, 1), (3, .42), (5, .2), (7, .1))) * ad(.02, .05) * .8
    elif kind == 'brass': s = lp(sum((2 * ((f * u * x) % 1) - 1) for u in (.997, 1.003)), 2600) * ad(.02, .06) * .6
    elif kind == 'pad': s = lp(sum((2 * ((f * u * x) % 1) - 1) for u in (.995, 1, 1.006)), 900) * ad(d * .3, d * .3) * .4
    elif kind == 'glock': s = bell(f * 2, d)
    elif kind == 'gtr': s = lp(np.tanh(sum((2 * ((f * u * x) % 1) - 1) for u in (.998, 1.002, 1.498)) * 2.2), 2400) * ad(.005, .04) * .5
    NOTE[k] = s; return s
kick = np.sin(2 * np.pi * (46 * tl(.22) + 95 * (1 - np.exp(-tl(.22) * 40)) / 40)) * np.exp(-tl(.22) * 14); snare = bp(nz(.16), 700, 6000) * np.exp(-tl(.16) * 26) + .5 * np.sin(2 * np.pi * 190 * tl(.16)) * np.exp(-tl(.16) * 30); hat = hp(nz(.05), 7000) * np.exp(-tl(.05) * 80); wood = np.sin(2 * np.pi * 880 * tl(.09)) * np.exp(-tl(.09) * 50)
MAJ, MIN = (0, 4, 7), (0, 3, 7); PR = {'maj': [(0, MAJ), (-3, MIN), (5, MAJ), (-5, MAJ), (0, MAJ), (5, MAJ), (-5, MAJ), (0, MAJ)], 'min': [(0, MIN), (0, MIN), (-4, MAJ), (-5, MAJ), (0, MIN), (-4, MAJ), (5, MIN), (-5, MAJ)], 'walk': [(0, MAJ), (5, MAJ), (0, MAJ), (-5, MAJ)]}
MEL = [[2, None, 1, 2, 3, None, 2, None], [3, None, 2, 1, 2, None, None, None], [1, 2, 3, None, 4, None, 3, None], [2, None, 3, 2, 1, None, None, 1], [2, None, 1, 2, 3, None, 4, None], [5, None, 4, 3, 4, None, 3, None], [3, 2, 1, None, 2, None, 4, None], [3, None, None, 1, 3, None, None, None]]
def band(a, b, bpm, key, prog='maj', bass='tuba', lead='clar', comp='pizz', drums=1, g=1., mel=1, oct=0, fade=.0):
    e = 60 / bpm / 2; q = a; n = 0; P = PR[prog]
    while q < b - .05:
        bar = (n // 8) % len(P); st = n % 8; r, ch = P[bar]; v = g * (1 if not fade else min(1, (b - q) / fade)); tone = lambda i: key + r + ch[i % 3] + 12 * (i // 3)
        if st in (0, 4): add('music', q, note(bass, tone(0) - 24 + (0 if st == 0 else 7 if ch[2] == 7 else 0), e * 1.7), .34 * v)
        if st in (2, 6) and comp: [add('music', q, note(comp, tone(i), e * 1.2), .13 * v, -.35) for i in (1, 2, 3)]
        if drums and st in (0, 4): add('music', q, kick, .40 * v * min(1, drums))
        if drums and st in (2, 6): add('music', q, snare, .16 * v * min(1, drums), .1)
        if drums > 1 and st % 2: add('music', q, hat, .13 * v, .35)
        if drums > 1.5 and st in (3, 7): add('music', q, kick, .25 * v)
        if mel and lead:
            m = MEL[(n // 8) % 8][st]; on = (n // 64) % 2 == 0 or mel > 1
            if m is not None and on: nx = next((j for j in range(1, 5) if st + j >= 8 or MEL[(n // 8) % 8][(st + j) % 8] is not None), 2); add('music', q, note(lead, tone(m) + 12 * oct, min(nx, 3) * e * .95), .17 * v, .3)
        q += e; n += 1
def sting(at, ms, kind='brass', d=.9, g=.14): [add('music', at, note(kind, m, d), g) for m in ms]
def wah(at, key=58, g=.24):   # sad trombone
    for i, (m, d) in enumerate(((key, .34), (key - 1, .34), (key - 2, .34), (key - 3, 1.1))): x = tl(d); f = hz(m) * (1 + (.03 * np.sin(2 * np.pi * 5.5 * x) if i == 3 else 0)); s = lp(2 * ((np.cumsum(np.ones(len(x)) * f) / SR) % 1) - 1, 1100 + 700 * (i < 3)); add('music', at + i * .37, s * env(d, .03, .12 if i < 3 else .5), g)
band(.0, S_('o5') - .5, 126, 60, drums=2, mel=2, lead='brass', g=.95); sting(S_('o5') - .45, (48, 60, 64, 67, 72), d=1.1); band(S_('o5') + 1.2, F_('o6') - 1.5, 100, 60, 'walk', drums=0, mel=0, g=.8); sting(F_('o6') - .5, (41, 48, 53, 56), d=1.3, g=.16)
band(S_('m1') - .55, S_('m2') - .6, 96, 65, 'walk', drums=0, mel=2, lead='clar', g=.9); band(S_('m2') - .5, S_('m3') - .6, 128, 52, 'min', bass='gtr', lead=None, comp='gtr', drums=2, g=.55); band(S_('m4') - .5, S_('m5') - .6, 92, 60, 'walk', bass='tuba', lead=None, drums=.6, g=.9); band(S_('m5') - .5, S_('m6') - .5, 140, 62, 'maj', lead='clar', drums=1.2, mel=2, g=.9); sting(S_('m6') - .2, (48, 55, 60, 63), 'pad', 3.4, .20)
band(S_('a1') - .5, 72.1, 116, 60, drums=1.2, mel=2, g=.85); band(76.9, S_('a5') - .7, 104, 60, 'walk', drums=.6, mel=0, g=.85); band(S_('a5') - .6, S_('a6') - .5, 138, 62, drums=1.2, mel=2, g=.85); band(S_('a6') - .5, S_('a7') - .3, 128, 52, 'min', bass='gtr', lead=None, comp='gtr', drums=2, g=.62)
d = E['HITC'] - S_('a7') - .2; add('music', S_('a7') - .1, note('pad', 45, d) + note('pad', 51, d), .22); [add('music', q, wood, .3) for q in np.arange(S_('a7') + .1, E['HITC'] - 1.6, .5)]; wah(S_('a8') + .15); band(S_('a9') - .1, S_('b1') - .6, 108, 60, 'walk', drums=0, mel=0, g=.8)
band(S_('b1') - .4, S_('b2') - .5, 118, 61, drums=1.2, mel=2, g=.85); d = E['BJ'] - S_('b2') + .4; add('music', S_('b2') - .4, note('pad', 49, d) + note('pad', 56, d), .2); band(E['BJ'] + .05, 116.0, 150, 61, drums=2, mel=2, lead='brass', g=.9); band(S_('b5') - .1, S_('b6') - .3, 92, 61, 'walk', drums=.6, mel=2, lead='glock', g=.8); band(S_('b6') - .2, F_('b6') - .2, 118, 61, 'walk', drums=0, mel=0, g=.8); band(F_('b6'), S_('b8') - .6, 168, 61, drums=2, mel=2, lead='brass', g=.9); band(S_('b8') - .5, F_('b9') - 1.0, 92, 65, 'walk', drums=.5, mel=2, g=.85)
band(S_('e1') - .4, S_('e3') - .5, 120, 62, drums=1.3, mel=2, g=.85); band(S_('e5') - .6, F_('e5') - .2, 126, 62, 'min', drums=1.3, mel=0, g=.85); q = S_('k2') + .2
[add('music', x, wood, .22) for x in np.arange(S_('e6') - .2, S_('e7') - .3, 1.0)]; band(S_('e7') - .1, F_('e7') + .5, 112, 62, 'walk', drums=.6, mel=0, comp='pizz', g=.85); d = E['SN'] - S_('e8') + .2; x = tl(d); [add('music', S_('e8') - .2, np.sin(2 * np.pi * np.cumsum(hz(m) * 2 ** (x / d * 7 / 12)) / SR) * (x / d) ** 1.3 * np.clip((d - x) / .05, 0, 1), .14) for m in (50, 57, 62, 65)]; wah(F_('e11') - .05, 57); band(S_('e10') - .2, F_('e10') + .1, 100, 62, 'walk', drums=.5, mel=0, g=.8)
band(S_('f1') - .1, F_('f1') - 1.4, 122, 63, drums=1.3, mel=2, g=.85); add('music', S_('f2') - .3, note('pad', 39, 3.2) + note('pad', 46, 3.2), .28); band(S_('f3') - .2, S_('f5') - .6, 136, 51, 'min', bass='gtr', lead='brass', comp='gtr', drums=2, mel=2, g=.60); band(S_('f5') - .3, F_('f5') - .9, 96, 63, 'walk', drums=0, mel=0, g=.8); band(S_('f6') - .5, S_('f7') - .4, 140, 51, 'min', bass='gtr', lead='brass', comp='gtr', drums=2, mel=2, g=.58); band(S_('f7') - .3, S_('f9') - .8, 160, 63, drums=2, mel=2, lead='brass', g=.85); band(S_('f9') - .6, S_('f10') - .5, 92, 68, 'walk', drums=.4, mel=2, g=.85)
add('music', S_('f12') - .3, note('pad', 50, 3.4) + note('pad', 56, 3.4), .14); q = S_('f15') + 1.1; sting(q, (53, 57, 60, 65, 69), d=.4, g=.13); sting(q + .45, (53, 57, 60, 65, 69), d=.25, g=.13); sting(q + .7, (55, 60, 64, 67, 72), d=1.9, g=.15)
band(S_('g1') - .3, S_('g3') - .2, 126, 64, drums=1.4, mel=2, g=.85); band(S_('g3') - .2, S_('g4') - .5, 142, 52, 'min', bass='gtr', lead='brass', comp='gtr', drums=2, mel=2, g=.58); band(S_('g4') - .3, S_('d2') - .2, 112, 64, 'walk', drums=.6, mel=0, g=.85); q = F_('g5') + .1
while q < E['DL'] + 1.5: add('music', q, snare, .05 + .11 * (q - F_('g5')) / 3); q += .07
sting(E['DL'] + 1.2, (52, 59, 64, 68, 71), d=1.0, g=.14); add('music', E['DL'] + 1.6, sum(note('pad', m, 5.4) for m in (64, 68, 71, 76)), .13); add('music', S_('g9') - .55, sum(note('pad', m, 3.8) for m in (57, 64, 69, 71)), .16); [add('music', S_('g9') - .2 + i * .42, note('glock', m, .9), .05, (-1) ** i * .5) for i, m in enumerate((76, 81, 83, 88, 83, 81, 76))]
band(S_('g10') - .4, S_('g11') - .6, 84, 65, 'walk', drums=.3, mel=2, g=.85); band(S_('g11') - .4, S_('h1') - .9, 176, 65, drums=2, mel=2, lead='brass', g=.85)
d = 5.2; add('music', S_('h1') - .5, sum(note('pad', m, d) for m in (38, 45, 50, 53)), .2); band(S_('h2') - .3, S_('c5') - .2, 104, 62, 'min', lead='clar', drums=.8, mel=2, g=.85); band(S_('h3') - .5, S_('h5') - .3, 150, 62, 'min', lead='brass', drums=2, mel=2, g=.95); d = S_('c7') - S_('h5') - .1; x = tl(d); [add('music', S_('h5') - .3, np.sin(2 * np.pi * np.cumsum(hz(m) * 2 ** (x / d * 5 / 12)) / SR) * (x / d) ** 1.2 * np.clip((d - x) / .05, 0, 1), .13) for m in (62, 65, 69, 74)]
wah(F_('h7') - .05, 56); d = S_('i1') - S_('h8') - .1; add('music', S_('h8') - .2, note('pad', 38, d) + note('pad', 45, d) + note('pad', 53, d), .18); [(add('music', q, kick, .5), add('music', q + .22, kick, .3)) for q in np.arange(S_('h8'), S_('h10') - .6, 1.0)]
[add('music', S_('i1') - .05 + i * .09, note('glock', m, 1.0), .10, -.3 + .15 * i) for i, m in enumerate((60, 64, 67, 72, 76))]; band(S_('i2') - .2, S_('i5') - .5, 112, 65, 'maj', lead='glock', drums=.7, mel=2, g=.85); q = S_('i5') - .15; sting(q, (53, 60, 65, 69), d=.2, g=.14); sting(q + .2, (53, 60, 65, 69), d=.2, g=.14); sting(q + .4, (53, 60, 65, 69), d=.2, g=.14); sting(q + .6, (53, 60, 65, 69, 77), d=2.0, g=.15)
band(S_('j1') - .2, F_('n5') + .0, 92, 65, 'walk', drums=.3, mel=2, g=.85); band(S_('n6') - .1, S_('j3') - .4, 100, 65, 'walk', drums=.5, mel=2, g=.85); band(S_('j3') - .2, END - .9, 120, 65, drums=1.3, mel=2, lead='clar', g=.85); sting(END - .85, (53, 60, 65, 69, 77), d=.8, g=.14)
# ---------------- voice and mix
duck = np.ones(N, np.float32)
for id_, v in V.items():
    s, r = sf.read(f'assets/vo/{id_}.wav'); s = s if s.ndim == 1 else s.mean(1); s = librosa.resample(s.astype(np.float32), orig_sr=r, target_sr=SR); s = hp(s, 100); s = s / (np.sqrt((s[np.abs(s) > .02] ** 2).mean()) + 1e-9) * .13; add('vo', v[0], s, 1.); i = int(v[0] * SR); duck[max(0, i - 2400):i + len(s) + 4800] = .42
k = np.hanning(17); k /= k.sum(); ds = np.convolve(np.pad(duck[::480], 8, 'edge'), k, 'same')[8:-8]; duck = np.interp(np.arange(N) / SR, np.arange(len(ds)) * .01, ds)[:, None]
mix = L['car'] * duck * .85 + L['fx'] * (duck * .95 + .05) * .92 + L['music'] * .50 * duck + L['vo'] * 1.25; mix = np.stack([hp(mix[:, c_], 36) + .35 * hp(mix[:, c_], 2200, 1) for c_ in (0, 1)], 1); mix = np.tanh(mix * 1.25); mix[-int(.35 * SR):] *= np.linspace(1, 0, int(.35 * SR))[:, None]; sf.write('build/pre.wav', (mix * .8).astype(np.float32), SR)
for k in L: sf.write(f'build/bus_{k}.wav', L[k][::2].clip(-1, 1), SR // 2)
r = sp.run(['ffmpeg', '-hide_banner', '-i', 'build/pre.wav', '-af', 'loudnorm=I=-14.5:TP=-2:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(r[r.rindex('{'):]); sp.run(['ffmpeg', '-v', 'error', '-y', '-i', 'build/pre.wav', '-af', f"loudnorm=I=-14.5:TP=-2:LRA=11:linear=true:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']},alimiter=limit=0.78:attack=2:release=40:level=0", '-ar', '48000', 'build/final.wav'], check=True); print(j['input_i'], j['input_tp'], j['input_lra'])
