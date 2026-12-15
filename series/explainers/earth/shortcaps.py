import json, re
T=json.load(open('timing.json')); W=json.load(open('words.json'))
st={l[0]:l[2] for l in T['LINES']}
segs=[(0,18.2,0),(64.25,84.2,18.2)]
ev=[]
for lid in ['h1','h2','h3','h4','x1','a1','a2','a3','a4']:
    ws=W[lid]; s0=max(0,ws[0][1]-0.08)
    for w,a,b in ws:
        A=st[lid]+a-s0; B=st[lid]+b-s0
        for x0,x1,off in segs:
            if x0<=A<x1: ev.append([A-x0+off,min(B,x1)-x0+off,w])
fix={'1670':'1,670 KM/H.','km':None,'an':None,'hour.':None}
out=[]
for a,b,w in ev:
    if w in fix:
        if fix[w] is None: out[-1][1]=b; continue
        w=fix[w]
    if w=='it' and a<3: w='at'
    out.append([a,b,w])
ch=[];cur=[]
for e in out:
    cur.append(e)
    if re.search(r'[.,?!]$',e[2]) or len(cur)==3 or 'KM/H' in e[2]: ch.append(cur); cur=[]
if cur: ch.append(cur)
ch2=[]
for c in ch:
    if ch2 and len(c)==1 and len(c[0][2])<=3 and c[0][0]-ch2[-1][-1][1]<0.3 and not re.search(r'[.,?!]$',ch2[-1][-1][2]): ch2[-1]+=c
    else: ch2.append(c)
ch=ch2
def ts(t): return f"{int(t//3600)}:{int(t%3600//60):02}:{t%60:05.2f}"
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Pop,Inter Display Black,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,9,5,5,50,50,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
L=[]
HL=re.compile(r"(1,670 KM/H|EAST|SOUND|SECOND|WORST|STOPS|STOPPED|OCEAN|DON'T)")
for k,c in enumerate(ch):
    a=c[0][0]; b=ch[k+1][0][0] if k+1<len(ch) and ch[k+1][0][0]-c[-1][1]<0.6 else c[-1][1]+0.25
    t=re.sub(r'[.,]$','',' '.join(e[2] for e in c).upper())
    t=HL.sub(lambda m:'{\\c&H33CFFF&}'+m.group(1)+'{\\c&HFFFFFF&}',t)
    L.append(f"Dialogue: 0,{ts(a)},{ts(b)},Pop,,0,0,0,,{{\\pos(540,1400)\\fscx70\\fscy70\\t(0,90,\\fscx108\\fscy108)\\t(90,160,\\fscx100\\fscy100)}}{t}")
open('short.ass','w').write(hdr+'\n'.join(L)+'\n'); print(len(L)); print('\n'.join(x.split('}',1)[1] for x in L))
