"""The eight neighbours."""
from puppet3d import *
def cast():
    P = {}
    P['lady'] = p = Puppet('#d8b09a', wool('#6a5a7a'), None, '#c8c4bc', 'bun', .93, 1, skirt=felt('#4a4858'), iris='#5a7a8a', shoes='#6a3a3a', nose=1.05, seed=1, cheeks='#c07868'); p.glasses('#3a2a20')
    P['boy'] = Puppet('#e0b498', wool('#a83a2c'), felt('#4a4a3c'), '#7a4a26', 'boy', .72, iris='#4a6a4a', shoes='#3a2418', nose=.8, seed=2)
    P['cook'] = p = Puppet('#c88a62', felt('#d8d2c4'), check('#3a4048', '#8a8e90', 4.), '#1c1614', 'short', 1.0, belly=1., wide=1.15, iris='#3a2418', nose=1.25, seed=3); p.tache('#1c1614', .085, .016, .012)
    turn([(0, 0), (.128, 0), (.135, .02), (.13, .10), (.13, .11), (.16, .15), (.175, .20), (.15, .245), (.08, .265), (0, .268)], felt('#e8e4d8'), (0, .02, .145), p.H, (-.12, 0, 0), (1.15, 1.12, 1))
    P['man'] = p = Puppet('#d6a888', felt('#2c3040'), felt('#2c3040'), '#2a1c14', 'slick', 1.04, iris='#4a5a6a', seed=4); p.tache('#2a1c14', .05, .007, .004); box((.05, .02, .2), felt('#e8e4dc'), (0, -.118, .33), p.T); [blob(.022, felt('#8a1c24'), (q * .024, -.125, .43), (1.2, .6, .9), p.T) for q in (-1, 1)]
    P['woman'] = p = Puppet('#e2b8a0', felt('#9a1f2a'), None, '#6a3216', 'bob', .98, skirt=felt('#9a1f2a'), iris='#4a7a5a', shoes='#1a1214', nose=.8, seed=5, bare=1); [blob(.012, clay('#ece4d0', .1, .2), (.075 * math.sin(a), -.06 * math.cos(a) - .012, .482 - .02 * math.cos(a)), par=p.T, seg=12) for a in np.linspace(-2, 2, 13)]
    P['girl'] = Puppet('#a8704c', wool('#c89a3a'), felt('#6a5a48'), '#1a1210', 'plaits', .78, skirt=check('#2a4a4a', '#4a7a72', 5.), iris='#3a2214', nose=.85, seed=6, cheeks='#a04a3a')
    P['shave'] = p = Puppet('#dcae92', felt('#d4d0c6'), stripe('#8a94a4', '#5a6478', 3.), '#1a1614', 'slick', 1.03, iris='#5a4a3a', nose=1.15, seed=7, bare=1, wide=1.05); foam = clay('#f0eee6', .4, .7); r = RG(2)
    for i in range(46): a = r.uniform(-1.3, 1.3); z = -.055 - .115 * r.random() * math.cos(a) - .02; x = .15 * math.sin(a); blob(r.uniform(.018, .028), foam, (x, p.surf_(min(.14, abs(x)), max(-.18, z)) if abs(a) < 1 else -.04, z), par=p.H, seg=12) if not (abs(x) < .055 and -.145 < z < -.09) else 0
    P['care'] = p = Puppet('#c8967a', stripe('#6a3a30', '#b8a890', 2.4, 10, .3), felt('#34465a'), '#9a948a', 'bald', 1.0, 1, belly=.7, wide=1.12, iris='#4a6a7a', nose=1.4, seed=8, cheeks='#b8604c'); p.beard('#a8a298'); bib = felt('#34465a'); box((.2, .03, .2), bib, (0, -.155, .2), p.T, (-.05, 0, 0)); [Pipe([(q * .085, -.15, .28), (q * .09, -.12, .42), (q * .09, 0, .482), (q * .08, .10, .36)], .014, bib, p.T, 8) for q in (-1, 1)]
    cap = felt('#4a4038'); blob(.19, cap, (0, .01, .12), (1.02, 1.05, .62), p.H, (.05, 0, 0)); blob(.12, cap, (0, -.145, .10), (1.1, .75, .16), p.H, (.25, 0, 0)); blob(.016, cap, (0, .01, .24), par=p.H)
    return P
