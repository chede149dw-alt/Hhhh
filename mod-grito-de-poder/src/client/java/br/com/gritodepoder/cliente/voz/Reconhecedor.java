package br.com.gritodepoder.cliente.voz;

import java.io.BufferedInputStream;
import java.io.DataInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.util.HashMap;
import java.util.Map;

/**
 * A rede que reconhece os golpes, treinada em ferramentas/voz. Java puro, sem biblioteca nativa.
 *
 * Recebe som a 16 kHz e, a cada 20 ms, devolve a chance de cada golpe ter acabado de ser dito.
 * As contas têm que ser as mesmas de treinar.py; o teste ReconhecedorTest confere isso.
 */
public final class Reconhecedor {
    public static final int SALTO = 320;
    private static final int JANELA = 400, NFFT = 512, NUCLEO = 5;

    private final int mels, canais, classes, blocos;
    private final float[] mel, entW, entB, saiW, saiB;
    private final float[][] ganho, desvio, profundo, abre, abreB, fecha;
    private final int[] dilat;

    private final float[] hann = new float[JANELA], cos = new float[NFFT / 2], sen = new float[NFFT / 2];
    private final float[] som = new float[JANELA];
    private int novas;

    /** Memória de cada bloco: os quadros passados de que a convolução precisa. */
    private final float[][] memoria;
    private final int[] cursor;

    private final float[] re = new float[NFFT], im = new float[NFFT], h, meio, largo, espectro;

    public Reconhecedor(InputStream pesos) throws IOException {
        Map<String, float[]> p = new HashMap<>();
        try (DataInputStream in = new DataInputStream(new BufferedInputStream(pesos))) {
            if (in.readInt() != 0x47524954) throw new IOException("Arquivo de voz inválido");
            int n = in.readInt();
            for (int i = 0; i < n; i++) {
                String nome = in.readUTF();
                float[] v = new float[in.readInt()];
                for (int k = 0; k < v.length; k++) v[k] = in.readFloat();
                p.put(nome, v);
            }
        }
        mel = p.get("mel");
        mels = mel.length / (NFFT / 2 + 1);
        entW = p.get("ent_w");
        entB = p.get("ent_b");
        saiW = p.get("sai_w");
        saiB = p.get("sai_b");
        canais = entB.length;
        classes = saiB.length;
        float[] d = p.get("dilat");
        blocos = d.length;
        dilat = new int[blocos];
        ganho = new float[blocos][];
        desvio = new float[blocos][];
        profundo = new float[blocos][];
        abre = new float[blocos][];
        abreB = new float[blocos][];
        fecha = new float[blocos][];
        memoria = new float[blocos][];
        cursor = new int[blocos];
        for (int i = 0; i < blocos; i++) {
            dilat[i] = (int) d[i];
            ganho[i] = p.get("g" + i);
            desvio[i] = p.get("n" + i);
            profundo[i] = p.get("d" + i);
            abre[i] = p.get("a" + i);
            abreB[i] = p.get("ab" + i);
            fecha[i] = p.get("b" + i);
            memoria[i] = new float[((NUCLEO - 1) * dilat[i] + 1) * canais];
        }
        h = new float[canais];
        meio = new float[canais];
        largo = new float[2 * canais];
        espectro = new float[mels];
        for (int i = 0; i < JANELA; i++) hann[i] = (float) (0.5 - 0.5 * Math.cos(2 * Math.PI * i / JANELA));
        for (int i = 0; i < NFFT / 2; i++) {
            cos[i] = (float) Math.cos(2 * Math.PI * i / NFFT);
            sen[i] = (float) -Math.sin(2 * Math.PI * i / NFFT);
        }
    }

    public int classes() {
        return classes;
    }

    /** O espectro do último quadro. O conteúdo muda a cada quadro. */
    float[] espectro() {
        return espectro;
    }

    /** Esquece tudo o que ouviu. */
    public void zerar() {
        java.util.Arrays.fill(som, 0);
        novas = 0;
        for (int i = 0; i < blocos; i++) {
            java.util.Arrays.fill(memoria[i], 0);
            cursor[i] = 0;
        }
    }

    public interface Saida {
        void quadro(float[] chances);
    }

    public void ouvir(short[] pcm, int n, Saida saida) {
        for (int i = 0; i < n; i++) {
            som[JANELA - SALTO + novas] = pcm[i] / 32768F;
            if (++novas == SALTO) {
                saida.quadro(quadro());
                System.arraycopy(som, SALTO, som, 0, JANELA - SALTO);
                novas = 0;
            }
        }
    }

    private float[] quadro() {
        for (int i = 0; i < NFFT; i++) {
            re[i] = i < JANELA ? som[i] * hann[i] : 0;
            im[i] = 0;
        }
        fft();
        final int bins = NFFT / 2 + 1;
        for (int m = 0; m < mels; m++) {
            float s = 0;
            for (int k = 0; k < bins; k++) s += mel[m * bins + k] * (re[k] * re[k] + im[k] * im[k]);
            espectro[m] = (float) Math.log(s + 1e-4) * 0.25F;
        }
        for (int c = 0; c < canais; c++) h[c] = entB[c];
        somarProduto(espectro, entW, h);

        for (int b = 0; b < blocos; b++) {
            float media = 0, var = 0;
            for (float x : h) media += x;
            media /= canais;
            for (float x : h) var += (x - media) * (x - media);
            float esc = (float) (1 / Math.sqrt(var / canais + 1e-3));

            float[] mem = memoria[b];
            int tam = mem.length / canais, agora = cursor[b];
            for (int c = 0; c < canais; c++) mem[agora * canais + c] = (h[c] - media) * esc * ganho[b][c] + desvio[b][c];
            java.util.Arrays.fill(meio, 0);
            for (int k = 0; k < NUCLEO; k++) {
                int q = Math.floorMod(agora - (NUCLEO - 1 - k) * dilat[b], tam) * canais;
                for (int c = 0; c < canais; c++) meio[c] += mem[q + c] * profundo[b][k * canais + c];
            }
            cursor[b] = (agora + 1) % tam;

            System.arraycopy(abreB[b], 0, largo, 0, largo.length);
            somarProduto(meio, abre[b], largo);
            for (int i = 0; i < largo.length; i++) if (largo[i] < 0) largo[i] = 0;
            somarProduto(largo, fecha[b], h);
        }

        for (int c = 0; c < canais; c++) meio[c] = Math.max(0, h[c]);
        float[] r = saiB.clone();
        somarProduto(meio, saiW, r);
        for (int i = 0; i < r.length; i++) r[i] = (float) (1 / (1 + Math.exp(-r[i])));
        return r;
    }

    /** saida += v * matriz, com a matriz guardada por linhas. */
    private static void somarProduto(float[] v, float[] matriz, float[] saida) {
        int n = saida.length;
        for (int i = 0; i < v.length; i++) {
            float x = v[i];
            if (x == 0) continue;
            int o = i * n;
            for (int j = 0; j < n; j++) saida[j] += x * matriz[o + j];
        }
    }

    private void fft() {
        for (int i = 1, j = 0; i < NFFT; i++) {
            int bit = NFFT >> 1;
            for (; (j & bit) != 0; bit >>= 1) j ^= bit;
            j ^= bit;
            if (i < j) {
                float t = re[i];
                re[i] = re[j];
                re[j] = t;
            }
        }
        for (int tam = 2; tam <= NFFT; tam <<= 1) {
            int passo = NFFT / tam, metade = tam / 2;
            for (int i = 0; i < NFFT; i += tam) {
                for (int k = 0; k < metade; k++) {
                    float c = cos[k * passo], s = sen[k * passo];
                    int a = i + k, b = a + metade;
                    float x = re[b] * c - im[b] * s, y = re[b] * s + im[b] * c;
                    re[b] = re[a] - x;
                    im[b] = im[a] - y;
                    re[a] += x;
                    im[a] += y;
                }
            }
        }
    }
}
