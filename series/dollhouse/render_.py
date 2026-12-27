import os, sys
def quiet(f):
    sys.stdout.flush(); o = os.dup(1); n = os.open(os.devnull, 1); os.dup2(n, 1)
    try: f()
    finally: sys.stdout.flush(); os.dup2(o, 1); os.close(n)
