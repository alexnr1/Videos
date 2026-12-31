#!/bin/bash
# proxy.sh <episode> <seconds from> <to> <step> <outdir name> : small frames for checking movement, 3 browsers
cd "$(dirname "$0")"; o=$1/build/$5; mkdir -p $o; mapfile -t a < <(seq $2 $4 $3); for j in 0 1 2; do l=(); for ((i=j;i<${#a[@]};i+=3)); do l+=("${a[i]}"); done; node still.mjs $1 $o ${l[@]} | grep -v " ms$" & done; wait
