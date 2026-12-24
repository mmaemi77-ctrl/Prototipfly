# Вырезки из скриншотов Анастасии 24.12.2026: python3 foto.py <папка скриншотов>
# Нужен pip install opencv-python-headless (убрать значок «1/4» приложения с фона)
import sys,glob,os
import numpy as np, cv2
from PIL import Image,ImageFilter
u=sys.argv[1]; g=lambda n:Image.open(glob.glob(f'{u}/{n}*')[0]).convert('RGB')
o=os.path.join(os.path.dirname(os.path.abspath(__file__)),'img')
K=1179/923
def cut(n,x1,y1,x2,y2,holes=()):
    im=cv2.cvtColor(np.array(g(n)),cv2.COLOR_RGB2BGR)
    m=np.zeros(im.shape[:2],np.uint8)
    for a,b,c,d in holes: m[int(b*K):int(d*K),int(a*K):int(c*K)]=255
    if holes: im=cv2.inpaint(im,m,9,cv2.INPAINT_TELEA)
    im=Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB))
    return im.crop([round(v*K) for v in (x1,y1,x2,y2)])
H=[(806,421,894,489),(825,1524,894,1593)]
cut('19f329f0',0,393,923,1620,H).save(o+'/sviter.jpg',quality=93)
cut('7201b91f',0,436,923,1620,H).save(o+'/plate.jpg',quality=93)
cut('351f1d9f',0,262,923,1562).save(o+'/longsliv.jpg',quality=93)
cut('9747e1af',62,961,154,1053).save(o+'/kovriki.jpg',quality=95)
g('3af3370b').crop((110,433,243,566)).save(o+'/logo.png')
# крылья с аватарки, золотом на прозрачном
w=g('3af3370b').crop((140,472,214,534)).convert('L')
w=w.resize((w.width*10,w.height*10),Image.LANCZOS).filter(ImageFilter.GaussianBlur(5))
a=w.point(lambda v:max(0,min(255,int((140-v)*6))))
r=Image.new('RGBA',a.size,(176,137,76,255)); r.putalpha(a); r.crop(a.getbbox()).save(o+'/krylya.png')
