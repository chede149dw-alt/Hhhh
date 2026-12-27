package br.com.gritodepoder.cliente.mixin;

import br.com.gritodepoder.cliente.render.Efeitos;
import com.mojang.blaze3d.vertex.PoseStack;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.entity.EntityRenderDispatcher;
import net.minecraft.world.entity.Entity;
import org.joml.Quaternionf;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.ModifyVariable;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Congelado no meio do passo: o pedaço de tick usado para suavizar a animação fica fixo. */
@Mixin(EntityRenderDispatcher.class)
public abstract class EntityRenderDispatcherMixin {
    @ModifyVariable(method = "render", at = @At("HEAD"), argsOnly = true, ordinal = 1)
    private float gritodepoder$parado(float pt, Entity e, double x, double y, double z, float yaw, float parcial, PoseStack pose, MultiBufferSource buffers, int luz) {
        return Efeitos.parado(e) ? 1F : pt;
    }

    @Inject(method = "renderFlame", at = @At("HEAD"), cancellable = true)
    private void gritodepoder$semFogo(PoseStack pose, MultiBufferSource buffers, Entity e, Quaternionf giro, CallbackInfo ci) {
        if (Efeitos.semFogo(e)) ci.cancel();
    }
}
