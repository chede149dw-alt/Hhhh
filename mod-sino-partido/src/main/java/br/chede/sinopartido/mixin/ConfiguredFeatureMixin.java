package br.chede.sinopartido.mixin;

import br.chede.sinopartido.mundo.LugarStructure;
import br.chede.sinopartido.mundo.VeioFeature;
import net.minecraft.core.BlockPos;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.WorldGenLevel;
import net.minecraft.world.level.chunk.ChunkGenerator;
import net.minecraft.world.level.levelgen.feature.*;
import net.minecraft.world.level.levelgen.structure.Structure;
import org.spongepowered.asm.mixin.Final;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/** Impede que árvores, bambus, cipós e cogumelos gigantes nasçam dentro das cidades do mod. */
@Mixin(ConfiguredFeature.class)
abstract class ConfiguredFeatureMixin {
    @Shadow @Final private Feature<?> feature;

    @Inject(method = "place", at = @At("HEAD"), cancellable = true)
    private void sinopartido$pouparCidades(WorldGenLevel l, ChunkGenerator g, RandomSource r, BlockPos p, CallbackInfoReturnable<Boolean> ci) {
        if (!(feature instanceof TreeFeature || feature instanceof BambooFeature || feature instanceof VinesFeature || feature instanceof AbstractHugeMushroomFeature || feature instanceof VeioFeature)) return;
        for (var e : l.getChunk(p).getAllReferences().entrySet()) if (e.getKey() instanceof LugarStructure && !e.getValue().isEmpty()) { ci.setReturnValue(false); return; }
    }
}
