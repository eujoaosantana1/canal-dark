# Motor "Nesta Cidade": personagem articulado 2D, 100% codigo (cairo + molas + verlet)
import math, random, numpy as np, cv2
try:
    import cairocffi as C
except ImportError:
    import cairo_compat as C
W,H,FPS=1080,1920,60
DUR=12.0; N=int(DUR*FPS); SUB=4; DT=1/(FPS*SUB); BEAT=.5
sm=lambda u:(lambda v:v*v*(3-2*v))(min(1,max(0,u)))
hexc=lambda h:tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
class Spring:
    def __init__(s,x,f=4,z=.6): s.x=x;s.v=0.;s.f=f;s.z=z
    def step(s,t,f=None,z=None):
        w=2*math.pi*(f or s.f); zz=z or s.z
        s.v+=(w*w*(t-s.x)-2*zz*w*s.v)*DT; s.x+=s.v*DT; return s.x
BASE=dict(hx=0,hy=0,lean=0,tilt=0,lhx=-74,lhy=160,rhx=74,rhy=160,lfx=-30,lfy=0,rfx=30,rfy=0,sh=0)
def P(**k): d=dict(BASE); d.update(k); return d
def mir(p):
    q=dict(p); q['hx']=-p['hx'];q['lean']=-p['lean'];q['tilt']=-p['tilt']
    for a in('h','f'):
        q['l'+a+'x']=-p['r'+a+'x'];q['r'+a+'x']=-p['l'+a+'x'];q['l'+a+'y']=p['r'+a+'y'];q['r'+a+'y']=p['l'+a+'y']
    return q
A0=P(hx=-34,hy=14,lean=-.14,tilt=.2,lhx=-150,lhy=-70,rhx=100,rhy=80,lfx=-82,rfx=34)
A2=P(hx=-36,hy=22,lean=.16,tilt=-.2,lhx=-62,lhy=-165,rhx=105,rhy=75,lfx=-70,rfx=70)
W1=P(hy=34,lean=.1,tilt=.18,lhx=-168,lhy=30,rhx=160,rhy=-70,lfx=-92,rfx=92)
X=P(hy=16,tilt=.12,lhx=48,lhy=70,rhx=-48,rhy=95,lfx=26,rfx=-26)
STAR=P(hy=42,lhx=-122,lhy=-125,rhx=122,rhy=-125,lfx=-104,rfx=104)
KR=P(hx=-26,hy=8,lean=-.2,tilt=-.12,lhx=-150,lhy=-60,rhx=100,rhy=110,lfx=-26,rfx=150,rfy=-85)
JUMP=P(hy=-62,lhx=-125,lhy=-112,rhx=125,rhy=-112,lfx=-120,lfy=-92,rfx=120,rfy=-92)
SPIN=P(hy=-12,lhx=-46,lhy=-165,rhx=46,rhy=-165,lfx=0,rfx=26,rfy=-95)
OLA=P(tilt=-.22,lhx=-74,lhy=160,rhx=128,rhy=-70)
# (tempo em s, pose, freq da mola, amortecimento)
DANCA=[(-1,A2,4,.6),(-.5,mir(A0),4,.6),(0,A0,4,.55),(.5,mir(A0),4,.55),(1,A2,4,.55),(1.5,mir(A2),4,.55),(2,W1,3.6,.5),(2.5,mir(W1),3.6,.5),
 (3,X,4.5,.7),(3.5,STAR,4.5,.5),(4,KR,4.5,.55),(4.5,mir(KR),4.5,.55),(4.95,'LIA',8.5,.62),(7.15,OLA,4,.5),(7.72,P(hy=62,lhx=-105,lhy=105,rhx=105,rhy=105,lfx=-45,rfx=45),5,.75),
 (7.97,JUMP,5.5,.8),(8.32,P(hy=62,lhx=-140,lhy=80,rhx=140,rhy=80,lfx=-100,rfx=100),5.5,.55),(8.75,SPIN,4,.75),(10,STAR,4.5,.5),(10.5,A2,4,.5),(11,mir(A2),4,.5),(11.5,A0,4,.55),(12,mir(A0),4,.55)]
TIMIDA=P(lhx=-58,lhy=150,rhx=58,rhy=150,lfx=-24,rfx=24)
COBRE=P(hy=8,tilt=-.06,lhx=-37,lhy=-88,rhx=37,rhy=-88,lfx=-20,rfx=20,sh=14)
ESPIA=P(hy=6,tilt=.1,lhx=-48,lhy=-44,rhx=48,rhy=-44,lfx=-20,rfx=20,sh=12)
LIA=[(-1,TIMIDA,3,.8),(8.75,COBRE,3.6,.68),(10.25,ESPIA,3.2,.75),(11.3,COBRE,4,.7)]
KEYS=list(BASE)
def alvo(seq,t):
    i=max([k for k in range(len(seq)) if seq[k][0]<=t] or [0]); return i,seq[i]
def braco(a,b,l1,l2,out,flex=None,kk=None):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy)or 1; m=(l1+l2)*.995
    if d>m: b=(a[0]+dx/d*m,a[1]+dy/d*m); dx,dy=b[0]-a[0],b[1]-a[1]; d=m
    h=math.sqrt(max(0,l1*l1-(d/2)**2)); k=1 if flex else kk
    nx,ny=-dy/d,dx/d   # normal; lado "para fora"
    s=(-out)*k
    return (a[0]+dx/2+nx*h*s, a[1]+dy/2+ny*h*s), b
class Boneco:
    def __init__(s,seq,ref=None):
        s.seq=seq;s.ref=ref;s.sp={k:Spring(BASE[k]) for k in KEYS}; s.hs=.80 if ref else 1; s.al=Spring(1.24 if ref else 1,5,.8); s.hem=Spring(0,2.2,.28); s.br=None; s.spin=0; s.kl=Spring(1,3.6,.9); s.kr=Spring(1,3.6,.9); s.lp=dict(BASE); s.ar={}
    def step(s,t):
        i,(t0,p,f,z)=alvo(s.seq,t); copia=p=='LIA'
        if copia: p={k:s.ref.sp[k].x for k in KEYS}
        # alvo suavizado: a pose nova entra em rampa, sem degrau
        al=1-math.exp(-DT/.034)
        for k in KEYS: s.lp[k]+=(p[k]-s.lp[k])*al
        q=dict(s.lp)
        s.kl.step(max(-1,min(1,p['lhy']/45)));s.kr.step(max(-1,min(1,p['rhy']/45)))
        s.al.step(1.24 if s.ref and not copia else 1)
        danca=s.ref is not None and not copia and not(7.1<t<8.7)
        for k in KEYS:
            kf,kz=f,z
            if k[1]=='f': kf,kz=max(f,5.5),.85
            if k=='tilt': kf*=.75
            s.sp[k].step(q[k],kf,kz)
        o={k:s.sp[k].x for k in KEYS}
        if danca:
            o['hy']+=13*abs(math.sin(math.pi*t/BEAT))-4
            for c in 'lr':  # arco natural do passo
                o[c+'fy']-=min(46,abs(s.sp[c+'fx'].v)*.07)
        elif s.ref is None: o['hy']+=2.2*math.sin(t*2.6); o['sh']+=2*math.sin(t*2.6+.7)
        o['spin']=2*math.pi*2*sm((t-8.75)/1.25) if s.ref else 0
        s.o=o; J=s.fk(o); 
        s.hem.step(-s.sp['hx'].v*.045-s.sp['lean'].v*6+(22*math.sin(o['spin']) if 8.8<t<10 else 0))
        J['hem']=s.hem.x
        c=math.cos(o['spin']); an=J['an']; an=[(x*(c if abs(c)>.2 else .2*(1 if c>=0 else -1)),y) for x,y in an]
        if s.br is None: s.br=[[[a[0],a[1]+i*21,a[0],a[1]+i*21] for i in range(8)] for a in an]
        for a,ch in zip(an,s.br):
            ch[0][0:2]=a
            for n in ch[1:]:
                vx,vy=(n[0]-n[2])*.988,(n[1]-n[3])*.988; n[2],n[3]=n[0],n[1]; n[0]+=vx+(14*math.sin(t*1.7)*DT*DT*6);n[1]+=vy+2600*DT*DT
            for _ in range(5):
                for i in range(7):
                    p0,p1=ch[i],ch[i+1];dx,dy=p1[0]-p0[0],p1[1]-p0[1];d=math.hypot(dx,dy)or 1;e=(d-21)/d
                    if i==0:p1[0]-=dx*e;p1[1]-=dy*e
                    else:p0[0]+=dx*e/2;p0[1]+=dy*e/2;p1[0]-=dx*e/2;p1[1]-=dy*e/2
        J['br']=[[(n[0],n[1]) for n in ch] for ch in s.br]
        return J
    def ar_(s,nome,base,p,f):
        rx,ry=p[0]-base[0],p[1]-base[1]
        if nome not in s.ar: s.ar[nome]=(Spring(rx,f,.85),Spring(ry,f,.85))
        a,b=s.ar[nome]; return (base[0]+a.step(rx),base[1]+b.step(ry))
    def fk(s,o):
        hip=(o['hx'],-222+o['hy']); L=o['lean']; R=lambda x,y,a:(x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a))
        add=lambda a,b:(a[0]+b[0],a[1]+b[1])
        ch=add(hip,R(0,-118,L)); hA=L*.4+o['tilt']; neck=add(ch,R(0,-14,L)); head=add(neck,R(0,-104*s.hs+o['sh']*.8,hA))
        q=s.al.x; J=dict(hs=s.hs,hip=hip,ch=ch,neck=neck,head=head,hA=hA,L=L,spin=o['spin'],arms=[],legs=[],an=[add(head,R(-96*s.hs,44*s.hs,hA)),add(head,R(96*s.hs,44*s.hs,hA))])
        for c,g in(('l',-1),('r',1)):
            sh=add(ch,R(g*47,6-o['sh'],L)); hd=add(ch,(o[c+'hx']*q,o[c+'hy']*q)); e,h=braco(sh,hd,88*q,86*q,g,None,(s.kl if g<0 else s.kr).x); e=s.ar_('e'+c,sh,e,6.5); h=s.ar_('h'+c,sh,h,14); J['arms'].append((sh,e,h))
            hj=add(hip,(g*25,8)); ft=(o[c+'fx'],-20+o[c+'fy']); k,f=braco(hj,ft,103,103,g,1);k=s.ar_('k'+c,hj,k,9);f=s.ar_('f'+c,hj,f,16); J['legs'].append((hj,k,f))
        return J
def simula():
    lia=Boneco(LIA); so=Boneco(DANCA,lia); F=[]
    cam=[Spring(540,1.1,.95),Spring(960,1.1,.95),Spring(1.0,1.1,.95)]
    face=dict(ex=Spring(0,7,.8),yaw=Spring(0,2.8,.8),blush=Spring(.25,1,1),worry=Spring(0,4,.7),mo=Spring(0,6,.6))
    for i in range(-FPS,N):
        for k in range(SUB):
            t=i/FPS+k*DT
            a=lia.step(t); b=so.step(t)
            c=(540,960,1.0+.012*t) if t<4.75 else (508,890,1.13) if t<7.75 else (545,945,1.02) if t<10.3 else (500,925,1.1)
            for s,v in zip(cam,c): s.step(v,1.6 if 4.7<t<5.6 or 7.7<t<8.6 else .8)
            look=1 if 4.55<t<6.75 or 8.15<t<9.0 or t>10.3 else (-.55 if 2.2<t<3.1 else 0)
            face['ex'].step(look); face['yaw'].step(.75 if 4.8<t<6.75 or 8.2<t<9 or 10.4<t<11.3 else 0)
            face['blush'].step(1 if t>8.2 else .7 if 4.7<t<6.8 else .3); face['worry'].step(1 if t>8.15 or 1.2<t<4.6 else .35); face['mo'].step(1 if 8.15<t<8.9 else 0)
        if i>=0:
            t=i/FPS; bl=0
            for tb in(.9,3.3,4.45,6.7,7.6,10.2): bl=max(bl,1-abs(t-tb-.07)/.08)
            
            bl=max(bl,sm((t-8.93)/.12)-sm((t-10.2)/.15),sm((t-11.42)/.12))
            F.append(dict(t=t,lia=a,so=b,cam=[s.x for s in cam],bl=max(0,bl),**{k:v.x for k,v in face.items()}))
    return F
# ---------- desenho ----------
PELE=hexc('#8A5132');PELE2=hexc('#A9683F');CAB=hexc('#2B1A1F');CAB2=hexc('#4A2C2E');CAM=hexc('#FFF3DC');CAM2=hexc('#E3C9AE')
SAIA=hexc('#1F8A8C');SAIA2=hexc('#14676F');TEN=hexc('#F4503F');MEIA=hexc('#FFF6E6');AMA=hexc('#FFC938')
def curva(a,b,c,n=18):
    # arredonda a articulacao: segue os ossos e suaviza no meio
    pts=[]
    for i in range(n+1):
        u=i/n
        q=((1-u)**2*a[0]+2*u*(1-u)*b[0]+u*u*c[0],(1-u)**2*a[1]+2*u*(1-u)*b[1]+u*u*c[1])
        r=(a[0]+(b[0]-a[0])*u*2,a[1]+(b[1]-a[1])*u*2) if u<.5 else (b[0]+(c[0]-b[0])*(u*2-1),b[1]+(c[1]-b[1])*(u*2-1))
        k=.62; pts.append((q[0]*(1-k)+r[0]*k,q[1]*(1-k)+r[1]*k))
    return pts
def tubo(x,pts,w0,w1,cor):
    L=[];R=[];n=len(pts)
    for i,(px,py) in enumerate(pts):
        a=pts[max(0,i-1)];b=pts[min(n-1,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];d=math.hypot(dx,dy)or 1;w=(w0+(w1-w0)*i/(n-1))/2
        L.append((px-dy/d*w,py+dx/d*w));R.append((px+dy/d*w,py-dx/d*w))
    x.set_source_rgb(*cor);x.move_to(*L[0]);[x.line_to(*p) for p in L[1:]+R[::-1]];x.close_path();x.fill()
    for p,w in((pts[0],w0),(pts[-1],w1)): x.arc(p[0],p[1],w/2,0,7);x.fill()
def elip(x,cx,cy,rx,ry,a=0):
    x.save();x.translate(cx,cy);x.rotate(a);x.scale(max(rx,.1),max(ry,.1));x.new_sub_path();x.arc(0,0,1,0,2*math.pi);x.restore()
def desenha(x,J,f=None,sil=False):
    K=(0,0,0); c=(lambda v:K) if sil else (lambda v:v)
    if sil and J['spin']:
        k=math.cos(J['spin']); k=k if abs(k)>.28 else .28*(1 if k>=0 else -1)
    else: k=1
    x.save(); x.scale(k,1)
    # pernas
    for (a,b,d),g in zip(J['legs'],(-1,1)):
        p=curva(a,b,d); tubo(x,p,42,31,c(PELE))
        if not sil: tubo(x,[(q[0]-6,q[1]) for q in p],20,13,PELE2)
        tubo(x,p[12:],36,33,c(MEIA))
        if not sil:
            x.set_source_rgb(*SAIA);x.set_line_width(5);q=p[13];x.move_to(q[0]-16,q[1]);x.line_to(q[0]+16,q[1]);x.stroke()
        lift=min(1,max(0,-(d[1]+20)/90)); x.save();x.translate(d[0],d[1]);x.rotate(g*(.5*lift))
        x.set_source_rgb(*c(MEIA));x.move_to(-22,21);x.curve_to(-26,12,g*40+8*g+22,12,g*18+26,21) if 0 else None
        x.new_path();x.move_to(-21,-8);x.curve_to(-24,0,-24,14,-22,18);x.line_to(22,18);x.curve_to(24,14,24,0,21,-8);x.close_path();x.set_source_rgb(*c(TEN));x.fill()
        elip(x,g*13,9,27,14);x.fill()
        x.set_source_rgb(*c(CAM));x.rectangle(-24 if g>0 else -40,15,64,7);x.fill()
        if not sil: 
            x.set_line_width(3.5); [ (x.move_to(g*6-9,yy),x.line_to(g*6+9,yy-2),x.stroke()) for yy in(-3,4)]
        x.restore()
    hip,ch,L=J['hip'],J['ch'],J['L']
    # saia
    kx=[J['legs'][0][1][0],J['legs'][1][1][0]]; hl=min(hip[0]-78,kx[0]-32)+J['hem'];hr=max(hip[0]+78,kx[1]+32)+J['hem'];hy=hip[1]+86; e=J['hem']
    x.save();x.move_to(hip[0]-42,hip[1]-22);x.curve_to(hip[0]-58,hip[1]+12,hl+8,hy-40,hl,hy-abs(e)*.25);n=5
    for i in range(n):
        a=hl+(hr-hl)*i/n;b=hl+(hr-hl)*(i+1)/n;x.curve_to(a+(b-a)*.3,hy+15,a+(b-a)*.7,hy+15,b,hy+(3 if i<n-1 else -abs(e)*.25))
    x.curve_to(hr-8,hy-40,hip[0]+58,hip[1]+12,hip[0]+42,hip[1]-22);x.close_path();x.set_source_rgb(*c(SAIA))
    if sil:x.fill()
    else:
        x.fill_preserve();x.clip()
        for i in range(1,n): # pregas
            a=hl+(hr-hl)*i/n;s0=hip[0]-40+80*i/n;x.set_source_rgba(*SAIA2,.75);x.move_to(s0,hip[1]-20);x.line_to(a-3,hy+16);x.line_to(a+17,hy+16);x.close_path();x.fill()
        x.set_source_rgba(1,.8,.45,.28);x.move_to(hip[0]-50,hip[1]-25);x.line_to(hl-5,hy+20);x.line_to(hl+34,hy+20);x.line_to(hip[0]-26,hip[1]-25);x.fill()
    x.restore()
    # camiseta
    x.save();x.translate(*hip);x.rotate(L);b=118
    x.move_to(-45,-6);x.curve_to(-46,-50,-50,-80,-58,-b+4);x.curve_to(-50,-b-14,-26,-b-20,0,-b-18);x.curve_to(26,-b-20,50,-b-14,58,-b+4);x.curve_to(50,-80,46,-50,45,-6);x.curve_to(20,4,-20,4,-45,-6);x.close_path()
    x.set_source_rgb(*c(CAM))
    if sil:x.fill()
    else:
        x.fill_preserve();x.clip();g=C.LinearGradient(-55,0,60,0);g.add_color_stop_rgba(0,1,.85,.5,.5);g.add_color_stop_rgba(.4,1,.9,.7,0);g.add_color_stop_rgba(1,.55,.3,.35,.45);x.set_source(g);x.paint()
        x.set_source_rgb(*AMA);x.save();x.translate(0,-62);  # sol estampado
        x.arc(0,0,13,0,7);x.fill();x.set_line_width(4.5);x.set_line_cap(1)
        for i in range(8):
            an=i*math.pi/4;x.move_to(19*math.cos(an),19*math.sin(an));x.line_to(26*math.cos(an),26*math.sin(an));x.stroke()
        x.restore()
    x.restore()
    if not sil: tubo(x,[J['neck'],(J['neck'][0],J['neck'][1]+12)],34,38,hexc('#6E3F28'))
    else: tubo(x,[J['head'],J['ch']],40,40,K)
    x.restore()
    def trancas():
        for chn in J['br']:
            for i in range(1,7):
                p,q=chn[i-1],chn[i];an=math.atan2(q[1]-p[1],q[0]-p[0]);w=19-i*.9
                x.set_source_rgb(*c(CAB));elip(x,(p[0]+q[0])/2,(p[1]+q[1])/2,15,w,an);x.fill()
                if not sil:
                    x.set_source_rgba(*CAB2,.9);elip(x,(p[0]+q[0])/2-5,(p[1]+q[1])/2-2,9,w*.35,an+(.7 if i%2 else -.7));x.fill()
            q=chn[6];x.set_source_rgb(*c(TEN));x.arc(q[0],q[1],12,0,7);x.fill();r=chn[7];x.set_source_rgb(*c(CAB));elip(x,(q[0]*.4+r[0]*.6),(q[1]*.4+r[1]*.6)+4,14,17);x.fill()
    trancas()
    x.save();x.scale(k,1)
    # cabeca
    x.save();x.translate(*J['head']);x.rotate(J['hA']);x.scale(J['hs'],J['hs']);yw=0 if f is None else f['yaw'];Y=yw*20
    x.set_source_rgb(*c(CAB));elip(x,-Y*.3,-14,116,114);x.fill()
    if sil: elip(x,0,8,106,104);x.fill()
    else:
        x.set_source_rgb(*PELE);elip(x,-100-Y*.5,20,17,22);x.fill();elip(x,100-Y*.8,20,17,22);x.fill()
        x.set_source_rgb(*AMA);x.arc(-103-Y*.5,44,6,0,7);x.fill();x.arc(103-Y*.8,44,6,0,7);x.fill()
        x.save();elip(x,Y*.25,16,99,93);x.set_source_rgb(*PELE);x.fill_preserve();x.clip()
        g=C.RadialGradient(-55,-10,10,-30,10,150);g.add_color_stop_rgba(0,.86,.55,.33,.85);g.add_color_stop_rgba(.55,.72,.44,.27,.5);g.add_color_stop_rgba(1,.35,.14,.16,.45);x.set_source(g);x.paint()
        for s in(-1,1): 
            g=C.RadialGradient(s*56+Y,46,2,s*56+Y,46,30);al=.75*max(0,min(1,f['blush']));g.add_color_stop_rgba(0,.95,.27,.22,al);g.add_color_stop_rgba(1,.95,.27,.22,0);x.set_source(g);x.paint()
        # franja repartida
        x.set_source_rgb(*CAB);x.move_to(-130,-120);x.line_to(-130,10);x.curve_to(-92,-8,-50,-30,-4+Y*.9,-72);x.curve_to(44+Y*.4,-34,92,-8,130,10);x.line_to(130,-120);x.close_path();x.fill()
        x.restore()
        x.set_source_rgba(*CAB2,1);x.set_line_width(5);x.set_line_cap(1)
        for r in(0,1,2): x.move_to(-18-r*20+Y*.6,-76+r*9-8);x.curve_to(-46-r*14,-70+r*8,-74-r*8,-48+r*8,-92+r*2,-22+r*3);x.stroke()
        x.set_source_rgba(1,.72,.36,.75);x.set_line_width(7);x.arc(-Y*.3,-14,110,math.pi*1.03,math.pi*1.36);x.stroke()
        ex=f['ex'];bl=f['bl']
        for s in(-1,1):
            cx=s*41+Y;cy=14;ry=27*(1-bl)
            if bl>.8:
                x.set_source_rgb(*CAB);x.set_line_width(6);x.arc(cx,cy-4,20,.35,math.pi-.35);x.stroke();continue
            x.save();elip(x,cx,cy,24,ry);x.set_source_rgb(1,.99,.95);x.fill_preserve();x.clip()
            px=cx+ex*10;x.set_source_rgb(*hexc('#3A1D17'));elip(x,px,cy+1,16.5,19);x.fill();x.set_source_rgb(*hexc('#8C4A22'));elip(x,px,cy+9,10,8);x.fill();x.set_source_rgb(.08,.03,.04);elip(x,px,cy+1,9,11);x.fill()
            x.set_source_rgb(1,1,1);x.arc(px-6,cy-7,5.5,0,7);x.fill();x.arc(px+6,cy+8,2.6,0,7);x.fill()
            x.set_source_rgba(.2,.08,.12,.22);x.rectangle(cx-30,cy-30,60,13);x.fill();x.restore()
            x.set_source_rgb(*CAB);x.set_line_width(6.5);x.save();x.translate(cx,cy);x.scale(1,max(.1,1-bl));x.arc(0,0,26,math.pi*1.12,math.pi*1.88);x.restore();x.stroke()
            w=f['worry'];x.set_line_width(8);x.move_to(cx-s*17,cy-38-w*10);x.curve_to(cx-s*5,cy-45-w*5,cx+s*10,cy-45+w*3,cx+s*22,cy-36+w*6);x.stroke()
        x.set_source_rgba(.36,.15,.11,.8);x.set_line_width(5);x.arc(Y*1.5,40,8,.3,math.pi-.3);x.stroke()
        mo=max(0,f['mo']);x.set_source_rgb(*hexc('#4A1418'))
        if mo>.15: elip(x,Y*1.2,70,11,13*mo);x.fill()
        else:
            x.set_line_width(5.5);a=Y*1.2;w=f['worry'];x.move_to(a-19,68);x.curve_to(a-10,68-7*w,a-5,68+9,a,68+2*w);x.curve_to(a+6,68-8*w,a+11,68+5,a+19,67);x.stroke()
    # xuxinhas
    x.set_source_rgb(*c(AMA));
    for s in(-1,1): elip(x,s*99-Y*.5,46,12,15);x.fill()
    x.restore()
    for (a,b,d),g in zip(J['arms'],(-1,1)):
        p=curva(a,b,d)
        if not sil and d[1]<a[1]+20:
            tubo(x,p[6:],40,33,hexc('#5A2C20')); q=p[-1];r=p[-3];an=math.atan2(q[1]-r[1],q[0]-r[0]);x.save();x.translate(q[0],q[1]);x.rotate(an);x.set_line_cap(1);x.set_line_width(18)
            for ang,ln in((-.42,23),(-.14,28),(.14,28),(.42,23)): x.move_to(5,ang*18);x.line_to(5+ln*math.cos(ang),ang*18+ln*math.sin(ang));x.stroke()
            elip(x,6,0,21,20);x.fill();x.restore()
        tubo(x,p,33,26,c(PELE))
        if not sil: tubo(x,[(q[0]-5,q[1]-1) for q in p[:-1]],15,10,PELE2)
        q=p[-1];r=p[-3];an=math.atan2(q[1]-r[1],q[0]-r[0]);x.save();x.translate(q[0],q[1]);x.rotate(an);x.set_source_rgb(*c(PELE))
        for j,(ang,ln) in enumerate(((-.42,23),(-.14,28),(.14,28),(.42,23))):
            x.set_line_width(11);x.set_line_cap(1);x.move_to(5,ang*18);x.line_to(5+ln*math.cos(ang),ang*18+ln*math.sin(ang));x.stroke()
        elip(x,6,0,17,16);x.fill();x.set_line_width(11);x.move_to(0,-g*8*(1 if d[1]>a[1] else -1)*-1);x.line_to(15,g*20*(1 if d[1]>a[1] else -1)*-1*-1);x.stroke()
        if not sil:
            x.set_source_rgba(.35,.14,.1,.45);x.set_line_width(2.5)
            for ang in(-.28,0,.28): x.move_to(19,ang*22);x.line_to(29,ang*26);x.stroke()
        x.restore()
        tubo(x,p[:8],46,50,c(CAM))
        if not sil: 
            tubo(x,[(z[0]+9,z[1]+3) for z in p[1:7]],18,22,CAM2)
            n=p[7];m=p[5];dx,dy=n[0]-m[0],n[1]-m[1];l=math.hypot(dx,dy)or 1;x.set_source_rgb(*SAIA);x.set_line_width(6);x.move_to(n[0]-dy/l*23,n[1]+dx/l*23);x.line_to(n[0]+dy/l*23,n[1]-dx/l*23);x.stroke()
    x.restore()
