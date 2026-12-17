import sys,json,subprocess,numpy as np,wave
from faster_whisper import WhisperModel
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',sys.argv[1],'-ar','16000','-ac','1','t16.wav'],check=True)
w=wave.open('t16.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
s,_=WhisperModel('small',device='cpu',compute_type='int8').transcribe(a,language='pt',word_timestamps=True,beam_size=5,condition_on_previous_text=False,initial_prompt='Davi, Bia, Tonhão, Dona Neuza, Tampinha, postinho, formiguinha, feijão, plantão, lanterna.')
o=[[x.word.strip(),round(x.start,2),round(x.end,2)] for g in s for x in g.words];json.dump(o,open(sys.argv[2],'w'),ensure_ascii=False);print(' '.join(x[0] for x in o))
