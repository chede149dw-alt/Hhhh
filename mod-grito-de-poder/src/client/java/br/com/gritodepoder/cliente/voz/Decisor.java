package br.com.gritodepoder.cliente.voz;

import br.com.gritodepoder.poder.Poder;

import java.util.function.Consumer;

/** Transforma as chances da rede em golpes. A ordem das classes é a de preparar.py. */
public final class Decisor {
    /** CHAMADO: ouviu "Venha a mim, minha constelação protetora" e espera o nome da armadura. */
    public enum Tipo {INICIO, VERSO, DISPARO, CHAMADO}

    /** @param verso qual verso do feitiço foi ouvido (1 a 5); 0 nos golpes comuns */
    public record Evento(Tipo tipo, Poder poder, int verso) {
        public Evento(Tipo tipo, Poder poder) {
            this(tipo, poder, 0);
        }
    }

    private static final int KAME = 0, HA = 1, GENKI = 2, VAI = 7, EXPANSAO = 29, SANTUARIO = 30;
    /** Onde começam os golpes da versão 0.2 e os versos dos feitiços, na ordem do treino. */
    public static final int NOVOS = 31, CONSTELACAO = 106, VERSOS = 107, CLASSES = VERSOS + 2 * Poder.VERSOS;
    /** Golpes de um grito só, na posição da classe deles; as outras posições têm regra própria. */
    private static final Poder[] SOZINHOS = new Poder[CLASSES];
    private static final boolean[] SOZINHO_ARMADURA = new boolean[CLASSES];
    private static final float[] LIMIAR = new float[CLASSES];
    /** Quadros de 20 ms seguidos para valer. Conversa comum às vezes dá um pico de 100 ms; grito de verdade dura bem mais. */
    private static final int[] SEGUIDOS = new int[CLASSES];
    /** Quadros de descanso depois de valer. */
    private static final int DESCANSO = 40;

    static {
        for (int k = 3; k <= 6; k++) SOZINHOS[k] = Poder.values()[k - 1];
        // De Muralha de Terra em diante as classes seguem a ordem dos poderes.
        for (int k = 8; k < EXPANSAO; k++) SOZINHOS[k] = Poder.values()[k - 2];
        for (int k = NOVOS; k < CONSTELACAO; k++) SOZINHOS[k] = Poder.TODOS[Poder.HADOUKEN.ordinal() + k - NOVOS];
        for (int k = 0; k < CLASSES; k++) SOZINHO_ARMADURA[k] = SOZINHOS[k] != null && SOZINHOS[k].armadura();
        java.util.Arrays.fill(LIMIAR, 0.45F);
        LIMIAR[KAME] = 0.5F;
        // O grito final é comprido; exigir mais dele evita soltar no "ha" do meio de "ka-me-ha-me".
        LIMIAR[HA] = 0.7F;
        LIMIAR[VAI] = 0.6F;
        java.util.Arrays.fill(SEGUIDOS, 7);
        // Estes dois são sílabas curtas. O HA e o VAI só contam com um golpe carregando, e o KAME só começa a carga.
        SEGUIDOS[KAME] = SEGUIDOS[VAI] = 3;
        SEGUIDOS[HA] = 8;
    }

    static {
        // Depois do primeiro, o verso só vale na ordem certa, então dá para exigir menos dele.
        for (int k = VERSOS; k < CLASSES; k++) {
            boolean primeiro = (k - VERSOS) % Poder.VERSOS == 0;
            LIMIAR[k] = primeiro ? 0.5F : 0.35F;
            SEGUIDOS[k] = primeiro ? 6 : 4;
        }
    }

    /** O "HAAA", o "VAI" e o "Santuário" só contam até este tempo depois do começo do golpe. */
    private static final int VALIDADE_KAME = 400, VALIDADE_GENKI = 1000, VALIDADE_EXPANSAO = 600, VALIDADE_VERSO = 420, VALIDADE_CHAMADO = 420;
    /** Feitiço sendo recitado, quantos versos já foram e quando foi o último. */
    private Poder feitico;
    private int ultimoChamado = Integer.MIN_VALUE / 2;
    /** Depois do chamado, quanto cada armadura já somou e em que quadro sai a decisão (-1: ninguém passou ainda). */
    private final float[] somaArmadura = new float[CLASSES];
    private int decideEm = -1;
    /** Um grito só solta um golpe: nomes parecidos que acendem juntos ficam com o primeiro. */
    private static final int UM_POR_GRITO = 25, SO_ARMADURA = 300, ESPERA_ARMADURA = 10;
    private int ultimoGrito = Integer.MIN_VALUE / 2;
    private int versos, ultimoVerso;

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
        for (int k = 0; k < VERSOS; k++) {
            if (chances[k] > LIMIAR_QUASE) {
                perto[k]++;
                pico[k] = Math.max(pico[k], chances[k]);
                continue;
            }
            // "HA" e "VAI" sozinhos são barulho comum, não um golpe mal ouvido.
            if (perto[k] >= 4 && k != HA && k != VAI && k != CONSTELACAO && !SOZINHO_ARMADURA[k] && agora - ultimoEvento > 50 && (melhor == null || pico[k] * 100 > melhor.chance)) {
                Poder p = k == KAME ? Poder.KAMEHAMEHA : k == GENKI ? Poder.GENKI_DAMA : k == EXPANSAO || k == SANTUARIO ? Poder.EXPANSAO_DE_DOMINIO : SOZINHOS[k];
                melhor = new Quase(p, Math.round(pico[k] * 100));
            }
            perto[k] = 0;
            pico[k] = 0;
        }
        return melhor;
    }

    /** @param carregando golpe que está carregando agora no jogo, ou null */
    public void quadro(float[] chances, Poder carregando, Consumer<Evento> saida) {
        if (feitico != null && agora - ultimoVerso > VALIDADE_VERSO) feitico = null;
        if (agora - ultimoChamado <= VALIDADE_CHAMADO) for (int k = NOVOS; k < CONSTELACAO; k++) if (SOZINHO_ARMADURA[k]) somaArmadura[k] += chances[k];
        if (decideEm >= 0 && agora >= decideEm) vestir(saida);
        for (int k = 0; k < LIMIAR.length; k++) {
            seguidos[k] = chances[k] > LIMIAR[k] ? seguidos[k] + 1 : 0;
            if (seguidos[k] != SEGUIDOS[k] || agora < liberadoEm[k]) continue;
            if (k >= VERSOS) {
                recitar(k, saida);
                continue;
            }
            // No meio de um feitiço, uma palavra parecida com outro golpe não pode estragar tudo.
            if (feitico != null && versos >= 2) continue;
            liberadoEm[k] = agora + DESCANSO;
            if (SOZINHOS[k] != null && !SOZINHO_ARMADURA[k] && (agora - ultimoGrito < UM_POR_GRITO || agora - ultimoChamado < SO_ARMADURA)) continue;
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
                case CONSTELACAO -> {
                    ultimoChamado = agora;
                    decideEm = -1;
                    java.util.Arrays.fill(somaArmadura, 0);
                    saida.accept(new Evento(Tipo.CHAMADO, Poder.ARMADURA_ARIES));
                }
                default -> {
                    // O nome da armadura só vale logo depois do chamado: "armadura de peixes" solto é conversa.
                    if (SOZINHO_ARMADURA[k]) {
                        if (agora - ultimoChamado <= VALIDADE_CHAMADO && decideEm < 0) decideEm = agora + ESPERA_ARMADURA;
                        continue;
                    }
                    ultimoGrito = agora;
                    saida.accept(new Evento(Tipo.DISPARO, SOZINHOS[k]));
                }
            }
        }
        agora++;
    }

    /** Os doze nomes começam igual ("armadura de"): vale a que somou mais chance, não a que acendeu primeiro. */
    private void vestir(Consumer<Evento> saida) {
        int melhor = NOVOS;
        for (int k = NOVOS; k < CONSTELACAO; k++) if (somaArmadura[k] > somaArmadura[melhor]) melhor = k;
        decideEm = -1;
        ultimoChamado = Integer.MIN_VALUE / 2;
        ultimoGrito = agora;
        saida.accept(new Evento(Tipo.DISPARO, SOZINHOS[melhor]));
    }

    /** Os versos valem na ordem. Um pode ter escapado do microfone; dois, não. */
    private void recitar(int k, Consumer<Evento> saida) {
        Poder p = k < VERSOS + Poder.VERSOS ? Poder.TROVAO : Poder.ABISMO;
        int n = (k - VERSOS) % Poder.VERSOS + 1;
        if (n == 1) {
            if (feitico == p && versos == 1) {
                ultimoVerso = agora;
                return;
            }
            // Começar outro feitiço (ou o mesmo) no meio de um já adiantado é engano do ouvido, não vontade.
            if (feitico != null && versos >= 2) return;
            feitico = p;
            versos = 1;
        } else {
            if (feitico != p || n <= versos || n > versos + 2) return;
            versos = n;
        }
        ultimoVerso = ultimoEvento = agora;
        liberadoEm[k] = agora + DESCANSO;
        saida.accept(new Evento(n == 1 ? Tipo.INICIO : n == Poder.VERSOS ? Tipo.DISPARO : Tipo.VERSO, p, n));
        if (n == Poder.VERSOS) feitico = null;
    }
}
