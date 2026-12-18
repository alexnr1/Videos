set -e
# narration segments at their slots over the SFX bed: duck, then loudness to -14.5 LUFS / about -2.5 dBTP
SEGS="1:0:9.0:0.3 2:0:12.0:9.4 3:0:11.6:22.0 4:0:20.3:34.4 5:0:8.0:55.4"

# simpler: build per-segment inputs
IN=""; F=""; L=""; n=0
for s in $SEGS; do IFS=: read c a b at <<< "$s"; ms=$(python3 -c "print(int($at*1000))"); fo=$(python3 -c "print(round(max(0,$b-$a-0.06),3))")
  IN="$IN -ss $a -t $(python3 -c "print(round($b-$a,3))") -i vo/c$c.mp3"; F="$F[$n]afade=t=out:st=$fo:d=0.06,adelay=$ms|$ms,aresample=48000[v$n];"; L="$L[v$n]"; n=$((n+1)); done
ffmpeg -y -loglevel error $IN -filter_complex "${F}${L}amix=inputs=$n:normalize=0,apad=whole_dur=64.5" -ac 1 out/vo.wav
ffmpeg -y -loglevel error -i out/sfx0.wav -i out/sfx1.wav -filter_complex "[0]atrim=0:9.05,afade=t=out:st=8.85:d=0.2[a];[1]atrim=0:64.5[b];[a][b]amix=inputs=2:normalize=0,apad=whole_dur=64.5" out/sfx.wav
ffmpeg -y -loglevel error -i out/sfx.wav -i out/vo.wav -filter_complex "[0]aresample=48000,alimiter=limit=0.5:level=false,volume=1.1[s];[1]aresample=48000,asplit=2[v][vk];[s][vk]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=350[sd];[sd][v]amix=inputs=2:normalize=0:weights=1 1.6[m]" -map "[m]" -ac 2 out/mixraw.wav
J=$(ffmpeg -hide_banner -i out/mixraw.wav -af loudnorm=I=-14.5:TP=-2.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
P=$(echo "$J" | python3 -c "import json,sys;d=json.load(sys.stdin);print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
ffmpeg -y -loglevel error -i out/mixraw.wav -af "loudnorm=I=-14.5:TP=-2.6:LRA=11:$P,aresample=48000,alimiter=limit=0.68:level=false,volume=${VOL:-0.3}dB,aresample=192000,alimiter=limit=0.69:level=false:attack=0.5:release=40,aresample=48000,afade=t=out:st=63.8:d=0.7" out/final.wav
ffmpeg -hide_banner -i out/final.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)"
