import json, re
T=json.load(open('timing.json')); W=json.load(open('words.json')); S=json.load(open('shorts.json'))
st={l[0]:(l[2],l[3]) for l in T['LINES']}
fix={'742':'7:42','p':'PM','.m.':None,'-knock.':None}
hdr=open('/home/user/Videos/work/earth/short.ass').read().split('[Events]')[0]+"[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
def ts(t): return f"{int(t//3600)}:{int(t%3600//60):02}:{t%60:05.2f}"
segs={}
for s in S:
    ls=s['lines']; x0=st[ls[0]][0]-0.15; x1=st[ls[-1]][1]+0.35; segs[s['n']]=(x0,x1)
    out=[]
    for lid in ls:
        ws=W[lid]; s0=max(0,ws[0][1]-0.08)
        for w,a,b in ws:
            A=st[lid][0]+a-s0-x0; B=st[lid][0]+b-s0-x0
            if w in fix:
                if fix[w] is None: out[-1][1]=B; continue
                w=fix[w]
            out.append([A,B,w.strip()])
        out[-1].append(1)
    ch=[];cur=[]
    for e in out:
        cur.append(e)
        if re.search(r'[.,?!]$',e[2]) or len(cur)==3 or len(e)>3: ch.append(cur); cur=[]
    if cur: ch.append(cur)
    ch2=[]
    for c in ch:
        if ch2 and len(c)==1 and len(c[0][2])<=4 and len(ch2[-1])<3 and c[0][0]-ch2[-1][-1][1]<0.3: ch2[-1]+=c
        else: ch2.append(c)
    ch=ch2
    HL=re.compile('('+s['hl']+')')
    L=[]
    for k,c in enumerate(ch):
        a=c[0][0]; b=ch[k+1][0][0] if k+1<len(ch) and ch[k+1][0][0]-c[-1][1]<0.6 else c[-1][1]+0.25
        t=re.sub(r'[.,]$','',' '.join(e[2] for e in c).upper()).replace('7:42 PM.','7:42 PM')
        t=HL.sub(lambda m:'{\\c&H33CFFF&}'+m.group(1)+'{\\c&HFFFFFF&}',t)
        L.append(f"Dialogue: 0,{ts(a)},{ts(b)},Pop,,0,0,0,,{{\\pos(540,1420)\\fscx70\\fscy70\\t(0,90,\\fscx108\\fscy108)\\t(90,160,\\fscx100\\fscy100)}}{t}")
    open(f"short{s['n']}.ass",'w').write(hdr+'\n'.join(L)+'\n')
    print(s['n'],round(x0,2),round(x1,2),round(x1-x0,1),len(L),' | '.join(x.split('}',1)[1] for x in L[:6]))
json.dump(segs,open('segs.json','w'))
