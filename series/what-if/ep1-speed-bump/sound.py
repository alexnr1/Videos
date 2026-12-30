"""All the sound in code, driven by the car's own physics (build/info.json): engine, wind, tyres, a thump for every landing, creaks, glass, the duck's squeak, the splash. Voice = free local Chatterbox (assets/vo). -> build/final.wav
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
Z, Y, SP, AIR, LOAD = T.T; TS = I['SPL']; BU = I['bumps']; HI = [h for h in I['hits'] if h[0] < TS - .5]; alive = np.clip((TS + .05 - t) / .08, 0, 1)
# engine: 4 cylinders, gears, revs jump when the wheels leave the ground, labours on the climb
air = ip(smooth(AIR, 5)); mph = ip(smooth(SP, 6)) * 2.237; gear = np.array([0, 17, 33, 55, 85, 400.]); gi = np.clip(np.searchsorted(gear, mph) - 1, 0, 4); fr = np.clip((mph - gear[gi]) / (gear[gi + 1] - gear[gi]), 0, 1); rpm = 1900 + 2300 * np.where(gi == 4, np.clip((mph - 85) / 110, 0, 1), fr); k = 2400; rpm = np.interp(t, t[::k], smooth(rpm[::k], 2)); rpm = rpm + 2600 * air ** 2 * np.exp(-0.0 * t); f = rpm / 60 * 2 * (1 + .006 * np.interp(t, np.arange(0, END + .1, .05), R.standard_normal(int(END / .05) + 3)[:len(np.arange(0, END + .1, .05))])); ph = 2 * np.pi * np.cumsum(f) / SR
eng = sum(a * np.sin(ph * h + q) for h, a, q in ((.5, .5, 0), (1, 1, .4), (1.5, .45, 1), (2, .6, 2), (3, .32, .7), (4, .22, 1.9), (6, .12, .2))); eng = np.tanh(eng * 1.1) + .35 * bp(nz(END)[:N], 200, 1600) * (.5 + .5 * np.sin(ph)) ** 2; eng = lp(eng, 1700); L['car'] += (eng * (.105 + .045 * air) * alive)[:, None]
# wind and tyres
v2 = np.clip(mph / 100, .1, 2); w = nz(END)[:N]; sw = np.interp(t, np.arange(0, END + 1, .7), .8 + .3 * R.random(len(np.arange(0, END + 1, .7))))
for c in (0, 1): L['car'][:, c] += (bp(np.roll(w, 4001 * c), 250, 900) * .10 * v2 ** 1.3 + bp(np.roll(w, 7001 * c), 900, 5200, 1) * .075 * v2 ** 1.8) * sw * alive * (1 + .7 * air); L['car'][:, c] += bp(np.roll(w, 9001 * c), 70, 420) * .20 * np.clip(mph / 45, 0, 1.4) * (1 - air) * alive
boom = lambda d=1.2, f0=38, f1=60: (np.sin(2 * np.pi * (f0 * tl(d) + f1 * (1 - np.exp(-tl(d) * 16)) / 16)) + lp(nz(d), 220) * 1.4 * np.exp(-tl(d) * 9)) * np.exp(-tl(d) * 4.2)
def metal(d=.5, n=9, lo=300, hi=3200): x = tl(d); return sum(np.sin(2 * np.pi * q * x + R.random() * 6) * np.exp(-x * R.uniform(9, 26)) for q in R.uniform(lo, hi, n)) / n * 2
def thump(k): d = 1.0; return boom(d) * (.5 + .7 * k) + np.pad(lp(nz(.12), 1500) * np.exp(-tl(.12) * 40) * (1 + k), (0, int(d * SR) - int(.12 * SR))) + np.pad(metal(.6) * (.25 + .8 * k), (0, int(d * SR) - int(.6 * SR)))
def rattle(d, k): o = np.zeros(int((d + .3) * SR)); [o.__setitem__(slice(i, i + len(s)), o[i:i + len(s)] + s) for i, s in ((int(R.uniform(0, 1) ** 1.8 * d * SR), metal(.12, 4, 900, 5200) * R.uniform(.2, .8) * k) for _ in range(int(10 + 16 * k)))]; return o
def screech(d=.35): x = tl(d); return bp(np.sign(np.sin(2 * np.pi * np.cumsum(820 + 140 * np.sin(2 * np.pi * 9 * x)) / SR)) * .5 + nz(d) * .6, 700, 2600) * env(d, .02, .2)
def creak(d=.5, a=240, b=420): x = tl(d); p = np.cumsum(np.linspace(a, b, len(x)) * (1 + .1 * np.sin(2 * np.pi * 5 * x))) / SR; return bp((np.sin(2 * np.pi * p * .16) > .7) * nz(d) + .3 * np.sin(2 * np.pi * p) ** 9, 300, 3000) * env(d, .06, .2)
def squeak(d=.16, f=1500): x = tl(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + .45 * np.sin(np.pi * x / d))) / SR) * np.sin(np.pi * x / d) ** .7 + .3 * bp(nz(d), 2000, 6000) * np.sin(np.pi * x / d)
def glass(d=.9): x = tl(d); o = hp(nz(d), 3000) * np.exp(-x * 26); 
def glass(d=.9):
    x = tl(d); o = hp(nz(d), 3000) * np.exp(-x * 26)
    for _ in range(22): q = R.uniform(0, .4) ** 1.6; i = int(q * SR); y = x[:len(x) - i]; o[i:] += np.sin(2 * np.pi * R.uniform(2600, 8200) * y) * np.exp(-y * R.uniform(18, 50)) * R.uniform(.1, .4)
    return o
whoosh = lambda d=.5, lo=300, hi=4000: bp(nz(d), lo, hi) * np.sin(np.pi * tl(d) / d) ** 2
for i, (nm, a, b, _) in enumerate(BU):   # hitting each bump
    k = min(1, .12 + i * .16) if i < 9 else .5; add('fx', a + .10, thump(k), .20 + .35 * k); add('fx', a + .12, rattle(.4, k), .12)
    if i < 3: add('fx', a + .28, thump(k * .8), .16 + .25 * k)   # back wheels
    if 2 < i < 8: add('fx', a + .05, creak(.5, 200, 480), .10); add('fx', b - .1, whoosh(.8, 250, 2600), .30)
for h, d, v in HI:
    if v < 1.5: continue
    k = min(1.3, v / 19); add('fx', h, thump(k), .32 + .55 * k); add('fx', h + .02, rattle(.7, k), .20 * k + .06); add('fx', h + .05, screech(.25 + .2 * min(1, k)), .06 + .06 * k, .1); add('fx', h + .22, creak(.45, 420, 260), .10 * k + .03); add('fx', h + .03, squeak(.15, 1300 + 300 * R.random()), .10, .25)
bt = [b for _, _, b, _ in BU]; near = lambda x: min((h[0] for h in HI if h[0] > x - .2), default=x)
for x, g in ((bt[4], .30), (bt[5] + .5, .34), (bt[7], .40)): add('fx', near(x) if near(x) - x < .6 else x, glass(), g, .1)
for x in np.arange(bt[6] + .3, TS, .55): add('car', x, metal(.10, 4, 500, 1800) * R.uniform(.4, 1), .025, .2)   # the loose bonnet
for i, x in enumerate(np.arange(I['TLAST'] - 9.0, I['TLAST'] - 1.6, .5)): add('fx', x, sum(np.sin(2 * np.pi * q * tl(.2)) for q in (988, 1318)) * env(.2, .005, .05), .035, .2)   # dashboard alarm in the long fall
for q in np.arange(bt[7] + 7.6, bt[7] + 11, .43): add('fx', q, bp(np.sin(2 * np.pi * np.cumsum(1500 + 700 * np.sin(2 * np.pi * 3.2 * tl(.3))) / SR), 800, 4000) * env(.3, .02, .1), .035, R.uniform(-.6, .6))   # gulls
add('fx', I['ROLL'], whoosh(2.9, 180, 1500), .55)
# splash, airbag, under water
x = tl(1.9); add('fx', TS, boom(1.6, 30, 70), .95); add('fx', TS, (bp(nz(1.9), 350, 7000) * np.exp(-x * 2.6) + lp(nz(1.9), 500) * np.exp(-x * 2) * 1.3) * np.clip(x / .01, 0, 1), .55); add('fx', TS + .06, lp(nz(.25), 3000) * np.exp(-tl(.25) * 30), .8)
for q in np.arange(TS + .5, END - .06, .045): d = .05; fq = R.uniform(320, 900); add('fx', q, np.sin(2 * np.pi * np.cumsum(np.linspace(fq, fq * 1.7, int(d * SR))) / SR) * np.hanning(int(d * SR)), .10, R.uniform(-.5, .5))
add('fx', TS + 1.25, squeak(.22, 1200), .22, .1)
# music: a light bouncy bass and claps that climbs a key at every bump and drops out before the big moments
hz = lambda m: 440 * 2 ** ((m - 69) / 12); B = 60 / 118
def pluck(m, d=.24): y = tl(d); return (np.sin(2 * np.pi * hz(m) * y) + .5 * np.sin(4 * np.pi * hz(m) * y) + .22 * np.sin(6 * np.pi * hz(m) * y)) * np.exp(-y * 11) * np.clip(y / .004, 0, 1)
kick = lambda: np.sin(2 * np.pi * (48 * tl(.22) + 90 * (1 - np.exp(-tl(.22) * 40)) / 40)) * np.exp(-tl(.22) * 15); clap = lambda: bp(nz(.14), 900, 4200) * np.exp(-tl(.14) * 32); hat = lambda: hp(nz(.05), 7000) * np.exp(-tl(.05) * 80)
TA = [a for _, a, _, _ in BU]; step = lambda q: sum(a < q for a in TA[:9]); top = TA[8] + 3.2; PAT = [0, None, 7, 0, None, 10, 12, None, 0, None, 7, 0, 5, None, 7, 3]; q = 0.; n = 0
while q < TS - .1:
    s = step(q); m = 45 + s; quiet = top - 0 < q < I['TLAST'] - 1.3
    if not quiet:
        d = PAT[n % 16]; 
        if d is not None: add('music', q, pluck(m + d), .30); add('music', q, pluck(m + d + 24, .2), .12 + .012 * s, .2)
        if n % 4 == 0: add('music', q, kick(), .42)
        if n % 8 == 4: add('music', q, clap(), .34)
        if s > 1 and n % 2: add('music', q, hat(), .16, -.2)
        if s > 4 and n % 16 in (6, 14): add('music', q, sum(pluck(m + e + 24, .3) for e in (0, 3, 7)), .05, -.2)
    q += B / 2; n += 1
d = I['TLAST'] - 1.3 - top; y = tl(d); add('music', top, sum(np.sin(2 * np.pi * np.cumsum(hz(m) * 2 ** (np.linspace(0, 1, len(y)) ** 1.5 * 7 / 12) * (1 + .004 * np.sin(2 * np.pi * 5 * y + m))) / SR) for m in (45, 52, 57, 60)) * (y / d) ** 1.4 * np.clip((d - y) / .1, 0, 1), .11)   # one long rising chord up the 300 m bump
# voice
VO = json.load(open('vo.json')); duck = np.ones(N)
for id_, at, g in VO:
    s, r = sf.read(f'assets/vo/{id_}.wav'); s = s if s.ndim == 1 else s.mean(1); s = librosa.resample(s.astype(np.float32), orig_sr=r, target_sr=SR); s, _ = librosa.effects.trim(s, top_db=38); s = hp(s, 110); s = s / (np.sqrt((s[np.abs(s) > .02] ** 2).mean()) + 1e-9) * .13; add('vo', at, s, g); i = int(at * SR); duck[max(0, i - 2400):i + len(s) + 4800] = .5
duck = np.interp(t, t[::480], smooth(duck[::480], 8)); mix = L['car'] * duck[:, None] * .8 + L['fx'] * (duck[:, None] * .3 + .7) + L['music'] * .62 * duck[:, None] + L['vo'] * 1.25; mix = np.stack([hp(mix[:, c], 36) + .55 * hp(mix[:, c], 1500, 1) for c in (0, 1)], 1); mix = np.tanh(mix * 1.3); mix[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]; sf.write('build/pre.wav', mix * .8, SR); print('ok', END)
import subprocess as sp; r = sp.run(['ffmpeg', '-hide_banner', '-i', 'build/pre.wav', '-af', 'loudnorm=I=-14.5:TP=-2:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(r[r.rindex('{'):]); sp.run(['ffmpeg', '-v', 'error', '-y', '-i', 'build/pre.wav', '-af', f"loudnorm=I=-14.5:TP=-3:LRA=11:linear=true:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']},alimiter=limit=0.60:attack=2:release=40:level=0", '-ar', '48000', 'build/final.wav'], check=True); print(j['input_i'], j['input_tp'])
