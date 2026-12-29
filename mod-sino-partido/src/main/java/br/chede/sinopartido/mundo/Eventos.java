package br.chede.sinopartido.mundo;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.SinoPartido;
import br.chede.sinopartido.combate.Combate;
import br.chede.sinopartido.core.*;
import br.chede.sinopartido.entidade.*;
import br.chede.sinopartido.horda.Horda;
import br.chede.sinopartido.magia.Agenda;
import br.chede.sinopartido.magia.Fx;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerLifecycleEvents;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.HolderLookup;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.nbt.ListTag;
import net.minecraft.nbt.Tag;
import net.minecraft.network.chat.Component;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.tags.BlockTags;
import net.minecraft.world.Difficulty;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.levelgen.Heightmap;
import net.minecraft.world.level.saveddata.SavedData;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;

import java.util.*;

/** O que acontece entre as badaladas: estrelas cadentes, fendas errantes, noites douradas, vilas e gente nova nas cidades. */
public final class Eventos {
    private Eventos() {}
    private static boolean dourada; private static long proximaFenda = -1, estrelaEm = -1;
    public static boolean noiteDourada() { return dourada; }

    /** Vilas fundadas com plantas: dono e centro. Pagam imposto todo amanhecer. */
    public static class Vilas extends SavedData {
        final Map<UUID, List<BlockPos>> casas = new HashMap<>();
        static Vilas ler(CompoundTag t, HolderLookup.Provider p) { Vilas v = new Vilas(); for (Tag x : t.getList("v", Tag.TAG_COMPOUND)) { CompoundTag c = (CompoundTag) x; List<BlockPos> l = new ArrayList<>(); for (long q : c.getLongArray("c")) l.add(BlockPos.of(q)); v.casas.put(c.getUUID("d"), l); } return v; }
        @Override public CompoundTag save(CompoundTag t, HolderLookup.Provider p) { ListTag l = new ListTag(); casas.forEach((d, c) -> { CompoundTag x = new CompoundTag(); x.putUUID("d", d); x.putLongArray("c", c.stream().mapToLong(BlockPos::asLong).toArray()); l.add(x); }); t.put("v", l); return t; }
    }
    public static Vilas vilas(MinecraftServer s) { return s.overworld().getDataStorage().computeIfAbsent(new SavedData.Factory<>(Vilas::new, Vilas::ler, null), "sinopartido_vilas"); }
    public static int casas(ServerPlayer j) { return vilas(j.server).casas.getOrDefault(j.getUUID(), List.of()).size(); }

    public static void fundar(ServerPlayer j, BlockPos p) {
        Vilas v = vilas(j.server); List<BlockPos> l = v.casas.computeIfAbsent(j.getUUID(), k -> new ArrayList<>()); l.add(p.immutable()); v.setDirty();
        if (l.size() == 3) j.sendSystemMessage(Component.translatable("msg.sinopartido.vila").withStyle(ChatFormatting.GOLD));
    }

    public static void iniciar() {
        ServerLifecycleEvents.SERVER_STOPPED.register(s -> { dourada = false; proximaFenda = estrelaEm = -1; });
        ServerTickEvents.END_SERVER_TICK.register(Eventos::tick);
    }

    private static void tick(MinecraftServer s) {
        ServerLevel l = s.overworld(); long t = l.getGameTime(); long hora = l.getDayTime() % 24000;
        if (t % 20 != 0) return;
        List<ServerPlayer> js = l.players().stream().filter(j -> !j.isSpectator() && Progresso.de(j).temJuramento()).toList();
        if (js.isEmpty()) return;
        if (hora >= 13000 && hora < 13020) anoitecer(l, js, t);
        if (hora >= 23500 && dourada) dourada = false;
        if (hora >= 100 && hora < 120) amanhecer(s);
        if (estrelaEm > 0 && t >= estrelaEm) { estrelaEm = -1; estrela(l, js.get(l.random.nextInt(js.size()))); }
        if (Config.ATUAL.fendasErrantes && l.getDifficulty() != Difficulty.PEACEFUL) {
            long passo = (long) (Math.max(2, Config.ATUAL.minutosEntreFendasErrantes) * 1200);
            if (proximaFenda < 0 || proximaFenda > t + passo * 2) proximaFenda = t + passo;
            if (t >= proximaFenda) { proximaFenda = t + passo / 2 + (long) (l.random.nextDouble() * passo); if (!Horda.ativa()) abrirErrante(js.get(l.random.nextInt(js.size()))); }
        }
        if (t % 400 == 0) for (ServerPlayer j : js) povoar(j);
    }

    private static void anoitecer(ServerLevel l, List<ServerPlayer> js, long t) {
        if (l.random.nextInt(6) == 0) { dourada = true; for (ServerPlayer j : js) br.chede.sinopartido.rede.Rede.enviar(j, "titulo", Horda.titulo("evento.sinopartido.dourada", "evento.sinopartido.dourada.sub", 0xF2D35B, 0)); }
        if (Config.ATUAL.estrelasCadentes && l.random.nextInt(3) == 0) estrelaEm = t + 600 + l.random.nextInt(6000);
    }

    // ---------------------------------------------------------------- vilas
    private static void amanhecer(MinecraftServer s) {
        Vilas v = vilas(s);
        for (ServerPlayer j : s.getPlayerList().getPlayers()) { int n = v.casas.getOrDefault(j.getUUID(), List.of()).size(); if (n == 0) continue; int m = n * 3 + (n >= 3 ? 5 : 0) + (n >= 6 ? 12 : 0); Carteira.dar(j, m); j.sendSystemMessage(Component.translatable("msg.sinopartido.imposto", n, m).withStyle(ChatFormatting.GOLD)); }
    }

    /** Repõe moradores nas cidades: quem morreu dá lugar a gente nova que entra pelo portão. */
    private static void povoar(ServerPlayer j) {
        ServerLevel l = j.serverLevel(); BlockPos c = ModMundo.centroDaCidade(l, j.blockPosition()); Reino r = c == null ? null : ModMundo.reinoEm(l, j.blockPosition());
        if (r == null) return;
        List<Morador> v = l.getEntitiesOfClass(Morador.class, new AABB(c).inflate(42, 30, 42)); long civis = v.stream().filter(m -> m.oficio() == Morador.Oficio.CIDADAO).count(), guardas = v.stream().filter(m -> m.oficio() == Morador.Oficio.GUARDA).count();
        elenco(j, l, c, r, v);
        Morador.Oficio falta = null;
        for (Morador.Oficio o : new Morador.Oficio[]{Morador.Oficio.ARMEIRO, Morador.Oficio.ARENA, Morador.Oficio.REI, Morador.Oficio.GUILDA, Morador.Oficio.FERREIRO, Morador.Oficio.MAGO, Morador.Oficio.ESTALAJADEIRO}) if (v.stream().noneMatch(m -> m.oficio() == o)) { falta = o; break; }
        if (falta == null && civis >= 18 && guardas >= 9 || !l.isLoaded(c) || v.isEmpty()) return;
        Morador m = Registros.MORADOR.create(l); if (m == null) return;
        BlockPos p = falta != null ? c.offset(posto(falta)[0], falta == Morador.Oficio.REI ? 1 : 0, posto(falta)[1]) : c.offset(l.random.nextInt(5) - 2, 0, 31);
        if (!l.noCollision(Registros.MORADOR.getSpawnAABB(p.getX() + 0.5, p.getY(), p.getZ() + 0.5))) p = c.offset(0, 0, 20);
        m.configurar(falta != null ? falta : guardas < 9 ? Morador.Oficio.GUARDA : Morador.Oficio.CIDADAO, l.random.nextInt(3) == 0 ? Especie.de(l.random.nextInt(Especie.values().length)) : r.povo, r, l.random.nextInt(2));
        m.moveTo(p.getX() + 0.5, p.getY(), p.getZ() + 0.5, 180, 0); m.restrictTo(p, 6); l.addFreshEntity(m);
    }
    /** Garante que as pessoas da história e os companheiros únicos deste reino estejam na cidade. */
    private static void elenco(ServerPlayer j, ServerLevel l, BlockPos c, Reino r, List<Morador> v) {
        Dados d = Progresso.de(j);
        for (Personagem p : Personagem.values()) {
            if (p.reino != null && p.reino != r || p == Personagem.JACIARA && d.historia < 7 || p.companheiro() && (d.recrutados & p.bit()) != 0) continue;
            boolean tem = p.companheiro() ? !l.getEntitiesOfClass(Companheiro.class, new AABB(c).inflate(60, 40, 60), k -> k.pers() == p).isEmpty() : v.stream().anyMatch(m -> m.pers() == p); if (tem) continue;
            BlockPos q = c.offset(p.x, p == Personagem.EDITE ? 1 : 0, p.z); if (!l.isLoaded(q)) continue; if (!l.noCollision(Registros.MORADOR.getSpawnAABB(q.getX() + 0.5, q.getY(), q.getZ() + 0.5))) q = c.offset(p.ordinal() % 5 - 2, 0, 18 + p.ordinal() % 4);
            if (p.companheiro()) { Companheiro k = Registros.COMPANHEIRO.create(l); if (k == null) continue; k.encarnar(p, Math.max(3, d.nivel * 3 / 4)); k.moveTo(q.getX() + 0.5, q.getY(), q.getZ() + 0.5, 0, 0); l.addFreshEntity(k); k.postar(q); continue; }
            // a rainha e o mestre da guilda ocupam o lugar do ofício genérico
            if (p == Personagem.EDITE || p == Personagem.TOME) v.stream().filter(m -> m.pers() == null && m.oficio() == (p == Personagem.EDITE ? Morador.Oficio.REI : Morador.Oficio.GUILDA)).forEach(net.minecraft.world.entity.Entity::discard);
            Morador m = Registros.MORADOR.create(l); if (m == null) continue; m.encarnar(p, r); m.moveTo(q.getX() + 0.5, q.getY(), q.getZ() + 0.5, 0, 0); m.restrictTo(q, 3); l.addFreshEntity(m); v.add(m);
        }
    }

    /** Onde cada ofício trabalha, em relação ao centro da cidade. */
    public static int[] posto(Morador.Oficio o) { return switch (o) { case ARMEIRO -> new int[]{7, -8}; case ARENA -> new int[]{-7, 20}; case REI -> new int[]{0, -28}; case GUILDA -> new int[]{9, -3}; case FERREIRO -> new int[]{-12, 9}; case MAGO -> new int[]{-9, -5}; default -> new int[]{9, 9}; }; }

    // ---------------------------------------------------------------- fendas errantes
    public static boolean abrirErrante(ServerPlayer j) {
        ServerLevel l = j.serverLevel(); if (l != j.server.overworld()) return false;
        Fenda f = Registros.FENDA.create(l); if (f == null) return false;
        BlockPos p = Horda.lugar(l, j.blockPosition(), l.random, l.random.nextDouble() * 6.28); int nv = Progresso.de(j).nivel;
        f.moveTo(p.getX() + 0.5, p.getY(), p.getZ() + 0.5, 0, 0); f.errante = true; f.nivel = Math.max(1, (int) (nv * 0.85)); f.elites = nv >= 5 ? 1 + nv / 20 : 0;
        Horda.Tema[] tm = Horda.Tema.values(); f.fila.addAll(Horda.sortear(l.random, 1 + nv / 3, 2, 4 + Math.min(7, nv / 4), tm[nv < 6 ? 0 : l.random.nextInt(tm.length)]));
        l.addFreshEntity(f); f.playSound(Registros.SOM_FENDA, 2f, 0.7f);
        for (ServerPlayer o : l.players()) if (o.distanceToSqr(f) < 64 * 64) o.displayClientMessage(Component.translatable("msg.sinopartido.errante").withStyle(ChatFormatting.AQUA), false);
        return true;
    }

    public static void fendaFechada(Fenda f) {
        ServerLevel l = (ServerLevel) f.level(); Fx.onda(l, f.position().add(0, 1.5, 0), 0.5, 0xF2D35B, 60);
        for (ServerPlayer j : l.players()) if (j.distanceToSqr(f) < 40 * 40 && Progresso.de(j).temJuramento()) {
            int m = 8 + f.nivel; Carteira.dar(j, m); Progresso.ganharXp(j, 30 + f.nivel * 8); j.sendSystemMessage(Component.translatable("msg.sinopartido.errante_fim", m).withStyle(ChatFormatting.GOLD));
        }
    }

    // ---------------------------------------------------------------- estrelas cadentes
    /** Uma estrela risca o céu e abre uma cratera rasa em terreno natural, longe de construções. */
    public static boolean estrela(ServerLevel l, ServerPlayer j) {
        for (int k = 0; k < 24; k++) {
            double a = l.random.nextDouble() * Math.PI * 2, d = 45 + l.random.nextDouble() * 45;
            BlockPos p = l.getHeightmapPos(Heightmap.Types.MOTION_BLOCKING_NO_LEAVES, j.blockPosition().offset((int) (Math.cos(a) * d), 0, (int) (Math.sin(a) * d)));
            if (!l.isLoaded(p) || !natural(l, p)) continue;
            cair(l, p);
            String[] r = {"s", "so", "o", "no", "n", "ne", "l", "se"};
            for (ServerPlayer o : l.players()) if (o.distanceToSqr(j) < 160 * 160) { double dx = p.getX() - o.getX(), dz = p.getZ() - o.getZ(); o.sendSystemMessage(Component.translatable("msg.sinopartido.estrela", (int) Math.sqrt(dx * dx + dz * dz), Component.translatable("rumo.sinopartido." + r[Math.floorMod((int) Math.round(Math.toDegrees(Math.atan2(-dx, dz)) / 45.0), 8)]), p.getX(), p.getZ()).withStyle(ChatFormatting.LIGHT_PURPLE)); }
            return true;
        }
        return false;
    }

    private static boolean solo(BlockState b) { return b.is(BlockTags.DIRT) || b.is(BlockTags.SAND) || b.is(BlockTags.BASE_STONE_OVERWORLD) || b.is(BlockTags.SNOW) || b.is(Blocks.GRAVEL) || b.is(BlockTags.TERRACOTTA) || b.is(Blocks.SANDSTONE); }
    private static boolean natural(ServerLevel l, BlockPos p) {
        if (!l.structureManager().getAllStructuresAt(p).isEmpty()) return false;
        for (BlockPos q : BlockPos.betweenClosed(p.offset(-6, -3, -6), p.offset(6, 4, 6))) { BlockState b = l.getBlockState(q); if (l.getBlockEntity(q) != null || !b.getFluidState().isEmpty()) return false; if (!b.canBeReplaced() && !solo(b) && !b.is(BlockTags.LEAVES) && !b.is(BlockTags.LOGS) && !b.is(BlockTags.OVERWORLD_CARVER_REPLACEABLES) && !b.is(BlockTags.FLOWERS)) return false; }
        return true;
    }

    private static void cair(ServerLevel l, BlockPos p) {
        Vec3 c = Vec3.atBottomCenterOf(p);
        for (int t = 0; t < 24; t++) { int k = t; Agenda.em(l, 1 + t, () -> { Vec3 q = c.add((24 - k) * 2.2, (24 - k) * 3.2, (24 - k) * 0.8), r = q.add(3.5, 5, 1.2); Fx.linha(l, q, r, 0xFFD98A, 14); Fx.nuvem(l, Fx.cor(0x8FA8FF), r, 8, 0.5, 0.05); }); }
        Agenda.em(l, 26, () -> {
            for (BlockPos q : BlockPos.betweenClosed(p.offset(-4, -3, -4), p.offset(4, 3, 4))) {
                double d = Math.sqrt(Math.pow(q.getX() - p.getX(), 2) + Math.pow((q.getY() - p.getY()) * 1.4, 2) + Math.pow(q.getZ() - p.getZ(), 2)); BlockState b = l.getBlockState(q);
                if (d > 4.3 || !solo(b) && !b.canBeReplaced()) continue;
                if (d < 3.2 && q.getY() >= p.getY() - 1) l.setBlock(q, Blocks.AIR.defaultBlockState(), 2); else if (!b.isAir() && solo(b) && l.random.nextInt(4) != 0) l.setBlock(q, Registros.ROCHA_CADENTE.defaultBlockState(), 2);
            }
            for (int k = 0; k < 3; k++) l.setBlockAndUpdate(p.offset(k == 1 ? 1 : 0, -2, k == 2 ? 1 : 0), Registros.NUCLEO_CADENTE.defaultBlockState());
            Fx.onda(l, c.add(0, 0.5, 0), 0.9, 0xFFD98A, 90); Fx.nuvem(l, net.minecraft.core.particles.ParticleTypes.EXPLOSION_EMITTER, c, 2, 1, 0);
            l.playSound(null, p, SoundEvents.GENERIC_EXPLODE.value(), SoundSource.AMBIENT, 6f, 0.5f); Combate.tremerArea(l, c, 110, 1.1f);
            ServerPlayer j = l.players().stream().min(Comparator.comparingDouble(x -> x.distanceToSqr(c))).orElse(null); int nv = j == null ? 1 : Progresso.de(j).nivel;
            if (l.getDifficulty() != Difficulty.PEACEFUL) for (int k = 0; k < 2 + nv / 12; k++) { Monstro m = Registros.MONSTROS.get(l.random.nextBoolean() ? TipoMonstro.CEIFADOR : TipoMonstro.ESTILHACO).create(l); if (m == null) continue; m.moveTo(c.x + l.random.nextGaussian() * 2, c.y + 0.5, c.z + l.random.nextGaussian() * 2, 0, 0); m.definirNivel(nv); m.setPersistenceRequired(); if (k == 0 && nv >= 5) m.tornarElite(1 + l.random.nextInt(4)); l.addFreshEntity(m); }
        });
    }
}
