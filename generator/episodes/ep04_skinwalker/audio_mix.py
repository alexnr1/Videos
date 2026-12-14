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

# ---- intro template: ratchet ticks over the scroll + sub-bass lock-in boom on the stop
for tk in SH["ticks"]:
    add(fx, tick(), tk, .6)
add(fx, power_down(.7), 0.0, .9)
add(fx, boom(2.4, 140, 30), 0.15, .8)
add(fx, whoosh(.5, .5), 0.0)
add(fx, boom(2.8, 120, 28), SH["hall_stop"], 1.15)
for k in range(2): add(fx, rip(), SH["hall_stop"] + .04 + k * .08, .7)             # the torn cell
add(fx, boom(2.0, 100, 30), SH["title_in"], .9)
add(fx, growl(1.0, 60), SH["title_in"] + .05, .7)
for k in range(28):
    add(fx, typekey(), SH["title_in"] + .18 + k * .75 / 28, .5)
for s_ in SHOTS[2:]:
    add(fx, whoosh(.4, .28), max(0, s_["t0"] - .18))
# ---- story
w0, w1 = span("woods"); add(fx, crickets(w1 - w0, 1), w0, .35); add(fx, wind(w1 - w0 + .3), w0, .5)
add(fx, owl(), w0 + .6, .35)
add(fx, snap_twig(), cap_with("didn")["t0"], .9)
m0, m1 = span("mesa"); add(fx, wind(m1 - m0 + .3), m0, .8); add(fx, howl(2.4, 420, 760) * .5, m0 + .5, .35)
p0, p1 = span("pelt"); add(fx, growl(1.6, 50), p0 + .3, .6); add(fx, heartbeat(), p0 + 1.0, .5)
add(fx, rip(), cap_with("skin")["t0"] + .1, .6)
add(fx, boom(1.4, 90, 30), cap_with("kills")["t0"] + .05, .6)
a0, a1 = span("animals"); add(fx, crickets(a1 - a0, 3), a0, .25)
add(fx, howl(1.6, 520, 900), EV["seq"][0], .45)
add(fx, bp(rng.normal(0, 1, int(.25 * SR)), 300, 1200) * env_exp(int(.25 * SR), .06), EV["seq"][1] + .05, .6)   # deer snort
add(fx, bark(), EV["seq"][2] + .05, .5); add(fx, bark(360, 230, .16), EV["seq"][2] + .32, .35)
nb = shot("notebook"); add(fx, whoosh(.3, .5), nb["t0"] + .1); add(fx, scribble(.6), nb["t0"] + .5, .7); add(fx, scribble(.4), nb["t0"] + 1.4, .6)
for r_ in EV["rules"]: add(fx, stamp_thud(), r_ + .05, .9)
add(fx, flash_click(), EV["flash"], .9)
e0, e1 = span("eyes"); add(fx, crickets(e1 - e0, 5), e0, .3)
e2 = shot("eyes2"); add(fx, riser(e2["t1"] - e2["t0"]), e2["t0"], .5); add(fx, boom(1.6, 80, 30), e2["t0"], .5)
j0, j1 = span("joints"); add(fx, crickets(1.2, 7), j0, .3)                                     # ...then the crickets stop
add(fx, bone_crack(), j0 + 1.1, .9); add(fx, bone_crack(), j0 + 1.8, .8); add(fx, growl(.9, 55), j0 + 2.2, .5)
t0_, t1_ = span("tape"); add(fx, flash_click(), t0_ + .05, .8); add(fx, tape_garble(t1_ - t0_), t0_ + .1, .3)
b0, b1 = span("bed"); add(fx, snore(b1 - b0), b0, .25)
h0, h1 = span("hallway")
k = 0
while h0 + .2 + k * .19 < h1:
    add(fx, scratch(), h0 + .2 + k * .19 + rng.uniform(0, .05), .9 if k % 4 < 2 else .5); k += 1
add(fx, whimper(), h0 + .9, .45); add(fx, whimper(.8, 1050, 700), h0 + 2.4, .4)
add(fx, boom(1.6, 260, 50), EV["window"], .8); add(fx, hp(rng.normal(0, 1, int(.3 * SR)), 2000) * env_exp(int(.3 * SR), .06), EV["window"], .4)
add(fx, riser(SCARE - EV["window"]), EV["window"], .6)
add(fx, heartbeat(), shot("climax")["t0"] + .2, .7); add(fx, heartbeat(), shot("climax")["t0"] + 1.3, .8); add(fx, heartbeat(), shot("climax")["t0"] + 2.3, .9)
# ---- the scare: the WRONG bark, then the sub-bass boom and an echo tail over the dark hold
add(fx, bark(wrong=True), SCARE, 1.3)
add(fx, boom(3.0, 170, 26), BOOM, 1.5)
add(fx, hp(rng.normal(0, 1, int(.4 * SR)), 1500) * env_exp(int(.4 * SR), .08), BOOM, .5)
n = int(1.2 * SR); tt = np.arange(n) / SR
sub = np.sin(2 * np.pi * (34 + 10 * np.exp(-tt / .2)) * tt) * env_exp(n, .45)
for d, g in [(0, 1.0), (.24, .55), (.48, .3)]:
    add(fx, sub, BOOM + d, g * 1.1)

# ------------------------------------------------------------------ music: drone + warped music box "Jingle Bells" in C minor
def music():
    m = np.zeros(N)
    pad = np.zeros(N)
    for f, a in [(65.41, .5), (98.0, .32), (155.56, .18), (130.81, .25)]:
        for det in (-.25, .25):
            pad += a * (2 * ((t * (f + det)) % 1) - 1)
    pad = lp(lp(pad, 380), 600)
    pad *= .55 + .45 * np.sin(2 * np.pi * t / 9.0) ** 2
    m += pad * .22
    subp = np.zeros(N)
    step = 60 / 140 / 2
    k = 0
    while k * step < SH["hall_stop"]:
        n = int(.18 * SR); tt = np.arange(n) / SR
        add(subp, np.sin(2 * np.pi * 55 * tt) * env_exp(n, .07) * (1 if k % 2 == 0 else .55), k * step)
        k += 1
    m += subp * .55
    A4, B4, C5, D5, E5, G4, E4 = 440.0, 493.88, 523.25, 587.33, 659.25, 392.0, 329.63
    mel = [(E5, 1), (C5, 1), (A4, 2), (B4, 1), (C5, 1), (B4, 2), (A4, 1), (G4, 1), (E4, 2), (A4, 4),
           (E5, 1), (D5, 1), (C5, 2), (B4, 1), (G4, 1), (A4, 4)]
    beat = .4
    tt0, i = SH["story_in"] + .2, 0
    while tt0 < SCARE - 1.2:
        f, b = mel[i % len(mel)]
        f *= (1 + .006 * math.sin(tt0 * 1.7)) * (1 - .0025 * (tt0 - SH["story_in"]))   # tape warp, slowly going flat
        n = int(1.6 * SR); tt = np.arange(n) / SR
        s = (np.sin(2 * np.pi * f * tt) + .3 * np.sin(2 * np.pi * f * 2.76 * tt) * env_exp(n, .1)) * env_exp(n, .5)
        add(m, s * .07, tt0); add(m, s * .025, tt0 + .29)
        tt0 += b * beat * (1 + .002 * i); i += 1
    eerie = np.sin(2 * np.pi * 1318.5 * t + 2 * np.sin(2 * np.pi * 5 * t)) * .02
    m += eerie * np.clip((t - (SCARE - 12)) / 4, 0, 1)
    m *= np.where(t < SCARE - .25, 1.0, np.clip(1 - (t - SCARE + .25) / .05, 0, 1))
    return m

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
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/_rb_in.wav", "-af", f"rubberband=pitch={ratio}:formant=shifted", "/tmp/_rb_out.wav"], check=True)
    y, _ = sf.read("/tmp/_rb_out.wav")
    return y[:len(x)] if len(y) >= len(x) else np.pad(y, (0, len(x) - len(y)))

def krampus_fx(v, final=False):
    """big, bestial: dry + octave-down body + throat growl riding the voice envelope + breath + cavern reverb."""
    pad = int((3.0 if final else 1.6) * SR)
    v = np.pad(v, (0, pad))
    low = lp(rb(v, .5), 600) * .55
    env = lp(np.abs(v), 25); env = env / (env.max() + 1e-9)
    n = len(v); tt = np.arange(n) / SR
    rasp = lp(rng.normal(0, 1, n), 900) * (.6 + .4 * np.sin(2 * np.pi * 31 * tt)) * env * .35
    breath = bp(rng.normal(0, 1, n), 1500, 6000) * env * .12
    det = np.roll(rb(v, .97), int(.019 * SR)) * .25
    dry = v + low + rasp + np.roll(breath, int(.02 * SR)) + det
    dry = np.tanh(1.4 * dry) / 1.4
    wet = fftconvolve(dry, reverb_ir(2.8 if final else 1.5, .75 if final else .4))[:len(dry)]
    out = dry * .85 + wet * (.55 if final else .36)
    if final:   # "...good ...good" echo into the dark
        for d, g in ((.36, .4), (.72, .22), (1.08, .12)):
            out += np.roll(lp(dry, 2200), int(d * SR)) * g
    return out

vo = np.zeros(N)
for l in TL:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"vo/{l['id']}.wav", "-ar", str(SR), "-ac", "1",
                    "-af", "highpass=f=60,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,bass=g=3:f=120",
                    f"vo/{l['id']}_48.wav"], check=True)
    v, _ = sf.read(f"vo/{l['id']}_48.wav")
    v = v / (np.abs(v).max() + 1e-9) * .8
    # ElevenLabs Adam: clean natural voice on every line, Krampus included (no pitch / growl FX)
    add(vo, v, l["start"], 1.0)
venv = lp(np.abs(vo), 6)
venv = np.clip(venv / (venv.max() + 1e-9) * 4, 0, 1)
mus = music() * (1 - .5 * venv)
fx *= (1 - .35 * venv)
mix = vo * 1.0 + fx * .55 + mus * .9
mix = np.tanh(mix * 1.1) / 1.1
fade = np.clip((END - t) / .12, 0, 1)        # gentle tail-out, never a hard cut
mix *= fade; mus *= fade
stereo = np.stack([mix, mix], 1)
stereo[:, 0] += .08 * np.roll(mus, 240); stereo[:, 1] -= .08 * np.roll(mus, 240)
sf.write("mix_raw.wav", stereo.astype(np.float32), SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "mix_raw.wav", "-af",
                "loudnorm=I=-14:TP=-2.0:LRA=11", "-ar", str(SR), "mix.wav"], check=True)
print("mix.wav written")
