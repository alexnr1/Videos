from PIL import Image,ImageDraw,ImageFont,ImageFilter
import json
D='/home/user/Videos/videos/2027-01-01-train-guard/'
im=Image.open('cover0.png').convert('RGB'); d=ImageDraw.Draw(im)
def F(n):
    f=ImageFont.truetype('fonts/Fredoka-Bold.ttf',n); return f
for t,y,n,c in(('HE CHASED ME',1290,128,'white'),('FOR 15 YEARS',1430,140,'#ffd21f')):
    d.text((540,y+10),t,font=F(n),anchor='mm',fill='black',stroke_width=18,stroke_fill='black'); d.text((540,y),t,font=F(n),anchor='mm',fill=c,stroke_width=14,stroke_fill='#141414'); d.text((540,y),t,font=F(n),anchor='mm',fill=c)
im.save(D+'train-guard-cover.png'); im.resize((450,800)).save('cv.png')
S=[(.15,2.1,"Nope! Nope, nope, nope!"),(2.72,5.0,"This guy's been chasing me since 2012!"),(10.5,13.0,"Okay... okay. You got me, man."),(16.6,18.7,"Wait... is that my bag?"),(19.55,22.85,"You were just trying to give it back? For fifteen years?"),(23.95,25.8,"So... same time tomorrow?")]
t=lambda x,s:f"00:00:{int(x):02d}{s}{round(x%1*1000):03d}"
open(D+'train-guard-9x16.srt','w').write('\n'.join(f"{i+1}\n{t(a,',')} --> {t(b,',')}\n{x}\n" for i,(a,b,x) in enumerate(S)))
open(D+'train-guard-9x16.vtt','w').write('WEBVTT\n\n'+'\n'.join(f"{t(a,'.')} --> {t(b,'.')}\n{x}\n" for a,b,x in S))
