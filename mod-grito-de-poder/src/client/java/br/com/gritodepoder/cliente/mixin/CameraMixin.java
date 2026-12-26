package br.com.gritodepoder.cliente.mixin;

import br.com.gritodepoder.cliente.render.Tremor;
import net.minecraft.client.Camera;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.level.BlockGetter;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Treme a câmera sem mexer na mira de verdade do jogador. */
@Mixin(Camera.class)
public abstract class CameraMixin {
    @Shadow
    private float xRot;
    @Shadow
    private float yRot;

    @Shadow
    protected abstract void setRotation(float yRot, float xRot);

    @Inject(method = "setup", at = @At("TAIL"))
    private void gritodepoder$tremer(BlockGetter mundo, Entity entidade, boolean terceira, boolean espelhada, float pt, CallbackInfo ci) {
        float f = Tremor.forca(pt);
        if (f <= 0) return;
        double t = (entidade.tickCount + pt) * 1.9;
        setRotation(yRot + f * (float) (Math.sin(t * 2.3) * 0.6 + Math.sin(t * 3.7) * 0.4), xRot + f * (float) (Math.sin(t * 2.9 + 1) * 0.6 + Math.sin(t * 4.3) * 0.4));
    }
}
