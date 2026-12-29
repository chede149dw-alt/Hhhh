package br.chede.sinopartido.bloco;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.core.Progresso;
import br.chede.sinopartido.horda.Horda;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;

/** Ampulheta das badaladas: mostra o que vem aí e, agachando, muda a dificuldade das hordas do mundo. */
public class Ampulheta extends Block {
    private static final VoxelShape FORMA = box(2, 0, 2, 14, 16, 14);
    public Ampulheta(Properties p) { super(p); }
    @Override protected VoxelShape getShape(BlockState s, BlockGetter l, BlockPos p, CollisionContext c) { return FORMA; }
    @Override protected InteractionResult useWithoutItem(BlockState s, Level w, BlockPos p, Player q, BlockHitResult h) {
        if (!(w instanceof ServerLevel l) || !(q instanceof ServerPlayer j) || !Progresso.de(j).temJuramento()) return InteractionResult.sidedSuccess(w.isClientSide);
        Horda.Estado e = Horda.estado(l.getServer());
        if (j.isShiftKeyDown()) {
            if (Horda.ativa()) { j.displayClientMessage(Component.translatable("msg.sinopartido.ampulheta_nao"), true); return InteractionResult.CONSUME; }
            e.dificuldade = (e.dificuldade + 1) % 4; e.setDirty(); Component n = Component.translatable("dificuldade.sinopartido." + e.dificuldade);
            for (ServerPlayer o : l.getServer().getPlayerList().getPlayers()) o.sendSystemMessage(Component.translatable("msg.sinopartido.dificuldade", j.getDisplayName(), n, Component.translatable("dificuldade.sinopartido." + e.dificuldade + ".desc")).withStyle(ChatFormatting.GOLD));
            Fx.onda(l, Vec3.atCenterOf(p), 0.3, new int[]{0x7FC84A, 0xF2D35B, 0xFF7A2E, 0xC82A4A}[e.dificuldade], 40); l.playSound(null, p, Registros.SOM_BADALADA, SoundSource.BLOCKS, 0.7f, 1.4f - e.dificuldade * 0.25f); return InteractionResult.CONSUME;
        }
        j.sendSystemMessage(Component.translatable("msg.sinopartido.ampulheta", e.numero + 1, e.faltam / 1200, Component.translatable("horda.sinopartido.tema." + Horda.Tema.da(e.numero + 1).id()), Component.translatable("dificuldade.sinopartido." + e.dificuldade)).withStyle(ChatFormatting.AQUA));
        return InteractionResult.CONSUME;
    }
}
