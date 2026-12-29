package br.chede.sinopartido.item;

import br.chede.sinopartido.mundo.Avesso;
import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.*;
import net.minecraft.world.level.Level;

import java.util.List;

/** Segure para rasgar a passagem entre o mundo e o Avesso. */
public class ChaveItem extends Item {
    public ChaveItem() { super(new Properties().stacksTo(1).rarity(Rarity.EPIC).fireResistant()); }
    @Override public UseAnim getUseAnimation(ItemStack s) { return UseAnim.SPEAR; }
    @Override public int getUseDuration(ItemStack s, LivingEntity e) { return 50; }
    @Override public InteractionResultHolder<ItemStack> use(Level l, Player j, InteractionHand m) { return ItemUtils.startUsingInstantly(l, j, m); }
    @Override public ItemStack finishUsingItem(ItemStack s, Level l, LivingEntity e) { if (e instanceof ServerPlayer j) { Avesso.atravessar(j); j.getCooldowns().addCooldown(this, 200); } return s; }
    @Override public void appendHoverText(ItemStack s, TooltipContext c, List<Component> t, TooltipFlag f) { t.add(Component.translatable("dica.sinopartido.chave").withStyle(ChatFormatting.GRAY)); }
}
