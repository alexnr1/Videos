cd /home/user/Videos/work/frsb
(cd opener && node rec.js ../out/o.mp4 0 276 && node rec.js audio ../out/sfx0.wav) > out/log_o.txt 2>&1 &
node rec.js out/p1.mp4 276 867 > out/log1.txt 2>&1 &
node rec.js out/p2.mp4 867 1458 > out/log2.txt 2>&1 &
node rec.js out/p3.mp4 1458 2049 > out/log3.txt 2>&1 &
node rec.js out/p4.mp4 2049 2640 > out/log4.txt 2>&1 &
wait; tail -n1 out/log*.txt
