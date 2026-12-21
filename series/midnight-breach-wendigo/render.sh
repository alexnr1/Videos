cd "$(dirname "$0")"; mkdir -p out
node rec.js out/p1.mp4 0 675 > out/log1.txt 2>&1 &
node rec.js out/p2.mp4 675 1350 > out/log2.txt 2>&1 &
node rec.js out/p3.mp4 1350 2025 > out/log3.txt 2>&1 &
node rec.js out/p4.mp4 2025 2700 > out/log4.txt 2>&1 &
wait; tail -n1 out/log*.txt
printf "file 'p1.mp4'\nfile 'p2.mp4'\nfile 'p3.mp4'\nfile 'p4.mp4'\n" > out/list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i out/list.txt -i out/final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out/wendigo.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 out/wendigo.mp4
