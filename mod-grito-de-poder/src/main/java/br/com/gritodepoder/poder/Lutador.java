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
    /** Ticks restantes de Super Saiyajin. */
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
        return transformado > 0 ? 1.5F : 1F;
    }
}
