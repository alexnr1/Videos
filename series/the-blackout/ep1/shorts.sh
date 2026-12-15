set -e
F=rec/the-blackout-ep1-16x9.mp4
for n in ${PARTS:-1 2 3}; do
 read X0 X1 < <(python3 -c "import json;s=json.load(open('segs.json'))['$n'];print(round(s[0],3),round(s[1],3))")
 D=$(python3 -c "print(round($X1-$X0,3))"); T=$(python3 -c "print(round($D+1.5,3))"); FO=$(python3 -c "print(round($D-0.3,3))")
 ffmpeg -y -loglevel error -loop 1 -i short${n}_bg.png -ss $X0 -t $D -i $F -filter_complex "\
[1:v]setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=1.5,scale=1080:608[sv];[1:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.1,afade=t=out:st=$FO:d=0.3,apad=pad_dur=1.5[aa];\
[0:v][sv]overlay=0:656:shortest=1,format=yuv420p,ass=short${n}.ass[ov]" -map "[ov]" -map "[aa]" -r 30 -c:v libx264 -crf 20 -preset medium -c:a pcm_s16le -t $T rec/s${n}_raw.mkv
 I=$(ffmpeg -hide_banner -nostats -i rec/s${n}_raw.mkv -af ebur128 -f null - 2>&1 | grep -E "^ *I:" | tail -1 | awk '{print $2}'); G=$(python3 -c "print(round(-14.6-($I),2))")
 ffmpeg -y -loglevel error -i rec/s${n}_raw.mkv -c:v copy -af "volume=${G}dB,alimiter=limit=0.7:level=false" -c:a aac -b:a 192k -movflags +faststart rec/the-blackout-ep1-part${n}-9x16.mp4
 echo "== part$n $D s"; ffmpeg -hide_banner -nostats -i rec/the-blackout-ep1-part${n}-9x16.mp4 -af silencedetect=n=-38dB:d=0.5,ebur128=peak=true -f null - 2>&1 | grep -E "silence_start|^ *I:|^ *Peak:"
done
