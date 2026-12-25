#!/usr/bin/env python3
"""deliver.py <episode dir> <videos/date-slug dir> <cover cue or seconds>   copy the mp4, write .srt/.vtt, make the cover (no captions on it)."""
import json, os, re, shutil, subprocess, sys
E = os.path.dirname(os.path.abspath(__file__)); D, O, C = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]), sys.argv[3]; os.makedirs(O, exist_ok=True)
EP = json.load(open(f'{D}/episode.json')); T = json.load(open(f'{D}/build/timing.json')); s = EP['slug']; shutil.copy(f"{D}/build/{T['NAME']}.mp4", O)
ts = lambda t, c: f'{int(t // 3600):02}:{int(t // 60 % 60):02}:{int(t % 60):02}{c}{int(round(t % 1 * 1000)) % 1000:03}'
if not T['SUBS']: [shutil.copy(f'{D}/build/{s}.{x}', O) for x in ('srt', 'vtt') if os.path.exists(f'{D}/build/{s}.{x}')]   # POV episodes: build.py already wrote them
else: open(f'{O}/{s}.srt', 'w').write('\n'.join(f'{i}\n{ts(a, ",")} --> {ts(b, ",")}\n{x}\n' for i, (a, b, x) in enumerate(T['SUBS'], 1)))
if T['SUBS']: open(f'{O}/{s}.vtt', 'w').write('WEBVTT\n\n' + '\n'.join(f'{ts(a, ".")} --> {ts(b, ".")}\n{x}\n' for a, b, x in T['SUBS']))
js = """import { open } from '%s/browser.mjs'; import fs from 'fs'; const { b, p } = await open('%s'); const u = await p.evaluate(c => { const m = c.match(/^([A-Za-z]\\w*)([+-][\\d.]+)?$/); const t = m ? cue(m[1]) + (+m[2] || 0) : +c;
 window.NOCAP = true; window.__frame(t); return MAIN.canvas.toDataURL('image/png').split(',')[1]; }, '%s'); fs.writeFileSync('%s', Buffer.from(u, 'base64')); await b.close();""" % (E, D, C, f'{O}/{s}-cover.png')
subprocess.run(['node', '--input-type=module', '-e', js], check=True); print(os.listdir(O))
