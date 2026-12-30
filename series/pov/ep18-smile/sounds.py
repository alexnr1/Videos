#!/usr/bin/env python3
"""All effects for this episode, made in code (no credits). usage: python sounds.py  -> assets/sfx/*.mp3"""
import numpy as np, subprocess as sp
from scipy.signal import butter, sosfilt
SR = 48000; rg = np.random.default_rng(16); tm = lambda d: np.arange(int(d * SR)) / SR; nz = lambda d: rg.normal(size=int(d * SR))
def flt(x, lo=None, hi=None, o=2):
    if lo: x = sosfilt(butter(o, lo, 'hp', fs=SR, output='sos'), x)
    if hi: x = sosfilt(butter(o, hi, 'lp', fs=SR, output='sos'), x)
    return x
def add(b, x, t, g=1.): a = int(t * SR); x = x[:max(0, len(b) - a)]; b[a:a + len(x)] += x * g; return b
def room(x, d=.9, mix=.25): n = int(d * SR); ir = flt(rg.normal(size=n), 250, 5200) * np.exp(-np.arange(n) / SR * 5.2 / d); ir /= np.sqrt((ir ** 2).sum()); y = np.fft.irfft(np.fft.rfft(x, len(x) + n) * np.fft.rfft(ir, len(x) + n))[:len(x)]; return x + mix * y
def save(n, x, peak=.8, fade=.02): x = x * peak / abs(x).max(); f = int(fade * SR); x[:240] *= np.linspace(0, 1, 240); x[-f:] *= np.linspace(1, 0, f); sp.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-ar', '44100', '-b:a', '128k', f'assets/sfx/{n}.mp3'], input=x.astype(np.float32).tobytes(), check=True)
E_ = lambda d, a, r: np.minimum(tm(d) / a, 1) * np.exp(-np.maximum(tm(d) - a, 0) / r)
bump = lambda d, f0, f1, r: np.sin(2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-tm(d) * 14)) / SR) * E_(d, .002, r)
knk = lambda f, r=.02, d=.12: bump(d, f * 1.6, f, r) + flt(nz(d), 700, 4500) * E_(d, .001, .006) * .6
ringy = lambda fs, d, r: sum(np.sin(2 * np.pi * f * tm(d) + i) * np.exp(-tm(d) * (r + i * 1.5)) / (1 + i * .4) for i, f in enumerate(fs)) * np.minimum(tm(d) / .002, 1)
# fire: low breath, crackles
d = 8; x = flt(nz(d), 60, 480) * .3 * (1 + .3 * np.sin(2 * np.pi * .4 * tm(d)))
for i in range(90): add(x, flt(nz(.03), 900, 7000) * E_(.03, .0006, .004), rg.uniform(0, d - .1), rg.uniform(.3, 2.2))
save('fire', room(x, .4, .15), .55)
# a real wall clock: tick, tock
x = np.zeros(int(8 * SR))
for i in range(8): add(x, knk(1500 if i % 2 else 1150, .008, .09) + .3 * ringy([2900, 4100], .09, 60), i * 1.0 + .02, 1)
save('clock', room(x, .7, .4), .5)
# rain on a window
d = 8; x = flt(nz(d), 900, 7500) * .16 + flt(nz(d), 200, 900) * .1
for i in range(220): add(x, flt(nz(.02), 1200, 6000) * E_(.02, .0005, .004), rg.uniform(0, d - .1), rg.uniform(.1, .9))
save('rain', room(x, .5, .2), .4)
# steel spoon on teeth, spoon in a bowl
x = np.zeros(int(1.0 * SR)); add(x, knk(2300, .008, .1) + .8 * ringy([3150, 5200, 7600], .5, 14)[:int(.1 * SR)] , 0); add(x, ringy([3150, 5200, 7600], .7, 12), 0, .6); save('clink', room(x, .3, .15), .85)
# fist on a table, bowls jump
x = np.zeros(int(1.4 * SR)); add(x, bump(.5, 190, 62, .09), 0, 2.2); add(x, flt(nz(.2), 200, 2500) * E_(.2, .001, .03), 0, 1.2)
for i, (a, f) in enumerate([(.05, 2100), (.12, 2650), (.2, 1900), (.27, 2400), (.36, 2050), (.47, 2300)]): add(x, ringy([f, f * 1.52, f * 2.3], .4, 16), a, .42 * .82 ** i)
save('slam', room(x, .7, .3), .95)
# ember: spit, small hiss
x = np.zeros(int(1.6 * SR)); add(x, flt(nz(.08), 700, 7000) * E_(.08, .0006, .012), 0, 2.4); add(x, flt(nz(1.0), 3000, 9000) * E_(1.0, .02, .28), .62, .9); save('ember', room(x, .4, .15), .8)
# hand patting cloth
x = np.zeros(int(1.1 * SR))
for i in range(3): add(x, bump(.16, 260, 120, .03) + flt(nz(.16), 250, 1800) * E_(.16, .002, .03) * .8, i * .33, 1 - .2 * i)
save('pat', room(x, .4, .2), .8)
# under the skin: wet, deep, wriggling
d = 2.4; t = tm(d); x = flt(nz(d), 60, 320) * .5 + flt(nz(d), 300, 1300) * (.15 + .3 * np.abs(np.sin(2 * np.pi * 3.7 * t)) ** 3)
for i in range(16): f = 180 + 40 * (i % 5); q = tm(.16); add(x, np.sin(2 * np.pi * np.cumsum(f * (1 + 1.4 * q / .16)) / SR) * np.sin(np.pi * q / .16), .25 + i * .12, .5)
save('wet', room(x, .8, .4), .75, .2)
# a hand stops the pendulum: last tock and silence
x = np.zeros(int(1.0 * SR)); add(x, knk(900, .02, .2), 0, 1.4); add(x, ringy([1300, 2150], .6, 10), .01, .4); save('stopclock', room(x, 1.0, .5), .8)
# bare feet tiptoe
x = np.zeros(int(2.0 * SR))
for i in range(4): add(x, bump(.12, 150, 80, .025) + flt(nz(.12), 200, 1400) * E_(.12, .004, .02) * .4, i * .5 + .05, .8); add(x, flt(np.sin(2 * np.pi * np.cumsum(420 + 160 * np.sin(tm(.22) * 30)) / SR), 300, 1600) * np.sin(np.pi * tm(.22) / .22) ** 2 * (rg.uniform(.6, 1, len(tm(.22)))), i * .5 + .12, .16)
save('tiptoe', room(x, .7, .3), .7)
# the cup: huge break
x = np.zeros(int(2.4 * SR)); add(x, flt(nz(.3), 900, 12000) * E_(.3, .0005, .035), 0, 2.6); add(x, bump(.3, 240, 90, .05), 0, 1.6)
for i in range(26): f = rg.uniform(2100, 6800); add(x, ringy([f, f * 1.47, f * 2.13], .5, 13 + rg.uniform(0, 12)), .0 + .9 * rg.uniform(0, 1) ** 2.2, rg.uniform(.15, .75))
save('smash', room(x, 1.3, .4), .98)
# every muscle: low rumble with a creak
d = 3.0; t = tm(d); e = np.minimum(t / .08, 1) * np.minimum((d - t) / .8, 1); x = flt(nz(d), 30, 150) * 1.2 * e + np.sin(2 * np.pi * np.cumsum(58 + 9 * np.sin(2 * np.pi * 1.6 * t)) / SR) * .5 * e
for i in range(46): add(x, flt(nz(.05), 300, 1700) * E_(.05, .002, .009), rg.uniform(0, 2.2), rg.uniform(.3, 1.1))
save('lock', room(x, .9, .3), .9, .3)
# bed frame rattles for one second
x = np.zeros(int(.7 * SR))
for i in range(7): add(x, knk(330 + 60 * (i % 3), .02, .1) + .4 * ringy([1450, 2300], .1, 40), i * .062, np.exp(-i * .35))
save('rattle', room(x, .6, .3), .8)
# syringe: drop squirt, needle push
x = np.zeros(int(.8 * SR)); add(x, flt(nz(.25), 2500, 9500) * E_(.25, .01, .06), 0, 1); add(x, ringy([4200, 6100], .4, 12), 0, .3); save('squirt', room(x, .4, .2), .6)
# birds and a far cockerel
x = flt(nz(4), 400, 3000) * .012
for i in range(16): f = 2600 + 260 * (i * 5 % 7); q = tm(.11); add(x, np.sin(2 * np.pi * np.cumsum(f + 700 * np.sin(q * 70 + i)) / SR) * np.sin(np.pi * q / .11) ** .8, .1 + i * .23 + .06 * (i % 3), .4 + .2 * (i % 2))
save('birds', room(x, 1.5, .6), .5, .3)
# last drop
def plip(f): d = .22; t = tm(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + .9 * t / d)) / SR) * E_(d, .003, .035)
x = np.zeros(int(1.2 * SR)); add(x, plip(760), .0); save('plip', room(x, 1.2, .6), .8)
# door thrown open, then caught
x = np.zeros(int(1.5 * SR)); add(x, knk(1700, .01, .08), 0, .8); add(x, bump(.4, 150, 55, .08) + flt(nz(.4), 200, 2200) * E_(.4, .002, .04) * .7, .14, 1.7); save('door', room(x, 1.0, .4), .9)
# glass bottle: tap and shimmer
x = np.zeros(int(1.4 * SR)); add(x, ringy([1850, 3920, 5650], 1.2, 5), 0, 1); add(x, ringy([2320, 4800], .9, 7), .12, .5); save('glass', room(x, 1.0, .4), .6)
# a spoonful: sip and swallow, happy
x = np.zeros(int(1.0 * SR)); add(x, flt(nz(.28), 700, 4200) * np.sin(np.pi * tm(.28) / .28) ** 1.5, 0, 1); q = tm(.16); add(x, np.sin(2 * np.pi * np.cumsum(170 + 200 * q / .16) / SR) * np.sin(np.pi * q / .16), .42, .9); save('sip', room(x, .3, .1), .7)
