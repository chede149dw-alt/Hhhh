package br.com.gritodepoder.poder;

public enum Fase {
    /** Juntando energia. */
    CARREGANDO,
    /** Golpe pronto na mão, esperando acertar alguém (Rasengan). */
    NA_MAO,
    /** Golpe saindo. */
    SOLTANDO;

    public static final Fase[] TODAS = values();
}
