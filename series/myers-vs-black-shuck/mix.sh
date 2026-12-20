set -e
# narration segments at their slots over the SFX bed (synth + ElevenLabs layer): duck, then loudness to -14.5 LUFS
SEGS="1:0:7.89:0.3 2:0:11.65:9.4 3:0:14.6:21.5 4:0:15.49:36.5 5:0:14.68:52.4 6:0:15.0:67.5"
D=84.0
IN=""; F=""; L=""; n=0
for s in $SEGS; do IFS=: read c a b at <<< "$s"; ms=$(python3 -c "print(int($at*1000))"); fo=$(python3 -c "print(round(max(0,$b-$a-0.06),3))")
  IN="$IN -ss $a -t $(python3 -c "print(round($b-$a,3))") -i vo/c$c.mp3"; F="$F[$n]afade=t=out:st=$fo:d=0.06,adelay=$ms|$ms,aresample=48000[v$n];"; L="$L[v$n]"; n=$((n+1)); done
ffmpeg -y -loglevel error $IN -filter_complex "${F}${L}amix=inputs=$n:normalize=0,apad=whole_dur=$D" -ac 1 out/vo.wav
# ElevenLabs SFX: file:start-in-file:length:at:gain[:lowpass]
EL="thunder:0:6:10.0:0.55 thunder:0:5:21.8:0.45 thunder:0:5:30.3:0.45 thunder:0:7:36.25:1.0 thunder:0:5:53.0:0.35:1500 thunder:0:7:67.25:1.0 thunder:0:4:77.4:0.35:1500
door:0:3.5:37.7:1.0 door:0:3.5:70.75:0.75
growl:0.2:2.6:12.2:0.55 growl:0.2:2.6:16.1:0.9 growl:0.2:2.6:45.4:0.7:2500 growl:0.2:2.6:53.2:0.8 growl:0.2:2.0:60.9:0.8 growl:2.9:1.5:62.5:1.0 growl:0.4:1.6:64.2:0.8 growl:2.9:1.5:67.6:0.7
steps:0:3.4:17.8:0.8:3000 steps:1.0:4.6:45.1:1.1"
IN=""; F=""; L=""; n=0
for s in $EL; do IFS=: read f a len at g lp <<< "$s"; ms=$(python3 -c "print(int($at*1000))"); lpf=""; [ -n "$lp" ] && lpf="lowpass=f=$lp,"
  IN="$IN -ss $a -t $len -i sfx/$f.mp3"; F="$F[$n]aresample=48000,${lpf}afade=t=in:d=0.01,afade=t=out:st=$(python3 -c "print(round($len-0.4,2))"):d=0.4,volume=$g,adelay=$ms|$ms[e$n];"; L="$L[e$n]"; n=$((n+1)); done
# rain: outdoor (town shots) full, indoor muffled the rest
ffmpeg -y -loglevel error $IN -stream_loop 3 -i sfx/rain.mp3 -filter_complex "${F}[$n]aresample=48000,atrim=0:$D,asplit=2[r1][r2];[r1]volume='0.55*(between(t,10.9,13.9)+between(t,21.3,31.4))':eval=frame[ro];[r2]lowpass=f=900,volume='0.5*(1-between(t,10.9,13.9)-between(t,21.3,31.4))*(1-0.85*between(t,71.3,75.85))*gte(t,9.25)':eval=frame[ri];${L}[ro][ri]amix=inputs=$((n+2)):normalize=0,apad=whole_dur=$D" -ac 1 out/el.wav
ffmpeg -y -loglevel error -i out/sfx0.wav -i out/sfx1.wav -i out/el.wav -filter_complex "[0]atrim=0:9.25,afade=t=out:st=9.0:d=0.25,aresample=48000[a];[1]atrim=0:$D,aresample=48000[b];[2]aresample=48000,volume=0.9[c];[a][b][c]amix=inputs=3:normalize=0,apad=whole_dur=$D" out/sfx.wav
ffmpeg -y -loglevel error -i out/sfx.wav -i out/vo.wav -filter_complex "[0]aresample=48000,alimiter=limit=0.5:level=false,volume=1.1[s];[1]aresample=48000,asplit=2[v][vk];[s][vk]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=350[sd];[sd][v]amix=inputs=2:normalize=0:weights=1 1.6[m]" -map "[m]" -ac 2 out/mixraw.wav
J=$(ffmpeg -hide_banner -i out/mixraw.wav -af loudnorm=I=-14.5:TP=-2.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
P=$(echo "$J" | python3 -c "import json,sys;d=json.load(sys.stdin);print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
ffmpeg -y -loglevel error -i out/mixraw.wav -af "loudnorm=I=-14.5:TP=-2.6:LRA=11:$P,aresample=48000,alimiter=limit=0.68:level=false,volume=${VOL:-0.3}dB,aresample=192000,alimiter=limit=0.69:level=false:attack=0.5:release=40,aresample=48000,afade=t=out:st=83.3:d=0.7" out/final.wav
ffmpeg -hide_banner -i out/final.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)"
