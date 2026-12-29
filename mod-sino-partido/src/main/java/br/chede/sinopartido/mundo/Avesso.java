package br.chede.sinopartido.mundo;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.SinoPartido;
import br.chede.sinopartido.core.Missao;
import br.chede.sinopartido.core.Progresso;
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

/** Travessia entre mundos: o Avesso (ilhas suspensas), Cinzal (deserto de cinza e lava) e a Fundura (cavernas vivas sem céu). */
public final class Avesso {
    private Avesso() {}
    public static final ResourceKey<Level> MUNDO = chave("avesso"), CINZAL = chave("cinzal"), FUNDURA = chave("fundura");

    public enum Destino {
        AVESSO(MUNDO, 1, 0x5FF0D0, 2), CINZAL(Avesso.CINZAL, 20, 0xFF8A3A, 6), FUNDURA(Avesso.FUNDURA, 30, 0x7FE06A, 10);
        public final ResourceKey<Level> mundo; public final int nivel, cor, extra;
        Destino(ResourceKey<Level> m, int n, int c, int extra) { mundo = m; nivel = n; cor = c; this.extra = extra; }
        public Component nome() { return Component.translatable("mundo.sinopartido." + name().toLowerCase(java.util.Locale.ROOT)).withColor(cor); }
        public static Destino de(int i) { return values()[Math.floorMod(i, 3)]; }
        /** O destino correspondente a este mundo, ou null se for um mundo comum. */
        public static Destino onde(Level l) { for (Destino d : values()) if (l.dimension() == d.mundo) return d; return null; }
    }
    private static ResourceKey<Level> chave(String n) { return ResourceKey.create(Registries.DIMENSION, SinoPartido.id(n)); }

    public static boolean atravessar(ServerPlayer j) { return atravessar(j, Destino.AVESSO); }
    public static boolean atravessar(ServerPlayer j, Destino d) {
        boolean volta = Destino.onde(j.level()) != null; ServerLevel para = volta ? j.server.overworld() : j.server.getLevel(d.mundo);
        if (para == null || !volta && j.level().dimension() != Level.OVERWORLD) { j.displayClientMessage(Component.translatable("msg.sinopartido.altar_nao"), true); return false; }
        if (!volta && Progresso.de(j).nivel < d.nivel) { j.displayClientMessage(Component.translatable("msg.sinopartido.mundo_nivel", d.nome(), d.nivel), true); return false; }
        Vec3 p = volta ? retorno(j, para) : d == Destino.FUNDURA ? caverna(para, j.blockPosition()) : chegada(para, j.blockPosition()); int cor = volta ? 0x5FF0D0 : d.cor;
        Fx.coluna(j.serverLevel(), j.position(), 3, cor, 60);
        j.changeDimension(new DimensionTransition(para, p, Vec3.ZERO, j.getYRot(), j.getXRot(), DimensionTransition.PLAY_PORTAL_SOUND));
        if (!volta && d == Destino.AVESSO) Progresso.marcar(j, Missao.AVESSO, "-");
        if (!volta) { Progresso.de(j).mundos |= 1 << d.ordinal(); Progresso.de(j).sujo = true; br.chede.sinopartido.rede.Rede.enviar(j, "titulo", br.chede.sinopartido.horda.Horda.titulo("mundo.sinopartido." + d.name().toLowerCase(java.util.Locale.ROOT), "mundo.sinopartido." + d.name().toLowerCase(java.util.Locale.ROOT) + ".sub", d.cor, 0)); }
        Fx.onda(para, p.add(0, 1, 0), 0.4, cor, 50); return true;
    }

    private static Vec3 retorno(ServerPlayer j, ServerLevel l) { l.getChunk(j.blockPosition()); BlockPos q = l.getHeightmapPos(Heightmap.Types.MOTION_BLOCKING_NO_LEAVES, j.blockPosition()); for (int k = 0; k < 40 && !(vao(l, q) && vao(l, q.above())); k++) q = q.above(); return seguro(l, q); }
    private static boolean vao(ServerLevel l, BlockPos p) { return l.getBlockState(p).getCollisionShape(l, p).isEmpty(); }

    /** Procura terra firme, longe de lava e água; se não achar, monta uma plataforma de rocha do veio. */
    private static Vec3 chegada(ServerLevel l, BlockPos c) {
        for (int r = 0; r <= 64; r += 16) for (int a = 0; a < (r == 0 ? 1 : 6); a++) {
            BlockPos q = c.offset((int) (Math.cos(a * 1.05) * r), 0, (int) (Math.sin(a * 1.05) * r)); l.getChunk(q);
            BlockPos t = l.getHeightmapPos(Heightmap.Types.MOTION_BLOCKING_NO_LEAVES, q);
            if (t.getY() > l.getMinBuildHeight() + 8 && l.getFluidState(t.below()).isEmpty() && l.getBlockState(t.below()).isFaceSturdy(l, t.below(), net.minecraft.core.Direction.UP)) return Vec3.atBottomCenterOf(t);
        }
        return seguro(l, new BlockPos(c.getX(), 80, c.getZ()));
    }
    /** Debaixo de um teto não há mapa de altura que sirva: procura um vão com chão, de cima para baixo. */
    private static Vec3 caverna(ServerLevel l, BlockPos c) {
        for (int r = 0; r <= 48; r += 8) for (int a = 0; a < (r == 0 ? 1 : 8); a++) {
            BlockPos q = c.offset((int) (Math.cos(a * 0.785) * r), 0, (int) (Math.sin(a * 0.785) * r)); l.getChunk(q);
            for (int y = 96; y > 34; y--) { BlockPos t = q.atY(y); if (l.isEmptyBlock(t) && l.isEmptyBlock(t.above()) && l.isEmptyBlock(t.above(2)) && l.getBlockState(t.below()).isFaceSturdy(l, t.below(), net.minecraft.core.Direction.UP)) return Vec3.atBottomCenterOf(t); }
        }
        BlockPos q = c.atY(50); for (BlockPos p : BlockPos.betweenClosed(q.offset(-2, 0, -2), q.offset(2, 3, 2))) l.setBlockAndUpdate(p, net.minecraft.world.level.block.Blocks.AIR.defaultBlockState()); return seguro(l, q);
    }

    private static Vec3 seguro(ServerLevel l, BlockPos q) {
        if (q.getY() <= l.getMinBuildHeight() + 1) q = q.atY(80);
        if (l.getBlockState(q.below()).canBeReplaced()) for (BlockPos p : BlockPos.betweenClosed(q.offset(-2, -1, -2), q.offset(2, -1, 2))) if (l.getBlockState(p).canBeReplaced()) l.setBlockAndUpdate(p, Registros.ROCHA_VEIO.defaultBlockState());
        return Vec3.atBottomCenterOf(q);
    }
}
