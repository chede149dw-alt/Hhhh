package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.GritoDePoder;
import br.com.gritodepoder.cliente.VisaoLutador;
import br.com.gritodepoder.cliente.Visoes;
import br.com.gritodepoder.cliente.render.gigante.Armadura;
import br.com.gritodepoder.poder.Constelacao;
import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;
import com.mojang.math.Axis;
import net.minecraft.client.Minecraft;
import net.minecraft.client.model.PlayerModel;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.player.AbstractClientPlayer;
import net.minecraft.client.renderer.LightTexture;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.entity.RenderLayerParent;
import net.minecraft.client.renderer.entity.layers.RenderLayer;
import net.minecraft.client.renderer.texture.OverlayTexture;
import net.minecraft.resources.ResourceLocation;

/** Veste o jogador: as peças saem da estrela, formam a constelação no ar e vêm uma a uma para o corpo. */
public final class CamadaArmadura extends RenderLayer<AbstractClientPlayer, PlayerModel<AbstractClientPlayer>> {
    private static final ResourceLocation GRAO = GritoDePoder.id("textures/entity/grao.png");
    private static final Armadura[] FEITAS = new Armadura[Constelacao.values().length];
    /** Meio de cada peça, em pixels a partir da junta. */
    private static final float[][] MEIO = {{0, 6}, {0, -4}, {0, -11}, {-1, 1}, {1, 1}, {-1, -7}, {1, -7}, {0, -8}, {0, -8}};
    /** Ordem de encaixe: dos pés para a cabeça. */
    private static final int[] VEZ = {8, 5, 4, 6, 7, 2, 3, 0, 1};
    static final double LARGO = 2.5, ALTO = 1.6, CENTRO = 3.4;

    public CamadaArmadura(RenderLayerParent<AbstractClientPlayer, PlayerModel<AbstractClientPlayer>> pai) {
        super(pai);
    }

    static Armadura de(Constelacao c) {
        int i = c.ordinal();
        if (FEITAS[i] == null) FEITAS[i] = new Armadura(i, c.poder.cor, c.estrelas, c.linhas);
        return FEITAS[i];
    }

    /** Lugar da peça no desenho das estrelas, de -1 a 1. */
    static double[] ponto(Constelacao c, int peca) {
        double x = peca / (Armadura.PECAS - 1.0) * (c.estrelas.length - 1);
        int i = Math.min((int) x, c.estrelas.length - 2);
        double f = x - i;
        return new double[]{c.estrelas[i][0] + (c.estrelas[i + 1][0] - c.estrelas[i][0]) * f, c.estrelas[i][1] + (c.estrelas[i + 1][1] - c.estrelas[i][1]) * f};
    }

    /** Ticks em que a peça sai da constelação. */
    static double parte(int peca) {
        return Constelacao.VEM + VEZ[peca] * (Constelacao.VESTIR - 12 - Constelacao.VEM) / 8.0;
    }

    private static double macio(double t) {
        t = Math.clamp(t, 0, 1);
        return t * t * (3 - 2 * t);
    }

    @Override
    public void render(PoseStack m, MultiBufferSource telas, int luz, AbstractClientPlayer p, float passo, float forca, float pt, float idade, float gira, float inclina) {
        VisaoLutador v = Visoes.de(p.getId());
        Constelacao c = v == null ? null : Constelacao.de(v.transformacao);
        if (c == null || p.isInvisible()) return;
        double t = v.vestindo + pt;
        if (t < Constelacao.CAI) return;
        Armadura a = de(c);
        PlayerModel<AbstractClientPlayer> b = getParentModel();
        ModelPart[] parte = {b.head, b.body, b.body, b.rightArm, b.leftArm, b.rightArm, b.leftArm, b.rightLeg, b.leftLeg};
        VertexConsumer vc = telas.getBuffer(RenderType.entityCutoutNoCull(GRAO));
        boolean cortar = Minecraft.getInstance().screen == null;
        for (int i = 0; i < Armadura.PECAS; i++) {
            double abre = macio((t - Constelacao.CAI) / (Constelacao.FORMA - Constelacao.CAI)), vem = macio((t - parte(i)) / 12);
            m.pushPose();
            if (vem < 1) {
                double[] e = ponto(c, i);
                ModelPart q = parte[i];
                // Do chão (a estrela) para o desenho no ar, e do desenho para o corpo, numa curva por fora.
                double x = e[0] * LARGO * abre, y = 1.4 + (-CENTRO - e[1] * ALTO - 1.4) * abre, z = 0;
                double cx = (q.x + MEIO[i][0]) / 16, cy = (q.y - MEIO[i][1]) / 16, volta = Math.sin(Math.PI * vem);
                m.translate((x - cx) * (1 - vem) + volta * 0.7 * Math.signum(e[0] + 0.01), (y - cy) * (1 - vem), z * (1 - vem) - volta * 0.8);
                q.translateAndRotate(m);
                float giro = (float) ((1 - vem) * (t * 9 + i * 40)), tam = (float) (abre * (1.7 - 0.7 * vem));
                m.translate(MEIO[i][0] / 16, -MEIO[i][1] / 16, 0);
                m.mulPose(Axis.YP.rotationDegrees(giro));
                m.scale(tam, tam, tam);
                m.translate(-MEIO[i][0] / 16, MEIO[i][1] / 16, 0);
            } else parte[i].translateAndRotate(m);
            m.scale(1 / 16F, -1 / 16F, -1 / 16F);
            int claro = vem < 1 ? LightTexture.FULL_BRIGHT : Math.max(luz, LightTexture.pack(6, 0));
            DesenhoGigante.emitir(a.peca[i], m.last().pose(), vc, claro, OverlayTexture.NO_OVERLAY, cortar);
            m.popPose();
        }
    }
}
