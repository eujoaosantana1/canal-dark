# Imagem de Story (1080x1920) no mesmo estilo das capas.
# uso (dentro de "NN - Nome/codigo"): python ../../story.py <cena> <t> <cx,cy,zoom> <saida.png> "LINHA 1" "LINHA 2" "LINHA 3"   (a 2a linha sai amarela)
import os,sys;sys.path.insert(0,os.getcwd())
from capa import *
def linha(x,tx,y,fs,co,lar=900,borda=28,rot=-.02):
    x.select_font_face('Poppins',0,1);x.set_font_size(fs);e=x.text_extents(tx);k=min(1,lar/e[2]);x.save();x.translate(540,y);x.scale(k,k);x.rotate(rot);x.set_line_join(1)
    x.move_to(-e[2]/2-e[0],0);x.text_path(tx)
    if borda:x.set_source_rgb(.1,.04,.16);x.set_line_width(borda);x.stroke_preserve()
    x.set_source_rgb(*hexc(co));x.fill();x.restore()
def superficie(im):
    b=np.dstack([im,np.full((H,W,1),255,np.uint8)]).copy(order='C');s=C.ImageSurface(C.FORMAT_RGB24,W,H,memoryview(b.reshape(-1)),W*4);return b,s,C.Context(s)
def topo(x,fim=760,solido=.885):
    g=C.LinearGradient(0,0,0,fim);[g.add_color_stop_rgba(o,.12,.04,.2,a) for o,a in((0,1),(solido,1),(1,0))];x.set_source(g);x.rectangle(0,0,W,fim);x.fill()
def botao(x,tx='Me conta aqui'):
    rr(x,150,1400,780,150,75,'#FFD23F');linha(x,tx,1497,64,'#2B1A3F',700,0,0);linha(x,'@na.minhacidade',1625,46,'#FFFFFF',700,14,0)
if __name__=='__main__':
    n,t,cam,out,*L=sys.argv[1:];b,s,x=superficie(quadro(n,float(t),[float(v) for v in cam.split(',')]));topo(x)
    for tx,y,fs,co in zip(L,(330,445,608),(84,120,140),('#FFFFFF','#FFD23F','#FFFFFF')):linha(x,tx,y,fs,co)
    botao(x);s.flush();cv2.imwrite(out,b[:,:,:3]);print('ok',out)
