# Capas do episódio #07 (mesmo padrão do 03 - Medo): quadro do vídeo + título grande.
# v2 (pensada para o clique): assunto grande no meio (câmera própria), título entre y=300 e 620
# (sobrevive ao corte 3:4 da grade do TikTok/Instagram e não fica sob a interface do Shorts), quadro clareado.
# uso: python capa.py -> ../capa_A_oficina.jpg, capa_B_bicicleta.jpg, capa_C_balanca.jpg, comparacao_capas.jpg
import os
from pinta import *
import pinta as pm
pm.legenda=lambda x,T:None
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
def quadro(n,t_,cam=None):
    for c in monta():
        if c.nome[:2]==n:
            for t,cm in simcena(c):
                if t>=t_:return pm.pinta(c,t,list(cam) if cam else cm).copy()
def clareia(im,ganho,gama):
    f=np.clip((im.astype(np.float32)/255)**gama*ganho,0,1);return (f*255).astype(np.uint8)
def faz(n,t_,linhas,out,cam=None,ganho=1.,gama=1.,y0=430,topo=(.12,.04,.2),forca=.8,brilho=None):
    im=quadro(n,t_,cam)
    if ganho!=1 or gama!=1:im=clareia(im,ganho,gama)
    if brilho:
        bx,by,br=brilho;yy,xx=np.mgrid[0:H,0:W];m=np.exp(-((xx-bx)**2+(yy-by)**2)/(2*br*br))[...,None]
        im=np.clip(im+m*np.array([60,150,255])*.55,0,255).astype(np.uint8)
    b=np.dstack([im,np.full((H,W,1),255,np.uint8)]).copy(order='C');s=C.ImageSurface(C.FORMAT_RGB24,W,H,memoryview(b.reshape(-1)),W*4);x=C.Context(s)
    g=C.LinearGradient(0,0,0,820);g.add_color_stop_rgba(0,*topo,forca);g.add_color_stop_rgba(.6,*topo,forca*.7);g.add_color_stop_rgba(1,*topo,0);x.set_source(g);x.rectangle(0,0,W,820);x.fill();y=y0
    for tx,fs,co in linhas:
        x.select_font_face('Poppins',0,1);x.set_font_size(fs);e=x.text_extents(tx);k=min(1,980/e[2]);x.save();x.translate(540,y);x.scale(k,k);x.rotate(-.02);x.set_line_join(1)
        x.move_to(-e[2]/2-e[0],0);x.text_path(tx);x.set_source_rgb(.1,.04,.16);x.set_line_width(32);x.stroke_preserve();x.set_source_rgb(*hexc(co));x.fill();x.restore();y+=fs*1.06
    s.flush();p=os.path.join(O,out);cv2.imwrite(p,b[:,:,:3],[1,93]);return p
if __name__=="__main__":
  import sys
  A=faz('10',4.7,[('CONSERTA TUDO',130,'#FFFFFF'),('MENOS ISSO',150,'#FFD23F')],'capa_A_oficina.jpg',cam=(560,1020,1.12))
  B=faz('07',4.6,[('QUEM QUEBROU',135,'#FFFFFF'),('A MINHA BICICLETA?',100,'#FFD23F')],'capa_B_bicicleta.jpg',cam=(560,1080,1.15))
  Cc=faz('02',5.6,[('CAIU',170,'#FFFFFF'),('SOZINHA?',150,'#FFD23F')],'capa_C_balanca.jpg',cam=(560,1060,1.15))
  a=[cv2.resize(cv2.imread(f),(450,800)) for f in (A,B,Cc)];cv2.imwrite(os.path.join(O,'comparacao_capas.jpg'),np.hstack(a),[1,92]);print('ok')
