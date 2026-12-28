package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.GritoDePoder;
import br.com.gritodepoder.cliente.render.gigante.Boreal;
import br.com.gritodepoder.cliente.render.gigante.Osso;
import br.com.gritodepoder.cliente.render.gigante.Raposa;
import br.com.gritodepoder.cliente.render.gigante.Sapo;
import br.com.gritodepoder.entidade.Invocado;
import br.com.gritodepoder.entidade.Kurama;
import br.com.gritodepoder.entidade.MestreSapo;
import br.com.gritodepoder.entidade.RaposaBoreal;
import br.com.gritodepoder.poder.Invocacao;
import br.com.gritodepoder.poder.Poder;
import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;
import com.mojang.math.Axis;
import net.minecraft.client.renderer.LightTexture;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.entity.EntityRenderer;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.client.renderer.entity.LivingEntityRenderer;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.util.Mth;
import net.minecraft.world.phys.Vec3;

/** Põe na tela as criaturas esculpidas (pacote gigante). A malha é uma só para todas da mesma espécie; a pose é refeita a cada quadro. */
public abstract class DesenhoGigante<T extends Invocado> extends EntityRenderer<T> {
    private static final ResourceLocation GRAO = GritoDePoder.id("textures/entity/grao.png");
    private static final float[] p = new float[4 * 8];
    private static final int[] tom = new int[4];
    private static int canto;

    protected DesenhoGigante(EntityRendererProvider.Context c) {
        super(c);
        shadowRadius = 5;
    }

    protected abstract Osso posar(T e, float t, float pt, float passo, float anda, float voo, float lado, float alto);

    @Override
    public ResourceLocation getTextureLocation(T e) {
        return GRAO;
    }

    @Override
    public void render(T e, float yaw, float pt, PoseStack m, MultiBufferSource telas, int luz) {
        float t = e.tickCount + pt, giro = Mth.rotLerp(pt, e.yBodyRotO, e.yBodyRot), lado = Mth.wrapDegrees(Mth.rotLerp(pt, e.yHeadRotO, e.yHeadRot) - giro);
        Osso raiz = posar(e, t, pt, e.walkAnimation.position(pt), Math.min(1, e.walkAnimation.speed(pt)), Mth.lerp(pt, e.vooAntes, e.voo),
                -Mth.clamp(lado, -45, 45) * Mth.DEG_TO_RAD, Mth.clamp(e.getViewXRot(pt), -25, 30) * Mth.DEG_TO_RAD);
        m.pushPose();
        m.mulPose(Axis.YP.rotationDegrees(-giro));
        // Cresce de dentro da fumaça.
        float f = e.getScale() * Mth.clamp((t - 3) / 9F, 0.02F, 1);
        m.scale(f, f, f);
        raiz.armar(m.last().pose());
        m.popPose();
        VertexConsumer vc = telas.getBuffer(RenderType.entityCutout(GRAO));
        int machucado = LivingEntityRenderer.getOverlayCoords(e, 0);
        emitir(raiz, null, vc, luz, machucado, true);
        super.render(e, yaw, pt, m, telas, luz);
    }

    /** Manda a malha para a tela. Com {@code cortar}, face virada para o outro lado fica de fora: é metade do modelo. */
    static void emitir(Osso raiz, org.joml.Matrix4f onde, VertexConsumer vc, int luz, int machucado, boolean cortar) {
        if (onde != null) raiz.armar(onde);
        canto = 0;
        raiz.percorrer((x, y, z, nx, ny, nz, u, v, cor, material) -> {
            int i = canto * 8;
            p[i] = x;
            p[i + 1] = y;
            p[i + 2] = z;
            p[i + 3] = nx;
            p[i + 4] = ny;
            p[i + 5] = nz;
            p[i + 6] = u;
            p[i + 7] = v;
            tom[canto] = cor;
            if (++canto < 4) return;
            canto = 0;
            float ax = p[16] - p[0], ay = p[17] - p[1], az = p[18] - p[2], bx = p[24] - p[8], by = p[25] - p[9], bz = p[26] - p[10];
            if (cortar && (ay * bz - az * by) * p[0] + (az * bx - ax * bz) * p[1] + (ax * by - ay * bx) * p[2] >= 0) return;
            int claro = material == Osso.LUZ ? LightTexture.FULL_BRIGHT : luz;
            // Cristal deixa a luz entrar por todo lado: a normal da iluminação pende para cima, e o lado de baixo não apaga.
            float sobe = material == Osso.CRISTAL ? 0.75F : 0;
            for (int k = 0; k < 32; k += 8) {
                int c = material == Osso.METAL ? Osso.polir(tom[k >> 3], p[k + 3], p[k + 4], p[k + 5], p[k], p[k + 1], p[k + 2])
                        : material == Osso.CRISTAL ? Osso.lapidar(tom[k >> 3], p[k + 3], p[k + 4], p[k + 5], p[k], p[k + 1], p[k + 2], 0.25F) : tom[k >> 3];
                vc.addVertex(p[k], p[k + 1], p[k + 2], 0xFF000000 | c, p[k + 6], (Osso.faixa(material) * 80 + p[k + 7] * 64) / 400F, machucado, claro, p[k + 3] * (1 - sobe), p[k + 4] * (1 - sobe) + sobe, p[k + 5] * (1 - sobe));
            }
        });
    }

    public static final class Sapao extends DesenhoGigante<MestreSapo> {
        private Sapo sapo;

        public Sapao(EntityRendererProvider.Context c) {
            super(c);
        }

        @Override
        protected Osso posar(MestreSapo e, float t, float pt, float passo, float anda, float voo, float lado, float alto) {
            if (sapo == null) sapo = new Sapo();
            sapo.posar(t, passo, anda, voo, e.golpe(pt, 24), lado, alto);
            return sapo.raiz;
        }
    }

    public static final class Raposona extends DesenhoGigante<Kurama> {
        private Raposa raposa;

        public Raposona(EntityRendererProvider.Context c) {
            super(c);
        }

        @Override
        protected Osso posar(Kurama e, float t, float pt, float passo, float anda, float voo, float lado, float alto) {
            if (raposa == null) raposa = new Raposa();
            raposa.posar(t, passo, anda, voo, e.golpe(pt, 22), e.esfera(), lado, alto);
            return raposa.raiz;
        }
    }

    public static final class Cristalina extends DesenhoGigante<RaposaBoreal> {
        private static final java.util.concurrent.CompletableFuture<Boreal> PRONTA = java.util.concurrent.CompletableFuture.supplyAsync(Boreal::new);
        private Boreal boreal;

        public Cristalina(EntityRendererProvider.Context c) {
            super(c);
        }

        @Override
        protected Osso posar(RaposaBoreal e, float t, float pt, float passo, float anda, float voo, float lado, float alto) {
            // Fica pronta em segundo plano, para o jogo não engasgar na primeira vez.
            if (boreal == null) boreal = PRONTA.join();
            boreal.posar(t, passo, anda, voo, e.golpe(pt, 26), e.sopro(), lado, alto);
            return boreal.raiz;
        }

        /** Cristal guarda luz: nunca fica preto no escuro. */
        @Override
        protected int getBlockLightLevel(RaposaBoreal e, net.minecraft.core.BlockPos p) {
            return Math.max(11, super.getBlockLightLevel(e, p));
        }
    }

    /** Véus de aurora saindo das três caudas, pó de luz em volta e o sopro juntando na boca. */
    static void aurora(Brilho b, RaposaBoreal e, float pt) {
        double t = e.tickCount + pt, s = e.getScale() * Mth.clamp((t - 6) / 14, 0, 1);
        if (s <= 0) return;
        float giro = Mth.rotLerp(pt, e.yBodyRotO, e.yBodyRot);
        Vec3 pes = e.getPosition(pt).subtract(b.camera), f = Vec3.directionFromRotation(0, giro), l = new Vec3(f.z, 0, -f.x);
        final int q = 26;
        for (int k = 0; k < 3; k++) {
            double abre = k - 1;
            // No salto o corpo empina e a cauda desce junto.
            double voo = Mth.lerp(pt, e.vooAntes, e.voo);
            Vec3 raiz = pes.add(f.scale(-(12.6 + 1.8 * voo) * s)).add(l.scale(abre * 6.6 * s)).add(0, ((k == 1 ? 15.6 : 13.6) - 5.2 * voo) * s, 0);
            Vec3 antes = null, topoAntes = null;
            for (int i = 0; i <= q; i++) {
                double h = i / (double) q, onda = Math.sin(h * 7 - b.t * 1.9 + k * 1.8), alto = (0.3 + 3.4 * Math.sin(Math.PI * Math.min(1, h * 1.15 + 0.06))) * s;
                Vec3 p = raiz.add(f.scale(-h * 15 * s)).add(l.scale((abre * h * 4.5 + onda * 1.7 * h) * s)).add(0, (3.4 * h - 1.2 * h * h + 0.9 * h * Math.cos(h * 5 - b.t * 1.4 + k)) * s, 0), topo = p.add(l.scale(0.5 * onda * s)).add(0, alto, 0);
                if (antes != null) {
                    double a1 = 0.85 * (1 - (h - 1.0 / q)), a2 = 0.85 * (1 - h), pisca = 0.75 + 0.25 * Math.sin(i * 1.9 + b.t * 5);
                    int cor = Brilho.misturar(0x3CFFB4, 0x9A5CFF, Mth.clamp(h * 1.1 + 0.15 * onda, 0, 1));
                    b.quad(Brilho.Camada.LUZ, antes, a1 * pisca, p, a2 * pisca, topo, 0, topoAntes, 0, cor);
                    b.quad(Brilho.Camada.COR, antes, 0.4 * a1, p, 0.4 * a2, topo, 0, topoAntes, 0, cor);
                    b.fita(Brilho.Camada.LUZ, new Vec3[]{antes, p}, new double[]{0.22 * s, 0.22 * s}, 0xE8FFF6, new double[]{a1, a2}, 0.2);
                }
                antes = p;
                topoAntes = topo;
            }
        }
        for (int i = 0; i < 40; i++) {
            double h = (b.t * 0.16 + i * 0.618) % 1, g = i * 2.399 + b.t * 0.25, d = (3 + 3.5 * ((i * 0.377) % 1)) * s;
            b.orbe(Brilho.Camada.LUZ, pes.add(Math.cos(g) * d, 13 * h * s, Math.sin(g) * d), 0.16 * s, i % 2 == 0 ? 0x8CFFDC : 0xC8B0FF, Math.sin(Math.PI * h), 0.3);
        }
        double sopro = e.sopro();
        if (sopro <= 0) return;
        Vec3 boca = Invocacao.boca(e, giro, pes);
        b.sucao(boca, 7 * s, 40, 0x7CFFD8, 0.9, 1.5, 0.12 * s);
        b.orbe(Brilho.Camada.LUZ, boca, 3 * sopro * s, 0x5CF0C8, 0.8, 0);
        b.orbe(Brilho.Camada.COR, boca, 0.6 * sopro * s, 0xFFFFFF, 1, 0.5);
    }

    /** Energia que escapa do corpo e a esfera preta juntando na boca. */
    static void energia(Brilho b, Kurama e, float pt) {
        double f = e.esfera(), s = e.getScale();
        if (f <= 0) return;
        Vec3 pes = e.getPosition(pt).subtract(b.camera), boca = Invocacao.boca(e, Mth.rotLerp(pt, e.yBodyRotO, e.yBodyRot), pes);
        b.sucao(boca, 9 * s, 40, 0xFF4A5A, 0.9, 1.6, 0.14 * s);
        b.sucao(boca, 9 * s, 30, 0x5A7CFF, 0.9, 1.3, 0.14 * s);
        esfera(b, boca, (0.6 + 1.4 * s) * f);
        b.anel(Brilho.Camada.LUZ, pes.add(0, 0.1, 0), new Vec3(1, 0, 0), new Vec3(0, 0, 1), 9 * s * (1 - (b.t * 1.4) % 1), 0.6, Poder.KURAMA.cor, 0.6 * f);
    }

    static void esfera(Brilho b, Vec3 c, double r) {
        b.orbe(Brilho.Camada.LUZ, c, r * 3.4, 0x9A3CFF, 0.6, 0);
        b.orbe(Brilho.Camada.COR, c, r * 1.05, 0x12001E, 1, 0.9);
        b.anel(Brilho.Camada.LUZ, c, b.direita, b.cima, r * 1.08, r * 0.25, 0xC070FF, 0.9);
        for (int i = 0; i < 4; i++) DesenhoPoderes.orbita(b, c, r * (1.15 + 0.1 * i), i * 1.1, i * 1.9, b.t * (8 + i), r * 0.06, i % 2 == 0 ? 0xFF5A6A : 0x6A8CFF, 0.9);
    }
}
