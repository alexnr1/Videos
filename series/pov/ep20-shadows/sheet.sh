#!/bin/bash
# sheet.sh <out.jpg> <segment>...   two pictures a second from finished 5-second segments, one row each
O=$1; shift; D=$(mktemp -d); for i in "$@"; do ffmpeg -v error -y -i build/seg/s$(printf %03d $i).mp4 -vf "fps=2,scale=200:-1,tile=10x1" -frames:v 1 $D/$(printf %03d $i).png; done
python3 - $O $D <<'P'
import glob, sys; from PIL import Image
F = [Image.open(f) for f in sorted(glob.glob(sys.argv[2] + '/*.png'))]; M = Image.new('RGB', (2000, sum(f.height for f in F))); y = 0
for f in F: M.paste(f, (0, y)); y += f.height
M.save(sys.argv[1], quality=88)
P
