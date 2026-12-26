package br.com.gritodepoder.cliente.voz;

/** Mede o volume da voz de 0 a 1, descontando sozinho o ruído de fundo do ambiente. */
public final class Medidor {
    private double piso = -55;
    private float volume;

    /** @param sensibilidade 1 = normal; maior = precisa gritar menos. */
    public float medir(short[] pcm, int n, float sensibilidade) {
        double soma = 0;
        for (int i = 0; i < n; i++) soma += (double) pcm[i] * pcm[i];
        double db = 20 * Math.log10(Math.sqrt(soma / Math.max(1, n)) / 32768.0 + 1e-6);

        // O piso desce rápido quando fica quieto e sobe bem devagar enquanto há voz.
        piso += (db - piso) * (db < piso ? 0.3 : 0.002);
        piso = Math.max(-75, Math.min(-35, piso));

        double alvo = (db - piso - 10) / (30 / sensibilidade);
        alvo = Math.max(0, Math.min(1, alvo));
        volume += (float) ((alvo - volume) * (alvo > volume ? 0.6 : 0.25));
        return volume;
    }
}
