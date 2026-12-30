#!/bin/bash
# stills.sh <outdir> <cue+offset>...   test frames in 2 parallel browsers, plus one contact sheet (3 across)
O=$1; shift; rm -rf $O; mkdir -p $O; A=("$@"); n=$(( (${#A[@]} + 1) / 2 ))
timeout 260 node /home/user/Videos/series/midnight-breach/engine/still.mjs . $O/a "${A[@]:0:n}" > $O/a.log 2>&1 & timeout 260 node /home/user/Videos/series/midnight-breach/engine/still.mjs . $O/b "${A[@]:n}" > $O/b.log 2>&1 & wait
grep -hiE "error" $O/*.log | grep -v "errors: none" | cut -c1-400 | head -5; rm -f $O/?/sheet.jpg
python3 - $O <<'P'
import sys, glob, os; from PIL import Image, ImageDraw
F = sorted(glob.glob(sys.argv[1] + '/a/*.jpg')) + sorted(glob.glob(sys.argv[1] + '/b/*.jpg')); N = min(len(F), 5); w, h = (396, 704) if N > 3 else (540, 960); S = Image.new('RGB', (w * N, h * ((len(F) + N - 1) // N)))
for i, f in enumerate(F): im = Image.open(f).resize((w, h)); ImageDraw.Draw(im).text((w - 90, h - 14), os.path.basename(f)[3:-4], fill='white'); S.paste(im, (i % N * w, i // N * h))
S.save(sys.argv[1] + '/sheet.jpg', quality=88); print(len(F))
P
