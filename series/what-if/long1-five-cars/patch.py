"""Dave's clothes: no logos, a striped T-shirt with his name on the back, blue jeans. Run after export.py."""
import json, base64, io, numpy as np; from PIL import Image, ImageDraw, ImageFont
p = 'build/people.js'; t = open(p).read(); i = t.index('Object.assign(IMAGES, ') + 22; J = json.loads(t[i:t.rindex(');')]); k = [q for q in J if 'casualsuit06' in q][0]
I = Image.open(io.BytesIO(base64.b64decode(J[k].split(',')[1]))).convert('RGB').resize((1024, 1024), Image.LANCZOS); A = np.asarray(I).astype(np.float32) / 255; n = 1024; Y, X = np.mgrid[0:n, 0:n] / n; out = A.copy(); top = Y < .425; out[top] = np.array([.16, .62, .36])
for a in range(6): b = top & (abs(Y - (.20 + a * .04)) < .008); out[b] = np.array([.95, .95, .90])
j = ~top; g = A[j].mean(1); g = g / .33; out[j] = np.clip(np.array([.17, .30, .56]) * g[:, None], 0, 1); I = Image.fromarray((out * 255).astype(np.uint8)); d = ImageDraw.Draw(I); f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 52); d.text((546, 150), 'DAVE', font=f, fill=(250, 250, 240), anchor='mm')
b = io.BytesIO(); I.save(b, 'WEBP', quality=90); J[k] = 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode(); open(p, 'w').write(t[:i] + json.dumps(J) + ');\n'); print('ok', k)
