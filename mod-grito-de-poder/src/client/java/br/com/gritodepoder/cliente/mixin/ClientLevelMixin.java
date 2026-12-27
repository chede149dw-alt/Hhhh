package br.com.gritodepoder.cliente.mixin;

import br.com.gritodepoder.cliente.render.Efeitos;
import net.minecraft.client.multiplayer.ClientLevel;
import net.minecraft.world.entity.Entity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Quem está congelado não anima nem escorrega na tela. */
@Mixin(ClientLevel.class)
public abstract class ClientLevelMixin {
    @Inject(method = "tickNonPassenger", at = @At("HEAD"), cancellable = true)
    private void gritodepoder$parado(Entity e, CallbackInfo ci) {
        if (!Efeitos.parado(e)) return;
        // Sem isto a criatura ficaria tremendo entre a posição antiga e a atual.
        e.setOldPosAndRot();
        ci.cancel();
    }
}
