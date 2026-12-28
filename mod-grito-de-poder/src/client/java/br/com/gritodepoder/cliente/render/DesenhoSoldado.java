package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.GritoDePoder;
import br.com.gritodepoder.entidade.Invocado;
import br.com.gritodepoder.entidade.SoldadoSombra;
import com.mojang.blaze3d.vertex.PoseStack;
import net.minecraft.client.model.HumanoidModel;
import net.minecraft.client.model.geom.ModelLayers;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.client.renderer.entity.HumanoidMobRenderer;
import net.minecraft.core.BlockPos;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.util.Mth;

/** Guerreiro de sombra: sobe do chão e tem olhos que brilham no escuro. */
public final class DesenhoSoldado extends HumanoidMobRenderer<SoldadoSombra, HumanoidModel<SoldadoSombra>> {
    private static final ResourceLocation TEXTURA = GritoDePoder.id("textures/entity/soldado_sombra.png");

    public DesenhoSoldado(EntityRendererProvider.Context c) {
        super(c, new HumanoidModel<>(c.bakeLayer(ModelLayers.ZOMBIE)), 0.4F);
    }

    @Override
    public ResourceLocation getTextureLocation(SoldadoSombra e) {
        return TEXTURA;
    }

    @Override
    protected int getBlockLightLevel(SoldadoSombra e, BlockPos p) {
        return 12;
    }

    @Override
    protected void scale(SoldadoSombra e, PoseStack m, float pt) {
        float f = Mth.clamp((e.tickCount + pt - 4) / (Invocado.NASCER - 8F), 0, 1);
        m.translate(0, 2.1F * (1 - f) * (1 - f), 0);
    }
}
