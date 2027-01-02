#!/bin/bash
# cuts.sh <name> <from> <to> [frac]: one still per camera cut number from..to (at frac of the shot), contact sheets of 20
cd "$(dirname "$0")/.."; o=long1-five-cars/build/$1; rm -rf $o; mkdir -p $o; [ -z "$NOB" ] && { python3 build.py long1-five-cars >/dev/null || exit 1; node still.mjs long1-five-cars info >/dev/null; }
mapfile -t a < <(python3 -c "
import json; I=json.load(open('long1-five-cars/build/info.json')); c=I['cuts']+[I['END']]
for i in range($2,min($3,len(c)-1)): print(round(c[i]+(c[i+1]-c[i])*${4:-.6},2))")
for j in 0 1 2; do l=(); for ((i=j;i<${#a[@]};i+=3)); do l+=("${a[i]}"); done; [ ${#l[@]} -gt 0 ] && node still.mjs long1-five-cars $o ${l[@]} | grep -v " ms$" & done; wait
python3 - $o <<'P'
import sys,glob; from PIL import Image,ImageDraw
d=sys.argv[1]; f=sorted(glob.glob(d+'/[0-9]*.jpg'))
for s in range(0,len(f),20):
    q=f[s:s+20]; w,h=476,268; S=Image.new('RGB',(w*4,h*((len(q)+3)//4)))
    for i,p in enumerate(q):
        I=Image.open(p).resize((w-4,h-4)); ImageDraw.Draw(I).text((6,240),p.split('/')[-1][:-4],fill='yellow',stroke_width=2,stroke_fill='black',font_size=18); S.paste(I,((i%4)*w,(i//4)*h))
    S.save(f'{d}/s{s//20}.jpg',quality=86)
P
