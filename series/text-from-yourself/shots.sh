# bash shots.sh <dir> <cols> t1 t2 ... : stills + time-ordered contact sheet
D=$1; C=$2; shift 2; mkdir -p "$D"; find "$D" -name '*.png' -delete
node still.js "$D" "$@" | tail -1
i=0; for f in $(ls "$D"/s_*.png | sort -t_ -k2 -g); do cp "$f" "$D/o_$(printf %03d $i).png"; i=$((i+1)); done
ffmpeg -v error -y -i "$D/o_%03d.png" -vf "scale=270:480,tile=${C}x$(( (i + C - 1) / C ))" -frames:v 1 "$D/sheet.png"
