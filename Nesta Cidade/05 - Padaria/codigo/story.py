# Imagem de Story (1080x1920) do #05 -> ../story_05_padaria.png
from capa import *
def linha(x,tx,y,fs,co,lar=900,borda=28,rot=-.02):
    x.select_font_face('Poppins',0,1);x.set_font_size(fs);e=x.text_extents(tx);k=min(1,lar/e[2]);x.save();x.translate(540,y);x.scale(k,k);x.rotate(rot);x.set_line_join(1)
    x.move_to(-e[2]/2-e[0],0);x.text_path(tx)
    if borda:x.set_source_rgb(.1,.04,.16);x.set_line_width(borda);x.stroke_preserve()
    x.set_source_rgb(*hexc(co));x.fill();x.restore()
im=quadro('01',6.1,(620,800,1.2));b=np.dstack([im,np.full((H,W,1),255,np.uint8)]).copy(order='C')
s=C.ImageSurface(C.FORMAT_RGB24,W,H,memoryview(b.reshape(-1)),W*4);x=C.Context(s)
g=C.LinearGradient(0,0,0,760);[g.add_color_stop_rgba(o,.12,.04,.2,a) for o,a in((0,1),(.885,1),(1,0))];x.set_source(g);x.rectangle(0,0,W,760);x.fill()
linha(x,'SE DESSE PRA COMPRAR',330,84,'#FFFFFF');linha(x,'UM DIA DE VOLTA,',450,112,'#FFD23F');linha(x,'QUAL SERIA?',600,140,'#FFFFFF')
rr(x,150,1400,780,150,75,'#FFD23F');linha(x,'Me conta aqui',1497,64,'#2B1A3F',700,0,0)
linha(x,'@na.minhacidade',1625,46,'#FFFFFF',700,14,0)
s.flush();cv2.imwrite(os.path.join(O,'story_05_padaria.png'),b[:,:,:3]);print('ok',b.shape)
