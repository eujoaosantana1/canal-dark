# Na minha cidade #04 - "Saudade vira passarinho" (narrador: Theo, 8 anos)
# Uma linha = um trecho de legenda/cena. As falas entre aspas viram balao na cena.
FR="""Na minha cidade, toda saudade vira um passarinho na sua janela.
O Tonhão da academia tem um sabiá.
Saudade da ex.
Ele jura que é do frango da mãe.
A Dona Neuza tem três. Um pra cada novela que acabou.
Quando alguém viaja, a rua inteira fica piando.
Eu sou o Theo. A minha janela? Vazia.
Eu tenho celular, internet, joguinho.
Não dá tempo de sentir falta de nada.
Mas a janela da minha vó... é lotada.
Todo dia, mais um.
Tem passarinho no varal, na antena, no vaso de arruda.
A minha mãe diz que é saudade do vô. Eu também achava.
A vó faz bolo de fubá toda quarta. Liga todo domingo.
Vem me ver, Theo.
Semana que vem, vó.
Fazia um ano que era semana que vem.
No domingo, ela ligou.
Eu tava numa partida. Não atendi.
Na segunda, eu passei na frente da casa dela.
A janela tava tão cheia que o telhado entortava.
E aí eu vi: os passarinhos não eram do vô.
Todos tinham boné azul. Igual ao meu.
Um ano de passarinho. Um por dia. Todos eu.
Eu bati na porta.
Ela abriu com a mão suja de fubá.
Eu abracei ela. E ouvi o barulho.
Lá fora, a janela inteira levantou voo de uma vez.
Ficou só um. Pequenininho.
Esse é do vô. Esse pode ficar.
Só que ontem, no meu quarto, eu acordei com um piado.
Na minha janela.
Um passarinho de óculos e avental.
Sujo de fubá.""".split('\n')
import json,os
# pausas extras (s) antes da linha, para os tempos estimados (antes de existir a narracao)
PAUSA={6:.3,9:.4,14:.2,16:.3,17:.4,19:.5,21:.4,22:.6,24:.4,26:.3,27:.3,28:.5,30:.8,33:.3}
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
