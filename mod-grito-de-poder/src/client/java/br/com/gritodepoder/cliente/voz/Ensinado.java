package br.com.gritodepoder.cliente.voz;

import br.com.gritodepoder.poder.Poder;

import java.io.DataInputStream;
import java.io.DataOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.EnumMap;
import java.util.List;
import java.util.Map;

/**
 * O jeito que este jogador fala cada golpe, aprendido com poucas repetições dele mesmo.
 *
 * Cada fala é recortada pelo silêncio e comparada com as gravadas, esticando o tempo de uma para caber na outra (DTW).
 * Guarda só medidas do som (28 números a cada 20 ms), nunca a gravação.
 */
public final class Ensinado {
    public static final int REPETICOES = 3;
    /** Os golpes que dá para ensinar. O Kamehameha sai em sílabas e os feitiços em versos, então ficam só com a rede. */
    public static final List<Poder> ENSINAVEIS = Arrays.stream(Poder.TODOS).filter(p -> !p.armadura() && p != Poder.KAMEHAMEHA && !p.feitico()).toList();
    private static final int MELS = 40, CEP = 13, DIM = 2 * (CEP + 1);
    /** Quanto cada medida costuma variar; saiu das falas de treino. */
    private static final float[] ESCALA = {6.895F, 3.421F, 3.224F, 2.238F, 1.834F, 1.748F, 1.454F, 1.421F, 1.283F, 1.250F, 1.354F, 1.143F, 1.180F, 0.908F,
            5.830F, 2.905F, 2.461F, 1.875F, 1.531F, 1.492F, 1.199F, 1.199F, 1.081F, 1.045F, 1.133F, 0.968F, 0.995F, 0.681F};
    private static final float[][] COSSENO = new float[CEP][MELS];

    static {
        for (int c = 0; c < CEP; c++)
            for (int m = 0; m < MELS; m++) COSSENO[c][m] = (float) (Math.cos(Math.PI * (c + 1) * (m + 0.5) / MELS) * Math.sqrt(2.0 / MELS));
    }

    /** Uma fala recortada. */
    public record Fala(float[][] medidas) {
    }

    private final Map<Poder, List<Fala>> moldes = new EnumMap<>(Poder.class);

    // ---------------------------------------------------------------- recorte

    private static final int MAXIMO = 160, MINIMO = 10, SILENCIO = 20, ANTES = 3;
    private final float[][] fila = new float[MAXIMO + ANTES][];
    private final float[] energia = new float[MAXIMO + ANTES];
    private int n, calado;
    /** Uma frase passou do tamanho: o resto dela não conta como fala nova. */
    private boolean sobra;
    private boolean falando, comecou, terminou;
    private final float[] chao = new float[MELS];
    private boolean novo = true;
    private float pico;

    /** @param mel espectro do quadro, como sai do reconhecedor; devolve a fala que acabou de terminar, ou null */
    public Fala quadro(float[] mel) {
        comecou = terminou = false;
        float[] q = new float[MELS];
        // Volume acima do chiado, faixa por faixa: assim vogal grave e "s" agudo contam igual.
        float e = 0;
        for (int i = 0; i < MELS; i++) {
            q[i] = mel[i] * 4;
            if (novo) chao[i] = q[i];
            e += Math.min(6, Math.max(0, q[i] - chao[i] - 1));
            // O chão desce na hora e sobe devagar, mais devagar ainda no meio de uma fala.
            chao[i] += (q[i] - chao[i]) * (q[i] < chao[i] ? 0.2F : falando ? 0.001F : 0.03F);
        }
        novo = false;
        e /= MELS;

        if (!falando) {
            if (n >= ANTES) {
                System.arraycopy(fila, 1, fila, 0, ANTES - 1);
                System.arraycopy(energia, 1, energia, 0, ANTES - 1);
                n = ANTES - 1;
            }
            fila[n] = q;
            energia[n++] = e;
            if (e > 0.8F) {
                falando = comecou = true;
                pico = e;
                calado = 0;
            }
            return null;
        }
        pico = Math.max(pico, e);
        calado = e < 0.12F * pico ? calado + 1 : 0;
        if (n < fila.length) {
            fila[n] = q;
            energia[n++] = e;
        } else sobra = true;
        if (calado < SILENCIO) return null;
        // Frase comprida demais não é nome de golpe.
        Fala f = sobra ? null : recortar();
        falando = sobra = false;
        terminou = true;
        n = 0;
        return f;
    }

    /** Uma fala começou neste quadro. */
    public boolean comecou() {
        return comecou;
    }

    /** Uma fala acabou neste quadro, tenha servido ou não. */
    public boolean terminou() {
        return terminou;
    }

    private Fala recortar() {
        float corte = 0.2F * pico;
        int a = 0, b = n - 1;
        while (a < b && energia[a] <= corte) a++;
        while (b > a && energia[b] <= corte) b--;
        a = Math.max(0, a - 2);
        b = Math.min(n - 1, b + 2);
        if (b - a + 1 < MINIMO || pico < 1.5F) return null;
        return new Fala(medir(Arrays.copyOfRange(fila, a, b + 1)));
    }

    public void zerar() {
        falando = sobra = false;
        n = 0;
        novo = true;
    }

    private static float[][] medir(float[][] mel) {
        int t = mel.length;
        float[][] c = new float[t][CEP + 1];
        float forte = Float.NEGATIVE_INFINITY;
        float[] media = new float[CEP];
        for (int i = 0; i < t; i++) {
            float e = 0;
            for (float x : mel[i]) e += x;
            c[i][CEP] = e / MELS;
            forte = Math.max(forte, c[i][CEP]);
            for (int k = 0; k < CEP; k++) {
                float s = 0;
                for (int m = 0; m < MELS; m++) s += mel[i][m] * COSSENO[k][m];
                c[i][k] = s;
                media[k] += s / t;
            }
        }
        for (float[] l : c) {
            for (int k = 0; k < CEP; k++) l[k] -= media[k];
            l[CEP] = (l[CEP] - forte) * 0.5F;
        }
        float[][] r = new float[t][DIM];
        for (int i = 0; i < t; i++) {
            float[] a2 = c[Math.max(0, i - 2)], a1 = c[Math.max(0, i - 1)], b1 = c[Math.min(t - 1, i + 1)], b2 = c[Math.min(t - 1, i + 2)];
            for (int k = 0; k <= CEP; k++) {
                r[i][k] = c[i][k] / ESCALA[k];
                r[i][k + CEP + 1] = ((b2[k] - a2[k]) * 0.5F + (b1[k] - a1[k]) * 0.25F) / ESCALA[k + CEP + 1];
            }
        }
        return r;
    }

    // ---------------------------------------------------------------- comparação

    /** Diferença entre duas falas, esticando o tempo; perto de 0.7 é a mesma palavra, perto de 1 é outra. */
    public static float diferenca(Fala x, Fala y) {
        float[][] a = x.medidas, b = y.medidas;
        int n = a.length, m = b.length;
        if (n > 2 * m || m > 2 * n) return 9;
        float[] antes = new float[m + 1], agora = new float[m + 1];
        Arrays.fill(antes, 1e9F);
        antes[0] = 0;
        for (float[] q : a) {
            agora[0] = 1e9F;
            for (int j = 0; j < m; j++) {
                float s = 0;
                float[] p = b[j];
                for (int k = 0; k < DIM; k++) {
                    float d = q[k] - p[k];
                    s += d * d;
                }
                float c = (float) Math.sqrt(s / DIM);
                agora[j + 1] = Math.min(Math.min(antes[j] + 2 * c, antes[j + 1] + c), agora[j] + c);
            }
            float[] t = antes;
            antes = agora;
            agora = t;
        }
        return antes[m] / (n + m);
    }

    /** Cada golpe vale a média das duas gravações mais parecidas com a fala. */
    private static float nota(Fala f, List<Fala> gravadas) {
        float a = 9, b = 9;
        for (Fala g : gravadas) {
            float d = diferenca(f, g);
            if (d < a) {
                b = a;
                a = d;
            } else if (d < b) b = d;
        }
        return gravadas.size() == 1 ? a : (a + b) / 2;
    }

    /** O golpe ensinado que esta fala é, ou null. */
    public synchronized Poder reconhecer(Fala f) {
        Poder melhor = null;
        float a = 9, b = 9;
        for (Map.Entry<Poder, List<Fala>> m : moldes.entrySet()) {
            if (m.getValue().size() < REPETICOES) continue;
            float d = nota(f, m.getValue());
            if (d < a) {
                b = a;
                a = d;
                melhor = m.getKey();
            } else if (d < b) b = d;
        }
        // Com poucos golpes ensinados não há com quem comparar: aí só vale se for parecido mesmo.
        return melhor != null && (a < LIMITE_SOZINHO || a < LIMITE && a / b < RAZAO) ? melhor : null;
    }

    static final float LIMITE_SOZINHO = 0.76F, LIMITE = 1F, RAZAO = 0.9F;

    // ---------------------------------------------------------------- moldes

    public synchronized int gravadas(Poder p) {
        return moldes.getOrDefault(p, List.of()).size();
    }

    public synchronized boolean ensinado(Poder p) {
        return gravadas(p) >= REPETICOES;
    }

    public synchronized void esquecer(Poder p) {
        moldes.remove(p);
    }

    public synchronized void esquecerTudo() {
        moldes.clear();
    }

    /** Guarda mais uma repetição. Devolve false quando ela saiu muito diferente das outras (tosse, outra palavra). */
    public synchronized boolean gravar(Poder p, Fala f) {
        List<Fala> l = moldes.computeIfAbsent(p, k -> new ArrayList<>());
        if (!l.isEmpty() && l.stream().allMatch(g -> diferenca(f, g) > 1.1F)) return false;
        if (l.size() < REPETICOES) l.add(f);
        return true;
    }

    public synchronized void salvar(OutputStream saida) throws IOException {
        DataOutputStream o = new DataOutputStream(saida);
        o.writeInt(1);
        List<Poder> prontos = moldes.keySet().stream().filter(this::ensinado).toList();
        o.writeInt(prontos.size());
        for (Poder p : prontos) {
            o.writeUTF(p.id);
            o.writeInt(moldes.get(p).size());
            for (Fala f : moldes.get(p)) {
                o.writeInt(f.medidas.length);
                for (float[] q : f.medidas) for (float v : q) o.writeFloat(v);
            }
        }
        o.flush();
    }

    public synchronized void ler(InputStream entrada) throws IOException {
        DataInputStream in = new DataInputStream(entrada);
        if (in.readInt() != 1) throw new IOException("versão desconhecida");
        Map<Poder, List<Fala>> lidos = new EnumMap<>(Poder.class);
        for (int i = in.readInt(); i > 0; i--) {
            Poder p = Poder.porId(in.readUTF());
            List<Fala> l = new ArrayList<>();
            for (int k = in.readInt(); k > 0; k--) {
                int t = in.readInt();
                if (t < 1 || t > MAXIMO + ANTES) throw new IOException("fala inválida");
                float[][] m = new float[t][DIM];
                for (float[] q : m) for (int d = 0; d < DIM; d++) q[d] = in.readFloat();
                l.add(new Fala(m));
            }
            if (p != null) lidos.put(p, l);
        }
        moldes.clear();
        moldes.putAll(lidos);
    }
}
