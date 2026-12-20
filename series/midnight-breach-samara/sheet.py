import sys, glob
from PIL import Image, ImageDraw
fs = sys.argv[2:]; n = len(fs); cols = min(n, 5); rows = (n + cols - 1) // cols
W, H = 324, 576; c = Image.new('RGB', (cols * W, rows * H), '#000'); dr = ImageDraw.Draw(c)
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGB').resize((W, H)); c.paste(im, ((i % cols) * W, (i // cols) * H)); dr.text(((i % cols) * W + 6, (i // cols) * H + 6), f.split('_')[-1][:-4], fill='#0f0')
c.save(sys.argv[1])
