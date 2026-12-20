import sys; sys.path[:0] = ['/home/user/Videos/series/midnight-breach', '/home/user/Videos/series/midnight-breach/characters']
from lib import BASE_DEFS, EXTRA
import busts
out = []
for k, (n, thr, fn) in busts.ROSTER.items():
    L = []; fn(L.append); out.append((k, ''.join(L)))
defs = f'<svg width="0" height="0" style="position:absolute"><defs>{BASE_DEFS}{EXTRA}{busts.defs()}</defs></svg>'
html = '<!DOCTYPE html><html><body style="margin:0;background:transparent">' + defs + ''.join(f'<svg id="b_{k}" width="320" height="320" viewBox="0 0 320 320" style="display:block"><g filter="url(#rimCoolR)">{s}</g></svg>' for k, s in out) + '</body></html>'
open('layers/busts.html', 'w').write(html); print(len(out), 'busts')
