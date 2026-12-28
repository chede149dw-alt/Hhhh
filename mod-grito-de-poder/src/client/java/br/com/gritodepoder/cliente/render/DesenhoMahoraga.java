package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.GritoDePoder;
import br.com.gritodepoder.entidade.Mahoraga;
import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;
import net.minecraft.client.model.EntityModel;
import net.minecraft.client.model.geom.ModelLayerLocation;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.CubeDeformation;
import net.minecraft.client.model.geom.builders.CubeListBuilder;
import net.minecraft.client.model.geom.builders.LayerDefinition;
import net.minecraft.client.model.geom.builders.MeshDefinition;
import net.minecraft.client.model.geom.builders.PartDefinition;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.client.renderer.entity.MobRenderer;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.util.Mth;

/** O general: corpo branco enorme, asas no lugar dos olhos, espada presa no braço e a roda de oito pontas em cima da cabeça. */
public final class DesenhoMahoraga extends MobRenderer<Mahoraga, DesenhoMahoraga.Modelo> {
    public static final ModelLayerLocation CAMADA = new ModelLayerLocation(GritoDePoder.id("mahoraga"), "main");
    private static final ResourceLocation TEXTURA = GritoDePoder.id("textures/entity/mahoraga.png");
    private static final float ESCALA = 2.1F;

    public DesenhoMahoraga(EntityRendererProvider.Context c) {
        super(c, new Modelo(c.bakeLayer(CAMADA)), 0.9F);
    }

    @Override
    public ResourceLocation getTextureLocation(Mahoraga e) {
        return TEXTURA;
    }

    @Override
    protected void scale(Mahoraga e, PoseStack m, float pt) {
        m.scale(ESCALA, ESCALA, ESCALA);
        // Sai da sombra no chão.
        float f = Mth.clamp((e.tickCount + pt - 6) / (Mahoraga.NASCER - 10F), 0, 1);
        m.translate(0, 2.35F * (1 - f) * (1 - f), 0);
    }

    static final class Modelo extends EntityModel<Mahoraga> {
        private final ModelPart raiz, corpo, cabeca, roda, bracoD, bracoE, pernaD, pernaE, tranca;

        Modelo(ModelPart raiz) {
            this.raiz = raiz;
            corpo = raiz.getChild("corpo");
            cabeca = corpo.getChild("cabeca");
            tranca = cabeca.getChild("tranca");
            roda = corpo.getChild("roda");
            bracoD = corpo.getChild("braco_d");
            bracoE = corpo.getChild("braco_e");
            pernaD = raiz.getChild("perna_d");
            pernaE = raiz.getChild("perna_e");
        }

        @Override
        public void setupAnim(Mahoraga e, float passo, float forca, float idade, float giraCabeca, float inclina) {
            float pt = idade - e.tickCount;
            float f = Math.min(1, forca) * 0.9F, respira = Mth.sin(idade * 0.09F);
            pernaD.xRot = Mth.cos(passo * 0.45F) * f;
            pernaE.xRot = -pernaD.xRot;
            corpo.xRot = 0.08F + 0.12F * f;
            corpo.y = 12 + 0.15F * respira;
            cabeca.yRot = Mth.clamp(giraCabeca, -60, 60) * Mth.DEG_TO_RAD;
            cabeca.xRot = inclina * Mth.DEG_TO_RAD - corpo.xRot;
            tranca.xRot = 0.25F + 0.5F * f + 0.06F * respira;
            bracoD.xRot = -0.25F - Mth.cos(passo * 0.45F) * f * 0.7F;
            bracoE.xRot = -0.15F + Mth.cos(passo * 0.45F) * f * 0.8F;
            bracoD.zRot = 0.2F + 0.03F * respira;
            bracoE.zRot = -0.2F - 0.03F * respira;
            bracoD.yRot = corpo.yRot = 0;
            if (attackTime > 0) {
                // Corte: ergue a espada, desce atravessando o corpo.
                float t = attackTime, sobe = Mth.clamp(t / 0.25F, 0, 1), desce = Mth.clamp((t - 0.25F) / 0.35F, 0, 1), volta = Mth.clamp((t - 0.6F) / 0.4F, 0, 1);
                float golpe = (-2.7F * sobe + 2.6F * desce) * (1 - volta);
                bracoD.xRot = Mth.lerp(volta, golpe, bracoD.xRot);
                bracoD.yRot = -0.5F * desce * (1 - volta);
                corpo.yRot = (0.35F * sobe - 0.8F * desce) * (1 - volta);
            }
            // A roda só gira quando ele se adapta.
            roda.yRot = Mth.lerp(pt, e.giroAntes, e.giro) * Mth.DEG_TO_RAD;
            roda.y = -22.5F + 0.4F * respira;
        }

        @Override
        public void renderToBuffer(PoseStack m, VertexConsumer v, int luz, int camada, int cor) {
            raiz.render(m, v, luz, camada, cor);
        }
    }

    /** Medidas em pixels: 16 por bloco, antes da escala. O desenho da textura (gerar_recursos.py) segue estes mesmos cantos. */
    public static LayerDefinition criar() {
        MeshDefinition malha = new MeshDefinition();
        PartDefinition r = malha.getRoot();
        PartDefinition corpo = r.addOrReplaceChild("corpo", CubeListBuilder.create()
                .texOffs(0, 16).addBox(-5.5F, -13, -3, 11, 7, 6)
                .texOffs(0, 30).addBox(-4, -6.5F, -2.5F, 8, 7, 5), PartPose.offset(0, 12, 0));
        PartDefinition cabeca = corpo.addOrReplaceChild("cabeca", CubeListBuilder.create()
                .texOffs(0, 0).addBox(-3, -7, -3.5F, 6, 7, 6)
                .texOffs(26, 0).addBox(-2, -1.4F, -4, 4, 2, 5), PartPose.offset(0, -12.5F, 0));
        // Duas asas de cada lado, saindo de onde estariam os olhos.
        for (int s = -1; s <= 1; s += 2)
            for (int i = 0; i < 2; i++)
                cabeca.addOrReplaceChild("asa" + s + i, CubeListBuilder.create().texOffs(48, i * 5).mirror(s < 0).addBox(s > 0 ? 0 : -8, -1.5F, -0.4F, 8, 3, 0.8F),
                        PartPose.offsetAndRotation(s * 1.6F, -4.4F + i * 1.8F, -3.4F, 0, s * 0.55F, s * (-0.55F + i * 0.5F)));
        cabeca.addOrReplaceChild("tranca", CubeListBuilder.create().texOffs(72, 0).addBox(-1.2F, 0, 0, 2.4F, 15, 2.4F), PartPose.offsetAndRotation(0, -5.5F, 2, 0.25F, 0, 0));

        PartDefinition roda = corpo.addOrReplaceChild("roda", CubeListBuilder.create().texOffs(84, 0).addBox(-1.5F, -1, -1.5F, 3, 2, 3), PartPose.offsetAndRotation(0, -22.5F, 0, 0.32F, 0, 0));
        for (int i = 0; i < 8; i++) {
            float a = i * Mth.PI / 4;
            roda.addOrReplaceChild("raio" + i, CubeListBuilder.create()
                    .texOffs(84, 6).addBox(1, -0.5F, -0.5F, 8, 1, 1)
                    .texOffs(84, 9).addBox(8.6F, -0.9F, -0.9F, 1.8F, 1.8F, 1.8F), PartPose.rotation(0, a, 0));
            roda.addOrReplaceChild("aro" + i, CubeListBuilder.create().texOffs(96, 9).addBox(5.8F, -0.6F, -2.6F, 1.2F, 1.2F, 5.2F), PartPose.rotation(0, a + Mth.PI / 8, 0));
        }

        PartDefinition bracoD = corpo.addOrReplaceChild("braco_d", CubeListBuilder.create()
                .texOffs(36, 16).addBox(-4, -2, -2.5F, 4.5F, 8, 5)
                .texOffs(36, 30).addBox(-3.6F, 5.5F, -2, 3.8F, 8, 4), PartPose.offset(-5.8F, -11, 0));
        // Lâmina presa no antebraço, passando da mão.
        bracoD.addOrReplaceChild("espada", CubeListBuilder.create()
                .texOffs(84, 18).addBox(-0.5F, -1, -1.5F, 1, 19, 3)
                .texOffs(84, 42).addBox(-0.9F, -2, -2, 1.8F, 2, 4), PartPose.offsetAndRotation(-4, 5, 0, -0.12F, 0, 0));
        corpo.addOrReplaceChild("braco_e", CubeListBuilder.create().mirror()
                .texOffs(36, 16).addBox(-0.5F, -2, -2.5F, 4.5F, 8, 5)
                .texOffs(36, 30).addBox(-0.2F, 5.5F, -2, 3.8F, 8, 4), PartPose.offset(5.8F, -11, 0));

        for (int s = -1; s <= 1; s += 2)
            r.addOrReplaceChild(s < 0 ? "perna_d" : "perna_e", CubeListBuilder.create().mirror(s > 0)
                    .texOffs(58, 16).addBox(-2.5F, 0, -2.5F, 5, 9, 5, new CubeDeformation(0.25F))
                    .texOffs(58, 32).addBox(-1.8F, 8.5F, -2, 3.6F, 3.5F, 4)
                    .texOffs(58, 42).addBox(-2, 10.8F, -3.6F, 4, 1.2F, 3), PartPose.offset(s * 2.5F, 12, 0));
        return LayerDefinition.create(malha, 128, 64);
    }
}
