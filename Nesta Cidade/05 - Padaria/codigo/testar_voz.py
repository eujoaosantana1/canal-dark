# Teste de voz do narrador (Davi, 7 anos): blocos 1 e 2 com Puck e Sola -> ../teste_voz/
# uso: python testar_voz.py [Puck Sola ...]
import os,sys,json,base64,re,wave,urllib.request,urllib.error
import numpy as np
AQUI=os.path.dirname(os.path.abspath(__file__));BASE=os.path.abspath(os.path.join(AQUI,'..','..','..'))
sys.path.insert(0,os.path.join(BASE,'fabrica'))
from gerar_vozes import MODEL
import glob
def chaves():
    """todas as chaves da pasta chave_gemini.txt (uma por arquivo .txt), na ordem do nome; nada e mostrado"""
    p=os.path.join(BASE,'chave_gemini.txt');fs=sorted(glob.glob(os.path.join(p,'*.txt'))) if os.path.isdir(p) else [p];o=[]
    for f in fs:
        t=open(f,encoding='utf-8-sig').read();m=re.search(r'AIza[0-9A-Za-z_\-]{30,}',t);o.append((os.path.basename(f),m.group(0) if m else t.strip().split()[0]))
    return o
from roteiro import FR
DIRECAO=("Narrador: um menino brasileiro de 7 anos, voz aguda de criança, sotaque brasileiro natural. "
         "Contando uma história para os amigos: animado, rápido e brincalhão no começo, com espanto engraçado nos exemplos. "
         "Ritmo ágil, sem pausas longas entre as frases.")
TXT=' '.join(FR[0:9])
saida=os.path.join(AQUI,'..','teste_voz');os.makedirs(saida,exist_ok=True);CH=chaves()
for voz in (sys.argv[1:] or ['Puck','Sola']):
    corpo=json.dumps({'contents':[{'role':'user','parts':[{'text':f'# Direção\n{DIRECAO}\n\n## Transcript:\n{TXT}'}]}],
                      'generationConfig':{'responseModalities':['AUDIO'],'speechConfig':{'voiceConfig':{'prebuiltVoiceConfig':{'voiceName':voz}}}}}).encode('utf-8')
    d=None
    for nome,chave in CH:
        req=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent',data=corpo,method='POST',headers={'Content-Type':'application/json','x-goog-api-key':chave})
        try:
            d=json.loads(urllib.request.urlopen(req,timeout=240).read().decode('utf-8'));print(voz,'usando',nome);break
        except urllib.error.HTTPError as e:
            m=re.search(r'"message": "([^"]{0,160})',e.read().decode('utf-8','replace'));print(voz,nome,'ERRO',e.code,m.group(1) if m else '')
    if d is None:continue
    for p in d['candidates'][0]['content']['parts']:
        inl=p.get('inlineData') or p.get('inline_data')
        if inl and inl.get('data'):
            raw=base64.b64decode(inl['data']);rate=int((re.search(r'rate=(\d+)',inl.get('mimeType','')) or [0,24000])[1]);out=os.path.join(saida,f'bloco1e2_{voz}.wav')
            if raw[:4]==b'RIFF':open(out,'wb').write(raw)
            else:
                with wave.open(out,'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(rate);w.writeframes(raw)
            with wave.open(out) as w:print(voz,'ok',round(w.getnframes()/w.getframerate(),1),'s',out)
            break
    else:print(voz,'sem audio')
