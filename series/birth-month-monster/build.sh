python3 timeline.py > /dev/null
python3 - <<'P'
t=open('engine_top.js').read()
t=t.replace("const END = 64.5;\n","")
K=", ".join(f"'K{i}'" for i in range(12))
t=t.replace("const RIGS = ['SB', 'JA', 'FR', 'MY', 'GF', 'PW', 'SL', 'CH', 'LF', 'KD'];","const RIGS = ['SL', 'FR', 'JA', 'PW', 'GF', 'KO', 'CH', 'SH', 'BM', 'LF', 'MY', 'SB', "+K+"];")
t=t.replace("const FOOT = { SB: 470, SL: 560, CH: 392, KD: 230 }","const FOOT = { SB: 470, SL: 560, CH: 392, SH: 760, KO: 404, BM: 400, KD: 230, "+", ".join(f"K{i}: 230" for i in range(12))+" }")
t=t.replace("CH: 500, LF: 500, KD: 310 };","CH: 500, LF: 500, SH: 1120, KO: 490, BM: 490, KD: 310, "+", ".join(f"K{i}: 310" for i in range(12))+" };")
b=open('engine_bot.js').read().replace("CAPY = 1420;","CAPY = 1640;").replace("applyCam(t); hud(t); captions(t);","applyCam(t); hudState(t); captions(t);")
assert 'hudState' in b and 'K11: 310' in t
open('ep.js','w').write(open('beats.js').read()+t+open('helpers.js').read()+open('story.js').read()+'\n'+b)
P
python3 page.py
