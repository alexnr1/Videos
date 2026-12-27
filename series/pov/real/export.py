"""Realistic people for the drawn POV kit: takes a Human from ../../pov-3d/human3d.py (MakeHuman, CC0) and writes a small JS file that real3.js can skin, pose and ink.
usage: work/b3d/bin/python series/pov/real/export.py <episode dir>   (reads <episode>/people.py: PEOPLE = {name: dict(Human args, + tone / dark / size)})"""
import base64, io, json, os, runpy, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/../../pov-3d'); D = os.path.abspath(sys.argv[1]); os.makedirs(D + '/build', exist_ok=True)
import world3d as W3; W3.BUILD = os.path.join(HERE, '../../../work/mh/cache'); from human3d import *;
UNITS = {'blL': 'eye-left-closure', 'blR': 'eye-right-closure', 'wdL': 'eye-left-opened-up', 'wdR': 'eye-right-opened-up', 'inL': 'eyebrows-left-inner-up', 'inR': 'eyebrows-right-inner-up', 'dnL': 'eyebrows-left-down', 'dnR': 'eyebrows-right-down', 'open': 'mouth-open', 'smile': 'mouth-corner-puller', 'sad': 'mouth-depression', 'purse': 'mouth-pursing', 'cry': 'mouth-retraction', 'sneer': 'nose-left-elevation'}
b64 = lambda a, t: base64.b64encode(np.ascontiguousarray(np.asarray(a, t)).tobytes()).decode(); r3 = lambda v: np.stack([v[..., 0], v[..., 2], -v[..., 1]], -1)   # Blender (z up, faces -y) -> three (y up, faces +z)
def pic(im, n, alpha): im = im.convert('RGBA' if alpha else 'RGB'); im.thumbnail((n, n), Image.LANCZOS); f = io.BytesIO(); im.save(f, 'WEBP', quality=88, method=4); return 'data:image/webp;base64,' + base64.b64encode(f.getvalue()).decode()
IMGS, OUT = {}, {}
def tex_of(o): m = o.data.materials[0]; return [n.image for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image]
def person(name, a):
    tone, dark, haircol, size = a.pop('tone', None), a.pop('dark', None), a.pop('haircol', None), a.pop('size', 1024); reset((64, 64), 1); a['skin'] = glob.glob(f'{AS}/skins/young_caucasian_female/*.png')[0] if a.get('skin') == 'YF' else a.get('skin'); h = Human(**a); b = base(); parts = []
    for nm, o, v, nb, w, us in h.parts:
        me = o.data; F = [tuple(p.vertices) for p in me.polygons]; uv = np.zeros(2 * len(me.loops), np.float32); me.uv_layers['uv'].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2); li = np.array([i for p in me.polygons for i in p.vertices]); key = {}; ix, cs = [], []
        for i, (vi, q) in enumerate(zip(li, np.round(uv, 5))): k = (int(vi), float(q[0]), float(q[1])); ix.append(key.setdefault(k, len(key)))
        src = np.array([k[0] for k in key]); U = np.array([k[1:] for k in key], np.float32); T = []; c = 0
        for p in me.polygons: n = len(p.vertices); T += [(ix[c], ix[c + j], ix[c + j + 1]) for j in range(1, n - 1)]; c += n
        V = v[:, :3]; nbn = nb[:, :4]; wn = w[:, :4]; wn = wn / wn.sum(1, keepdims=True); wq = np.round(wn * 255); wq[np.arange(len(wq)), wq.argmax(1)] += 255 - wq.sum(1); im = tex_of(o); kind = 'body' if nm == 'body' else 'eye' if 'poly' in nm else 'hair' if a.get('hair') and nm == a['hair'] else 'brow' if 'eyebrow' in nm else 'lash' if 'lash' in nm else 'teeth' if 'teeth' in nm else 'tongue' if 'tongue' in nm else 'cloth'
        d = dict(kind=kind, name=nm, n=len(src), v=b64(r3(V)[src], 'f4'), uv=b64(U, 'f4'), src=b64(src, 'u2'), nv=len(V), i=b64(T, 'u2'), b=b64(nbn[src], 'u1'), w=b64(wq[src], 'u1'), m={})
        assert len(b.names) < 256 and len(src) < 65536
        if kind in ('body', 'brow', 'lash', 'teeth'):   # face shapes: only the points that move
            for q, un in UNITS.items():
                t = target('expression/units/caucasian/' + un); dl = np.zeros((len(b.V), 3)); dl[t[:, 0].astype(int)] = t[:, 1:]
                if kind == 'body': x = dl[us]
                else: p = {'brow': f'{AS}/eyebrows/{nm}/{nm}', 'lash': f'{AS}/eyelashes/{nm}/{nm}', 'teeth': f'{AS}/teeth/{nm}/{nm}'}[kind]; c_ = clo(p + '.mhclo'); x = (dl[c_['idx']] * c_['w'].astype(float)[..., None]).sum(1)[us]
                x = r3(np.stack([x[..., 0], -x[..., 2], x[..., 1]], -1) * .1)[src]; g = np.where(np.linalg.norm(x, axis=1) > 2e-5)[0]
                if len(g): d['m'][q] = [b64(g, 'u2'), b64(x[g], 'f4')]
        if im:
            fp = bpy.path.abspath(im[0].filepath); k = f'{os.path.basename(fp)}_{tone if kind == "body" else dark if kind == "cloth" else haircol if kind in ("hair", "brow") else ""}'; d['t'] = k
            if k not in IMGS:
                I = Image.open(fp); al = kind in ('hair', 'brow', 'lash', 'eye') or 'elegant' in nm or nm == 'male_casualsuit05'; A = np.asarray(I.convert('RGBA'), np.float32) / 255; c3 = A[..., :3]
                if kind == 'cloth' and dark and 'shoes' not in nm: g = c3.mean(2, keepdims=True); s = np.clip((c3.max(2, keepdims=True) - c3.min(2, keepdims=True)) * 2, 0, 1); keepw = np.clip((g - .55) / .15, 0, 1) * (1 - s); c3 = c3 * keepw + (g / max(.05, np.median(g)) * np.array(C(dark)[:3]) ** .4545) * (1 - keepw)
                if kind in ('hair', 'brow') and haircol: g = c3.mean(2, keepdims=True); m_ = g[A[..., 3] > .5].mean() if (A[..., 3] > .5).any() else .2; c3 = np.clip(.35 + .65 * g / m_, 0, 1.7) * np.array(C(haircol)[:3]) ** .4545
                if kind == 'body' and tone: c3 = c3 * np.array(C(tone)[:3]) ** .4545
                IMGS[k] = pic(Image.fromarray((np.clip(np.concatenate([c3, A[..., 3:]], -1), 0, 1) * 255).astype(np.uint8), 'RGBA'), size if kind in ('body', 'cloth', 'hair') else 512, al)
        parts.append(d)
    OUT[name] = dict(parts=parts, head=np.round(r3(h.head), 5).tolist(), tail=np.round(r3(h.tail), 5).tolist(), z0=float(h.z0), sex=a.get('sex', 'male'))
PEOPLE = runpy.run_path(D + '/people.py')['PEOPLE']
for n, a in PEOPLE.items(): person(n, dict(a)); print(n, sum(p['n'] for p in OUT[n]['parts']), 'points')
b = base(); js = 'const R3D = ' + json.dumps(dict(names=b.names, par=b.par, people=OUT), separators=(',', ':')) + ';\nObject.assign(IMAGES, ' + json.dumps({'r3_' + k: v for k, v in IMGS.items()}) + ');\n'; open(D + '/build/people.js', 'w').write(js); print(round(len(js) / 1e6, 1), 'MB')
