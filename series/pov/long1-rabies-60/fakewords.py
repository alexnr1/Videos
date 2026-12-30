# rough word times so scenes can be drawn before the voice is ready
import json,os;from script import L
W=json.load(open('assets/vo/words.json')) if os.path.exists('assets/vo/words.json') else {}
for i,g,t,*_ in L:
    T=0;o=[]
    for w in t.split(): d=.12+.055*len(w);o.append([w,round(T,2),round(T+d,2)]);T+=d+(.35 if w[-1] in '.?' else .15 if w[-1]==',' else 0)
    W.setdefault(i,o)
json.dump(W,open('assets/vo/words.json','w'))
