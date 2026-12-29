package br.chede.sinopartido.entidade;

/** Montarias selvagens que podem ser domadas. */
public enum TipoFera {
    HARPIA("harpia_trovao", 1.5f, 1.7f, 1.55f, 44, 0.30, 8, 0x3A4450, 0xF0F0E8), BOTO("boto_lume", 1.6f, 0.9f, 0.8f, 40, 0.20, 5, 0xE88AA8, 0x5FF0D0), CERVO("cervo_do_veio", 1.2f, 1.9f, 1.55f, 60, 0.36, 7, 0xC89A5A, 0x5FF0D0);
    public final String id; public final float largura, altura, sela; public final double vida, vel, dano; public final int cor1, cor2;
    TipoFera(String id, float l, float a, float sela, double vida, double vel, double dano, int c1, int c2) { this.id = id; largura = l; altura = a; this.sela = sela; this.vida = vida; this.vel = vel; this.dano = dano; cor1 = c1; cor2 = c2; }
}
