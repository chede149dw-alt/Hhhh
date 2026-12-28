package br.com.gritodepoder.cliente.voz;

import br.com.gritodepoder.poder.Poder;

import java.util.function.Consumer;

/** Transforma as chances da rede em golpes. A ordem das classes é a de preparar.py. */
public final class Decisor {
    public enum Tipo {INICIO, DISPARO}

    public record Evento(Tipo tipo, Poder poder) {
    }

    private static final int KAME = 0, HA = 1, GENKI = 2, VAI = 7, EXPANSAO = 29, SANTUARIO = 30, CLASSES = 31;
    /** Golpes de um grito só, na posição da classe deles; as outras posições têm regra própria. */
    private static final Poder[] SOZINHOS = new Poder[CLASSES];
    private static final float[] LIMIAR = new float[CLASSES];
    /** Quadros de 20 ms seguidos para valer. Conversa comum às vezes dá um pico de 100 ms; grito de verdade dura bem mais. */
    private static final int[] SEGUIDOS = new int[CLASSES];
    /** Quadros de descanso depois de valer. */
    private static final int DESCANSO = 40;

    static {
        for (int k = 3; k <= 6; k++) SOZINHOS[k] = Poder.values()[k - 1];
        // De Muralha de Terra em diante as classes seguem a ordem dos poderes.
        for (int k = 8; k < EXPANSAO; k++) SOZINHOS[k] = Poder.values()[k - 2];
        java.util.Arrays.fill(LIMIAR, 0.55F);
        LIMIAR[KAME] = 0.5F;
        // O grito final é comprido; exigir mais dele evita soltar no "ha" do meio de "ka-me-ha-me".
        LIMIAR[HA] = 0.7F;
        LIMIAR[VAI] = 0.6F;
        java.util.Arrays.fill(SEGUIDOS, 7);
        // Estes dois são sílabas curtas. O HA e o VAI só contam com um golpe carregando, e o KAME só começa a carga.
        SEGUIDOS[KAME] = SEGUIDOS[VAI] = 3;
        SEGUIDOS[HA] = 8;
    }

    /** O "HAAA", o "VAI" e o "Santuário" só contam até este tempo depois do começo do golpe. */
    private static final int VALIDADE_KAME = 400, VALIDADE_GENKI = 1000, VALIDADE_EXPANSAO = 600;

    private final int[] seguidos = new int[LIMIAR.length], liberadoEm = new int[LIMIAR.length];
    /** Um golpe que passou perto de valer: mostra ao jogador que ele foi ouvido, mas não entendido. */
    public record Quase(Poder poder, int chance) {
    }

    private static final float LIMIAR_QUASE = 0.2F;
    private final int[] perto = new int[CLASSES];
    private final float[] pico = new float[CLASSES];
    private int ultimoEvento = Integer.MIN_VALUE / 2;
    private int agora, ultimoKame = Integer.MIN_VALUE / 2, ultimoGenki = Integer.MIN_VALUE / 2, ultimaExpansao = Integer.MIN_VALUE / 2;

    /** O golpe que quase valeu e acabou de passar, ou null. Chamar depois de {@link #quadro}. */
    public Quase quase(float[] chances) {
        Quase melhor = null;
        for (int k = 0; k < CLASSES; k++) {
            if (chances[k] > LIMIAR_QUASE) {
                perto[k]++;
                pico[k] = Math.max(pico[k], chances[k]);
                continue;
            }
            // "HA" e "VAI" sozinhos são barulho comum, não um golpe mal ouvido.
            if (perto[k] >= 4 && k != HA && k != VAI && agora - ultimoEvento > 50 && (melhor == null || pico[k] * 100 > melhor.chance)) {
                Poder p = k == KAME ? Poder.KAMEHAMEHA : k == GENKI ? Poder.GENKI_DAMA : k >= EXPANSAO ? Poder.EXPANSAO_DE_DOMINIO : SOZINHOS[k];
                melhor = new Quase(p, Math.round(pico[k] * 100));
            }
            perto[k] = 0;
            pico[k] = 0;
        }
        return melhor;
    }

    /** @param carregando golpe que está carregando agora no jogo, ou null */
    public void quadro(float[] chances, Poder carregando, Consumer<Evento> saida) {
        for (int k = 0; k < LIMIAR.length; k++) {
            seguidos[k] = chances[k] > LIMIAR[k] ? seguidos[k] + 1 : 0;
            if (seguidos[k] != SEGUIDOS[k] || agora < liberadoEm[k]) continue;
            liberadoEm[k] = agora + DESCANSO;
            if (k != HA && k != VAI) ultimoEvento = agora;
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
                case EXPANSAO -> {
                    ultimaExpansao = agora;
                    saida.accept(new Evento(Tipo.INICIO, Poder.EXPANSAO_DE_DOMINIO));
                }
                case SANTUARIO -> {
                    if (carregando != Poder.EXPANSAO_DE_DOMINIO && agora - ultimaExpansao > VALIDADE_EXPANSAO) continue;
                    ultimaExpansao = Integer.MIN_VALUE / 2;
                    saida.accept(new Evento(Tipo.DISPARO, Poder.EXPANSAO_DE_DOMINIO));
                }
                default -> saida.accept(new Evento(Tipo.DISPARO, SOZINHOS[k]));
            }
        }
        agora++;
    }
}
