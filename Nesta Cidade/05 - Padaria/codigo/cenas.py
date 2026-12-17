# Na minha cidade #05 - "A padaria do Seu Jorge vende o dia de ontem": cenas alinhadas pelas falas (roteiro.FAL / tempos.json)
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
        s.alfa=k.pop('alfa',0)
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
# ================= #05 "A padaria do Seu Jorge vende o dia de ontem" =================
S_MAJU=esp(th=108,ca=106,to=120,sw=46,ua=88,fa=86,lw=1.,hs=1.02,hair='rabo',cab='#2B1A1F',cab2='#4A2C2E',top='#F28C28',top2='#C96A16',baixo='saia',bc='#3A6EA5',bc2='#2C5580',tenis='#FFFFFF',barra='#F28C28',sol=False,brinco=True,olho=1.05,sobr=8,pele='#8A5132',pele2='#A9683F',meia='#FFFFFF')
S_MAJUF=dict(S_MAJU,top='#F2A7C3',top2='#D9809F',bc='#F2A7C3',bc2='#D9809F',estampa='estrelas',barra='#FFFFFF')   # vestido da festa
S_VIG=dict(S_PAI,hair='bone',bonec='#1F2E4F',bonec2='#14203A',top='#2E4A7A',top2='#20365C',bc='#1F2E4F',bc2='#14203A',barra='#2E4A7A',tenis='#1A1A22',barba=False)
S_JOR=esp(th=150,ca=146,to=170,sw=92,ua=116,fa=110,lw=1.6,hs=.9,hair='bone',bonec='#FFFFFF',bonec2='#E3E3E3',cab='#D9D3DE',cab2='#B4AABF',top='#FFFFFF',top2='#E3E8EE',baixo='calca',bc='#5A4A3A',bc2='#433628',tenis='#3A2A22',barra='#FFFFFF',sol=False,bigode=True,brinco=False,olho=.85,sobr=12,pele='#E0A57C',pele2='#F0BE98',avental='#F7F1E3')
def danca(v=1.):
    def f(t):s=math.sin(t*7*v);return ad(P(),hy=6+8*abs(s),tilt=.14*s,lean=.05*s,lhx=-120,lhy=-80+40*s,rhx=120,rhy=-80-40*s,lfx=-34+22*s,rfx=34+22*s)
    return f
def agacha(v=1.4):
    def f(t):u=(1-math.cos(2*math.pi*v*t))/2;return ad(P(),hy=10+80*u,lean=.06*u,lhx=-120,lhy=40,rhx=120,rhy=40,lfx=-56-24*u,rfx=56+24*u,sh=-4)
    return f
def pula(v=1.6):
    def f(t):u=abs(math.sin(math.pi*v*t));return ad(P(),hy=-140*u+10,lhx=-120,lhy=-60-60*u,rhx=120,rhy=-60-60*u,lfx=-30,rfx=30,lfy=-30*u,rfy=-30*u)
    return f
SEGURA=ad(NEU,lhx=-40,lhy=60,rhx=40,rhy=60)   # cofrinho na frente da barriga
PEDE=ad(NEU,lean=.04,lhx=-30,lhy=40,rhx=150,rhy=-20)
ACENA=ad(P(),tilt=-.15,lhx=-74,lhy=160,rhx=128,rhy=-90)
def pacote(lab='ONTEM',mao=1,k=1.,abre=None):
    def f(x,J,t):
        h=J['arms'][mao][2];x.save();x.translate(h[0],h[1]+6);x.scale(k,k);x.rotate(.08)
        x.set_source_rgb(*hexc('#D9B27C'));x.move_to(-44,-6);x.line_to(44,-6);x.line_to(40,96);x.line_to(-40,96);x.close_path();x.fill()
        rect(x,-44,-14,88,14,'#C49A62');txt(x,lab,0,46,22,'#7A4A2A')
        if abre and abre(t)>0:
            u=abre(t);x.set_operator(C.OPERATOR_ADD);g=C.RadialGradient(0,-10,4,0,-10,180*u);g.add_color_stop_rgba(0,1,.8,.45,.8*u);g.add_color_stop_rgba(1,1,.8,.45,0);x.set_source(g);x.arc(0,-10,180*u,0,7);x.fill();x.set_operator(C.OPERATOR_OVER)
        x.restore()
    return f
def porquinho(x,cx,cy,k=1.,t=0,mexe=0.):
    x.save();x.translate(cx,cy);x.rotate(.12*mexe*math.sin(t*30));x.scale(k,k)
    x.set_source_rgb(*hexc('#F2A7C3'));elip(x,0,0,62,46);x.fill();elip(x,52,-6,22,20);x.fill()
    x.set_source_rgb(*hexc('#D9809F'));elip(x,66,-4,10,9);x.fill();x.set_source_rgb(.3,.1,.15);x.arc(63,-6,2.5,0,7);x.arc(69,-3,2.5,0,7);x.fill();x.arc(44,-18,4,0,7);x.fill()
    x.set_source_rgb(*hexc('#D9809F'));x.move_to(34,-34);x.line_to(46,-58);x.line_to(54,-30);x.close_path();x.fill()
    for a in(-36,-8,18,40):rect(x,a,34,14,22,'#D9809F')
    rect(x,-18,-46,36,7,(.3,.1,.15));x.set_source_rgba(1,1,1,.35);elip(x,-20,-16,22,10,-.3);x.fill();x.restore()
def cofre_maos(mexe=lambda t:0.):
    def f(x,J,t):(_,_,l),(_,_,r)=J['arms'];porquinho(x,(l[0]+r[0])/2,(l[1]+r[1])/2+10,.9,t,mexe(t))
    return f
def cracha_desenho(x,cx,cy,k=1.,rot=0.):
    x.save();x.translate(cx,cy);x.rotate(rot);x.scale(k,k)
    rr(x,-30,-40,60,80,6,'#FFFFFF');rect(x,-30,-40,60,16,'#2E4A7A');rect(x,-22,-18,20,24,'#C9D6E8');x.set_source_rgb(*hexc('#7C4629'));x.arc(-12,-10,6,0,7);x.fill()
    for j in range(3):rect(x,4,-16+j*8,20,4,'#9AA6B8')
    txt(x,'VIGIA',0,22,13,'#2E4A7A');x.restore()
def cracha(x,J,t):
    n=J['neck'];h=J['hip'];cx=lerp(n[0],h[0],.42);cy=lerp(n[1],h[1],.42)
    x.set_source_rgb(*hexc('#3FA7D6'));x.set_line_width(4);x.move_to(n[0]-16,n[1]+4);x.line_to(cx,cy-38);x.line_to(n[0]+16,n[1]+4);x.stroke();cracha_desenho(x,cx,cy,.9)
def moeda(x,cx,cy,k=1.,t=0,gira=1.):
    w=abs(math.cos(t*9*gira))*k if gira else k;x.set_source_rgb(*hexc('#D9A532'));elip(x,cx,cy,22*w+2,22*k);x.fill();x.set_source_rgb(*hexc('#FFD76B'));elip(x,cx,cy,16*w+1,16*k);x.fill()
def prateleira(x,esg=False,t=0,ke=99):
    """prateleira dos dias (atras do balcao): SEG..DOM; sabado vira ESGOTADO"""
    rect(x,640,820,520,18,'#8A5A3A');rect(x,640,838,520,6,(.3,.15,.1),.35)
    for i,d in enumerate(('SEG','TER','QUA','QUI','SEX','SÁB','DOM')):
        cx=676+i*72
        if d=='SÁB' and esg:continue
        x.set_source_rgb(*hexc('#D9B27C'));x.move_to(cx-28,816);x.line_to(cx+28,816);x.line_to(cx+25,730);x.line_to(cx-25,730);x.close_path();x.fill();rect(x,cx-28,722,56,10,'#C49A62');txt(x,d,cx,776,16,'#7A4A2A')
    if esg:
        u=sm((t-ke)/.25);cx=676+5*72;x.save();x.translate(cx,770);x.rotate(-.25);x.scale(.6+.4*u,.6+.4*u);rr(x,-70,-22,140,44,8,'#F4503F',u);txt(x,'ESGOTADO',0,0,22,'#FFFFFF',u);x.restore()
def sino(x,t,kt=-9):
    a=.5*math.exp(-max(0,t-kt)*3)*math.sin((t-kt)*22) if t>kt else 0;x.save();x.translate(150,440);x.rotate(a);x.set_source_rgb(*hexc('#E9B44C'));x.move_to(-26,60);x.curve_to(-26,10,-16,0,0,0);x.curve_to(16,0,26,10,26,60);x.close_path();x.fill();x.arc(0,66,8,0,7);x.fill();x.restore()
def placa_fiado(x,t,k):
    if t<k:return
    u=sm((t-k)/.3);x.save();x.translate(320,820);x.rotate(-.05+.04*math.exp(-(t-k)*3)*math.sin((t-k)*14));x.scale(1.3*u,1.3*u)
    x.set_source_rgba(.3,.2,.2,.7);x.set_line_width(3);x.move_to(-60,-160);x.line_to(-90,-60);x.move_to(60,-160);x.line_to(90,-60);x.stroke()
    rr(x,-180,-60,360,130,10,'#FFF3DC');rect(x,-180,-60,360,10,'#C0563F');txt(x,'FIADO',0,-12,46,'#C0563F');txt(x,'SÓ AMANHÃ',0,40,40,'#2B1A3F');x.restore()
def bolo(x,cx,cy,k=1.,vela=False,t=0,sepia=False):
    x.save();x.translate(cx,cy);x.scale(k,k)
    rr(x,-120,-10,240,24,10,'#FFFFFF');rr(x,-100,-110,200,100,16,'#5A2E1E');rr(x,-100,-110,200,26,12,'#7A3E28')
    for j in range(8):x.set_source_rgb(*hexc('#3A1C12'));x.arc(-84+j*24,-112,9,0,7);x.fill()
    for j in range(16):x.set_source_rgb(*hexc(('#FFC938','#F4503F','#3FA7D6','#FFFFFF')[j%4]));x.arc(-90+j*12,-70+18*math.sin(j*1.7),3,0,7);x.fill()
    if vela:
        rect(x,-6,-170,12,58,'#3FA7D6');txt(x,'9',0,-150,22,'#FFFFFF');f=1+.12*math.sin(t*23)
        x.set_operator(C.OPERATOR_ADD);g=C.RadialGradient(0,-186,2,0,-186,120);g.add_color_stop_rgba(0,1,.8,.4,.55);g.add_color_stop_rgba(1,1,.6,.3,0);x.set_source(g);x.arc(0,-186,120,0,7);x.fill();x.set_operator(C.OPERATOR_OVER)
        x.set_source_rgb(1,.75,.25);x.move_to(0,-208*f+20);x.curve_to(10,-186,8,-176,0,-174);x.curve_to(-8,-176,-10,-186,0,-208*f+20);x.fill()
    x.restore()
def mesa_festa(x):rr(x,180,1180,560,36,10,'#FFFFFF');rect(x,200,1216,520,120,'#F4503F',.85);[rect(x,200+i*52,1216,26,120,'#FFFFFF',.5) for i in range(10)]
def cadeira(x,cx,cy,k=1.,co='#3FA7D6'):
    x.save();x.translate(cx,cy);x.scale(k,k);rect(x,-60,-230,16,230,co);rect(x,44,-230,16,230,co);rr(x,-64,-250,128,90,10,co);rr(x,-70,-110,140,22,8,co);rect(x,-60,-90,14,90,co);rect(x,46,-90,14,90,co);x.restore()
def sepia(k):
    """efeito 'dia comprado': desbota, esquenta e passa listras de fita"""
    def f(x,t):
        a=k(t) if callable(k) else k
        if a<=.002:return
        x.save();x.set_operator(C.OPERATOR_HSL_SATURATION);x.set_source_rgba(.5,.5,.5,a*.8);x.rectangle(-400,-400,1900,2800);x.fill()
        x.set_operator(C.OPERATOR_SOFT_LIGHT);x.set_source_rgba(.9,.62,.3,a*.9);x.rectangle(-400,-400,1900,2800);x.fill();x.set_operator(C.OPERATOR_OVER)
        for j in range(3):yy=(t*620+j*830)%2500-300;x.set_source_rgba(1,.95,.85,.07*a);x.rectangle(-400,yy,1900,22);x.fill()
        x.restore()
    return f
def noite(c,lamp=((540,700,900,.9),)):
    c.escuro=lambda t:.55;c.luzes=lambda t:list(lamp)
# ================= CENAS =================
def c01(cena):   # vitrine: ONTEM 2,50 (o fim emenda aqui)
    c=cena('01_regra','padaria',0,2);kp=c.W(1,'metade')-.1;ki=c.W(1,'igual')-.1
    c.tras=lambda x,t:prateleira(x,t=t)
    j=jorge(c,[(-1,ad(NEU,rhx=150,rhy=-100),4,.6),(kp,NEU,3,.8)],[(-1,dict(sm=.8,ex=-1,yaw=-.4,ey=-.3))],x=780)
    c.frente=lambda x,t:pacote_balcao(x,t,ki)
    c.som('sino',.15);c.som('sino',ki)
    c.cam=[(-1,560,760,1.3,1),(kp,600,820,1.4,.9),(ki,700,940,1.4,.7)]
def pacote_balcao(x,t,ki):
    if t<ki:return
    u=sm((t-ki)/.3);x.save();x.translate(620,1074);x.scale(u*1.3,u*1.3);x.set_source_rgb(*hexc('#D9B27C'));x.move_to(-60,0);x.line_to(60,0);x.line_to(54,-130);x.line_to(-54,-130);x.close_path();x.fill();rect(x,-60,-140,120,14,'#C49A62');txt(x,'ONTEM',0,-66,28,'#7A4A2A');x.restore()
def c02(cena):   # Tonhao treina perna duas vezes (dentro do ontem)
    c=cena('02_tonhao','academia',2,3);kd=c.W(2,'duas')-.1;ka=c.W(2,'ele')-.2
    ton=c.ator(S_TON,[(-1,ad(PEITO,rhx=110,rhy=-40),4,.6),(ka,agacha(1.5),3,.8)],540,1480,.86,props=[lambda x,J,t:t<ka and pacote(mao=1,abre=lambda t:sm((t-ka+.5)/.4))(x,J,t)],
               face=[(-1,dict(sm=.8,ex=1,yaw=.3)),(ka,dict(bravo=.6,sm=.4,blush=1)),(kd,dict(bravo=.9,worry=.8,lag=.6,sm=-.2))])
    c.pos=sepia(lambda t:sm((t-ka+.2)/.3));c.flash=lambda t:max(0,.8-abs(t-ka+.1)*5)
    c.som('rebobina',ka-.2)
    c.cam=[(-1,540,1060,1.1,1),(ka,540,1080,1.2,.6),(kd,540,1000,1.45,.7)]
def c03(cena):   # Dona Neuza ve o capitulo de ontem e chora igual
    c=cena('03_neuza','casa',3,5);kf=c.W(4,'final')-.1;kc=c.W(4,'chora')-.15
    neu=c.ator(S_NEU,[(-1,ad(NEU,rhx=60,rhy=-30),3,.8),(kf,ad(NEU,lhx=-30,lhy=60,rhx=40,rhy=-150),4,.6),(kc,ad(P(),hy=14,tilt=.1,lhx=-40,lhy=-110,rhx=40,rhy=-110),4,.6)],540,1430,.96,props=[lambda x,J,t:t<kf and pacote(mao=1)(x,J,t)],
               face=[(-1,dict(sm=.6,ex=0,ey=.6)),(kf,dict(sm=.4,ey=.6,bravo=.3)),(kc,dict(worry=1,lag=1,ey=.6,sm=-.6,mo=.5,fecha=.3))])
    c.frente=lambda x,t:tv_costas(x,t);c.pos=sepia(.75)
    c.cam=[(-1,540,1100,1.1,1),(kc,540,1020,1.5,.7)]
def c04(cena):   # eu sou a Maju, da Vila Sossego
    c=cena('04_maju','muro_dia',5,6);kv=c.W(5,'vila')-.1
    def placa(x,t):
        u=sm((t-kv)/.3);x.save();x.translate(730,720);x.rotate(.04);x.scale(.4+.35*u,.4+.35*u);rect(x,-10,0,20,500,'#6F7F95');rr(x,-210,-70,420,120,14,'#2F8F7E',u);txt(x,'VILA SOSSEGO',0,-10,46,'#FFFFFF',u);x.restore()
    c.tras=placa
    m=c.ator(S_MAJU,[(-1,ACENA,4,.55),(kv,ad(NEU,rhx=150,rhy=-100),4,.6)],400,1470,1.05,face=[(-1,dict(sm=1,ex=0)),(kv,dict(sm=.9,ex=1,yaw=.5,ey=-.3))],semente=4)
    c.cam=[(-1,420,1080,1.35,1),(kv,560,950,1.05,.7)]
def c05(cena):   # juntando moeda no cofrinho
    c=cena('05_cofre','quarto_dia',6,7);kn=c.W(6,'aniversário')-.2
    m=c.ator(S_MAJU,[(-1,SEGURA,3,.8)],540,1460,1.05,props=[cofre_maos(lambda t:1. if t>.3 else 0)],face=[(-1,dict(sm=.8,ey=.6)),(kn,dict(sm=1,ex=1,yaw=.4,ey=-.4,blush=.8))],semente=4)
    def fr(x,t):
        if kn<t:
            u=sm((t-kn)/.4);x.save();x.translate(760,720);x.scale(u,u);x.set_source_rgba(1,1,1,.92);elip(x,0,0,190,120);x.fill()
            for j,(a,b) in enumerate(((-150,110),(-176,150))):x.arc(a,b,16-j*5,0,7);x.fill()
            bolo(x,0,60,.75);x.restore()
    c.frente=fr;c.som('moedas',.3);c.som('moedas',1.)
    c.cam=[(-1,540,1180,1.35,1),(kn,640,1000,1.15,.7)]
def c06(cena):   # a festa: bolo, pula-pula, vo dancando
    c=cena('06_festa','festa',7,8);kp=c.W(7,'pula')-.1;kv=c.W(7,'vó')-.1
    c.tras=lambda x,t:(mesa_festa(x),bolo(x,460,1180,1.))
    k1=c.ator(S_K1,[(-1,pula(1.7),5,.7)],900,1300,.7,chao=False,face=[(-1,dict(sm=1,ex=-.6))],semente=6)
    m=c.ator(S_MAJUF,[(-1,pula(1.5),5,.7)],1040,1300,.72,chao=False,face=[(-1,dict(sm=1,ex=-.6,mo=.6))],semente=4)
    vo=c.ator(S_VO,[(-1,danca(.9),5,.7)],300,1520,.95,face=[(-1,dict(sm=1,fecha=.6,ex=1))],semente=5)
    c.som('boing',kp);c.som('boing',kp+.6);c.som('boing',kp+1.2)
    c.cam=[(-1,460,1050,1.55,1),(kp,900,1050,1.4,.6),(kv,360,1180,1.35,.6)]
def c07(cena):   # so faltou o meu pai: a cadeira vazia
    c=cena('07_cadeira','festa',8,9);kp=c.W(8,'pai')-.15
    c.tras=lambda x,t:(mesa_festa(x),bolo(x,460,1180,1.),cadeira(x,860,1500,1.,'#3FA7D6'))
    m=c.ator(S_MAJUF,[(-1,TIM,3,.8)],560,1520,1.,face=[(-1,dict(sm=.2,ex=1,yaw=.5,ey=.2)),(kp,dict(sm=-.3,ex=1,yaw=.5,ey=.3,worry=.7))],semente=4)
    def balao_cad(x,t):
        if t>kp:
            u=sm((t-kp)/.3);x.save();x.translate(860,1160);x.scale(2.2*u,2.2*u);rr(x,-80,-40,160,80,20,'#FFFFFF');txt(x,'PAI',0,0,46,'#2E4A7A');x.restore()
    c.frente=balao_cad
    c.cam=[(-1,640,1150,1.15,1),(kp,820,1250,1.5,.8)]
def c08(cena):   # ele e vigia; "Desculpa, filha. Plantao."
    c=cena('08_vigia','casa',9,11);kn=c.W(9,'noite')-.1;kd=c.T(10)
    p=c.ator(S_VIG,[(-1,NEU,3,.8),(kd,ad(NEU,tilt=-.08,rhx=60,rhy=-170),4,.6)],720,1440,.95,props=[cracha],face=[(-1,dict(sm=.2,ex=-1,yaw=-.4,worry=.6)),(kd,dict(sm=-.1,ex=-1,yaw=-.4,worry=1,ey=.2))],semente=8)
    m=c.ator(S_MAJUF,[(-1,TIM,3,.8),(kd+.6,CRUZ,4,.6)],330,1480,1.,face=[(-1,dict(sm=0,ex=1,yaw=.5,ey=-.3,worry=.5)),(kd+.6,dict(bravo=.8,ex=-1,yaw=-.6,ey=.2))],semente=4)
    c.frente=lambda x,t:kd-.05<=t and balao(x,580,640,'Desculpa, filha. Plantão.',t-kd+.05,46,1)
    noite(c,((720,900,800,.95),(330,1000,600,.8)))
    c.cam=[(-1,560,1050,1.05,1),(kn,700,1000,1.25,.7),(kd,620,1000,1.12,.7)]
def c09(cena):   # eu nem respondi
    c=cena('09_nem','casa',11,12)
    m=c.ator(S_MAJUF,[(-1,CRUZ,4,.6)],520,1480,1.,face=[(-1,dict(bravo=1,ex=-1,yaw=-.7,ey=.3,sm=-.4))],semente=4)
    c.meio=lambda x,t:rect(x,840,560,300,778,(.15,.1,.1),.0)
    c.som('porta_fecha',.4);noite(c,((520,1000,700,.9),))
    c.cam=[(-1,520,1120,1.5,1),(.1,520,1100,1.7,.5)]
def c10(cena):   # a semana inteira juntando moeda
    c=cena('10_moedas','quarto_dia',12,14);kl=c.W(13,'lanche')-.1;kt=c.W(13,'troco')-.1;ks=c.W(13,'sofá')-.2
    m=c.ator(S_MAJU,[(-1,SEGURA,3,.8)],540,1460,1.05,props=[cofre_maos(lambda t:.6)],face=[(-1,dict(sm=.6,ey=.6,bravo=.3)),(kl,dict(sm=.9,ey=.6))],semente=4)
    def fr(x,t):
        calendario_sem(x,t,0,kl)
        for j,k in enumerate((kl,kt,ks)):
            if k<t<k+.7:u=(t-k)/.7;moeda(x,540+(j-1)*80*(1-u),700+u*560,1.3,t)
    c.frente=fr
    for k in(kl,kt,ks):c.som('moedas',k+.5)
    c.cam=[(-1,540,1100,1.2,1),(kl,540,1150,1.4,.6)]
def calendario_sem(x,t,a,b):
    u=min(1,max(0,(t-a)/max(.1,b-a)));n=int(u*6)
    x.save();x.translate(250,560);x.scale(1.3,1.3);rr(x,-90,-70,180,150,8,'#FFFFFF');rect(x,-90,-70,180,34,'#F4503F');txt(x,'SEMANA',0,-53,22,'#FFFFFF')
    for j,d in enumerate('STQQSS'):
        txt(x,d,-70+j*28,-10,18,'#2B1A3F')
        if j<n:x.set_source_rgb(*hexc('#F4503F'));x.set_line_width(4);x.move_to(-80+j*28,10);x.line_to(-60+j*28,40);x.move_to(-60+j*28,10);x.line_to(-80+j*28,40);x.stroke()
    x.restore()
def maju_bal(c,seq,face,props=(),x=300):
    return c.ator(S_MAJU,seq,x,1500,1.05,face=face,props=list(props),semente=4)
def jorge(c,seq,face,x=820,props=()):
    j=c.ator(S_JOR,seq,x,1290,.98,face=face,props=list(props),semente=9,chao=False);j.depois=lambda x_,t:balcao(x_,t);return j
def c11(cena):   # na sexta, eu fui na padaria
    c=cena('11_sexta','padaria',14,15);ke=.15
    c.tras=lambda x,t:(prateleira(x,t=t),sino(x,t,ke+.25))
    j=jorge(c,[(-1,NEU,3,.8)],[(-1,dict(sm=.5,ex=-1,yaw=-.4))])
    m=c.ator(S_MAJU,[(-1,anda(1.8),5,.8),(c.d-.5,SEGURA,3,.8)],pos((0,-60),(c.d-.4,300),(99,300)),1500,1.05,props=[cofre_maos()],face=[(-1,dict(sm=.8,ex=1,yaw=.5,bravo=.3))],semente=4)
    c.ordem=[j,m];c.som('sino',ke+.25)
    c.cam=[(-1,420,1000,1.0,1),(.4,480,1050,1.05,.7)]
def c12(cena):   # "Seu Jorge, um sabado, por favor"
    c=cena('12_pede','padaria',15,16);ks=c.W(15,'sábado')-.1
    c.tras=lambda x,t:prateleira(x,t=t)
    j=jorge(c,[(-1,NEU,3,.8)],[(-1,dict(sm=.6,ex=-1,yaw=-.4,ey=.4))])
    def cofre_balcao(x,t):
        if t>ks:porquinho(x,470,1050,1.)
    m=maju_bal(c,[(-1,SEGURA,3,.8),(ks,PEDE,4,.6)],[(-1,dict(sm=.9,ex=1,yaw=.5,ey=-.5,blush=.6))],props=[lambda x,J,t:t<ks and cofre_maos()(x,J,t)])
    c.ordem=[j,m];c.frente=cofre_balcao;c.som('moedas',ks+.1)
    c.cam=[(-1,520,1050,1.1,1),(ks,560,1060,1.2,.6)]
def c13(cena):   # "Esse esgotou."
    c=cena('13_esgotou','padaria',16,17)
    c.tras=lambda x,t:prateleira(x,True,t,.15)
    j=jorge(c,[(-1,ad(NEU,rhx=170,rhy=-110),4,.6)],[(-1,dict(sm=-.1,ex=1,yaw=.5,ey=-.3,worry=.4))],x=600)
    c.frente=lambda x,t:balao(x,560,560,'Esse esgotou.',t-.1,56,1);c.ordem=[j];c.som('carimbo',.15)
    c.cam=[(-1,760,900,1.3,1),(.2,800,860,1.4,.5)]
def c14(cena):   # "Esgotou? O dia era meu!"
    c=cena('14_meu','padaria',17,18);km=c.W(17,'meu')-.15
    c.tras=lambda x,t:prateleira(x,True,t,-9)
    j=jorge(c,[(-1,NEU,3,.8)],[(-1,dict(sm=0,ex=-1,yaw=-.4,worry=.6))])
    m=maju_bal(c,[(-1,TIM,3,.8),(km-.3,GRITO,5,.5)],[(-1,dict(ex=1,yaw=.5,worry=.8,mo=.6)),(km-.3,dict(bravo=1,ex=1,yaw=.5,mo=1,blush=1))])
    c.ordem=[j,m];c.treme=lambda t:.3*max(0,1-abs(t-km)/.4)
    c.cam=[(-1,360,1080,1.5,1),(km,330,1060,1.75,.5)]
def c15(cena):   # "Tem um fregues que compra ele toda manha. Chega de uniforme, cheirando a cafe."
    c=cena('15_fregues','padaria',18,20);ku=c.W(19,'uniforme')-.15;kc=c.W(19,'café')-.2
    c.tras=lambda x,t:prateleira(x,True,t,-9)
    j=jorge(c,[(-1,ad(NEU,rhx=60,rhy=-60),3,.8),(ku,ad(NEU,lhx=-150,lhy=-40),4,.6)],[(-1,dict(sm=.4,ex=-1,yaw=-.5,ey=.3)),(ku,dict(sm=.6,ex=-1,yaw=-.6,ey=-.2,fecha=.4))])
    # lembranca do Seu Jorge: um vigia de costas, desbotado, na porta
    v=c.ator(S_VIG,[(-1,anda(1.4),5,.8),(ku+.8,NEU,3,.8)],pos((ku-.3,-120),(ku+.8,120),(99,120)),1480,.9,props=[cracha],face=[(-1,dict(ex=1,yaw=.5))],semente=8,alfa=.5,vis=lambda t:t>ku-.3)
    def cafe(x,t):
        if t>kc:
            for i in range(3):u=(t*.6+i*.33)%1;x.set_source_rgba(1,1,1,.4*(1-u));x.set_line_width(6);x.move_to(150+i*20,1000-u*160);x.curve_to(130+i*20,960-u*160,170+i*20,940-u*160,150+i*20,900-u*160);x.stroke()
    c.frente=cafe;c.ordem=[v,j]
    c.cam=[(-1,800,1000,1.3,1),(ku,460,1000,1.05,.8)]
def c16(cena):   # ai eu vi, esquecido no balcao, o cracha do meu pai
    c=cena('16_cracha','padaria',20,21);kv=c.W(20,'vi')-.1;kc=c.W(20,'crachá')-.2
    c.tras=lambda x,t:prateleira(x,True,t,-9)
    c.meio=lambda x,t:(balcao(x,t),cracha_desenho(x,640,1060,1.6,.2))
    m=maju_bal(c,[(-1,TIM,3,.8),(kc,ad(TIM,rhx=60,rhy=-150,tilt=-.05),4,.6)],[(-1,dict(ex=1,yaw=.5,ey=.4,worry=.6)),(kc,dict(ex=1,yaw=.5,ey=.5,worry=1,mo=.5))],x=330)
    c.cam=[(-1,420,1060,1.4,1),(kv,560,1050,1.6,.8),(kc,640,1060,3.2,1.0)]
def c17(cena):   # ele comprava o meu aniversario todo dia: o pai transparente na festa
    c=cena('17_ontem','festa',21,23);kp=c.W(22,'perdeu')-.2
    c.tras=lambda x,t:(mesa_festa(x),bolo(x,460,1180,1.),cadeira(x,860,1500,1.,'#3FA7D6'))
    vo=c.ator(S_VO,[(-1,danca(.9),5,.7)],240,1520,.95,face=[(-1,dict(sm=1,fecha=.6,ex=1))],semente=5)
    mf=c.ator(S_MAJUF,[(-1,danca(1.1),5,.7)],520,1540,1.,face=[(-1,dict(sm=1,ex=-1,mo=.5))],semente=4)
    p=c.ator(S_VIG,[(-1,ad(NEU,rhx=50,rhy=40,lhx=-40,lhy=60),3,.8),(kp,ad(NEU,rhx=40,rhy=-200,tilt=.08),4,.6)],880,1500,.95,props=[cracha,lambda x,J,t:pacote(mao=0)(x,J,t)],alfa=.55,
              face=[(-1,dict(sm=.8,ex=-1,yaw=-.5,ey=.2)),(kp,dict(sm=.5,ex=-1,yaw=-.5,lag=1,worry=.6))],semente=8)
    c.pos=sepia(.85);c.som('rebobina',.05)
    c.cam=[(-1,560,1100,1.0,1),(1.2,700,1100,1.1,1.2),(kp,860,1060,1.6,.9)]
def c18(cena):   # naquela noite, esperei ele chegar do plantao
    c=cena('18_noite','muro',23,24);kc=c.W(23,'chegar')-.1
    m=c.ator(S_MAJU,[(-1,ad(SENTA(.9),lhx=-40,lhy=40,rhx=40,rhy=40),3,.8)],380,1470,1.,face=[(-1,dict(sm=0,ex=1,yaw=.5,ey=.2,fecha=.3))],semente=4)
    p=c.ator(S_VIG,[(-1,anda(1.5),5,.8),(c.d-.6,NEU,3,.8)],pos((kc-.4,1250),(c.d-.4,820),(99,820)),1460,.95,props=[cracha,pacote(mao=1)],face=[(-1,dict(ex=-1,yaw=-.5,worry=.6))],semente=8)
    c.cam=[(-1,420,1150,1.3,1),(kc,620,1100,1.05,.8)];c.som('passos',kc)
def c19(cena):   # "Pai, nao precisa mais comprar."
    c=cena('19_pai','muro',24,25);kc=c.W(24,'comprar')-.2
    p=c.ator(S_VIG,[(-1,NEU,3,.8),(kc,ad(NEU,hy=40,lean=-.1,lhx=-130,lhy=40,rhx=-30,rhy=60),4,.6)],640,1460,.95,props=[cracha,lambda x,J,t:t<kc and pacote(mao=1)(x,J,t)],
              face=[(-1,dict(ex=-1,yaw=-.5,ey=.5,worry=.8)),(kc,dict(sm=.8,lag=1,fecha=.6))],semente=8)
    m=c.ator(S_MAJU,[(-1,ad(NEU,lhx=-40,lhy=60,rhx=130,rhy=40),3,.8),(kc,ad(P(),hy=6,lean=.12,tilt=.1,lhx=60,lhy=30,rhx=140,rhy=20),4,.7)],470,1480,1.,face=[(-1,dict(sm=.5,ex=1,yaw=.5,ey=-.6)),(kc,dict(sm=1,fecha=1))],semente=4)
    c.ordem=[p,m]
    c.cam=[(-1,560,1080,1.5,1),(kc,580,1120,1.7,.7)]
def c20(cena):   # cantei parabens de novo, so pra ele, com bolo de ontem
    c=cena('20_parabens','cozinha',25,27);kb=c.T(26)
    c.tras=lambda x,t:(mesa(x,560,1180,560),bolo(x,560,1180,.95,True,t))
    p=c.ator(S_VIG,[(-1,SENTA(.8),3,.8)],820,1500,.95,props=[cracha],face=[(-1,dict(sm=1,ex=-1,yaw=-.5,ey=.3,lag=.6))],semente=8)
    m=c.ator(S_MAJU,[(-1,danca(.6),4,.7)],300,1500,1.,face=[(-1,dict(sm=1,ex=1,yaw=.4,mo=.6))],semente=4)
    def pac(x,t):
        if t>kb:u=sm((t-kb)/.3);x.save();x.translate(760,1170);x.scale(u,u);x.set_source_rgb(*hexc('#D9B27C'));x.move_to(-40,0);x.line_to(40,0);x.line_to(36,-80);x.line_to(-36,-80);x.close_path();x.fill();txt(x,'ONTEM',0,-40,18,'#7A4A2A');x.restore()
    c.meio=lambda x,t:(cadeira(x,820,1520,.9,'#8A5A3A'),pac(x,t));c.escuro=lambda t:.6;c.luzes=lambda t:[(560,1000,700,.95+.05*math.sin(t*23))]
    c.cam=[(-1,560,1080,1.05,1),(kb,600,1060,1.3,.8)]
def c21(cena):   # hoje eu voltei na padaria
    c=cena('21_hoje','padaria',27,28);ke=.1
    c.tras=lambda x,t:(prateleira(x,t=t),sino(x,t,ke+.25))
    j=jorge(c,[(-1,NEU,3,.8)],[(-1,dict(sm=.7,ex=-1,yaw=-.4))])
    m=c.ator(S_MAJU,[(-1,anda(2.),5,.8),(c.d-.3,TIM,3,.8)],pos((0,-60),(c.d-.2,300),(99,300)),1500,1.05,face=[(-1,dict(sm=1,ex=1,yaw=.5))],semente=4)
    c.ordem=[j,m];c.som('sino',ke+.25)
    c.cam=[(-1,460,1020,1.0,1),(.3,480,1040,1.05,.7)]
def c22(cena):   # "Seu Jorge, tem amanha?" "Amanha eu so vendo fiado." (emenda no 1o quadro)
    c=cena('22_fiado','padaria',28,None);kf=c.T(29)
    c.tras=lambda x,t:(prateleira(x,t=t),placa_fiado(x,t,kf+.2))
    j=jorge(c,[(-1,NEU,3,.8),(kf,ad(NEU,rhx=-60,rhy=-200,tilt=-.08),4,.6)],[(-1,dict(sm=.4,ex=-1,yaw=-.4,ey=.3)),(kf,dict(sm=1,ex=1,yaw=.6,fecha=.5))])
    m=maju_bal(c,[(-1,PEDE,4,.6),(kf+.9,ri,5,.6)],[(-1,dict(sm=.9,ex=1,yaw=.5,ey=-.5,blush=.6)),(kf+.9,dict(sm=1,fecha=1,mo=.6))])
    c.ordem=[j,m];c.frente=lambda x,t:kf-.05<=t and balao(x,600,600,'Amanhã eu só vendo fiado.',t-kf+.05,42,1)
    c.som('carimbo',kf+.2)
    c.cam=[(-1,520,1050,1.15,1),(kf,600,960,1.15,.7),(kf+1.2,500,1000,1.05,.8)]
def monta():
    C_=[]
    def cena(nome,bg,i,ate,adi=.10):
        t0=0 if i==0 else I(i)-adi;t1=FIM if ate is None else I(ate)-adi;c=Cena(nome,bg,round(t0*FPS)/FPS,round(t1*FPS)/FPS);C_.append(c);return c
    cena.C_=C_
    for i in range(1,23):globals()['c%02d'%i](cena)
    C_.sort(key=lambda c:c.t0)
    for a,b in zip(C_,C_[1:]):a.t1=b.t0;a.d=a.t1-a.t0
    return C_
