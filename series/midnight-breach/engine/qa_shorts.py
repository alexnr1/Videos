#!/usr/bin/env python3
"""qa_shorts.py <16:9 episode dir>   size, length, loudness, peak, silence, black checks on every vertical Short + build/shorts_qa.jpg"""
import json, os, re, subprocess as sp, sys
from concurrent.futures import ThreadPoolExecutor
os.chdir(sys.argv[1]); EP = json.load(open('episode.json')); bad = 0
def one(s):
    v = f"build/{EP['slug']}-{s['id']}-9x16.mp4"; r = sp.run(['ffmpeg', '-hide_banner', '-i', v, '-af', 'ebur128=peak=true,silencedetect=n=-45dB:d=0.7', '-vf', f"blackdetect=d=0.4,fps=1/4,scale=200:-2,tile=12x1", '-frames:v', '1', '-y', f"build/{s['id']}_qa.jpg"], capture_output=True, text=True).stderr
    a = sp.run(['ffmpeg', '-hide_banner', '-i', v, '-vn', '-af', 'ebur128=peak=true,silencedetect=n=-45dB:d=0.7', '-f', 'null', '-'], capture_output=True, text=True).stderr
    j = json.loads(sp.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size:stream=width,height,duration', '-of', 'json', v], capture_output=True, text=True).stdout); d = float(j['format']['duration'])
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', a)[-1]); P = float(re.findall(r'Peak:\s+(-?[\d.]+)', a)[-1]); z = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', a) if float(x) < d - 2.2]; w = j['streams'][0]
    ok = (w['width'], w['height']) == (1080, 1920) and -16 <= I <= -13.5 and P <= -1.5 and not z and 'black_start' not in r and d < 60
    return ok, f"{'  ok ' if ok else 'FAIL'} {s['id']} {w['width']}x{w['height']} {d:.1f}s {int(j['format']['size']) / 1e6:.1f} MB {I} LUFS peak {P} silences {z or 'none'} black {'yes' if 'black_start' in r else 'none'}"
with ThreadPoolExecutor(3) as ex: R = list(ex.map(one, EP['shorts']))
print('\n'.join(x[1] for x in R)); sp.run(['ffmpeg', '-y', '-v', 'error', *sum([['-i', f"build/{s['id']}_qa.jpg"] for s in EP['shorts']], []), '-filter_complex', f"vstack=inputs={len(R)}", 'build/shorts_qa.jpg']); sys.exit(0 if all(x[0] for x in R) else 1)
