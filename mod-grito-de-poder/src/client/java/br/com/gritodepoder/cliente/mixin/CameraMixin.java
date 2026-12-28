package br.com.gritodepoder.cliente.mixin;

import br.com.gritodepoder.cliente.render.Tremor;
import br.com.gritodepoder.entidade.Invocado;
import br.com.gritodepoder.entidade.Kurama;
import net.minecraft.client.Camera;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.level.BlockGetter;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.ModifyArg;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Treme a câmera sem mexer na mira de verdade do jogador. */
@Mixin(Camera.class)
public abstract class CameraMixin {
    @Shadow
    private Entity entity;
    @Shadow
    private float xRot;
    @Shadow
    private float yRot;

    @Shadow
    protected abstract void setRotation(float yRot, float xRot);

    /** Montado num gigante, a câmera de fora se afasta para ele caber na tela. */
    @ModifyArg(method = "setup", at = @At(value = "INVOKE", target = "Lnet/minecraft/client/Camera;getMaxZoom(F)F"))
    private float gritodepoder$afastar(float d) {
        return entity != null && entity.getVehicle() instanceof Invocado i ? d + (i instanceof Kurama ? 9 : 14) * i.getScale() : d;
    }

    @Inject(method = "setup", at = @At("TAIL"))
    private void gritodepoder$tremer(BlockGetter mundo, Entity entidade, boolean terceira, boolean espelhada, float pt, CallbackInfo ci) {
        float f = Tremor.forca(pt);
        if (f <= 0) return;
        double t = (entidade.tickCount + pt) * 1.9;
        setRotation(yRot + f * (float) (Math.sin(t * 2.3) * 0.6 + Math.sin(t * 3.7) * 0.4), xRot + f * (float) (Math.sin(t * 2.9 + 1) * 0.6 + Math.sin(t * 4.3) * 0.4));
    }
}
