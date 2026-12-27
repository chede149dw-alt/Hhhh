package br.com.povminecraft.mixin;

import com.mojang.blaze3d.vertex.PoseStack;
import net.minecraft.client.player.LocalPlayer;
import net.minecraft.client.renderer.ItemInHandRenderer;
import net.minecraft.client.renderer.MultiBufferSource;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Na tela em pé a mão fica fora do quadro; aqui ela vem mais para dentro. */
@Mixin(ItemInHandRenderer.class)
public abstract class MaoNaVertical {
    @Inject(method = "renderHandsWithItems", at = @At("HEAD"))
    private void pov$mao(float pt, PoseStack pilha, MultiBufferSource.BufferSource b, LocalPlayer j, int luz, CallbackInfo ci) {
        float[] m = br.com.povminecraft.Gravador.mao();
        pilha.translate(m[0], m[1], m[2]);
    }
}
