package br.chede.sinopartido.bloco;

import br.chede.sinopartido.magia.Fx;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;

/** Sineta afinada: quatro cores, quatro notas. */
public class Sineta extends Block {
    public static final IntegerProperty NOTA = IntegerProperty.create("nota", 0, 3);
    private static final VoxelShape FORMA = box(3, 0, 3, 13, 15, 13);
    private static final float[] TOM = {0.7f, 0.94f, 1.19f, 1.41f};
    public Sineta(Properties p) { super(p); registerDefaultState(stateDefinition.any().setValue(NOTA, 0)); }
    @Override protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> b) { b.add(NOTA); }
    @Override protected VoxelShape getShape(BlockState s, BlockGetter l, BlockPos p, CollisionContext c) { return FORMA; }
    public static void tinir(ServerLevel l, BlockPos p, int n) { l.playSound(null, p, SoundEvents.NOTE_BLOCK_BELL.value(), SoundSource.BLOCKS, 2f, TOM[n]); Vec3 c = Vec3.atCenterOf(p); Fx.onda(l, c, 0.18, SeloEntidade.CORES[n], 18); Fx.coluna(l, Vec3.atBottomCenterOf(p), 3, SeloEntidade.CORES[n], 40); }
    @Override protected InteractionResult useWithoutItem(BlockState s, Level w, BlockPos p, Player j, BlockHitResult h) {
        if (w instanceof ServerLevel l && j instanceof ServerPlayer q) {
            SeloEntidade e = null; for (BlockPos k : BlockPos.betweenClosed(p.offset(-5, -2, -5), p.offset(5, 1, 5))) if (l.getBlockEntity(k) instanceof SeloEntidade x) { e = x; break; }
            if (e != null && e.tocando()) return InteractionResult.CONSUME;
            tinir(l, p, s.getValue(NOTA)); if (e != null) e.nota(q, s.getValue(NOTA));
        }
        return InteractionResult.sidedSuccess(w.isClientSide);
    }
}
