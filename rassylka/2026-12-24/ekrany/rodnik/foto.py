# Фото из скриншотов: дом с чаном (убираем счётчик карусели), вечерний лес, логотип.
# python3 foto.py <пост с домом и чаном> <пост с лесом> <профиль>
import sys, numpy as np, cv2
from PIL import Image
k=1179/923; s=lambda v:int(round(v*k))
a=np.asarray(Image.open(sys.argv[1]).convert('RGB').crop((0,s(394),1179,s(1621)))).copy()
# счётчик «1/4» закрываем соседним куском неба с ветками
x0,y0,x1,y1=s(802),s(418-394),s(898),s(494-394)
dx,dy=-s(4),s(84)
src=a[y0+dy:y1+dy,x0+dx:x1+dx].copy()
mask=np.zeros(src.shape[:2],'uint8'); cv2.rectangle(mask,(4,4),(mask.shape[1]-5,mask.shape[0]-5),255,-1)
a=cv2.seamlessClone(src,a,mask,((x0+x1)//2,(y0+y1)//2),cv2.NORMAL_CLONE)
Image.fromarray(a).save('img/dom.jpg',quality=93)
Image.open(sys.argv[2]).convert('RGB').crop((0,s(394),1179,s(1500))).save('img/les.jpg',quality=90)
Image.open(sys.argv[3]).convert('RGB').crop((62,1272,214,1424)).save('img/logo.png')
