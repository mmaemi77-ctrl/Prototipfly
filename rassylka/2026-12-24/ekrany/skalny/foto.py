# Фото и логотип из скриншотов: надпись, счётчик и значок звука убраны. python3 foto.py <слайд 1/12> <профиль>
import sys, cv2, numpy as np
im=cv2.imread(sys.argv[1])[502:1972]
m=np.zeros(im.shape[:2],np.uint8)
z=im[430:665,140:1040]; g=z.min(2)
w=((g>120)&(z.max(2).astype(int)-g<45)).astype(np.uint8)*255
m[430:665,140:1040]=cv2.dilate(w,np.ones((9,9),np.uint8))
cv2.rectangle(m,(1022,36),(1142,124),255,-1); cv2.circle(m,(1098,1391),43,255,-1)
o=cv2.inpaint(im,m,7,cv2.INPAINT_TELEA).astype(float)
n=np.random.default_rng(3).normal(0,7,im.shape[:2])
o+=(cv2.GaussianBlur(n,(0,0),1)*2*(m>0))[...,None]
cv2.imwrite('img/dom.jpg',o.clip(0,255).astype(np.uint8),[1,93])
k=1179/923; s=lambda v:int(v*k)
cv2.imwrite('img/logo.png',cv2.imread(sys.argv[2])[s(268):s(467),s(39):s(238)])
