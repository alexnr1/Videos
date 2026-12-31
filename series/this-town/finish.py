"""finish.py <ep> [test t t t]   build/f frames + one-word captions + build/mix.wav -> build/final.mp4 (1080x1920), srt, vtt"""
import sys, os, json, subprocess as sp, re; import numpy as np; from multiprocessing import Pool; from PIL import Image, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import cap; os.chdir(os.path.join(H, sys.argv[1])); T = json.load(open('timing.json')); W, END, FPS = T['words'], T['end'], int(os.environ.get('FPS', 24)); FD = 'f' if FPS == 24 else f'f{FPS}'; NF = round(END * FPS); CY = {}
m = re.search(r'^CAPY = (dict\(.*?\))', open('scenes.py').read(), re.M); CY = eval(m[1]) if m else {}; SH = T['shots']
G = [(a if i else 0, min(W[i + 1][1] if i + 1 < len(W) else END, b + .30), w) for i, (w, a, b) in enumerate(W)]
def look(im):   # a touch more punch for phone screens
    im = im.resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.0, 65, 2)); A = np.asarray(im, np.float32) / 255; L = A.mean(2, keepdims=True); A = L + (A - L) * 1.08; A = A + .05 * np.sin((np.clip(A, 0, 1) - .5) * 2 * np.pi) * -1 * -1 * .6; return Image.fromarray((np.clip(A, 0, 1) * 255 + .5).astype(np.uint8))
def frame(i):
    t = i / FPS; im = look(Image.open(f'build/{FD}/{i:05d}.png').convert('RGB')); n = [s for s, a in SH if a <= t + 1e-6][-1]
    for a, b, w in G:
        if a <= t + 1e-6 < b: im = cap.draw(im, w.strip('.,?!'), 1 if a == 0 else min(1, (t - a + .02) / .10), CY.get(n, .605))
    return im
def raw(i): return frame(i).tobytes()
def subs():
    S, c = [], []
    for w, a, b in W:
        c.append((w, a, b))
        if w[-1] in '.?!' or len(' '.join(x[0] for x in c)) > 44: S.append((c[0][1], c[-1][2], ' '.join(x[0] for x in c))); c = []
    S = [(a, min(b + .4, S[i + 1][0] if i + 1 < len(S) else END), x) for i, (a, b, x) in enumerate(S)]; f = lambda t, s: f'{int(t // 3600):02d}:{int(t // 60 % 60):02d}:{int(t % 60):02d}{s}{int(round(t % 1 * 1000)) % 1000:03d}'
    open('build/final.srt', 'w').write('\n'.join(f'{i + 1}\n{f(a, ",")} --> {f(b, ",")}\n{x}\n' for i, (a, b, x) in enumerate(S))); open('build/final.vtt', 'w').write('WEBVTT\n\n' + '\n'.join(f'{f(a, ".")} --> {f(b, ".")}\n{x}\n' for a, b, x in S))
if __name__ == '__main__':
    if len(sys.argv) > 2: [frame(round(float(t) * FPS)).save(f'build/test_{float(t):05.2f}.png') for t in sys.argv[3:]]; sys.exit()
    miss = [i for i in range(NF) if not os.path.exists(f'build/{FD}/{i:05d}.png')]; assert not miss, ('frames missing', len(miss), miss[:5]); subs()
    p = sp.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-i', 'build/mix.wav', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000', '-c:v', 'libx264', '-crf', '19', '-maxrate', f'{min(11000, int(88e3 * 8 / END) - 224)}k', '-bufsize', '18M', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '224k', '-t', str(END), '-movflags', '+faststart', 'build/final.mp4'], stdin=sp.PIPE)
    with Pool(4) as P: [p.stdin.write(b) for b in P.imap(raw, range(NF), 8)]
    p.stdin.close(); p.wait(); print('done', NF)
