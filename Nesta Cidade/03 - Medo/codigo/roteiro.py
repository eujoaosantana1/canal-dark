# Na minha cidade #03 - "O medo encolhe" (narrador: Davi, 7 anos)
# Uma linha = um trecho de legenda/cena. As falas entre aspas viram balao na cena.
FR="""Na minha cidade, quem tá com medo encolhe.
Do tamanho do medo.
Olha o Tonhão da academia.
Na fila da vacina, ele cabe num copo.
A professora falou: prova surpresa,
e a sala inteira virou formiguinha.
A Dona Neuza encolhe meio palmo quando o celular toca com número estranho.
E filme de terror aqui ninguém termina.
Some todo mundo no sofá.
Eu sou o Davi, tenho sete anos, e eu encolho com tudo.
Cachorro latindo, injeção, aspirador de pó.
Por isso minha irmã me chama de Tampinha.
A Bia tem treze anos e nunca encolheu. Nunca.
Barata, ela pega com a mão.
Trovão, ela nem pisca.
Minha mãe é enfermeira e às vezes dorme no plantão.
Aí quem cuida de mim é a Bia.
Só tem uma coisa que eu nunca entendi.
Toda noite de tempestade, eu acordo com o dedo quentinho.
Como se alguém tivesse segurado ele a noite inteira.
Na apresentação da escola, eu encolhi no palco.
Fiquei do tamanho de um feijão, e todo mundo riu.
Na volta, a Bia falou: Relaxa, Tampinha.
E eu gritei: Fácil pra você! Você não tem medo de nada!
Ela não respondeu.
Entrou no quarto e fechou a porta.
Naquela noite, choveu forte e acabou a luz.
Minha mãe tava no plantão.
Eu acordei no escuro e senti o dedo quentinho.
Acendi a lanterna.
Era a Bia.
Do tamanho de um copo, sentada no meu travesseiro, tremendo inteira.
Segurando o meu dedo com as duas mãos e cantando baixinho pra eu não acordar.
A Bia sempre teve medo.
De escuro, de trovão, de cuidar de mim sozinha.
Na minha frente, ela segurava o medo.
Quando eu dormia, ela encolhia.
E ficava. Toda noite de tempestade.
Coragem não é não encolher.
É ficar, mesmo pequenininho.
Então eu encolhi também, fiquei do tamanho dela
e segurei o dedo dela até a luz voltar.
Boa noite, Tampinha.
No outro dia, o Tonhão voltou no postinho, tamanho normal, peito estufado.
E a enfermeira, a minha mãe, falou: Agora, a segunda dose.""".split('\n')
import json,os
# pausas extras (s) antes da linha, para os tempos estimados (antes de existir a narracao)
PAUSA={20:.3,24:.5,26:.6,29:.5,30:1.0,33:.4,38:.3,42:.3,43:.6}
ALVO=99.0   # duracao estimada da fala (~1:40 com o respiro final)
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
