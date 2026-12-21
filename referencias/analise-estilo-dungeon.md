# Análise do vídeo de referência: estilo "dungeon RPG" em bonecos recortados

Vídeo estudado: download do Instagram, 2:44, vertical (434×770, 30 fps; o arquivo vem rotacionado). Analisei
1 quadro por segundo do vídeo inteiro (165 quadros) e, em 4 trechos, todos os quadros (30 por segundo), para ver
como o movimento é feito.

O @ e a marca d'água do criador aparecem em placas, bandeiras, cartas e no fim do vídeo. **Isso não faz parte do
estilo**: nossos vídeos saem sem @, sem marca d'água e sem cartela final.

---

## 1. Formato e ritmo

| Item | O que o vídeo faz |
|---|---|
| Formato | 9:16 vertical (a gente renderiza em 1080×1920) |
| Duração | ~2:45, episódio de série ("PARTE 76") |
| Corte | **troca de plano a cada 1 a 2 segundos**. Quase todo segundo é um enquadramento novo |
| Narração | contínua, sem pausas (não há silêncio maior que 0,25 s no áudio), ~3 palavras por segundo |
| Áudio | narração por cima de uma trilha baixa, volume médio −17 dB |
| Gancho | começa no meio da ação, sem apresentação |
| Fim | pergunta em aberto + gancho para a próxima parte |

## 2. Legenda (a parte mais fácil de errar)

- **2 a 4 palavras por vez**, sempre em CAIXA ALTA.
- Fonte sem serifa condensada e bem grossa (o mais parecido: **Roboto Condensed 800**).
- Branca, com contorno e sombra preta forte embaixo.
- **Uma palavra-chave por legenda em amarelo-alaranjado** (#F5B731): nomes (GABI, LIA, BRUNO), objetos (PEDRA,
  CASCO), números (SETENTA).
- Fica no **meio da tela** (uns 50–55% da altura), por cima dos personagens. Só sobe para o topo quando o
  personagem ocupa o meio.
- Troca com um fade de 1 a 2 quadros, sem animação chamativa.

## 3. Personagens: o "modelo" dos bonecos

Esse é o padrão que o nosso personagem tem que seguir:

- **Cabeça grande e redonda** (círculo quase perfeito), corpo com ~4,5 a 5 cabeças de altura.
- **Rosto mínimo**: olhinhos pequenos (branco + pupila escura, só aparecem nos closes), sobrancelhas grossas
  (são elas que fazem a expressão), nariz de um traço, boca de um traço.
- **Contorno escuro fino e uniforme** em tudo (quase preto).
- **Cor chapada + uma sombra** de um tom só, mais uma luz de borda colorida vinda do cenário (roxa, laranja, azul).
- **Peças separadas, como recorte**: braços e pernas são tubos com ponta arredondada, articulados no ombro, no
  cotovelo e no quadril. Mãos são o ponto mais detalhado (5 dedos, luvas).
- **Roupa com textura e acessórios**: escamas, cintos, rebites, remendos, emblema no braço. É isso que dá a cara
  de "RPG".
- **Cada personagem tem uma cor-assinatura**: Gabi (ladino, sombras) usa roxo e verde-escama; a Lia (maga), roxo
  e azul; o Téo (arqueiro), verde; o Bruno (cavaleiro), cinza e roxo; o monge, bege.
- **Etiqueta flutuante** sobre a cabeça: pílula escura com "Lv 57" em amarelo + nome em branco.

## 4. Animação

Vi quadro a quadro em 3,0 s, 13,6 s, 55,0 s e 107,5 s:

- **Movimento suave a 30 fps** (não é animado em 2s): o rig de recorte é interpolado, os membros giram nas
  articulações e o corpo se inclina.
- **A câmera nunca para**: em todo plano tem zoom lento ou deslocamento lateral (efeito Ken Burns), mesmo quando o
  personagem está parado.
- **Quadro de impacto**: no golpe, 2 quadros com linhas de velocidade radiais + flash claro, depois faíscas e
  tremida de tela.
- **Partículas o tempo todo**: brasas no cenário de lava, neve/gelo no azul, poeira roxa no de sombra.
- **Poder de sombra**: silhuetas roxo-escuras com borda brilhante e olhos vermelhos. A sombra no chão se
  transforma (abre asas, vira dragão).
- **Desfoque de fundo** nos closes (profundidade de campo).

## 5. Planos que mais se repetem

1. Close de rosto (do peito pra cima), personagem falando, fundo desfocado.
2. Corpo inteiro de costas olhando para algo enorme (escala: herói pequeno, monstro gigante).
3. Detalhe: mão pegando o papel, pé pisando a pedra quente, olho do monstro abrindo.
4. Plano geral do grupo de 6 numa fila.
5. **Telas de jogo**: carta de missão, "Lv 70" com barra, barra de vida com "−2", "Missão completa / R$ 40.000",
   "Dungeon rompida".
6. **Inserto explicativo**: um quadro com moldura sobre fundo azul-petróleo quadriculado, ilustração simples
   (tartaruga com a costela à mostra, copo quente rachando na água gelada) para explicar a ciência do plano.
7. Sombra/silhueta projetada na parede ou no chão.

## 6. Cenários e paletas

| Local | Cores |
|---|---|
| Taverna / quadro de missões | marrom e âmbar, madeira, papel creme |
| Caverna de lava | laranja e carvão, rachaduras brilhando |
| Gelo / dungeon azul | azul e ciano, cristais |
| Sombra / poder | roxo profundo #3a1466 → quase preto, brilho #9D3BFF |
| Inserto explicativo | azul-petróleo escuro com grade |

Cenários são ilustrados em 2D com perspectiva, texturas simples e luz quente/fria forte vinda de um ponto.

## 7. Roteiro (estrutura do episódio)

Gancho no meio da ação → missão (carta/recompensa) → viagem rápida (3–4 planos) → chefe com "Lv" → estratégia
do grupo, um golpe de cada → inserto explicando a física/biologia → golpe final → recompensa → reviravolta →
cliffhanger.

---

## 8. Nosso personagem nesse modelo (versão 1)

Arquivos em `personagem/`:

- `gerar.mjs`: desenha o personagem em SVG, **cada parte num grupo separado** (`calca`, `patas`, `camisa`,
  `bracoE`, `bracoD`, `pescoco`, `orelhaE`, `orelhaD`, `chifres`, `cabeca`, `rosto`, `cabelo`, `sobrancelhas`),
  prontas para virar rig de animação.
- `renderizar.mjs`: gera o PNG do quadro de estilo.
- `saida/quadro.png`: quadro 1080×1920 com fundo de sombra, etiqueta "Lv" e legenda no padrão.

Como o design foi adaptado:

- **Cabeça redonda do modelo**, focinho só sugerido (nariz + boca de traço), tufos de pelo nas bochechas.
- **Cabelo**: mechas separadas em leque, franja com os olhos aparecendo entre as mechas, antena no topo.
- Olhos amarelos com pálpebra pesada (cara de tédio), marcas pretas embaixo dos olhos, boquinha emburrada com
  presinha.
- Orelhas compridas caídas, chifres curvos com anéis.
- Camiseta preta oversized com mangas e barra rasgadas, calça cargo larga com bolsos e rebites, patas.
- Mãos no bolso, aura roxa, estrelas, círculo mágico no chão: tudo do design original.

Próximos passos: versão de costas e de 3/4, close de rosto com expressões (bravo, surpreso, sorrindo de lado),
mãos para fora do bolso, e o primeiro teste animado (respirar + piscar + câmera em zoom lento).

## Achados da 2ª análise (aplicados no motor/)

- **Contorno** não é preto: é a cor de cada peça escurecida (mistura para roxo-escuro ~58%).
- **Sombra**: uma só, suave, deslocada contra a luz; roupas escuras vão para quase-preto (não para lilás).
- **Luz de borda** colorida pelo ambiente (roxo da masmorra, laranja do guardião, vermelho da porta), só de um lado.
- **Boca falando** troca de forma a cada 2–3 quadros; **piscada** = 4 quadros (meio, fechado, fechado, meio).
- **Reação em 3 tempos** nos closes: olhos sobem → cabeça inclina + meio sorriso → câmera aproxima.
- **Câmera**: nunca parada (deriva de câmera na mão), depois de cada corte "chega" deslocada e assenta em ~0,45 s; tremida com decaimento em impacto.
- **Golpe**: meia-lua brilhante (3 camadas: escuro, roxo, núcleo branco) varrendo em ~5 quadros → 2–3 quadros de linhas radiais + clarão → faíscas, lascas com gravidade, barra de vida caindo com número vermelho.
- **Sombra viva**: silhueta roxo-escura com borda brilhante desfocada; asas de morcego abrindo com "estouro"; olhos claros acendendo.
- **Cartas de jogo** entram com "pop" (escala com overshoot) e ficam acima da legenda, nunca embaixo dela.

Motor: `motor/` (canvas 2D). `node render.mjs cenas/teste01.json` gera voz de prévia, quadros, efeitos sonoros e trilha (sons.py) e salva em `videos/`.

## 3ª análise (comparação lado a lado com o teste 01)

O que faltava e foi feito no teste 02:
- **Pedra facetada**: rocha em triângulos grandes, cada um com um tom um pouco diferente conforme a luz, linhas finas escuras, pintinhas e trincas; borda laranja nas arestas viradas pra lava (`pedra.js`).
- **Olho de pedra**: anel de blocos com espessura (face clara, lateral escura), anéis de profundidade, íris laranja com estrias, pupila horizontal arredondada, brilho; pálpebra de pedra que sobe.
- **Passe de luz**: a cena inteira escurece com a cor ambiente e as fontes (lava, vela, janela) abrem poças de luz coloridas; névoa no horizonte. Nos closes, uma luz branca no personagem pra o pelo continuar branco.
- **Elenco**: o ref sempre tem grupos de aventureiros com nível em etiqueta (`figurantes.js`); salão da guilda com quadro de missões e quadro trancado (`guilda.js`).
- **Atuação**: personagem arranca o papel do quadro, pula com o braço erguido; figurantes riem pulando e depois ficam de boca aberta.

Ainda falta: monstro com volume em 3/4 (o ref usa tartaruga/dragão com corpo), planos médios de dois personagens conversando, chão de lava rachado, primeiro plano desfocado (DOF) com objetos.
