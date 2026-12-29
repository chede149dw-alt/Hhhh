package br.chede.sinopartido.mundo;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.SinoPartido;
import br.chede.sinopartido.magia.Fx;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceKey;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.levelgen.Heightmap;
import net.minecraft.world.level.portal.DimensionTransition;
import net.minecraft.world.phys.Vec3;

/** O outro lado das fendas: ilhas suspensas onde os monstros são mais fortes e o cristal brota por toda parte. */
public final class Avesso {
    private Avesso() {}
    public static final ResourceKey<Level> MUNDO = ResourceKey.create(Registries.DIMENSION, SinoPartido.id("avesso"));

    public static void atravessar(ServerPlayer j) {
        boolean volta = j.level().dimension() == MUNDO;
        ServerLevel para = volta ? j.server.overworld() : j.server.getLevel(MUNDO);
        if (para == null || !volta && j.level().dimension() != Level.OVERWORLD) { j.displayClientMessage(Component.translatable("msg.sinopartido.altar_nao"), true); return; }
        Vec3 p = volta ? retorno(j, para) : chegada(para, j.blockPosition());
        Fx.coluna(j.serverLevel(), j.position(), 3, 0x5FF0D0, 60);
        j.changeDimension(new DimensionTransition(para, p, Vec3.ZERO, j.getYRot(), j.getXRot(), DimensionTransition.PLAY_PORTAL_SOUND));
        if (!volta) br.chede.sinopartido.core.Progresso.marcar(j, br.chede.sinopartido.core.Missao.AVESSO, "-");
        Fx.onda(para, p.add(0, 1, 0), 0.4, 0x5FF0D0, 50);
    }

    private static Vec3 retorno(ServerPlayer j, ServerLevel l) { l.getChunk(j.blockPosition()); BlockPos q = l.getHeightmapPos(Heightmap.Types.MOTION_BLOCKING_NO_LEAVES, j.blockPosition()); return seguro(l, q); }

    /** Procura uma ilha; se não achar, monta uma plataforma de rocha do veio. */
    private static Vec3 chegada(ServerLevel l, BlockPos c) {
        for (int r = 0; r <= 64; r += 16) for (int a = 0; a < (r == 0 ? 1 : 6); a++) {
            BlockPos q = c.offset((int) (Math.cos(a * 1.05) * r), 0, (int) (Math.sin(a * 1.05) * r)); l.getChunk(q);
            BlockPos t = l.getHeightmapPos(Heightmap.Types.MOTION_BLOCKING_NO_LEAVES, q);
            if (t.getY() > l.getMinBuildHeight() + 8 && l.getFluidState(t.below()).isEmpty()) return Vec3.atBottomCenterOf(t);
        }
        return seguro(l, new BlockPos(c.getX(), 80, c.getZ()));
    }

    private static Vec3 seguro(ServerLevel l, BlockPos q) {
        if (q.getY() <= l.getMinBuildHeight() + 1) q = q.atY(80);
        if (l.getBlockState(q.below()).canBeReplaced()) for (BlockPos p : BlockPos.betweenClosed(q.offset(-2, -1, -2), q.offset(2, -1, 2))) if (l.getBlockState(p).canBeReplaced()) l.setBlockAndUpdate(p, Registros.ROCHA_VEIO.defaultBlockState());
        return Vec3.atBottomCenterOf(q);
    }
}
