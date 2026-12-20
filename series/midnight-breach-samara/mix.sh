set -e
# narration clips at their slots, ElevenLabs SFX layer, synth bed (out/sfx1.wav); duck under voice; -14.5 LUFS
cd "$(dirname "$0")"
SEGS="1:0.3 2:10.2 3:26.3 4:28.9 5:47.6 6:71.6 7:98.0"
D=106.4
IN=""; F=""; L=""; n=0
for s in $SEGS; do IFS=: read c at <<< "$s"; ms=$(python3 -c "print(int($at*1000))"); fx=""; [ "$c" = 3 ] && fx="aecho=0.8:0.6:90|180:0.35|0.2,"
  IN="$IN -i vo/c$c.mp3"; F="$F[$n]aresample=48000,${fx}adelay=$ms|$ms[v$n];"; L="$L[v$n]"; n=$((n+1)); done
ffmpeg -y -loglevel error $IN -filter_complex "${F}${L}amix=inputs=$n:normalize=0,apad=whole_dur=$D" -ac 1 out/vo.wav
# file:start-in-file:length:at:gain[:lowpass]
EL="attic:0:8:10.1:0.55 attic:0:8.2:17.8:0.45
vhs:0:3:16.9:0.8 tvon:0.4:3.2:18.2:0.25:2500 phone:0:2.7:23.9:0.85
tvon:0:4:29.9:0.8 water:2.0:2.0:35.6:0.45 tvon:1.5:2.5:41.0:0.2:2000
tvon:0:4:48.5:0.9 crawl:0:2.8:52.1:0.45:1800 crawl:0:5:56.1:0.85 water:0:4:60.2:1.0 water:2.0:2.0:64.2:0.35
crawl:0.5:4.2:90.4:0.6 tvon:1.0:1.6:96.3:0.5 tvon:0:1.2:97.0:0.4"
IN=""; F=""; L=""; n=0
for s in $EL; do IFS=: read f a len at g lp <<< "$s"; ms=$(python3 -c "print(int($at*1000))"); lpf=""; [ -n "$lp" ] && lpf="lowpass=f=$lp,"
  IN="$IN -ss $a -t $len -i sfx/$f.mp3"; F="$F[$n]aresample=48000,${lpf}afade=t=in:d=0.02,afade=t=out:st=$(python3 -c "print(round($len-0.4,2))"):d=0.4,volume=$g,adelay=$ms|$ms[e$n];"; L="$L[e$n]"; n=$((n+1)); done
ffmpeg -y -loglevel error $IN -filter_complex "${F}${L}amix=inputs=$n:normalize=0,apad=whole_dur=$D" -ac 1 out/el.wav
ffmpeg -y -loglevel error -i out/sfx1.wav -i out/el.wav -filter_complex "[0]atrim=0:$D,aresample=48000[a];[1]aresample=48000,volume=0.9[b];[a][b]amix=inputs=2:normalize=0,apad=whole_dur=$D" out/sfx.wav
ffmpeg -y -loglevel error -i out/sfx.wav -i out/vo.wav -filter_complex "[0]aresample=48000,alimiter=limit=0.5:level=false,volume=1.1[s];[1]aresample=48000,asplit=2[v][vk];[s][vk]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=350[sd];[sd][v]amix=inputs=2:normalize=0:weights=1 1.6[m]" -map "[m]" -ac 2 out/mixraw.wav
J=$(ffmpeg -hide_banner -i out/mixraw.wav -af loudnorm=I=-14.5:TP=-2.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
P=$(echo "$J" | python3 -c "import json,sys;d=json.load(sys.stdin);print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
ffmpeg -y -loglevel error -i out/mixraw.wav -af "loudnorm=I=-14.5:TP=-2.6:LRA=11:$P,volume=0.55dB,aresample=192000,alimiter=limit=0.62:level=false:attack=0.3:release=30,aresample=48000,afade=t=out:st=105.7:d=0.7" out/final.wav
ffmpeg -hide_banner -i out/final.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)"
