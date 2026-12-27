"""Sound of the lava race: chase music in code that climbs with every terrace, lava rumble that follows the real distance, one voice take, 5 small sound files."""
import json, os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, '..')
import snd; from snd import *
I = json.load(open('build/info.json')); D = I['FRAMES'] / I['FPS']; N = snd.start(D); T, DE, EV, CU = I['t'], I['dead'], I['ev'], I['cuts']; J = json.load(open('build/race.json')); w = lambda n: next(t for t, k in I['words'] if k == n)
# ---- voice: cut at the word times the voice maker gave ----
v = load('assets/vo/vo.mp3'); W = dict(q=(.10, 3.62), lead=(3.74, 5.30), ice=(5.41, 7.86), three=(8.19, 9.70), locked=(9.79, 10.75), fits=(10.81, 12.35), zombie=(12.36, 13.70), step=(13.80, 15.63), sword=(15.65, 18.03), run=(18.05, 19.34), wins=(19.37, 20.68), wait=(20.82, 22.83))
ice0 = DE['pig'] - 1.80; AT = dict(q=.03, lead=ice0 - 1.62, ice=ice0, three=T['split'] + .42, locked=w('LOCKED!') - .05, fits=24.42, zombie=DE['zombie'] - .55, step=T['boom'] - 1.86, sword=T['grab'] - .30, run=w('RUN!!') + 1.0, wins=w('CHICKEN WINS!') - .05, wait=w('WAIT...') - .05)
for k, (a, b) in W.items(): x = v[int(a * SR):int(b * SR)].copy(); n = 480; x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); put('voice', x * (.18 if k == 'sword' else .16) / rms(x), AT[k])
json.dump({k: [AT[k], AT[k] + b - a] for k, (a, b) in W.items()}, open('build/voice.json', 'w'))
# ---- effects ----
S = {k: load(f'assets/sfx/{k}.mp3') for k in ('pig', 'chicken', 'bones', 'slime', 'zombie')}; S = {k: x * .13 / rms(x[abs(x) > .02]) for k, x in S.items()}; C = {k: cuts(S[k]) for k in ('pig', 'zombie', 'slime')}
BOOM, BOING, SPL = boom(), boing(), splash()
def clang(f=420, d=.7): t = tm(d); return sum(np.sin(2 * np.pi * f * m * t) * np.exp(-t * (6 + 5 * i)) / (1 + i) for i, m in enumerate((1, 2.76, 5.4, 8.1))) * .4 + flt(nz(d), 2500, 9000) * np.exp(-t * 60) * .3
def whoosh(d=.4, f=2400): t = tm(d); return flt(nz(d), 500, f) * np.sin(np.pi * t / d) ** 2 * .9
def slide(d): t = tm(d); return flt(nz(d), 2600, 8000) * .25 * np.sin(np.pi * t / d) + np.sin(2 * np.pi * sweep(1500 - 500 * t / d + 90 * np.sin(2 * np.pi * 9 * t))) * .05 * np.sin(np.pi * t / d)
last = {}
for t, k, m, s in EV:
    pan = float(rg.uniform(-.3, .3))
    if k in ('bump', 'land', 'wall', 'cactus') and t - last.get(k, -9) < .16: continue
    last[k] = t
    if k == 'land': put('fx', thud(.5, 'dirt'), t, .38, pan)
    elif k == 'bump': put('fx', thud(.6, 'dirt'), t, .5, pan); put('fx', blips([620, 480], .03, .5, .03), t, .3, pan)
    elif k == 'cactus': put('fx', crunch(), t, .5, pan)
    elif k == 'wall': put('fx', thud(.7, 'snow'), t, .5, pan)
    elif k == 'gate': put('fx', clang(300), t, .7, pan)
    elif k == 'boing': put('fx', BOING, t, .75, pan)
    elif k == 'lava': put('fx', SPL, t, .5 if 'mini' in m else .95, pan)
    elif k == 'split': put('fx', C['slime'][0], t, 1.); put('fx', SPL[:int(.5 * SR)] * np.linspace(1, 0, int(.5 * SR)), t, .4); put('fx', blips([520, 700, 940], .06, .5, .06), t + .1, .7)
    elif k == 'boom': put('fx', BOOM, t, 1.05); put('fx', BOOM, t + .16, .5); put('fx', S['bones'][:int(2.2 * SR)], t + .25, .9)
    elif k == 'slash': put('fx', whoosh(.35, 6000), t - .12, .9); put('fx', clang(900, .5), t, .55); put('fx', thud(1.2, 'dirt'), t + .02, .8)
for k in ('pig', 'zombie', 'skeleton', 'pumpkin'): put('fx', OUT, DE[k] + .15, .95)
put('fx', slide(1.6), T['start'] + 6.0, .8); put('fx', slide(1.0), 9.2, .6)
[put('fx', C['pig'][i % len(C['pig'])][:int(1.1 * SR)], t, .9) for i, t in enumerate((3.6, 7.1, 9.0, DE['pig'] - 2.6, DE['pig'] + .5))]; [put('fx', C['zombie'][i % 2], t, .9) for i, t in enumerate((5.4, 13.9, 22.0, 26.3, DE['zombie'] + .1))]
x = S['chicken']; [put('fx', x[int(a * SR):int((a + d) * SR)] * np.r_[np.ones(int(d * SR) - 4800), np.linspace(1, 0, 4800)], t, g) for a, d, t, g in ((0, 1.6, 26.0, .5), (.5, 2.2, T['boom'] + .5, .9), (2.2, 1.4, T['slash'] - .9, .7), (0, 2.6, 54.0, .45), (1.5, .9, w('CHICKEN WINS!') + .85, .4))]
for i, t in enumerate(np.arange(16.6, T['gate'], .62)): put('fx', C['slime'][i % len(C['slime'])][:int(.3 * SR)], t, .28)
put('fx', clang(240), T['start'], .8); put('fx', whoosh(.3), T['start'], .6); put('fx', clang(240), T['gate'], 1.); put('fx', whoosh(.3), T['gate'], .8); put('fx', blips([523, 784, 1047], .06, .25, .08), T['gate'], .9)
for n in '321': put('fx', blips([660 if n != '1' else 880], .1, .5, .12), w(n), 1.1)
put('fx', blips([784, 988, 1175, 1568], .055, .25, .10), T['grab'] + .05, 1.); put('fx', clang(1250, .9), T['grab'] + .1, .5); put('fx', WIN, w('CHICKEN WINS!') + .62, .9); put('fx', whoosh(.35), CU[-1] - .05, .3); 0
for dl in (.15, .55, .95): d = .9; t = tm(d); put('fx', flt(nz(d), 400, 6000) * np.exp(-t * 7) * .5, w('CHICKEN WINS!') + dl, .3)
fuse = flt(nz(1.7), 3500, 12000) * (.5 + .5 * rg.random(int(1.7 * SR))) * np.linspace(.05, .4, int(1.7 * SR)); put('fx', fuse, T['boom'] - 1.7, .4)
# ---- lava: always there, louder when it is close ----
gapK = [(0, 6), (3, 5), (6, 4.2), (10, 3.6), (13, 3.2), (16, 3.2), (20, 4), (22.5, 3), (24.6, 1.5), (25.6, 1.3), (27, 2.2), (30, 3), (33, 3.6), (37, 3.6), (40, 4.5), (42.5, 2.6), (45, 1.5), (46.5, 1.7), (48.5, 1.9), (52, 1.8), (54, 3), (66, 5)]; loud = np.interp(np.arange(N) / SR, [a + 2.2 * (a > 20) for a, _ in gapK], [1.7 / b for _, b in gapK])
rum = flt(nz(D), None, 130) * .55 + flt(nz(D), 150, 600) * .05; bub = np.zeros(N)
for t in rg.uniform(0, D - .4, 260): d = .14; u = tm(d); a = int(t * SR); bub[a:a + len(u)] += np.sin(2 * np.pi * sweep(rg.uniform(90, 200) * (1 + 2.4 * u / d))) * np.sin(np.pi * u / d) * .12
B['air'][:N] += ((rum[:N] * .42 + bub) * np.clip(loud, .3, 1.3))[:, None]; n = int(2.4 * SR); put('fx', flt(nz(2.4), 60, 900) * np.linspace(.35, 1, n) * .5, .0, .9)
# ---- music: a minor chase, up a step on every cut, stops for the big moments ----
bpm = 156; q = 60 / bpm; f = lambda m: 440 * 2 ** ((m - 69) / 12); prog = [0, 0, 8, 7, 0, 3, 8, 7]; mel = [12, 0, 12, 0, 15, 12, 10, 7, 12, 0, 10, 7, 8, 7, 5, 7]
SEC = [(0., 0, 1), (T['start'], 0, 2), (T['split'] + .5, 2, 2), (T['gate'], 3, 3), (T['boom'] + 1.6, 1, 0), (T['grab'] + 2.4, 1, 1), (T['slash'] + 1.0, 5, 3), (w('CHICKEN WINS!'), 5, 2)]; REST = [(T['start'] - .3, T['start']), (T['split'] - .2, T['split'] + .5), (T['boom'] - .5, T['boom'] + 1.6), (T['grab'] - .3, T['grab'] + 2.4), (T['slash'] - .25, T['slash'] + 1.0), (w('CHICKEN WINS!') - .25, w('CHICKEN WINS!')), (w('WAIT...') - .05, D)]; TICK = (w('LOCKED!') - .1, T['gate'])
kick = (lambda t: np.sin(2 * np.pi * sweep(130 * np.exp(-t * 26) + 46)) * np.exp(-t * 11))(tm(.3)); snare = (lambda t: flt(nz(.2), 900, 8000) * np.exp(-t * 22) * .6 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 26) * .4)(tm(.2)); hat = flt(nz(.05), 7000, 14000) * np.exp(-tm(.05) * 90)
for k, (a, up, lvl) in enumerate(SEC):
    b = SEC[k + 1][0] if k + 1 < len(SEC) else D
    for i in range(int((b - a) / (q / 4))):
        t = a + i * q / 4
        if any(x <= t < y - .02 for x, y in REST) or TICK[0] <= t < TICK[1]: continue
        st = i % 16; m = 45 + up + prog[(i // 16) % 8]
        if st % 4 == 0 and lvl: put('music', kick, t, .8)
        if st % 8 == 4 and lvl > 1: put('music', snare, t, .55)
        if st % 2 == 0 and lvl: put('music', hat, t, .22 if st % 4 else .13, .2)
        if lvl > 2 and st % 2: put('music', hat, t, .12, -.2)
        u = tm(q / 4 * .95); put('music', flt(sq(f(m - 12 + (12 if st % 4 == 2 else 0)), u, .5), None, 850) * np.exp(-u * 7), t, .30)
        if lvl > 1: put('music', sq(f(m + 12 + [0, 7, 12, 15][i % 4]), u, .25) * np.exp(-u * 13), t, .065, -.35)
        if lvl > 1 and st % 2 == 0 and mel[(i // 2) % 16] and i >= 16: u = tm(q / 2 * .95); put('music', sq(f(m + 12 + mel[(i // 2) % 16]), u, .5) * np.exp(-u * 5), t, .085, .3)
i = 0; t = TICK[0]   # locked: a clock that gets faster and a rising note
while t < TICK[1] - .1: p = (t - TICK[0]) / (TICK[1] - TICK[0]); put('music', kick, t, .5 + .5 * p); put('music', hat, t + (.18 - .07 * p), .3); t += .5 - .26 * p
for a, b, g in ((TICK[0], TICK[1], .11), (T['boom'] + 1.6, T['grab'] - .3, .05), (T['slash'] - 1.6, T['slash'] - .2, .10)): d = b - a; u = tm(d); put('music', np.sin(2 * np.pi * sweep(180 + 420 * (u / d) ** 2)) * (u / d) ** 1.4 * g * (1 + .3 * np.sin(2 * np.pi * 8 * u)) + flt(nz(d), 800, 5000) * (u / d) ** 3 * g, a)
u = tm(2.4); put('music', sum(np.sin(2 * np.pi * f(m) * u) for m in (45, 52, 57, 60)) * .05 * np.exp(-u * .9) * np.minimum(1, u * 6), w('WAIT...') + 1.9, .9)
finish()
