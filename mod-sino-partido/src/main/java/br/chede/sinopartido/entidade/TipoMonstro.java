package br.chede.sinopartido.entidade;

import br.chede.sinopartido.core.Elemento;

import static br.chede.sinopartido.core.Elemento.*;

/** Criaturas do mundo e das fendas: corpo, elemento fraco e forte, e o ritmo do golpe. */
public enum TipoMonstro {
    //                          larg   alt  vida dano vel     cores             fraco     forte     alcance momento duração pausa
    RASTEJO("rastejo", 0.9f, 0.8f, 14, 3, 0.31, 0x3A3450, 0x5FF0D0, BRASA, RAIZ, 1.9, 7, 14, 16),
    ESTILHACO("estilhaco", 0.9f, 1.2f, 22, 5, 0.33, 0x2A5E70, 0xBFF6FF, ECO, LAMINA, 5.5, 10, 24, 16),
    LAMPARINO("lamparino", 0.8f, 2.0f, 20, 4, 0.24, 0x4A3A2A, 0xFFB040, MARE, BRASA, 15, 16, 26, 40),
    CORNETEIRO("corneteiro", 0.7f, 2.1f, 32, 4, 0.25, 0x6B5A3A, 0xE3C070, LAMINA, ECO, 11, 18, 34, 120),
    BADALO("badalo", 1.4f, 2.9f, 64, 9, 0.22, 0x5A4A30, 0x9C7B3A, ECO, RAIZ, 3.6, 20, 36, 16),
    FIANDEIRA("fiandeira", 1.5f, 1.4f, 34, 5, 0.27, 0x4A3F5C, 0xFF7AD0, BRASA, PENUMBRA, 12, 14, 24, 40),
    ESCUDEIRO("escudeiro", 0.9f, 2.2f, 46, 7, 0.23, 0x69707C, 0x7AD8FF, VENTO, LAMINA, 2.6, 14, 26, 16),
    VITRALHO("vitralho", 0.9f, 0.7f, 12, 4, 0.30, 0x3A3448, 0xF0B030, ECO, VENTO, 6, 9, 20, 16),
    CEIFADOR("ceifador", 0.8f, 2.5f, 36, 8, 0.25, 0x2C3448, 0xB48AFF, VEIO, PENUMBRA, 3.4, 16, 30, 16),
    TOUPEIRA("toupeira", 1.1f, 1.2f, 30, 7, 0.28, 0x6A5444, 0xFFB040, MARE, RAIZ, 9, 30, 44, 60),
    CAITETU("caitetu", 1.2f, 1.2f, 38, 7, 0.26, 0x4A3A34, 0xC8D0DC, MARE, LAMINA, 9, 14, 36, 46),
    SANGUESSU("sanguessu", 0.7f, 0.5f, 16, 2, 0.28, 0x4A1E2E, 0xD04A5A, BRASA, MARE, 5, 8, 46, 40),
    PE_VIRADO("pe_virado", 0.6f, 1.4f, 26, 5, 0.34, 0xC8442A, 0x5F8F3A, BRASA, RAIZ, 13, 10, 18, 28),
    OSSADO("ossado", 0.7f, 1.95f, 32, 6, 0.24, 0xCDBF9F, 0x4A7A6A, ECO, PENUMBRA, 2.8, 12, 22, 16),
    PIRANHEIRA("piranheira", 0.7f, 0.6f, 14, 4, 0.40, 0x7A2A2A, 0xE8C040, VENTO, MARE, 2.2, 6, 14, 12),
    ARRAIA("arraia_de_areia", 1.7f, 0.6f, 30, 6, 0.30, 0xD8B070, 0x5A3A2A, MARE, RAIZ, 8, 12, 26, 34),
    GELADICO("geladico", 0.9f, 1.9f, 40, 4, 0.24, 0xBFE4F5, 0x3F6FA0, BRASA, MARE, 7, 14, 38, 50),
    COGUMELARGO("cogumelargo", 1.3f, 2.3f, 56, 7, 0.20, 0xC84A3A, 0xE8DCC0, BRASA, RAIZ, 3.4, 18, 34, 34),
    MORCEGAL("morcegal", 1.1f, 0.9f, 22, 5, 0.30, 0x3A2C38, 0xE85A5A, VENTO, PENUMBRA, 8, 12, 24, 54),
    ESPELHADO("espelhado", 0.7f, 2.0f, 30, 7, 0.30, 0x8FA8C8, 0xF0F8FF, LAMINA, VEIO, 2.8, 10, 20, 12),
    SENTINELA("sentinela", 1.1f, 2.6f, 60, 9, 0.14, 0x6A6E68, 0x5FF0D0, VEIO, LAMINA, 18, 30, 44, 50);

    public final String id;
    public final float largura, altura;
    public final double vida, dano, vel, alcance;
    public final int cor1, cor2, momento, duracao, pausa;
    public final Elemento fraco, forte;

    TipoMonstro(String id, float l, float a, double vida, double dano, double vel, int c1, int c2, Elemento fraco, Elemento forte, double alcance, int momento, int duracao, int pausa) {
        this.id = id; largura = l; altura = a; this.vida = vida; this.dano = dano; this.vel = vel; cor1 = c1; cor2 = c2; this.fraco = fraco; this.forte = forte; this.alcance = alcance; this.momento = momento; this.duracao = duracao; this.pausa = pausa;
    }
    public boolean voa() { return this == VITRALHO || this == ARRAIA || this == MORCEGAL; }
    public boolean nada() { return this == PIRANHEIRA; }
    /** Prefere manter distância do alvo. */
    public boolean longe() { return this == FIANDEIRA || this == LAMPARINO || this == CORNETEIRO || this == PE_VIRADO; }
    public boolean pesado() { return this == BADALO || this == SENTINELA || this == COGUMELARGO; }
}
