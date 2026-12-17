# Na minha cidade #05 - "A padaria do Seu Jorge vende o dia de ontem" (narradora: Maju, 9 anos, voz Leda)
# Uma linha = um trecho de legenda/cena. As falas entre aspas viram balao na cena.
FR="""Na minha cidade, a padaria do Seu Jorge vende o dia de ontem.
Pela metade do preço. Igual pão.
O Tonhão compra ontem todo dia. Ele gosta de treinar perna duas vezes.
A Dona Neuza compra o capítulo de ontem da novela.
Ela já sabe o final. E chora igual.
Eu sou a Maju, da Vila Sossego.
E eu tava juntando moeda pra comprar o meu aniversário.
Teve bolo de brigadeiro, pula-pula, a minha vó dançando.
Só faltou o meu pai.
Ele é vigia. Trabalha de noite.
Desculpa, filha. Plantão.
Eu nem respondi.
Juntei moeda a semana inteira.
Sobra do lanche, troco do pão, moeda achada no sofá.
Na sexta, eu fui na padaria.
Seu Jorge, um sábado, por favor. O do meu aniversário.
Esse esgotou.
Esgotou? O dia era meu!
Tem um freguês que compra ele toda manhã.
Chega de uniforme, cheirando a café.
Aí eu vi, esquecido no balcão, o crachá do meu pai.
Ele comprava o meu aniversário todo dia.
Pra ver a festa que ele perdeu.
Naquela noite, eu esperei ele chegar do plantão.
Pai, não precisa mais comprar.
E eu cantei parabéns de novo. Só pra ele.
Com bolo de ontem.
Hoje eu voltei na padaria.
Seu Jorge, tem amanhã?
Amanhã eu só vendo fiado.""".split('\n')
import json,os
# pausas extras (s) antes da linha, para os tempos estimados (antes de existir a narracao)
PAUSA={5:.4,10:.3,11:.4,14:.5,16:.5,17:.4,18:.6,20:.7,23:.6,26:.4,27:.7,29:.5}
ALVO=94.0   # duracao estimada da fala (~1:40 com o respiro final)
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
