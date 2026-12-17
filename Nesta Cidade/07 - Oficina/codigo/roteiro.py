# Na minha cidade #07 - "A oficina do Seu Zé conserta tudo, menos o que foi quebrado de propósito" (narradora: Gabi, 10 anos, voz Leda)
# Uma linha = um trecho de legenda/cena. As falas entre aspas viram balao na cena.
FR="""Na minha cidade, a oficina do Seu Zé conserta tudo. Menos o que foi quebrado de propósito.
O Tonhão levou uma balança que caiu sozinha.
O Seu Zé devolveu do mesmo jeito. Sem conserto.
Eu sou a Gabi, da Vila Sossego.
E a Duda é a minha melhor amiga desde o prezinho.
A gente fazia tudo junto. Até apostar corrida de bicicleta.
Aí chegou uma menina nova na escola. A Sofia.
E a Duda começou a pedalar com ela.
Um dia, a bicicleta da Duda apareceu com a corrente arrebentada.
Ela chorou o caminho inteiro até a oficina.
O Seu Zé olhou a corrente bem de perto.
Essa eu não conserto.
Por quê?
Porque alguém quebrou de propósito.
A Duda olhou pra mim. E eu olhei pro chão.
Fui eu. Na noite anterior, com o alicate do meu pai.
Eu achei que, sem bicicleta, ela ia voltar a andar comigo.
Naquela noite, eu não dormi.
No dia seguinte, eu voltei na oficina. Sozinha.
Seu Zé, fui eu que quebrei.
Então quem quebrou, conserta.
Ele me deu a ferramenta e ficou só olhando.
Eu não sabia nem por onde começar.
Aí a Duda chegou. Sentou do meu lado. E segurou a corrente.
Ela já sabia. Sempre soube.
A gente consertou junto. Levou a tarde inteira.
E a corrente ficou melhor do que antes.
No sábado, a gente apostou corrida. Nós três.
Hoje o Tonhão voltou na oficina com a balança.
Seu Zé, essa caiu sozinha mesmo.
Essa eu conserto. Mas ela vai continuar falando a verdade.""".split('\n')
import json,os
# pausas extras (s) antes da linha, para os tempos estimados (antes de existir a narracao)
PAUSA={3:.4,6:.4,8:.5,10:.5,11:.4,13:.6,14:.6,15:.7,17:.6,18:.5,19:.4,21:.4,23:.6,24:.5,25:.5,27:.5,28:.7,30:.4}
ALVO=96.0   # duracao estimada da fala (~1:40 com o respiro final)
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
