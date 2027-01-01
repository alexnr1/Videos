import cv2,numpy as np,json,subprocess as sp
from PIL import Image,ImageDraw,ImageFont
def rd(i):
    c=cv2.VideoCapture(f'clip{i}.mov'); o=[]
    while True:
        k,f=c.read()
        if not k: break
        o.append(cv2.resize(f,(720,1280),interpolation=cv2.INTER_CUBIC) if f.shape[0]!=1280 else f)
    return o
C=[rd(i) for i in(1,2,3)]; print([len(c) for c in C]); L=8
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); gx,gy=np.meshgrid(np.arange(720,dtype=np.float32),np.arange(1280,dtype=np.float32))
def morph(a,b,t):
    A,B=cv2.cvtColor(a,6),cv2.cvtColor(b,6); f=dis.calc(A,B,None); r=dis.calc(B,A,None)
    wa=cv2.remap(a,gx-f[...,0]*t,gy-f[...,1]*t,1,borderMode=1); wb=cv2.remap(b,gx-r[...,0]*(1-t),gy-r[...,1]*(1-t),1,borderMode=1)
    return cv2.addWeighted(wa,1-t,wb,t,0)
def gain(c,t,g): return np.clip(c.astype(np.float32)*(1+g*max(0,1-t/48)),0,255).astype(np.uint8)
out=C[0][:236-L]
for j,g in((1,.031),(2,.017)):
    P=C[j-1]; Q=C[j]
    for i in range(L): out.append(morph(P[236-L+i],gain(Q[6+i],i,g),(i+1)/(L+1)))
    e=236-L if j==1 else len(Q); out+= [gain(Q[i],i-6,g) for i in range(6+L,e)]
print(len(out)); W=json.load(open('words.json'))
font='fonts/Fredoka-Bold.ttf'
def F(n):
    f=ImageFont.truetype(font,n)
    try: ax=f.get_variation_axes(); f.set_variation_by_axes([700 if b'eight' in a['name'] else a['default'] for a in ax])
    except OSError: pass
    return f
cache={}
def word(w,n):
    if (w,n) not in cache:
        im=Image.new('RGBA',(1080,220)); d=ImageDraw.Draw(im); f=F(n); d.text((540,116),w,font=f,anchor='mm',fill=(0,0,0,150),stroke_width=10,stroke_fill=(0,0,0,150)); d.text((540,108),w,font=f,anchor='mm',fill='white',stroke_width=8,stroke_fill=(18,18,18,255)); d.text((540,108),w,font=f,anchor='mm',fill='white')
        cache[w,n]=np.asarray(im)
    return cache[w,n]
p=sp.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i - -i mix.wav -map 0 -map 1:a -vf format=yuv420p -c:v libx264 -preset medium -crf 17 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -ar 48000 -movflags +faststart out.mp4',shell=True,stdin=sp.PIPE)
Y=1230
for i,f in enumerate(out):
    f=cv2.resize(f,(1080,1920),interpolation=cv2.INTER_LANCZOS4); f=cv2.addWeighted(f,1.35,cv2.GaussianBlur(f,(0,0),1.6),-.35,0); t=i/24
    if i==0: cv2.imwrite('cover0.png',f)
    for a,b,w in W:
        if a<=t+1e-3<b:
            g=word(w,[92,106,102][min(2,int((t-a)*24))]); al=g[...,3:]/255.; z=f[Y-108:Y+112]; z[:]=(z*(1-al)+g[...,2::-1]*al).astype(np.uint8); break
    p.stdin.write(f.tobytes())
p.stdin.close(); p.wait()
