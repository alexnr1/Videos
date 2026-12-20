# Card portraits (320x320, head ~ (160,130)) for the 50+ monster reel. House style: bold near-black outlines,
# two-tone gradients, rim light. Each entry: key -> (NAME, threat 1-5, draw(a)).
OL = '#040406'
_G = {}
def g(c1, c2, vert=True):
    """gradient id for two colours (collected into DEFS)."""
    k = f'bg{len(_G)}'
    for kk, v in _G.items():
        if v == (c1, c2, vert): return kk
    _G[k] = (c1, c2, vert); return k
def defs():
    return ''.join(f'<linearGradient id="{k}" x1="0" y1="0" x2="{0 if v else 1}" y2="{1 if v else 0}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>' for k, (c1, c2, v) in _G.items())
def P(d, fill, sw=5, extra=''): return f'<path d="{d}" fill="{fill}" stroke="{OL}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'
def E(cx, cy, rx, ry, fill, sw=5, extra=''): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{OL}" stroke-width="{sw}" {extra}/>'
def glow(cx, cy, r, col, o=.9): return f'<circle cx="{cx}" cy="{cy}" r="{r * 2.2}" fill="{col}" opacity="{o * .35}" filter="url(#blur8)"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" opacity="{o}"/>'
def shoulders(col, w=1.0, y=232):
    return P(f'M{160 - 150 * w},330 C{160 - 140 * w},{y + 30} {160 - 80 * w},{y} 160,{y} C{160 + 80 * w},{y} {160 + 140 * w},{y + 30} {160 + 150 * w},330 Z', f'url(#{col})')
def neck(col, w=26, y0=180, y1=240): return P(f'M{160 - w},{y0} L{160 + w},{y0} L{160 + w + 4},{y1} L{160 - w - 4},{y1} Z', f'url(#{col})')
def head(col, rx=62, ry=74, cy=128, cx=160): return E(cx, cy, rx, ry, f'url(#{col})')
def eyes(y=124, dx=24, r=9, col='#050505', white=None, sw=0):
    s = ''
    for x in (160 - dx, 160 + dx):
        if white: s += E(x, y, r * 1.7, r * 1.25, white, 3)
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>'
    return s
def geyes(y, dx, r, col, o=.9): return glow(160 - dx, y, r, col, o) + glow(160 + dx, y, r, col, o)
def mouth(d, col='#1a0808', sw=4): return P(d, col, sw)
SKIN = 'skin'

def _samara(a):
    a(shoulders(g('#e8e8e0', '#8a8a86')))
    a(P('M86,120 C80,40 240,40 234,120 L250,300 L200,290 L186,200 L134,200 L120,290 L70,300 Z', f'url(#{g("#1a1c22", "#050507")})'))
    a(P('M134,96 C140,80 180,80 186,96 L186,200 L134,200 Z', f'url(#{g("#9aa4a8", "#5a6468")})', 3))
    a(P('M134,96 C150,92 162,110 158,200 L134,200 Z M186,96 C176,100 168,130 172,200 L186,200 Z', '#07080a', 0))
    a(E(165, 140, 9, 6, '#dfe8e6', 2) + '<circle cx="165" cy="140" r="3" fill="#000"/>')
def _annabelle(a):
    a(shoulders(g('#f0ece0', '#a09a88'))); a(P('M120,232 L160,262 L200,232', '#fff', 4))
    for x in (78, 242): a(P(f'M{x - 16},110 C{x - 20},170 {x + 6},230 {x},270 L{x + 14},270 C{x + 20},220 {x + 18},160 {x + 14},110 Z', f'url(#{g("#8a4a2a", "#3a1a0a")})', 4))
    a(head(g('#f4e4d4', '#c8a898'), 60, 70))
    a(P('M96,108 C90,40 230,40 224,108 C200,80 120,80 96,108 Z', f'url(#{g("#8a4a2a", "#3a1a0a")})'))
    a(eyes(126, 26, 8, '#1a1008', '#f8f8f0')); a('<circle cx="118" cy="156" r="11" fill="#e86a6a" opacity=".6"/><circle cx="202" cy="156" r="11" fill="#e86a6a" opacity=".6"/>')
    a(mouth('M144,170 Q160,184 176,170 Q160,176 144,170 Z', '#8a1a1a', 3)); a('<path d="M140,100 l-6,-10 M180,100 l6,-10" stroke="#1a1008" stroke-width="3"/>')
def _nun(a):
    a(shoulders(g('#2a2a30', '#050506'), 1.05))
    a(P('M70,320 C60,140 90,40 160,40 C230,40 260,140 250,320 Z', f'url(#{g("#2a2a30", "#050506")})'))
    a(P('M108,96 C112,64 208,64 212,96 L214,214 C190,236 130,236 106,214 Z', '#e8e8e4'))
    a(head(g('#c8ccc8', '#6a7270'), 46, 62, 146)); a(geyes(140, 18, 6, '#ffd040'))
    a('<path d="M138,138 q8,-10 16,0 M166,138 q8,-10 16,0" stroke="#000" stroke-width="5" fill="none"/>'); a(mouth('M146,178 L174,178 L168,188 L152,188 Z', '#1a1a1a'))
    a(P('M116,96 C130,84 190,84 204,96', 'none', 3))
def _billy(a):
    a(shoulders(g('#1a1a1e', '#050506'))); a(P('M120,236 L160,260 L200,236 L200,320 L120,320 Z', '#e8e4dc', 3))
    a(P('M136,248 L160,262 L136,276 Z M184,248 L160,262 L184,276 Z', '#b01010', 3))
    a(head(g('#f4f2ee', '#b8b4aa'), 56, 70)); a(P('M100,100 C96,50 224,50 220,100 C200,76 120,76 100,100 Z', '#0a0a0a'))
    a(eyes(122, 24, 12, '#050505', None)); a('<circle cx="136" cy="122" r="4" fill="#d01a1a"/><circle cx="184" cy="122" r="4" fill="#d01a1a"/>')
    for x, s in ((120, 1), (200, -1)): a(f'<path d="M{x},162 m-14,0 a14,14 0 1,0 28,0 a10,10 0 1,0 -20,0 a6,6 0 1,0 12,0" stroke="#d01a1a" stroke-width="4" fill="none"/>')
    a('<path d="M136,180 L136,198 M184,180 L184,198" stroke="#3a3a3a" stroke-width="3"/>'); a(mouth('M136,182 Q160,190 184,182', 'none', 4))
def _candyman(a):
    a(shoulders(g('#4a3424', '#140c06'), 1.1)); a(P('M40,300 C70,236 120,224 160,232 C200,224 250,236 280,300 L240,320 L200,260 L160,250 L120,260 L80,320 Z', f'url(#{g("#8a7a60", "#3a3020")})', 4))
    a(neck(g('#5a3a28', '#2a1a10'))); a(head(g('#6a4430', '#2a180e'), 56, 72))
    a(P('M104,96 C110,58 210,58 216,96 C200,84 120,84 104,96 Z', '#0a0606')); a(eyes(124, 22, 6, '#e8e0d0'))
    a(mouth('M144,174 Q160,180 176,174', 'none', 4)); a('<path d="M150,108 L146,150 L170,150" stroke="#2a180e" stroke-width="3" fill="none"/>')
    a(P('M262,300 L262,220 C262,190 300,180 300,210 C300,236 278,238 274,224', 'none', 9, 'stroke-linecap="round"') + '<path d="M262,300 L262,220 C262,190 300,180 300,210 C300,236 278,238 274,224" stroke="#c8ccd4" stroke-width="5" fill="none"/>')
    for x, y in ((100, 70), (226, 80), (210, 150), (90, 180)): a(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="5" fill="#e8b020" stroke="#000" stroke-width="2"/><path d="M{x - 2},{y - 5} l-4,-6 M{x + 2},{y - 5} l4,-6" stroke="#ddd" stroke-width="2"/>')
def _pinhead(a):
    a(shoulders(g('#2a2a2e', '#050506'))); a(P('M110,236 L160,250 L210,236 L206,320 L114,320 Z', f'url(#{g("#1a1a1e", "#000")})', 3))
    a(head(g('#dcd8d4', '#8a8680'), 58, 76))
    for y in range(70, 200, 22): a(f'<path d="M104,{y} Q160,{y + 6} 216,{y}" stroke="#5a5450" stroke-width="2" fill="none"/>')
    for x in range(118, 210, 22): a(f'<path d="M{x},56 L{x + (x - 160) * .1},200" stroke="#5a5450" stroke-width="2"/>')
    for y in range(70, 200, 22):
        for x in range(118, 210, 22): a(f'<circle cx="{x + (x - 160) * .1 * (y - 56) / 144}" cy="{y + 2}" r="3.5" fill="#a8acb4" stroke="#000" stroke-width="1"/>')
    a(eyes(126, 22, 7, '#050505')); a(mouth('M146,178 L174,178', 'none', 4))
def _art(a):
    a(shoulders(g('#e8e8e8', '#9a9a9a'))); a(P('M110,236 L160,256 L210,236 L210,320 L110,320 Z', '#0a0a0a', 3))
    for y in (262, 296): a(E(160, y, 12, 12, '#0a0a0a', 3))
    a(head(g('#f8f8f8', '#c0c0c0'), 56, 70)); a(P('M118,64 L202,64 L196,40 L124,40 Z', '#0a0a0a', 4) + P('M100,66 L220,66 L220,74 L100,74 Z', '#0a0a0a', 3))
    a(eyes(122, 22, 8, '#050505')); a('<path d="M124,112 l24,-6 M196,112 l-24,-6" stroke="#000" stroke-width="5"/>')
    a(P('M128,170 Q160,200 192,170 Q160,186 128,170 Z', '#050505', 3)); a('<circle cx="160" cy="146" r="7" fill="#0a0a0a"/>')
def _megan(a):
    a(shoulders(g('#c8ccd4', '#6a707c'))); a(P('M140,232 L160,248 L180,232 L176,256 L160,250 L144,256 Z', '#1a1a1e', 3))
    a(P('M88,120 C80,40 240,40 232,120 L236,206 L196,206 L196,130 L124,130 L124,206 L84,206 Z', f'url(#{g("#e8d8b0", "#9a8460")})'))
    a(head(g('#f4e4d4', '#c8aa96'), 52, 64, 134)); a(P('M104,110 C110,70 210,70 216,110 C190,92 130,92 104,110 Z', f'url(#{g("#e8d8b0", "#9a8460")})'))
    a(eyes(132, 22, 9, '#3a5a8a', '#fff')); a('<circle cx="140" cy="128" r="3" fill="#fff"/><circle cx="184" cy="128" r="3" fill="#fff"/>'); a(mouth('M150,172 Q160,176 170,172', 'none', 3))
def _grabber(a):
    a(shoulders(g('#2a2a2e', '#050506'))); a(neck(g('#2a2a2e', '#050506')))
    a(P('M96,80 L80,30 L120,66 Z M224,80 L240,30 L200,66 Z', '#e8e4dc'))
    a(head(g('#f0ece4', '#a8a49a'), 64, 76)); a(P('M100,150 L220,150', 'none', 4))
    a(eyes(118, 24, 10, '#050505')); a('<path d="M118,102 l24,10 M202,102 l-24,10" stroke="#000" stroke-width="6"/>')
    a(P('M110,166 Q160,214 210,166 Q160,180 110,166 Z', '#050505', 3)); a('<path d="M120,172 L200,172" stroke="#e8e4dc" stroke-width="5" stroke-dasharray="8 4"/>')
def _scp096(a):
    a(shoulders(g('#e0ddd8', '#8a8680'), .8)); a(neck(g('#e0ddd8', '#8a8680'), 18, 190, 250))
    a(P('M124,70 C120,20 200,20 196,70 L204,200 C190,232 130,232 116,200 Z', f'url(#{g("#f0ede8", "#a8a49e")})'))
    a(eyes(98, 18, 6, '#050505')); a(P('M136,130 C130,210 190,210 184,130 C170,120 150,120 136,130 Z', '#050505', 4))
    for x in (20, 300): a(P(f'M{x},330 C{x + (1 if x < 100 else -1) * 30},250 {x + (1 if x < 100 else -1) * 20},150 {x + (1 if x < 100 else -1) * 46},60', 'none', 14, 'stroke-linecap="round"') + f'<path d="M{x},330 C{x + (1 if x < 100 else -1) * 30},250 {x + (1 if x < 100 else -1) * 20},150 {x + (1 if x < 100 else -1) * 46},60" stroke="#d8d4ce" stroke-width="8" fill="none"/>')
def _scp173(a):
    a(P('M90,330 L104,220 C110,190 210,190 216,220 L230,330 Z', f'url(#{g("#b8b0a0", "#6a6458")})'))
    a(P('M110,200 C100,60 220,60 210,200 Z', f'url(#{g("#c8c0b0", "#7a7468")})'))
    a('<path d="M124,120 l20,-6 l4,14 l-20,6 Z M176,110 l22,4 l-2,14 l-22,-4 Z" fill="#2a8a3a"/><path d="M130,170 Q160,150 190,172" stroke="#c81a1a" stroke-width="10" fill="none"/>')
    a('<path d="M118,96 q40,-24 84,0" stroke="#c81a1a" stroke-width="7" fill="none"/>')
    for k in range(6): a(f'<path d="M{106 + k * 18},{230 + (k % 2) * 30} l10,14" stroke="#5a5448" stroke-width="2"/>')
def _rake(a):
    a(P('M40,330 C60,250 110,210 160,214 C210,210 260,250 280,330 Z', f'url(#{g("#b8b4ae", "#5a5652")})'))
    a(head(g('#c8c4be', '#6a6660'), 58, 66, 140)); a(geyes(134, 24, 12, '#0a0a0a')); a(eyes(134, 24, 14, '#050505'))
    a('<circle cx="140" cy="130" r="3" fill="#ccc"/><circle cx="188" cy="130" r="3" fill="#ccc"/>'); a(mouth('M140,182 Q160,188 180,182', 'none', 4))
    for x in (54, 236):
        for k in range(4): a(f'<path d="M{x + k * 10},300 L{x + k * 10 + (6 if x < 100 else -6)},210" stroke="#0a0a0a" stroke-width="6" stroke-linecap="round"/><path d="M{x + k * 10},300 L{x + k * 10 + (6 if x < 100 else -6)},210" stroke="#e8e4dc" stroke-width="3"/>')
def _wendigo(a):
    a(shoulders(g('#3a2a20', '#0a0604'), 1.05))
    for s in (-1, 1): a(f'<path d="M{160 + s * 40},80 C{160 + s * 70},40 {160 + s * 90},20 {160 + s * 120},10 M{160 + s * 80},48 L{160 + s * 110},50 M{160 + s * 96},30 L{160 + s * 100},0 M{160 + s * 62},60 L{160 + s * 70},20" stroke="#d8ccb4" stroke-width="9" stroke-linecap="round" fill="none"/>')
    a(P('M112,96 C108,50 212,50 208,96 L196,170 L176,230 L144,230 L124,170 Z', f'url(#{g("#ece4d4", "#9a8e78")})'))
    a(P('M126,110 L150,110 L148,134 L128,132 Z M170,110 L194,110 L192,132 L172,134 Z', '#050505', 3)); a(geyes(122, 22, 5, '#ff6a2a'))
    a('<path d="M150,186 L170,186 M146,204 L174,204" stroke="#3a2a1a" stroke-width="4"/><path d="M154,150 L160,170 L166,150" fill="#1a1008"/>')
def _llorona(a):
    a(shoulders(g('#f0f0ec', '#8a8c94'))); a(P('M76,320 C70,140 90,46 160,40 C230,46 250,140 244,320 Z', f'url(#{g("#f4f4f0", "#9a9ca4")})', 4, 'opacity=".95"'))
    a(P('M108,100 C110,64 210,64 212,100 L218,240 L190,200 L190,130 L130,130 L130,200 L102,240 Z', '#0a0a0e', 3))
    a(head(g('#d8dce0', '#7a828a'), 42, 58, 150)); a(eyes(142, 16, 7, '#050505'))
    a('<path d="M144,150 L140,200 M176,150 L180,204" stroke="#1a1a2a" stroke-width="3" opacity=".8"/>'); a(P('M146,186 Q160,178 174,186 Q160,198 146,186 Z', '#1a0808', 3))
def _mothman(a):
    for s in (-1, 1): a(P(f'M160,170 C{160 + s * 60},60 {160 + s * 150},40 {160 + s * 160},20 C{160 + s * 150},120 {160 + s * 156},200 {160 + s * 150},300 C{160 + s * 110},260 {160 + s * 90},270 {160 + s * 60},300 Z', f'url(#{g("#1a1a20", "#050506")})'))
    a(P('M110,330 C110,200 120,90 160,80 C200,90 210,200 210,330 Z', f'url(#{g("#22222a", "#050506")})')); a(geyes(126, 22, 14, '#ff1a1a'))
def _jersey(a):
    for s in (-1, 1): a(P(f'M160,190 C{160 + s * 70},120 {160 + s * 140},120 {160 + s * 156},60 C{160 + s * 150},150 {160 + s * 140},220 {160 + s * 110},280 Z', f'url(#{g("#3a2018", "#0a0404")})'))
    a(shoulders(g('#4a2a1e', '#140806'), .8)); for_ = None
    a(P('M126,90 C120,40 200,40 194,90 L200,200 C190,226 130,226 120,200 Z', f'url(#{g("#5a3424", "#1a0a06")})'))
    a('<path d="M130,64 C120,30 100,26 96,10 M190,64 C200,30 220,26 224,10" stroke="#d8ccb4" stroke-width="8" stroke-linecap="round" fill="none"/>'); a(geyes(110, 20, 7, '#ff3a1a'))
    a('<circle cx="148" cy="194" r="4" fill="#000"/><circle cx="172" cy="194" r="4" fill="#000"/>')
def _chupa(a):
    a(shoulders(g('#5a6a4a', '#141a10')))
    for k in range(7): a(P(f'M{110 + k * 16},{100 - abs(k - 3) * 6} L{118 + k * 16},{40 - abs(k - 3) * 10} L{126 + k * 16},{100 - abs(k - 3) * 6} Z', '#2a3a20', 3))
    a(P('M110,100 C110,70 210,70 210,100 L196,210 C180,240 140,240 124,210 Z', f'url(#{g("#6a7a56", "#1e2618")})')); a(geyes(130, 26, 12, '#ff1a1a'))
    a(P('M136,196 L184,196 L160,222 Z', '#140806', 3) + '<path d="M146,196 l4,12 M174,196 l-4,12" stroke="#fff" stroke-width="4"/>')
def _babayaga(a):
    a(shoulders(g('#3a2a3a', '#0a060a'))); a(P('M80,180 C70,60 250,60 240,180 L230,250 L190,220 L190,120 L130,120 L130,220 L90,250 Z', f'url(#{g("#7a2a2a", "#2a0a0a")})'))
    a(head(g('#c8b8a0', '#6a5a46'), 48, 62, 152)); a(eyes(140, 18, 6, '#e8e0a0', None))
    a(P('M156,144 C150,170 172,190 182,184 C172,178 168,160 166,144 Z', f'url(#{g("#c8b8a0", "#6a5a46")})', 3))
    a(P('M140,190 L180,190 L176,204 L144,204 Z', '#1a1a1a', 3) + '<path d="M148,190 L148,202 M158,190 L158,202 M168,190 L168,202" stroke="#9aa0a8" stroke-width="4"/>')
    a('<path d="M130,166 q-6,10 4,18 M190,166 q6,10 -4,18" stroke="#4a3a2a" stroke-width="3" fill="none"/>')
def _krampus(a):
    a(shoulders(g('#2a1a12', '#050302'), 1.1))
    for s in (-1, 1): a(P(f'M{160 + s * 40},80 C{160 + s * 80},20 {160 + s * 140},30 {160 + s * 140},90 C{160 + s * 120},60 {160 + s * 90},60 {160 + s * 64},96 Z', f'url(#{g("#c8b89a", "#4a3a2a")})', 4))
    a(P('M104,110 C100,60 220,60 216,110 L204,210 C184,240 136,240 116,210 Z', f'url(#{g("#3a2418", "#0a0604")})')); a(geyes(124, 24, 7, '#ffb020'))
    a(P('M136,180 L184,180 L178,196 L142,196 Z', '#1a0404', 3) + P('M154,190 C150,240 170,260 160,290 C176,260 172,230 166,190 Z', '#c81a2a', 3))
    a('<path d="M60,280 q30,-14 60,0 q30,14 60,0 q30,-14 60,0" stroke="#8a8a94" stroke-width="10" fill="none" stroke-dasharray="14 6"/>')
def _banshee(a):
    a(P('M60,330 C70,220 100,200 160,200 C220,200 250,220 260,330 Z', f'url(#{g("#c8d8e8", "#5a6a80")})', 4, 'opacity=".85"'))
    a(P('M70,160 C40,40 280,40 250,160 C270,220 240,260 230,200 C220,140 100,140 90,200 C80,260 50,220 70,160 Z', '#e8eef4', 4))
    a(head(g('#d8e4f0', '#7a8aa0'), 46, 62, 150)); a(geyes(140, 18, 6, '#9adcff'))
    a(E(160, 190, 13, 22, '#050510', 3))
def _teketeke(a):
    a(shoulders(g('#2a3a6a', '#0a1020'))); a(P('M104,236 L160,280 L216,236 L230,256 L160,300 L90,256 Z', '#e8e8ec', 3)); a('<path d="M150,286 L160,304 L170,286" fill="#c81a1a"/>')
    a(P('M86,130 C80,40 240,40 234,130 L244,280 L200,240 L196,140 L124,140 L120,240 L76,280 Z', '#0a0a0e'))
    a(head(g('#e0dcd8', '#8a8682'), 44, 58, 150)); a(eyes(144, 18, 6, '#050505', '#fff')); a(mouth('M148,184 Q160,192 172,184', 'none', 3))
    for x in (40, 280): a(f'<path d="M{x},330 L{x + (20 if x < 100 else -20)},250 M{x + (20 if x < 100 else -20)},250 l-8,-24 M{x + (20 if x < 100 else -20)},250 l8,-24" stroke="#e0dcd8" stroke-width="7" stroke-linecap="round"/>')
def _hanako(a):
    a(shoulders(g('#f0f0f0', '#a0a0a8'))); a('<path d="M120,236 L120,330 M200,236 L200,330" stroke="#c81a1a" stroke-width="14"/>')
    a(P('M94,150 C80,40 240,40 226,150 L230,200 L90,200 Z', '#0a0a0e')); a(head(g('#f0e4d8', '#a89480'), 50, 64, 146))
    a(P('M108,128 C104,70 216,70 212,128 L210,112 L110,112 Z', '#0a0a0e', 3)); a(eyes(146, 20, 7, '#050505', '#fff')); a(mouth('M152,184 L168,184', 'none', 3))
def _skinwalker(a):
    a(P('M40,330 C40,200 100,180 160,190 C220,180 280,200 280,330 Z', f'url(#{g("#6a5a48", "#14100a")})'))
    a(P('M100,140 C90,60 230,60 220,140 L210,250 L110,250 Z', f'url(#{g("#7a6a56", "#1a1410")})'))
    a(P('M126,40 L118,0 L140,30 Z M194,40 L202,0 L180,30 Z', '#5a4a3a', 3)); a(P('M122,80 C130,50 190,50 198,80 L186,170 L160,190 L134,170 Z', f'url(#{g("#e8dcc4", "#9a8a70")})'))
    a(P('M134,100 L152,104 L150,120 L134,118 Z M186,100 L168,104 L170,120 L186,118 Z', '#050505', 3)); a(geyes(110, 17, 4, '#fff8c0'))
def _dullahan(a):
    a(shoulders(g('#2a2e38', '#050608'), 1.05)); a(P('M110,232 L210,232 L200,200 L120,200 Z', f'url(#{g("#3a3e48", "#0a0a0e")})'))
    a(E(160, 198, 40, 10, '#1a0a0a', 4)); a('<ellipse cx="160" cy="180" rx="40" ry="30" fill="#7affb0" opacity=".25" filter="url(#blur8)"/>')
    a(head(g('#a8b8a8', '#4a584a'), 40, 50, 120, 250)); a(geyes(114, 0, 0.1, '#7affb0')); a(glow(236, 116, 5, '#7affb0') + glow(264, 116, 5, '#7affb0'))
    a('<path d="M236,142 Q250,154 264,142" stroke="#000" stroke-width="4" fill="none"/><path d="M220,160 C200,200 200,250 210,330" stroke="#0a0a0a" stroke-width="16" fill="none"/>')
def _reaper(a):
    a('<path d="M260,330 L230,20" stroke="#3a2a1a" stroke-width="10"/>' + P('M230,20 C180,0 100,20 60,80 C120,50 180,50 232,40 Z', f'url(#{g("#d8dce4", "#6a707a")})', 4))
    a(P('M50,330 C50,120 90,40 160,40 C230,40 270,120 270,330 Z', f'url(#{g("#1e1e24", "#030304")})'))
    a(P('M110,110 C110,70 210,70 210,110 L204,200 L116,200 Z', '#000', 0)); a(head(g('#d8d4c8', '#7a766a'), 40, 50, 140))
    a(E(144, 134, 11, 13, '#050505', 2) + E(176, 134, 11, 13, '#050505', 2)); a('<path d="M156,156 L160,148 L164,156 Z" fill="#050505"/><path d="M140,176 L180,176 M148,170 L148,182 M160,170 L160,182 M172,170 L172,182" stroke="#2a2a2a" stroke-width="3"/>')
def _horseman(a):
    a(shoulders(g('#2a1a2a', '#050305'), 1.05)); a(P('M120,232 L160,250 L200,232 L200,200 L120,200 Z', '#e8e4dc', 4))
    a('<path d="M120,200 Q160,210 200,200" stroke="#1a0a0a" stroke-width="6" fill="none"/>'); a('<path d="M250,330 L240,170" stroke="#2a1a2a" stroke-width="20"/>')
    a(E(236, 120, 50, 44, f'url(#{g("#ff9a2a", "#8a3a08")})')); a('<path d="M236,74 l4,-16" stroke="#2a3a10" stroke-width="7"/>')
    a(P('M212,108 l14,-10 l4,16 Z M246,104 l14,10 l-18,4 Z', '#ffe080', 2) + P('M206,134 L266,134 L258,148 L246,140 L236,150 L226,140 L214,148 Z', '#ffe080', 2))
    a('<ellipse cx="236" cy="124" rx="60" ry="54" fill="#ff8a1a" opacity=".2" filter="url(#blur8)"/>')
def _kappa(a):
    a(P('M50,330 C50,230 100,200 160,200 C220,200 270,230 270,330 Z', f'url(#{g("#5a7a3a", "#1a2a10")})')); a(P('M70,330 C80,250 120,226 160,226 C200,226 240,250 250,330', 'none', 4))
    a(head(g('#7a9a4a', '#2a3a14'), 60, 66, 130)); a(E(160, 70, 44, 14, '#9ad4ff', 4))
    a(eyes(118, 26, 9, '#050505', '#f0f0c0')); a(P('M136,150 L184,150 L160,186 Z', '#e8c030', 4))
    for k in range(5): a(f'<path d="M{104 + k * 28},74 l6,-20" stroke="#1a2a10" stroke-width="5"/>')
def _bigfoot(a):
    a(P('M30,330 C30,210 90,180 160,180 C230,180 290,210 290,330 Z', f'url(#{g("#6a4a2e", "#1a0e06")})'))
    a(head(g('#6a4a2e', '#1a0e06'), 70, 76, 120)); a(P('M118,100 C130,90 190,90 202,100 L196,170 C186,190 134,190 124,170 Z', f'url(#{g("#3a2a20", "#140c08")})', 3))
    a('<path d="M120,104 L200,104" stroke="#0a0604" stroke-width="10"/>'); a(eyes(120, 20, 6, '#e8d8a0')); a('<path d="M150,146 l-4,10 l28,0 l-4,-10" fill="#0a0604"/><path d="M144,172 L176,172" stroke="#0a0604" stroke-width="4"/>')
def _bek(a):
    a(shoulders(g('#3a3a44', '#0a0a10'))); a(P('M84,200 C70,60 250,60 236,200 L220,240 L100,240 Z', f'url(#{g("#4a4a56", "#14141a")})'))
    a(head(g('#e8dccc', '#9a8a78'), 48, 60, 150)); a(E(140, 144, 13, 11, '#000', 2) + E(180, 144, 13, 11, '#000', 2)); a('<circle cx="136" cy="140" r="2.5" fill="#888"/><circle cx="176" cy="140" r="2.5" fill="#888"/>')
    a(mouth('M150,186 L170,186', 'none', 3)); a(P('M96,120 C110,80 210,80 224,120', 'none', 4))
def _hatman(a):
    a(P('M40,330 C40,200 90,170 160,170 C230,170 280,200 280,330 Z', f'url(#{g("#14141a", "#000")})'))
    a(head(g('#0a0a0e', '#000'), 54, 64, 130)); a(P('M60,90 C100,74 220,74 260,90 C220,104 100,104 60,90 Z', '#0a0a0e') + P('M104,86 L112,24 C140,14 180,14 208,24 L216,86 Z', '#0a0a0e'))
    a('<path d="M106,70 L214,70" stroke="#2a2a32" stroke-width="10"/>'); a(geyes(134, 22, 3, '#ff3030', .6))
def _dracula(a):
    a(P('M30,330 C40,150 70,110 110,200 L160,250 L210,200 C250,110 280,150 290,330 Z', f'url(#{g("#14141a", "#000")})'))
    a(P('M50,330 C60,190 80,170 110,210 L160,250 L210,210 C240,170 260,190 270,330 Z', '#8a0a14', 3)); a(P('M130,232 L160,262 L190,232 L190,330 L130,330 Z', '#e8e4dc', 3))
    a(head(g('#e0dcd8', '#8a8680'), 52, 70)); a(P('M104,110 C100,50 220,50 216,110 C200,90 180,84 160,110 C140,84 120,90 104,110 Z', '#0a0a0e'))
    a(eyes(128, 22, 6, '#c81a1a')); a('<path d="M120,114 l24,8 M200,114 l-24,8" stroke="#000" stroke-width="5"/>'); a(mouth('M140,174 Q160,184 180,174', 'none', 4))
    a('<path d="M148,177 l3,12 l3,-11 M166,178 l3,11 l3,-12" fill="#fff" stroke="#000" stroke-width="1"/>')
def _frank(a):
    a(shoulders(g('#2a2a26', '#050505'), 1.15)); a(neck(g('#6a8a5a', '#2a3a22'), 34))
    for x in (110, 210): a(P(f'M{x - 14},206 L{x + 14},206 L{x + 14},220 L{x - 14},220 Z', '#8a8a94', 3))
    a(P('M96,60 L224,60 L220,190 C200,214 120,214 100,190 Z', f'url(#{g("#7a9a6a", "#2e3e26")})')); a(P('M92,40 L228,40 L226,80 L94,80 Z', '#0a0a0a'))
    a('<path d="M120,96 L200,96 M140,90 L140,102 M160,90 L160,102 M180,90 L180,102" stroke="#1a2414" stroke-width="3"/>'); a(eyes(124, 24, 6, '#0a0a0a')); a('<path d="M120,114 L200,114" stroke="#000" stroke-width="6"/>')
    a(mouth('M136,176 L184,176', 'none', 5))
def _mummy(a):
    a(shoulders(g('#c8b890', '#5a4a30'))); a(head(g('#d8c8a0', '#7a6a48'), 56, 72))
    for k in range(9): a(f'<path d="M{100 + (k % 2) * 6},{70 + k * 16} Q160,{60 + k * 16 + (k % 3) * 8} {220 - (k % 2) * 6},{74 + k * 16}" stroke="#7a6a48" stroke-width="3" fill="none"/>')
    for k in range(6): a(f'<path d="M{40 + k * 44},{250 + (k % 2) * 8} Q{60 + k * 44},{240} {84 + k * 44},{258}" stroke="#7a6a48" stroke-width="3" fill="none"/>')
    a(P('M124,112 L198,112 L196,136 L126,136 Z', '#0a0806', 3)); a(geyes(124, 20, 5, '#ffd040'))
def _werewolf(a):
    a(P('M30,330 C40,220 90,190 160,190 C230,190 280,220 290,330 Z', f'url(#{g("#6a6a72", "#1a1a1e")})'))
    for s in (-1, 1): a(P(f'M{160 + s * 30},70 L{160 + s * 64},10 L{160 + s * 74},84 Z', '#4a4a52'))
    a(P('M100,90 C110,50 210,50 220,90 L222,160 L196,170 L184,230 L136,230 L124,170 L98,160 Z', f'url(#{g("#7a7a84", "#2a2a30")})'))
    a(P('M134,150 C134,120 186,120 186,150 L180,228 L140,228 Z', f'url(#{g("#8a8a94", "#3a3a40")})', 4)); a(E(160, 160, 14, 9, '#0a0a0a', 2))
    a(geyes(112, 30, 7, '#ffd020')); a('<path d="M118,98 l28,12 M202,98 l-28,12" stroke="#000" stroke-width="5"/><path d="M146,206 l4,14 l4,-14 M166,206 l4,14 l4,-14" fill="#fff" stroke="#000" stroke-width="2"/>')
def _zombie(a):
    a(shoulders(g('#5a6a7a', '#1a2028'))); a('<path d="M80,280 l20,24 l10,-18 l14,22 M220,270 l-14,30 l-12,-16" stroke="#0a0e12" stroke-width="5" fill="none"/>')
    a(neck(g('#8a9a7a', '#3a4430'))); a(head(g('#9aa888', '#3e4a32'), 56, 70, 132, 156))
    a(P('M104,98 C110,60 200,56 214,96 L196,80 L180,92 L160,74 L140,92 L118,80 Z', '#1a1a14', 3)); a(eyes(128, 22, 9, '#d8dcc8', '#e8ecd8'))
    a(mouth('M136,178 L178,170 L174,186 L140,190 Z', '#1a0a08', 3)); a('<path d="M190,140 l16,10 l-6,12" stroke="#3a4430" stroke-width="3" fill="none"/>')
def _cartooncat(a):
    a(P('M50,330 C60,220 110,200 160,200 C210,200 260,220 270,330 Z', '#0a0a0a'))
    a(P('M90,80 L76,10 L130,56 Z M230,80 L244,10 L190,56 Z', '#0a0a0a')); a(E(160, 118, 84, 74, '#0a0a0a'))
    a(eyes(98, 34, 14, '#050505', '#fff')); a(P('M80,140 Q160,230 240,140 Q160,176 80,140 Z', '#fff', 4))
    for k in range(9): a(f'<path d="M{92 + k * 17},{146 + abs(k - 4) * -2 + 6} L{92 + k * 17},{176 - abs(k - 4) * 4}" stroke="#000" stroke-width="3"/>')
def _longhorse(a):
    a(P('M140,330 C140,250 150,170 156,80 L176,80 C180,170 186,250 190,330 Z', f'url(#{g("#3a3028", "#0a0806")})'))
    a(P('M120,90 C116,40 150,20 170,24 C200,28 214,50 208,80 L200,150 C196,170 180,172 176,150 L170,110 L140,110 Z', f'url(#{g("#e8dcc8", "#8a7a66")})'))
    a(E(150, 66, 9, 11, '#050505', 2) + E(186, 70, 9, 11, '#050505', 2)); a('<path d="M180,156 L196,156 M178,146 L198,146" stroke="#3a2a1a" stroke-width="3"/>')
    for x in (60, 260): a(f'<path d="M{x},330 L{x + (40 if x < 100 else -40)},230" stroke="#2a221c" stroke-width="12" stroke-linecap="round"/>')
def _bogeyman(a):
    a(P('M30,330 C40,160 100,110 160,110 C220,110 280,160 290,330 Z', '#050507'))
    a(head(g('#0c0c10', '#000'), 60, 70, 120)); a(geyes(116, 24, 7, '#e8f0ff', .9)); a('<path d="M128,160 Q160,176 192,160" stroke="#9aa0b0" stroke-width="3" fill="none" opacity=".6"/>')
    for x in (60, 260):
        for k in range(4): a(f'<path d="M{x},250 C{x + (k - 1.5) * 18},200 {x + (k - 1.5) * 30},160 {x + (k - 1.5) * 34},{120 + abs(k - 1.5) * 16}" stroke="#050507" stroke-width="7" fill="none" stroke-linecap="round"/>')
def _creeper(a):
    for s in (-1, 1): a(P(f'M160,200 C{160 + s * 80},140 {160 + s * 150},120 {160 + s * 160},70 C{160 + s * 140},170 {160 + s * 130},250 {160 + s * 100},310 Z', f'url(#{g("#2a2a24", "#050504")})'))
    a(shoulders(g('#3a3428', '#0a0806'), .9)); a(head(g('#6a6a4a', '#22221a'), 52, 64, 140))
    a(P('M70,96 C110,82 210,82 250,96 C210,110 110,110 70,96 Z', '#2a2418') + P('M112,94 L118,40 C140,32 180,32 202,40 L208,94 Z', '#2a2418'))
    a(eyes(138, 20, 6, '#e8c030')); a(P('M130,172 Q160,196 190,172 Q160,182 130,172 Z', '#0a0604', 3) + '<path d="M140,176 l4,8 l4,-7 l4,8 l4,-8 l4,8 l4,-8 l4,8 l4,-8" stroke="#e8e0c8" stroke-width="2" fill="none"/>')
def _babadook(a):
    a(P('M30,330 C40,190 90,160 160,160 C230,160 280,190 290,330 Z', '#0a0a0c'))
    a(P('M110,60 L114,0 L206,0 L210,60 Z', '#0a0a0c') + P('M80,64 L240,64 L240,76 L80,76 Z', '#0a0a0c'))
    a(head(g('#e8e8e8', '#9a9a9a'), 54, 64, 136)); a(eyes(122, 22, 11, '#050505')); a('<path d="M120,104 l26,8 M200,104 l-26,8" stroke="#000" stroke-width="5"/>')
    a(P('M114,166 Q160,214 206,166 Q160,180 114,166 Z', '#050505', 3)); a('<path d="M122,172 l6,12 l6,-11 l6,13 l6,-13 l6,13 l6,-13 l6,13 l6,-13 l6,13 l6,-12 l6,11 l6,-12" stroke="#e8e8e8" stroke-width="2.5" fill="none"/>')
    for x in (40, 280):
        for k in range(3): a(f'<path d="M{x},300 L{x + (k - 1) * 14 + (20 if x < 100 else -20)},220" stroke="#0a0a0c" stroke-width="6" stroke-linecap="round"/>')
def _kayako(a):
    a(shoulders(g('#e8e8e8', '#9a9aa0'))); a(P('M70,200 C60,40 260,40 250,200 L260,330 L210,300 L200,150 L120,150 L110,300 L60,330 Z', '#0a0a0e'))
    a(head(g('#d8dce0', '#8a9096'), 46, 60, 156)); a(P('M114,120 C120,100 170,96 210,124 L206,170 C190,150 150,150 120,170 Z', '#0a0a0e', 0))
    a(E(140, 150, 14, 14, '#f0f0f0', 3) + '<circle cx="140" cy="150" r="5" fill="#000"/>'); a(P('M146,192 Q160,200 174,192 Q160,214 146,192 Z', '#0a0808', 3))
def _ghostsailor(a):   # The Flying Dutchman's captain
    a(shoulders(g('#2a3a4a', '#060a10'))); a('<path d="M110,240 L110,330 M210,240 L210,330" stroke="#c8a040" stroke-width="5" stroke-dasharray="6 10"/>')
    a(head(g('#9ad8d0', '#2a6a6a'), 54, 68, 140, 160)); a(P('M74,90 C100,60 220,60 246,90 L230,100 C200,86 120,86 90,100 Z', '#1a1a20') + P('M110,86 L120,50 L200,50 L210,86 Z', '#1a1a20'))
    a(geyes(132, 22, 6, '#c8fff4')); a(P('M120,170 C130,230 190,230 200,170 Q160,190 120,170 Z', f'url(#{g("#5a8a84", "#1a3a3a")})', 3))
def _siren(a):
    a(P('M140,330 L146,150 L174,150 L180,330 Z', f'url(#{g("#7a6a5a", "#2a2018")})'))
    a('<path d="M160,150 L160,100" stroke="#3a3a3a" stroke-width="14"/>')
    for s in (-1, 1): a(P(f'M160,96 L{160 + s * 90},60 L{160 + s * 110},130 L160,104 Z', f'url(#{g("#8a8a90", "#3a3a40")})') + E(160 + s * 100, 95, 16, 38, '#1a1a1e', 4))
    a(glow(160, 230, 6, '#ff3a3a', .6))
def _slender_p(a):
    a(shoulders(g('#1a1a1e', '#000'), .9)); a(P('M136,232 L160,250 L184,232 L184,330 L136,330 Z', '#e8e8e8', 3)); a('<path d="M156,250 L164,250 L168,320 L152,320 Z" fill="#b01010"/>')
    a(head(g('#f0f0f0', '#a8a8a8'), 48, 70, 140))
    for s in (-1, 1):
        for k in range(3): a(f'<path d="M{160 + s * 60},{250 + k * 6} C{160 + s * (90 + k * 20)},{180 - k * 20} {160 + s * (110 + k * 26)},{120 - k * 30} {160 + s * (150 - k * 6)},{70 - k * 20}" stroke="#0a0a0c" stroke-width="7" fill="none"/>')
def _bloodymary(a):
    a(P('M30,30 L290,30 L290,330 L30,330 Z', f'url(#{g("#3a4a5a", "#0a1018")})', 8)); a(P('M46,46 L274,46 L274,314 L46,314 Z', f'url(#{g("#1a2028", "#05080a")})', 3))
    a(P('M90,330 C100,240 120,220 160,220 C200,220 220,240 230,330 Z', f'url(#{g("#e8e4dc", "#7a766e")})'))
    a(P('M96,150 C86,50 234,50 224,150 L230,260 L196,220 L196,140 L124,140 L124,220 L90,260 Z', '#0a0606'))
    a(head(g('#d8d0c8', '#7a7068'), 42, 56, 160)); a(eyes(154, 16, 7, '#0a0000')); a('<path d="M144,160 l-2,28 M176,160 l2,26" stroke="#8a0a0a" stroke-width="3"/>')
    a('<path d="M60,90 l200,140 M240,60 l-60,90" stroke="#e8f0f8" stroke-width="2" opacity=".5"/>')

ROSTER = {
    'SAM': ('SAMARA', 5, _samara), 'ANB': ('ANNABELLE', 4, _annabelle), 'NUN': ('THE NUN', 5, _nun), 'BIL': ('BILLY THE PUPPET', 3, _billy),
    'CDY': ('CANDYMAN', 4, _candyman), 'PIN': ('PINHEAD', 5, _pinhead), 'ART': ('ART THE CLOWN', 5, _art), 'M3G': ('M3GAN', 3, _megan),
    'GRB': ('THE GRABBER', 4, _grabber), 'S96': ('SCP-096', 5, _scp096), '173': ('SCP-173', 4, _scp173), 'RAK': ('THE RAKE', 4, _rake),
    'WEN': ('WENDIGO', 5, _wendigo), 'LLO': ('LA LLORONA', 4, _llorona), 'MOT': ('MOTHMAN', 3, _mothman), 'JDV': ('JERSEY DEVIL', 3, _jersey),
    'CHU': ('CHUPACABRA', 2, _chupa), 'BAB': ('BABA YAGA', 4, _babayaga), 'KRA': ('KRAMPUS', 5, _krampus), 'BAN': ('BANSHEE', 3, _banshee),
    'TEK': ('TEKE TEKE', 4, _teketeke), 'HAN': ('HANAKO-SAN', 3, _hanako), 'SKW': ('SKINWALKER', 5, _skinwalker), 'DUL': ('DULLAHAN', 4, _dullahan),
    'REA': ('GRIM REAPER', 5, _reaper), 'HHM': ('HEADLESS HORSEMAN', 4, _horseman), 'KAP': ('KAPPA', 2, _kappa), 'BIG': ('BIGFOOT', 2, _bigfoot),
    'BEK': ('BLACK-EYED KID', 3, _bek), 'HAT': ('THE HAT MAN', 4, _hatman), 'DRA': ('DRACULA', 5, _dracula), 'FRK': ('FRANKENSTEIN', 3, _frank),
    'MUM': ('THE MUMMY', 3, _mummy), 'WRW': ('WEREWOLF', 4, _werewolf), 'ZOM': ('ZOMBIE', 2, _zombie), 'CAT': ('CARTOON CAT', 4, _cartooncat),
    'LHO': ('LONG HORSE', 4, _longhorse), 'BOG': ('THE BOGEYMAN', 4, _bogeyman), 'CRP': ('THE CREEPER', 4, _creeper), 'BDK': ('THE BABADOOK', 4, _babadook),
    'KAY': ('KAYAKO', 4, _kayako), 'DUT': ('THE DUTCHMAN', 3, _ghostsailor), 'SIR': ('SIREN HEAD', 5, _siren), 'BMY': ('BLOODY MARY', 4, _bloodymary),
}
