package br.chede.sinopartido.client;

import br.chede.sinopartido.Registros;
import br.chede.sinopartido.SinoPartido;
import br.chede.sinopartido.client.modelo.Geo;
import br.chede.sinopartido.client.modelo.ModeloCriatura;
import br.chede.sinopartido.client.modelo.ModeloPovo;
import br.chede.sinopartido.core.Especie;
import br.chede.sinopartido.entidade.*;
import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;
import com.mojang.math.Axis;
import net.fabricmc.fabric.api.client.rendering.v1.EntityModelLayerRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.EntityRendererRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.LivingEntityFeatureRendererRegistrationCallback;
import net.minecraft.client.Minecraft;
import net.minecraft.client.model.EntityModel;
import net.minecraft.client.model.HumanoidArmorModel;
import net.minecraft.client.model.PlayerModel;
import net.minecraft.client.model.geom.ModelLayers;
import net.minecraft.client.model.geom.ModelPart;
import net.minecraft.client.player.AbstractClientPlayer;
import net.minecraft.client.renderer.LightTexture;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.entity.*;
import net.minecraft.client.renderer.entity.layers.HumanoidArmorLayer;
import net.minecraft.client.renderer.entity.layers.ItemInHandLayer;
import net.minecraft.client.renderer.entity.layers.RenderLayer;
import net.minecraft.client.renderer.entity.player.PlayerRenderer;
import net.minecraft.client.renderer.texture.OverlayTexture;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.Mob;
import org.joml.Matrix4f;

import java.util.HashMap;
import java.util.Map;

public final class Renderizadores {
    private Renderizadores() {}
    public static ResourceLocation tex(String n) { return SinoPartido.id("textures/entity/" + n + ".png"); }

    public static void iniciar() {
        for (TipoMonstro t : TipoMonstro.values()) { camada(t.id); EntityRendererRegistry.register(Registros.MONSTROS.get(t), c -> new Bicho<>(c, t.id, t.largura * .55f, 1f)); }
        for (TipoChefe t : TipoChefe.values()) { camada(t.id); float e = switch (t) { case VORGRUN -> 1.45f; case BOIUNA -> 1.35f; case ZUARANA -> 1.35f; case IGNAROC -> 1.6f; case MAPINGUARI -> 1.75f; case BADALADOR -> 1.7f; case OSSAMENTA -> 1.4f; case ORACULO -> 1.3f; case FORNALHA -> 1.45f; case CUPINZEIRA -> 1.35f; case REVERSO -> 1.6f; case NAUFRAGA -> 1.5f; }; EntityRendererRegistry.register(Registros.CHEFES.get(t), c -> new Bicho<>(c, t.id, t.largura * .5f, e)); }
        camada("onca_brasa"); EntityRendererRegistry.register(Registros.ONCA, c -> new Bicho<>(c, "onca_brasa", .6f, 1.15f));
        for (TipoFera t : TipoFera.values()) { camada(t.id); EntityRendererRegistry.register(Registros.FERAS.get(t), c -> new Bicho<>(c, t.id, t.largura * .5f, t == TipoFera.HARPIA ? 1.25f : t == TipoFera.CERVO ? 1.2f : 1.15f)); }
        camada("tatuacu"); camada("sino_ceu");
        EntityRendererRegistry.register(Registros.TATUACU, c -> new Bicho<>(c, "tatuacu", .9f, 1.1f));
        for (Especie e : Especie.values()) { camada("povo_" + e.id + "_0"); camada("povo_" + e.id + "_1"); if (e != Especie.HUMANO) camada("adorno_" + e.id); }
        EntityRendererRegistry.register(Registros.MORADOR, Povo<Morador>::new);
        EntityRendererRegistry.register(Registros.COMPANHEIRO, Povo<Companheiro>::new);
        EntityRendererRegistry.register(Registros.RIVAL, Povo<Rival>::new);
        EntityRendererRegistry.register(Registros.PROJETIL, ProjetilRenderer::new);
        EntityRendererRegistry.register(Registros.FENDA, FendaRenderer::new);
        LivingEntityFeatureRendererRegistrationCallback.EVENT.register((tipo, r, reg, ctx) -> { if (r instanceof PlayerRenderer p) reg.register(new Adorno(p, ctx)); });
    }

    private static void camada(String n) { EntityModelLayerRegistry.registerModelLayer(Geo.camada(n), () -> Geo.definir(n)); }
    private static boolean existe(ResourceLocation r) { return Minecraft.getInstance().getResourceManager().getResource(r).isPresent(); }

    // ---------------------------------------------------------------- brilho por cima da textura
    static class Brilho<T extends LivingEntity, M extends EntityModel<T>> extends RenderLayer<T, M> {
        private final Map<String, RenderType> tipos = new HashMap<>(); private final java.util.function.Function<T, String> nome;
        Brilho(RenderLayerParent<T, M> p, java.util.function.Function<T, String> nome) { super(p); this.nome = nome; }
        @Override public void render(PoseStack ps, MultiBufferSource b, int luz, T e, float a, float f, float parc, float i, float y, float x) {
            if (e.isInvisible()) return;
            RenderType t = tipos.computeIfAbsent(nome.apply(e), n -> { ResourceLocation r = tex(n + "_brilho"); return existe(r) ? RenderType.eyes(r) : null; });
            if (t == null) return;
            int k = (int) ((e instanceof Monstro m && m.tipo == TipoMonstro.ESTILHACO ? 105 : 205) + Mth.sin(i * .12f) * 40);
            getParentModel().renderToBuffer(ps, b.getBuffer(t), LightTexture.FULL_BRIGHT, OverlayTexture.NO_OVERLAY, 0xFF000000 | k << 16 | k << 8 | k);
        }
    }

    static class Bicho<T extends Mob> extends MobRenderer<T, ModeloCriatura<T>> {
        private final ResourceLocation t; private final float escala;
        Bicho(EntityRendererProvider.Context c, String n, float sombra, float escala) { super(c, new ModeloCriatura<>(n, c.bakeLayer(Geo.camada(n))), sombra); t = tex(n); this.escala = escala; addLayer(new Brilho<>(this, e -> n)); }
        @Override public ResourceLocation getTextureLocation(T e) { return t; }
        @Override protected RenderType getRenderType(T e, boolean a, boolean b, boolean c) { return a ? RenderType.entityTranslucent(t) : super.getRenderType(e, a, b, c); }
        @Override protected void scale(T e, PoseStack p, float parc) { p.scale(escala, escala, escala); }
        @Override protected float getFlipDegrees(T e) { return e instanceof Chefe ? 25 : 90; }
    }

    // ---------------------------------------------------------------- povos
    static class Povo<T extends Mob> extends MobRenderer<T, ModeloPovo<T>> {
        private final ModeloPovo<T>[] corpos;
        @SuppressWarnings("unchecked") Povo(EntityRendererProvider.Context c) {
            super(c, new ModeloPovo<>("povo_humano_0", c.bakeLayer(Geo.camada("povo_humano_0"))), .5f);
            corpos = new ModeloPovo[Especie.values().length * 2];
            for (Especie e : Especie.values()) for (int v = 0; v < 2; v++) { String n = "povo_" + e.id + "_" + v; corpos[e.ordinal() * 2 + v] = new ModeloPovo<>(n, c.bakeLayer(Geo.camada(n))); }
            addLayer(new HumanoidArmorLayer<>(this, new HumanoidArmorModel<>(c.bakeLayer(ModelLayers.PLAYER_INNER_ARMOR)), new HumanoidArmorModel<>(c.bakeLayer(ModelLayers.PLAYER_OUTER_ARMOR)), c.getModelManager()));
            addLayer(new ItemInHandLayer<>(this, c.getItemInHandRenderer()));
        }
        private static Especie esp(Mob e) { if (e instanceof Rival) return Especie.GUARA; return e instanceof Morador m ? m.povo() : ((Companheiro) e).especie(); }
        private static int var(Mob e) { if (e instanceof Rival) return 0; return Math.floorMod(e instanceof Morador m ? m.variacao() : ((Companheiro) e).variacao(), 2); }
        @Override public ResourceLocation getTextureLocation(T e) { var q = e instanceof Morador m ? m.pers() : e instanceof Companheiro c ? c.pers() : e instanceof Rival ? br.chede.sinopartido.core.Personagem.JACIARA : null; if (q != null) return tex("pers_" + q.id()); return tex("povo_" + esp(e).id + "_" + var(e) + "_" + (e instanceof Morador m ? m.oficio().id() : ((Companheiro) e).cativo() ? "cativo" : "viajante")); }
        @Override public void render(T e, float y, float parc, PoseStack p, MultiBufferSource b, int luz) { model = corpos[esp(e).ordinal() * 2 + var(e)]; super.render(e, y, parc, p, b, luz); }
        @Override protected void scale(T e, PoseStack p, float parc) { float k = switch (esp(e)) { case TATUM -> .9f; case JACARIN -> 1.02f; case GUARA, BANDEIRIM -> .98f; case CAPIVAR, CORUJAL -> .92f; default -> .94f; }; p.scale(k, k, k); if (e instanceof Companheiro c && c.ferido()) p.translate(0, .62f, 0); }
        @Override public boolean shouldRender(T e, net.minecraft.client.renderer.culling.Frustum f, double x, double y, double z) { return super.shouldRender(e, f, x, y, z); }
        @Override protected void renderNameTag(T e, net.minecraft.network.chat.Component n, PoseStack p, MultiBufferSource b, int luz, float parc) {
            if (e instanceof Morador m && m.pers() != null && m.balao() == 0) n = m.pers().nome(); else if (e instanceof Morador m && !e.hasCustomName()) n = m.balao() > 0 ? net.minecraft.network.chat.Component.translatable("balao.sinopartido." + m.balao()) : net.minecraft.network.chat.Component.literal("!").withStyle(net.minecraft.ChatFormatting.GOLD, net.minecraft.ChatFormatting.BOLD);
            super.renderNameTag(e, n, p, b, luz, parc);
        }
        @Override protected boolean shouldShowName(T e) {
            if (e instanceof Morador m && (m.balao() > 0 || m.pede() || m.pers() != null) && Minecraft.getInstance().player != null && e.distanceToSqr(Minecraft.getInstance().player) < 256) return true; return super.shouldShowName(e) || e.hasCustomName() && e.distanceToSqr(Minecraft.getInstance().player) < 100; }
    }

    // ---------------------------------------------------------------- traços da espécie no jogador
    static class Adorno extends RenderLayer<AbstractClientPlayer, PlayerModel<AbstractClientPlayer>> {
        private final Map<Especie, ModelPart> raizes = new HashMap<>(); private final Map<Especie, Map<String, ModelPart>> pecas = new HashMap<>();
        Adorno(PlayerRenderer p, EntityRendererProvider.Context c) { super(p); for (Especie e : Especie.values()) if (e != Especie.HUMANO) { ModelPart r = c.bakeLayer(Geo.camada("adorno_" + e.id)); raizes.put(e, r); pecas.put(e, Geo.pecas("adorno_" + e.id, r)); } }
        @Override public void render(PoseStack ps, MultiBufferSource b, int luz, AbstractClientPlayer j, float a, float f, float parc, float i, float y, float x) {
            Especie e = Estado.especieDe(j.getUUID());
            int dom = Estado.DOM.getOrDefault(j.getUUID(), 0);
            if (dom > 0 && !j.isInvisible()) { // silhueta de luz do povo, por fora do corpo
                int c = e.cor, k = 60 + dom * 25 + (int) (Mth.sin(i * .25f) * 25); ps.pushPose(); float z = 1.05f + dom * .02f; ps.scale(z, z, z); ps.translate(0, -.03f, 0);
                getParentModel().renderToBuffer(ps, b.getBuffer(RenderType.eyes(j.getSkin().texture())), LightTexture.FULL_BRIGHT, OverlayTexture.NO_OVERLAY, 0xFF000000 | (c >> 16 & 255) * k / 255 << 16 | (c >> 8 & 255) * k / 255 << 8 | (c & 255) * k / 255); ps.popPose();
            }
            if (e == Especie.HUMANO || j.isInvisible()) return;
            Map<String, ModelPart> p = pecas.get(e); PlayerModel<AbstractClientPlayer> m = getParentModel();
            ModeloPovo.extras(p, j, a, f, i);
            p.get("head").copyFrom(m.head); p.get("body").copyFrom(m.body); p.get("right_arm").copyFrom(m.rightArm); p.get("left_arm").copyFrom(m.leftArm); p.get("right_leg").copyFrom(m.rightLeg); p.get("left_leg").copyFrom(m.leftLeg);
            VertexConsumer v = b.getBuffer(RenderType.entityCutoutNoCull(tex("adorno_" + e.id)));
            if (dom > 0) for (Map.Entry<String, ModelPart> q : p.entrySet()) { String n = q.getKey(); if (n.startsWith("cauda") && !n.endsWith("2") || n.startsWith("orelha") || n.startsWith("crista") || n.startsWith("asa_") || n.equals("juba") || n.equals("casco")) { float z = 1.15f + dom * .12f; q.getValue().xScale = q.getValue().yScale = q.getValue().zScale = z; } }
            else for (Map.Entry<String, ModelPart> q : p.entrySet()) if (!q.getKey().contains("_arm") && !q.getKey().contains("_leg") && !q.getKey().equals("head") && !q.getKey().equals("body")) q.getValue().xScale = q.getValue().yScale = q.getValue().zScale = 1;
            raizes.get(e).render(ps, v, luz, LivingEntityRenderer.getOverlayCoords(j, 0));
        }
    }

    // ---------------------------------------------------------------- projéteis e fendas
    private static void quad(VertexConsumer v, Matrix4f m, float x0, float y0, float x1, float y1, int cor, int alfa) {
        v.addVertex(m, x0, y0, 0).setColor(cor >> 16 & 255, cor >> 8 & 255, cor & 255, alfa).setUv(0, 1).setOverlay(OverlayTexture.NO_OVERLAY).setLight(LightTexture.FULL_BRIGHT).setNormal(0, 1, 0);
        v.addVertex(m, x1, y0, 0).setColor(cor >> 16 & 255, cor >> 8 & 255, cor & 255, alfa).setUv(1, 1).setOverlay(OverlayTexture.NO_OVERLAY).setLight(LightTexture.FULL_BRIGHT).setNormal(0, 1, 0);
        v.addVertex(m, x1, y1, 0).setColor(cor >> 16 & 255, cor >> 8 & 255, cor & 255, alfa).setUv(1, 0).setOverlay(OverlayTexture.NO_OVERLAY).setLight(LightTexture.FULL_BRIGHT).setNormal(0, 1, 0);
        v.addVertex(m, x0, y1, 0).setColor(cor >> 16 & 255, cor >> 8 & 255, cor & 255, alfa).setUv(0, 0).setOverlay(OverlayTexture.NO_OVERLAY).setLight(LightTexture.FULL_BRIGHT).setNormal(0, 1, 0);
    }

    static class ProjetilRenderer extends EntityRenderer<Projetil> {
        private static final String[] N = {"proj_chama", "proj_crescente", "proj_chama", "proj_orbe", "proj_ferrao", "proj_flecha", "proj_teia", "proj_cometa"};
        ProjetilRenderer(EntityRendererProvider.Context c) { super(c); }
        @Override public ResourceLocation getTextureLocation(Projetil e) { return tex(N[Math.floorMod(e.forma(), N.length)]); }
        @Override public void render(Projetil e, float y, float parc, PoseStack p, MultiBufferSource b, int luz) {
            VertexConsumer v = b.getBuffer(RenderType.entityTranslucentEmissive(getTextureLocation(e)));
            p.pushPose(); p.translate(0, .25, 0);
            int f = e.forma(); float i = e.tickCount + parc;
            if (f == Projetil.CRESCENTE || f == Projetil.FERRAO || f == Projetil.FLECHA) {
                p.mulPose(Axis.YP.rotationDegrees(e.getYRot())); p.mulPose(Axis.XP.rotationDegrees(-e.getXRot())); p.mulPose(Axis.XP.rotationDegrees(90));
                float t = f == Projetil.CRESCENTE ? 1.3f : .5f;
                quad(v, p.last().pose(), -t, -t, t, t, e.cor(), 255); p.mulPose(Axis.YP.rotationDegrees(f == Projetil.CRESCENTE ? 25 : 90)); quad(v, p.last().pose(), -t, -t, t, t, e.cor(), 220);
            } else {
                p.mulPose(entityRenderDispatcher.cameraOrientation()); p.mulPose(Axis.ZP.rotationDegrees(i * 17));
                float t = (f == Projetil.METEORO ? 1.1f : f == Projetil.COMETA ? .8f : f == Projetil.TEIA ? .6f : .42f) * (1 + Mth.sin(i * .9f) * .1f);
                quad(v, p.last().pose(), -t * 1.5f, -t * 1.5f, t * 1.5f, t * 1.5f, e.cor(), 110); p.translate(0, 0, .02f); p.mulPose(Axis.ZP.rotationDegrees(-i * 31)); quad(v, p.last().pose(), -t, -t, t, t, 0xFFFFFF, 255);
            }
            p.popPose();
        }
    }

    static class FendaRenderer extends EntityRenderer<Fenda> {
        FendaRenderer(EntityRendererProvider.Context c) { super(c); }
        @Override public ResourceLocation getTextureLocation(Fenda e) { return tex("fenda"); }
        @Override public void render(Fenda e, float y, float parc, PoseStack p, MultiBufferSource b, int luz) {
            float i = e.tickCount + parc, ab = Math.min(1, i / 20);
            p.pushPose(); p.translate(0, 1.8, 0); p.mulPose(Axis.YP.rotationDegrees(-entityRenderDispatcher.camera.getYRot()));
            VertexConsumer v = b.getBuffer(RenderType.entityTranslucentEmissive(getTextureLocation(e)));
            float w = 1.5f * ab * (1 + Mth.sin(i * .25f) * .06f), h = 2.3f * (0.3f + .7f * ab);
            quad(v, p.last().pose(), -w * 1.35f, -h * 1.12f, w * 1.35f, h * 1.12f, 0x3FBFA8, 90); p.translate(0, 0, .03f); quad(v, p.last().pose(), -w, -h, w, h, 0xFFFFFF, 255);
            p.popPose();
        }
    }
}
