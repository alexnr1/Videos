"""All the sound in code, from the car's own path (build/info.json): engine, wind that goes with the real falling speed, near silence at every edge, a deep drop note under every fall, thumps, cave echo, geyser, lava, the quiet in the middle of the Earth. Voice = free local Chatterbox. -> build/final.wav
usage: work/tts/cb/bin/python sound.py"""
import numpy as np, json, os, soundfile as sf, librosa; from scipy.signal import butter, sosfilt, fftconvolve
os.chdir(os.path.dirname(os.path.abspath(__file__))); SR = 48000; I = json.load(open('build/info.json')); END = I['FRAMES'] / 60; N = int(END * SR); R = np.random.default_rng(4); t = np.arange(N) / SR; tl = lambda d: np.arange(int(d * SR)) / SR; nz = lambda d: R.standard_normal(int(d * SR))
bp = lambda x, lo, hi, o=2: sosfilt(butter(o, [lo, min(hi, 23000)], 'band', fs=SR, output='sos'), x); lp = lambda x, f, o=2: sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x); hp = lambda x, f, o=2: sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
L = {k: np.zeros((N, 2)) for k in ('car', 'fx', 'music', 'vo')}
def add(bus, at, s, g=1., pan=0.):
    i = int(at * SR); s = s[max(0, -i):]; i = max(0, i); n = min(len(s), N - i)
    if n > 0: p = (pan + 1) / 2 * np.pi / 2; L[bus][i:i + n, 0] += s[:n] * g * np.cos(p) * 1.3; L[bus][i:i + n, 1] += s[:n] * g * np.sin(p) * 1.3
env = lambda d, a=.02, r=.1: np.clip(tl(d) / a, 0, 1) * np.clip((d - tl(d)) / r, 0, 1)
T = np.array(I['trace'], float); tt = np.arange(len(T)) / 60; ip = lambda y: np.interp(t, tt, y); smooth = lambda x, s: np.convolve(np.pad(x, 3 * s, 'edge'), np.hanning(2 * s + 1) / np.hanning(2 * s + 1).sum(), 'same')[3 * s:-3 * s]
Z, Y, SP, AIR, LOAD = T.T; E = I['EV']; HI = I['hits']; HO = I['holes']; gate = lambda a, b, fa=.15, fb=.15: np.clip((t - a) / fa, 0, 1) * np.clip((b - t) / fb, 0, 1)
air = ip(smooth(AIR, 5)); spd = ip(smooth(SP, 6)); mph = np.minimum(spd * 2.237, 400); up8 = np.clip((t - E['in8']) / .3, 0, 1); wet = gate(E['splash'], E['geyser'] + .1, .03, .1); hang = gate(E['stop'], E['tip'] + .1, .2, .2); core = np.exp(-((t - E['mid']) / .62) ** 2); far = np.exp(-((t - E['hang']) / .55) ** 2); apex = np.exp(-((t - E['apex']) / .5) ** 2); hush = (1 - .97 * core) * (1 - .92 * far) * (1 - .7 * apex) * (1 - .9 * hang)
# engine: revs jump when the wheels leave the ground, idles at the edge, dies in the lake
road = np.minimum(mph, 90); gear = np.array([0, 17, 33, 55, 95.]); gi = np.clip(np.searchsorted(gear, road) - 1, 0, 3); fr = np.clip((road - gear[gi]) / (gear[gi + 1] - gear[gi]), 0, 1); rpm = np.where(road < 5, 950, 1800 + 2100 * fr); k = 2400; rpm = np.interp(t, t[::k], smooth(rpm[::k], 2)) + 2300 * np.minimum(air ** 2, 1) * np.exp(-np.maximum(0, t - E['in8']) * .3); f = rpm / 60 * 2; ph = 2 * np.pi * np.cumsum(f) / SR
eng = sum(a * np.sin(ph * h + q) for h, a, q in ((.5, .5, 0), (1, 1, .4), (1.5, .45, 1), (2, .6, 2), (3, .32, .7), (4, .22, 1.9), (6, .12, .2))); eng = np.tanh(eng * 1.1) + .35 * bp(nz(END)[:N], 200, 1600) * (.5 + .5 * np.sin(ph)) ** 2; eng = lp(eng, 1700); alive = np.clip((E['splash'] + .05 - t) / .08, 0, 1) + .55 * np.clip((t - E['out7']) / .5, 0, 1) * (1 - .8 * up8); L['car'] += (eng * (.10 + .03 * air) * alive * (1 - .7 * hang) * (1 - .5 * apex))[:, None]
# wind: follows the real speed, so every fall climbs from nothing to a roar
v2 = np.clip(spd * 2.237 / 100, 0, 2.6); w = nz(END)[:N]; g8 = np.arange(0, END + 1, .7); sw = np.interp(t, g8, .85 + .25 * R.random(len(g8)))
for c in (0, 1): L['car'][:, c] += (bp(np.roll(w, 4001 * c), 220, 900) * .115 * v2 ** 1.3 + bp(np.roll(w, 7001 * c), 900, 5200, 1) * .062 * v2 ** 1.5) * sw * (1 + .8 * air) * (1 - wet) * hush / (1 + .5 * up8); L['car'][:, c] += bp(np.roll(w, 9001 * c), 70, 420) * .20 * np.clip(mph / 45, 0, 1.4) * (1 - np.clip(air, 0, 1)) * (t < E['h7']) * (1 - hang)
boom = lambda d=1.2, f0=38, f1=60: (np.sin(2 * np.pi * (f0 * tl(d) + f1 * (1 - np.exp(-tl(d) * 16)) / 16)) + lp(nz(d), 220) * 1.4 * np.exp(-tl(d) * 9)) * np.exp(-tl(d) * 4.2)
def metal(d=.5, n=9, lo=300, hi=3200): x = tl(d); return sum(np.sin(2 * np.pi * q * x + R.random() * 6) * np.exp(-x * R.uniform(9, 26)) for q in R.uniform(lo, hi, n)) / n * 2
def thump(k): d = 1.0; return boom(d) * (.5 + .7 * k) + np.pad(lp(nz(.12), 1500) * np.exp(-tl(.12) * 40) * (1 + k), (0, int(d * SR) - int(.12 * SR))) + np.pad(metal(.6) * (.25 + .8 * k), (0, int(d * SR) - int(.6 * SR)))
def rattle(d, k): o = np.zeros(int((d + .3) * SR)); [o.__setitem__(slice(i, i + len(s)), o[i:i + len(s)] + s) for i, s in ((int(R.uniform(0, 1) ** 1.8 * d * SR), metal(.12, 4, 900, 5200) * R.uniform(.2, .8) * k) for _ in range(int(10 + 16 * k)))]; return o
def screech(d=.35): x = tl(d); return bp(np.sign(np.sin(2 * np.pi * np.cumsum(820 + 140 * np.sin(2 * np.pi * 9 * x)) / SR)) * .5 + nz(d) * .6, 700, 2600) * env(d, .02, .2)
def creak(d=.5, a=240, b=420): x = tl(d); p = np.cumsum(np.linspace(a, b, len(x)) * (1 + .1 * np.sin(2 * np.pi * 5 * x))) / SR; return bp((np.sin(2 * np.pi * p * .16) > .7) * nz(d) + .3 * np.sin(2 * np.pi * p) ** 9, 300, 3000) * env(d, .06, .2)
def squeak(d=.16, f=1500): x = tl(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + .45 * np.sin(np.pi * x / d))) / SR) * np.sin(np.pi * x / d) ** .7 + .3 * bp(nz(d), 2000, 6000) * np.sin(np.pi * x / d)
def glass(d=.9):
    x = tl(d); o = hp(nz(d), 3000) * np.exp(-x * 26)
    for _ in range(22): q = R.uniform(0, .4) ** 1.6; i = int(q * SR); y = x[:len(x) - i]; o[i:] += np.sin(2 * np.pi * R.uniform(2600, 8200) * y) * np.exp(-y * R.uniform(18, 50)) * R.uniform(.1, .4)
    return o
whoosh = lambda d=.5, lo=300, hi=4000: bp(nz(d), lo, hi) * np.sin(np.pi * tl(d) / d) ** 2

def drop(d, f0=210, f1=52): x = tl(d); p = 2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-x / d * 3.0)) / SR; return .40 * (np.sin(p) + .55 * np.sin(2 * p) + .30 * np.sin(3 * p)) * np.clip(x / .06, 0, 1) * np.clip((d - x) / .12, 0, 1)
rev = lambda s, d=1.6, m=.35: (lambda ir: np.pad(s, (0, len(ir) - 1)) + m * fftconvolve(s, ir))(nz(d) * np.exp(-tl(d) * 3.6 / d) / 32)
def drip(f=1300): x = tl(.12); return np.sin(2 * np.pi * np.cumsum(f * (1 + .5 * x / .12)) / SR) * np.exp(-x * 45)
def heli(d): x = tl(d); return (lp(nz(d), 500) * (np.maximum(0, np.sin(2 * np.pi * 13 * x)) ** 4) * 1.6 + bp(nz(d), 700, 2500) * .10) * np.sin(np.pi * x / d)
for i, (nm, a, b) in enumerate(HO):
    k = .14 + .2 * i; add('fx', a + .06, thump(k), .22 + .30 * k); add('fx', b, thump(k * 1.1), .22 + .30 * k); add('fx', a + .08, rattle(.4, k), .12)
add('fx', HO[1][1] + .10, bp(nz(.7), 400, 6000) * np.exp(-tl(.7) * 7), .34)   # the puddle on the glass
for i in range(4): add('fx', HO[1][1] + .87 + .55 * i, creak(.42, 500 + 90 * (i % 2), 700), .055, .25 * (-1) ** i)   # wipers
for h, d, v in HI:
    if v < 1.5 or h > E['splash'] + .5: continue
    k = min(1.35, v / 18); add('fx', h, thump(k), .34 + .55 * k); add('fx', h + .02, rattle(.7, k), .20 * k + .06); add('fx', h + .05, screech(.25 + .2 * min(1, k)), .05 + .05 * k, .1); add('fx', h + .22, creak(.45, 420, 260), .10 * k + .03); add('fx', h + .03, squeak(.15, 1300 + 300 * R.random()), .10, .25)
add('fx', E['l5'] + .02, glass(), .30, .1); add('fx', E['l6'] + .02, glass(), .36, .1); add('fx', E['splash'] + .1, glass(), .30, .1)
# the drops: a low note that slides down with you, so you feel it in your stomach
for a, b, g in ((HO[3][1] - .75, HO[3][2] - .9, .16), (E['h5'] + .1, E['h5B'], .30), (E['l5'] - 1.0, E['l5'], .16), (E['tip'] + .25, E['h6B'] + .1, .46), (E['l6'] - 1.7, E['l6'], .24), (E['h7'] + .25, E['splash'], .50), (E['apex'] + .15, E['in8'] + 1.6, .48), (E['hang'] + .3, END, .50)): add('fx', a, drop(b - a), g)
# hanging over the edge: brakes, metal creaking, pebbles, a heartbeat
add('fx', E['stop'] - 1.15, screech(1.1), .13); add('fx', E['stop'] - .02, thump(.35), .34)
for q, a, b in ((.5, 230, 330), (1.15, 340, 210), (1.75, 210, 430), (2.1, 300, 560)): add('fx', E['stop'] + q, rev(creak(.6, a, b), 1.4, .5), .15, R.uniform(-.4, .4))
for q in (.35, .95, 1.5, 1.95): add('fx', E['stop'] + q, np.concatenate([boom(.22, 44, 30) * .8, boom(.35, 40, 26)]), .30)
for q in np.arange(E['stop'] + .3, E['tip'], .13): add('fx', q + R.uniform(0, .08), metal(.05, 3, 1500, 5000) * R.uniform(.2, .8), .05, R.uniform(-.6, .6))
add('fx', E['stop'] + .8, creak(.7, 700, 900), .05, .3)   # the duck turning round
x = tl(2.0); add('fx', E['tip'] + .55, rev((bp(nz(2.0), 80, 1200) * (.6 + .4 * np.sin(2 * np.pi * 5.5 * x)) + .25 * sum(np.sin(2 * np.pi * q * x) for q in (311, 370, 466))) * np.sin(np.pi * x / 2.0) ** 1.5, 1.2, .4), .26)   # the train
wt = gate(E['tip'] - 1.5, E['h6O'] - 1, 1, .8); L['car'] += (bp(nz(END)[:N], 500, 4200, 1) * wt * .05)[:, None]
# crystal cave, the lake, the geyser
for q in np.arange(E['h7'] + 1.6, E['splash'], .16): add('fx', q, rev(np.sin(2 * np.pi * R.choice([1318, 1568, 1976, 2349, 2637]) * tl(.5)) * np.exp(-tl(.5) * 9), 1.2, .5), .032, R.uniform(-.7, .7))
S_ = E['splash']; x = tl(1.9); add('fx', S_, boom(1.6, 30, 70), .95); add('fx', S_, (bp(nz(1.9), 350, 7000) * np.exp(-x * 3.4) + lp(nz(1.9), 500) * np.exp(-x * 2) * 1.3) * np.clip(x / .01, 0, 1), .55)
for q in np.arange(S_ + .25, E['geyser'] + .4, .04): d = .05; fq = R.uniform(320, 900); add('fx', q, np.sin(2 * np.pi * np.cumsum(np.linspace(fq, fq * 1.7, int(d * SR))) / SR) * np.hanning(int(d * SR)), .10, R.uniform(-.5, .5))
d = E['geyser'] - S_ - .1; y = tl(d + .6); add('fx', S_ + .1, lp(nz(d + .6), 160) * (y / d) ** 2 * np.clip((d + .6 - y) / .1, 0, 1), 1.0)
d = E['out7'] - E['geyser'] + .9; y = tl(d); add('fx', E['geyser'], (bp(nz(d), 200, 6500, 1) * .9 + lp(nz(d), 200) * 1.2) * np.clip(y / .15, 0, 1) * np.clip((d - y) / 1.1, 0, 1), .30); add('fx', E['geyser'], boom(1.4, 30, 60), .8); add('fx', E['out7'] - .1, whoosh(.9, 300, 5000), .5)
add('fx', E['apex'] - 1.6, heli(4.0), .30, -.45)
# through the Earth
y = t; lava = gate(E['rock'], E['out8'] - 2.0, .9, 1.0) * (1 - .97 * core); L['car'] += (lp(nz(END)[:N], 140) * lava * .55 + bp(nz(END)[:N], 90, 700) * lava * .10 * (.7 + .3 * np.sin(2 * np.pi * .9 * t)))[:, None]
for q in np.arange(E['rock'] + .2, E['core'] - .3, .11): add('fx', q, bp(nz(.09), 300, 2200) * np.exp(-tl(.09) * 50), R.uniform(.03, .13), R.uniform(-.7, .7))
d = 2.6; y = tl(d); add('fx', E['mid'] - 1.3, rev(sum(np.sin(2 * np.pi * f * y * (1 + .0006 * i)) for i, f in enumerate((523.25, 783.99, 1046.5, 1174.7, 1568))) * np.sin(np.pi * y / d) ** 2, 1.8, .6), .060); add('fx', E['mid'] - .05, rev(squeak(.2, 1250), 1.8, .7), .30, .2)
add('fx', E['mid'] + .75, whoosh(1.2, 150, 2400), .6); add('fx', E['out8'] - .15, whoosh(.6, 300, 4000), .45)
for i, q in enumerate(np.arange(E['out8'] - .2, END - .5, .055)): add('fx', q, np.sin(2 * np.pi * 4300 * tl(.03)) * np.hanning(int(.03 * SR)) * (i % 9 < 5), .035 * float(np.clip((E['hang'] + 1 - q) / .4, 0, 1)), .5)   # crickets
add('fx', E['hang'] + .05, squeak(.22, 1200), .22, .1); add('fx', E['hang'] + .45, creak(.4, 240, 420), .08)
# music: a bouncy bass that climbs a key at every hole, cut dead at every edge
hz = lambda m: 440 * 2 ** ((m - 69) / 12); B = 60 / 122
def pluck(m, d=.24): y = tl(d); return (np.sin(2 * np.pi * hz(m) * y) + .5 * np.sin(4 * np.pi * hz(m) * y) + .22 * np.sin(6 * np.pi * hz(m) * y)) * np.exp(-y * 11) * np.clip(y / .004, 0, 1)
kick = lambda: np.sin(2 * np.pi * (48 * tl(.22) + 90 * (1 - np.exp(-tl(.22) * 40)) / 40)) * np.exp(-tl(.22) * 15); clap = lambda: bp(nz(.14), 900, 4200) * np.exp(-tl(.14) * 32); hat = lambda: hp(nz(.05), 7000) * np.exp(-tl(.05) * 80)
TA = [h[1] for h in HO] + [E['h5'], E['tip'], E['h7'], E['apex']]; OFF = [(HO[3][1] + .0, HO[3][1] + .7), (E['h5'] - .1, E['h5B']), (E['stop'] - .9, E['h6B']), (E['h7'] - .1, E['geyser'] + .1), (E['out7'] + 1.2, E['in8'] + .7), (E['mid'] - 1.5, E['mid'] + 1.1), (E['out8'] - .1, END)]; PAT = [0, None, 7, 0, None, 10, 12, None, 0, None, 7, 0, 5, None, 7, 3]; q = 0.; n = 0
while q < END - .1:
    s = sum(a < q for a in TA); m = 43 + s
    if not any(a <= q < b for a, b in OFF):
        d = PAT[n % 16]
        if d is not None: add('music', q, pluck(m + d), .30); add('music', q, pluck(m + d + 24, .2), .12 + .012 * s, .2)
        if n % 4 == 0: add('music', q, kick(), .42)
        if n % 8 == 4: add('music', q, clap(), .34)
        if s > 1 and n % 2: add('music', q, hat(), .16, -.2)
        if s > 4 and n % 16 in (6, 14): add('music', q, sum(pluck(m + e + 24, .3) for e in (0, 3, 7)), .05, -.2)
    q += B / 2; n += 1
d = E['tip'] - E['stop']; y = tl(d); add('music', E['stop'], sum(np.sin(2 * np.pi * np.cumsum(hz(m) * 2 ** (np.linspace(0, 1, len(y)) * 2 / 12) * (1 + .004 * np.sin(2 * np.pi * 5 * y + m))) / SR) for m in (69, 70, 76)) * (y / d) * np.clip((d - y) / .06, 0, 1), .045)   # thin rising strings over the edge
# voice
VO = json.load(open('vo.json')); duck = np.ones(N)
for id_, at, g in VO:
    s, r = sf.read(f'assets/vo/{id_}.wav'); s = s if s.ndim == 1 else s.mean(1); s = librosa.resample(s.astype(np.float32), orig_sr=r, target_sr=SR); s, _ = librosa.effects.trim(s, top_db=38); s = hp(s, 110); s = s / (np.sqrt((s[np.abs(s) > .02] ** 2).mean()) + 1e-9) * .13; add('vo', at, s, g); i = int(at * SR); duck[max(0, i - 2400):i + len(s) + 4800] = .5
duck = np.interp(t, t[::480], smooth(duck[::480], 8)); mix = L['car'] * duck[:, None] * .8 + L['fx'] * (duck[:, None] * .3 + .7) + L['music'] * .62 * duck[:, None] + L['vo'] * 1.25; mix = np.stack([hp(mix[:, c], 36) + .55 * hp(mix[:, c], 1500, 1) for c in (0, 1)], 1); mix = np.tanh(mix * 1.3); mix[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]; sf.write('build/pre.wav', mix * .8, SR); print('ok', END)
import subprocess as sp; r = sp.run(['ffmpeg', '-hide_banner', '-i', 'build/pre.wav', '-af', 'loudnorm=I=-14.5:TP=-2:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(r[r.rindex('{'):]); sp.run(['ffmpeg', '-v', 'error', '-y', '-i', 'build/pre.wav', '-af', f"loudnorm=I=-14.5:TP=-3:LRA=11:linear=true:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']},alimiter=limit=0.60:attack=2:release=40:level=0", '-ar', '48000', 'build/final.wav'], check=True); print(j['input_i'], j['input_tp'])
