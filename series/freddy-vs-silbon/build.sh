python3 - <<'P'
t=open('engine_top.js').read().replace("const END = 64.5;","const END = 88.0;").replace("const RIGS = ['SB', 'JA', 'FR', 'MY', 'GF', 'PW', 'SL', 'CH', 'LF', 'KD'];","const RIGS = ['SB', 'FR', 'KD'];")
b=open('engine_bot.js').read().replace("applyCam(t); hud(t); captions(t);","applyCam(t); hudState(t); captions(t);")
open('ep.js','w').write(t+open('helpers.js').read()+open('story.js').read()+'\n'+b)
P
python3 page.py
