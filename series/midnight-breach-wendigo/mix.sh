set -e
# narration clips at their slots, ElevenLabs SFX layer, synth bed (out/sfx1.wav); duck under voice; -14.5 LUFS
cd "$(dirname "$0")"
SEGS="c1:0.3 c2:11.5 c3:24.3 c4:34.3 g1:45.0 c5:49.3 g2:57.1 c6:60.6 c7:68.2 g3:71.8 c8:75.8 c9:85.4"
D=90.0
IN=""; F=""; L=""; n=0
for s in $SEGS; do IFS=: read c at <<< "$s"; ms=$(python3 -c "print(int($at*1000))"); fx=""; [ "$c" = g1 ] && fx="lowpass=f=2600,aecho=0.8:0.7:260|520|900:0.45|0.3|0.18,volume=0.9,"; [ "$c" = g3 ] && fx="lowpass=f=3200,highpass=f=180,aecho=0.8:0.5:40|90:0.3|0.15,"; [ "$c" = c8 ] && fx="aecho=0.8:0.4:70:0.2,"
  IN="$IN -i vo/$c.mp3"; F="$F[$n]aresample=48000,${fx}adelay=$ms|$ms[v$n];"; L="$L[v$n]"; n=$((n+1)); done
ffmpeg -y -loglevel error $IN -filter_complex "${F}${L}amix=inputs=$n:normalize=0,apad=whole_dur=$D" -ac 1 out/vo.wav
# file:start-in-file:length:at:gain[:lowpass]
EL="wind:0:10:10.0:0.7 wind:0:4.2:20.0:0.25:900 wind:2:10:24.1:0.35:700 wind:0:6.8:40.7:0.9 wind:3:4.4:44.9:0.6:1200 wind:0:3.4:46.0:0.8
wind:0:7.6:68.0:0.55:1100 wind:2:6:75.6:0.25:600 wind:0:4.8:85.2:0.4:900
fire:0:6:18.4:0.35 fire:0:6.7:34.1:0.55 fire:2:8:49.1:0.5 fire:0:8.5:51.5:0.5 fire:1:4.2:60.4:0.35 fire:3:3.5:64.3:0.6 fire:0:3.5:77.1:0.3
rock:0:5.6:51.1:0.6 rock:5:1.2:55.5:0.4
claw:0:2.8:31.5:0.7 knock:0.5:0.9:72.9:1.0 knock:2.75:0.7:74.3:1.0
bones:0.5:5.4:78.1:0.95 growl:0.3:4.6:83.4:1.0"
IN=""; F=""; L=""; n=0
for s in $EL; do IFS=: read f a len at g lp <<< "$s"; ms=$(python3 -c "print(int($at*1000))"); lpf=""; [ -n "$lp" ] && lpf="lowpass=f=$lp,"
  IN="$IN -ss $a -t $len -i sfx/$f.mp3"; F="$F[$n]aresample=48000,${lpf}afade=t=in:d=0.02,afade=t=out:st=$(python3 -c "print(round($len-0.4,2))"):d=0.4,volume=$g,adelay=$ms|$ms[e$n];"; L="$L[e$n]"; n=$((n+1)); done
ffmpeg -y -loglevel error $IN -filter_complex "${F}${L}amix=inputs=$n:normalize=0,apad=whole_dur=$D" -ac 1 out/el.wav
ffmpeg -y -loglevel error -i out/sfx1.wav -i out/el.wav -filter_complex "[0]atrim=0:$D,aresample=48000[a];[1]aresample=48000,volume=0.9[b];[a][b]amix=inputs=2:normalize=0,apad=whole_dur=$D" out/sfx.wav
ffmpeg -y -loglevel error -i out/sfx.wav -i out/vo.wav -filter_complex "[0]aresample=48000,alimiter=limit=0.5:level=false,volume=1.1[s];[1]aresample=48000,asplit=2[v][vk];[s][vk]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=350[sd];[sd][v]amix=inputs=2:normalize=0:weights=1 1.6[m]" -map "[m]" -ac 2 out/mixraw.wav
J=$(ffmpeg -hide_banner -i out/mixraw.wav -af loudnorm=I=-14.5:TP=-2.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
P=$(echo "$J" | python3 -c "import json,sys;d=json.load(sys.stdin);print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
ffmpeg -y -loglevel error -i out/mixraw.wav -af "loudnorm=I=-14.5:TP=-2.6:LRA=11:$P,volume=0.55dB,aresample=192000,alimiter=limit=0.62:level=false:attack=0.3:release=30,aresample=48000,afade=t=out:st=89.3:d=0.7" out/final.wav
ffmpeg -hide_banner -i out/final.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)"
