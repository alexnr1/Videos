"""cover.py: the ear-house frame plus two lines of title -> build/cover.png"""
import os, sys, glob; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); os.chdir(H)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
im = Image.open('build/f60/01172.png').convert('RGB').resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 65, 2))
f = ImageFont.truetype(glob.glob('../font/*.ttf')[0], 160)
try: f.set_variation_by_axes([700, 100])
except Exception:
    try: f.set_variation_by_axes([700])
    except Exception: pass
d = ImageDraw.Draw(im)
for t, y, c in (('OUR TOWN', 335, '#ffffff'), ('IS A DOG', 500, '#ffe34d')):
    d.text((540, y + 10), t, font=f, anchor='mm', fill='#000', stroke_width=30, stroke_fill='#000'); d.text((540, y), t, font=f, anchor='mm', fill=c, stroke_width=24, stroke_fill='#111')
im.save('build/cover.png')
