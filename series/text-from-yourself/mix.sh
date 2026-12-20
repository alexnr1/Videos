set -e
# The Text From Yourself: voice (vo_all.wav) over synth (out/sfx1.wav) + ElevenLabs SFX; duck, loudness -14.5 LUFS, limiters
cd /home/user/Videos/work/txt
D=172.79
declare -A PK=([board]=-3.6 [buzz]=-24.6 [coin]=-8.3 [dooropen]=-26.6 [gate]=-2.0 [rain]=-22.6 [siren]=-31.9 [tap]=-25.3 [wardrobe]=-20.6 [window]=-3.5)
# file:start-in-file:length:at:relative-dB (each file first normalised to a -8 dB peak)[:lowpass]
EL="buzz:0:3.5:2.1:-2 buzz:0:1.6:71.9:-3 buzz:0:1.6:152.5:-4 buzz:0:1.4:170.75:-4
wardrobe:0.5:3.2:16.95:-6 coin:0.8:4.2:98.2:-2 window:0.3:3.0:114.7:-5
dooropen:0:4.5:119.7:-2 siren:0:16:137.6:-4 gate:4.6:3.4:140.6:-4 tap:0:4:96.0:-10:2500"
IN=""; F=""; L=""; n=0
for s in $EL; do IFS=: read f a len at rel lp <<< "$s"; ms=$(python3 -c "print(int($at*1000))"); g=$(python3 -c "print(round(-8-(${PK[$f]})+($rel),2))")
  lpf=""; [ -n "$lp" ] && lpf="lowpass=f=$lp,"
  IN="$IN -ss $a -t $len -i sfx/$f.mp3"; F="$F[$n]aresample=48000,${lpf}afade=t=in:d=0.01,afade=t=out:st=$(python3 -c "print(round($len-0.5,2))"):d=0.5,volume=${g}dB,adelay=$ms|$ms[e$n];"; L="$L[e$n]"; n=$((n+1)); done
RG=$(python3 -c "print(round(-8-(${PK[rain]}),2))")
OUTD="between(t,115.15,143.9)+between(t,151.3,157.95)"; IND="0.35*between(t,143.9,151.3)+0.3*between(t,106.3,115.15)"
ffmpeg -y -loglevel error $IN -stream_loop 4 -i sfx/rain.mp3 -filter_complex "${F}[$n]aresample=48000,atrim=0:$D,volume=${RG}dB,asplit=2[r1][r2];[r1]volume='0.5*($OUTD)':eval=frame[ro];[r2]lowpass=f=800,volume='$IND':eval=frame[ri];${L}[ro][ri]amix=inputs=$((n+2)):normalize=0,apad=whole_dur=$D" -ac 1 out/el.wav
ffmpeg -y -loglevel error -i out/sfx1.wav -i out/el.wav -filter_complex "[0]atrim=0:$D,aresample=48000[b];[1]aresample=48000[c];[b][c]amix=inputs=2:normalize=0,apad=whole_dur=$D" out/sfx.wav
ffmpeg -y -loglevel error -i out/sfx.wav -i vo_all.wav -filter_complex "[0]aresample=48000,alimiter=limit=0.5:level=false,volume=1.1[s];[1]aresample=48000,asplit=2[v][vk];[s][vk]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=350[sd];[sd][v]amix=inputs=2:normalize=0:weights=1 1.6[m]" -map "[m]" -ac 2 out/mixraw.wav
J=$(ffmpeg -hide_banner -i out/mixraw.wav -af loudnorm=I=-14.5:TP=-2.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
P=$(echo "$J" | python3 -c "import json,sys;d=json.load(sys.stdin);print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
ffmpeg -y -loglevel error -i out/mixraw.wav -af "loudnorm=I=-14.5:TP=-2.6:LRA=11:$P,aresample=48000,alimiter=limit=0.68:level=false,volume=${VOL:-0.3}dB,aresample=192000,alimiter=limit=0.62:level=false:attack=0.3:release=30,aresample=48000,afade=t=out:st=172.3:d=0.45" out/final.wav
ffmpeg -hide_banner -i out/final.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)"
