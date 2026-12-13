#!/bin/bash
# video + code-generated SFX (ducked under the voice) + Kokoro voice -> final MP4 at about -14.7 LUFS, peaks under -2 dBFS
set -e
cd "$(dirname "$0")"
PRE="[1:a]aresample=48000,volume=${SFXV:-0.75}[sfx];[2:a]aresample=48000,pan=stereo|c0=c0|c1=c0,asplit[vo][sc];[sfx][sc]sidechaincompress=threshold=0.04:ratio=5:attack=15:release=300[duck];[duck][vo]amix=inputs=2:normalize=0,acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=2"
I=$(ffmpeg -nostats -i out/video.mp4 -i out/audio.wav -i vo_hook.wav -filter_complex "$PRE,ebur128=framelog=quiet" -f null - 2>&1 | grep -E "^ +I:" | tail -1 | awk '{print $2}')
G=$(python3 -c "print(round(-14.7-($I),2))")
echo "pre-mix $I LUFS, gain $G dB"
ffmpeg -nostats -loglevel error -y -i out/video.mp4 -i out/audio.wav -i vo_hook.wav -filter_complex "$PRE,volume=${G}dB,alimiter=limit=0.72:level=false[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest hook_10s.mp4
ffmpeg -nostats -i hook_10s.mp4 -af "silencedetect=n=-38dB:d=0.5,ebur128=peak=true:framelog=quiet" -f null - 2>&1 | grep -E "silence_|I:|Peak:"
