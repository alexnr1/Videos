cd /home/user/Videos/work/mysh
(cd opener && node rec.js ../out/o.mp4 0 276 && node rec.js audio ../out/sfx0.wav) > out/log_o.txt 2>&1 &
node rec.js out/p1.mp4 276 837 > out/log1.txt 2>&1 &
node rec.js out/p2.mp4 837 1398 > out/log2.txt 2>&1 &
node rec.js out/p3.mp4 1398 1959 > out/log3.txt 2>&1 &
node rec.js out/p4.mp4 1959 2520 > out/log4.txt 2>&1 &
wait; node rec.js audio out/sfx1.wav > out/log_a.txt 2>&1; tail -n1 out/log*.txt
