cd /home/user/Videos/work/bmm
N=2852; Q=$((N/4))
for i in 0 1 2 3; do a=$((i*Q)); b=$(( i==3 ? N : (i+1)*Q )); node rec.js out/p$((i+1)).mp4 $a $b > out/log$((i+1)).txt 2>&1 & done
wait; tail -n1 out/log*.txt
