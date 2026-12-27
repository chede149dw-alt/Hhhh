package br.com.gritodepoder.cliente;

import br.com.gritodepoder.poder.Poder;
import br.com.gritodepoder.rede.EsperasS2C;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

/** Cópia local das esperas dos golpes, só para mostrar na tela. Quem decide é o servidor. */
public final class Esperas {
    private static final int[] TICKS = new int[Poder.TODOS.length];

    private Esperas() {
    }

    static void receber(EsperasS2C e) {
        for (int i = 0; i < TICKS.length; i++) TICKS[i] = i < e.ticks().length ? e.ticks()[i] : 0;
    }

    static void tick() {
        for (int i = 0; i < TICKS.length; i++) if (TICKS[i] > 0) TICKS[i]--;
    }

    static void limpar() {
        java.util.Arrays.fill(TICKS, 0);
    }

    /** Segundos que faltam; 0 = pode usar. */
    static int segundos(Poder p) {
        return (TICKS[p.ordinal()] + 19) / 20;
    }

    /** De 1 (acabou de usar) a 0 (liberado). */
    static float resta(Poder p, float parcial) {
        return Math.max(0, TICKS[p.ordinal()] - parcial) / (p.espera * 20F);
    }

    /** Golpes em espera, o que volta primeiro na frente. */
    static List<Poder> lista() {
        List<Poder> l = new ArrayList<>();
        for (Poder p : Poder.TODOS) if (TICKS[p.ordinal()] > 0) l.add(p);
        l.sort(Comparator.comparingInt(p -> TICKS[p.ordinal()]));
        return l;
    }
}
