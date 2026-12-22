# sheet.py out.jpg frame1 frame2 ...   labelled contact sheet
import sys
from PIL import Image, ImageDraw
fs = sys.argv[2:]; n = len(fs); cols = 6 if n > 10 else min(n, 5); rows = -(-n // cols); W, H = (300, 533) if n > 10 else (360, 640)
if n and (lambda z: z[0] > z[1])(Image.open(fs[0]).size): cols = 4; rows = -(-n // cols); W, H = 500, 281
c = Image.new('RGB', (cols * W, rows * H)); dr = ImageDraw.Draw(c)
for i, f in enumerate(fs):
    x, y = i % cols * W, i // cols * H; c.paste(Image.open(f).convert('RGB').resize((W - 4, H - 4)), (x, y)); dr.text((x + 6, y + 6), f.rsplit('/', 1)[-1].rsplit('.', 1)[0], fill='#0f0')
c.save(sys.argv[1], quality=88)
