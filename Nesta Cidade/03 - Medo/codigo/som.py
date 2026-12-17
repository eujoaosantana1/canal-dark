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
# ---------------- #03 "O medo encolhe" ----------------
C_={c.nome:c for c in monta()};t0=lambda n:C_[n].t0;t1=lambda n:C_[n].t1
def apito(t,desce=True,g=.28):
    s=T(.42);f=np.where(desce,1500*np.exp(-s*3.4),380*np.exp(s*3.4))+18*np.sin(2*np.pi*11*s);ph=2*np.pi*np.cumsum(f)/SR;put(F,(np.sin(ph)+.25*np.sin(2*ph))*np.minimum(1,s*60)*np.minimum(1,(.42-s)*12),t,g)
def boing(t,g=.25):s=T(.25);put(F,np.sin(2*np.pi*(180*s+260*s*np.exp(-s*14)))*np.exp(-s*9)*np.sin(2*np.pi*7*s+.4)**2,t,g)
def toque(t,g=.32):
    s=T(.55);f=np.where((s*24).astype(int)%2==0,1320,1660);ph=2*np.pi*np.cumsum(f)/SR;put(F,np.sign(np.sin(ph))*.3*np.minimum(1,(.55-s)*30),t,g,.2)
def latido(t,g=.55):
    s=T(.2);f=520*np.exp(-s*4);ph=2*np.pi*np.cumsum(f)/SR;v=(np.sin(ph)+.6*np.sin(2*ph)+.4*np.sin(3*ph))*np.exp(-s*14)*np.minimum(1,s*200);n=hp(rg.normal(size=len(s)))*np.exp(-s*30)*.3;put(F,np.tanh((v+n)*2)*.5,t,g,-.2)
def aspirador(a,b,g=.25):
    s=T(b-a);w=np.convolve(rg.normal(size=len(s)),np.ones(6)/6,'same')*.5+.3*np.sin(2*np.pi*165*s)+.15*np.sign(np.sin(2*np.pi*330*s));e=np.minimum(1,s/.15)*np.minimum(1,(b-a-s)/.1);put(F,w*e,a,g,.3)
def trovao(t,g=.75):
    s=T(2.6);b=np.cumsum(rg.normal(size=len(s)));b=b-np.convolve(b,np.ones(4000)/4000,'same');b/=np.abs(b).max();cr=hp(rg.normal(size=len(s)))*np.exp(-s*12)*.6;put(F,(b*np.exp(-s*1.3)*np.minimum(1,s*8)+cr),t,g)
def chuva(a,b,g=.16):
    if b<=a:return
    s=T(b-a);w=hp(rg.normal(size=len(s)));w=np.convolve(w,np.ones(3)/3,'same');e=np.minimum(1,s/.4)*np.minimum(1,(b-a-s)/.4);put(F,w*e,a,g,-.1);put(F,np.roll(w,977)*e,a,g,.1)
def click(t,g=.4):s=T(.03);put(F,hp(rg.normal(size=len(s)))*np.exp(-s*250),t,g);put(F,np.sin(2*np.pi*2400*s)*np.exp(-s*200),t+.04,g*.6)
def porta(t,g=.95):
    s=T(.6);put(F,np.sin(2*np.pi*(70*s+30*np.exp(-s*20)/20))*np.exp(-s*9)+hp(rg.normal(size=len(s)))*np.exp(-s*40)*.5,t,g)
def risada(t,d=1.8,g=.32):
    for v in range(6):
        tt=t+v*.09;f0=rg.uniform(190,330)
        while tt<t+d:
            s=T(.11);ph=2*np.pi*f0*s;vo=(np.sin(ph)+.7*np.sin(2*ph)+.5*np.sin(3*ph)+.35*np.sin(4*ph))*np.sin(np.pi*s/.11)**2;put(F,vo*.3+hp(rg.normal(size=len(s)))*np.sin(np.pi*s/.11)**2*.08,tt,g,rg.uniform(-.5,.5));tt+=rg.uniform(.17,.24)
def plink(t,g=.3):s=T(.12);put(F,np.sin(2*np.pi*2200*s)*np.exp(-s*40)+np.sin(2*np.pi*3300*s)*np.exp(-s*60)*.5,t,g)
def caixinha(a,b,notas,g=.22,passo=.42):
    t=a;k=0
    while t<b-.2:put(M,pl(N(notas[k%len(notas)]+24),1.2,4),t,g,.15*math.sin(k));t+=passo;k+=1
def ninar(a,b,g=.12):
    mel=[(67,.6),(64,.6),(67,.6),(64,.6),(65,.6),(64,.6),(62,1.2)];t=a
    while t<b-.3:
        for x,d in mel:
            if t>=b-.3:break
            put(F,voz(N(x),min(d,b-t)*.95,5),t,g);t+=d
SONS=dict(toque=toque,latido=latido,trovao=trovao,click=click,porta=porta,risada=lambda t,g=1:risada(t),aspirador=None,canto=None)
for c in C_.values():
    for tl,a,b in c.ev:
        (apito(c.t0+tl,b<a) if abs(b-a)>.05 else None)
        if b<=.01:boing(c.t0+tl+.3,.2)
    for nome,tl,g in c.sons:
        if nome=='aspirador':aspirador(c.t0+tl,c.t1,.22)
        elif nome=='canto':ninar(c.t0+tl,c.t1,.1)
        else:SONS[nome](c.t0+tl)
# copo caindo (gancho/fim)
for nn in('03_vacina','28_botao'):
    c=C_[nn];k=[a for a,_,b in c.ev][0];plink(c.t0+k+.55)
# ---- musica ----
groove(0,t0('04_prova'),True,.8);groove(t0('04_prova'),t1('06_terror'),False,.7)
put(M,pad([N(45),N(52),N(57)],t1('06_terror')-t0('06_terror')),t0('06_terror'),.25)
arp(t0('07_davi'),t1('13_mae'),MAI,.25,.2,1.);groove(t0('07_davi'),t1('08c_aspirador'),False,.5,False);groove(t0('09_tampinha'),t1('13_mae'),False,.45,False)
arp(t0('14_misterio'),t1('14_misterio'),MEN,.5,.16,2.);chuva(t0('14_misterio'),t1('14_misterio'),.1)
arp(t0('15_palco'),t1('15_palco'),MEN,.25,.18,1.)
kg=C_['17_grito'];corte=t1('17_grito')   # a trilha corta logo depois do grito
arp(t0('16_volta'),corte,MEN,.5,.2,2.)
# silencio na porta; a noite e so chuva e trovao
noite=t0('19_noite');fimq=t1('27_encolhe')
chuva(noite,fimq,.17);put(M,pad([N(38),N(45)],t0('21_lanterna')-noite+.5),noite,.12)
rev=t0('22_bia_copo');caixinha(rev-.2,t1('23_medo'),[67,64,67,64,65,64,62,60],.16,.5)
put(M,pad([N(48),N(55),N(64)],t1('23_medo')-rev),rev,.12)
arp(t0('24_frente'),t1('24_frente'),MAI,.5,.18,2.)
caixinha(t0('25_dormia'),t1('26_coragem'),[67,64,67,64,65,64,62,60],.15,.5);put(M,pad([N(45),N(52),N(60)],t1('26_coragem')-t0('25_dormia')),t0('25_dormia'),.12)
kv=C_['27_encolhe'].t0+C_['27_encolhe'].W(41,'voltar')
arp(t0('27_encolhe'),kv,MAI,.5,.2,2.);put(M,pad([N(48),N(55),N(64),N(72)],fimq-kv),kv,.22)
groove(t0('28_botao'),FIM-.6,True,.75)
c=C_['28_botao'];kd=[a for a,_,b in c.ev][0]+c.t0
mus=np.tanh(M*.9);fx=np.tanh(F)
def le(p):
    w=wave.open(p);a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float64)/32768;a=a.reshape(-1,w.getnchannels()).mean(1);return np.interp(np.arange(int(len(a)*SR/w.getframerate()))*w.getframerate()/SR,np.arange(len(a)),a)
if os.path.exists('voz.wav'):
    v=le('voz.wav');v=np.pad(v,(0,max(0,n-len(v))))[:n];v*=.5/np.percentile(abs(v[abs(v)>.02]),95)
    h=int(.02*SR);env=np.convolve(abs(v),np.ones(h*6)/(h*6),'same');dk=np.clip(env/.06,0,1);w_=int(.12*SR);dk=np.convolve(dk,np.ones(w_)/w_,'same');mus*=(1-.62*dk)[:,None]*.62;out=v[:,None]+mus+fx*.55
else:out=mus*.7+fx*.6
out[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None];out*=.9/max(.9,abs(out).max())
w=wave.open('som.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes());w.close();print('som.wav',round(n/SR,1),'s')
