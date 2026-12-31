# single frames (or 2-6 frames) that differ from both sides while the picture before and after is the same = something blinked
import sys,subprocess,numpy as np
f,fps=sys.argv[1],float(sys.argv[2]); a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-threads','2','-i',f,'-vf','scale=54:96,format=gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,96*54).astype(np.int16); n=len(a); o=[]
D=lambda i,j: np.abs(a[i]-a[j]).mean()
for w in range(1,6):
    for i in range(1,n-w):
        out=D(i-1,i); back=D(i+w-1,i+w); same=D(i-1,i+w)
        if min(out,back)>3 and same<.45*min(out,back): o.append((round(i/fps,2),w,round(out,1),round(same,1)))
d=np.array([D(i,i+1) for i in range(n-1)]); r=[(round((i+1)/fps,2),round(float(d[i]),1)) for i in range(5,n-6) if d[i]>4 and d[i]>4*(np.median(np.r_[d[i-5:i],d[i+1:i+6]])+.2)]
print(n,'dups',int((d<.02).sum())); print('BLINKS',o[:30]); print('JUMPS',r[:40])
