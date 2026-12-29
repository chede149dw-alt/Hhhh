package br.chede.sinopartido.bloco;

import br.chede.sinopartido.Registros;
import com.mojang.serialization.MapCodec;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.BaseEntityBlock;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.RenderShape;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.entity.BlockEntityTicker;
import net.minecraft.world.level.block.entity.BlockEntityType;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.phys.BlockHitResult;
import org.jetbrains.annotations.Nullable;

/** Selo no chão de cada sala. A cor mostra o estado: roxo espera, vermelho luta, dourado vencido. */
public class Selo extends BaseEntityBlock {
    public static final IntegerProperty ESTADO = IntegerProperty.create("estado", 0, 2);
    public static final MapCodec<Selo> CODEC = simpleCodec(Selo::new);
    public Selo(Properties p) { super(p); registerDefaultState(stateDefinition.any().setValue(ESTADO, 0)); }
    @Override protected MapCodec<? extends BaseEntityBlock> codec() { return CODEC; }
    @Override protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> b) { b.add(ESTADO); }
    @Override protected RenderShape getRenderShape(BlockState s) { return RenderShape.MODEL; }
    @Override public BlockEntity newBlockEntity(BlockPos p, BlockState s) { return new SeloEntidade(p, s); }
    @Override public @Nullable <T extends BlockEntity> BlockEntityTicker<T> getTicker(Level l, BlockState s, BlockEntityType<T> t) { return l.isClientSide ? null : createTickerHelper(t, Registros.SELO_ENTIDADE, SeloEntidade::tick); }
    @Override protected InteractionResult useWithoutItem(BlockState s, Level l, BlockPos p, Player j, BlockHitResult h) {
        if (j instanceof ServerPlayer q && l.getBlockEntity(p) instanceof SeloEntidade e) e.usar(q); return InteractionResult.sidedSuccess(l.isClientSide);
    }
}
