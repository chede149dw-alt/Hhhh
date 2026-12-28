package br.com.gritodepoder.cliente.render;

import br.com.gritodepoder.cliente.VisaoLutador;
import br.com.gritodepoder.cliente.Visoes;
import br.com.gritodepoder.poder.Poder;
import com.mojang.blaze3d.vertex.PoseStack;
import net.minecraft.client.model.PlayerModel;
import net.minecraft.client.player.AbstractClientPlayer;
import net.minecraft.client.renderer.LightTexture;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.entity.RenderLayerParent;
import net.minecraft.client.renderer.entity.layers.RenderLayer;
import net.minecraft.client.renderer.texture.OverlayTexture;

/** Oitavo Portão: a mesma skin por cima, tingida de vermelho e acesa. */
public final class CorpoVermelho extends RenderLayer<AbstractClientPlayer, PlayerModel<AbstractClientPlayer>> {
    public CorpoVermelho(RenderLayerParent<AbstractClientPlayer, PlayerModel<AbstractClientPlayer>> pai) {
        super(pai);
    }

    @Override
    public void render(PoseStack m, MultiBufferSource telas, int luz, AbstractClientPlayer p, float passo, float forca, float pt, float idade, float gira, float inclina) {
        VisaoLutador v = Visoes.de(p.getId());
        if (v == null || !v.com(Poder.OITAVO_PORTAO) || p.isInvisible()) return;
        int alfa = (int) (0xB8 + 0x28 * Math.sin(idade * 0.5));
        getParentModel().renderToBuffer(m, telas.getBuffer(RenderType.entityTranslucent(p.getSkin().texture())), LightTexture.FULL_BRIGHT, OverlayTexture.NO_OVERLAY, alfa << 24 | 0xFF2A1A);
    }
}
