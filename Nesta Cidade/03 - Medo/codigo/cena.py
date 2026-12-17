from motor import *
BS=1.3; MX,MY=90,90  # margem do cenario
def fundo():
    w,h=int((W+2*MX)*BS),int((H+2*MY)*BS); s=C.ImageSurface(C.FORMAT_RGB24,w,h); x=C.Context(s); x.scale(BS,BS); x.translate(MX,MY); R=random.Random(4)
    def rect(a,b,c,d,co,al=1): x.set_source_rgba(*(hexc(co) if isinstance(co,str) else co),al);x.rectangle(a,b,c,d);x.fill()
    g=C.LinearGradient(0,-90,0,560)
    for p,c in((0,'#3D3B7C'),(.35,'#8A5A9E'),(.68,'#F08A7A'),(1,'#FFD08A')): g.add_color_stop_rgb(p,*hexc(c))
    x.set_source(g);x.paint()
    g=C.RadialGradient(60,430,10,60,430,460);g.add_color_stop_rgba(0,1,.93,.65,.9);g.add_color_stop_rgba(1,1,.8,.5,0);x.set_source(g);x.paint()
    for cx,cy,r in((640,120,1),(260,190,.7),(930,260,.8)):  # nuvens
        x.set_source_rgba(1,.72,.66,.42)
        for i in range(6): elip(x,cx+(i-2.5)*52*r,cy+R.uniform(-9,9),62*r,20*r);x.fill()
    # morro de casinhas
    for cam,(yb,esc,tom) in enumerate(((400,.72,.0),(475,1.,1.))):
        px=-110
        while px<1200:
            cw=R.randint(70,120)*esc;chh=R.randint(70,170)*esc+50*math.sin(px/230+cam)*esc
            base=R.choice(['#B8556A','#C9705C','#8F4C78','#D98A5E','#7A4A80']) ; b=hexc(base); m=hexc('#C9788A') if not cam else hexc('#5E3A68'); k=.55 if not cam else .38
            co=tuple(b[i]*(1-k)+m[i]*k for i in range(3)); y=yb-chh; rect(px,y,cw+2,chh+80,co); rect(px,y,cw*.22,chh+80,(1,.75,.45),.22); rect(px-3,y-6,cw+8,8,tuple(v*.7 for v in co))
            for wy in range(int(y+18),int(yb-10),int(42*esc)):
                for wx in(px+cw*.22,px+cw*.6):
                    if R.random()<.75: rect(wx,wy,17*esc,20*esc,'#FFE08A' if R.random()<.45 else (.28,.16,.32),.95)
            if R.random()<.5: # caixa d'agua
                rect(px+cw*.5,y-30*esc,30*esc,26*esc,'#4B77B0'); rect(px+cw*.5-3,y-33*esc,36*esc,6*esc,'#3A5F92')
            elif R.random()<.6:
                x.set_source_rgba(.25,.15,.3,.9);x.set_line_width(3);x.move_to(px+cw*.3,y);x.line_to(px+cw*.3,y-34*esc);x.move_to(px+cw*.3-12,y-30*esc);x.line_to(px+cw*.3+14,y-30*esc);x.move_to(px+cw*.3-8,y-22*esc);x.line_to(px+cw*.3+10,y-22*esc);x.stroke()
            px+=cw
    # fios
    x.set_source_rgba(.17,.1,.24,.85);x.set_line_width(3.2)
    for a,b,d in((20,90,60),(48,128,80),(70,150,50)): x.move_to(-100,a);x.curve_to(300,a+d+50,700,b+d,1200,b-40);x.stroke()
    # muro
    g=C.LinearGradient(0,0,1080,0)
    for p,c in((0,'#FFD27A'),(.45,'#F7B45F'),(1,'#E4924F')): g.add_color_stop_rgb(p,*hexc(c))
    x.set_source(g);x.rectangle(-100,488,1300,850);x.fill()
    for _ in range(260):  # reboco
        a=R.uniform(.02,.07);co=(1,.92,.7) if R.random()<.5 else (.6,.28,.16);x.set_source_rgba(*co,a);elip(x,R.uniform(-90,1170),R.uniform(500,1330),R.uniform(15,120),R.uniform(6,34),R.uniform(-.3,.3));x.fill()
    def tijolos(poly):
        x.save();x.move_to(*poly[0]);[x.line_to(*p) for p in poly[1:]];x.close_path();x.set_source_rgb(*hexc('#C98E63'));x.fill_preserve();x.clip()
        for j in range(40):
            for i in range(-2,22):
                y=480+j*31;xx=-100+i*62+(31 if j%2 else 0);v=R.uniform(-.05,.05);x.set_source_rgb(.76+v,.36+v,.24+v);x.rectangle(xx+3,y+3,56,25);x.fill();x.set_source_rgba(1,.7,.4,.25);x.rectangle(xx+3,y+3,56,5);x.fill()
        x.restore();x.set_source_rgba(.45,.2,.14,.55);x.set_line_width(5);x.move_to(*poly[0]);[x.line_to(*p) for p in poly[1:]];x.close_path();x.stroke()
    tijolos([(-100,1010),(-10,1000),(40,1040),(95,1050),(120,1110),(90,1150),(150,1200),(140,1260),(185,1290),(180,1340),(-100,1340)])
    tijolos([(1190,490),(930,490),(945,530),(1000,545),(1010,590),(1060,610),(1085,670),(1190,690)])
    g=C.LinearGradient(0,1180,0,1338);g.add_color_stop_rgba(0,.5,.2,.2,0);g.add_color_stop_rgba(1,.5,.2,.2,.32);x.set_source(g);x.rectangle(-100,1180,1300,158);x.fill()
    x.set_source_rgba(.5,.24,.16,.5);x.set_line_width(3)
    for pts in([(610,500),(600,560),(625,600),(612,650)],[(250,500),(262,540),(246,580)]): x.move_to(*pts[0]);[x.line_to(*p) for p in pts[1:]];x.stroke()
    rect(-100,470,1300,26,'#B88472');rect(-100,470,1300,8,'#FFD9A0');rect(-100,496,1300,12,(.4,.15,.15),.28)
    # calcada e rua
    g=C.LinearGradient(0,1336,0,1560);g.add_color_stop_rgb(0,*hexc('#C08E80'));g.add_color_stop_rgb(1,*hexc('#E0B295'));x.set_source(g);x.rectangle(-100,1336,1300,224);x.fill()
    rect(-100,1336,1300,9,(.3,.1,.16),.35)
    x.set_source_rgba(.45,.24,.25,.35);x.set_line_width(4)
    for i in range(-6,13): x.move_to(540+(i)*150,1338);x.line_to(540+i*215,1560);x.stroke()
    x.move_to(-100,1430);x.line_to(1200,1430);x.stroke()
    rect(-100,1560,1300,40,'#A87A78');rect(-100,1560,1300,9,'#FFDCB2')
    g=C.LinearGradient(0,1600,0,2010);g.add_color_stop_rgb(0,*hexc('#5B4A6B'));g.add_color_stop_rgb(1,*hexc('#3A3050'));x.set_source(g);x.rectangle(-100,1600,1300,420);x.fill()
    for _ in range(500): x.set_source_rgba(1,.8,.7,R.uniform(.03,.12));x.arc(R.uniform(-90,1170),R.uniform(1605,2010),R.uniform(1,3),0,7);x.fill()
    # amarelinha de giz
    x.set_line_width(7);x.set_line_cap(1);x.set_line_join(1)
    pj=lambda u,v:(560+u*(1+v*.0016)*1.0+v*.12,1640+v*.62)
    cel=[(-70,70,0,130),(-140,0,130,270),(0,140,130,270),(-70,70,270,420),(-140,0,420,580),(0,140,420,580)]
    cs=['#FFE9C9','#FF9DB0','#9CE5E0','#FFD76B','#9CE5E0','#FF9DB0']
    for n,(a,b,c,d) in enumerate(cel):
        x.set_source_rgba(*hexc(cs[n]),.75)
        q=[pj(a*1.5,c),pj(b*1.5,c),pj(b*1.5,d),pj(a*1.5,d)];x.move_to(*q[0]);[x.line_to(*p) for p in q[1:]];x.close_path();x.stroke()
        x.select_font_face('Poppins',0,1);x.set_font_size(52);t=str(6-n);e=x.text_extents(t);m=pj((a+b)*.75,(c+d)/2);x.move_to(m[0]-e[2]/2-e[0],m[1]+16);x.show_text(t)
    # lata com planta
    x.save();x.translate(60,1352);
    for i in range(11):
        an=-math.pi/2+(i-5)*.25;l=R.uniform(95,150);x.set_source_rgb(*hexc(R.choice(['#2F7D5B','#4DA167','#1F6350'])));x.move_to(-4,-60);x.curve_to(math.cos(an)*l*.4-14,-60+math.sin(an)*l*.7,math.cos(an)*l*.8,-70+math.sin(an)*l,math.cos(an)*l,-60+math.sin(an)*l);x.curve_to(math.cos(an)*l*.6+18,-60+math.sin(an)*l*.5,10,-70,4,-60);x.fill()
    rect(-42,-66,84,78,'#D9483B');rect(-42,-66,20,78,(1,.8,.5),.35);rect(-46,-70,92,9,'#F2E2C8');rect(-42,-38,84,20,'#FFC938');x.restore()
    s.flush();return np.ndarray((h,w,4),np.uint8,s.get_data(),strides=(s.get_stride(),4,1))[:,:,:3].copy()
def gato(x,t,danca):
    x.save();x.translate(210,472);co=hexc('#33263F');x.set_source_rgb(*co)
    a=math.sin(t*2.2)*.35;x.set_line_width(13);x.set_line_cap(1);x.move_to(-34,-8);x.curve_to(-62,0,-70,26,-58-16*a,52+6*a);x.curve_to(-52-26*a,66,-44-34*a,66,-38-34*a,58);x.stroke()
    x.move_to(-44,0);x.curve_to(-52,-48,-14,-74,10,-70);x.curve_to(34,-60,34,-20,32,0);x.close_path();x.fill()
    b=math.sin(t*2*math.pi)*5 if danca else 0;x.translate(20+b,-84);x.rotate(.1+b*.02);elip(x,0,0,31,26);x.fill()
    for s in(-1,1): x.move_to(s*28,-10);x.line_to(s*24,-42);x.line_to(s*6,-22);x.close_path();x.fill()
    x.set_source_rgba(1,.75,.4,.6);x.set_line_width(3.5);x.arc(0,0,29,math.pi*.9,math.pi*1.2);x.stroke()
    op=.15 if (t%3.1)>3.0 else 1
    for s in(-1,1): x.set_source_rgb(*hexc('#FFE06A'));elip(x,s*11+3,-1,7,7.5*op);x.fill();x.set_source_rgb(.1,.05,.1);elip(x,s*11+5,1,3,6*op);x.fill()
    x.restore()
def pipa(x,t):
    px=905+26*math.sin(t*.9);py=175+18*math.sin(t*1.3+1);an=.35+.18*math.sin(t*1.1)
    x.set_source_rgba(1,.95,.9,.55);x.set_line_width(2);x.move_to(px,py);x.curve_to(px-40,py+160,700,420,640,492);x.stroke()
    x.save();x.translate(px,py);x.rotate(an)
    for c,q in(('#F4503F',[(0,-48),(38,0),(0,0)]),('#FFC938',[(0,-48),(-38,0),(0,0)]),('#1FA3A0',[(38,0),(0,52),(0,0)]),('#FFF3DC',[(-38,0),(0,52),(0,0)])):
        x.set_source_rgb(*hexc(c));x.move_to(*q[0]);[x.line_to(*p) for p in q[1:]];x.close_path();x.fill()
    x.set_source_rgb(*hexc('#F4503F'));x.set_line_width(5);x.move_to(0,52)
    for i in range(1,22): x.line_to(math.sin(i*.45-t*6)*i*.9,52+i*6)
    x.stroke();x.restore()
# legendas: (inicio, fim, palavras com tempo)
def bloco(t0,t1,txt): 
    w=txt.split();tot=sum(len(a)+2 for a in w);o=[];t=t0
    for a in w: d=(t1-t0)*(len(a)+2)/tot;o.append((a,t));t+=d
    return (t0,t1,o)
LEG=[bloco(0,.95,'Nessa quebrada,'),bloco(.95,1.75,'a sua sombra'),bloco(1.75,2.5,'faz tudo o que'),bloco(2.5,3.3,'você tem vergonha'),bloco(3.3,4.3,'de fazer.'),
     bloco(5.3,6.25,'Eu sou a Lia.'),bloco(6.3,7.05,'A mais quieta'),bloco(7.05,7.7,'da sala.'),bloco(8.0,8.75,'A minha sombra…'),bloco(8.85,9.8,'não.')]
def legenda(x,t):
    for a,b,ws in LEG:
        if a<=t<b+.12:
            u=1 if a==0 else min(1,(t-a)/.16);esc=1-.2*(1-u)**3;x.save();x.translate(540,262);x.scale(esc,esc)
            x.select_font_face('Poppins',0,1);fs=96 if len(ws)>1 or 1 else 120;x.set_font_size(fs);sp=26;wd=[x.text_extents(w)[4] for w,_ in ws];L=sum(wd)+sp*(len(ws)-1);k=min(1,930/L);x.scale(k,k);px=-L/2
            for i,((w,tw),d) in enumerate(zip(ws,wd)):
                on=tw<=t and (i==len(ws)-1 or t<ws[i+1][1]);x.set_line_join(1);x.move_to(px,0);x.text_path(w);x.set_source_rgb(.1,.05,.14);x.set_line_width(22);x.stroke_preserve();x.set_source_rgb(*(hexc('#FFD23F') if on else (1,1,1)));x.fill();px+=d+sp
            x.restore();return
R2=random.Random(9);POEIRA=[(R2.uniform(0,W),R2.uniform(520,1500),R2.uniform(2,5),R2.uniform(0,6),R2.uniform(12,40)) for _ in range(34)]
FOLHA=[(R2.uniform(-60,330),R2.uniform(500,820),R2.uniform(0,6.2),R2.uniform(.7,1.3)) for _ in range(42)]
vy,vx=np.mgrid[0:H,0:W].astype(np.float32);r=np.hypot((vx-540)/900,(vy-900)/1350);VIN=np.dstack([(255*np.clip(1.06-.42*r**2.4,0,1)).astype(np.uint8)]*3)
SX,SY,SE=715,1338,1.36; LX,LY=318,1418
def quadro(f,bg):
    t=f['t'];cx,cy,z=f['cam'];cx+=5*math.sin(t*.9);cy+=4*math.sin(t*1.15+1)
    hx=W/2/z;hyy=H/2/z;cx=min(max(cx,hx-MX+2),W+MX-hx-2);cy=min(max(cy,hyy-MY+2),H+MY-hyy-2)
    # mundo->tela: (p-c)*z+centro
    M=np.float32([[z/BS,0,(-MX-cx)*z+W/2],[0,z/BS,(-MY-cy)*z+H/2]]);im=cv2.warpAffine(bg,M,(W,H),flags=cv2.INTER_LINEAR)
    def ctx(s,q=1): x=C.Context(s);x.scale(q,q);x.translate(W/2,H/2);x.scale(z,z);x.translate(-cx,-cy);return x
    # sombra (metade da resolucao + desfoque)
    m=C.ImageSurface(C.FORMAT_A8,W//2,H//2);x=ctx(m,.5);x.save();x.rectangle(-200,496,1500,SY-496);x.clip();x.translate(SX,SY);x.transform(C.Matrix(1,0,-.035,1,0,0));x.scale(SE,SE);desenha(x,f['so'],None,True);x.restore()
    for (_,_,a),(_,_,b) in zip(f['lia']['legs'],f['so']['legs']):
        bx=SX+b[0]*SE;up=min(1,max(0,-(b[1]+20)/110));w=34*(1-.6*up);x.set_source_rgba(0,0,0,1-.55*up)
        x.move_to(LX+a[0]-20,LY+2);x.line_to(LX+a[0]+24,LY+2);x.line_to(bx+w,SY);x.line_to(bx-w,SY);x.close_path();x.fill()
    m.flush();A=np.ndarray((H//2,m.get_stride()),np.uint8,m.get_data())[:,:W//2];A=cv2.GaussianBlur(A,(0,0),2.0)
    # folhas na parede
    m2=C.ImageSurface(C.FORMAT_A8,W//4,H//4);x=ctx(m2,.25);x.rectangle(-200,496,1500,SY-496);x.clip();x.set_source_rgba(0,0,0,.42)
    for a,b,c,d in FOLHA: elip(x,a+12*math.sin(t*1.3+c),b+8*math.sin(t*1.7+c*2),44*d,17*d,c+.2*math.sin(t*1.5+c));x.fill()
    m2.flush();B=np.ndarray((H//4,m2.get_stride()),np.uint8,m2.get_data())[:,:W//4];B=cv2.GaussianBlur(B,(0,0),2.5)
    A=cv2.resize(A,(W,H),interpolation=cv2.INTER_LINEAR);B=cv2.resize(B,(W,H),interpolation=cv2.INTER_LINEAR);A=cv2.max(cv2.convertScaleAbs(A,alpha=.80),B)
    esc=np.full((H,W,3),(92,30,52),np.uint8);A3=cv2.merge([A]*3);im=cv2.add(cv2.multiply(im,255-A3,scale=1/255),cv2.multiply(esc,A3,scale=1/255))
    # vetores por cima
    buf=np.dstack([im,np.full((H,W,1),255,np.uint8)]).copy(order='C');s=C.ImageSurface(C.FORMAT_RGB24,W,H,memoryview(buf.reshape(-1)),W*4);x=ctx(s)
    pipa(x,t);gato(x,t,t<4.95 or t>8)
    x.save();x.translate(LX,LY);g=C.RadialGradient(10,6,4,10,6,80);g.add_color_stop_rgba(0,.2,.05,.2,.55);g.add_color_stop_rgba(1,.2,.05,.2,0);x.save();x.scale(1,.25);x.set_source(g);x.arc(10,6,80,0,7);x.fill();x.restore();desenha(x,f['lia'],f);x.restore()
    for a,b,r,p,v in POEIRA:
        al=.35+.3*math.sin(t*2+p);x.set_source_rgba(1,.93,.65,max(0,al));x.arc((a+t*v+14*math.sin(t+p))%W,b-t*v*.4+10*math.sin(t*1.4+p),r,0,7);x.fill()
    s.flush();buf[:,:,:3]=cv2.multiply(buf[:,:,:3],VIN,scale=1/255);x=C.Context(s);s.mark_dirty() if hasattr(s,'mark_dirty') else None;legenda(x,t);s.flush();return buf[:,:,:3]
