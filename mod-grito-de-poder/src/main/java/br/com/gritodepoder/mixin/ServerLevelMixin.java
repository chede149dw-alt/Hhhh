package br.com.gritodepoder.mixin;

import br.com.gritodepoder.poder.Parados;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.entity.Entity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Tempo parado: a criatura, a flecha ou o bloco caindo simplesmente não vive este tick. */
@Mixin(ServerLevel.class)
public abstract class ServerLevelMixin {
    @Inject(method = "tickNonPassenger", at = @At("HEAD"), cancellable = true)
    private void gritodepoder$parado(Entity e, CallbackInfo ci) {
        if (Parados.pularTick(e)) ci.cancel();
    }
}
