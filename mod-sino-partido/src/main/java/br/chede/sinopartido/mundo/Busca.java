package br.chede.sinopartido.mundo;

import com.mojang.datafixers.util.Pair;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerLifecycleEvents;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Holder;
import net.minecraft.core.HolderSet;
import net.minecraft.core.SectionPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.level.ChunkPos;
import net.minecraft.world.level.chunk.ChunkAccess;
import net.minecraft.world.level.chunk.status.ChunkStatus;
import net.minecraft.world.level.levelgen.structure.Structure;
import net.minecraft.world.level.levelgen.structure.StructureCheckResult;
import net.minecraft.world.level.levelgen.structure.StructureStart;
import net.minecraft.world.level.levelgen.structure.placement.RandomSpreadStructurePlacement;
import net.minecraft.world.level.levelgen.structure.placement.StructurePlacement;

import java.util.*;
import java.util.function.Consumer;

/**
 * Procura a estrutura mais próxima aos poucos, alguns milissegundos por tick. A busca do próprio jogo faz
 * tudo de uma vez e congela o mundo por segundos quando o lugar está longe.
 */
public final class Busca {
    private Busca() {}
    private static final long ORCAMENTO = 18_000_000L; // nanossegundos por tick, para todas as buscas juntas
    private static final Deque<Pedido> FILA = new ArrayDeque<>();

    private record Grupo(RandomSpreadStructurePlacement onde, List<Holder<Structure>> quais) {}
    private static final class Pedido {
        final ServerLevel l; final BlockPos o; final int raio; final Consumer<BlockPos> fim; final List<Grupo> grupos = new ArrayList<>();
        int anel, grupo, passo; BlockPos melhor;
        Pedido(ServerLevel l, BlockPos o, int raio, Consumer<BlockPos> fim) { this.l = l; this.o = o; this.raio = raio; this.fim = fim; }

        /** Confere uma região. Devolve true quando a busca acabou. */
        boolean andar() {
            if (grupos.isEmpty() || anel > raio) return true;
            int lado = anel * 2, total = anel == 0 ? 1 : lado * 4; int k = passo, x, z; // contorno do quadrado de meia largura "anel"
            if (anel == 0) { x = 0; z = 0; } else { int q = k % lado; switch (k / lado) { case 0 -> { x = -anel + q; z = -anel; } case 1 -> { x = anel; z = -anel + q; } case 2 -> { x = anel - q; z = anel; } default -> { x = -anel; z = anel - q; } } }
            Grupo g = grupos.get(grupo); int e = g.onde.spacing(); ChunkPos c = g.onde.getPotentialStructureChunk(l.getSeed(), SectionPos.blockToSectionCoord(o.getX()) + e * x, SectionPos.blockToSectionCoord(o.getZ()) + e * z);
            for (Holder<Structure> h : g.quais) if (tem(c, h.value(), g.onde)) { BlockPos p = g.onde.getLocatePos(c); if (melhor == null || p.distSqr(new BlockPos(o.getX(), p.getY(), o.getZ())) < melhor.distSqr(new BlockPos(o.getX(), melhor.getY(), o.getZ()))) melhor = p; break; }
            if (++passo >= total) { passo = 0; if (++grupo >= grupos.size()) { grupo = 0; if (melhor != null) return true; anel++; } }
            return false;
        }
        private boolean tem(ChunkPos c, Structure s, StructurePlacement p) {
            StructureCheckResult r = l.structureManager().checkStructurePresence(c, s, p, false);
            if (r == StructureCheckResult.START_NOT_PRESENT) return false; if (r == StructureCheckResult.START_PRESENT) return true;
            ChunkAccess k = l.getChunk(c.x, c.z, ChunkStatus.STRUCTURE_STARTS); StructureStart i = l.structureManager().getStartForStructure(SectionPos.bottomOf(k), s, k); return i != null && i.isValid();
        }
    }

    public static void iniciar() {
        ServerTickEvents.END_SERVER_TICK.register(s -> {
            long t = System.nanoTime();
            while (!FILA.isEmpty() && System.nanoTime() - t < ORCAMENTO) { Pedido p = FILA.peek(); if (p.andar()) { FILA.poll(); p.fim.accept(p.melhor); } }
        });
        ServerLifecycleEvents.SERVER_STOPPING.register(s -> FILA.clear());
    }

    /** Chama "fim" com a posição achada, ou null. Só vale para estruturas espalhadas em grade, como todas as do mod. */
    public static void procurar(ServerLevel l, HolderSet<Structure> quais, BlockPos o, int raio, Consumer<BlockPos> fim) {
        Pedido p = new Pedido(l, o, raio, fim); Map<StructurePlacement, List<Holder<Structure>>> m = new LinkedHashMap<>();
        for (Holder<Structure> h : quais) for (StructurePlacement q : l.getChunkSource().getGeneratorState().getPlacementsForStructure(h)) m.computeIfAbsent(q, x -> new ArrayList<>()).add(h);
        m.forEach((q, v) -> { if (q instanceof RandomSpreadStructurePlacement r) p.grupos.add(new Grupo(r, v)); }); FILA.add(p);
    }
}
