package br.chede.sinopartido.bloco;

import br.chede.sinopartido.Registros;
import net.minecraft.core.BlockPos;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.ItemInteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.BlockHitResult;

/** Porta do salão do chefe. Só a Chave Partida, ganha na masmorra, abre. */
public class PortaTrancada extends Block {
    public PortaTrancada(Properties p) { super(p); }
    @Override protected ItemInteractionResult useItemOn(ItemStack i, BlockState s, Level l, BlockPos p, Player j, InteractionHand m, BlockHitResult h) {
        if (l.isClientSide) return ItemInteractionResult.SUCCESS;
        if (!i.is(Registros.CHAVE_PARTIDA)) { if (m == InteractionHand.MAIN_HAND) { j.displayClientMessage(Component.translatable("msg.sinopartido.porta_trancada"), true); l.playSound(null, p, SoundEvents.CHAIN_PLACE, SoundSource.BLOCKS, 1f, 0.6f); } return ItemInteractionResult.CONSUME; }
        i.consume(1, j); for (BlockPos q : BlockPos.betweenClosed(p.offset(-3, -3, -3), p.offset(3, 3, 3))) if (l.getBlockState(q).is(this)) ((ServerLevel) l).destroyBlock(q, false);
        l.playSound(null, p, SoundEvents.VAULT_OPEN_SHUTTER, SoundSource.BLOCKS, 1.6f, 0.7f); return ItemInteractionResult.CONSUME;
    }
}
