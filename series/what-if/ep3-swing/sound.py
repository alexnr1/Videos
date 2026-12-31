"""All the sound in code, from the swing's own path (build/info.json): chains that creak at every turn, wind from the real speed, a low note under every drop, silence at every top and in space, giant duck quacks. Voice = free local Chatterbox. -> build/final.wav
usage: work/tts/cb/bin/python sound.py"""
import numpy as np, json, os, soundfile as sf, librosa; from scipy.signal import butter, sosfilt, fftconvolve
os.chdir(os.path.dirname(os.path.abspath(__file__))); SR = 48000; I = json.load(open('build/info.json')); END = I['FRAMES'] / 60; N = int(END * SR); R = np.random.default_rng(4); t = np.arange(N) / SR; tl = lambda d: np.arange(int(d * SR)) / SR; nz = lambda d: R.standard_normal(int(d * SR))
bp = lambda x, lo, hi, o=2: sosfilt(butter(o, [lo, min(hi, 23000)], 'band', fs=SR, output='sos'), x); lp = lambda x, f, o=2: sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x); hp = lambda x, f, o=2: sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
L = {k: np.zeros((N, 2)) for k in ('air', 'fx', 'music', 'vo')}
def add(bus, at, s, g=1., pan=0.):
    i = int(at * SR); s = s[max(0, -i):]; i = max(0, i); n = min(len(s), N - i)
    if n > 0: p = (pan + 1) / 2 * np.pi / 2; L[bus][i:i + n, 0] += s[:n] * g * np.cos(p) * 1.3; L[bus][i:i + n, 1] += s[:n] * g * np.sin(p) * 1.3
env = lambda d, a=.02, r=.1: np.clip(tl(d) / a, 0, 1) * np.clip((d - tl(d)) / r, 0, 1)

T = np.array(I['trace'], float); tt = np.arange(len(T)) / 60; ip = lambda y: np.interp(t, tt, y); smooth = lambda x, s: np.convolve(np.pad(x, 3 * s, 'edge'), np.hanning(2 * s + 1) / np.hanning(2 * s + 1).sum(), 'same')[3 * s:-3 * s]
TH, Y, SP, G = T.T; Q = I['LV']; E = I['EV']; SPF = I['SPF']; gate = lambda a, b, fa=.15, fb=.15: np.clip((t - a) / fa, 0, 1) * np.clip((b - t) / fb, 0, 1); y = ip(Y); spd = ip(smooth(SP, 5)); LQ = Q[-1]
vac = np.clip((y - 22000) / 50000, 0, 1); near = np.clip(1 - y / 90, 0, 1); kmh = np.minimum(spd, 420)
hush = np.ones(N)
for q in Q[2:]: hush *= 1 - .85 * gate(q['back'] - .1, q['drop'] + .05, .25, .25)
# wind: nothing at the top, a roar at the bottom
w = nz(END + 1)[:N]; g8 = np.arange(0, END + 1, .6); sw = np.interp(t, g8, .85 + .3 * R.random(len(g8))); v2 = np.clip(kmh / 45, 0, 2.7)
for c in (0, 1): L['air'][:, c] += (bp(np.roll(w, 4001 * c), 200, 900) * .12 * v2 ** 1.15 + bp(np.roll(w, 7001 * c), 900, 5600, 1) * .055 * v2 ** 1.3) * sw * (1 - vac) * hush
for c in (0, 1): L['air'][:, c] += bp(np.roll(w, 11003 * c), 300, 1100) * .035 * np.clip(y / 200, 0, 1) * (1 - vac) * (.6 + .4 * np.sin(2 * np.pi * .31 * t + c))
boom = lambda d=1.2, f0=38, f1=60: (np.sin(2 * np.pi * (f0 * tl(d) + f1 * (1 - np.exp(-tl(d) * 16)) / 16)) + lp(nz(d), 220) * 1.4 * np.exp(-tl(d) * 9)) * np.exp(-tl(d) * 4.2)
def metal(d=.5, n=9, lo=300, hi=3200): x = tl(d); return sum(np.sin(2 * np.pi * q * x + R.random() * 6) * np.exp(-x * R.uniform(9, 26)) for q in R.uniform(lo, hi, n)) / n * 2
def thump(k): d = 1.0; return boom(d) * (.5 + .7 * k) + np.pad(lp(nz(.12), 1500) * np.exp(-tl(.12) * 40) * (1 + k), (0, int(d * SR) - int(.12 * SR))) + np.pad(metal(.6) * (.25 + .8 * k), (0, int(d * SR) - int(.6 * SR)))
def creak(d=.5, a=240, b=420): x = tl(d); p = np.cumsum(np.linspace(a, b, len(x)) * (1 + .1 * np.sin(2 * np.pi * 5 * x))) / SR; return bp((np.sin(2 * np.pi * p * .16) > .7) * nz(d) + .3 * np.sin(2 * np.pi * p) ** 9, 300, 3000) * env(d, .06, .2)
def squeak(d=.16, f=1500): x = tl(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + .45 * np.sin(np.pi * x / d))) / SR) * np.sin(np.pi * x / d) ** .7 + .3 * bp(nz(d), 2000, 6000) * np.sin(np.pi * x / d)
whoosh = lambda d=.5, lo=300, hi=4000: bp(nz(d), lo, hi) * np.sin(np.pi * tl(d) / d) ** 2
def drop(d, f0=210, f1=52): x = tl(d); p = 2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-x / d * 3.0)) / SR; return .40 * (np.sin(p) + .55 * np.sin(2 * p) + .30 * np.sin(3 * p)) * np.clip(x / .06, 0, 1) * np.clip((d - x) / .12, 0, 1)
rev = lambda s, d=1.6, m=.35: (lambda ir: np.pad(s, (0, len(ir) - 1)) + m * fftconvolve(s, ir))(nz(d) * np.exp(-tl(d) * 3.6 / d) / 32)

rev = lambda s, d=1.6, m=.35: (lambda ir: np.pad(s, (0, len(ir) - 1)) + m * fftconvolve(s, ir))(nz(d) * np.exp(-tl(d) * 3.6 / d) / 32)
def chirp(f=3200, n=3): o = np.zeros(int(.12 * n * SR) + 2000); [o.__setitem__(slice(int(i * .11 * SR), int(i * .11 * SR) + int(.08 * SR)), np.sin(2 * np.pi * np.cumsum(f * (1 + .22 * np.sin(np.pi * tl(.08) / .08 * (1 + i % 2)))) / SR) * np.hanning(int(.08 * SR))) for i in range(n)]; return o
def quack(d=.34, f0=250, k=1.):   # reed buzz through two moving formants
    x = tl(d); f = f0 * (1 + .30 * np.exp(-x * 16) - .22 * x / d) * (1 + .012 * np.sin(2 * np.pi * 31 * x)); p = np.cumsum(f) / SR; b = 2 * (p % 1) - 1; b = np.tanh(3 * b) + .3 * nz(d); return (bp(b, 700 * k, 1300 * k) * 1.2 + bp(b, 1700 * k, 2700 * k) * .9 + lp(b, 420) * .35) * env(d, .012, .12)
def meow(d=.6): x = tl(d); f = 520 + 260 * np.sin(np.pi * np.clip(x / d, 0, 1) ** .7); p = np.cumsum(f) / SR; b = sum(np.sin(2 * np.pi * p * h) / h for h in range(1, 9)); return (bp(b, 600, 1500) + .6 * bp(b, 2200, 3400)) * np.sin(np.pi * x / d) ** .6
def gull(d=.34): x = tl(d); p = np.cumsum(1500 * (1 + .35 * np.sin(np.pi * x / d))) / SR; return (np.sin(2 * np.pi * p) + .5 * np.sin(4 * np.pi * p) + .3 * np.sin(6 * np.pi * p)) * np.sin(np.pi * x / d) ** .7
# park birds and far-off children, only near the ground
for q in np.concatenate([np.arange(.2, 9.6, .62), np.arange(E['land'] - .3, E['push'], .55)]): add('fx', q + R.uniform(0, .3), chirp(R.uniform(2600, 4200), R.integers(2, 5)), R.uniform(.018, .045), R.uniform(-.8, .8))
L['air'] += (bp(nz(END + 1)[:N], 250, 1400, 1) * .018 * near)[:, None]
# the chains: a squeak at every turn, deeper the longer the rope gets; a clank when it grows
for i, q in enumerate(Q):
    k = i / 7; f = 760 * (1 - .58 * k); far = q['H'] < 9000
    for at, up in ((q['back'] - .22, 1), (q['front'] - .18, 0)):
        if at > 0 and (far or up): add('fx', at, rev(creak(.42 + .2 * k, f * (1.25 if up else .95), f * (.9 if up else 1.35)), 1.0 + k, .25 + .3 * k), .17, .3 if up else -.3)
    if i:   # rope growing: ratchet on the way back up
        a, b = Q[i - 1]['bot2'], q['back'] - .15; n = int(8 + 2 * i)
        for j in range(n): add('fx', a + (b - a) * (j / n) ** .85, metal(.10, 5, 700 + 60 * i, 3800) * (1 - .5 * j / n), .085, (-1) ** j * .4)
    if q['back'] > 0 or i == 0: add('fx', max(.02, q['drop'] - .03), lp(nz(.16), 700) * np.exp(-tl(.16) * 26) * 1.3 + np.pad(boom(.14, 70, 60) * .5, (0, 0))[:int(.16 * SR)] if False else lp(nz(.16), 700) * np.exp(-tl(.16) * 26) * 1.3, .30)   # the push: a soft wing
    d = q['bot'] - q['drop']
    if i >= 1: add('fx', q['drop'] + .08, drop(d * .95, 190 + 14 * i, 50), .10 + .055 * i)
    g = .12 + .07 * i; add('fx', q['bot'] - .34, whoosh(.70, 160, 2600 + 500 * i), g * 1.5, -.1); add('fx', q['bot2'] - .30, whoosh(.62, 160, 2400 + 400 * i), g * 1.1, .1)
    if i > 1: add('fx', q['bot'] - .04, boom(.7, 34, 40), .10 + .07 * i)
# what is waiting out there
F = [q['front'] for q in Q]
add('fx', F[2] + 1.55, meow(.62), .16, .1)
add('fx', I['TSHOE'] - .02, squeak(.10, 700), .20, .2); add('fx', I['TSHOE'], whoosh(.5, 500, 5000), .30, .2); x = tl(1.5); add('fx', I['TSHOE'] + .05, np.sin(2 * np.pi * np.cumsum(1500 - 620 * x / 1.5) / SR) * np.exp(-x * 1.6) * np.clip(x / .05, 0, 1), .045, .2)
for q in (F[3] - .3, F[3] + .75, F[3] + 1.1, F[4] - .5, F[5] - .4, F[5] + 1.2): add('fx', q, rev(gull(), .8, .3), .035, R.uniform(-.7, .7))
for q in (.25, 1.35): add('fx', F[4] + q, rev(metal(1.0, 6, 260, 1500), 1.4, .6), .09, -.4)
add('fx', F[4] - .15, whoosh(.5, 200, 1800), .20)
d = 1.5; x = tl(d); add('fx', F[5] - .35, (lp(nz(d), 900) + .4 * bp(nz(d), 900, 3000)) * env(d, .08, .5), .20, .45)
d = 3.4; x = tl(d); p = 2 * np.pi * np.cumsum(190 - 60 * x / d) / SR; add('fx', F[6] - .7, (bp(nz(d), 150, 2600, 1) * .8 + lp(nz(d), 160) * 1.2 + .25 * np.sin(p * 9)) * np.sin(np.pi * x / d) ** 1.4, .30, .15); add('fx', F[6] + 1.62, rev(np.concatenate([quack(.13, 420, 1.3), np.zeros(1500), quack(.15, 450, 1.35), np.zeros(900), quack(.12, 400, 1.25)]), .8, .3), .07, .2)
# space: almost nothing. A pad, two radio beeps, the duck
d = Q[-1]['ret'] - SPF + 1.3; x = tl(d); add('fx', SPF - .7, sum(np.sin(2 * np.pi * f * x * (1 + .0007 * i)) for i, f in enumerate((130.8, 196, 261.6, 329.6, 493.9))) * np.clip(x / 1.6, 0, 1) * np.clip((d - x) / 1.0, 0, 1), .028)
for q in (.7, 3.35): add('fx', SPF + q, rev(np.sin(2 * np.pi * 1240 * tl(.12)) * np.hanning(int(.12 * SR)), 1.2, .4), .045, -.5)
add('fx', SPF + 1.02, rev(squeak(.18, 1250), 1.5, .5), .10, .1); add('fx', SPF + 3.6, rev(squeak(.14, 1500), 1.5, .5), .06, -.1)
# the way down: a long slide, the fire, then the park again
a, b = LQ['ret'], LQ['bot2']; add('fx', a + .35, drop(b - a - .5, 330, 44), .42); fire = gate(a + .9, a + 2.9, .7, .6); L['air'] += ((lp(nz(END + 1)[:N], 170) * .50 + bp(nz(END + 1)[:N], 250, 2600, 1) * .13) * fire)[:, None]
add('fx', b - .10, rev(creak(.5, 700, 420), .8, .25), .16, .2); add('fx', b - .06, boom(.6, 44, 30), .30)
for i in range(4): add('fx', b + .62 + 1.24 * i * .5, creak(.34, 760 - 40 * i, 600 + 60 * i), .085 * (1 - .18 * i), (-1) ** i * .3)
# she was there all along
add('fx', E['look'] - .02, whoosh(.55, 200, 2200), .16); add('fx', E['see'] - .22, rev(boom(1.3, 41, 50), 1.6, .6), .55); add('fx', E['see'] - .05, rev(quack(.40, 150, .62), 1.2, .35), .34)
for i, q in enumerate((.42, .55, .70)): add('fx', E['see'] + q, quack(.10, 430 + 40 * i, 1.35), .07, (-1) ** i * .6)
add('fx', E['push'] - .32, whoosh(.4, 200, 1500), .25); add('fx', E['push'] - .02, boom(.7, 50, 80), .85); add('fx', E['push'] + .05, whoosh(1.1, 300, 5200), .75); add('fx', E['push'] + .22, rev(quack(.46, 165, .66), 1.2, .35), .34)
x = tl(1.1); add('fx', E['push'] + .05, .4 * np.sin(2 * np.pi * np.cumsum(160 + 620 * (x / 1.1) ** 1.5) / SR) * env(1.1, .05, .1), .30)
# music: a playground tune that climbs a key with every swing and stops dead at every top
hz = lambda m: 440 * 2 ** ((m - 69) / 12); B = 60 / 122
def pluck(m, d=.24): y = tl(d); return (np.sin(2 * np.pi * hz(m) * y) + .5 * np.sin(4 * np.pi * hz(m) * y) + .22 * np.sin(6 * np.pi * hz(m) * y)) * np.exp(-y * 11) * np.clip(y / .004, 0, 1)
kick = lambda: np.sin(2 * np.pi * (48 * tl(.22) + 90 * (1 - np.exp(-tl(.22) * 40)) / 40)) * np.exp(-tl(.22) * 15); clap = lambda: bp(nz(.14), 900, 4200) * np.exp(-tl(.14) * 32); hat = lambda: hp(nz(.05), 7000) * np.exp(-tl(.05) * 80)

KEY = [0, 1, 3, 4, 6, 7, 9, 11]; B = 60 / 126; PAT = [0, 7, 12, None, 7, 4, 0, None, 5, 9, 12, None, 7, 11, 7, 2]; q = 0.; n = 0; BK = [v['back'] for v in Q]
OFF = [(v['back'] - .1, v['drop'] + .05) for v in Q[1:]] + [(Q[-1]['bot'] + .7, E['land'] + .05), (E['look'] - .15, E['push']), (E['push'], END)]
while q < END - .1:
    lv = sum(a <= q for a in BK) - 1; m = 45 + KEY[max(0, lv)] - (0 if q < E['land'] else KEY[-1])
    if not any(a <= q < b for a, b in OFF):
        d = PAT[n % 16]
        if d is not None: add('music', q, pluck(m + d + 12, .22), .24, -.15); add('music', q, pluck(m + d + 31, .16), .06 + .008 * lv, .3)
        if n % 4 == 0: add('music', q, pluck(m - 12 + (0 if n % 16 < 8 else 5), .34), .34); (lv > 0) and add('music', q, kick(), .40)
        if n % 8 == 4 and lv > 0: add('music', q, clap(), .30)
        if lv > 2 and n % 2: add('music', q, hat(), .15, -.2)
        if lv > 4 and n % 16 in (6, 14): add('music', q, sum(pluck(m + e + 24, .3) for e in (0, 4, 7)), .05, -.2)
    q += B / 2; n += 1
# voice
VO = json.load(open('vo.json')); duck = np.ones(N)
for id_, at, g in VO:
    s, r = sf.read(f'assets/vo/{id_}.wav'); s = s if s.ndim == 1 else s.mean(1); r = int(r * (.80 if id_ == 'h1' and at > E['see'] else 1.03 if id_[0] == 'h' else 1)); s = librosa.resample(s.astype(np.float32), orig_sr=r, target_sr=SR); s, _ = librosa.effects.trim(s, top_db=38); s = hp(s, 110); s = s / (np.sqrt((s[np.abs(s) > .02] ** 2).mean()) + 1e-9) * .13; s = rev(s, .9, .22) if id_[0] in 'hm' else rev(s, 1.2, .10) if SPF < at < SPF + 7 else s; add('vo', at, s, g); i = int(at * SR); duck[max(0, i - 2400):i + len(s) + 4800] = .5
duck = np.interp(t, t[::480], smooth(duck[::480], 8)); mix = L['air'] * duck[:, None] * .9 + L['fx'] * (duck[:, None] * .3 + .7) + L['music'] * .62 * duck[:, None] + L['vo'] * 1.25; mix = np.stack([hp(mix[:, c], 36) + .55 * hp(mix[:, c], 1500, 1) for c in (0, 1)], 1); mix = np.tanh(mix * 1.3); mix[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]; sf.write('build/pre.wav', mix * .8, SR); print('ok', END)
import subprocess as sp; r = sp.run(['ffmpeg', '-hide_banner', '-i', 'build/pre.wav', '-af', 'loudnorm=I=-14.5:TP=-2:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(r[r.rindex('{'):]); sp.run(['ffmpeg', '-v', 'error', '-y', '-i', 'build/pre.wav', '-af', f"loudnorm=I=-14.5:TP=-3:LRA=11:linear=true:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']},alimiter=limit=0.60:attack=2:release=40:level=0", '-ar', '48000', 'build/final.wav'], check=True); print(j['input_i'], j['input_tp'])
