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
    public static final ResourceLocation[] TAGS_BUSSOLA = {SinoPartido.id("reinos"), SinoPartido.id("caravanas"), SinoPartido.id("santuarios"), SinoPartido.id("mercados"), SinoPartido.id("masmorras"), SinoPartido.id("aldeias"), SinoPartido.id("portos")};
    public static StructureType<LugarStructure> LUGAR;
    public static StructurePieceType PECA;
    private static final Map<UUID, String> ONDE = new HashMap<>();

    public static void iniciar() {
        Busca.iniciar(); net.fabricmc.fabric.api.event.player.PlayerBlockBreakEvents.AFTER.register(ModMundo::minerar);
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
        ServerTickEvents.END_SERVER_TICK.register(s -> { if (s.getTickCount() % 30 == 0) for (ServerPlayer j : s.getPlayerList().getPlayers()) entrar(j); });
    }

    private static java.util.function.Predicate<net.fabricmc.fabric.api.biome.v1.BiomeSelectionContext> tem(String... partes) { return c -> { String n = c.getBiomeKey().location().getPath(); for (String p : partes) if (n.contains(p)) return true; return false; }; }
    private static void nasce(java.util.function.Predicate<net.fabricmc.fabric.api.biome.v1.BiomeSelectionContext> onde, TipoMonstro t, int peso, int grupo) { BiomeModifications.addSpawn(onde, MobCategory.MONSTER, Registros.MONSTROS.get(t), peso, 1, grupo); }

    /** Minerador: experiência por minério e chance de render em dobro. Toque de seda fica de fora para não virar truque. */
    private static void minerar(Level w, net.minecraft.world.entity.player.Player p, net.minecraft.core.BlockPos q, net.minecraft.world.level.block.state.BlockState s, net.minecraft.world.level.block.entity.BlockEntity e) {
        if (!(w instanceof ServerLevel l) || !(p instanceof ServerPlayer j) || j.isCreative() || !s.is(net.fabricmc.fabric.api.tag.convention.v2.ConventionalBlockTags.ORES) && s.getBlock() != Registros.NUCLEO_CADENTE || !j.hasCorrectToolForDrops(s)) return;
        var seda = l.registryAccess().registryOrThrow(Registries.ENCHANTMENT).getHolderOrThrow(net.minecraft.world.item.enchantment.Enchantments.SILK_TOUCH); if (net.minecraft.world.item.enchantment.EnchantmentHelper.getItemEnchantmentLevel(seda, j.getMainHandItem()) > 0) return;
        var o = br.chede.sinopartido.core.Profissao.MINERADOR; int n = o.nivel(br.chede.sinopartido.core.Progresso.de(j)); br.chede.sinopartido.core.Profissao.ganhar(j, o, 1); if (l.random.nextInt(100) < n * 4) net.minecraft.world.level.block.Block.dropResources(s, l, q, e, j, j.getMainHandItem());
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
        br.chede.sinopartido.core.Dados d = br.chede.sinopartido.core.Progresso.de(j); int h = Math.floorMod((j.getBlockX() >> 7) * 73856093 ^ (j.getBlockZ() >> 7) * 19349663 ^ j.level().dimension().location().hashCode() * 31, 1024);
        if ((d.andado[h >> 5] & 1 << (h & 31)) == 0) { d.andado[h >> 5] |= 1 << (h & 31); br.chede.sinopartido.core.Profissao.ganhar(j, br.chede.sinopartido.core.Profissao.EXPLORADOR, 1); }
        if (j.level().dimension() != Level.OVERWORLD) { d.emCidade = false; return; }
        Reino r = reinoEm(j.serverLevel(), j.blockPosition());
        if (d.emCidade != (r != null)) { d.emCidade = r != null; d.sujo = true; }
        String lugar = ""; if (r == null) { var reg = j.serverLevel().registryAccess().registryOrThrow(Registries.STRUCTURE); for (String n : new String[]{"aldeia_capivar", "aldeia_corujal", "aldeia_bandeirim", "porto"}) { Structure s = reg.get(SinoPartido.id(n)); if (s != null && j.serverLevel().structureManager().getStructureAt(j.blockPosition(), s).isValid()) { lugar = n; break; } } }
        String agora = r == null ? lugar : r.id, antes = ONDE.put(j.getUUID(), agora);
        if (r != null) br.chede.sinopartido.core.Tutorial.marcar(j, br.chede.sinopartido.core.Tutorial.REINO);
        if (!lugar.isEmpty() && !agora.equals(antes)) Rede.enviar(j, "titulo", Horda.titulo("lugar.sinopartido." + lugar, "lugar.sinopartido." + lugar + ".sub", 0xE8DCC0, 0));
        if (r != null && !agora.equals(antes)) Rede.enviar(j, "titulo", Horda.titulo("reino.sinopartido." + r.id, "reino.sinopartido." + r.id + ".lema", r.cor, 0));
    }
}
