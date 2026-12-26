# Grito de Poder

Mod de Minecraft Java em que você solta poderes de anime **gritando o nome deles no microfone**.

| Você grita | O que acontece |
|---|---|
| **"Ka-me-ha-me..."** e depois **"HAAA!"** | Carrega a bola de energia (quanto mais alto o grito, mais rápido) e solta o feixe. Continuar gritando segura o feixe. |
| **"Genki Dama"** e depois **"VAI!"** | Junta uma esfera gigante em cima da cabeça e arremessa onde você está mirando. |
| **"Rasengan!"** | Esfera na mão por 12 s. Bata no inimigo ou corra de encontro a ele. |
| **"Chidori!"** | Avança com um raio na mão. |
| **"Shinra Tensei!"** | Empurra tudo em volta. Grito mais alto, onda maior. |
| **"Super Saiyajin!"** | 90 s de transformação: cabelo dourado, aura, golpes 50% mais fortes, ki recarrega em dobro. |

Tudo gasta **ki** (barra no canto da tela), que volta sozinho. No criativo é infinito.

## Instalar

1. Instale o [Fabric Loader](https://fabricmc.net/use/) para Minecraft **1.21.1**.
2. Baixe o [Fabric API](https://modrinth.com/mod/fabric-api) para 1.21.1.
3. Coloque os dois `.jar` (Fabric API e Grito de Poder) na pasta `.minecraft/mods`.
4. Abra o jogo, entre num mundo e aperte **J** para escolher e testar o microfone.

Para jogar com amigos, o servidor e todos os jogadores precisam do mod.

## Teclas

- **J**: testar microfone, sensibilidade e lista de golpes
- **H**: liga/desliga o microfone
- **R**: segurar para falar (só no modo "segurar tecla", que se escolhe na tela do J)

## Comandos (operador)

- `/grito ki`: enche o ki
- `/grito soltar <poder>`: solta sem microfone
- `/gamerule poderesQuebramBlocos false`: protege as construções

## Privacidade

O som do microfone é analisado no próprio computador e **nunca é gravado nem enviado**. Para o servidor vão só o nome do golpe e o volume do grito.

## Para desenvolver

```bash
gradle build                       # gera o .jar em build/libs
gradle test                        # testes do reconhecimento de voz
gradle runProva                    # provas das regras num servidor dedicado, sem tela
gradle runClient                   # abre o jogo com o mod
gradle runDemo -Pcena=kamehameha   # cena automática com fotos (primeira, genki, naruto, aura, voz)
```

- `src/main`: regras do jogo (servidor). `src/client`: voz, visual, telas.
- `ferramentas/gerar_recursos.py`: sintetiza sons, textura e ícone.
- `ferramentas/voz`: treino do reconhecedor, em 4 passos (`preparar`, `treinar`, `avaliar`, `exportar`). As gravações não ficam no repositório.
  Fala comum usada no treino: [FLEURS](https://huggingface.co/datasets/google/fleurs) (Google, CC-BY 4.0).

Projeto de fã, sem vínculo com os donos de Dragon Ball ou Naruto.
