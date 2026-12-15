#!/usr/bin/env python3
"""ep07 THE ALTERNATE: synthesize every SFX + the music bed locally (numpy/scipy, no samples) and mix with the
ElevenLabs Brian voice (vo/*.wav from el_vo.py) -> mix.wav. Every event is timed from shots.json / timeline.json."""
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
def clank(seed=0, f=140):   # heavy steel on steel
    r = np.random.default_rng(seed + 300); n = int(1.4 * SR); tt = np.arange(n) / SR
    s = np.zeros(n)
    for fr, a, d in ((f, 1, .35), (f * 2.76, .5, .22), (f * 5.4, .3, .12), (f * 8.9, .2, .06)):
        s += a * np.sin(2 * np.pi * fr * tt + r.uniform(0, 6)) * env_exp(n, d)
    s += bp(r.normal(0, 1, n), 400, 5000) * env_exp(n, .02) * .9
    return np.tanh(1.6 * s) * .8

def screech(dur):   # brake shoes on the guide rails: a squealing metal cluster with jitter
    n = int(dur * SR); tt = np.arange(n) / SR
    s = np.zeros(n)
    for f, a in ((1760, .5), (2350, .35), (3120, .25), (1240, .3)):
        jit = 1 + .012 * np.sin(2 * np.pi * 7.3 * tt) + .006 * lp(noise(n, int(f)), 30) * 40
        s += a * np.sin(2 * np.pi * np.cumsum(f * jit) / SR)
    s += bp(noise(n, 21), 2000, 8000) * .5
    e = np.clip(tt / .05, 0, 1) * np.clip((dur - tt) / .12, 0, 1) * (.7 + .3 * np.abs(np.sin(2 * np.pi * 11 * tt)))
    return np.tanh(1.3 * s * e) * .55

def rush(dur, spd):   # wind rushing up the shaft, loudness follows the drop speed
    n = int(dur * SR)
    return bp(noise(n, 31), 180, 2400) * spd[:n] * .55 + lp(noise(n, 32), 120) * spd[:n] * .8

def rumble(dur, seed=41):
    n = int(dur * SR); tt = np.arange(n) / SR
    return (lp(noise(n, seed), 90) * 3 + np.sin(2 * np.pi * 38 * tt) * .2) * .5

def bulb_pop():
    n = int(.25 * SR); tt = np.arange(n) / SR
    return hp(noise(n), 1200) * env_exp(n, .01) * .9 + np.sin(2 * np.pi * 900 * tt) * env_exp(n, .02) * .3

def grille(dur):   # the scissor gate folding: ratcheting clacks over a steel scrape
    n = int(dur * SR); tt = np.arange(n) / SR
    s = bp(noise(n, 51), 900, 4000) * .25 * np.clip(tt / .1, 0, 1) * np.clip((dur - tt) / .1, 0, 1)
    k = 0; tc = .02
    while tc < dur - .05: add(s, ratchet(), tc, .7); tc += .075 + .02 * k; k += 1
    return s

def ring(dur):   # a desk-phone line ringing (two-tone trill)
    n = int(dur * SR); tt = np.arange(n) / SR
    tone = np.sin(2 * np.pi * 480 * tt) + np.sin(2 * np.pi * 620 * tt)
    gate = ((tt % .1) < .05) * ((tt % 1.2) < .7)
    return tone * gate * .18

def hangup():   # line dead: click, then the three falling disconnect tones
    s = np.zeros(int(1.4 * SR)); add(s, switch_click(), 0, .9)
    for k, f in enumerate((985, 1370, 1776)[::-1]):
        n = int(.28 * SR); tt = np.arange(n) / SR
        add(s, np.sin(2 * np.pi * f * tt) * np.clip((.28 - tt) / .03, 0, 1) * np.clip(tt / .01, 0, 1) * .25, .25 + k * .33)
    return s

def creak(dur=1.4, seed=8):   # a slow door hinge
    n = int(dur * SR); tt = np.arange(n) / SR
    f = 320 + 160 * np.sin(2 * np.pi * .7 * tt) + 40 * lp(noise(n, seed), 20) * 30
    pulses = (np.sin(2 * np.pi * np.cumsum(f) / SR) > .6).astype(float)
    s = bp(pulses + .3 * noise(n, seed + 1), 300, 3000) * np.sin(np.pi * tt / dur) ** .6
    return s * .5

def beep_alarm():
    n = int(.18 * SR); tt = np.arange(n) / SR
    return np.sin(2 * np.pi * 2900 * tt) * np.clip((.18 - tt) / .02, 0, 1) * .22

def whisper_bed(dur, seed=81):   # breathy, unintelligible whisper texture
    n = int(dur * SR); tt = np.arange(n) / SR
    am = np.clip(lp(noise(n, seed), 4) * 10, 0, 1)
    return bp(noise(n, seed + 1), 2500, 7000) * am * .25

def distort_knock(seed=0):
    return np.tanh(4 * knock()) * .9 + lp(noise(int(.35 * SR), seed + 200), 300) * env_exp(int(.35 * SR), .08) * 1.2

# ------------------------------------------------------------------ timeline anchors
EV = SH["ev"]; SHOTS = SH["shots"]
LN = {l["id"]: l for l in TL}
def shots_of(name): return [x for x in SHOTS if x["scene"] == name]
def first(name): return shots_of(name)[0]["t0"]
def cap_re(pat, after=0): return next(c for c in SH["caps"] if re.search(pat, c["html"], re.I) and c["t0"] >= after)
BRAKE, STOP, BULB0, BULB1, GR0 = EV["brake"], EV["stop"], EV["bulb0"], EV["bulb1"], EV["grille0"]
REV, STORY, SCARE, BOOM = EV["reveal"], EV["story"], EV["scare"], EV["boom"]

# the drop, replicated from engine.js: base velocity, normalised to 13 floors, ratchet warp
def ease(u): u = min(1, max(0, u)); return -(math.cos(math.pi * u) - 1) / 2
def vraw(tt):
    if tt < .35: return 0
    j = min(1, (tt - .35) / .12); v = j * (.71 + 2.3 * ease((tt - .35) / 4.4))
    if tt < BRAKE: return v
    if tt >= STOP: return 0
    vb = .71 + 2.3 * ease((BRAKE - .35) / 4.4); u = (tt - BRAKE) / (STOP - BRAKE)
    return vb * (1 - u) ** 1.25
DT = 1 / 600; POS = [0.0]
for k in range(1, int((STOP + DT) / DT) + 1): POS.append(POS[-1] + vraw((k - .5) * DT) * DT)
KN = 13 / POS[-1]
def posB(tt): return 0 if tt <= 0 else 13 if tt >= STOP else POS[min(len(POS) - 1, round(tt / DT))] * KN
def RA(tt): return .84 * min(1, max(0, (tt - .5) / .4)) * min(1, max(0, (BRAKE - tt) / .5))
def pos(tt): b = posB(tt); k = math.floor(b); u = b - k; return k + u - RA(tt) * math.sin(2 * math.pi * u) / (2 * math.pi)
grid = np.arange(0, STOP + .5, .005); P = np.array([pos(x) for x in grid])
V = np.gradient(P, grid); VM = V[grid < BRAKE].max()

# ---- 0-10 s: the drop
add(fx, clank(0, 120), .3, 1.0); add(fx, boom(2.0, 150, 30), .3, .9)                 # cable release: the cage lurches
spd = np.interp(t, grid, np.clip(V / VM, 0, 1), right=0)
add(fx, rush(STOP + .3, spd), 0, .9)
add(fx, rumble(STOP + .2) * np.clip(spd[:int((STOP + .2) * SR)] * 1.5, .2, 1), 0, .8)
for q in np.arange(.25, 13, .25):                                                       # cable clicks, quickening
    i = np.argmax(P >= q)
    if P[i] >= q and grid[i] < BRAKE + .2: add(fx, ratchet(), grid[i], .45 if q % 1 else .9)
for k in range(1, 14):                                                                  # every floor slab: a heavy tick
    i = np.argmax(P >= k - .5)
    if grid[i] < BRAKE: add(fx, tick(), grid[i], .6)
add(fx, screech(STOP - BRAKE + .15), BRAKE, 1.0)                                       # emergency brakes
add(fx, riser(STOP - 5.0), 5.0, .35)
add(fx, clank(3, 90), STOP, 1.2); add(fx, boom(2.4, 120, 26), STOP, 1.2)               # slam at FLOOR -14
add(fx, creak(1.0, 4), STOP + .15, .5)                                                  # the cable groans, bouncing
add(fx, lamp_buzz(BULB1 + .1, 3), 0.0, .4)
for k in range(5): add(fx, bulb_pop(), BULB0 + k * .09 + .02 * (k % 2), .35)
add(fx, bulb_pop(), BULB1, .8); add(fx, power_down(.8), BULB1, .6)                      # the bulb dies
for k in range(3): add(fx, heartbeat(), BULB1 + .1 + k * .55, .5)
add(fx, grille(REV - GR0), GR0, .9)                                                     # the steel grille slides open
n_ = int(1.6 * SR); tt_ = np.arange(n_) / SR
sub = np.sin(2 * np.pi * (34 + 14 * np.exp(-tt_ / .2)) * tt_) * env_exp(n_, .55)
add(fx, boom(3.2, 170, 24), REV, 1.5); add(fx, sting(2.2), REV, 1.2); add(fx, sub, REV, 1.2)   # THE ALTERNATE

# ---- story
for h in SH["hud"][1:]: add(fx, blip(), h["t"], 1.0)
ts = STORY + .5
while ts < first("call"): add(fx, clock_tick(), ts, .35); ts += 1.0
add(fx, server_hum(SCARE - STORY), STORY, .35)                                          # the dispatch room hum, all night
add(fx, ring(1.4), first("call") - .1, .8)
add(fx, whisper_bed(first("callerid") - first("closet")), first("closet"), .6)
for k in range(4): add(fx, heavy_step(k), first("downstairs") + .4 + k * .7, .3)         # someone moving downstairs
add(fx, sting(1.4), first("callerid2"), .5)
add(fx, ring(2.2), first("lines"), 1.0)                                                 # the second line
add(fx, riser(first("leo_fear") - first("wave")), first("wave"), .3)
for k in range(8): add(fx, heartbeat(), first("leo_fear") + k * .62, .4 + .04 * k)
add(fx, whisper_bed(first("dossier") - first("slats"), 85), first("slats"), .5)
add(fx, sting(1.6), first("face"), .6)
for k in range(6): add(fx, heavy_step(k + 4), first("stairs") + .2 + k * .72, .35 + .1 * k)   # slow, heavy, closer
add(fx, boom(1.4, 80, 30), first("stairs2") + .15, .6); add(fx, creak(1.0, 5), first("stairs2") + .25, .6)
add(fx, creak(1.8, 9), first("closet_open"), .9)
add(fx, whisper_bed(first("map") - first("receiver"), 87), first("receiver"), .45)
add(fx, riser(first("dead") - first("map")), first("map"), .35)
add(fx, hangup(), first("dead") + .4, 1.0)
for k in range(4): add(fx, beep_alarm(), cap_re(r"red", first("sensor"))["t0"] + k * .35, 1.0)
for k in range(5): add(fx, heartbeat(), first("glassdoor") + k * .7, .45 + .05 * k)
for kt in EV["knocks"]: add(fx, knock(), kt, 1.0)
add(fx, riser(SCARE - first("keys")), first("keys"), .5)
add(fx, distort_knock(1), SCARE + .08, 1.1); add(fx, distort_knock(2), SCARE + .3, 1.2)   # in the black: knock knock
add(fx, boom(3.0, 160, 22), BOOM, 1.6)
for d, g in [(0, 1.0), (.24, .55), (.48, .3)]: add(fx, sub, BOOM + d, g * 1.15)

# ------------------------------------------------------------------ music: low dread drone, a pulse that quickens
def music():
    m = np.zeros(N)
    pad = np.zeros(N)
    for f, a in [(69.30, .5), (103.83, .3), (82.41, .22), (138.59, .2)]:
        for det in (-.3, .3):
            pad += a * (2 * ((t * (f + det)) % 1) - 1)
    pad = lp(lp(pad, 320), 520) * (.55 + .45 * np.sin(2 * np.pi * t / 8.0) ** 2)
    m += pad * .2
    pulse = np.zeros(N)
    pt = STORY + .3
    while pt < SCARE - .3:
        n = int(.5 * SR); tt = np.arange(n) / SR
        add(pulse, np.sin(2 * np.pi * 46 * tt) * env_exp(n, .12), pt, .5)
        pt += 1.4 if pt < first("stairs") else .85
    m += pulse
    eerie = np.sin(2 * np.pi * 1244.5 * t + 2 * np.sin(2 * np.pi * 5 * t)) * .02
    m += eerie * np.clip((t - first("receiver")) / 2.5, 0, 1)
    m *= np.where(t < STORY - .1, .3, 1.0)                                               # the drop is mostly SFX
    m *= np.where((t > first("silence")) & (t < first("receiver")), .15, 1.0)          # Silence.
    m *= np.where(t < SCARE - .25, 1.0, 0.0)
    return m

vo = np.zeros(N)
for l in TL:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"vo/{l['id']}.wav", "-ar", str(SR), "-ac", "1",
                    "-af", "highpass=f=60,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,bass=g=2:f=120",
                    f"vo/{l['id']}_48.wav"], check=True)
    v, _ = sf.read(f"vo/{l['id']}_48.wav")
    v = v / (np.abs(v).max() + 1e-9) * .8
    add(vo, v, l["start"], 1.0)     # ElevenLabs Brian: clean natural voice, no FX
# ducking envelope: fast attack (30 ms), slow release (450 ms), so the music and FX settle under the voice
# instead of pumping back up in every tiny gap between words
_B = int(.01 * SR); _nb = len(vo) // _B + 1
_r = np.sqrt(np.add.reduceat(np.pad(vo, (0, _nb * _B - len(vo))) ** 2, np.arange(0, _nb * _B, _B)) / _B)
_e = np.zeros(_nb); _a, _rl = 1 - np.exp(-.01 / .03), 1 - np.exp(-.01 / .45)
for k in range(1, _nb): _e[k] = _e[k - 1] + (_r[k] - _e[k - 1]) * (_a if _r[k] > _e[k - 1] else _rl)
venv = np.interp(np.arange(len(vo)), np.arange(_nb) * _B, _e)
venv = np.clip(venv / (np.percentile(_e[_e > 0], 95) + 1e-9) * 1.4, 0, 1)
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
