# python3 make_zoom.py A B  -> zoom_A_B/zNNN_SS_{L,R}.png : левите/десните половини на ивиците (strips_*/pNNN_SS.png), x2, лек unsharp
import sys,glob,os
from PIL import Image, ImageFilter
a,b=int(sys.argv[1]),int(sys.argv[2])
d=f'zoom_{a}_{b}'; os.makedirs(d,exist_ok=True)
for n in range(a,b+1):
    for s in range(8):
        fs=glob.glob(f'strips_*/p{n}_{s:02d}.png')
        if not fs: continue
        im=Image.open(fs[0]).convert('RGB'); w,h=im.size; m=w//2
        for nm,box in (('L',(0,0,m+40,h)),('R',(m-40,0,w,h))):
            c=im.crop(box); c=c.resize((c.width*2,c.height*2),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5,60,2))
            c.save(f'{d}/z{n}_{s:02d}_{nm}.png',optimize=True)
