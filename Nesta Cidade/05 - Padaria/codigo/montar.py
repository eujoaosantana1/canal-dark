# Renderiza todas as cenas em paralelo (render2.py) e junta com o som.
# uso: python montar.py previa   -> ../PREVIA_padaria.mp4 (540x960, 30 fps)
#      python montar.py final    -> ../na_minha_cidade_padaria_v1.mp4 (1080x1920, 60 fps)
import os,sys,subprocess,time
os.environ['PYTHONUTF8']='1'
modo=sys.argv[1] if len(sys.argv)>1 else 'previa';m=int(sys.argv[2]) if len(sys.argv)>2 else 6
passo,sw,pasta,saida={'previa':(2,540,'cenas_previa','../PREVIA_padaria.mp4'),'final':(1,1080,'cenas_final','../na_minha_cidade_padaria_v3_sem_abertura.mp4')}[modo]
if '--limpa' in sys.argv and os.path.isdir(pasta):
    for f in os.listdir(pasta):os.remove(os.path.join(pasta,f))
from cenas import monta
cs=monta();t=time.time()
ps=[subprocess.Popen([sys.executable,'render2.py',str(passo),str(sw),pasta,str(k),str(m)]) for k in range(m)]
for p in ps:p.wait()
print('render',round(time.time()-t),'s',flush=True)
falta=[c.nome for c in cs if not os.path.exists(f'{pasta}/{c.nome}.mp4')]
if falta:sys.exit('faltam cenas: '+' '.join(falta))
subprocess.run([sys.executable,'som.py'],check=True)
with open(f'{pasta}/lista.txt','w') as f:
    for c in cs:f.write(f"file '{c.nome}.mp4'\n")
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{pasta}/lista.txt','-i','som.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',saida],check=True)
print('pronto:',os.path.abspath(saida))
