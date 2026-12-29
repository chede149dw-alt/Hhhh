package br.chede.sinopartido.bloco;

import br.chede.sinopartido.magia.Fx;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LevelAccessor;
import net.minecraft.world.level.LevelReader;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.VoxelShape;

/** Cristal que brota onde o veio do dragão é forte. */
public class CristalVeio extends Block {
    private static final VoxelShape FORMA = box(3, 0, 3, 13, 14, 13);
    public CristalVeio(Properties p) { super(p); }
    @Override protected VoxelShape getShape(BlockState s, BlockGetter l, BlockPos p, CollisionContext c) { return FORMA; }
    @Override protected boolean canSurvive(BlockState s, LevelReader l, BlockPos p) { return l.getBlockState(p.below()).isFaceSturdy(l, p.below(), Direction.UP); }
    @Override protected BlockState updateShape(BlockState s, Direction d, BlockState o, LevelAccessor l, BlockPos p, BlockPos q) { return d == Direction.DOWN && !canSurvive(s, l, p) ? Blocks.AIR.defaultBlockState() : super.updateShape(s, d, o, l, p, q); }
    @Override public void animateTick(BlockState s, Level l, BlockPos p, RandomSource r) { if (r.nextInt(3) == 0) l.addParticle(Fx.cor(0x5FF0D0), p.getX() + 0.2 + r.nextDouble() * 0.6, p.getY() + 0.3 + r.nextDouble() * 0.6, p.getZ() + 0.2 + r.nextDouble() * 0.6, 0, 0.02, 0); }
}
