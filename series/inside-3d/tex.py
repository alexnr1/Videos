"""Tileable flesh texture, made once: R = soft colour noise, G = veins, B = height. ~5 s."""
import numpy as np, os, sys; from scipy.spatial import cKDTree
def fbm(n, beta, seed, lo=1, hi=1e9):
    r = np.random.default_rng(seed); f = np.fft.fftfreq(n) * n; k = np.hypot(*np.meshgrid(f, f)); k[0, 0] = 1; a = np.where((k >= lo) & (k <= hi), k ** (-beta / 2), 0); x = np.fft.ifft2(np.fft.fft2(r.standard_normal((n, n))) * a).real; return (x - x.mean()) / x.std()
def veins(n, cells, warp, w, seed):
    r = np.random.default_rng(seed); p = r.random((cells, 2)); P = np.concatenate([p + (i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]); g = np.stack(np.meshgrid(np.arange(n) / n, np.arange(n) / n), -1); g = g + warp * np.stack([fbm(n, 3.2, seed + 1, 2, 90), fbm(n, 3.2, seed + 2, 2, 90)], -1); d, _ = cKDTree(P).query(g.reshape(-1, 2) % 1, k=2, workers=4); e = (d[:, 1] - d[:, 0]).reshape(n, n); W = w * (1 + .55 * fbm(n, 3, seed + 3, 1, 12)).clip(.12, 2.4); return np.clip(1 - e / W, 0, 1) ** .7
def make(path, n=1024):
    a = np.clip(.5 + .2 * fbm(n, 2.6, 1, 2), 0, 1); v = np.maximum(veins(n, 9, .035, .010, 7), .6 * veins(n, 55, .016, .0045, 17)); v = np.maximum(v, .3 * veins(n, 260, .006, .0025, 27)); h = np.clip(.42 + .07 * fbm(n, 1.6, 5, 14) + .05 * fbm(n, 2.4, 6, 4, 40) + .3 * v, 0, 1)
    import bpy; im = bpy.data.images.new('flesh', n, n, alpha=False, float_buffer=False); im.colorspace_settings.name = 'Non-Color'; im.pixels.foreach_set(np.stack([a, v, h, np.ones_like(a)], -1).astype(np.float32).ravel()); im.filepath_raw = path; im.file_format = 'PNG'; im.save()
if __name__ == '__main__': make(sys.argv[1])
