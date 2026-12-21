# sheet.py out.jpg frame1 frame2 ...   labelled contact sheet
import sys
from PIL import Image, ImageDraw
fs = sys.argv[2:]; n = len(fs); cols = 6 if n > 10 else min(n, 5); rows = -(-n // cols); W, H = (300, 533) if n > 10 else (360, 640)
c = Image.new('RGB', (cols * W, rows * H)); dr = ImageDraw.Draw(c)
for i, f in enumerate(fs):
    x, y = i % cols * W, i // cols * H; c.paste(Image.open(f).convert('RGB').resize((W - 4, H - 4)), (x, y)); dr.text((x + 6, y + 6), f.rsplit('/', 1)[-1].rsplit('.', 1)[0], fill='#0f0')
c.save(sys.argv[1], quality=88)
