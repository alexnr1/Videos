#!/usr/bin/env python3
"""All delivery checks on build/<slug>-9x16.mp4. usage: qa.py <episode dir>   (exit 1 when a check fails)"""
import json, os, re, subprocess as sp, sys
from concurrent.futures import ThreadPoolExecutor
os.chdir(sys.argv[1]); EP = json.load(open('episode.json')); T = json.load(open('build/timing.json')); V = f"build/{T['NAME']}.mp4"; bad = []
ck = lambda ok, msg: (print('  ok ' if ok else 'FAIL', msg), ok or bad.append(msg))
ff = lambda *a: sp.run(['ffmpeg', '-hide_banner', '-i', V, *a], capture_output=True, text=True).stderr
nm = lambda s: re.sub(r"[^A-Z0-9' ]", '', s.upper()).split(); script = nm(' '.join(re.sub(r'\[[a-z ]+\]', '', c['text']) for c in EP['clips']))
with ThreadPoolExecutor(4) as ex:
    a = ex.submit(ff, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'); s = ex.submit(ff, '-vn', '-af', 'silencedetect=n=-45dB:d=0.6', '-f', 'null', '-')
    k = ex.submit(ff, '-an', '-vf', 'scale=270:-2,blackdetect=d=0.5:pix_th=0.06,freezedetect=n=-62dB:d=1.2', '-f', 'null', '-')
    c = ex.submit(ff, '-an', '-vf', f"fps=1,scale=180:-2,tile=14x{-(-int(T['END'] + 1) // 14)}", '-frames:v', '1', '-q:v', '3', '-y', 'build/qa_sheet.jpg')
    a, s, k, _ = a.result(), s.result(), k.result(), c.result()
p = json.loads(sp.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size:stream=codec_type,width,height,nb_frames,r_frame_rate', '-of', 'json', V], capture_output=True, text=True).stdout); v = next(x for x in p['streams'] if x['codec_type'] == 'video')
I, P = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', a)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+)', a)[-1]); mb = int(p['format']['size']) / 1e6; dur = float(p['format']['duration'])
ck([v['width'], v['height']] == T['SIZE'] and v['r_frame_rate'] == f"{EP['fps']}/1", f"{v['width']}x{v['height']} @ {v['r_frame_rate']}"); ck(int(v['nb_frames']) == T['FRAMES'], f"{v['nb_frames']} frames (want {T['FRAMES']})"); ck(abs(dur - T['END']) < .15, f"duration {dur:.2f}s (want {T['END']:.2f})")
ck(mb < 95, f'{mb:.1f} MB'); ck(-15.2 <= I <= -13.8, f'loudness {I} LUFS'); ck(P <= -1.5, f'peak {P} dBFS')
cap = nm(' '.join(c[2] for c in T['CAPS'])); sub = nm(' '.join(x[2] for x in T['SUBS'])); ck(cap == script, f'captions = script ({len(cap)} words)'); ck(sub == script, 'sentence line = script'); ck(all(len(x[2]) <= 40 for x in T['SUBS']), 'sentence lines fit')
sil = [(float(x), float(y)) for x, y in zip(re.findall(r'silence_start: ([\d.]+)', s), re.findall(r'silence_duration: ([\d.]+)', s))]; plan = EP.get('silence_ok', [])
ck(all(any(T['CUE'][q] - .6 <= x <= T['CUE'][q] + 3 for q in plan) for x, d in sil), 'unplanned silences: ' + (', '.join(f'{x:.1f}s ({d:.1f}s)' for x, d in sil) or 'none'))
M = [(float(x), float(y)) for x, y in re.findall(r't:\s*([\d.]+)\s.*?M:\s*(-?[\d.]+)', a)]
for q, lo in EP.get('loud_at', {}).items():   # key moments must reach this momentary loudness
    m = max(y for x, y in M if T['CUE'][q] <= x <= T['CUE'][q] + 1.6); ck(m >= lo, f'{q} at {T["CUE"][q]:.1f}s reaches {m} LUFS (want {lo})')
bl = re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', k); ck(not bl, f'black stretches: {bl or "none"}'); fz = re.findall(r'freeze_start: ([\d.]+)', k); ck(not fz, f'frozen stretches: {fz or "none"}')
# strobing: whole-picture brightness that keeps jumping up and down (more than 3 flashes in a second is unpleasant and can get a flashing-lights warning)
lum = sp.run(['ffmpeg', '-v', 'error', '-i', V, '-an', '-vf', 'scale=1:1:flags=area,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout; dl = [b - a for a, b in zip(lum, lum[1:])]; fl = []
for i in range(0, len(dl) - 30, 10):
    w = [x for x in dl[i:i + 30] if abs(x) >= 8]
    if sum(a * b < 0 for a, b in zip(w, w[1:])) > 6: fl.append(round(i / 30, 1))
ck(not fl, f'fast flicker (seconds): {fl or "none"}')
print('sheet: build/qa_sheet.jpg'); sys.exit(1 if bad else 0)
