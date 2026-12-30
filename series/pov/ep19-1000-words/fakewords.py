import json,os;from script import L
os.makedirs('assets/vo',exist_ok=True); W={}
for i,g,w,t in L:
    T=0;o=[]
    for x in t.split(): d=.1+.036*len(x);o.append([x,round(T,2),round(T+d,2)]);T+=d+(.2 if x[-1] in '.?!' else .1 if x[-1]==',' else .01)
    W[i]=o
json.dump(W,open('assets/vo/words.json','w'))
