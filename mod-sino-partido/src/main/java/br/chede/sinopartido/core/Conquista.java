package br.chede.sinopartido.core;

import br.chede.sinopartido.SinoPartido;
import br.chede.sinopartido.entidade.TipoChefe;
import br.chede.sinopartido.entidade.TipoMonstro;
import net.minecraft.advancements.AdvancementHolder;
import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.MutableComponent;
import net.minecraft.server.level.ServerPlayer;

import java.util.Locale;
import java.util.UUID;
import java.util.function.Function;
import java.util.function.Predicate;

/** Conquistas do mod. As que têm título deixam o jogador usá-lo ao lado do nome. */
public enum Conquista {
    JURAMENTO(false, Dados::temJuramento), NIVEL_10(true, d -> d.nivel >= 10), NIVEL_30(true, d -> d.nivel >= 30), NIVEL_60(true, d -> d.nivel >= 60), BADALADA(false, d -> d.badaladas >= 1), DEZ_BADALADAS(true, d -> d.badaladas >= 10),
    ARAUTOS(true, d -> Integer.bitCount(d.fragmentos & 15) == 4), TITA(true, d -> venceu(d, TipoChefe.MAPINGUARI)), MASMORRA(false, d -> d.masmorras >= 1), GUARDIOES(true, d -> venceu(d, TipoChefe.OSSAMENTA) && venceu(d, TipoChefe.ORACULO) && venceu(d, TipoChefe.FORNALHA) && venceu(d, TipoChefe.CUPINZEIRA)),
    REVERSO(true, d -> venceu(d, TipoChefe.REVERSO)), LIBERTO(false, d -> d.libertos >= 1), LIBERTADOR(true, d -> d.libertos >= 10), HISTORIA(true, d -> d.fim != 0), BESTIARIO(true, d -> { for (TipoMonstro t : TipoMonstro.values()) if (d.abates[t.ordinal()] == 0) return false; return true; }),
    FORMA(false, d -> d.formas != 0), TODAS_FORMAS(true, d -> Integer.bitCount(d.formas) >= Forma.values().length), PRATO(false, d -> d.receitas != 0), CHEF(true, d -> Integer.bitCount(d.receitas) >= Receita.values().length), MUNDOS(true, d -> (d.mundos & 7) == 7), NAUFRAGA(true, d -> venceu(d, TipoChefe.NAUFRAGA)), PATENTE(true, d -> Profissao.patente(d) >= 4), MESTRE(true, d -> { for (Profissao p : Profissao.values()) if (p.nivel(d) >= Profissao.MAX) return true; return false; });

    public final boolean titulo; private final Predicate<Dados> quando;
    Conquista(boolean t, Predicate<Dados> q) { titulo = t; quando = q; }
    private static boolean venceu(Dados d, TipoChefe t) { return (d.fragmentos & 1 << t.ordinal()) != 0; }
    public String id() { return name().toLowerCase(Locale.ROOT); }
    public boolean tem(Dados d) { return quando.test(d); }
    public MutableComponent nomeTitulo() { return Component.translatable("titulo.sinopartido." + id()); }
    public static Conquista de(int i) { return i >= 0 && i < values().length ? values()[i] : null; }

    /** Confere de tempos em tempos; o próprio jogo guarda o que já foi dado. */
    public static void conferir(ServerPlayer j, Dados d) {
        for (Conquista c : values()) if (c.tem(d)) { AdvancementHolder a = j.server.getAdvancements().get(SinoPartido.id("sino/" + c.id())); if (a != null && !j.getAdvancements().getOrStartProgress(a).isDone()) j.getAdvancements().award(a, "feito"); }
    }
    public static void escolher(ServerPlayer j, Dados d, int i) { Conquista c = de(i); if (c != null && (!c.titulo || !c.tem(d))) return; d.titulo = c == null || d.titulo == i ? -1 : i; d.sujo = true; Progresso.aparencia(j, d); }

    /** No cliente, quem sabe o título de cada pessoa é o espelho que o servidor mandou. */
    public static Function<UUID, Integer> NO_CLIENTE = u -> -1;
}
