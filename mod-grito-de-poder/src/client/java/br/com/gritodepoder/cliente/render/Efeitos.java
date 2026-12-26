package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.cliente.render.Brilho.Camada;
import br.com.gritodepoder.rede.EfeitoS2C;
import net.minecraft.client.Minecraft;
import net.minecraft.client.multiplayer.ClientLevel;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.util.RandomSource;
import net.minecraft.world.phys.Vec3;

import java.util.ArrayList;
import java.util.List;

/** Efeitos de uma vez só: explosões, ondas de choque, espirais. */
public final class Efeitos {
    private static final Vec3 X = new Vec3(1, 0, 0), Y = new Vec3(0, 1, 0), Z = new Vec3(0, 0, 1);

    private static final class Ativo {
        final EfeitoS2C e;
        final int duracao;
        final long semente;
        int idade;

        Ativo(EfeitoS2C e) {
            this.e = e;
            this.duracao = switch (e.tipo()) {
                case EfeitoS2C.EXPLOSAO -> 34;
                case EfeitoS2C.ONDA -> 18;
                case EfeitoS2C.TRANSFORMACAO -> 26;
                default -> 16;
            };
            this.semente = Double.doubleToLongBits(e.pos().x + e.pos().z * 7);
        }
    }

    private static final List<Ativo> ATIVOS = new ArrayList<>();

    private Efeitos() {
    }

    public static void receber(EfeitoS2C e) {
        ATIVOS.add(new Ativo(e));
        Minecraft mc = Minecraft.getInstance();
        if (mc.level == null || mc.player == null) return;
        double dist = mc.player.position().distanceTo(e.pos());
        double forca = switch (e.tipo()) {
            case EfeitoS2C.EXPLOSAO -> 1.6 + e.tamanho() * 0.14;
            case EfeitoS2C.ONDA -> 2.2;
            case EfeitoS2C.TRANSFORMACAO -> 2.0;
            default -> 1.0;
        };
        Tremor.somar((float) (forca * Math.max(0, 1 - dist / (28 + e.tamanho() * 3))));
        faiscas(mc.level, e);
    }

    private static void faiscas(ClientLevel mundo, EfeitoS2C e) {
        RandomSource r = mundo.random;
        int n = (int) Math.min(70, 14 + e.tamanho() * 4);
        for (int i = 0; i < n; i++) {
            Vec3 d = new Vec3(r.nextGaussian(), Math.abs(r.nextGaussian()) * 0.7, r.nextGaussian()).normalize();
            double v = 0.25 + r.nextDouble() * 0.09 * e.tamanho();
            Vec3 p = e.pos().add(d.scale(e.tamanho() * 0.2));
            mundo.addParticle(i % 3 == 0 ? ParticleTypes.CLOUD : ParticleTypes.END_ROD, true, p.x, p.y, p.z, d.x * v, d.y * v, d.z * v);
        }
    }

    public static void tick() {
        ATIVOS.removeIf(a -> ++a.idade >= a.duracao);
    }

    public static void limpar() {
        ATIVOS.clear();
    }

    static void desenhar(Brilho b, float parcial) {
        for (Ativo a : ATIVOS) {
            double f = Math.min(1, (a.idade + parcial) / a.duracao);
            Vec3 c = a.e.pos().subtract(b.camera);
            double tam = a.e.tamanho();
            int cor = a.e.cor();
            double abre = 1 - Math.pow(1 - f, 3), some = 1 - f;
            switch (a.e.tipo()) {
                case EfeitoS2C.EXPLOSAO -> explosao(b, a, c, tam, cor, f, abre, some);
                case EfeitoS2C.ONDA -> {
                    b.casca(Camada.LUZ, c, tam * abre, cor, 0.5 * some, 2.0);
                    b.casca(Camada.COR, c, tam * abre * 0.985, Brilho.escurecer(cor, 0.85), 0.8 * some, 2.2);
                    for (int i = 0; i < 3; i++) {
                        double r = tam * Math.max(0, abre - i * 0.13);
                        b.anel(Camada.LUZ, c.add(0, -0.85, 0), X, Z, r, 1.8, cor, 0.8 * some);
                    }
                    if (f < 0.35) b.orbe(Camada.LUZ, c, 3.5, 0xFFFFFF, 1 - f / 0.35, 0);
                }
                case EfeitoS2C.TRANSFORMACAO -> {
                    coluna(b, c, 1.6 * some + 0.2, 26, cor, some);
                    b.anel(Camada.LUZ, c.add(0, 0.12, 0), X, Z, tam * abre, 1.6, cor, 0.9 * some);
                    b.casca(Camada.LUZ, c.add(0, 1, 0), tam * abre * 0.8, cor, 0.7 * some, 2.4);
                    b.orbe(Camada.LUZ, c.add(0, 1, 0), 5 * some, 0xFFF3C0, 0.9 * some, 0);
                }
                default -> {
                    b.casca(Camada.LUZ, c, tam * abre, cor, 0.9 * some, 1.6);
                    for (int i = 0; i < 5; i++) espiral(b, c, tam * abre, cor, some, i * 1.256 + f * 9);
                    b.orbe(Camada.LUZ, c, tam * 0.9 * some, 0xFFFFFF, some, 0.1);
                }
            }
        }
    }

    private static void explosao(Brilho b, Ativo a, Vec3 c, double tam, int cor, double f, double abre, double some) {
        // Domo de energia que cresce, segura e dissolve.
        double domo = tam * 0.62 * abre, corpo = f < 0.45 ? 1 : 1 - (f - 0.45) / 0.55;
        b.orbe(Camada.LUZ, c, domo * 2.3, cor, 0.55 * corpo, 0);
        b.orbe(Camada.COR, c, domo * 1.04, cor, 0.85 * corpo, 0.7);
        b.orbe(Camada.COR, c, domo * 0.86, 0xFFFFFF, 0.95 * corpo * corpo, 0.45);
        b.casca(Camada.LUZ, c, domo, Brilho.clarear(cor, 0.4), corpo, 1.8);
        b.casca(Camada.LUZ, c, tam * 1.25 * abre, cor, 0.5 * some, 3);
        b.anel(Camada.LUZ, c.add(0, 0.3, 0), X, Z, tam * 1.6 * abre, tam * 0.28, Brilho.clarear(cor, 0.3), 0.85 * some);
        b.pontas(c, tam * 1.7 * abre, 22, Brilho.clarear(cor, 0.4), 0.5 * corpo, b.t * 0.25, a.semente);
        coluna(b, c, tam * 0.16 * corpo, tam * 3.2 * abre, cor, 0.8 * corpo);
        for (int i = 0; i < 6; i++) {
            RandomSource r = RandomSource.create(a.semente + i);
            Vec3 d = new Vec3(r.nextGaussian(), Math.abs(r.nextGaussian()), r.nextGaussian()).normalize();
            b.descarga(c.add(d.scale(domo * 0.8)), c.add(d.scale(domo * 1.7)), tam * 0.35, 0.05 + tam * 0.006, cor, 0.8 * corpo, a.semente + i);
        }
    }

    private static void coluna(Brilho b, Vec3 c, double raio, double altura, int cor, double alfa) {
        if (raio <= 0.01 || altura <= 0.01) return;
        Vec3[] p = {c, c.add(Y.scale(altura * 0.5)), c.add(Y.scale(altura))};
        b.fita(Camada.LUZ, p, new double[]{raio * 2.6, raio * 2.2, raio}, cor, new double[]{alfa * 0.7, alfa * 0.45, 0}, 0);
        b.fita(Camada.LUZ, p, new double[]{raio, raio * 0.7, raio * 0.2}, 0xFFFFFF, new double[]{alfa, alfa * 0.6, 0}, 0.2);
    }

    private static void espiral(Brilho b, Vec3 c, double raio, int cor, double alfa, double giro) {
        final int n = 12;
        Vec3[] p = new Vec3[n];
        double[] larg = new double[n], al = new double[n];
        for (int i = 0; i < n; i++) {
            double f = (double) i / (n - 1), g = giro + f * 3.4;
            p[i] = c.add(b.direita.scale(Math.cos(g) * raio * f)).add(b.cima.scale(Math.sin(g) * raio * f));
            larg[i] = 0.05 + 0.2 * f;
            al[i] = alfa * (1 - f * 0.8);
        }
        b.fita(Camada.LUZ, p, larg, Brilho.clarear(cor, 0.4), al, 0.2);
    }
}
