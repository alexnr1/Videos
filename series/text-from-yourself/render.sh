cd /home/user/Videos/work/txt
N=5184; P=4; S=$(( (N + P - 1) / P ))
for i in $(seq 0 $((P-1))); do a=$((i*S)); b=$(( (i+1)*S < N ? (i+1)*S : N )); node rec.js out/p$i.mp4 $a $b > out/log$i.txt 2>&1 & done
node rec.js audio out/sfx1.wav > out/log_a.txt 2>&1
wait; tail -qn1 out/log*.txt
