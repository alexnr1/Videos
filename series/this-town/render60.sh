#!/bin/bash
# render60.sh <shots of ep2-count>: every other frame first, then the rest. Finished frames are kept
cd /home/user/Videos/series/inside-3d
for S in 2 1; do for n in "$@"; do STEP=$S FPS=60 ../../work/b3d/bin/python render3d.py ../this-town/ep2-count run $n 2>&1 | grep -E "done|Error|error"; done; echo "pass $S finished $(date +%H:%M)"; done
