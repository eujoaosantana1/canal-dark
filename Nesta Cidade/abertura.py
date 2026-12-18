# Abertura de 1,5 s ("começar pelo meio"): o momento mais forte do episódio, sem legenda,
# com uma pergunta grande na tela e só música/efeitos (sem narração). Depois vem o vídeo v1 inteiro.
# uso (de dentro de "NN - Nome/codigo"):
#   python ../../abertura.py <t_inicio> <dur> "<linha 1>" "<linha 2>" <video_v1> <saida_v2> [cx,cy,zoom]   (camera fixa opcional)
import os,sys,subprocess,wave
os.environ['PYTHONUTF8']='1';sys.path.insert(0,os.getcwd())
from pinta import *
import pinta as pm
pm.legenda=lambda x,T:None
t0,dur,L1,L2,v1,v2=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3],sys.argv[4],sys.argv[5],sys.argv[6];CAM=[float(v) for v in sys.argv[7].split(",")] if len(sys.argv)>7 else None
# 1) som sem voz (mesma mixagem do som.py, sem voz.wav)
src=open('som.py',encoding='utf-8').read().replace("'voz.wav'","'__sem_voz__.wav'").replace("'som.wav'","'som_sem_voz.wav'")
exec(compile(src,'som.py','exec'),{'__name__':'som'})
# 2) quadros
def texto(x,k):
    g=C.LinearGradient(0,0,0,820);g.add_color_stop_rgba(0,.12,.04,.2,.8);g.add_color_stop_rgba(.6,.12,.04,.2,.56);g.add_color_stop_rgba(1,.12,.04,.2,0);x.set_source(g);x.rectangle(0,0,W,820);x.fill();y=430
    for tx,fs,co in ((L1,135,'#FFFFFF'),(L2,110,'#FFD23F')):
        x.select_font_face('Poppins',0,1);x.set_font_size(fs);e=x.text_extents(tx);s=min(1,940/e[2])*k;x.save();x.translate(540,y-fs*.35);x.scale(s,s);x.rotate(-.02);x.set_line_join(1)
        x.move_to(-e[2]/2-e[0],fs*.35);x.text_path(tx);x.set_source_rgb(.1,.04,.16);x.set_line_width(32);x.stroke_preserve();x.set_source_rgb(*hexc(co));x.fill();x.restore();y+=fs*1.06
tmp='abertura_tmp.mp4'
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
   '-ss',str(t0),'-t',str(dur),'-i','som_sem_voz.wav','-af',f'afade=t=out:st={dur-.12:.2f}:d=0.12',
   '-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-shortest',tmp],stdin=subprocess.PIPE)
n=0;N=int(round(dur*FPS))
for c in monta():
    if c.t0+c.d<=t0 or n>=N:continue
    for t,cm in simcena(c):
        T_=c.t0+t
        if T_<t0-1e-6 or n>=N:continue
        im=pm.pinta(c,t,CAM or cm).copy();b=np.dstack([im,np.full((H,W,1),255,np.uint8)]).copy(order='C')
        s=C.ImageSurface(C.FORMAT_RGB24,W,H,memoryview(b.reshape(-1)),W*4);x=C.Context(s)
        u=n/FPS;k=1.08-.08*min(1,u/.12);texto(x,k);s.flush()
        p.stdin.write(np.ascontiguousarray(b[:,:,:3]).tobytes());n+=1
p.stdin.close();p.wait();print('abertura',n,'quadros')
# 3) abertura + v1
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',tmp,'-i',v1,'-filter_complex','[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]','-map','[v]','-map','[a]',
   '-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-r',str(FPS),'-c:a','aac','-b:a','192k','-movflags','+faststart',v2],check=True)
os.remove(tmp);os.remove('som_sem_voz.wav');print('pronto:',os.path.abspath(v2))
