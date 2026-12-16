set -e
# SFX bed under the voice: limit the booms, duck under speech, then loudness to -14.5 LUFS / -2 dBTP
ffmpeg -y -loglevel error -i out/audio.wav -i vo.wav -filter_complex "[0]aresample=48000,alimiter=limit=0.5:level=false,volume=1.1[s];[1]aresample=48000,asplit=2[v][vk];[s][vk]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=350[sd];[sd][v]amix=inputs=2:normalize=0:weights=1 1.6[m]" -map "[m]" -ac 2 mixraw.wav
J=$(ffmpeg -hide_banner -i mixraw.wav -af loudnorm=I=-14.5:TP=-2.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
P=$(echo "$J" | python3 -c "import json,sys;d=json.load(sys.stdin);print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
ffmpeg -y -loglevel error -i mixraw.wav -af "loudnorm=I=-14.5:TP=-2.6:LRA=11:$P,aresample=48000,alimiter=limit=0.72:level=false" final.wav
ffmpeg -hide_banner -i final.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)"
