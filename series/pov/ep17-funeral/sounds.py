#!/usr/bin/env python3
"""All effects for this episode, made in code (no credits). usage: python sounds.py  -> assets/sfx/*.mp3"""
import numpy as np, subprocess as sp
from scipy.signal import butter, sosfilt
SR = 48000; rg = np.random.default_rng(17); tm = lambda d: np.arange(int(d * SR)) / SR; nz = lambda d: rg.normal(size=int(d * SR))
def flt(x, lo=None, hi=None, o=2):
    if lo: x = sosfilt(butter(o, lo, 'hp', fs=SR, output='sos'), x)
    if hi: x = sosfilt(butter(o, hi, 'lp', fs=SR, output='sos'), x)
    return x
def add(b, x, t, g=1.): a = int(t * SR); x = x[:max(0, len(b) - a)]; b[a:a + len(x)] += x * g; return b
def room(x, d=.9, mix=.25): n = int(d * SR); ir = flt(rg.normal(size=n), 250, 5200) * np.exp(-np.arange(n) / SR * 5.2 / d); ir /= np.sqrt((ir ** 2).sum()); y = np.fft.irfft(np.fft.rfft(x, len(x) + n) * np.fft.rfft(ir, len(x) + n))[:len(x)]; return x + mix * y
def save(n, x, peak=.8, fade=.02): x = x * peak / abs(x).max(); f = int(fade * SR); x[:240] *= np.linspace(0, 1, 240); x[-f:] *= np.linspace(1, 0, f); sp.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-ar', '44100', '-b:a', '128k', f'assets/sfx/{n}.mp3'], input=x.astype(np.float32).tobytes(), check=True)
E_ = lambda d, a, r: np.minimum(tm(d) / a, 1) * np.exp(-np.maximum(tm(d) - a, 0) / r)
# rain on umbrellas and grass (day), softer rain (evening), rain far above, through wood and earth
def drops(d, n, lo, hi, g=1.):
    x = np.zeros(int(d * SR))
    for i in range(n): f = rg.uniform(lo, hi); q = tm(.03); add(x, (np.sin(2 * np.pi * f * q) * .6 + flt(nz(.03), 900, 7000) * .5) * np.exp(-q * rg.uniform(120, 320)), rg.uniform(0, d - .04), g * rg.uniform(.15, 1) ** 2)
    return x
d = 12; a = flt(nz(d), 700, 7000) * .10 * (1 + .25 * np.sin(2 * np.pi * .23 * tm(d)))
save('rain', a + drops(d, 900, 260, 900, .55) + drops(d, 1500, 1200, 4200, .22) + flt(nz(d), 60, 300) * .06, .6, .2)
save('rain2', flt(nz(d), 500, 5200) * .10 + drops(d, 500, 900, 3600, .16) + flt(nz(d), 70, 260) * .10 * (1 + .6 * np.sin(2 * np.pi * .17 * tm(d))), .5, .2)
save('under', flt(nz(d), 45, 190) * .5 + flt(drops(d, 260, 90, 240, 1.0), 50, 420) * .5 + np.sin(2 * np.pi * 47 * tm(d)) * .05, .5, .2)
# the lid: hinge creak, then a wooden slam that shakes the box
d = 1.05; t = tm(d); x = np.zeros(int(3.2 * SR)); ph = np.cumsum(26 + 30 * t + 9 * np.sin(2 * np.pi * 2.3 * t)) / SR; cr = np.maximum(0, np.sin(2 * np.pi * ph)) ** 14; cr = flt(cr * (1 + .4 * nz(d)), 380, 3400); add(x, cr * np.minimum(t / .1, 1) * 1.6, 0)
q = tm(1.6); add(x, np.sin(2 * np.pi * np.cumsum(88 * np.exp(-q * 7) + 38) / SR) * np.exp(-q * 4.5) * 2.2 + flt(nz(1.6), 90, 1500) * np.exp(-q * 16) * 1.3 + flt(nz(1.6), 1800, 6000) * np.exp(-q * 60) * .4, .98); add(x, flt(nz(.3), 200, 1400) * E_(.3, .002, .03), 1.13, .5); save('lid', room(x, .7, .25), .95)
# earth landing on the lid, heard from inside
def thud(k): q = tm(1.1); x = np.sin(2 * np.pi * np.cumsum(70 * np.exp(-q * 9) + 34 + k * 3) / SR) * np.exp(-q * 6) * 1.7 + flt(nz(1.1), 60, 520) * np.exp(-q * 13) * 1.1; return add(np.pad(x, (0, SR // 2)), flt(drops(1.0, 60, 300, 1200), 200, 1900) * np.exp(-tm(1.0) * 4) * .8, .10)
save('thud1', thud(0), .95); save('thud2', thud(3), .9)
# two fists on the lid from inside; the same heard from outside
def fist(f): q = tm(.4); return np.sin(2 * np.pi * np.cumsum(f * np.exp(-q * 14) + 62) / SR) * np.exp(-q * 13) * 1.4 + flt(nz(.4), 140, 1900) * E_(.4, .0015, .02)
save('fist', room(np.pad(fist(150), (0, SR // 4)), .3, .4), .95)
# lighter: lid click, two strikes, catch, small flame
d = 6; x = np.zeros(int(d * SR)); click = lambda f: np.sin(2 * np.pi * f * tm(.05)) * E_(.05, .0008, .008) + flt(nz(.05), 2500, 9000) * E_(.05, .0006, .005)
add(x, click(2600), .0, .7); [add(x, flt(nz(.09), 2600, 9500) * E_(.09, .004, .022), a, .9) for a in (.08, .20)]; add(x, flt(nz(.35), 150, 1400) * E_(.35, .03, .09), .31, .7); fl = flt(nz(d - .4), 80, 700) * .055 * (1 + .5 * np.sin(2 * np.pi * 3.1 * tm(d - .4)) * np.sin(2 * np.pi * .9 * tm(d - .4))); add(x, fl, .4); save('zippo', x, .7, .3)
# paper unfolding
d = .8; x = np.zeros(int(d * SR)); [add(x, flt(nz(.05), 1800, 9000) * E_(.05, .002, rg.uniform(.004, .014)), rg.uniform(0, .7), rg.uniform(.2, 1)) for _ in range(34)]; save('paper', x, .6)
# claws in wet earth: heard close, and from below
d = 3.0; x = np.zeros(int(d * SR)); [add(x, flt(nz(.12), 260, 3000) * E_(.12, .02, .03) + flt(nz(.12), 70, 260) * E_(.12, .01, .03) * .9, .03 + i * .208, .7 + .3 * (i % 2)) for i in range(14)]; save('dig', x, .85); save('digin', flt(x, 60, 700), .8)
# a dog breathing and whining a little
d = 2.6; x = np.zeros(int(d * SR)); [add(x, flt(nz(.16), 500, 3200) * np.sin(np.pi * tm(.16) / .16) ** 1.5, .05 + i * .24, .5) for i in range(10)]; q = tm(.5); add(x, (np.sin(2 * np.pi * np.cumsum(880 + 260 * np.sin(np.pi * q / .5)) / SR) + .3 * np.sin(2 * np.pi * 2 * np.cumsum(880 + 260 * np.sin(np.pi * q / .5)) / SR)) * np.sin(np.pi * q / .5) ** 1.2 * .3, 1.2); save('pant', x, .6)
# a heavy shoe in wet grass
q = tm(.45); save('step', room(flt(nz(.45), 160, 1500) * E_(.45, .012, .05) + flt(nz(.45), 1500, 6000) * E_(.45, .03, .05) * .35 + np.sin(2 * np.pi * np.cumsum(80 * np.exp(-q * 10) + 40) / SR) * np.exp(-q * 14) * 1.1, .3, .15), .9)
# spade pushed into the ground
q = tm(.6); save('spade', flt(nz(.6), 700, 5200) * E_(.6, .03, .06) * .9 + np.sin(2 * np.pi * 1880 * q) * np.exp(-q * 16) * .12 + flt(nz(.6), 80, 500) * E_(.6, .02, .05), .85)
# scared breathing inside a small box (nose and mouth, no voice)
def br(d, lo, hi, g): q = tm(d); return flt(nz(d), lo, hi) * np.sin(np.pi * q / d) ** 1.3 * g
d = 6; x = np.zeros(int(d * SR)); 
for i in range(9): add(x, br(.26, 900, 4200, .55) * (1 + .3 * np.sin(2 * np.pi * 17 * tm(.26))), .05 + i * .66); add(x, br(.33, 420, 2300, .75), .34 + i * .66)
save('scared', room(x, .18, .35), .6, .1)
# two crows, far off
def caw(f): q = tm(.34); s = sum(np.sin(2 * np.pi * np.cumsum(f * k * (1 + .12 * np.sin(np.pi * q / .34)) + 26 * np.sin(2 * np.pi * 61 * q)) / SR) / k for k in range(1, 7)); return s * np.sin(np.pi * q / .34) ** .7
d = 2.4; x = np.zeros(int(d * SR)); [add(x, caw(f), a, g) for f, a, g in ((560, .1, 1), (540, .55, .9), (500, 1.35, .5))]; save('crow', room(flt(x, 500, 3800), 1.6, .9), .5)
