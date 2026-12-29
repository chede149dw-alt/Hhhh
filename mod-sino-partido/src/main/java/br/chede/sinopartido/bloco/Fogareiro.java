package br.chede.sinopartido.bloco;

import br.chede.sinopartido.Registros;
import com.mojang.serialization.MapCodec;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.ItemInteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.BaseEntityBlock;
import net.minecraft.world.level.block.RenderShape;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.entity.BlockEntityTicker;
import net.minecraft.world.level.block.entity.BlockEntityType;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;
import org.jetbrains.annotations.Nullable;

/** Fogareiro: clique com ingredientes para pôr na panela, com a mão vazia para acender, agachado para tirar tudo. */
public class Fogareiro extends BaseEntityBlock {
    public static final MapCodec<Fogareiro> CODEC = simpleCodec(Fogareiro::new); private static final VoxelShape FORMA = box(1, 0, 1, 15, 13, 15);
    public Fogareiro(Properties p) { super(p); }
    @Override protected MapCodec<? extends BaseEntityBlock> codec() { return CODEC; }
    @Override protected RenderShape getRenderShape(BlockState s) { return RenderShape.MODEL; }
    @Override protected VoxelShape getShape(BlockState s, BlockGetter l, BlockPos p, CollisionContext c) { return FORMA; }
    @Override public BlockEntity newBlockEntity(BlockPos p, BlockState s) { return new FogareiroEntidade(p, s); }
    @Override public @Nullable <T extends BlockEntity> BlockEntityTicker<T> getTicker(Level l, BlockState s, BlockEntityType<T> t) { return l.isClientSide ? null : createTickerHelper(t, Registros.FOGAREIRO_ENTIDADE, FogareiroEntidade::tick); }
    @Override protected ItemInteractionResult useItemOn(ItemStack i, BlockState s, Level l, BlockPos p, Player j, InteractionHand m, BlockHitResult h) {
        if (i.isEmpty() || !FogareiroEntidade.ingrediente(i)) return ItemInteractionResult.PASS_TO_DEFAULT_BLOCK_INTERACTION;
        if (j instanceof ServerPlayer q && l.getBlockEntity(p) instanceof FogareiroEntidade e) e.por(q, i); return ItemInteractionResult.sidedSuccess(l.isClientSide);
    }
    @Override protected InteractionResult useWithoutItem(BlockState s, Level l, BlockPos p, Player j, BlockHitResult h) {
        if (j instanceof ServerPlayer q && l.getBlockEntity(p) instanceof FogareiroEntidade e) { if (j.isSecondaryUseActive()) e.devolver(); else e.acender(q); } return InteractionResult.sidedSuccess(l.isClientSide);
    }
    @Override protected void onRemove(BlockState a, Level l, BlockPos p, BlockState b, boolean m) { if (!a.is(b.getBlock()) && l.getBlockEntity(p) instanceof FogareiroEntidade e) e.devolver(); super.onRemove(a, l, p, b, m); }
}
