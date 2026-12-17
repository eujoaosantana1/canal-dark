# Motor v2: qualquer corpo, cabelo e roupa com o mesmo esqueleto
from motor import *
def esp(**k):
    d=dict(th=103,ca=103,to=118,sw=47,ua=88,fa=86,lw=1.,hs=1.,hair='trancas',cab='#2B1A1F',cab2='#4A2C2E',pele='#8A5132',pele2='#A9683F',top='#FFF3DC',top2='#E3C9AE',
      baixo='saia',bc='#1F8A8C',bc2='#14676F',tenis='#F4503F',meia='#FFF6E6',barra='#1F8A8C',sol=True,bigode=False,oculos=False,brinco=True,olho=1.,sobr=8,barba=False,costas=False,avental=None,mochila=None,bolso=False,estampa=None,cruz=False); d.update(k); return d
S_LIA=esp(); 
S_LIAC=esp(costas=True)
S_PAI=esp(th=158,ca=152,to=168,sw=80,ua=122,fa=116,lw=1.42,hs=.88,hair='curto',top='#3E5C9A',top2='#2C4475',baixo='calca',bc='#4B3F52',bc2='#372D3E',tenis='#6B4A35',barra='#2C4475',sol=False,bigode=True,barba=True,brinco=False,olho=.82,sobr=13,pele='#7C4629',pele2='#9A5B37')
S_TON=esp(th=140,ca=135,to=165,sw=104,ua=118,fa=108,lw=1.95,hs=.84,hair='faixa',top='#E8442E',top2='#B52F20',baixo='calca',bc='#2F3A4F',bc2='#222B3C',tenis='#FFC938',barra='#FFC938',sol=False,brinco=False,olho=.8,sobr=14,pele='#C98558',pele2='#E0A277',cab='#3A241C')
S_NEU=esp(th=110,ca=110,to=138,sw=74,ua=98,fa=92,lw=1.3,hs=.94,hair='coque',cab='#D9D3DE',cab2='#B4AABF',top='#C85A8E',top2='#9C3F6C',baixo='vestido',bc='#C85A8E',bc2='#9C3F6C',tenis='#7B5AA6',meia='#B97A52',barra='#FFE0EC',sol=False,oculos=True,olho=.8,pele='#B97A52',pele2='#D09468',avental='#FFF3DC')
S_K1=esp(hair='afro',top='#FFC938',top2='#DB9F1F',baixo='calca',bc='#3A6EA5',bc2='#2C5580',sol=False,brinco=False,pele='#6E3F28',pele2='#8C5636',tenis='#2E9E6B',barra='#FFFFFF')
S_K2=esp(hair='bone',cab='#5A3420',cab2='#7C4B2E',top='#7CC6A4',top2='#57A082',baixo='calca',bc='#5B4A78',bc2='#43365B',sol=False,brinco=False,pele='#E0A57C',pele2='#F0BE98',barra='#FFFFFF')
S_K3=esp(hair='curto',cab='#8A4B25',cab2='#AD6735',top='#E58A4B',top2='#B9652F',sol=False,bc='#7B5AA6',bc2='#5D4284',pele='#F0BE98',pele2='#FAD3B4',barra='#FFFFFF')
S_HOM=esp(th=140,ca=135,to=150,sw=66,ua=108,fa=102,lw=1.25,hs=.88,hair='bone',cab='#3A2A2A',top='#5FA08A',top2='#447766',baixo='calca',bc='#8A6B4E',bc2='#6C5239',sol=False,brinco=False,olho=.82,sobr=11,bigode=True,pele='#A76B45',pele2='#C38459',barra='#FFFFFF')
S_MUL=esp(th=135,ca=130,to=140,sw=58,ua=102,fa=98,lw=1.1,hs=.92,hair='afro',top='#E9B44C',top2='#BC8A2C',bc='#A23E48',bc2='#7C2C36',sol=False,olho=.9,pele='#5E3622',pele2='#7B4A30',meia='#5E3622',barra='#FFFFFF')
def som_de(S,danca=True):
    d=dict(S)
    if danca: d.update(hs=S['hs']*.82,ua=S['ua']*1.2,fa=S['fa']*1.2)
    d['costas']=False
    return d
BASE['rot']=0.; KEYS2=list(BASE)
def P(**k): d=dict(BASE); d.update(k); return d
def ad(p,**k): d=dict(BASE); d.update(p); d.update(k); return d
def lerp(a,b,u): return a+(b-a)*u
F0=dict(ex=0,ey=0,yaw=0,blush=.25,worry=.3,mo=0,sm=0,fecha=0,lag=0,bravo=0)
class Ator:
    def __init__(s,S,seq,x=540,y=1418,esc=1.,face=(),ref=None,beat=0,k=1.,spin=None,kf=1.,semente=1,costas=None):
        s.S=S;s.seq=[(t,(ad(p) if isinstance(p,dict) else p),f,z) for t,p,f,z in seq];s.x=x;s.y=y;s.esc=esc;s.face=face;s.ref=ref;s.beat=beat;s.k=k;s.spinf=spin
        s.sp={q:Spring(0 if q not in BASE else BASE[q]) for q in KEYS2};s.lp=dict(BASE);s.hem=Spring(0,2.2,.28);s.kl=Spring(1,3.6,.9);s.kr=Spring(1,3.6,.9);s.ar={};s.br=None
        s.fs={q:Spring(v,(6 if q in('ex','ey','mo','fecha') else 3),.85) for q,v in F0.items()};s.sem=semente;s.ini=True;s.q=S.get('q',S['ua']/88.)
    def px(s,t): return s.x(t) if callable(s.x) else s.x
    def step(s,t):
        i=max([k for k in range(len(s.seq)) if s.seq[k][0]<=t] or [0]);_,p,f,z=s.seq[i];cont=callable(p);cop=p=='REF'
        if cop:p={q:s.ref.sp[q].x for q in KEYS2}
        elif cont:p=p(t)
        al=1-math.exp(-DT/(.034 if not cont else .02))
        for q in KEYS2:
            s.lp[q]+=(p[q]-s.lp[q])*al
            kf,kz=(f,z) if not cont else (7,.9)
            if q[1]=='f' and len(q)==3:kf,kz=max(f,5.5),.85
            if q=='tilt':kf*=.75
            s.sp[q].step(s.lp[q],kf,kz)
        if s.ini:
            for q in KEYS2:s.lp[q]=p[q];s.sp[q].x=p[q];s.sp[q].v=0
        s.kl.step(max(-1,min(1,p['lhy']/45)));s.kr.step(max(-1,min(1,p['rhy']/45)))
        o={q:s.sp[q].x for q in KEYS2}
        if s.beat and not cont and not cop:
            o['hy']+=s.beat*(13*abs(math.sin(math.pi*t/BEAT))-4)
            for c in 'lr':o[c+'fy']-=min(46,abs(s.sp[c+'fx'].v)*.07)
        elif not cont:o['hy']+=2.2*math.sin(t*2.6+s.sem);o['sh']+=2*math.sin(t*2.6+.7+s.sem)
        o['spin']=s.spinf(t) if s.spinf else 0
        J=s.fk(o);s.hem.step(-s.sp['hx'].v*.045-s.sp['lean'].v*6-s.sp['rot'].v*4)
        J['hem']=max(-60,min(60,s.hem.x))
        J['br']=[]
        if s.S['hair']=='trancas':s.tranca(J,o,t)
        # rosto
        al=dict(F0)
        for ft,d in s.face:
            if ft<=t:al.update(d)
        fe=max(al['fecha'],0);
        for q in F0:s.fs[q].step(al[q])
        r=(t+s.sem*.77)%3.3;bl=max(0,1-abs(r-3.1)/.08)
        J['f']={q:v.x for q,v in s.fs.items()};J['f']['bl']=max(bl,min(1,max(0,J['f']['fecha'])));J['t']=t
        s.ini=False;return J
    def glob(s,J,p):  # ponto local -> apos rotacao/giro
        hx,hy=J['hip'];a=J['rot'];k=J['kk'];x,y=p[0]-hx,p[1]-hy;x,y=x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a);return ((x+hx)*k,y+hy)
    def tranca(s,J,o,t):
        an=[s.glob(J,p) for p in J['an']];wx=s.px(t)/s.esc
        if s.br is None or s.ini:s.br=[[[a[0]+wx,a[1]+i*21,a[0]+wx,a[1]+i*21] for i in range(8)] for a in an]
        for a,ch in zip(an,s.br):
            ch[0][0:2]=(a[0]+wx,a[1])
            for n in ch[1:]:
                vx,vy=(n[0]-n[2])*.988,(n[1]-n[3])*.988;n[2],n[3]=n[0],n[1];n[0]+=vx+14*math.sin(t*1.7)*DT*DT*6;n[1]+=vy+2600*DT*DT
            for _ in range(5):
                for i in range(7):
                    p0,p1=ch[i],ch[i+1];dx,dy=p1[0]-p0[0],p1[1]-p0[1];d=math.hypot(dx,dy)or 1;e=(d-21)/d
                    if i==0:p1[0]-=dx*e;p1[1]-=dy*e
                    else:p0[0]+=dx*e/2;p0[1]+=dy*e/2;p1[0]-=dx*e/2;p1[1]-=dy*e/2
        J['br']=[[(n[0]-wx,n[1]) for n in ch] for ch in s.br]
    def ar_(s,nome,base,p,f):
        rx,ry=p[0]-base[0],p[1]-base[1]
        if nome not in s.ar or s.ini:s.ar[nome]=(Spring(rx,f,.85),Spring(ry,f,.85))
        a,b=s.ar[nome];return (base[0]+a.step(rx),base[1]+b.step(ry))
    def fk(s,o):
        S=s.S;lt=S['th']+S['ca'];w=S['sw']/47.;q=s.q;L=o['lean'];kl=lt/206.
        R=lambda x,y,a:(x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a));add=lambda a,b:(a[0]+b[0],a[1]+b[1])
        hip=(o['hx'],-(lt*.985+19)+o['hy']*kl);ch=add(hip,R(0,-S['to'],L));hA=L*.4+o['tilt'];neck=add(ch,R(0,-14,L));head=add(neck,R(0,-104*S['hs']+o['sh']*.8,hA))
        c=math.cos(o['spin']);kk=c if abs(c)>.28 else .28*(1 if c>=0 else -1)
        J=dict(kk=kk,rot=o['rot'],hip=hip,ch=ch,neck=neck,head=head,hA=hA,L=L,arms=[],legs=[],an=[add(head,R(g*96*S['hs'],44*S['hs'],hA)) for g in(-1,1)])
        for c,g in(('l',-1),('r',1)):
            sh=add(ch,R(g*47*w,6-o['sh'],L));hd=add(ch,(o[c+'hx']*q+g*(w-1)*47*max(-1,min(1,g*o[c+'hx']/70)),o[c+'hy']*q));e,h=braco(sh,hd,S['ua'],S['fa'],g,None,(s.kl if g<0 else s.kr).x);e=s.ar_('e'+c,sh,e,6.5);h=s.ar_('h'+c,sh,h,14);J['arms'].append((sh,e,h))
            hj=add(hip,(g*25*w**.8,8));ft=(o[c+'fx']*(w**.6),-20+o[c+'fy']*kl);k,f=braco(hj,ft,S['th'],S['ca'],g,1);k=s.ar_('k'+c,hj,k,9);f=s.ar_('f'+c,hj,f,16);J['legs'].append((hj,k,f))
        return J
def estrela(x,cx,cy,r):
    x.move_to(cx,cy-r)
    for i in range(1,10):a=-math.pi/2+i*math.pi/5;rr_=r if i%2==0 else r*.45;x.line_to(cx+rr_*math.cos(a),cy+rr_*math.sin(a))
    x.close_path();x.fill()
def mao(x,S,q,r,g,cima,c,cont=0):
    an=math.atan2(q[1]-r[1],q[0]-r[0]);x.save();x.translate(q[0],q[1]);x.rotate(an);e=S['lw']**.6;x.scale(e,e);x.set_line_cap(1)
    for ang,ln in((-.42,23),(-.14,28),(.14,28),(.42,23)):x.set_line_width(11+cont);x.move_to(5,ang*18);x.line_to(5+ln*math.cos(ang),ang*18+ln*math.sin(ang));x.stroke()
    elip(x,6,0,17+cont/2,16+cont/2);x.fill()
    if not cont:x.set_line_width(11);x.move_to(0,g*8*cima);x.line_to(15,g*20*cima);x.stroke()
    x.restore()
def desenha2(x,J,S,sil=False,partes='tudo',limpa=False):
    K=(0,0,0);c=(lambda h:K) if sil else (lambda h:hexc(h) if isinstance(h,str) else h);f=J['f'];lw=S['lw'];w=S['sw']/47.
    ent=lambda:(x.save(),x.scale(J['kk'],1),x.translate(*J['hip']),x.rotate(J['rot']),x.translate(-J['hip'][0],-J['hip'][1]))
    hip,ch,L=J['hip'],J['ch'],J['L'];hs=S['hs']
    if partes in('tudo','corpo'):
        ent()
        if S['mochila'] and not S['costas']:
            x.save();x.translate(*ch);x.rotate(L);x.set_source_rgb(*c(S['mochila']));
            for g in(-1,1):elip(x,g*50*w,50,18,54);x.fill()
            x.restore()
        for (a,b,d),g in zip(J['legs'],(-1,1)):
            p=curva(a,b,d);calca=S['baixo']=='calca'
            if calca:
                tubo(x,p[:17],54*lw**.85,36*lw**.7,c(S['bc']))
                if not sil:tubo(x,[(q[0]+8,q[1]) for q in p[1:-1]],16*lw**.5,12,c(S['bc2']))
            else:
                tubo(x,p,42*lw**.6,31*lw**.5,c(S['pele']))
                if not sil:tubo(x,[(q[0]-6,q[1]) for q in p],18,12,c(S['pele2']))
                tubo(x,p[12:],36*lw**.4,33*lw**.4,c(S['meia']))
            lift=min(1,max(0,-(d[1]+20)/90));x.save();x.translate(d[0],d[1]);x.rotate(g*.5*lift);e=lw**.5;x.scale(e,1)
            x.move_to(-21,-8);x.curve_to(-24,0,-24,14,-22,18);x.line_to(22,18);x.curve_to(24,14,24,0,21,-8);x.close_path();x.set_source_rgb(*c(S['tenis']));x.fill();elip(x,g*13,9,27,14);x.fill();x.set_source_rgb(*c('#FFF3DC' if S['tenis']!='#6B4A35' else '#3D2A20'));x.rectangle(-24 if g>0 else -40,15,64,7);x.fill();x.restore()
        if S['baixo'] in('saia','vestido'):
            kx=[J['legs'][0][1][0],J['legs'][1][1][0]];ab=78*w**.8;H=(86 if S['baixo']=='saia' else 112)*S['th']/103;e=J['hem'];hl=min(hip[0]-ab,kx[0]-32)+e;hr=max(hip[0]+ab,kx[1]+32)+e;hy=hip[1]+H;n=5;cw=42*w
            x.save();x.move_to(hip[0]-cw,hip[1]-22);x.curve_to(hip[0]-cw-16,hip[1]+12,hl+8,hy-40,hl,hy-abs(e)*.25)
            for i in range(n):
                a=hl+(hr-hl)*i/n;b=hl+(hr-hl)*(i+1)/n;x.curve_to(a+(b-a)*.3,hy+15,a+(b-a)*.7,hy+15,b,hy+(3 if i<n-1 else -abs(e)*.25))
            x.curve_to(hr-8,hy-40,hip[0]+cw+16,hip[1]+12,hip[0]+cw,hip[1]-22);x.close_path();x.set_source_rgb(*c(S['bc']))
            if sil:x.fill()
            else:
                x.fill_preserve();x.clip()
                for i in range(1,n):a=hl+(hr-hl)*i/n;s0=hip[0]-cw+2*cw*i/n;x.set_source_rgba(*hexc(S['bc2']),.75);x.move_to(s0,hip[1]-20);x.line_to(a-3,hy+16);x.line_to(a+17,hy+16);x.close_path();x.fill()
                x.set_source_rgba(1,.8,.45,.28);x.move_to(hip[0]-cw-8,hip[1]-25);x.line_to(hl-5,hy+20);x.line_to(hl+34,hy+20);x.line_to(hip[0]-26,hip[1]-25);x.fill()
                if S['avental']:x.set_source_rgb(*hexc(S['avental']));x.move_to(hip[0]-cw*.7,hip[1]-30);x.line_to(hip[0]-cw+e,hy-14);x.line_to(hip[0]+cw+e,hy-14);x.line_to(hip[0]+cw*.7,hip[1]-30);x.fill()
            x.restore()
        # tronco
        x.save();x.translate(*hip);x.rotate(L);x.scale(w,S['to']/118.);b=118
        x.move_to(-45,-6);x.curve_to(-46,-50,-50,-80,-58,-b+4);x.curve_to(-50,-b-14,-26,-b-20,0,-b-18);x.curve_to(26,-b-20,50,-b-14,58,-b+4);x.curve_to(50,-80,46,-50,45,-6);x.curve_to(20,4,-20,4,-45,-6);x.close_path();x.set_source_rgb(*c(S['top']))
        if sil:x.fill()
        else:
            x.fill_preserve();x.clip();g=C.LinearGradient(-55,0,60,0);g.add_color_stop_rgba(0,1,.85,.5,.38);g.add_color_stop_rgba(.4,1,.9,.7,0);g.add_color_stop_rgba(1,.4,.15,.3,.4);x.set_source(g);x.paint()
            if S['avental']:x.set_source_rgb(*hexc(S['avental']));x.rectangle(-26,-84,52,90);x.fill()
            if S['bolso'] and not S['costas']:x.set_source_rgb(*hexc(S['top2']));x.move_to(-34,-44);x.line_to(34,-44);x.line_to(40,-6);x.line_to(-40,-6);x.close_path();x.fill();x.set_source_rgba(1,1,1,.5);x.set_line_width(4);x.move_to(-10,-108);x.line_to(-14,-70);x.move_to(10,-108);x.line_to(14,-70);x.stroke()
            if S['estampa']=='estrelas' and not S['costas']:
                x.set_source_rgb(*AMA)
                for a_,b_ in((-28,-90),(20,-60),(-10,-30),(30,-100),(-34,-50)):estrela(x,a_,b_,9)
            if S['cruz'] and not S['costas']:x.set_source_rgb(*hexc('#E5484D'));x.rectangle(14,-84,30,10);x.rectangle(24,-94,10,30);x.fill()
            if S['sol'] and not S['costas']:
                x.set_source_rgb(*AMA);x.translate(0,-62);x.arc(0,0,13,0,7);x.fill();x.set_line_width(4.5);x.set_line_cap(1)
                for i in range(8):an=i*math.pi/4;x.move_to(19*math.cos(an),19*math.sin(an));x.line_to(26*math.cos(an),26*math.sin(an));x.stroke()
            if S['costas'] and S['mochila']:
                x.set_source_rgb(*hexc(S['mochila']));x.rectangle(-38,-108,76,92);x.fill();x.set_source_rgba(0,0,0,.2);x.rectangle(-28,-60,56,34);x.fill();x.set_source_rgb(*AMA);x.rectangle(-8,-64,16,10);x.fill()
        x.restore()
        pc=hexc(S['pele']);esc=tuple(v*.78 for v in pc);tubo(x,[J['neck'],(J['neck'][0],J['neck'][1]+12)],34*lw**.7,38*lw**.7,c(esc))
        if sil:tubo(x,[J['head'],J['ch']],40*lw**.6,40*lw**.6,K)
        x.restore()
        for chn in J['br']:
            x.save();x.new_path()
            for i in range(1,7):
                p,q=chn[i-1],chn[i];an=math.atan2(q[1]-p[1],q[0]-p[0]);wd=(19-i*.9)*(.6+.4*hs);x.set_source_rgb(*c(S['cab']));elip(x,(p[0]+q[0])/2,(p[1]+q[1])/2,15,wd,an);x.fill()
                if not sil:x.set_source_rgba(*hexc(S['cab2']),.9);elip(x,(p[0]+q[0])/2-5,(p[1]+q[1])/2-2,9,wd*.35,an+(.7 if i%2 else -.7));x.fill()
            q=chn[6];r=chn[7];x.set_source_rgb(*c(TEN));x.arc(q[0],q[1],12,0,7);x.fill();x.set_source_rgb(*c(S['cab']));elip(x,q[0]*.4+r[0]*.6,q[1]*.4+r[1]*.6+4,14,17);x.fill();x.restore()
        ent();x.save();x.translate(*J['head']);x.rotate(J['hA']);x.scale(hs,hs);cabeca(x,S,f,sil,c,J.get('t',0));x.restore();x.restore()
    if partes=='cabeca':ent();x.save();x.translate(*J['head']);x.rotate(J['hA']);x.scale(hs,hs);cabeca(x,S,f,sil,c,0);x.restore();x.restore()
    if partes in('tudo','bracos','braco_d'):
        ent()
        for (a,b,d),g in zip(J['arms'],(-1,1)):
            if partes=='braco_d' and g<0:continue
            p=curva(a,b,d);cima=1 if d[1]>a[1] else -1
            if limpa:
                x.save();x.set_operator(C.OPERATOR_CLEAR);tubo(x,p,33*lw+16,26*lw+16,K);mao(x,S,p[-1],p[-3],g,cima,c,16);x.restore();x.set_source_rgb(0,0,0)
            elif not sil and (d[1]<a[1]+30 or abs(d[0]-hip[0])<60*w):
                x.set_source_rgb(*tuple(v*.62 for v in hexc(S['pele'])));tubo(x,p[6:],33*lw+7,26*lw+7,tuple(v*.62 for v in hexc(S['pele'])));mao(x,S,p[-1],p[-3],g,cima,c,7)
            tubo(x,p,33*lw,26*lw,c(S['pele']))
            if not sil:tubo(x,[(q[0]-5*lw,q[1]-1) for q in p[:-1]],15*lw,10*lw,c(S['pele2']))
            x.set_source_rgb(*c(S['pele']));mao(x,S,p[-1],p[-3],g,cima,c)
            tubo(x,p[:8],46*lw,50*lw,c(S['top']))
            if not sil:
                tubo(x,[(z[0]+9*lw,z[1]+3) for z in p[1:7]],18*lw,22*lw,c(S['top2']));n=p[7];m=p[5];dx,dy=n[0]-m[0],n[1]-m[1];l=math.hypot(dx,dy)or 1;h=23*lw;x.set_source_rgb(*c(S['barra']));x.set_line_width(6);x.move_to(n[0]-dy/l*h,n[1]+dx/l*h);x.line_to(n[0]+dy/l*h,n[1]-dx/l*h);x.stroke()
        x.restore()
def cabeca(x,S,f,sil,c,t):
    Y=f['yaw']*20;h=S['hair'];cab=c(S['cab']);x.set_source_rgb(*cab)
    if h=='afro':
        for i in range(9):a=math.pi*(1.02+i*.12);elip(x,math.cos(a)*88-Y*.3,-22+math.sin(a)*84,52,50);x.fill()
        elip(x,0,-40,112,96);x.fill()
    elif h=='coque':elip(x,0,-138,46,40);x.fill();elip(x,-Y*.3,-16,114,110);x.fill()
    elif h=='trancas':elip(x,-Y*.3,-14,116,114);x.fill()
    elif h=='rabo':
        sw_=6*math.sin(t*2.3)
        for i in range(7):
            u=i/6;elip(x,96+u*40+sw_*u-Y*.4,-96+i*30,34-14*u,30-10*u,.5);x.fill()
        elip(x,-Y*.3,-14,114,112);x.fill()
    elif h in('curto','faixa','bone'):elip(x,-Y*.2,-10,108,106);x.fill()
    if sil:
        elip(x,0,8,106,104);x.fill()
        if h=='bone':x.move_to(40,-70);x.line_to(160,-58);x.line_to(150,-34);x.line_to(40,-30);x.fill()
        for s in(-1,1):elip(x,s*100,22,15,20);x.fill()
        return
    if S['costas']:
        x.set_source_rgb(*c(S['pele']));
        for s in(-1,1):elip(x,s*102,24,15,20);x.fill()
        x.set_source_rgb(*cab);elip(x,0,-2,110,112);x.fill();x.set_source_rgba(*hexc(S['cab2']),1);x.set_line_width(5);x.move_to(0,-112);x.curve_to(4,-60,-4,40,0,104);x.stroke()
        for r in range(4):
            for s in(-1,1):x.move_to(s*(12+r*4),-92+r*34);x.curve_to(s*46,-78+r*32,s*76,-44+r*24,s*96,-2+r*14);x.stroke()
        x.set_source_rgba(1,.72,.36,.6);x.set_line_width(7);x.arc(0,-10,108,math.pi*1.03,math.pi*1.36);x.stroke()
        x.set_source_rgb(*AMA)
        for s in(-1,1):elip(x,s*99,46,12,15);x.fill()
        return
    pe=hexc(S['pele']);p2=hexc(S['pele2'])
    for s,o in((-1,.5),(1,.8)):x.set_source_rgb(*pe);elip(x,s*100-Y*o,20,17,22);x.fill()
    if S['brinco']:
        x.set_source_rgb(*AMA)
        for s,o in((-1,.5),(1,.8)):x.arc(s*103-Y*o,44,6,0,7);x.fill()
    x.save();elip(x,Y*.25,16,99,93);x.set_source_rgb(*pe);x.fill_preserve();x.clip()
    g=C.RadialGradient(-55,-10,10,-30,10,150);g.add_color_stop_rgba(0,*tuple(min(1,v*1.2) for v in p2),.85);g.add_color_stop_rgba(.55,*p2,.5);g.add_color_stop_rgba(1,*tuple(v*.45 for v in pe),.45);x.set_source(g);x.paint()
    if S['barba']:x.set_source_rgba(*hexc(S['cab']),.28);elip(x,Y*.9,82,78,48);x.fill()
    for s in(-1,1):
        g=C.RadialGradient(s*56+Y,46,2,s*56+Y,46,30);al=.75*max(0,min(1,f['blush']));g.add_color_stop_rgba(0,.95,.27,.22,al);g.add_color_stop_rgba(1,.95,.27,.22,0);x.set_source(g);x.paint()
    x.set_source_rgb(*cab)
    if h in('trancas','rabo'):
        x.move_to(-130,-120);x.line_to(-130,10);x.curve_to(-92,-8,-50,-30,-4+Y*.9,-72);x.curve_to(44+Y*.4,-34,92,-8,130,10);x.line_to(130,-120);x.close_path();x.fill()
    elif h=='coque':x.move_to(-130,-120);x.line_to(-130,0);x.curve_to(-80,-20,-40,-58,0,-58);x.curve_to(40,-58,80,-20,130,0);x.line_to(130,-120);x.close_path();x.fill()
    elif h in('curto','bone','faixa'):x.move_to(-130,-120);x.line_to(-130,6);x.line_to(-88+Y*.3,-4);x.curve_to(-80,-46,-40,-54,Y*.6,-52);x.curve_to(40,-54,80,-46,88+Y*.3,-4);x.line_to(130,6);x.line_to(130,-120);x.close_path();x.fill()
    elif h=='afro':elip(x,Y*.5,-88,96,38);x.fill()
    x.restore()
    if h=='trancas':
        x.set_source_rgba(*hexc(S['cab2']),1);x.set_line_width(5);x.set_line_cap(1)
        for r in(0,1,2):x.move_to(-18-r*20+Y*.6,-84+r*9);x.curve_to(-46-r*14,-70+r*8,-74-r*8,-48+r*8,-92+r*2,-22+r*3);x.stroke()
    if h=='rabo':x.set_source_rgb(*hexc(S.get('xuxa','#F4503F')));elip(x,86-Y*.4,-100,16,22,.5);x.fill();x.set_source_rgb(*cab)
    if h in('trancas','coque','curto','rabo'):x.set_source_rgba(1,.72,.36,.6);x.set_line_width(7);x.arc(-Y*.3,-14,110 if h!='curto' else 102,math.pi*1.05,math.pi*1.36);x.stroke()
    if h=='faixa':x.set_source_rgb(*hexc('#FFC938'));x.set_line_width(20);x.arc(Y*.2,10,100,math.pi*1.12,math.pi*1.88);x.stroke()
    if h=='bone':
        x.set_source_rgb(*hexc(S.get('bonec',S['bc'])));x.save();x.rectangle(-130,-140,260,96);x.clip();elip(x,-Y*.2,-18,112,104);x.fill();x.restore();x.set_source_rgb(*hexc(S.get('bonec2',S['bc2'])));elip(x,Y*1.6,-46,92,16);x.fill()
    ex,ey,bl,ol=f['ex'],f['ey'],f['bl'],S['olho']
    for s in(-1,1):
        cx=s*41+Y;cy=14
        if bl>.8:x.set_source_rgb(*hexc('#2B1A1F'));x.set_line_width(6);x.set_line_cap(1);x.arc(cx,cy-4,20*ol,.35,math.pi-.35);x.stroke()
        else:
            x.save();elip(x,cx,cy,24*ol,27*ol*(1-bl)*(1-.25*max(0,ey)));x.set_source_rgb(1,.99,.95);x.fill_preserve();x.clip();px=cx+ex*10*ol;py=cy+1+ey*9
            x.set_source_rgb(*hexc('#3A1D17'));elip(x,px,py,16.5*ol,19*ol);x.fill();x.set_source_rgb(*hexc('#8C4A22'));elip(x,px,py+8*ol,10*ol,8*ol);x.fill();x.set_source_rgb(.08,.03,.04);elip(x,px,py,9*ol,11*ol);x.fill();x.set_source_rgb(1,1,1);x.arc(px-6*ol,py-8*ol,5.5*ol,0,7);x.fill();x.arc(px+6*ol,py+7*ol,2.6,0,7);x.fill()
            x.set_source_rgba(.2,.08,.12,.22);x.rectangle(cx-30,cy-30,60,13);x.fill()
            if f['bravo']>.1 or ey>.3:x.set_source_rgb(*pe);x.rectangle(cx-30,cy-34,60,34-27*ol+7+10*max(f['bravo'],ey));x.fill()
            x.restore();x.set_source_rgb(*hexc('#2B1A1F'));x.set_line_width(6.5);x.set_line_cap(1);x.save();x.translate(cx,cy+(9*max(f['bravo'],ey*.8) if f['bravo']>.1 or ey>.3 else 0));x.scale(ol,max(.1,1-bl)*ol*(1-.45*max(0,f['bravo'],ey*.7)));x.arc(0,0,26,math.pi*1.12,math.pi*1.88);x.restore();x.stroke()
        wo=f['worry'];br=f['bravo'];x.set_source_rgb(*(hexc('#2B1A1F') if h!='coque' else hexc('#9A90A6')));x.set_line_width(S['sobr']);yb=cy-12-26*ol;x.move_to(cx-s*17,yb-wo*10+br*13);x.curve_to(cx-s*5,yb-7-wo*5+br*7,cx+s*10,yb-7+wo*3,cx+s*22,yb+2+wo*6-br*3);x.stroke()
        if f['lag']>.05:
            u=(t*.55+(.5 if s>0 else 0))%1;x.set_source_rgba(.65,.88,1,.9*min(1,f['lag']));ty=cy+22+u*52;x.move_to(cx,ty-14);x.curve_to(cx+11,ty,cx+8,ty+10,cx,ty+10);x.curve_to(cx-8,ty+10,cx-11,ty,cx,ty-14);x.fill();elip(x,cx,cy+22*ol,15*ol,4);x.fill()
    if S['oculos']:
        x.set_source_rgb(*hexc('#6B2F5A'));x.set_line_width(5)
        for s in(-1,1):elip(x,s*41+Y,14,31,30);x.stroke()
        x.move_to(-11+Y,10);x.line_to(11+Y,10);x.stroke()
    x.set_source_rgba(*tuple(v*.5 for v in pe),.8);x.set_line_width(5);x.set_line_cap(1);x.arc(Y*1.5,40,8 if not S['bigode'] else 12,.3,math.pi-.3);x.stroke()
    mo=max(0,f['mo']);a=Y*1.2;my=70 if not S['bigode'] else 78;sm_=f['sm'];x.set_source_rgb(*hexc('#4A1418'))
    if mo>.15:
        elip(x,a,my+2,11+7*max(0,sm_),14*mo);x.fill()
        if sm_>.3:x.set_source_rgb(.93,.45,.42);elip(x,a,my+9*mo,8,4*mo);x.fill()
    else:
        x.set_line_width(5.5);wo=f['worry']*(1-min(1,abs(sm_)))
        if abs(sm_)>.12:x.move_to(a-21,my-2-sm_*5);x.curve_to(a-10,my+sm_*13,a+10,my+sm_*13,a+21,my-2-sm_*5);x.stroke()
        else:x.move_to(a-19,my-2);x.curve_to(a-10,my-2-7*wo,a-5,my+7,a,my-2+2*wo);x.curve_to(a+6,my-2-8*wo,a+11,my+3,a+19,my-3);x.stroke()
    if S['bigode']:
        x.set_source_rgb(*hexc(S['cab']));x.move_to(a-38,66);x.curve_to(a-30,46,a-8,46,a,54);x.curve_to(a+8,46,a+30,46,a+38,66);x.curve_to(a+22,70,a+8,66,a,64);x.curve_to(a-8,66,a-22,70,a-38,66);x.fill()
    if h in('trancas',):
        x.set_source_rgb(*AMA)
        for s in(-1,1):elip(x,s*99-Y*.5,46,12,15);x.fill()
