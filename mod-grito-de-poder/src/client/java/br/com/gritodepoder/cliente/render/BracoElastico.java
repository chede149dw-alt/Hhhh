package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.cliente.VisaoLutador;
import br.com.gritodepoder.cliente.Visoes;
import br.com.gritodepoder.poder.Fase;
import br.com.gritodepoder.poder.Poder;
import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;
import net.fabricmc.fabric.api.client.rendering.v1.WorldRenderContext;
import net.minecraft.client.Minecraft;
import net.minecraft.client.model.PlayerModel;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.player.AbstractClientPlayer;
import net.minecraft.client.renderer.LevelRenderer;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.entity.player.PlayerRenderer;
import net.minecraft.client.renderer.texture.OverlayTexture;
import net.minecraft.world.phys.Vec3;
import org.joml.Quaternionf;
import org.joml.Vector3f;

/** Gomu Gomu no Pistol: o braço do próprio jogador, com a skin dele, esticado até o alvo. */
final class BracoElastico {
    private BracoElastico() {
    }

    static void desenhar(WorldRenderContext ctx) {
        Minecraft mc = Minecraft.getInstance();
        if (mc.level == null || ctx.consumers() == null) return;
        float pt = ctx.tickCounter().getGameTimeDeltaPartialTick(false);
        for (VisaoLutador v : Visoes.todas()) {
            if (!v.em(Poder.GOMU_GOMU, Fase.SOLTANDO) || !(mc.level.getEntity(v.entidade) instanceof AbstractClientPlayer p)) continue;
            if (!(mc.getEntityRenderDispatcher().getRenderer(p) instanceof PlayerRenderer pr)) continue;
            boolean primeira = p == ctx.camera().getEntity() && !ctx.camera().isDetached();
            Vec3 cam = ctx.camera().getPosition(), olho = p.getEyePosition(pt).subtract(cam), olhar = p.getViewVector(pt);
            Vec3 lado = olhar.cross(new Vec3(0, 1, 0)).normalize();
            Vec3 ombro = olho.add(lado.scale(primeira ? 0.42 : 0.36)).add(0, primeira ? -0.36 : -0.28, 0).add(olhar.scale(primeira ? 0.25 : 0.05));
            Vec3 punho = olho.add(olhar.scale(v.alcance(pt))).add(0, -0.1, 0);
            braco(ctx.matrixStack() == null ? new PoseStack() : ctx.matrixStack(), ctx, pr.getModel(), p, ombro, punho, LevelRenderer.getLightColor(mc.level, p.blockPosition().above()));
        }
    }

    private static void braco(PoseStack pose, WorldRenderContext ctx, PlayerModel<AbstractClientPlayer> m, AbstractClientPlayer p, Vec3 de, Vec3 ate, int luz) {
        VertexConsumer vc = ctx.consumers().getBuffer(RenderType.entityTranslucent(p.getSkin().texture()));
        Vec3 d = ate.subtract(de);
        double comp = d.length();
        if (comp < 0.3) return;
        Quaternionf giro = new Quaternionf().rotationTo(new Vector3f(0, 1, 0), new Vector3f((float) (d.x / comp), (float) (d.y / comp), (float) (d.z / comp)));
        pose.pushPose();
        pose.translate(de.x, de.y, de.z);
        pose.mulPose(giro);
        // O elástico é mais fino que o punho; por isso o braço é desenhado duas vezes.
        ModelPart[] partes = {m.rightArm, m.rightSleeve};
        for (ModelPart b : partes) {
            // Pose neutra: o braço do modelo pende para baixo no próprio eixo, do ombro (−2) ao punho (10).
            float x = b.x, y = b.y, z = b.z, rx = b.xRot, ry = b.yRot, rz = b.zRot;
            b.setPos(0, 0, 0);
            b.setRotation(0, 0, 0);
            boolean ligado = b.visible;
            b.visible = true;
            pose.pushPose();
            float fino = 0.72F;
            pose.scale(fino, (float) ((comp - 0.45) * 16 / 12), fino);
            pose.translate(1 / 16F, 2 / 16F, 0);
            b.render(pose, vc, luz, OverlayTexture.NO_OVERLAY);
            pose.popPose();
            // Punho no tamanho normal, um pouco maior, na ponta.
            pose.pushPose();
            pose.translate(0, comp - 1.02, 0);
            pose.scale(1.35F, 1.35F, 1.35F);
            pose.translate(1 / 16F, 2 / 16F, 0);
            b.render(pose, vc, luz, OverlayTexture.NO_OVERLAY);
            pose.popPose();
            b.setPos(x, y, z);
            b.setRotation(rx, ry, rz);
            b.visible = ligado;
        }
        pose.popPose();
    }
}
