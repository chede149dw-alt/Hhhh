package br.chede.sinopartido.item;

import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.core.Progresso;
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

/** 0 = vida, 1 = mana. */
public class ElixirItem extends Item {
    private final int tipo;
    public ElixirItem(int tipo) { super(new Properties().stacksTo(16)); this.tipo = tipo; }

    @Override public UseAnim getUseAnimation(ItemStack s) { return UseAnim.DRINK; }
    @Override public int getUseDuration(ItemStack s, LivingEntity e) { return 20; }
    @Override public InteractionResultHolder<ItemStack> use(Level l, Player j, InteractionHand m) { return ItemUtils.startUsingInstantly(l, j, m); }

    @Override public ItemStack finishUsingItem(ItemStack s, Level l, LivingEntity e) {
        if (e instanceof ServerPlayer j) {
            Dados d = Progresso.de(j);
            if (tipo == 0) j.heal(8 + j.getMaxHealth() * 0.2f);
            else if (tipo == 1) { d.mana = Math.min(d.manaMax(), d.mana + 50 + d.manaMax() * 0.2f); d.sujo = true; }
            else if (tipo == 2) j.addEffect(new net.minecraft.world.effect.MobEffectInstance(br.chede.sinopartido.Registros.FURIA, 900, 1));
            else if (tipo == 3) { j.addEffect(new net.minecraft.world.effect.MobEffectInstance(net.minecraft.world.effect.MobEffects.DAMAGE_RESISTANCE, 900, 1)); j.addEffect(new net.minecraft.world.effect.MobEffectInstance(net.minecraft.world.effect.MobEffects.ABSORPTION, 900, 1)); }
            else { for (var x : java.util.List.copyOf(j.getActiveEffects())) if (!x.getEffect().value().isBeneficial()) j.removeEffect(x.getEffect()); d.rachadura = Math.max(0, d.rachadura - 25); Progresso.aplicarAtributos(j, d); d.sujo = true; }
            s.consume(1, j);
        }
        return s;
    }

    @Override public void appendHoverText(ItemStack s, TooltipContext c, List<Component> t, TooltipFlag f) {
        t.add(Component.translatable("dica.sinopartido.elixir." + tipo).withStyle(ChatFormatting.GRAY));
    }
}
