package br.chede.sinopartido.entidade;

/** Criaturas das fendas. */
public enum TipoMonstro {
    RASTEJO("rastejo", 0.9f, 0.8f, 14, 3, 0.31, 0x3A3450, 0x5FF0D0),
    ESTILHACO("estilhaco", 0.9f, 1.2f, 22, 5, 0.33, 0x2A5E70, 0xBFF6FF),
    LAMPARINO("lamparino", 0.8f, 2.0f, 20, 4, 0.24, 0x4A3A2A, 0xFFB040),
    CORNETEIRO("corneteiro", 0.7f, 2.1f, 32, 4, 0.25, 0x6B5A3A, 0xE3C070),
    BADALO("badalo", 1.4f, 2.9f, 64, 9, 0.22, 0x5A4A30, 0x9C7B3A);

    public final String id;
    public final float largura, altura;
    public final double vida, dano, vel;
    public final int cor1, cor2;

    TipoMonstro(String id, float l, float a, double vida, double dano, double vel, int c1, int c2) {
        this.id = id; largura = l; altura = a; this.vida = vida; this.dano = dano; this.vel = vel; cor1 = c1; cor2 = c2;
    }
}
