#!/bin/bash
# at.sh <name> t1 t2 ...: stills at exact times, sheets of 12 (bigger pictures)
cd "$(dirname "$0")/.."; o=long1-five-cars/build/$1; shift; rm -rf $o; mkdir -p $o; [ -z "$NOB" ] && { python3 build.py long1-five-cars >/dev/null || exit 1; }; a=("$@"); for j in 0 1 2; do l=(); for ((i=j;i<${#a[@]};i+=3)); do l+=("${a[i]}"); done; [ ${#l[@]} -gt 0 ] && node still.mjs long1-five-cars $o ${l[@]} | grep -v " ms$" & done; wait
python3 - $o <<'P'
import sys,glob; from PIL import Image,ImageDraw
d=sys.argv[1]; f=sorted(glob.glob(d+'/[0-9]*.jpg')); n=12
for s in range(0,len(f),n):
    q=f[s:s+n]; w,h=636,358; S=Image.new('RGB',(w*3,h*((len(q)+2)//3)))
    for i,p in enumerate(q):
        I=Image.open(p).resize((w-4,h-4)); ImageDraw.Draw(I).text((6,330),p.split('/')[-1][:-4],fill='yellow',stroke_width=2,stroke_fill='black',font_size=20); S.paste(I,((i%3)*w,(i//3)*h))
    S.save(f'{d}/s{s//n}.jpg',quality=86)
P
