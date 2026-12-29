package br.chede.sinopartido.mundo;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.SinoPartido;
import br.chede.sinopartido.core.Reino;
import br.chede.sinopartido.entidade.Monstro;
import br.chede.sinopartido.entidade.Fera;
import br.chede.sinopartido.entidade.TipoFera;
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
    public static final ResourceLocation[] TAGS_BUSSOLA = {SinoPartido.id("reinos"), SinoPartido.id("caravanas"), SinoPartido.id("santuarios"), SinoPartido.id("mercados"), SinoPartido.id("masmorras")};
    public static StructureType<LugarStructure> LUGAR;
    public static StructurePieceType PECA;
    private static final Map<UUID, String> ONDE = new HashMap<>();

    public static void iniciar() {
        Busca.iniciar();
        LUGAR = Registry.register(BuiltInRegistries.STRUCTURE_TYPE, SinoPartido.id("lugar"), () -> LugarStructure.CODEC);
        PECA = Registry.register(BuiltInRegistries.STRUCTURE_PIECE, SinoPartido.id("peca"), (StructurePieceType.ContextlessType) Peca::new);
        Registry.register(BuiltInRegistries.FEATURE, SinoPartido.id("veio"), new VeioFeature());
        var over = BiomeSelectors.foundInOverworld();
        BiomeModifications.addFeature(over, GenerationStep.Decoration.UNDERGROUND_ORES, ResourceKey.create(Registries.PLACED_FEATURE, SinoPartido.id("minerio_sonante")));
        BiomeModifications.addFeature(over, GenerationStep.Decoration.LOCAL_MODIFICATIONS, ResourceKey.create(Registries.PLACED_FEATURE, SinoPartido.id("veio")));
        var comum = over.and(c -> !c.getBiomeKey().location().getPath().equals("mushroom_fields"));
        for (TipoMonstro t : TipoMonstro.values()) SpawnPlacements.register(Registros.MONSTROS.get(t), t.nada() ? SpawnPlacementTypes.IN_WATER : SpawnPlacementTypes.ON_GROUND, t.nada() ? Heightmap.Types.OCEAN_FLOOR : Heightmap.Types.MOTION_BLOCKING_NO_LEAVES, t.nada() ? Monstro::podeNascerNaAgua : Monstro::podeNascer);
        nasce(comum, TipoMonstro.RASTEJO, 28, 3); nasce(comum, TipoMonstro.ESTILHACO, 14, 1); nasce(comum, TipoMonstro.LAMPARINO, 12, 1); nasce(comum, TipoMonstro.BADALO, 4, 1); nasce(comum, TipoMonstro.FIANDEIRA, 8, 1); nasce(comum, TipoMonstro.ESCUDEIRO, 6, 1);
        nasce(comum, TipoMonstro.VITRALHO, 8, 1); nasce(comum, TipoMonstro.CEIFADOR, 5, 1); nasce(comum, TipoMonstro.TOUPEIRA, 8, 1); nasce(comum, TipoMonstro.OSSADO, 14, 2); nasce(comum, TipoMonstro.MORCEGAL, 7, 1);
        nasce(comum.and(tem("plains", "savanna", "forest", "badlands", "meadow")), TipoMonstro.CAITETU, 16, 3); nasce(comum.and(tem("swamp", "river", "jungle")), TipoMonstro.SANGUESSU, 26, 3); nasce(comum.and(tem("forest", "jungle", "taiga", "grove")), TipoMonstro.PE_VIRADO, 14, 1);
        nasce(comum.and(tem("desert", "beach", "badlands")), TipoMonstro.ARRAIA, 18, 2); nasce(comum.and(tem("snowy", "frozen", "ice", "jagged", "grove")), TipoMonstro.GELADICO, 24, 2); nasce(over.and(tem("swamp", "dark_forest", "mushroom", "lush")), TipoMonstro.COGUMELARGO, 14, 1); nasce(comum.and(tem("river", "swamp", "warm_ocean", "lukewarm")), TipoMonstro.PIRANHEIRA, 30, 5);
        for (TipoFera t : TipoFera.values()) SpawnPlacements.register(Registros.FERAS.get(t), t == TipoFera.BOTO ? SpawnPlacementTypes.IN_WATER : SpawnPlacementTypes.ON_GROUND, t == TipoFera.BOTO ? Heightmap.Types.OCEAN_FLOOR : Heightmap.Types.MOTION_BLOCKING_NO_LEAVES, Fera::podeNascer);
        BiomeModifications.addSpawn(over.and(tem("windswept", "peaks", "slopes", "meadow", "savanna_plateau")), MobCategory.CREATURE, Registros.FERAS.get(TipoFera.HARPIA), 5, 1, 2);
        BiomeModifications.addSpawn(over.and(tem("river", "warm_ocean", "lukewarm", "swamp")), MobCategory.WATER_CREATURE, Registros.FERAS.get(TipoFera.BOTO), 5, 1, 2);
        BiomeModifications.addSpawn(over.and(tem("forest", "taiga", "grove", "meadow")), MobCategory.CREATURE, Registros.FERAS.get(TipoFera.CERVO), 2, 1, 1);
        ServerTickEvents.END_SERVER_TICK.register(s -> { if (s.getTickCount() % 30 == 0) for (ServerPlayer j : s.overworld().players()) entrar(j); });
    }

    private static java.util.function.Predicate<net.fabricmc.fabric.api.biome.v1.BiomeSelectionContext> tem(String... partes) { return c -> { String n = c.getBiomeKey().location().getPath(); for (String p : partes) if (n.contains(p)) return true; return false; }; }
    private static void nasce(java.util.function.Predicate<net.fabricmc.fabric.api.biome.v1.BiomeSelectionContext> onde, TipoMonstro t, int peso, int grupo) { BiomeModifications.addSpawn(onde, MobCategory.MONSTER, Registros.MONSTROS.get(t), peso, 1, grupo); }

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
