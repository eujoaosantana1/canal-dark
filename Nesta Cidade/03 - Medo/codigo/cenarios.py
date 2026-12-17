from motor2 import *
BS=1.3;MX,MY=90,90
R=random.Random(4)
def tela():
    w,h=int((W+2*MX)*BS),int((H+2*MY)*BS);s=C.ImageSurface(C.FORMAT_RGB24,w,h);x=C.Context(s);x.scale(BS,BS);x.translate(MX,MY);return s,x
def arr(s):s.flush();h,w=s.get_height(),s.get_width();return np.ndarray((h,w,4),np.uint8,s.get_data(),strides=(s.get_stride(),4,1))[:,:,:3].copy()
def rect(x,a,b,c,d,co,al=1):x.set_source_rgba(*(hexc(co) if isinstance(co,str) else co),al);x.rectangle(a,b,c,d);x.fill()
def rr(x,a,b,c,d,r,co,al=1):
    x.new_path();x.arc(a+r,b+r,r,math.pi,1.5*math.pi);x.arc(a+c-r,b+r,r,1.5*math.pi,0);x.arc(a+c-r,b+d-r,r,0,.5*math.pi);x.arc(a+r,b+d-r,r,.5*math.pi,math.pi);x.close_path();x.set_source_rgba(*(hexc(co) if isinstance(co,str) else co),al);x.fill()
def txt(x,s,cx,cy,fs,co,al=1,rot=0):
    x.save();x.select_font_face('Poppins',0,1);x.set_font_size(fs);e=x.text_extents(s);x.translate(cx,cy);x.rotate(rot);x.move_to(-e[2]/2-e[0],-e[1]/2-e[3]/2+ (-e[1]-e[3]/2)*0);x.move_to(-e[2]/2-e[0],-(e[1]+e[3]/2));x.set_source_rgba(*(hexc(co) if isinstance(co,str) else co),al);x.show_text(s);x.restore()
def gradv(x,y0,y1,c0,c1,a=-100,w=1300):
    g=C.LinearGradient(0,y0,0,y1);g.add_color_stop_rgb(0,*hexc(c0));g.add_color_stop_rgb(1,*hexc(c1));x.set_source(g);x.rectangle(a,y0,w,y1-y0);x.fill()
def ceu(x,dia=False):
    g=C.LinearGradient(0,-90,0,560)
    for p,c in(((0,'#3D3B7C'),(.35,'#8A5A9E'),(.68,'#F08A7A'),(1,'#FFD08A')) if not dia else ((0,'#2E8BC9'),(.5,'#62B8E0'),(1,'#CDEBEE'))):g.add_color_stop_rgb(p,*hexc(c))
    x.set_source(g);x.paint()
    for cx,cy,r in((640,120,1),(260,190,.7),(930,260,.8)):
        x.set_source_rgba(*((1,.72,.66,.42) if not dia else (1,1,1,.7)))
        for i in range(6):elip(x,cx+(i-2.5)*52*r,cy+R.uniform(-9,9),62*r,20*r);x.fill()
def morro(x,yf=475,dia=False):
    for cam,(yb,esc) in enumerate(((yf-75,.72),(yf,1.))):
        px=-110
        while px<1200:
            cw=R.randint(70,120)*esc;chh=R.randint(60,140)*esc+45*math.sin(px/230+cam)*esc;b=hexc(R.choice(['#B8556A','#C9705C','#8F4C78','#D98A5E','#7A4A80']));m=hexc(('#C9788A' if not cam else '#5E3A68') if not dia else ('#D9B7A8' if not cam else '#E9A27C'));k=.55 if not cam else .38
            co=tuple(b[i]*(1-k)+m[i]*k for i in range(3));y=yb-chh;rect(x,px,y,cw+2,chh+80,co);rect(x,px,y,cw*.22,chh+80,(1,.75,.45),.22);rect(x,px-3,y-6,cw+8,8,tuple(v*.7 for v in co))
            for wy in range(int(y+18),int(yb-10),int(42*esc)):
                for wx in(px+cw*.22,px+cw*.6):
                    if R.random()<.75:rect(x,wx,wy,17*esc,20*esc,'#FFE08A' if R.random()<.45 and not dia else (.28,.16,.32),.95)
            if R.random()<.5:rect(x,px+cw*.5,y-30*esc,30*esc,26*esc,'#4B77B0');rect(x,px+cw*.5-3,y-33*esc,36*esc,6*esc,'#3A5F92')
            px+=cw
def reboco(x,y0,y1,n=200,x0=-90,x1=1170):
    for _ in range(n):a=R.uniform(.02,.06);x.set_source_rgba(*((1,.95,.8) if R.random()<.5 else (.4,.2,.2)),a);elip(x,R.uniform(x0,x1),R.uniform(y0+10,y1),R.uniform(15,120),R.uniform(6,34),R.uniform(-.3,.3));x.fill()
def rodape(x,y=1338):g=C.LinearGradient(0,y-150,0,y);g.add_color_stop_rgba(0,.3,.1,.2,0);g.add_color_stop_rgba(1,.3,.1,.2,.28);x.set_source(g);x.rectangle(-100,y-150,1300,150);x.fill()
def luz(x,al=.5,cor=(1,.85,.5)):g=C.RadialGradient(-40,700,30,-40,700,1100);g.add_color_stop_rgba(0,*cor,al);g.add_color_stop_rgba(1,*cor,0);x.set_source(g);x.rectangle(-100,-100,1300,1440);x.fill()
def piso(x,c0,c1,tabua=False,lin=(.3,.15,.2)):
    gradv(x,1338,2020,c0,c1);rect(x,-100,1338,1300,10,(.2,.06,.12),.35);x.set_source_rgba(*lin,.28);x.set_line_width(4)
    for i in range(-9,16):x.move_to(540+i*120,1340);x.line_to(540+i*330,2020);x.stroke()
    if not tabua:
        for y in(1410,1510,1650,1840):x.move_to(-100,y);x.line_to(1200,y);x.stroke()
    else:
        for i in range(-9,16):
            for y in((1440,1700) if i%2 else (1550,1880)):u=(y-1340)/680;x.move_to(540+i*(120+210*u),y);x.line_to(540+(i+1)*(120+210*u),y);x.stroke()
def bandeirolas(x,y,cs=('#F4503F','#FFC938','#1FA3A0','#FFF3DC')):
    x.set_source_rgba(.2,.1,.2,.7);x.set_line_width(3);x.move_to(-100,y);x.curve_to(300,y+70,780,y+70,1180,y);x.stroke()
    for i in range(15):
        u=(i+.5)/15;px=-100+1280*u;py=y+210*u*(1-u);x.set_source_rgb(*hexc(cs[i%4]));x.move_to(px-28,py);x.line_to(px+28,py);x.line_to(px+28,py+52);x.line_to(px,py+36);x.line_to(px-28,py+52);x.fill()
def muro(dia=False):
    from cena import fundo
    if not dia:return fundo()
    b=fundo();s,x=tela();ceu(x,True);morro(x,475,True);d=arr(s);y=int((470+MY)*BS);b[:y]=d[:y]
    f=b.astype(np.float32);f[y:]=f[y:]*np.array([1.12,1.1,1.02])+np.array([22,16,8]);return np.clip(f,0,255).astype(np.uint8)
def patio():
    s,x=tela();ceu(x);morro(x,430);gradv(x,440,1338,'#8FD3C4','#63B5AC');reboco(x,450,1330);rect(x,-100,980,1300,358,'#F3E3BC');rect(x,-100,972,1300,12,'#E56B4E');luz(x,.42);rodape(x);rect(x,-100,424,1300,24,'#E9DDBF');rect(x,-100,448,1300,10,(.2,.1,.2),.25)
    for i,(c,a) in enumerate((('#F4503F',0),('#FFC938',1),('#3A6EA5',2))):txt(x,'ABC'[i],90+i*66,560,70,c,.75,-.12+.12*i)
    piso(x,'#C9A08E','#8E6F86');x.set_source_rgba(1,1,1,.5);x.set_line_width(12);x.move_to(-100,1530);x.line_to(1200,1530);x.stroke();return arr(s)
def sala():
    s,x=tela();gradv(x,-100,1338,'#F4D9A6','#EDBE85');reboco(x,-80,1330);bandeirolas(x,60);rect(x,-100,1120,1300,218,'#7FA88F');rect(x,-100,1112,1300,12,'#5E866F')
    rr(x,-60,430,400,300,14,'#8A5A3A');rr(x,-44,446,368,268,8,'#2F5B4C');txt(x,'2 + 2 = 4',150,530,52,'#E9F2E4',.85);txt(x,'PROVA',150,630,64,'#FFD76B',.9);rect(x,-60,726,400,14,'#6F4529');luz(x,.5);rodape(x);piso(x,'#B5794F','#7A4A3E',True);return arr(s)
def palco():
    s,x=tela();gradv(x,-100,1338,'#A32638','#7C1830')
    for i in range(-2,26):
        a=-100+i*52;g=C.LinearGradient(a,0,a+52,0);g.add_color_stop_rgba(0,.2,0,.08,.45);g.add_color_stop_rgba(.45,1,.5,.45,.3);g.add_color_stop_rgba(1,.2,0,.08,.45);x.set_source(g);x.rectangle(a,-100,52,1438);x.fill()
    g=C.RadialGradient(560,880,80,560,880,620);g.add_color_stop_rgba(0,1,.88,.62,.85);g.add_color_stop_rgba(.72,1,.8,.5,.55);g.add_color_stop_rgba(.85,1,.8,.5,.0);x.set_source(g);x.rectangle(-100,-100,1300,1438);x.fill()
    for i in range(9):
        a=-100+i*160;x.set_source_rgb(*hexc('#C93A48'));x.move_to(a,-100);x.line_to(a,70);x.curve_to(a+30,150,a+130,150,a+160,70);x.line_to(a+160,-100);x.fill();x.set_source_rgb(*hexc('#FFC938'));x.set_line_width(9);x.move_to(a,74);x.curve_to(a+30,154,a+130,154,a+160,74);x.stroke()
    rodape(x);piso(x,'#C98A55','#6E3F36',True);return arr(s)
def academia():
    s,x=tela();gradv(x,-100,1338,'#F0A45C','#E2814B');reboco(x,-80,1330);rect(x,-100,1050,1300,288,'#3C4A63');rect(x,-100,1040,1300,14,'#FFC938');txt(x,'ACADEMIA DO BAIRRO',540,90,66,'#7A2E2A',.55);luz(x,.5)
    rr(x,-60,500,230,330,10,'#2F3A4F');txt(x,'SEM',55,590,54,'#FFC938');txt(x,'DOR',55,660,54,'#FFC938');txt(x,'SEM',55,730,38,'#FFFFFF');txt(x,'PASTEL',55,778,38,'#FFFFFF')
    rodape(x);piso(x,'#4A4F66','#2C2E45',False,(.8,.8,1));return arr(s)
def cozinha():
    s,x=tela();gradv(x,-100,1338,'#FFE3A8','#F6C27C');reboco(x,-80,1330,120)
    for j in range(8):
        for i in range(-2,20):rect(x,-100+i*68+2,900+j*55+2,64,51,'#DDEFE6' if (i+j)%2 else '#A9D8CB')
    rect(x,-100,888,1300,14,'#E56B4E')
    rr(x,-70,440,330,230,12,'#B5603F');rect(x,-52,458,140,194,'#CB7550');rect(x,100,458,140,194,'#CB7550');x.set_source_rgb(*hexc('#FFD76B'));x.arc(74,560,8,0,7);x.arc(114,560,8,0,7);x.fill()
    rr(x,-70,760,250,600,26,'#F7F7F2');rect(x,-70,960,250,6,(.5,.55,.6),.6);rr(x,144,840,14,90,7,'#9AA6AE');rr(x,144,1000,14,150,7,'#9AA6AE')
    for a,b,c,d in((-20,820,'#F4503F','❤'),(50,860,'#FFC938',''),(0,900,'#1FA3A0','')):rr(x,a,b,34,30,6,c)
    luz(x,.45);rodape(x);piso(x,'#D9785A','#8E4A52');return arr(s)
def postinho():
    s,x=tela();gradv(x,-100,1338,'#EAF3E2','#CFE6D6');reboco(x,-80,1330,120);rect(x,-100,1060,1300,278,'#7CC6B4');rect(x,-100,1052,1300,10,'#4E9C8C');rr(x,250,40,580,110,18,'#2F8F7E');txt(x,'POSTO DE SAÚDE',540,95,56,'#FFFFFF')
    rr(x,-50,470,220,130,12,'#26323B');txt(x,'SENHA',60,505,30,'#FFFFFF',.8);txt(x,'0042',60,556,56,'#FF6B57');luz(x,.45);rodape(x);piso(x,'#D6DED4','#8FA5A6');return arr(s)
def portao(noite=False):
    s,x=tela();ceu(x);morro(x,400);gradv(x,400,1338,'#FFD98C','#F2A765');reboco(x,410,1330);rect(x,-100,1130,1300,208,'#3A7CA5');rect(x,-100,1122,1300,10,'#FFFFFF');luz(x,.4)
    rect(x,-100,384,1300,24,'#B88472');rect(x,-100,384,1300,8,'#FFD9A0')
    # portao aberto a esquerda
    rect(x,-100,470,420,868,'#5A3B5E');gradv(x,490,1338,'#8ED0D8','#F6D79A',-100,400);rect(x,-100,1180,400,158,'#C99A86')
    rect(x,-20,820,230,360,'#E9846A');rect(x,-36,800,262,26,'#C25E4E')
    for a in(10,110):rect(x,a,880,66,80,'#FFE9A8');rect(x,a,1010,66,80,'#FFE9A8')
    rect(x,300,440,34,898,'#7A4A52');rect(x,292,426,50,22,'#9A6266')
    x.set_source_rgb(*hexc('#2F5F86'));x.set_line_width(13)
    for i in range(6):a=-90+i*34;x.move_to(a,520);x.line_to(a,1338);x.stroke()
    for y in(540,900,1310):x.set_line_width(16);x.move_to(-100,y);x.line_to(86,y);x.stroke()
    rr(x,-60,420,370,84,12,'#FFFFFF');txt(x,'ESCOLA',125,462,60,'#3A7CA5')
    rodape(x);piso(x,'#C8917F','#5B4A6B');rect(x,-100,1560,1300,460,'#4A3D5C');rect(x,-100,1552,1300,36,'#B88A82')
    for i in range(-1,6):x.save();x.set_source_rgba(1,1,1,.7);x.rectangle(i*230-20,1740,130,20);x.fill();x.restore()
    return arr(s)
# ---------------- cenarios novos do #03 ----------------
def quarto():
    """quarto do Davi a noite: porta a esquerda, janela no meio, cama a direita, travesseiro no centro"""
    s,x=tela();gradv(x,-100,1338,'#2A2C5C','#3B3A72')
    for j in range(16):
        for i in range(-1,14):
            if (i+j)%2:x.set_source_rgba(.75,.8,1,.06);estrela(x,-60+i*92+(46 if j%2 else 0),-40+j*88,10)
    reboco(x,-80,1330,90);rect(x,-100,1150,1300,188,'#34335F');rect(x,-100,1142,1300,10,'#4B4A86')
    # porta (esquerda)
    rect(x,-70,560,300,778,'#4A3350');rect(x,-50,580,260,758,'#6B4A6B');rect(x,-30,610,220,300,'#5E405F');rect(x,-30,950,220,360,'#5E405F')
    x.set_source_rgb(*hexc('#E9C46A'));x.arc(170,960,14,0,7);x.fill();rect(x,-50,1328,260,10,(1,.85,.5),.35)
    # janela com cortinas (meio)
    rect(x,440,360,460,470,'#E9DCC4');gradv(x,384,806,'#141E3E','#24345E',464,412)
    x.set_source_rgba(1,1,.9,.9);x.arc(790,470,34,0,7);x.fill();x.set_source_rgb(*hexc('#141E3E'));x.arc(776,462,30,0,7);x.fill()
    rect(x,664,384,12,422,'#E9DCC4');rect(x,464,590,412,12,'#E9DCC4');rect(x,430,820,480,22,'#CDBFA6')
    for a,d in((392,1),(948,-1)):
        x.set_source_rgb(*hexc('#C0526A'));x.move_to(a-40*d,330);x.line_to(a+70*d,330);x.curve_to(a+40*d,600,a+90*d,800,a+60*d,880);x.line_to(a-40*d,880);x.close_path();x.fill()
        x.set_source_rgba(0,0,0,.18);x.move_to(a,340);x.curve_to(a+10*d,600,a+40*d,800,a+30*d,876);x.line_to(a+50*d,876);x.curve_to(a+60*d,780,a+30*d,600,a+30*d,340);x.fill()
    rect(x,330,318,680,18,'#8A6B4E')
    # desenho do Davi na parede
    x.save();x.translate(150,400);x.rotate(-.06);rect(x,-70,-90,140,170,'#FFFFFF',.9);x.set_line_width(6);x.set_source_rgb(*hexc('#F4503F'));x.arc(-10,-20,26,0,7);x.stroke();x.move_to(-10,6);x.line_to(-10,50);x.stroke();x.set_source_rgb(*hexc('#3A6EA5'));x.arc(34,10,14,0,7);x.stroke();x.move_to(34,24);x.line_to(34,50);x.stroke();x.restore()
    # criado-mudo e abajur
    rr(x,250,1180,130,160,10,'#8A5A3A');rect(x,262,1196,106,6,(1,.8,.5),.3);rr(x,290,1080,50,100,8,'#F2C14E');x.set_source_rgb(*hexc('#E9846A'));x.move_to(270,1080);x.line_to(360,1080);x.line_to(340,1010);x.line_to(290,1010);x.close_path();x.fill()
    # cama (cabeceira no centro, pes a direita)
    rr(x,400,1080,62,480,18,'#B5794F');rr(x,412,1092,38,456,12,'#CB8C5E');rr(x,1120,1200,90,360,18,'#B5794F')
    rect(x,440,1330,760,200,'#EADFD0');rect(x,440,1330,760,14,'#FFFFFF',.6);rr(x,430,1500,770,70,10,'#9A6542');rect(x,440,1560,24,40,'#7A4E33');rect(x,1150,1560,24,40,'#7A4E33')
    # travesseiro (centro)
    x.save();x.set_source_rgba(.1,.05,.2,.25);elip(x,560,1330,140,26);x.fill();x.set_source_rgb(*hexc('#F4F1FF'));elip(x,555,1290,135,52);x.fill();x.set_source_rgb(*hexc('#D9D4F2'));elip(x,560,1312,120,24);x.fill();x.restore()
    rodape(x);piso(x,'#6B4E6E','#3A2C48',True);rr(x,620,1700,300,120,40,'#7FA88F',.7)
    return arr(s)
def casa():
    """sala de casa com sofa: janela a esquerda, porta do corredor a direita, TV fora de quadro (frente)"""
    s,x=tela();gradv(x,-100,1338,'#F6D7A8','#E9B784')
    for i in range(-2,24):rect(x,-100+i*56,-100,22,1438,(1,1,1),.10)
    reboco(x,-80,1330,120);rect(x,-100,1180,1300,158,'#C98B5E');rect(x,-100,1172,1300,10,'#A86E46')
    rect(x,-30,400,290,420,'#FFFFFF');gradv(x,420,800,'#7CC3E8','#CDEBEE',-10,250);rect(x,105,420,12,380,'#FFFFFF');rect(x,-10,600,250,12,'#FFFFFF')
    for a,d in((-60,1),(290,-1)):x.set_source_rgb(*hexc('#3FA7A0'));x.move_to(a,380);x.line_to(a+80*d,380);x.curve_to(a+40*d,620,a+90*d,800,a+60*d,860);x.line_to(a,860);x.close_path();x.fill()
    rect(x,-80,370,400,16,'#8A6B4E')
    # porta do corredor (direita)
    rect(x,840,560,300,778,'#8A5A3A');rect(x,860,580,260,758,'#B5794F');rect(x,880,610,220,300,'#A86E46');rect(x,880,950,220,360,'#A86E46');x.set_source_rgb(*hexc('#FFD76B'));x.arc(890,960,14,0,7);x.fill()
    # quadros
    for cx,cy,co in((470,520,'#F4503F'),(640,470,'#3A6EA5')):rr(x,cx-60,cy-75,120,150,6,'#8A5A3A');rect(x,cx-48,cy-63,96,126,'#FFF3DC');x.set_source_rgb(*hexc(co));x.arc(cx,cy-10,26,0,7);x.fill();rect(x,cx-30,cy+22,60,26,co)
    # sofa
    rr(x,120,1110,840,300,60,'#D9534F');rr(x,140,1130,800,40,30,(1,.8,.7),.25)
    for a in(160,420,680):rr(x,a,1160,250,200,40,'#E46A5F')
    rr(x,70,1200,120,260,50,'#C0443F');rr(x,890,1200,120,260,50,'#C0443F')
    rect(x,140,1400,800,60,'#B53B37');rect(x,150,1460,24,40,'#5A3A2A');rect(x,906,1460,24,40,'#5A3A2A')
    rodape(x);piso(x,'#C98A55','#7A4A3E',True);rr(x,240,1600,600,160,60,'#3FA7A0',.55)
    return arr(s)
