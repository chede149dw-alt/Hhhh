package br.chede.sinopartido.core;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.SinoPartido;
import br.chede.sinopartido.item.ReliquiaItem;
import net.minecraft.core.component.DataComponents;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.ItemStack;

/** Evolução das relíquias: quatro têmperas e refino de +0 a +10. */
public final class Tempera {
    private Tempera() {}
    public static final int JURADA = 0, SONANTE = 1, VEIO = 2, CADENTE = 3, REFINO_MAX = 10;
    private static final double[] DANO = {0, 2.5, 5.5, 9.5};
    public static final int[] NIVEL = {0, 6, 14, 22}, PRECO = {0, 30, 80, 175};

    public static int de(ItemStack s) { return Math.clamp(s.getOrDefault(Registros.TEMPERA, 0), 0, 3); }
    public static int refino(ItemStack s) { return Math.clamp(s.getOrDefault(Registros.REFINO, 0), 0, REFINO_MAX); }
    /** Multiplicador para flechas, que não usam o atributo de dano. */
    public static float arco(ItemStack s) { return (float) (1 + DANO[de(s)] * 0.09 + refino(s) * 0.04); }

    public static void aplicar(ItemStack s, int tempera, int refino) {
        if (!(s.getItem() instanceof ReliquiaItem r)) return;
        s.set(Registros.TEMPERA, tempera); s.set(Registros.REFINO, refino);
        s.set(DataComponents.ATTRIBUTE_MODIFIERS, r.atributosDe(DANO[tempera] + refino * 0.5));
    }

    public static ItemStack[] custo(int t) {
        return switch (t) {
            case SONANTE -> new ItemStack[]{new ItemStack(Registros.LINGOTE_SONANTE, 8)};
            case VEIO -> new ItemStack[]{new ItemStack(Registros.ESTILHACO_VEIO, 16), new ItemStack(Registros.ESSENCIA, 6), new ItemStack(Registros.FRAGMENTO, 1)};
            default -> new ItemStack[]{new ItemStack(Registros.LINGOTE_CADENTE, 6), new ItemStack(Registros.FRAGMENTO, 2)};
        };
    }
    public static int precoRefino(int atual) { return 8 + atual * 6; }
    public static double chanceRefino(int atual) { return atual < 4 ? 1 : Math.max(0.35, 1 - (atual - 3) * 0.1); }

    /** Nome próprio de cada forma. */
    public static Component nome(ItemStack s, Juramento j) {
        int t = de(s), r = refino(s);
        Component n = t == 0 ? Component.translatable(s.getItem().getDescriptionId()) : Component.translatable("reliquia." + SinoPartido.ID + "." + j.id + "." + t);
        Forma f = Forma.de(s);
        if (f != null) n = n.copy().append(" · ").append(f.nome());
        return r == 0 ? n : n.copy().append(" +" + r);
    }
}
