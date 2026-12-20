python3 - <<'P'
t=open('engine_top.js').read().replace("const END = 64.5;","const END = 84.0;").replace("const RIGS = ['SB', 'JA', 'FR', 'MY', 'GF', 'PW', 'SL', 'CH', 'LF', 'KD'];","const RIGS = ['MY', 'SH', 'KD'];")
b=open('engine_bot.js').read().replace("applyCam(t); hud(t); captions(t);","applyCam(t); hudState(t); captions(t);").replace("SHOTS[k][1](t - t0, t, t1 - t0);","lightning(t); SHOTS[k][1](t - t0, t, t1 - t0);")
open('ep.js','w').write(t+open('helpers.js').read()+open('story.js').read()+'\n'+b)
P
python3 page.py
