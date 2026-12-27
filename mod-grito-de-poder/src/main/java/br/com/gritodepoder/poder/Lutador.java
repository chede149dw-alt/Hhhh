package br.com.gritodepoder.poder;

import java.util.HashSet;
import java.util.Set;

/** Estado de um jogador no servidor. */
final class Lutador {
    static final float KI_MAX = 100F;

    float ki = KI_MAX;
    Poder poder;
    Fase fase;
    float carga;
    float alcance;
    float volume;
    /** Ticks desde o começo da fase atual. */
    int ticks;
    /** Ticks que ainda faltam na fase atual. */
    int restante;
    /** Ticks sem ouvir a voz do jogador. */
    int silencio;
    /** O jogador já gritou o final: solta assim que a carga mínima ficar pronta. */
    boolean soltarLogo;
    /** Transformação ligada: Super Saiyajin, Kaioken ou Bankai. Uma troca a outra. */
    Poder aura;
    /** Ticks restantes da transformação. */
    int transformado;
    final Set<Integer> jaAcertados = new HashSet<>();

    boolean sujo = true;

    void comecar(Poder p, Fase f, int duracao) {
        poder = p;
        carga = 0;
        alcance = 0;
        silencio = 0;
        soltarLogo = false;
        jaAcertados.clear();
        mudarFase(f, duracao);
    }

    void mudarFase(Fase f, int duracao) {
        fase = f;
        ticks = 0;
        restante = duracao;
        sujo = true;
    }

    void parar() {
        poder = null;
        fase = null;
        carga = 0;
        alcance = 0;
        sujo = true;
    }

    float forca() {
        return transformado <= 0 ? 1F : aura == Poder.KAIOKEN ? 1.7F : 1.5F;
    }

    boolean com(Poder p) {
        return transformado > 0 && aura == p;
    }

    void transformar(Poder p, int ticks) {
        aura = p;
        transformado = ticks;
        sujo = true;
    }
}
