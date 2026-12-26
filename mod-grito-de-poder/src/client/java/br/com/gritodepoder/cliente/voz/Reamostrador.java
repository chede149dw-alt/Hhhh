package br.com.gritodepoder.cliente.voz;

/** Converte o áudio do microfone (qualquer taxa, mono ou estéreo) para 16 kHz mono, que é o que o reconhecedor usa. */
public final class Reamostrador {
    public static final int TAXA = 16000;

    private final int canais;
    private final double passo;
    private double pos;
    private double soma;
    private int contados;

    public Reamostrador(int taxaOriginal, int canais) {
        this.canais = canais;
        this.passo = (double) taxaOriginal / TAXA;
    }

    /** @param bytes PCM 16 bits little-endian. @return quantas amostras foram escritas em saida. */
    public int converter(byte[] bytes, int n, short[] saida) {
        int quadros = n / (2 * canais);
        int escritas = 0;
        for (int i = 0; i < quadros; i++) {
            int mono = 0;
            for (int c = 0; c < canais; c++) {
                int o = (i * canais + c) * 2;
                mono += (short) ((bytes[o] & 0xFF) | (bytes[o + 1] << 8));
            }
            soma += mono / (double) canais;
            contados++;
            pos += 1;
            // Média das amostras que caem em cada passo: simples e já corta boa parte dos agudos.
            if (pos >= passo) {
                pos -= passo;
                saida[escritas++] = (short) Math.max(-32768, Math.min(32767, Math.round(soma / contados)));
                soma = 0;
                contados = 0;
            }
        }
        return escritas;
    }
}
