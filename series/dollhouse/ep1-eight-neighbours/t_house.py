from cast import *; import house as Hs; from house import *
def build(rooms=None):
    world('#0a1220', '#05070c', .35); P = cast(); O = {}; shell(); [O.update(f(P)) for f in ROOMS if rooms is None or f.__name__ in rooms or f.__name__ == 'cellar']; O['P'] = P; return O
def rest(O, t=2.):
    for k in ('care', 'boy', 'cook', 'dance', 'girl', 'shave', 'lady'):
        if k in O: O[k](t)
def full(): O = build(); O.update(outside()); rest(O); Snow().go(3); cam((0, -21, 6.6), (0, 1, 6.35), 52, focus=(0, .8, 6), f=.35)
FILL = {(0, 0): ('#ffb070', 30), (1, 0): ('#7a9ad8', 16), (0, 1): ('#ffd0a0', 42), (1, 1): ('#ffe0b8', 42), (0, 2): ('#ff9a60', 46), (1, 2): ('#ffd0a0', 46), (0, 3): ('#ffe8d0', 40), (1, 3): ('#ffb070', 38)}
def lights(O):   # a soft lamp in front of every open room, like a photographer's set
    for (c, r), (col, k) in FILL.items(): O[f'fill{c}{r}'] = area((rx(c) + W / 2, -1.1, rz(r) + 2.35), (rx(c) + W / 2, 1.3, rz(r) + .9), 1.3, k * 1.5, col)
    for k, v in O.items():
        if k.startswith('lamp') and hasattr(v, 'data') and v.type == 'LIGHT': v.data.energy *= 2.6
    bpy.context.scene.view_settings.exposure = .55
def view(rs, *c, spp=None, **k):
    global LAST
    O = build(rs); lights(O); rest(O); cam(*c, **k); return O
def full(): O = build(); O.update(outside()); O['moon'].data.energy *= 3.2; lights(O); rest(O); Snow().go(3); cam((0, -21, 6.6), (0, 1, 6.35), 52, focus=(0, .8, 6), f=.35)
def v_lady(): view(['ladyroom'], (1.6, -2.1, rz(3) + 1.25), (1.85, 1.3, rz(3) + .98), 44, focus=(2.0, 1.0, rz(3) + 1.1), f=.5)
def v_bath(): view(['bath'], (-1.5, -2.2, rz(3) + 1.3), (-1.45, 1.4, rz(3) + 1.12), 40, focus=(-1.3, 1.4, rz(3) + 1.3), f=.5)
def v_lounge(): view(['lounge'], (-1.7, -2.3, rz(2) + 1.2), (-1.7, 1.0, rz(2) + 1.05), 40, focus=(-1.7, 1.0, rz(2) + 1.3), f=.5)
def v_girl(): view(['girlroom'], (1.9, -2.0, rz(2) + 1.1), (1.75, 1.0, rz(2) + 1.0), 42, focus=(1.7, .9, rz(2) + 1.0), f=.5)
def v_cook(): view(['kitchen'], (1.6, -2.2, rz(1) + 1.25), (1.55, 1.4, rz(1) + 1.05), 40, focus=(1.3, 1.2, rz(1) + 1.2), f=.5)
def v_boy(): view(['hall'], (-1.75, -1.6, rz(1) + 1.05), (-1.75, .8, rz(1) + .95), 38, focus=(-1.75, .7, rz(1) + 1.1), f=.5)
def v_care(): view([], (-1.5, -2.2, 1.3), (-1.7, 1.2, 1.0), 40, focus=(-1.1, 1.0, 1.1), f=.5)
