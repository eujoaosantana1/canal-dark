# Enxuga a narracao bruta do AI Studio: encurta silencios, guarda as pausas dramaticas e acelera ate ~ALVO s.
# uso: python voz.py ../narracao_bruta.wav [alvo_s]   -> voz.wav (48 kHz)
import sys,re,wave,subprocess,numpy as np
src=sys.argv[1];ALVO=float(sys.argv[2]) if len(sys.argv)>2 else 99.0
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-ac','1','-ar','48000','bruta48.wav'],check=True)
w=wave.open('bruta48.wav');sr=w.getframerate();a=np.frombuffer(w.readframes(w.getnframes()),np.int16)
e=subprocess.run(['ffmpeg','-i','bruta48.wav','-af','silencedetect=noise=-38dB:d=0.2','-f','null','-'],capture_output=True,text=True).stderr
S=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',e)];E=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',e)]
o=[];p=0
for s,f in zip(S,E):
    if s<.05:p=max(0,f-.04);continue
    d=f-s;k=.85 if d>=.8 else min(d,.24)      # pausa longa (ex.: antes de "Era a Bia") fica ~0,85 s
    o.append(a[int(p*sr):int((s+k*.45)*sr)]);p=f-k*.55
o.append(a[int(p*sr):]);f=int(.004*sr)
q=np.concatenate([np.concatenate([(x[:f]*np.linspace(0,1,f)),x[f:-f],x[-f:]*np.linspace(1,0,f)]) for x in o if len(x)>2*f]).astype(np.int16)
w=wave.open('v1.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(q.tobytes());w.close()
d=len(q)/sr;at=min(1.12,max(1.0,d/ALVO))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','v1.wav','-af',f'atempo={at:.3f},highpass=f=70','-ar','48000','voz.wav'],check=True)
print(f'bruta {len(a)/sr:.1f}s  enxuta {d:.1f}s  atempo {at:.3f}  final {d/at:.1f}s')
