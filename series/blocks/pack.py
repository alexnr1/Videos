"""Mob boxes, their pictures, face icons and the map for the page (build/runs.json)."""
from mobs import *
import base64, json
def pack(KS, B, H, OX, extra):
    G, IC = {}, {}
    for k in KS:
        m = Mob(k, 'x'); m.put(m.rest()); G[k] = {}
        for n in m.names:
            G[k][n] = {'j': [round(float(v), 4) for v in m.J[n]], 'b': []}
            for i, ob in enumerate(m.obj[n]):
                me = ob.data; v = np.array([me.vertices[l.vertex_index].co[:] for l in me.loops])
                if 'uv' not in me.uv_layers: G[k][n]['b'].append({'goo': round(4 * m.S, 4)}); continue
                u = np.array([d.uv[:] for d in me.uv_layers['uv'].data]); G[k][n]['b'].append({'v': np.round(v, 4).ravel().tolist(), 'u': np.round(u, 5).ravel().tolist(), 'p': base64.b64encode(open(f'build/mob_{k}x_{n}{i}.png', 'rb').read()).decode()})
        bx = spec(k)[0].get('head', spec(k)[0]['body'])[2]; f = bx[0][2]['front'][..., :3].copy()
        if k == 'pig': f[4:7, 2:6] = bx[1][2]['front'][..., :3]
        if k == 'chicken': f = np.pad(f, ((1, 1), (2, 2), (0, 0)), constant_values=0); f[:, :2] = f[:, -2:] = hx('#7fb8e8'); f[0] = f[-1] = hx('#7fb8e8'); f[3:5, 2:6] = hx('#e8a82a'); f[5:7, 3:5] = hx('#c8281e')
        if k == 'slime': f = np.pad(f, ((1, 1), (1, 1), (0, 0)), constant_values=0); f[[0, -1]] = hx('#86dc6c'); f[:, [0, -1]] = hx('#86dc6c')
        Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)).save('build/ic.png'); IC[k] = base64.b64encode(open('build/ic.png', 'rb').read()).decode()
    s = (B > 0) & (B != ID['leaf_dark']) & (B != ID['leaf_snow']); textures(); names = sorted(T_); TL = {n: [names.index(n) % 8 * 32 + 8, names.index(n) // 8 * 32 + 8] for n in ('tnt', 'leaf_dark', 'leaf_snow')}
    json.dump({'tiles': TL, 'icons': IC, 'mobs': G, 'H': H.tolist(), 'OX': OX, 'solid': base64.b64encode(np.packbits(s, axis=None).tobytes()).decode(), 'dim': list(B.shape), **extra}, open('build/runs.json', 'w'))
