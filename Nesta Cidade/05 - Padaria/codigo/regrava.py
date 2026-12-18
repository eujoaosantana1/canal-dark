# Regrava falas soltas com a mesma voz (Leda) pela API -> ../regravacao/<nome>_<k>.wav
# uso: python regrava.py <nome> <linha_ini> <linha_fim> <tomadas> "<direcao>"
import os,sys,json,base64,re,wave,glob,urllib.request,urllib.error
AQUI=os.path.dirname(os.path.abspath(__file__));BASE=os.path.abspath(os.path.join(AQUI,'..','..','..'))
sys.path.insert(0,os.path.join(BASE,'fabrica'))
from gerar_vozes import MODEL
MODEL=os.environ.get('MODELO',MODEL)
from roteiro import FR
def chaves():
    p=os.path.join(BASE,'chave_gemini.txt');fs=sorted(glob.glob(os.path.join(p,'*.txt'))) if os.path.isdir(p) else [p];o=[]
    for f in fs:
        t=open(f,encoding='utf-8-sig').read();m=re.search(r'AIza[0-9A-Za-z_\-]{30,}',t);o.append(m.group(0) if m else t.strip().split()[0])
    return o
nome,a,b,n,DIR=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
TXT='\n'.join(FR[a:b+1]);print(TXT);S=os.path.join(AQUI,'..','regravacao');os.makedirs(S,exist_ok=True);CH=chaves()
for k in range(1,n+1):
    corpo=json.dumps({'contents':[{'role':'user','parts':[{'text':f'# Direção\n{DIR}\n\n## Transcript:\n{TXT}'}]}],'generationConfig':{'responseModalities':['AUDIO'],'speechConfig':{'voiceConfig':{'prebuiltVoiceConfig':{'voiceName':'Leda'}}}}}).encode()
    d=None
    for i,c in enumerate(CH):
        try:d=json.loads(urllib.request.urlopen(urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent',data=corpo,method='POST',headers={'Content-Type':'application/json','x-goog-api-key':c}),timeout=240).read());break
        except urllib.error.HTTPError as e:print('tomada',k,'chave',i+1,'ERRO',e.code,(re.search(r'"message": "([^"]{0,200})',e.read().decode('utf-8','replace')) or [0,''])[1])
    if not d:continue
    for p in d['candidates'][0].get('content',{}).get('parts',[]):
        q=p.get('inlineData')
        if q:
            raw=base64.b64decode(q['data']);out=os.path.join(S,f'{nome}_{k}.wav')
            if raw[:4]==b'RIFF':open(out,'wb').write(raw)
            else:
                with wave.open(out,'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(int((re.search(r'rate=(\d+)',q.get('mimeType','')) or [0,24000])[1]));w.writeframes(raw)
            print('ok',out);break
    else:print('tomada',k,'sem audio')
