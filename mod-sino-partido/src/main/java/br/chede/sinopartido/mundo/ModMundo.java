package br.chede.sinopartido.mundo;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.SinoPartido;
import br.chede.sinopartido.core.Reino;
import br.chede.sinopartido.entidade.Monstro;
import br.chede.sinopartido.entidade.TipoMonstro;
import br.chede.sinopartido.horda.Horda;
import br.chede.sinopartido.rede.Rede;
import net.fabricmc.fabric.api.biome.v1.BiomeModifications;
import net.fabricmc.fabric.api.biome.v1.BiomeSelectors;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.ResourceKey;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.MobCategory;
import net.minecraft.world.entity.SpawnPlacementTypes;
import net.minecraft.world.entity.SpawnPlacements;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.levelgen.GenerationStep;
import net.minecraft.world.level.levelgen.Heightmap;
import net.minecraft.world.level.levelgen.structure.Structure;
import net.minecraft.world.level.levelgen.structure.StructureStart;
import net.minecraft.world.level.levelgen.structure.StructureType;
import net.minecraft.world.level.levelgen.structure.pieces.StructurePieceType;

import java.util.HashMap;
import java.util.Map;
import java.util.UUID;

/** Geração de mundo e detecção de entrada nos reinos. */
public final class ModMundo {
    private ModMundo() {}
    public static final ResourceLocation[] TAGS_BUSSOLA = {SinoPartido.id("reinos"), SinoPartido.id("caravanas"), SinoPartido.id("santuarios"), SinoPartido.id("mercados")};
    public static StructureType<LugarStructure> LUGAR;
    public static StructurePieceType PECA;
    private static final Map<UUID, String> ONDE = new HashMap<>();

    public static void iniciar() {
        LUGAR = Registry.register(BuiltInRegistries.STRUCTURE_TYPE, SinoPartido.id("lugar"), () -> LugarStructure.CODEC);
        PECA = Registry.register(BuiltInRegistries.STRUCTURE_PIECE, SinoPartido.id("peca"), (StructurePieceType.ContextlessType) Peca::new);
        Registry.register(BuiltInRegistries.FEATURE, SinoPartido.id("veio"), new VeioFeature());
        var over = BiomeSelectors.foundInOverworld();
        BiomeModifications.addFeature(over, GenerationStep.Decoration.UNDERGROUND_ORES, ResourceKey.create(Registries.PLACED_FEATURE, SinoPartido.id("minerio_sonante")));
        BiomeModifications.addFeature(over, GenerationStep.Decoration.LOCAL_MODIFICATIONS, ResourceKey.create(Registries.PLACED_FEATURE, SinoPartido.id("veio")));
        int[] peso = {28, 16, 12, 0, 4, 10, 6, 10, 5, 8};
        for (TipoMonstro t : TipoMonstro.values()) {
            SpawnPlacements.register(Registros.MONSTROS.get(t), SpawnPlacementTypes.ON_GROUND, Heightmap.Types.MOTION_BLOCKING_NO_LEAVES, Monstro::podeNascer);
            if (peso[t.ordinal()] > 0) BiomeModifications.addSpawn(over.and(c -> !c.getBiomeKey().location().getPath().equals("mushroom_fields")), MobCategory.MONSTER, Registros.MONSTROS.get(t), peso[t.ordinal()], 1, t == TipoMonstro.RASTEJO ? 3 : 1);
        }
        ServerTickEvents.END_SERVER_TICK.register(s -> { if (s.getTickCount() % 30 == 0) for (ServerPlayer j : s.overworld().players()) entrar(j); });
    }

    public static Reino reinoEm(ServerLevel l, net.minecraft.core.BlockPos p) {
        var reg = l.registryAccess().registryOrThrow(Registries.STRUCTURE);
        for (Reino r : Reino.values()) {
            Structure s = reg.get(SinoPartido.id("reino_" + r.id));
            if (s == null) continue;
            StructureStart i = l.structureManager().getStructureAt(p, s);
            if (i.isValid()) return r;
        }
        return null;
    }

    /** Centro da cidade (x, piso, z) onde a posição está, ou null. */
    public static net.minecraft.core.BlockPos centroDaCidade(ServerLevel l, net.minecraft.core.BlockPos p) {
        var reg = l.registryAccess().registryOrThrow(Registries.STRUCTURE);
        for (Reino r : Reino.values()) {
            Structure s = reg.get(SinoPartido.id("reino_" + r.id)); if (s == null) continue;
            StructureStart i = l.structureManager().getStructureAt(p, s);
            if (i.isValid()) { var b = i.getPieces().getFirst().getBoundingBox(); return new net.minecraft.core.BlockPos((b.minX() + b.maxX()) / 2, b.minY(), (b.minZ() + b.maxZ()) / 2); }
        }
        return null;
    }

    private static void entrar(ServerPlayer j) {
        if (j.level().dimension() != Level.OVERWORLD) return;
        Reino r = reinoEm(j.serverLevel(), j.blockPosition());
        String agora = r == null ? "" : r.id, antes = ONDE.put(j.getUUID(), agora);
        if (r != null) br.chede.sinopartido.core.Tutorial.marcar(j, br.chede.sinopartido.core.Tutorial.REINO);
        if (r != null && !agora.equals(antes)) Rede.enviar(j, "titulo", Horda.titulo("reino.sinopartido." + r.id, "reino.sinopartido." + r.id + ".lema", r.cor, 0));
    }
}
