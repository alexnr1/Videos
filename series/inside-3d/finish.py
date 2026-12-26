"""finish.py <ep> [test t t t]   frames + captions + sound -> build/final.mp4 (1080x1920, 24 fps), srt and vtt. 'test' writes stills instead."""
import sys, os, json, math, subprocess as sp; import numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.join(H, sys.argv[1])); E = json.load(open('episode.json')); FPS, END = 24, E['end']; CO = E.get('cold'); NC = round(CO['dur'] * FPS) if CO else 0; OFF = NC / FPS; NF = round(END * FPS) + NC;   # cold open: a short piece of a later moment first
FT = os.path.join(H, '../midnight-breach/assets/Anton.ttf'); W = json.load(open('build/words.json'))
fix = E.get('fix', {}); W = [[fix.get(w, w), a, b] for w, a, b in W if fix.get(w, w)]   # '' drops a word
G, cur = [], []   # 1-3 words, never across a full stop or a pause
for i, (w, a, b) in enumerate(W):
    cur.append((w, a, b)); nx = W[i + 1] if i + 1 < len(W) else None; ln = len(' '.join(x[0] for x in cur))
    if nx is None or w[-1] in '.,?!…' or nx[1] - b > .28 or len(cur) == 3 or ln + len(nx[0].rstrip('.,?!…')) > 13: G.append((cur[0][1], cur[-1][2], [x[0] for x in cur])); cur = []
G = [(a, min(G[i + 1][0] if i + 1 < len(G) else END, b + .35), w) for i, (a, b, w) in enumerate(G)]
cl = lambda w: w.strip('.,?!…').upper()
def text(lines, size, cols, stroke):   # lines of (word, colour) -> RGBA with outline and soft shadow
    f = ImageFont.truetype(FT, size); sp_ = f.getlength(' ') * 1.05; ws = [sum(f.getlength(w) for w, _ in l) + sp_ * (len(l) - 1) for l in lines]; pad = stroke * 3 + 10; lh = int(size * 1.16); im = Image.new('RGBA', (int(max(ws)) + 2 * pad, lh * len(lines) + 2 * pad), (0, 0, 0, 0)); sh = Image.new('L', im.size, 0); d, ds = ImageDraw.Draw(im), ImageDraw.Draw(sh)
    for pas in (0, 1):
        for r, l in enumerate(lines):
            x = (im.width - ws[r]) / 2
            for w, c in l:
                if pas == 0: ds.text((x, pad + r * lh + 9), w, font=f, fill=220, stroke_width=stroke); d.text((x, pad + r * lh), w, font=f, fill=(0, 0, 0, 255), stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
                else: d.text((x, pad + r * lh), w, font=f, fill=c)
                x += f.getlength(w) + sp_
    sh = sh.filter(ImageFilter.GaussianBlur(9)); o = Image.new('RGBA', im.size, (0, 0, 0, 0)); o.putalpha(sh); o.alpha_composite(im); return o
KEY = set(E['keys']); caps = []
for a, b, ws in G: big = cl(ws[0]) in E['big']; caps.append((a, b, text([[(cl(w), E['big'][cl(w)] if big else '#ffb12a' if cl(w) in KEY else '#ffffff') for w in ws]], 230 if big else 124, 0, 14 if big else 10), big))
head = text([[(w, c) for w, c in l] for l in E['head']], 118, 0, 11); yy, xx = np.mgrid[-1:1:1920j, -1:1:1080j]; vig = (1 - .34 * np.clip((xx ** 2 * .7 + yy ** 2 * .8) - .35, 0, 1))[..., None].astype(np.float32); GR = [np.random.default_rng(i).normal(0, 2.2, (1920, 1080, 1)).astype(np.float32) for i in range(8)]
EV = [(a, b, text([[tuple(x) for x in l] for l in ls], z, 0, max(7, z // 11)), y) for a, b, ls, z, y in E.get('texts', [])]; TM, tms = E.get('timer'), {}   # timed story texts; timer = [start, end, y]
def past(im, t_, x, y, s=1, a=1, rot=0):
    if s != 1 or rot: t_ = t_.resize((max(1, int(t_.width * s)), max(1, int(t_.height * s))), Image.LANCZOS); t_ = t_.rotate(rot, Image.BICUBIC, expand=True) if rot else t_
    if a < 1: t_ = t_.copy(); t_.putalpha(t_.getchannel('A').point(lambda v: int(v * a)))
    im.alpha_composite(t_, (int(x - t_.width / 2), int(y - t_.height / 2)))
def lift(t): g = next((g for a, b, g in E.get('lift', []) if a <= t < b), 1); return [int(255 * (v / 255) ** g + .5) for v in range(256)] * 3   # brighter shadows for phone screens
def zoom(t):   # episode.json zoom: [start, end, from, to, centre x, centre y] -> slow push-in, no re-render
    for a, b, z0, z1, cx, cy in E.get('zoom', []):
        if a <= t < b: k = (t - a) / (b - a); z = z0 + (z1 - z0) * k * k * (3 - 2 * k); w, h = 720 / z, 1280 / z; x, y = (720 - w) * cx, (1280 - h) * cy; return (x, y, x + w, y + h)
    return (0, 0, 720, 1280)
def glow(A, g):   # soft halo round anything very bright
    if not g: return A
    sm = Image.fromarray(A[::4, ::4].astype(np.uint8)); h = np.asarray(sm, np.float32); h = h * np.clip((h.max(2, keepdims=True) - 205) / 50, 0, 1); h = Image.fromarray(h.astype(np.uint8)); h = np.asarray(h.filter(ImageFilter.GaussianBlur(7)).resize((1080, 1920), Image.BILINEAR), np.float32) * .5 + np.asarray(h.filter(ImageFilter.GaussianBlur(26)).resize((1080, 1920), Image.BILINEAR), np.float32) * .6; return 255 - (255 - A) * (1 - np.clip(h * g / 255, 0, 1))
def frame(n):
    pre = n < NC; i = round(CO['src'] * FPS) + n if pre else n - NC; t = i / FPS; p = f'{os.environ.get("FRAMES", "build/f")}/{i:05d}.png'; im = Image.open(p).convert('RGB').resize((1080, 1920), Image.LANCZOS, box=zoom(t)).point(lift(t)).filter(ImageFilter.UnsharpMask(2.2, 70, 2)); fl, cp = max(((f[1] * math.exp(-(t - f[0]) * (f[2] if len(f) > 2 else 14)), .97 if len(f) > 2 else .75) for f in E['flash'] if t >= f[0] - 1e-6), default=(0, .75)); A = glow(np.asarray(im, np.float32), E.get('glow', 0)) * vig + GR[i % 8]; A = A + (255 - A) * min(cp, fl) if fl > .01 else A; im = Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)).convert('RGBA')
    a, b = E['head_time']; T_ = n / FPS
    if a <= T_ < b + OFF: past(im, head, 540, 330, a=min(1, (b + OFF - T_) / .2))
    if pre: past(im, text([[(CO['text'], '#ffb12a')]], 190, 0, 13), 540 + 8 * math.sin(n * 2.7), CO.get('y', E['cap_y']), rot=-4); k = max(0, (n - NC + 4) / 4); return Image.blend(im.convert('RGB'), Image.new('RGB', im.size, 'white'), .85 * k)   # frame one is the picture itself; white out at the end
    for a, b, c, big in caps:
        if a <= t + 1e-6 < b: k = min(1, (t - a) / .13); s = .72 + .28 * (1 - (1 - k) ** 3) + .1 * math.sin(math.pi * k); past(im, c, 540 + (10 * math.sin(i * 2.7) * math.exp(-(t - a) * 5) if big else 0), next((y for p, q, y in E.get('cap_move', []) if p <= t < q), E['cap_y']), s, rot=-5 if big else 0)
    for a, b, c, y in EV:
        if a <= t + 1e-6 < b: k = 1 if b - a < .4 else min(1, (t - a) / .14); past(im, c, 540, y, .8 + .2 * (1 - (1 - k) ** 3), a=1 if b - a < .4 else min(1, k * 1.5, (b - t) / .12))
    if TM and TM[0] <= t < TM[1]:   # countdown: red box, shakes a little every second
        r = TM[1] - t; n = math.ceil(r); q = n - r; c = tms.setdefault(n, text([[('IMPACT IN ', '#ffffff'), (f'0:{n:02d}', '#ff3b30')]], 96, 0, 9)); past(im, c, 540 + 7 * math.sin(i * 2.9) * math.exp(-q * 6), TM[2], 1 + .10 * math.exp(-q * 9), a=min(1, (t - TM[0]) / .15))
    return im.convert('RGB')
def subs():
    S, c = [], []
    for w, a, b in W:
        c.append((w, a, b))
        if w[-1] in '.?!…' or (w[-1] == ',' and len(' '.join(x[0] for x in c)) > 22) or len(' '.join(x[0] for x in c)) > 34: S.append((c[0][1] + OFF, c[-1][2] + OFF, ' '.join(x[0] for x in c))); c = []
    S = [(a, min(b + .4, S[i + 1][0] if i + 1 < len(S) else END + OFF), x) for i, (a, b, x) in enumerate(S)]; f = lambda t, s: f'{int(t // 3600):02d}:{int(t // 60 % 60):02d}:{int(t % 60):02d}{s}{int(round(t % 1 * 1000)) % 1000:03d}'
    open('build/final.srt', 'w').write('\n'.join(f'{i + 1}\n{f(a, ",")} --> {f(b, ",")}\n{x}\n' for i, (a, b, x) in enumerate(S))); open('build/final.vtt', 'w').write('WEBVTT\n\n' + '\n'.join(f'{f(a, ".")} --> {f(b, ".")}\n{x}\n' for a, b, x in S)); return S
if len(sys.argv) > 2:
    for t in map(float, sys.argv[3:]): frame(round((t + OFF) * FPS)).save(f'build/test_{t:05.2f}.png')
    print([' '.join(cl(w) for w in g[2]) for g in G]); print(subs())
else:
    from concurrent.futures import ThreadPoolExecutor
    miss = [i for i in range(NF - NC) if not os.path.exists(f'build/f/{i:05d}.png')]; assert not miss, f'{len(miss)} frames not rendered yet'
    ff = sp.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-i', 'build/mix.wav', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-maxrate', E.get('maxrate', '18M'), '-bufsize', '27M', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-af', 'lowpass=f=16000', '-c:a', 'aac', '-aac_coder', 'fast', '-b:a', '256k', '-t', str(END + OFF), '-movflags', '+faststart', 'build/final.mp4'], stdin=sp.PIPE)
    with ThreadPoolExecutor(3) as ex:
        for k in range(0, NF, 24): [ff.stdin.write(im.tobytes()) for im in ex.map(frame, range(k, min(NF, k + 24)))]
    ff.stdin.close(); print('ffmpeg', ff.wait()); subs()
