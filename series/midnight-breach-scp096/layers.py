import sys, os, json
sys.path[:0] = ['/home/user/Videos/series/midnight-breach', '/home/user/Videos/series/midnight-breach/characters']
from lib import *; import lib, kid, sets, scp096 as s9
os.chdir(os.path.dirname(os.path.abspath(__file__)))
_d = Doc(1); sets.defs(_d)
DEFS = BASE_DEFS + lib.EXTRA + kid.DEFS + s9.DEFS + ''.join(_d.O) + '<pattern id="hazard" width="40" height="40" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="40" height="40" fill="#141414"/><rect width="20" height="40" fill="#f2c21a"/></pattern>'
G = json.load(open('layers/geo.json')) if os.path.exists('layers/geo.json') else {}
for n in sys.argv[1:]:
    d = Doc(sum(map(ord, n))); getattr(sets, n)(d)
    open(f'layers/{n}.html', 'w').write('<!DOCTYPE html><html><body style="margin:0;background:transparent"><svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>' + DEFS + '</defs>' + ''.join(d.O) + '</svg></body></html>')
for k, v in sets.GEO.items():
    G.setdefault(k, {}); G[k].update(v)
json.dump(G, open('layers/geo.json', 'w'))
