# Na minha cidade #03 - "O medo encolhe": cenas alinhadas pelas falas (roteiro.FAL / tempos.json)
from cenarios import *
from roteiro import *
SB=1338
# ---------------- elenco (mesmo esqueleto do #02) ----------------
S_DAVI=esp(th=84,ca=82,to=98,sw=42,ua=78,fa=76,lw=.9,hs=1.04,hair='curto',cab='#22161A',cab2='#40282C',top='#3FA7D6',top2='#2C7FA8',baixo='calca',bc='#C98B4E',bc2='#A66F3A',tenis='#F4503F',barra='#FFFFFF',sol=False,brinco=False,olho=1.1,sobr=7)
S_DAVP=dict(S_DAVI,top='#6C8FD8',top2='#4E6FB8',bc='#6C8FD8',bc2='#4E6FB8',estampa='estrelas',tenis='#E9DCC4',barra='#FFC938')
S_DAVD=dict(S_DAVP,ua=125,fa=122)   # deitado: braco um pouco mais comprido para alcancar o travesseiro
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
# ================= CENAS =================
def c01(cena):   # gancho: Tonhao ja dentro do copo, agulha entrando (o fim do video emenda aqui)
    c=cena('01_regra','postinho',0,2)
    copo_cena(c,0,inicio=True)
    c.cam=[(-1,610,1330,1.32,1),(.1,600,1300,1.4,.4)]
def copo_cena(c,k_enc,inicio=False,k_copo=None):
    """Tonhao + enfermeira (mae); se inicio, ja comeca no copo"""
    ton=c.ator(S_TON,[(-1,ENCOL if inicio else PEITO,3,.8)]+([] if inicio else [(k_enc-.1,ENCOL,4,.7)]),520,1600,.84,
               enc=(lambda t:.32) if inicio else c.enc((0,1),(k_enc,.32)),face=[(-1,dict(worry=1,blush=1,mo=.8,ex=1,yaw=.5,lag=.6) if inicio else dict(bravo=.6,sm=.6))]+([] if inicio else [(k_enc-.3,dict(worry=1,ex=1,yaw=.5,blush=1,mo=.8))]),semente=4)
    mae=c.ator(S_MAE,[(-1,ad(P(),hy=30,lean=-.22,tilt=-.1,lhx=-175,lhy=100,rhx=60,rhy=140,lfx=-40,rfx=50),3,.8)],830,1640,.92,props=[seringa(-1,1.)],face=[(-1,dict(ex=-1,yaw=-.4,sm=.5,ey=.4))],semente=2)
    kc=0 if inicio else (k_copo if k_copo is not None else k_enc+.25)
    def cy(t):u=sm((t-kc)/.3) if not inicio else 1;return lerp(1100,1612,u)
    ton.antes=lambda x,t:(t>=kc or inicio) and copo(x,520,cy(t),250,'tras')
    ton.depois=lambda x,t:(t>=kc or inicio) and copo(x,520,cy(t),250,'frente')
    c.ordem=[ton,mae];return ton,mae
def c02(cena):
    c=cena('02_tonhao','academia',2,3);LEV=ad(P(),hy=26,lhx=-112,lhy=-118,rhx=112,rhy=-118,lfx=-74,rfx=74)
    ton=c.ator(S_TON,[(-1,ad(LEV,hy=70,lhy=-20,rhy=-20),3,.8),(.25,LEV,2.6,.6)],540,1470,.86,face=[(-1,dict(bravo=1)),(.25,dict(bravo=1,mo=1)),(.8,dict(bravo=.3,sm=.8))])
    def barra(x,J,t):
        (a,b,l),(a2,b2,r_)=J['arms'];x.save();x.translate((l[0]+r_[0])/2,(l[1]+r_[1])/2-6);x.rotate(math.atan2(r_[1]-l[1],r_[0]-l[0]));rect(x,-262,-8,524,16,'#C9CFDA')
        for s in(-1,1):
            for d,h,co in((200,118,'#F4503F'),(226,96,'#FFC938'),(248,70,'#3A6EA5')):rr(x,s*d-12,-h,24,2*h,10,co)
        x.restore()
    ton.props=[barra];c.cam=[(-1,540,1000,1.1,1),(.1,540,1060,1.2,.6)]
def c03(cena):
    c=cena('03_vacina','postinho',3,4);k=c.W(3,'cabe')-.05
    for S,xx in((S_NEU,170),(S_K2,330)):c.ator(S,[(-1,NEU,3,.8)],xx,1560,.8,face=[(-1,dict(ex=1,yaw=.4)),(k+.1,dict(ex=1,yaw=.6,mo=.7,ey=.3))],semente=xx)
    ton,mae=copo_cena(c,k,k_copo=c.W(3,'copo')-.05)
    c.ordem=[c.at[0],c.at[1],ton,mae];c.cam=[(-1,560,1080,1.02,1),(k,600,1300,1.3,.9)]
def c04(cena):
    c=cena('04_prova','sala',4,6);kp=c.W(4,'prova')-.05;kf=c.W(5,'formiguinha')-.15
    prof=c.ator(S_PROF,[(-1,NEU,3,.8),(kp-.1,ad(OLA,rhx=110,rhy=-150),4,.6)],250,1480,.86,face=[(-1,dict(sm=.6,ex=1,yaw=.5)),(kp,dict(sm=.9,mo=.8,ex=1,yaw=.5))])
    ks=[]
    for i,(S,xx) in enumerate(((S_K1,560),(S_K2,760),(S_K3,950),(S_K1,660),(S_K3,860))):
        yy=1580 if i<3 else 1470;e=.78 if i<3 else .7
        k_=kf+.08*i;a=c.ator(dict(S,hair='curto') if i==3 else S,[(-1,NEU,3,.8),(k_-.4,ENCOL,4,.7),(k_+.4,corre,7,.8)],pos((-9,xx),(k_+.4,xx),(k_+2.2,xx+900)),yy,e,enc=c.enc((0,1),(kp+.4+.1*i,.8),(k_,.1)),face=[(-1,dict(ex=-1,yaw=-.5,sm=.4)),(kp+.2,dict(ex=-1,yaw=-.5,worry=1,mo=.8,blush=1))],semente=i)
    def fr(x,t):
        if kp-.05<=t<kf:balao(x,430,700,'Prova surpresa!',t-kp+.05,70,-1)
    c.frente=fr;c.cam=[(-1,560,1000,1.04,1),(kf-.2,700,1300,1.25,.8)]
def c05(cena):
    c=cena('05_neuza','cozinha',6,7);r=[c.W(6,'quando')-.1,c.W(6,'toca')-.1,c.W(6,'número')-.1]
    toca=lambda t:any(0<=t-a<.6 for a in r)
    neu=c.ator(S_NEU,[(-1,ad(P(),lhx=-66,lhy=60,rhx=60,rhy=-130),3,.8)]+[(a,ad(ENCOL,rhx=60,rhy=-130),4,.6) for a in r],560,1480,.96,enc=c.enc((0,1),(r[0],.84),(r[1],.68),(r[2],.52)),props=[celular(toca)],
              face=[(-1,dict(sm=.6,ex=1,yaw=.4))]+[(a,dict(worry=1,ex=1,yaw=.5,blush=1,mo=.6,ey=.3)) for a in r])
    for a in r:c.som('toque',a)
    c.cam=[(-1,560,1100,1.12,1),(r[0],560,1180,1.2,.6),(r[2],560,1250,1.32,.6)]
def c06(cena):
    c=cena('06_terror','casa',7,9);ks=c.W(8,'some')-.05
    gente=((S_TON,280,.62),(S_NEU,470,.66),(S_K1,640,.7),(S_K2,800,.7))
    for i,(S,xx,e) in enumerate(gente):
        a=c.ator(S,[(-1,treme(SENTA(1.1),.5),4,.8),(ks-.2,ENCOL,4,.7)],xx,1500,e,anc=(0,-200),enc=c.enc((0,1),(ks+.1*i,0)),face=[(-1,dict(worry=1,ey=.5,ex=.2,blush=.8,mo=.4))],semente=i,chao=False)
    def fr(x,t):
        tv_costas(x,t,True);x.set_source_rgba(0,0,0,.0)
        if t>ks:
            for j in range(6):u=(t-ks)*1.3-j*.07;x.set_source_rgb(*hexc('#FFF3DC'));elip(x,300+j*100+40*math.sin(j*3),1380-max(0,u)*400+max(0,u)**2*600,14,12);x.fill()
    c.frente=fr;c.escuro=lambda t:.55;c.luzes=lambda t:[(540,1350,800,.75+.15*math.sin(t*23))]
    c.cam=[(-1,540,1300,1.18,1),(.1,540,1320,1.24,.3)]
def c07(cena):
    c=cena('07_davi','muro',9,10);ke=c.W(9,'encolho')-.05
    d=c.ator(S_DAVI,[(-1,TIM,3,.8),(.15,OLA,4,.55),(c.W(9,'sete'),ad(OLA,rhx=60,rhy=-130),4,.6),(ke-.1,ENCOL,4,.7),(ke+.7,TIM,3,.8)],540,1440,.95,enc=c.enc((0,1),(ke,.6),(ke+.7,1)),face=[(-1,dict(sm=.8,ex=0)),(ke,dict(worry=1,blush=1,ex=-.3,mo=.4)),(ke+.8,dict(sm=.4,worry=.5))])
    c.cam=[(-1,540,1080,1.18,1),(.1,540,1120,1.26,.4)]
def montagem(cena,nome,bg,i,w0,w1,obj):
    t0=PW(10,w0)-.08;t1=PW(10,w1)-.08 if w1 else I(11)-.10
    c=Cena(nome,bg,round(t0*FPS)/FPS,round(t1*FPS)/FPS);cena.C_.append(c);k=.18
    d=c.ator(S_DAVI,[(-1,TIM,3,.8),(k,ENCOL,5,.7)],420,1480,.95,enc=c.enc((0,1),(k,.32)),face=[(-1,dict(worry=.6,ex=.8,yaw=.4)),(k,dict(worry=1,blush=1,mo=.8,ex=1,yaw=.5,ey=.2))])
    obj(c,d);return c
def c08(cena):
    def cao(c,d):
        c.frente=lambda x,t:cachorro(x,800,1560,1.3,t,lambda t:t>.05);c.som('latido',.05);c.som('latido',.4)
        c.cam=[(-1,600,1250,1.15,1)]
    def inj(c,d):
        m=c.ator(S_MAE,[(-1,ad(P(),lhx=-160,lhy=-40,rhx=60,rhy=140),3,.8)],800,1500,.92,props=[seringa(-1,1.3)],face=[(-1,dict(sm=.7,ex=-1,yaw=-.4))]);c.cam=[(-1,600,1150,1.1,1)]
    def asp(c,d):
        c.frente=lambda x,t:aspirador(x,lerp(980,760,sm(t/.5)),1580,1.2,t,True);c.som('aspirador',0,.8);c.cam=[(-1,600,1250,1.15,1)]
    montagem(cena,'08a_cachorro','muro_dia',10,'cachorro','injeção',cao);montagem(cena,'08b_injecao','postinho',10,'injeção','aspirador',inj);montagem(cena,'08c_aspirador','casa',10,'aspirador',None,asp)
def c09(cena):
    c=cena('09_tampinha','casa',11,12);kt=c.W(11,'tampinha')-.1
    d=c.ator(S_DAVI,[(-1,TIM,3,.8),(kt+.1,ad(TIM,sh=10),3,.8)],620,1500,.92,face=[(-1,dict(ex=-1,yaw=-.4,ey=-.5)),(kt+.1,dict(ex=-1,yaw=-.4,ey=-.6,bravo=.6,sm=-.5))])
    b=c.ator(S_BIA,[(-1,anda(1.6),5,.8),(.8,NEU,3,.8),(kt-.3,ad(NEU,rhx=150,rhy=-140),4,.6),(kt+.1,ad(NEU,rhx=170,rhy=-110),5,.5),(kt+.4,ad(NEU,rhx=150,rhy=-140),5,.5)],pos((-.3,150),(.8,400),(99,400)),1480,.92,face=[(-1,dict(sm=.7,ex=1,yaw=.6)),(kt,dict(sm=1,ex=1,yaw=.6,ey=.5))])
    c.frente=lambda x,t:kt-.05<=t and balao(x,420,620,'Tampinha!',t-kt+.05,74,1)
    c.cam=[(-1,520,1080,1.1,1),(.1,520,1100,1.16,.4)]
def c10(cena):
    c=cena('10_bia','muro',12,13);kn=c.E(12)-.5
    b=c.ator(S_BIA,[(-1,NEU,3,.8),(.3,CRUZ,3,.75),(kn,ad(CRUZ,tilt=-.12,sh=-8),4,.6)],540,1450,.95,face=[(-1,dict(sm=.6,ex=0)),(kn,dict(sm=.9,fecha=1,ey=-.3))])
    c.cam=[(-1,540,1050,1.12,1),(.1,540,1000,1.22,.4)]
def c11(cena):
    c=cena('11_barata','cozinha',13,14);kp=c.W(13,'pega')-.2
    b=c.ator(S_BIA,[(-1,ad(P(),hy=60,lean=.1,lhx=-60,lhy=100,rhx=140,rhy=150,lfx=-60,rfx=60),3,.8),(kp,ad(NEU,rhx=120,rhy=-150),4,.6)],420,1470,.95,face=[(-1,dict(ex=1,ey=.8,sm=.3)),(kp+.2,dict(sm=.8,ex=1,yaw=.4,ey=-.2))])
    def fr(x,t):
        if t<kp+.15:barata(x,lerp(1000,640,sm(t/(kp+.15))),1560,1.4,t)
        else:h=b.mao(t);barata(x,h[0]+6,h[1]-30,1.2,t,-.4)
    c.frente=fr;c.cam=[(-1,560,1200,1.1,1),(kp,540,1050,1.15,.8)]
def c12(cena):
    c=cena('12_trovao','casa',14,15);kt=c.T(14)+.12
    b=c.ator(S_BIA,[(-1,CRUZ,3,.8)],380,1480,.95,face=[(-1,dict(sm=.5,ex=-1,yaw=-.3))])
    d=c.ator(S_DAVI,[(-1,TIM,3,.8),(kt+.05,COBRE,5,.7)],720,1500,.92,enc=c.enc((0,1),(kt+.05,.5)),face=[(-1,dict(ex=-1,yaw=-.4,worry=.5)),(kt+.05,dict(worry=1,mo=.8,blush=1,fecha=1))])
    c.flash=relampago([kt]);c.som('trovao',kt);c.treme=lambda t:max(0,1-abs(t-kt-.25)/.4)
    c.cam=[(-1,540,1080,1.1,1)]
def c13(cena):
    c=cena('13_mae','casa',15,17);ks=c.T(16)+.1
    m=c.ator(S_MAE,[(-1,ad(NEU,rhx=128,rhy=-90),4,.6),(.6,NEU,3,.8),(ks,anda(1.6),5,.8)],pos((-9,700),(ks,700),(ks+1.6,1000)),1480,.92,face=[(-1,dict(sm=.8,ex=-1,yaw=-.5))],vis=lambda t:t<ks+1.7)
    b=c.ator(S_BIA,[(-1,NEU,3,.8),(ks+.2,ad(NEU,rhx=60,rhy=-40),4,.6)],330,1490,.92,face=[(-1,dict(sm=.5,ex=1,yaw=.5)),(ks+.3,dict(sm=.6,ex=1,yaw=.4,ey=.4))])
    d=c.ator(S_DAVI,[(-1,TIM,3,.8)],470,1520,.9,face=[(-1,dict(ex=1,yaw=.5,worry=.5)),(ks+.3,dict(ex=-1,yaw=-.4,ey=-.4,sm=.4))])
    c.cam=[(-1,560,1080,1.08,1),(ks,460,1120,1.16,.5)]
def c14(cena):   # misterio: noite de chuva, close no dedo
    c=cena('14_misterio','quarto',17,20);kq=c.W(18,'quentinho')-.1
    d=davi_deitado(c,[(-1,dict(fecha=1,sm=.3))])
    glow=lambda t:sm((t-kq)/.6)
    def tr(x,t):chuva(x,t,1.)
    def pos_(x,t):
        g_=glow(t)
        if g_>0:
            h=d.mao(t,0);x.set_operator(C.OPERATOR_ADD);g=C.RadialGradient(h[0],h[1],4,h[0],h[1],120);g.add_color_stop_rgba(0,1,.6,.25,.75*g_*(.85+.15*math.sin(t*5)));g.add_color_stop_rgba(1,1,.5,.2,0);x.set_source(g);x.arc(h[0],h[1],120,0,7);x.fill();x.set_operator(C.OPERATOR_OVER)
    c.tras=tr;c.pos=pos_;c.escuro=lambda t:.45;c.luzes=quarto_luz(c)
    c.cam=[(-1,640,1100,1.0,1),(c.T(18),560,1250,1.45,.4),(kq,520,1260,2.1,.45)]
def c15(cena):
    c=cena('15_palco','palco',20,22);ke=c.W(20,'encolhi')-.05;kf=c.W(21,'feijão')-.1;kr=c.W(21,'riu')-.3
    d=c.ator(S_DAVI,[(-1,ad(TIM,sh=10),3,.8),(ke,ENCOL,4,.7)],540,1440,.95,enc=c.enc((0,1),(ke,.55),(kf,.08)),face=[(-1,dict(worry=1,blush=.9)),(ke,dict(worry=1,blush=1,mo=.6,ex=-.3)),(kf,dict(worry=1,blush=1,lag=1,mo=.5))])
    pub=[]
    for i,(S,xx) in enumerate(((S_K1,160),(S_K2,520),(S_K3,880),(S_TON,1040))):
        pub.append(c.ator(S,[(-1,NEU,3,.8),(kr,ri,6,.8)],xx,2250 if S is not S_TON else 2290,1.25 if S is not S_TON else .9,sil=.88,chao=False,semente=i))
    def fr(x,t):
        x.set_source_rgb(*hexc('#3B3348'));x.set_line_width(13);x.move_to(640,1452);x.line_to(640,1080);x.line_to(600,1040);x.stroke();elip(x,640,1456,60,12);x.fill();x.save();x.translate(596,1036);x.rotate(.75);rr(x,-22,-58,44,72,22,'#565070');rr(x,-22,-58,44,40,20,'#B9B4C9');x.restore()
        if t>kf-.1:x.set_source_rgb(*hexc('#6B3A1F'));elip(x,590,1432,16,10,-.2);x.fill();x.set_source_rgba(1,.8,.6,.5);elip(x,586,1428,7,3,-.2);x.fill()
        haha(x,540,1650,t-kr,1.)
    c.frente=fr;c.ordem=[d]+pub;c.som('risada',kr)
    c.cam=[(-1,540,1100,1.1,1),(ke,540,1200,1.2,.6),(kf+.1,548,1405,3.0,.9),(kr,540,1250,1.15,1.2)]
def c16(cena):
    c=cena('16_volta','muro',22,23);kr=c.W(22,'relaxa')-.05
    b=c.ator(S_BIA,[(-1,anda(1.5),5,.8),(kr-.2,ad(NEU,lhx=-100,lhy=-60),4,.6)],pos((-.3,330),(kr-.2,400),(99,400)),1450,.92,face=[(-1,dict(sm=.5,ex=1,yaw=.5)),(kr,dict(sm=.8,ex=1,yaw=.6,ey=.4))])
    d=c.ator(S_DAVI,[(-1,anda(1.8,base=ad(P(),hy=10)),5,.8),(kr-.2,ad(TIM,hy=10,tilt=.2),3,.8)],pos((-.3,560),(kr-.2,640),(99,640)),1470,.9,face=[(-1,dict(worry=1,ey=.8,lag=.5,sm=-.6)),(kr,dict(worry=1,ey=.6,lag=.6,sm=-.6,ex=-1,yaw=-.3))])
    c.frente=lambda x,t:kr-.05<=t and balao(x,380,700,'Relaxa, Tampinha.',t-kr+.05,64,1)
    c.cam=[(-1,520,1050,1.1,1),(.1,520,1060,1.16,.4)]
def c17(cena):
    c=cena('17_grito','muro',23,24);kg=c.W(23,'fácil')-.1;kv=c.W(23,'você!')+.4 if 0 else PW(23,'não')-c.t0-.45
    b=c.ator(S_BIA,[(-1,NEU,3,.8),(kv+.6,ad(NEU,tilt=.1,sh=8),2.5,.9)],330,1450,.92,face=[(-1,dict(sm=.6,ex=1,yaw=.5,ey=.3)),(kg+.1,dict(ex=1,yaw=.5,ey=.2,worry=.6,mo=.3)),(kv+.6,dict(ey=.9,worry=1,sm=-.4,ex=.3))])
    d=c.ator(S_DAVI,[(-1,TIM,3,.8),(kg-.1,GRITO,6,.6)],620,1470,.9,face=[(-1,dict(bravo=.6,ex=-1,yaw=-.4)),(kg,dict(bravo=1,mo=1,ex=-1,yaw=-.4,blush=1))])
    def fr(x,t):
        if kg-.05<=t<kv:balao(x,680,640,'Fácil pra você!',t-kg+.05,70,-1)
        elif t>=kv:balao(x,560,620,'Você não tem medo de nada!',t-kv,44,-1)
    c.frente=fr;c.treme=lambda t:.6*max(0,1-abs(t-kg-.15)/.3);c.cam=[(-1,500,1060,1.12,1),(kg,560,1040,1.3,1.4)]
def c18(cena):
    c=cena('18_porta','casa',24,26);ke=c.T(25);kf=c.W(25,'fechou')-.05
    b=c.ator(S_BIA,[(-1,ad(NEU,tilt=.12,sh=8),3,.8),(ke,anda(1.5),5,.8)],pos((-9,640),(ke,640),(kf-.15,990),(99,990)),1460,.92,face=[(-1,dict(ey=.9,worry=1,sm=-.4))],vis=lambda t:t<kf)
    d=c.ator(S_DAVI,[(-1,ad(TIM,tilt=.15),3,.8)],300,1500,.9,face=[(-1,dict(ex=1,yaw=.5,worry=.8,ey=.2)),(kf+.3,dict(ex=1,yaw=.5,worry=1,ey=.5,sm=-.5))])
    def fr(x,t):
        u=sm((t-kf)/.12)
        x.set_source_rgb(*hexc('#2B1A3F'));rect(x,860,580,lerp(0,260,1-u)*(t>=ke+.6),758,(.15,.08,.1))
        if t<kf:rect(x,860,580,12,758,'#B5794F')
        else:rect(x,860,580,260,758,'#B5794F');rect(x,880,610,220,300,'#A86E46');rect(x,880,950,220,360,'#A86E46');x.set_source_rgb(*hexc('#FFD76B'));x.arc(890,960,14,0,7);x.fill()
    def tr(x,t):
        if ke+.6<=t<kf:rect(x,860,580,260,758,(.15,.08,.1))
    c.meio=tr;c.frente=None;c.tras=None
    def porta(x,t):
        if ke+.6<=t<kf:rect(x,860,580,260,758,(.15,.08,.1));rect(x,1100,580,20,758,'#B5794F')
    c.meio=porta;c.som('porta',kf);c.treme=lambda t:.5*max(0,1-abs(t-kf-.08)/.25)
    c.cam=[(-1,560,1080,1.08,1),(kf+.1,380,1150,1.2,.8)]
def c19(cena):
    c=cena('19_noite','quarto',26,28);kl=c.W(26,'luz')-.05;kr=[c.W(26,'choveu')+.2,kl-.05]
    d=davi_deitado(c,[(-1,dict(fecha=1)),(kr[0]+.05,dict(fecha=0,worry=1,ex=-.5,ey=-.3)),(kr[0]+.8,dict(fecha=1,worry=.6))])
    c.tras=lambda x,t:chuva(x,t,1.6);c.flash=relampago(kr);[c.som('trovao',a) for a in kr];c.som('click',kl)
    lamp=lambda t:.9*(1-sm((t-kl)/.08))
    c.escuro=lambda t:lerp(.3,.94,sm((t-kl)/.1));c.luzes=quarto_luz(c,lamp,.3)
    c.cam=[(-1,620,1050,1.0,1),(.1,620,1080,1.06,.3)]
def c20(cena):
    c=cena('20_dedo','quarto',28,29);ka=c.W(28,'acordei')-.1;kq=c.W(28,'quentinho')-.2
    d=davi_deitado(c,[(-1,dict(fecha=1)),(ka+.1,dict(fecha=0,ex=-.4,worry=.8)),(kq,dict(ex=-1,yaw=-.3,worry=.8,ey=.4))])
    c.tras=lambda x,t:chuva(x,t,1.4)
    def luz(t):
        o=[(670,600,300,.15)];h=d.mao(t,0);k=sm((t-kq)/.4)
        if k>0:o.append((h[0],h[1],170,.6*k))
        if t>ka:o.append((d.cab(t)[0],d.cab(t)[1],150,.25*sm((t-ka)/.4)))
        return o
    c.escuro=lambda t:.95;c.luzes=luz;c.cam=[(-1,600,1260,1.5,1),(kq,540,1260,1.9,.5)]
def c21(cena):   # lanterna: sai da direita e acha a Bia no centro
    c=cena('21_lanterna','quarto',29,31);ka=c.W(29,'lanterna')-.2;kb=c.T(30)
    d=davi_deitado(c,[(-1,dict(ex=-1,yaw=-.3,worry=.8,ey=.3)),(kb-.4,dict(ex=-1,yaw=-.4,worry=1,mo=.5,ey=.4))])
    e=lambda t:.24;b=bia_mini(c,d,e,[(-1,dict(fecha=1,worry=1,sm=-.2))],tr=1.)
    alvo=lambda t:(lerp(1000,b.cab(t)[0],sm((t-ka-.1)/(kb-.25-ka))),lerp(1300,b.cab(t)[1]+30,sm((t-ka-.1)/(kb-.25-ka))))
    def luz(t):
        o=[(670,600,260,.1)]
        if t>ka:a=alvo(t);o.append((a[0],a[1],230,.95))
        return o
    def cone(x,t):
        if t>ka:a=alvo(t);x.set_operator(C.OPERATOR_ADD);g=C.LinearGradient(1150,1420,a[0],a[1]);g.add_color_stop_rgba(0,1,.95,.7,.28);g.add_color_stop_rgba(1,1,.95,.7,.0);x.set_source(g);x.move_to(1150,1400);x.line_to(a[0]-60,a[1]-110);x.line_to(a[0]+60,a[1]+110);x.close_path();x.fill();x.set_operator(C.OPERATOR_OVER)
    c.tras=lambda x,t:chuva(x,t,1.4);c.escuro=lambda t:.96;c.luzes=luz;c.pos=cone;c.som('click',ka)
    c.cam=[(-1,640,1230,1.35,1),(kb-.5,540,1250,1.6,.6)]
def c22(cena):
    c=cena('22_bia_copo','quarto',31,33);kc=c.T(32)
    d=davi_deitado(c,[(-1,dict(ex=-1,yaw=-.4,worry=1,ey=.4))])
    b=bia_mini(c,d,lambda t:.24,[(-1,dict(fecha=1,worry=1,sm=-.2)),(kc,dict(fecha=1,worry=1,mo=.35,sm=.1))],tr=1.)
    def fr(x,t):
        if t>kc:
            h=b.cab(t)
            for j in range(4):u=((t-kc)*.6+j*.25)%1;nota(x,h[0]+40+30*math.sin(t*3+j),h[1]-30-u*160,.7,.9*(1-u))
    c.frente=fr;c.tras=lambda x,t:chuva(x,t,1.2);c.escuro=lambda t:.9
    c.luzes=lambda t:[(b.cab(t)[0],b.cab(t)[1]+40,260,.95)];c.som('canto',kc)
    c.cam=[(-1,520,1250,2.3,1),(.1,525,1240,2.45,.25),(kc,515,1240,2.2,.3)]
def c23(cena):
    c=cena('23_medo','quarto',33,35);kt=c.W(34,'trovão')-.05
    d=davi_deitado(c,[(-1,dict(ex=-1,yaw=-.4,worry=.8,ey=.4))])
    b=bia_mini(c,d,lambda t:.24,[(-1,dict(fecha=1,worry=1,sm=-.3)),(kt,dict(fecha=1,worry=1,mo=.7,blush=1))],tr=1.)
    c.tras=lambda x,t:chuva(x,t,1.4);c.flash=relampago([kt]);c.som('trovao',kt);c.escuro=lambda t:.9
    c.luzes=lambda t:[(b.cab(t)[0],b.cab(t)[1]+40,300,.95),(670,600,300,.15)]
    c.cam=[(-1,600,1230,1.6,1),(.1,560,1240,1.7,.3)]
def c24(cena):
    c=cena('24_frente','casa',35,36);ks=c.W(35,'segurava')-.1
    b=c.ator(S_BIA,[(-1,CRUZ,3,.8),(ks,treme(ad(CRUZ,sh=-6,tilt=-.08),.35),4,.8)],460,1470,.95,face=[(-1,dict(sm=.5,ex=0)),(ks,dict(sm=.3,worry=.5,ey=-.2))])
    d=c.ator(S_DAVI,[(-1,ad(TIM,tilt=.1),3,.8)],700,1510,.9,face=[(-1,dict(ex=-1,yaw=-.4,ey=-.5,sm=.4))])
    c.cam=[(-1,560,1080,1.1,1),(ks,500,1000,1.35,.5)]
def c25(cena):
    c=cena('25_dormia','quarto',36,38);ke=c.W(36,'encolhia')-.1;kt=c.W(37,'tempestade')-.2
    d=davi_deitado(c,[(-1,dict(fecha=1,sm=.2))])
    def bx(t):return lerp(250,d.mao(t,0)[0]-120*.9*.24,sm((t-ke)/.5)) if t>ke else 250
    b=c.ator(S_BIAP,[(-1,ad(CRUZ,sh=6),3,.8),(ke,ad(SENTA(1.),lhx=70,lhy=-10,rhx=120,rhy=-20,lfx=-50,rfx=50),4,.7)],bx,lambda t:lerp(1500,d.mao(t,0)[1]+300*.9*.24,sm((t-ke)/.5)),.9,enc=c.enc((0,1),(ke,.24)),face=[(-1,dict(ex=1,yaw=.4,worry=.8,ey=.3)),(ke,dict(fecha=1,worry=1,sm=-.2))],chao=False,semente=7);c.ordem=[d,b]
    c.tras=lambda x,t:chuva(x,t,1.2);c.flash=relampago([kt,kt+.5]);c.som('trovao',kt)
    lamp=lambda t:.8;c.escuro=lambda t:.7;c.luzes=quarto_luz(c,lamp,.3)
    c.cam=[(-1,560,1180,1.12,1),(ke,520,1240,1.5,.5)]
def sentado(c,face,enc=None,xf=None,yf=None,anc=(0,-182)):
    d=c.ator(S_DAVP,[(-1,ad(NEU,lhx=-60,lhy=90,rhx=-80,rhy=40,tilt=-.1),3,.8)],xf or 790,yf or 1498,.9,face=face,enc=enc,anc=anc,chao=False,semente=3)
    def cob(x,t):cobertor(x,680,1300)
    return d,cob
def c26(cena):
    c=cena('26_coragem','quarto',38,40)
    d,cob=sentado(c,[(-1,dict(ex=-1,yaw=-.5,ey=.5,sm=.2)),(c.T(39),dict(ex=-1,yaw=-.5,ey=.6,sm=.6,lag=.4))])
    b=c.ator(S_BIAP,[(-1,treme(ad(SENTA(1.),lhx=40,lhy=-30,rhx=80,rhy=-30),.6),5,.8)],520,1300,.9*.2,face=[(-1,dict(ex=1,yaw=.5,ey=-.6,worry=1))],chao=False,semente=7)
    c.ordem=[d,b];c.meio=None;d.depois=cob
    c.tras=lambda x,t:chuva(x,t,1.);c.escuro=lambda t:.85
    c.luzes=lambda t:[(600,1180,360,.95)];c.cam=[(-1,620,1180,1.45,1),(.1,600,1190,1.55,.3)]
def c27(cena):
    c=cena('27_encolhe','quarto',40,43);ke=c.W(40,'encolhi')-.05;kv=c.W(41,'voltar')-.1;kb=c.T(42)
    d,cob=sentado(c,[(-1,dict(ex=-1,yaw=-.5,ey=.5,sm=.4)),(ke+.6,dict(ex=-1,yaw=-.5,sm=.7)),(kv+.3,dict(fecha=1,sm=.9))],enc=c.enc((0,1),(ke,.2)),
               xf=pos((-9,790),(ke,790),(ke+.5,600),(99,600)),yf=pos((-9,1498),(ke,1498),(ke+.5,1431),(99,1431)))
    b=c.ator(S_BIAP,[(-1,treme(ad(SENTA(1.),lhx=40,lhy=-30,rhx=80,rhy=-30),.6),5,.8),(ke+.6,ad(SENTA(1.),lhx=40,lhy=-30,rhx=100,rhy=-10),4,.8)],520,1300,.9*.2,face=[(-1,dict(ex=1,yaw=.5,ey=-.6,worry=1)),(ke+.6,dict(ex=1,yaw=.5,sm=.6,worry=.6)),(kv+.3,dict(fecha=1,sm=.9))],chao=False,semente=7)
    c.ordem=[d,b];d.antes=lambda x,t:t>ke+.3 and cob(x,t);d.depois=lambda x,t:t<=ke+.3 and cob(x,t)
    c.tras=lambda x,t:chuva(x,t,1.-.6*sm((t-kv)/1.));c.escuro=lambda t:lerp(.85,.25,sm((t-kv)/.4))
    c.luzes=lambda t:[(560,1220,380,.95),(315,1050,520,.8*sm((t-kv)/.4))]
    c.frente=lambda x,t:kb-.05<=t and balao(x,560,1160,'Boa noite, Tampinha.',t-kb+.05,28,1)
    c.cam=[(-1,640,1180,1.4,1),(ke+.3,560,1220,2.0,.6),(kb,540,1180,2.2,.4)]
def c28(cena):   # botao: segunda dose -> Tonhao vira copo de novo (emenda no 1o quadro)
    c=cena('28_botao','postinho',43,None);ka=c.W(44,'agora')-.05;kd=c.E(44)+.15
    ton=c.ator(S_TON,[(-1,anda(1.4,base=PEITO),5,.8),(1.3,PEITO,3,.8),(kd-.15,ENCOL,4,.7)],pos((-.3,150),(1.3,520),(99,520)),1600,.84,enc=c.enc((0,1),(kd,.32)),face=[(-1,dict(bravo=.3,sm=.9,yaw=.4,ex=.6)),(ka,dict(sm=.5,ex=1,yaw=.5)),(kd-.2,dict(worry=1,ex=1,yaw=.5,blush=1,mo=.8))],semente=4)
    mae=c.ator(S_MAE,[(-1,NEU,3,.8),(ka-.2,ad(P(),hy=30,lean=-.22,tilt=-.1,lhx=-175,lhy=100,rhx=60,rhy=140,lfx=-40,rfx=50),3,.8)],830,1640,.92,props=[seringa(-1,1.)],face=[(-1,dict(sm=.6,ex=-1,yaw=-.4)),(ka,dict(sm=.8,ex=-1,yaw=-.4,mo=.6)),(ka+.4,dict(sm=.8,ex=-1,yaw=-.4,ey=.4))],semente=2)
    kc=kd+.2
    def cy(t):return lerp(1100,1612,sm((t-kc)/.3))
    ton.antes=lambda x,t:t>=kc and copo(x,520,cy(t),250,'tras');ton.depois=lambda x,t:t>=kc and copo(x,520,cy(t),250,'frente')
    c.frente=lambda x,t:ka-.05<=t<kd+.1 and balao(x,600,1000,'Agora, a segunda dose.',t-ka+.05,58,1)
    c.ordem=[ton,mae];c.cam=[(-1,520,1080,1.04,1),(kd-.1,610,1330,1.32,2.2)]
def monta():
    C_=[]
    def cena(nome,bg,i,ate,adi=.10):
        t0=0 if i==0 else I(i)-adi;t1=FIM if ate is None else I(ate)-adi;c=Cena(nome,bg,round(t0*FPS)/FPS,round(t1*FPS)/FPS);C_.append(c);return c
    cena.C_=C_
    for i in range(1,29):globals()['c%02d'%i](cena)
    C_.sort(key=lambda c:c.t0)
    for a,b in zip(C_,C_[1:]):a.t1=b.t0;a.d=a.t1-a.t0
    return C_
