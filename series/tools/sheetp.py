import sys, glob
from PIL import Image
pre, out = sys.argv[1], sys.argv[2]
fs = sorted(glob.glob(pre + '_*.png')); ims = [Image.open(f).resize((270, 480)) for f in fs]
cols = 5; rows = (len(ims) + cols - 1) // cols
o = Image.new('RGB', (270 * cols, 480 * rows), 'white')
for i, im in enumerate(ims): o.paste(im, ((i % cols) * 270, (i // cols) * 480))
o.save(out)
