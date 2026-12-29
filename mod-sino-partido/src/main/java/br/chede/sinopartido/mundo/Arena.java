package br.chede.sinopartido.mundo;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.core.*;
import br.chede.sinopartido.entidade.Monstro;
import br.chede.sinopartido.entidade.TipoMonstro;
import br.chede.sinopartido.magia.Fx;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerLifecycleEvents;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.phys.Vec3;

import java.util.*;

/** Desafio com aposta: cinco rodadas em volta do mestre da arena. Sair do círculo ou cair é derrota. */
public final class Arena {
    private Arena() {}
    private static final double RAIO = 15;
    private static class Luta { ServerPlayer j; ServerLevel l; Vec3 c; int aposta, rodada, pausa = 60; final List<Monstro> vivos = new ArrayList<>(); }
    private static final Map<UUID, Luta> LUTAS = new HashMap<>();
    public static boolean lutando(ServerPlayer j) { return LUTAS.containsKey(j.getUUID()); }

    public static void iniciar() { ServerTickEvents.END_SERVER_TICK.register(s -> LUTAS.values().removeIf(Arena::tick)); ServerLifecycleEvents.SERVER_STOPPED.register(s -> LUTAS.clear()); }

    public static void comecar(ServerPlayer j, BlockPos centro, int aposta) {
        if (lutando(j)) return;
        Luta u = new Luta(); u.j = j; u.l = j.serverLevel(); u.c = Vec3.atBottomCenterOf(centro); u.aposta = aposta; LUTAS.put(j.getUUID(), u);
        br.chede.sinopartido.rede.Rede.enviar(j, "titulo", br.chede.sinopartido.horda.Horda.titulo("arena.sinopartido.titulo", "arena.sinopartido.sub", 0xE8B84A, 0));
    }

    private static boolean tick(Luta u) {
        ServerPlayer j = u.j;
        if (!j.isAlive() || j.isRemoved() || j.serverLevel() != u.l || j.position().distanceToSqr(u.c) > (RAIO + 3) * (RAIO + 3)) { u.vivos.forEach(m -> { if (m.isAlive()) m.discard(); }); if (!j.isRemoved()) j.sendSystemMessage(Component.translatable("arena.sinopartido.derrota").withStyle(ChatFormatting.RED)); return true; }
        if (j.tickCount % 20 == 0) Fx.anel(u.l, u.c.add(0, 0.2, 0), RAIO, 0xE8B84A, 80);
        u.vivos.removeIf(m -> !m.isAlive());
        if (!u.vivos.isEmpty()) return false;
        if (--u.pausa > 0) return false;
        if (u.rodada >= 5) {
            int premio = u.aposta * 3; Dados d = Progresso.de(j); d.arenas++; d.sujo = true; Carteira.dar(j, premio); Progresso.ganharXp(j, 80 + d.nivel * 12); Progresso.marcar(j, Missao.ARENA, "");
            j.sendSystemMessage(Component.translatable("arena.sinopartido.vitoria", premio).withStyle(ChatFormatting.GOLD)); Fx.coluna(u.l, j.position(), 5, 0xF2D35B, 80); return true;
        }
        u.rodada++; u.pausa = 50; int nv = Progresso.de(j).nivel, n = 1 + (u.rodada + 1) / 2 + nv / 20;
        List<TipoMonstro> tipos = List.of(TipoMonstro.RASTEJO, TipoMonstro.ESTILHACO, TipoMonstro.ESCUDEIRO, TipoMonstro.FIANDEIRA, TipoMonstro.CEIFADOR, TipoMonstro.BADALO, TipoMonstro.CAITETU, TipoMonstro.OSSADO, TipoMonstro.ESPELHADO);
        for (int i = 0; i < n; i++) {
            Monstro m = Registros.MONSTROS.get(tipos.get(Math.min(tipos.size() - 1, u.l.random.nextInt(Math.min(tipos.size(), u.rodada + 1))))).create(u.l); if (m == null) continue;
            double a = i * Math.PI * 2 / n + u.rodada; Vec3 p = u.c.add(Math.cos(a) * 7, 0, Math.sin(a) * 7);
            for (int y = 0; y < 4 && !u.l.noCollision(m.getType().getSpawnAABB(p.x, p.y, p.z)); y++) p = p.add(0, 1, 0);
            if (!u.l.noCollision(m.getType().getSpawnAABB(p.x, p.y, p.z))) p = u.c;
            m.moveTo(p.x, p.y, p.z, 0, 0); m.definirNivel(Math.max(1, nv + u.rodada - 3)); if (u.rodada == 5 && i == 0) m.tornarElite(1 + u.l.random.nextInt(4)); m.setTarget(j); m.setPersistenceRequired(); u.l.addFreshEntity(m); u.vivos.add(m); Fx.coluna(u.l, p, 2, 0xE8B84A, 24);
        }
        j.displayClientMessage(Component.translatable("arena.sinopartido.rodada", u.rodada).withStyle(ChatFormatting.GOLD), true);
        return false;
    }
}
