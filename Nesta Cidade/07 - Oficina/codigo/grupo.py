# Foto do bairro: todos os personagens dos episódios 02 a 07 na Vila Sossego.
# uso: python grupo.py -> ../../vila_sossego_elenco.png (limpa) e ../../story_vila_sossego.png (com pergunta)
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
import cenas,pinta as pm
from pinta import *
from story import linha,superficie
from cena import pipa
pm.legenda=lambda x,T:None
class Tranca(cenas.At):
    def step(s,t):return cenas.Ator.step(s,t)     # a Lia usa tranças (o At trocaria por cabelo curto)
A=.66;K=.71
ALEGRE=dict(sm=1,blush=.7,worry=0);RINDO=dict(sm=1,mo=.8,blush=.8,worry=0);CALMO=dict(sm=.7,blush=.4,worry=0);PISCA=dict(sm=1,fecha=1,blush=.9,worry=0)
F1=[(S_HOM,NEU,CALMO),(S_PAI,NEU,ALEGRE),(S_VIG,NEU,ALEGRE),(S_TON,FLEX,RINDO),(S_JOR,CRUZ,CALMO),(S_PAIC,NEU,RINDO),(S_ZE,NEU,ALEGRE),(S_GAS,NEU,ALEGRE)]
F2=[(S_NEU,NEU,ALEGRE),(S_MAE,NEU,ALEGRE),(S_PROF,NEU,CALMO),(S_MAE4,NEU,ALEGRE),(S_VO,NEU,PISCA)]
F3=[(S_K1,NEU,ALEGRE),(S_BIA,CRUZ,CALMO),(S_MAJU,NEU,RINDO),(S_GABI,NEU,ALEGRE),(S_DUDA,NEU,RINDO),(S_SOFIA,NEU,ALEGRE)]
F4=[(S_K2,NEU,ALEGRE),(S_DAVI,TIM,ALEGRE),(S_LIA,ACENA,RINDO),(S_THEO,NEU,ALEGRE),(S_CAIO,NEU,RINDO),(S_K3,NEU,ALEGRE)]
XS=([70,205,340,480,620,752,884,1012],[160,355,545,735,925],[105,280,455,630,805,975],[185,360,530,700,868,1010]);YS=(1130,1310,1505,1700)
def arquibancada(x):
    """degraus de madeira pintada: cada fileira fica um degrau acima da da frente"""
    for y,cor,frente in((1130,'#E9A866','#B8703E'),(1310,'#EDB272','#C27A45'),(1505,'#F1BC7E','#CB854D')):
        rr(x,-40,y-26,1160,60,8,cor);rect(x,-40,y+26,1160,180,frente);rect(x,-40,y+26,1160,10,'#8E5230')
        for k in range(8):rect(x,20+k*150,y+36,5,160,'#8E5230',.45)
def elenco():
    c=Cena('grupo','muro_dia',0,2.);i=0
    for F,X,y,e in zip((F1,F2,F3,F4),XS,YS,(A,A,K,K)):
        for (S,p,f),px in zip(F,X):
            i+=1;o=(Tranca if S is S_LIA else cenas.At)(S,[(-1,p,4,.7)],px,y+i%2*6,e,face=[(-1,f)],semente=i);c.at.append(o)
    c.tras=lambda x,t:(arquibancada(x),pipa(x,t),gato(x,t,False),passaro(x,860,468,1.15,t,1,cor=cenas.VERDE,oculos=True,avental=True,lado=-1))
    c.frente=lambda x,t:(x.save(),x.translate(120,0),x.scale(-1,1),cachorro(x,0,1800,.72,t,lambda t:False),x.restore())
    c.cam=[(-1,540,1010,1.,1)];return c
def quadro_(t0=1.3):
    c=elenco()
    for t,cm in simcena(c):
        if t>=t0:return pm.pinta(c,t,cm).copy()
if __name__=='__main__':
    O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..');im=quadro_();cv2.imwrite(os.path.join(O,'vila_sossego_elenco.png'),im)
    b,s,x=superficie(im);g=C.LinearGradient(0,0,0,780);[g.add_color_stop_rgba(o,.12,.04,.2,a) for o,a in((0,.85),(.7,.6),(1,0))];x.set_source(g);x.rectangle(0,0,W,780);x.fill()
    linha(x,'QUEM É VOCÊ NA',330,96,'#FFFFFF');linha(x,'VILA SOSSEGO?',480,140,'#FFD23F');linha(x,'@na.minhacidade',590,46,'#FFFFFF',700,14,0)
    s.flush();cv2.imwrite(os.path.join(O,'story_vila_sossego.png'),b[:,:,:3]);print('ok')
