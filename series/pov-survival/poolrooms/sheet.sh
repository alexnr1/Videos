# usage: sheet.sh out.png t1 t2 ... (uses st/s_<t>.png), 6 per row
out=$1; shift; args=""; n=0; for t in "$@"; do args="$args -i st/s_$(printf %.2f $t).png"; n=$((n+1)); done
f=""; for i in $(seq 0 $((n-1))); do f="$f[$i]scale=270:480[a$i];"; done; for i in $(seq 0 $((n-1))); do f="$f[a$i]"; done
lay=$(python3 -c "print('|'.join(f'{(i%6)*270}_{(i//6)*480}' for i in range($n)))")
ffmpeg -loglevel error -y $args -filter_complex "${f}xstack=inputs=$n:layout=$lay" $out
