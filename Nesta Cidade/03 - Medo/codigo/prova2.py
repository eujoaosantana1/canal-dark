import sys;from pinta import *
cs=monta();print('duracao',round(FIM,1));sel=sys.argv[2:] ;o=[]
for c in cs:
    if sel and c.nome[:2] not in sel:continue
    n=int(sys.argv[1]);al=[int(round((k+.5)/n*c.d*FPS)) for k in range(n)];L=[]
    for i,(t,cam) in enumerate(simcena(c)):
        if i in al:L.append(cv2.resize(pinta(c,t,cam),(270,480),interpolation=cv2.INTER_AREA))
    while len(L)<n:L.append(L[-1])
    o.append(np.hstack(L));print(c.nome,round(c.t0,2),round(c.d,2))
k=2 if len(o)>3 else 1
if len(o)%k:o.append(o[-1]*0)
cv2.imwrite('p.jpg',np.vstack([np.hstack(o[i:i+k]) for i in range(0,len(o),k)]))
