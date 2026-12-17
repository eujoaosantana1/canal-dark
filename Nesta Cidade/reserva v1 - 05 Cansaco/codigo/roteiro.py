# Na minha cidade #05 - "Quem está cansado fica transparente" (narradora: Maju, 9 anos)
# Uma linha = um trecho de legenda/cena. As falas entre aspas viram balao na cena.
FR="""Na minha cidade, quem está cansado fica transparente.
O Tonhão, depois do treino de perna, sai da academia sem perna nenhuma.
A Dona Neuza viu novela até as três da manhã.
No outro dia, na fila do pão, era só um par de óculos.
Eu sou a Maju. Eu nunca fico transparente.
Eu durmo dez horas.
A minha mãe acorda às cinco.
Faz café, faz marmita, trabalha o dia inteiro.
De noite, lava a louça e ainda olha o meu dever.
E toda semana dava pra ver um pouco mais da parede atrás dela.
Teve dia que eu só achei ela pela xícara de café, flutuando.
Maju, me ajuda aqui?
Já vou, mãe.
Eu nunca ia.
Na foto da escola, ela saiu só de vestido e sorriso.
Na sexta foi a minha apresentação.
Eu procurei ela na plateia. Nada.
Só uma cadeira com uma bolsa em cima.
Eu fiquei com raiva. Ela tinha prometido.
Aí eu ouvi alguém batendo palma.
Vindo da cadeira vazia.
Ela tava lá. Ela sempre tava lá.
Eu é que não enxergava mais.
Naquela noite, eu lavei a louça. Fiz o meu lanche.
Dobrei a roupa, toda torta.
E a minha mãe foi voltando.
Primeiro a mão. Depois o sorriso.
Hoje eu acordei com a ponta dos dedos meio transparente.
Tudo bem. Esse cansaço é meu.
Só que aí o meu pai chegou do trabalho.
Só o crachá, flutuando.""".split('\n')
import json,os
# pausas extras (s) antes da linha, para os tempos estimados (antes de existir a narracao)
PAUSA={4:.3,9:.3,13:.4,15:.4,17:.5,18:.4,19:.6,20:.5,22:.6,24:.3,26:.5,28:.6}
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
