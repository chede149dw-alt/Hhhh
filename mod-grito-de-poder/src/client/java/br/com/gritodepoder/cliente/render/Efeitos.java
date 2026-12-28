package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.cliente.render.Brilho.Camada;
import br.com.gritodepoder.rede.EfeitoS2C;
import net.minecraft.client.Minecraft;
import net.minecraft.client.multiplayer.ClientLevel;
import com.mojang.blaze3d.vertex.PoseStack;
import net.fabricmc.fabric.api.client.rendering.v1.WorldRenderContext;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.BlockParticleOption;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.util.RandomSource;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.entity.projectile.Projectile;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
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
            this.duracao = e.duracao() > 0 ? e.duracao() : switch (e.tipo()) {
                case EfeitoS2C.CORTE -> 7;
                case EfeitoS2C.TELEPORTE -> 13;
                case EfeitoS2C.ESPLASH -> 26;
                case EfeitoS2C.ONDA_GELO -> 26;
                case EfeitoS2C.HAKI -> 30;
                case EfeitoS2C.KIRIN -> 34;
                case EfeitoS2C.EXPLOSAO -> 34;
                case EfeitoS2C.ONDA -> 18;
                case EfeitoS2C.TRANSFORMACAO -> 26;
                default -> e.tipo() >= EfeitoS2C.FEIXE ? CenasEstrelas.duracao(e.tipo()) : CenasNovas.duracao(e.tipo());
            };
            this.semente = Double.doubleToLongBits(e.pos().x + e.pos().z * 7) ^ e.entidade();
        }

        /** Preso em alguém? Vai junto com a pessoa; TEMPO e DOMINIO guardam só quem os criou. */
        Vec3 onde(float pt) {
            boolean junto = e.tipo() == EfeitoS2C.CHAMAS_NEGRAS || e.tipo() == EfeitoS2C.GELO || e.tipo() == EfeitoS2C.TONTO || e.tipo() == EfeitoS2C.TSUKUYOMI || e.tipo() == EfeitoS2C.AREIA || e.tipo() == EfeitoS2C.INVESTIDA;
            Entity quem = junto && e.entidade() >= 0 && Minecraft.getInstance().level != null ? Minecraft.getInstance().level.getEntity(e.entidade()) : null;
            return quem == null ? e.pos() : e.tipo() == EfeitoS2C.GELO ? quem.position() : quem.getPosition(pt);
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
            case EfeitoS2C.TRANSFORMACAO, EfeitoS2C.HAKI, EfeitoS2C.DOMINIO -> 2.0;
            case EfeitoS2C.POEIRA, EfeitoS2C.ONDA_GELO, EfeitoS2C.TEMPO, EfeitoS2C.ESPLASH -> 1.3;
            case EfeitoS2C.CORTE, EfeitoS2C.GELO, EfeitoS2C.TONTO, EfeitoS2C.CHAMAS_NEGRAS, EfeitoS2C.TELEPORTE, EfeitoS2C.KIRIN,
                 EfeitoS2C.CLARAO, EfeitoS2C.CLONE, EfeitoS2C.TSUKUYOMI, EfeitoS2C.ARCO, EfeitoS2C.LINGUA, EfeitoS2C.BATE_ESCUDO,
                 EfeitoS2C.FEIXE, EfeitoS2C.CORRENTES, EfeitoS2C.DIMENSAO, EfeitoS2C.RAJADA, EfeitoS2C.AREIA, EfeitoS2C.TRIGRAMA,
                 EfeitoS2C.ESPELHO, EfeitoS2C.JARDIM, EfeitoS2C.CHUVA, EfeitoS2C.FERRAO, EfeitoS2C.RIO, EfeitoS2C.BALANCA -> 0;
            case EfeitoS2C.SOMBRA, EfeitoS2C.FUMACA -> 1.6;
            case EfeitoS2C.SOCO, EfeitoS2C.RAIO_NEGRO -> 2.4;
            default -> 1.0;
        };
        Tremor.somar((float) (forca * Math.max(0, 1 - dist / (28 + e.tamanho() * 3))));
        switch (e.tipo()) {
            case EfeitoS2C.EXPLOSAO, EfeitoS2C.ONDA, EfeitoS2C.ESPIRAL, EfeitoS2C.TRANSFORMACAO -> faiscas(mc.level, e);
            case EfeitoS2C.POEIRA -> poeira(mc.level, e, 60);
            case EfeitoS2C.ONDA_GELO -> {
                for (int i = 0; i < 60; i++) {
                    double g = i * 2.399;
                    mc.level.addParticle(ParticleTypes.SNOWFLAKE, true, e.pos().x, e.pos().y + 0.4, e.pos().z, Math.cos(g) * 0.7, 0.1 + 0.2 * mc.level.random.nextDouble(), Math.sin(g) * 0.7);
                }
            }
            default -> {
            }
        }
    }

    /** Terra pulando do chão numa roda. */
    private static void poeira(ClientLevel mundo, EfeitoS2C e, int quantas) {
        RandomSource r = mundo.random;
        for (int i = 0; i < quantas; i++) {
            double g = r.nextDouble() * Math.PI * 2, d = e.tamanho() * Math.sqrt(r.nextDouble());
            double x = e.pos().x + Math.cos(g) * d, z = e.pos().z + Math.sin(g) * d;
            BlockState chao = mundo.getBlockState(BlockPos.containing(x, e.pos().y - 0.4, z));
            if (chao.isAir()) continue;
            mundo.addParticle(new BlockParticleOption(ParticleTypes.BLOCK, chao), true, x, e.pos().y + 0.1, z, 0, 0.3 + 0.3 * r.nextDouble(), 0);
            if (i % 7 == 0) mundo.addParticle(new BlockParticleOption(ParticleTypes.DUST_PILLAR, chao), true, x, e.pos().y + 0.1, z, 0, 0.35, 0);
        }
    }

    /** A criatura está congelada agora? Se estiver, o jogo não a anima. */
    public static boolean parado(Entity e) {
        if (ATIVOS.isEmpty() || e instanceof Player) return false;
        for (Ativo a : ATIVOS) {
            if (a.e.tipo() == EfeitoS2C.GELO && a.e.entidade() == e.getId()) return true;
            if (a.e.tipo() != EfeitoS2C.TEMPO || e instanceof Projectile && e.tickCount < 4) continue;
            if (e.position().distanceTo(a.e.pos()) <= Math.min(a.e.tamanho(), a.idade * 3.0)) return true;
        }
        return false;
    }

    /** Chama negra e bloco de gelo substituem o fogo laranja do jogo na criatura. */
    public static boolean semFogo(Entity e) {
        for (Ativo a : ATIVOS)
            if (a.e.entidade() == e.getId() && (a.e.tipo() == EfeitoS2C.CHAMAS_NEGRAS || a.e.tipo() == EfeitoS2C.GELO)) return true;
        return false;
    }

    public static boolean noDominio(Vec3 camera) {
        for (Ativo a : ATIVOS)
            if (a.e.tipo() == EfeitoS2C.DOMINIO && camera.distanceTo(a.e.pos()) <= a.e.tamanho() * CenasLongas.abertura(a.idade, a.duracao)) return true;
        return false;
    }

    /** Cor que cobre a tela de quem está dentro do domínio ou do tempo parado; 0 = nenhuma. */
    public static int veu(Vec3 camera) {
        for (Ativo a : ATIVOS) {
            boolean dominio = a.e.tipo() == EfeitoS2C.DOMINIO;
            if (!dominio && a.e.tipo() != EfeitoS2C.TEMPO) continue;
            if (camera.distanceTo(a.e.pos()) > (dominio ? a.e.tamanho() * CenasLongas.abertura(a.idade, a.duracao) : a.e.tamanho())) continue;
            double f = Math.clamp(a.idade / 10.0, 0, 1) * Math.clamp((a.duracao - a.idade) / 8.0, 0, 1);
            return (int) (f * (dominio ? 0x58 : 0x48)) << 24 | (dominio ? 0x2A0004 : 0x6A6E92);
        }
        // Debaixo da nuvem ou perto do abismo o dia escurece.
        if (Minecraft.getInstance().level != null) for (Entity e : Minecraft.getInstance().level.entitiesForRendering()) {
            if (!(e instanceof br.com.gritodepoder.entidade.GolpeSolto g) || g.tipo().ordinal() < br.com.gritodepoder.entidade.GolpeSolto.Tipo.NUVEM.ordinal()) continue;
            double perto = Math.clamp(1.6 - camera.distanceTo(g.position()) / 40, 0, 1) * Math.clamp(g.tickCount / 40.0, 0, 1) * Math.clamp((g.tipo().vida - g.tickCount) / 15.0, 0, 1);
            if (perto > 0.02) return (int) (perto * 0x60) << 24 | 0x08061A;
        }
        return 0;
    }

    /** Uma cópia do jogador, com a mesma skin, correndo na direção do golpe. */
    private static void clone(WorldRenderContext ctx, Ativo a, float pt) {
        Minecraft mc = Minecraft.getInstance();
        double t = a.idade + pt;
        if (t < 2 || t > a.duracao - 1 || !(mc.level.getEntity(a.e.entidade()) instanceof Player p)) return;
        Vec3 c = a.e.pos().add(a.e.dir().scale(t / a.duracao)).subtract(ctx.camera().getPosition());
        PoseStack m = ctx.matrixStack() == null ? new PoseStack() : ctx.matrixStack();
        float vira = (float) Math.toDegrees(Math.atan2(-a.e.dir().x, a.e.dir().z));
        m.pushPose();
        m.translate(c.x, c.y, c.z);
        // O desenho da criatura já gira pelo corpo dela; aqui só entra a diferença.
        m.mulPose(com.mojang.math.Axis.YP.rotationDegrees(p.yBodyRot - vira));
        mc.getEntityRenderDispatcher().render(p, 0, 0, 0, p.getViewYRot(pt), pt, m, ctx.consumers(), 0xF000F0);
        m.popPose();
    }

    /** O santuário é feito de blocos, então vai junto com as criaturas e não com o brilho. */
    static void blocos(WorldRenderContext ctx) {
        float pt = ctx.tickCounter().getGameTimeDeltaPartialTick(false);
        for (Ativo a : ATIVOS) {
            if (a.e.tipo() == EfeitoS2C.CLONE && ctx.consumers() != null) clone(ctx, a, pt);
            if (a.e.tipo() != EfeitoS2C.DOMINIO || ctx.consumers() == null) continue;
            double t = a.idade + pt, subiu = 1 - Math.pow(1 - Math.clamp((t - 5) / 18, 0, 1), 3);
            Vec3 c = a.e.pos().subtract(ctx.camera().getPosition());
            // De fora o domínio é uma bola fechada.
            if (subiu <= 0 || a.duracao - t < 6 || c.length() > a.e.tamanho() * CenasLongas.abertura(t, a.duracao)) continue;
            Santuario.desenhar(ctx.matrixStack() == null ? new PoseStack() : ctx.matrixStack(), ctx.consumers(), c.subtract(a.e.dir().scale(Santuario.ATRAS)), a.e.dir(), subiu);
        }
    }

    static void fundo(Brilho b, float pt) {
        for (Ativo a : ATIVOS) CenasLongas.fundo(b, a.e, a.e.pos().subtract(b.camera), a.idade + pt, a.duracao);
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
        Minecraft mc = Minecraft.getInstance();
        if (mc.level == null || mc.player == null) return;
        for (Ativo a : ATIVOS) {
            double dist = mc.player.position().distanceTo(a.e.pos());
            // Terremoto: treme enquanto durar.
            if (a.e.tipo() == EfeitoS2C.POEIRA && a.e.duracao() > 0) {
                poeira(mc.level, a.e, 14);
                Tremor.manter((float) (1.5 * Math.max(0, 1 - dist / (a.e.tamanho() * 2.5)) * Math.min(1, (a.duracao - a.idade) / 15.0)));
            }
            if (a.e.tipo() == EfeitoS2C.KIRIN && a.idade == 12) Tremor.somar((float) (3 * Math.max(0, 1 - dist / 60)));
            if (a.e.tipo() == EfeitoS2C.GELO && a.idade == a.duracao - 1) {
                Vec3 p = a.onde(1);
                for (int i = 0; i < 40; i++) mc.level.addParticle(new BlockParticleOption(ParticleTypes.BLOCK, Blocks.BLUE_ICE.defaultBlockState()),
                        p.x + mc.level.random.nextGaussian() * 0.4, p.y + mc.level.random.nextDouble() * a.e.dir().y, p.z + mc.level.random.nextGaussian() * 0.4, 0, 0.1, 0);
            }
        }
    }

    public static void limpar() {
        ATIVOS.clear();
    }

    static void desenhar(Brilho b, float parcial) {
        for (Ativo a : ATIVOS) {
            double f = Math.min(1, (a.idade + parcial) / a.duracao);
            Vec3 c = a.onde(parcial).subtract(b.camera);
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
                case EfeitoS2C.ESPIRAL -> {
                    b.casca(Camada.LUZ, c, tam * abre, cor, 0.9 * some, 1.6);
                    for (int i = 0; i < 5; i++) espiral(b, c, tam * abre, cor, some, i * 1.256 + f * 9);
                    b.orbe(Camada.LUZ, c, tam * 0.9 * some, 0xFFFFFF, some, 0.1);
                }
                case EfeitoS2C.CLARAO, EfeitoS2C.CLONE, EfeitoS2C.TSUKUYOMI, EfeitoS2C.ARCO, EfeitoS2C.SOCO, EfeitoS2C.AZUL, EfeitoS2C.RAIO_NEGRO, EfeitoS2C.LINGUA,
                     EfeitoS2C.BATE_ESCUDO, EfeitoS2C.SOMBRA, EfeitoS2C.FUMACA ->
                        CenasNovas.desenhar(b, a.e, c, a.idade + parcial, a.duracao, a.semente);
                case EfeitoS2C.FEIXE, EfeitoS2C.CORRENTES, EfeitoS2C.DIMENSAO, EfeitoS2C.GALAXIA, EfeitoS2C.SUBIDA, EfeitoS2C.RAJADA, EfeitoS2C.AREIA, EfeitoS2C.TRIGRAMA,
                     EfeitoS2C.DRAGAO_SOBE, EfeitoS2C.QUADRADO -> CenasEstrelas.desenhar(b, a.e, c, a.idade + parcial, a.duracao, a.semente);
                case EfeitoS2C.INVESTIDA, EfeitoS2C.MANADA, EfeitoS2C.ESPELHO, EfeitoS2C.MARE, EfeitoS2C.RUGIDO, EfeitoS2C.JARDIM, EfeitoS2C.BALANCA, EfeitoS2C.FERRAO, EfeitoS2C.CHUVA,
                     EfeitoS2C.PICOS, EfeitoS2C.RIO, EfeitoS2C.ULTIMA -> CenasSignos.desenhar(b, a.e, c, a.idade + parcial, a.duracao, a.semente);
                default -> CenasLongas.desenhar(b, a.e, c, a.idade + parcial, a.duracao, a.semente);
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
