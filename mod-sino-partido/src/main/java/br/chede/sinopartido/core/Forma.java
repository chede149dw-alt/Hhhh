package br.chede.sinopartido.core;

import br.chede.sinopartido.Registros;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;

import java.util.Locale;
import java.util.function.Supplier;

/**
 * Formas secretas das relíquias. Cada uma responde a um material que o jogador precisa descobrir.
 * Usar a forma enche o domínio; em 100, o dom dela fica para sempre, mesmo com outra forma na mão.
 */
public enum Forma {
    CASCA(() -> Items.OAK_LOG, 32, 1, 0, 0x8A6A42), BRASEIRO(() -> Items.BLAZE_POWDER, 6, 8, 1, 0xFF7A2E), GEADA(() -> Items.PACKED_ICE, 12, 4, 0, 0x9FE4FF), CORAL(() -> Items.PRISMARINE_SHARD, 10, 8, 1, 0x3FC8B8),
    TEAR(() -> Items.STRING, 24, 3, 0, 0xE8E0F4), OSSADA(() -> Items.BONE, 24, 3, 0, 0xE0D4B4), COLMEIA(() -> Items.HONEYCOMB, 8, 5, 0, 0xF0B030), TROVAO(() -> Items.COPPER_INGOT, 24, 7, 1, 0x7AB8FF),
    PRISMA(() -> Items.AMETHYST_SHARD, 16, 6, 1, 0xC08AF0), VAZIO(() -> Items.ENDER_PEARL, 8, 12, 1, 0x3F6F6A), ABISMO(() -> Items.ECHO_SHARD, 2, 16, 2, 0x1FA0B8), SOLAR(() -> Items.GLOWSTONE_DUST, 32, 10, 1, 0xFFE27A),
    FERA(() -> Items.RABBIT_FOOT, 2, 5, 1, 0xD8842E), TITA(() -> Registros.FRAGMENTO, 4, 18, 3, 0xD8A83E), RACHADA(() -> Registros.ESSENCIA, 32, 14, 3, 0xB02A4A), AUREOLA(() -> Items.GOLDEN_APPLE, 3, 15, 3, 0xFFF4C8);

    public static final int MESTRE = 100;
    private final Supplier<Item> item;
    public final int quanto, nivel, raridade, cor; // raridade: 0 comum, 1 rara, 2 épica, 3 lendária

    Forma(Supplier<Item> item, int quanto, int nivel, int raridade, int cor) { this.item = item; this.quanto = quanto; this.nivel = nivel; this.raridade = raridade; this.cor = cor; }

    public Item item() { return item.get(); }
    public int bit() { return 1 << ordinal(); }
    public String id() { return name().toLowerCase(Locale.ROOT); }
    public Component nome() { return Component.translatable("forma.sinopartido." + id()); }
    public Component efeito() { return Component.translatable("forma.sinopartido." + id() + ".efeito"); }
    public Component dom() { return Component.translatable("forma.sinopartido." + id() + ".dom"); }
    public Component pista() { return Component.translatable("forma.sinopartido." + id() + ".pista"); }

    /** Forma em uso numa relíquia, ou null. */
    public static Forma de(ItemStack s) { int i = s.getOrDefault(Registros.FORMA, 0) - 1; return i >= 0 && i < values().length ? values()[i] : null; }
}
