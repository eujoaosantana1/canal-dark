# Na minha cidade #04 - "Saudade vira passarinho": cenas alinhadas pelas falas (roteiro.FAL / tempos.json)
from cenarios import *
from roteiro import *
SB=1338
# ---------------- elenco (mesmo esqueleto do #02) ----------------
S_DAVI=esp(th=84,ca=82,to=98,sw=42,ua=78,fa=76,lw=.9,hs=1.04,hair='curto',cab='#22161A',cab2='#40282C',top='#3FA7D6',top2='#2C7FA8',baixo='calca',bc='#C98B4E',bc2='#A66F3A',tenis='#F4503F',barra='#FFFFFF',sol=False,brinco=False,olho=1.1,sobr=7)
S_DAVP=dict(S_DAVI,top='#6C8FD8',top2='#4E6FB8',bc='#6C8FD8',bc2='#4E6FB8',estampa='estrelas',tenis='#E9DCC4',barra='#FFC938')
S_DAVD=dict(S_DAVP,ua=125,fa=122,top='#8FCB9B',top2='#6BAA79',bc='#8FCB9B',bc2='#6BAA79')   # deitado: braco um pouco mais comprido para alcancar o travesseiro
S_BIA=esp(th=122,ca=118,to=132,sw=50,ua=98,fa=96,lw=1.05,hs=.93,hair='rabo',cab='#1E1418',cab2='#3A2630',top='#7B5AA6',top2='#5D4284',bolso=True,baixo='calca',bc='#2F3A4F',bc2='#222B3C',tenis='#FFFFFF',barra='#5D4284',sol=False,brinco=True,olho=.95,sobr=9)
S_BIAP=dict(S_BIA,top='#F2A7C3',top2='#D9809F',bolso=False,bc='#F2A7C3',bc2='#D9809F',tenis='#F2A7C3',barra='#FFFFFF',estampa='estrelas')  # pijama
S_MAE=dict(S_MUL,top='#F4F7F6',top2='#D5DEE0',baixo='calca',bc='#7CC6B4',bc2='#57A08E',cruz=True,tenis='#FFFFFF',barra='#7CC6B4',meia='#FFFFFF')
S_PROF=dict(S_MUL,hair='coque',cab='#3A241C',cab2='#5A3A2A',top='#4FA3A5',top2='#3A7F80',bc='#F2C14E',bc2='#D9A532',oculos=True,brinco=True)
# ---------------- poses ----------------
NEU=ad(P(),lhx=-70,lhy=158,rhx=70,rhy=158)
TIM=ad(P(),lhx=-58,lhy=150,rhx=58,rhy=150,lfx=-24,rfx=24)
CRUZ=ad(P(),lhx=40,lhy=88,rhx=-44,rhy=78)
COBRE=ad(P(),hy=8,tilt=-.06,lhx=-37,lhy=-88,rhx=37,rhy=-88,lfx=-20,rfx=20,sh=14)
ENCOL=ad(P(),hy=30,tilt=.05,lhx=-30,lhy=40,rhx=30,rhy=40,lfx=-28,rfx=28,sh=16)
OLA=ad(P(),tilt=-.22,lhx=-74,lhy=160,rhx=128,rhy=-70)
FLEX=ad(P(),hy=10,lhx=-150,lhy=-60,rhx=150,rhy=-60,lfx=-60,rfx=60,sh=-6)
PEITO=ad(P(),hy=-4,lean=-.04,tilt=-.12,lhx=-40,lhy=96,rhx=40,rhy=96,lfx=-40,rfx=40,sh=-10)
GRITO=ad(P(),hy=18,lean=.12,tilt=.08,lhx=-110,lhy=110,rhx=110,rhy=110,lfx=-50,rfx=50,sh=-4)
SENTA=lambda k=1.:ad(P(),hy=88*k,lhx=-60,lhy=60,rhx=60,rhy=60,lfx=-62,rfx=62)
def ri(t,k=1.):s=math.sin(t*17);return ad(P(),hy=20+6*s*k,lean=.08,tilt=.1+.05*s*k,lhx=-40,lhy=70,rhx=40,rhy=70,lfx=-40,rfx=40,sh=6*s)
def treme(base,amp=1.):
    def f(t):s=math.sin(t*38);return ad(base,hx=base['hx']+3*s*amp,sh=base['sh']+2*s*amp,tilt=base['tilt']+.02*s*amp)
    return f
def anda(v=1.9,br=1,base=None):
    def f(t):
        a=2*math.pi*v*t;s=math.sin(a);return ad(base or P(),hy=5+6*abs(math.cos(a)),lean=.03*s,lhx=-72-14*s*br,lhy=150-20*s*br,rhx=72-14*s*br,rhy=150+20*s*br,lfx=-16+40*s,lfy=-max(0,math.cos(a))*34,rfx=16-40*s,rfy=-max(0,-math.cos(a))*34)
    return f
def corre(t):
    a=2*math.pi*2.9*t;s=math.sin(a);return ad(P(),hy=8+14*abs(math.cos(a)),lean=.12,lhx=-88-30*s,lhy=70-50*s,rhx=88-30*s,rhy=70+50*s,lfx=-12+62*s,lfy=-max(0,math.cos(a))*70,rfx=12-62*s,rfy=-max(0,-math.cos(a))*70)
def pos(*ks):
    def f(t):
        if t<=ks[0][0]:return ks[0][1]
        for (a,xa),(b,xb) in zip(ks,ks[1:]):
            if t<=b:return lerp(xa,xb,sm((t-a)/(b-a)))
        return ks[-1][1]
    return f
# ---------------- ator com escala animada ----------------
class At(Ator):
    def __init__(s,*a,**k):
        for q in('enc','vis','antes','depois'):setattr(s,q,k.pop(q,None))
        s.anc=k.pop('anc',(0,0));s.chao=k.pop('chao',True);s.sil=k.pop('sil',0);s.props=k.pop('props',[]);Ator.__init__(s,*a,**k)
    def py(s,t):return s.y(t) if callable(s.y) else s.y
    def e(s,t):return s.esc*(s.enc(t) if s.enc else 1)
    def w(s,t,p):
        """ponto local do esqueleto -> mundo (com giro, escala e ancora)"""
        g=s.glob(s.J,p);e=s.e(t);ax,ay=s.anc;return (s.px(t)+ax*s.esc+(g[0]-ax)*e,s.py(t)+ay*s.esc+(g[1]-ay)*e)
    def mao(s,t,i=1):return s.w(t,s.J['arms'][i][2])
    def cab(s,t):return s.w(t,s.J['head'])
    def step(s,t):
        if s.S['hair']=='trancas':s.S=dict(s.S,hair='curto')
        return Ator.step(s,t)
def encolhe(ks):
    """escala no tempo com repique: ks=[(t,alvo),...]; o 1o item e o tamanho inicial"""
    def f(t):
        v=ks[0][1]
        for (t0,a),(t1,b) in zip(ks,ks[1:]):
            if t<t1:break
            u=t-t1;v=b+(a-b)*math.exp(-u*8)*math.cos(u*13)
            if u>1.2:v=b
        return max(0,v)
    return f
class Cena:
    def __init__(s,nome,bg,t0,t1):
        s.nome=nome;s.bg=bg;s.t0=t0;s.t1=t1;s.d=t1-t0;s.at=[];s.cam=[(-1,540,960,1.02,1)];s.tras=s.frente=s.meio=s.pos=None;s.ordem=None
        s.escuro=s.luzes=s.flash=s.treme=None;s.ev=[];s.sons=[]
    def T(s,i):return I(i)-s.t0
    def E(s,i):return Z(i)-s.t0
    def W(s,i,w):return PW(i,w)-s.t0
    def ator(s,*a,**k):o=At(*a,**k);s.at.append(o);return o
    def enc(s,*ks):
        for (t0,a),(t1,b) in zip(ks,ks[1:]):
            if a!=b:s.ev.append((t1,a,b))
        return encolhe(ks)
    def som(s,nome,t,g=1.):s.sons.append((nome,t,g))
# ---------------- objetos ----------------
def balao(x,px,py,s,t,fs=78,lado=-1):
    if t<0:return
    u=min(1,t/.22);e=1-(1-u)**3*.6+.10*math.sin(min(1,t/.4)*math.pi);x.save();x.translate(px,py);x.scale(e,e);x.select_font_face('Poppins',0,1);x.set_font_size(fs);w=x.text_extents(s)[2]+70
    x.save();x.translate(6,10);rr(x,-w/2,-fs*.8,w,fs*1.6,36,(.15,.05,.2),.3);x.restore();rr(x,-w/2,-fs*.8,w,fs*1.6,36,'#FFFFFF');x.set_source_rgb(1,1,1);x.move_to(lado*w*.12,fs*.7);x.line_to(lado*w*.34,fs*1.35);x.line_to(lado*w*.34-40*lado,fs*.7);x.fill();txt(x,s,0,0,fs,'#2B1A3F');x.restore()
def nota(x,a,b,e,al,co=(1,.95,.7)):
    x.set_source_rgba(*co,al);elip(x,a,b,15*e,11*e,-.4);x.fill();x.set_line_width(6*e);x.move_to(a+13*e,b-3*e);x.line_to(a+13*e,b-58*e);x.line_to(a+40*e,b-46*e);x.stroke()
def copo(x,cx,by,h,parte):
    wt,wb=h*.42,h*.31
    if parte=='tras':
        x.set_source_rgba(.85,.95,1,.22);x.move_to(cx-wt,by-h);x.line_to(cx+wt,by-h);x.line_to(cx+wb,by);x.line_to(cx-wb,by);x.close_path();x.fill()
        x.set_source_rgba(.7,.85,.95,.5);x.set_line_width(4);elip(x,cx,by-h,wt,h*.06);x.stroke()
    else:
        x.set_source_rgba(1,1,1,.16);x.move_to(cx-wt,by-h);x.line_to(cx+wt,by-h);x.line_to(cx+wb,by);x.line_to(cx-wb,by);x.close_path();x.fill()
        x.set_source_rgba(1,1,1,.85);x.set_line_width(5);x.move_to(cx-wt,by-h);x.line_to(cx-wb,by);x.move_to(cx+wt,by-h);x.line_to(cx+wb,by);x.stroke()
        x.save();x.translate(cx,by-h);x.scale(wt,h*.06);x.arc(0,0,1,0,math.pi);x.restore();x.stroke();x.set_source_rgba(.7,.85,.95,.6);elip(x,cx,by,wb,h*.045);x.fill()
        x.set_source_rgba(1,1,1,.55);x.set_line_width(10);x.move_to(cx-wt*.72,by-h*.88);x.line_to(cx-wb*.72,by-h*.1);x.stroke()
        for i in range(4):x.set_source_rgba(.6,.75,.85,.35);x.set_line_width(3);x.move_to(cx-wt*.9+i*wt*.6,by-h*.94);x.line_to(cx-wb*.9+i*wb*.6,by-h*.06);x.stroke()
def seringa(lado=-1,k=1.):
    def f(x,J,t):
        h=J['arms'][0 if lado<0 else 1][2];x.save();x.translate(*h);x.scale(lado*k,k)
        rr(x,-6,-14,94,28,8,(1,1,1),.92);rect(x,20,-10,64,20,'#7CC6B4',.85);rect(x,86,-4,40,8,'#B9C2C8');rect(x,122,-18,10,36,'#B9C2C8');x.set_line_width(3.5);x.set_source_rgb(.55,.6,.65);x.move_to(-6,0);x.line_to(-70,0);x.stroke()
        for i in range(4):rect(x,30+i*14,-14,3,10,'#2F5F6E')
        x.restore()
    return f
def celular(toca):
    def f(x,J,t):
        h=J['arms'][1][2];x.save();x.translate(h[0]-6,h[1]-24);x.rotate(.15+(.06*math.sin(t*70) if toca(t) else 0));rr(x,-24,-46,48,92,10,'#26323B');rr(x,-18,-38,36,70,5,'#8FE3FF' if toca(t) else '#3A4A55')
        if toca(t):
            txt(x,'???',0,-6,20,'#26323B')
            for j in range(3):x.set_source_rgba(1,1,1,.8-.25*j);x.set_line_width(5);x.arc(0,-10,60+j*22+8*math.sin(t*20),-1.1,-.3);x.stroke();x.arc(0,-10,60+j*22+8*math.sin(t*20),math.pi+.3,math.pi+1.1);x.stroke()
        x.restore()
    return f
def barata(x,px,py,s,t,an=0):
    x.save();x.translate(px,py);x.rotate(an);x.scale(s,s);x.set_source_rgb(*hexc('#3B2314'));x.set_line_width(4)
    for g in(-1,1):
        for j in range(3):x.move_to(-10+j*12,0);x.line_to(-16+j*14+6*math.sin(t*30+j+g),g*30);x.stroke()
    x.set_source_rgb(*hexc('#6B3A1F'));elip(x,0,0,30,17);x.fill();x.set_source_rgb(*hexc('#3B2314'));elip(x,30,0,10,9);x.fill();x.move_to(36,-4);x.curve_to(60,-20,70,-30,84,-26);x.move_to(36,4);x.curve_to(60,20,70,30,84,26);x.stroke()
    x.set_source_rgba(1,.8,.5,.4);elip(x,-4,-6,18,5);x.fill();x.restore()
def cachorro(x,px,py,s,t,late):
    x.save();x.translate(px,py);x.scale(-s,s);co='#C98B4E';x.set_source_rgb(*hexc(co));x.set_line_width(26);x.set_line_cap(1)
    for a in(-60,-20,40,80):x.move_to(a,-70);x.line_to(a+(4*math.sin(t*20) if late(t) else 0),0);x.stroke()
    elip(x,10,-90,95,48);x.fill();x.set_line_width(16);ab=.5*math.sin(t*16);x.move_to(-80,-100);x.curve_to(-110,-130,-120,-150+20*ab,-110,-170);x.stroke()
    k=8*math.sin(t*40) if late(t) else 0;x.translate(95,-150+k*.3);x.rotate(-.1+(.12 if late(t) else 0)*math.sin(t*25));elip(x,0,0,55,48);x.fill();elip(x,52,14,34,24);x.fill()
    x.set_source_rgb(*hexc('#7A4E2D'));elip(x,-30,-24,22,40,.5);x.fill();x.set_source_rgb(.1,.05,.05);x.arc(10,-10,8,0,7);x.fill();elip(x,82,6,10,8);x.fill()
    if late(t):x.set_source_rgb(*hexc('#4A1418'));elip(x,58,34,22,12+6*abs(math.sin(t*12)));x.fill()
    x.restore()
def aspirador(x,px,py,s,t,liga):
    x.save();x.translate(px,py);x.scale(s,s);tr=3*math.sin(t*50) if liga else 0;x.translate(tr,0)
    x.set_source_rgb(*hexc('#2F3A4F'));x.set_line_width(22);x.move_to(-60,-60);x.curve_to(-160,-90,-200,-20,-250,-10);x.stroke()
    rr(x,-280,-20,90,24,10,'#4B5568');rr(x,-60,-130,170,130,50,'#F4503F');rr(x,-40,-120,80,40,20,(1,.8,.7),.4);x.set_source_rgb(*hexc('#26323B'));x.arc(-30,0,26,0,7);x.arc(80,0,26,0,7);x.fill()
    if liga:
        for j in range(3):x.set_source_rgba(1,1,1,.7);x.set_line_width(5);x.move_to(-300-j*20,-70+j*30);x.line_to(-360-j*20,-80+j*30+6*math.sin(t*30+j));x.stroke()
    x.restore()
def haha(x,px,py,t,k=1.):
    if t<0:return
    for j,(dx,dy) in enumerate(((0,0),(120,-80),(-140,-60),(60,-170))):
        u=(t*1.4+j*.31)%1.2;x.save();x.translate(px+dx,py+dy-u*90);x.rotate(.15*math.sin(t*9+j));x.select_font_face('Poppins',0,1);x.set_font_size(58*k);x.set_line_join(1);x.move_to(-60,0);x.text_path('HA');x.set_source_rgba(.1,.05,.14,max(0,1-u/1.2));x.set_line_width(14);x.stroke_preserve();x.set_source_rgba(1,.82,.25,max(0,1-u/1.2));x.fill();x.restore()
def chuva(x,t,k=1.,jan=(464,384,412,422)):
    a,b,w,h=jan;x.save();x.rectangle(a,b,w,h);x.clip()
    for i in range(int(46*k)):
        u=(t*2.6+i*.137)%1;px=a+(i*97.3)%w-20*u;py=b+u*(h+80)-40;x.set_source_rgba(.75,.85,1,.55);x.set_line_width(3);x.move_to(px,py);x.line_to(px-10,py+46);x.stroke()
    for i in range(10):
        u=(t*.25+i*.21)%1;px=a+30+(i*41.7)%(w-60);x.set_source_rgba(.85,.92,1,.7);elip(x,px,b+u*h,5,7);x.fill()
    x.restore()
def relampago(ts,dur=2/60):
    def f(t):return max([1.0 if 0<=t-a<dur else (.35 if dur<=t-a<dur+.05 else 0) for a in ts]+[0])
    return f
def cobertor(x,x0,ytop,co='#4E6FB8'):
    x.save();x.move_to(x0,1500);x.line_to(x0-10,ytop+40);x.curve_to(x0,ytop,x0+60,ytop-6,x0+160,ytop+4);x.curve_to(x0+300,ytop+20,x0+420,ytop-4,1220,ytop+10);x.line_to(1220,1500);x.close_path();x.set_source_rgb(*hexc(co));x.fill_preserve();x.clip()
    x.set_source_rgb(*AMA)
    for i in range(14):
        for j in range(4):estrela(x,x0+30+i*60+(30 if j%2 else 0),ytop+50+j*58,9)
    rect(x,x0-30,ytop-30,70,600,(1,1,1),.85);rect(x,x0+30,ytop-30,8,600,(.5,.55,.8),.5);x.set_source_rgba(1,1,1,.25);x.set_line_width(14);x.move_to(x0+60,ytop+16);x.curve_to(x0+300,ytop+30,x0+420,ytop+6,1220,ytop+20);x.stroke();x.restore()
def tv_costas(x,t,luz=True):
    x.save();rr(x,330,1720,420,260,20,'#1C1A28');rr(x,490,1680,100,50,10,'#1C1A28')
    if luz:
        g=C.RadialGradient(540,1500,40,540,1500,700);v=.25+.12*math.sin(t*23)+.08*math.sin(t*7);g.add_color_stop_rgba(0,.55,.75,1,v);g.add_color_stop_rgba(1,.55,.75,1,0);x.set_source(g);x.set_operator(C.OPERATOR_ADD);x.arc(540,1500,700,0,7);x.fill();x.set_operator(C.OPERATOR_OVER)
    x.restore()
def mesa(x,cx,y,l_,e=1):rr(x,cx-l_/2,y,l_,46*e,14,'#E9A45E');rr(x,cx-l_/2,y,l_,13,7,'#FFD08A');rect(x,cx-l_/2+34,y+46*e,22,220,'#6F7F95');rect(x,cx+l_/2-56,y+46*e,22,220,'#6F7F95')
# ---------------- quarto: Davi deitado ----------------
DEITA=ad(P(),rot=-math.pi/2,hy=0,lhx=-8,lhy=-188,rhx=30,rhy=150,lfx=-20,rfx=20)
def davi_deitado(c,face,olho_ab=None):
    d=c.ator(S_DAVD,[(-1,DEITA,3,.9)],808,1409,.9,face=face,chao=False,semente=3)
    def cob(x,t):n=d.w(t,d.J['neck']);cobertor(x,n[0]+18,1180)
    d.depois=cob;return d
def bia_mini(c,davi,enc,face,dx=0,dy=0,canta=None,tr=1.):
    base=ad(SENTA(1.),lhx=70,lhy=-10,rhx=120,rhy=-20,lfx=-50,rfx=50)
    b=c.ator(S_BIAP,[(-1,treme(base,tr),5,.8)],lambda t:davi.mao(t,0)[0]-120*.9*enc(t)+dx,lambda t:davi.mao(t,0)[1]+300*.9*enc(t)+dy,.9,enc=enc,face=face,chao=False,semente=7)
    c.ordem=[davi,b];return b
def quarto_luz(c,lamp=None,lua=.35):
    """luz da lua pela janela e do abajur"""
    def f(t):
        o=[(670,600,420,lua)]
        if lamp and lamp(t)>0:o.append((315,1050,520,lamp(t)))
        return o
    return f

S_THEO=dict(S_DAVI,hair='bone',bonec='#2F6FD6',bonec2='#1F4FA8',top='#F2C14E',top2='#D9A532',bc='#3A6EA5',bc2='#2C5580',tenis='#FFFFFF',barra='#2F6FD6')
S_VO=esp(th=112,ca=108,to=134,sw=72,ua=96,fa=90,lw=1.25,hs=.95,hair='coque',cab='#EEEAF2',cab2='#C9C2D2',top='#4F9A7A',top2='#3A7A5E',baixo='vestido',bc='#4F9A7A',bc2='#3A7A5E',tenis='#8A5A3A',meia='#7C4629',barra='#FFF3DC',sol=False,oculos=True,olho=.82,pele='#7C4629',pele2='#9A5B37',avental='#FFF6E2',brinco=True)
S_MAE4=dict(S_MUL,top='#E58A4B',top2='#B9652F')
# ---------------- passarinho ----------------
AMAR=('#F2C14E','#D9A532','#FFE9A8');VERDE=('#6FB08E','#4F9A7A','#E6F4EA')
def passaro(x,px,py,s,t,sd=0,cor=AMAR,bone=False,oculos=False,avental=False,chapeu=False,fuba=0,voa=0,canta=False,lado=1,e=1.):
    if e<=.01:return
    x.save();x.translate(px,py);x.scale(s*lado*e,s*e)
    hop=0 if voa else max(0,math.sin(t*2.3+sd*1.7))**10*9;x.translate(0,-hop)
    co,co2,co3=cor;x.set_line_cap(1)
    if not voa:
        x.set_source_rgb(*hexc('#C9702A'));x.set_line_width(3.5)
        for a in(-6,7):x.move_to(a,14);x.line_to(a-2,27);x.line_to(a+5,27);x.stroke()
    x.set_source_rgb(*hexc(co2));x.move_to(-22,-2);x.line_to(-46,-12+4*math.sin(t*3+sd));x.line_to(-44,8);x.close_path();x.fill()
    x.set_source_rgb(*hexc(co));elip(x,0,0,28,22);x.fill()
    x.set_source_rgb(*hexc(co3));elip(x,8,7,17,13);x.fill()
    if avental:
        x.set_source_rgb(*hexc('#FFF6E2'));x.move_to(2,-6);x.line_to(20,-8);x.line_to(22,16);x.curve_to(12,22,4,20,0,14);x.close_path();x.fill()
        x.set_source_rgba(.8,.35,.3,.9);x.set_line_width(2);x.move_to(2,-6);x.line_to(20,-8);x.stroke()
    if voa:
        a=.95*math.sin(t*26+sd*2);x.save();x.translate(-4,-8);x.rotate(-a);x.set_source_rgb(*hexc(co2));x.move_to(0,0);x.curve_to(-10,-30,-30,-44,-44,-40);x.curve_to(-30,-20,-18,-6,0,4);x.fill();x.restore()
    else:
        x.set_source_rgb(*hexc(co2));elip(x,-6,-1,19,12,-.25);x.fill()
    hx,hy=17,-20;x.set_source_rgb(*hexc(co));x.arc(hx,hy,16,0,7);x.fill()
    bk=(.5+.5*math.sin(t*30)) if canta else 0
    x.set_source_rgb(*hexc('#F28C28'));x.move_to(hx+13,hy-3);x.line_to(hx+27,hy+1-3*bk);x.line_to(hx+13,hy+2);x.close_path();x.fill()
    if bk>.05:x.move_to(hx+13,hy+3);x.line_to(hx+25,hy+5+4*bk);x.line_to(hx+13,hy+6);x.close_path();x.fill()
    pis=((t+sd*1.3)%3.4)<.12
    if pis:x.set_source_rgb(.1,.05,.08);x.set_line_width(2.5);x.move_to(hx+2,hy-2);x.line_to(hx+11,hy-2);x.stroke()
    else:
        x.set_source_rgb(.1,.05,.08);x.arc(hx+6,hy-2,4.6,0,7);x.fill();x.set_source_rgb(1,1,1);x.arc(hx+7.5,hy-3.5,1.6,0,7);x.fill()
    if oculos:
        x.set_source_rgb(*hexc('#6B2F5A'));x.set_line_width(2.2);x.arc(hx+6,hy-2,7.5,0,7);x.stroke();x.arc(hx-7,hy-2,6,0,7);x.stroke()
    if bone:
        x.set_source_rgb(*hexc('#2F6FD6'));x.arc(hx-1,hy-4,15.5,math.pi*1.02,math.pi*1.98);x.close_path();x.fill();x.set_source_rgb(*hexc('#1F4FA8'));elip(x,hx+14,hy-6,12,3.6);x.fill()
        x.set_source_rgb(1,1,1);x.arc(hx-1,hy-18,2.2,0,7);x.fill()
    if chapeu:
        x.set_source_rgb(*hexc('#6B5A4E'));elip(x,hx,hy-12,21,5);x.fill();rr(x,hx-11,hy-28,22,17,5,'#6B5A4E');rect(x,hx-11,hy-17,22,4,'#3A2E28')
    if fuba>0:
        Rf=random.Random(5)
        for _ in range(16):x.set_source_rgba(1,1,1,fuba*Rf.uniform(.6,.95));x.arc(Rf.uniform(-24,30),Rf.uniform(-34,16),Rf.uniform(1.5,3.6),0,7);x.fill()
    x.restore()
def piado_balao(x,px,py,t,k=1.):
    if t<0 or t>.7:return
    u=t/.7;x.save();x.translate(px,py-u*30);x.select_font_face('Poppins',0,1);x.set_font_size(30*k);x.set_line_join(1);x.move_to(0,0);x.text_path('piu!');x.set_source_rgba(.1,.05,.14,1-u);x.set_line_width(9);x.stroke_preserve();x.set_source_rgba(1,.82,.25,1-u);x.fill();x.restore()
# poleiros na fachada da vo (ordem = dia em que o passarinho chegou)
def _poleiros():
    a,b,w,h=JAN;L=[]
    for px in range(178,560,30):L.append(('p',px,b+h-2))
    for px in range(162,662,34):L.append(('m',px,b-28))
    for px in range(-40,1130,44):L.append(('v',px,None))
    for px in range(-70,1150,50):L.append(('c',px,None))
    for yy,l in((-150,70),(-120,95),(-90,120)):
        for u in(-.75,-.3,.3,.75):L.append(('a',u*l,yy))
    vx=a+w-40;L+= [('p',vx-22,b+h-56),('p',vx+20,b+h-60)]
    Rp=random.Random(7);p=[q for q in L if q[0] in'pm'];o=[q for q in L if q[0] not in'pm'];Rp.shuffle(p);Rp.shuffle(o)
    return p[:14]+sorted(p[14:]+o,key=lambda q:Rp.random())
POL=_poleiros();NPOL=len(POL)
def onde(q,top,bot,ant):
    k,px,py=q
    if k in'pm':return px,py
    if k=='v':return px,varal_y(px)-2
    if k=='c':return px,bot(px)-2
    ax,ay,inc=ant;return ax+px*math.cos(inc)-py*math.sin(inc),ay+px*math.sin(inc)+py*math.cos(inc)-2
def casa_vo(n=lambda t:NPOL,bone=lambda t:False,entorta=lambda t:0.,voo=None,vira=None,so_vo=None,piam=None,extra=(),vo_esc=.85):
    """desenha telhado + passarinhos da vo. n: quantos; voo: t de inicio da revoada; so_vo: o do vo fica (no peitoril)"""
    def f(x,t):
        top,bot,ant=telhado(x,entorta(t),t);nn=n(t)
        for i,q in enumerate(POL):
            if i>=nn+1:break
            e=min(1,max(0,(nn-i)*2.2));e=e+.25*math.sin(min(1,e)*math.pi) if e<1 else 1
            px,py=onde(q,top,bot,ant);lado=1 if (i*7)%5<3 else -1;s=.82 if q[0]in'pm' else .7
            if vira and vira(t)>0:lado=-1 if px>540 else 1
            if voo is not None and t>voo+i*.006:
                u=t-voo-i*.006;dx=(320+(i*53)%260)*u*(1 if (i%3) else -.6);dy=-(500+(i*37)%300)*u-200*u*u
                passaro(x,px+dx,py+dy,s,t,i,bone=bone(t),voa=1,lado=1 if dx>=0 else -1);continue
            canta=piam is not None and ((t*1.7+i*.37)%1)<piam(t)*.25
            passaro(x,px,py,s,t,i,bone=bone(t),lado=lado,e=e,canta=canta)
        if so_vo is not None and t>=so_vo:
            a,b,w,h=JAN;passaro(x,a+w*.5,b+h-2,vo_esc,t,99,cor=('#9A8E86','#7A6E66','#D9CFC6'),chapeu=True,lado=1)
        for j,(te,px,py) in enumerate(extra):
            if t>=te:u=min(1,(t-te)/.25);passaro(x,px,py,.85,t,200+j,bone=bone(t),e=u+.3*math.sin(u*math.pi),canta=t-te<.5)
    return f
def janela_prop(x,a,b,w,h,cor=('#62B8E0','#CDEBEE')):
    rect(x,a-18,b-18,w+36,h+36,'#F3E7CF');gradv(x,b,b+h,cor[0],cor[1],a,w);rect(x,a+w/2-6,b,12,h,'#F3E7CF');rect(x,a,b+h*.5-6,w,12,'#F3E7CF');rect(x,a-30,b+h+6,w+60,22,'#E6D5B5')
def celular2(estado,mao=1):
    def f(x,J,t):
        h=J['arms'][mao][2];x.save();x.translate(h[0]-6,h[1]-24);e=estado(t);x.rotate(.12+(.06*math.sin(t*70) if e=='liga' else 0))
        rr(x,-26,-48,52,96,10,'#26323B')
        if e=='jogo':
            rr(x,-20,-40,40,74,5,'#20123A')
            for j in range(5):
                c=('#F4503F','#FFC938','#1FA3A0','#7B5AA6','#57A86A')[(j+int(t*6))%5];rect(x,-16+(j%3)*12,-34+((j*7+int(t*8))%6)*11,10,10,c)
            x.set_operator(C.OPERATOR_ADD);g=C.RadialGradient(0,-6,4,0,-6,140);g.add_color_stop_rgba(0,.5,.4,1,.35+.1*math.sin(t*19));g.add_color_stop_rgba(1,.5,.4,1,0);x.set_source(g);x.arc(0,-6,140,0,7);x.fill();x.set_operator(C.OPERATOR_OVER)
        elif e=='liga':
            rr(x,-20,-40,40,74,5,'#57C27A');txt(x,'VÓ',0,-14,20,'#FFFFFF');x.set_source_rgb(1,1,1);x.arc(-9,20,6,0,7);x.fill();x.set_source_rgb(*hexc('#F4503F'));x.arc(9,20,6,0,7);x.fill()
            for j in range(3):x.set_source_rgba(1,1,1,.8-.25*j);x.set_line_width(5);x.arc(0,-10,62+j*22+8*math.sin(t*20),-1.1,-.3);x.stroke();x.arc(0,-10,62+j*22+8*math.sin(t*20),math.pi+.3,math.pi+1.1);x.stroke()
        elif e=='recusa':
            rr(x,-20,-40,40,74,5,'#E04A3A');x.set_source_rgb(1,1,1);x.set_line_width(5);x.move_to(-9,-12);x.line_to(9,6);x.move_to(9,-12);x.line_to(-9,6);x.stroke()
        elif e=='fala':rr(x,-20,-40,40,74,5,'#8FE3FF')
        else:rr(x,-20,-40,40,74,5,'#3A4A55')
        x.restore()
    return f
def tigela(x,J,t):
    (_,_,l),(_,_,r)=J['arms'];cx,cy=l[0]+14,l[1]+6
    x.set_source_rgb(*hexc('#E9DCC4'));x.set_line_width(6);x.move_to(r[0],r[1]);x.line_to(cx+6*math.sin(t*9),cy-10);x.stroke()
    x.save();x.translate(cx,cy);x.move_to(-58,-22);x.line_to(58,-22);x.curve_to(54,30,-54,30,-58,-22);x.set_source_rgb(*hexc('#3A6EA5'));x.fill();rect(x,-58,-28,116,10,'#5B8FD0');elip(x,0,-24,52,8);x.set_source_rgb(*hexc('#F7D774'));x.fill();x.restore()
def fuba_mao(k=1.,mao=1):
    def f(x,J,t):
        h=J['arms'][mao][2];Rf=random.Random(11)
        for _ in range(10):x.set_source_rgba(1,1,.95,.9);x.arc(h[0]+Rf.uniform(-18,18),h[1]+Rf.uniform(-16,16),Rf.uniform(4,9),0,7);x.fill()
        for j in range(8):u=(t*.9+j*.13)%1;x.set_source_rgba(1,1,.95,.8*(1-u));x.arc(h[0]+Rf.uniform(-14,14)+6*math.sin(t*3+j),h[1]+12+u*120,3,0,7);x.fill()
    return f
def calendario(x,t,k0,k1):
    u=min(1,max(0,(t-k0)/max(.1,k1-k0)));m=int(u*12);fr=u*12-m
    MES=['JAN','FEV','MAR','ABR','MAI','JUN','JUL','AGO','SET','OUT','NOV','DEZ','JAN']
    x.save();x.translate(150,400);rr(x,-66,-80,132,160,8,'#FFFFFF');rect(x,-66,-80,132,36,'#F4503F');txt(x,MES[min(12,m)],0,-62,26,'#FFFFFF')
    for j in range(15):rect(x,-54+(j%5)*23,-30+(j//5)*30,16,20,'#E3E8F2')
    if u<1 and k0<=t:
        x.save();x.translate(0,-80);x.scale(1,max(.02,1-fr*1.4));x.translate(0,80);rr(x,-66,-80,132,160,8,'#FFFFFF');rect(x,-66,-80,132,36,'#F4503F');txt(x,MES[max(0,m-1+1) if m<12 else 12],0,-62,26,'#FFFFFF');x.restore()
    x.set_source_rgb(*hexc('#8A6B4E'));x.arc(0,-86,6,0,7);x.fill();x.restore()
# ================= CENAS =================
JA,JB,JW,JH=JAN
def c01(cena):   # gancho: janela da vo lotada, passarinhos piando (o fim emenda aqui)
    c=cena('01_regra','fachada',0,1);c.tras=casa_vo(n=lambda t:62,piam=lambda t:1.)
    for k in(.2,.9,1.7,2.6,3.4):c.som('piado',k)
    c.cam=[(-1,420,860,2.05,1),(.1,420,880,1.55,.35)]
def c02(cena):
    c=cena('02_tonhao','academia',1,4);kx=c.W(2,'saudade')-.05;kf=c.T(3)
    ton=c.ator(S_TON,[(-1,ad(P(),hy=10,lhx=-150,lhy=-60,rhx=150,rhy=-60,lfx=-60,rfx=60,sh=-6),3,.8),(kx,ad(P(),hy=18,tilt=.12,lhx=-60,lhy=150,rhx=60,rhy=150,sh=10),3,.8),(kf,ad(PEITO,rhx=110,rhy=-60),4,.6)],400,1480,.86,
               face=[(-1,dict(bravo=.8,sm=.6)),(kx,dict(worry=1,lag=1,ey=.6,sm=-.5,ex=1,yaw=.5)),(kf,dict(bravo=.8,blush=1,ex=-.3,mo=.6))])
    def tr(x,t):janela_prop(x,700,560,300,300);passaro(x,850,862,1.6,t,3,cor=('#9A6B4E','#6E4A35','#E8833A'),canta=kx<t<kf,lado=-1)
    c.tras=tr;c.frente=lambda x,t:kf-.05<=t and balao(x,400,760,'É do frango da minha mãe!',t-kf+.05,52,1)
    c.som('piado',.3);c.som('piado',kx+.3)
    c.cam=[(-1,560,1060,1.08,1),(kx,620,1000,1.3,.7),(kf,520,1000,1.15,.8)]
def c03(cena):
    c=cena('03_neuza','cozinha',4,5);kt=c.W(4,'três')-.1;kn=c.W(4,'novela')-.1
    neu=c.ator(S_NEU,[(-1,NEU,3,.8),(kt,ad(NEU,rhx=120,rhy=-120),4,.6),(kn,ad(P(),hy=10,tilt=-.1,lhx=-40,lhy=96,rhx=50,rhy=-60),3,.8)],330,1480,.96,face=[(-1,dict(sm=.6,ex=1,yaw=.4)),(kn,dict(worry=1,lag=.8,ex=1,yaw=.4,ey=.5,sm=-.3))])
    def tr(x,t):
        janela_prop(x,580,520,380,330)
        for j,px in enumerate((640,760,880)):passaro(x,px,856,1.0,t,j+4,cor=('#E9849A','#C25E78','#FFD3DD'),e=1 if t>kt+.15*j else 0,canta=(t*2+j)%1<.15)
    c.tras=tr;[c.som('pop',kt+.15*j) for j in range(3)]
    c.cam=[(-1,600,1080,1.1,1),(kt,660,1050,1.18,.6)]
def c04(cena):   # alguem viaja e a rua inteira pia
    c=cena('04_rua','muro_dia',5,6);kv=c.W(5,'viaja')-.1
    k=c.ator(S_K1,[(-1,anda(1.7,br=.5),5,.8)],pos((-.3,250),(c.d+.3,900)),1460,.85,face=[(-1,dict(sm=.6,ex=1,yaw=.6))])
    def mala(x,J,t):h=J['arms'][1][2];x.set_source_rgb(.2,.2,.25);x.set_line_width(5);x.move_to(h[0],h[1]);x.line_to(h[0]+10,h[1]+40);x.stroke();rr(x,h[0]-10,h[1]+40,90,120,14,'#F4503F');rect(x,h[0]-10,h[1]+80,90,8,'#FFC938')
    k.props=[mala]
    def fr(x,t):
        nn=int(max(0,(t-kv+.2)*14))
        for i in range(min(nn,34)):
            px=-60+(i*67)%1260;base=(20,48,70)[i%3];a=base;b={20:90,48:128,70:150}[a];d={20:60,48:80,70:50}[a];u=(px+100)/1300
            py=(1-u)**3*a+3*(1-u)**2*u*(a+d+50)+3*(1-u)*u*u*(b+d)+u**3*(b-40)
            passaro(x,px,py-24,.75,t,i,cor=(('#F2C14E','#D9A532','#FFE9A8'),('#E9849A','#C25E78','#FFD3DD'),('#7FB6E0','#4E86B8','#DCEEFA'))[i%3],canta=(t*2.4+i*.3)%1<.2,e=min(1,(nn-i)*.5))
    c.frente=fr;c.som('piadeira',kv)
    c.cam=[(-1,560,1100,1.05,1),(kv,560,700,1.1,.7)]
def c05(cena):
    c=cena('05_theo','quarto_dia',6,7);kj=c.W(6,'janela')-.1;kv=c.W(6,'vazia')-.1
    d=c.ator(S_THEO,[(-1,TIM,3,.8),(.1,OLA,4,.55),(kj-.2,ad(NEU,rhx=150,rhy=-120),4,.6),(kv,ad(P(),hy=6,lhx=-120,lhy=40,rhx=120,rhy=40,sh=-10),4,.6)],300,1450,.95,face=[(-1,dict(sm=.8,ex=0)),(kj,dict(sm=.5,ex=1,yaw=.6)),(kv,dict(sm=.3,ex=0,ey=.3,mo=.3))])
    c.cam=[(-1,360,1080,1.15,1),(kj,620,820,1.35,.6),(kv,500,1000,1.1,.6)]
def c06(cena):
    c=cena('06_celular','quarto_dia',7,9);kc=c.W(7,'celular')-.1;kn=c.T(8)
    d=c.ator(S_THEO,[(-1,ad(NEU,rhx=60,rhy=-60),3,.8),(kn,ad(NEU,hy=8,rhx=50,rhy=-40,lhx=40,lhy=-20),3,.8)],540,1450,.95,props=[celular2(lambda t:'jogo' if t>kc else 'off')],
               face=[(-1,dict(sm=.8,ex=1,yaw=.4,ey=.4)),(kn,dict(sm=1,ex=1,yaw=.4,ey=.6))])
    c.som('game',kc);c.som('game',kn+.4)
    c.cam=[(-1,540,1100,1.15,1),(kn,560,1080,1.4,.6)]
def c07(cena):
    c=cena('07_lotada','fachada',9,10);kl=c.W(9,'lotada')-.15
    c.tras=casa_vo(n=lambda t:62+8*sm((t-kl)/.4),piam=lambda t:1. if t>kl else .3);c.som('piadeira',kl)
    c.cam=[(-1,540,900,1.0,1),(kl,460,860,1.25,.8)]
def c08(cena):   # todo dia, mais um
    c=cena('08_maisum','fachada',10,11);ks=[c.W(10,'todo')-.05,c.W(10,'dia')-.05,c.W(10,'mais')-.05,c.W(10,'um')-.05]
    c.tras=casa_vo(n=lambda t:70,piam=lambda t:.5,extra=[(k,px,JB+JH*.45-12*0-6) for k,px in zip(ks,(215,320,455,560))])
    for k in ks:c.som('pop',k);c.som('piado',k+.05)
    c.cam=[(-1,400,880,2.0,1),(ks[2],400,870,2.2,.6)]
def c09(cena):   # varal, antena, vaso de arruda
    c=cena('09_lugares','fachada',11,12);kv=c.W(11,'varal')-.15;ka=c.W(11,'antena')-.15;kr=c.W(11,'arruda')-.25
    c.tras=casa_vo(n=lambda t:74,piam=lambda t:.6)
    c.cam=[(-1,560,860,1.2,1),(kv,300,640,1.7,.6),(ka,820,300,1.9,.6),(kr,610,960,2.2,.6)]
def c10(cena):   # a mae acha que e saudade do vo
    c=cena('10_mae','fachada',12,13);kv=c.W(12,'vô')-.1;ka=c.W(12,'achava')-.2
    c.tras=casa_vo(n=lambda t:78,piam=lambda t:.3)
    m=c.ator(S_MAE4,[(-1,NEU,3,.8),(kv-.3,ad(NEU,lhx=-40,lhy=90,rhx=150,rhy=-120),4,.6)],600,1490,.95,face=[(-1,dict(sm=.4,ex=-1,yaw=-.4,ey=-.5)),(kv,dict(sm=.5,ex=-1,yaw=-.4,ey=-.6,worry=.6))],semente=2)
    d=c.ator(S_THEO,[(-1,TIM,3,.8),(ka,ad(TIM,hy=6,tilt=.12),3,.8)],420,1500,.92,face=[(-1,dict(ex=-1,yaw=-.4,ey=-.6)),(ka,dict(ex=-1,yaw=-.4,ey=-.6,sm=.3))])
    c.cam=[(-1,540,1050,1.0,1),(.1,540,1080,1.06,.4)]
def c11(cena):   # bolo de fuba e ligacao de domingo
    c=cena('11_bolo','cozinha',13,14);kl=c.W(13,'liga')-.1
    vo=c.ator(S_VO,[(-1,ad(P(),lhx=-30,lhy=60,rhx=40,rhy=40),3,.8),(kl,ad(NEU,rhx=60,rhy=-60),4,.6)],540,1470,.98,props=[lambda x,J,t:t<kl and tigela(x,J,t),celular2(lambda t:'fala' if t>kl+.2 else 'off')],
               face=[(-1,dict(sm=.8,ex=1,yaw=.3,ey=.5)),(kl,dict(sm=.9,ex=1,yaw=.4,ey=.2,mo=.4))],semente=5)
    def tr(x,t):
        rr(x,760,1120,320,40,10,'#E9A45E');x.set_source_rgb(*hexc('#F2C14E'));x.move_to(800,1120);x.line_to(1000,1120);x.curve_to(990,1040,810,1040,800,1120);x.fill();x.set_source_rgba(1,1,1,.3);x.arc(900,1050,6,0,7);x.fill()
        for j in range(3):u=(t*.5+j*.33)%1;x.set_source_rgba(1,1,1,.35*(1-u));x.set_line_width(6);x.move_to(880+j*20,1030-u*120);x.curve_to(860+j*20,1000-u*120,900+j*20,980-u*120,880+j*20,950-u*120);x.stroke()
    c.tras=tr;c.som('toque',kl+.1)
    c.cam=[(-1,600,1080,1.12,1),(kl,560,1040,1.25,.6)]
def c12(cena):
    c=cena('12_vem','cozinha',14,15)
    vo=c.ator(S_VO,[(-1,ad(NEU,rhx=60,rhy=-60),3,.8)],480,1470,.98,props=[celular2(lambda t:'fala')],face=[(-1,dict(sm=1,ex=1,yaw=.4,ey=.3,mo=.5))],semente=5)
    c.frente=lambda x,t:balao(x,600,720,'Vem me ver, Theo.',t-.05,62,-1)
    c.cam=[(-1,520,1040,1.25,1),(.1,500,1010,1.4,.4)]
def c13(cena):
    c=cena('13_semana','quarto_dia',15,16)
    d=c.ator(S_THEO,[(-1,ad(NEU,rhx=60,rhy=-60,lhx=40,lhy=-30),3,.8)],540,1450,.95,props=[celular2(lambda t:'jogo')],face=[(-1,dict(sm=.5,ex=1,yaw=.4,ey=.6))])
    c.frente=lambda x,t:balao(x,520,760,'Semana que vem, vó.',t-.05,58,1);c.som('game',.2)
    c.cam=[(-1,540,1060,1.25,1),(.1,540,1040,1.35,.4)]
def c14(cena):   # um ano de "semana que vem"
    c=cena('14_ano','quarto_dia',16,17);k0=c.W(16,'um')-.1;k1=c.E(16)
    d=c.ator(S_THEO,[(-1,ad(NEU,rhx=60,rhy=-60,lhx=40,lhy=-30),3,.8)],620,1450,.95,props=[celular2(lambda t:'jogo')],face=[(-1,dict(sm=.4,ex=1,yaw=.4,ey=.6))])
    c.tras=lambda x,t:calendario(x,t,k0,k1);c.som('folhas',k0)
    c.cam=[(-1,200,470,2.3,1),(k1-.2,420,950,1.15,.8)]
def c15(cena):   # ela ligou; nao atendi
    c=cena('15_ligou','quarto_dia',17,19);kl=c.W(17,'ligou')-.2;kp=c.W(18,'partida')-.1;kn=c.W(18,'atendi')-.25
    est=lambda t:'recusa' if t>kn else ('liga' if t>kl else 'jogo')
    d=c.ator(S_THEO,[(-1,ad(NEU,rhx=60,rhy=-60,lhx=40,lhy=-30),3,.8),(kn,ad(NEU,rhx=60,rhy=-60,lhx=70,lhy=-60),5,.6)],540,1450,.95,props=[celular2(est)],
             face=[(-1,dict(sm=.5,ex=1,yaw=.4,ey=.6)),(kl+.2,dict(sm=-.2,ex=1,yaw=.4,ey=.6,worry=.5)),(kn,dict(sm=-.3,ex=1,yaw=.4,ey=.7,worry=.3))])
    c.som('toque',kl);c.som('toque',kl+.7);c.som('click',kn)
    c.cam=[(-1,540,1060,1.3,1),(kl,560,1100,1.9,.6),(kn+.3,540,1080,1.4,.7)]
def c16(cena):   # segunda: passa na frente da casa
    c=cena('16_segunda','fachada',19,20);kp=c.W(19,'frente')-.1
    c.tras=casa_vo(n=lambda t:86,piam=lambda t:.5)
    d=c.ator(S_THEO,[(-1,anda(1.8),5,.8),(kp+.3,TIM,3,.8)],pos((-.3,-60),(kp+.3,560),(99,560)),1470,.92,face=[(-1,dict(sm=.2,ex=1,yaw=.5)),(kp+.4,dict(ex=-.6,yaw=-.2,ey=-.8,mo=.4))])
    c.cam=[(-1,540,1000,1.0,1),(kp,520,1050,1.05,.6)]
def c17(cena):   # o telhado entorta
    c=cena('17_telhado','fachada',20,21);ke=c.W(20,'telhado')-.25
    c.tras=casa_vo(n=lambda t:min(NPOL,86+(t)*6),entorta=lambda t:sm((t-ke)/.7),piam=lambda t:1.);c.som('range',ke)
    d=c.ator(S_THEO,[(-1,TIM,3,.8)],560,1470,.92,face=[(-1,dict(ex=-.6,yaw=-.2,ey=-1,mo=.6,worry=.6))])
    c.treme=lambda t:.35*max(0,1-abs(t-ke-.5)/.6);c.cam=[(-1,540,900,1.02,1),(ke-.4,540,660,1.3,.6)]
def c18(cena):   # e ai eu vi
    c=cena('18_vi','fachada',21,22);kv=c.W(21,'vi')-.1
    c.tras=casa_vo(n=lambda t:NPOL,entorta=lambda t:1.,bone=lambda t:True,piam=lambda t:.3)
    c.cam=[(-1,540,1000,1.05,1),(kv,380,990,2.0,1.0)]
def c19(cena):   # bone azul, igual ao meu
    c=cena('19_bone','fachada',22,23);ki=c.W(22,'igual')-.15
    c.tras=casa_vo(n=lambda t:NPOL,entorta=lambda t:1.,bone=lambda t:True)
    d=c.ator(S_THEO,[(-1,TIM,3,.8),(ki,ad(TIM,rhx=40,rhy=-210,tilt=-.06),4,.6)],660,1470,.92,face=[(-1,dict(ex=-.6,yaw=-.2,ey=-1,mo=.6)),(ki,dict(ex=0,ey=-.3,mo=.5,worry=.8))])
    c.cam=[(-1,330,1000,3.4,1),(ki,660,1170,2.1,.7)]
def c20(cena):   # um ano de passarinho... todos eu
    c=cena('20_todos','fachada',23,24);kt=c.W(23,'todos')-.2
    c.tras=casa_vo(n=lambda t:NPOL,entorta=lambda t:1.,bone=lambda t:True,vira=lambda t:t-kt)
    d=c.ator(S_THEO,[(-1,ad(TIM,tilt=.1),3,.8)],560,1470,.92,face=[(-1,dict(ex=0,ey=-.6,worry=1,sm=-.3)),(kt,dict(ex=0,ey=-.4,worry=1,lag=1,sm=-.5))])
    c.cam=[(-1,540,960,1.0,1),(kt,560,1150,1.3,.8)]
def c21(cena):   # bati na porta
    c=cena('21_porta','fachada',24,25);kb=c.W(24,'bati')-.1
    c.tras=casa_vo(n=lambda t:NPOL,entorta=lambda t:1.,bone=lambda t:True)
    BATE=ad(NEU,lean=.05,rhx=110,rhy=-150);BATE2=ad(NEU,lean=.08,rhx=140,rhy=-140)
    d=c.ator(S_THEO,[(-1,TIM,3,.8),(kb-.2,BATE,6,.6),(kb,BATE2,8,.5),(kb+.18,BATE,8,.5),(kb+.36,BATE2,8,.5),(kb+.6,TIM,3,.8)],660,1470,.92,face=[(-1,dict(ex=1,yaw=.5,worry=.8,ey=.3))])
    c.som('toc',kb+.05);c.som('toc',kb+.41)
    c.cam=[(-1,760,1100,1.3,1),(.1,780,1110,1.4,.4)]
def c22(cena):   # a vo abre com a mao suja de fuba
    c=cena('22_fuba','fachada',25,26);ka=c.W(25,'abriu')-.2;kf=c.W(25,'fubá')-.3
    c.tras=casa_vo(n=lambda t:NPOL,entorta=lambda t:1.,bone=lambda t:True)
    def porta(x,t):
        u=sm((t-ka)/.3);rect(x,770,790,230,548,(.18,.1,.12));x.save();x.translate(770,790);x.scale(max(.05,1-u),1);rect(x,0,0,230,548,'#C0563F');rect(x,20,30,190,220,'#A9452F');rect(x,20,280,190,240,'#A9452F');x.restore()
    c.meio=porta
    vo=c.ator(S_VO,[(-1,NEU,3,.8),(kf,ad(NEU,rhx=150,rhy=-60),4,.6)],885,1440,.95,props=[fuba_mao()],face=[(-1,dict(sm=.2,ex=-1,yaw=-.4,ey=.3,mo=.5)),(ka+.6,dict(sm=1,ex=-1,yaw=-.4,ey=.2,lag=.4))],vis=lambda t:t>ka+.15,semente=5)
    d=c.ator(S_THEO,[(-1,TIM,3,.8)],620,1480,.92,face=[(-1,dict(ex=1,yaw=.5,worry=.8,ey=.3)),(ka+.4,dict(ex=1,yaw=.5,worry=.6,sm=.2,ey=.4))])
    c.ordem=[vo,d];c.som('porta_abre',ka)
    c.cam=[(-1,760,1100,1.3,1),(kf,800,1120,1.55,.6)]
def c23(cena):   # abraco
    c=cena('23_abraco','fachada',26,27);kb=c.W(26,'barulho')-.2
    c.tras=casa_vo(n=lambda t:NPOL,entorta=lambda t:1.,bone=lambda t:True)
    c.meio=lambda x,t:rect(x,770,790,230,548,(.18,.1,.12))
    vo=c.ator(S_VO,[(-1,ad(P(),hy=20,lean=-.1,tilt=-.1,lhx=-150,lhy=30,rhx=-40,rhy=60),4,.7)],840,1440,.95,props=[fuba_mao()],face=[(-1,dict(fecha=1,sm=1,lag=.6))],semente=5)
    d=c.ator(S_THEO,[(-1,ad(P(),hy=6,lean=.12,tilt=.12,lhx=60,lhy=30,rhx=140,rhy=20),4,.7)],740,1470,.92,face=[(-1,dict(fecha=1,sm=.8,ex=1,yaw=.5))])
    c.ordem=[vo,d];c.som('asas',kb)
    c.cam=[(-1,780,1150,1.5,1),(.1,780,1150,1.65,.3)]
def c24(cena):   # revoada
    c=cena('24_voo','fachada',27,28);kv=c.W(27,'levantou')-.25
    c.tras=casa_vo(n=lambda t:NPOL,entorta=lambda t:1-sm((t-kv-.4)/.5),bone=lambda t:True,voo=kv);c.som('revoada',kv)
    c.treme=lambda t:.3*max(0,1-abs(t-kv-.2)/.5);c.cam=[(-1,540,960,1.0,1),(kv,540,820,1.05,.6)]
def c25(cena):   # ficou so um
    c=cena('25_um','fachada',28,29)
    c.tras=casa_vo(n=lambda t:0,so_vo=0);c.som('piado',.4)
    c.cam=[(-1,400,980,3.2,1),(.1,400,985,3.6,.3)]
def c26(cena):   # esse e do vo, esse pode ficar
    c=cena('26_vo','fachada',29,30);kf=c.W(29,'ficar')-.3
    c.tras=casa_vo(n=lambda t:0,so_vo=0);c.meio=lambda x,t:rect(x,770,790,230,548,(.18,.1,.12))
    vo=c.ator(S_VO,[(-1,ad(NEU,lhx=-150,lhy=-40),4,.6)],720,1450,.95,props=[fuba_mao()],face=[(-1,dict(sm=.9,ex=-1,yaw=-.5,ey=-.3))],semente=5)
    d=c.ator(S_THEO,[(-1,TIM,3,.8),(kf,ad(NEU,lhx=-60,lhy=40,rhx=120,rhy=40),4,.6)],580,1480,.92,face=[(-1,dict(sm=.6,ex=-1,yaw=-.5,ey=-.3)),(kf,dict(sm=1,ex=1,yaw=.5,ey=.2))])
    c.cam=[(-1,520,1040,1.3,1),(.1,540,1060,1.4,.4)]
def c27(cena):   # botao: acordo com um piado
    c=cena('27_quarto','quarto_dia',30,32);kp=c.W(30,'piado')-.15;kj=c.T(31)
    d=davi_deitado(c,[(-1,dict(fecha=1,sm=.2)),(kp+.1,dict(fecha=0,ex=-.6,ey=-.6,worry=.5,mo=.3))])
    c.frente=lambda x,t:t>kp+.3 and passaro(x,620,808,1.4,t,42,cor=VERDE,oculos=True,avental=True,fuba=.8,canta=t<kp+1.2)
    c.som('piado',kp);c.som('piado',kp+.5)
    c.cam=[(-1,620,1260,1.4,1),(kj,620,880,1.6,.7)]
def c28(cena):   # close no passarinho de oculos e avental, sujo de fuba (emenda no 1o quadro)
    c=cena('28_botao','quarto_dia',32,None);kf=c.W(33,'fubá')-.2
    def fr(x,t):
        passaro(x,620,808,1.4,t,42,cor=VERDE,oculos=True,avental=True,fuba=.8,canta=kf-.2<t<kf+.4)
        if t>kf:
            for j in range(14):u=t-kf;an=j*.45;x.set_source_rgba(1,1,.95,max(0,.9-u*.8));x.arc(620+math.cos(an)*(40+u*170),780+math.sin(an)*(20+u*90)+u*u*80,4,0,7);x.fill()
    c.frente=fr;c.som('piado',kf);c.som('puf',kf+.05)
    c.cam=[(-1,620,800,2.6,1),(kf,630,795,3.0,.6)]
def monta():
    C_=[]
    def cena(nome,bg,i,ate,adi=.10):
        t0=0 if i==0 else I(i)-adi;t1=FIM if ate is None else I(ate)-adi;c=Cena(nome,bg,round(t0*FPS)/FPS,round(t1*FPS)/FPS);C_.append(c);return c
    cena.C_=C_
    for i in range(1,29):globals()['c%02d'%i](cena)
    C_.sort(key=lambda c:c.t0)
    for a,b in zip(C_,C_[1:]):a.t1=b.t0;a.d=a.t1-a.t0
    return C_
