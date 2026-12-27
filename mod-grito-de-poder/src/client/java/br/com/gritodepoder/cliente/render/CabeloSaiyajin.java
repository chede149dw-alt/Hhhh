package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.GritoDePoder;
import br.com.gritodepoder.cliente.VisaoLutador;
import br.com.gritodepoder.cliente.Visoes;
import br.com.gritodepoder.poder.Poder;
import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;
import net.minecraft.client.model.PlayerModel;
import net.minecraft.client.player.AbstractClientPlayer;
import net.minecraft.client.renderer.LightTexture;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.entity.RenderLayerParent;
import net.minecraft.client.renderer.entity.layers.RenderLayer;
import net.minecraft.client.renderer.texture.OverlayTexture;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.phys.Vec3;

/** O cabelo dourado e espetado, por cima da cabeça do jogador. */
public final class CabeloSaiyajin extends RenderLayer<AbstractClientPlayer, PlayerModel<AbstractClientPlayer>> {
    private static final ResourceLocation TEXTURA = GritoDePoder.id("textures/entity/cabelo.png");
    private static final int LADOS = 6, PARTES = 7;
    private static final int RAIZ = 0xF7A90F, MEIO = 0xFFD733, PONTA = 0xFFF07A;

    /** Mecha: raiz (x, y, z), ponta (x, y, z), largura e profundidade da base, curva. Em pixels da cabeça; -y é para cima e -z é a frente. */
    private static final double[][] MECHAS = {
            // topo: uma mecha grande no meio e as outras abrindo em leque, com alturas diferentes
            {0.3, -6.8, 0, 1.6, -20.0, 2.0, 5.0, 4.6, 0.8},
            {-2.0, -6.8, -0.4, -4.6, -17.8, 1.0, 4.6, 4.4, 1.2},
            {2.4, -6.8, -0.4, 6.6, -16.6, 1.0, 4.6, 4.4, 1.2},
            {-1.4, -6.8, 2.2, -2.4, -16.6, 7.4, 4.4, 4.2, 1.2},
            {1.8, -6.8, 2.2, 4.0, -15.6, 7.6, 4.4, 4.2, 1.2},
            {-1.0, -7.0, -2.4, -2.2, -15.8, -3.0, 4.0, 3.4, 0.6},
            {2.0, -7.0, -2.4, 3.8, -14.4, -3.4, 3.8, 3.4, 0.6},
            // laterais
            {-3.2, -6.4, -0.2, -9.6, -14.0, 1.0, 4.2, 4.4, 1.5},
            {3.2, -6.4, -0.2, 10.0, -13.0, 1.0, 4.2, 4.4, 1.5},
            {-3.4, -4.8, 1.2, -9.8, -9.0, 3.0, 3.6, 4.0, 1.4},
            {3.4, -4.8, 1.2, 10.0, -8.4, 3.0, 3.6, 4.0, 1.4},
            {-3.4, -3.2, 2.4, -7.8, -4.6, 5.0, 2.8, 3.0, 1.0},
            {3.4, -3.2, 2.4, 7.8, -4.2, 5.0, 2.8, 3.0, 1.0},
            // nuca
            {0, -6.4, 3.0, 0.4, -12.6, 11.2, 4.6, 3.8, 1.4},
            {-2.2, -5.0, 3.0, -5.4, -9.4, 9.8, 4.0, 3.4, 1.3},
            {2.2, -5.0, 3.0, 5.6, -9.0, 9.8, 4.0, 3.4, 1.3},
            {-1.6, -2.8, 3.2, -2.8, -3.2, 8.6, 3.6, 2.8, 1.0},
            {1.6, -2.8, 3.2, 3.0, -3.0, 8.4, 3.6, 2.8, 1.0},
            // franja: duas mechas para fora e três caindo na testa
            {-2.8, -7.2, -3.0, -7.2, -11.8, -6.4, 3.4, 3.0, 1.2},
            {3.0, -7.2, -3.0, 7.6, -11.2, -6.2, 3.4, 3.0, 1.2},
            {-2.4, -8.0, -3.8, -3.7, -3.4, -5.4, 2.8, 1.6, 1.6},
            {-0.2, -8.0, -4.0, -0.8, -3.6, -5.9, 2.8, 1.6, 2.0},
            {2.3, -8.0, -3.8, 3.8, -3.8, -5.3, 2.8, 1.6, 1.5},
    };

    public CabeloSaiyajin(RenderLayerParent<AbstractClientPlayer, PlayerModel<AbstractClientPlayer>> pai) {
        super(pai);
    }

    @Override
    public void render(PoseStack pose, MultiBufferSource buffers, int luz, AbstractClientPlayer p, float passo, float velocidade,
                       float pt, float idade, float yaw, float pitch) {
        VisaoLutador v = Visoes.de(p.getId());
        if (v == null || !v.com(Poder.SUPER_SAIYAJIN) || p.isInvisible()) return;
        pose.pushPose();
        getParentModel().head.translateAndRotate(pose);
        pose.scale(1 / 16F, 1 / 16F, 1 / 16F);
        VertexConsumer vc = buffers.getBuffer(RenderType.entityCutoutNoCull(TEXTURA));
        PoseStack.Pose ult = pose.last();
        touca(vc, ult);
        for (int i = 0; i < MECHAS.length; i++) {
            // Balanço de leve, como se a energia soprasse de baixo para cima.
            double b = 0.35 * Math.sin(idade * 0.55 + i * 1.3), c = 0.3 * Math.cos(idade * 0.43 + i * 2.1);
            mecha(vc, ult, MECHAS[i], b, c);
        }
        pose.popPose();
    }

    /** Cobre o cabelo original da skin em cima, atrás e dos lados, deixando o rosto livre. */
    private static void touca(VertexConsumer vc, PoseStack.Pose pose) {
        double f = 4.55, topo = -8.65;
        // topo
        face(vc, pose, v(-f, topo, -f), v(f, topo, -f), v(f, topo, f), v(-f, topo, f), new Vec3(0, -1, 0), MEIO, MEIO);
        // atrás
        face(vc, pose, v(-f, topo, f), v(f, topo, f), v(f, -1.2, f), v(-f, -1.2, f), new Vec3(0, 0, 1), MEIO, RAIZ);
        for (int s = -1; s <= 1; s += 2) {
            // lado de trás desce mais; na frente fica só a costeleta
            face(vc, pose, v(s * f, topo, 0), v(s * f, topo, f), v(s * f, -1.8, f), v(s * f, -3.2, 0), new Vec3(s, 0, 0), MEIO, RAIZ);
            face(vc, pose, v(s * f, topo, -f), v(s * f, topo, 0), v(s * f, -3.2, 0), v(s * f, -5.8, -f), new Vec3(s, 0, 0), MEIO, RAIZ);
        }
        // Linha da testa em bicos, para não parecer uma faixa e ainda esconder o cabelo da skin.
        double[] bicos = {-3.4, -5.0, -4.2, -5.1, -4.3, -3.4};
        for (int i = 0; i < 6; i++) {
            double x1 = -f + 2 * f * i / 6, x2 = -f + 2 * f * (i + 1) / 6, xm = (x1 + x2) / 2;
            Vec3 bico = v(xm, bicos[i], -f);
            face(vc, pose, v(x1, topo, -f), v(x2, topo, -f), v(x2, -5.9, -f), v(x1, -5.9, -f), new Vec3(0, 0, -1), MEIO, RAIZ);
            face(vc, pose, v(x1, -5.9, -f), v(x2, -5.9, -f), bico, bico, new Vec3(0, 0, -1), RAIZ, MEIO);
        }
    }

    private static void mecha(VertexConsumer vc, PoseStack.Pose pose, double[] m, double bx, double bz) {
        Vec3 raiz = v(m[0], m[1], m[2]), ponta = v(m[3] + bx, m[4], m[5] + bz);
        Vec3 eixo = ponta.subtract(raiz).normalize();
        Vec3 lado = eixo.cross(Math.abs(eixo.z) > 0.9 ? v(1, 0, 0) : v(0, 0, 1)).normalize(), fundo = eixo.cross(lado);
        Vec3 fora = v(raiz.x, 0, raiz.z).lengthSqr() < 0.5 ? Vec3.ZERO : v(raiz.x, 0, raiz.z).normalize();
        Vec3[][] aneis = new Vec3[PARTES + 1][LADOS];
        for (int i = 0; i <= PARTES; i++) {
            double f = (double) i / PARTES;
            // A barriga para fora no meio é o que faz a mecha parecer curva e não um cone.
            Vec3 c = raiz.lerp(ponta, f).add(fora.scale(m[8] * Math.sin(Math.PI * f)));
            double esp = Math.pow(1 - Math.pow(f, 1.35), 0.85);
            for (int k = 0; k < LADOS; k++) {
                double g = Math.PI * 2 * k / LADOS;
                aneis[i][k] = c.add(lado.scale(Math.cos(g) * m[6] * 0.62 * esp)).add(fundo.scale(Math.sin(g) * m[7] * 0.62 * esp));
            }
        }
        for (int i = 0; i < PARTES; i++) {
            double f1 = (double) i / PARTES, f2 = (double) (i + 1) / PARTES;
            for (int k = 0; k < LADOS; k++) {
                int q = (k + 1) % LADOS;
                double g = Math.PI * 2 * (k + 0.5) / LADOS;
                Vec3 n = lado.scale(Math.cos(g)).add(fundo.scale(Math.sin(g)));
                // Faces alternadas mais escuras marcam os gomos, no estilo de desenho.
                double tom = k % 2 == 0 ? 1 : 0.86;
                face(vc, pose, aneis[i + 1][k], aneis[i + 1][q], aneis[i][q], aneis[i][k], n,
                        Brilho.escurecer(degrade(f2), tom), Brilho.escurecer(degrade(f1), tom));
            }
        }
    }

    private static int degrade(double f) {
        return f < 0.35 ? misturar(RAIZ, MEIO, f / 0.35) : misturar(MEIO, PONTA, (f - 0.35) / 0.65);
    }

    private static int misturar(int a, int b, double f) {
        int r = (int) ((a >> 16 & 255) + ((b >> 16 & 255) - (a >> 16 & 255)) * f);
        int g = (int) ((a >> 8 & 255) + ((b >> 8 & 255) - (a >> 8 & 255)) * f);
        int c = (int) ((a & 255) + ((b & 255) - (a & 255)) * f);
        return r << 16 | g << 8 | c;
    }

    private static Vec3 v(double x, double y, double z) {
        return new Vec3(x, y, z);
    }

    private static void face(VertexConsumer vc, PoseStack.Pose pose, Vec3 a, Vec3 b, Vec3 c, Vec3 d, Vec3 n, int corCima, int corBaixo) {
        vert(vc, pose, a, n, corCima, 0, 0);
        vert(vc, pose, b, n, corCima, 1, 0);
        vert(vc, pose, c, n, corBaixo, 1, 1);
        vert(vc, pose, d, n, corBaixo, 0, 1);
    }

    private static void vert(VertexConsumer vc, PoseStack.Pose pose, Vec3 p, Vec3 n, int rgb, float u, float w) {
        // O jogo escurece o que não olha para cima. Puxar a normal para cima deixa o dourado aceso, com só um resto de sombra.
        n = n.add(0, -2.2, 0).normalize();
        vc.addVertex(pose, (float) p.x, (float) p.y, (float) p.z).setColor(0xFF000000 | rgb).setUv(u, w)
                .setOverlay(OverlayTexture.NO_OVERLAY).setLight(LightTexture.FULL_BRIGHT)
                .setNormal(pose, (float) n.x, (float) n.y, (float) n.z);
    }
}
