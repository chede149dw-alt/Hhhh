---
name: modo-colorido
description: Estilo "Modo Colorido" do canal, gravado no Blender - mundo do Minecraft com luz chapada, céu azul vivo, cerejeiras, mar, nuvens de bloco, câmera nos olhos do Shed com os braços aparecendo. Use quando o usuário digitar /modo-colorido, pedir vídeo "no Blender", "colorido", "igual aos vídeos de referência" ou aventura no céu/paisagem aberta.
---
Responda em português simples. Exemplo completo e comentado: `video-pov-minecraft/ferramentas/episodios/pipa.py`. As regras de personagem e de história são as mesmas da skill `movimento-brilhante` (leia também); só muda quem grava: aqui é o Blender.

## Passo a passo
1. Instalar se faltar: `python3.13 -m pip install -q "bpy==5.2.6" --root-user-action=ignore`.
2. Escrever `ferramentas/episodios/<nome>.py` e rodar com a pasta de saída: gera `cena.json`, `colorido.json`, som, música e legenda.
3. Amostra rápida (um quadro a cada 12, 360x640, 3 processos): `python3 ferramentas/blender/colorido.py <pasta> 0,12,24... 360 640 2 r`. Montar folha e olhar TUDO antes de gravar.
4. Gravar: `colorido.py <pasta> a-b 1080 1920 5 bruto`, em 3 faixas ao mesmo tempo. Faixa `a-b` pula o que já existe, então pode retomar.
5. `ferramentas/blender/acabamento.py <pasta> bruto "linha 1" "*PALAVRA resto"` e `ferramentas/finalizar.py <pasta> <saida.mp4>`.

## O visual (medido nas referências)
- Luz chapada: cada lado do bloco tem um tom fixo, canto escurecido, sombra redonda no pé. Nada de lâmpada.
- Céu perto de #79C1FB clareando até o horizonte; nuvens de bloco; mar em degradê.
- Chão cheio: grama, flores, pétalas. Chão verde liso na frente da câmera parece inacabado.
- Personagem de 1,7 a 2,2 m da câmera, lente entre 78 e 90.
- `colorido.json`: `claro` (1.14 ficou bom), `raio`, `mar`, `nuvem`, `nevoa`, `pele`, `item` (brilho por objeto), `sem_sombra`.

## Shader (ligado no `colorido.json` com `shader: {"onda": 0.3}`; vazio = desligado)
- Sol de verdade com sombra projetada, folha que deixa passar luz, água que reflete e ondula. Ajustes: `sol` (direção), `forca`, `cor_sol`, `sombra`, `pele`, `onda`.
- O sol fica atrás de quem filma e de lado, para iluminar o rosto. Nada de árvore entre o sol e a cena do começo.
- `ep.camadas` com `brilho=.30` dá o brilho suave no fim.
- Só o sol pode ser lâmpada e não existe luz rebatida: é isso que evita granulado.

## Cenário caprichado (o usuário pediu mundo bem detalhado)
Peças prontas em `cenario.py`: `casa_bonita`, `portal`, `balao`, `ilha_voadora`, `farol`, `barco`, `moinho`, `barraca`, `horta`. Encher perto (canteiros, lampiões, piquenique), no meio (vila, riacho) e longe (céu e mar).

## Erros que já aconteceram
- Objeto importante (pipa) grande e perto demais: só metade aparece. Ele tem que caber INTEIRO com o rosto dela.
- Linha, corda ou braço não pode cruzar o rosto de ninguém.
- Braço de quem filma nunca tapa o rosto, nem na queda.
- Personagem saindo de um monte: mostrar da cintura para cima.
- Final: o objeto que cai em cima da câmera cai de frente, com a carinha aparecendo, nunca deitado.
- Vários processos não podem gravar o mesmo arquivo de textura (a cor mudava no meio do vídeo); `colorido.py` já usa pasta própria.
- Braços e pernas sempre retos; sem balançar de um lado para o outro ao falar.

## A mesma cena dentro do Minecraft (o usuário adorou: "Ctrl C, Ctrl V")
- `JOGO=1 python3 ferramentas/episodios/pipa.py <pasta>` gera a cena para o jogo: mesma movimentação, mundo copiado bloco por bloco, `"mar": true` (água até o horizonte) e pacote de texturas só da cena (`pacote/`).
- Gravar: `LONGE=12 SHADER=1 ferramentas/filmar.sh <pasta> [quadros]`. Com dois jogos ao mesmo tempo, 58 s levam uns 40 minutos: bem mais rápido que o shader do Blender.
- Ajustes de shader que ficaram bons estão no fim do `pipa.py` (exposição 1.45, sol a 40 graus, névoa 180, nuvem de bloco; a nuvem realista fica granulada).
- Pipa, nuvem, arco-íris e pétalas com brilho próprio; o resto é iluminado pelo sol.
- Pétala do jogo ignora impulso. Explosão = objetos com o desenho da pétala de verdade (nunca quadradinho rosa).
- Cachoeira alta vira coluna até o mar: não usar.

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
