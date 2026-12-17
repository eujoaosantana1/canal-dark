# Foto de perfil do canal "Na minha cidade" (PT): quadrados 800x800 tirados do motor com camera fechada.
# uso: python perfil.py [cand] -> ../marca/perfil_*.png e ../marca/perfil_teste_circulo.jpg
import os,sys
from capa import quadro,clareia
from pinta import *
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','marca');os.makedirs(O,exist_ok=True)
C_={'davi':('07',0.5,(540,1160,2.15)),'irmaos':('09',1.0,(515,1115,2.0)),'copo':('01',2.2,(516,1500,4.3))}
sel=sys.argv[1:] or list(C_)
fs=[]
for k in sel:
    n,t,cam=C_[k];im=quadro(n,t,cam);sq=im[420:1500,0:1080];p=os.path.join(O,f'perfil_{k}_800.png')
    cv2.imwrite(p,cv2.resize(sq,(800,800),interpolation=cv2.INTER_AREA));fs.append(p)
# teste: como aparece no circulo do YouTube (176, 88 e 40 px)
lin=[]
for p in fs:
    im=cv2.imread(p);row=np.full((190,420,3),245,np.uint8);x0=5
    for s in (176,88,40):
        r=cv2.resize(im,(s,s),interpolation=cv2.INTER_AREA);m=np.zeros((s,s),np.uint8);cv2.circle(m,(s//2,s//2),s//2,255,-1)
        reg=row[7:7+s,x0:x0+s];reg[m>0]=r[m>0];x0+=s+12
    lin.append(row)
cv2.imwrite(os.path.join(O,'perfil_teste_circulo.jpg'),np.vstack(lin));print('ok')
