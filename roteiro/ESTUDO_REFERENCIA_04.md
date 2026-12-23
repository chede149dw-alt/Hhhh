# Estudo da referência 4 (fantasia épica, feras, olhos roxos)

Vídeo vertical de 2:29, 30 fps, volume -14,4 LUFS. Eu analisei a técnica quadro a quadro, a cada 0,5 s, e não a história: o roteiro novo é original.

## O que essa animação faz melhor que os nossos 3 filmes

### 1. Ritmo
- **Cortes:** muito rápidos, com mediana de cerca de 1 s por plano. Vários planos duram só 0,5 s (um por palavra forte), e os planos longos são raros.
- **Narração:** em primeira pessoa, contínua do começo ao fim, rápida, sem pausas (não tem silêncio nenhum no áudio). A trilha fica por baixo o tempo todo.
- **Humor:** piadas curtas e exageradas entre os momentos épicos, e a imagem mostra a piada na hora (por exemplo, trocar a perna por uma galinha).

### 2. Legenda palavra por palavra (o maior upgrade)
- Uma palavra por vez, sincronizada com a fala, em MAIÚSCULAS, negrito itálico.
- Cor amarelo-clara com contorno escuro fino e sombra leve.
- Fica no centro, a cerca de 75% da altura, pequena (por volta de 7% da largura).
- Já temos os tempos de cada palavra que a ElevenLabs devolve (palavras.json), então dá para fazer exato.

### 3. Câmera
- Lente grande-angular (quase olho de peixe), muito contra-plongée em criatura gigante, câmera sempre andando, chicotes (whip pan) entre planos e ângulos inclinados.
- "Snap zoom" no rosto para as reações: close de 0,5 s com olhos arregalados.
- Motion blur forte nos movimentos rápidos.

### 4. Luz e cor
- Pôr do sol dourado-rosado com contraluz forte nos personagens e bloom alto.
- À noite: lua vermelha gigante. Na magia: mundo roxo escuro com olhos brilhando.
- Sempre há partículas no ar: brasas, faíscas, neve, poeira dourada.

### 5. Efeitos visuais
- Círculos de runas dourados no chão, brilhando e girando.
- Auras com raios (chifres de raio na cabeça do herói).
- Olhos gigantes, túneis/portais e buracos negros.
- Ondas de choque, explosões com destroços e mar se abrindo.
- Transição por objeto passando na frente da câmera.

### 6. Personagens e feras
- Os bonecos são do mesmo estilo dos nossos, mas:
  - o cabelo é mais volumoso, com mechas grandes "low-poly";
  - as roupas têm detalhes 3D (gola de pelo, cinto, alça, bota com pelo);
  - os rostos têm olhos de pontinho, bochecha rosada e boca grande nas reações.
- As feras são bem detalhadas: dragão com milhares de escamas, tigre, urso, cobra gigante, lobo e rato com pelo.
- O monstro final é esqueleto + carne em lava, com sorriso enorme.

### 7. Estrutura
Herói rejeitado ou fraco, depois zoeira da vila, depois ataque do monstro, depois virada de poder exagerada, depois todos se curvam, depois gancho final (alguém abre os olhos). Nós acrescentamos a pergunta e "Segue e comenta".

## Plano de upgrade no nosso motor (para o filme 4)
1. **Legenda:** componente de legenda palavra por palavra, sincronizado com palavras.json.
2. **Decupagem:** cerca de 130 a 150 planos (hoje fazemos cerca de 60), com câmera sempre em movimento e snap zooms nas reações.
3. **Lente:** grande-angular (fov 70–90) e distorção de barril no pós-processo para o look de olho de peixe.
4. **Luz:** contraluz (rim light) forte, bloom maior e partículas no ar em todo plano externo.
5. **Feras novas:** escamas e pelos instanciados (milhares de placas e cartões) e olhos com brilho próprio.
6. **Biblioteca de efeitos:** runas no chão, aura de raios, olho gigante, túnel/portal, onda de choque, explosão com destroços e transição por objeto.
7. **Bonecos:** cabelo mais volumoso, roupa com camadas (gola de pelo, cinto, botas) e expressões exageradas nos closes.
8. **Som:** narração contínua e rápida, trilha épica por baixo o tempo todo e "whooshes" em cada corte rápido.
