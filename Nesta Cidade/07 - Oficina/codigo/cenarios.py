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
# ---------------- cenarios novos do #04 ----------------
JAN=(150,640,500,380)   # janela da vo (x,y,w,h): peitoril em y=1020
def varal_y(px):return 568+52*math.sin(math.pi*min(1,max(0,(px+100)/1280)))
def fachada():
    """casa da vo vista da calcada: janela grande a esquerda, porta a direita, varal na frente, telhado desenhado por cima (entorta)"""
    s,x=tela();ceu(x,True);morro(x,430,True)
    gradv(x,500,1338,'#A8DCC8','#86C7B2');reboco(x,505,1330,160);luz(x,.35)
    rect(x,-100,1230,1300,108,'#6FB09A');rect(x,-100,1222,1300,10,'#5A9884')
    a,b,w,h=JAN
    rect(x,a-26,b-26,w+52,h+52,'#F3E7CF');gradv(x,b,b+h,'#5B3A4A','#7A4E5A',a,w)
    g=C.RadialGradient(a+w*.3,b+h*.4,10,a+w*.3,b+h*.4,300);g.add_color_stop_rgba(0,1,.85,.55,.45);g.add_color_stop_rgba(1,1,.8,.5,0);x.set_source(g);x.rectangle(a,b,w,h);x.fill()
    for d in(-1,1):   # cortininha de croche
        cx=a+w/2+d*w/2;x.set_source_rgba(1,.97,.9,.92);x.move_to(cx,b);x.line_to(cx-d*120,b);x.curve_to(cx-d*70,b+90,cx-d*24,b+170,cx-d*30,b+250);x.line_to(cx,b+262);x.close_path();x.fill()
        x.set_source_rgba(.85,.7,.6,.5);x.set_line_width(3)
        for j in range(4):x.move_to(cx-d*(20+j*24),b+4);x.curve_to(cx-d*(16+j*18),b+100,cx-d*(10+j*8),b+180,cx-d*(8+j*4),b+250);x.stroke()
    rect(x,a+w/2-7,b,14,h,'#F3E7CF');rect(x,a,b+h*.45,w,12,'#F3E7CF')
    rect(x,a-46,b+h+4,w+92,30,'#E6D5B5');rect(x,a-46,b+h+4,w+92,8,'#FFF6E2')
    # vaso de arruda no peitoril (direita)
    vx=a+w-40;rr(x,vx-38,b+h-48,76,54,10,'#C9573C');rect(x,vx-42,b+h-54,84,12,'#A9452F')
    for i in range(13):
        an=-math.pi/2+(i-6)*.2;l=R.uniform(50,85);x.set_source_rgb(*hexc(R.choice(['#3E8E5A','#57A86A','#2F7048'])));elip(x,vx+math.cos(an)*l*.6,b+h-54+math.sin(an)*l*.7,9,22,an+math.pi/2);x.fill()
    # porta
    rect(x,750,770,270,568,'#E6D5B5');rect(x,770,790,230,548,'#C0563F');rect(x,790,820,190,220,'#A9452F');rect(x,790,1070,190,240,'#A9452F')
    x.set_source_rgb(*hexc('#FFD76B'));x.arc(800,1080,12,0,7);x.fill();rect(x,740,1330,290,14,'#D9C3A0')
    rr(x,830,700,110,50,10,'#2F6FD6');txt(x,'42',885,725,34,'#FFFFFF')
    # varal: postes e fio com roupas
    for px_ in(-60,1140):rect(x,px_-8,520,16,820,'#8A6B4E')
    x.set_source_rgba(.25,.2,.25,.8);x.set_line_width(3);x.move_to(-100,varal_y(-100))
    for i in range(1,65):px_=-100+i*20;x.line_to(px_,varal_y(px_))
    x.stroke()
    for px_,co,ww,hh in((40,'#F4503F',70,90),(330,'#FFC938',90,70),(700,'#3A6EA5',60,110),(930,'#FFF3DC',100,60)):
        y0=varal_y(px_);rect(x,px_,y0,ww,hh,co);rect(x,px_,y0,ww,10,(1,1,1),.3)
        for q in(px_+8,px_+ww-14):rect(x,q,y0-8,6,16,'#B9C2C8')
    rodape(x,1338)
    g=C.LinearGradient(0,1336,0,1560);g.add_color_stop_rgb(0,*hexc('#C9A08E'));g.add_color_stop_rgb(1,*hexc('#E3BFA3'));x.set_source(g);x.rectangle(-100,1336,1300,224);x.fill()
    x.set_source_rgba(.45,.24,.25,.35);x.set_line_width(4)
    for i in range(-6,13):x.move_to(540+i*150,1338);x.line_to(540+i*215,1560);x.stroke()
    rect(x,-100,1560,1300,40,'#A87A78');rect(x,-100,1560,1300,9,'#FFDCB2');gradv(x,1600,2020,'#6B5A7B','#463A5C')
    for i in range(-1,6):rect(x,i*230-20,1780,130,20,(1,1,1),.6)
    return arr(s)
def telhado(x,k=0.,t=0):
    """telhado com antena; k = quanto entorta (0..1)"""
    top=lambda px:388+k*130*math.sin(math.pi*min(1,max(0,(px+100)/1280)))+ (k*6*math.sin(t*30) if k>.02 else 0)
    bot=lambda px:520+k*40*math.sin(math.pi*min(1,max(0,(px+100)/1280)))
    xs=[-100+i*32 for i in range(42)]
    x.move_to(xs[0],top(xs[0]))
    for p in xs[1:]:x.line_to(p,top(p))
    for p in xs[::-1]:x.line_to(p,bot(p))
    x.close_path();x.set_source_rgb(*hexc('#C9573C'));x.fill_preserve();x.save();x.clip()
    for j in range(6):
        x.set_source_rgba(.5,.15,.1,.35);x.set_line_width(4);x.move_to(-100,0)
        for p in xs:u=j/5;x.line_to(p,top(p)+(bot(p)-top(p))*u)
        x.stroke()
    for i in range(0,42,2):p=xs[i];x.set_source_rgba(1,.75,.55,.25);x.set_line_width(5);x.move_to(p,top(p));x.line_to(p+6,bot(p));x.stroke()
    x.restore();x.set_source_rgb(*hexc('#8E3A2A'));x.set_line_width(14);x.move_to(-100,bot(-100))
    for p in xs:x.line_to(p,bot(p)+4)
    x.stroke()
    ax=840;ay=top(ax);inc=k*.35*math.sin(math.pi*(ax+100)/1280)
    x.save();x.translate(ax,ay);x.rotate(inc);x.set_source_rgb(*hexc('#6B6F7A'));x.set_line_width(6);x.move_to(0,0);x.line_to(0,-170);x.stroke()
    for yy,l in((-150,70),(-120,95),(-90,120)):x.move_to(-l,yy);x.line_to(l,yy);x.stroke()
    x.restore()
    return top,bot,(ax,ay,inc)
def quarto_dia():
    """quarto do Theo de dia: mesma planta do quarto do #03 (porta, janela no meio, cama a direita)"""
    s,x=tela();gradv(x,-100,1338,'#BFE0EE','#9FCBE0')
    for j in range(16):
        for i in range(-1,14):
            if (i+j)%2:x.set_source_rgba(1,1,1,.18);estrela(x,-60+i*92+(46 if j%2 else 0),-40+j*88,10)
    reboco(x,-80,1330,90);rect(x,-100,1150,1300,188,'#7FB6CC');rect(x,-100,1142,1300,10,'#5E9AB2')
    rect(x,-70,560,300,778,'#5A7FA0');rect(x,-50,580,260,758,'#7FA3C4');rect(x,-30,610,220,300,'#6E93B4');rect(x,-30,950,220,360,'#6E93B4')
    x.set_source_rgb(*hexc('#FFD76B'));x.arc(170,960,14,0,7);x.fill()
    rect(x,440,360,460,470,'#FFFFFF');gradv(x,384,806,'#62B8E0','#CDEBEE',464,412)
    for cx,cy,r in((560,470,.6),(800,560,.45)):
        x.set_source_rgba(1,1,1,.85)
        for i in range(5):elip(x,cx+(i-2)*34*r,cy+R.uniform(-6,6),44*r,16*r);x.fill()
    rect(x,664,384,12,422,'#FFFFFF');rect(x,464,590,412,12,'#FFFFFF');rect(x,430,820,480,22,'#E6E9EE')
    for a,d in((392,1),(948,-1)):
        x.set_source_rgb(*hexc('#F2C14E'));x.move_to(a-40*d,330);x.line_to(a+70*d,330);x.curve_to(a+40*d,600,a+90*d,800,a+60*d,880);x.line_to(a-40*d,880);x.close_path();x.fill()
        x.set_source_rgba(0,0,0,.12);x.move_to(a,340);x.curve_to(a+10*d,600,a+40*d,800,a+30*d,876);x.line_to(a+50*d,876);x.curve_to(a+60*d,780,a+30*d,600,a+30*d,340);x.fill()
    rect(x,330,318,680,18,'#8A6B4E')
    x.save();x.translate(1010,520);x.rotate(.05);rr(x,-60,-80,120,160,8,'#2F6FD6');txt(x,'GAME',0,-30,30,'#FFC938');x.set_source_rgb(*hexc('#FFC938'));estrela(x,0,30,30);x.restore()
    luz(x,.35);rodape(x);piso(x,'#B98A6E','#7A5A58',True);rr(x,620,1700,300,120,40,'#F2C14E',.6)
    rr(x,250,1180,130,160,10,'#8A5A3A');rect(x,262,1196,106,6,(1,.8,.5),.3)
    rr(x,400,1080,62,480,18,'#B5794F');rr(x,412,1092,38,456,12,'#CB8C5E');rr(x,1120,1200,90,360,18,'#B5794F')
    rect(x,440,1330,760,200,'#EADFD0');rect(x,440,1330,760,14,'#FFFFFF',.6);rr(x,430,1500,770,70,10,'#9A6542');rect(x,440,1560,24,40,'#7A4E33');rect(x,1150,1560,24,40,'#7A4E33')
    x.save();x.set_source_rgba(.1,.05,.2,.18);elip(x,560,1330,140,26);x.fill();x.set_source_rgb(*hexc('#FFFFFF'));elip(x,555,1290,135,52);x.fill();x.set_source_rgb(*hexc('#E3E8F2'));elip(x,560,1312,120,24);x.fill();x.restore()
    return arr(s)
# ---------------- cenarios novos do #05 (Vila Sossego) ----------------
def padaria():
    """padaria do Seu Jorge: porta de vidro a esquerda, lousa de precos, prateleiras de pao atras do balcao (balcao e desenhado na cena)"""
    s,x=tela();gradv(x,-100,1338,'#FBE3B8','#F2C98C');reboco(x,-80,1330,120)
    for j in range(7):
        for i in range(-2,20):rect(x,-100+i*68+2,960+j*55+2,64,51,'#F7EFE2' if (i+j)%2 else '#E8D8BE')
    rect(x,-100,948,1300,14,'#C0563F')
    rr(x,180,40,720,120,22,'#C0563F');rr(x,192,52,696,96,16,'#E56B4E');txt(x,'PADARIA DO SEU JORGE',540,100,54,'#FFF3DC')
    # porta de vidro (esquerda)
    rect(x,-90,420,250,918,'#8A5A3A');gradv(x,440,1320,'#BFE6F0','#F6E3B4',-74,218);rect(x,-74,860,218,14,'#8A5A3A')
    x.set_source_rgba(1,1,1,.45);x.set_line_width(14);x.move_to(-40,520);x.line_to(60,420+40);x.stroke();txt(x,'ABERTO',35,760,34,'#C0563F')
    # lousa de precos
    rr(x,200,230,400,330,14,'#8A5A3A');rr(x,214,244,372,302,8,'#2F4A3C')
    for k,(a,b) in enumerate((('PÃO FRANCÊS','0,80'),('PÃO DE ONTEM','0,40'),('ONTEM','2,50'))):
        y=300+k*86;co='#FFD76B' if k==2 else '#E9F2E4';x.save();x.select_font_face('Poppins',0,1);x.set_font_size(34 if k<2 else 44);x.set_source_rgb(*hexc(co));x.move_to(236,y+14);x.show_text(a);x.move_to(500,y+14);x.show_text(b);x.restore()
    txt(x,'(o dia inteiro)',400,520,24,'#E9F2E4',.8)
    # prateleiras de pao (direita, atras do balcao)
    for y in(420,620):
        rect(x,640,y,520,18,'#8A5A3A');rect(x,640,y+18,520,6,(.3,.15,.1),.35)
        for i in range(7):
            cx=680+i*70;x.set_source_rgb(*hexc('#D98A3E'));elip(x,cx,y-26,30,24);x.fill();x.set_source_rgba(1,.9,.6,.6);x.set_line_width(4);x.move_to(cx-12,y-40);x.curve_to(cx,y-30,cx+4,y-22,cx+14,y-14);x.stroke()
    luz(x,.4);rodape(x);piso(x,'#E6C9A0','#B08A6A');return arr(s)
def balcao(x,t=0,doces=True):
    """balcao com vitrine (fica na frente do Seu Jorge)"""
    rect(x,380,1230,860,30,'#8A5A3A');gradv(x,1080,1230,'#DDF2F6','#BFE0EA',390,840);x.set_source_rgba(1,1,1,.5);x.set_line_width(10);x.move_to(430,1100);x.line_to(520,1210);x.stroke()
    if doces:
        for i in range(9):
            cx=430+i*86;x.set_source_rgb(*hexc('#5A2E1E'));x.arc(cx,1196,22,0,7);x.fill()
            for j in range(6):an=j*1.05;x.set_source_rgb(*hexc(('#FFC938','#F4503F','#FFFFFF')[j%3]));x.arc(cx+14*math.cos(an),1188+12*math.sin(an),3,0,7);x.fill()
            x.set_source_rgb(*hexc('#F2C14E'));elip(x,cx+40,1150,26,18);x.fill();x.set_source_rgb(1,1,1);elip(x,cx+40,1140,20,7);x.fill()
    rect(x,380,1260,860,260,'#C0563F');rect(x,380,1260,860,16,'#E56B4E')
    for i in range(6):rect(x,400+i*140,1300,110,190,'#A9452F')
    rect(x,370,1074,880,12,'#8A5A3A')
def festa():
    """quintal da festa: muro com bandeirolas, mesa do bolo no meio, pula-pula a direita"""
    s,x=tela();ceu(x,True);morro(x,420,True)
    gradv(x,470,1338,'#F6B7C8','#E98FA9');reboco(x,480,1330,140);rect(x,-100,462,1300,20,'#FFF3DC')
    bandeirolas(x,520,('#F4503F','#FFC938','#3FA7D6','#FFFFFF'));bandeirolas(x,700,('#7B5AA6','#57A86A','#FFC938','#F2A7C3'))
    for cx,cy,co in((70,380,'#F4503F'),(150,340,'#FFC938'),(1010,360,'#3FA7D6'),(930,320,'#F2A7C3')):
        x.set_source_rgba(.3,.2,.3,.6);x.set_line_width(2);x.move_to(cx,cy+60);x.line_to(cx+10,cy+300);x.stroke();x.set_source_rgb(*hexc(co));elip(x,cx,cy,44,56);x.fill();x.set_source_rgba(1,1,1,.4);elip(x,cx-14,cy-18,10,16);x.fill()
    # pula-pula
    x.set_source_rgb(*hexc('#2F6FD6'));x.set_line_width(10)
    for a in(800,1140):x.move_to(a,1340);x.line_to(a,860);x.stroke()
    x.set_source_rgba(.2,.3,.6,.35);x.set_line_width(2)
    for i in range(14):a=800+i*26;x.move_to(a,880);x.line_to(a,1310);x.stroke()
    x.set_source_rgb(*hexc('#3A3A4A'));elip(x,970,1320,190,34);x.fill();x.set_source_rgb(*hexc('#2F6FD6'));x.set_line_width(14);elip(x,970,1320,196,40);x.stroke()
    rodape(x);gradv(x,1338,2020,'#8FCB7A','#5FA45A')
    for i in range(160):px=R.uniform(-100,1180);py=R.uniform(1350,2010);x.set_source_rgba(.25,.5,.2,.35);x.set_line_width(3);x.move_to(px,py);x.line_to(px+R.uniform(-6,6),py-R.uniform(10,22));x.stroke()
    return arr(s)
def oficina():
    """oficina do Seu Ze: porta de enrolar aberta a esquerda (rua), painel de ferramentas, bicicletas e pneus pendurados"""
    s,x=tela();gradv(x,-100,1338,'#BFD8D2','#8FB8B0');reboco(x,-80,1330,160)
    rect(x,-100,-100,1300,70,'#5A6B7A')
    # porta de enrolar aberta (rua de dia)
    gradv(x,300,1338,'#CDEBEE','#F6E3B4',-90,300);rect(x,-90,1160,300,178,'#C9B79A');rect(x,-90,1150,300,10,'#9C8A70')
    for j in range(4):rect(x,-90+j*80,1000,60,150,('#F4503F','#FFC938','#3FA7D6','#7FA88F')[j],.8)
    rect(x,-90,240,300,70,'#9AA6AE')
    for j in range(5):rect(x,-90,250+j*12,300,4,(.4,.45,.5),.6)
    rect(x,210,240,26,1100,'#6F7F95');rect(x,-100,240,10,1100,'#6F7F95')
    # placa
    rr(x,300,60,660,150,20,'#2F6FD6');rr(x,312,72,636,126,14,'#3F82E8');txt(x,'OFICINA DO SEU ZÉ',630,118,50,'#FFFFFF');txt(x,'conserta-se tudo',630,172,30,'#FFE07A')
    # painel de ferramentas
    rr(x,330,300,560,420,12,'#C98A55');rr(x,342,312,536,396,8,'#E6B98A')
    for i in range(12):
        for j in range(8):x.set_source_rgba(.45,.28,.15,.5);x.arc(360+i*44,330+j*48,4,0,7);x.fill()
    def silh(px,py,kind,co):
        x.save();x.translate(px,py);x.set_source_rgb(*hexc(co))
        if kind==0:rr(x,-8,-90,16,130,8,co);x.arc(0,-96,20,0,7);x.fill()
        elif kind==1:rect(x,-7,-60,14,140,'#8A5A3A');rr(x,-34,-86,68,34,6,co)
        elif kind==2:rr(x,-8,-80,16,160,6,co);x.move_to(-20,-80);x.line_to(20,-80);x.line_to(0,-110);x.fill()
        else:x.set_line_width(10);x.arc(0,0,40,0,7);x.stroke()
        x.restore()
    for i,(k_,co) in enumerate(((0,'#9AA6AE'),(1,'#5A6B7A'),(2,'#E8442E'),(0,'#9AA6AE'),(3,'#2A2E36'),(2,'#FFC938'),(1,'#5A6B7A'),(0,'#9AA6AE'))):silh(390+i*64,480+(i%2)*120,k_,co)
    # pneus e bicicleta pendurados (direita)
    for cx,cy in((990,360),(1100,420)):x.set_source_rgb(.15,.15,.18);x.set_line_width(22);x.arc(cx,cy,70,0,7);x.stroke();x.set_source_rgb(.3,.3,.34);x.set_line_width(6);x.arc(cx,cy,48,0,7);x.stroke()
    rect(x,960,240,8,60,(.3,.3,.3));rect(x,1096,240,8,110,(.3,.3,.3))
    # prateleira com latas e radio
    rect(x,920,640,280,16,'#8A5A3A')
    for i,co in enumerate(('#E8442E','#2F6FD6','#FFC938','#57A86A')):rr(x,940+i*60,560,46,80,6,co);rect(x,940+i*60,578,46,14,'#FFFFFF',.7)
    # calendario
    rr(x,40,420,0,0,1,'#FFFFFF')
    luz(x,.35);rodape(x)
    gradv(x,1338,2020,'#9AA0A6','#6F767E');rect(x,-100,1338,1300,10,(.15,.1,.1),.35)
    for _ in range(18):x.set_source_rgba(.15,.12,.1,R.uniform(.08,.18));elip(x,R.uniform(0,1100),R.uniform(1400,1950),R.uniform(40,120),R.uniform(10,26));x.fill()
    return arr(s)
