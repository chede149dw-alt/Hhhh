package br.chede.sinopartido.client;

import br.chede.sinopartido.client.modelo.Geo;
import br.chede.sinopartido.client.modelo.ModeloCriatura;
import br.chede.sinopartido.core.Config;
import br.chede.sinopartido.entidade.Chefe;
import com.mojang.blaze3d.systems.RenderSystem;
import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.math.Axis;
import net.fabricmc.fabric.api.client.rendering.v1.WorldRenderContext;
import net.fabricmc.fabric.api.client.rendering.v1.WorldRenderEvents;
import net.minecraft.client.Minecraft;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.renderer.LightTexture;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.texture.OverlayTexture;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.util.Mth;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.Vec3;

import java.util.Map;

/** O sino rachado suspenso no céu e o espectro do dragão do feitiço "dragão antigo". */
public final class CeuDoSino {
    private CeuDoSino() {}
    private static ModelPart sino; private static Map<String, ModelPart> pecas;
    private static ModeloCriatura<Chefe> dragao;
    private static Vec3 de, dir; private static float inicio = -1000;

    public static void iniciar() {
        WorldRenderEvents.AFTER_SETUP.register(CeuDoSino::sino);
        WorldRenderEvents.AFTER_ENTITIES.register(CeuDoSino::espectro);
    }

    public static void dragao(CompoundTag t) {
        de = new Vec3(t.getDouble("x"), t.getDouble("y"), t.getDouble("z")); dir = new Vec3(t.getDouble("dx"), t.getDouble("dy"), t.getDouble("dz"));
        inicio = Minecraft.getInstance().level == null ? -1000 : Minecraft.getInstance().level.getGameTime();
    }

    private static void sino(WorldRenderContext c) {
        Minecraft mc = Minecraft.getInstance();
        if (!Config.ATUAL.sinoNoCeu || mc.level == null || mc.level.dimension() != Level.OVERWORLD || !Estado.dados.temJuramento()) return;
        if (sino == null) { sino = mc.getEntityModels().bakeLayer(Geo.camada("sino_ceu")); pecas = Geo.pecas("sino_ceu", sino); }
        float parc = c.tickCounter().getGameTimeDeltaPartialTick(false), i = mc.level.getGameTime() % 100000 + parc;
        float perto = Estado.hordaAtiva ? 1 : Mth.clamp(1 - Estado.faltam / 2400f, 0, 1);
        PoseStack p = new PoseStack(); p.mulPose(c.camera().rotation().conjugate(new org.joml.Quaternionf()));
        p.pushPose();
        p.mulPose(Axis.YP.rotationDegrees(28)); p.translate(0, 72 + Mth.sin(i * .01f) * 1.2f, -150);
        float e = 17f; p.scale(-e, -e, e); p.mulPose(Axis.YP.rotationDegrees(180 + Mth.sin(i * .004f) * 14)); p.mulPose(Axis.ZP.rotationDegrees(9 + Mth.sin(i * (.02f + perto * .09f)) * (2 + perto * 12)));
        pecas.get("badalo").zRot = Mth.sin(i * (.02f + perto * .09f) - .7f) * (.06f + perto * .5f);
        for (int k = 0; k < 5; k++) { pecas.get("caco" + k).yRot = i * .004f * (k + 1); }
        RenderSystem.setShaderFogStart(Float.MAX_VALUE); RenderSystem.setShaderFogEnd(Float.MAX_VALUE);
        float dia = 1 - mc.level.getRainLevel(parc) * .7f; float claro = .55f + .45f * mc.level.getSkyDarken(parc);
        int alfa = (int) (255 * Mth.clamp((.62f + perto * .38f) * dia, 0, 1)), g = (int) (225 * claro);
        MultiBufferSource.BufferSource b = mc.renderBuffers().bufferSource();
        sino.render(p, b.getBuffer(RenderType.entityTranslucentEmissive(Renderizadores.tex("sino_ceu"))), LightTexture.FULL_BRIGHT, OverlayTexture.NO_OVERLAY, alfa << 24 | g << 16 | g << 8 | (int) Math.min(255, g * 1.08f));
        int q = (int) (130 + 60 * Mth.sin(i * .05f) + perto * 60);
        sino.render(p, b.getBuffer(RenderType.eyes(Renderizadores.tex("sino_ceu_brilho"))), LightTexture.FULL_BRIGHT, OverlayTexture.NO_OVERLAY, 0xFF000000 | q << 16 | q << 8 | q);
        b.endBatch();
        RenderSystem.clear(256, Minecraft.ON_OSX); // o terreno sempre passa na frente
        p.popPose();
        net.minecraft.client.renderer.FogRenderer.setupFog(c.camera(), net.minecraft.client.renderer.FogRenderer.FogMode.FOG_TERRAIN, Math.max(c.gameRenderer().getRenderDistance(), 32), false, parc);
    }

    private static void espectro(WorldRenderContext c) {
        Minecraft mc = Minecraft.getInstance();
        if (mc.level == null || de == null) return;
        float parc = c.tickCounter().getGameTimeDeltaPartialTick(false), t = mc.level.getGameTime() - inicio + parc;
        if (t < 0 || t > 34) return;
        if (dragao == null) dragao = new ModeloCriatura<>("ignaroc", mc.getEntityModels().bakeLayer(Geo.camada("ignaroc")));
        Vec3 q = de.add(dir.scale(t * 1.3 - 5)).subtract(c.camera().getPosition());
        PoseStack p = c.matrixStack(); if (p == null) return;
        p.pushPose(); p.translate(q.x, q.y - .5, q.z);
        p.mulPose(Axis.YP.rotationDegrees((float) -Math.toDegrees(Math.atan2(-dir.x, dir.z)) + 180)); p.scale(-1.5f, -1.5f, 1.5f); p.translate(0, -.6, 0);
        float a = Mth.clamp(Math.min(t / 6, (34 - t) / 10), 0, 1); int v = (int) (255 * a);
        dragao.espectro(t * 1.6f);
        MultiBufferSource b = c.consumers(); if (b != null) {
            dragao.root().render(p, b.getBuffer(RenderType.eyes(Renderizadores.tex("ignaroc"))), LightTexture.FULL_BRIGHT, OverlayTexture.NO_OVERLAY, 0xFF000000 | (int) (v * .35f) << 16 | v << 8 | (int) (v * .95f));
            dragao.root().render(p, b.getBuffer(RenderType.eyes(Renderizadores.tex("ignaroc_brilho"))), LightTexture.FULL_BRIGHT, OverlayTexture.NO_OVERLAY, 0xFF000000 | v << 16 | v << 8 | v);
        }
        p.popPose();
    }
}
