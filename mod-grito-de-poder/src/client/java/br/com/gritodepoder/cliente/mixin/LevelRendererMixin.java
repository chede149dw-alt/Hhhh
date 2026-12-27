package br.com.gritodepoder.cliente.mixin;

import br.com.gritodepoder.cliente.render.Efeitos;
import com.mojang.blaze3d.vertex.PoseStack;
import net.minecraft.client.renderer.LevelRenderer;
import net.minecraft.world.phys.Vec3;
import org.joml.Matrix4f;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Dentro do domínio o céu é outro: sem as nuvens do jogo por cima da cúpula. */
@Mixin(LevelRenderer.class)
public abstract class LevelRendererMixin {
    @Inject(method = "renderClouds", at = @At("HEAD"), cancellable = true)
    private void gritodepoder$semNuvens(PoseStack pose, Matrix4f vista, Matrix4f projecao, float pt, double x, double y, double z, CallbackInfo ci) {
        if (Efeitos.noDominio(new Vec3(x, y, z))) ci.cancel();
    }
}
