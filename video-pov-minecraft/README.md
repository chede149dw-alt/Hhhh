# Vídeos POV de Minecraft

Vídeo vertical filmado dentro do jogo de verdade (1.21.1), quadro a quadro, sem mexer no mod Grito de Poder.

1. `ferramentas/animar.py <pasta>`: das vozes saem os tempos, a pose de cada quadro (`cena.json`) e o som (`som.wav`).
2. `ferramentas/filmar.sh <pasta> [quadros]`: abre o jogo e salva os quadros. Com `15,60,95` grava só esses, para conferir rápido.
3. `ferramentas/finalizar.py <pasta> <saida.mp4> "linha 1" "linha 2"`: título fixo + som + mp4.

- `gravador/`: mod só de filmagem. Troca o relógio do jogo pelo do vídeo (cada quadro = 1/30 s), então o desenho lento não trava o filme.
- Antes da primeira gravação, rode `gradle remapJar` em `mod-grito-de-poder`: o Kamehameha da cena é o do mod.
- `ferramentas/capa.py`: capa a partir de um quadro. Os vídeos prontos ficam em `entregas/`.
- `cenas/aluguel/vozes`: falas do ElevenLabs (zumbi: voz "Sergio Funny"; jogador: "Wesley Bessa"; modelo eleven_v4).
- Os sons do jogo vêm da instalação baixada pelo Gradle; não ficam no repositório.

## Cena da pizzaria

`ferramentas/pizzaria.py <pasta>` faz o papel do `animar.py` nesta cena; `ferramentas/bonecos.py` pinta e monta os personagens
(Nando, Fornalha, capivara, tucano, tatu e o boneco com a skin de quem filma, `cenas/pizzaria/skin.png`). Todos são originais.

## Shaders e cena da Lua

- `ferramentas/baixar_shaders.sh` baixa Iris, Sodium e o pacote Complementary Reimagined (a licença permite usar em vídeo). Depois, `SHADER=1 ferramentas/filmar.sh ...`. Sai perto de 1 quadro por segundo.
- `ferramentas/lua.py <pasta>`: cena da Lua. Dona Lua, Seu Sol e Seu Zé estão em `bonecos.py`.
- `ferramentas/diamante.py <pasta> [a|b]`: dois amigos e um diamante. `a`: a galinha leva sem ninguém ver; `b`: ela engole na cara dos dois e a mochila entrega o Juca. O diamante e a galinha são os originais do jogo (a textura da galinha é lida do cliente instalado, não fica no repositório).
- `ferramentas/poderes.py <pasta>`: "Salvar ou consertar?". Meteoro, auras, raios, montanha flutuando, sol quadrado que vira redondo e galinha-bola. `bonecos.energia` faz tudo o que brilha; trilha e efeitos saem do mesmo arquivo.
- `ferramentas/caverna.py <pasta>` (som em `caverna_som.py`): "Esse cara joga há 5 anos?". Zumbi, esqueleto e Creeper com o modelo e a textura do jogo, mais boca e sobrancelha. `Janela.java` desenha o inventário e a barra de itens a partir de `inv` e `barra` em cada quadro.
- `ferramentas/estudio.py`: som, contas de movimento, rosto, mão e câmera para as próximas cenas.
- `ferramentas/guarda.py <pasta>`: "A guarda do portão", em primeira pessoa. Rosto que troca (`moca`, `voce_novo`), corado em `adesivos`, placas, aldeões e legenda palavra por palavra (`legenda.py`).
- `camadas.json`: `clarao` (tela branca) e `brilho` (halo nas partes claras) são aplicados por `finalizar.py`.

## Vídeos da semana (primeira pessoa, com Mel e Juca)

- `ferramentas/episodios/<nome>.py <pasta>` monta a cena; o motor é `ferramentas/episodio.py`, o cenário `ferramentas/cenario.py` e as lutas `ferramentas/luta.py`.
- Depois: `SHADER=1 ferramentas/filmar.sh <pasta>` grava e `ferramentas/finalizar.py <pasta> <saida.mp4> ""` monta. A montagem já compara o som do vídeo com o original (`conferir_som.py`) e avisa se faltar algum pedaço.
- Prontos: cobra, bolo, biscoito, ciume, caderno, regras, casa, terraco, cleber, juros. A semana está completa. Aventuras soltas: amigo. Roteiros em `entregas/roteiros-semana.md`.
- O personagem de quem filma se chama **Shed**. A skin oficial dele agora é a versão humana (`cenas/voce/skin.png`); a antiga ficou em `skin-antiga.png`.

### Regra da abertura (vale para todo vídeo novo)
Os primeiros 3 segundos precisam prender: começar já no meio da ação (susto, perigo, briga, algo absurdo), com movimento, som forte e a frase do título. Nada de abertura parada, vinheta ou "oi, gente". A explicação vem depois.

### Decisão do canal: só Minecraft
O vídeo da Mel feito no Blender não agradou. Os próximos são todos gravados dentro do jogo, com shader, corpo e braços de quem filma aparecendo e monstros com a cara original (sem boca nem sobrancelha; quem fala só balança a cabeça).
