import os
from cenas import *
from cena import gato,pipa,VIN
BGF=dict(muro=muro,muro_dia=lambda:muro(True),sala=sala,palco=palco,academia=academia,cozinha=cozinha,postinho=postinho,quarto=quarto,casa=casa,fachada=fachada,quarto_dia=quarto_dia,padaria=padaria,festa=festa,oficina=oficina);_b={}
def bg(n):
    if n not in _b:R.seed(4);_b[n]=BGF[n]()
    return _b[n]
import os
LEG_MODO=os.environ.get('LEG','base')   # base = fixa embaixo, centralizada (referência do TikTok, 18/12); foco = legenda junto da cabeça de quem está em cena; topo = jeito antigo
SEM_LEG={11,12}   # falas que já aparecem em balão na cena (no modo foco não repete)
BL=[]
for li,f in enumerate(FAL):
    if LEG_MODO!='topo' and li in SEM_LEG:continue
    i=0
    while i<len(f):
        g=[f[i]];i+=1
        while i<len(f) and len(g)<3 and len(' '.join(w[0] for w in g+[f[i]]))<=17 and g[-1][0][-1] not in'.:?!,':g.append(f[i]);i+=1
        BL.append(g)
FOCO=[]
def onde_legenda():
    if LEG_MODO=='base':return 540,1608,92,760   # centro do texto em y~1576; 760 px não encosta nos botões da direita
    if LEG_MODO!='foco':return 540,262,96,930
    vis=[f for f in FOCO if -50<f[1]<1750 and -100<f[0]<1180]
    if not vis:return 540,700,86,800
    hx,hy,r=min(vis,key=lambda f:abs(f[0]-540)+.3*abs(f[1]-900))
    topo=min(f[1]-f[2]*2.1 for f in vis if abs(f[0]-hx)<330)   # acima da cabeça mais alta do grupo
    y=topo-30                      # logo acima do boné
    if y<340:y=hy+r*1.6+70             # sem espaço em cima: logo abaixo do queixo
    y=min(max(y,340),1380);xc=min(max(hx,330),750)
    return xc,y,92,min(680,2*min(xc,1080-xc)-60)
def legenda(x,T):
    for k,g in enumerate(BL):
        a=g[0][1]-.03;b=min(g[-1][2]+.22,BL[k+1][0][1]-.03 if k+1<len(BL) else 1e9)
        if k==0:a=-1
        if a<=T<b:
            cx,cy,fs,lar=onde_legenda()
            u=min(1,(T-a)/.14);esc=1-.2*(1-u)**3;x.save();x.translate(cx,cy);x.scale(esc,esc);x.select_font_face('Poppins',0,1);x.set_font_size(fs);sp=fs*.27;ws=[w[0] for w in g];wd=[x.text_extents(w)[4] for w in ws];L=sum(wd)+sp*(len(ws)-1);e=min(1,lar/L);x.scale(e,e);px=-L/2
            for i,(w,d) in enumerate(zip(ws,wd)):
                on=g[i][1]-.03<=T and(i==len(g)-1 or T<g[i+1][1]-.03);x.set_line_join(1);x.move_to(px,0);x.text_path(w);x.set_source_rgb(.1,.05,.14);x.set_line_width(fs*.23);x.stroke_preserve();x.set_source_rgb(*(hexc('#FFD23F') if on else (1,1,1)));x.fill();px+=d+sp
            x.restore();return
R3=random.Random(9);PO=[(R3.uniform(0,W),R3.uniform(420,1500),R3.uniform(2,5),R3.uniform(0,6),R3.uniform(12,40)) for _ in range(30)]
def simcena(c):
    """gera os estados quadro a quadro"""
    cam=[Spring(v,1,.95) for v in c.cam[0][1:4]]
    n=round(c.d*FPS)
    for i in range(-FPS//2,n):
        for k in range(SUB):
            t=i/FPS+k*DT
            for a in c.at:a.J=a.step(t)
            q=[z for z in c.cam if z[0]<=t][-1]
            for s,v in zip(cam,q[1:4]):s.step(v,q[4])
        if i<=0:
            for s,v in zip(cam,[z for z in c.cam if z[0]<=0.02][-1][1:4]):s.x=v;s.v=0
        if i>=0:yield i/FPS,[s.x for s in cam]
def desenha_ator(x,c,a,t):
    e=a.esc*(a.enc(t) if a.enc else 1);ax,ay=a.anc;py=a.y(t) if callable(a.y) else a.y
    if e<=.004:return
    x.save();x.translate(a.px(t)+ax*a.esc,py+ay*a.esc);x.scale(e,e);x.translate(-ax,-ay)
    if a.chao:
        g=C.RadialGradient(10,6,4,10,6,95*a.S['lw']**.5);g.add_color_stop_rgba(0,.2,.05,.2,.5);g.add_color_stop_rgba(1,.2,.05,.2,0);x.save();x.scale(1,.25);x.set_source(g);x.arc(10,6,95*a.S['lw']**.5,0,7);x.fill();x.restore()
    if a.sil:
        x.push_group();desenha2(x,a.J,a.S,True);x.pop_group_to_source();x.paint_with_alpha(a.sil)
    elif getattr(a,'alfa',0):
        x.push_group();desenha2(x,a.J,a.S,False)
        for fn in a.props:fn(x,a.J,t)
        x.pop_group_to_source();x.paint_with_alpha(a.alfa);x.restore();return
    else:desenha2(x,a.J,a.S,False)
    if e>.25 and not a.sil:
        hx,hy=x.user_to_device(*a.J['head']);nx,ny=x.user_to_device(*a.J['neck']);FOCO.append((hx,hy,math.hypot(hx-nx,hy-ny)))
    for fn in a.props:fn(x,a.J,t)
    x.restore()
def pinta(c,t,cam):
    FOCO.clear()
    b=bg(c.bg);cx,cy,z=cam;cx+=4*math.sin((t+c.t0)*.9);cy+=3*math.sin((t+c.t0)*1.15+1);hx=W/2/z;hy=H/2/z;cx=min(max(cx,hx-MX+2),W+MX-hx-2);cy=min(max(cy,hy-MY+2),H+MY-hy-2)
    if c.treme:k=c.treme(t);cx+=k*9*math.sin(t*61);cy+=k*7*math.sin(t*47+1)
    M=np.float32([[z/BS,0,(-MX-cx)*z+W/2],[0,z/BS,(-MY-cy)*z+H/2]]);im=cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_LINEAR)
    def ctx(s,q=1):x=C.Context(s);x.scale(q,q);x.translate(W/2,H/2);x.scale(z,z);x.translate(-cx,-cy);return x
    buf=np.dstack([im,np.full((H,W,1),255,np.uint8)]).copy(order='C');s=C.ImageSurface(C.FORMAT_RGB24,W,H,memoryview(buf.reshape(-1)),W*4);x=ctx(s)
    if c.tras:c.tras(x,t)
    if c.bg=='muro':gato(x,t,False)
    ats=c.ordem or sorted(c.at,key=lambda a:a.y if not callable(a.y) else a.y(t))
    if c.meio:c.meio(x,t)
    for a in ats:
        if a.vis and not a.vis(t):continue
        if a.antes:a.antes(x,t)
        desenha_ator(x,c,a,t)
        if a.depois:a.depois(x,t)
    if c.frente:c.frente(x,t)
    if c.bg not in('quarto',):
        for a,b_,r,p,v in PO:T=t+c.t0;x.set_source_rgba(1,.95,.75,max(0,.3+.25*math.sin(T*2+p)));x.arc((a+T*v+14*math.sin(T+p))%W,b_+10*math.sin(T*1.4+p),r,0,7);x.fill()
    if c.escuro:
        d=c.escuro(t)
        if d>.003:
            x.push_group();x.set_source_rgba(.02,.02,.06,d);x.rectangle(-300,-300,1700,2600);x.fill();x.set_operator(C.OPERATOR_DEST_OUT)
            for wx,wy,r,al in (c.luzes(t) if c.luzes else []):
                g=C.RadialGradient(wx,wy,r*.15,wx,wy,r);g.add_color_stop_rgba(0,0,0,0,al);g.add_color_stop_rgba(.55,0,0,0,al*.85);g.add_color_stop_rgba(1,0,0,0,0);x.set_source(g);x.arc(wx,wy,r,0,7);x.fill()
            x.pop_group_to_source();x.paint()
            x.set_operator(C.OPERATOR_ADD)
            for wx,wy,r,al in (c.luzes(t) if c.luzes else []):
                g=C.RadialGradient(wx,wy,r*.1,wx,wy,r);g.add_color_stop_rgba(0,.35,.25,.08,al*.35);g.add_color_stop_rgba(1,0,0,0,0);x.set_source(g);x.arc(wx,wy,r,0,7);x.fill()
            x.set_operator(C.OPERATOR_OVER)
    if c.pos:c.pos(x,t)
    if c.flash:
        f=c.flash(t)
        if f>0:x.set_source_rgba(1,1,1,f);x.rectangle(-300,-300,1700,2600);x.fill()
    s.flush();buf[:,:,:3]=cv2.multiply(buf[:,:,:3],VIN,scale=1/255);x=C.Context(s);s.mark_dirty();legenda(x,t+c.t0);s.flush();return buf[:,:,:3]
