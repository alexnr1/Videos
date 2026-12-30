import sys; from PIL import Image, ImageDraw; o, c, *f = sys.argv[1:]; c = int(c); a = [Image.open(x).convert('RGB') for x in f]; w, h = a[0].size; im = Image.new('RGB', (w * c, h * -(-len(a) // c)))
for i, x in enumerate(a): im.paste(x, (i % c * w, i // c * h)); ImageDraw.Draw(im).text((i % c * w + 6, i // c * h + 6), f[i].split('/')[-1][:-4], fill='red')
im.save(o, quality=86)
