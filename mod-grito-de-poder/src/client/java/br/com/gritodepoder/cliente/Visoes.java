package br.com.gritodepoder.cliente;

import br.com.gritodepoder.rede.EstadoS2C;

import java.util.Collection;
import java.util.HashMap;
import java.util.Map;

/** Todos os lutadores conhecidos, pela id da entidade. */
public final class Visoes {
    private static final Map<Integer, VisaoLutador> TODAS = new HashMap<>();

    private Visoes() {
    }

    public static VisaoLutador de(int entidade) {
        return TODAS.get(entidade);
    }

    public static Collection<VisaoLutador> todas() {
        return TODAS.values();
    }

    static VisaoLutador receber(EstadoS2C e) {
        VisaoLutador v = TODAS.computeIfAbsent(e.entidade(), VisaoLutador::new);
        v.receber(e);
        return v;
    }

    static void tick(int euMesmo) {
        // Quem saiu de perto para de mandar notícias; o próprio jogador fica sempre.
        TODAS.values().removeIf(v -> v.semNoticias > 60 && v.entidade != euMesmo);
        TODAS.values().forEach(VisaoLutador::tick);
    }

    static void limpar() {
        TODAS.clear();
    }
}
