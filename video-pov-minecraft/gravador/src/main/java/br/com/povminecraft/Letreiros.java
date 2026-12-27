package br.com.povminecraft;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.math.Axis;
import net.fabricmc.fabric.api.client.rendering.v1.WorldRenderContext;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.renderer.LevelRenderer;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.texture.OverlayTexture;
import net.minecraft.core.BlockPos;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.phys.Vec3;

import org.joml.Quaternionf;
import org.joml.Vector3f;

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

    static void desenhar(WorldRenderContext ctx, List<Imagem> imagens) {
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
        buf.endBatch();
    }

    /** Nomes e balões vão na tela, por cima do mundo pronto: assim nem o shader nem o céu mexem na cor das letras. */
    static void textos(GuiGraphics g, Map<String, LivingEntity> elenco, Map<String, String> nomes, Map<String, String> falas, Map<String, Float> alturas) {
        Vec3 cam = Minecraft.getInstance().gameRenderer.getMainCamera().getPosition();
        elenco.forEach((quem, ent) -> {
            float alt = alturas.getOrDefault(quem, 1F);
            String nome = nomes.get(quem), fala = falas.get(quem);
            Vec3 p = ent.position();
            if (p.y < -110) return;
            if (alt > 4) {      // gigantes: o texto acompanha a cabeça, mas nunca sai da tela
                if (fala != null) texto(g, fala, p.add(0, 1.47 * alt, 0), 0.0062F * alt, true);
                else if (nome != null && cam.distanceTo(p.add(0, 1.75 * alt, 0)) > 45) texto(g, nome, p.add(0, 2.2 * alt, 0), 0.007F * alt, false);
                return;
            }
            if (nome != null) texto(g, nome, p.add(0, (alt > 1.1 ? 2.72 : 2.42) * alt, 0), 0.022F, false);
            if (fala != null) {
                Vec3 peito = p.add(0, 1.12 * alt, 0), para = cam.subtract(peito).multiply(1, 0, 1).normalize();
                texto(g, fala, peito.add(para.scale(0.62 * alt)), 0.0125F, true);
            }
        });
    }

    private static void texto(GuiGraphics g, String s, Vec3 p, float t, boolean balao) {
        Minecraft mc = Minecraft.getInstance();
        var camera = mc.gameRenderer.getMainCamera();
        Vector3f v = p.subtract(camera.getPosition()).toVector3f().rotate(camera.rotation().conjugate(new Quaternionf()));
        if (v.z > -0.2F) return;
        float foco = (float) (g.guiHeight() / 2.0 / Math.tan(Math.toRadians(mc.options.fov().get()) / 2)) / -v.z;
        PoseStack ps = g.pose();
        String[] linhas = s.split("\\|");
        int larg = 0;
        for (String l : linhas) larg = Math.max(larg, mc.font.width(l) + 6);
        float escala = Math.min(balao ? Math.max(t * foco, 1.4F) : t * foco, g.guiWidth() * 0.9F / larg), meia = larg * escala / 2, x = g.guiWidth() / 2F + v.x * foco, y0 = g.guiHeight() / 2F - v.y * foco;
        if (x < -meia || x > g.guiWidth() + meia) return;
        x = Mth.clamp(x, meia + 4, g.guiWidth() - meia - 4);
        y0 = Mth.clamp(y0, g.guiHeight() * 0.235F, g.guiHeight() * 0.86F);
        ps.pushPose();
        ps.translate(x, y0, 0);
        ps.scale(escala, escala, 1);
        for (int i = 0; i < linhas.length; i++) {
            int l = mc.font.width(linhas[i]), y = i * 10 - linhas.length * 5;
            g.fill(-l / 2 - 2, y - 1, l - l / 2 + 1, y + 9, balao ? 0xB0000000 : 0x40000000);
        }
        for (int i = 0; i < linhas.length; i++) g.drawString(mc.font, linhas[i], -mc.font.width(linhas[i]) / 2, i * 10 - linhas.length * 5, 0xFFFFFFFF, false);
        ps.popPose();
    }
}
