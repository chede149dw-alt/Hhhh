package br.chede.sinopartido.core;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.entidade.Companheiro;
import net.minecraft.network.chat.Component;
import net.minecraft.network.chat.MutableComponent;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.tags.DamageTypeTags;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.damagesource.DamageTypes;

import java.util.Locale;

/** Tipos de dano. Os sete primeiros são as escolas de magia e das runas; o último é o golpe comum de arma. */
public enum Elemento {
    BRASA(0xFF7A2E), MARE(0x5AC8F5), VENTO(0xCFF5E7), RAIZ(0x7FA650), ECO(0xF2D35B), PENUMBRA(0x9A5FD0), VEIO(0x4FF0C8), LAMINA(0xC8D0DC);
    public final int cor;
    Elemento(int cor) { this.cor = cor; }
    public MutableComponent nome() { return Component.translatable("elemento.sinopartido." + name().toLowerCase(Locale.ROOT)).withColor(cor); }
    public static Elemento daEscola(String e) { return valueOf(e.toUpperCase(Locale.ROOT)); }

    /** Descobre o elemento de um dano: magia usa a escola do último feitiço, arma usa a runa engastada. */
    public static Elemento de(DamageSource s) {
        boolean magia = s.is(DamageTypes.INDIRECT_MAGIC) || s.is(DamageTypes.MAGIC);
        if (s.getEntity() instanceof Companheiro c) return magia ? c.ultimaEscola : LAMINA;
        if (s.getEntity() instanceof ServerPlayer j) {
            if (magia) return Progresso.de(j).ultimaEscola;
            return switch (j.getMainHandItem().getOrDefault(Registros.RUNA, 0)) { case 1 -> BRASA; case 2 -> MARE; case 3 -> PENUMBRA; case 4 -> VEIO; default -> LAMINA; };
        }
        return s.is(DamageTypeTags.IS_FIRE) ? BRASA : null;
    }
}
