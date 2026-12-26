package br.com.gritodepoder.demo.mixin;

import br.com.gritodepoder.demo.Demo;
import net.minecraft.client.Camera;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.level.BlockGetter;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Deixa a demonstração filmar de qualquer lugar. */
@Mixin(Camera.class)
public abstract class CameraLivre {
    @Shadow
    protected abstract void setRotation(float yRot, float xRot);

    @Shadow
    protected abstract void setPosition(double x, double y, double z);

    @Inject(method = "setup", at = @At("TAIL"))
    private void demo$camera(BlockGetter mundo, Entity e, boolean terceira, boolean espelhada, float pt, CallbackInfo ci) {
        double[] c = Demo.camera;
        if (c == null) return;
        setRotation((float) c[3], (float) c[4]);
        setPosition(c[0], c[1], c[2]);
    }
}
