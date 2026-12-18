import sys, os
sys.path[:0] = ['/home/user/Videos/series/midnight-breach', '/home/user/Videos/series/midnight-breach/characters']
from lib import *; import lib, plains_cast as pc, kid, sets
os.chdir(os.path.dirname(os.path.abspath(__file__)))
DEFS = BASE_DEFS + lib.EXTRA + pc.DEFS + kid.DEFS
def save(d, name):
    open(f'layers/{name}.html', 'w').write('<!DOCTYPE html><html><body style="margin:0;background:transparent"><svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>' + DEFS + '</defs>' + ''.join(d.O) + '</svg></body></html>')
if 'bg' in sys.argv:
    for n, fn in (('bg_cane', sets.bg_cane), ('fg_cane', sets.fg_cane), ('bg_clear', sets.bg_clear), ('dawn', sets.dawn)):
        d = Doc(sum(map(ord, n))); fn(d); save(d, n)
    sys.exit()
JS = '''const $=id=>document.getElementById(id);function T(id,r=0,sx=1,sy=1,tx=0,ty=0){const e=$(id);if(!e)return;const px=+e.dataset.px||0,py=+e.dataset.py||0;e.setAttribute('transform',`translate(${tx} ${ty}) translate(${px} ${py}) rotate(${r}) scale(${sx} ${sy}) translate(${-px} ${-py})`);}
function ik(P,n,tx,ty,bend=1){const sh=n==='L'?[-74,-160]:[74,-160],L1=93,L2=86;const dx=tx-sh[0],dy=ty-sh[1];let D=Math.min(Math.hypot(dx,dy),L1+L2-1);const A=(L1*L1-L2*L2+D*D)/(2*D),h=Math.sqrt(Math.max(0,L1*L1-A*A));const ux=dx/Math.hypot(dx,dy),uy=dy/Math.hypot(dx,dy);const ex=sh[0]+A*ux-bend*h*uy,ey=sh[1]+A*uy+bend*h*ux;const d=x=>x*180/Math.PI;const r1=d(Math.atan2(ey-sh[1],ex-sh[0]))-d(Math.atan2(92,n==='L'?-14:14));const r2=d(Math.atan2(ty-ey,tx-ex))-d(Math.atan2(86,n==='L'?-4:4))-r1;T(P+'_arm'+n,r1);T(P+'_fore'+n,r2);}
function mouth(P,m){for(const k of ['mN','mO','mF','mS','mH','mW'])$(P+'_'+k).setAttribute('opacity',k===m?1:0);}'''
def frame(name, bg, body, pose, fg=False):
    d = Doc(5); a = d.a
    a(f'<image href="layers/{bg}.png" width="1080" height="1920"/>'); body(d)
    if fg: a('<image href="layers/fg_cane.png" width="1080" height="1920"/>')
    a('<image href="layers/grade.png" width="1080" height="1920"/>')
    open(f'{name}.html', 'w').write('<!DOCTYPE html><html><body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>' + DEFS + '</defs>' + ''.join(d.O) + '</svg><script>' + JS + pose + '</script></body></html>')
# 1 wide corridor: you, small, scared, looking back
frame('t1', 'bg_cane', lambda d: kid.kid(d, 540, 1500, 1.15), "mouth('KD','mO');T('KD_pup',0,1,1,14,-4);T('KD_bL',14);T('KD_bR',-14);ik('KD','L',-40,-60,1);ik('KD','R',60,-40,-1);T('KD_legL',8);T('KD_legR',-6);", True)
# 2 close-up: hand over mouth, eyes wide, sweat; something in the cane behind
frame('t2', 'bg_cane', lambda d: (pc.silbon(d, 880, 980, .5), kid.kid(d, 520, 1880, 3.4)),
      "mouth('KD','mW');T('KD_pup',0,1,1,10,0);T('KD_pupS0',0,.7,.7);T('KD_pupS1',0,.7,.7);T('KD_bL',18);T('KD_bR',-18);$('KD_sweat').setAttribute('opacity',1);ik('KD','L',-6,-240,1);T('KD_head',-4);")
# 3 the clearing: the nightmares around you
def crowd(d):
    pc.jason(d, 180, 1380, .42); pc.pennywise(d, 340, 1330, .38); pc.freddy(d, 860, 1360, .42); pc.ghostface(d, 980, 1400, .42)
    pc.chucky(d, 700, 1420, .32); pc.slender(d, 520, 1250, .36); pc.myers(d, 60, 1460, .46); pc.leatherface(d, 960, 1560, .5, flip=True)
    kid.kid(d, 540, 1600, 1.0)
frame('t3', 'bg_clear', crowd, "mouth('KD','mS');T('KD_bL',20);T('KD_bR',-20);ik('KD','L',-150,-330,-1);ik('KD','R',150,-330,1);")
