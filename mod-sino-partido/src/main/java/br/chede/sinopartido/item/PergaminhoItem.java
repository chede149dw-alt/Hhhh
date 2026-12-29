package br.chede.sinopartido.item;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.core.Dados;
import br.chede.sinopartido.core.Progresso;
import br.chede.sinopartido.magia.Feitico;
import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.level.Level;

import java.util.List;

/** Ensina um feitiço. */
public class PergaminhoItem extends Item {
    public PergaminhoItem(Properties p) { super(p); }

    public static ItemStack de(Feitico f) {
        ItemStack s = new ItemStack(Registros.PERGAMINHO);
        s.set(Registros.FEITICO, f.ordinal());
        return s;
    }

    private static Feitico feitico(ItemStack s) { return Feitico.de(s.getOrDefault(Registros.FEITICO, 0)); }

    @Override public Component getName(ItemStack s) { return Component.translatable("item.sinopartido.pergaminho.de", feitico(s).nome()); }

    @Override public InteractionResultHolder<ItemStack> use(Level l, Player p, InteractionHand m) {
        ItemStack s = p.getItemInHand(m);
        if (!(p instanceof ServerPlayer j)) return InteractionResultHolder.success(s);
        Dados d = Progresso.de(j);
        Feitico f = feitico(s);
        if (!d.temJuramento()) return InteractionResultHolder.fail(s);
        if (d.sabe(f.ordinal())) { j.displayClientMessage(Component.translatable("msg.sinopartido.ja_sabe"), true); return InteractionResultHolder.fail(s); }
        if (d.nivel < f.nivel) { j.displayClientMessage(Component.translatable("msg.sinopartido.precisa_nivel", f.nivel), true); return InteractionResultHolder.fail(s); }
        d.feiticos |= f.bit(); d.sujo = true;
        s.consume(1, j);
        j.sendSystemMessage(Component.translatable("msg.sinopartido.aprendeu", f.nome(), f.palavras).withStyle(ChatFormatting.AQUA));
        l.playSound(null, j.blockPosition(), Registros.SOM_CONJURA, j.getSoundSource(), 1f, 1.3f);
        return InteractionResultHolder.consume(s);
    }

    @Override public void appendHoverText(ItemStack s, TooltipContext c, List<Component> t, TooltipFlag fl) {
        Feitico f = feitico(s);
        t.add(Component.literal("« " + f.palavras + " »").withColor(f.cor));
        t.add(f.descricao().withStyle(ChatFormatting.GRAY));
        t.add(Component.translatable("dica.sinopartido.nivel", f.nivel).withStyle(ChatFormatting.DARK_GRAY));
    }
}
