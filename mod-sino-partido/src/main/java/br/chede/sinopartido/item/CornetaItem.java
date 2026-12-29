package br.chede.sinopartido.item;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.horda.Horda;
import br.chede.sinopartido.mundo.Eventos;
import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.*;
import net.minecraft.world.level.Level;

import java.util.List;

/** Chama encrenca de propósito: usar abre uma fenda errante; agachado, adianta a próxima badalada. */
public class CornetaItem extends Item {
    public CornetaItem() { super(new Properties().stacksTo(8).rarity(Rarity.RARE)); }
    @Override public InteractionResultHolder<ItemStack> use(Level l, Player p, InteractionHand m) {
        ItemStack s = p.getItemInHand(m);
        if (!(p instanceof ServerPlayer j)) return InteractionResultHolder.success(s);
        if (l.dimension() != Level.OVERWORLD || Horda.ativa() || l.getDifficulty() == net.minecraft.world.Difficulty.PEACEFUL) { j.displayClientMessage(Component.translatable("msg.sinopartido.altar_nao"), true); return InteractionResultHolder.fail(s); }
        l.playSound(null, j.blockPosition(), Registros.SOM_RUGIDO, j.getSoundSource(), 1.5f, 1.8f);
        if (j.isShiftKeyDown()) Horda.comecar(j.server); else if (!Eventos.abrirErrante(j)) return InteractionResultHolder.fail(s);
        s.consume(1, j); j.getCooldowns().addCooldown(this, 200);
        return InteractionResultHolder.consume(s);
    }
    @Override public void appendHoverText(ItemStack s, TooltipContext c, List<Component> t, TooltipFlag f) { t.add(Component.translatable("dica.sinopartido.corneta").withStyle(ChatFormatting.GRAY)); }
}
