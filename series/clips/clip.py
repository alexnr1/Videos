"""Real-footage story shorts: cut + zoom + our own narration, map, timeline and captions.
usage: b3d/bin/python clip.py <folder> [still t t ... | all]      folder holds story.py (SHOTS, TITLE, ...) and build/words.json, build/<id>.wav"""
import sys, os, json, struct, zipfile, subprocess, importlib.util, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H_ = os.path.dirname(os.path.abspath(__file__)); D = os.path.abspath(sys.argv[1]); B = D + '/build'; W, H, FPS = 1080, 1920, 30
sp = importlib.util.spec_from_file_location('story', D + '/story.py'); S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
F = lambda n: ImageFont.truetype(H_ + '/../midnight-breach/assets/Anton.ttf', n)
TOP, FH = 372, 1350   # the footage window
ease = lambda k: (lambda k: k * k * (3 - 2 * k))(min(1, max(0, k))); lerp = lambda a, b, k: a + (b - a) * k
L = json.load(open(B + '/lines.json')); END = S.END   # {id: [t0, t1]}
class Src:   # whole clip in memory, any time, frames blended when slowed down
    def __init__(s, p):
        r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height,avg_frame_rate', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout.strip().split(','); s.w, s.h = int(r[0]), int(r[1]); a, b = r[2].split('/'); s.f = min(30, int(a) / int(b)); q = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'fps={s.f}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout; s.a = np.frombuffer(q, np.uint8).reshape(-1, s.h, s.w, 3)
    def at(s, t, lo, hi):
        x = min(max(t, lo + .5 / s.f), hi - 1.5 / s.f) * s.f; i = int(x); k = x - i; j = min(i + 1, int(hi * s.f) - 1, len(s.a) - 1); return (s.a[i] * (1 - k) + s.a[j] * k) if k > .02 else s.a[i].astype(np.float32)
SRC = {k: Src(f'{H_}/../../work/clips/{v}') for k, v in S.SOURCES.items()}
def text(d, xy, s, n, fill='white', sw=0, anchor='mm', stroke='black'): d.text(xy, s, font=F(n), fill=fill, stroke_width=sw, stroke_fill=stroke, anchor=anchor)
# --- map -----------------------------------------------------------------------------------------------------------------
def land():
    z = zipfile.ZipFile(f'{H_}/../../work/clips/ne.zip'); b = z.read('ne_50m_land.shp'); i = 100; P = []
    while i < len(b):
        n = struct.unpack('>i', b[i + 4:i + 8])[0] * 2; r = b[i + 8:i + 8 + n]; i += 8 + n
        if struct.unpack('<i', r[:4])[0] != 5: continue
        np_, nt = struct.unpack('<2i', r[36:44]); pa = list(struct.unpack(f'<{np_}i', r[44:44 + 4 * np_])) + [nt]; q = np.frombuffer(r[44 + 4 * np_:44 + 4 * np_ + 16 * nt], '<f8').reshape(-1, 2); P += [q[a:c] for a, c in zip(pa, pa[1:])]
    return P
_m = {}
def mapf(t, k):   # k 0..1 progress; S.MAP = dict(home, boat, zoom, label...)
    M = S.MAP; g = Image.new('RGB', (W, FH), '#0b1622'); d = ImageDraw.Draw(g); z = lerp(M['z'][0], M['z'][1], ease(k * 1.3)); cx, cy = lerp(M['c0'][0], M['c1'][0], ease(k * 1.3)), lerp(M['c0'][1], M['c1'][1], ease(k * 1.3)); mc = math.cos(math.radians(cy)); pr = lambda lo, la: (W / 2 + (lo - cx) * mc * z, FH / 2 - (la - cy) * z)
    for i in range(-100, -50, 2): x = pr(i, 0)[0]; d.line([(x, 0), (x, FH)], fill='#12263a', width=2)
    for i in range(10, 50, 2): y = pr(0, i)[1]; d.line([(0, y), (W, y)], fill='#12263a', width=2)
    _m.setdefault('l', [q for q in land() if q[:, 0].max() > -105 and q[:, 0].min() < -50 and q[:, 1].max() > 8 and q[:, 1].min() < 55 and len(q) > 4])
    for q in _m['l']: pts = [pr(*v) for v in q]; d.polygon(pts, fill='#33465a', outline='#6d859c')
    a, b = pr(*M['home']), pr(*M['boat']); u = ease((k - .12) * 2.2); e = (lerp(a[0], b[0], u), lerp(a[1], b[1], u)); n = int(np.hypot(e[0] - a[0], e[1] - a[1]) / 26)
    for i in range(n): x, y = lerp(a[0], b[0], i * 26 / np.hypot(b[0] - a[0], b[1] - a[1])), lerp(a[1], b[1], i * 26 / np.hypot(b[0] - a[0], b[1] - a[1])); d.ellipse([x - 5, y - 5, x + 5, y + 5], fill='#ffd23c')
    d.ellipse([a[0] - 13, a[1] - 13, a[0] + 13, a[1] + 13], fill='white'); text(d, (a[0] + 6, a[1] + 52), M['hname'], 46, sw=5)
    r = 20 + 46 * ((t * .9) % 1); w = max(1, int(9 * (1 - (t * .9) % 1))); d.ellipse([b[0] - r, b[1] - r, b[0] + r, b[1] + r], outline='#ff3b30', width=w); d.ellipse([b[0] - 15, b[1] - 15, b[0] + 15, b[1] + 15], fill='#ff3b30')
    if u > .15: text(d, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 74), f"{int(M['dist'] * u)} MILES", 96, '#ffd23c', 8)
    return g
# --- one frame -----------------------------------------------------------------------------------------------------------
WD = [w for w in json.load(open(B + '/words.json'))]   # [text, t0, t1, hot]
VG = None
def frame(t):
    global VG
    i = max(j for j, s in enumerate(S.SHOTS) if s['t'] <= t + 1e-6); s = S.SHOTS[i]; t1 = S.SHOTS[i + 1]['t'] if i + 1 < len(S.SHOTS) else END; k = (t - s['t']) / (t1 - s['t']); im = None
    if s['src'] == 'map': im = mapf(t, k); bg = im.resize((54, 96)).resize((W, H), 2)
    else:
        q = SRC[s['src']]; a, b = s['in']; sp_ = s.get('v', min(1., (b - a) / (t1 - s['t']))); f = q.at(a + (t - s['t']) * sp_, a, b); f = np.clip((f - s.get('bk', 0)) * s.get('gain', 1.), 0, 255); f = Image.fromarray(f.astype(np.uint8)); c0, c1 = s['c']; e = ease(k) if s.get('ease', 1) else k; cx, cy, cw = (lerp(c0[j], c1[j], e) for j in range(3))
        u = t - s['t']; hit = s.get('hit', .0); cw *= 1 + .16 * math.exp(-u * 9) * (1 if s.get('punch', 1) else 0); cw = min(cw, q.w - 2, (q.h - 2) * W / FH); sh = hit * math.exp(-u * 5) * 14 + s.get('shake', 1.2); cx += sh * math.sin(t * 31) * cw / W; cy += sh * math.cos(t * 27) * cw / W; ch = cw * FH / W; cx = min(max(cx, cw / 2), q.w - cw / 2); cy = min(max(cy, ch / 2), q.h - ch / 2); im = f.resize((W, FH), 3, box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)); im = im.filter(ImageFilter.UnsharpMask(3, 70, 2)); bg = f.resize((40, 72), box=(q.w * .3, 0, q.w * .7, q.h)).resize((W, H), 3)
        tint = np.array(s.get('tint', S.TINT)); A = np.asarray(im, np.float32) / 255; A = np.clip((A - .5) * 1.12 + .48, 0, 1); im = Image.fromarray((np.clip(A * tint, 0, 1) * 255).astype(np.uint8))
        if s.get('ring'):
            r = s['ring']; u2 = ease((t - s['t'] - r[4]) * 3.5); x, y = lerp(r[0], r[2], k), lerp(r[1], r[3], k); x, y = (x - cx) / cw * W + W / 2, (y - cy) / ch * FH + FH / 2
            if u2 > 0: d = ImageDraw.Draw(im); R = r[5] / cw * W * (2.2 - 1.2 * u2) * (1 + .04 * math.sin(t * 7)); [d.arc([x - R - o, y - R - o, x + R + o, y + R + o], -90, -90 + 360 * u2, fill=c, width=w) for o, c, w in ((3, 'black', 18), (0, '#ff3b30', 12))]
    g = Image.eval(bg, lambda v: int(v * .30)); g.paste(im, (0, TOP)); d = ImageDraw.Draw(g)
    if VG is None: y, x = np.mgrid[0:H, 0:W]; v = np.clip((np.hypot((x / W - .5) * 1.1, (y - TOP - FH / 2) / FH) - .38) * 1.5, 0, .55); v[:TOP] = 0; v[TOP + FH:] = 0; VG = Image.fromarray((v * 255).astype(np.uint8))
    g.paste((4, 8, 14), (0, 0), VG); d.rectangle([0, TOP - 6, W, TOP], fill='#ff3b30'); d.rectangle([0, TOP + FH, W, TOP + FH + 6], fill='#ff3b30')
    for j, (tx, col) in enumerate(S.TITLE): text(d, (W / 2, 176 + j * 112), tx, S.TSIZE, col, 9)
    for (a, b, big, small) in S.CLOCK:   # timeline chip, top left of the footage
        if a <= t < b: x = lerp(-520, 34, ease((t - a) * 4)) if t < b - .25 else lerp(34, -520, ease((t - b + .25) * 4)); w = max(F(66).getlength(big), F(34).getlength(small)) + 60; d.rounded_rectangle([x, TOP + 34, x + w, TOP + 176], 18, fill='#0a0f16', outline='#ffd23c', width=5); text(d, (x + 30, TOP + 84), big, 66, '#ffd23c', anchor='lm'); text(d, (x + 30, TOP + 145), small, 34, anchor='lm')
    for (c, a, b) in WD:   # captions, 1-3 words
        if a <= t < b: pop = 1 + .22 * math.exp(-(t - a) * 16); hot = any(x.strip('.,?!').upper() in S.HOT for x in c.split()); n = int(118 * pop); x = c.upper(); n = min(n, int(n * 980 / max(980, F(n).getlength(x)))); d.text((W / 2 + 5, 1452 + 7), x, font=F(n), fill='black', stroke_width=14, stroke_fill='black', anchor='mm'); d.text((W / 2, 1452), x, font=F(n), fill='#ff9d1e' if hot else 'white', stroke_width=11, stroke_fill='black', anchor='mm')
    if t > END - S.NOTE[0]: text(d, (W / 2, TOP + FH - 36), S.NOTE[1], 25, '#d8dde2', 3)
    pass
    return g
if __name__ == '__main__':
    if sys.argv[2] == 'still':
        T = [float(x) for x in sys.argv[3:]]; I = [frame(t).resize((324, 576)) for t in T]; n = 6; G = Image.new('RGB', (n * 330, 582 * ((len(I) + n - 1) // n))); [G.paste(x, (j % n * 330, j // n * 582)) for j, x in enumerate(I)]; G.save(B + '/sheet.jpg', quality=88)
    else:
        i, n = int(sys.argv[3]), int(sys.argv[4]); N = round(END * FPS); a, b = N * i // n, N * (i + 1) // n; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-threads', '1', '-pix_fmt', 'yuv420p', f'{B}/p{i}.mp4'], stdin=subprocess.PIPE)
        for j in range(a, b): p.stdin.write(frame(j / FPS).tobytes())
        p.stdin.close(); p.wait()
