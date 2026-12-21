# rebuild the working folders after a fresh clone (vo/ and layers/ are not in git), then run build.sh.
# Not covered: the old reel portraits layers/p_*.png and layers/noise.png were lost with work/; new episodes draw theirs from characters/busts.py.
cd "$(dirname "$0")"; mkdir -p vo layers out; cp assets/vo/* vo/; rm -f layers/geo.json
python3 layers.py $(grep -o "^def bg_[A-Za-z]*" sets.py | cut -c5-)
python3 - <<'P'
for n in 'ABCD':
    s = open(f'layers/bg_corr{n}.html').read(); f = '<filter id="nvAll"><feColorMatrix type="matrix" values=".14 .24 .06 0 0  .34 .62 .14 0 .02  .14 .26 .06 0 0  0 0 0 1 0"/></filter>'
    open(f'layers/bg_corr{n}_nv.html', 'w').write(s.replace('</defs>', f + '</defs><g filter="url(#nvAll)">').replace('</svg>', '</g></svg>'))
P
(cd layers; ls *.html | sed 's/.html//') | xargs node ras.js
