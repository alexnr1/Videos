#!/bin/bash
# shots.sh <episode> <name> t1 t2 ...  -> build + stills in 3 parallel browsers + contact sheet
cd "$(dirname "$0")"; ep=$1; o=$ep/build/$2; shift 2; mkdir -p $o; [ -z "$NOB" ] && { python3 build.py $ep || exit 1; }; a=("$@"); for j in 0 1 2; do l=(); for ((i=j;i<${#a[@]};i+=3)); do l+=("${a[i]}"); done; [ ${#l[@]} -gt 0 ] && node still.mjs $ep $o ${l[@]} | grep -v " ms$" & done; wait; python3 sheet.py $o ${COLS:-6} ${WID:-300}
