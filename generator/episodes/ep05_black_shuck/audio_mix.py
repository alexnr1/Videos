#!/usr/bin/env python3
"""Synthesize music bed + SFX locally (numpy) and mix with the ElevenLabs voice (vo/*.wav from el_vo.py) -> mix.wav"""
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

def music():
    m = np.zeros(N)
    pad = np.zeros(N)
    for f, a in [(55, .5), (82.41, .32), (130.81, .18), (164.81, .1), (110, .25)]:
        for det in (-.25, .25):
            pad += a * (2 * ((t * (f + det)) % 1) - 1)
    pad = lp(lp(pad, 380), 600)
    pad *= .55 + .45 * np.sin(2 * np.pi * t / 9.0) ** 2
    m += pad * .22
    sub = np.zeros(N)
    step = 60 / 140 / 2
    k = 0
    while k * step < SH["hall_stop"]:
        n = int(.18 * SR); tt = np.arange(n) / SR
        add(sub, np.sin(2 * np.pi * 55 * tt) * env_exp(n, .07) * (1 if k % 2 == 0 else .55), k * step)
        k += 1
    m += sub * .55
    # music-box melody (Victorian, out of tune), story only
    notes = [659.25, 587.33, 523.25, 493.88, 440, 493.88, 523.25, 415.3]
    tt0, i = SH["story_in"] + .2, 0
    while tt0 < SCARE - 1.9:
        f = notes[i % len(notes)] * (1 + .004 * math.sin(i))
        n = int(1.6 * SR); tt = np.arange(n) / SR
        s = (np.sin(2 * np.pi * f * tt) + .3 * np.sin(2 * np.pi * f * 2.76 * tt) * env_exp(n, .1)) * env_exp(n, .5)
        add(m, s * .07, tt0); add(m, s * .03, tt0 + .31)
        tt0 += .62 if i % 4 != 3 else 1.24; i += 1
    eerie = np.sin(2 * np.pi * 1318.5 * t + 2 * np.sin(2 * np.pi * 5 * t)) * .02
    m += eerie * np.clip((t - (SCARE - 7.1)) / 4, 0, 1)
    m *= np.where(t < SCARE - .62, 1.0, np.clip(1 - (t - (SCARE - .62)) / .05, 0, 1))
    return m

from scipy.signal import fftconvolve
EV = SH["ev"]
SHOTS = SH["shots"]
def shot(name): return next(x for x in SHOTS if x["scene"] == name)
def shots_of(name): return [x for x in SHOTS if x["scene"] == name]
def span(name): ss = shots_of(name); return ss[0]["t0"], ss[-1]["t1"]
def cap_with(w): return next(c for c in SH["caps"] if w in c["html"])
SCARE, BOOM = EV["scare"], EV["boom"]

# ---- shared generators (from the series template)

# ------------------------------------------------------------------ ep03 SFX
def jingle(dur=1.2, rate=9.0, gain=1.0, seed=1):
    """sleigh bells: clusters of tiny bright bells shaken at `rate` Hz."""
    r = np.random.default_rng(seed)
    out = np.zeros(int(dur * SR))
    tt0 = 0.0
    while tt0 < dur - .05:
        for _ in range(r.integers(3, 7)):
            f = r.uniform(2400, 5200)
            n = int(.25 * SR); tt = np.arange(n) / SR
            s = (np.sin(2 * np.pi * f * tt) + .5 * np.sin(2 * np.pi * f * 2.42 * tt)) * env_exp(n, r.uniform(.04, .09))
            add(out, s * r.uniform(.15, .35), tt0 + r.uniform(0, .03))
        add(out, hp(r.normal(0, 1, int(.04 * SR)), 5000) * env_exp(int(.04 * SR), .01) * .4, tt0)
        tt0 += 1 / rate * r.uniform(.8, 1.2)
    e = np.clip(np.arange(len(out)) / (.08 * SR), 0, 1) * np.clip((len(out) - np.arange(len(out))) / (.3 * SR), 0, 1)
    return out * e * gain

def clank(seed=2):
    r = np.random.default_rng(seed)
    n = int(.6 * SR); tt = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * r.uniform(.95, 1.05) * tt) * a * env_exp(n, d)
            for f, a, d in ((830, .5, .12), (1390, .4, .09), (2270, .35, .06), (3410, .25, .04), (520, .3, .15)))
    s += hp(r.normal(0, 1, n), 2000) * env_exp(n, .008) * .8
    return s

def chain_drag(dur=1.6, gain=1.0):
    out = np.zeros(int(dur * SR)); t0, k = 0.0, 0
    while t0 < dur - .3:
        add(out, clank(k) * (.5 + .5 * rng.random()), t0); t0 += rng.uniform(.06, .16); k += 1
    out += bp(rng.normal(0, 1, len(out)), 300, 2500) * .08
    return out * gain

def whip():
    n = int(.5 * SR); tt = np.arange(n) / SR
    sw = bp(rng.normal(0, 1, n), 800, 5000) * np.clip(tt / .12, 0, 1) ** 3 * (tt < .12)
    crack = np.zeros(n); i = int(.12 * SR)
    m = int(.08 * SR)
    crack[i:i + m] = np.tanh(4 * rng.normal(0, 1, m)) * env_exp(m, .006)
    return sw * .5 + crack * 1.2

def stamp_thud():
    n = int(.6 * SR); tt = np.arange(n) / SR
    s = np.sin(2 * np.pi * (70 + 60 * np.exp(-tt / .02)) * tt) * env_exp(n, .09)
    s += lp(rng.normal(0, 1, n), 2500) * env_exp(n, .02) * .7
    return np.tanh(2 * s)

def rip(dur=.35):
    n = int(dur * SR); tt = np.arange(n) / SR
    grain = (rng.random(n) > .7) * rng.normal(0, 1, n)
    s = bp(grain, 900, 7000) * np.sin(np.pi * tt / dur) ** .5
    return s * 1.1

def growl(dur=1.2, f=62):
    n = int(dur * SR); tt = np.arange(n) / SR
    saw = 2 * ((np.cumsum(f * (1 + .03 * np.sin(2 * np.pi * 7 * tt))) / SR) % 1) - 1
    s = lp(saw, 500) * (.6 + .4 * np.sin(2 * np.pi * 23 * tt)) + lp(rng.normal(0, 1, n), 600) * .5
    e = np.sin(np.pi * np.clip(tt / dur, 0, 1)) ** .7
    return np.tanh(1.5 * s) * e * .6

def cowbell_hit():
    n = int(.5 * SR); tt = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * tt) * a * env_exp(n, d) for f, a, d in ((540, .6, .18), (845, .45, .12), (1210, .25, .08))) * .8

def drum():
    n = int(.5 * SR); tt = np.arange(n) / SR
    return np.tanh(2 * np.sin(2 * np.pi * (60 + 50 * np.exp(-tt / .03)) * tt) * env_exp(n, .14)) + lp(rng.normal(0, 1, n), 1500) * env_exp(n, .015) * .4

def scribble(dur=.6):
    n = int(dur * SR); tt = np.arange(n) / SR
    return hp(rng.normal(0, 1, n), 2500) * (.5 + .5 * np.sin(2 * np.pi * 11 * tt)) ** 2 * .35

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

# ---- ep04 sounds (all synthesized here, no samples)
def crickets(dur, seed=1, f=4600):
    r = np.random.default_rng(seed); n = int(dur * SR); out = np.zeros(n); tt = np.arange(int(.03 * SR)) / SR
    chirp = np.sin(2 * np.pi * f * tt) * np.sin(np.pi * tt / .03) ** 2
    at = 0.0
    while at < dur - .2:
        for k in range(3): add(out, chirp, at + k * .045, 1.0)
        at += r.uniform(.35, .8)
    return out

def owl():
    n = int(1.4 * SR); out = np.zeros(n)
    for at, d in ((0, .35), (.55, .18), (.8, .4)):
        m = int(d * SR); tt = np.arange(m) / SR
        f = 390 - 40 * tt / d
        hoot = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / d) ** .7
        hoot += .2 * lp(rng.normal(0, 1, m), 900) * np.sin(np.pi * tt / d)
        add(out, hoot, at, 1.0)
    return out

def howl(dur=2.2, f0=480, peak=880):
    n = int(dur * SR); tt = np.arange(n) / SR; u = tt / dur
    f = f0 + (peak - f0) * np.sin(np.pi * np.clip(u * 1.3, 0, 1)) ** .8 - 120 * np.clip(u - .7, 0, 1) / .3
    f = f * (1 + .012 * np.sin(2 * np.pi * 6 * tt))
    ph = 2 * np.pi * np.cumsum(f) / SR
    v = np.sin(ph) + .35 * np.sin(2 * ph) + .12 * np.sin(3 * ph) + .15 * bp(rng.normal(0, 1, n), 800, 3000)
    e = np.clip(tt / .25, 0, 1) * np.clip((dur - tt) / .5, 0, 1)
    dry = v * e
    return dry + .5 * fftconvolve(dry, reverb_ir(2.5, .8))[:n]

def bark(f0=330, f1=210, dur=.2, wrong=False):
    """a dog bark from pitch-dropping harmonics + noisy attack; wrong=True: slowed, too low, doubled."""
    if wrong: dur, f0, f1 = .42, 210, 120
    n = int(dur * SR); tt = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-tt / (dur * .35))
    ph = 2 * np.pi * np.cumsum(f) / SR
    h = sum(np.sin(k * ph) / k ** .8 for k in range(1, 9))
    v = bp(h, 300, 2600) * 1.6 + bp(rng.normal(0, 1, n), 600, 4000) * .6 * np.exp(-tt / .03)
    v *= np.clip(tt / .006, 0, 1) * np.exp(-tt / (dur * .45))
    v = np.tanh(2.0 * v)
    if wrong:   # a second, detuned copy a hair late: it's imitating
        v2 = np.roll(v, int(.023 * SR)) * .7
        v = v + v2 + .3 * np.sin(2 * np.pi * 55 * tt) * np.exp(-tt / .2)
    return v

def scratch(n_=1):
    n = int(.09 * SR); tt = np.arange(n) / SR
    return bp(rng.normal(0, 1, n), 1800, 6500) * np.sin(np.pi * tt / .09) ** 2 * (1 + .6 * np.sin(2 * np.pi * 70 * tt))

def whimper(dur=.7, f0=980, f1=640):
    n = int(dur * SR); tt = np.arange(n) / SR
    f = (f0 + (f1 - f0) * tt / dur) * (1 + .03 * np.sin(2 * np.pi * 7 * tt))
    ph = 2 * np.pi * np.cumsum(f) / SR
    v = np.sin(ph) + .3 * np.sin(2 * ph) + .1 * bp(rng.normal(0, 1, n), 1000, 4000)
    return v * np.sin(np.pi * tt / dur) ** 1.5

def snap_twig():
    n = int(.12 * SR); tt = np.arange(n) / SR
    return (hp(rng.normal(0, 1, n), 1200) * np.exp(-tt / .008) + .6 * np.sin(2 * np.pi * 900 * tt) * np.exp(-tt / .01))

def bone_crack():
    o = np.zeros(int(.5 * SR))
    for k in range(4):
        add(o, snap_twig() * .8, k * rng.uniform(.06, .12), 1.0)
    return lp(o, 3000)

def flash_click():
    o = np.zeros(int(.12 * SR))
    add(o, tick(), 0, 1.0); add(o, tick() * .7, .05, 1.0)
    return o

def tape_garble(dur):
    n = int(dur * SR); tt = np.arange(n) / SR
    wow = 1 + .05 * np.sin(2 * np.pi * .7 * tt) + .03 * np.sin(2 * np.pi * 5.3 * tt)
    hum = .25 * np.sin(2 * np.pi * 120 * np.cumsum(wow) / SR)
    syl = np.clip(np.sin(2 * np.pi * 4.3 * tt + 2 * np.sin(2 * np.pi * .9 * tt)), 0, 1) ** 2
    voice = bp(rng.normal(0, 1, n), 350, 2400) * syl * .8 + .5 * np.sin(2 * np.pi * 180 * np.cumsum(wow) / SR) * syl
    hiss = hp(rng.normal(0, 1, n), 4000) * .12
    return (hum + voice + hiss) * np.clip(tt / .1, 0, 1)

def snore(dur):
    n = int(dur * SR); tt = np.arange(n) / SR
    e = np.clip(np.sin(2 * np.pi * tt / 2.2), 0, 1) ** 2
    return lp(rng.normal(0, 1, n), 400) * e * (1 + .5 * np.sin(2 * np.pi * 28 * tt))

# ------------------------------------------------------------------ voice
def reverb_ir(dur, tau, pre=.012):
    n = int(dur * SR); tt = np.arange(n) / SR
    ir = rng.normal(0, 1, n) * np.exp(-tt / tau)
    ir = lp(ir, 3500)
    ir[:int(pre * SR)] = 0
    for d, g in ((.019, .5), (.031, .4), (.047, .32), (.071, .25)):
        ir[int(d * SR)] += g
    return ir / np.sqrt(np.sum(ir ** 2))

def rb(x, ratio):
    sf.write("/tmp/_rb_in.wav", x, SR)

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
SCARE, BOOM, STEP = EV["scare"], EV["boom"], EV["step"]
def shots_of(name): return [x for x in SHOTS if x["scene"] == name]
def span(name): ss = shots_of(name); return ss[0]["t0"], ss[-1]["t1"]
def cap_with(w, after=0): return next(c for c in SH["caps"] if w in c["html"] and c["t0"] >= after)
LN = {l["id"]: l for l in TL}
OUTDOOR_END = shots_of("home")[0]["t0"]
HOME = shots_of("home")[0]["t0"]
SNAP = LN["b15"]["start"] - .08

# ---- hook: 3 AM bell, wind, heartbeat, the first boom (no ratchet hallway in the survival format)
add(fx, boom(2.6, 130, 28), 0.0, .9); add(fx, whoosh(.5, .5), 0.0)
for k, t0 in enumerate((.25, 1.85, 3.45)): add(fx, toll(), t0, .45)
add(fx, wind(OUTDOOR_END + .3), 0.0, .45)
for k in range(5): add(fx, heartbeat(), .7 + k * .85, .45 + .08 * k)
add(fx, beast_breath(1.6), 1.2, .5); add(fx, beast_breath(1.4), 3.3, .5)
add(fx, whoosh(.4, .4), 4.82); add(fx, boom(1.4, 90, 30), 5.0, .55)
# the streetlamp: buzz, flicker, pop -- then only the eyes
l0, l1 = span("lamp")
add(fx, lamp_buzz(EV["lampout"] - l0), l0, .5)
for k in range(5): add(fx, crackle(4, k), EV["lampout"] - 1.1 + k * .22, .45)
add(fx, pop_fizz(), EV["lampout"], .9); add(fx, boom(1.8, 70, 26), EV["lampout"], .6)
add(fx, growl(1.6, 52), EV["lampout"] + .35, .5)
# the phone, the reveal, the title
p0 = shots_of("phone")[0]["t0"]; add(fx, phone_tick(), p0 + .1, .6); add(fx, riser(3.8), p0 + .3, .35)
add(fx, boom(2.4, 120, 28), EV["reveal"], .9); add(fx, snarl(1.8, 62), EV["reveal"] + .15, .75)
add(fx, boom(2.0, 100, 30), SH["title_in"], .9); add(fx, growl(1.0, 60), SH["title_in"] + .05, .6)
for k in range(28): add(fx, typekey(), SH["title_in"] + .18 + k * .75 / 28, .5)
for s_ in SHOTS[1:]:
    add(fx, whoosh(.4, .26), max(0, s_["t0"] - .18))
for r_ in EV["rules"]: add(fx, stamp_thud(), r_ + .05, .95); add(fx, boom(1.2, 140, 40), r_ + .05, .4)
# rule 1 + eyes on your shoes: its breath right over you
r0, r1 = span("rule1"); add(fx, snarl(1.2, 58), r0 + .4, .5)
s0, s1 = span("shoes")
k = 0
while s0 + .2 + k * 1.5 < s1: add(fx, beast_breath(1.3, k % 2 == 0), s0 + .2 + k * 1.5, .9); k += 1
add(fx, heartbeat(), s0 + .5, .6); add(fx, heartbeat(), s0 + 1.4, .6)
# rule 2: the crouch, then the hedge that breathes (breaths land on the hedge's swell)
q0, q1 = span("rule2"); add(fx, growl(2.2, 48), q0 + .2, .7)
h0, h1 = span("hedge")
t_ = h0
while t_ < h1:
    add(fx, footstep(int(t_ * 10)), t_, .5); t_ += STEP
n_ = 0
while True:
    tb = (math.pi / 2 + 2 * math.pi * n_) / 1.7 - .6
    n_ += 1
    if tb > h1: break
    if tb > h0: add(fx, beast_breath(1.1), tb, .85)
add(fx, bp(rng.normal(0, 1, int((h1 - h0) * SR)), 600, 5000) * .05, h0, 1.0)     # leaves
# rule 3 + the walk home: your steps, and heavier paws landing just after each one
w0 = shots_of("shadow")[0]["t0"]; w1 = shots_of("cottage")[-1]["t1"]
add(fx, boom(1.6, 60, 26), w0 + .05, .7); add(fx, hp(rng.normal(0, 1, int(.3 * SR)), 2000) * env_exp(int(.3 * SR), .06), w0 + .05, .3)
t_ = w0 + .2; k = 0
while t_ < w1:
    add(fx, footstep(k), t_, .5)
    if t_ > w0 + 1.6: add(fx, paw_thud(k), t_ + STEP * .5, .55 + .35 * min(1, (t_ - w0) / 12))
    t_ += STEP; k += 1
for k, td in enumerate(EV["die"]): add(fx, pop_fizz(), td, .6)
add(fx, riser(w1 - w0), w0, .3)
# home: the door, the bolt, the paws stop... relief (the head fake)
add(fx, door_shut(), HOME + .05, .8)
add(fx, bolt_slide(), EV["lock"] - .25, 1.0)
for k in range(2): add(fx, paw_thud(90 + k), EV["stop"] - .9 + k * STEP * .5, .6)
add(fx, swell(SNAP - EV["stop"] + .1), EV["stop"], 1.0)
# the snap: hard hit + silence; the screen goes black; the eyes in the glass
add(fx, boom(2.4, 90, 26), SNAP, 1.0); add(fx, hp(rng.normal(0, 1, int(.35 * SR)), 1800) * env_exp(int(.35 * SR), .07), SNAP, .4)
add(fx, phone_tick(), EV["black"], 1.0); add(fx, boom(1.2, 50, 24), EV["black"], .6)
add(fx, snarl(1.6, 60), EV["eyes"] + .05, .7); add(fx, boom(1.6, 110, 30), EV["eyes"], .7)
# the mirror: drips, the bulb, your heartbeat; then the snarl right behind you, the boom and the glass
m0 = shots_of("mirror")[0]["t0"]
add(fx, lamp_buzz(SCARE - m0, 3) * .5, m0, .6)
for k in range(5): add(fx, drip(), m0 + .4 + k * 1.25, .7)
for k in range(6): add(fx, heartbeat(), m0 + .3 + k * (.75 - .05 * k), .6 + .06 * k)
add(fx, riser(SCARE - m0), m0, .55)
add(fx, snarl(1.1, 78), SCARE, 1.4)
add(fx, boom(3.0, 170, 26), BOOM, 1.5); add(fx, shatter(), BOOM, 1.1)
n = int(1.2 * SR); tt = np.arange(n) / SR
sub = np.sin(2 * np.pi * (34 + 10 * np.exp(-tt / .2)) * tt) * env_exp(n, .45)
for d, g in [(0, 1.0), (.24, .55), (.48, .3)]:
    add(fx, sub, BOOM + d, g * 1.1)

# ------------------------------------------------------------------ music: D-minor drone + an original, slowly detuning music box
def music():
    m = np.zeros(N)
    pad = np.zeros(N)
    for f, a in [(73.42, .5), (110.0, .32), (174.61, .18), (146.83, .25)]:
        for det in (-.25, .25):
            pad += a * (2 * ((t * (f + det)) % 1) - 1)
    pad = lp(lp(pad, 360), 560)
    pad *= .55 + .45 * np.sin(2 * np.pi * t / 9.0) ** 2
    m += pad * .2
    D5, F5, A5, E5, C5, Bb4, A4, G4 = 587.33, 698.46, 880.0, 659.25, 523.25, 466.16, 440.0, 392.0
    mel = [(A4, 2), (D5, 1), (F5, 1), (E5, 2), (D5, 2), (C5, 1), (Bb4, 1), (A4, 2), (G4, 2), (A4, 4),
           (F5, 1), (E5, 1), (D5, 2), (Bb4, 2), (A4, 4)]
    beat = .42
    tt0, i = SH["story_in"] + .2, 0
    while tt0 < SNAP - .4:
        f, b = mel[i % len(mel)]
        f *= (1 + .006 * math.sin(tt0 * 1.7)) * (1 - .002 * (tt0 - SH["story_in"]))
        n = int(1.6 * SR); tt = np.arange(n) / SR
        s = (np.sin(2 * np.pi * f * tt) + .3 * np.sin(2 * np.pi * f * 2.76 * tt) * env_exp(n, .1)) * env_exp(n, .5)
        add(m, s * .06, tt0); add(m, s * .022, tt0 + .29)
        tt0 += b * beat * (1 + .002 * i); i += 1
    eerie = np.sin(2 * np.pi * 1318.5 * t + 2 * np.sin(2 * np.pi * 5 * t)) * .02
    m += eerie * np.clip((t - (SNAP + 2)) / 4, 0, 1)
    m *= np.where(t < EV["stop"], 1.0, np.where(t < SNAP, .25, 1.0))     # the head fake: the dread drops away at home...
    m *= np.where(t < SNAP - .05, 1.0, np.where(t < SNAP + 1.2, 0.0, 1.0)) # ...silence on the snap, then it creeps back
    m *= np.where(t < SCARE - .25, 1.0, np.clip(1 - (t - SCARE + .25) / .05, 0, 1))
    return m

vo = np.zeros(N)
for l in TL:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"vo/{l['id']}.wav", "-ar", str(SR), "-ac", "1",
                    "-af", "highpass=f=60,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,bass=g=3:f=120",
                    f"vo/{l['id']}_48.wav"], check=True)
    v, _ = sf.read(f"vo/{l['id']}_48.wav")
    v = v / (np.abs(v).max() + 1e-9) * .8
    add(vo, v, l["start"], 1.0)     # ElevenLabs Adam: clean natural voice, no FX
venv = lp(np.abs(vo), 6)
venv = np.clip(venv / (venv.max() + 1e-9) * 4, 0, 1)
mus = music() * (1 - .5 * venv)
fx *= (1 - .35 * venv)
mix = vo * 1.0 + fx * .55 + mus * .9
mix = np.tanh(mix * 1.1) / 1.1
fade = np.clip((END - t) / .12, 0, 1)
mix *= fade; mus *= fade
stereo = np.stack([mix, mix], 1)
stereo[:, 0] += .08 * np.roll(mus, 240); stereo[:, 1] -= .08 * np.roll(mus, 240)
sf.write("mix_raw.wav", stereo.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "mix_raw.wav", "-af",
                "loudnorm=I=-14:TP=-2.0:LRA=11", "-ar", str(SR), "mix.wav"], check=True)
print("mix.wav written", END)
