package br.com.povminecraft;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.math.Axis;
import net.fabricmc.fabric.api.client.rendering.v1.WorldRenderContext;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.Font;
import net.minecraft.client.renderer.LevelRenderer;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.texture.OverlayTexture;
import net.minecraft.core.BlockPos;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.phys.Vec3;

import java.nio.file.Path;
import java.util.List;
import java.util.Map;

/** Cartazes e letreiros presos no mundo, nome dos personagens e balões de fala. */
final class Letreiros {
    static class Imagem {
        String arquivo;
        double[] p;
        float giro, larg, alt;
        boolean brilha;
        transient ResourceLocation id;
    }

    private Letreiros() {
    }

    static void carregar(Path pasta, List<Imagem> l) {
        for (int i = 0; i < l.size(); i++) l.get(i).id = Boneco.carregar(pasta.resolve(l.get(i).arquivo), "imagem" + i);
    }

    static void desenhar(WorldRenderContext ctx, List<Imagem> imagens, Map<String, LivingEntity> elenco, Map<String, String> nomes, Map<String, String> falas, Map<String, Float> alturas) {
        Minecraft mc = Minecraft.getInstance();
        PoseStack ps = ctx.matrixStack();
        Vec3 cam = ctx.camera().getPosition();
        var buf = mc.renderBuffers().bufferSource();
        if (imagens != null) for (Imagem g : imagens) {
            ps.pushPose();
            ps.translate(g.p[0] - cam.x, g.p[1] - cam.y, g.p[2] - cam.z);
            ps.mulPose(Axis.YP.rotationDegrees(-g.giro));
            int luz = g.brilha ? 0xF000F0 : LevelRenderer.getLightColor(mc.level, BlockPos.containing(g.p[0], g.p[1], g.p[2]));
            var vc = buf.getBuffer(RenderType.entityCutoutNoCull(g.id));
            float a = g.larg / 2, h = g.alt / 2;
            var e = ps.last();
            // giro 0 = de frente para quem olha para +z
            float[][] q = {{a, -h, 0, 1}, {-a, -h, 1, 1}, {-a, h, 1, 0}, {a, h, 0, 0}};
            for (float[] v : q) vc.addVertex(e, v[0], v[1], 0).setColor(-1).setUv(v[2], v[3]).setOverlay(OverlayTexture.NO_OVERLAY).setLight(luz).setNormal(e, 0, g.brilha ? 1 : 0, g.brilha ? 0 : -1);
            ps.popPose();
        }
        elenco.forEach((quem, ent) -> {
            float alt = alturas.getOrDefault(quem, 1F);
            String nome = nomes.get(quem), fala = falas.get(quem);
            Vec3 p = ent.position();
            if (nome != null) texto(ctx, buf, nome, p.add(0, (alt > 1.1 ? 2.72 : 2.42) * alt, 0), 0.022F, false);
            if (fala != null) {
                Vec3 peito = p.add(0, 1.12 * alt, 0), para = cam.subtract(peito).multiply(1, 0, 1).normalize();
                texto(ctx, buf, fala, peito.add(para.scale(0.62 * alt)), 0.0125F, true);
            }
        });
        buf.endBatch();
    }

    private static void texto(WorldRenderContext ctx, net.minecraft.client.renderer.MultiBufferSource.BufferSource buf, String s, Vec3 p, float t, boolean balao) {
        Minecraft mc = Minecraft.getInstance();
        PoseStack ps = ctx.matrixStack();
        Vec3 cam = ctx.camera().getPosition();
        ps.pushPose();
        ps.translate(p.x - cam.x, p.y - cam.y, p.z - cam.z);
        ps.mulPose(ctx.camera().rotation());
        ps.scale(t, -t, t);
        String[] linhas = s.split("\\|");
        // Primeiro só os fundos, depois as letras: juntos, o fundo de uma letra escurece a vizinha.
        for (int passo = 0; passo < 2; passo++) {
            for (int i = 0; i < linhas.length; i++)
                mc.font.drawInBatch(linhas[i], -mc.font.width(linhas[i]) / 2F, i * 10 - linhas.length * 5, 0xFFFFFFFF, false, ps.last().pose(), buf,
                        Font.DisplayMode.SEE_THROUGH, passo == 1 ? 0 : balao ? 0xB0000000 : 0x40000000, 0xF000F0);
            buf.endBatch();
        }
        ps.popPose();
    }
}
