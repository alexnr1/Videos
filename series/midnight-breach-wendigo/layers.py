import sys, os
sys.path[:0] = ['/home/user/Videos/series/midnight-breach', '/home/user/Videos/series/midnight-breach/characters']
from lib import *; import lib, plains_cast as pc, kid, sets, samara as sm, wendigo as wg
os.chdir(os.path.dirname(os.path.abspath(__file__)))
DEFS = BASE_DEFS + lib.EXTRA + pc.DEFS + kid.DEFS + sm.DEFS + wg.DEFS
for n in sys.argv[1:]:
    d = Doc(sum(map(ord, n))); getattr(sets, n)(d)
    open(f'layers/{n}.html', 'w').write('<!DOCTYPE html><html><body style="margin:0;background:transparent"><svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>' + DEFS + '</defs>' + ''.join(d.O) + '</svg></body></html>')
