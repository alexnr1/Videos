set -e
cd /home/user/Videos/work/pompeii
END=$(python3 -c "import json;print(json.load(open('timing.json'))['END'])")
printf "file 'c0/video.mp4'\nfile 'c1/video.mp4'\nfile 'c2/video.mp4'\nfile 'c3/video.mp4'\n" > rec/list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i rec/list.txt -c copy rec/video.mp4
ffmpeg -y -loglevel error -i rec/a/audio.wav -i vo.wav -filter_complex \
"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur=$END,highpass=f=60,acompressor=threshold=0.1:ratio=2.5:attack=8:release=200:makeup=1.4,asplit=2[vo][sc];\
[0:a]volume=1.0[bg];[bg][sc]sidechaincompress=threshold=0.03:ratio=3:attack=40:release=600[duck];\
[duck][vo]amix=inputs=2:normalize=0:duration=first[m]" -map "[m]" -ar 48000 rec/mix.wav
I=$(ffmpeg -hide_banner -i rec/mix.wav -af ebur128 -f null - 2>&1 | grep -A1 "Integrated loudness" | grep "I:" | awk '{print $2}')
G=$(python3 -c "print(round(-16.5-($I),2))"); echo "mix I=$I gain=$G"
ffmpeg -y -loglevel error -i rec/mix.wav -af "volume=${G}dB,alimiter=limit=0.7:attack=5:release=80:level=disabled" -ar 48000 rec/final.wav
# fit under ~95 MB for git: 2-pass x264 at ~720k video
ffmpeg -y -loglevel error -i rec/video.mp4 -c:v libx264 -preset slow -tune animation -b:v 700k -pass 1 -passlogfile rec/p2 -an -f mp4 /dev/null
ffmpeg -y -loglevel error -i rec/video.mp4 -i rec/final.wav -map 0:v -map 1:a -c:v libx264 -preset slow -tune animation -b:v 700k -pass 2 -passlogfile rec/p2 -pix_fmt yuv420p -c:a aac -b:a 128k -shortest -movflags +faststart rec/fall-asleep-in-pompeii-16x9.mp4
ffmpeg -hide_banner -i rec/fall-asleep-in-pompeii-16x9.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -A12 "Summary" | grep -E "I:|LRA:|Peak:"
ffmpeg -hide_banner -i rec/fall-asleep-in-pompeii-16x9.mp4 -af silencedetect=noise=-50dB:d=4 -f null - 2>&1 | grep silence_ || true
ls -la rec/fall-asleep-in-pompeii-16x9.mp4; ffprobe -v error -show_entries format=duration -of csv=p=0 rec/fall-asleep-in-pompeii-16x9.mp4
