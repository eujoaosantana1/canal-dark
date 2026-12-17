import sys,subprocess,os;from pinta import *
cv2.setNumThreads(1);passo=int(sys.argv[1]);sw=int(sys.argv[2]);pasta=sys.argv[3];k,m=int(sys.argv[4]),int(sys.argv[5]);os.makedirs(pasta,exist_ok=True)
cs=monta();ordem=sorted(range(len(cs)),key=lambda i:-cs[i].d)
carga=[0]*m;meu=[]
for i in ordem:
    j=carga.index(min(carga));carga[j]+=cs[i].d
    if j==k:meu.append(i)
for i in meu:
    c=cs[i];out=f'{pasta}/{c.nome}.mp4'
    if os.path.exists(out):continue
    tmp=f'{pasta}/tmp_{c.nome}.mp4';sh=sw*16//9
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{sw}x{sh}','-r',str(FPS//passo),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','19' if passo==1 else '25','-video_track_timescale','15360',tmp],stdin=subprocess.PIPE)
    g0=round(c.t0*FPS)
    for j,(t,cam) in enumerate(simcena(c)):
        if (g0+j)%passo:continue
        im=pinta(c,t,cam)
        if sw!=W:im=cv2.resize(im,(sw,sh),interpolation=cv2.INTER_AREA)
        p.stdin.write(im.tobytes())
    p.stdin.close()
    if p.wait()==0:os.rename(tmp,out);print(c.nome,flush=True)
