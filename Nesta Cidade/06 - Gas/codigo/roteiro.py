# Na minha cidade #06 - "O gás só acaba quando a família para de conversar" (narrador: Caio, 8 anos, voz Puck)
# Uma linha = um trecho de legenda/cena. As falas entre aspas viram balao na cena.
FR="""Na minha cidade, o gás só acaba quando a família para de conversar.
O do Tonhão acaba toda semana. Ele só fala de supino.
O da Dona Neuza nunca acabou. Ela conversa com a novela.
Eu sou o Caio, da Vila Sossego.
E o meu pai conta a piada mais ruim do mundo.
Por que o livro de matemática tá triste?
Porque ele tem muitos problemas.
Eu ria. Todo dia. Até eu ficar grande.
Aí virou aham. Depois, tanto faz.
E a chama lá de casa foi ficando pequenininha.
Todo mundo sabe que gás só acaba no domingo.
O nosso acabou no meio do feijão.
Meu pai chamou o moço do gás.
Botijão novo não adianta. Aqui o problema é outro.
Meu pai ficou olhando a panela fria.
Aí ele respirou fundo e tentou de novo.
Filho, o que o pato falou pra pata?
Vem quá.
Era a pior piada do mundo.
E eu ri. De verdade. Daquela risada que sai pelo nariz.
E a chama acendeu sozinha. Azul, bem alta.
Meu pai riu também. E mostrou um caderninho.
Quarenta piadas. Todas ruins. Treinadas a semana inteira.
Só pra ouvir a minha risada de novo.
Agora o gás lá de casa não acaba nunca.
Ontem o caminhão do gás tocou a musiquinha na frente da Dona Neuza.
A novela dela acabou. E ela não tem com quem conversar.
Eu peguei o caderninho do meu pai.
E bati na porta dela.""".split('\n')
import json,os
# pausas extras (s) antes da linha, para os tempos estimados (antes de existir a narracao)
PAUSA={3:.4,5:.4,7:.5,9:.4,10:.6,12:.4,14:.5,15:.6,17:.9,18:.5,19:.4,20:.5,23:.5,24:.6,25:.7,27:.5}
ALVO=92.0   # duracao estimada da fala (~1:40 com o respiro final)
def provisorio():
    t=.05;o=[]
    for i,f in enumerate(FR):
        t+=PAUSA.get(i,0);ws=[]
        for w in f.split():d=.085+.047*len(w);ws.append([w,t,t+d]);t+=d+(.16 if w[-1] in',:' else .22 if w[-1] in '.!?' else 0)
        o.append(ws);t+=.26
    k=ALVO/o[-1][-1][2]
    return [[[w,round(a*k,3),round(b*k,3)] for w,a,b in f] for f in o]
FAL=json.load(open('tempos.json',encoding='utf-8')) if os.path.exists('tempos.json') and os.path.getsize('tempos.json')>10 else provisorio()
I=lambda i:FAL[i][0][1]
Z=lambda i:FAL[i][-1][2]
PW=lambda i,w:next(a[1] for a in FAL[i] if a[0].lower().strip(',.:!?').startswith(w))
PZ=lambda i,w:next(a[2] for a in FAL[i] if a[0].lower().strip(',.:!?').startswith(w))
FIM=Z(len(FR)-1)+1.2
