set -e
cd /home/user/Videos/work/blackhole
while read n a b d; do
  A=$(python3 -c "print($a/30)"); D=$(python3 -c "print(($b-$a)/30)")
  ffmpeg -nostdin -y -loglevel error -ss $A -t $D -i rec/final.wav -af "afade=t=in:d=0.12,afade=t=out:st=$(python3 -c "print(round($D-0.45,3))"):d=0.45" -ar 48000 vrec/p$n/cut.wav
  I=$(ffmpeg -nostdin -hide_banner -i vrec/p$n/cut.wav -af ebur128 -f null - 2>&1 | grep -A1 "Integrated loudness" | grep "I:" | awk '{print $2}')
  G=$(python3 -c "print(round(-14.5-($I),2))")
  ffmpeg -nostdin -y -loglevel error -i vrec/p$n/cut.wav -af "volume=${G}dB,alimiter=limit=0.89:attack=3:release=60:level=disabled" vrec/p$n/a.wav
  ffmpeg -nostdin -y -loglevel error -i vrec/p$n/video.mp4 -i vrec/p$n/a.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart vrec/black-hole-short-$n.mp4
  echo "part $n: cut I=$I gain=$G"; ffmpeg -nostdin -hide_banner -i vrec/black-hole-short-$n.mp4 -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):"
  ffmpeg -nostdin -hide_banner -i vrec/black-hole-short-$n.mp4 -af silencedetect=noise=-45dB:d=1.5 -f null - 2>&1 | grep silence_ || true
  ffprobe -v error -show_entries format=duration,size -of csv=p=0 vrec/black-hole-short-$n.mp4
done < vrec/ranges.txt
