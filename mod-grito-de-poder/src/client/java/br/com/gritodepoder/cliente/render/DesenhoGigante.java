package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.GritoDePoder;
import br.com.gritodepoder.cliente.render.gigante.Osso;
import br.com.gritodepoder.cliente.render.gigante.Raposa;
import br.com.gritodepoder.cliente.render.gigante.Sapo;
import br.com.gritodepoder.entidade.Invocado;
import br.com.gritodepoder.entidade.Kurama;
import br.com.gritodepoder.entidade.MestreSapo;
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
            for (int k = 0; k < 32; k += 8) {
                int c = material == Osso.METAL ? Osso.polir(cor, p[k + 3], p[k + 4], p[k + 5], p[k], p[k + 1], p[k + 2]) : tom[k >> 3];
                vc.addVertex(p[k], p[k + 1], p[k + 2], 0xFF000000 | c, p[k + 6], (Osso.faixa(material) * 80 + p[k + 7] * 64) / 320F, machucado, claro, p[k + 3], p[k + 4], p[k + 5]);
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
