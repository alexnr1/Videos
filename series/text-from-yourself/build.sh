python3 - <<'P'
t=open('engine_top.js').read().replace("const END = 64.5;","const END = 172.79;").replace("const RIGS = ['SB', 'JA', 'FR', 'MY', 'GF', 'PW', 'SL', 'CH', 'LF', 'KD'];","const RIGS = ['KD', 'HM'];").replace("const FOOT = { SB: 470,","const FOOT = { HM: 470, SB: 470,").replace("HEAD = { SB: 560,","HEAD = { HM: 545, SB: 560,")
b=open('engine_bot.js').read().replace("applyCam(t); hud(t); captions(t);","applyCam(t); hudState(t); captions(t);").replace("resetAll(); CAPY = 1420;","resetAll(); HUDOFF = false; CAPY = 1420;")
assert 'hudState' in b and 'HUDOFF' in b and '172.79' in t and "'HM'" in t
open('ep.js','w').write(t+open('helpers.js').read()+open('story.js').read()+'\n'+b)
P
python3 page.py
