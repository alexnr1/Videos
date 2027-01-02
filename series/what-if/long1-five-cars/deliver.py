"""subtitles and thumbnails into videos/2027-01-03-five-cars"""
import json, re; from PIL import Image
D = '/home/user/Videos/videos/2027-01-03-five-cars/'; V = json.load(open('build/vo.json'))['V']; W = json.load(open('build/words.json')); cues = []
for k, v in V.items():
    ws = v[3].split(); g = []; 
    for i, w in enumerate(ws):
        g.append(i); txt = ' '.join(ws[j] for j in g)
        if i == len(ws) - 1 or re.search(r'[.?!]$', w) and len(txt) > 22 or len(txt) > 52 and re.search(r'[,]$', w) or len(txt) > 66: cues.append([v[0] + W[k][g[0]][0], v[0] + W[k][g[-1]][1] + .15, txt]); g = []
for a, b in zip(cues, cues[1:]): a[1] = max(a[0] + .5, min(a[1] + .25, b[0] - .02))
T = lambda t, c: f'{int(t // 3600):02d}:{int(t // 60 % 60):02d}:{int(t % 60):02d}{c}{int(t * 1000 % 1000):03d}'
open(D + 'five-cars.srt', 'w').write('\n'.join(f'{i + 1}\n{T(a, ",")} --> {T(b, ",")}\n{x}\n' for i, (a, b, x) in enumerate(cues))); open(D + 'five-cars.vtt', 'w').write('WEBVTT\n\n' + '\n'.join(f'{T(a, ".")} --> {T(b, ".")}\n{x}\n' for a, b, x in cues)); print(len(cues), min(b - a for a, b, _ in cues))
for k, n in (('b', 'thumbnail'), ('a', 'thumbnail-2')): Image.open(f'build/thumb-{k}.png').convert('RGB').resize((1280, 720), Image.LANCZOS).save(D + n + '.jpg', quality=92)
