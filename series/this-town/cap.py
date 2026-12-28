"""One-word captions: rounded, lime, thick black edge, a little below the middle, popping in. draw(img, word, age 0..1)"""
import os; from PIL import Image, ImageDraw, ImageFont; F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'font/Fredoka-Bold.ttf')
def draw(im, w, k=1., y=.605):
    W, H = im.size; q = .72 + .28 * min(1, k) + .10 * max(0, 1 - abs(k - 1) * 2.5); n = int(H * .0555 * q); f = ImageFont.truetype(F, n)
    while f.getlength(w) > W * .84: n -= 2; f = ImageFont.truetype(F, n)
    d = ImageDraw.Draw(im); p = (W / 2, H * y); s = max(3, n // 8); d.text((p[0], p[1] + n * .05), w, font=f, anchor='mm', fill='#000000', stroke_width=s, stroke_fill='#000000'); d.text(p, w, font=f, anchor='mm', fill='#c9f23a', stroke_width=s, stroke_fill='#0b0d06'); d.text(p, w, font=f, anchor='mm', fill='#c9f23a'); return im
