set -e
cd /home/user/Videos/work/earth
printf "file 'c0/video.mp4'\nfile 'c1/video.mp4'\nfile 'c2/video.mp4'\nfile 'c3/video.mp4'\n" > rec/list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i rec/list.txt -c copy rec/video.mp4
# mix: music/SFX ducked under narration
ffmpeg -y -loglevel error -i rec/a/audio.wav -i vo.wav -filter_complex \
"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur=247.02,highpass=f=70,acompressor=threshold=0.1:ratio=3:attack=5:release=120:makeup=1.5,asplit=2[vo][sc];\
[0:a]volume=0.85[bg];[bg][sc]sidechaincompress=threshold=0.02:ratio=5:attack=15:release=350[duck];\
[duck][vo]amix=inputs=2:normalize=0:duration=first[m]" -map "[m]" -ar 48000 rec/mix.wav
I=$(ffmpeg -hide_banner -i rec/mix.wav -af ebur128 -f null - 2>&1 | grep -A1 "Integrated loudness" | grep "I:" | awk '{print $2}')
G=$(python3 -c "print(round(-14.5-($I)+0.0,2))")
echo "mix I=$I gain=$G"
ffmpeg -y -loglevel error -i rec/mix.wav -af "volume=${G}dB,alimiter=limit=0.7:attack=3:release=60:level=disabled" -ar 48000 rec/final.wav
ffmpeg -y -loglevel error -i rec/video.mp4 -i rec/final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart rec/earth-stops-spinning-16x9.mp4
ffmpeg -hide_banner -i rec/earth-stops-spinning-16x9.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -A12 "Summary" | grep -E "I:|LRA:|Peak:"
ffmpeg -hide_banner -i rec/earth-stops-spinning-16x9.mp4 -af silencedetect=noise=-45dB:d=2.5 -f null - 2>&1 | grep silence_ || true
ls -la rec/earth-stops-spinning-16x9.mp4; ffprobe -v error -show_entries format=duration -of csv=p=0 rec/earth-stops-spinning-16x9.mp4
