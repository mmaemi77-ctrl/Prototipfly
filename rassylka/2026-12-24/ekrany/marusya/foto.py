# Фото из скриншотов: дом без надписей (небо над крышей: градиент по цветам этого же снимка), купель, логотип.
# python3 foto.py <пост с домом> <пост с купелью> <профиль>
import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
k=1179/923
s=lambda v:int(round(v*k))
im=Image.open(sys.argv[1]).convert('RGB').crop((0,s(393),1179,s(1424)))
a=np.asarray(im).astype(float); h,w,_=a.shape
top=s(792-393)+70                                     # до этой строки небо с надписями
L=np.array([np.median(a[max(0,y-14):y+15,4:s(80)],axis=(0,1)) for y in range(top+10)])
R=np.array([np.median(a[max(0,y-14):y+15,w-s(60):w-4],axis=(0,1)) for y in range(top+10)])
ker=np.ones(61)/61
sm=lambda m:np.stack([np.convolve(np.pad(m[:,c],30,'edge'),ker,'valid') for c in range(3)],1)
L,R=sm(L),sm(R); t=np.linspace(0,1,w)[None,:,None]
sky=L[:,None]*(1-t)+R[:,None]*t
rng=np.random.default_rng(4); sky+=rng.normal(0,1.6,sky.shape[:2])[...,None]
m=Image.new('L',(w,top+10),0); d=ImageDraw.Draw(m)
d.rectangle((0,0,w,s(783-393)),fill=255)             # выше конька крыши
d.rectangle((s(425),0,s(505),s(794-393)),fill=255)   # сердечко
m=np.asarray(m.filter(ImageFilter.GaussianBlur(2)))/255
# плавный переход неба вниз, крышу не трогаем
y0=s(783-393); ramp=np.clip(1-(np.arange(top+10)-y0)/65,0,1)[:,None]*np.ones((1,w))
roof=Image.new('L',(w,top+10),0); ImageDraw.Draw(roof).polygon([(385,h),(385,578),(745,496),(765,500),(965,745),(965,h)],fill=255)
roof=np.asarray(roof.filter(ImageFilter.GaussianBlur(3)))/255
m=np.maximum(m,ramp*(1-roof))[...,None]
# снег на верхнем небе, как на нижней части снимка
sn=Image.new('L',(w,top+10),0); d=ImageDraw.Draw(sn)
for _ in range(170):
    x,y,r=rng.uniform(0,w),rng.uniform(0,y0+20),rng.choice([.9,1.2,1.6,2.4,4],p=[.4,.3,.18,.09,.03])
    d.ellipse((x-r,y-r,x+r,y+r),fill=int(rng.uniform(70,170)))
sn=np.asarray(sn.filter(ImageFilter.GaussianBlur(1.1)))[...,None]/255
sky=sky*(1-sn)+np.array([205,212,232])*sn
a[:top+10]=a[:top+10]*(1-m)+sky*m
Image.fromarray(a.clip(0,255).astype('uint8')).save('img/dom.jpg',quality=93)
Image.open(sys.argv[2]).convert('RGB').crop((0,s(447),1179,s(1150))).save('img/kupel.jpg',quality=92)
Image.open(sys.argv[3]).convert('RGB').crop((s(39),s(291),s(238),s(490))).save('img/logo.png')
