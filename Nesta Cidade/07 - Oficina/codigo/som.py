import sys,os,wave;from cenas import *
SR=48000;n=int(SR*FIM);M=np.zeros((n,2));F=np.zeros((n,2));rg=np.random.default_rng(3);T=lambda d:np.arange(int(d*SR))/SR
def put(B,s,t,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=n:return
    s=s[:n-i]*g;B[i:i+len(s),0]+=s*(1-max(0,pan));B[i:i+len(s),1]+=s*(1+min(0,pan))
hp=lambda x:np.diff(x,prepend=0)
def kick():t=T(.28);return np.sin(2*np.pi*(48*t+26*(1-np.exp(-t*32))/5))*np.exp(-t*13)
def tom(f):t=T(.2);return np.sin(2*np.pi*(f*t+f*.02*(1-np.exp(-t*40))))*np.exp(-t*18)
def clap():t=T(.2);e=sum(np.exp(-np.maximum(0,t-a)*90)*(t>=a) for a in(0,.011,.023))*.4+np.exp(-t*24)*.5;return hp(rg.normal(size=len(t)))*e*.5
def hat():t=T(.09);return hp(hp(rg.normal(size=len(t))))*np.exp(-t*64)*.22
def pl(f,d=.9,b=5):t=T(d);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(b+3*k))/k for k in(1,2,3,4))*.5*np.minimum(1,t*400)
def bass(f):t=T(.24);return np.tanh(2*np.sin(2*np.pi*f*t))*np.exp(-t*7)*np.minimum(1,t*200)
def pad(fs,d,br=.5):
    t=T(d);e=np.minimum(1,t/.7)*np.minimum(1,(d-t)/.7);return sum(np.sin(2*np.pi*f*t+.6*np.sin(2*np.pi*4.5*t)*.3)+br*.4*np.sin(2*np.pi*f*2.003*t)+.5*np.sin(2*np.pi*f*.997*t) for f in fs)/len(fs)*e*.5
def voz(f,d,vb=6):t=T(d);e=np.minimum(1,t/.06)*np.minimum(1,(d-t)/.08);ph=2*np.pi*f*t+.25*np.sin(2*np.pi*vb*t)*np.minimum(1,t*4)*3*.3;return (np.sin(ph)+.4*np.sin(2*ph)+.2*np.sin(3*ph))*e*.4
N=lambda s:440*2**((s-69)/12)
NT=[67,70,72,74,72,70,67,65]
def groove(a,b,cheio=True,g=1.,mel=True):
    t=a;k=0
    while t<b-.02:
        s=k%16
        if s in(0,3,6,10,12):put(M,kick(),t,(.85 if s in(0,6,12) else .6)*g)
        if s in(4,12):put(M,clap(),t,.7*g)
        if s in(2,7,11,14):put(M,tom(190 if s%2 else 150),t,.42*g,.2)
        put(M,hat(),t,(.6 if s%2 else .9)*g,-.25)
        if s in(0,3,6,8,11,14):put(M,bass([49,49,58.3,65.4][(k//8)%4]),t,.34*g)
        if mel and s in((0,3,6,10,13) if cheio else (0,6,10)):put(M,pl(N(NT[(k*3//2)%8]),.3,9),t,.3*g,.3)
        t+=.125;k+=1
def arp(a,b,ac,passo=.25,g=.22,por=2.):
    t=a;k=0
    while t<b-.1:
        c=ac[int((t-a)/por)%len(ac)];put(M,pl(N(c[[0,2,1,3,2,1][k%6]%len(c)]+12),1.1,3),t,g*(1 if k%2==0 else .7),.25*math.sin(k));t+=passo;k+=1
    t=a;k=0
    while t<b-.3:c=ac[k%len(ac)];d=min(por+.6,b-t);put(M,pad([N(x) for x in c],d),t,g*.55);t+=por;k+=1
def pop(t,f=520,g=.35):s=T(.1);put(F,np.sin(2*np.pi*(f*s+1900*s*s))*np.exp(-s*26),t,g)
def grilo(a,b):
    while a<b:
        for j in range(3):s=T(.05);put(F,np.sin(2*np.pi*4300*s)*np.sin(np.pi*s/.05)**2,a+j*.075,.07,.4)
        a+=.8
def vento(t,d,g=.5):s=T(d);w=np.convolve(rg.normal(size=len(s)),np.ones(22)/22,'same');put(F,w*np.sin(np.pi*s/d)**1.5,t,g)
def freio(t):s=T(.32);put(F,np.sin(2*np.pi*(900*s-1250*s*s))*np.exp(-s*7)*.5+hp(rg.normal(size=len(s)))*np.exp(-s*14)*.3,t-.04,.5)
def passos(a,b,p,g=.2):
    while a<b:s=T(.06);put(F,np.convolve(rg.normal(size=len(s)),np.ones(9)/9,'same')*np.exp(-s*70),a,g);a+=p
MEN=[(57,60,64,69),(53,57,60,65),(55,59,62,67),(52,56,59,64)];MAI=[(60,64,67,72),(55,59,62,67),(57,60,64,69),(53,57,60,65)];LEV=[(60,64,67,72),(53,57,60,65),(55,59,62,67),(60,64,67,72)]
# ---------------- #07 oficina (base do #06) "O gás só acaba quando a família para de conversar" ----------------
C_={c.nome:c for c in monta()};t0=lambda n:C_[n].t0;t1=lambda n:C_[n].t1
def piado(t,g=.22,f0=None):
    f0=f0 or rg.uniform(2600,3600)
    for j in range(int(rg.integers(2,4))):
        s=T(.07);f=f0*(1+.35*np.sin(np.pi*s/.07))*(1+.05*j);ph=2*np.pi*np.cumsum(f)/SR;put(F,np.sin(ph)*np.sin(np.pi*s/.07)**2,t+j*.09,g,rg.uniform(-.6,.6))
def piadeira(a,d=2.,g=.12,dens=9):
    for _ in range(int(d*dens)):piado(a+rg.uniform(0,d),g*rg.uniform(.5,1))
def game(t,g=.12):
    for j,fq in enumerate((880,1175,1320,1760)):s=T(.07);put(F,np.sign(np.sin(2*np.pi*fq*s))*np.exp(-s*20)*.5,t+j*.08,g,.2)
def folhas(t,d=2.2,g=.2):
    k=0
    while k<d:s=T(.08);put(F,hp(rg.normal(size=len(s)))*np.sin(np.pi*s/.08)**2,t+k,g*rg.uniform(.6,1),rg.uniform(-.3,.3));k+=d/14
def range_(t,g=.35):
    s=T(1.6);f=95+25*np.sin(2*np.pi*1.3*s)+40*s;ph=2*np.pi*np.cumsum(f)/SR;v=np.sign(np.sin(ph))*.4+np.sin(3*ph)*.3;put(F,v*np.minimum(1,s*5)*np.minimum(1,(1.6-s)*3)*(.6+.4*np.sin(2*np.pi*7*s)),t,g)
def toc(t,g=.8):
    for j in range(2):s=T(.12);put(F,(np.sin(2*np.pi*190*s)*np.exp(-s*45)+hp(rg.normal(size=len(s)))*np.exp(-s*90)*.4),t+j*.17,g)
def porta_abre(t,g=.3):s=T(.7);f=420+180*np.sin(2*np.pi*.9*s);ph=2*np.pi*np.cumsum(f)/SR;put(F,np.sin(ph)*np.exp(-s*2.5)*np.minimum(1,s*20)*.5,t,g)
def asas(t,d=1.,g=.18):s=T(d);w=hp(rg.normal(size=len(s)));put(F,w*(.5+.5*np.sin(2*np.pi*14*s))**2*np.minimum(1,s/.3),t,g)
def revoada(t,g=.5):
    s=T(2.6);w=np.convolve(rg.normal(size=len(s)),np.ones(4)/4,'same');e=(.55+.45*np.sin(2*np.pi*17*s+3*np.sin(2*np.pi*3*s)))*np.minimum(1,s/.08)*np.exp(-s*.9);put(F,w*e,t,g);piadeira(t,1.6,.16,22)
def puf(t,g=.3):s=T(.35);put(F,np.convolve(rg.normal(size=len(s)),np.ones(30)/30,'same')*np.exp(-s*9)*3,t,g)
def toque(t,g=.32):
    s=T(.55);f=np.where((s*24).astype(int)%2==0,1320,1660);ph=2*np.pi*np.cumsum(f)/SR;put(F,np.sign(np.sin(ph))*.3*np.minimum(1,(.55-s)*30),t,g,.2)
def click(t,g=.4):s=T(.03);put(F,hp(rg.normal(size=len(s)))*np.exp(-s*250),t,g);put(F,np.sin(2*np.pi*2400*s)*np.exp(-s*200),t+.04,g*.6)
def caixinha(a,b,notas,g=.22,passo=.42):
    t=a;k=0
    while t<b-.2:put(M,pl(N(notas[k%len(notas)]+24),1.2,4),t,g,.15*math.sin(k));t+=passo;k+=1
def sino(t,g=.3):
    for j,f in enumerate((1568,2093)):s=T(1.2);put(F,sum(np.sin(2*np.pi*f*k*s)*np.exp(-s*(3+2*k))/k for k in(1,2.76,5.4))*.5,t+j*.12,g,.3)
def moedas(t,g=.28):
    for j in range(5):s=T(.12);f=rg.uniform(3200,4800);put(F,np.sin(2*np.pi*f*s)*np.exp(-s*38)+np.sin(2*np.pi*f*1.5*s)*np.exp(-s*50)*.5,t+j*rg.uniform(.04,.09),g*rg.uniform(.6,1),rg.uniform(-.4,.4))
def boing(t,g=.25):s=T(.45);f=180+260*np.exp(-s*5)*(1+.3*np.sin(2*np.pi*14*s));ph=2*np.pi*np.cumsum(f)/SR;put(F,np.sin(ph)*np.exp(-s*5),t,g)
def rebobina(t,g=.3):
    s=T(.7);f=300+2400*s**2;ph=2*np.pi*np.cumsum(f)/SR;put(F,(np.sign(np.sin(ph))*.25+hp(rg.normal(size=len(s)))*.3)*np.minimum(1,s*10)*np.minimum(1,(.7-s)*8),t,g)
def carimbo(t,g=.6):s=T(.25);put(F,np.sin(2*np.pi*(70*s+40*(1-np.exp(-s*30))/3))*np.exp(-s*16)+hp(rg.normal(size=len(s)))*np.exp(-s*60)*.4,t,g)
def porta_fecha(t,g=.5):s=T(.3);put(F,np.sin(2*np.pi*95*s)*np.exp(-s*14)+hp(rg.normal(size=len(s)))*np.exp(-s*40)*.5,t,g)
def chama(t,g=.35):
    s=T(.9);w=np.convolve(rg.normal(size=len(s)),np.ones(40)/40,'same');put(F,w*np.minimum(1,s*6)*np.exp(-s*2.2)*3+np.sin(2*np.pi*(60*s+40*s*s))*np.exp(-s*4)*.4,t,g)
def tum(t,g=.5):
    for j,f in enumerate((196,185,174,147)):s=T(.32 if j<3 else .9);put(F,np.sign(np.sin(2*np.pi*f*s))*.3*np.exp(-s*(6 if j<3 else 2.5))*np.minimum(1,s*80),t+j*.28,g)
def quack(t,g=.4):
    for j in range(2):s=T(.16);f=520-200*s/.16;ph=2*np.pi*np.cumsum(f)/SR;put(F,np.tanh(3*np.sin(ph)+1.5*np.sin(3*ph))*np.exp(-s*8)*np.minimum(1,s*60)*.5,t+j*.2,g)
def respira(t,g=.25):s=T(1.1);w=hp(rg.normal(size=len(s)));put(F,w*np.sin(np.pi*s/1.1)**2,t,g)
def pagina(t,g=.3):s=T(.22);w=hp(rg.normal(size=len(s)));put(F,w*np.exp(-s*14)*(1+np.sin(2*np.pi*30*s)),t,g)
def clang(t,g=.22):s=T(.5);f=rg.uniform(1800,2600);put(F,(np.sin(2*np.pi*f*s)+.6*np.sin(2*np.pi*f*2.76*s))*np.exp(-s*12)*.5+hp(rg.normal(size=len(s)))*np.exp(-s*80)*.4,t,g,rg.uniform(-.3,.3))
def tlin(t,g=.22):
    for j,f in enumerate((2093,2637,3136)):s=T(.6);put(F,np.sin(2*np.pi*f*s)*np.exp(-s*7),t+j*.06,g,.3)
def clac(t,g=.6):s=T(.15);put(F,hp(rg.normal(size=len(s)))*np.exp(-s*70)+np.sin(2*np.pi*900*s)*np.exp(-s*50)*.6,t,g);s=T(.5);put(F,np.sin(2*np.pi*(1200*s-900*s*s))*np.exp(-s*6)*.3,t+.05,g*.5)
def corrente(t,g=.25):
    for j in range(9):s=T(.04);put(F,hp(rg.normal(size=len(s)))*np.exp(-s*120)+np.sin(2*np.pi*rg.uniform(3000,4500)*s)*np.exp(-s*90)*.5,t+j*rg.uniform(.03,.06),g*rg.uniform(.5,1),rg.uniform(-.3,.3))
def trim(t,g=.3):
    for j in range(2):s=T(.35);put(F,(np.sin(2*np.pi*3150*s)+.5*np.sin(2*np.pi*4200*s))*np.exp(-s*9),t+j*.16,g,.2)
def tictac(t,d=2.,g=.12):
    k=0
    while k<d:s=T(.03);put(F,hp(rg.normal(size=len(s)))*np.exp(-s*200),t+k,g*(1 if int(k*2)%2 else .7));k+=.5
def vupt(t,g=.3):s=T(.45);w=np.convolve(rg.normal(size=len(s)),np.ones(12)/12,'same');put(F,w*np.sin(np.pi*s/.45)**2*2,t,g)
def susto(t,g=.3):s=T(.3);f=600+900*s/.3;ph=2*np.pi*np.cumsum(f)/SR;put(F,np.sin(ph)*np.exp(-s*5)*.6,t,g)
def soluco(t,g=.12):
    for j in range(3):s=T(.12);f=520-180*s/.12;ph=2*np.pi*np.cumsum(f)/SR;put(F,np.sin(ph)*np.sin(np.pi*s/.12),t+j*.22,g)
SONS=dict(clang=clang,tlin=tlin,carimbo=carimbo,clac=clac,corrente=corrente,trim=trim,tictac=lambda t:tictac(t,2.),vupt=vupt,susto=susto,soluco=soluco,tum2=lambda t:tum(t,.35),passos=lambda t:passos(t,t+2.,.45),boing=boing,pop=lambda t:pop(t,900,.3),grilo=lambda t:grilo(t,t+1.),puf=puf)
for c in C_.values():
    for nome,tl,g in c.sons:SONS[nome](c.t0+tl)
# ---- musica ----
groove(0,t1('05_corrida'),True,.75)
arp(t0('06_sofia'),t1('08_chora'),MEN,.5,.15,2.)
put(M,pad([N(45),N(52),N(57)],t1('11_olhar')-t0('09_lupa')),t0('09_lupa'),.16)
put(M,pad([N(40),N(47),N(52)],t1('14_insonia')-t0('12_noite')),t0('12_noite'),.15)
arp(t0('15_sozinha'),t1('17_ferramenta'),MEN,.5,.12,2.)
put(M,pad([N(48),N(55),N(64),N(72)],t1('21_melhor')-t0('18_duda')),t0('18_duda'),.18);arp(t0('18_duda'),t1('21_melhor'),MAI,.25,.15,1.)
groove(t0('22_trio'),t1('22_trio'),True,.8)
groove(t0('23_tonhao'),FIM-.4,True,.6)
mus=np.tanh(M*.9);fx=np.tanh(F)
def le(p):
    w=wave.open(p);a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float64)/32768;a=a.reshape(-1,w.getnchannels()).mean(1);return np.interp(np.arange(int(len(a)*SR/w.getframerate()))*w.getframerate()/SR,np.arange(len(a)),a)
if os.path.exists('voz.wav'):
    v=le('voz.wav');v=np.pad(v,(0,max(0,n-len(v))))[:n];v*=.5/np.percentile(abs(v[abs(v)>.02]),95)
    h=int(.02*SR);env=np.convolve(abs(v),np.ones(h*6)/(h*6),'same');dk=np.clip(env/.06,0,1);w_=int(.12*SR);dk=np.convolve(dk,np.ones(w_)/w_,'same');mus*=(1-.62*dk)[:,None]*.62;out=v[:,None]+mus+fx*.55
else:out=mus*.7+fx*.6
out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None];out*=.9/max(.9,abs(out).max())
w=wave.open('som.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes());w.close();print('som.wav',round(n/SR,1),'s')
