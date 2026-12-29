package br.chede.sinopartido.mundo;

import net.minecraft.server.level.ServerLevel;
import net.minecraft.util.Mth;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.levelgen.synth.SimplexNoise;

/** Veios do dragão: linhas de energia sinuosas que cortam o mundo, sempre iguais para a mesma semente. */
public final class Veio {
    private Veio() {}
    private record Mapa(long semente, SimplexNoise a, SimplexNoise b) {}
    private static volatile Mapa mapa;

    /** 0 = longe do veio, 1 = bem em cima. */
    public static float intensidade(long semente, double x, double z) {
        Mapa m = mapa;
        if (m == null || m.semente != semente) mapa = m = new Mapa(semente, new SimplexNoise(RandomSource.create(semente ^ 0x51D0L)), new SimplexNoise(RandomSource.create(semente ^ 0xD7A6L)));
        double curva = m.b.getValue(x / 160.0, z / 160.0) * 0.12;
        double v = Math.abs(m.a.getValue(x / 620.0, z / 620.0) + curva);
        return Mth.clamp((float) (1 - v * 9), 0, 1);
    }

    public static float intensidade(ServerLevel l, double x, double z) { return l.dimension() == Level.OVERWORLD ? intensidade(l.getSeed(), x, z) : l.dimension() == Avesso.MUNDO ? 0.6f : 0; }
}
