# Na minha cidade #06 - "O gás só acaba quando a família para de conversar": cenas alinhadas pelas falas (roteiro.FAL / tempos.json)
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
# ================= #06 "O gás só acaba quando a família para de conversar" =================
S_CAIO=esp(th=88,ca=86,to=100,sw=42,ua=80,fa=78,lw=.9,hs=1.03,hair='curto',cab='#2A1C18',cab2='#46302A',top='#4CAF6E',top2='#3A8C57',baixo='calca',bc='#3A4F7A',bc2='#2B3B5E',tenis='#FFC938',barra='#FFFFFF',sol=False,brinco=False,olho=1.1,sobr=7,pele='#C98558',pele2='#E0A277')
S_PAIC=esp(th=150,ca=146,to=172,sw=100,ua=116,fa=110,lw=1.6,hs=.9,hair='curto',cab='#2A1C18',cab2='#46302A',top='#C0563F',top2='#97412F',baixo='calca',bc='#5A6B7A',bc2='#46525E',tenis='#3A2A22',barra='#E9A45E',sol=False,bigode=True,barba=False,brinco=False,olho=.85,sobr=12,pele='#C98558',pele2='#E0A277',bolso=True)
S_GAS=esp(th=146,ca=140,to=158,sw=74,ua=112,fa=106,lw=1.4,hs=.88,hair='bone',bonec='#E8772E',bonec2='#C25E1C',cab='#2A1C18',top='#E8772E',top2='#C25E1C',baixo='calca',bc='#3A4F7A',bc2='#2B3B5E',tenis='#2A2A2A',barra='#E8772E',sol=False,brinco=False,olho=.82,sobr=11,pele='#7C4629',pele2='#9A5B37')
def fala(a,b,base,abre=.7,passo=.16,ini=True):
    """boca mexendo entre a e b (lista de keyframes de rosto)"""
    o=[(-1,dict(base,mo=0))] if ini else [];t=a;k=0
    while t<b:o.append((t,dict(base,mo=abre if k%2==0 else .1)));t+=passo;k+=1
    o.append((b,dict(base,mo=0)));return o
def chama(x,cx,cy,f,t,k=1.):
    if f<=.02:return
    x.save();x.set_operator(C.OPERATOR_ADD);r=150*k*min(1.6,f)
    g=C.RadialGradient(cx,cy-20*k,4,cx,cy-20*k,r);g.add_color_stop_rgba(0,.35,.6,1,.55*min(1,f));g.add_color_stop_rgba(1,.3,.5,1,0);x.set_source(g);x.arc(cx,cy-20*k,r,0,7);x.fill();x.set_operator(C.OPERATOR_OVER)
    for j in range(-3,4):
        h=(46+16*math.sin(t*21+j*1.7)+8*math.sin(t*37+j))*f*k*(1-abs(j)*.12);w=13*k*min(1.2,.5+f*.5);xx=cx+j*15*k*min(1.3,.6+f*.4)
        for co,s in(('#2E7BFF',1.),('#9FE3FF',.5)):
            x.set_source_rgb(*hexc(co));x.move_to(xx-w*s,cy);x.curve_to(xx-w*s,cy-h*s*.5,xx-w*.2*s,cy-h*s*.8,xx,cy-h*s);x.curve_to(xx+w*.2*s,cy-h*s*.8,xx+w*s,cy-h*s*.5,xx+w*s,cy);x.close_path();x.fill()
    x.restore()
def fogao(x,cx,cy,k=1.,f=lambda t:1.,t=0,panela=True,fumaca=False):
    """fogao de 4 bocas visto de frente; cy = chao. f(t): tamanho da chama da boca da frente"""
    x.save();x.translate(cx,cy);x.scale(k,k)
    rr(x,-180,-420,360,420,18,'#F2F2EE');rect(x,-180,-420,360,30,'#D8D8D2');rr(x,-150,-360,300,250,14,'#2A2E36');rr(x,-130,-340,260,200,10,'#3A4150',.9)
    x.set_source_rgba(1,1,1,.18);x.move_to(-120,-330);x.line_to(-40,-330);x.line_to(-110,-160);x.close_path();x.fill()
    for i in range(4):x.set_source_rgb(*hexc('#9AA6AE'));x.arc(-120+i*80,-80,16,0,7);x.fill()
    rect(x,-150,-60,300,10,'#9AA6AE')
    x.set_source_rgb(*hexc('#1C1E24'));elip(x,-90,-430,70,14);x.fill();elip(x,90,-430,70,14);x.fill()
    x.restore()
    chama(x,cx+90*k,cy-432*k,f(t),t,k)
    if panela:
        x.save();x.translate(cx+90*k,cy-500*k);x.scale(k,k);rr(x,-110,-150,220,150,20,'#5A6B7A');rr(x,-120,-160,240,22,10,'#76889A');rect(x,110,-120,70,14,'#2A2E36');rect(x,-180,-120,70,14,'#2A2E36')
        if fumaca and f(t)>.3:
            for i in range(3):u=(t*.5+i*.33)%1;x.set_source_rgba(1,1,1,.35*(1-u));x.set_line_width(8);x.move_to(-40+i*40,-170-u*200);x.curve_to(-60+i*40,-210-u*200,-20+i*40,-240-u*200,-40+i*40,-280-u*200);x.stroke()
        x.restore()
def botijao(x,cx,cy,k=1.,f=None,t=0):
    """botijao com fogareiro em cima (cy = chao)"""
    x.save();x.translate(cx,cy);x.scale(k,k)
    rr(x,-80,-200,160,200,40,'#3F6FA8');rect(x,-80,-130,160,12,'#2F5585');rect(x,-80,-70,160,12,'#2F5585');rr(x,-50,-240,100,50,16,'#3F6FA8');rect(x,-14,-262,28,28,'#9AA6AE')
    x.set_source_rgba(1,1,1,.25);rr(x,-62,-186,24,160,12,(1,1,1),.25)
    rect(x,-70,-290,140,22,'#2A2E36');rect(x,-60,-300,20,14,'#2A2E36');rect(x,40,-300,20,14,'#2A2E36')
    x.restore()
    if f is not None:chama(x,cx,cy-300*k,f,t,k*.8)
def caderno(x,cx,cy,k=1.,rot=0.):
    x.save();x.translate(cx,cy);x.rotate(rot);x.scale(k,k);rr(x,-24,-32,48,64,4,'#FFC938');rect(x,-24,-32,8,64,'#D99A1E');rect(x,-10,-18,26,4,'#B5791A');rect(x,-10,-8,20,4,'#B5791A');x.restore()
def caderno_bolso(x,J,t):
    n=J['neck'];h=J['hip'];caderno(x,lerp(n[0],h[0],.3)+22,lerp(n[1],h[1],.3),.8,.15)
def caderno_mao(mao=1,k=1.):
    def f(x,J,t):hh=J['arms'][mao][2];caderno(x,hh[0],hh[1]-20,k,-.1)
    return f
PIADAS=['O pato e a pata (VEM QUÁ)','Livro de matemática','O tomate atravessou a rua','O pintinho e o vento','A vaca foi pro espaço','O sapo com dor de dente','A banana dormiu','O fósforo e o isqueiro']
def caderno_aberto(x,t,k0,pag=lambda t:0):
    u=sm((t-k0)/.35)
    if u<=0:return
    x.save();x.translate(540,1080);x.scale(.6+.4*u,.6+.4*u);x.rotate(-.04)
    x.set_source_rgba(0,0,0,.25*u);rr(x,-400,-460,820,960,20,(0,0,0),.25*u)
    rr(x,-420,-480,820,960,16,'#FFC938',u);rr(x,-396,-456,772,912,8,'#FFFDF4',u)
    for j in range(17):rect(x,-396,-380+j*50,772,3,'#9FC6E8',u*.8)
    rect(x,-330,-456,4,912,'#F4503F',u*.6)
    n=int(pag(t));txt(x,'PIADAS DO PAI  (%d/40)'%min(40,1+n*8),20,-420,40,'#2B1A3F',u)
    for j in range(8):
        y=-345+j*100;s=PIADAS[(j+n*3)%len(PIADAS)] if n==0 else 'Piada nº %d'%(j+1+n*8)
        x.select_font_face('Poppins',2,0);x.set_font_size(38);x.set_source_rgba(.17,.12,.3,u);x.move_to(-300,y);x.show_text(s)
        if (j+n)%3==1:x.set_source_rgba(.85,.2,.2,u*.8);x.set_line_width(5);x.move_to(-305,y-12);x.line_to(-305+x.text_extents(s)[2]+10,y-12);x.stroke()
    x.save();x.translate(250,380);x.rotate(-.12);rr(x,-140,-40,280,80,10,'#F4503F',u);txt(x,'TESTAR NO',0,-12,28,'#FFFFFF',u);txt(x,'DOMINGO!',0,20,30,'#FFFFFF',u);x.restore()
    x.restore()
def pato(x,cx,cy,t,k0):
    if t<k0:return
    u=sm((t-k0)/.2);b=abs(math.sin((t-k0)*9))*30*math.exp(-(t-k0)*2);x.save();x.translate(cx,cy-b);x.scale(u,u)
    x.set_source_rgb(*hexc('#FFD23F'));elip(x,0,0,70,48);x.fill();x.arc(52,-52,34,0,7);x.fill()
    x.set_source_rgb(*hexc('#F28C28'));elip(x,92,-46,22,10);x.fill();x.set_source_rgb(.1,.1,.1);x.arc(60,-62,5,0,7);x.fill()
    x.set_source_rgb(*hexc('#E8B830'));elip(x,-18,-4,34,20,-.3);x.fill()
    x.restore()
    if t-k0<1.2:balao(x,cx+130,cy-170,'QUÁ!',t-k0,44,-1)
def caminhao(x,cx,cy,t,notas=True):
    x.save();x.translate(cx,cy)
    for wx in(-260,-120,170):
        x.save();x.translate(wx,-10);x.rotate(t*6);x.set_source_rgb(.12,.12,.14);x.arc(0,0,52,0,7);x.fill();x.set_source_rgb(.6,.62,.66);x.arc(0,0,22,0,7);x.fill();rect(x,-4,-22,8,44,(.3,.3,.32));x.restore()
    rr(x,-360,-180,440,130,10,'#F4F1E8');rect(x,-360,-70,440,20,'#C0563F')
    for i in range(4):
        for j in range(2):rr(x,-340+i*100,-300-j*120+60,80,118,22,'#3F6FA8');rect(x,-312+i*100,-322-j*120+60,24,26,'#9AA6AE')
    rr(x,90,-300,200,250,24,'#E8772E');rr(x,140,-280,130,100,14,'#BFE3F2');rect(x,90,-160,200,14,'#C25E1C');txt(x,'GÁS',190,-110,48,'#FFFFFF')
    rr(x,270,-90,40,30,8,'#FFE07A')
    if notas:
        for i in range(4):
            u=(t*.7+i*.25)%1;x.set_source_rgba(.17,.12,.3,1-u);x.select_font_face('DejaVu Sans',0,1);x.set_font_size(54);x.move_to(120+i*40-u*60,-330-u*260);x.show_text('♪' if i%2 else '♫')
    x.restore()
def porta_aberta(x,t,ka):
    u=sm((t-ka)/.4)
    if u<=0:return
    rect(x,860,580,260,758,(.16,.12,.1));x.set_source_rgba(1,.95,.8,.5*u);x.rectangle(860,580,260,758);x.fill()
    x.save();x.translate(1120,580);x.scale(1-.8*u,1);rect(x,-260,0,260,758,'#B5794F');x.restore()
def fogo_luz(cx,cy,f):
    return lambda t:[(cx,cy,520*max(.2,f(t)),.9)]
# ================= #07 "A oficina do Seu Zé conserta tudo, menos o que foi quebrado de propósito" =================
S_GABI=esp(th=100,ca=98,to=114,sw=46,ua=86,fa=84,lw=1.,hs=1.02,hair='afro',cab='#2B1A1F',cab2='#4A2C2E',top='#7B5AA6',top2='#5D4284',baixo='calca',bc='#2F3A4F',bc2='#222B3C',tenis='#F2A7C3',barra='#FFFFFF',sol=False,brinco=True,olho=1.05,sobr=8,pele='#7C4629',pele2='#9A5B37')
S_GABIP=dict(S_GABI,top='#F2A7C3',top2='#D9809F',bc='#F2A7C3',bc2='#D9809F',estampa='estrelas',ua=125,fa=122)
S_DUDA=esp(th=100,ca=98,to=114,sw=46,ua=86,fa=84,lw=1.,hs=1.02,hair='rabo',cab='#2A1C18',cab2='#46302A',top='#FFC938',top2='#D9A532',baixo='saia',bc='#3FA7D6',bc2='#2C7FA8',tenis='#FFFFFF',barra='#FFC938',sol=False,brinco=False,olho=1.05,sobr=8,pele='#C98558',pele2='#E0A277',meia='#FFFFFF')
S_SOFIA=esp(th=98,ca=96,to=112,sw=44,ua=84,fa=82,lw=1.,hs=1.02,hair='coque',cab='#B9772E',cab2='#D9974E',top='#57A86A',top2='#3F8A50',baixo='calca',bc='#3A6EA5',bc2='#2C5580',tenis='#FFFFFF',barra='#57A86A',sol=False,brinco=True,olho=1.05,sobr=8,pele='#E0A57C',pele2='#F0BE98')
S_ZE=esp(th=146,ca=140,to=166,sw=88,ua=114,fa=108,lw=1.5,hs=.9,hair='curto',cab='#EEEAF2',cab2='#C9C2D2',top='#3A6EA5',top2='#2C5580',baixo='calca',bc='#3A6EA5',bc2='#2C5580',tenis='#3A2A22',barra='#3A6EA5',sol=False,bigode=True,brinco=False,olho=.82,sobr=12,pele='#8A5132',pele2='#A9683F',bolso=True)
COR_DUDA='#3FA7D6';COR_GABI='#C04FA0';COR_SOFIA='#57A86A'
def pedala(v=2.2):
    def f(t):s=math.sin(t*v*math.pi*2);return ad(P(),hy=78,lean=.16,tilt=-.05,lhx=118,lhy=58,rhx=128,rhy=52,lfx=20+34*s,rfx=20-34*s,sh=-4)
    return f
def empurra(v=1.4):
    b=anda(v)
    return lambda t:ad(b(t),lhx=120,lhy=70,rhx=130,rhy=64)
def bicicleta(x,cx,cy,k=1.,t=0,gira=0.,cor='#3FA7D6',corrente='ok',brilho=0.,lado=1):
    """bicicleta de perfil; cy = chao. corrente: ok | quebrada | nada"""
    x.save();x.translate(cx,cy);x.scale(k*lado,k)
    R_=60;hr=(-100,-R_);hf=(105,-R_);cr=(0,-R_+2);se=(-34,-158);gd=(72,-168)
    for hx,hy in(hr,hf):
        x.set_source_rgb(.13,.13,.16);x.set_line_width(13);x.arc(hx,hy,R_-6,0,7);x.stroke()
        x.set_source_rgba(.75,.78,.82,.9);x.set_line_width(2.5)
        for j in range(8):a=gira+j*math.pi/4;x.move_to(hx,hy);x.line_to(hx+(R_-12)*math.cos(a),hy+(R_-12)*math.sin(a));x.stroke()
        x.set_source_rgb(.6,.62,.66);x.arc(hx,hy,7,0,7);x.fill()
    x.set_source_rgb(*hexc(cor));x.set_line_width(11);x.set_line_cap(1);x.set_line_join(1)
    x.move_to(*hr);x.line_to(*se);x.line_to(*cr);x.line_to(*hr);x.stroke()
    x.move_to(*se);x.line_to(gd[0]-6,gd[1]+22);x.line_to(*cr);x.stroke();x.move_to(gd[0]-6,gd[1]+22);x.line_to(*hf);x.stroke()
    x.set_source_rgb(.18,.18,.22);x.set_line_width(8);x.move_to(gd[0]-6,gd[1]+22);x.line_to(gd[0],gd[1]);x.line_to(gd[0]+26,gd[1]-4);x.stroke()
    x.set_line_width(12);x.move_to(se[0]-26,se[1]-10);x.line_to(se[0]+16,se[1]-10);x.stroke();x.set_line_width(6);x.move_to(se[0],se[1]-6);x.line_to(*se);x.stroke()
    # corrente
    cc=(.55,.55,.6) if brilho<=0 else (lerp(.55,1,brilho),lerp(.55,.82,brilho),lerp(.6,.2,brilho))
    x.set_source_rgb(*cc);x.set_line_width(5)
    if corrente=='ok':
        x.move_to(cr[0],cr[1]-20);x.line_to(hr[0],hr[1]-11);x.arc_negative(hr[0],hr[1],11,-math.pi/2,math.pi/2);x.line_to(cr[0],cr[1]+20);x.stroke()
    elif corrente=='quebrada':
        x.move_to(cr[0],cr[1]-20);x.line_to(-46,-72);x.curve_to(-60,-40,-52,-20,-58,-4);x.stroke()
        x.move_to(hr[0],hr[1]-11);x.arc_negative(hr[0],hr[1],11,-math.pi/2,math.pi/2);x.curve_to(-70,-40,-60,-14,-66,6);x.stroke()
    x.set_source_rgb(.3,.3,.34);x.arc(cr[0],cr[1],20,0,7);x.fill();x.set_source_rgb(.6,.62,.66);x.arc(cr[0],cr[1],8,0,7);x.fill()
    x.set_line_width(7);x.set_source_rgb(.2,.2,.24);a=gira*.6;x.move_to(cr[0]-24*math.cos(a),cr[1]-24*math.sin(a));x.line_to(cr[0]+24*math.cos(a),cr[1]+24*math.sin(a));x.stroke()
    x.restore()
    if brilho>0:
        for j in range(6):
            u=(t*1.3+j/6)%1;px=cx+k*lado*(-100+j*24);py=cy-k*(70+30*math.sin(j*2.1))-u*40*k
            x.set_source_rgb(1,.85,.25);estrela(x,px,py,(10+8*math.sin(t*8+j))*brilho*k)
def bici_de(qx,qy,k,cor,corrente='ok',v=0.,lado=1,brilho=lambda t:0.):
    """bicicleta que acompanha um ator (qx,qy funcoes do tempo; v = velocidade das rodas)"""
    return lambda x,t:bicicleta(x,qx(t) if callable(qx) else qx,qy(t) if callable(qy) else qy,k,t,t*v,cor,corrente,brilho(t),lado)
def balanca(x,cx,cy,k=1.,ang=0.,rachada=True):
    x.save();x.translate(cx,cy);x.scale(k,k)
    x.set_source_rgba(0,0,0,.2);elip(x,0,4,150,16);x.fill()
    rr(x,-150,-60,300,60,22,'#F4F4F0');rect(x,-150,-14,300,14,'#D8D8D2');rr(x,-70,-52,140,40,14,'#2A2E36');rr(x,-62,-46,124,28,10,'#FFF7DA')
    for j in range(9):a=-math.pi+.2+j*(math.pi-.4)/8;x.set_source_rgb(.3,.3,.3);x.set_line_width(2);x.move_to(56*math.cos(a)*.95,-18+14*math.sin(a));x.line_to(60*math.cos(a),-18+18*math.sin(a));x.stroke()
    x.set_source_rgb(.85,.15,.15);x.set_line_width(4);x.move_to(0,-18);x.line_to(52*math.sin(ang),-18-22*math.cos(ang)*.7);x.stroke()
    if rachada:x.set_source_rgb(.25,.25,.28);x.set_line_width(3);x.move_to(-110,-60);x.line_to(-96,-40);x.line_to(-108,-26);x.line_to(-92,-8);x.stroke()
    x.restore()
def balanca_mao(ang=lambda t:0.,mao=1,k=.6,rachada=True):
    def f(x,J,t):hh=J['arms'][mao][2];balanca(x,hh[0]+20,hh[1]+40,k,ang(t),rachada)
    return f
def lupa(mao=1,k=1.):
    def f(x,J,t):
        hh=J['arms'][mao][2];x.save();x.translate(hh[0],hh[1]);x.scale(k,k);x.set_source_rgb(.35,.22,.12);x.set_line_width(12);x.move_to(0,0);x.line_to(-30,-50);x.stroke()
        x.set_source_rgba(.75,.9,1,.35);x.arc(-52,-88,42,0,7);x.fill();x.set_source_rgb(.25,.25,.3);x.set_line_width(8);x.arc(-52,-88,42,0,7);x.stroke();x.set_source_rgba(1,1,1,.7);x.set_line_width(5);x.arc(-52,-88,28,3.6,4.4);x.stroke();x.restore()
    return f
def chave(x,cx,cy,k=1.,rot=0.):
    x.save();x.translate(cx,cy);x.rotate(rot);x.scale(k,k);x.set_source_rgb(.62,.66,.72);rr(x,-8,-70,16,120,8,(.62,.66,.72));x.arc(0,-78,20,0,7);x.fill();x.set_source_rgb(.4,.42,.48);x.arc(0,-84,9,0,7);x.fill();rect(x,-5,-104,10,22,(.62,.66,.72));x.restore()
def chave_mao(mao=1,k=1.,rot=-.5):
    def f(x,J,t):hh=J['arms'][mao][2];chave(x,hh[0],hh[1]-20,k,rot)
    return f
def alicate_mao(mao=1,k=1.,fecha=lambda t:0.):
    def f(x,J,t):
        hh=J['arms'][mao][2];a=.35*(1-fecha(t));x.save();x.translate(hh[0],hh[1]);x.scale(k,k);x.set_line_cap(1)
        for sgn in(-1,1):
            x.save();x.rotate(-.9+sgn*a);x.set_source_rgb(*hexc('#E8442E'));x.set_line_width(16);x.move_to(0,0);x.line_to(0,40);x.stroke();x.set_source_rgb(.55,.58,.64);x.set_line_width(10);x.move_to(0,0);x.line_to(0,-60);x.stroke();x.restore()
        x.restore()
    return f
def lanterna_mao(mao=1,k=1.):
    def f(x,J,t):hh=J['arms'][mao][2];x.save();x.translate(hh[0],hh[1]);x.rotate(.4);rr(x,-10,-50,20,60,6,'#3A3A4A');rect(x,-14,-58,28,12,'#9AA6AE');x.restore()
    return f
def bancada(x,objs=None,t=0):
    """bancada de madeira na direita (Seu Ze fica atras dela)"""
    rect(x,500,1196,720,26,'#A86B3C');rect(x,500,1190,720,10,'#C98A55');rect(x,500,1222,720,300,'#8A5A3A');rect(x,500,1222,720,14,(.2,.1,.05),.3)
    for i in range(4):rr(x,530+i*170,1260,140,90,8,'#7A4A2E');rect(x,585+i*170,1300,30,8,'#D9C08A')
    if objs:objs(x,t)
def selo(x,cx,cy,s,t,k0,co='#E8442E',rot=-.18,fs=48):
    if t<k0:return
    u=t-k0;e=1+1.2*max(0,1-u/.12);x.save();x.translate(cx,cy);x.rotate(rot);x.scale(e,e);x.set_line_width(8);x.select_font_face('Poppins',0,1);x.set_font_size(fs);w=x.text_extents(s)[2]+50
    x.set_source_rgba(*hexc(co),.92);x.rectangle(-w/2,-fs*.75,w,fs*1.5);x.stroke();txt(x,s,0,0,fs,co,.92);x.restore()
def interroga(x,px,py,t,k0,n=3):
    if t<k0:return
    for j in range(n):
        u=t-k0-j*.25
        if u>0:e=min(1,u/.2);txt(x,'?',px+(j-1)*60,py-20*math.sin(u*4+j)-j*30,int(70*e)+1,'#FFFFFF',1,(j-1)*.2)
def lagrimas(qx,qy,t,on=1.):
    pass
def nuvem_pensa(x,px,py,t,k0,desenho):
    if t<k0:return
    u=sm((t-k0)/.35)
    if u<=.01:return
    x.save();x.translate(px,py);x.scale(u,u)
    for cx,cy,r in((0,0,190),(-150,40,120),(150,40,130),(-60,-90,120),(80,-90,120)):x.set_source_rgb(1,1,1);x.arc(cx,cy,r,0,7);x.fill()
    for j,(cx,cy,r) in enumerate(((-120,240,30),(-170,320,18))):x.arc(cx,cy,r,0,7);x.fill()
    desenho(x,t);x.restore()
def relogio_parede(x,cx,cy,t,vel=0.,h0=2.):
    x.set_source_rgb(*hexc('#FFFFFF'));x.arc(cx,cy,70,0,7);x.fill();x.set_source_rgb(*hexc('#2B1A3F'));x.set_line_width(8);x.arc(cx,cy,70,0,7);x.stroke()
    h=h0+t*vel;am=(h%1)*2*math.pi;ah=(h/12)*2*math.pi
    x.set_line_width(7);x.move_to(cx,cy);x.line_to(cx+30*math.sin(ah),cy-30*math.cos(ah));x.stroke();x.set_line_width(4);x.move_to(cx,cy);x.line_to(cx+52*math.sin(am),cy-52*math.cos(am));x.stroke()
def faisca(x,cx,cy,t,k0,d=.35):
    u=(t-k0)/d
    if not 0<u<1:return
    for j in range(8):a=j*.8+k0*3;r=20+90*u;x.set_source_rgba(1,.85,.3,1-u);x.set_line_width(5);x.move_to(cx+r*.5*math.cos(a),cy+r*.5*math.sin(a));x.line_to(cx+r*math.cos(a),cy+r*math.sin(a));x.stroke()
def gabi(c,seq,x=300,y=1480,esc=1.,face=None,props=(),**kw):return c.ator(S_GABI,seq,x,y,esc,face=face,props=list(props),semente=21,**kw)
def duda(c,seq,x=300,y=1480,esc=1.,face=None,props=(),**kw):return c.ator(S_DUDA,seq,x,y,esc,face=face,props=list(props),semente=22,**kw)
def ze(c,seq,x=860,y=1480,esc=.95,face=None,props=(),**kw):return c.ator(S_ZE,seq,x,y,esc,face=face,props=list(props),semente=23,**kw)
# ================= CENAS =================
MARTELA=lambda t:ad(NEU,lean=.06,lhx=-40,lhy=60,rhx=110,rhy=(-80 if int(t*5)%2 else 40))
def c01(cena):   # a oficina do Seu Ze conserta tudo. menos o que foi quebrado de proposito
    c=cena('01_oficina','oficina',0,1);kt=c.W(0,'tudo')-.1;kp=c.W(0,'propósito')-.1
    z=ze(c,[(-1,MARTELA,3,.3),(kp,ad(NEU,rhx=140,rhy=-120,tilt=.06),4,.6)],880,1480,.95,face=[(-1,dict(sm=.6,ex=-1,yaw=-.4,ey=.4)),(kp,dict(sm=-.2,ex=-1,yaw=-.6,bravo=.6))],props=[lambda x,J,t:t<kp and chave(x,J['arms'][1][2][0],J['arms'][1][2][1]-10,1.,1.2)])
    def objs(x,t):
        for j,(px,nome) in enumerate(((600,'rádio'),(760,'ventilador'),(1080,'relógio'))):
            ok=t>kt+j*.35
            if j==0:rr(x,px-60,1110,120,80,10,'#C0563F');x.set_source_rgb(.9,.9,.9);x.arc(px-22,1150,22,0,7);x.fill();rect(x,px+10,1130,40,8,'#FFE07A')
            if j==1:x.set_source_rgb(*hexc('#2F6FD6'));x.arc(px,1100,48,0,7);x.fill();rect(x,px-6,1140,12,50,'#5A6B7A');x.set_source_rgba(1,1,1,.7);[x.arc(px+30*math.cos(t*(20 if ok else 0)+a),1100+30*math.sin(t*(20 if ok else 0)+a),12,0,7) or x.fill() for a in(0,2.1,4.2)]
            if j==2:relogio_parede(x,px,1120,t,.4 if ok else 0,10)
            if ok:x.set_source_rgb(1,.85,.25);estrela(x,px+50,1060,14*min(1,(t-kt-j*.35)/.2)+1)
    def quebrado(x,t):
        if t>kp:
            u=sm((t-kp)/.3);x.save();x.translate(560,1180);x.scale(u,u);x.set_source_rgb(*hexc('#3FA7D6'))
            x.move_to(-60,0);x.line_to(-50,-70);x.line_to(-20,-90);x.line_to(-30,-40);x.line_to(-8,0);x.close_path();x.fill();x.move_to(8,0);x.line_to(30,-60);x.line_to(14,-96);x.line_to(54,-70);x.line_to(62,0);x.close_path();x.fill();x.restore()
            selo(x,560,960,'DE PROPÓSITO',t,kp+.15,fs=64)
    c.frente=lambda x,t:(bancada(x,objs,t),quebrado(x,t))
    for j in range(3):c.som('tlin',kt+j*.35)
    c.som('clang',.2);c.som('clang',.6);c.som('clang',1.0);c.som('carimbo',kp+.15)
    c.cam=[(-1,780,1040,1.25,1),(kp,620,1040,1.2,.5)]
def c02(cena):   # o Tonhao levou uma balanca que caiu sozinha. devolveu do mesmo jeito
    c=cena('02_tonhao','oficina',1,3);kc=c.W(1,'caiu')-.1;kd=c.T(2);ks=c.W(2,'sem')-.1
    ang=lambda t:.9+.25*math.sin(t*23)
    ton=c.ator(S_TON,[(-1,anda(1.2),5,.6),(.9,ad(NEU,lhx=60,lhy=40,rhx=150,rhy=20),4,.6),(kc,ad(NEU,tilt=.06,lhx=-60,lhy=-60,rhx=80,rhy=-60),4,.6)],pos((0,-80),(.9,320),(99,320)),1480,.86,
               face=[(-1,dict(sm=.5,ex=1,yaw=.4)),(kc,dict(sm=.9,ex=1,yaw=.5,ey=-.4,blush=.8,fecha=.3))],props=[lambda x,J,t:t<1.1 and balanca_mao(ang,1,.7)(x,J,t)],semente=3)
    z=ze(c,[(-1,ad(NEU,lhx=-60,lhy=60,rhx=60,rhy=60),3,.8),(kd,ad(NEU,lean=.1,rhx=-160,rhy=40),4,.5)],900,1480,.95,face=[(-1,dict(sm=0,ex=-1,yaw=-.5,ey=.3,bravo=.3)),(kd,dict(sm=.3,ex=-1,yaw=-.5,fecha=.5))])
    def obj(x,t):
        if t>=1.1:bx=lerp(640,560,sm((t-kd)/.4));balanca(x,bx,1196,1.,ang(t));selo(x,bx+60,1020,'SEM CONSERTO',t,ks,fs=60)
    c.frente=lambda x,t:bancada(x,obj,t)
    c.som('carimbo',ks);c.som('boing',kc+.3)
    c.cam=[(-1,520,1080,1.05,1),(kc,440,1000,1.3,.6),(kd,620,1080,1.1,.6)]
def c03(cena):   # eu sou a Gabi, da Vila Sossego
    c=cena('03_gabi','muro_dia',3,4);kv=c.W(3,'vila')-.1
    g=gabi(c,[(-1,OLA,4,.55),(kv,ad(NEU,rhx=150,rhy=-100),4,.6)],440,1470,1.1,face=[(-1,dict(sm=1,ex=0)),(kv,dict(sm=.9,ex=1,yaw=.5,ey=-.3))])
    c.cam=[(-1,460,1080,1.35,1),(kv,560,1000,1.1,.7)]
def c04(cena):   # a Duda e a minha melhor amiga desde o prezinho
    c=cena('04_duda','muro_dia',4,5);kp=c.W(4,'prezinho')-.2
    d=duda(c,[(-1,anda(1.6),5,.8),(.8,ad(NEU,tilt=-.08,lhx=-120,lhy=20,rhx=60,rhy=60),4,.6)],pos((0,1250),(.8,640),(99,640)),1470,1.08,face=[(-1,dict(sm=1,ex=-1,yaw=-.5))])
    g=gabi(c,[(-1,NEU,3,.8),(.8,ad(NEU,tilt=.08,rhx=120,rhy=20,lhx=-60,lhy=60),4,.6)],440,1470,1.1,face=[(-1,dict(sm=1,ex=1,yaw=.5)),(.8,dict(sm=1,fecha=.8,blush=.6))])
    def foto(x,t):
        if t<kp:return
        u=sm((t-kp)/.35);x.save();x.translate(540,600);x.rotate(-.06);x.scale(u,u);rr(x,-230,-200,460,400,10,'#FFFFFF');gradv(x,-170,120,'#F2E2B8','#E0C48E',-200,400)
        for j,(px,co,cab) in enumerate(((-80,'#7B5AA6','#2B1A1F'),(80,'#FFC938','#2A1C18'))):
            x.set_source_rgb(*hexc(co));rr(x,px-40,0,80,110,30,co);x.set_source_rgb(*hexc(('#7C4629','#C98558')[j]));x.arc(px,-40,46,0,7);x.fill();x.set_source_rgb(*hexc(cab));x.arc(px,-62,44,3.2,6.2);x.fill()
            x.set_source_rgb(.1,.1,.1);x.arc(px-14,-38,5,0,7);x.fill();x.arc(px+14,-38,5,0,7);x.fill();x.set_line_width(4);x.arc(px,-26,14,.3,2.8);x.stroke()
        txt(x,'PREZINHO',0,160,38,'#2B1A3F');x.restore()
    c.frente=foto;c.som('pop',kp)
    c.cam=[(-1,560,1060,1.05,1)]
def c05(cena):   # a gente fazia tudo junto. ate apostar corrida de bicicleta
    c=cena('05_corrida','muro_dia',5,6);kb=c.W(5,'apostar')-.2
    xs=[pos((kb-.6,-120),(c.d,880)),pos((kb-.6,-330),(c.d,700))]
    for j,(S,co,sem) in enumerate(((S_DUDA,COR_DUDA,22),(S_GABI,COR_GABI,21))):
        q=xs[j];c.tras_l=getattr(c,'tras_l',[])
        a=c.ator(S,[(-1,pedala(2.4),4,.4)],q,1480-j*40,.95,face=[(-1,dict(sm=1,ex=1,yaw=.5,mo=.4))],semente=sem,vis=lambda t:t>kb-.6)
        a.antes=bici_de(lambda t,q=q:q(t)+40,1480-j*40,.95,co,'ok',14)
    g=gabi(c,[(-1,ad(NEU,tilt=-.06),3,.8)],540,1470,1.1,face=[(-1,dict(sm=1,ex=0,blush=.4))],vis=lambda t:t<kb-.6)
    c.som('trim',kb);c.som('vupt',kb+.4)
    c.cam=[(-1,540,1060,1.2,1),(kb-.6,520,1120,1.05,.5)]
def c06(cena):   # ai chegou uma menina nova: a Sofia. e a Duda comecou a pedalar com ela
    c=cena('06_sofia','muro_dia',6,8);ks=c.W(6,'sofia')-.15;kp=c.T(7)
    so=c.ator(S_SOFIA,[(-1,OLA,4,.6),(kp,pedala(2.2),4,.4)],pos((0,880),(kp,880),(c.d,1400)),1480,.95,face=[(-1,dict(sm=1,ex=-1,yaw=-.5))],semente=24,vis=lambda t:t>ks)
    so.antes=lambda x,t:t>kp and bicicleta(x,so.px(t)+40,1480,.95,t,t*14,COR_SOFIA)
    d=duda(c,[(-1,NEU,3,.8),(kp,pedala(2.2),4,.4)],pos((0,620),(kp,620),(c.d,1250)),1480,.95,face=[(-1,dict(sm=.8,ex=1,yaw=.5)),(kp,dict(sm=1,ex=1,yaw=.5,mo=.4))])
    d.antes=lambda x,t:t>kp and bicicleta(x,d.px(t)+40,1480,.95,t,t*14,COR_DUDA)
    g=gabi(c,[(-1,NEU,3,.8),(kp+.3,CRUZ,3,.8)],240,1480,1.05,face=[(-1,dict(sm=.4,ex=1,yaw=.5)),(kp+.3,dict(sm=-.3,ex=1,yaw=.6,ey=.1,bravo=.8))])
    c.som('pop',ks);c.som('trim',kp+.1)
    c.cam=[(-1,600,1060,1.05,1),(kp+.6,300,1060,1.35,.7)]
def c07(cena):   # um dia, a bicicleta da Duda apareceu com a corrente arrebentada
    c=cena('07_corrente','muro_dia',8,9);ka=c.W(8,'arrebentada')-.2
    d=duda(c,[(-1,NEU,3,.8),(ka,ad(NEU,hy=10,lhx=-90,lhy=-120,rhx=90,rhy=-120,tilt=.05),4,.5)],760,1480,1.02,face=[(-1,dict(sm=.6,ex=-1,yaw=-.5,ey=.4)),(ka,dict(sm=-.6,ex=-1,yaw=-.5,ey=.6,mo=.8,worry=1))])
    c.tras=lambda x,t:bicicleta(x,420,1490,1.25,t,0,COR_DUDA,'quebrada')
    c.som('corrente',ka-.3);c.som('susto',ka)
    c.cam=[(-1,520,1080,1.05,1),(ka-.4,360,1340,2.0,.5),(ka+.5,560,1100,1.15,.6)]
def c08(cena):   # ela chorou o caminho inteiro ate a oficina
    c=cena('08_chora','muro_dia',9,10)
    q=pos((0,1150),(c.d,520))
    d=duda(c,[(-1,lambda t:ad(empurra(1.1)(t),hy=8,tilt=.06),5,.6)],q,1480,1.0,face=[(-1,dict(sm=-.7,ex=-1,yaw=-.5,ey=.5,mo=.6,worry=1,lag=1))],lado=-1) if False else duda(c,[(-1,lambda t:ad(empurra(1.1)(t),hy=8,tilt=.06),5,.6)],q,1480,1.0,face=[(-1,dict(sm=-.7,ex=-1,yaw=-.5,ey=.5,mo=.6,worry=1,lag=1))])
    d.antes=lambda x,t:bicicleta(x,q(t)-150,1480,.95,t,-t*6,COR_DUDA,'quebrada')
    g=gabi(c,[(-1,lambda t:ad(anda(1.1)(t),hy=6,tilt=.1),5,.6)],lambda t:q(t)+300,1480,1.02,face=[(-1,dict(sm=-.2,ex=-1,yaw=-.4,ey=.7,worry=.6))])
    c.som('soluco',.3);c.som('soluco',1.4)
    c.cam=[(-1,760,1080,1.05,1),(c.d*.5,660,1060,1.2,1.)]
def c09(cena):   # o Seu Ze olhou a corrente bem de perto
    c=cena('09_lupa','oficina',10,11)
    z=ze(c,[(-1,ad(NEU,hy=20,lean=.25,rhx=-40,rhy=30,lhx=-40,lhy=60),3,.8)],930,1480,.95,face=[(-1,dict(sm=0,ex=-1,yaw=-.6,ey=.6,bravo=.4))],props=[lupa(1,1.2)])
    c.frente=lambda x,t:bancada(x,lambda x,t:bicicleta(x,760,1196,.85,t,0,COR_DUDA,'quebrada'),t)
    d=duda(c,[(-1,TIM,3,.8)],300,1480,1.0,face=[(-1,dict(sm=-.4,ex=1,yaw=.5,ey=-.1,worry=.8,lag=.6))])
    g=gabi(c,[(-1,ad(TIM,tilt=.06),3,.8)],120,1490,1.0,face=[(-1,dict(sm=-.1,ex=1,yaw=.5,ey=.2,worry=.5))])
    c.cam=[(-1,640,1080,1.05,1),(.3,760,1100,1.6,c.d)]
def c10(cena):   # "essa eu nao conserto" "por que?" "porque alguem quebrou de proposito"
    c=cena('10_veredito','oficina',11,14);k1=c.T(11);k2=c.T(12);k3=c.T(13);kp=c.W(13,'propósito')-.1
    z=ze(c,[(-1,ad(NEU,lhx=-60,lhy=60,rhx=60,rhy=60),3,.8),(k3,ad(NEU,rhx=150,rhy=-140,tilt=.05),4,.6)],930,1480,.95,face=fala(k1,k1+1.,dict(sm=-.2,ex=-1,yaw=-.5,ey=.2,bravo=.5))+fala(k3,c.d-.2,dict(sm=-.3,ex=-1,yaw=-.5,ey=.1,bravo=.6),ini=False))
    d=duda(c,[(-1,TIM,3,.8),(k2,ad(NEU,lhx=-100,lhy=-40,rhx=100,rhy=-40),4,.5)],320,1480,1.0,face=[(-1,dict(sm=-.4,ex=1,yaw=.5,worry=.8,lag=.6))]+fala(k2,k2+.4,dict(sm=-.5,ex=1,yaw=.5,worry=1,lag=.6),ini=False))
    g=gabi(c,[(-1,TIM,3,.8),(kp,ad(TIM,hy=8,tilt=.1),3,.6)],130,1490,1.0,face=[(-1,dict(sm=-.1,ex=1,yaw=.5,ey=.2,worry=.5)),(kp,dict(sm=-.4,ex=1,yaw=.6,ey=.6,worry=1,blush=.8))])
    c.frente=lambda x,t:(bancada(x,lambda x,t:bicicleta(x,760,1196,.85,t,0,COR_DUDA,'quebrada'),t),k1<=t<k2+.1 and balao(x,700,700,'Essa eu não conserto.',t-k1,62,1),k2<=t<k3 and balao(x,380,760,'Por quê?',t-k2,72,-1))
    c.som('tum2',kp)
    c.cam=[(-1,640,1060,1.05,1),(k1,820,980,1.3,.5),(k2,380,1020,1.35,.4),(k3,820,980,1.25,.5),(kp,260,1060,1.4,.4)]
def c11(cena):   # a Duda olhou pra mim. e eu olhei pro chao
    c=cena('11_olhar','oficina',14,15);kd=c.T(14);kc=c.W(14,'chão')-.3
    d=duda(c,[(-1,TIM,3,.8)],560,1480,1.05,face=[(-1,dict(sm=-.3,ex=-1,yaw=-.6,ey=0,worry=.6,lag=.5))])
    g=gabi(c,[(-1,TIM,3,.8),(kc,ad(TIM,hy=10,tilt=.2,lean=.08),3,.7)],260,1490,1.05,face=[(-1,dict(sm=-.2,ex=1,yaw=.6,ey=0,worry=.6)),(kc,dict(sm=-.5,ex=1,yaw=.3,ey=1,worry=1,blush=.9))])
    c.cam=[(-1,520,980,1.6,1),(kc,280,1040,1.9,.6)]
def c12(cena):   # fui eu. na noite anterior, com o alicate do meu pai
    c=cena('12_noite','muro',15,16);ka=c.W(15,'alicate')-.1
    fe=lambda t:sm((t-ka-.2)/.15)
    g=gabi(c,[(-1,ad(NEU,hy=40,lean=.25,lhx=60,lhy=80,rhx=120,rhy=110),3,.8),(ka,ad(NEU,hy=50,lean=.3,lhx=110,lhy=120,rhx=130,rhy=130),4,.4)],420,1480,1.05,face=[(-1,dict(sm=-.3,ex=1,yaw=.5,ey=.6,bravo=.5,worry=.4))],props=[lanterna_mao(0),alicate_mao(1,1.1,fe)])
    c.tras=lambda x,t:bicicleta(x,700,1490,1.05,t,0,COR_DUDA,'ok' if t<ka+.3 else 'quebrada')
    c.escuro=lambda t:.72;c.luzes=lambda t:[(g.mao(t,0)[0]+120,g.mao(t,0)[1]+60,360,1.)]
    c.som('clac',ka+.3);c.flash=lambda t:.3*max(0,1-abs(t-ka-.3)/.1)
    c.cam=[(-1,560,1220,1.5,1),(ka,620,1300,1.8,.5)]
def c13(cena):   # eu achei que, sem bicicleta, ela ia voltar a andar comigo
    c=cena('13_achei','muro',16,17)
    g=gabi(c,[(-1,ad(SENTA(1.),lhx=40,lhy=60,rhx=60,rhy=40),3,.8)],300,1480,1.05,face=[(-1,dict(sm=.3,ex=1,yaw=.5,ey=-.6))],props=[alicate_mao(1,.9)])
    def des(x,t):
        for j,(co,cab,px) in enumerate((('#7B5AA6','#2B1A1F',-70),('#FFC938','#2A1C18',70))):
            x.set_source_rgb(*hexc(co));rr(x,px-28,-20,56,70,20,co);x.set_source_rgb(*hexc(('#7C4629','#C98558')[j]));x.arc(px,-50,30,0,7);x.fill();x.set_source_rgb(*hexc(cab));x.arc(px,-62,30,3.2,6.2);x.fill()
            x.set_source_rgb(.1,.1,.1);x.set_line_width(4);x.arc(px,-44,10,.3,2.8);x.stroke()
        x.set_source_rgb(*hexc('#F4503F'));x.move_to(0,-10);x.curve_to(-20,-40,-50,-10,0,20);x.curve_to(50,-10,20,-40,0,-10);x.fill()
    c.frente=lambda x,t:nuvem_pensa(x,640,760,t,.3,des)
    c.escuro=lambda t:.6;c.luzes=lambda t:[(640,760,500,.9),(300,1200,400,.6)]
    c.som('pop',.3)
    c.cam=[(-1,500,1000,1.2,1)]
def c14(cena):   # naquela noite, eu nao dormi
    c=cena('14_insonia','quarto',17,18)
    g=c.ator(S_GABIP,[(-1,DEITA,3,.9)],808,1409,.9,face=[(-1,dict(ex=0,ey=-.8,worry=.7,sm=-.2))],chao=False,semente=21)
    def cob(x,t):n=g.w(t,g.J['neck']);cobertor(x,n[0]+18,1180,'#7B5AA6')
    g.depois=cob
    c.frente=lambda x,t:relogio_parede(x,300,700,t,1.6,2.)
    c.escuro=lambda t:.5;c.luzes=quarto_luz(c)
    c.som('tictac',0)
    c.cam=[(-1,600,1050,1.15,1),(.2,560,1000,1.35,c.d)]
def c15(cena):   # no dia seguinte, eu voltei na oficina. sozinha
    c=cena('15_sozinha','oficina',18,19);ks=c.W(18,'sozinha')-.2
    g=gabi(c,[(-1,lambda t:ad(anda(1.2)(t),hy=6,tilt=.08),5,.6),(ks,ad(NEU,hy=6,tilt=.08,lhx=-30,lhy=80,rhx=30,rhy=80),3,.8)],pos((0,-100),(ks,360),(99,360)),1480,1.0,face=[(-1,dict(sm=-.3,ex=1,yaw=.4,ey=.5,worry=.7))])
    z=ze(c,[(-1,MARTELA,3,.3),(ks,ad(NEU,lhx=-60,lhy=60,rhx=60,rhy=60),3,.8)],900,1480,.95,face=[(-1,dict(sm=0,ex=-1,yaw=-.4,ey=.5)),(ks,dict(sm=0,ex=-1,yaw=-.6,ey=0))])
    c.frente=lambda x,t:bancada(x,lambda x,t:bicicleta(x,760,1196,.85,t,0,COR_DUDA,'quebrada'),t)
    c.som('clang',.2);c.som('clang',.6);c.som('passos',0)
    c.cam=[(-1,540,1060,1.05,1),(ks,360,1040,1.45,.8)]
def c16(cena):   # "Seu Ze, fui eu que quebrei." "Entao quem quebrou, conserta."
    c=cena('16_confessa','oficina',19,21);kq=c.W(19,'fui')-.1;kz=c.T(20)
    g=gabi(c,[(-1,ad(NEU,hy=6,tilt=.08,lhx=-30,lhy=80,rhx=30,rhy=80),3,.8),(kq,treme(ad(NEU,hy=4,lhx=-50,lhy=40,rhx=50,rhy=40),.4),3,.6)],380,1480,1.05,face=fala(kq-.3,kz-.2,dict(sm=-.4,ex=1,yaw=.6,ey=-.1,worry=1,blush=.7,lag=.5),.5,.17))
    z=ze(c,[(-1,ad(NEU,lhx=-60,lhy=60,rhx=60,rhy=60),3,.8),(kz,ad(NEU,lean=.1,rhx=-120,rhy=-40),4,.6)],880,1480,.95,face=[(-1,dict(sm=0,ex=-1,yaw=-.6,ey=.1))]+fala(kz,c.d-.2,dict(sm=.4,ex=-1,yaw=-.6,ey=.1),.5,.2,ini=False))
    c.frente=lambda x,t:bancada(x,lambda x,t:bicicleta(x,760,1196,.85,t,0,COR_DUDA,'quebrada'),t)
    c.cam=[(-1,420,1000,1.6,1),(kz,780,1000,1.4,.6)]
def c17(cena):   # ele me deu a ferramenta e ficou so olhando. eu nao sabia nem por onde comecar
    c=cena('17_ferramenta','oficina',21,23);kn=c.T(22)
    z=ze(c,[(-1,ad(NEU,lean=.1,rhx=-140,rhy=-20),4,.6),(.8,CRUZ,3,.8)],880,1480,.95,face=[(-1,dict(sm=.4,ex=-1,yaw=-.6,ey=.2))],props=[lambda x,J,t:t<.8 and chave(x,J['arms'][1][2][0],J['arms'][1][2][1]-10,1.,-.8)])
    g=gabi(c,[(-1,NEU,3,.8),(.8,ad(NEU,rhx=100,rhy=20,lhx=-40,lhy=60),3,.8),(kn,ad(NEU,hy=8,tilt=.1,rhx=100,rhy=40,lhx=-90,lhy=-80),4,.6)],420,1480,1.05,face=[(-1,dict(sm=-.2,ex=1,yaw=.6,worry=.6)),(kn,dict(sm=-.3,ex=1,yaw=.3,ey=-.4,worry=1,mo=.3))],props=[lambda x,J,t:t>=.8 and chave(x,J['arms'][1][2][0],J['arms'][1][2][1]-10,1.,.6)])
    c.frente=lambda x,t:(bancada(x,lambda x,t:bicicleta(x,760,1196,.85,t,0,COR_DUDA,'quebrada'),t),interroga(x,420,840,t,kn+.2))
    c.som('clang',.8);c.som('grilo',kn+.3)
    c.cam=[(-1,640,1040,1.15,1),(kn,460,1000,1.45,.6)]
def c18(cena):   # ai a Duda chegou. sentou do meu lado. e segurou a corrente
    c=cena('18_duda','oficina',23,24);ks=c.W(23,'sentou')-.2;kc=c.W(23,'segurou')-.2
    c.tras=lambda x,t:bicicleta(x,570,1500,1.0,t,0,COR_DUDA,'quebrada')
    g=gabi(c,[(-1,ad(SENTA(1.),lhx=40,lhy=40,rhx=100,rhy=30),3,.8)],290,1480,1.05,face=[(-1,dict(sm=-.3,ex=1,yaw=.4,ey=.5,worry=.8)),(ks+.2,dict(sm=-.1,ex=1,yaw=.6,ey=0,worry=.6,mo=.3))],props=[chave_mao(1,.9,.6)])
    d=duda(c,[(-1,anda(1.4),5,.8),(ks,SENTA(1.),3,.8),(kc,ad(SENTA(1.),lean=.15,lhx=-90,lhy=40,rhx=-60,rhy=60),3,.7)],pos((0,1250),(ks,850),(99,850)),1480,1.05,face=[(-1,dict(sm=.5,ex=-1,yaw=-.5,ey=.2)),(kc,dict(sm=.6,ex=-1,yaw=-.5,ey=.5))])
    c.som('passos',0);c.som('corrente',kc)
    c.cam=[(-1,640,1080,1.05,1),(kc,560,1140,1.4,.6)]
def c19(cena):   # ela ja sabia. sempre soube
    c=cena('19_sabia','oficina',24,25);ks=c.W(24,'sempre')-.2
    c.tras=lambda x,t:bicicleta(x,570,1500,1.0,t,0,COR_DUDA,'quebrada')
    g=gabi(c,[(-1,ad(SENTA(1.),lhx=40,lhy=40,rhx=100,rhy=30),3,.8)],290,1480,1.05,face=[(-1,dict(sm=-.3,ex=1,yaw=.6,ey=0,worry=1,lag=1,mo=.3)),(ks,dict(sm=.2,ex=1,yaw=.6,ey=0,worry=.8,lag=1))],props=[chave_mao(1,.9,.6)])
    d=duda(c,[(-1,ad(SENTA(1.),lean=.1,lhx=-90,lhy=40,rhx=-60,rhy=60),3,.7)],850,1480,1.05,face=[(-1,dict(sm=.5,ex=-1,yaw=-.6,ey=0,blush=.4)),(ks,dict(sm=.9,ex=-1,yaw=-.6,fecha=.5,blush=.6))])
    c.escuro=lambda t:.2;c.luzes=lambda t:[(560,1100,700,1.)]
    c.cam=[(-1,560,1080,1.5,1),(.2,570,1060,1.8,c.d)]
def c20(cena):   # a gente consertou junto. levou a tarde inteira
    c=cena('20_tarde','oficina',25,26)
    c.tras=lambda x,t:bicicleta(x,570,1500,1.0,t,0,COR_DUDA,'quebrada' if t<c.d-.4 else 'ok')
    g=gabi(c,[(-1,lambda t:ad(SENTA(1.),lean=.15,lhx=60,lhy=60,rhx=130,rhy=(40+30*math.sin(t*9))),3,.4)],290,1480,1.05,face=[(-1,dict(sm=.4,ex=1,yaw=.5,ey=.5))],props=[chave_mao(1,.9,.6)])
    d=duda(c,[(-1,lambda t:ad(SENTA(1.),lean=.15,lhx=-90,lhy=(40+30*math.sin(t*9+1.5)),rhx=-60,rhy=60),3,.4)],850,1480,1.05,face=[(-1,dict(sm=.6,ex=-1,yaw=-.5,ey=.5))])
    c.frente=lambda x,t:relogio_parede(x,960,780,t,2.4,1.)
    c.escuro=lambda t:.35*sm(t/c.d);c.luzes=lambda t:[(lerp(1000,200,t/c.d),lerp(600,900,t/c.d),900,.8)]
    for j in range(4):c.som('clang',.3+j*.6)
    c.cam=[(-1,640,1080,1.15,1),(.2,620,1060,1.25,c.d)]
def c21(cena):   # e a corrente ficou melhor do que antes
    c=cena('21_melhor','oficina',26,27)
    br=lambda t:sm((t-.2)/.4)
    c.tras=lambda x,t:bicicleta(x,560,1500,1.15,t,t*3,COR_DUDA,'ok',br(t))
    c.flash=lambda t:.35*max(0,1-abs(t-.3)/.15);c.som('tlin',.25);c.som('tlin',.7)
    c.cam=[(-1,520,1420,2.2,1),(.3,540,1400,1.9,c.d)]
def c22(cena):   # no sabado, a gente apostou corrida. nos tres
    c=cena('22_trio','muro_dia',27,28);kn=c.W(27,'nós')-.2
    for j,(S,co,sem,x0) in enumerate(((S_SOFIA,COR_SOFIA,24,-500),(S_DUDA,COR_DUDA,22,-260),(S_GABI,COR_GABI,21,-20))):
        q=pos((0,x0+200),(c.d,x0+1150));y=1480-(j%2)*36
        a=c.ator(S,[(-1,pedala(2.6),4,.4)],q,y,.92,face=[(-1,dict(sm=1,ex=1,yaw=.5,mo=.5))],semente=sem)
        a.antes=bici_de(lambda t,q=q:q(t)+40,y,.92,co,'ok',16,brilho=(lambda t:.6) if j==1 else (lambda t:0.))
    c.som('trim',.2);c.som('trim',kn)
    c.cam=[(-1,560,1080,1.05,1)]
def c23(cena):   # hoje o Tonhao voltou na oficina com a balanca. "Seu Ze, essa caiu sozinha mesmo."
    c=cena('23_tonhao','oficina',28,30);kf=c.T(29)
    ang=lambda t:.9+.25*math.sin(t*23)
    ton=c.ator(S_TON,[(-1,anda(1.2),5,.6),(1.,ad(NEU,lhx=60,lhy=40,rhx=150,rhy=20),4,.6),(kf,ad(NEU,tilt=.06,lhx=-40,lhy=60,rhx=150,rhy=20),4,.6)],pos((0,-80),(1.,380),(99,380)),1480,.86,
               face=[(-1,dict(sm=.5,ex=1,yaw=.4))]+fala(kf,c.d-.2,dict(sm=.6,ex=1,yaw=.5,blush=.8,worry=.4),.5,.18,ini=False),props=[balanca_mao(ang,1,.7,False)],semente=3)
    z=ze(c,[(-1,CRUZ,3,.8)],900,1480,.95,face=[(-1,dict(sm=0,ex=-1,yaw=-.5,ey=.2,bravo=.4)),(kf+.6,dict(sm=.3,ex=-1,yaw=-.5,ey=.2))])
    g=gabi(c,[(-1,NEU,3,.8)],120,1500,.85,face=[(-1,dict(sm=.6,ex=1,yaw=.5))],vis=lambda t:t>.5)
    d=duda(c,[(-1,NEU,3,.8)],40,1500,.85,face=[(-1,dict(sm=.6,ex=1,yaw=.5))],vis=lambda t:t>.5)
    c.frente=lambda x,t:bancada(x,None,t)
    c.cam=[(-1,560,1080,1.05,1),(kf,440,1000,1.3,.6)]
def c24(cena):   # "Essa eu conserto. Mas ela vai continuar falando a verdade." (o ponteiro dispara)
    c=cena('24_verdade','oficina',30,None);kv=c.W(30,'verdade')-.2
    ang=lambda t:.9+.25*math.sin(t*23) if t<.9 else (-1.2 if t<kv else -1.2+3.*sm((t-kv)/.3)+.08*math.sin(t*30))
    z=ze(c,[(-1,MARTELA,3,.3),(.9,ad(NEU,lhx=-60,lhy=60,rhx=60,rhy=60),3,.8)],900,1480,.95,face=[(-1,dict(sm=.2,ex=-1,yaw=-.4,ey=.5))]+fala(.9,kv+.4,dict(sm=.6,ex=-1,yaw=-.6,ey=.1),.5,.2,ini=False))
    ton=c.ator(S_TON,[(-1,NEU,3,.8),(kv+.3,ad(GRITO,hy=10),4,.4)],380,1480,.86,face=[(-1,dict(sm=.5,ex=1,yaw=.5,ey=.2)),(kv+.3,dict(sm=-.4,ex=1,yaw=.5,ey=.4,mo=1,worry=1))],semente=3)
    g=gabi(c,[(-1,NEU,3,.8),(kv+.4,ri,5,.5)],120,1500,.85,face=[(-1,dict(sm=.6,ex=1,yaw=.5)),(kv+.4,dict(sm=1,fecha=1,mo=1,blush=.8))])
    d=duda(c,[(-1,NEU,3,.8),(kv+.4,ri,5,.5)],40,1500,.85,face=[(-1,dict(sm=.6,ex=1,yaw=.5)),(kv+.4,dict(sm=1,fecha=1,mo=1,blush=.8))])
    def obj(x,t):
        balanca(x,700,1196,1.,ang(t),t<.9);faisca(x,640,1160,t,.3);faisca(x,760,1150,t,.6)
        if t>kv+.1:u=sm((t-kv-.1)/.2);rr(x,300,860,560,100,24,'#FFFFFF',u);txt(x,'+ 3 kg de coxinha',580,910,52,'#E8442E',u)
    c.frente=lambda x,t:bancada(x,obj,t)
    c.som('clang',.3);c.som('clang',.6);c.som('tlin',.9);c.som('boing',kv);c.som('susto',kv+.3)
    c.cam=[(-1,700,1080,1.2,1),(kv-.3,640,1080,1.45,.4),(kv+.6,560,1080,1.1,.6)]
def monta():
    C_=[]
    def cena(nome,bg,i,ate,adi=.10):
        t0=0 if i==0 else I(i)-adi;t1=FIM if ate is None else I(ate)-adi;c=Cena(nome,bg,round(t0*FPS)/FPS,round(t1*FPS)/FPS);C_.append(c);return c
    cena.C_=C_
    for i in range(1,25):globals()['c%02d'%i](cena)
    C_.sort(key=lambda c:c.t0)
    for a,b in zip(C_,C_[1:]):a.t1=b.t0;a.d=a.t1-a.t0
    return C_
