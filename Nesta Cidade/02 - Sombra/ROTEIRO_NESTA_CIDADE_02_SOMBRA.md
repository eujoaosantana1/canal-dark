# Nesta Cidade #02 — A sombra que não tem vergonha

Perfil próprio, sem nenhuma ligação com o Repartição do Universo · 9:16 · alvo de ~1:40 · narradora: Lia, 9 anos, primeira pessoa · 3,3 a 3,6 palavras por segundo · animação 100% em código (sem gerar imagens), 60 fps

**Ideia central:** a sombra faz o que a pessoa tem vergonha de fazer. A história começa rindo disso e termina descobrindo que, para o pai da Lia, a vergonha era dar um abraço.

## Roteiro

**[1. REGRA]**
Nessa quebrada, a sua sombra faz tudo o que você tem vergonha de fazer.

**[2. LIA]**
Eu sou a Lia. A mais quieta da sala. A minha sombra… não.
Na fila, ela samba. Na prova, ela dá estrelinha.
Na apresentação da escola, eu travei. Ela cantou, agradeceu e jogou beijo.

**[3. MUNDO]**
Aqui é assim com todo mundo.
O Tonhão da academia levanta cem quilos. A sombra dele chora vendo novela.
A Dona Neuza jura que tá de dieta. A sombra dela não sai da geladeira.
Na fila do postinho, todo mundo sério. Na parede, baile.
Por isso a hora mais calma do bairro é meio-dia. Ninguém tem sombra.

**[4. MISTÉRIO]**
Só tem um lugar onde a minha sombra fica quietinha: o portão da escola.
Todo dia, quando meu pai me deixa lá, ela para. E eu nunca entendi por quê.

**[5. PAI]**
Meu pai carrega geladeira nas costas e fala três palavras por dia.
"Comeu?" "Bora." "Juízo."
Abraço, ele nunca me deu.
E a sombra dele nunca fez nada. Todo mundo dizia: esse aí não tem vergonha de nada.
Eu achava outra coisa. Achava que ele não sentia nada.

**[6. CONFLITO]**
Na sexta, a professora pediu pra desenhar um abraço da família.
Eu entreguei a folha em branco.
Na segunda, no portão, ele falou: "Juízo." E eu entrei sem dar tchau.

**[7. VIRADA]**
Mas eu esqueci a lancheira. E voltei.
Meu pai ainda tava lá, de braço cruzado, olhando pro chão.
E no muro, a minha sombra. Eu tinha entrado. Ela não.
Ela tava parada porque a sombra do meu pai tava abraçando ela.
Bem forte. Igual todo dia.

**[8. PAYOFF]**
Eu corri e fiz o que a minha sombra já sabia fazer.
Ele ficou duro que nem poste. Aí a mão dele chegou. Devagar.
Desde esse dia, naquele portão, as nossas sombras fazem igualzinho à gente.
Ali não sobrou vergonha nenhuma.

**[9. BOTÃO]**
Só que ontem eu olhei pra trás de novo.
Meu pai, sério, de braço cruzado.
E a sombra dele… rebolando.

## Plantas e payoffs
| Plantado | Volta em |
| --- | --- |
| Sombra da Lia fica parada só no portão | Estava sendo abraçada |
| Sombra do pai "nunca fez nada" | Fazia, mas só quando a Lia virava as costas |
| Folha em branco | Abraço no portão (a folha desenhada pode aparecer na parede no fim) |
| Braço cruzado na virada | Braço cruzado no botão, com a sombra rebolando |

## Retenção
- **0 s:** a sombra já está dançando no primeiro quadro, com legenda na tela.
- **~5 s:** quebra de som e de movimento. A Lia olha, a sombra congela e a imita.
- **8 s:** a sombra volta mais solta. Primeira risada.
- **~35 s:** abre o mistério do portão, que só fecha na virada (~1:15).
- **Final:** o botão cômico emenda na abertura, então o vídeo funciona em loop.
- **Pergunta fixada:** "O que a SUA sombra estaria fazendo agora?"

## Títulos para testar
- A: Nessa quebrada, sua sombra entrega sua vergonha
- B: Minha sombra só para num lugar
- C: Meu pai nunca me abraçou. A sombra dele, sim.

O C entrega a virada. Usar só se A e B não renderem.

## Produção
- **Cenários (4):** muro da rua (pronto), sala de aula, postinho, portão da escola.
- **Personagens:** Lia (pronta), pai, Tonhão, Dona Neuza, figurantes da fila. Todos usam o mesmo esqueleto da Lia, com corpo e roupa trocados.
- **Narração:** AI Studio, voz de criança, gerada antes de animar o resto, porque os tempos das cenas saem dela.

## Status (15/12/2026)
- Roteiro v1 escrito, aguardando aprovação.
- Teste de animação v1 pronto: `sombra_teste_v1_60fps.mp4` (12 s, blocos 1 e 2, música e efeitos próprios, **sem narração**).
- Técnica: Python + cairo; personagem com articulações, molas físicas nos movimentos e tranças com simulação. Código em `codigo_sombra.zip` (`python render.py 0 720 saida.mp4`).
- Pasta: `Downloads\Canal Dark\Nesta Cidade\02 - Sombra`
