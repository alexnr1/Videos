#!/bin/bash
# SPP=3 looks the same as 5 on this fur and takes half the time (about 7 hours in all on 4 cores)
# render60.sh: the whole video at 60 frames a second, two workers, every other frame first. Run it again to carry on where it stopped.
cd "$(dirname "$0")/../../inside-3d" || exit 1; EP=../this-town/ep5-dog; mapfile -t N < <(python3 -c "
import json; T=json.load(open('$EP/timing.json'))['shots']; print('\n'.join(n for n,_ in T))")
w() { for s in 2 1; do for ((i=$1; i<${#N[@]}; i+=2)); do SPP=3 STEP=$s FPS=60 OMP_NUM_THREADS=2 ../../work/b3d/bin/python render3d.py $EP run "${N[$i]}" 2>&1 | grep -vE "cycles"; done; done; }
w 0 & w 1 & wait; echo finished
