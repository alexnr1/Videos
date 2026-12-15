#!/usr/bin/env python3
"""ep07 KUCHISAKE-ONNA: synthesize every SFX + the music bed locally (numpy/scipy, no samples) and mix with the
ElevenLabs Brian voice (vo/*.wav from el_vo.py); SFX toolkit shared with ep05/ep06 -> mix.wav. Every event is timed from shots.json / timeline.json."""
import json, math, re, subprocess
import numpy as np, soundfile as sf

SR = 48000
from script import HOLD
_TL = json.load(open("timeline.json"))
END = round(_TL[-1]["start"] + _TL[-1]["dur"] + HOLD, 2)
N = int(SR * END)
rng = np.random.default_rng(7)
SH = json.load(open("shots.json"))
TL = json.load(open("timeline.json"))
t = np.arange(N) / SR

def env_exp(n, tau):
    return np.exp(-np.arange(n) / (tau * SR))

def lp(x, fc):
    a = math.exp(-2 * math.pi * fc / SR)
    y = np.empty_like(x); acc = 0.0
    # vectorised one-pole via lfilter-like cumulative trick is messy; use scipy if present
    try:
        from scipy.signal import lfilter
        return lfilter([1 - a], [1, -a], x)
    except ImportError:
        for i, v in enumerate(x):
            acc = (1 - a) * v + a * acc; y[i] = acc
        return y

def hp(x, fc):
    return x - lp(x, fc)

def bp(x, lo, hi):
    return lp(hp(x, lo), hi)

def add(buf, sig, at, gain=1.0):
    i = int(at * SR)
    if i >= len(buf): return
    j = min(len(buf), i + len(sig))
    buf[i:j] += gain * sig[:j - i]

# ------------------------------------------------------------------ SFX generators
def boom(dur=2.2, f0=110, f1=32, gain=1.0):
    n = int(dur * SR); tt = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-tt / .12)
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) * env_exp(n, .55)
    s = np.tanh(2.2 * s) * .8
    s += .5 * lp(rng.normal(0, 1, n), 900) * env_exp(n, .05)
    return s * gain

def tick():
    n = int(.05 * SR); tt = np.arange(n) / SR
    s = hp(rng.normal(0, 1, n), 1800) * env_exp(n, .004) * .8
    s += np.sin(2 * np.pi * 2600 * tt) * env_exp(n, .008) * .35
    s += np.sin(2 * np.pi * 420 * tt) * env_exp(n, .012) * .5
    return s

def whoosh(dur=.55, gain=.5):
    n = int(dur * SR); tt = np.arange(n) / SR
    e = np.sin(np.pi * np.clip(tt / dur, 0, 1)) ** 2
    s = bp(rng.normal(0, 1, n), 300, 3000) * e
    return s * gain

def click_claw():
    n = int(.12 * SR); tt = np.arange(n) / SR
    s = hp(rng.normal(0, 1, n), 2500) * env_exp(n, .006)
    s += .6 * np.sin(2 * np.pi * 1700 * tt) * env_exp(n, .01)
    s += .4 * np.sin(2 * np.pi * 760 * tt) * env_exp(n, .02)
    return s

def heartbeat():
    def thump(f, a):
        n = int(.25 * SR); tt = np.arange(n) / SR
        return a * np.sin(2 * np.pi * f * tt * (1 - .3 * tt / .25)) * env_exp(n, .06)
    beat = np.zeros(int(.6 * SR))
    add(beat, thump(58, 1.0), 0)
    add(beat, thump(52, .7), .2)
    return np.tanh(1.5 * beat)

def power_down(dur=.9):
    n = int(dur * SR); tt = np.arange(n) / SR
    f = 30 + 380 * np.exp(-tt / .22)
    s = (2 * ((np.cumsum(f) / SR) % 1) - 1) * (1 - tt / dur)
    return lp(s, 1200) * .5

def riser(dur):
    n = int(dur * SR); tt = np.arange(n) / SR
    e = (tt / dur) ** 2.2
    s = bp(rng.normal(0, 1, n), 200, 6000) * e * .5
    f = 200 + 900 * (tt / dur) ** 2
    s += np.sin(2 * np.pi * np.cumsum(f) / SR) * e * .18
    return s

def typekey():
    n = int(.03 * SR)
    return hp(rng.normal(0, 1, n), 3000) * env_exp(n, .003) * .7

def siren(dur=1.6):
    n = int(dur * SR); tt = np.arange(n) / SR
    f = 620 + 180 * np.sign(np.sin(2 * np.pi * 2.6 * tt))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR)
    return lp(np.tanh(2 * s), 2500) * env_exp(n, .7) * .25


def fire_roar(dur=1.4):
    n = int(dur * SR); tt = np.arange(n) / SR
    e = np.clip(tt / .08, 0, 1) * np.exp(-np.clip(tt - .5, 0, None) / .4)
    s = lp(rng.normal(0, 1, n), 1400) * (1 + .5 * np.sin(2 * np.pi * 13 * tt)) * e
    s += .3 * hp(rng.normal(0, 1, n), 3000) * e * (rng.random(n) > .995)
    return s * .9

def bell():
    n = int(1.2 * SR); tt = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * tt) * a * env_exp(n, d) for f, a, d in ((1320, .5, .5), (2710, .25, .25), (3960, .12, .15))) * .7

def gunshot():
    n = int(1.0 * SR)
    s = rng.normal(0, 1, n) * env_exp(n, .025)
    s = np.tanh(3 * s) * .8 + .6 * lp(rng.normal(0, 1, n), 300) * env_exp(n, .15)
    return s

def ping():
    n = int(.5 * SR); tt = np.arange(n) / SR
    f = 3200 - 1400 * tt / .5
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(n, .12) * .4

def boing(dur=.6):
    n = int(dur * SR); tt = np.arange(n) / SR
    f = 180 + 90 * np.sin(2 * np.pi * 9 * tt) * np.exp(-tt / .25) + 140 * tt
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(n, .22) * .6

def knock():
    n = int(.35 * SR); tt = np.arange(n) / SR
    s = np.sin(2 * np.pi * 110 * tt) * env_exp(n, .05) + .6 * np.sin(2 * np.pi * 230 * tt) * env_exp(n, .03)
    s += .5 * lp(rng.normal(0, 1, n), 1200) * env_exp(n, .012)
    return np.tanh(1.8 * s)

def wind(dur):
    n = int(dur * SR); tt = np.arange(n) / SR
    s = bp(rng.normal(0, 1, n), 250, 900) * (.6 + .4 * np.sin(2 * np.pi * tt / 2.3))
    e = np.clip(tt / .5, 0, 1) * np.clip((dur - tt) / .5, 0, 1)
    return s * e * .3

fx = np.zeros(N)

def reverb_ir(dur, tau, pre=.012):
    n = int(dur * SR); tt = np.arange(n) / SR
    ir = rng.normal(0, 1, n) * np.exp(-tt / tau)
    ir = lp(ir, 3500)
    ir[:int(pre * SR)] = 0
    for d, g in ((.019, .5), (.031, .4), (.047, .32), (.071, .25)):
        ir[int(d * SR)] += g
    return ir / np.sqrt(np.sum(ir ** 2))

def reverb_ir(dur, tau, pre=.012):
    n = int(dur * SR); tt = np.arange(n) / SR
    ir = rng.normal(0, 1, n) * np.exp(-tt / tau)
    ir = lp(ir, 3500)
    ir[:int(pre * SR)] = 0
    for d, g in ((.019, .5), (.031, .4), (.047, .32), (.071, .25)):
        ir[int(d * SR)] += g
    return ir / np.sqrt(np.sum(ir ** 2))

# ==================================================================== ep05 BLACK SHUCK (survival) sounds -- all synthesized
def toll(f=196.0, dur=4.0):
    """a distant church bell striking (3 AM): inharmonic partials, low-passed by distance."""
    n = int(dur * SR); tt = np.arange(n) / SR
    s = sum(a * np.sin(2 * np.pi * f * m * tt) * env_exp(n, d) for m, a, d in ((.5, .5, 2.6), (1, .8, 1.8), (1.19, .4, 1.2), (1.5, .3, .9), (2, .35, .8), (2.74, .2, .5)))
    return lp(s * (1 - np.exp(-tt / .004)), 1800) * .5

def lamp_buzz(dur, seed=1):
    n = int(dur * SR); tt = np.arange(n) / SR
    s = (np.sin(2 * np.pi * 100 * tt) * .5 + np.sin(2 * np.pi * 200 * tt) * .25 + np.sign(np.sin(2 * np.pi * 100 * tt)) * .08)
    return lp(s, 1600) * .3

def crackle(n_=6, seed=2):
    r = np.random.default_rng(seed); n = int(.5 * SR); s = np.zeros(n)
    for _ in range(n_):
        i = r.integers(0, n - 800); m = r.integers(80, 600)
        s[i:i + m] += r.normal(0, 1, m) * env_exp(m, .002)
    return hp(s, 1800) * .8

def pop_fizz():
    n = int(.9 * SR); tt = np.arange(n) / SR
    pop = np.sin(2 * np.pi * 90 * tt * (1 - .5 * tt)) * env_exp(n, .04)
    fizz = hp(rng.normal(0, 1, n), 2500) * env_exp(n, .25) * .35
    return pop + fizz

def footstep(seed=0):
    r = np.random.default_rng(seed); n = int(.18 * SR); tt = np.arange(n) / SR
    s = bp(r.normal(0, 1, n), 300, 3500) * env_exp(n, .025) + np.sin(2 * np.pi * 70 * tt) * env_exp(n, .03) * .6
    return s * .7

def paw_thud(seed=0):
    r = np.random.default_rng(seed + 50); n = int(.5 * SR); tt = np.arange(n) / SR
    s = np.sin(2 * np.pi * (48 + 30 * np.exp(-tt / .03)) * tt) * env_exp(n, .09) * 1.2
    s += bp(r.normal(0, 1, n), 200, 2200) * env_exp(n, .05) * .5             # gravel crunch
    return np.tanh(1.4 * s)

def beast_breath(dur, inhale=True):
    n = int(dur * SR); tt = np.arange(n) / SR
    e = np.sin(np.pi * tt / dur) ** 1.5
    s = bp(rng.normal(0, 1, n), 120, 900) * e * (.9 if inhale else 1.2)
    s += np.sin(2 * np.pi * 38 * tt) * e * .25
    return s * .6

def snarl(dur=1.4, f=70):
    n = int(dur * SR); tt = np.arange(n) / SR
    am = .6 + .4 * np.sin(2 * np.pi * 27 * tt + 3 * np.sin(2 * np.pi * 3 * tt))
    s = (2 * ((tt * f * (1 + .1 * np.sin(2 * np.pi * 4 * tt))) % 1) - 1) * am
    s = lp(np.tanh(2.5 * s), 1400) + bp(rng.normal(0, 1, n), 800, 4000) * am * .3
    return s * np.minimum(1, tt / .06) * env_exp(n, dur * .6) * .9

def bolt_slide():
    n = int(.45 * SR); tt = np.arange(n) / SR
    scrape = bp(rng.normal(0, 1, n), 1500, 6000) * (tt < .3) * .35
    clunk = np.zeros(n); i = int(.3 * SR); m = n - i
    clunk[i:] = (np.sin(2 * np.pi * 180 * tt[:m]) + .6 * np.sin(2 * np.pi * 420 * tt[:m])) * env_exp(m, .05)
    return scrape + clunk

def door_shut():
    n = int(1.0 * SR); tt = np.arange(n) / SR
    return np.tanh(2 * (np.sin(2 * np.pi * 60 * tt) * env_exp(n, .12) + bp(rng.normal(0, 1, n), 150, 1500) * env_exp(n, .05) * .6))

def drip():
    n = int(.25 * SR); tt = np.arange(n) / SR
    f = 1400 + 900 * np.exp(-tt / .02)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(n, .04) * .35

def shatter():
    n = int(2.2 * SR); tt = np.arange(n) / SR
    s = hp(rng.normal(0, 1, n), 2500) * env_exp(n, .12) * 1.2
    r = np.random.default_rng(9)
    for _ in range(70):   # falling shards
        t0 = r.uniform(.02, 1.6); m = int(.15 * SR); i = int(t0 * SR)
        if i + m >= n: continue
        f = r.uniform(2500, 7500)
        s[i:i + m] += np.sin(2 * np.pi * f * tt[:m]) * env_exp(m, .03) * r.uniform(.05, .25) * np.exp(-t0 / .9)
    return s

def phone_tick():
    n = int(.06 * SR)
    return hp(rng.normal(0, 1, n), 4000) * env_exp(n, .004) * .6

def swell(dur, freqs=(146.83, 185.0, 220.0, 293.66)):
    """warm D-major relief pad (the head fake)."""
    n = int(dur * SR); tt = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * tt) + .3 * np.sin(2 * np.pi * f * 2.01 * tt) for f in freqs)
    e = np.minimum(1, tt / (dur * .55)) * np.minimum(1, (dur - tt) / .12)
    return lp(s, 1600) * e * .12

EV = SH["ev"]; SHOTS = SH["shots"]
# ==================================================================== ep06 sounds
fx = np.zeros(N)
def noise(n, seed=None): return (np.random.default_rng(seed) if seed is not None else rng).normal(0, 1, n)

def static_burst(dur, gain=1.0, seed=3):
    n = int(dur * SR); tt = np.arange(n) / SR
    s = bp(noise(n, seed), 600, 9000) * (.7 + .3 * (np.random.default_rng(seed).random(n) > .5))
    s += .4 * hp(noise(n, seed + 1), 5000) * (np.sin(2 * np.pi * 7 * tt) > 0)
    return s * gain

def static_bed(dur, gain=.3, seed=5):   # TV snow: band-limited hiss with a jittery amplitude and crackle
    n = int(dur * SR); tt = np.arange(n) / SR
    am = .65 + .35 * lp(np.random.default_rng(seed).normal(0, 1, n), 9) * 6
    return bp(noise(n, seed), 1200, 8000) * np.clip(am, .2, 1.2) * gain

def ratchet():   # a heavy mechanical click (the hallway walk, locking in)
    n = int(.09 * SR); tt = np.arange(n) / SR
    s = hp(noise(n), 1500) * env_exp(n, .005) * .9 + np.sin(2 * np.pi * 950 * tt) * env_exp(n, .01) * .5
    s += np.sin(2 * np.pi * 180 * tt) * env_exp(n, .02) * .6
    return s

def sting(dur=1.8):   # a dissonant orchestral-ish stab: detuned saws in a cluster, fast attack
    n = int(dur * SR); tt = np.arange(n) / SR
    s = np.zeros(n)
    for f in (233.08, 246.94, 349.23, 466.16, 493.88, 698.46):
        for d in (-.4, .4):
            s += 2 * ((tt * (f + d)) % 1) - 1
    s = lp(s, 3200) * env_exp(n, .55) * np.minimum(1, tt / .008) * .07
    return s

def server_hum(dur):
    n = int(dur * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * 60 * tt) * .25 + np.sin(2 * np.pi * 120 * tt) * .12 + lp(noise(n, 11), 500) * .5) * .25

def clock_tick():
    n = int(.04 * SR); tt = np.arange(n) / SR
    return (hp(noise(n), 2500) * env_exp(n, .003) + np.sin(2 * np.pi * 3100 * tt) * env_exp(n, .006) * .4) * .5

def blip():   # HUD minute flip
    n = int(.12 * SR); tt = np.arange(n) / SR
    return np.sin(2 * np.pi * 1760 * tt) * env_exp(n, .03) * .25 + np.sin(2 * np.pi * 2640 * tt) * env_exp(n, .02) * .12

def crt_off():
    n = int(.5 * SR); tt = np.arange(n) / SR
    return np.sin(2 * np.pi * (80 + 300 * np.exp(-tt / .03)) * tt) * env_exp(n, .08) * .8 + hp(noise(n), 6000) * env_exp(n, .02) * .4

def switch_click():
    n = int(.12 * SR); tt = np.arange(n) / SR
    return hp(noise(n), 2000) * env_exp(n, .004) + np.sin(2 * np.pi * 620 * tt) * env_exp(n, .012) * .6

def heavy_step(seed=0, verb=True):
    r = np.random.default_rng(seed + 90); n = int(1.2 * SR); tt = np.arange(n) / SR
    s = np.sin(2 * np.pi * (52 + 40 * np.exp(-tt / .02)) * tt) * env_exp(n, .08) * 1.3
    s += bp(r.normal(0, 1, n), 250, 3000) * env_exp(n, .03) * .6
    s = np.tanh(1.5 * s)
    if verb:
        from scipy.signal import fftconvolve
        s = s + .5 * fftconvolve(s, reverb_ir(1.1, .35))[:n]
    return s

def hydraulic(dur):   # the blast door: low rumble, steel scrape, pneumatic hiss, then the stop
    n = int(dur * SR); tt = np.arange(n) / SR
    e = np.minimum(1, tt / .3) * np.minimum(1, (dur - tt) / .2)
    s = lp(noise(n, 21), 140) * 3 * e + bp(noise(n, 22), 1800, 5000) * .25 * e * (1 + .5 * np.sin(2 * np.pi * 9 * tt))
    s += np.sin(2 * np.pi * (38 + 6 * tt) * tt) * .5 * e
    hiss = hp(noise(n, 23), 3000) * env_exp(n, .4) * .4
    return np.tanh(s) * .8 + hiss

def pour(dur):
    n = int(dur * SR); tt = np.arange(n) / SR
    g = (1 + .6 * np.sin(2 * np.pi * 11 * tt + 2 * np.sin(2 * np.pi * 3 * tt)))
    e = np.minimum(1, tt / .1) * np.minimum(1, (dur - tt) / .3)
    return bp(noise(n, 31), 400, 2600) * g * e * .35 + bp(noise(n, 32), 150, 600) * e * .2

def gurgle(dur):
    n = int(dur * SR); tt = np.arange(n) / SR
    s = np.zeros(n); r = np.random.default_rng(41)
    for _ in range(int(dur * 9)):
        i = r.integers(0, n - 4000); m = 3000; f = r.uniform(180, 420)
        s[i:i + m] += np.sin(2 * np.pi * f * tt[:m] * (1 + 2 * tt[:m])) * env_exp(m, .02)
    return s * .25

def teeth_buzz(dur):
    n = int(dur * SR); tt = np.arange(n) / SR
    return np.tanh(3 * np.sin(2 * np.pi * 43 * tt)) * .3 * np.minimum(1, tt / .4) * np.minimum(1, (dur - tt) / .3)

def flicker_on(dur=1.2, seed=7):
    r = np.random.default_rng(seed); n = int(dur * SR); s = np.zeros(n)
    for k in range(6):
        i = int(r.uniform(0, dur - .1) * SR); m = int(.05 * SR)
        s[i:i + m] += hp(r.normal(0, 1, m), 1500) * env_exp(m, .006)
    return s + lamp_buzz(dur) * np.clip(np.arange(n) / SR / dur, 0, 1)

def tendril_slither(dur, seed=61):
    n = int(dur * SR); tt = np.arange(n) / SR
    am = np.clip(lp(np.random.default_rng(seed).normal(0, 1, n), 6) * 8, 0, 1)
    return bp(noise(n, seed), 300, 2400) * am * .5 + static_bed(dur, .15, seed + 1)

# ==================================================================== ep07 sounds
def snip(gain=1.0, seed=5):   # dressmaker's scissors: a metallic scrape then the blades meeting
    r = np.random.default_rng(seed); n = int(.32 * SR); tt = np.arange(n) / SR
    scrape = bp(r.normal(0, 1, n), 2500, 9000) * (tt < .12) * np.sin(np.pi * np.clip(tt / .12, 0, 1)) * .5
    s = scrape.copy(); i = int(.12 * SR); m = n - i
    for f, a, d in ((3150, .6, .05), (5120, .45, .035), (7330, .3, .02), (1890, .35, .07)):
        s[i:] += a * np.sin(2 * np.pi * f * tt[:m]) * env_exp(m, d)
    s[i:] += hp(r.normal(0, 1, m), 3000) * env_exp(m, .006) * .9
    return s * gain

def vibrate(dur=.55):   # phone on vibrate
    n = int(dur * SR); tt = np.arange(n) / SR
    s = np.sign(np.sin(2 * np.pi * 172 * tt)) * (np.sin(2 * np.pi * 3.6 * tt) > -.2)
    return lp(s, 900) * .35 * np.minimum(1, tt / .02) * np.minimum(1, (dur - tt) / .03)

def text_ping():
    n = int(.6 * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1568 * tt) * env_exp(n, .12) + .6 * np.sin(2 * np.pi * 2093 * tt) * env_exp(n, .1) * (tt > .09)) * .3

def rewind(dur=.55):   # tape rewinding: squealing chirps + hiss
    n = int(dur * SR); tt = np.arange(n) / SR
    f = 600 + 2600 * ((tt * 9) % 1)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * .25 + bp(noise(n, 77), 1500, 7000) * .5
    return s * np.sin(np.pi * tt / dur)

def scribble(dur=.45, seed=81):   # pencil / red pen on paper
    r = np.random.default_rng(seed); n = int(dur * SR); tt = np.arange(n) / SR
    am = np.abs(np.sin(2 * np.pi * (9 + 4 * r.random()) * tt)) ** 2
    return bp(r.normal(0, 1, n), 1800, 7000) * am * .6

def page_flip():
    n = int(.4 * SR); tt = np.arange(n) / SR
    return bp(noise(n, 88), 700, 6000) * np.sin(np.pi * tt / .4) ** 2 * .7 + crackle(4, 89)[:n] * .3

def rustle(dur=.6, seed=91):   # cloth: the mask, the coat
    n = int(dur * SR); tt = np.arange(n) / SR
    am = np.clip(lp(np.random.default_rng(seed).normal(0, 1, n), 14) * 10, 0, 1)
    return bp(noise(n, seed), 500, 5000) * am * np.sin(np.pi * tt / dur) * .6

def slide_door(dur=.9):
    n = int(dur * SR); tt = np.arange(n) / SR
    roll = lp(noise(n, 95), 300) * 2 + bp(noise(n, 96), 900, 3000) * .25 * (np.sin(2 * np.pi * 23 * tt) > .6)
    s = np.tanh(roll) * np.sin(np.pi * np.clip(tt / (dur - .12), 0, 1)) * .6
    i = int((dur - .12) * SR); m = n - i
    s[i:] += (np.sin(2 * np.pi * 140 * tt[:m]) + .5 * np.sin(2 * np.pi * 310 * tt[:m])) * env_exp(m, .04)
    return s

def lock_click():
    n = int(.2 * SR); tt = np.arange(n) / SR
    return (hp(noise(n, 97), 2500) * env_exp(n, .004) + np.sin(2 * np.pi * 1350 * tt) * env_exp(n, .015) * .6
            + np.sin(2 * np.pi * 420 * tt) * env_exp(n, .025) * .5) * .9

def whisper_air(dur):
    n = int(dur * SR); tt = np.arange(n) / SR
    am = .5 + .5 * np.sin(2 * np.pi * 1.7 * tt) ** 2
    return bp(noise(n, 99), 2500, 7500) * am * np.minimum(1, tt / .5) * .3

def heel(seed=0):   # her shoe on asphalt: a hard, short click
    r = np.random.default_rng(seed + 130); n = int(.25 * SR); tt = np.arange(n) / SR
    s = hp(r.normal(0, 1, n), 1200) * env_exp(n, .008) + np.sin(2 * np.pi * 900 * tt) * env_exp(n, .02) * .4
    from scipy.signal import fftconvolve
    return s + .4 * fftconvolve(s, reverb_ir(.6, .18))[:n]

# ------------------------------------------------------------------ timeline anchors
EV = SH["ev"]; SHOTS = SH["shots"]
LN = {l["id"]: l for l in TL}
def shots_of(name): return [x for x in SHOTS if x["scene"] == name]
def first(name, after=0): return next(x["t0"] for x in SHOTS if x["scene"] == name and x["t0"] >= after)
def lstart(i): return LN[i]["start"]
def lend(i): return LN[i]["start"] + LN[i]["dur"]
def cap_re(pat, after=0): return next(c for c in SH["caps"] if re.search(pat, c["html"], re.I) and c["t0"] >= after)
def line_at(lid, u): s = next(x for x in SHOTS if x.get("line") == lid); return s["L0"] + u * (s["L1"] - s["L0"])
SCARE, BOOM, REW = EV["scare"], EV["boom"], EV["rewind"]

# ---- cold open: the hook hits on frame one
add(fx, boom(2.2, 140, 30), 0.0, .9); add(fx, sting(2.0), 0.02, .5); add(fx, whoosh(.4, .4), 0.0)
add(fx, wind(END), 0.0, .14)                                                        # cold December night air, under everything
street = [(x["t0"], x["t1"]) for x in SHOTS if x["scene"] in ("street_far", "street_flick", "alley_in", "woman_aside", "woman_full", "walk_past", "woman_close", "woman_tilt", "ren_scared", "ren_speak", "scissors")]
for a, b in street: add(fx, lamp_buzz(b - a, 3) * np.minimum(1, np.arange(int((b - a) * SR)) / SR / .1), a, .22)   # the streetlight's hum
for k in range(3): add(fx, heartbeat(), lstart("k02") + .2 + k * .85, .35 + .1 * k)
add(fx, snip(.8), cap_re(r"HOME", lstart("k03"))["t0"] + .05, .6)

# ---- ten minutes earlier
add(fx, rewind(.55), REW - .3, .9)
for k in range(8): add(fx, footstep(k), first("cram") + .5 + k * .5, .45)
add(fx, vibrate(.6), lstart("k05"), 1.0)
add(fx, text_ping(), line_at("k05", .24), .9)
add(fx, page_flip(), first("notice"), .5)
add(fx, page_flip(), first("notebook"), .6); add(fx, scribble(.5, 82), first("notebook") + .4, .4)
add(fx, sting(1.6), cap_re(r"KUCHISAKE")["t0"], .45)
for k in range(5): add(fx, footstep(k + 20), first("alley_in") + .1 + k * .45, .5 - .06 * k)

# ---- the encounter
fl0, fl1 = line_at("k10", .12), line_at("k10", .5)
r_ = np.random.default_rng(3); tz = fl0
while tz < fl1: add(fx, crackle(3, int(r_.integers(1, 99))), tz, .55); tz += r_.uniform(.12, .3)
add(fx, flicker_on(.8), fl1, .7); add(fx, boom(1.8, 100, 30), line_at("k10", .55), .7); add(fx, sting(1.6), line_at("k10", .55), .45)
add(fx, rustle(.7, 92), first("woman_full") + .3, .6)
for w, g in ((r"SCISSORS", 1.0),):
    add(fx, snip(1.0, 6), cap_re(w, lstart("k12"))["t0"] + .05, g)
for k in range(2): add(fx, heel(k), lstart("k13") + .1 + k * .55, .8)               # she steps into your path
hb0, hb1 = lstart("k13"), lstart("k14") - .2
k = 0; tz = hb0
while tz < hb1: add(fx, heartbeat(), tz, .45 + .05 * k); tz += .78; k += 1

# ---- the rumor (paper, pencil, red pen)
for sc in ("rumor_title", "rumor_no", "rumor_yes", "rumor_again", "rumor_avg"):
    add(fx, page_flip(), first(sc), .6)
add(fx, scribble(.35, 83), line_at("k15", .08), .5); add(fx, snip(.9, 7), cap_re(r"SCISSORS", lstart("k15"))["t0"] + .1, .8)
add(fx, rustle(.6, 93), line_at("k16", .34), .5); add(fx, sting(1.8), line_at("k16", .45), .5)
add(fx, scribble(.3, 84), line_at("k16", .7), .35)
add(fx, boom(1.6, 90, 30), lstart("k17") + LN["k17"]["offs"][-1], .55)
for u, sd in ((.3, 85), (.47, 86), (.74, 87)): add(fx, scribble(.4, sd), line_at("k18", u), .55)

# ---- back on the street: the answer
k = 0; tz = lstart("k19")
while tz < lstart("k20") + 1.0: add(fx, heartbeat(), tz, .55 + .04 * k); tz += .66; k += 1
add(fx, rustle(.5, 94), lstart("k20") + .1, .45)
add(fx, heel(5), lstart("k21") + .3, .8); add(fx, heel(6), lstart("k21") + .75, .7)  # she steps aside
for k in range(6): add(fx, footstep(k + 40), lstart("k22") + .1 + k * .55, .5)       # walking, not running
add(fx, whisper_air(1.4), lstart("k22") + 1.6, .35)

# ---- home
add(fx, slide_door(.9), first("genkan") + .05, .9); add(fx, lock_click(), first("genkan") + 1.05, 1.0)
add(fx, swell(lstart("k25") - first("genkan") + .5), first("genkan") + .3, 1.0)      # relief, the head fake
for k in range(2): add(fx, vibrate(.55), first("phone_call") + k * 1.3, 1.0)
add(fx, vibrate(.55), first("phone_call") + 2.6, .7)
add(fx, whisper_air(lend("k27") - lstart("k27") + .4), lstart("k27") + .4, .8)
add(fx, riser(SCARE - lstart("k27") - .2), lstart("k27") + .2, .5)
add(fx, rustle(.5, 95), line_at("k28", .12), .7)
# ---- the black cut, then the scare
add(fx, snip(1.4, 9), BOOM - .02, 1.3); add(fx, boom(3.0, 160, 22), BOOM, 1.6); add(fx, sting(2.2), BOOM, .9)
n = int(1.2 * SR); tt = np.arange(n) / SR
sub = np.sin(2 * np.pi * (36 + 12 * np.exp(-tt / .2)) * tt) * env_exp(n, .5)
for d, g in [(0, 1.0), (.24, .55), (.48, .3)]: add(fx, sub, BOOM + d, g * 1.15)
for h in SH["hud"][1:]: add(fx, blip(), h["t"], .9)

# ------------------------------------------------------------------ music: low dread drone (A minor), pulse, eerie music-box tone
def music():
    m = np.zeros(N)
    pad = np.zeros(N)
    for f, a in [(55.0, .5), (82.41, .3), (65.41, .22), (110.0, .2)]:
        for det in (-.3, .3):
            pad += a * (2 * ((t * (f + det)) % 1) - 1)
    pad = lp(lp(pad, 320), 520) * (.55 + .45 * np.sin(2 * np.pi * t / 8.0) ** 2)
    m += pad * .2
    pulse = np.zeros(N)
    pt = .4
    enc0, enc1 = lstart("k10"), lstart("k14")
    while pt < SCARE - .3:   # slow pulse; quicker while she is in front of you
        n_ = int(.5 * SR); tt_ = np.arange(n_) / SR
        add(pulse, np.sin(2 * np.pi * 49 * tt_) * env_exp(n_, .12), pt, .5)
        pt += .85 if (enc0 <= pt < enc1 or lstart("k19") <= pt < lstart("k21")) else 1.5
    m += pulse
    box = np.zeros(N)   # a slow, detuned music-box figure: the rumor + the ending
    notes = [880.0, 1046.5, 987.77, 783.99, 880.0, 659.25]
    for a, b in ((first("rumor_title"), first("ren_speak")), (lstart("k25"), SCARE - .3)):
        tz, i = a + .2, 0
        while tz < b:
            n_ = int(1.2 * SR); tt_ = np.arange(n_) / SR; f = notes[i % len(notes)] * (1 + .004 * math.sin(i))
            add(box, (np.sin(2 * np.pi * f * tt_) + .3 * np.sin(2 * np.pi * 2.76 * f * tt_) * env_exp(n_, .08)) * env_exp(n_, .5), tz, .06)
            tz += .62; i += 1
    m += box
    m *= np.where((t > lstart("k21")) & (t < lstart("k25")), .35, 1.0)                 # she lets you go: the dread drops away
    m *= np.where((t > lstart("k20")) & (t < lstart("k21")), .25, 1.0)                 # "for a long second... nothing"
    m *= np.where(t < SCARE - .25, 1.0, 0.0)                                             # dead silence in the black cut
    return m

vo = np.zeros(N)
for l in TL:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"vo/{l['id']}.wav", "-ar", str(SR), "-ac", "1",
                    "-af", "highpass=f=60,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,bass=g=2:f=120",
                    f"vo/{l['id']}_48.wav"], check=True)
    v, _ = sf.read(f"vo/{l['id']}_48.wav")
    v = v / (np.abs(v).max() + 1e-9) * .8
    add(vo, v, l["start"], 1.0)     # ElevenLabs Brian: clean natural voice, no FX
venv = lp(np.abs(vo), 6)
venv = np.clip(venv / (venv.max() + 1e-9) * 4, 0, 1)
mus = music() * (1 - .5 * venv)
fx *= (1 - .4 * venv)
mix = vo * 1.0 + fx * .5 + mus * .9
mix = np.tanh(mix * 1.1) / 1.1
fade = np.clip((END - t) / .12, 0, 1)
mix *= fade; mus *= fade
stereo = np.stack([mix, mix], 1)
stereo[:, 0] += .08 * np.roll(mus, 240); stereo[:, 1] -= .08 * np.roll(mus, 240)
sf.write("mix_raw.wav", stereo.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "mix_raw.wav", "-af",
                "loudnorm=I=-14:TP=-2.0:LRA=11", "-ar", str(SR), "mix.wav"], check=True)
print("mix.wav written", END)
