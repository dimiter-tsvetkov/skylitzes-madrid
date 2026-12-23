# python3 make_strips.py A B  -> strips_A_B/pN_00..07.png (8 ивици, застъпване ~45px, височина = H/8+45 закръглено)
import sys,os
from PIL import Image
a,b=int(sys.argv[1]),int(sys.argv[2]); d=f'strips_{a}_{b}'; os.makedirs(d,exist_ok=True)
for n in range(a,b+1):
    im=Image.open(f'out/page-{n}.jpg').convert('RGB'); W,H=im.size
    h=round(H/8+45); 
    for i in range(8):
        top=round(i*(H-h)/7); im.crop((0,top,W,top+h)).save(f'{d}/p{n}_{i:02d}.png')
