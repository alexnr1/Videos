set -e
# narration clips at their slots, ElevenLabs SFX layer, synth bed (out/sfx1.wav); duck under voice; -14.5 LUFS
cd "$(dirname "$0")"
SEGS="c1:0.3 c2:13.4 c3:24.5 c4:34.3 c5:44.2 c6a:56.1 c6b:62.9 c6c:65.1 c7:68.6 c8:75.4 c9:87.8 c10:95.4 c11:109.2 c12:116.6 t1:120.6"
D=125.6
IN=""; F=""; L=""; n=0
for s in $SEGS; do IFS=: read c at <<< "$s"; ms=$(python3 -c "print(int($at*1000))")
  IN="$IN -i vo/$c.mp3"; F="$F[$n]aresample=48000,adelay=$ms|$ms[v$n];"; L="$L[v$n]"; n=$((n+1)); done
ffmpeg -y -loglevel error $IN -filter_complex "${F}${L}amix=inputs=$n:normalize=0,apad=whole_dur=$D" -ac 1 out/vo.wav
# file:start-in-file:length:at:gain[:lowpass[:fadeout]]
EL="alarm:0:6.5:18.0:0.3:1800 hum:0:30:13.3:0.35 hum:0:22.5:43.3:0.35 hum:0:23.6:68.5:0.35
cry:1.0:2.6:9.7:0.5:2500 cry:0:3.2:57.5:0.3:1400 cry:6.0:5.8:60.0:1.15:0:0.02 cry:1.0:1.4:110.6:0.4
creak:0:2.5:21.0:0.45 creak:0:2:60.3:0.25 steps:0:4.4:51.6:0.45 steps:0:3.2:68.5:0.5 steps:0:1.1:75.3:0.45
sprint:1.5:3.2:87.7:0.7 door:1.0:3:90.71:0.9 breath:0:2.0:93.2:0.45 breath:2:1.8:107.4:0.5
yard:0:15.3:92.0:0.4 yard:5:5.8:109.1:0.25 scream:0:3.05:111.84:1.0:0:0.02 run:0:1.5:113.4:0.6
lights:0.3:0.6:112.24:0.45 lights:0.3:0.6:112.45:0.45 lights:0.3:0.6:112.66:0.45 lights:0.3:0.6:112.87:0.45 lights:0.3:0.6:113.08:0.45 lights:0.3:0.6:113.29:0.45 lights:0.3:0.6:113.50:0.45 lights:0.3:0.6:113.71:0.45 lights:0.3:0.6:113.92:0.45 lights:0.3:0.6:114.13:0.45"
IN=""; F=""; L=""; n=0
for s in $EL; do IFS=: read f a len at g lp fo <<< "$s"; ms=$(python3 -c "print(int($at*1000))"); lpf=""; [ -n "$lp" ] && [ "$lp" != 0 ] && lpf="lowpass=f=$lp,"; fo=${fo:-0.4}
  IN="$IN -ss $a -t $len -i sfx/$f.mp3"; F="$F[$n]aresample=48000,${lpf}afade=t=in:d=0.02,afade=t=out:st=$(python3 -c "print(round($len-$fo,3))"):d=$fo,volume=$g,adelay=$ms|$ms[e$n];"; L="$L[e$n]"; n=$((n+1)); done
ffmpeg -y -loglevel error $IN -filter_complex "${F}${L}amix=inputs=$n:normalize=0,apad=whole_dur=$D" -ac 1 out/el.wav
ffmpeg -y -loglevel error -i out/sfx1.wav -i out/el.wav -filter_complex "[0]atrim=0:$D,aresample=48000[a];[1]aresample=48000,volume=0.9[b];[a][b]amix=inputs=2:normalize=0,apad=whole_dur=$D" out/sfx.wav
ffmpeg -y -loglevel error -i out/sfx.wav -i out/vo.wav -filter_complex "[0]aresample=48000,alimiter=limit=0.5:level=false,volume=1.1[s];[1]aresample=48000,asplit=2[v][vk];[s][vk]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=350[sd];[sd][v]amix=inputs=2:normalize=0:weights=1 1.6[m]" -map "[m]" -ac 2 out/mixraw.wav
J=$(ffmpeg -hide_banner -i out/mixraw.wav -af loudnorm=I=-14.5:TP=-2.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
P=$(echo "$J" | python3 -c "import json,sys;d=json.load(sys.stdin);print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
ffmpeg -y -loglevel error -i out/mixraw.wav -af "loudnorm=I=-14.5:TP=-2.6:LRA=11:$P,volume=0.55dB,aresample=192000,alimiter=limit=0.62:level=false:attack=0.3:release=30,aresample=48000,afade=t=out:st=125.0:d=0.6" out/final.wav
ffmpeg -hide_banner -i out/final.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)"
