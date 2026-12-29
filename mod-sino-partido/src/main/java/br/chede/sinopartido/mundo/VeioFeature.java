package br.chede.sinopartido.mundo;

import br.chede.sinopartido.Registros;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.tags.BlockTags;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.WorldGenLevel;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.levelgen.Heightmap;
import net.minecraft.world.level.levelgen.feature.Feature;
import net.minecraft.world.level.levelgen.feature.FeaturePlaceContext;
import net.minecraft.world.level.levelgen.feature.configurations.NoneFeatureConfiguration;

/** Afloramentos de rocha e cristal ao longo dos veios, na superfície e nas cavernas. */
public class VeioFeature extends Feature<NoneFeatureConfiguration> {
    public VeioFeature() { super(NoneFeatureConfiguration.CODEC); }

    @Override public boolean place(FeaturePlaceContext<NoneFeatureConfiguration> c) {
        WorldGenLevel l = c.level(); RandomSource r = c.random(); boolean algum = false; boolean avesso = Avesso.Destino.onde(l.getLevel()) != null;
        for (int i = 0; i < 3; i++) {
            int x = c.origin().getX() + r.nextInt(16), z = c.origin().getZ() + r.nextInt(16);
            float f = avesso ? 0.75f : Veio.intensidade(l.getSeed(), x, z);
            if (f < 0.45f || r.nextFloat() > f * 0.6f) continue;
            BlockPos topo = l.getHeightmapPos(Heightmap.Types.OCEAN_FLOOR_WG, new BlockPos(x, 0, z));
            if (l.getFluidState(topo).isEmpty()) algum |= mancha(l, r, topo.below(), f);
        }
        for (int i = 0; i < 10; i++) {
            int x = c.origin().getX() + r.nextInt(16), z = c.origin().getZ() + r.nextInt(16);
            if (!avesso && Veio.intensidade(l.getSeed(), x, z) < 0.4f) continue;
            BlockPos.MutableBlockPos p = new BlockPos.MutableBlockPos(x, l.getMinBuildHeight() + 10 + r.nextInt(100), z);
            for (int k = 0; k < 14; k++, p.move(Direction.DOWN)) if (l.isEmptyBlock(p) && l.getBlockState(p.below()).is(BlockTags.BASE_STONE_OVERWORLD)) { algum |= mancha(l, r, p.below(), 0.9f); break; }
        }
        return algum;
    }

    private boolean mancha(WorldGenLevel l, RandomSource r, BlockPos c, float f) {
        BlockState rocha = Registros.ROCHA_VEIO.defaultBlockState(), cristal = Registros.CRISTAL_VEIO.defaultBlockState();
        boolean ok = false; int raio = 1 + r.nextInt(2);
        for (BlockPos p : BlockPos.betweenClosed(c.offset(-raio, -1, -raio), c.offset(raio, 1, raio))) {
            if (p.distSqr(c) > raio * raio + 1 || r.nextInt(4) == 0) continue;
            BlockState s = l.getBlockState(p);
            if (!s.is(BlockTags.BASE_STONE_OVERWORLD) && !s.is(BlockTags.DIRT) && !s.is(BlockTags.SAND) && !s.is(BlockTags.TERRACOTTA)) continue;
            l.setBlock(p, rocha, 2); ok = true;
            BlockPos a = p.above();
            if (l.isEmptyBlock(a) && r.nextFloat() < 0.35f + f * 0.25f) l.setBlock(a, cristal, 2);
        }
        return ok;
    }
}
