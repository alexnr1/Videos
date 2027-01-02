import sys,glob
from PIL import Image
d,n,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=sorted(glob.glob(d+'/0*.jpg')); I0=Image.open(fs[0]); h=w*I0.height//I0.width; r=(len(fs)+n-1)//n; W=Image.new('RGB',(n*(w+4),r*(h+4)))
for i,f in enumerate(fs): W.paste(Image.open(f).resize((w,h),Image.LANCZOS),((i%n)*(w+4),(i//n)*(h+4)))
W.save(d+'/sheet.jpg',quality=90)
