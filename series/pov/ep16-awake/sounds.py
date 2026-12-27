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
# operating room: air, a machine that breathes for you, faint metal
d = 12; t = tm(d); x = flt(nz(d), 60, 420) * .5 + np.sin(2 * np.pi * 100 * t) * .05 + np.sin(2 * np.pi * 151 * t) * .025
for k in range(3): add(x, flt(nz(1.5), 300, 1900) * np.minimum(tm(1.5) / .35, 1) * np.exp(-np.maximum(tm(1.5) - .7, 0) * 5) * .55, k * 4 + .2); add(x, flt(nz(1.7), 150, 900) * np.minimum(tm(1.7) / .1, 1) * np.exp(-tm(1.7) * 2.2) * .5, k * 4 + 2.0); add(x, np.sin(2 * np.pi * 900 * tm(.05)) * E_(.05, .001, .012) * .5, k * 4 + 1.95)
save('opr', room(x, 1.2, .2), .5)
# drop into a puddle
def plip(f): d = .22; t = tm(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + .9 * t / d)) / SR) * E_(d, .003, .035) + flt(nz(d), 1500, 6000) * E_(d, .001, .01) * .12
x = np.zeros(int(3.72 * SR))
for i in range(6): add(x, plip([720, 860, 650, 790, 910, 700][i]), i * .62 + .02, .9 + .1 * (i % 2))
save('plip', room(x, 1.0, .5), .7)
# steel ring of the blade
d = 1.6; t = tm(d); x = sum(np.sin(2 * np.pi * f * t + i) * np.exp(-t * (2.6 + i * .8)) / (1 + i * .5) for i, f in enumerate([3120, 4710, 6240, 7930, 9580])); x = x * np.minimum(t / .004, 1) + flt(nz(d), 4000, 11000) * E_(d, .1, .07) * .5; save('blade', room(x, .9, .3), .6)
# trolley: wheels over floor joints
d = 6; t = tm(d); x = flt(nz(d), 70, 380) * .5 + flt(nz(d), 1800, 5200) * .035 * (1 + np.sin(2 * np.pi * 3.1 * t))
for i in range(14): add(x, np.sin(2 * np.pi * 120 * np.exp(-tm(.12) * 6) * tm(.12)) * E_(.12, .002, .03) + flt(nz(.12), 900, 5000) * E_(.12, .001, .02) * .5, .1 + i * .42, 1.5); add(x, flt(nz(.1), 1500, 6000) * E_(.1, .001, .015), .21 + i * .42, .5)
save('trolley', room(x, 1.1, .3), .7)
# swing doors: air, thump, two small flaps
d = 2.2; x = flt(nz(d), 80, 700) * np.exp(-((tm(d) - .45) / .22) ** 2) * .4
for a, g in [(.8, 1.6), (1.08, .6), (1.3, .3)]: add(x, np.sin(2 * np.pi * np.cumsum(110 * np.exp(-tm(.4) * 7) + 42) / SR) * E_(.4, .003, .09) + flt(nz(.4), 300, 2600) * E_(.4, .002, .03) * .7, a, g)
save('door', room(x, 1.6, .5), .9)
# sponge on skin, pen on skin
d = 1.6; t = tm(d); x = flt(nz(d), 500, 3600) * (.25 + .75 * np.abs(np.sin(2 * np.pi * 2.2 * t)) ** 1.6) + flt(nz(d), 120, 500) * .5 * np.abs(np.sin(2 * np.pi * 2.2 * t + .4)); save('sponge', x, .7, .1)
d = 1.5; t = tm(d); x = np.zeros(len(t))
for i in range(9): q = tm(.11); add(x, (np.sin(2 * np.pi * np.cumsum(1500 + 500 * np.sin(q * 60 + i) + 900 * q / .11) / SR) * .3 + flt(nz(.11), 2200, 7000) * .5) * np.sin(np.pi * q / .11) ** .7, .06 + i * .145)
save('pen', x, .55)
# the clip: slides off, clatters
d = 1.3; x = flt(nz(d), 1500, 6500) * E_(d, .04, .03) * .4
for a, g, f in [(.0, .7, 1900), (.42, 1.2, 1300), (.55, .7, 1650), (.64, .4, 1450), (.71, .25, 1700)]: add(x, (np.sin(2 * np.pi * f * tm(.09)) + .6 * np.sin(2 * np.pi * f * 2.76 * tm(.09))) * E_(.09, .001, .012) + flt(nz(.09), 900, 7000) * E_(.09, .001, .01), a, g)
save('clip', room(x, .7, .3), .85)
# alarm: three hard beeps, again and again
x = np.zeros(int(4.2 * SR))
for r in range(4):
    for i, f in enumerate([988, 988, 784]): q = tm(.17); add(x, (np.sin(2 * np.pi * f * q) + .5 * np.sin(2 * np.pi * 2 * f * q) + .35 * np.sin(2 * np.pi * 3 * f * q)) * np.minimum(q / .006, 1) * np.minimum((.17 - q) / .02, 1), r * 1.0 + i * .23)
save('alarm', room(x, .9, .35), .8)
# a finger on a glove, a finger on wood
def tap(lo, f): q = tm(.16); return np.sin(2 * np.pi * np.cumsum(f * np.exp(-q * 16) + 70) / SR) * E_(.16, .0015, .035) + flt(nz(.16), lo, 4200) * E_(.16, .001, .012) * .7
save('tap', room(np.pad(tap(500, 210), (0, SR // 3)), .5, .25), .9); save('knock', room(np.pad(tap(900, 420), (0, SR // 3)), .8, .5), .9)
# connector click and the drug running again
d = 1.6; x = np.zeros(int(d * SR)); add(x, flt(nz(.05), 1800, 9000) * E_(.05, .0008, .006), .0, 1.3); add(x, np.sin(2 * np.pi * 1450 * tm(.06)) * E_(.06, .001, .01), .005, .9)
for i in range(9): f = 260 + 60 * (i % 3) + 14 * i; q = tm(.12); add(x, np.sin(2 * np.pi * np.cumsum(f * (1 + .8 * q / .12)) / SR) * np.sin(np.pi * q / .12) * .28, .22 + i * .14)
save('click', room(x, .5, .2), .85)
# a rush of air / a gasp that never gets out
d = 1.2; t = tm(d); x = flt(nz(d), 350, 2400) * np.minimum(t / .5, 1) ** 2 * np.minimum((d - t) / .25, 1) + np.sin(2 * np.pi * np.cumsum(92 + 26 * t) / SR) * .35 * np.minimum(t / .4, 1) * np.minimum((d - t) / .2, 1) * (1 + .5 * np.sin(2 * np.pi * 23 * t)); save('strain', x, .7, .06)
