package br.com.gritodepoder.cliente.voz;

import br.com.gritodepoder.poder.Poder;

import java.util.function.Consumer;

/** Transforma as chances da rede em golpes. A ordem das classes é a de preparar.py. */
public final class Decisor {
    public enum Tipo {INICIO, DISPARO}

    public record Evento(Tipo tipo, Poder poder) {
    }

    private static final int KAME = 0, HA = 1, GENKI = 2, VAI = 7;
    private static final Poder[] SOZINHOS = {null, null, null, Poder.RASENGAN, Poder.CHIDORI, Poder.SHINRA_TENSEI, Poder.SUPER_SAIYAJIN, null};
    private static final float[] LIMIAR = {0.5F, 0.5F, 0.55F, 0.55F, 0.55F, 0.55F, 0.55F, 0.6F};
    /** Quadros de 20 ms: quantos seguidos para valer, e quantos de descanso depois. */
    private static final int SEGUIDOS = 3, DESCANSO = 40;
    /** O "HAAA" e o "VAI" só contam até este tempo depois do começo do golpe. */
    private static final int VALIDADE_KAME = 400, VALIDADE_GENKI = 1000;

    private final int[] seguidos = new int[LIMIAR.length], liberadoEm = new int[LIMIAR.length];
    private int agora, ultimoKame = Integer.MIN_VALUE / 2, ultimoGenki = Integer.MIN_VALUE / 2;

    /** @param carregando golpe que está carregando agora no jogo, ou null */
    public void quadro(float[] chances, Poder carregando, Consumer<Evento> saida) {
        for (int k = 0; k < LIMIAR.length; k++) {
            seguidos[k] = chances[k] > LIMIAR[k] ? seguidos[k] + 1 : 0;
            if (seguidos[k] != SEGUIDOS || agora < liberadoEm[k]) continue;
            liberadoEm[k] = agora + DESCANSO;
            switch (k) {
                case KAME -> {
                    ultimoKame = agora;
                    saida.accept(new Evento(Tipo.INICIO, Poder.KAMEHAMEHA));
                }
                case HA -> {
                    if (carregando != Poder.KAMEHAMEHA && agora - ultimoKame > VALIDADE_KAME) continue;
                    ultimoKame = Integer.MIN_VALUE / 2;
                    saida.accept(new Evento(Tipo.DISPARO, Poder.KAMEHAMEHA));
                }
                case GENKI -> {
                    ultimoGenki = agora;
                    saida.accept(new Evento(Tipo.INICIO, Poder.GENKI_DAMA));
                }
                case VAI -> {
                    if (carregando != Poder.GENKI_DAMA && agora - ultimoGenki > VALIDADE_GENKI) continue;
                    ultimoGenki = Integer.MIN_VALUE / 2;
                    saida.accept(new Evento(Tipo.DISPARO, Poder.GENKI_DAMA));
                }
                default -> saida.accept(new Evento(Tipo.DISPARO, SOZINHOS[k]));
            }
        }
        agora++;
    }
}
