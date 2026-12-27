# Grito de Poder

Mod de Minecraft Java em que você solta poderes de anime **gritando o nome deles no microfone**.

São **28 golpes**. Quanto mais alto o grito, mais forte a maioria deles sai.

### Os que têm duas partes

| Você grita | O que acontece |
|---|---|
| **"Ka-me-ha-me..."** e depois **"HAAA!"** | Carrega a bola de energia enquanto você fala e solta o feixe. Continuar gritando segura o feixe. |
| **"Genki Dama"** e depois **"VAI!"** | Junta uma esfera gigante em cima da cabeça e arremessa onde você está mirando. |
| **"Expansão de Domínio"** e depois **"SANTUÁRIO!"** | Escurece o mundo em volta, ergue o santuário e corta tudo que estiver dentro. |

### Terra

| Você grita | O que acontece |
|---|---|
| **"Muralha de Terra!"** | Levanta uma parede com a terra do próprio chão. Ela desce sozinha depois de uns 25 s e o terreno volta ao que era. |
| **"Estacas de Pedra!"** | Uma fileira de pontas sai do chão na direção em que você olha. |
| **"Terremoto!"** | O chão treme e se quebra em volta de você. |
| **"Prisão de Terra!"** | Fecha quem está na mira num pedregulho e esmaga. |
| **"Meteoro!"** | Um meteoro cai no lugar mirado. |

### Outros elementos

| Você grita | O que acontece |
|---|---|
| **"Bola de Fogo!"** | Cospe uma bola de fogo enorme. |
| **"Amaterasu!"** | Chamas negras queimam o alvo que você olha. |
| **"Dragão de Água!"** | Um dragão de água voa atrás do alvo. |
| **"Era do Gelo!"** | Congela o chão, a água e quem estiver por perto. Depois derrete. |
| **"Tornado!"** | Um tornado anda para a frente puxando tudo. |
| **"Kirin!"** | Uma fera de raio desce das nuvens na mira. |

### Anime

| Você grita | O que acontece |
|---|---|
| **"Rasengan!"** | Esfera na mão por 12 s. Bata no inimigo ou corra de encontro a ele. |
| **"Chidori!"** | Avança com um raio na mão. |
| **"Shinra Tensei!"** | Empurra tudo em volta. |
| **"Super Saiyajin!"** | 90 s: cabelo dourado, aura, golpes 50% mais fortes, ki recarrega em dobro. |
| **"Kaioken!"** | 60 s: golpes 70% mais fortes, mas cansa a sua vida. |
| **"Bankai!"** | 60 s: golpes 50% mais fortes e o Getsuga fica preto e maior. |
| **"Final Flash!"** | Junta energia nas duas mãos e solta um feixe amarelo. |
| **"Makankosappo!"** | Feixe em espiral que atravessa gente e parede. |
| **"Teletransporte!"** | Aparece nas costas de quem está na mira ou no lugar olhado. |
| **"Getsuga Tenshou!"** | Corte de energia em meia-lua. |
| **"Gomu Gomu no Pistol!"** | Soco com o braço esticado. |
| **"Haki do Rei!"** | Os fracos desmaiam em volta de você. |
| **"Vazio Roxo!"** | Junta o azul e o vermelho numa esfera que apaga tudo no caminho. |
| **"Za Warudo!"** | Para o tempo em volta por 6 segundos. Só você anda. |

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
gradle runDemo -Pcena=kamehameha   # cena automática com fotos (a lista de cenas está em Demo.java)
```

- `src/main`: regras do jogo (servidor). `src/client`: voz, visual, telas.
- `ferramentas/gerar_recursos.py`: sintetiza sons, textura e ícone.
- `ferramentas/voz`: treino do reconhecedor, em 4 passos (`preparar`, `treinar`, `avaliar`, `exportar`). As gravações não ficam no repositório.
  Fala comum usada no treino: [FLEURS](https://huggingface.co/datasets/google/fleurs) (Google, CC-BY 4.0).

Projeto de fã, sem vínculo com os donos de Dragon Ball, Naruto, Bleach, One Piece, JoJo ou Jujutsu Kaisen.
