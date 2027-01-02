---
name: movimento-brilhante
description: Estilo "Movimento Brilhante" do canal, gravado dentro do Minecraft com shader - personagem sem boca, cabeça que marca cada palavra, poses que encaixam rápido, símbolos desenhados, câmera nos olhos do Shed com viradas rápidas, texturas com relevo, água clara com espuma em pixels e fundo do mar colorido. Use quando o usuário digitar /movimento-brilhante, pedir "movimento brilhante", "nesse estilo aí" ou um vídeo curto novo do canal.
---

# Movimento Brilhante

Responda em português simples, sem jargão. Tudo é gravado **dentro do Minecraft** (nunca no Blender), na pasta `video-pov-minecraft`.
O motor é `ferramentas/brilhante.py`; o exemplo completo é `ferramentas/episodios/praia.py` (copie dele).

## A receita
**Personagem**
- Sem boca e sem sobrancelha. Só olhos, piscada (riscos), olho fechado de alegria e corado que toma o rosto na vergonha.
- A cabeça marca cada palavra com um toque para baixo, mais forte em MAIÚSCULA, e troca o lado da inclinação. `Brilho` faz isso sozinho a partir das vozes.
- **Braços (o que mais aparece):** abrem PARA OS LADOS (terceiro número da pose), quase nunca apontam para a câmera. Cada braço faz uma coisa (um sobe, o outro desce). A pose troca a cada pedaço da frase, uns 0,7 a 1,5 s, e vai direto de uma para a outra, sem cair no meio. O corpo inteiro inclina junto. `Brilho` faz o peso, o atraso entre os braços e a marcação das palavras.
- Poses prontas: `larga`, `deboche`, `deboche_e`, `emburra`, `vergonha`, `caidos`, `cabeca`, `socorro`, `dedo`, `pede`, `festa`, `nina`.
- Uma emoção por frase, com um símbolo: `veia` (raiva), `excl` (susto), `gota` (vergonha), `cora` (carinho). Use `icone(ep, quem, qual, de, até)`.
- Monstros ficam com a cara original do jogo.
- Roupa lisa: passe a skin por `lisa(...)`, para a segunda camada não virar faixa empilhada no braço.

**Câmera**
- Olhos do Shed, uma tomada só. Se mudar de lugar, esconda o corte (bolhas, fumaça, respingo).
- Personagem a 1,7–2,1 m, tomando uns 60% da altura; lente entre 56 e 76, abrindo até 90 no susto.
- Viradas rápidas (0,2 a 0,4 s) para mostrar o que ele olha, com `vupt` no som.
- Braços e pernas do Shed aparecem na borda, pequenos: `quem_filma(...)`. Braço que aponta: giro de uns -25 graus para dentro.

**Imagem**
- Use as opções de shader em `SHADER` (relevo, cor viva, água clara). Não modifique nem redistribua o pacote do shader: a licença não deixa.
- Beira da água: `espuma(...)` faz a linha branca em pixels que vai e volta. Fundo raso: degrau de granito com água.
- Fundo do mar: caixa cheia de água longe da praia, bioma `warm_ocean`, recifes, algas, `bichos(...)` com peixes, golfinho e tartaruga do jogo.
- `tons(...)` acerta a cor por trecho (no fundo do mar, mais claro e azul-água).
- Gente de fundo com as skins do filme (`cenas/elementos/skins`), sempre fazendo algo; na praia, `praiana(...)` veste todos (menino de bermuda florida e camiseta, menina de maiô de surfista com manga e shortinho, sempre comportado) e `guarda_sol(...)` finca o guarda-sol com toalha.
- Cenário cheio: três planos de profundidade, gente ou bicho se mexendo ao longe, nada plano.

**Texto**
- Título com a letra do Minecraft nos 3 primeiros segundos: linha 1 branca, linha 2 amarela com uma palavra em rosa (`*ELA NÃO SABE NADAR`).
- Legenda dela: palavra por palavra, contorno rosa. Legenda do Shed: a frase, em minúscula, contorno vermelho, mais alta. `legendas(ep)` faz as duas.

**História**
- Começa no meio do problema, cada cena muda o lugar ou traz algo absurdo, e termina com um momento fofo e uma pergunta.
- Shed e Mel são amigos; ela gosta dele em segredo. Shed e Juca são só amigos. Nada estranho nem sensual.

## Passo a passo
1. Escreva o roteiro e mostre ao usuário (a não ser que ele já tenha pedido para gravar direto).
2. Gere as vozes (ElevenLabs, `eleven_v4`, 1 geração) e baixe com `ferramentas/baixar_voz.py`.
3. Monte `ferramentas/episodios/<nome>.py`, rode e passe em `ferramentas/conferir_cena.py`.
4. Grave quadros soltos de cada momento e olhe um por um antes de gravar tudo: `SHADER=1 ferramentas/filmar.sh <pasta> 5,40,100`.
5. Grave inteiro, passe `ferramentas/blender/acabamento.py <pasta> bruto "linha 1" "*PALAVRA RESTO"` e `ferramentas/finalizar.py <pasta> <saida.mp4>`.
6. Olhe o vídeo inteiro em folhas de quadros, conserte, faça capa e descrição, salve no repositório e entregue.

## Erros que já aconteceram (não repetir)
Antes de gravar tudo, confira esta lista nos quadros soltos:
- **Lugar errado:** o cenário é exatamente o que o usuário pediu. Praia é praia (mar aberto até o horizonte, areia, coqueiro, ilha, barco), não uma vila com água na frente. Na dúvida, pergunte antes de construir.
- **Gente flutuando:** todo pé encosta no chão, a toalha fica inteira na areia e quem nada fica com água no peito. Se mudar o desenho da areia, reposicione todo mundo. Areia sem apoio cai no vazio: chame `m.chao_firme(...)` por último.
- **Areia alagada:** coral, leque e pepino-do-mar fora d'água precisam de `[waterlogged=false]`, senão vazam e cobrem a praia.
- **Roupa em camadas:** passe toda skin por `lisa(...)` ou `praiana(...)` e deixe o relevo do shader só no cenário.
- **Rosto:** personagem sem boca, sem mancha na bochecha nem embaixo da boca.
- **Monstro com cara mexida:** nunca; só balança a cabeça ao falar.
- **Objeto fora do lugar:** capacete, símbolo e coisa na mão acompanham a cabeça e a mão em todos os quadros, sem o cabelo cortar o símbolo.
- **Braço atravessando:** nem o próprio corpo, nem outra pessoa.
- **Braço do Shed enchendo a tela:** pequeno, na borda.
- **Só Minecraft** neste estilo. Vídeo no Blender é a skill `modo-colorido`.
- **Disco cheio:** veja o espaço antes; cada minuto ocupa uns 8 GB até virar vídeo.
- Mudou qualquer coisa depois do teste? Grave quadros soltos de novo antes da gravação completa.
- **Símbolo ou título cortado.** O símbolo de brava fica ao lado da cabeça (`.38, 1.84, .26`), abaixo do título; conferir inteiro na tela nos 3 primeiros segundos. Linha de cima do título curta.
- **Fundo do mar estourado.** A montagem ainda clareia por cima; usar o tom `.9, 1.35, 1.12, [1.5, .98, .92]` e olhar a cor no vídeo pronto, não só nos quadros de teste.
- **Braço duro ou virado para a câmera:** vira um blocão branco na frente do corpo, com os dois fazendo a mesma coisa. Use as poses acima e compare com o vídeo de referência em quadros seguidos (10 por segundo).
- **Rei Cinza (`rei.png`), o vilão do filme: PROIBIDO.** O usuário não quer mais essa skin em vídeo nenhum, nem de fundo.
- **Série da escola: nenhum mob do Minecraft** (zumbi, creeper, villager...), nem de fundo. Só gente, com as skins do usuário.
- **Olho da vilã:** nada de buraco preto. Olho aberto com brilho; quando ela 'desliga', a íris só fica vermelho-escura (`olho_aberto` e `luna_extras` em `escola.py`).
- **Uniforme:** nunca cortar cabelo comprido, de menina ou de menino. Conferir com `ferramentas/comparar_uniforme.py`.
- **Interior:** parede lisa (concreto branco), claridade geral invisível e tom mais claro; pedra com relevo fica escura e feia.

## Ritmo CALMO (padrão novo, pedido do usuário depois da escola 1)
Referência analisada: vídeo de 2 min num corredor de escola, com duas garotas e o Shed. Medido contra a escola 1: metade do movimento na tela, 37% do tempo quase parado (nosso: 10%) e nenhum corte (nosso: 80 trancos fortes, meta: menos de 15).
- `Brilho.calma = 1` no começo do episódio.
- **Uma tomada só, num lugar só.** A câmera são os olhos do Shed, na altura dele, e quase não sai do lugar; só vira quando alguém chama ou algo acontece. Trocar de cena só se a história exigir.
- **Pose parada enquanto fala:** encaixa em meio segundo e fica 3 a 6 s. Só a cabeça inclina de leve. Repetir a mesma pose na mesma fala é bom.
- **Um movimento de cada vez:** quando uma age, a outra fica quieta olhando.
- **Um objeto de disputa** (ovo, caderno, bicho) guia a cena: passa de mão em mão, as duas seguram ao mesmo tempo.
- Lente aberta (75 a 85), personagem de corpo inteiro no centro, corredor com linhas até o fundo e gente pequena lá longe.
- Símbolo na cabeça só 3 ou 4 vezes no vídeo. Braço do Shed só quando entrega ou pega algo.
- Humor pela conversa: frases curtas, uma emendando na outra, repetindo a palavra da piada.

## Braço: NUNCA dobrar (pedido do usuário em 31/12)
- Cotovelo e joelho dobrando foram testados e VETADOS: "parece coisa de creepypasta, não faz mais". Braço e perna sempre retos, bloco inteiro. Nunca usar `dobra` nem `joelho` na cena.
- Do vídeo de referência fica só o ritmo: `Brilho.calma = 1; Brilho.mola = (13., 1.0); Brilho.quieto = 1`. UM braço faz o gesto, o outro solto e aberto; chega em menos de meio segundo e fica PARADO até a frase acabar. Só a cabeça marca as palavras.
- Poses retas: `ponta_d`, `ponta_e`, `solto_2`, `oferta_d`, `maozinhas`, `no_peito`, `abertos`, `festa_2`, `cintura_2`, `carrega`, `le_2`, `abraco_2`, `cabeca_2`. Objeto na mão: `mao_de(quadro, lado)`.
- Trilha: `trilha.py` (instrumentos gravados, partitura própria ou domínio público); grava `musica.wav` e o `finalizar.py` mistura sozinho.
- Luz de tocha e lanterna deixa roupa branca laranja: XLIGHT_R .72, XLIGHT_B 1.42 e tons [.82, .99, 1.30].

## Cabeça e corpo ao falar (medido no vídeo de referência, pedido do usuário)
- `Brilho.firme = 1` (padrão). NUNCA balançar cabeça ou corpo de um lado para o outro a cada palavra: ele reclamou que "tomba pro lado, tomba pro outro" e parece tremedeira.
- Falando: um "sim" pequeno e contínuo com a cabeça (2 graus, 2,7 por segundo). Calada: cabeça parada. Inclinar para o lado só devagar e ficar. Corpo sempre parado, só respira.

## São DUAS séries: não misturar (o usuário já corrigiu isto)
- **Aventuras da turma** (pipa, praia, guarda-chuva...): a Mel chama ele quase sempre de **bobão** (apelido carinhoso) e de vez em quando de **Shed**, mais quando é sério ou susto. Nunca "novato". Aqui a **Mel e o Juca são irmãos** e o Shed é amigo dos dois.
- **Série da escola** ("Ela mudou de escola"): a Mel chama ele de **novato**. Uniforme, Luna e sumiço do Juca só existem aqui. Nesta a Mel e o Juca **não** são irmãos.
- Antes de gerar voz, conferir em qual série o roteiro está e reler as falas procurando nome, apelido ou fato da outra.

## Personagem não teleporta e o braço do Shed sempre aparece (o usuário reclamou dos dois)
- Dentro da mesma tomada, ninguém muda de lugar "escondido" quando a câmera vira: fica na frente num segundo e atrás no outro, e dá para perceber. Cada um anda o caminho inteiro, em velocidade de gente (até uns 3 blocos por segundo; correndo, uns 6). Só pode pular de lugar dentro de um corte de verdade (clarão, apagão).
- Em `laboratorio.py`, `rota(...)` + `vira(...)` fazem isso: caminho por chaves e o corpo olhando para onde anda. Conferir a maior velocidade por quadro antes de gravar.
- Os braços de quem filma aparecem ao longo do vídeo todo (andar, apontar, tocar, susto, tchau), nunca só numa cena: `maos(t, d)` e `meu_braco(d)`.

## MOVIMENTO VIVO (aprovado pelo usuário: "agora ficou melhor")
A 1ª versão foi reprovada ("tremendo demais", "estranho"). Medido a 15 quadros por segundo contra os vídeos de referência. Use `vivo(ep, nome, visual)` e `ator.atua = [(de, até, pose ou clima, segundos por pose)]`; exemplos: `teste_laboratorio.py` e `laboratorio.py`.
- **Nada de tremedeira:** o corpo não pula a cada palavra, passo ou troca de pose; perna não vibra ao virar; câmera quase não treme. Conferir medindo a segunda diferença entre quadros.
- **Braço vem PARA A FRENTE do corpo**, compacto. Aberto para o lado vira graveto (só para mostrar alguma coisa). Proibido o "NPC invocado": braços iguais abertos e pernas juntas.
- **Gesto é da fala:** um por pedaço de frase, no começo da palavra, encaixa em 0,2 s e SEGURA; só a cabeça continua viva. Calado, fica quase quieto, ouvindo ou olhando.
- **Perto, de frente e dentro da tela:** 1,9 a 2,5 m da câmera, virado para o Shed. Calcular onde cada um cai na tela e olhar a prévia.
- Câmera vira rápido para quem faz a graça e volta. Braços do Shed nos cantos, quase quietos.
- Ninguém teleporta; braço e perna retos.
- Prévia rápida antes do Minecraft: `colorido.py <cena> 0,9,18... 270 480 1 pv` em 4 processos. A gravação final é SEMPRE com shader (avisar que a prévia é rascunho, senão o usuário acha que o shader foi tirado).
- Mostrar 10 segundos ao usuário antes de gravar um vídeo inteiro com movimento novo.

## Sem "escadinha" (descida rápida de cabeça ou corpo)
- O usuário percebe na hora quando a personagem "desce e sobe rapidinho". `Vivo.pulso` é 0 e `Vivo.depois` suaviza a cabeça e o corpo no fim (`macio = 7` quadros).
- Olhada para baixo em `olha` dura no mínimo 1,5 s, contando ida e volta. Nunca 0,3 s.
- Antes de gravar inteiro: `python3 ferramentas/mergulho.py <cena>`. Mel, Juca e câmera parada têm que sair com a lista vazia.
## Mesma cena no Blender e no Minecraft
- Um episódio só: `JOGO=1 HORA=12200` gera a versão do Minecraft (`ferramentas/jogo.py` copia o mundo bloco por bloco). Exemplo: `episodios/bruxa.py`.
- Pôr do sol (12200) dá céu lilás, mas deixa pele e roxo alaranjados: corrigir em `camadas['cor']` com `colorchannelmixer=rr=.93:gg=1.05:bb=1.22` e gama 1.10.
- Asa de ave no lugar do braço do Shed: `meus_bracos(..., asas=lambda t: ...)`.
## Gravador: erro 132 e luz de frente
- "non-zero exit value 132" = cache de shader de outro processador. `filmar.sh` já separa o cache por máquina; a primeira abertura depois da troca demora mais.
- Jogo em segundo plano só com `run_in_background`: com `&` solto ele morre quando o comando acaba.
- Terceira pessoa olhando para +z: `SUN_ANGLE=40` e hora 8200 põem sol no rosto. Árvore ao lado faz sombra na cara: deixar 14 blocos livres.
