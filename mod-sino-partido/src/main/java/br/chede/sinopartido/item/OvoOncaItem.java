package br.chede.sinopartido.item;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.entidade.Onca;
import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.item.*;
import net.minecraft.world.item.context.UseOnContext;
import net.minecraft.world.phys.Vec3;

import java.util.List;

/** Choca na hora em chão quente (fogueira, magma ou fornalha por perto). */
public class OvoOncaItem extends Item {
    public OvoOncaItem() { super(new Properties().stacksTo(1).rarity(Rarity.RARE)); }
    @Override public InteractionResult useOn(UseOnContext c) {
        if (!(c.getLevel() instanceof ServerLevel l) || c.getPlayer() == null) return InteractionResult.SUCCESS;
        boolean quente = net.minecraft.core.BlockPos.betweenClosedStream(c.getClickedPos().offset(-2, -1, -2), c.getClickedPos().offset(2, 2, 2)).anyMatch(p -> { var s = l.getBlockState(p); return s.is(net.minecraft.tags.BlockTags.CAMPFIRES) || s.is(net.minecraft.world.level.block.Blocks.MAGMA_BLOCK) || s.is(net.minecraft.world.level.block.Blocks.LAVA) || s.is(net.minecraft.world.level.block.Blocks.FIRE); });
        if (!quente) { c.getPlayer().displayClientMessage(Component.translatable("msg.sinopartido.ovo_frio"), true); return InteractionResult.FAIL; }
        Onca o = Registros.ONCA.create(l);
        if (o == null) return InteractionResult.FAIL;
        Vec3 v = Vec3.atBottomCenterOf(c.getClickedPos().relative(c.getClickedFace())); o.moveTo(v.x, v.y, v.z, 0, 0); o.tame(c.getPlayer()); o.crescer(0); l.addFreshEntity(o);
        br.chede.sinopartido.magia.Fx.onda(l, v.add(0, 0.3, 0), 0.2, 0xFF8A3A, 30); l.playSound(null, c.getClickedPos(), net.minecraft.sounds.SoundEvents.TURTLE_EGG_HATCH, net.minecraft.sounds.SoundSource.NEUTRAL, 1.2f, 0.8f);
        c.getItemInHand().consume(1, c.getPlayer());
        return InteractionResult.CONSUME;
    }
    @Override public void appendHoverText(ItemStack s, TooltipContext c, List<Component> t, TooltipFlag f) { t.add(Component.translatable("dica.sinopartido.ovo_onca").withStyle(ChatFormatting.GRAY)); }
}
