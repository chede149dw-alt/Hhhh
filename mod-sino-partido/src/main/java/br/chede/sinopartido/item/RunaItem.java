package br.chede.sinopartido.item;

import br.chede.sinopartido.Registros;
import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Rarity;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.level.Level;

import java.util.List;

/** Encaixa um efeito na relíquia que estiver no inventário. A runa anterior volta para o jogador. */
public class RunaItem extends Item {
    private final int tipo;
    public RunaItem(int tipo) { super(new Properties().stacksTo(16).rarity(Rarity.RARE)); this.tipo = tipo; }

    public static Item doTipo(int t) {
        return switch (t) { case 1 -> Registros.RUNA_BRASA; case 2 -> Registros.RUNA_MARE; case 3 -> Registros.RUNA_PENUMBRA; default -> Registros.RUNA_VEIO; };
    }

    @Override public InteractionResultHolder<ItemStack> use(Level l, Player j, InteractionHand m) {
        ItemStack runa = j.getItemInHand(m);
        for (int i = 0; i < j.getInventory().getContainerSize(); i++) {
            ItemStack s = j.getInventory().getItem(i);
            if (!(s.getItem() instanceof ReliquiaItem)) continue;
            int antiga = s.getOrDefault(Registros.RUNA, 0);
            if (antiga == tipo) return InteractionResultHolder.fail(runa);
            if (!l.isClientSide) {
                s.set(Registros.RUNA, tipo);
                runa.consume(1, j);
                if (antiga != 0) j.getInventory().placeItemBackInInventory(new ItemStack(doTipo(antiga)));
                l.playSound(null, j.blockPosition(), SoundEvents.SMITHING_TABLE_USE, j.getSoundSource(), 1f, 1.2f);
                j.displayClientMessage(Component.translatable("msg.sinopartido.runa", getDescription()), true);
            }
            return InteractionResultHolder.sidedSuccess(runa, l.isClientSide);
        }
        return InteractionResultHolder.pass(runa);
    }

    @Override public void appendHoverText(ItemStack s, TooltipContext c, List<Component> t, TooltipFlag f) {
        t.add(Component.translatable("dica.sinopartido.runa." + tipo).withStyle(ChatFormatting.LIGHT_PURPLE));
        t.add(Component.translatable("dica.sinopartido.runa_uso").withStyle(ChatFormatting.GRAY));
    }
}
