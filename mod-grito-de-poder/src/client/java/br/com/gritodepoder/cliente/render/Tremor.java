package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.cliente.Config;

/** Tremor de câmera, em graus. */
public final class Tremor {
    private static float ant, atual;

    private Tremor() {
    }

    public static void somar(float f) {
        atual = Math.min(4F, atual + f);
    }

    /** Mantém pelo menos esta força, para golpes contínuos. */
    public static void manter(float f) {
        atual = Math.max(atual, f);
    }

    public static void tick() {
        ant = atual;
        atual *= 0.82F;
        if (atual < 0.01F) atual = 0;
    }

    public static float forca(float parcial) {
        return Config.get().tremerCamera ? ant + (atual - ant) * parcial : 0;
    }
}
